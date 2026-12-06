"""Shrink the documentation screenshots: 256-colour palettes, no dithering.

UI screenshots have few colours, so this typically saves 50-65% with no
visible change to text. Run after the capture stages.
"""
from pathlib import Path

from PIL import Image

from common import SHOTS

before = after = 0
for path in sorted(SHOTS.rglob("*.png")):
    before += path.stat().st_size
    image = Image.open(path)
    if image.mode != "P":
        image = image.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT,
                                              dither=Image.Dither.NONE)
        image.save(path, "PNG", optimize=True)
    after += path.stat().st_size
print(f"screenshots: {before / 1e6:.1f} MB -> {after / 1e6:.1f} MB")
