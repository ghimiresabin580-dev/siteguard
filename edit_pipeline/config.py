"""Shared paths and constants for the documentary edit pipeline."""
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parent
SOURCE_VIDEO = ROOT / "source" / "video_1.mp4"          # read-only copy of the original
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
AUDIO = ROOT / "audio"
RENDERS = ROOT / "renders"
QC = ROOT / "qc"
DATA = ROOT / "data"

# Delivery format: original aspect ratio (848x478), rendered at exactly 2x for sharpness.
SRC_W, SRC_H = 848, 478
W, H = SRC_W * 2, SRC_H * 2          # 1696 x 956
FPS = 30
SR = 48000                            # delivery audio sample rate

# Loudness targets
VOICE_LUFS = -16.0
FINAL_LUFS = -15.0
TRUE_PEAK = -1.5                      # leave headroom under -1 dBTP after AAC encoding


def run(cmd, capture=False):
    """Run a command, raising with stderr on failure."""
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(map(str, cmd))}\n{res.stderr[-3000:]}")
    return res.stdout + res.stderr if capture else res


def probe_duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", str(path)], capture=True)
    return float(out.strip().splitlines()[0])


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
