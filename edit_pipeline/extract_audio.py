"""Stage 2: extract the original narration losslessly-as-possible -> audio/voice_raw.wav

The source AAC track is dual-mono (L/R phase correlation ~0.9998), so it is folded to
mono at 48 kHz / 32-bit float for processing. The original file is never modified.
"""
from config import SOURCE_VIDEO, AUDIO, SR, run, probe_duration


def main():
    AUDIO.mkdir(exist_ok=True)
    out = AUDIO / "voice_raw.wav"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(SOURCE_VIDEO), "-vn",
         "-af", f"pan=mono|c0=0.5*c0+0.5*c1,aresample={SR}:resampler=soxr",
         "-c:a", "pcm_f32le", str(out)])
    print(f"{out}  {probe_duration(out):.3f}s")


if __name__ == "__main__":
    main()
