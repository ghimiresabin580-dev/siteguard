"""Run the whole edit pipeline end-to-end (each stage can also be run on its own)."""
import subprocess
import sys
import time

STAGES = ["analyze_video", "extract_audio", "enhance_voice", "align_transcript", "prepare_voice_dataset", "generate_music",
          "mix_audio", "build_timeline", "generate_graphics", "compose_video", "validate_output"]

if __name__ == "__main__":
    start = sys.argv[1] if len(sys.argv) > 1 else STAGES[0]
    for st in STAGES[STAGES.index(start):]:
        t0 = time.time()
        print(f"\n=== {st} ===", flush=True)
        if subprocess.run([sys.executable, f"{st}.py"]).returncode:
            sys.exit(f"stage {st} failed")
        print(f"--- {st}: {time.time() - t0:.1f}s")
