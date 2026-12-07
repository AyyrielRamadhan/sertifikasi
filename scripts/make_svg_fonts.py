"""Create tiny WOFF2 subsets for the self-contained banner.svg.

The SVG must render identically on GitHub, where external font requests are
blocked. We instantiate the variable fonts at the exact weights used, subset
them to the banner's glyphs, and embed them as data URIs in @font-face rules.

Usage:
    python scripts/make_svg_fonts.py
"""

from __future__ import annotations

import base64
import json
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

TEXT = (
    "HALO, MR."
    "Muhammad Rezky Ayyriel Ramadhan"
    "Mahasiswa Informatika Universitas Teknologi Digital Indonesia"
    "NIM 255410024 Kelas IF-1"
    "|:./-—"
    "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
)

FACES = [
    ("SpaceGrotesk", {"wght": 700}, "Space Grotesk Banner", 700),
    ("Inter", {"wght": 400, "opsz": 17}, "Inter Banner", 400),
    ("JetBrainsMono", {"wght": 400}, "JetBrains Mono Banner", 400),
    ("JetBrainsMono", {"wght": 500}, "JetBrains Mono Banner", 500),
]


def build_face(source: str, axes: dict, family: str, weight: int) -> str:
    font = TTFont(FONTS / f"{source}.ttf")
    if "fvar" in font:
        font = instantiateVariableFont(font, axes, inplace=False, updateFontNames=True)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.desubroutinize = True
    opts.layout_features = ["kern", "liga", "calt"]
    opts.name_IDs = ["*"]
    opts.notdef_outline = True
    ss = subset.Subsetter(options=opts)
    ss.populate(text=TEXT)
    ss.subset(font)
    font.flavor = "woff2"
    import io

    buf = io.BytesIO()
    font.save(buf)
    b64 = base64.b64encode(buf.getvalue()).decode()
    print(f"{family} {weight}: {len(buf.getvalue())/1024:.1f} KB")
    return (
        "    @font-face {"
        f"font-family:'{family}';font-style:normal;font-weight:{weight};"
        "font-display:block;"
        f"src:url(data:font/woff2;base64,{b64}) format('woff2');"
        "}"
    )


def main() -> None:
    css = "\n".join(build_face(*f) for f in FACES)
    out = ROOT / "assets" / "svg-fonts.json"
    out.write_text(json.dumps({"css": css}, indent=1))
    print(f"wrote {out} ({out.stat().st_size/1024:.1f} KB)")


if __name__ == "__main__":
    main()
