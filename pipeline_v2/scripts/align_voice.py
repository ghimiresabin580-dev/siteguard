"""Phase 4D: fit the generated sentences onto the video timeline -> voice_master.wav

For every segment (voice_raw/segNN.wav):
  1. trim leading/trailing silence, measure the real duration;
  2. place it at its planned start (first word of its subtitle cue); it may start up to LEAD s early
     if the previous sentence has finished, and never closer than GAP s to the previous sentence;
  3. if it would run past the next sentence's planned start, speed it up gently (max MAX_TEMPO,
     pitch and formants preserved); anything still too long simply pushes the next sentence a
     little later - speech is never squeezed beyond MAX_TEMPO;
  4. apply ONE constant pitch correction to every segment (same value for the whole narration, so
     segment-to-segment identity stays consistent). It is the median offset between the model's
     takes and the narrator's own median pitch measured on the original narration.

Word times inside each sentence are estimated from internal pauses (clause boundaries) and
character counts, then mapped to the on-screen words (for captions and animation cues).

Outputs: voice_segments/segNN.wav (24 kHz, processed), voice_master.wav (48 kHz mono, placed on the
246.49 s timeline), voice_alignment.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "edit_pipeline"))
import clone_voice as cv  # noqa: E402

from config import DURATION, load_json, save_json  # noqa: E402

RAW, SEGS = ROOT / "voice_raw", ROOT / "voice_segments"
SR = cv.SR
LEAD, GAP, MAX_TEMPO, SPILL = 0.35, 0.18, 1.10, 0.20
SPEAKER_REF = ROOT.parent / "edit_pipeline" / "voice_clean.wav"     # the narrator's real voice


def rubberband(x, tempo=1.0, pitch_st=0.0):
    if abs(tempo - 1) < 0.004 and abs(pitch_st) < 0.05:
        return x
    af = f"rubberband=tempo={tempo:.4f}:pitch={2 ** (pitch_st / 12):.5f}:formant=preserved:pitchq=quality:transients=smooth"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af,
                          "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def f0_track(x):
    import librosa
    f0, _, _ = librosa.pyin(x, fmin=60, fmax=350, sr=SR, frame_length=1024)
    return f0[~np.isnan(f0)]


def speaker_median_f0():
    cache = ROOT / "data" / "speaker_f0.json"
    if cache.exists():
        return load_json(cache)["median_f0"]
    x = cv.ffmpeg_read(SPEAKER_REF)
    f = f0_track(x)
    m = float(np.median(f))
    save_json(cache, {"source": str(SPEAKER_REF.relative_to(ROOT.parent)), "median_f0": round(m, 1),
                      "p10": round(float(np.percentile(f, 10)), 1), "p90": round(float(np.percentile(f, 90)), 1)})
    return m


def pauses(x, thr_db=-38, min_len=0.09):
    hop = int(0.01 * SR)
    n = len(x) // hop
    db = 20 * np.log10(np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    quiet = db < db.max() + thr_db
    out, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if (j - i) * 0.01 >= min_len and i > 5 and j < n - 5:
                out.append(((i + j) / 2 * 0.01, (j - i) * 0.01))
            i = j
        else:
            i += 1
    return out


def word_times(spoken, x, offset):
    """Estimated onset of each spoken word (seconds on the master timeline)."""
    clauses = [c.strip() for c in re.split(r"(?<=[,।?!:;])\s+", spoken) if c.strip()]
    dur = len(x) / SR
    ps = pauses(x)
    cuts = sorted(sorted(ps, key=lambda p: -p[1])[:max(0, len(clauses) - 1)])
    if len(cuts) != len(clauses) - 1:      # fall back to pure character proportion
        clauses, cuts = [spoken], []
    edges = [0.0] + [c[0] for c in cuts] + [dur]
    out = []
    for c, a, b in zip(clauses, edges[:-1], edges[1:]):
        ws = c.split()
        lens = np.array([max(1, len(w)) for w in ws], float)
        span_a, span_b = a + (0.05 if a else 0), b - 0.05
        cum = np.concatenate([[0], np.cumsum(lens)[:-1]]) / lens.sum()
        out += [(w, round(offset + span_a + k * (span_b - span_a), 3)) for w, k in zip(ws, cum)]
    return out


def map_screen_words(text_words, spoken_words, seg_start, seg_end):
    """Map on-screen words to times by character-fraction position in the spoken sentence."""
    if not spoken_words:
        return []
    tot = sum(len(w) for w in text_words) or 1
    stimes = [t for _, t in spoken_words]
    res, c = [], 0
    for w in text_words:
        frac = c / tot
        idx = min(len(stimes) - 1, int(round(frac * len(stimes))))
        res.append((w, stimes[idx]))
        c += len(w)
    return res


def main():
    SEGS.mkdir(exist_ok=True)
    script = load_json(ROOT / "narration_script.json")["segments"]
    takes = {}
    for s in script:
        p = RAW / f"seg{s['segment_id']:02d}.wav"
        if not p.exists():
            sys.exit(f"missing {p} - run generate_voice.py first")
        takes[s["segment_id"]] = cv.trim_silence(cv.ffmpeg_read(p))
    # one constant pitch correction for the whole narration
    target = speaker_median_f0()
    allf = np.concatenate([f0_track(x) for x in takes.values()])
    model_f0 = float(np.median(allf))
    shift = float(np.clip(12 * np.log2(target / model_f0), -cv.MAX_SHIFT_ST, cv.MAX_SHIFT_ST))
    print(f"speaker median F0 {target:.1f} Hz, model takes {model_f0:.1f} Hz -> constant shift {shift:+.2f} st")
    master = np.zeros(int(DURATION * 48000), np.float32)
    rows, prev_end = [], 0.0
    for i, s in enumerate(script):
        k = s["segment_id"]
        x = takes[k]
        nxt = script[i + 1]["start_time"] if i + 1 < len(script) else DURATION - 0.6
        start = max(s["start_time"], prev_end + GAP)      # planned start, or pushed by the previous sentence
        d0 = len(x) / SR
        avail = nxt + SPILL - start
        tempo = 1.0
        if d0 > avail:
            # use the early-start allowance before speeding up
            early = max(prev_end + GAP, s["start_time"] - LEAD)
            start = min(start, early)
            avail = nxt + SPILL - start
            if d0 > avail:
                tempo = min(MAX_TEMPO, d0 / avail)
        y = rubberband(x, tempo, shift)
        cv.ffmpeg_write(SEGS / f"seg{k:02d}.wav", y)
        d = len(y) / SR
        end = start + d
        # place on 48 kHz master
        y48 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                                            "-ar", "48000", "-f", "f32le", "-"], input=y.tobytes(), capture_output=True,
                                           check=True).stdout, np.float32)
        a = int(start * 48000)
        b = min(len(master), a + len(y48))
        master[a:b] += y48[:b - a]
        sw = word_times(s["spoken"], y, start)
        rows.append({"segment_id": k, "planned_start": s["start_time"], "planned_end": s["end_time"],
                     "actual_start": round(start, 3), "actual_end": round(end, 3),
                     "raw_duration": round(d0, 3), "final_duration": round(d, 3), "tempo": round(tempo, 4),
                     "pitch_shift_st": round(shift, 2), "offset_s": round(start - s["start_time"], 3),
                     "overrun_s": round(max(0.0, end - nxt), 3), "cue_ids": s["cue_ids"],
                     "spoken_words": sw,
                     "screen_words": map_screen_words(s["text"].split(), sw, start, end)})
        flag = "  tempo" if tempo > 1 else ""
        flag += f"  overrun {end - nxt:+.2f}s" if end > nxt + 0.01 else ""
        print(f"seg{k:02d} {start:7.2f}-{end:7.2f} (plan {s['start_time']:7.2f}) dur {d0:5.2f}->{d:5.2f}{flag}")
        prev_end = end
    ffmpeg_out = ROOT / "voice_master.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-c:a",
                    "pcm_f32le", str(ffmpeg_out)], input=master.tobytes(), check=True)
    gaps = [round(b["actual_start"] - a["actual_end"], 3) for a, b in zip(rows, rows[1:])]
    save_json(ROOT / "voice_alignment.json", {
        "sample_rate_master": 48000, "timeline_s": DURATION, "speaker_median_f0": round(target, 1),
        "model_median_f0": round(model_f0, 1), "constant_pitch_shift_st": round(shift, 2),
        "max_tempo": MAX_TEMPO, "min_gap_s": GAP, "speech_overlaps": sum(g < 0 for g in gaps),
        "min_gap_found_s": min(gaps), "max_offset_s": max(abs(r["offset_s"]) for r in rows),
        "segments": rows})
    print(f"voice_master.wav: {len(rows)} segments, overlaps {sum(g < 0 for g in gaps)}, min gap {min(gaps):.2f}s, "
          f"max offset {max(abs(r['offset_s']) for r in rows):.2f}s, tempo-adjusted {sum(r['tempo'] > 1 for r in rows)}")


if __name__ == "__main__":
    main()
