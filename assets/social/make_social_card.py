"""Generate the GitHub repo social-preview card (og:image).

GitHub uses this image (Settings -> General -> Social preview, 1280x640
recommended) as the link-unfurl thumbnail on LinkedIn, Facebook, Slack,
Twitter/X, etc. Without one set, GitHub auto-generates a generic card that
can pull in the owner's avatar - this replaces that with the app's own logo,
name and tagline.

Run:  .venv/Scripts/python.exe assets/social/make_social_card.py
Outputs: assets/social/social-preview.png (upload this by hand at
GitHub.com -> repo -> Settings -> General -> Social preview -> Edit -> the
image itself can't be set via git/API, only through that page).
"""

from __future__ import annotations

import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_DIR = Path(__file__).resolve().parent
LOGO = ROOT / "assets" / "icon" / "icon-1024.png"

W, H = 1280, 640

# "Chain of Custody" brand palette (branding/BRAND.md).
NAVY = (13, 27, 42, 255)
NAVY_2 = (19, 36, 58, 255)
LINE = (42, 63, 90, 255)
INK = (238, 242, 247, 255)
INK_2 = (169, 182, 196, 255)
MINT = (46, 196, 166, 255)

FONT_DIR = Path("/System/Library/Fonts/Supplemental")
TITLE_FONT = FONT_DIR / "Arial Bold.ttf"
BODY_FONT = FONT_DIR / "Arial.ttf"
BRAND_WOFF2 = ROOT / "app" / "static" / "fonts" / "SpaceGrotesk-600.woff2"


def brand_title_font(size: int) -> ImageFont.FreeTypeFont:
    """Space Grotesk if fontTools+brotli can unpack the bundled WOFF2, else Arial Bold."""
    try:
        import io
        from fontTools.ttLib import TTFont
        f = TTFont(str(BRAND_WOFF2))
        f.flavor = None
        buf = io.BytesIO()
        f.save(buf)
        buf.seek(0)
        return ImageFont.truetype(buf, size)
    except Exception:
        return font(TITLE_FONT, size)


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def wrap_to_width(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def main() -> int:
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # Mint rule along the bottom edge, echoing the README banner.
    d.rectangle([0, H - 8, W, H], fill=MINT)

    # ---- logo, left side ----------------------------------------------
    card_size = 360
    card_x, card_y = 96, (H - card_size) // 2 - 4
    d.rounded_rectangle([card_x - 2, card_y - 2, card_x + card_size + 2, card_y + card_size + 2],
                        radius=84, fill=LINE)
    logo = Image.open(LOGO).convert("RGBA")
    # icon-1024.png has a 4% transparent margin; crop it so the tile is full-bleed.
    m = int(logo.width * 0.04)
    logo = logo.crop((m, m, logo.width - m, logo.height - m)).resize((card_size, card_size), Image.LANCZOS)
    img.paste(logo, (card_x, card_y), logo)

    # ---- text, right side ----------------------------------------------
    text_x = card_x + card_size + 76
    text_max_width = W - text_x - 70

    d.text((text_x, 150), "Local Scribe", font=brand_title_font(92), fill=INK)

    tag_fnt = font(BODY_FONT, 34)
    tagline = ("Free, open-source AI transcription, translation and transcript "
               "review for researchers. Runs entirely on your own computer.")
    y = 278
    for line in wrap_to_width(d, tagline, tag_fnt, text_max_width):
        d.text((text_x, y), line, font=tag_fnt, fill=INK_2)
        y += 48

    chip_fnt = font(TITLE_FONT, 26)
    y += 26
    d.text((text_x, y), "Full data custody  ·  Zero uploads  ·  UIC TRAILblazer Lab", font=chip_fnt, fill=MINT)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / "social-preview.png"
    img.save(out_path, format="PNG", optimize=True)
    print(f"wrote {out_path} ({W}x{H})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
