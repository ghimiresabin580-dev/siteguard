"""Phase 4: narrate narration_script.json with the EXISTING cloned voice.

Reuses edit_pipeline/clone_voice.py unchanged: same F5-TTS-OpenBible-Nepali model, same reference
clip of the narrator (voice_clone/reference_f5.wav + its exact transcript), same SPEED, NFE steps
and seed for every segment, so all segments come from one consistent voice setup.

Run with the F5 virtualenv:
  /opt/f5venv/bin/python scripts/generate_voice.py            # all segments not yet generated
  /opt/f5venv/bin/python scripts/generate_voice.py --only 7,19 --seed 2024   # re-take (same voice/settings, new seed)

Outputs:
  voice_raw/segNN.wav       untouched model output (24 kHz)
  voice_raw/segNN.json      text, seed, settings, raw duration
"""
import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "edit_pipeline"))
import clone_voice as cv  # noqa: E402  (the established voice clone)

RAW = ROOT / "voice_raw"
SEED = 1993


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma list of segment ids to (re)generate")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--nfe", type=int, default=32, help="flow steps; 16 = ~2x faster, slightly rougher")
    args = ap.parse_args()
    RAW.mkdir(exist_ok=True)
    script = json.load(open(ROOT / "narration_script.json", encoding="utf-8"))
    only = {int(x) for x in args.only.split(",")} if args.only else None
    ref_wav, ref_text = cv.build_reference()
    t0 = time.time()
    cloner = cv.Cloner(nfe=args.nfe)
    print(f"model loaded in {time.time() - t0:.0f}s; reference: {ref_wav} | {ref_text}", flush=True)
    for s in script["segments"]:
        k = s["segment_id"]
        out = RAW / f"seg{k:02d}.wav"
        if only is not None and k not in only:
            continue
        if only is None and out.exists():
            continue
        warn = []
        text = cv.normalize(s["spoken"], cloner.vocab, warn)
        t1 = time.time()
        x = cloner.say(ref_wav, ref_text, text, seed=args.seed, speed=cv.SPEED)
        cv.ffmpeg_write(out, x)
        meta = {"segment_id": k, "spoken": s["spoken"], "model_text": text, "warnings": warn, "seed": args.seed,
                "speed": cv.SPEED, "nfe": cloner.nfe, "reference": str(ref_wav.name), "raw_duration_s": round(len(x) / cv.SR, 3),
                "target_duration_s": s["target_duration"], "gen_time_s": round(time.time() - t1, 1)}
        json.dump(meta, open(RAW / f"seg{k:02d}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"seg{k:02d} raw {len(x) / cv.SR:5.2f}s (window {s['target_duration']:5.2f}s) gen {meta['gen_time_s']:5.1f}s"
              + (f" !! {warn}" if warn else ""), flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
