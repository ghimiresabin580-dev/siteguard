"""Phase 2: extract the burned-in kinetic subtitles of video_1.mp4 with timings.

The source is kinetic typography: words appear one at a time on a dark maroon background,
a "screen" of 1-4 lines builds up, then clears at once. So:

1. Sample the whole video at 10 fps (gray, half resolution); text = pixels brighter than 100
   (background ~30, text ~220).
2. Screen boundaries = frames where >55 % of lit pixels vanish at once.
3. For each screen, the fullest frame (just before the clear) is saved at full resolution and
   OCR'd with Tesseract (nep+eng, LSTM), giving word boxes.
4. Each word's appearance time = first sample where >=50 % of its final pixels inside its box are
   lit (measured, not estimated). Screen end = the clear.

Outputs: data/screens/sNNN.png, data/ocr_raw.json. OCR text is reviewed by eye afterwards
(build step in subtitles_review.json); nothing here is invented.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source" / "video_1.mp4"
DATA = ROOT / "data"
FPS = 10
W, H = 424, 239          # analysis size (half of 848x478)
FW, FH = 848, 478
THR = 100


def gray_frames(path, fps=FPS, w=W, h=H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={w}:{h}",
                          "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def frame_at(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(FH, FW, 3)


def screens_from(mask):
    c = mask.sum((1, 2))
    lost = np.r_[0, (mask[:-1] & ~mask[1:]).sum((1, 2))]
    bounds = [0]
    for t in range(1, len(c)):
        if c[t - 1] > 700 and lost[t] > 0.55 * c[t - 1] and t - bounds[-1] >= 3:
            bounds.append(t)
    bounds.append(len(c))
    return [(a, b) for a, b in zip(bounds[:-1], bounds[1:])], c


def ocr(img_rgb):
    """Tesseract on an upscaled, inverted (dark text on white) image -> word boxes in frame px."""
    g = Image.fromarray(img_rgb).convert("L")
    g = ImageOps.invert(g).resize((FW * 2, FH * 2), Image.LANCZOS)
    g = g.point(lambda v: 255 if v > 150 else (0 if v < 90 else v))
    tmp = DATA / "_ocr.png"
    g.save(tmp)
    tsv = subprocess.run(["tesseract", str(tmp), "-", "-l", "nep+eng", "--psm", "11", "tsv"],
                         capture_output=True, text=True).stdout
    words = []
    for line in tsv.splitlines()[1:]:
        p = line.split("\t")
        if len(p) < 12 or not p[11].strip() or float(p[10]) < 0:
            continue
        x, y, w, h = (int(v) // 2 for v in p[6:10])
        words.append({"text": p[11].strip(), "conf": round(float(p[10]), 1), "box": [x, y, w, h],
                      "block": int(p[2]), "line": int(p[4])})
    return words


def main():
    DATA.mkdir(exist_ok=True)
    (DATA / "screens").mkdir(exist_ok=True)
    f = gray_frames(SRC)
    mask = f > THR
    # ignore the small decorative sparkle under the text block (always-on ~400 px baseline)
    base = mask[:, :, :].mean(0) > 0.6
    mask &= ~base
    screens, count = screens_from(mask)
    out = []
    for i, (a, b) in enumerate(screens, 1):
        seg = count[a:b]
        if seg.max() < 60:          # empty / background-only stretch
            out.append({"screen": i, "start": round(a / FPS, 2), "end": round(b / FPS, 2), "empty": True})
            continue
        # fullest frame, but never inside the last 0.3 s: the next screen cross-fades in there
        lim = max(1, (b - a) - 3)
        full_t = a + int(np.argmax(seg[:lim]))
        t_full = full_t / FPS + 0.03
        img = frame_at(SRC, t_full)
        Image.fromarray(img).save(DATA / "screens" / f"s{i:03d}.png")
        words = ocr(img)
        for wd in words:
            x, y, w, h = wd["box"]
            xs, ys = slice(max(0, x // 2 - 1), (x + w) // 2 + 2), slice(max(0, y // 2 - 1), (y + h) // 2 + 2)
            lit = mask[a:b, ys, xs].sum((1, 2))
            final = lit[full_t - a]
            on = np.where(lit >= 0.5 * max(final, 1))[0]
            wd["appear"] = round((a + int(on[0])) / FPS, 2) if len(on) else round(a / FPS, 2)
        words.sort(key=lambda w: (w["appear"], w["box"][1] // 30, w["box"][0]))
        out.append({"screen": i, "start": round(a / FPS, 2), "end": round(b / FPS, 2),
                    "full_frame_t": round(t_full, 2), "image": f"data/screens/s{i:03d}.png", "words": words})
        print(f"s{i:03d} {a / FPS:6.1f}-{b / FPS:6.1f}  " + " ".join(f"{w['text']}@{w['appear']}" for w in words),
              flush=True)
    (DATA / "_ocr.png").unlink(missing_ok=True)
    json.dump({"source": "source/video_1.mp4", "fps_sampled": FPS, "threshold": THR, "screens": out},
              open(DATA / "ocr_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "screens")


if __name__ == "__main__":
    main()
