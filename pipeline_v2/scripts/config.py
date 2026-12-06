"""Shared paths and constants for pipeline_v2 (video_1 reconstruction)."""
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE_VIDEO = ROOT / "source" / "video_1.mp4"     # read-only join of the two uploaded parts
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
AUDIO = ROOT / "audio"
RENDERS = ROOT / "renders"
QC = ROOT / "qc"
DATA = ROOT / "data"

SRC_W, SRC_H = 848, 478              # original aspect ratio
W, H = SRC_W * 2, SRC_H * 2          # rendered at exactly 2x (1696x956)
FPS = 30                             # original frame rate
SR = 48000
DURATION = 246.489                   # measured duration of video_1.mp4 (7395 frames)

VOICE_LUFS = -16.0
FINAL_LUFS = -15.0
TRUE_PEAK = -1.5


def run(cmd, capture=False):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(map(str, cmd))}\n{res.stderr[-3000:]}")
    return res.stdout + res.stderr if capture else res


def probe_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
              capture=True)
    return float(out.strip().splitlines()[0])


def load_json(p):
    return json.load(open(p, encoding="utf-8"))


def save_json(p, obj):
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
