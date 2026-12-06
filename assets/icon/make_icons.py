"""Generate Local Scribe's icon set from the "Chain of Custody" mark.

The mark is a padlock whose body holds a waveform: recordings stay locked on
your own computer. It is drawn on a 64-unit grid, in two forms that share
exactly the same geometry:

* icon.svg: the vector, used by the web UI, README and docs.
* PNG / ICO / ICNS: rasterised here with Pillow at 4x supersampling, so no
  SVG renderer is needed.

Run:  .venv/bin/python assets/icon/make_icons.py   (Windows: .venv/Scripts/python.exe)
Outputs go to app/static/icon/ and assets/icon/. The palette and the
concept's rationale are in branding/BRAND.md.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent.parent
STATIC_ICON = ROOT / "app" / "static" / "icon"
ASSET_ICON = ROOT / "assets" / "icon"

NAVY = "#0d1b2a"   # tile
MINT = "#2ec4a6"   # lock

# --- geometry on the 64-unit grid (shared by SVG and raster) ---------------
TILE_RADIUS = 14
SHACKLE = dict(left=22, right=42, top_cy=21, r=10, bottom=29, width=5)
BODY = (13, 28, 51, 54, 5)                     # x0, y0, x1, y1, radius
BARS_X = (20.5, 25, 29.5, 34, 38.5, 43)
BARS_H = (5, 10, 15, 8, 12, 5)
BARS_CY, BARS_W = 41, 2.8


def svg(title: str = "Local Scribe") -> str:
    s = SHACKLE
    bars = "".join(
        f'<rect x="{x - BARS_W / 2:g}" y="{BARS_CY - h / 2:g}" width="{BARS_W:g}" '
        f'height="{h:g}" rx="{BARS_W / 2:g}" fill="{NAVY}"/>'
        for x, h in zip(BARS_X, BARS_H)
    )
    x0, y0, x1, y1, r = BODY
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="{title}">
  <title>{title}</title>
  <desc>A padlock holding a sound waveform: recordings stay locked on your own computer.</desc>
  <rect width="64" height="64" rx="{TILE_RADIUS}" fill="{NAVY}"/>
  <path d="M{s['left']} {s['bottom']} V{s['top_cy']} a{s['r']} {s['r']} 0 0 1 {s['right'] - s['left']} 0 V{s['bottom']}" fill="none" stroke="{MINT}" stroke-width="{s['width']}"/>
  <rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="{r}" fill="{MINT}"/>
  {bars}
</svg>
"""


def render(size: int, inset: float = 0.0) -> Image.Image:
    """Rasterise the mark. `inset` is transparent padding as a fraction of size."""
    ss = 4
    big = size * ss
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = big * inset
    k = (big - 2 * pad) / 64                       # grid unit in pixels

    def P(v: float) -> float:
        return pad + v * k

    d.rounded_rectangle([P(0), P(0), P(64), P(64)], radius=TILE_RADIUS * k, fill=NAVY)

    s = SHACKLE
    w = s["width"] * k
    cx = (s["left"] + s["right"]) / 2
    # Arc: half-ring centred on the shackle's crown.
    d.arc([P(cx - s["r"] - s["width"] / 2), P(s["top_cy"] - s["r"] - s["width"] / 2),
           P(cx + s["r"] + s["width"] / 2), P(s["top_cy"] + s["r"] + s["width"] / 2)],
          start=180, end=360, fill=MINT, width=round(w))
    for x in (s["left"], s["right"]):
        d.rectangle([P(x - s["width"] / 2), P(s["top_cy"]), P(x + s["width"] / 2), P(s["bottom"])], fill=MINT)

    x0, y0, x1, y1, r = BODY
    d.rounded_rectangle([P(x0), P(y0), P(x1), P(y1)], radius=r * k, fill=MINT)
    for x, h in zip(BARS_X, BARS_H):
        d.rounded_rectangle([P(x - BARS_W / 2), P(BARS_CY - h / 2), P(x + BARS_W / 2), P(BARS_CY + h / 2)],
                            radius=BARS_W / 2 * k, fill=NAVY)
    return img.resize((size, size), Image.LANCZOS)


def main() -> int:
    STATIC_ICON.mkdir(parents=True, exist_ok=True)
    ASSET_ICON.mkdir(parents=True, exist_ok=True)

    sizes = (16, 24, 32, 48, 64, 128, 180, 256, 512, 1024)
    images = {}
    for size in sizes:
        # Small sizes fill the canvas so the lock stays legible; large sizes
        # keep a little breathing room like other desktop app icons.
        images[size] = render(size, inset=0.0 if size <= 64 else 0.04)
        images[size].save(STATIC_ICON / f"icon-{size}.png", optimize=True)

    images[256].save(
        STATIC_ICON / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )

    # macOS: Big Sur-style icons sit inside a ~10% transparent margin.
    mac = render(1024, inset=0.098)
    try:
        mac.save(ASSET_ICON / "icon.icns", format="ICNS")
    except Exception as exc:  # pragma: no cover - platform dependent
        print(f"note: .icns not written ({exc}); PNG set is available instead")

    images[1024].save(ASSET_ICON / "icon-1024.png", optimize=True)
    for target in (STATIC_ICON / "icon.svg", ASSET_ICON / "icon.svg"):
        target.write_text(svg(), encoding="utf-8")

    print(f"wrote {len(sizes)} PNG sizes, favicon.ico, icon.icns and icon.svg")
    return 0


if __name__ == "__main__":
    sys.exit(main())
