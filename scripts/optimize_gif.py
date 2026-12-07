"""Lossy GIF optimization (used for the shipped banner).

The renderer emits a lossless GIF first; gifsicle then trims it to ~1.2 MB
without visible loss at README display size.

Requires gifsicle. Resolution order:
  1. --gifsicle PATH
  2. GIFSICLE environment variable
  3. gifsicle on PATH

Usage:
    python scripts/optimize_gif.py [--lossy 24] [--input assets/banner.gif]
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find_gifsicle(explicit: str | None) -> str | None:
    if explicit:
        return explicit
    env = os.environ.get("GIFSICLE")
    if env:
        return env
    return shutil.which("gifsicle")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gifsicle")
    ap.add_argument("--input", default=str(ROOT / "assets" / "banner.gif"))
    ap.add_argument("--output", default=None)
    ap.add_argument("--lossy", type=int, default=24)
    args = ap.parse_args()

    exe = find_gifsicle(args.gifsicle)
    if exe and not Path(exe).exists():
        exe = shutil.which(exe)
    if not exe or not Path(exe).exists():
        print("gifsicle not found; skipping optimization.", file=sys.stderr)
        return 1

    src = Path(args.input)
    dst = Path(args.output) if args.output else src
    fd, tmp_name = tempfile.mkstemp(suffix=".gif")
    os.close(fd)
    tmp = Path(tmp_name)
    cmd = [exe, "-O3", f"--lossy={args.lossy}", "-o", str(tmp), str(src)]
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)
    tmp.replace(dst)
    print(f"optimized: {dst} {dst.stat().st_size / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
