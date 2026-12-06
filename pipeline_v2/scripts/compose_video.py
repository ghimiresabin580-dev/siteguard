"""Phase 11: mux the rendered picture with the mastered audio -> final_video_1.mp4

renders/graphics.mp4 (H.264 CRF 16 picture master, 1696x956 = original 848x478 at 2x, 30 fps)
is encoded once for delivery at H.264 High, CRF 19 (slow preset, tune animation) and muxed with
final_audio.wav as AAC-LC 256 kb/s 48 kHz stereo. Length = the original 246.49 s.
If the file would exceed GitHub's 100 MB limit the CRF is raised one step at a time.
"""
from config import ROOT, RENDERS, run, probe_duration


def encode(crf, out):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(RENDERS / "graphics.mp4"), "-i", str(ROOT / "final_audio.wav"),
         "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-tune", "animation", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-x264-params", "keyint=60:min-keyint=30",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-shortest",
         "-movflags", "+faststart", "-metadata", "title=NPR, INR and USD - Impossible Trinity (Nepali documentary)",
         str(out)])


def main():
    out = ROOT / "final_video_1.mp4"
    crf = 19
    while True:
        encode(crf, out)
        mb = out.stat().st_size / 1e6
        print(f"CRF {crf}: {mb:.1f} MB")
        if mb < 95 or crf >= 24:
            break
        crf += 1
    print(out, f"{probe_duration(out):.3f}s, {mb:.1f} MB, CRF {crf}")


if __name__ == "__main__":
    main()
