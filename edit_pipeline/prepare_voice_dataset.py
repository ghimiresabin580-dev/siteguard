"""Build a voice-cloning dataset from the narrator's own voice -> voice_clone/

Outputs (LJSpeech-style, accepted by most cloning tools / APIs):
  voice_clone/clips/vc_XX.wav        24 kHz mono 16-bit, one clip per phrase group (3-15 s)
  voice_clone/metadata.csv           id|nepali text   (text = transcript.json, not invented)
  voice_clone/reference_sample.wav   longest clean continuous takes joined (~60 s) for
                                     "instant" cloning services that take one reference file
  voice_clone/dataset.json           stats

Phrases whose spoken words were not captioned (formula segments) are excluded, so every
clip's text matches its audio. Source audio is voice_clean.wav (gentle processing, no music).
"""
import subprocess
import numpy as np
from config import ROOT, run, load_json, save_json

OUT = ROOT / "voice_clone"
SR = 24000
PAD = 0.12          # seconds of air kept around each phrase


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def write(path, x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-c:a", "pcm_s16le", str(path)], input=x.astype(np.float32).tobytes())
    assert p.returncode == 0


def main():
    (OUT / "clips").mkdir(parents=True, exist_ok=True)
    x = load(ROOT / "voice_clean.wav")
    segs = [s for s in load_json(ROOT / "transcript.json")["segments"] if "note" not in s]
    # group consecutive phrases into 3-15 s clips, never across an excluded (formula) segment
    groups, cur = [], []
    for s in segs:
        if cur and (s["id"] != cur[-1]["id"] + 1 or s["end"] - cur[0]["start"] > 15):
            groups.append(cur); cur = []
        cur.append(s)
        if s["end"] - cur[0]["start"] >= 6 and s["text"].rstrip()[-1:] in "।?":
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    rows, clips = [], []
    for i, g in enumerate(groups, 1):
        a, b = max(0, g[0]["start"] - PAD), min(len(x) / SR, g[-1]["end"] + PAD)
        clip = x[int(a * SR):int(b * SR)].copy()
        n = int(0.01 * SR)                       # 10 ms fades: no clicks at the cut points
        clip[:n] *= np.linspace(0, 1, n); clip[-n:] *= np.linspace(1, 0, n)
        cid = f"vc_{i:02d}"
        write(OUT / "clips" / f"{cid}.wav", clip)
        text = " ".join(s["text"] for s in g)
        rows.append(f"{cid}|{text}")
        clips.append({"id": cid, "start": round(a, 2), "end": round(b, 2), "duration_s": round(b - a, 2),
                      "segments": [s["id"] for s in g], "text": text})
    (OUT / "metadata.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    # one ~60 s reference: longest clips first, joined with 0.4 s silence
    ref, total = [], 0.0
    for c in sorted(clips, key=lambda c: -c["duration_s"]):
        if total >= 60:
            break
        ref.append(c); total += c["duration_s"]
    ref.sort(key=lambda c: c["start"])
    gap = np.zeros(int(0.4 * SR), np.float32)
    joined = np.concatenate([np.concatenate([x[int(c["start"] * SR):int(c["end"] * SR)], gap]) for c in ref])
    write(OUT / "reference_sample.wav", joined)
    stats = {"source": "voice_clean.wav", "sample_rate": SR, "clips": len(clips),
             "total_speech_s": round(sum(c["duration_s"] for c in clips), 1),
             "reference_sample_s": round(len(joined) / SR, 1), "reference_clip_ids": [c["id"] for c in ref],
             "excluded_segments": [s["id"] for s in load_json(ROOT / "transcript.json")["segments"] if "note" in s],
             "clip_list": clips}
    save_json(OUT / "dataset.json", stats)
    print({k: v for k, v in stats.items() if k != "clip_list"})


if __name__ == "__main__":
    main()
