"""Quality control for the delivered banner assets.

Checks geometry, transparency, animation metadata, text content and produces
frame composites on the two GitHub themes for visual inspection.

Usage:
    python scripts/verify.py
Exit code 0 when every check passes, 1 otherwise.
The JSON report is written to scripts/qc-report.json.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageSequence

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
QC = ROOT / "scripts" / "qc"

BANNED = ["PORTOFOLIO " + "AKADEMIK", "PORTOFOLIO " + "AKADEMIK · 2026"]
REQUIRED = [
    "HALO, MR.",
    "Muhammad Rezky Ayyriel Ramadhan",
    "Mahasiswa Informatika",
    "Universitas Teknologi Digital Indonesia",
    "255410024",
    "IF-1",
]

TARGET_RATIO = 3.6
TARGET_LOOP_MS = 6600


def alpha_stats(im: Image.Image) -> dict:
    a = np.array(im.convert("RGBA"))[..., 3]
    return {
        "size": list(im.size),
        "ratio": round(im.width / im.height, 4),
        "transparent_pct": round(float((a == 0).mean() * 100), 2),
        "opaque_pct": round(float((a == 255).mean() * 100), 2),
        "corners": [int(a[0, 0]), int(a[0, -1]), int(a[-1, 0]), int(a[-1, -1])],
        "partial_alpha": bool(((a > 0) & (a < 255)).any()),
        "min_alpha": int(a.min()),
        "max_alpha": int(a.max()),
    }


def text_area_opaque(im: Image.Image) -> int:
    """Opaque pixels in the identity block (left 65%, top 80%)."""
    a = np.array(im.convert("RGBA"))[..., 3]
    return int((a[: int(im.height * 0.8), : int(im.width * 0.65)] > 0).sum())


def gce_flags(data: bytes) -> list[tuple[int, int]]:
    """Return (packed, transparent_index) for every Graphic Control Extension."""
    out = []
    i = 0
    while True:
        j = data.find(b"\x21\xf9\x04", i)
        if j < 0:
            return out
        out.append((data[j + 3], data[j + 4]))
        i = j + 3


def main() -> int:
    report: dict = {}
    issues: list[str] = []

    # ------------------------------------------------------------------ gif
    gif_path = ASSETS / "banner.gif"
    gif = Image.open(gif_path)
    frames: list[Image.Image] = []
    durations: list[int] = []
    for fr in ImageSequence.Iterator(gif):
        durations.append(int(fr.info.get("duration", 0)))
        frames.append(fr.convert("RGBA").copy())

    total_ms = sum(durations)
    first = alpha_stats(frames[0])
    mid = alpha_stats(frames[len(frames) // 2])
    last = alpha_stats(frames[-1])
    gces = gce_flags(gif_path.read_bytes())
    text_first = text_area_opaque(frames[0])
    text_mid = text_area_opaque(frames[len(frames) // 2])
    text_last = text_area_opaque(frames[-1])

    report["gif"] = {
        "size": list(gif.size),
        "ratio": round(gif.width / gif.height, 4),
        "frames": len(frames),
        "duration_ms": total_ms,
        "fps_avg": round(len(frames) / (total_ms / 1000), 2),
        "loop": gif.info.get("loop"),
        "transparency_index": gces[0][1] if gces else None,
        "gce_count": len(gces),
        "gce_transparency_flags": sorted({p & 1 for p, _ in gces}),
        "gce_transparent_indexes": sorted({i for _, i in gces}),
        "file_kb": round(gif_path.stat().st_size / 1024, 1),
        "transparent_pct": mid["transparent_pct"],
        "corners": mid["corners"],
        "partial_alpha": mid["partial_alpha"],
        "frames_with_alpha0": sum(1 for f in frames if int(np.array(f)[..., 3].min()) == 0),
        "text_px_first": text_first,
        "text_px_mid": text_mid,
        "text_px_last": text_last,
    }

    if abs(gif.width / gif.height - TARGET_RATIO) > 0.05:
        issues.append("GIF aspect ratio is not ~3.6:1")
    if gif.info.get("loop") != 0:
        issues.append("GIF does not loop forever")
    if not 5800 <= total_ms <= 7200:
        issues.append(f"GIF duration {total_ms} ms is outside the 6.6 s target")
    if any(s["corners"] != [0, 0, 0, 0] for s in (first, mid, last)):
        issues.append("GIF corners are not transparent")
    if mid["transparent_pct"] < 70:
        issues.append("GIF is not mostly transparent")
    if report["gif"]["frames_with_alpha0"] != len(frames):
        issues.append("Some GIF frames contain no transparent pixels")
    if report["gif"]["gce_count"] != len(frames) or report["gif"]["gce_transparency_flags"] != [1]:
        issues.append("A GIF frame lacks the transparency flag")
    if text_last > 0.25 * text_mid or text_mid < 15000:
        issues.append("Text wipe/loop reset is not clean")
    if text_first > 0.25 * text_mid:
        issues.append("First frame should only show the caret, not the full text")
    if gif_path.stat().st_size > 2 * 1024 * 1024:
        issues.append("GIF exceeds the 2 MB budget")

    # ------------------------------------------------------------------ png
    png_path = ASSETS / "banner.png"
    png = Image.open(png_path)
    report["png"] = alpha_stats(png) | {
        "file_kb": round(png_path.stat().st_size / 1024, 1)
    }
    if not report["png"]["partial_alpha"]:
        issues.append("PNG has no soft alpha (hard cutout edge)")
    if report["png"]["corners"] != [0, 0, 0, 0]:
        issues.append("PNG corners are not transparent")

    # ------------------------------------------------------------------ svg
    svg_path = ASSETS / "banner.svg"
    svg = svg_path.read_text(encoding="utf-8")
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    report["svg"] = {
        "file_kb": round(svg_path.stat().st_size / 1024, 1),
        "viewBox": [float(v) for v in vb.groups()] if vb else None,
        "fonts_embedded": svg.count("data:font/woff2;base64,"),
        "portrait_embedded": "data:image/png;base64," in svg,
        "required_present": {r: (r in svg) for r in REQUIRED},
    }
    if not vb:
        issues.append("SVG has no viewBox")
    else:
        w, h = map(float, vb.groups())
        if abs(w / h - TARGET_RATIO) > 0.05:
            issues.append("SVG aspect ratio is not ~3.6:1")
    if report["svg"]["fonts_embedded"] < 3:
        issues.append("SVG fonts are not embedded as WOFF2")
    if not report["svg"]["portrait_embedded"]:
        issues.append("SVG does not embed the portrait")
    for r in REQUIRED:
        if r not in svg:
            issues.append(f"SVG is missing text: {r}")

    # ------------------------------------------------------------ text audit
    banned_hits = []
    required_hits: dict[str, bool] = {r: False for r in REQUIRED}
    for p in ROOT.rglob("*"):
        if p.is_dir() or ".git" in p.parts or "qc" in p.parts:
            continue
        if p.name in {"verify.py", "qc-report.json"}:
            continue
        if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".ttf", ".woff2", ".ico"}:
            continue
        try:
            txt = p.read_text(encoding="utf-8")
        except Exception:
            continue
        for b in BANNED:
            if b in txt:
                banned_hits.append(f"{p.relative_to(ROOT)}: {b}")
        for r in REQUIRED:
            if r in txt:
                required_hits[r] = True
    report["text"] = {"banned_hits": banned_hits, "required_present": required_hits}
    if banned_hits:
        issues.append(f"Banned text found: {banned_hits}")
    if not all(required_hits.values()):
        issues.append("Required identity text missing from source files")

    # -------------------------------------------------------------- visuals
    QC.mkdir(exist_ok=True)
    picks = [0, 800, 1400, 2600, 4300, 6100]
    for theme, bg in (("dark", (13, 17, 23, 255)), ("light", (255, 255, 255, 255))):
        for t in picks:
            acc, idx = 0, 0
            for i, dur in enumerate(durations):
                if acc <= t < acc + dur:
                    idx = i
                    break
                acc += dur
            else:
                idx = len(frames) - 1
            canvas = Image.new("RGBA", gif.size, bg)
            canvas.alpha_composite(frames[idx])
            canvas.convert("RGB").save(QC / f"{theme}-{idx:03d}.png")
        sheet = Image.new("RGB", (gif.width * 3, gif.height * 2), bg[:3])
        for k, idx in enumerate([0, 10, 17, 25, 35, len(frames) - 1]):
            cell = Image.new("RGBA", gif.size, bg)
            cell.alpha_composite(frames[idx])
            sheet.paste(cell.convert("RGB"), ((k % 3) * gif.width, (k // 3) * gif.height))
        sheet.save(QC / f"sheet-{theme}.png")

    report["checks"] = {"pass": not issues, "issues": issues}
    out = ROOT / "scripts" / "qc-report.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if not issues else 1


if __name__ == "__main__":
    raise SystemExit(main())
