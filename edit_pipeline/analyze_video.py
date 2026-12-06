"""Stage 1: inspect the source video (streams, loudness, silences) -> data/analysis.json"""
import json
import re
from config import SOURCE_VIDEO, DATA, run, save_json


def main():
    DATA.mkdir(exist_ok=True)
    meta = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                           "-of", "json", str(SOURCE_VIDEO)]).stdout)
    v = next(s for s in meta["streams"] if s["codec_type"] == "video")
    a = next(s for s in meta["streams"] if s["codec_type"] == "audio")

    log = run(["ffmpeg", "-hide_banner", "-i", str(SOURCE_VIDEO), "-af", "ebur128=peak=true",
               "-f", "null", "-"], capture=True)
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])

    analysis = {
        "file": SOURCE_VIDEO.name,
        "duration_s": float(meta["format"]["duration"]),
        "video": {"codec": v["codec_name"], "width": v["width"], "height": v["height"],
                  "fps": v["r_frame_rate"], "pix_fmt": v["pix_fmt"], "frames": int(v.get("nb_frames", 0)),
                  "duration_s": float(v["duration"])},
        "audio": {"codec": a["codec_name"], "sample_rate": int(a["sample_rate"]),
                  "channels": a["channels"], "duration_s": float(a["duration"])},
        "audio_loudness": {"integrated_lufs": I, "true_peak_dbfs": tp},
        "notes": [
            "Original visuals: kinetic Nepali typography on a maroon background with a few cut-out photos.",
            "Audio is narration only (no music bed); L/R are effectively identical (mono).",
        ],
    }
    save_json(DATA / "analysis.json", analysis)
    print(json.dumps(analysis, indent=2))


if __name__ == "__main__":
    main()
