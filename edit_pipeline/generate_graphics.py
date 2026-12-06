"""Stage 8: render the motion-graphics picture track -> renders/graphics.mp4

Usage:
  python3 generate_graphics.py                 # full render (parallel, 4 workers)
  python3 generate_graphics.py --stills 3,12.5  # PNG previews to qc/previews/

Every animation cue is looked up from the narration (word_timestamps.json / transcript.json),
so visuals follow the spoken words rather than hard-coded seconds.
"""
import argparse
import math
import subprocess
import sys
from multiprocessing import Process
import cairo
import numpy as np
from config import ROOT, RENDERS, QC, W, H, FPS, load_json, run, probe_duration
import gfx
from gfx import (draw_text, slide_text, prog, ease_out, ease_in_out, ease_out_back, window, lerp, clamp,
                 rgba, rrect, panel, pill, arrow, chevron, coin, banknote, icon, glow_dot, bezier_pts,
                 polyline_progress, himalaya, GOLD, GOLD_L, GOLD_D, WHITE, GREY, DIM, NEPAL, INDIA, DOWN, UP,
                 PANEL, PANEL2, NAVY0, hx)

CX = W / 2

# ----------------------------------------------------------------------------- narration cues
TR = load_json(ROOT / "transcript.json")
WT = load_json(ROOT / "word_timestamps.json")["words"]
SEG = {s["id"]: s for s in TR["segments"]}
WORDS = {}
for w in WT:
    WORDS.setdefault(w["segment"], []).append(w["start_est"])
DUR = probe_duration(ROOT / "final_audio.wav")


def S(seg):            # phrase start (VAD-snapped)
    return SEG[seg]["start"]


def E(seg):            # phrase end
    return SEG[seg]["end"]


def C(seg, i):         # estimated onset of the i-th caption word of a phrase
    return WORDS[seg][i]

# ----------------------------------------------------------------------------- scenes
def scene_hook(ctx, t):
    t_eq, t_q = S(3), S(4)
    himalaya(ctx, H + 40, alpha=0.95, glow=0.25 + 0.75 * prog(t, C(2, 0), 2.8, ease_in_out))
    # kicker pill changes with the narration
    k1 = 1 - prog(t, C(2, 0) - 0.15, 0.3)
    k2 = prog(t, C(2, 0), 0.4) * (1 - prog(t, t_eq - 0.1, 0.3))
    k3 = prog(t, t_eq + 0.2, 0.4)
    a0 = prog(t, 0.15, 0.5)
    if k1 * a0 > 0:
        pill(ctx, CX, 84, "IMAGINE · कल्पना गर्नुस्", 26, alpha=k1 * a0)
    if k2 > 0:
        pill(ctx, CX, 84, "भोलि बिहान ब्युँझिँदा…", 26, alpha=k2)
    if k3 > 0:
        pill(ctx, CX, 84, "काल्पनिक परिस्थिति · HYPOTHETICAL", 26, alpha=k3, color=WHITE)
    # coins
    glide = prog(t, t_eq, 1.15, ease_in_out)
    sep = lerp(390, 178, glide)
    bob = 6 * math.sin(t * 1.6)
    sc_in = ease_out_back(clamp((t - 0.1) / 0.7))
    lock = prog(t, t_eq + 1.05, 0.5)
    y = 440
    for side, sym, acc, lab, sub in ((-1, "Rs", NEPAL, "NEPAL", "नेपाली रुपैयाँ"), (1, "₹", INDIA, "INDIA", "भारतीय रुपैयाँ")):
        r = 118 * sc_in
        if r > 1:
            coin(ctx, CX + side * sep, y + bob * side, r, sym, acc, alpha=min(1, sc_in), glow=lock,
                 label=lab if sc_in > 0.9 else None, sub=sub if sc_in > 0.9 else None)
    # centre symbol: ? -> =
    q_a = (1 - prog(t, t_eq + 0.6, 0.3)) * prog(t, 0.5, 0.5)
    if q_a > 0:
        pulse = 1 + 0.06 * math.sin(t * 4)
        draw_text(ctx, "?", CX, y, 120, "lat_x", gold=True, alpha=q_a, scale=pulse)
    eq = ease_out_back(clamp((t - (t_eq + 0.75)) / 0.45))
    if eq > 0:
        draw_text(ctx, "=", CX, y - 6, 96, "lat_x", WHITE, alpha=min(1, eq), scale=max(eq, 0.01))
    if t_eq + 1.05 < t < t_eq + 2.2:   # flash ring on lock
        k = (t - t_eq - 1.05) / 1.15
        ctx.set_line_width(3)
        ctx.arc(CX, y, 140 + 260 * ease_out(k), 0, 2 * math.pi)
        rgba(ctx, GOLD_L, 0.6 * (1 - k))
        ctx.stroke()
    # 1 : 1 headline
    h = prog(t, t_eq + 1.0, 0.7)
    if h > 0:
        draw_text(ctx, "1 : 1", CX, 218, 150, "lat_x", gold=True, alpha=h, scale=0.86 + 0.14 * ease_out_back(h))
    sub_a = prog(t, t_eq + 1.4, 0.5) * (1 - prog(t, t_q - 0.25, 0.3))
    if sub_a > 0:
        draw_text(ctx, "Rs 1 (Nepal)  =  ₹1 (India)", CX, 720, 50, "lat", WHITE, alpha=sub_a)
    qa = prog(t, t_q - 0.05, 0.5)
    if qa > 0:
        draw_text(ctx, "के होला?", CX, 722 + (1 - qa) * 20, 92, "deva_x", gold=True, alpha=qa,
                  scale=0.9 + 0.1 * ease_out_back(qa))


def scene_imports(ctx, t):
    a = prog(t, S(5), 0.5)
    pill(ctx, CX, 84, "IMPORTS FROM INDIA · भारतबाट आयात", 26, alpha=a)
    t_cheap = C(5, 7)
    cards = [(-440, "shirt", "लुगा", "Clothing", C(5, 3)), (0, "phone", "ग्याजेट", "Gadgets", C(5, 4)),
             (440, "sack", "खाद्यान्न", "Groceries", C(5, 6))]
    count = prog(t, t_cheap, 0.95, ease_in_out)
    for dx, ic, ne, en, t0 in cards:
        k = prog(t, t0 - 0.05, 0.6)
        if k <= 0:
            continue
        x, y = CX + dx, 450 + (1 - k) * 30
        panel(ctx, x - 190, y - 215, 380, 430, alpha=k, glow=count > 0.99)
        icon(ctx, ic, x, y - 110, 118, GOLD_L, alpha=k)
        draw_text(ctx, ne, x, y + 8, 48, "deva_x", WHITE, alpha=k)
        draw_text(ctx, en, x, y + 52, 24, "lat_r", GREY, alpha=k)
        ctx.move_to(x - 140, y + 86); ctx.line_to(x + 140, y + 86)
        ctx.set_line_width(1); rgba(ctx, GOLD, 0.35 * k); ctx.stroke()
        if count <= 0:
            draw_text(ctx, "Rs 160", x, y + 140, 54, "lat_b", WHITE, alpha=k)
        else:
            val = round(lerp(160, 100, count))
            sw = gfx.text_width("Rs 160", "lat", 28)
            draw_text(ctx, "Rs 160", x, y + 112, 28, "lat", GREY, alpha=k)
            ctx.move_to(x - sw / 2 - 4, y + 113); ctx.line_to(x - sw / 2 - 4 + (sw + 8) * clamp(count * 1.5), y + 113)
            ctx.set_line_width(2.5); rgba(ctx, DOWN, k); ctx.stroke()
            draw_text(ctx, f"Rs {val}", x, y + 162, 60, "lat_x", gold=True, alpha=k)
            b = ease_out_back(clamp((t - t_cheap - 0.9) / 0.45))
            if b > 0:
                ctx.save(); ctx.translate(x + 132, y - 186); ctx.scale(b, b)
                pill(ctx, 0, 0, "-37.5%", 24, "lat_b", hx("#FFFFFF"), fill=hx("#7A2E2A"), border=DOWN, padx=14)
                ctx.restore()
    fa = prog(t, t_cheap + 0.4, 0.5)
    draw_text(ctx, "उदाहरण: भारतमा ₹100 पर्ने सामान — आज Rs 160, 1:1 मा Rs 100 (भन्सार, ढुवानी खर्च बाहेक)",
              CX, 742, 27, "deva_m", GREY, alpha=fa, maxw=W - 220)


def scene_remittance(ctx, t):
    t0 = S(6)
    a = prog(t, t0, 0.5)
    ta = C(6, 7)
    pill(ctx, CX, 84, "भारतमा काम गर्ने नेपाली", 26, alpha=a * (1 - prog(t, ta - 0.2, 0.3)))
    tt = prog(t, ta - 0.05, 0.6)
    if tt > 0:
        draw_text(ctx, "REMITTANCE", CX, 96, 78, "lat_x", gold=True, alpha=tt, scale=0.9 + 0.1 * tt)
        draw_text(ctx, "रेमिट्यान्स · विप्रेषण", CX, 158, 30, "deva_m", GREY, alpha=tt)
    IN, NP = (420, 420), (1276, 400)
    # nodes
    for (x, y), acc, ic, ne, en, td in ((IN, INDIA, "worker", "भारत", "INDIA", t0),
                                        (NP, NEPAL, "home", "नेपाल", "NEPAL", t0 + 0.35)):
        k = prog(t, td, 0.6)
        if k <= 0:
            continue
        glow_dot(ctx, x, y, 210, acc, 0.22 * k)
        ctx.arc(x, y, 112, 0, 2 * math.pi); rgba(ctx, PANEL, 0.95 * k); ctx.fill_preserve()
        ctx.set_line_width(3); rgba(ctx, acc, 0.9 * k); ctx.stroke()
        icon(ctx, ic, x, y - 6, 112, GOLD_L, alpha=k)
        draw_text(ctx, ne, x, y + 222, 44, "deva_x", WHITE, alpha=k)
        draw_text(ctx, en, x, y + 260, 22, "lat", GREY, alpha=k)
    # "lakhs" of workers: ring of small figures around the India node
    tl = C(6, 3)
    for i in range(16):
        k = prog(t, tl + i * 0.05, 0.4)
        if k <= 0:
            continue
        ang = -math.pi / 2 + i / 16 * 2 * math.pi
        icon(ctx, "person", IN[0] + math.cos(ang) * 178, IN[1] + math.sin(ang) * 168, 30, GOLD, alpha=0.75 * k, width=2.4)
    # arc + money flow
    p0, p2 = (IN[0] + 120, IN[1] - 40), (NP[0] - 122, NP[1] - 30)
    pts = bezier_pts(p0, (CX, 170), p2, 80)
    ka = prog(t, C(6, 6) - 0.1, 0.9, ease_in_out)
    arrow(ctx, pts, ka, GOLD, 4, 0.9, head=22)
    if ka >= 1:
        for i in range(7):
            u = ((t - C(6, 6) - 0.9) * 0.45 + i / 7) % 1
            idx = int(u * (len(pts) - 1))
            x, y = pts[idx]
            fade = math.sin(u * math.pi)
            glow_dot(ctx, x, y, 26, GOLD_L, 0.5 * fade)
            ctx.arc(x, y, 11, 0, 2 * math.pi); rgba(ctx, GOLD, fade); ctx.fill()
            draw_text(ctx, "₹", x, y, 15, "lat_b", NAVY0, alpha=fade, shadow=False)
    # value question panel
    kp = prog(t, C(6, 9) - 0.1, 0.55)
    if kp > 0:
        y = 742 + (1 - kp) * 24
        panel(ctx, CX - 520, y - 46, 1040, 92, alpha=kp, r=46)
        draw_text(ctx, "₹10,000", CX - 400, y, 40, "lat_x", gold=True, alpha=kp)
        arrow(ctx, [(CX - 300, y), (CX - 240, y)], kp, GOLD, 3, kp, head=14)
        draw_text(ctx, "आज Rs 16,000", CX - 92, y, 38, "deva_x", WHITE, alpha=kp)
        k2 = prog(t, C(6, 10) - 0.1, 0.5)
        ctx.move_to(CX + 60, y - 26); ctx.line_to(CX + 60, y + 26); ctx.set_line_width(1.5); rgba(ctx, GOLD, 0.4 * kp); ctx.stroke()
        draw_text(ctx, "1:1 मा Rs 10,000 ?", CX + 270, y, 38, "deva_x", DOWN, alpha=k2)


def scene_overnight(ctx, t):
    pill(ctx, CX, 70, "EXCHANGE RATE · विनिमय दर", 24, alpha=prog(t, C(7, 2) - 0.1, 0.5))
    a = prog(t, S(7), 0.6)
    tilt = math.radians(9) * prog(t, C(7, 5), 1.4, ease_in_out)
    px, py = CX, 318
    # stand
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(7); rgba(ctx, GOLD_D, a)
    ctx.move_to(px, py); ctx.line_to(px, 640); ctx.stroke()
    ctx.move_to(px - 130, 645); ctx.line_to(px + 130, 645); ctx.stroke()
    # beam
    L = 330
    ends = []
    for s in (-1, 1):
        ends.append((px + s * L * math.cos(tilt), py + s * L * math.sin(tilt)))
    ctx.set_line_width(8); rgba(ctx, GOLD, a)
    ctx.move_to(*ends[0]); ctx.line_to(*ends[1]); ctx.stroke()
    ctx.arc(px, py, 14, 0, 2 * math.pi); rgba(ctx, GOLD_L, a); ctx.fill()
    for (ex, ey), side in zip(ends, (-1, 1)):
        pan_y = ey + 170
        ctx.set_line_width(1.6); rgba(ctx, GOLD, 0.7 * a)
        ctx.move_to(ex, ey); ctx.line_to(ex - 110, pan_y); ctx.move_to(ex, ey); ctx.line_to(ex + 110, pan_y); ctx.stroke()
        ctx.move_to(ex - 125, pan_y); ctx.curve_to(ex - 90, pan_y + 40, ex + 90, pan_y + 40, ex + 125, pan_y)
        ctx.close_path(); rgba(ctx, PANEL2, a); ctx.fill_preserve(); ctx.set_line_width(2.5); rgba(ctx, GOLD, a); ctx.stroke()
        if side < 0:   # exchange-rate pan
            rate = lerp(1.60, 1.00, prog(t, C(7, 4), 1.0, ease_in_out))
            draw_text(ctx, f"₹1 = Rs {rate:.2f}", ex, pan_y - 44, 38, "lat_b", gold=True, alpha=a)
            draw_text(ctx, "विनिमय दर", ex, pan_y + 66, 36, "deva_x", WHITE, alpha=a)
            draw_text(ctx, "Exchange rate", ex, pan_y + 102, 22, "lat_r", GREY, alpha=a)
        else:          # real economy pan
            icon(ctx, "gears", ex - 50, pan_y - 46, 66, GOLD_L, a)
            icon(ctx, "chart", ex + 36, pan_y - 46, 62, GOLD_L, a)
            draw_text(ctx, "उत्पादन र उत्पादकत्व", ex, pan_y + 66, 36, "deva_x", WHITE, alpha=a)
            draw_text(ctx, "Production & productivity", ex, pan_y + 102, 22, "lat_r", GREY, alpha=a)
    q = prog(t, C(7, 7) - 0.1, 0.55)
    if q > 0:
        icon(ctx, "moon", CX - 330, 160, 64, GOLD_L, q)
        draw_text(ctx, "रातारात धनी बन्छौँ त?", CX + 30, 160 + (1 - q) * 16, 64, "deva_x", gold=True, alpha=q)
    b = prog(t, C(7, 9) - 0.05, 0.55)
    if b > 0:
        draw_text(ctx, "मुद्राको मूल्य  ≠  राष्ट्रको सम्पत्ति", CX, 785 + (1 - b) * 14, 40, "deva_x", WHITE, alpha=b)


def scene_beyond(ctx, t):
    t_but = C(9, 0)
    wa = 1 - prog(t, t_but - 0.1, 0.6, ease_in_out)          # converter widget phase
    if wa > 0:
        s = lerp(0.35, 1.0, wa)
        ctx.save(); ctx.translate(CX, 470); ctx.scale(s, s); ctx.translate(-CX, -470)
        title = "Currency Conversion"
        tk = clamp((t - C(8, 2) + 0.1) / 0.8)
        n = int(len(title) * tk)
        if n > 0:
            draw_text(ctx, title[:n], CX - gfx.text_width(title, "lat_b", 60) / 2, 258, 60, "lat_b", WHITE,
                      alpha=wa, anchor="l")
        slide_text(ctx, t, C(8, 3), "मुद्रा रूपान्तरण", CX, 326, 34, "deva_s", GREY, alpha=wa)
        ka = prog(t, S(8), 0.6) * wa
        panel(ctx, CX - 430, 380, 860, 190, alpha=ka, r=28)
        for x, sym, val, acc in ((CX - 230, "₹", 100, INDIA), (CX + 230, "Rs", 160, NEPAL)):
            rrect(ctx, x - 160, 415, 320, 120, 18); rgba(ctx, NAVY0, 0.6 * ka); ctx.fill_preserve()
            ctx.set_line_width(1.5); rgba(ctx, acc, 0.8 * ka); ctx.stroke()
            v = round(val * prog(t, S(8) + 0.4, 1.4, ease_in_out))
            draw_text(ctx, sym, x - 100, 475, 46, "lat_b", acc, alpha=ka)
            draw_text(ctx, f"{v}", x + 30, 475, 60, "lat_x", WHITE, alpha=ka)
        for dy, d in ((-16, 1), (16, -1)):
            p = [(CX - 34 * d, 475 + dy), (CX + 34 * d, 475 + dy)]
            arrow(ctx, p, 1, GOLD, 3, ka, head=12)
        ctx.restore()
    hub = prog(t, t_but + 0.25, 0.6, ease_out_back)
    if hub <= 0:
        return
    hx_, hy = CX, 470
    pill(ctx, CX, 80, "BEYOND CONVERSION · यसको पछाडि", 24, alpha=prog(t, C(9, 5) - 0.1, 0.5))
    nodes = [(-470, -220, "scroll", "आर्थिक इतिहास", "Economic history", C(9, 7)),
             (470, -220, "ship", "अन्तर्राष्ट्रिय व्यापार", "International trade", C(10, 0)),
             (470, 210, "globe", "विश्व अर्थतन्त्र", "Global economics", C(10, 3)),
             (-470, 210, "gears", "जटिल सिद्धान्त", "Complex principles", C(10, 5))]
    glow_all = prog(t, C(10, 7), 0.8)
    for dx, dy, ic, ne, en, tn in nodes:
        k = prog(t, tn - 0.35, 0.7, ease_in_out)
        if k <= 0:
            continue
        nx, ny = hx_ + dx, hy + dy
        sx = math.copysign(1, dx)
        pts = bezier_pts((hx_ + sx * 98, hy), (hx_ + dx * 0.62, hy), (nx - sx * 192, ny), 50)
        arrow(ctx, pts, k, GOLD, 2.5, 0.75, head=0)
        if k >= 1:
            u = ((t - tn) * 0.55) % 1
            x, y = pts[int(u * (len(pts) - 1))]
            glow_dot(ctx, x, y, 18, GOLD_L, 0.8)
        kn = prog(t, tn - 0.05, 0.5)
        if kn > 0:
            panel(ctx, nx - 190, ny - 58, 380, 116, alpha=kn, r=24, glow=glow_all > 0.5)
            icon(ctx, ic, nx - 130, ny, 64, GOLD_L, kn)
            draw_text(ctx, ne, nx - 80, ny - 14, 34, "deva_x", WHITE, alpha=kn, anchor="l", maxw=260)
            draw_text(ctx, en, nx - 80, ny + 26, 20, "lat_r", GREY, alpha=kn, anchor="l")
    # hub on top
    r = 96 * hub
    pulse = prog(t, C(9, 5), 1.2)
    if 0 < pulse < 1:
        ctx.arc(hx_, hy, r + 120 * pulse, 0, 2 * math.pi); ctx.set_line_width(2); rgba(ctx, GOLD_L, 0.7 * (1 - pulse)); ctx.stroke()
    glow_dot(ctx, hx_, hy, r * 2.0, GOLD, 0.35)
    ctx.arc(hx_, hy, r, 0, 2 * math.pi); rgba(ctx, PANEL, 1); ctx.fill_preserve()
    ctx.set_line_width(3); rgba(ctx, GOLD, 1); ctx.stroke()
    if hub > 0.6:
        draw_text(ctx, "₹", hx_ - 52, hy - 2, 44, "lat_b", INDIA)
        draw_text(ctx, "Rs", hx_ + 42, hy - 2, 38, "lat_b", NEPAL)
        arrow(ctx, [(hx_ - 26, hy - 9), (hx_ + 6, hy - 9)], 1, GOLD_L, 2, 1, head=8)
        arrow(ctx, [(hx_ + 6, hy + 7), (hx_ - 26, hy + 7)], 1, GOLD_L, 2, 1, head=8)
        draw_text(ctx, "Currency conversion", hx_, hy + 128, 22, "lat", GREY)


def scene_roadmap(ctx, t):
    pill(ctx, CX, 84, "WHAT WE'LL COVER", 24, "lat", alpha=prog(t, S(11), 0.5))
    slide_text(ctx, t, S(11) + 0.1, "आजको विषय, सरल भाषामा", CX, 190, 62, "deva_x", gold=True)
    cards = [(-480, "01", "विनिमय दर", "Exchange rate", "chart", C(11, 3)),
             (0, "02", "मुद्रा पेग", "Currency peg", "lock", C(11, 5)),
             (480, "03", "व्यापारिक सम्बन्ध", "Trade ties", "truck", C(11, 7))]
    kl = prog(t, C(11, 3) - 0.2, 2.4, ease_in_out)
    if kl > 0:
        ctx.move_to(CX - 700, 500); ctx.line_to(CX - 700 + 1400 * kl, 500)
        ctx.set_line_width(2); rgba(ctx, GOLD, 0.5); ctx.stroke()
    for dx, num, ne, en, ic, tc in cards:
        k = prog(t, tc - 0.1, 0.6)
        if k <= 0:
            continue
        x, y = CX + dx, 500 + (1 - k) * 30
        panel(ctx, x - 210, y - 150, 420, 300, alpha=k, r=26)
        draw_text(ctx, num, x - 150, y - 86, 64, "lat_x", gold=True, alpha=k, anchor="l")
        icon(ctx, ic, x + 130, y - 86, 70, GOLD_L, k)
        draw_text(ctx, ne, x - 150, y + 20, 44, "deva_x", WHITE, alpha=k, anchor="l", maxw=330)
        draw_text(ctx, en, x - 150, y + 72, 24, "lat_r", GREY, alpha=k, anchor="l")


def scene_rate(ctx, t):
    tB, tC = S(13), S(14)
    # A: chapter title
    aA = prog(t, S(12), 0.5) * (1 - prog(t, tB - 0.35, 0.4))
    if aA > 0:
        draw_text(ctx, "01", CX, 300, 130, "lat_x", gold=True, alpha=aA)
        slide_text(ctx, t, C(12, 2) - 0.1, "विनिमय दर", CX, 455, 92, "deva_x", WHITE, alpha=aA)
        slide_text(ctx, t, C(12, 3) - 0.1, "EXCHANGE  RATE", CX, 548, 34, "lat_b", GREY, alpha=aA)
        kl = prog(t, C(12, 3), 0.8, ease_in_out)
        ctx.move_to(CX - 200 * kl, 600); ctx.line_to(CX + 200 * kl, 600); ctx.set_line_width(2.5); rgba(ctx, GOLD, aA); ctx.stroke()
    # B: equality
    aB = prog(t, tB - 0.1, 0.4) * (1 - prog(t, tC - 0.3, 0.4))
    if aB > 0:
        sl = prog(t, tB - 0.1, 0.8)
        banknote(ctx, CX - 330 - (1 - sl) * 300, 400, 480, 250, "₹1", "INDIAN RUPEE", INDIA, alpha=aB * sl, sub="भारतीय रुपैयाँ")
        banknote(ctx, CX + 330 + (1 - sl) * 300, 400, 480, 250, "Rs 1.60", "NEPALESE RUPEE", NEPAL, alpha=aB * sl, sub="नेपाली रुपैयाँ")
        e = ease_out_back(clamp((t - tB - 0.5) / 0.45))
        if e > 0:
            draw_text(ctx, "=", CX, 394, 90, "lat_x", WHITE, alpha=aB * min(1, e), scale=max(0.01, e))
        h = prog(t, tB + 1.0, 0.6)
        draw_text(ctx, "₹1 = Rs 1.60", CX, 650, 104, "lat_x", gold=True, alpha=aB * h, scale=0.9 + 0.1 * h)
        draw_text(ctx, "स्रोत: नेपाल राष्ट्र बैंक — आधिकारिक स्थिर दर: ₹100 = Rs 160.00 (खरिद) / Rs 160.15 (बिक्री)",
                  CX, 768, 25, "deva_m", GREY, alpha=aB * prog(t, tB + 2.0, 0.6), maxw=W - 240)
    # C: worked conversion
    aC = prog(t, tC - 0.1, 0.4)
    if aC > 0:
        pill(ctx, CX, 84, "₹1 = Rs 1.60", 28, "lat_b", alpha=aC)
        kL = prog(t, C(14, 4) - 0.15, 0.6)
        banknote(ctx, CX - 390, 420 + (1 - kL) * 30, 440, 240, "₹100", "INDIAN RUPEE", INDIA, alpha=aC * kL, sub="भारतमा")
        ka = prog(t, C(14, 8) - 0.1, 0.8, ease_in_out)
        arrow(ctx, [(CX - 150, 420), (CX + 150, 420)], ka, GOLD, 5, aC, head=24)
        slide_text(ctx, t, C(14, 9) - 0.1, "× 1.60", CX, 372, 38, "lat_b", GOLD_L, alpha=aC)
        kR = prog(t, C(14, 9) - 0.1, 0.6)
        cnt = prog(t, C(14, 10), max(0.4, C(14, 12) - C(14, 10)), ease_in_out)
        done = cnt >= 1
        if kR > 0:
            if done:
                glow_dot(ctx, CX + 390, 420, 330, GOLD, 0.25 * prog(t, C(14, 12), 0.4))
            banknote(ctx, CX + 390, 420 + (1 - kR) * 30, 440, 240, f"Rs {round(160 * cnt)}" if cnt > 0 else "Rs ?",
                     "NEPALESE RUPEE", NEPAL,
                     alpha=aC * kR, sub="नेपालमा")
        slide_text(ctx, t, C(14, 13) - 0.1, "₹100 × 1.60 = Rs 160", CX, 690, 52, "lat_b", WHITE, alpha=aC)


def chain(ctx, x0, x1, y, k, alpha):
    n = 9
    for i in range(n):
        u = (i + 0.5) / n
        if u > k:
            break
        x = lerp(x0, x1, u)
        ctx.save(); ctx.translate(x, y)
        if i % 2:
            ctx.scale(1, 0.32)
        else:
            ctx.scale(1, 0.6)
        ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore()
        ctx.set_line_width(4); rgba(ctx, GOLD, alpha); ctx.stroke()


def scene_peg(ctx, t):
    t2 = C(15, 9)
    a1 = 1 - 0.85 * prog(t, t2 - 0.1, 0.6)
    a_chart = 1 - prog(t, t2 - 0.1, 0.45)
    lift = prog(t, t2 - 0.1, 0.8, ease_in_out)
    ctx.save(); ctx.translate(0, -135 * lift)
    kN = prog(t, S(15), 0.6)
    kI = prog(t, C(15, 1) - 0.1, 0.6)
    y = 330
    coin(ctx, CX - 290, y, 110, "Rs", NEPAL, alpha=kN * a1, label="NPR", sub="नेपाली रुपैयाँ")
    coin(ctx, CX + 290, y, 110, "₹", INDIA, alpha=kI * a1, label="INR", sub="भारतीय रुपैयाँ")
    chain(ctx, CX - 175, CX + 175, y, prog(t, C(15, 2) - 0.1, 1.0), a1)
    lk = ease_out_back(clamp((t - C(15, 6) + 0.1) / 0.45))
    if lk > 0:
        ctx.arc(CX, y, 52 * lk, 0, 2 * math.pi); rgba(ctx, NAVY0, a1); ctx.fill()
        icon(ctx, "lock", CX, y - 4, 74 * lk, GOLD_L, a1 * min(1, lk))
        k = clamp((t - C(15, 6) - 0.2) / 1.0)
        if 0 < k < 1:
            ctx.arc(CX, y, 60 + 200 * ease_out(k), 0, 2 * math.pi); ctx.set_line_width(2.5); rgba(ctx, GOLD_L, 0.6 * (1 - k) * a1); ctx.stroke()
    # flat-line chart
    kc = prog(t, C(15, 6) + 0.2, 1.3, ease_in_out)
    if kc > 0 and a_chart > 0:
        cy = 640
        ctx.move_to(CX - 430, cy + 46); ctx.line_to(CX + 430, cy + 46); ctx.set_line_width(1.2); rgba(ctx, GREY, 0.5 * (a1 * a_chart)); ctx.stroke()
        ctx.move_to(CX - 430, cy); ctx.line_to(CX - 430 + 860 * kc, cy); ctx.set_line_width(5); rgba(ctx, GOLD, (a1 * a_chart)); ctx.stroke()
        glow_dot(ctx, CX - 430 + 860 * kc, cy, 24, GOLD_L, (a1 * a_chart))
        draw_text(ctx, "1993", CX - 430, cy + 76, 22, "lat", GREY, alpha=(a1 * a_chart))
        draw_text(ctx, "आज", CX + 430, cy + 76, 24, "deva_s", GREY, alpha=(a1 * a_chart) * kc)
        draw_text(ctx, "1993 देखि स्थिर:  ₹1 = Rs 1.60", CX, cy - 42, 32, "deva_x", GOLD_L, alpha=(a1 * a_chart) * prog(t, C(15, 6) + 0.8, 0.5))
    ctx.restore()
    # title reveal
    pill(ctx, CX, 322, "ECONOMICS", 22, "lat_b", GREY, alpha=prog(t, C(15, 10) - 0.1, 0.5))
    kw = prog(t, C(15, 12) - 0.15, 0.8, ease_in_out)
    if kw > 0:
        tw = gfx.text_width("CURRENCY PEG", "lat_x", 124)
        ctx.save(); ctx.rectangle(CX - tw / 2 - 30, 0, (tw + 60) * kw, H); ctx.clip()
        draw_text(ctx, "CURRENCY PEG", CX, 430, 124, "lat_x", gold=True)
        ctx.restore()
        ctx.move_to(CX - tw / 2, 512); ctx.line_to(CX - tw / 2 + tw * kw, 512); ctx.set_line_width(2.5); rgba(ctx, GOLD, 0.8); ctx.stroke()
    slide_text(ctx, t, C(15, 14) - 0.1, "मुद्रा पेग · स्थिर विनिमय दर प्रणाली", CX, 568, 42, "deva_s", WHITE)


def scene_why(ctx, t):
    tB = S(17)
    shrink = prog(t, tB - 0.2, 0.7, ease_in_out)
    k = ease_out_back(clamp((t - S(16) - 0.05) / 0.6))
    if k > 0:
        y = lerp(390, 112, shrink)
        size = 160
        sc = lerp(1, 0.4, shrink) * max(0.01, k)
        draw_text(ctx, "किन?", CX - lerp(0, 230, shrink), y, size, "deva_x", gold=True, alpha=min(1, k), scale=sc)
        draw_text(ctx, "WHY?", CX, 520, 40, "lat_b", GREY, alpha=min(1, k) * (1 - shrink))
        p = prog(t, C(16, 3), 1.0)
        if 0 < p < 1 and shrink < 0.1:
            ctx.arc(CX, 390, 150 + 180 * p, 0, 2 * math.pi); ctx.set_line_width(2.5); rgba(ctx, GOLD_L, 0.6 * (1 - p)); ctx.stroke()
    slide_text(ctx, t, tB + 0.1, "भारतीय रुपैयाँसँग मात्र?", CX + 90, 112, 54, "deva_x", WHITE)
    if t < tB - 0.2:
        return
    base = prog(t, tB + 0.2, 0.6)
    tin = C(17, 5)
    ki = prog(t, tin - 0.1, 0.5)
    kd, ke = prog(t, C(18, 0) - 0.1, 0.5), prog(t, C(18, 2) - 0.1, 0.5)
    y = 450
    coin(ctx, CX - 410, y, 105, "$", hx("#7FB0D8"), alpha=base * (0.35 + 0.65 * kd), label="USD", sub="डलर")
    coin(ctx, CX + 410, y, 105, "€", hx("#8FA6E8"), alpha=base * (0.35 + 0.65 * ke), label="EUR", sub="युरो")
    coin(ctx, CX, y, 135, "₹", INDIA, alpha=base * (0.4 + 0.6 * ki), glow=ki, label="INR", sub="भारतीय रुपैयाँ")
    for x, kk in ((CX - 410, kd), (CX + 410, ke)):
        b = ease_out_back(clamp(kk))
        if b > 0:
            ctx.save(); ctx.translate(x + 82, y - 92); ctx.scale(b, b)
            ctx.arc(0, 0, 26, 0, 2 * math.pi); rgba(ctx, GOLD, 1); ctx.fill()
            draw_text(ctx, "?", 0, 0, 34, "lat_x", NAVY0, shadow=False)
            ctx.restore()


MAP_RECT = (CX - 560, 120, 1120, 690)
P = gfx.make_projection(*MAP_RECT)
NORTH = [(80.06, 29.6), (80.6, 30.2), (81.2, 30.3), (82.0, 30.1), (83.0, 29.4), (84.0, 29.0), (85.0, 28.6),
         (86.0, 28.1), (87.0, 27.95), (88.0, 27.9), (88.2, 27.4)]
_MAP_DOTS = None
IN_HI = {"दिल्ली": (77.21, 28.61), "लखनऊ": (80.95, 26.85), "गोरखपुर": (83.37, 26.76),
         "पटना": (85.14, 25.59), "वाराणसी": (82.97, 25.32), "कोलकाता": (88.36, 22.57)}


def _interp_lat(poly, lon):
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    return float(np.interp(lon, xs, ys))


def map_dots():
    global _MAP_DOTS
    if _MAP_DOTS is None:
        x0, y0, w, h = MAP_RECT
        # inverse projection via sampling a lon/lat grid
        dots = []
        for lon in np.arange(76.4, 89.3, 0.21):
            for lat in np.arange(22.1, 30.6, 0.21):
                x, y = P(lon, lat)
                if 80.06 <= lon <= 88.2 and _interp_lat(gfx.BORDER, lon) <= lat <= _interp_lat(NORTH, lon):
                    kind = "np"
                elif lat < _interp_lat(gfx.BORDER, min(max(lon, 80.06), 88.2)) or lon < 80.06 and lat < 29.4 or lon > 88.2 and lat < 26.6:
                    kind = "in"
                else:
                    continue
                dots.append((x, y, kind, lon))
        _MAP_DOTS = dots
    return _MAP_DOTS


def scene_tiesmap(ctx, t):
    t0 = S(19)
    reveal = prog(t, t0 - 0.2, 1.6, ease_in_out)
    india_boost = prog(t, S(20), 0.8)
    for x, y, kind, lon in map_dots():
        k = clamp((reveal * 15.5 - (lon - 76.4)) / 2.0)
        if k <= 0:
            continue
        if kind == "np":
            ctx.arc(x, y, 3.4, 0, 2 * math.pi); rgba(ctx, NEPAL, 0.9 * k)
        else:
            ctx.arc(x, y, 2.6, 0, 2 * math.pi); rgba(ctx, INDIA, (0.28 + 0.25 * india_boost) * k)
        ctx.fill()
    # open border dashed line
    kb = prog(t, C(19, 3) - 0.2, 1.2, ease_in_out)
    bpts = [P(*p) for p in gfx.BORDER]
    if kb > 0:
        ctx.save(); ctx.set_dash([10, 8]); ctx.set_line_width(3)
        polyline_progress(ctx, bpts, kb); rgba(ctx, GOLD_L, 0.95); ctx.stroke(); ctx.restore()
        x, y = P(80.4, 28.2)
        draw_text(ctx, "खुला सिमाना", x - 10, y + 40, 26, "deva_s", GOLD_L, alpha=kb, anchor="r")
    # labels
    if reveal > 0.5:
        a = clamp((reveal - 0.5) * 2)
        x, y = P(84.9, 29.85)
        draw_text(ctx, "नेपाल", x, y, 52, "deva_x", WHITE, alpha=a)
        x, y = P(79.3, 24.2)
        draw_text(ctx, "भारत", x, y, 62, "deva_x", INDIA, alpha=a * (0.55 + 0.45 * india_boost))
        for name, (lo, la) in gfx.CITIES_NP.items():
            x, y = P(lo, la)
            big = name == "काठमाडौं"
            ctx.arc(x, y, 7 if big else 4.5, 0, 2 * math.pi); rgba(ctx, WHITE, a); ctx.fill()
            if big:
                w_ = gfx.text_width(name, "deva_s", 26)
                rrect(ctx, x + 6, y - 50, w_ + 22, 38, 19); rgba(ctx, NAVY0, 0.85 * a); ctx.fill()
                draw_text(ctx, name, x + 17, y - 31, 26, "deva_s", WHITE, alpha=a, anchor="l")
        for name, (lo, la) in IN_HI.items():
            x, y = P(lo, la)
            ctx.arc(x, y, 5, 0, 2 * math.pi); rgba(ctx, INDIA, 0.9 * a); ctx.fill()
            draw_text(ctx, name, x + 12, y + 2, 22, "deva_m", GREY, alpha=a, anchor="l")
    # roti-beti: family arcs across the border
    kf = prog(t, C(19, 6) - 0.15, 0.6)
    ktr = prog(t, C(19, 8) - 0.15, 0.6)
    label_a = kf * (1 - prog(t, S(20) - 0.2, 0.4))
    if label_a > 0:
        txt = "रोटीबेटी · पारिवारिक सम्बन्ध" if ktr <= 0 else "रोटीबेटी + व्यापार"
        pill(ctx, CX, 74, txt, 26, alpha=label_a)
    if kf > 0:
        for i, (lo, la) in enumerate(gfx.CROSSINGS):
            xn, yn = P(lo, la + 0.55)
            xi, yi = P(lo, la - 0.6)
            pts = bezier_pts((xi, yi), (xi - 60, (yi + yn) / 2), (xn, yn), 30)
            pts2 = bezier_pts((xn, yn), (xn + 60, (yi + yn) / 2), (xi, yi), 30)
            arrow(ctx, pts, kf, NEPAL, 2.5, 0.9 * kf, head=10)
            arrow(ctx, pts2, kf, INDIA, 2.5, 0.9 * kf, head=10)
            if i == 0:
                ctx.arc(xn - 30, yn - 78, 36, 0, 2 * math.pi); rgba(ctx, NAVY0, 0.85 * kf); ctx.fill()
                icon(ctx, "family", xn - 30, yn - 78, 50, GOLD_L, kf)
    # trade flows: Indian hubs -> crossings -> Kathmandu
    if ktr > 0:
        dens = 1 + 2 * india_boost
        routes = [("दिल्ली", 0), ("लखनऊ", 0), ("गोरखपुर", 1), ("पटना", 2), ("कोलकाता", 3), ("वाराणसी", 2)]
        ktm = P(*gfx.CITIES_NP["काठमाडौं"])
        for name, ci in routes:
            a_ = P(*IN_HI[name]); b_ = P(*gfx.CROSSINGS[ci])
            pts = [a_, b_, ktm] if ci in (1, 2) else [a_, b_]
            ctx.save(); ctx.set_line_width(1.6); polyline_progress(ctx, pts, ktr); rgba(ctx, GOLD, 0.45 * ktr); ctx.stroke(); ctx.restore()
            n = int(2 * dens)
            for j in range(n):
                u = ((t - C(19, 8)) * 0.35 + j / n + ci * 0.13) % 1
                ctx.new_path()
                end = polyline_progress(ctx, pts, u)
                ctx.new_path()
                glow_dot(ctx, end[0], end[1], 12, GOLD_L, 0.9 * ktr)
    fa = prog(t, C(19, 6), 0.6) * (1 - prog(t, S(20) - 0.2, 0.4))
    draw_text(ctx, "1950 को शान्ति तथा मैत्री सन्धि · खुला सिमाना", 110, 800, 24, "deva_m", GREY, alpha=fa, anchor="l")
    draw_text(ctx, "रेखाचित्र मात्र — मापन अनुसार होइन", W - 110, 800, 20, "deva_r", DIM, alpha=reveal, anchor="r")
    # #1 trade partner badge
    b = ease_out_back(clamp((t - C(20, 3) + 0.1) / 0.55))
    if b > 0:
        bx, by = P(86.6, 24.0)
        ctx.save(); ctx.translate(bx, by); ctx.scale(b, b)
        glow_dot(ctx, 0, 0, 200, GOLD, 0.3)
        ctx.arc(0, 0, 112, 0, 2 * math.pi); rgba(ctx, PANEL, 0.97); ctx.fill_preserve()
        ctx.set_line_width(4); rgba(ctx, GOLD, 1); ctx.stroke()
        draw_text(ctx, "#1", 0, -30, 72, "lat_x", gold=True)
        draw_text(ctx, "TRADE PARTNER", 0, 28, 18, "lat_b", WHITE)
        draw_text(ctx, "व्यापारिक साझेदार", 0, 58, 22, "deva_s", GREY)
        ctx.restore()
    pa = prog(t, S(20), 0.5)
    if pa > 0:
        pill(ctx, CX, 74, "भारत: नेपालको सबैभन्दा ठूलो व्यापारिक साझेदार", 26, alpha=pa)


def scene_goods(ctx, t):
    t0 = S(21)
    pill(ctx, CX, 80, "भान्सादेखि विकाससम्म", 28, alpha=prog(t, t0, 0.5))
    a = prog(t, t0 - 0.1, 0.6)
    # road
    ry = 668
    ctx.rectangle(0, ry - 34, W, 68); rgba(ctx, hx("#0B1426"), 0.95 * a); ctx.fill()
    ctx.set_line_width(2); rgba(ctx, GOLD, 0.35 * a)
    ctx.move_to(0, ry - 34); ctx.line_to(W, ry - 34); ctx.move_to(0, ry + 34); ctx.line_to(W, ry + 34); ctx.stroke()
    ctx.save(); ctx.set_dash([28, 24], -(t * 120) % 52); ctx.set_line_width(3); rgba(ctx, GOLD_L, 0.5 * a)
    ctx.move_to(0, ry); ctx.line_to(W, ry); ctx.stroke(); ctx.restore()
    # trucks (India -> Nepal)
    for i in range(4):
        x = (i * (W + 300) / 4 + (t - t0) * 150) % (W + 300) - 150
        icon(ctx, "truck", x, ry - 4, 86, GOLD_L, a * 0.95, width=3)
    # border gate + country labels
    icon(ctx, "gate", CX, ry - 95, 120, GOLD, a)
    draw_text(ctx, "नाका", CX, ry - 175, 26, "deva_s", GREY, alpha=a)
    draw_text(ctx, "भारत", 170, ry - 92, 50, "deva_x", INDIA, alpha=a)
    draw_text(ctx, "नेपाल", W - 170, ry - 92, 50, "deva_x", NEPAL, alpha=a)
    arrow(ctx, [(300, ry - 92), (520, ry - 92)], prog(t, C(21, 6) - 0.1, 0.6), GOLD_L, 3, a, head=14)
    arrow(ctx, [(W - 520, ry - 92), (W - 300, ry - 92)], prog(t, C(21, 6) + 0.2, 0.6), GOLD_L, 3, a, head=14)
    groups = [(-370, ["pot", "cylinder", "sack"], "भान्साका सामान", "Kitchen essentials", C(21, 1)),
              (370, ["crane", "bricks", "truck"], "निर्माण सामग्री", "Development materials", C(21, 2))]
    for gx, icons, ne, en, tg in groups:
        for j, ic in enumerate(icons):
            k = prog(t, tg - 0.15 + j * 0.12, 0.5)
            if k <= 0:
                continue
            x, y = CX + gx + (j - 1) * 150, 300 + (1 - k) * 24
            panel(ctx, x - 64, y - 64, 128, 128, alpha=k, r=20)
            icon(ctx, ic, x, y, 80, GOLD_L, k)
        k = prog(t, tg + 0.2, 0.5)
        draw_text(ctx, ne, CX + gx, 410, 38, "deva_x", WHITE, alpha=k)
        draw_text(ctx, en, CX + gx, 450, 22, "lat_r", GREY, alpha=k)


def scene_pillars(ctx, t):
    tR = C(22, 6)
    sh = prog(t, tR - 0.1, 0.8, ease_in_out)
    cards = [(-440, "gate", "खुला सिमाना", "Open border", C(22, 0)), (0, "briefcase", "रोजगारी", "Employment", C(22, 2)),
             (440, "mountain", "पर्यटन", "Tourism", C(22, 4))]
    for dx, ic, ne, en, tc in cards:
        k = prog(t, tc - 0.1, 0.6)
        if k <= 0:
            continue
        s = lerp(1.0, 0.62, sh)
        cx_, cy_ = CX + dx * lerp(1, 0.75, sh), lerp(420, 210, sh) + (1 - k) * 30
        ctx.save(); ctx.translate(cx_, cy_); ctx.scale(s, s)
        panel(ctx, -180, -170, 360, 340, alpha=k, r=26)
        icon(ctx, ic, 0, -60, 120, GOLD_L, k)
        draw_text(ctx, ne, 0, 66, 46, "deva_x", WHITE, alpha=k)
        draw_text(ctx, en, 0, 114, 24, "lat_r", GREY, alpha=k)
        ctx.restore()
    if sh <= 0:
        return
    join = prog(t, C(22, 9) - 0.2, 0.9, ease_in_out)
    sep = lerp(230, 80, join)
    y = 590
    for side, acc, lab in ((-1, NEPAL, "नेपाल"), (1, INDIA, "भारत")):
        ctx.arc(CX + side * sep, y, 118, 0, 2 * math.pi)
        ctx.set_line_width(10); rgba(ctx, acc, 0.9 * sh); ctx.stroke()
        draw_text(ctx, lab, CX + side * (sep + 48), y, 40, "deva_x", WHITE, alpha=sh)
    if join > 0.8:
        g = prog(t, C(22, 10), 0.6)
        glow_dot(ctx, CX, y, 120, GOLD, 0.6 * g)
        draw_text(ctx, "अर्थतन्त्र", CX, y, 30, "deva_x", gold=True, alpha=g)
    draw_text(ctx, "Interconnected economies", CX, 768, 26, "lat", GREY, alpha=prog(t, C(22, 10), 0.6))


def scene_stability(ctx, t):
    pill(ctx, CX, 80, "STABILITY · स्थिरता", 26, alpha=prog(t, S(23), 0.5))
    x0, x1, yb = CX - 560, CX + 560, 430
    a = prog(t, S(23), 0.5)
    panel(ctx, x0 - 50, 160, x1 - x0 + 100, 470, alpha=a * 0.8, r=26)
    ctx.move_to(x0, 590); ctx.line_to(x1, 590); ctx.move_to(x0, 200); ctx.line_to(x0, 590)
    ctx.set_line_width(1.2); rgba(ctx, GREY, 0.5 * a); ctx.stroke()
    calm = prog(t, C(23, 4) - 0.1, 1.4, ease_in_out)
    draw_k = prog(t, S(23) + 0.1, 1.3, ease_in_out)
    rng = np.random.default_rng(11)
    walk = np.cumsum(rng.normal(0, 1, 90)); walk = (walk - walk.mean()) / (np.abs(walk - walk.mean()).max())
    wig = np.sin(np.linspace(0, 19, 90)) * 0.35
    pts = [(lerp(x0, x1, i / 89), yb - (walk[i] + wig[i]) * 120 * (1 - calm)) for i in range(90)]
    col = gfx.mix(DOWN, GOLD, calm)
    ctx.save(); ctx.set_line_width(5); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    end = polyline_progress(ctx, pts, draw_k); rgba(ctx, col, a); ctx.stroke(); ctx.restore()
    glow_dot(ctx, end[0], end[1], 22, GOLD_L, a * draw_k)
    draw_text(ctx, "अस्थिर विनिमय दर", x0 + 10, 222, 32, "deva_x", DOWN, alpha=a * (1 - calm), anchor="l")
    draw_text(ctx, "स्थिर विनिमय दर  ·  ₹1 = Rs 1.60", x0 + 10, 222, 32, "deva_x", GOLD_L, alpha=a * calm, anchor="l")
    for x, word, tw in ((CX - 250, "अनिश्चितता", C(23, 8)), (CX + 250, "जोखिम", C(23, 10))):
        b = ease_out_back(clamp((t - tw + 0.1) / 0.5))
        if b <= 0:
            continue
        ctx.save(); ctx.translate(x, 735); ctx.scale(b, b)
        w = gfx.text_width(word, "deva_x", 40) + 110
        rrect(ctx, -w / 2, -38, w, 76, 38); rgba(ctx, PANEL2, 0.95); ctx.fill_preserve()
        ctx.set_line_width(1.6); rgba(ctx, UP, 0.8); ctx.stroke()
        chevron(ctx, -w / 2 + 40, 0, 22, "down", UP, 1, 5)
        draw_text(ctx, word, 22, 0, 40, "deva_x", WHITE)
        ctx.restore()


def scene_closing(ctx, t):
    t0 = S(24)
    himalaya(ctx, H + 40, alpha=1, glow=0.4 + 0.6 * prog(t, t0 - 0.2, 2.0, ease_in_out))
    k = prog(t, t0 - 0.15, 0.6)
    y = 300
    coin(ctx, CX - 125, y, 74, "Rs", NEPAL, alpha=k, glow=0.6)
    coin(ctx, CX + 125, y, 74, "₹", INDIA, alpha=k, glow=0.6)
    if k > 0:
        ctx.arc(CX, y, 36, 0, 2 * math.pi); rgba(ctx, NAVY0, k); ctx.fill()
        icon(ctx, "lock", CX, y - 2, 50, GOLD_L, k)
    slide_text(ctx, t, C(24, 1) - 0.2, "स्थिरता, सहज कारोबार", CX, 500, 80, "deva_x", gold=True)
    slide_text(ctx, t, C(24, 2) - 0.1, "Stability that keeps trade moving", CX, 584, 32, "lat", WHITE)
    slide_text(ctx, t, C(24, 2) + 0.2, "₹1 = Rs 1.60", CX, 650, 30, "lat_b", GOLD_L)


DRAW = {"hook": scene_hook, "imports": scene_imports, "remittance": scene_remittance, "overnight": scene_overnight,
        "beyond": scene_beyond, "roadmap": scene_roadmap, "rate": scene_rate, "peg": scene_peg, "why": scene_why,
        "tiesmap": scene_tiesmap, "goods": scene_goods, "pillars": scene_pillars, "stability": scene_stability,
        "closing": scene_closing}

# ----------------------------------------------------------------------------- windows / captions / HUD
def scene_windows():
    tl = load_json(ROOT / "timeline.json")["scenes"]
    wins = []
    for sc in tl:
        if wins and wins[-1]["draw"] == sc["draw"]:
            wins[-1]["end"] = sc["end"]          # merge consecutive scenes sharing one layer (map)
        else:
            wins.append({"draw": sc["draw"], "start": sc["start"], "end": sc["end"], "id": sc["id"]})
    return wins


NO_BREAK_AFTER = {"Exchange", "Currency", "एउटा", "र", "वा", "को"}


def build_captions(min_dur=0.9, max_chars=50):
    """Phrase-chunked captions: split at punctuation / ~5 words, never orphan a word, never split
    'Exchange Rate'-style pairs, enforce a minimum on-screen time and no overlaps."""
    by_seg = {}
    for w in WT:
        by_seg.setdefault(w["segment"], []).append(w)
    segs = TR["segments"]
    caps = []
    for i, s in enumerate(segs):
        if "note" in s:                # formula segments: the visual shows the formula itself
            continue
        words = by_seg[s["id"]]
        chunks, cur = [], []
        for wi, w in enumerate(words):
            cur.append(w)
            txt = " ".join(x["word"] for x in cur)
            remaining = len(words) - wi - 1
            if remaining == 0 or w["word"] in NO_BREAK_AFTER:
                continue
            punct = w["word"][-1] in ",।?"
            if (punct and len(cur) > 1) or ((len(cur) >= 5 or len(txt) > 30) and remaining > 1):
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
        nxt_start = segs[i + 1]["start"] if i + 1 < len(segs) else DUR
        seg_end = min(s["end"] + 0.35, nxt_start)
        items = []
        for j, ch in enumerate(chunks):
            st = s["start"] if j == 0 else max(s["start"], ch[0]["start_est"])
            items.append([st, None, ch])
        for j in range(len(items)):
            items[j][1] = items[j + 1][0] if j + 1 < len(items) else seg_end
        # merge too-short chunks into a neighbour
        changed = True
        while changed and len(items) > 1:
            changed = False
            for j, (st, en, ch) in enumerate(items):
                if en - st >= min_dur:
                    continue
                k = j + 1 if j + 1 < len(items) else j - 1
                lo, hi = min(j, k), max(j, k)
                merged = items[lo][2] + items[hi][2]
                if len(" ".join(x["word"] for x in merged)) > max_chars:
                    continue
                items[lo:hi + 1] = [[items[lo][0], items[hi][1], merged]]
                changed = True
                break
        for st, en, ch in items:
            if caps and st < caps[-1][1]:
                st = caps[-1][1]
            caps.append((st, max(en, st + 0.4), " ".join(x["word"] for x in ch)))
    return caps


CAPTIONS = build_captions()
CHAPTERS = [(S(12) - 0.2, S(15) - 0.3, "01", "विनिमय दर"), (S(15) - 0.3, S(19) - 0.3, "02", "मुद्रा पेग"),
            (S(19) - 0.3, DUR, "03", "व्यापारिक सम्बन्ध")]


def draw_captions(ctx, t):
    for st, en, txt in CAPTIONS:
        if st - 0.12 <= t <= en + 0.12:
            a = window(t, st - 0.12, en + 0.12, 0.12, 0.12)
            size = 40
            tw = min(gfx.text_width(txt, "deva_s", size), W - 260)
            y = H - 66
            rrect(ctx, CX - tw / 2 - 30, y - 34, tw + 60, 68, 34)
            rgba(ctx, NAVY0, 0.62 * a); ctx.fill()
            draw_text(ctx, txt, CX, y, size, "deva_s", WHITE, alpha=a, maxw=W - 260)


def draw_hud(ctx, t):
    ctx.rectangle(0, 0, W * t / DUR, 4); rgba(ctx, GOLD, 0.55); ctx.fill()
    for st, en, num, name in CHAPTERS:
        a = window(t, st, en, 0.5, 0.4)
        if a > 0:
            x = W - 56
            nw = draw_text(ctx, name, x, 50, 24, "deva_s", WHITE, alpha=a * 0.9, anchor="r", shadow=False)
            draw_text(ctx, num, x - nw - 14, 50, 22, "lat_b", GOLD, alpha=a, anchor="r", shadow=False)
            ctx.move_to(x - nw - 60, 50); ctx.line_to(x - nw - 46, 50); ctx.set_line_width(2); rgba(ctx, GOLD, a); ctx.stroke()


class Renderer:
    def __init__(self):
        self.bg = gfx.Background()
        self.wins = scene_windows()
        self.surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.ctx = cairo.Context(self.surface)

    def frame(self, f):
        t = f / FPS
        ctx = self.ctx
        ctx.identity_matrix()
        warm = 1.0 if t < S(5) or t > S(24) else 0.0
        self.bg.draw(ctx, t, warm)
        for i, w in enumerate(self.wins):
            last = i == len(self.wins) - 1
            first = i == 0
            if not (w["start"] <= t <= w["end"]):
                continue
            fin = 0.001 if first else 0.45
            fout = 0.001 if last else 0.45
            a = window(t, w["start"], w["end"], fin, fout)
            if first:
                a = min(1.0, prog(t, 0, 0.35) + 0.0)
            if last:
                a *= 1 - 0.55 * prog(t, DUR - 0.5, 0.5)
            if a <= 0.002:
                continue
            k = (t - w["start"]) / max(0.1, (w["end"] - w["start"]))
            s = 1.0 + 0.028 * k                     # slow cinematic push-in
            ctx.save()
            ctx.translate(CX, H * 0.47); ctx.scale(s, s); ctx.translate(-CX, -H * 0.47)
            ctx.push_group()
            DRAW[w["draw"]](ctx, t)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
            ctx.restore()
        self.bg.finish(ctx)
        draw_hud(ctx, t)
        draw_captions(ctx, t)
        self.surface.flush()
        arr = np.ndarray((H, W, 4), np.uint8, buffer=self.surface.get_data())
        self.bg.add_grain(arr, f)
        return arr


def encode_chunk(f0, f1, path):
    r = Renderer()
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "animation",
           "-x264-params", "keyint=60:min-keyint=60:scenecut=0",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(r.frame(f).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"encode failed for chunk {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", help="comma-separated times (s) to render as PNG")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    nframes = int(round(DUR * FPS))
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
    procs = [Process(target=encode_chunk, args=(int(bounds[i]), int(bounds[i + 1]), chunks[i]))
             for i in range(args.workers)]
    [p.start() for p in procs]
    [p.join() for p in procs]
    if any(p.exitcode for p in procs):
        sys.exit("render worker failed")
    lst = RENDERS / "_chunks.txt"
    lst.write_text("".join(f"file '{c.name}'\n" for c in chunks))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
         str(RENDERS / "graphics.mp4")])
    for c in chunks:
        c.unlink()
    lst.unlink()
    print("graphics.mp4", nframes, "frames")


if __name__ == "__main__":
    main()
