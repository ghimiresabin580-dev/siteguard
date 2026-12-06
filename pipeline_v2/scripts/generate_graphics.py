"""Phase 8-9: scene-synchronised motion graphics for video_1 -> renders/graphics.mp4

Nine scenes (subtitles_timeline.json scenes), every reveal cued to a narration word: word times
come from voice_alignment.json (the real placed cloned-voice sentences); before the voice exists,
planned times from narration_script.json are used so stills can be previewed.

Identity: the original video_1 look - warm maroon/brown ground, amber-gold accents, cream type,
Devanagari shaped with HarfBuzz (raqm). Captions keep the exact on-screen wording of the original
(subtitles_timeline.json corrected_text) and reveal word by word like the original kinetic text.

  python3 generate_graphics.py                 # full render (4 workers)
  python3 generate_graphics.py --stills 5,18   # preview PNGs -> qc/previews/
"""
import argparse
import math
import re
import subprocess
import sys
from multiprocessing import Process

import cairo
import numpy as np

import gfx
from gfx import (GOLD, GOLD_L, GOLD_D, WHITE, GREY, DIM, PANEL, PANEL2, NAVY0, NEPAL, INDIA, DOWN, UP,
                 clamp, ease_out, ease_in_out, ease_out_back, prog, window, lerp, mix, rgba, draw_text,
                 slide_text, panel, pill, arrow, chevron, glow_dot, coin, icon, rrect, hx)
from config import ROOT, QC, RENDERS, W, H, FPS, DURATION, load_json, run

CX = W / 2
NS = {s["segment_id"]: s for s in load_json(ROOT / "narration_script.json")["segments"]}
ST = load_json(ROOT / "subtitles_timeline.json")
CUES = {c["cue_id"]: c for c in ST["cues"]}
SPLIT_CUES = {3: 1, 10: 1, 17: 4}
ALIGN = ROOT / "voice_alignment.json"

# ----------------------------------------------------------------------------- timing
def _fallback_rows():
    rows = {}
    for k, s in NS.items():
        d = len(s["spoken"].replace(" ", "")) / 12.2
        ws = s["spoken"].split()
        tot = sum(len(w) for w in ws)
        c, sw = 0, []
        for w in ws:
            sw.append((w, s["start_time"] + d * c / tot)); c += len(w)
        rows[k] = {"actual_start": s["start_time"], "actual_end": s["start_time"] + d, "spoken_words": sw}
    return rows


ROWS = ({r["segment_id"]: r for r in load_json(ALIGN)["segments"]} if ALIGN.exists() else _fallback_rows())
VOICED = ALIGN.exists()


def SS(k):
    return ROWS[k]["actual_start"]


def SE(k):
    return ROWS[k]["actual_end"]


def _map(words, spoken):
    tot = sum(len(w) for w in words) or 1
    st = [t for _, t in spoken]
    out, c = [], 0
    for w in words:
        out.append((w, st[min(len(st) - 1, int(round(c / tot * len(st))))]))
        c += len(w)
    return out


SEGWORDS, CUEWORDS = {}, {}
for k, s in NS.items():
    ids = s["cue_ids"]
    seq = []
    for j, cid in enumerate(ids):
        wl = [w["w"] for w in CUES[cid]["words"]]
        a, b = 0, len(wl)
        if j == 0 and cid in SPLIT_CUES and k > 1 and cid in NS[k - 1]["cue_ids"]:
            a = SPLIT_CUES[cid]
        if j == len(ids) - 1 and cid in SPLIT_CUES and k < len(NS) and cid in NS[k + 1]["cue_ids"]:
            b = SPLIT_CUES[cid]
        seq += [(cid, w) for w in wl[a:b]]
    mapped = _map([w for _, w in seq], ROWS[k]["spoken_words"])
    SEGWORDS[k] = mapped
    for (cid, w), (_, t) in zip(seq, mapped):
        CUEWORDS.setdefault(cid, []).append((w, t))


def TW(k, sub, n=1, d=0.0):
    """Time of the n-th on-screen word of segment k containing `sub`."""
    hits = [t for w, t in SEGWORDS[k] if sub in w]
    if len(hits) >= n:
        return hits[n - 1] + d
    return SS(k) + d


# ----------------------------------------------------------------------------- small helpers
def cross(ctx, x, y, s, k, color=DOWN, alpha=1.0, width=7):
    if k <= 0:
        return
    ctx.set_line_width(width); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rgba(ctx, color, alpha)
    k1, k2 = clamp(k * 2), clamp(k * 2 - 1)
    ctx.move_to(x - s, y - s); ctx.line_to(x - s + 2 * s * k1, y - s + 2 * s * k1); ctx.stroke()
    if k2 > 0:
        ctx.move_to(x + s, y - s); ctx.line_to(x + s - 2 * s * k2, y - s + 2 * s * k2); ctx.stroke()


def check(ctx, x, y, s, k, color=UP, alpha=1.0, width=7):
    if k <= 0:
        return
    pts = [(x - s, y), (x - s * 0.3, y + s * 0.7), (x + s, y - s * 0.8)]
    gfx.polyline_progress(ctx, pts, k)
    ctx.set_line_width(width); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, color, alpha); ctx.stroke()


def up_arrow(ctx, x, y, h, k, color=UP, alpha=1.0, width=8):
    if k <= 0:
        return
    arrow(ctx, [(x, y + h / 2), (x, y - h / 2)], k, color, width, alpha, head=22)


def down_arrow(ctx, x, y, h, k, color=DOWN, alpha=1.0, width=8):
    if k <= 0:
        return
    arrow(ctx, [(x, y - h / 2), (x, y + h / 2)], k, color, width, alpha, head=22)


def count(t, t0, a, b, d=0.9, fmt="{:.0f}"):
    k = ease_in_out(clamp((t - t0) / d))
    return fmt.format(a + (b - a) * k)


def badge(ctx, x, y, r, text, alpha=1.0, fill=GOLD, color=NAVY0, size=None):
    if alpha <= 0:
        return
    ctx.arc(x, y, r, 0, 2 * math.pi)
    rgba(ctx, fill, alpha); ctx.fill()
    draw_text(ctx, text, x, y, size or int(r * 1.1), "lat_b", color, alpha, shadow=False)


def pulse_ring(ctx, x, y, r, t, t0, color=GOLD, alpha=1.0):
    if t < t0:
        return
    for i in range(2):
        k = ((t - t0) * 0.8 + i * 0.5) % 1.0
        ctx.arc(x, y, r * (1 + 0.5 * k), 0, 2 * math.pi)
        ctx.set_line_width(2.5)
        rgba(ctx, color, alpha * (1 - k) * 0.7)
        ctx.stroke()


def price_tag(ctx, x, y, text, alpha=1.0, color=GOLD_L, w=None, size=40):
    if alpha <= 0:
        return
    tw = gfx.text_width(text, "lat_b", size)
    w = w or tw + 70
    h = size * 1.6
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(-w / 2 + 26, -h / 2); ctx.line_to(w / 2, -h / 2); ctx.line_to(w / 2, h / 2)
    ctx.line_to(-w / 2 + 26, h / 2); ctx.line_to(-w / 2, 0); ctx.close_path()
    rgba(ctx, PANEL2, 0.95 * alpha); ctx.fill_preserve()
    ctx.set_line_width(2); rgba(ctx, GOLD, 0.8 * alpha); ctx.stroke()
    ctx.arc(-w / 2 + 22, 0, 6, 0, 2 * math.pi); rgba(ctx, GOLD, alpha); ctx.fill()
    ctx.restore()
    draw_text(ctx, text, x + 12, y, size, "lat_b", color, alpha)


def extra_icon(ctx, name, x, y, s=100, color=GOLD_L, alpha=1.0, width=3.2):
    """Icons not in gfx: bank, factory, chip, needle, barrel, bowl."""
    if alpha <= 0 or s < 1:
        return
    gfx._icon_begin(ctx, x, y, s, color, alpha, width)
    c = ctx
    if name == "bank":
        c.move_to(-46, -18); c.line_to(0, -44); c.line_to(46, -18); c.close_path()
        c.move_to(-42, -12); c.line_to(42, -12)
        for px in (-30, -10, 10, 30):
            c.move_to(px, -6); c.line_to(px, 30)
        c.move_to(-46, 36); c.line_to(46, 36); c.move_to(-40, 30); c.line_to(40, 30)
    elif name == "factory":
        c.move_to(-46, 40); c.line_to(-46, -6); c.line_to(-22, 8); c.line_to(-22, -6); c.line_to(2, 8)
        c.line_to(2, -6); c.line_to(26, 8); c.line_to(26, -40); c.line_to(40, -40); c.line_to(40, 40); c.close_path()
        for px in (-34, -12, 10):
            c.rectangle(px, 18, 10, 10)
    elif name == "chip":
        c.rectangle(-26, -26, 52, 52); c.rectangle(-12, -12, 24, 24)
        for i in (-16, 0, 16):
            for (a, b, dx, dy) in ((i, -26, 0, -12), (i, 26, 0, 12), (-26, i, -12, 0), (26, i, 12, 0)):
                c.move_to(a, b); c.line_to(a + dx, b + dy)
    elif name == "needle":
        c.move_to(-36, 36); c.line_to(30, -30)
        c.save(); c.translate(34, -34); c.rotate(-math.pi / 4); c.scale(1, 2.4); c.arc(0, 0, 5, 0, 2 * math.pi); c.restore()
        c.move_to(38, -38); c.curve_to(54, -10, 10, 0, 20, 30); c.curve_to(28, 46, 0, 50, -10, 40)
    elif name == "barrel":
        c.save(); c.scale(1, 0.35); c.arc(0, -110, 30, 0, 2 * math.pi); c.restore()
        c.move_to(-30, -38); c.line_to(-30, 38); c.move_to(30, -38); c.line_to(30, 38)
        c.save(); c.scale(1, 0.35); c.arc(0, 108, 30, 0, math.pi); c.restore()
        c.move_to(-30, -10); c.line_to(30, -10); c.move_to(-30, 14); c.line_to(30, 14)
    elif name == "bowl":
        c.move_to(-44, -4); c.curve_to(-40, 40, 40, 40, 44, -4); c.close_path()
        for (px, py) in ((-22, -12), (-8, -18), (8, -14), (22, -10), (-14, -26), (4, -30), (16, -24)):
            c.save(); c.translate(px, py); c.scale(1, 0.55); c.arc(0, 0, 5, 0, 2 * math.pi); c.restore()
    c.stroke()
    c.restore()


def node(ctx, x, y, label, sub=None, alpha=1.0, accent=GOLD, ic=None, ic_extra=None, r=70):
    if alpha <= 0:
        return
    ctx.arc(x, y, r, 0, 2 * math.pi); rgba(ctx, PANEL, 0.92 * alpha); ctx.fill_preserve()
    ctx.set_line_width(2.4); rgba(ctx, accent, 0.85 * alpha); ctx.stroke()
    if ic:
        icon(ctx, ic, x, y, r * 1.05, GOLD_L, alpha)
    if ic_extra:
        extra_icon(ctx, ic_extra, x, y, r * 1.05, GOLD_L, alpha)
    draw_text(ctx, label, x, y + r + 34, 34, "deva_s", WHITE, alpha)
    if sub:
        draw_text(ctx, sub, x, y + r + 74, 26, "lat_m", GREY, alpha * 0.9)


# ----------------------------------------------------------------------------- scenes
def scene1(ctx, t):
    """Fixed to INR, floating against USD."""
    npr, inr, usd = (CX - 330, 470), (CX + 330, 470), (CX, 215)
    a_n, a_i, a_u = prog(t, TW(2, "नेपालले", d=-0.2), 0.6), prog(t, TW(2, "भारतीय", d=-0.2), 0.6), prog(t, TW(3, "अमेरिकी", d=-0.2), 0.6)
    a_n = max(a_n, prog(t, 0.0, 0.8) * 0.0 + (1 if t > 0.6 else prog(t, 0.0, 0.6)))   # NPR present from the open
    # fixed bar NPR-INR
    kb = prog(t, TW(2, "Exchange", d=-0.1), 0.9)
    if kb > 0:
        x0, x1 = npr[0] + 98, inr[0] - 98
        ctx.set_line_width(10); rgba(ctx, GOLD, 0.9 * kb)
        ctx.move_to(x0, npr[1]); ctx.line_to(lerp(x0, x1, kb), npr[1]); ctx.stroke()
        icon(ctx, "lock", CX, npr[1] - 4, 64 * ease_out_back(clamp(prog(t, TW(2, "स्थिर"), 0.5))), GOLD_L, kb)
        slide_text(ctx, t, TW(2, "स्थिर"), "स्थिर Exchange Rate", CX, npr[1] + 70, 34, "deva_s", GOLD_L)
        slide_text(ctx, t, TW(2, "स्थिर", d=0.3), "₹1 = रु 1.60", CX, npr[1] + 116, 28, "deva_m", GREY)
    # floating link USD-NPR
    kw = prog(t, TW(3, "डलरसँगको", d=-0.1), 1.0)
    if kw > 0:
        pts = []
        amp = 10 + 14 * prog(t, TW(3, "परिवर्तन"), 0.6)
        for i in range(61):
            u = i / 60 * kw
            x = lerp(usd[0] - 70, npr[0] + 60, u); y = lerp(usd[1] + 50, npr[1] - 80, u)
            off = amp * math.sin(u * 18 - t * 5.5) * math.sin(u * math.pi)
            pts.append((x + off * 0.7, y + off * 0.7))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_line_width(4); rgba(ctx, INDIA, 0.85 * kw); ctx.stroke()
        a = prog(t, TW(3, "परिवर्तन"), 0.5)
        draw_text(ctx, "परिवर्तन भइरहन्छ", CX - 330, 300, 32, "deva_s", INDIA, a)
        for i, dy in enumerate((-1, 1)):
            arrow(ctx, [(CX - 520, 300 + dy * 8), (CX - 520, 300 + dy * 44)], a, INDIA, 4, a, head=14)
    coin(ctx, *npr, 92, "रु", NEPAL, a_n, "NPR", "नेपाली रुपैयाँ", glow=0.6)
    coin(ctx, *inr, 92, "₹", INDIA, a_i, "INR", "भारतीय रुपैयाँ", glow=0.6)
    coin(ctx, *usd, 84, "$", GOLD, a_u, None, None, glow=0.5)
    draw_text(ctx, "USD · अमेरिकी डलर", usd[0] + 250, usd[1], 30, "deva_m", WHITE, a_u, anchor="l")
    # example cue
    a = window(t, TW(4, "उदाहरणबाट", d=-0.1), 99, 0.4, 0.3)
    pill(ctx, CX, 110, "उदाहरण", 30, alpha=a)


def scene2(ctx, t):
    """$1 USD = NPR 150, then NPR 150 / 1.6 = INR 93.75."""
    t5, t6 = SS(5), SS(6)
    # flow strip
    ys = 150
    xs = (CX - 420, CX, CX + 420)
    ka = prog(t, t5 - 0.2, 0.6)
    coin(ctx, xs[0], ys, 56, "$", GOLD, ka, None, None)
    coin(ctx, xs[1], ys, 56, "रु", NEPAL, prog(t, TW(5, "NPR", d=-0.2), 0.6))
    coin(ctx, xs[2], ys, 56, "₹", INDIA, prog(t, TW(6, "INR", d=-0.2), 0.6))
    k1, k2 = prog(t, TW(5, "150"), 0.7), prog(t, TW(6, "1.6"), 0.7)
    arrow(ctx, [(xs[0] + 70, ys), (xs[1] - 70, ys)], k1, GOLD, 4, k1, head=14)
    arrow(ctx, [(xs[1] + 70, ys), (xs[2] - 70, ys)], k2, GOLD, 4, k2, head=14)
    draw_text(ctx, "× 150", (xs[0] + xs[1]) / 2, ys - 30, 28, "lat_b", GOLD_L, k1)
    draw_text(ctx, "÷ 1.6", (xs[1] + xs[2]) / 2, ys - 30, 28, "lat_b", GOLD_L, k2)
    # equation 1
    a1 = window(t, t5 - 0.2, t6 + 0.2, 0.5, 0.5)
    if a1 > 0:
        panel(ctx, CX - 560, 300, 1120, 300, a1, glow=True)
        draw_text(ctx, "मानौँ,", CX - 470, 360, 34, "deva_m", GREY, a1, anchor="l")
        val = count(t, TW(5, "150", d=-0.3), 0, 150, 1.0) if t >= TW(5, "150", d=-0.3) else "…"
        draw_text(ctx, "$1 USD", CX - 210, 460, 76, "lat_b", WHITE, a1 * prog(t, TW(5, "USD", d=-0.3), 0.5))
        draw_text(ctx, "=", CX + 20, 460, 76, "lat_b", GOLD, a1 * prog(t, TW(5, "=", d=-0.2), 0.4))
        draw_text(ctx, f"NPR {val}", CX + 270, 460, 76, "lat_b", GOLD_L, a1 * prog(t, TW(5, "NPR", d=-0.2), 0.5), gold=True)
    # equation 2: fraction
    a2 = prog(t, t6 - 0.1, 0.5)
    if a2 > 0:
        panel(ctx, CX - 560, 280, 1120, 360, a2, glow=True)
        fx = CX - 230
        draw_text(ctx, "NPR 150", fx, 380, 68, "lat_b", WHITE, a2)
        kb = prog(t, TW(6, "/", d=-0.1), 0.5)
        ctx.set_line_width(5); rgba(ctx, GOLD, a2 * kb)
        ctx.move_to(fx - 170, 450); ctx.line_to(fx - 170 + 340 * kb, 450); ctx.stroke()
        draw_text(ctx, "1.6", fx, 520, 68, "lat_b", GOLD_L, a2 * prog(t, TW(6, "1.6", d=-0.1), 0.5))
        draw_text(ctx, "₹1 = रु 1.60 (स्थिर दर)", fx, 590, 24, "deva_m", GREY, a2 * prog(t, TW(6, "1.6", d=0.3), 0.5))
        t_eq = TW(6, "93.75", d=-0.35)
        draw_text(ctx, "=", CX + 40, 450, 76, "lat_b", GOLD, a2 * prog(t, t_eq - 0.3, 0.4))
        v = count(t, t_eq, 0, 93.75, 1.1, "{:.2f}") if t >= t_eq else "…"
        draw_text(ctx, f"INR {v}", CX + 300, 450, 76, "lat_b", GOLD_L, a2 * prog(t, t_eq - 0.3, 0.5), gold=True)


def scene3(ctx, t):
    """Cross exchange: INR weakens vs USD, NPR follows through the fixed 1.6 link."""
    usd = (CX, 200)
    t_inr_w, t_npr_w = TW(7, "कमजोर"), TW(8, "स्वतः", d=-0.2)
    di = 70 * ease_in_out(prog(t, t_inr_w, 1.0))
    dn = 70 * ease_in_out(prog(t, t_npr_w, 1.0))
    inr = (CX + 340, 470 + di)
    npr = (CX - 340, 470 + dn)
    a0 = prog(t, SS(7) - 0.3, 0.6)
    # market ring between USD and INR
    am = prog(t, TW(7, "अन्तर्राष्ट्रिय", d=-0.2), 0.7)
    if am > 0:
        icon(ctx, "globe", CX + 250, 250, 120, GOLD, am * 0.55)
        draw_text(ctx, "अन्तर्राष्ट्रिय बजार", CX + 420, 175, 30, "deva_s", GREY, am, anchor="l")
    # USD-INR market edge
    k = prog(t, TW(7, "भारतीय", d=-0.2), 0.7)
    arrow(ctx, [(usd[0] + 60, usd[1] + 60), (inr[0] - 50, inr[1] - 70)], k, INDIA, 4, k, head=0)
    # INR-NPR fixed bar
    kb = prog(t, SS(7) + 0.2, 0.8)
    ctx.set_line_width(10); rgba(ctx, GOLD, 0.85 * kb)
    ctx.move_to(npr[0] + 95, npr[1]); ctx.line_to(npr[0] + 95 + (inr[0] - npr[0] - 190) * kb, inr[1]); ctx.stroke()
    mx, my = CX, (npr[1] + inr[1]) / 2
    icon(ctx, "lock", mx, my - 2, 56, GOLD_L, kb)
    draw_text(ctx, "× 1.6 स्थिर", mx, my + 52, 28, "deva_s", GOLD_L, kb)
    # cross edge USD-NPR (derived) + title
    tc = TW(10, "Cross", d=-0.2)
    kc = prog(t, tc, 0.9)
    if kc > 0:
        ctx.set_dash([14, 10]); ctx.set_line_width(4); rgba(ctx, GOLD_L, kc)
        ctx.move_to(usd[0] - 60, usd[1] + 60); ctx.line_to(lerp(usd[0] - 60, npr[0] + 50, kc), lerp(usd[1] + 60, npr[1] - 70, kc))
        ctx.stroke(); ctx.set_dash([])
        draw_text(ctx, "CROSS EXCHANGE RATE", CX, 92, 52, "lat_b", GOLD_L, kc, gold=True)
        draw_text(ctx, "USD/NPR = USD/INR × 1.6", CX - 420, 300, 28, "lat_m", WHITE, prog(t, tc + 0.6, 0.6))
    coin(ctx, *usd, 78, "$", GOLD, a0, None, None)
    coin(ctx, *inr, 86, "₹", INDIA, a0, "INR", None)
    coin(ctx, *npr, 86, "रु", NEPAL, a0, "NPR", None, glow=0.8 * prog(t, TW(9, "Affected", d=-0.3), 0.5))
    # weakening markers
    a = prog(t, t_inr_w, 0.5)
    chevron(ctx, inr[0] + 150, inr[1] - 20, 22, "down", DOWN, a); chevron(ctx, inr[0] + 150, inr[1] + 12, 22, "down", DOWN, a * 0.6)
    draw_text(ctx, "कमजोर", inr[0] + 130, inr[1] + 70, 30, "deva_s", DOWN, a, anchor="l")
    a = prog(t, t_npr_w, 0.5)
    chevron(ctx, npr[0] - 150, npr[1] - 20, 22, "down", DOWN, a); chevron(ctx, npr[0] - 150, npr[1] + 12, 22, "down", DOWN, a * 0.6)
    draw_text(ctx, "स्वतः कमजोर", npr[0] - 125, npr[1] + 70, 30, "deva_s", DOWN, a, anchor="r")
    ta = TW(9, "Affected", d=-0.3)
    pulse_ring(ctx, *npr, 96, t, ta, NEPAL, prog(t, ta, 0.3) * (1 - prog(t, tc, 0.5)))
    draw_text(ctx, "Affected", npr[0], npr[1] - 128, 34, "lat_b", NEPAL, prog(t, ta, 0.5) * (1 - prog(t, tc, 0.4)))


def scene4(ctx, t):
    """Imported in dollars -> prices rise; INR fluctuation shares the blame."""
    t0 = SS(11)
    a = prog(t, TW(11, "महँगीमा", d=-0.3), 0.6)
    pill(ctx, CX, 110, "महँगी", 40, alpha=a)
    up_arrow(ctx, CX + 110, 110, 50, prog(t, TW(11, "महँगीमा"), 0.6), DOWN, a)
    cards = [(CX - 330, "पेट्रोलियम पदार्थ", "barrel", TW(12, "पेट्रोलियम", d=-0.2)),
             (CX + 330, "इलेक्ट्रोनिक्स", "phone", TW(12, "इलेक्ट्रोनिक्स", d=-0.2))]
    t_rise = TW(12, "बढ्नुमा", d=-0.2)
    for x, label, ic, ta in cards:
        k = prog(t, ta, 0.6)
        if k <= 0:
            continue
        y = 250 + (1 - ease_out(k)) * 40
        panel(ctx, x - 230, y, 460, 330, k)
        if ic == "barrel":
            extra_icon(ctx, "barrel", x - 110, y + 130, 120, GOLD_L, k)
        else:
            icon(ctx, ic, x - 110, y + 130, 120, GOLD_L, k)
        draw_text(ctx, label, x, y + 280, 34, "deva_s", WHITE, k)
        badge(ctx, x - 190, y + 40, 24, "$", k * prog(t, TW(12, "डलरमा", d=-0.2), 0.5))
        # rising price bar
        kr = ease_in_out(prog(t, t_rise, 1.4))
        bh = 60 + 120 * kr
        rrect(ctx, x + 60, y + 230 - bh, 70, bh, 8); rgba(ctx, mix(GOLD, DOWN, kr), 0.9 * k); ctx.fill()
        up_arrow(ctx, x + 175, y + 150, 90, kr, DOWN, k)
    # fluctuation line
    tf = TW(13, "Fluctuation", d=-0.4)
    kf = prog(t, tf, 1.0)
    if kf > 0:
        x0, x1, yb = CX - 200, CX + 200, 700
        ctx.move_to(x0, yb)
        n = int(80 * kf)
        for i in range(n + 1):
            u = i / 80
            ctx.line_to(lerp(x0, x1, u), yb + 22 * math.sin(u * 14 + t * 2.2) * math.sin(u * 3.1 + 0.4))
        ctx.set_line_width(4); rgba(ctx, INDIA, kf); ctx.stroke()
        draw_text(ctx, "₹ Fluctuation", CX, 645, 32, "lat_b", INDIA, kf)
        kk = prog(t, TW(13, "जिम्मेवार", d=-0.2), 0.6)
        arrow(ctx, [(CX - 210, 680), (CX - 330, 600)], kk, INDIA, 3, kk, head=12)
        arrow(ctx, [(CX + 210, 680), (CX + 330, 600)], kk, INDIA, 3, kk, head=12)


TRI = [(CX, 190), (CX - 400, 610), (CX + 400, 610)]
TRI_EN = ["Fixed Exchange Rate", "Independent Monetary Policy", "Free Capital Movement"]
TRI_NE = ["स्थिर विनिमय दर", "स्वतन्त्र मौद्रिक नीति", "पुँजीको स्वतन्त्र आवागमन"]


def scene5(ctx, t):
    """Impossible Trinity, then Nepal's choice and the NRB/RBI link."""
    t_sh = TW(20, "जसका", d=-0.3)
    sh = ease_in_out(prog(t, t_sh, 1.0))           # shrink triangle to the top to make room for banks
    s = 1 - 0.45 * sh
    ctx.save()
    ctx.translate(CX, 400 - 165 * sh); ctx.scale(s, s); ctx.translate(-CX, -400)
    ke = prog(t, TW(15, "भन्छ", d=-0.2), 1.6)
    for i in range(3):
        a, b = TRI[i], TRI[(i + 1) % 3]
        k = clamp(ke * 3 - i)
        if k > 0:
            ctx.move_to(*a); ctx.line_to(lerp(a[0], b[0], k), lerp(a[1], b[1], k))
            ctx.set_line_width(3); rgba(ctx, GOLD, 0.6); ctx.stroke()
    t_title = TW(14, "Impossible", d=-0.3)
    kt = prog(t, t_title, 0.7)
    draw_text(ctx, "IMPOSSIBLE", CX, 430, 46, "lat_b", GOLD_L, kt * (1 - sh * 0.3), gold=True)
    draw_text(ctx, "TRINITY", CX, 485, 46, "lat_b", GOLD_L, kt * (1 - sh * 0.3), gold=True)
    draw_text(ctx, "Trilemma", CX, 535, 28, "lat_m", GREY, prog(t, TW(14, "Trilemma", d=-0.3), 0.6) * (1 - sh))
    vt = [SS(16) - 0.1, SS(17) - 0.1, SS(18) - 0.1]
    t_all = TW(15, "तीनवटा", d=-0.2)
    nepal = prog(t, SS(19) - 0.2, 0.6)
    for i, (x, y) in enumerate(TRI):
        kv = prog(t, vt[i], 0.6)
        kd = prog(t, t_all, 0.4)
        on = max(kv, kd * 0.55)
        if on <= 0:
            continue
        lit = 1.0
        if nepal > 0 and i == 1:
            lit = 1 - 0.6 * prog(t, TW(20, "पाउँदैन", d=-0.4), 0.6)
        badge(ctx, x, y, 46, str(i + 1), on * lit)
        if i == 0 and nepal > 0:
            pulse_ring(ctx, x, y, 50, t, SS(19), GOLD, nepal)
        ly = y - 90 if i == 0 else y + 92
        draw_text(ctx, TRI_EN[i], x, ly, 36, "lat_b", WHITE, kv * lit, maxw=520)
        draw_text(ctx, TRI_NE[i], x, ly + (44 if i else -44), 28, "deva_m", GREY, kv * lit * (1 - sh))
    kx = prog(t, TW(15, "सक्दैन", d=-0.3), 0.6) * (1 - prog(t, SS(16) - 0.4, 0.4))
    if kx > 0:
        pill(ctx, CX, 690, "एकैपटक तीनवटै", 34, alpha=kx)
        cross(ctx, CX + 210, 690, 18, kx, DOWN, kx)
    # Nepal's choice markers
    check(ctx, TRI[0][0] + 90, TRI[0][1], 22, prog(t, TW(19, "स्थिर", d=-0.2), 0.6), UP, nepal)
    draw_text(ctx, "नेपालको रोजाइ", TRI[0][0] + 150, TRI[0][1], 40, "deva_s", UP, prog(t, TW(19, "रोजेको", d=-0.3), 0.5), anchor="l")
    cross(ctx, TRI[1][0] + 70, TRI[1][1] - 60, 22, prog(t, TW(20, "पाउँदैन", d=-0.3), 0.6), DOWN, nepal)
    ctx.restore()
    # banks
    kb1 = prog(t, TW(20, "नेपाल", d=-0.2), 0.6)
    kb2 = prog(t, TW(21, "रिजर्भ", d=-0.4), 0.6)
    if kb1 > 0:
        bx1, bx2, by = CX - 330, CX + 330, 560
        panel(ctx, bx1 - 200, by - 130, 400, 270, kb1)
        extra_icon(ctx, "bank", bx1, by - 30, 130, GOLD_L, kb1)
        draw_text(ctx, "नेपाल राष्ट्र बैंक", bx1, by + 90, 34, "deva_s", WHITE, kb1)
        if kb2 > 0:
            panel(ctx, bx2 - 200, by - 130, 400, 270, kb2)
            extra_icon(ctx, "bank", bx2, by - 30, 130, INDIA, kb2)
            draw_text(ctx, "भारतीय रिजर्भ बैंक", bx2, by + 90, 34, "deva_s", WHITE, kb2)
            kf = prog(t, TW(21, "पछ्याउनुपर्ने", d=-0.4), 0.8)
            arrow(ctx, [(bx2 - 210, by), (bx1 + 210, by)], kf, GOLD, 5, kf, head=20)
            draw_text(ctx, "नीति पछ्याउनुपर्ने", CX, by - 40, 30, "deva_s", GOLD_L, kf)
        draw_text(ctx, "मौद्रिक निर्णय", bx1, by - 165, 28, "deva_m", GREY, kb1 * (1 - kb2))


def scene6(ctx, t):
    """Hypothetical NPR 1 = INR 1: 1.60 -> 1.00, NPR +60 %, currency appreciation."""
    a = prog(t, SS(22) + 0.3, 0.6)
    pill(ctx, CX, 100, "HYPOTHETICAL · काल्पनिक अवस्था", 28, font="deva_s", color=INDIA, border=INDIA, alpha=a)
    t_eq = TW(22, "NPR", d=-0.3)
    k = prog(t, t_eq, 0.8)
    mv = ease_in_out(prog(t, SS(23) - 0.3, 0.8))
    y_eq = 300 - 120 * mv
    sz = int(110 - 40 * mv)
    draw_text(ctx, "NPR 1 = INR 1", CX, y_eq, sz, "lat_b", GOLD_L, k, gold=True)
    # rate bars 1.60 -> 1.00
    if mv > 0:
        t1, t2 = TW(23, "160", d=-0.3), TW(23, "100", d=-0.3)
        kb = prog(t, t1, 0.8)
        x0, y0 = CX - 520, 290
        draw_text(ctx, "₹1 =", x0, y0 + 60, 44, "lat_b", WHITE, kb, anchor="l")
        val = 1.60 - 0.60 * ease_in_out(prog(t, t2, 1.2))
        bw = 600 * val / 1.6
        rrect(ctx, x0 + 150, y0 + 30, bw * kb, 60, 12); rgba(ctx, mix(NEPAL, GOLD, 1 - val + 0.6), 0.9 * kb); ctx.fill()
        draw_text(ctx, f"रु {val:.2f}", x0 + 170 + bw * kb, y0 + 60, 44, "lat_b", GOLD_L, kb, anchor="l")
        k2 = prog(t, t2, 0.6)
        draw_text(ctx, "160 पैसा", CX - 60, y0 + 150, 36, "deva_s", GREY, k2, anchor="r")
        arrow(ctx, [(CX - 40, y0 + 150), (CX + 40, y0 + 150)], k2, GREY, 3, k2, head=12)
        draw_text(ctx, "100 पैसा", CX + 60, y0 + 150, 36, "deva_s", GREY, k2, anchor="l")
        draw_text(ctx, "1.60", CX - 70, y0 + 215, 52, "lat_b", GOLD, k2, anchor="r")
        arrow(ctx, [(CX - 45, y0 + 215), (CX + 45, y0 + 215)], k2, GOLD, 5, k2, head=16)
        draw_text(ctx, "1.00", CX + 70, y0 + 215, 52, "lat_b", GOLD, k2, anchor="l")
    # +60 %
    t60 = TW(24, "60%", d=-0.4)
    k6 = prog(t, t60, 0.6)
    if k6 > 0:
        fade = 1 - prog(t, TW(25, "Currency", d=-0.5), 0.4)
        coin(ctx, CX - 330, 640 - 30 * ease_out(k6), 70, "रु", NEPAL, k6 * fade, None, None, glow=0.8)
        draw_text(ctx, count(t, t60, 0, 60, 1.0) + "%", CX - 120, 640, 80, "lat_b", UP, k6 * fade, anchor="l")
        up_arrow(ctx, CX + 120, 630, 90, k6, UP, k6 * fade, 10)
        draw_text(ctx, "मूल्य", CX + 240, 640, 34, "deva_s", WHITE, k6 * fade, anchor="l")
    tc = TW(25, "Currency", d=-0.3)
    kc = prog(t, tc, 0.7)
    if kc > 0:
        panel(ctx, CX - 470, 575, 940, 140, kc, glow=True)
        draw_text(ctx, "CURRENCY APPRECIATION", CX, 645, 54, "lat_b", GOLD_L, kc, gold=True)


def effect_tabs(ctx, t, cur, alpha):
    labels = ["पहिलो असर", "दोस्रो असर", "तेस्रो असर"]
    for i, lab in enumerate(labels):
        x = CX + (i - 1) * 300
        on = i == cur
        pill(ctx, x, 95, lab, 28, color=GOLD_L if on else DIM, border=GOLD if on else DIM,
             fill=PANEL2 if on else PANEL, alpha=alpha * (1 if on else 0.6))


def truck_move(ctx, t, t0, x0, x1, y, alpha, flip=False):
    k = ease_in_out(prog(t, t0, 1.6))
    x = lerp(x0, x1, k)
    ctx.save(); ctx.translate(x, y)
    if flip:
        ctx.scale(-1, 1)
    icon(ctx, "truck", 0, 0, 110, GOLD_L, alpha)
    ctx.restore()


def scene7(ctx, t):
    """Three consequences: cheaper imports, costlier exports, smaller remittance."""
    e2, e3 = SS(29) - 0.3, SS(34) - 0.3     # effect 2 starts at "यसको दोस्रो" (seg 30 is 'दोस्रो' header)
    e2 = SS(30) - 0.3
    cur = 0 if t < e2 else (1 if t < e3 else 2)
    effect_tabs(ctx, t, cur, prog(t, SS(26) - 0.2, 0.5))
    npx, inx, yy = CX - 450, CX + 450, 350
    if cur == 0:
        a = window(t, SS(26) - 0.3, e2 + 0.2, 0.5, 0.4)
        sc = prog(t, SS(29) - 0.2, 0.6)        # balance scale takes over
        a1 = a * (1 - sc)
        node(ctx, inx, yy, "भारत", None, a1, INDIA, ic="globe")
        node(ctx, npx, yy, "नेपाल", None, a1, NEPAL, ic="home")
        truck_move(ctx, t, TW(26, "भारतबाट", d=-0.3), inx - 120, npx + 140, yy - 10, a1, flip=True)
        draw_text(ctx, "आयात सस्तो", CX, yy - 110, 34, "deva_s", UP, a1 * prog(t, TW(26, "सस्तो", d=-0.3), 0.5))
        t160, t100 = TW(27, "160", d=-0.3), TW(27, "100", d=-0.3)
        price_tag(ctx, CX - 170, 560, "रु 160", a1 * prog(t, t160, 0.5))
        kx = prog(t, t100 - 0.2, 0.4)
        if kx > 0:
            ctx.set_line_width(6); rgba(ctx, DOWN, a1 * kx)
            ctx.move_to(CX - 260, 560); ctx.line_to(CX - 260 + 190 * kx, 560); ctx.stroke()
        arrow(ctx, [(CX - 30, 560), (CX + 80, 560)], prog(t, t100, 0.5), GOLD, 4, a1, head=14)
        price_tag(ctx, CX + 210, 560, "रु 100", a1 * prog(t, t100, 0.5), UP)
        kh = prog(t, TW(28, "खुसीको", d=-0.3), 0.5)
        icon(ctx, "person", CX + 470, 560, 100, GOLD_L, a1 * kh)
        check(ctx, CX + 560, 520, 20, kh, UP, a1)
        draw_text(ctx, "उपभोक्ता", CX + 470, 650, 30, "deva_s", WHITE, a1 * kh)
        if sc > 0:
            ang = -0.18 * ease_in_out(prog(t, TW(29, "घाटा", d=-0.4), 1.0))
            icon(ctx, "scale", CX, 360, 200, GOLD_L, a * sc)
            draw_text(ctx, "फाइदा", CX - 220, 360 + 260 * ang, 40, "deva_s", UP, a * prog(t, TW(29, "फाइदा", d=-0.3), 0.5))
            draw_text(ctx, "घाटा", CX + 220, 360 - 260 * ang, 40, "deva_s", DOWN, a * prog(t, TW(29, "घाटा", d=-0.3), 0.5))
    elif cur == 1:
        a = window(t, e2, e3 + 0.2, 0.4, 0.4)
        kh = prog(t, SS(30) - 0.2, 0.5)
        draw_text(ctx, "गम्भीर", CX, 170, 40, "deva_s", DOWN, a * kh * (1 - prog(t, SS(31), 0.4)))
        node(ctx, npx, yy, "नेपाल", None, a, NEPAL, ic_extra="factory")
        node(ctx, inx, yy, "भारत", None, a, INDIA, ic="globe")
        truck_move(ctx, t, TW(31, "निर्यात", d=-0.3), npx + 140, inx - 140, yy - 10, a)
        km = prog(t, TW(31, "महँगो", d=-0.3), 0.5)
        price_tag(ctx, CX, 520, "महँगो", a * km, DOWN, size=34)
        up_arrow(ctx, CX + 150, 520, 70, km, DOWN, a)
        kb = prog(t, TW(32, "छाड्न", d=-0.3), 0.5)
        icon(ctx, "person", inx, 560, 100, GOLD_L, a * prog(t, TW(32, "ग्राहकले", d=-0.3), 0.5))
        cross(ctx, inx + 70, 520, 18, kb, DOWN, a)
        draw_text(ctx, "भारतीय ग्राहक", inx, 650, 30, "deva_s", WHITE, a * prog(t, TW(32, "ग्राहकले", d=-0.3), 0.5))
        kd = prog(t, TW(33, "धराशायी", d=-0.4), 1.2)
        if prog(t, SS(33) - 0.2, 0.5) > 0:
            ka = prog(t, SS(33) - 0.2, 0.5)
            x0, y0 = npx - 140, 520
            pts = [(x0 + i * 40, y0 + 60 - 20 * math.sin(i * 0.9) - (i * 6 if i < 4 else (24 - (i - 4) * 28 * kd))) for i in range(8)]
            gfx.polyline_progress(ctx, pts, ka)
            ctx.set_line_width(5); rgba(ctx, mix(GOLD, DOWN, kd), a * ka); ctx.stroke()
            draw_text(ctx, "उद्योगधन्दा र निर्यात", npx, 660, 30, "deva_s", WHITE, a * ka)
            draw_text(ctx, "धराशायी", npx + 190, 590, 36, "deva_s", DOWN, a * prog(t, TW(33, "धराशायी", d=-0.3), 0.5), anchor="l")
    else:
        a = window(t, e3, 1e9, 0.4, 0.4)
        node(ctx, inx, yy, "भारतमा काम", None, a, INDIA, ic="worker")
        node(ctx, npx, yy, "घर", None, a, NEPAL, ic="family")
        km = prog(t, TW(35, "पठाउँदा", d=-0.6), 1.2)
        arrow(ctx, [(inx - 100, yy), (npx + 100, yy)], km, GOLD, 5, a, head=20)
        draw_text(ctx, "₹1000", CX, yy - 40, 52, "lat_b", INDIA, a * prog(t, TW(35, "1000", d=-0.3), 0.5))
        t_old, t_new = TW(35, "1600", d=-0.3), TW(35, "1000", n=2, d=-0.3)
        kp = prog(t, t_old, 0.5)
        draw_text(ctx, "पहिले", CX - 250, 520, 32, "deva_s", GREY, a * kp)
        draw_text(ctx, "रु 1600", CX - 250, 580, 56, "lat_b", GOLD_L, a * kp)
        kn = prog(t, t_new, 0.5)
        if kn > 0:
            ctx.set_line_width(6); rgba(ctx, DOWN, a * kn)
            ctx.move_to(CX - 360, 580); ctx.line_to(CX - 360 + 220 * kn, 580); ctx.stroke()
        draw_text(ctx, "अब", CX + 250, 520, 32, "deva_s", GREY, a * kn)
        draw_text(ctx, "रु 1000", CX + 250, 580, 56, "lat_b", DOWN, a * kn)
        arrow(ctx, [(CX - 80, 580), (CX + 80, 580)], kn, GOLD, 4, a, head=14)
        kr = prog(t, TW(36, "रेमिट्यान्समा", d=-0.3), 0.6)
        draw_text(ctx, "रेमिट्यान्समा आश्रित परिवारको आम्दानी", CX, 690, 32, "deva_s", WHITE, a * kr)


def scene8(ctx, t):
    """(1.6 - 1) / 1.6 x 100% = 37.5 % (fall in remittance value), step by step."""
    t0 = TW(36, "झट्कामा", d=-0.5)
    tr = max(t0 + 1.8, TW(36, "37.5", d=-0.3))
    steps = [t0, t0 + 0.4, t0 + 0.8, t0 + 1.2, tr]
    a = prog(t, t0 - 0.2, 0.4)
    panel(ctx, CX - 640, 190, 1280, 470, a, glow=True)
    fx = CX - 300
    draw_text(ctx, "(1.6 − 1)", fx, 330, 84, "lat_b", WHITE, prog(t, steps[0], 0.4))
    kb = prog(t, steps[1], 0.4)
    ctx.set_line_width(6); rgba(ctx, GOLD, kb)
    ctx.move_to(fx - 210, 410); ctx.line_to(fx - 210 + 420 * kb, 410); ctx.stroke()
    draw_text(ctx, "1.6", fx, 490, 84, "lat_b", WHITE, prog(t, steps[1], 0.4))
    draw_text(ctx, "× 100%", fx + 330, 410, 64, "lat_b", GOLD_L, prog(t, steps[2], 0.4))
    draw_text(ctx, "= 0.6 ÷ 1.6 = 0.375", CX, 590, 36, "lat_m", GREY, prog(t, steps[3], 0.4))
    kr = prog(t, steps[4], 0.5)
    draw_text(ctx, "=", CX + 260, 410, 72, "lat_b", GOLD, kr)
    draw_text(ctx, count(t, steps[4], 0, 37.5, 0.8, "{:.1f}") + "%", CX + 320, 410, 76, "lat_b", DOWN, kr, anchor="l")
    down_arrow(ctx, CX + 600, 410, 90, kr, DOWN, kr, 10)


def scene9(ctx, t):
    """Real economic strength = production, productivity, jobs, technology."""
    # (a) currency strength != economic strength
    a = window(t, SS(37) - 0.3, SS(38) - 0.1, 0.4, 0.4)
    if a > 0:
        coin(ctx, CX - 330, 360, 100, "रु", GOLD, a * prog(t, TW(37, "मुद्रा", d=-0.3), 0.5), None, None, glow=0.5)
        draw_text(ctx, "मुद्रा बलियो", CX - 330, 520, 40, "deva_s", WHITE, a * prog(t, TW(37, "मुद्रा", d=-0.3), 0.5))
        icon(ctx, "gears", CX + 330, 350, 170, GOLD_L, a * prog(t, TW(37, "अर्थतन्त्र", d=-0.3), 0.5))
        draw_text(ctx, "अर्थतन्त्र बलियो", CX + 330, 520, 40, "deva_s", WHITE, a * prog(t, TW(37, "अर्थतन्त्र", d=-0.3), 0.5))
        draw_text(ctx, "≠", CX, 380, 150, "lat_b", DOWN, a * prog(t, TW(37, "एउटै", d=-0.3), 0.5))
    # (b) Kuwait
    a = window(t, SS(38) - 0.2, SS(40) - 0.1, 0.4, 0.4)
    if a > 0:
        kk = prog(t, TW(38, "कुवेतको", d=-0.3), 0.6)
        coin(ctx, CX, 330, 120, "KWD", GOLD, a * kk, None, None, glow=1.0, sym_size=62)
        draw_text(ctx, "कुवेती दिनार", CX, 490, 40, "deva_s", WHITE, a * kk)
        draw_text(ctx, "संसारकै महँगो मुद्रा", CX, 545, 32, "deva_m", GOLD_L, a * prog(t, TW(38, "महँगो", d=-0.3), 0.5))
        k2 = prog(t, TW(39, "अमेरिका", d=-0.3), 0.6)
        node(ctx, CX - 470, 340, "अमेरिका", None, a * k2, GOLD, ic_extra="factory", r=80)
        node(ctx, CX + 470, 340, "चीन", None, a * prog(t, TW(39, "चीनभन्दा", d=-0.3), 0.6), GOLD, ic_extra="factory", r=80)
        kq = prog(t, TW(39, "शक्तिशाली", d=-0.3), 0.6)
        draw_text(ctx, "मुद्राको मूल्य ≠ आर्थिक शक्ति", CX, 660, 40, "deva_s", GOLD_L, a * kq)
    # (c) four pillars
    a = window(t, SS(40) - 0.2, SS(41) - 0.1, 0.4, 0.4)
    if a > 0:
        kt = prog(t, TW(40, "शक्ति", d=-0.3), 0.6)
        draw_text(ctx, "वास्तविक आर्थिक शक्ति", CX, 135, 48, "deva_s", GOLD_L, a * kt)
        ctx.move_to(CX - 600, 200); ctx.line_to(CX, 170); ctx.line_to(CX + 600, 200)
        ctx.set_line_width(3); rgba(ctx, GOLD, a * kt); ctx.stroke()
        pills = [("PRODUCTION CAPACITY", "उत्पादन क्षमता", "crane", None, TW(40, "Production", d=-0.3)),
                 ("PRODUCTIVITY", "उत्पादकत्व", "gears", None, TW(40, "Productivity", d=-0.3)),
                 ("JOB CREATION", "रोजगारी सिर्जना", "worker", None, TW(40, "रोजगारी", d=-0.3)),
                 ("TECHNOLOGY", "प्रविधि", None, "chip", TW(40, "प्रविधिले", d=-0.3))]
        for i, (en, ne, ic, ie, tt) in enumerate(pills):
            k = prog(t, tt, 0.6)
            if k <= 0:
                continue
            x = CX + (i - 1.5) * 330
            y = 230 + (1 - ease_out(k)) * 40
            panel(ctx, x - 150, y, 300, 380, a * k)
            if ic:
                icon(ctx, ic, x, y + 120, 130, GOLD_L, a * k)
            else:
                extra_icon(ctx, ie, x, y + 120, 130, GOLD_L, a * k)
            draw_text(ctx, en, x, y + 260, 26, "lat_b", GOLD_L, a * k, maxw=270)
            draw_text(ctx, ne, x, y + 310, 30, "deva_s", WHITE, a * k)
        kx = prog(t, TW(40, "मूल्यले", d=-0.3), 0.5) * (1 - prog(t, TW(40, "Production", d=-0.3), 0.5))
        pill(ctx, CX, 680, "EXCHANGE RATE", 30, font="lat_b", alpha=a * kx)
        cross(ctx, CX + 170, 680, 16, kx, DOWN, a * kx)
    # (d) dependence on imports: needle to rice
    a = window(t, SS(41) - 0.2, SS(43) - 0.1, 0.4, 0.4)
    if a > 0:
        k1, k2 = prog(t, TW(41, "सियोदेखि", d=-0.3), 0.6), prog(t, TW(41, "चामलसम्मका", d=-0.3), 0.6)
        icon(ctx, "globe", CX, 220, 140, GOLD, a * 0.7 * k1)
        draw_text(ctx, "अरूकै भर", CX, 330, 34, "deva_s", GREY, a * prog(t, TW(41, "अरूकै", d=-0.3), 0.5))
        node(ctx, CX - 380, 470, "सियो", None, a * k1, GOLD, ic_extra="needle", r=80)
        node(ctx, CX + 380, 470, "चामल", None, a * k2, GOLD, ic_extra="bowl", r=80)
        arrow(ctx, [(CX - 70, 260), (CX - 320, 400)], k1, GOLD, 4, a * k1, head=16)
        arrow(ctx, [(CX + 70, 260), (CX + 320, 400)], k2, GOLD, 4, a * k2, head=16)
        kd = prog(t, TW(42, "विनिमय", d=-0.3), 0.6)
        if kd > 0:
            ang = -2.0 + 1.6 * ease_in_out(prog(t, TW(42, "परिवर्तन", d=-0.3), 1.0))
            ctx.arc(CX, 520, 70, math.pi, 2 * math.pi); ctx.set_line_width(6); rgba(ctx, GOLD, a * kd); ctx.stroke()
            ctx.move_to(CX, 520); ctx.line_to(CX + 60 * math.cos(ang), 520 + 60 * math.sin(ang)); ctx.set_line_width(5)
            rgba(ctx, GOLD_L, a * kd); ctx.stroke()
            draw_text(ctx, "विनिमय दर", CX, 580, 32, "deva_s", WHITE, a * kd)
            kn = prog(t, TW(42, "सक्दैनौँ", d=-0.4), 0.5)
            draw_text(ctx, "धनी", CX, 650, 40, "deva_s", GOLD_L, a * kn)
            cross(ctx, CX + 80, 650, 18, kn, DOWN, a * kn)
    # (e) the real question
    a = window(t, SS(43) - 0.2, SS(46) - 0.1, 0.4, 0.4)
    if a > 0:
        kq = prog(t, TW(43, "रुपैयाँलाई", d=-0.3), 0.5) * (1 - prog(t, SS(44) - 0.1, 0.5))
        draw_text(ctx, "NPR = INR ?", CX, 380, 96, "lat_b", GOLD_L, a * kq, gold=True)
        cross(ctx, CX + 330, 380, 30, prog(t, TW(43, "होइन", d=-0.3), 0.5), DOWN, a * kq)
        kg = prog(t, SS(44) - 0.1, 0.6)
        if kg > 0:
            bars = [("उत्पादन", TW(44, "उत्पादन", d=-0.3)), ("उत्पादकत्व", TW(44, "उत्पादकत्वलाई", d=-0.3))]
            for i, (lab, tt) in enumerate(bars):
                x = CX - 420 + i * 210
                hh = 80 + 200 * ease_in_out(prog(t, tt, 1.2))
                rrect(ctx, x - 60, 620 - hh, 120, hh, 10); rgba(ctx, GOLD, a * kg * 0.9); ctx.fill()
                draw_text(ctx, lab, x, 660, 30, "deva_s", WHITE, a * kg)
            up_arrow(ctx, CX - 210, 260, 100, prog(t, TW(44, "बलियो", d=-0.3), 0.6), UP, a * kg)
            # coin resting on a solid base
            kb = prog(t, SS(45) - 0.1, 0.6)
            rise = 60 * ease_in_out(prog(t, TW(45, "आधारमा", d=-0.3), 1.0))
            for i in range(3):
                rrect(ctx, CX + 200 + i * 110, 470, 70, 150, 6); rgba(ctx, PANEL2, a * kb); ctx.fill_preserve()
                ctx.set_line_width(2); rgba(ctx, GOLD, a * kb * 0.7); ctx.stroke()
            draw_text(ctx, "वास्तविक आर्थिक आधार", CX + 310, 660, 30, "deva_s", WHITE, a * prog(t, TW(45, "आधारमा", d=-0.3), 0.5))
            coin(ctx, CX + 310, 390 - rise, 70, "रु", NEPAL, a * kb, None, None, glow=0.6)
            kf = prog(t, TW(45, "कृत्रिम", d=-0.3), 0.5)
            draw_text(ctx, "कृत्रिम अंक", CX + 520, 260, 34, "deva_s", GREY, a * kf * 0.9)
            cross(ctx, CX + 650, 260, 22, prog(t, TW(45, "होइन", d=-0.3), 0.5), DOWN, a * kf)
    # (f) the question to the viewer
    a = window(t, SS(46) - 0.2, SS(47) + 0.4, 0.4, 0.5)
    if a > 0:
        k1 = prog(t, TW(46, "Exchange", d=-0.3), 0.6)
        k2 = prog(t, TW(46, "परिवर्तन", d=-0.3), 0.6)
        panel(ctx, CX - 560, 240, 480, 330, a * k1)
        draw_text(ctx, "Pegging", CX - 320, 340, 48, "lat_b", GOLD_L, a * k1)
        draw_text(ctx, "निरन्तरता", CX - 320, 430, 44, "deva_s", WHITE, a * k1)
        icon(ctx, "lock", CX - 320, 510, 60, GOLD, a * k1)
        panel(ctx, CX + 80, 240, 480, 330, a * k2)
        draw_text(ctx, "परिवर्तन", CX + 320, 380, 52, "deva_s", WHITE, a * k2)
        arrow(ctx, [(CX + 240, 480), (CX + 400, 480)], k2, GOLD, 5, a * k2, head=18)
        draw_text(ctx, "?", CX, 400, 120, "lat_b", GOLD, a * prog(t, TW(46, "आयो", d=-0.3), 0.5))
    # (g) closing composition
    a = prog(t, SS(47) + 0.2, 1.2)
    if a > 0:
        gfx.himalaya(ctx, 760, a, glow=0.8 * a)
        draw_text(ctx, "वास्तविक आर्थिक शक्ति", CX, 210, 52, "deva_s", GOLD_L, a)
        draw_text(ctx, "उत्पादन · उत्पादकत्व · रोजगारी · प्रविधि", CX, 300, 40, "deva_s", WHITE, prog(t, SS(47) + 0.8, 1.0))


SCENE_FN = {1: scene1, 2: scene2, 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7, 8: scene8, 9: scene9}
SCENE_SEGS = {1: (1, 4), 2: (5, 6), 3: (7, 10), 4: (11, 13), 5: (14, 21), 6: (22, 25), 7: (26, 36), 8: (36, 36), 9: (37, 47)}
TITLES = {s["scene_id"]: s["title"] for s in ST["scenes"]}
CHAPTER_NE = {1: "विनिमय दर", 2: "हिसाब", 3: "Cross Exchange", 4: "महँगी", 5: "Impossible Trinity",
              6: "NPR 1 = INR 1", 7: "असरहरू", 8: "प्रतिशत हिसाब", 9: "वास्तविक आर्थिक शक्ति"}


def scene_windows():
    st = {}
    for sid, (a, b) in SCENE_SEGS.items():
        st[sid] = 0.0 if sid == 1 else SS(a) - 0.35
    st[8] = TW(36, "झट्कामा", d=-0.6)
    order = sorted(st, key=st.get)
    wins = []
    for i, sid in enumerate(order):
        end = st[order[i + 1]] + 0.45 if i + 1 < len(order) else DURATION
        wins.append({"scene_id": sid, "start": round(st[sid], 3), "end": round(end, 3), "title": TITLES[sid]})
    return wins


WINS = scene_windows()


# ----------------------------------------------------------------------------- captions / HUD
def build_captions():
    caps = []
    for cid, c in CUES.items():
        if not re.search(r"[ऀ-ॿ]", c["corrected_text"]) or cid not in CUEWORDS:
            continue
        words = CUEWORDS[cid]
        caps.append({"cue": cid, "words": words, "start": words[0][1] - 0.12})
    caps.sort(key=lambda c: c["start"])
    seg_end = {}
    for k, s in NS.items():
        for cid in s["cue_ids"]:
            seg_end[cid] = max(seg_end.get(cid, 0), SE(k))
    for i, c in enumerate(caps):
        nxt = caps[i + 1]["start"] if i + 1 < len(caps) else DURATION
        c["end"] = min(nxt, max(c["words"][-1][1] + 0.9, seg_end.get(c["cue"], 0) + 0.5))
    return caps


CAPTIONS = build_captions()


def draw_captions(ctx, t):
    g = cairo.LinearGradient(0, H - 230, 0, H)
    g.add_color_stop_rgba(0, 0.09, 0.03, 0.02, 0.0)
    g.add_color_stop_rgba(1, 0.09, 0.03, 0.02, 0.78)
    ctx.rectangle(0, H - 230, W, 230); ctx.set_source(g); ctx.fill()
    for c in CAPTIONS:
        if not (c["start"] - 0.1 <= t <= c["end"] + 0.25):
            continue
        a = window(t, c["start"], c["end"], 0.15, 0.22)
        if a <= 0:
            continue
        size = 46
        ws = [w for w, _ in c["words"]]
        widths = [gfx.text_width(w, "deva_s", size) for w in ws]
        space = size * 0.3
        tot = sum(widths) + space * (len(ws) - 1)
        lines = [list(range(len(ws)))]
        if tot > W - 220:          # wrap into two balanced lines
            best, acc = 0, 0
            for i in range(len(ws)):
                acc += widths[i] + space
                if acc >= tot / 2:
                    best = i + 1; break
            lines = [list(range(best)), list(range(best, len(ws)))]
        y0 = H - 92 - (len(lines) - 1) * 31
        for li, idx in enumerate(lines):
            lw = sum(widths[i] for i in idx) + space * (len(idx) - 1)
            x = CX - lw / 2
            for i in idx:
                tw = c["words"][i][1]
                kk = prog(t, tw - 0.06, 0.18)
                cur = 1.0 if (tw <= t < (c["words"][i + 1][1] if i + 1 < len(ws) else tw + 0.5)) else 0.0
                col = mix(WHITE, GOLD_L, cur * 0.85)
                draw_text(ctx, ws[i], x, y0 + li * 62, size, "deva_s", col, a * (0.30 + 0.70 * kk), anchor="l")
                x += widths[i] + space


def draw_hud(ctx, t):
    cur = None
    for w in WINS:
        if w["start"] + 0.2 <= t:
            cur = w
    if not cur:
        return
    a = window(t, cur["start"] + 0.2, cur["end"], 0.5, 0.4) * (1 - prog(t, DURATION - 1.2, 0.8))
    if t > SS(47):
        a *= 1 - prog(t, SS(47), 0.6)
    draw_text(ctx, f"0{cur['scene_id']}", 70, 62, 28, "lat_b", GOLD, a, anchor="l", shadow=False)
    draw_text(ctx, CHAPTER_NE[cur["scene_id"]], 118, 62, 26, "deva_m", GREY, a, anchor="l", shadow=False)
    # progress hairline
    ctx.rectangle(70, 88, 220, 2); rgba(ctx, DIM, 0.5 * a); ctx.fill()
    ctx.rectangle(70, 88, 220 * t / DURATION, 2); rgba(ctx, GOLD, 0.9 * a); ctx.fill()


# ----------------------------------------------------------------------------- renderer
class Renderer:
    def __init__(self):
        self.bg = gfx.Background()
        self.surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.ctx = cairo.Context(self.surface)

    def frame(self, f):
        t = f / FPS
        ctx = self.ctx
        ctx.identity_matrix()
        warm = 1.0 if t > SS(47) else 0.0
        self.bg.draw(ctx, t, warm)
        for i, w in enumerate(WINS):
            if not (w["start"] <= t <= w["end"]):
                continue
            first, last = i == 0, i == len(WINS) - 1
            a = window(t, w["start"], w["end"], 0.001 if first else 0.45, 0.001 if last else 0.45)
            if first:
                a = prog(t, 0.0, 0.4)
            if last:
                a *= 1 - prog(t, DURATION - 0.8, 0.8)
            if a <= 0.002:
                continue
            k = (t - w["start"]) / max(0.1, w["end"] - w["start"])
            s = 1.0 + 0.022 * k                     # slow push-in
            ctx.save()
            ctx.translate(CX, H * 0.45); ctx.scale(s, s); ctx.translate(-CX, -H * 0.45)
            ctx.push_group()
            SCENE_FN[w["scene_id"]](ctx, t)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
            ctx.restore()
        self.bg.finish(ctx)
        draw_hud(ctx, t)
        draw_captions(ctx, t)
        if t > DURATION - 0.8:                       # gentle fade to black at the very end
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.02, 0.015, prog(t, DURATION - 0.8, 0.8)); ctx.fill()
        self.surface.flush()
        arr = np.ndarray((H, W, 4), np.uint8, buffer=self.surface.get_data())
        self.bg.add_grain(arr, f)
        return arr


def encode_chunk(f0, f1, path):
    r = Renderer()
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-tune", "animation",
           "-x264-params", "keyint=60:min-keyint=60:scenecut=0",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(r.frame(f).tobytes())
        if (f - f0) % 600 == 0:
            print(f"{path.name}: frame {f - f0}/{f1 - f0}", flush=True)
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"encode failed for {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    nframes = int(round(DURATION * FPS))
    if not VOICED:
        print("NOTE: voice_alignment.json missing - using planned timings", flush=True)
    if args.stills:
        out = QC / "previews"; out.mkdir(parents=True, exist_ok=True)
        r = Renderer()
        for ts in args.stills.split(","):
            f = int(round(float(ts) * FPS))
            r.frame(f)
            r.surface.write_to_png(str(out / f"still_{float(ts):06.2f}.png"))
        print("stills ->", out)
        return
    RENDERS.mkdir(exist_ok=True)
    bounds = np.linspace(0, nframes, args.workers + 1).astype(int)
    chunks = [RENDERS / f"_chunk{i}.mp4" for i in range(args.workers)]
    procs = [Process(target=encode_chunk, args=(int(bounds[i]), int(bounds[i + 1]), chunks[i])) for i in range(args.workers)]
    [p.start() for p in procs]
    [p.join() for p in procs]
    if any(p.exitcode for p in procs):
        sys.exit("render worker failed")
    lst = RENDERS / "_chunks.txt"
    lst.write_text("".join(f"file '{c.name}'\n" for c in chunks))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(RENDERS / "graphics.mp4")])
    for c in chunks:
        c.unlink()
    lst.unlink()
    print("graphics.mp4", nframes, "frames")


if __name__ == "__main__":
    main()
