"""Stage 4: phrase alignment -> transcript.json + word_timestamps.json

No ASR model could be used in this environment (Whisper weights are hosted on
huggingface.co / openaipublic.azureedge.net, both blocked by the network policy).
Instead, alignment combines two *measured* signals — nothing is invented:

  1. Caption cues: the original video displays the narration word-by-word; each word's
     first-visible time was read from frames sampled every 0.5 s (data/narration_captions.json).
  2. Voice activity: an RMS energy envelope of voice_clean.wav (10 ms hop) gives real
     speech onsets/offsets, which are used to snap every phrase's start and end.

Word times are therefore approximate (+/-0.25 s); phrase boundaries are energy-accurate.
"""
import subprocess
import numpy as np
from config import AUDIO, DATA, ROOT, load_json, save_json

HOP = 0.01


def load_mono(path, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32), sr


def speech_regions(x, sr, rel_db=-30.0, min_gap=0.16, min_len=0.08):
    hop = int(sr * HOP)
    n = len(x) // hop
    rms = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
    db = 20 * np.log10(rms)
    db = np.convolve(db, np.ones(3) / 3, mode="same")
    ref = np.percentile(db, 95)                 # loud speech level
    active = db > ref + rel_db
    regions, start = [], None
    for i, a in enumerate(active):
        if a and start is None:
            start = i
        elif not a and start is not None:
            regions.append([start * HOP, i * HOP]); start = None
    if start is not None:
        regions.append([start * HOP, n * HOP])
    merged = []
    for r in regions:
        if merged and r[0] - merged[-1][1] < min_gap:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    return [r for r in merged if r[1] - r[0] >= min_len], float(ref)


def main():
    caps = load_json(DATA / "narration_captions.json")
    x, sr = load_mono(ROOT / "voice_clean.wav")
    dur = len(x) / sr
    regions, ref = speech_regions(x, sr)
    onsets = np.array([r[0] for r in regions])
    offsets = np.array([r[1] for r in regions])

    segs = caps["segments"]
    # pass 1: phrase starts = speech onset nearest the caption cue (cue lags speech by 0-0.5 s)
    starts = []
    for seg in segs:
        c = seg["cues"][0][0]
        cand = onsets[(onsets >= c - 0.9) & (onsets <= c + 0.45)]
        st = float(cand[np.argmin(np.abs(cand - (c - 0.25)))]) if len(cand) else max(0.0, c - 0.25)
        if starts:
            st = max(st, starts[-1] + 0.3)
        starts.append(st)

    def speech_between(a, b):
        return any(r0 < b and r1 > a for r0, r1 in regions)

    out_segments, words_out = [], []
    for i, seg in enumerate(segs):
        start = starts[i]
        last_cue = seg["cues"][-1][0]
        nxt = starts[i + 1] if i + 1 < len(segs) else dur
        # end: last speech offset before the next phrase; if speech runs straight into the next
        # phrase (no pause), the boundary is the next phrase's start.
        cand = offsets[(offsets >= max(start, last_cue - 0.6)) & (offsets <= nxt)]
        end = float(cand.max()) if len(cand) else nxt
        if speech_between(end + 0.02, nxt - 0.02):
            end = nxt
        end = min(max(end, start + 0.3), dur)
        text = " ".join(w for _, w in seg["cues"])
        entry = {"id": seg["id"], "start": round(start, 2), "end": round(end, 2), "text": text,
                 "language": "ne"}
        if seg.get("on_screen_equation"):
            entry["note"] = ("Original showed this formula on screen; the spoken Nepali wording here "
                             "was not captioned and is not transcribed.")
        out_segments.append(entry)
        for t, w in seg["cues"]:
            est = min(max(t - 0.25, start), end)
            words_out.append({"segment": seg["id"], "word": w, "start_est": round(est, 2),
                              "caption_seen_at": t, "uncertainty_s": 0.25})

    transcript = {
        "language": "ne",
        "duration_s": round(dur, 3),
        "method": ("Text: transcription of the original video's burned-in narration captions. "
                   "Phrase boundaries: snapped to measured speech onsets/offsets (RMS VAD, 10 ms) of "
                   "voice_clean.wav. No ASR used (models unreachable from this environment)."),
        "vad": {"reference_db": round(ref, 1), "threshold_rel_db": -30, "regions": len(regions)},
        "full_text": " ".join(s["text"] for s in out_segments if "note" not in s),
        "segments": out_segments,
    }
    save_json(ROOT / "transcript.json", transcript)
    save_json(ROOT / "word_timestamps.json", {
        "precision": "approximate word onsets (+/-0.25 s) derived from caption first-appearance; "
                     "not forced alignment",
        "words": words_out})
    save_json(DATA / "vad_regions.json", regions)
    for s in out_segments:
        print(f"{s['id']:>2} {s['start']:7.2f}-{s['end']:7.2f}  {s['text'][:60]}")
    print(f"{len(regions)} speech regions, {len(words_out)} words")


if __name__ == "__main__":
    main()
