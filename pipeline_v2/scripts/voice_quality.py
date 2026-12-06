"""Phase 4E: voice-identity check of the cloned narration -> data/voice_quality.json, voice_quality_report.md

Speaker similarity uses SpeechBrain's ECAPA-TDNN speaker-verification model
(speechbrain/spkrec-ecapa-voxceleb), cosine similarity of 192-d speaker embeddings:
  * narrator reference = centroid of the 11 clips of the narrator's REAL voice
    (edit_pipeline/voice_clone/clips, cut from the original narration)
  * real-vs-real baseline = each real clip vs the centroid of the other 10 (leave-one-out)
  * other-speaker baseline = the model repo's two example recordings (different people)
  * every generated segment: raw model take (voice_raw) and final processed take (voice_segments)
Also measured per segment: median pitch, speaking rate (chars/s), spectral centroid, so
segment-to-segment consistency can be checked. Outliers (similarity > 0.10 below the median of
the generated segments) are listed for re-generation.

Run with: /opt/f5venv/bin/python scripts/voice_quality.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT.parent / "edit_pipeline"))
import clone_voice as cv  # noqa: E402

REAL = sorted((ROOT.parent / "edit_pipeline" / "voice_clone" / "clips").glob("vc_*.wav"))


def load16(path):
    return cv.ffmpeg_read(path, sr=16000)


def main():
    import torch
    import librosa
    from huggingface_hub import hf_hub_download
    from speechbrain.inference.speaker import EncoderClassifier
    enc = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="/root/.cache/sb_ecapa",
                                         run_opts={"device": "cpu"})

    def emb(x):
        with torch.no_grad():
            e = enc.encode_batch(torch.from_numpy(np.asarray(x, np.float32))[None]).squeeze().numpy()
        return e / np.linalg.norm(e)

    real = {p.stem: emb(load16(p)) for p in REAL}
    centroid = np.mean(list(real.values()), 0); centroid /= np.linalg.norm(centroid)
    loo = {}
    for k, e in real.items():
        c = np.mean([v for kk, v in real.items() if kk != k], 0); c /= np.linalg.norm(c)
        loo[k] = float(e @ c)
    others = {}
    for f in ("example1.wav", "example2.flac"):
        p = hf_hub_download("speechbrain/spkrec-ecapa-voxceleb", f)
        others[f] = float(emb(load16(p)) @ centroid)
    align = json.load(open(ROOT / "voice_alignment.json", encoding="utf-8"))
    script = {s["segment_id"]: s for s in json.load(open(ROOT / "narration_script.json", encoding="utf-8"))["segments"]}
    rows = []
    for r in align["segments"]:
        k = r["segment_id"]
        raw = cv.trim_silence(cv.ffmpeg_read(ROOT / "voice_raw" / f"seg{k:02d}.wav"))
        fin = cv.ffmpeg_read(ROOT / "voice_segments" / f"seg{k:02d}.wav")
        s_raw = float(emb(librosa.resample(raw, orig_sr=24000, target_sr=16000)) @ centroid)
        s_fin = float(emb(load16(ROOT / "voice_segments" / f"seg{k:02d}.wav")) @ centroid)
        f0 = librosa.pyin(fin, fmin=60, fmax=350, sr=24000, frame_length=1024)[0]
        f0 = f0[~np.isnan(f0)]
        cen = float(librosa.feature.spectral_centroid(y=fin, sr=24000)[0].mean())
        chars = len(script[k]["spoken"].replace(" ", ""))
        rows.append({"segment_id": k, "sim_raw": round(s_raw, 3), "sim_final": round(s_fin, 3),
                     "median_f0": round(float(np.median(f0)), 1) if len(f0) else None,
                     "chars_per_s": round(chars / (len(fin) / 24000), 2), "spectral_centroid": round(cen),
                     "tempo": r["tempo"], "duration": r["final_duration"]})
        print(f"seg{k:02d} sim raw {s_raw:.3f} final {s_fin:.3f} f0 {rows[-1]['median_f0']} rate {rows[-1]['chars_per_s']}", flush=True)
    sf = np.array([r["sim_final"] for r in rows])
    sr_ = np.array([r["sim_raw"] for r in rows])
    med = float(np.median(sf))
    floor = max(others.values()) + 0.15
    outliers = [r["segment_id"] for r in rows if r["sim_final"] < med - 0.10]  # relative: systematic gap is a model limit, not a bad take
    below_floor = [r["segment_id"] for r in rows if r["sim_final"] < floor]
    f0s = np.array([r["median_f0"] for r in rows if r["median_f0"]])
    rates = np.array([r["chars_per_s"] for r in rows])
    real_f0 = json.load(open(ROOT / "data" / "speaker_f0.json"))
    summary = {
        "model": "speechbrain/spkrec-ecapa-voxceleb (ECAPA-TDNN), cosine similarity to the narrator centroid",
        "real_clips": len(real), "real_vs_real_loo": {"mean": round(float(np.mean(list(loo.values()))), 3),
                                                     "min": round(min(loo.values()), 3), "max": round(max(loo.values()), 3)},
        "other_speakers": {k: round(v, 3) for k, v in others.items()},
        "generated_final": {"mean": round(float(sf.mean()), 3), "median": round(med, 3), "min": round(float(sf.min()), 3),
                            "max": round(float(sf.max()), 3), "std": round(float(sf.std()), 3)},
        "generated_raw": {"mean": round(float(sr_.mean()), 3), "min": round(float(sr_.min()), 3), "max": round(float(sr_.max()), 3)},
        "pitch_correction_effect": round(float(sf.mean() - sr_.mean()), 3),
        "pitch": {"narrator_median_f0": real_f0["median_f0"], "generated_segment_median_f0_mean": round(float(f0s.mean()), 1),
                  "generated_segment_median_f0_std": round(float(f0s.std()), 1)},
        "rate_chars_per_s": {"mean": round(float(rates.mean()), 2), "std": round(float(rates.std()), 2),
                             "narrator_reference": 12.2},
        "outliers": outliers, "below_other_speaker_plus_0.15": below_floor, "segments": rows,
    }
    json.dump(summary, open(ROOT / "data" / "voice_quality.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "segments"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
