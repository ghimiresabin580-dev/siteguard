"""Stage 9: mux the rendered picture with the mastered audio -> final_edited_video.mp4

renders/graphics.mp4 (H.264 CRF 16) is the near-lossless picture master; the delivery file is
encoded from it once at H.264 High, CRF 19, preset slow (visually transparent, ~1/2 the size,
under GitHub's 100 MB file limit), 1696x956 = original 848:478 at 2x, 30 fps; final_audio.wav is encoded to AAC-LC 256 kb/s 48 kHz stereo. The full
narration length is kept (no cutting / speed change).
"""
from config import ROOT, RENDERS, run, probe_duration


def main():
    video = RENDERS / "graphics.mp4"
    audio = ROOT / "final_audio.wav"
    out = ROOT / "final_edited_video.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(audio),
         "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-tune", "animation", "-profile:v", "high",
         "-pix_fmt", "yuv420p", "-x264-params", "keyint=60:min-keyint=30",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", "-metadata", "title=Nepal–India currency explainer",
         str(out)])
    print(out, f"{probe_duration(out):.3f}s (audio {probe_duration(audio):.3f}s, video {probe_duration(video):.3f}s)")


if __name__ == "__main__":
    main()
