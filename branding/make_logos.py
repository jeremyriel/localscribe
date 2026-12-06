#!/usr/bin/env python3
"""Build Local Scribe's logo lockups as self-contained SVGs (text outlined).

The wordmark is set in Space Grotesk SemiBold and the tagline in Inter. Both
are converted to vector paths, so the SVGs render identically on GitHub, in
docs and in slides without the fonts installed.

Requires: pip install fonttools brotli
Run:      python branding/make_logos.py
Outputs:  branding/logo/*.svg
"""
from __future__ import annotations

import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "assets" / "icon"))
import make_icons as mk  # noqa: E402  (shared mark geometry and colours)

OUT = HERE / "logo"
WORD_FONT = ROOT / "app" / "static" / "fonts" / "SpaceGrotesk-600.woff2"
TAG_FONT = HERE / "fonts" / "Inter-400.woff2"

NAVY, MINT = mk.NAVY, mk.MINT
INK_LIGHT = "#0d1b2a"      # on light backgrounds
INK_DARK = "#eef2f7"       # on dark backgrounds
MUTED_LIGHT = "#52606d"
MUTED_DARK = "#a9b6c4"
TAGLINE = "Private, offline transcription for research"


def text_path(font: TTFont, text: str, size: float, x: float, baseline: float,
              tracking: float = 0.0) -> tuple[str, float]:
    """SVG path data for `text`, plus the advance width, in output units."""
    cmap = font.getBestCmap()
    gs = font.getGlyphSet()
    hmtx = font["hmtx"]
    scale = size / font["head"].unitsPerEm
    pen = SVGPathPen(gs)
    cursor = 0.0
    names = [cmap[ord(ch)] for ch in text]
    kern = _kerning(font)
    for i, name in enumerate(names):
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + cursor, baseline))
        gs[name].draw(tp)
        cursor += hmtx[name][0] * scale + tracking
        if i + 1 < len(names):
            cursor += kern.get((name, names[i + 1]), 0) * scale
    return pen.getCommands(), cursor - tracking


def _kerning(font: TTFont) -> dict:
    """Pair kerning from GPOS format-1 pair tables (enough for a wordmark)."""
    pairs: dict = {}
    if "GPOS" not in font:
        return pairs
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if getattr(st, "LookupType", None) != 2 or st.Format != 1:
                continue
            firsts = st.Coverage.glyphs
            for first, ps in zip(firsts, st.PairSet):
                for rec in ps.PairValueRecord:
                    v = rec.Value1
                    if v is not None and getattr(v, "XAdvance", 0):
                        pairs.setdefault((first, rec.SecondGlyph), v.XAdvance)
    return pairs


def mark_group(x: float, y: float, size: float) -> str:
    """The icon mark (from make_icons.svg) placed at x,y and scaled to `size`."""
    body = mk.svg().split("</desc>", 1)[1].rsplit("</svg>", 1)[0]
    return f'<g transform="translate({x:g} {y:g}) scale({size / 64:g})">{body}</g>'


def horizontal(dark: bool, tagline: bool = True) -> str:
    word = TTFont(WORD_FONT)
    tag = TTFont(TAG_FONT)
    ink = INK_DARK if dark else INK_LIGHT
    muted = MUTED_DARK if dark else MUTED_LIGHT
    mark = 120
    gap = 34
    wx = mark + gap
    word_size = 84
    wpath, wwidth = text_path(word, "Local Scribe", word_size, wx, 78 if tagline else 88, tracking=-1.2)
    parts = [mark_group(0, 0, mark), f'<path d="{wpath}" fill="{ink}"/>']
    width = wx + wwidth
    if tagline:
        tpath, twidth = text_path(tag, TAGLINE, 25.5, wx + 3, 114)
        parts.append(f'<path d="{tpath}" fill="{muted}"/>')
        width = max(width, wx + 3 + twidth)
    width = round(width + 4)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {mark}" width="{width}" height="{mark}" '
            f'role="img" aria-label="Local Scribe: {TAGLINE}"><title>Local Scribe</title>{"".join(parts)}</svg>\n')


def stacked(dark: bool) -> str:
    word = TTFont(WORD_FONT)
    ink = INK_DARK if dark else INK_LIGHT
    mark = 160
    wpath, wwidth = text_path(word, "Local Scribe", 64, 0, 0, tracking=-1)
    width = round(max(mark, wwidth) + 8)
    wx = (width - wwidth) / 2
    wpath, _ = text_path(word, "Local Scribe", 64, wx, mark + 76, tracking=-1)
    height = mark + 92
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'role="img" aria-label="Local Scribe"><title>Local Scribe</title>'
            f'{mark_group((width - mark) / 2, 0, mark)}<path d="{wpath}" fill="{ink}"/></svg>\n')


def banner(dark: bool) -> str:
    """Wide README banner: the horizontal lockup centred on a soft card."""
    lock = horizontal(dark)
    inner_w = int(lock.split('width="')[1].split('"')[0])
    w, h = 1280, 300
    bg = "#13243a" if dark else "#f5f7fb"
    line = "#2a3f5a" if dark else "#dde3ec"
    body = lock.split("</title>", 1)[1].rsplit("</svg>", 1)[0]
    scale = 800 / inner_w
    x = (w - inner_w * scale) / 2
    y = (h - 120 * scale) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="Local Scribe: {TAGLINE}"><title>Local Scribe</title>'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="24" fill="{bg}" stroke="{line}" stroke-width="2"/>'
            f'<rect x="{w / 2 - 60}" y="{h - 14}" width="120" height="4" rx="2" fill="{MINT}"/>'
            f'<g transform="translate({x:g} {y:g}) scale({scale:g})">{body}</g></svg>\n')


def main() -> None:
    OUT.mkdir(exist_ok=True)
    files = {
        "local-scribe-horizontal.svg": horizontal(False),
        "local-scribe-horizontal-dark.svg": horizontal(True),
        "local-scribe-horizontal-notag.svg": horizontal(False, tagline=False),
        "local-scribe-horizontal-notag-dark.svg": horizontal(True, tagline=False),
        "local-scribe-stacked.svg": stacked(False),
        "local-scribe-stacked-dark.svg": stacked(True),
        "local-scribe-banner.svg": banner(False),
        "local-scribe-banner-dark.svg": banner(True),
        "local-scribe-mark.svg": mk.svg(),
    }
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
        print("wrote", (OUT / name).relative_to(ROOT))


if __name__ == "__main__":
    main()
