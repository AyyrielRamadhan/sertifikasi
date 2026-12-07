"""Remove the studio background from the portrait and produce a clean cutout.

Usage:
    python scripts/remove_bg.py [--model isnet-general-use] [--matting]

The original photograph is never retouched: this only estimates an alpha
matte, then cleans the matte (despill + edge decontamination) without
touching facial pixels inside the silhouette.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def despill(rgb: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Pull background colour out of semi-transparent edge pixels.

    The studio backdrop is a warm grey; sampling its colour near the
    silhouette lets us un-mix it from the 0 < alpha < 1 fringe.
    """
    out = rgb.astype(np.float32)
    fringe = (alpha > 0.02) & (alpha < 0.98)
    if not fringe.any():
        return rgb
    # Background estimate: median colour of fully transparent neighbourhood.
    bg = np.array([112, 108, 104], dtype=np.float32)
    a = np.clip(alpha[fringe][:, None], 0.0, 1.0)
    # un-premultiply: observed = a*fg + (1-a)*bg  ->  fg = (observed-(1-a)*bg)/a
    fg = (out[fringe] - (1.0 - a) * bg) / np.maximum(a, 0.15)
    out[fringe] = np.clip(fg, 0, 255)
    # Small chroma neutralisation on the fringe to kill grey halos.
    lum = out[fringe].mean(axis=1, keepdims=True)
    out[fringe] = lum + (out[fringe] - lum) * 0.92
    return np.clip(out, 0, 255).astype(np.uint8)


def clean_matte(alpha: np.ndarray) -> np.ndarray:
    """Kill stray specks, keep hair detail."""
    a = (np.clip(alpha, 0, 255)).astype(np.uint8)
    # Close tiny pinholes inside the subject, then re-open the exterior.
    im = Image.fromarray(a)
    im = im.filter(ImageFilter.MedianFilter(3))
    a = np.array(im).copy()
    a[a < 8] = 0
    a[a > 247] = 255
    return a


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="isnet-general-use")
    ap.add_argument("--matting", action="store_true")
    ap.add_argument("--input", default=str(ASSETS / "portrait-source.jpg"))
    ap.add_argument("--output", default=str(ASSETS / "portrait-cutout.png"))
    args = ap.parse_args()

    from rembg import new_session, remove

    src = Image.open(args.input).convert("RGB")
    print(f"source: {src.size[0]}x{src.size[1]}")

    session = new_session(args.model)
    kwargs = dict(
        session=session,
        alpha_matting=args.matting,
        alpha_matting_foreground_threshold=240,
        alpha_matting_background_threshold=10,
        alpha_matting_erode_size=8,
        post_process_mask=False,
    )
    cut = remove(src, **kwargs).convert("RGBA")
    arr = np.array(cut)
    alpha = clean_matte(arr[..., 3])
    rgb = despill(arr[..., :3], alpha / 255.0)
    cut = Image.fromarray(np.dstack([rgb, alpha]), "RGBA")

    # Trim empty margins but keep a couple of pixels of breathing room.
    bbox = cut.getbbox()
    x0, y0, x1, y1 = bbox
    cut = cut.crop((max(0, x0 - 2), max(0, y0 - 2), min(cut.width, x1 + 2), min(cut.height, y1 + 2)))

    cut.save(args.output)
    meta = {
        "model": args.model,
        "matting": args.matting,
        "source_size": src.size,
        "cutout_size": cut.size,
        "alpha_bbox_in_source": [x0, y0, x1, y1],
        "transparent_px": int((np.array(cut)[..., 3] == 0).sum()),
        "opaque_px": int((np.array(cut)[..., 3] == 255).sum()),
    }
    (ASSETS / "portrait-cutout.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))

    # Checker preview for visual QC.
    checker = Image.new("RGBA", cut.size, (24, 30, 38, 255))
    step = 24
    px = checker.load()
    for yy in range(0, cut.height, step):
        for xx in range(0, cut.width, step):
            if (xx // step + yy // step) % 2 == 0:
                for j in range(yy, min(yy + step, cut.height)):
                    for i in range(xx, min(xx + step, cut.width)):
                        px[i, j] = (34, 42, 52, 255)
    checker.alpha_composite(cut)
    checker.convert("RGB").save(ASSETS / "portrait-cutout-checker.png")


if __name__ == "__main__":
    main()
