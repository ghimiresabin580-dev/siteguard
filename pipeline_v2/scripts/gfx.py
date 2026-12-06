"""Motion-graphics engine: cairo vector drawing + Pillow/raqm text (correct Devanagari shaping).

Visual identity (video_1): dark warm maroon/brown, amber-gold accents, cream type -
the palette of the original video_1 edit (#2b110d / #351812 / #d6a45b / #f4e6cf / #c7b8a4).
All icons are original line drawings made here (no third-party artwork).
"""
import math
from functools import lru_cache
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import FONTS, W, H

# ----------------------------------------------------------------------------- palette
def hx(s, a=1.0):
    s = s.lstrip("#")
    return (int(s[0:2], 16) / 255, int(s[2:4], 16) / 255, int(s[4:6], 16) / 255, a)

NAVY0 = hx("#170806")      # deepest maroon (shadows)
NAVY1 = hx("#2b110d")      # background
PANEL = hx("#351812")      # secondary background / panels
PANEL2 = hx("#45211a")
GOLD = hx("#d6a45b")       # warm gold
GOLD_L = hx("#f2cf8f")
GOLD_D = hx("#9a6a34")
WHITE = hx("#f4e6cf")      # cream
GREY = hx("#c7b8a4")       # secondary text
DIM = hx("#8a7262")
NEPAL = hx("#E0485C")      # Nepal accent (crimson, softened for screens)
INDIA = hx("#F29A4A")      # India accent (saffron)
DOWN = hx("#e2765f")
UP = hx("#9cc27a")

FONT_FILES = {
    "deva": "Mukta-Bold.ttf", "deva_x": "Mukta-ExtraBold.ttf", "deva_m": "Mukta-Medium.ttf",
    "deva_s": "Mukta-SemiBold.ttf", "deva_r": "Mukta-Regular.ttf",
    "lat": "Poppins-SemiBold.ttf", "lat_b": "Poppins-Bold.ttf", "lat_x": "Poppins-ExtraBold.ttf",
    "lat_m": "Poppins-Medium.ttf", "lat_r": "Poppins-Regular.ttf",
}

# ----------------------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x

def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3

def ease_in_out(x):
    x = clamp(x); return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2

def ease_out_back(x, s=1.4):
    x = clamp(x); x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2

def prog(t, t0, d=0.6, fn=ease_out):
    return fn((t - t0) / d) if d > 0 else float(t >= t0)

def window(t, t0, t1, fin=0.35, fout=0.35):
    """1 inside [t0,t1], smooth fades at both ends."""
    return ease_in_out((t - t0) / fin) * (1 - ease_in_out((t - (t1 - fout)) / fout))

def lerp(a, b, k):
    return a + (b - a) * k

def mix(c1, c2, k):
    return tuple(lerp(a, b, k) for a, b in zip(c1, c2))

# ----------------------------------------------------------------------------- text
_buffers = []  # keep numpy buffers alive for cairo surfaces

@lru_cache(maxsize=4096)
def text_surface(text, font="deva", size=48, color=WHITE, gold=False, shadow=True):
    f = ImageFont.truetype(str(FONTS / FONT_FILES[font]), size, layout_engine=ImageFont.Layout.RAQM)
    asc, desc = f.getmetrics()
    tw = f.getlength(text)
    pad = int(size * 0.35) + 6
    w, h = int(tw) + 2 * pad, asc + desc + 2 * pad
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((pad, pad), text, font=f, fill=255)
    if gold:   # vertical gold gradient fill
        g = np.linspace(0, 1, h)[:, None]
        top, mid, bot = np.array(GOLD_L[:3]), np.array(GOLD[:3]), np.array(GOLD_D[:3]) * 1.15
        ramp = np.where(g < 0.55, top + (mid - top) * (g / 0.55), mid + (bot - mid) * ((g - 0.55) / 0.45))
        rgb = np.broadcast_to(ramp[:, None, :], (h, 1, 3)) * np.ones((1, w, 1))
    else:
        rgb = np.ones((h, w, 3)) * np.array(color[:3])
    a = np.asarray(mask, np.float32) / 255.0
    out_rgb = rgb * a[..., None]
    out_a = a.copy()
    if shadow:
        sh = np.asarray(mask.filter(ImageFilter.GaussianBlur(size * 0.12)), np.float32) / 255.0 * 0.55
        sh = np.roll(sh, (int(size * 0.04), 0), axis=(0, 1))
        # composite text over shadow (shadow colour = deep navy)
        sc = np.array(NAVY0[:3]) * 0.6
        out_rgb = out_rgb + sc * sh[..., None] * (1 - a[..., None])
        out_a = a + sh * (1 - a)
    bgra = np.zeros((h, w, 4), np.uint8)
    bgra[..., 0] = np.clip(out_rgb[..., 2] * 255, 0, 255)
    bgra[..., 1] = np.clip(out_rgb[..., 1] * 255, 0, 255)
    bgra[..., 2] = np.clip(out_rgb[..., 0] * 255, 0, 255)
    bgra[..., 3] = np.clip(out_a * 255, 0, 255)
    buf = np.ascontiguousarray(bgra)
    _buffers.append(buf)
    surf = cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, w, h, w * 4)
    cx, cy = pad + tw / 2, pad + (asc + desc) / 2 + size * 0.04
    return surf, tw, asc + desc, cx, cy, pad


def text_width(text, font="deva", size=48):
    return text_surface(text, font, size)[1]


def draw_text(ctx, text, x, y, size=48, font="deva", color=WHITE, alpha=1.0, anchor="c",
              scale=1.0, maxw=None, gold=False, shadow=True):
    """Draw text centred (anchor c), left (l) or right (r) at x; y is the visual middle."""
    if alpha <= 0.003 or not text:
        return 0
    surf, tw, th, cx, cy, pad = text_surface(text, font, size, tuple(color), gold, shadow)
    if maxw and tw * scale > maxw:
        scale = maxw / tw
    ox = cx if anchor == "c" else (pad if anchor == "l" else pad + tw)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)
    ctx.set_source_surface(surf, -ox, -cy)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(clamp(alpha))
    ctx.restore()
    return tw * scale


def slide_text(ctx, t, t0, text, x, y, size=48, font="deva", color=WHITE, alpha=1.0, dy=24, d=0.55, **kw):
    """Fade + slide-up reveal starting at t0."""
    k = prog(t, t0, d)
    if k <= 0:
        return 0
    return draw_text(ctx, text, x, y + (1 - k) * dy, size, font, color, alpha * k, **kw)

# ----------------------------------------------------------------------------- primitives
def rgba(ctx, c, a=1.0):
    ctx.set_source_rgba(c[0], c[1], c[2], (c[3] if len(c) > 3 else 1.0) * a)


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def panel(ctx, x, y, w, h, alpha=1.0, r=22, border=GOLD, fill=PANEL, border_a=0.55, glow=False):
    if alpha <= 0:
        return
    if glow:
        for i in range(4, 0, -1):
            rrect(ctx, x - i * 4, y - i * 4, w + i * 8, h + i * 8, r + i * 4)
            rgba(ctx, GOLD, 0.025 * alpha)
            ctx.fill()
    rrect(ctx, x, y, w, h, r)
    g = cairo.LinearGradient(x, y, x, y + h)
    g.add_color_stop_rgba(0, fill[0] * 1.15, fill[1] * 1.15, fill[2] * 1.15, 0.92 * alpha)
    g.add_color_stop_rgba(1, fill[0] * 0.8, fill[1] * 0.8, fill[2] * 0.8, 0.92 * alpha)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_line_width(1.6)
    rgba(ctx, border, border_a * alpha)
    ctx.stroke()


def pill(ctx, cx, cy, text, size=26, font="deva_s", color=GOLD_L, alpha=1.0, fill=PANEL2, border=GOLD,
         padx=22, h=None):
    tw = text_width(text, font, size)
    h = h or size * 1.75
    w = tw + 2 * padx
    rrect(ctx, cx - w / 2, cy - h / 2, w, h, h / 2)
    rgba(ctx, fill, 0.9 * alpha)
    ctx.fill_preserve()
    ctx.set_line_width(1.4)
    rgba(ctx, border, 0.6 * alpha)
    ctx.stroke()
    draw_text(ctx, text, cx, cy, size, font, color, alpha, shadow=False)
    return w


def polyline_progress(ctx, pts, k):
    """Path along pts up to fraction k of its length; returns the end point."""
    if k <= 0 or len(pts) < 2:
        return pts[0]
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(seg)
    target = total * clamp(k)
    ctx.move_to(*pts[0])
    acc = 0
    end = pts[0]
    for i, s in enumerate(seg):
        if acc + s >= target:
            f = (target - acc) / s if s else 0
            end = (lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f))
            ctx.line_to(*end)
            break
        ctx.line_to(*pts[i + 1])
        acc += s
        end = pts[i + 1]
    return end


def bezier_pts(p0, p1, p2, n=60):
    return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0],
             (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]) for u in np.linspace(0, 1, n)]


def arrow_head(ctx, x, y, ang, size, color, alpha):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.line_to(-size, -size * 0.55)
    ctx.line_to(-size * 0.72, 0)
    ctx.line_to(-size, size * 0.55)
    ctx.close_path()
    rgba(ctx, color, alpha)
    ctx.fill()
    ctx.restore()


def arrow(ctx, pts, k, color=GOLD, width=4, alpha=1.0, head=18, dash=None):
    if k <= 0 or alpha <= 0:
        return
    ctx.save()
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash:
        ctx.set_dash(dash)
    end = polyline_progress(ctx, pts, k)
    rgba(ctx, color, alpha)
    ctx.stroke()
    ctx.restore()
    if head and k > 0.02:
        # direction from a point slightly behind the tip
        n = len(pts)
        idx = max(0, min(n - 2, int(k * (n - 1)) - 1))
        prev = pts[idx] if math.dist(pts[idx], end) > 1 else pts[max(0, idx - 1)]
        ang = math.atan2(end[1] - prev[1], end[0] - prev[0])
        arrow_head(ctx, end[0], end[1], ang, head, color, alpha)


def chevron(ctx, x, y, size, direction="down", color=DOWN, alpha=1.0, width=6):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate({"down": 0, "up": math.pi, "right": -math.pi / 2, "left": math.pi / 2}[direction])
    ctx.set_line_width(width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(0, -size * 0.8)
    ctx.line_to(0, size * 0.6)
    ctx.move_to(-size * 0.55, size * 0.05)
    ctx.line_to(0, size * 0.65)
    ctx.line_to(size * 0.55, size * 0.05)
    rgba(ctx, color, alpha)
    ctx.stroke()
    ctx.restore()


def glow_dot(ctx, x, y, r, color=GOLD, alpha=1.0):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, color[0], color[1], color[2], 0.9 * alpha)
    g.add_color_stop_rgba(0.35, color[0], color[1], color[2], 0.35 * alpha)
    g.add_color_stop_rgba(1, color[0], color[1], color[2], 0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.fill()


def coin(ctx, x, y, r, symbol, accent, alpha=1.0, label=None, sub=None, glow=0.0, sym_size=None):
    if alpha <= 0:
        return
    if glow > 0:
        glow_dot(ctx, x, y, r * 1.9, accent, 0.35 * glow * alpha)
    # body
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 0.34, 0.16, 0.11, alpha)
    g.add_color_stop_rgba(1, 0.13, 0.055, 0.04, alpha)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source(g)
    ctx.fill()
    # rims
    ctx.set_line_width(max(2, r * 0.06))
    ctx.arc(x, y, r * 0.97, 0, 2 * math.pi)
    rgba(ctx, accent, 0.95 * alpha)
    ctx.stroke()
    ctx.set_line_width(max(1, r * 0.015))
    ctx.arc(x, y, r * 0.82, 0, 2 * math.pi)
    rgba(ctx, GOLD, 0.55 * alpha)
    ctx.stroke()
    # reeded ticks
    ctx.set_line_width(1.2)
    for i in range(48):
        a = i / 48 * 2 * math.pi
        ctx.move_to(x + math.cos(a) * r * 0.86, y + math.sin(a) * r * 0.86)
        ctx.line_to(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9)
    rgba(ctx, GOLD, 0.35 * alpha)
    ctx.stroke()
    draw_text(ctx, symbol, x, y, int(sym_size or r * 0.78), "lat_b", gold=True, alpha=alpha)
    if label:
        draw_text(ctx, label, x, y + r + 34, 28, "lat", WHITE, alpha * 0.95)
    if sub:
        draw_text(ctx, sub, x, y + r + 70, 26, "deva_m", GREY, alpha * 0.95)


def guilloche(ctx, cx, cy, R, color, alpha, n=7, rings=5):
    ctx.set_line_width(0.9)
    for k in range(rings):
        rr = R * (0.45 + 0.11 * k)
        ctx.new_path()
        for i in range(361):
            a = math.radians(i)
            r = rr + R * 0.06 * math.sin(n * a + k)
            px, py = cx + r * math.cos(a), cy + r * math.sin(a) * 0.62
            (ctx.move_to if i == 0 else ctx.line_to)(px, py)
        rgba(ctx, color, alpha * (0.25 + 0.05 * k))
        ctx.stroke()


def banknote(ctx, cx, cy, w, h, denom, title, accent, alpha=1.0, sub=None):
    """Stylised (non-replica) currency card."""
    if alpha <= 0:
        return
    x, y = cx - w / 2, cy - h / 2
    rrect(ctx, x, y, w, h, 18)
    g = cairo.LinearGradient(x, y, x + w, y + h)
    g.add_color_stop_rgba(0, 0.11, 0.17, 0.30, alpha)
    g.add_color_stop_rgba(1, 0.06, 0.10, 0.19, alpha)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_line_width(2)
    rgba(ctx, accent, 0.85 * alpha)
    ctx.stroke()
    rrect(ctx, x + 10, y + 10, w - 20, h - 20, 12)
    ctx.set_line_width(1)
    rgba(ctx, GOLD, 0.35 * alpha)
    ctx.stroke()
    ctx.save()
    rrect(ctx, x, y, w, h, 18)
    ctx.clip()
    guilloche(ctx, cx + w * 0.22, cy, h * 0.55, accent, alpha * 0.8)
    ctx.restore()
    # accent band
    ctx.rectangle(x + 10, y + h - 46, w - 20, 6)
    rgba(ctx, accent, 0.7 * alpha)
    ctx.fill()
    draw_text(ctx, title, x + 30, y + 40, 22, "lat", GREY, alpha, anchor="l", shadow=False)
    draw_text(ctx, denom, cx - w * 0.12, cy + 8, int(h * 0.34), "lat_x", gold=True, alpha=alpha,
              maxw=w * 0.68)
    if sub:
        draw_text(ctx, sub, x + w - 30, y + 40, 22, "deva_m", GREY, alpha, anchor="r", shadow=False)

# ----------------------------------------------------------------------------- icons
def _icon_begin(ctx, x, y, s, color, alpha, width=3.2):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s / 100, s / 100)
    ctx.set_line_width(width * 100 / s * (s / 100) ** 0.35)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    rgba(ctx, color, alpha)


def icon(ctx, name, x, y, s=100, color=GOLD_L, alpha=1.0, width=3.2):
    """Line icons drawn in a 100x100 box centred on (x,y)."""
    if alpha <= 0 or s < 1:
        return
    _icon_begin(ctx, x, y, s, color, alpha, width)
    c = ctx
    if name == "shirt":
        pts = [(-18, -38), (-40, -28), (-50, -6), (-34, 2), (-28, -8), (-28, 40), (28, 40), (28, -8), (34, 2),
               (50, -6), (40, -28), (18, -38)]
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
        c.curve_to(10, -26, -10, -26, -18, -38); c.stroke()
        c.move_to(0, -26); c.line_to(0, 36); c.stroke()
    elif name == "phone":
        rrect(c, -24, -44, 48, 88, 9); c.stroke()
        c.move_to(-8, -36); c.line_to(8, -36); c.stroke()
        c.arc(0, 34, 3, 0, 6.3); c.fill()
        rrect(c, -16, -26, 32, 52, 3); c.stroke()
    elif name == "laptop":
        rrect(c, -34, -30, 68, 44, 4); c.stroke()
        c.move_to(-46, 22); c.line_to(46, 22); c.line_to(40, 30); c.line_to(-40, 30); c.close_path(); c.stroke()
    elif name == "sack":
        c.move_to(-14, -36); c.line_to(14, -36); c.line_to(8, -26)
        c.curve_to(40, -14, 40, 40, 24, 42); c.line_to(-24, 42); c.curve_to(-40, 40, -40, -14, -8, -26)
        c.close_path(); c.stroke()
        c.move_to(-10, -26); c.line_to(10, -26); c.stroke()
        for gx, gy in [(-10, 10), (0, 2), (10, 12), (-2, 22), (12, 26), (-14, 26)]:
            c.save(); c.translate(gx, gy); c.scale(1, 0.6); c.arc(0, 0, 4, 0, 6.3); c.restore(); c.stroke()
    elif name == "worker":
        c.arc(0, -22, 13, 0, 6.3); c.stroke()
        c.move_to(-17, -26); c.curve_to(-17, -44, 17, -44, 17, -26); c.line_to(-19, -26); c.stroke()  # helmet
        c.move_to(-30, 44); c.curve_to(-30, 4, 30, 4, 30, 44); c.stroke()
        c.move_to(-12, 10); c.line_to(0, 24); c.line_to(12, 10); c.stroke()
    elif name == "person":
        c.arc(0, -22, 14, 0, 6.3); c.stroke()
        c.move_to(-30, 44); c.curve_to(-30, 2, 30, 2, 30, 44); c.stroke()
    elif name == "home":
        c.move_to(-40, -2); c.line_to(0, -38); c.line_to(40, -2); c.stroke()
        c.move_to(-30, -10); c.line_to(-30, 38); c.line_to(30, 38); c.line_to(30, -10); c.stroke()
        rrect(c, -9, 12, 18, 26, 2); c.stroke()
    elif name == "truck":
        rrect(c, -48, -26, 60, 44, 3); c.stroke()
        c.move_to(12, -12); c.line_to(32, -12); c.line_to(46, 4); c.line_to(46, 18); c.line_to(12, 18); c.stroke()
        c.move_to(18, -6); c.line_to(30, -6); c.line_to(38, 4); c.line_to(18, 4); c.close_path(); c.stroke()
        for wx in (-32, -14, 32):
            c.arc(wx, 24, 8, 0, 6.3); c.stroke()
    elif name == "pot":
        c.move_to(-38, -10); c.line_to(38, -10); c.stroke()
        c.move_to(-32, -10); c.curve_to(-32, 40, 32, 40, 32, -10); c.stroke()
        c.move_to(-44, -4); c.line_to(-32, -4); c.move_to(32, -4); c.line_to(44, -4); c.stroke()
        for sx in (-12, 0, 12):  # steam
            c.move_to(sx, -20); c.curve_to(sx - 7, -28, sx + 7, -34, sx, -42); c.stroke()
    elif name == "cylinder":
        rrect(c, -22, -26, 44, 66, 16); c.stroke()
        c.move_to(-10, -26); c.line_to(-10, -36); c.line_to(10, -36); c.line_to(10, -26); c.stroke()
        c.move_to(-22, 4); c.line_to(22, 4); c.stroke()
    elif name == "crane":
        c.move_to(-26, 44); c.line_to(-26, -38); c.line_to(-14, -38); c.line_to(-14, 44); c.stroke()
        for yy in range(-30, 44, 14):
            c.move_to(-26, yy); c.line_to(-14, yy + 12); c.stroke()
        c.move_to(-40, -38); c.line_to(46, -38); c.stroke()
        c.move_to(-20, -50); c.line_to(-40, -38); c.move_to(-20, -50); c.line_to(30, -38); c.stroke()
        c.move_to(34, -38); c.line_to(34, -6); c.stroke()
        rrect(c, 26, -6, 16, 12, 2); c.stroke()
        c.move_to(-40, 44); c.line_to(0, 44); c.stroke()
    elif name == "bricks":
        for row in range(3):
            off = 0 if row % 2 == 0 else 14
            for col in range(3):
                rrect(c, -44 + off + col * 28, 14 - row * 20, 26, 18, 2); c.stroke()
    elif name == "gate":
        c.move_to(-44, 40); c.line_to(-44, -30); c.move_to(44, 40); c.line_to(44, -30); c.stroke()
        c.move_to(-50, -30); c.curve_to(-20, -50, 20, -50, 50, -30); c.stroke()
        c.move_to(-44, -14); c.line_to(44, -14); c.stroke()
        c.move_to(-30, 40); c.line_to(-30, 6); c.line_to(-6, 6); c.line_to(-6, 40); c.stroke()  # open leaves
        c.move_to(30, 40); c.line_to(30, 6); c.line_to(6, 6); c.line_to(6, 40); c.stroke()
    elif name == "briefcase":
        rrect(c, -40, -18, 80, 56, 7); c.stroke()
        rrect(c, -14, -32, 28, 14, 4); c.stroke()
        c.move_to(-40, 4); c.line_to(40, 4); c.stroke()
    elif name == "mountain":
        c.move_to(-48, 36); c.line_to(-14, -22); c.line_to(2, 2); c.line_to(18, -34); c.line_to(50, 36)
        c.close_path(); c.stroke()
        c.move_to(8, -18); c.line_to(18, -12); c.line_to(26, -20); c.stroke()
        # plane
        c.move_to(-40, -40); c.line_to(-12, -30); c.stroke()
        c.move_to(-28, -40); c.line_to(-24, -28); c.stroke()
    elif name == "scroll":
        rrect(c, -30, -36, 60, 72, 6); c.stroke()
        for yy in (-18, -4, 10):
            c.move_to(-18, yy); c.line_to(18, yy); c.stroke()
        c.arc(0, 28, 6, 0, 6.3); c.stroke()
    elif name == "ship":
        c.move_to(-46, 10); c.line_to(46, 10); c.line_to(34, 32); c.line_to(-36, 32); c.close_path(); c.stroke()
        for i in range(4):
            rrect(c, -36 + i * 18, -8, 16, 18, 1); c.stroke()
        rrect(c, -18, -24, 16, 16, 1); c.stroke()
        c.move_to(-50, 42); c.curve_to(-30, 36, -20, 48, 0, 42); c.curve_to(20, 36, 30, 48, 50, 42); c.stroke()
    elif name == "globe":
        c.arc(0, 0, 40, 0, 6.3); c.stroke()
        c.save(); c.scale(0.45, 1); c.arc(0, 0, 40, 0, 6.3); c.restore(); c.stroke()
        c.move_to(-40, 0); c.line_to(40, 0); c.stroke()
        c.move_to(-34, -20); c.line_to(34, -20); c.move_to(-34, 20); c.line_to(34, 20); c.stroke()
    elif name == "gears":
        for gx, gy, r, n in [(-12, 6, 24, 8), (26, -20, 14, 6)]:
            c.arc(gx, gy, r * 0.45, 0, 6.3); c.stroke()
            c.new_path()
            for i in range(n * 2 + 1):
                a = i / (n * 2) * 2 * math.pi
                rr = r if i % 2 == 0 else r * 0.78
                (c.move_to if i == 0 else c.line_to)(gx + rr * math.cos(a), gy + rr * math.sin(a))
            c.close_path(); c.stroke()
    elif name == "moon":
        c.arc(0, 0, 36, 0.9, 2 * math.pi - 0.9)
        c.arc_negative(18, 0, 28, 2 * math.pi - 1.6, 1.6)
        c.close_path(); c.stroke()
        for sx, sy in [(30, -34), (42, -12), (22, 30)]:
            c.arc(sx, sy, 2.2, 0, 6.3); c.fill()
    elif name == "lock":
        rrect(c, -30, -6, 60, 46, 8); c.stroke()
        c.move_to(-18, -6); c.line_to(-18, -20); c.curve_to(-18, -46, 18, -46, 18, -20); c.line_to(18, -6); c.stroke()
        c.arc(0, 14, 5, 0, 6.3); c.stroke(); c.move_to(0, 19); c.line_to(0, 28); c.stroke()
    elif name == "family":
        for px, sc in [(-24, 1.0), (24, 1.0), (0, 0.7)]:
            c.save(); c.translate(px, 6 if sc < 1 else 0); c.scale(sc, sc)
            c.arc(0, -20, 11, 0, 6.3); c.stroke()
            c.move_to(-20, 36); c.curve_to(-20, 2, 20, 2, 20, 36); c.stroke()
            c.restore()
    elif name == "chart":
        c.move_to(-44, -40); c.line_to(-44, 40); c.line_to(46, 40); c.stroke()
        c.move_to(-34, 22); c.line_to(-12, 0); c.line_to(6, 10); c.line_to(36, -26); c.stroke()
    elif name == "scale":
        c.move_to(0, -40); c.line_to(0, 40); c.move_to(-26, 40); c.line_to(26, 40); c.stroke()
        c.move_to(-40, -26); c.line_to(40, -26); c.stroke()
        for sx in (-40, 40):
            c.move_to(sx, -26); c.line_to(sx - 14, 4); c.line_to(sx + 14, 4); c.close_path(); c.stroke()
    ctx.restore()

# ----------------------------------------------------------------------------- map
# Schematic Nepal–India map: city nodes at true lon/lat (equirectangular projection).
# Deliberately *not* a political boundary map (no disputed outline is drawn).
CITIES_NP = {"काठमाडौं": (85.32, 27.71), "पोखरा": (83.99, 28.21), "विराटनगर": (87.27, 26.45),
             "वीरगञ्ज": (84.88, 27.01), "भैरहवा": (83.45, 27.50), "नेपालगञ्ज": (81.62, 28.05),
             "धनगढी": (80.59, 28.70)}
CITIES_IN = {"Delhi": (77.21, 28.61), "Lucknow": (80.95, 26.85), "Gorakhpur": (83.37, 26.76),
             "Patna": (85.14, 25.59), "Varanasi": (82.97, 25.32), "Kolkata": (88.36, 22.57)}
# approximate southern border trace (border towns, W->E)
BORDER = [(80.06, 28.98), (80.55, 28.66), (81.30, 28.30), (81.62, 28.02), (82.50, 27.62), (83.45, 27.47),
          (84.15, 27.40), (84.88, 26.99), (85.90, 26.65), (86.80, 26.40), (87.27, 26.40), (88.10, 26.55)]
CROSSINGS = [(81.62, 28.02), (83.45, 27.47), (84.88, 26.99), (87.27, 26.40)]


def make_projection(x0, y0, w, h, lon=(76.3, 89.3), lat=(22.0, 30.6)):
    k = math.cos(math.radians(26.5))
    sx = w / ((lon[1] - lon[0]) * k)
    sy = h / (lat[1] - lat[0])
    s = min(sx, sy)
    ox = x0 + (w - (lon[1] - lon[0]) * k * s) / 2
    oy = y0 + (h - (lat[1] - lat[0]) * s) / 2

    def P(lo, la):
        return (ox + (lo - lon[0]) * k * s, oy + (lat[1] - la) * s)
    return P

# ----------------------------------------------------------------------------- background
class Background:
    def __init__(self, seed=7):
        rng = np.random.default_rng(seed)
        y = np.linspace(0, 1, H)[:, None]
        x = np.linspace(0, 1, W)[None, :]
        top = np.array([0.208, 0.094, 0.071])      # #351812
        bot = np.array([0.110, 0.042, 0.031])      # deeper than #2b110d toward the bottom
        base = top[None, None, :] * (1 - y[..., None]) + bot[None, None, :] * y[..., None]
        r = np.sqrt(((x - 0.5) * 1.3) ** 2 + (y - 0.42) ** 2)
        base = base * (1 + 0.30 * np.exp(-r ** 2 / 0.12))[..., None]
        self.base = self._surface_from_rgb(base)
        # vignette
        v = np.clip((np.sqrt(((x - 0.5) / 0.62) ** 2 + ((y - 0.5) / 0.7) ** 2) - 0.55) / 0.6, 0, 1) ** 1.6
        va = (v * 0.72 * np.ones((H, W)))
        self.vignette = self._surface_rgba(np.zeros((H, W, 3)), va)
        # dot grid (graph-paper feel), tile larger than frame for parallax
        gs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 64, H + 64)
        g = cairo.Context(gs)
        for gx in range(0, W + 64, 32):
            for gy in range(0, H + 64, 32):
                g.new_sub_path()
                g.arc(gx + 0.5, gy + 0.5, 1.15, 0, 2 * math.pi)
        g.set_source_rgba(0.95, 0.75, 0.50, 0.045)
        g.fill()
        self.grid = gs
        n = 34                     # sparse warm dust (kept subtle)
        self.px = rng.uniform(0, W, n); self.py = rng.uniform(0, H, n)
        self.vx = rng.uniform(-6, 6, n); self.vy = rng.uniform(4, 14, n)
        self.pr = rng.uniform(0.8, 2.4, n); self.pa = rng.uniform(0.15, 0.55, n)
        self.pph = rng.uniform(0, 6.28, n)
        self.grain = [rng.normal(0, 2.6, (H, W)).astype(np.int16) for _ in range(6)]

    @staticmethod
    def _surface_from_rgb(rgb):
        h, w, _ = rgb.shape
        buf = np.zeros((h, w, 4), np.uint8)
        buf[..., 0] = np.clip(rgb[..., 2] * 255, 0, 255)
        buf[..., 1] = np.clip(rgb[..., 1] * 255, 0, 255)
        buf[..., 2] = np.clip(rgb[..., 0] * 255, 0, 255)
        buf[..., 3] = 255
        _buffers.append(buf)
        return cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, w, h, w * 4)

    @staticmethod
    def _surface_rgba(rgb, a):
        h, w, _ = rgb.shape
        buf = np.zeros((h, w, 4), np.uint8)
        buf[..., 3] = np.clip(a * 255, 0, 255)
        _buffers.append(buf)
        return cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_ARGB32, w, h, w * 4)

    def draw(self, ctx, t, warm=0.0):
        ctx.set_source_surface(self.base, 0, 0)
        ctx.paint()
        off = (t * 5.0) % 32
        ctx.set_source_surface(self.grid, -off, -off * 0.5)
        ctx.paint()
        # slow drifting lights (gold + cool blue)
        gx = W * (0.5 + 0.28 * math.sin(t * 0.07))
        gy = H * (0.30 + 0.08 * math.cos(t * 0.09))
        glow_dot(ctx, gx, gy, 640, GOLD, 0.10 + 0.10 * warm)
        bx = W * (0.5 - 0.3 * math.sin(t * 0.05 + 1))
        glow_dot(ctx, bx, H * 0.75, 700, hx("#7a2a1c"), 0.16)
        # dust particles
        for i in range(len(self.px)):
            x = (self.px[i] + self.vx[i] * t) % W
            y = (self.py[i] - self.vy[i] * t) % H
            a = self.pa[i] * (0.6 + 0.4 * math.sin(t * 1.3 + self.pph[i]))
            ctx.arc(x, y, self.pr[i], 0, 2 * math.pi)
            ctx.set_source_rgba(GOLD_L[0], GOLD_L[1], GOLD_L[2], a * 0.32)
            ctx.fill()

    def finish(self, ctx):
        ctx.set_source_surface(self.vignette, 0, 0)
        ctx.paint()

    def add_grain(self, arr, frame):
        g = self.grain[frame % len(self.grain)]
        rgb = arr[..., :3].astype(np.int16) + g[..., None]
        np.clip(rgb, 0, 255, out=rgb)
        arr[..., :3] = rgb.astype(np.uint8)


def himalaya(ctx, y_base, alpha=1.0, glow=0.0, seed=3, layers=3):
    """Procedural layered Himalaya silhouette with optional sunrise glow."""
    if alpha <= 0:
        return
    if glow > 0:
        g = cairo.RadialGradient(W * 0.5, y_base - 40, 20, W * 0.5, y_base - 40, W * 0.55)
        g.add_color_stop_rgba(0, 1.0, 0.78, 0.42, 0.55 * glow * alpha)
        g.add_color_stop_rgba(0.4, 0.85, 0.55, 0.30, 0.20 * glow * alpha)
        g.add_color_stop_rgba(1, 0.4, 0.3, 0.3, 0)
        ctx.set_source(g)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()
    rng = np.random.default_rng(seed)
    for L in range(layers):
        amp = 150 - L * 35
        n = 26 + L * 6
        xs = np.linspace(-50, W + 50, n)
        ys = y_base - amp * (0.35 + 0.65 * np.abs(np.sin(np.linspace(0, 3.1, n) * (1.3 + L * 0.4) + L)))
        ys -= rng.uniform(0, amp * 0.45, n)
        ys += L * 55
        ctx.move_to(-50, H)
        for x, y in zip(xs, ys):
            ctx.line_to(x, y)
        ctx.line_to(W + 50, H)
        ctx.close_path()
        shade = 0.05 + 0.035 * L
        ctx.set_source_rgba(shade * 2.0, shade * 0.95, shade * 0.75, alpha * (0.85 + 0.05 * L))
        ctx.fill()
        if L == 0:  # snow-lit ridge line
            ctx.move_to(xs[0], ys[0])
            for x, y in zip(xs, ys):
                ctx.line_to(x, y)
            ctx.set_line_width(1.6)
            rgba(ctx, GOLD_L, alpha * (0.25 + 0.45 * glow))
            ctx.stroke()
