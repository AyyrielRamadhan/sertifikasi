# Banner

Animated, fully transparent identity banner for the repository README.

| File | Size | Purpose |
| --- | --- | --- |
| `assets/banner.gif` | 1080 × 300, 1.18 MB | Primary animated banner (47 frames, 6.6 s, loops forever) |
| `assets/banner.png` | 2400 × 666, 391 KB | Static transparent fallback with soft alpha |
| `assets/banner.svg` | 1200 × 333, 366 KB | Editable vector source, fonts and portrait embedded |
| `assets/preview-dark.png` | 2400 × 666 | Legibility check on GitHub dark |
| `assets/preview-light.png` | 2400 × 666 | Legibility check on GitHub light |

The artwork is transparent end to end: no solid background, gradient plate,
card, or full-canvas decoration. The portrait is the real photo, cut out with
`rembg` and despilled; the face is never retouched or generated.

## Embed

Exact snippet — copy into the top of `README.md`:

```html
<p align="center">
  <img src="assets/banner.gif" alt="Muhammad Rezky Ayyriel Ramadhan — Mahasiswa Informatika, Universitas Teknologi Digital Indonesia" width="100%">
</p>
```

At GitHub's ~880 px content width the banner renders 880 × 244.

## Design

- Canvas: 1200 × 333 display units (3.6036:1), rendered at 2× and downsampled.
- Text left, portrait right, bottom-anchored, with a cyan rim light.
- Fonts: Space Grotesk 700 (name), Inter 400 (subtitle), JetBrains Mono
  500/400 (greeting, chips, binary stream).
- Palette: `#00E5FF`, `#168BFF`, `#FFFFFF`, `#75DFFF`, `#123B5A`.
- Content: `HALO, MR.` · `Muhammad Rezky Ayyriel Ramadhan` · `Mahasiswa
  Informatika | Universitas Teknologi Digital Indonesia` · `NIM 255410024` ·
  `Kelas IF-1`.

Animation timeline (all phases are part of the same 6.6 s loop):

| Time | Beat |
| --- | --- |
| 0.26–1.01 s | `HALO, MR.` types on, caret blinks |
| 1.04–1.66 s | Name fades in and rises, line by line |
| 1.56–2.00 s | Subtitle and chips reveal |
| 2.00–6.16 s | Ambient: portrait glow pulse, scan band, orbiting dashed rings, particles, binary edge columns, pulses travelling along the circuit traces |
| 6.16–6.46 s | Crisp right-to-left text wipe |
| 6.46–6.60 s | Blank hold, then the loop restarts seamlessly |

The portrait itself never moves; motion is light, scan, rings, and particles.
The GIF uses binary alpha (index-based transparency), while the PNG keeps soft
alpha for the glow.

### Light and dark themes

A single GIF is shipped. Text carries a restrained dark stroke/shadow so the
white name, cyan subtitle, and chips stay legible on both GitHub themes. On
light backgrounds the name reads as an outlined white face; on dark it reads as
solid white. This is the agreed adaptive-halo approach. No opaque plate is used.

## Rebuild

Requirements:

- Python 3.10 with `pillow`, `numpy`, `rembg`, `onnxruntime`, `fonttools`,
  `brotli`
- gifsicle 1.93+ (only for the final GIF size pass)
- Chrome or Edge (optional, for the SVG screenshot checks)

```powershell
# 1. Portrait cutout (only needed when assets/portrait-source.jpg changes)
python scripts/remove_bg.py

# 2. Static PNG + theme previews
python scripts/banner.py --png --previews

# 3. Font subsets for the self-contained SVG
python scripts/make_svg_fonts.py

# 4. Editable SVG
python scripts/banner.py --svg

# 5. Animated GIF (lossless first)
python scripts/banner.py --gif

# 6. Size pass; keeps the 1.2 MB budget at display size
python scripts/optimize_gif.py --lossy 24 --gifsicle "C:\path\to\gifsicle.exe"

# 7. Quality control
python scripts/verify.py
```

`banner.py --all` rebuilds PNG, GIF, SVG, and previews, but overwrites the
optimized GIF with the lossless version; run step 6 again afterwards.

`optimize_gif.py` looks for gifsicle via `--gifsicle`, the `GIFSICLE`
environment variable, or `PATH`. With npm:
`npm install gifsicle`, then point `--gifsicle` at
`node_modules/gifsicle/vendor/gifsicle.exe`.

## Quality control

`scripts/verify.py` writes `scripts/qc-report.json` and theme composites in
`scripts/qc/`, then exits non-zero if anything fails. It checks:

- 3.6:1 geometry for GIF, PNG, and SVG
- transparent corners, >70% transparent GIF frames, soft alpha in the PNG
- 6.6 s duration, endless loop, transparency flag on every GIF frame
- clean caret-only first frame, full text mid-loop, clean wipe at the end
- required text present, banned label absent, WOFF2 fonts and portrait embedded
- GIF under 2 MB

## Files

- `scripts/banner.py` — layout, motion, PNG/GIF/SVG and preview exporters
- `scripts/remove_bg.py` — background removal, despill, matte cleanup, checker preview
- `scripts/make_svg_fonts.py` — instantiates and subsets the variable fonts to WOFF2
- `scripts/optimize_gif.py` — gifsicle lossy pass
- `scripts/verify.py` — QC report and visual frames
- `scripts/preview.html` — 880 px dark/light browser preview
- `assets/portrait-source.jpg` — original photo
- `assets/portrait-cutout.png` — transparent bust used by the renderer
- `assets/svg-fonts.json` — generated WOFF2 subsets embedded into the SVG
- `assets/fonts/` — Space Grotesk, Inter, JetBrains Mono (SIL OFL 1.1)
