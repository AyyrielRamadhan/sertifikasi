"""Build the transparent cybersecurity identity banner.

Outputs
-------
assets/banner.png    static, full alpha (2x)
assets/banner.gif    animated, binary alpha, global palette
assets/banner.svg    editable vector source with embedded fonts + portrait
assets/preview-*.png GitHub light/dark legibility previews

The layout is authored in "display units" on a 1200x333 canvas and rendered
at SCALE (2x) before downsampling, so every coordinate below is readable.
"""

from __future__ import annotations

import argparse
import base64
import functools
import io
import json
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"

W, H = 1200, 333
SCALE = 2
RW, RH = W * SCALE, H * SCALE

GIF_W, GIF_H = 1080, 300
GIF_F = GIF_W / W

CYAN = (0, 229, 255)
BLUE = (22, 139, 255)
SOFT = (117, 223, 255)
DEEP = (18, 59, 90)
WHITE = (255, 255, 255)
INK = DEEP  # adaptive text halo; stays inside the brand palette

NAME = ["Muhammad Rezky", "Ayyriel Ramadhan"]
GREETING = "HALO, MR."
SUBTITLE = "Mahasiswa Informatika | Universitas Teknologi Digital Indonesia"
NIM = "NIM 255410024"
KELAS = "Kelas IF-1"

LOOP_MS = 6600
TYPE_START, TYPE_END = 260, 1010
NAME1_START, NAME1_END = 1040, 1540
NAME2_START, NAME2_END = 1170, 1660
SUB_START, SUB_END = 1560, 1880
CHIP1_START, CHIP1_END = 1620, 1940
CHIP2_START, CHIP2_END = 1700, 2000
FADE_START, WIPE_END = 6160, 6460

# ---------------------------------------------------------------- typography


def font(name: str, size: float, weight: int, opsz: int | None = None) -> ImageFont.FreeTypeFont:
    return _font_cached(name, float(size), int(weight), int(opsz or 0))


@functools.lru_cache(maxsize=64)
def _font_cached(name: str, size: float, weight: int, opsz: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONTS / f"{name}.ttf"), int(round(size * SCALE)))
    axes = f.get_variation_axes()
    values = []
    for axis in axes:
        aname = axis["name"].decode() if isinstance(axis["name"], bytes) else axis["name"]
        if aname == "Weight":
            values.append(weight)
        elif aname == "Optical size":
            values.append(opsz or 17)
        else:
            values.append(axis["default"])
    f.set_variation_by_axes(values)
    return f


def tracked_width(f: ImageFont.FreeTypeFont, text: str, tracking: float) -> float:
    if not text:
        return 0.0
    return sum(f.getlength(ch) for ch in text) + tracking * SCALE * (len(text) - 1)


def draw_tracked(
    layer: Image.Image,
    x: float,
    baseline: float,
    text: str,
    f: ImageFont.FreeTypeFont,
    fill,
    tracking: float = 0.0,
    anchor: str = "left",
    stroke: int = 0,
    stroke_fill=INK,
) -> float:
    """Draw text with letter spacing. x/baseline are display units."""
    d = ImageDraw.Draw(layer)
    total = tracked_width(f, text, tracking)
    cx = x * SCALE
    if anchor == "right":
        cx -= total
    elif anchor == "center":
        cx -= total / 2
    for ch in text:
        d.text(
            (cx, baseline * SCALE),
            ch,
            font=f,
            fill=fill,
            anchor="ls",
            stroke_width=int(round(stroke * SCALE)),
            stroke_fill=stroke_fill,
        )
        cx += f.getlength(ch) + tracking * SCALE
    return total / SCALE


# ------------------------------------------------------------------- easing


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, v))


def smooth(t: float) -> float:
    t = clamp(t)
    return t * t * (3 - 2 * t)


def out_cubic(t: float) -> float:
    t = clamp(t)
    return 1 - (1 - t) ** 3


def progress(t: float, a: float, b: float, ease=smooth) -> float:
    if b <= a:
        return 1.0 if t >= b else 0.0
    return ease((t - a) / (b - a))


# ------------------------------------------------------------------ portrait


@functools.lru_cache(maxsize=1)
def load_portrait() -> Image.Image:
    """Crop the cutout to a head-and-shoulders bust and scale to banner size."""
    src = Image.open(ASSETS / "portrait-cutout.png").convert("RGBA")
    # Bust crop: hair top to upper chest, shoulders fully inside the frame.
    crop = src.crop((205, 0, 915, 618))
    target_h = 315
    ratio = crop.width / crop.height
    target_w = round(target_h * ratio)
    return crop.resize((round(target_w * SCALE), round(target_h * SCALE)), Image.LANCZOS)


def portrait_geometry(p: Image.Image) -> tuple[int, int]:
    x = W - 40 - p.width / SCALE
    y = H - p.height / SCALE
    return int(round(x * SCALE)), int(round(y * SCALE))


def rim_mask(alpha: np.ndarray, width: int = 5) -> np.ndarray:
    """Band of pixels just inside the silhouette (alpha 0..1 float)."""
    a = alpha.astype(np.float32) / 255.0
    im = Image.fromarray((a * 255).astype(np.uint8))
    er = im.filter(ImageFilter.MinFilter(width))
    inner = a - np.array(er).astype(np.float32) / 255.0
    return np.clip(inner, 0, 1)


def render_portrait(t: float, soft: bool, scan: bool = True) -> Image.Image:
    base = load_portrait()
    arr = np.array(base).astype(np.float32)
    rgb, alpha = arr[..., :3], arr[..., 3]

    pulse = 0.62 + 0.38 * (0.5 + 0.5 * math.sin(2 * math.pi * t / 2200.0))
    rim = rim_mask(arr[..., 3], 5 if soft else 7)
    # Bright silhouette rim + a restrained inner cyan wash.
    rim_strength = (0.48 + 0.37 * pulse) if soft else (0.68 + 0.24 * pulse)
    cyan = np.array(CYAN, dtype=np.float32)
    mix = (rim * rim_strength * 0.95)[..., None]
    rgb = rgb + (cyan - rgb) * mix

    # A second, softer inner glow (PNG only; disappears in the GIF matte).
    if soft:
        blurred = np.array(
            Image.fromarray((rim * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))
        ).astype(np.float32) / 255.0
        glow = (blurred * 0.30 * pulse)[..., None]
        rgb = rgb + (cyan - rgb) * glow

    # Scanning band inside the silhouette.
    h = alpha.shape[0]
    if scan and t >= 260:
        phase = (t % LOOP_MS) / LOOP_MS
        cy = -0.15 + phase * 1.3
        yy = np.arange(h, dtype=np.float32)[:, None] / h
        band = np.exp(-((yy - cy) ** 2) / (2 * (0.045 ** 2)))
        band = band * (alpha > 40) * (0.15 if soft else 0.24)
        rgb = rgb + (cyan - rgb) * band[..., None]

    rgb = np.clip(rgb, 0, 255)
    out = np.dstack([rgb, alpha]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


# --------------------------------------------------------------------- decor


def rr_ticks(d: ImageDraw.ImageDraw, x: float, y: float, sx: int, sy: int, length: float = 14):
    """HUD corner bracket."""
    w = 2
    x, y, L = x * SCALE, y * SCALE, length * SCALE
    d.line([(x, y), (x + sx * L, y)], fill=(*CYAN, 90), width=w)
    d.line([(x, y), (x, y + sy * L)], fill=(*CYAN, 90), width=w)


def polyline(d, pts, color, width=2):
    d.line([(x * SCALE, y * SCALE) for x, y in pts], fill=color, width=width, joint="curve")


def trace_point(pts, frac):
    """Point at `frac` along a display-unit polyline."""
    lens = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    target = frac * sum(lens)
    for i, seg in enumerate(lens):
        if target <= seg and seg > 0:
            r = target / seg
            return (
                pts[i][0] + (pts[i + 1][0] - pts[i][0]) * r,
                pts[i][1] + (pts[i + 1][1] - pts[i][1]) * r,
            )
        target -= seg
    return pts[-1]


def draw_arc_dashed(d, cx, cy, r, start, end, color, width=2, dash=6, gap=7):
    n = 240
    on = True
    acc = 0.0
    prev = None
    for i in range(n + 1):
        a = math.radians(start + (end - start) * i / n)
        p = (cx * SCALE + math.cos(a) * r * SCALE, cy * SCALE + math.sin(a) * r * SCALE)
        if prev is not None:
            seg = math.dist(p, prev) / SCALE
            acc += seg
            lim = dash if on else gap
            if acc >= lim:
                on = not on
                acc = 0.0
            if on:
                d.line([prev, p], fill=color, width=width)
        prev = p


PARTICLES = [
    (566, 64, 0.9, 0.0),
    (690, 96, 1.2, 0.7),
    (738, 158, 1.0, 1.9),
    (664, 206, 1.3, 3.1),
    (742, 252, 0.9, 4.2),
    (610, 296, 1.1, 5.0),
    (540, 300, 1.4, 2.4),
    (772, 120, 0.8, 4.8),
    (784, 238, 1.0, 1.2),
    (634, 132, 1.1, 5.6),
]

BINARY_COLS = [(3, 34, 0.0), (14, 60, 0.5), (1180, 22, 0.0), (1191, 84, 0.35)]


def binary_stream(seed: int, count: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("01") for _ in range(count))


def render_decor(t: float) -> Image.Image:
    layer = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w1 = 1 * SCALE
    w2 = 2 * SCALE

    # Sparse HUD brackets.
    rr_ticks(d, 22, 22, 1, 1)
    rr_ticks(d, W - 22, 22, -1, 1)
    rr_ticks(d, 22, H - 22, 1, -1)
    rr_ticks(d, W - 22, H - 22, -1, -1)

    # Thin divider between identity and portrait.
    d.line([(772 * SCALE, 86 * SCALE), (772 * SCALE, 296 * SCALE)], fill=(*CYAN, 34), width=w1)
    for ty in (112, 168, 224, 280):
        d.line([(767 * SCALE, ty * SCALE), (777 * SCALE, ty * SCALE)], fill=(*CYAN, 55), width=w1)

    # Circuit traces with pulse nodes.
    pulse_a = 0.5 + 0.5 * math.sin(2 * math.pi * t / 2200.0)
    pulse_b = 0.5 + 0.5 * math.sin(2 * math.pi * t / 2200.0 + 2.1)
    traces = [
        ([(0, 306), (34, 306), (34, 320), (168, 320), (168, 306), (222, 306)], 78),
        ([(0, 196), (16, 196), (16, 158), (30, 158)], 58),
        ([(1020, 0), (1020, 26), (1100, 26), (1100, 12), (1160, 12)], 66),
        ([(1040, 320), (1104, 320), (1104, 306), (1200, 306)], 46),
    ]
    for pts, a in traces:
        polyline(d, pts, (*CYAN, a), width=w1)

    # Pulses travelling along the traces, fading in and out at the ends.
    for k, (pts, _) in enumerate(traces):
        frac = ((t / LOOP_MS) + k * 0.27) % 1.0
        x, y = trace_point(pts, frac)
        fade = math.sin(math.pi * frac)
        r = 1.5
        d.ellipse(
            [(x - r) * SCALE, (y - r) * SCALE, (x + r) * SCALE, (y + r) * SCALE],
            fill=(*SOFT, int(70 + 120 * fade)),
        )

    # Nodes: small filled dots with a pulse halo (PNG keeps the halo).
    for (nx, ny), ph in (((34, 320), 0.0), ((222, 306), 1.3), ((16, 158), 2.4), ((1040, 320), 3.2), ((1020, 26), 4.1)):
        p = 0.5 + 0.5 * math.sin(2 * math.pi * t / 2200.0 + ph)
        r = (1.6 + 0.6 * p)
        d.ellipse(
            [(nx - r) * SCALE, (ny - r) * SCALE, (nx + r) * SCALE, (ny + r) * SCALE],
            fill=(*CYAN, int(150 + 80 * p)),
        )
        hr = r + 4.5
        d.ellipse(
            [(nx - hr) * SCALE, (ny - hr) * SCALE, (nx + hr) * SCALE, (ny + hr) * SCALE],
            outline=(*CYAN, int(28 + 26 * p)),
            width=w1,
        )

    # Dashed orbit behind the portrait head.
    head_cx, head_cy = 986, 138
    ang = 360.0 * (t / LOOP_MS)
    draw_arc_dashed(d, head_cx, head_cy, 176, ang, ang + 250, (*CYAN, 34), width=w1, dash=5, gap=9)
    draw_arc_dashed(d, head_cx, head_cy, 190, -ang * 0.7, -ang * 0.7 + 150, (*BLUE, 26), width=w1, dash=2, gap=13)

    # Binary data columns at the outer edges.
    fbin = font("JetBrainsMono", 9, 400)
    for idx, (bx, count, off) in enumerate(BINARY_COLS):
        s = binary_stream(11 + idx * 7, 46)
        shift = ((t / LOOP_MS + off) % 1.0) * 12.0
        d.text(
            (bx * SCALE, (34 - shift) * SCALE),
            "\n".join(s),
            font=fbin,
            fill=(*SOFT, 46),
            anchor="la",
            spacing=3 * SCALE,
        )

    # Floating particles, kept out of the text block.
    for i, (px, py, size, phase) in enumerate(PARTICLES):
        ph = 2 * math.pi * t / LOOP_MS + phase
        x = px + 5 * math.sin(ph)
        y = py + 7 * math.sin(ph * 0.8 + 1.3)
        o = 0.35 + 0.35 * (0.5 + 0.5 * math.sin(ph * 1.7 + 0.4))
        r = (0.9 + 0.7 * size) * 0.9
        d.ellipse(
            [(x - r) * SCALE, (y - r) * SCALE, (x + r) * SCALE, (y + r) * SCALE],
            fill=(*SOFT, int(110 + 90 * o)),
        )

    # Scanning line across the portrait zone (clipped to the portrait later).
    if t >= 300:
        phase = (t % LOOP_MS) / LOOP_MS
        sy = -30 + phase * (H + 60)
        d.line(
            [(782 * SCALE, sy * SCALE), (792 * SCALE, sy * SCALE)],
            fill=(*CYAN, 110),
            width=w2,
        )
        d.line(
            [(1162 * SCALE, sy * SCALE), (1174 * SCALE, sy * SCALE)],
            fill=(*CYAN, 90),
            width=w2,
        )

    return layer


# ---------------------------------------------------------------------- text


def blink_on(t: float) -> bool:
    if t < TYPE_END:
        return True
    return ((t - TYPE_END) % 1100.0) < 620


def render_text(t: float) -> Image.Image:
    layer = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    if t > WIPE_END:
        return layer

    # Typing progress for the greeting.
    typed = clamp((t - TYPE_START) / max(1, TYPE_END - TYPE_START))
    n = int(typed * len(GREETING) + 0.0001)
    shown = GREETING[:n]

    # Wipe-out at the end of the loop (binary-alpha safe, crisp, intentional).
    wipe_x = W + 40
    if t > FADE_START:
        wipe_x = 810 - (810 - 24) * smooth((t - FADE_START) / (WIPE_END - FADE_START))
    if wipe_x <= 24:
        return layer

    fg = font("JetBrainsMono", 15, 500)
    fn = font("SpaceGrotesk", 66, 700)
    fs = font("Inter", 17, 400)
    fc = font("JetBrainsMono", 11, 500)

    # Greeting + caret.
    gx = 42
    gy = 76
    gw = draw_tracked(layer, gx, gy, shown, fg, (*CYAN, 255), tracking=3.4, stroke=0.9)
    if blink_on(t) or t < TYPE_END:
        cx = gx + gw + 3
        d = ImageDraw.Draw(layer)
        d.rectangle(
            [cx * SCALE, (gy - 15) * SCALE, (cx + 1.6) * SCALE, (gy + 2) * SCALE],
            fill=(*CYAN, 255),
        )

    # Name reveal.
    p1 = progress(t, NAME1_START, NAME1_END, out_cubic)
    p2 = progress(t, NAME2_START, NAME2_END, out_cubic)
    name_style = dict(fill=(*WHITE, 255), stroke=1.35, stroke_fill=(*INK, 215))
    if p1 > 0:
        drift = (1 - p1) * 18
        draw_tracked(layer, 40, 146 + drift, NAME[0], fn, **name_style)
    if p2 > 0:
        drift = (1 - p2) * 18
        draw_tracked(layer, 40, 208 + drift, NAME[1], fn, **name_style)

    # Subtitle, with a cyan separator.
    ps = progress(t, SUB_START, SUB_END)
    if ps > 0:
        drift = (1 - ps) * 10
        fs_ = font("Inter", 17, 400)
        d = ImageDraw.Draw(layer)
        left, right = SUBTITLE.split("|")
        x = 42
        by = 244 + drift
        d.text(
            (x * SCALE, by * SCALE),
            left,
            font=fs_,
            fill=(*SOFT, 255),
            anchor="ls",
            stroke_width=int(round(0.9 * SCALE)),
            stroke_fill=(*INK, 200),
        )
        x += fs_.getlength(left) / SCALE
        d.text(
            (x * SCALE, by * SCALE),
            "|",
            font=font("Inter", 17, 250),
            fill=(*CYAN, 255),
            anchor="ls",
            stroke_width=int(round(0.9 * SCALE)),
            stroke_fill=(*INK, 200),
        )
        x += fs_.getlength("|") / SCALE
        d.text(
            (x * SCALE, by * SCALE),
            right,
            font=fs_,
            fill=(*SOFT, 255),
            anchor="ls",
            stroke_width=int(round(0.9 * SCALE)),
            stroke_fill=(*INK, 200),
        )

    # Chips.
    pc1 = progress(t, CHIP1_START, CHIP1_END)
    pc2 = progress(t, CHIP2_START, CHIP2_END)
    fchip_text = fc
    d = ImageDraw.Draw(layer)

    def chip(x, text, p):
        if p <= 0:
            return 0
        drift = (1 - p) * 8
        tw = tracked_width(fchip_text, text, 0.4) / SCALE
        padx, hgt = 12, 32
        bw = tw + padx * 2
        by = 260 + drift
        d.rounded_rectangle(
            [x * SCALE, by * SCALE, (x + bw) * SCALE, (by + hgt) * SCALE],
            radius=16 * SCALE,
            outline=(*CYAN, 155),
            width=int(round(1.1 * SCALE)),
        )
        draw_tracked(
            layer,
            x + padx,
            by + 21,
            text,
            fchip_text,
            (*SOFT, 240),
            tracking=0.4,
            stroke=0.6,
            stroke_fill=(*INK, 190),
        )
        return bw

    b1 = chip(42, NIM, pc1)
    if b1:
        chip(42 + b1 + 10, KELAS, pc2)

    # Wipe mask.
    if wipe_x < W + 40:
        mask = Image.new("L", (RW, RH), 0)
        ImageDraw.Draw(mask).rectangle([0, 0, int(wipe_x * SCALE), RH], fill=255)
        layer.putalpha(Image.composite(layer.getchannel("A"), Image.new("L", (RW, RH), 0), mask))
        # Crisp wipe edge.
        if 24 < wipe_x < W:
            d = ImageDraw.Draw(layer)
            d.line(
                [(wipe_x * SCALE, 44 * SCALE), (wipe_x * SCALE, 300 * SCALE)],
                fill=(*CYAN, 170),
                width=SCALE,
            )

    return layer


# -------------------------------------------------------------------- compose


def render_layers(t: float, scan: bool = True) -> dict[str, Image.Image]:
    return {
        "decor": render_decor(t),
        "portrait": render_portrait(t, soft=True, scan=scan),
        "text": render_text(t),
    }


def down(layer: Image.Image) -> Image.Image:
    return layer.resize((W, H), Image.LANCZOS)


def composite(
    layers: dict[str, Image.Image],
    portrait_xy: tuple[int, int],
    size: tuple[int, int] = (RW, RH),
) -> Image.Image:
    base = Image.new("RGBA", size, (0, 0, 0, 0))
    base.alpha_composite(layers["decor"])
    base.alpha_composite(layers["portrait"], portrait_xy)
    base.alpha_composite(layers["text"])
    return base


def binarize(layer: Image.Image, threshold: int) -> Image.Image:
    arr = np.array(layer)
    keep = arr[..., 3] >= threshold
    out = np.zeros_like(arr)
    out[keep] = arr[keep]
    out[keep, 3] = 255
    return Image.fromarray(out, "RGBA")


# ------------------------------------------------------------------------ gif

FRAME_TIMES: list[int] = []


def frame_schedule() -> list[int]:
    times = list(range(0, 2000, 80))
    times += list(range(2000, 6000, 240))
    times += list(range(6000, 6600, 120))
    times = sorted(set(t for t in times if t < LOOP_MS))
    return times


def build_palette(frames: list[Image.Image], colors: int = 236) -> Image.Image:
    samples = []
    for fr in frames:
        arr = np.array(fr)
        opaque = arr[arr[..., 3] > 0][:, :3]
        if len(opaque):
            idx = np.linspace(0, len(opaque) - 1, min(60000, len(opaque))).astype(int)
            samples.append(opaque[idx])
    data = np.concatenate(samples)
    rng = np.random.default_rng(7)
    sel = data[rng.choice(len(data), size=min(len(data), 65536), replace=False)]
    grid = Image.fromarray(sel.reshape(256, 256, 3), "RGB")
    q = grid.quantize(colors=colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    raw = q.getpalette()[: colors * 3]

    brand = [CYAN, BLUE, SOFT, DEEP, WHITE, INK]
    pal: list[tuple[int, int, int]] = []
    for c in brand + [tuple(raw[i : i + 3]) for i in range(0, len(raw), 3)]:
        if c not in pal:
            pal.append(c)
    while len(pal) < 255:
        pal.append((0, 0, 0))
    pal = pal[:255] + [(255, 0, 255)]  # index 255 = transparent key
    flat = [v for c in pal for v in c]
    pimg = Image.new("P", (1, 1))
    pimg.putpalette(flat)
    return pimg


def build_gif() -> None:
    times = frame_schedule()
    portrait = load_portrait()

    def gif_layer(layer: Image.Image) -> Image.Image:
        return layer.resize((GIF_W, GIF_H), Image.LANCZOS)

    p_1x = portrait.resize(
        (round(portrait.width / SCALE * GIF_F), round(portrait.height / SCALE * GIF_F)),
        Image.LANCZOS,
    )
    pxy_g = (round((W - 40 - portrait.width / SCALE) * GIF_F), round((H - portrait.height / SCALE) * GIF_F))

    # Palette source: hero + a few distinct states.
    pal_frames = []
    for tt in (1200, 2500, 4200, 6300):
        ls = render_layers(tt)
        comp = composite(
            {
                "decor": gif_layer(ls["decor"]),
                "portrait": p_1x.copy(),
                "text": gif_layer(ls["text"]),
            },
            pxy_g,
            (GIF_W, GIF_H),
        )
        pal_frames.append(comp)
    palette_img = build_palette(pal_frames, colors=216)

    frames_p: list[Image.Image] = []
    delays: list[int] = []
    for i, t in enumerate(times):
        raw = render_layers(t)
        layers = {
            "decor": binarize(gif_layer(raw["decor"]), 30),
            "portrait": binarize(raw["portrait"].resize(p_1x.size, Image.LANCZOS), 108),
            "text": binarize(gif_layer(raw["text"]), 128),
        }
        comp = composite(layers, pxy_g, (GIF_W, GIF_H))
        # Global palette quantisation with a magenta transparent key.
        arr = np.array(comp)
        keyed = arr.copy()
        transparent = arr[..., 3] == 0
        keyed[..., :3][transparent] = (255, 0, 255)
        keyed[..., 3] = 255
        rgb = Image.fromarray(keyed[..., :3], "RGB")
        q = rgb.quantize(palette=palette_img, dither=Image.Dither.NONE)
        p = np.array(q).copy()
        p[transparent] = 255
        frame = Image.fromarray(p, "P")
        frame.putpalette(palette_img.getpalette())
        frames_p.append(frame)
        nxt = times[i + 1] if i + 1 < len(times) else LOOP_MS
        delays.append(max(20, nxt - t))

    out = ASSETS / "banner.gif"
    frames_p[0].save(
        out,
        save_all=True,
        append_images=frames_p[1:],
        duration=delays,
        loop=0,
        disposal=2,
        transparency=255,
        optimize=False,
    )
    print(f"gif: {out} frames={len(frames_p)} size={out.stat().st_size/1024:.1f} KB")


# ------------------------------------------------------------------------ png


def build_png() -> None:
    t = 4300
    raw = render_layers(t, scan=False)
    portrait = load_portrait()
    pxy = portrait_geometry(portrait)
    base = Image.new("RGBA", (RW, RH), (0, 0, 0, 0))
    base.alpha_composite(raw["decor"])
    # Soft cyan bloom behind the silhouette (full alpha only).
    m = Image.fromarray(np.array(portrait)[..., 3])
    m = m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(18))
    glow = Image.new("RGBA", portrait.size, (*CYAN, 0))
    glow.putalpha(m.point(lambda v: int(v * 0.11)))
    base.alpha_composite(glow, pxy)
    base.alpha_composite(raw["portrait"], pxy)
    base.alpha_composite(raw["text"])
    out = ASSETS / "banner.png"
    base.save(out, optimize=True)
    print(f"png: {out} {base.size} size={out.stat().st_size/1024:.1f} KB")


# ------------------------------------------------------------------ previews


def hexc(s: str) -> tuple[int, int, int]:
    s = s.lstrip("#")
    return tuple(int(s[i : i + 2], 16) for i in (0, 2, 4))


def build_previews() -> None:
    comp = Image.open(ASSETS / "banner.png").convert("RGBA")
    for name, bg in (("dark", "#0d1117"), ("light", "#ffffff")):
        canvas = Image.new("RGBA", comp.size, (*hexc(bg), 255))
        canvas.alpha_composite(comp)
        out = ASSETS / f"preview-{name}.png"
        canvas.convert("RGB").save(out, optimize=True)
        print(f"preview: {out}")


# ------------------------------------------------------------------------ svg


def svg_font_data() -> dict[str, str]:
    """Embedded WOFF2 subsets are produced by scripts/make_svg_fonts.py."""
    path = ASSETS / "svg-fonts.json"
    if not path.exists():
        return {}
    return json.loads(path.read_text())


def build_svg() -> None:
    t = 4300
    portrait = load_portrait()
    # Portrait with rim baked, kept at 2x for crisp rendering.
    p_soft = render_portrait(t, soft=True, scan=False)
    buf = io.BytesIO()
    p_soft.save(buf, format="PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()

    pw, ph = p_soft.width / SCALE, p_soft.height / SCALE
    px = W - 40 - pw
    py = H - ph
    sub = svg_font_data()
    fonts = sub.get("css", "")

    def esc(s: str) -> str:
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    def text_el(x, y, s, cls, fill, anchor="start", ls=0, stroke="#123B5A", sw=1.1):
        return (
            f'<text x="{x}" y="{y}" class="{cls}" fill="{fill}" text-anchor="{anchor}"'
            f' letter-spacing="{ls}" stroke="{stroke}" stroke-width="{sw}"'
            f' paint-order="stroke fill" stroke-opacity="0.85">{esc(s)}</text>'
        )

    name1 = text_el(40, 146, NAME[0], "name", "#FFFFFF", sw=2.7)
    name2 = text_el(40, 208, NAME[1], "name", "#FFFFFF", sw=2.7)
    greet = text_el(42, 76, GREETING, "greet", "#00E5FF", ls=3.4, sw=1.8)

    fs_ = font("Inter", 17, 400)
    fc = font("JetBrainsMono", 11, 500)
    left, right = SUBTITLE.split("|")
    left, right = left.rstrip(), right.lstrip()
    space = fs_.getlength(" ") / SCALE
    bar_x = 42 + fs_.getlength(left) / SCALE + space
    right_x = bar_x + fs_.getlength("|") / SCALE + space
    sub_html = (
        text_el(42, 244, left, "sub", "#75DFFF", sw=1.8)
        + text_el(round(bar_x, 1), 244, "|", "sub", "#00E5FF", sw=1.8)
        + text_el(round(right_x, 1), 244, right, "sub", "#75DFFF", sw=1.8)
    )

    caret_x = (42 + tracked_width(font("JetBrainsMono", 15, 500), GREETING, 3.4) / SCALE) + 3
    caret = f'<rect x="{caret_x:.1f}" y="61" width="1.6" height="17" fill="#00E5FF"/>'

    chip_w1 = tracked_width(fc, NIM, 0.4) / SCALE + 24
    chip_w2 = tracked_width(fc, KELAS, 0.4) / SCALE + 24
    chip2_x = 42 + chip_w1 + 10

    def bin_col(x, y, seed, count):
        s = binary_stream(seed, count)
        return "".join(
            f'<tspan x="{x}" y="{y + i * 12}">{s[i]}</tspan>' for i in range(count)
        )

    bin_html = (
        f'<text opacity="0.16" fill="#75DFFF" font-family="\'JetBrains Mono Banner\', monospace" font-size="9">{bin_col(3, 44, 11, 26)}</text>'
        f'<text opacity="0.13" fill="#75DFFF" font-family="\'JetBrains Mono Banner\', monospace" font-size="9">{bin_col(14, 62, 19, 24)}</text>'
        f'<text opacity="0.15" fill="#75DFFF" font-family="\'JetBrains Mono Banner\', monospace" font-size="9">{bin_col(1180, 34, 31, 26)}</text>'
        f'<text opacity="0.12" fill="#75DFFF" font-family="\'JetBrains Mono Banner\', monospace" font-size="9">{bin_col(1191, 74, 43, 22)}</text>'
    )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Muhammad Rezky Ayyriel Ramadhan — Cybersecurity Identity Banner</title>
<desc id="desc">Transparent cybersecurity banner: HALO, MR. — Muhammad Rezky Ayyriel Ramadhan, Mahasiswa Informatika, Universitas Teknologi Digital Indonesia, NIM 255410024, Kelas IF-1.</desc>
<defs>
  <style type="text/css"><![CDATA[
{fonts}
    .name {{ font-family: 'Space Grotesk Banner', 'Space Grotesk', 'Segoe UI', sans-serif; font-size: 66px; font-weight: 700; }}
    .greet {{ font-family: 'JetBrains Mono Banner', 'JetBrains Mono', 'Consolas', monospace; font-size: 15px; font-weight: 500; }}
    .sub {{ font-family: 'Inter Banner', 'Inter', 'Segoe UI', sans-serif; font-size: 17px; font-weight: 400; }}
    .chip {{ font-family: 'JetBrains Mono Banner', 'JetBrains Mono', 'Consolas', monospace; font-size: 11px; font-weight: 500; }}
  ]]></style>
  <radialGradient id="bloom" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#00E5FF" stop-opacity="0.13"/>
    <stop offset="50%" stop-color="#00E5FF" stop-opacity="0.05"/>
    <stop offset="100%" stop-color="#00E5FF" stop-opacity="0"/>
  </radialGradient>
</defs>
<g fill="none" stroke="#00E5FF" stroke-opacity="0.35">
  <path d="M22 36V22H36"/><path d="M1164 22H1178V36"/>
  <path d="M22 297V311H36"/><path d="M1164 311H1178V297"/>
  <path d="M772 86V296" stroke-opacity="0.13"/>
  <path d="M0 306H34V320H168V306H222" stroke-opacity="0.28"/>
  <path d="M0 196H16V158H30" stroke-opacity="0.2"/>
  <path d="M1020 0V26H1100V12H1160" stroke-opacity="0.22"/>
</g>
<g fill="#00E5FF">
  <circle cx="34" cy="320" r="2"/><circle cx="222" cy="306" r="2"/>
  <circle cx="16" cy="158" r="1.7"/><circle cx="1020" cy="26" r="1.7"/>
  <circle cx="1100" cy="26" r="1.6"/>
</g>
<g stroke="#00E5FF" stroke-opacity="0.14" fill="none">
  <circle cx="35" cy="320" r="6"/><circle cx="222" cy="306" r="6"/>
  <circle cx="986" cy="138" r="176" stroke-dasharray="5 9"/>
  <circle cx="986" cy="138" r="190" stroke-dasharray="2 13" stroke-opacity="0.1"/>
</g>
<g fill="#75DFFF" fill-opacity="0.42">
  <circle cx="566" cy="64" r="1.7"/><circle cx="690" cy="96" r="1.9"/>
  <circle cx="738" cy="158" r="1.6"/><circle cx="664" cy="206" r="2"/>
  <circle cx="742" cy="252" r="1.7"/><circle cx="610" cy="296" r="1.8"/>
  <circle cx="540" cy="300" r="2.1"/><circle cx="772" cy="120" r="1.5"/>
  <circle cx="784" cy="238" r="1.7"/><circle cx="634" cy="132" r="1.8"/>
</g>
<g fill="#75DFFF">
  {bin_html}
</g>
<g opacity="0.55">
  <rect x="782" y="152" width="10" height="1.4" fill="#00E5FF"/>
  <rect x="1162" y="152" width="12" height="1.4" fill="#00E5FF"/>
</g>
<ellipse cx="{px + pw/2:.1f}" cy="{py + ph*0.42:.1f}" rx="{pw*0.58:.1f}" ry="{ph*0.52:.1f}" fill="url(#bloom)"/>
<image x="{px:.1f}" y="{py:.1f}" width="{pw:.0f}" height="{ph:.0f}" href="data:image/png;base64,{b64}"/>
{greet}
{caret}
{name1}
{name2}
{sub_html}
<g>
  <rect x="42" y="260" width="{round(chip_w1, 1)}" height="32" rx="16" fill="none" stroke="#00E5FF" stroke-opacity="0.42"/>
  <rect x="{round(chip2_x, 1)}" y="260" width="{round(chip_w2, 1)}" height="32" rx="16" fill="none" stroke="#00E5FF" stroke-opacity="0.42"/>
  <text x="54" y="281" class="chip" fill="#75DFFF" letter-spacing="0.4" stroke="#123B5A" stroke-width="1.2" paint-order="stroke fill" stroke-opacity="0.7">{NIM}</text>
  <text x="{round(chip2_x + 12, 1)}" y="281" class="chip" fill="#75DFFF" letter-spacing="0.4" stroke="#123B5A" stroke-width="1.2" paint-order="stroke fill" stroke-opacity="0.7">{KELAS}</text>
</g>
</svg>
'''
    out = ASSETS / "banner.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"svg: {out} size={out.stat().st_size/1024:.1f} KB")


# ----------------------------------------------------------------------- main


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--png", action="store_true")
    ap.add_argument("--gif", action="store_true")
    ap.add_argument("--svg", action="store_true")
    ap.add_argument("--previews", action="store_true")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    do_all = args.all or not any([args.png, args.gif, args.svg, args.previews])
    if do_all or args.png:
        build_png()
    if do_all or args.gif:
        build_gif()
    if do_all or args.svg:
        build_svg()
    if do_all or args.previews:
        build_previews()


if __name__ == "__main__":
    main()
