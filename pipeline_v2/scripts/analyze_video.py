"""Phase 1-2: audit of the source -> data/analysis.json

The video arrived as two uploads (part_a 118.66 s + part_b 127.83 s, same codec/size/fps); they
are joined losslessly (stream copy) into source/video_1.mp4 = 246.489 s. The originals stay
read-only next to it. Measures: streams, audio loudness (the source is silent - there is no
voice-over), scene/screen changes (from the text-pixel tracker in extract_subtitles.py),
and the visual palette of the original.
"""
import json
import re
import subprocess

import numpy as np

from config import ROOT, DATA, run, save_json

SRC = ROOT / "source"


def probe(p):
    m = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)]).stdout)
    v = next(s for s in m["streams"] if s["codec_type"] == "video")
    a = next((s for s in m["streams"] if s["codec_type"] == "audio"), None)
    log = run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128", "-f", "null", "-"], capture=True)
    return {"duration_s": float(m["format"]["duration"]), "video": f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']}",
            "audio": f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch" if a else None,
            "audio_integrated_lufs": float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])}


def palette(p, n=8):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", "fps=1/6,scale=106:60", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    px = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)
    bg = px[px.sum(1) < 200]
    fg = px[px.sum(1) > 450]
    hexc = lambda c: "#%02x%02x%02x" % tuple(int(v) for v in c)
    return {"background_median": hexc(np.median(bg, 0)), "background_dark_p10": hexc(np.percentile(bg, 10, axis=0)),
            "background_light_p90": hexc(np.percentile(bg, 90, axis=0)), "text_median": hexc(np.median(fg, 0)) if len(fg) else None}


def main():
    DATA.mkdir(exist_ok=True)
    res = {"parts": {p: probe(SRC / f"{p}.mp4") for p in ("part_a", "part_b")}, "joined": probe(SRC / "video_1.mp4")}
    res["joined"]["sha256"] = run(["sha256sum", str(SRC / "video_1.mp4")], capture=True).split()[0]
    res["voice_over_present"] = res["joined"]["audio_integrated_lufs"] > -60
    res["palette"] = palette(SRC / "video_1.mp4")
    ocr = DATA / "ocr_raw.json"
    if ocr.exists():
        o = json.load(open(ocr, encoding="utf-8"))
        res["screens"] = len(o["screens"])
        res["words_ocr"] = sum(len(s.get("words", [])) for s in o["screens"])
    res["style_of_original"] = ("kinetic typography: Nepali words appear one by one, 1-4 lines per screen, key word "
                                "enlarged in gold, serif display type, maroon/brown textured ground with a vignette, thin "
                                "vertical light streaks, small sparkle under the text; formulas in yellow/gold numerals")
    save_json(DATA / "analysis.json", res)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
