#!/usr/bin/env python3
"""Generate branding/concepts.html: 20 brand concepts for Local Scribe.

Run:  python3 branding/make_concepts.py
The page is fully local: fonts come from branding/fonts/ (SIL OFL, from Google
Fonts), and every logo mark is inline SVG drawn below.
"""
from __future__ import annotations

import html
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent

# --------------------------------------------------------------- colour maths

def _hex(c: str) -> tuple[float, float, float]:
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore


def _lum(c: str) -> float:
    def ch(v: float) -> float:
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in _hex(c))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def mix(a: str, b: str, t: float) -> str:
    ra, rb = _hex(a), _hex(b)
    return "#" + "".join(f"{round((x + (y - x) * t) * 255):02x}" for x, y in zip(ra, rb))


def lift_for_dark(accent: str, bg: str) -> str:
    """Lighten an accent until it reads (AA) on a dark background."""
    t = 0.0
    c = accent
    while contrast(c, bg) < 4.6 and t < 1:
        t += 0.05
        c = mix(accent, "#ffffff", t)
    return c


# ------------------------------------------------------------------ the marks
# Every mark draws into a 64x64 viewBox. `p` is the concept's palette dict.

def bars(xs, hs, cy, w, fill, rx=None):
    rx = w / 2 if rx is None else rx
    return "".join(
        f'<rect x="{x - w / 2:.2f}" y="{cy - h / 2:.2f}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
        for x, h in zip(xs, hs)
    )


def m_wave_word(p):
    fg = p["tilefg"]
    out = bars([13, 18.5, 24, 29.5], [12, 26, 34, 18], 32, 3.6, fg)
    for y, ln in zip([21, 28, 35, 42], [20, 15, 18, 10]):
        out += f'<line x1="36" y1="{y}" x2="{36 + ln}" y2="{y}" stroke="{fg}" stroke-width="3.6" stroke-linecap="round"/>'
    return out


def m_quill(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<path d="M51 11 C31 13 19 29 16 48 C35 46 49 32 51 11 Z" fill="{fg}"/>'
        f'<path d="M20 44 L25 39 L27 42.5 L31.5 33.5 L34.5 38.5 L39 27 L42 30.5 L48 16" fill="none" stroke="{bg}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
        f'<path d="M16.5 47.5 L10 54" stroke="{fg}" stroke-width="3" stroke-linecap="round"/>'
    )


def m_custody(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<path d="M22 29 V21 a10 10 0 0 1 20 0 V29" fill="none" stroke="{fg}" stroke-width="5"/>'
        f'<rect x="13" y="28" width="38" height="26" rx="5" fill="{fg}"/>'
        + bars([20.5, 25, 29.5, 34, 38.5, 43], [5, 10, 15, 8, 12, 5], 41, 2.8, bg)
    )


def m_inkwell(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<path d="M32 7 C32 7 13 29 13 40 a19 19 0 0 0 38 0 C51 29 32 7 32 7 Z" fill="{fg}"/>'
        f'<path d="M18 40 H22.5 L25.5 33 L29 47 L32 29 L35.5 49 L38.5 35 L41 40 H46" fill="none" stroke="{bg}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def m_fieldnotes(p):
    fg, bg = p["tilefg"], p["tile"]
    out = f'<rect x="17" y="9" width="34" height="46" rx="3.5" fill="{fg}"/>'
    for y in (16, 24, 32, 40, 48):
        out += f'<circle cx="17" cy="{y}" r="3" fill="{bg}" stroke="{fg}" stroke-width="2"/>'
    for y, ln in zip((20, 27, 34, 41), (18, 14, 17, 9)):
        out += f'<line x1="26" y1="{y}" x2="{26 + ln}" y2="{y}" stroke="{bg}" stroke-width="2.4" stroke-linecap="round"/>'
    return out


def m_terminal(p):
    fg = p["tilefg"]
    return (
        f'<path d="M12 21 L23 32 L12 43" fill="none" stroke="{fg}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        + bars([31, 37.5, 44, 50.5], [10, 24, 16, 30], 32, 4, fg, rx=1)
    )


def m_margin(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<path d="M31 18 C25 14 17 14 9 16 V48 C17 46 25 46 31 50 Z" fill="{fg}"/>'
        f'<path d="M33 18 C39 14 47 14 55 16 V48 C47 46 39 46 33 50 Z" fill="{fg}"/>'
        f'<path d="M13 33 H18 L21 26 L25 40 L29 29 L35 37 L38.5 24 L42 42 L45 33 H51" fill="none" stroke="{bg}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def m_signal(p):
    fg, bg = p["tilefg"], p["tile_solid"]
    return (
        f'<path d="M13 14 H51 a5 5 0 0 1 5 5 V39 a5 5 0 0 1 -5 5 H29 L18 53 V44 H13 a5 5 0 0 1 -5 -5 V19 a5 5 0 0 1 5 -5 Z" fill="{fg}"/>'
        f'<circle cx="19" cy="29" r="3" fill="{bg}"/>'
        f'<path d="M24.5 23.5 a7.5 7.5 0 0 1 0 11" fill="none" stroke="{bg}" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M30 19 a14 14 0 0 1 0 20" fill="none" stroke="{bg}" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="M36 17 a20 20 0 0 1 0 24" fill="none" stroke="{bg}" stroke-width="3" stroke-linecap="round"/>'
    )


def m_hyper(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<circle cx="32" cy="32" r="24" fill="{fg}"/>'
        f'<text x="32" y="41.5" text-anchor="middle" font-family="Atkinson Hyperlegible" font-weight="700" font-size="27" fill="{bg}">Ls</text>'
    )


def m_archive(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<rect x="9" y="13" width="46" height="10" rx="2.5" fill="{fg}"/>'
        f'<rect x="12" y="25" width="40" height="28" rx="2.5" fill="{fg}"/>'
        f'<rect x="23" y="30" width="18" height="9" rx="2" fill="{bg}"/>'
        + bars([27, 30.3, 33.7, 37], [3, 6, 4, 5.5], 34.5, 1.8, fg)
    )


def m_sprout(p):
    fg, bg = p["tilefg"], p["tile"]
    out = f'<path d="M13 51 C13 27 29 13 52 12 C51 35 37 51 13 51 Z" fill="{fg}"/>'
    out += f'<path d="M16 48 L47 17" stroke="{bg}" stroke-width="2.4" stroke-linecap="round"/>'
    for (x, y), ln in zip([(22, 42), (28, 36), (34, 30), (40, 24)], [5, 9, 7, 4]):
        d = ln * 0.7071
        out += f'<line x1="{x - d:.1f}" y1="{y - d:.1f}" x2="{x + d:.1f}" y2="{y + d:.1f}" stroke="{bg}" stroke-width="2.2" stroke-linecap="round"/>'
    return out


def m_steno(p):
    fg, bg = p["tilefg"], p["tile"]
    out = ""
    for x, h in zip([12, 21, 30, 39, 48], [14, 26, 38, 22, 12]):
        out += f'<rect x="{x - 3.5}" y="{32 - h / 2}" width="8" height="{h}" rx="2.5" fill="{fg}"/>'
        out += f'<rect x="{x - 1.5}" y="{32 - h / 2 + 2.5}" width="4" height="2" rx="1" fill="{bg}" opacity=".55"/>'
    return out


def m_lantern(p):
    glow, fg = p["accent2"], p["tile"]
    return (
        f'<circle cx="32" cy="25" r="13" fill="{glow}"/>'
        f'<path d="M25.5 32 L21 54 H43 L38.5 32 Z" fill="{glow}"/>'
        + bars([26, 29.3, 32.6, 35.9, 39.2], [4, 9, 13, 8, 5], 25, 2.2, fg)
    )


def m_folio(p):
    fg, acc = p["tilefg"], p["accent2"]
    return (
        f'<text x="21" y="47" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-size="42" fill="{fg}">L</text>'
        f'<text x="39" y="51" text-anchor="middle" font-family="Playfair Display" font-weight="700" font-style="italic" font-size="40" fill="{acc}">S</text>'
        f'<line x1="12" y1="55" x2="52" y2="55" stroke="{fg}" stroke-width="1.5"/>'
    )


def _arc(cx, cy, r, a0, a1):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return f"M{x0:.2f} {y0:.2f} A{r} {r} 0 0 1 {x1:.2f} {y1:.2f}"


def m_echo(p):
    fg = p["tilefg"]
    return (
        f'<circle cx="22" cy="32" r="7" fill="{fg}"/>'
        f'<path d="{_arc(22, 32, 15, -55, 55)}" fill="none" stroke="{fg}" stroke-width="4.5" stroke-linecap="round" opacity=".85"/>'
        f'<path d="{_arc(22, 32, 24, -50, 50)}" fill="none" stroke="{fg}" stroke-width="4.5" stroke-linecap="round" opacity=".6"/>'
        f'<path d="{_arc(22, 32, 33, -42, 42)}" fill="none" stroke="{fg}" stroke-width="4.5" stroke-linecap="round" opacity=".35"/>'
    )


def m_river(p):
    fg, acc = p["tilefg"], p["accent2"]
    return (
        f'<path d="M7 34 C11 34 12 21 16.5 21 S21.5 47 26 47 S30.5 26 35 26 S39.5 40 43 40 S46 34 49 34 H57" fill="none" stroke="{fg}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="57" cy="34" r="3.2" fill="{acc}"/>'
    )


def m_monogram(p):
    fg, acc = p["tilefg"], p["accent2"]
    return (
        f'<rect x="12" y="11" width="9" height="42" fill="{fg}"/>'
        f'<rect x="12" y="44" width="20" height="9" fill="{fg}"/>'
        f'<path d="M53 15 H42 a7.5 7.5 0 0 0 0 15 h3 a7.5 7.5 0 0 1 0 15 H31" fill="none" stroke="{acc}" stroke-width="6.5"/>'
    )


def m_hearth(p):
    fg, bg = p["tilefg"], p["tile"]
    return (
        f'<path d="M10 31 L32 11 L54 31 V53 a2 2 0 0 1 -2 2 H12 a2 2 0 0 1 -2 -2 Z" fill="{fg}" stroke="{fg}" stroke-width="2" stroke-linejoin="round"/>'
        + bars([20, 25, 30, 35, 40, 45], [6, 13, 19, 11, 15, 6], 40, 3, bg)
    )


def m_glyph(p):
    fg, acc = p["tilefg"], p["accent2"]
    return (
        f'<path d="M27 12 H37 M32 12 V52 M27 52 H37" fill="none" stroke="{fg}" stroke-width="3.6" stroke-linecap="round"/>'
        f'<path d="{_arc(32, 32, 9, -50, 50)}" fill="none" stroke="{acc}" stroke-width="3" stroke-linecap="round"/>'
        f'<path d="{_arc(32, 32, 16, -45, 45)}" fill="none" stroke="{acc}" stroke-width="3" stroke-linecap="round" opacity=".6"/>'
    )


def m_spectrum(p):
    lo, hi = p["accent"], p["accent2"]
    cols, rows = 7, 6
    heights = [1, 3, 5, 6, 4, 2, 1]  # lit cells per column, from the bottom
    out = ""
    size, gap = 5.6, 1.4
    x0 = (64 - cols * size - (cols - 1) * gap) / 2
    y0 = (64 - rows * size - (rows - 1) * gap) / 2
    for c in range(cols):
        for r in range(rows):
            lit = (rows - 1 - r) < heights[c]
            t = (rows - 1 - r) / (rows - 1)
            colr = mix(lo, hi, t) if lit else p["tilefg"]
            op = "1" if lit else ".12"
            out += (f'<rect x="{x0 + c * (size + gap):.2f}" y="{y0 + r * (size + gap):.2f}" '
                    f'width="{size}" height="{size}" rx="1.3" fill="{colr}" opacity="{op}"/>')
    return out


# --------------------------------------------------------------- the concepts

C = [
    dict(n="Waveform → Word", key="wave-word", mark=m_wave_word,
         logo="Fraunces", lw=600, body="Inter",
         idea="The core promise in one glyph: sound on the left becomes lines of text on the right. An evolution of the current teal-and-paper look, so existing users still recognise it.",
         tag="Your recordings become research-ready transcripts — on your own computer.",
         bg="#fbfaf5", surf="#ffffff", ink="#18222d", muted="#5b6672", accent="#0f766e", accent2="#e8a33d", line="#e2ded2",
         tile="#0f766e", tilefg="#ffffff", dbg="#0f1a1f"),
    dict(n="Quill & Waveform", key="quill", mark=m_quill,
         logo="Newsreader", lw=500, body="Source Sans 3",
         idea="A scribe's quill whose spine is a voice signal. Scholarly and humane, with indigo ink and a gold highlight.",
         tag="The scribe that never leaves the room.",
         bg="#f8f4ec", surf="#fffdf8", ink="#1f1a2e", muted="#5f5a6e", accent="#2c3e8f", accent2="#c9a227", line="#e6dfd0",
         tile="#1f2a5c", tilefg="#f8f4ec", dbg="#121528"),
    dict(n="Chain of Custody", key="custody", mark=m_custody,
         logo="Space Grotesk", lw=600, body="Inter",
         idea="A padlock holding a waveform. It leads with data custody, the app's main differentiator, using navy authority and a mint 'safe' signal.",
         tag="Full data custody. Zero uploads.",
         bg="#f5f7fb", surf="#ffffff", ink="#0d1b2a", muted="#52606d", accent="#1b3a6b", accent2="#2ec4a6", line="#dde3ec",
         tile="#0d1b2a", tilefg="#2ec4a6", dbg="#0a1420"),
    dict(n="Inkwell", key="inkwell", mark=m_inkwell,
         logo="DM Serif Display", lw=400, body="Inter",
         idea="An ink drop carrying a heartbeat-like waveform: voice turned into ink. Classic, confident and print-like.",
         tag="From voice to ink, locally.",
         bg="#fffdf7", surf="#ffffff", ink="#101828", muted="#4b5565", accent="#1d4ed8", accent2="#f59e0b", line="#e8e4d8",
         tile="#1d4ed8", tilefg="#fffdf7", dbg="#0c1222"),
    dict(n="Field Notes", key="fieldnotes", mark=m_fieldnotes,
         logo="Courier Prime", lw=700, body="IBM Plex Sans",
         idea="A spiral field notebook in kraft and burnt orange, the qualitative researcher's notebook. Typewriter wordmark.",
         tag="Field recordings in. Field notes out.",
         bg="#f3ead8", surf="#fbf6ea", ink="#2b2118", muted="#6a5641", accent="#a63d15", accent2="#3c6e47", line="#e0d2b6",
         tile="#a63d15", tilefg="#f3ead8", dbg="#1d1712"),
    dict(n="Terminal Lab", key="terminal", mark=m_terminal,
         logo="JetBrains Mono", lw=600, body="IBM Plex Sans",
         idea="A command prompt followed by a signal. It reads as a precise, open-source research instrument, with phosphor green on near-black.",
         tag="$ transcribe --local --private",
         bg="#f4f6f4", surf="#ffffff", ink="#0b0f0c", muted="#4d5a50", accent="#0a7d3b", accent2="#f2c94c", line="#dbe2dc",
         tile="#0b0f0c", tilefg="#39ff88", dbg="#0b0f0c", dacc="#39ff88"),
    dict(n="Margin", key="margin", mark=m_margin,
         logo="Literata", lw=600, body="Source Sans 3",
         idea="An open book with a voice signal across the spread. Warm academic burgundy and parchment, at home in a library or on a journal page.",
         tag="Transcripts worthy of the margin notes.",
         bg="#fcf9f4", surf="#ffffff", ink="#221a1a", muted="#665959", accent="#8a1c2b", accent2="#c7a76c", line="#eadfd3",
         tile="#8a1c2b", tilefg="#fcf9f4", dbg="#1a1214"),
    dict(n="Signal", key="signal", mark=m_signal,
         logo="Outfit", lw=600, body="Inter",
         idea="A speech bubble broadcasting inward rather than out to the cloud. Modern violet-to-coral energy for a younger, product-y feel.",
         tag="Speech to text, without the cloud.",
         bg="#faf8ff", surf="#ffffff", ink="#1b1530", muted="#5e5875", accent="#6d28d9", accent2="#ff6b5b", line="#e6e1f3",
         tile="#6d28d9", tile2="#ff6b5b", tilefg="#ffffff", dbg="#130f22"),
    dict(n="Hyperlegible", key="hyper", mark=m_hyper,
         logo="Atkinson Hyperlegible", lw=700, body="Atkinson Hyperlegible Next",
         idea="Accessibility as the brand: Braille Institute's Atkinson Hyperlegible, black and signal yellow, with AAA contrast everywhere.",
         tag="Clear transcripts for everyone.",
         bg="#ffffff", surf="#ffffff", ink="#000000", muted="#3d3d3d", accent="#0047ab", accent2="#ffd400", line="#d6d6d6",
         tile="#000000", tilefg="#ffd400", dbg="#000000", dacc="#ffd400"),
    dict(n="Archive", key="archive", mark=m_archive,
         logo="IBM Plex Serif", lw=600, body="IBM Plex Sans",
         idea="A labelled archive box. Projects are durable, checksummed, portable records, and the colours (slate and brass) say institution and longevity.",
         tag="Transcribe today. Trust the record tomorrow.",
         bg="#f6f6f4", surf="#ffffff", ink="#1f2933", muted="#52606d", accent="#3e4c59", accent2="#b08d57", line="#dfe1e3",
         tile="#3e4c59", tilefg="#eadfc6", dbg="#14191e"),
    dict(n="Sprout", key="sprout", mark=m_sprout,
         logo="Young Serif", lw=400, body="Inter",
         idea="A leaf whose veins are a level meter. Growth, care and stewardship of participants' voices, in friendly sage and honey.",
         tag="Grow your research, not your risk.",
         bg="#f6f8f1", surf="#ffffff", ink="#1d2a1f", muted="#536253", accent="#36703f", accent2="#e3b23c", line="#dfe5d6",
         tile="#36703f", tilefg="#f6f8f1", dbg="#111a13"),
    dict(n="Stenograph", key="steno", mark=m_steno,
         logo="Recursive", lw=700, body="Inter",
         idea="Stenotype keys arranged as a waveform, a nod to court reporters, the original human transcribers. Graphite with amber keys.",
         tag="The court reporter in your laptop.",
         bg="#f7f7f5", surf="#ffffff", ink="#1c1c1e", muted="#55555b", accent="#b45309", accent2="#f59e0b", line="#e3e3df",
         tile="#27272a", tilefg="#f59e0b", dbg="#141416"),
    dict(n="Lantern", key="lantern", mark=m_lantern,
         logo="Manrope", lw=700, body="Inter",
         idea="A glowing keyhole with a voice inside: privacy as a warm light rather than a cold lock. Midnight blue and lamplight gold.",
         tag="Private by design. Bright by default.",
         bg="#f7f6f2", surf="#ffffff", ink="#151a2e", muted="#555b70", accent="#283a8a", accent2="#f2b134", line="#e3e1d9",
         tile="#151a2e", tilefg="#f2b134", dbg="#0e1326", dacc="#f2b134"),
    dict(n="Folio", key="folio", mark=m_folio,
         logo="Playfair Display", lw=700, body="Source Sans 3",
         idea="An editorial L·S monogram in high-contrast serif, emerald and gilt, like a university press imprint. Elegant on posters and title slides.",
         tag="Every word, accounted for.",
         bg="#f6efe3", surf="#fffaf1", ink="#1b2420", muted="#56605a", accent="#1f5c4a", accent2="#d8b06a", line="#e5dac6",
         tile="#1f5c4a", tilefg="#f6efe3", dbg="#0f1916"),
    dict(n="Echo", key="echo", mark=m_echo,
         logo="Sora", lw=600, body="Inter",
         idea="A voice and its fading echoes, captured before they disappear. A cool cyan-to-indigo gradient feels like modern AI tooling, still calm.",
         tag="Capture every voice. Keep every byte.",
         bg="#f4f9fc", surf="#ffffff", ink="#0c1a2b", muted="#4f6073", accent="#0e7490", accent2="#4f46e5", line="#dce8ef",
         tile="#06b6d4", tile2="#4f46e5", tilefg="#ffffff", dbg="#0a1422"),
    dict(n="Riverline", key="river", mark=m_river,
         logo="Bricolage Grotesque", lw=700, body="Inter",
         idea="One continuous stroke: a lively waveform that settles into a calm underline, raw audio becoming a clean transcript. River teal with a coral end-point.",
         tag="Messy audio in. Clean transcript out.",
         bg="#f5f8f8", surf="#ffffff", ink="#10242b", muted="#4c6168", accent="#00657a", accent2="#f25c54", line="#dce6e8",
         tile="#00657a", tilefg="#ffffff", dbg="#0b1a1f"),
    dict(n="Monogram", key="monogram", mark=m_monogram,
         logo="Syne", lw=700, body="Inter",
         idea="A bold geometric L and S, Swiss-poster minimal in black and vermilion. Very recognisable at 16 px, and strong on stickers and slides.",
         tag="Local. Scribe. Done.",
         bg="#fafafa", surf="#ffffff", ink="#0a0a0a", muted="#525252", accent="#c81e16", accent2="#ef3b2d", line="#e5e5e5",
         tile="#0a0a0a", tilefg="#ffffff", dbg="#0a0a0a"),
    dict(n="Hearth", key="hearth", mark=m_hearth,
         logo="Plus Jakarta Sans", lw=700, body="Inter",
         idea="A house holding a voice: your data stays home. Terracotta and deep teal are welcoming and non-technical, for participants as much as for PIs.",
         tag="Your data stays home.",
         bg="#fbf6f1", surf="#ffffff", ink="#2b1d16", muted="#6a5448", accent="#a5462a", accent2="#2f6f73", line="#ecdfd3",
         tile="#a5462a", tilefg="#fbf6f1", dbg="#1c1310"),
    dict(n="Glyph", key="glyph", mark=m_glyph,
         logo="Instrument Serif", lw=400, body="Inter",
         idea="An editor's text cursor emitting sound: the moment of human validation. Near-monochrome editorial minimalism with one rose accent.",
         tag="AI drafts. Humans decide.",
         bg="#ffffff", surf="#fafaf9", ink="#111111", muted="#5c5c5c", accent="#be123c", accent2="#e11d48", line="#e7e5e4",
         tile="#f2f1ee", tilefg="#111111", dbg="#111111"),
    dict(n="Spectrum", key="spectrum", mark=m_spectrum,
         logo="IBM Plex Sans", lw=400, body="IBM Plex Sans",
         idea="A spectrogram, how audio scientists actually look at sound, rendered as a pixel equaliser. Data-forward deep navy with a blue-to-orange heat ramp.",
         tag="See the sound. Own the text.",
         bg="#f7f8fc", surf="#ffffff", ink="#121633", muted="#545a7a", accent="#3446d4", accent2="#ff9f1c", line="#e0e3f0",
         tile="#121633", tilefg="#ffffff", dbg="#0d1029"),
]


# ------------------------------------------------------------------ rendering

def tile_svg(c: dict, size: int, uid: str) -> str:
    p = dict(c)
    p["tile_solid"] = c["tile"]
    if "tile2" in c:
        fill = f"url(#g-{uid})"
        defs = (f'<defs><linearGradient id="g-{uid}" x1="0" y1="0" x2="1" y2="1">'
                f'<stop offset="0" stop-color="{c["tile"]}"/><stop offset="1" stop-color="{c["tile2"]}"/>'
                f"</linearGradient></defs>")
    else:
        fill, defs = c["tile"], ""
    stroke = f' stroke="{c["line"]}" stroke-width="1"' if contrast(c["tile"], "#ffffff") < 1.3 else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}" role="img" aria-label="{html.escape(c["n"])} mark">'
            f'{defs}<rect x="0.5" y="0.5" width="63" height="63" rx="14" fill="{fill}"{stroke}/>{c["mark"](p)}</svg>')


def badge(ratio: float) -> str:
    if ratio >= 7:
        cls, lab = "aaa", "AAA"
    elif ratio >= 4.5:
        cls, lab = "aa", "AA"
    elif ratio >= 3:
        cls, lab = "lg", "AA large"
    else:
        cls, lab = "fail", "fail"
    return f'<span class="ratio {cls}">{ratio:.1f}:1 {lab}</span>'


def mock(c: dict, dark: bool, uid: str) -> str:
    if dark:
        bg = c["dbg"]
        surf = mix(bg, "#ffffff", .06)
        ink = mix(c["bg"], "#ffffff", .3)
        muted = mix(ink, bg, .38)
        acc = c.get("dacc") or lift_for_dark(c["accent"], bg)
        line = mix(bg, "#ffffff", .14)
        soft = mix(bg, acc, .18)
    else:
        bg, surf, ink, muted, acc, line = c["bg"], c["surf"], c["ink"], c["muted"], c["accent"], c["line"]
        soft = mix(c["surf"], acc, .12)
    on_acc = "#ffffff" if contrast("#ffffff", acc) >= contrast("#111111", acc) else "#111111"
    low = mix(surf, c["accent2"], .35 if not dark else .3)
    t2 = c["accent2"]
    return f"""
<div class="mock" style="--bg:{bg};--surf:{surf};--ink:{ink};--muted:{muted};--acc:{acc};--onacc:{on_acc};--line:{line};--soft:{soft};--low:{low};--t2:{t2};--logo:'{c["logo"]}';--lw:{c["lw"]};--body:'{c["body"]}'">
  <div class="mbar">
    {tile_svg(c, 22, uid)}
    <span class="wm">Local Scribe</span>
    <span class="mnav"><b>Projects</b><i>Settings</i><i>About</i></span>
    <span class="mpill"><span class="dot"></span>Ready · large-v3-turbo</span>
  </div>
  <div class="mbody">
    <div class="seg"><span class="tg" style="background:{acc};color:{on_acc}">INT</span><span class="ts">00:01:12</span>
      <p>So tell me how the community <span class="lowc">garden</span> got started on Maple Street.</p></div>
    <div class="seg"><span class="tg" style="background:{t2};color:{'#111' if contrast('#111111', t2) > 4.5 else '#fff'}">P1</span><span class="ts">00:01:19</span>
      <p>Honestly, it began with three neighbours and a borrowed <span class="lowc">rototiller</span>.</p></div>
    <div class="mact"><span class="btn">▶ Play segment</span><span class="btn pri">Transcribe</span></div>
  </div>
</div>"""


def concept_card(i: int, c: dict) -> str:
    uid = c["key"]
    sw = [("Background", c["bg"]), ("Surface", c["surf"]), ("Ink", c["ink"]), ("Muted", c["muted"]),
          ("Accent", c["accent"]), ("Accent 2", c["accent2"]), ("Line", c["line"]), ("Icon tile", c["tile"])]
    swatches = "".join(
        f'<div class="sw"><span style="background:{v}"></span><b>{k}</b><code>{v}</code></div>' for k, v in sw)
    ratios = (f'<div class="ratios"><span>Ink on bg {badge(contrast(c["ink"], c["bg"]))}</span>'
              f'<span>Muted on bg {badge(contrast(c["muted"], c["bg"]))}</span>'
              f'<span>Accent on bg {badge(contrast(c["accent"], c["bg"]))}</span>'
              f'<span>White on accent {badge(contrast("#ffffff", c["accent"]))}</span></div>')
    return f"""
<section class="concept" id="c{i:02d}" style="--cacc:{c['accent']}">
  <header class="chead">
    <span class="num">{i:02d}</span>
    <div><h2>{html.escape(c['n'])}</h2><p class="idea">{html.escape(c['idea'])}</p></div>
    <label class="fav"><input type="checkbox" data-key="{i:02d} {html.escape(c['n'])}"> Shortlist</label>
  </header>
  <div class="grid">
    <div class="lockups" style="background:{c['bg']}">
      <div class="hero">{tile_svg(c, 112, uid + '-h')}
        <div><div class="bigwm" style="font-family:'{c['logo']}';font-weight:{c['lw']};color:{c['ink']}">Local Scribe</div>
        <div class="tagl" style="font-family:'{c['body']}';color:{c['muted']}">{html.escape(c['tag'])}</div></div></div>
      <div class="sizes">{tile_svg(c, 16, uid + '-16')}{tile_svg(c, 32, uid + '-32')}{tile_svg(c, 64, uid + '-64')}{tile_svg(c, 128, uid + '-128')}
        <span class="lockup-dark" style="background:{c['dbg']}">{tile_svg(c, 32, uid + '-d')}<span style="font-family:'{c['logo']}';font-weight:{c['lw']};color:{mix(c['bg'], '#ffffff', .3)}">Local Scribe</span></span></div>
      <div class="fonts"><span><b>Logo</b> <span style="font-family:'{c['logo']}';font-weight:{c['lw']}">{c['logo']}</span> {c['lw']}</span>
        <span><b>UI / body</b> <span style="font-family:'{c['body']}'">{c['body']}</span></span>
        <span class="lic">Both SIL Open Font License, bundled locally (no web-font requests)</span></div>
    </div>
    <div class="mocks">{mock(c, False, uid + '-ml')}{mock(c, True, uid + '-md')}</div>
  </div>
  <div class="palette">{swatches}</div>
  {ratios}
</section>"""


def thumb(i: int, c: dict) -> str:
    return (f'<a class="thumb" href="#c{i:02d}" style="background:{c["bg"]}">{tile_svg(c, 44, c["key"] + "-t")}'
            f'<span style="font-family:\'{c["logo"]}\';font-weight:{c["lw"]};color:{c["ink"]}">Local Scribe</span>'
            f'<small>{i:02d} · {html.escape(c["n"])}</small></a>')


def page() -> str:
    cards = "".join(concept_card(i + 1, c) for i, c in enumerate(C))
    thumbs = "".join(thumb(i + 1, c) for i, c in enumerate(C))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Local Scribe — 20 brand concepts</title>
<link rel="stylesheet" href="fonts/fonts.css">
<style>
:root {{ --ink:#1a1d21; --muted:#5d636b; --line:#e3e1db; --bg:#f4f3ef; }}
* {{ box-sizing:border-box }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:15px/1.5 'Inter', system-ui, sans-serif; }}
.top {{ padding:48px 6vw 24px; }}
.top h1 {{ font:600 40px/1.1 'Fraunces', serif; margin:0 0 8px; letter-spacing:-.01em }}
.top p {{ max-width:860px; color:var(--muted); margin:6px 0 }}
.picks {{ position:sticky; top:0; z-index:9; background:rgba(244,243,239,.94); backdrop-filter:blur(6px); border-bottom:1px solid var(--line); padding:10px 6vw; display:flex; gap:12px; align-items:center; flex-wrap:wrap }}
.picks button {{ font:inherit; border:1px solid #1a1d21; background:#1a1d21; color:#fff; border-radius:8px; padding:6px 12px; cursor:pointer }}
.picks #picklist {{ color:var(--muted); font-size:13px }}
.thumbs {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(210px,1fr)); gap:12px; padding:16px 6vw 32px }}
.thumb {{ display:grid; grid-template-columns:44px 1fr; grid-template-rows:auto auto; column-gap:10px; align-items:center; padding:14px; border-radius:12px; border:1px solid var(--line); text-decoration:none }}
.thumb svg {{ grid-row:span 2 }}
.thumb span {{ font-size:19px; line-height:1.1 }}
.thumb small {{ color:#6b6f75; font-size:11.5px }}
.concept {{ margin:0 6vw 40px; background:#fff; border:1px solid var(--line); border-radius:18px; padding:26px; box-shadow:0 1px 2px rgba(0,0,0,.04),0 10px 30px rgba(0,0,0,.05); scroll-margin-top:60px }}
.chead {{ display:flex; gap:18px; align-items:flex-start; margin-bottom:18px }}
.chead .num {{ font:600 15px 'JetBrains Mono', monospace; color:#fff; background:var(--cacc); border-radius:8px; padding:4px 9px }}
.chead h2 {{ margin:0 0 4px; font:600 24px/1.2 'Fraunces', serif }}
.idea {{ margin:0; color:var(--muted); max-width:780px }}
.fav {{ margin-left:auto; white-space:nowrap; border:1px solid var(--line); border-radius:999px; padding:5px 12px; cursor:pointer; user-select:none }}
.grid {{ display:grid; grid-template-columns:minmax(380px,1fr) minmax(420px,1.25fr); gap:18px }}
@media (max-width:1100px) {{ .grid {{ grid-template-columns:1fr }} }}
.lockups {{ border-radius:14px; border:1px solid var(--line); padding:22px; display:flex; flex-direction:column; gap:18px }}
.hero {{ display:flex; gap:18px; align-items:center }}
.bigwm {{ font-size:44px; line-height:1.05; letter-spacing:-.01em }}
.tagl {{ font-size:14.5px; margin-top:6px; max-width:330px }}
.sizes {{ display:flex; align-items:flex-end; gap:14px; flex-wrap:wrap }}
.lockup-dark {{ display:inline-flex; align-items:center; gap:9px; padding:9px 14px; border-radius:10px; font-size:20px }}
.fonts {{ display:flex; flex-direction:column; gap:3px; font-size:13px; color:var(--muted) }}
.fonts b {{ color:var(--ink); font-weight:600; display:inline-block; width:74px }}
.fonts span span {{ color:var(--ink); font-size:16px }}
.lic {{ font-size:11.5px }}
.mocks {{ display:grid; gap:12px }}
.mock {{ background:var(--bg); color:var(--ink); border:1px solid var(--line); border-radius:12px; overflow:hidden; font-family:var(--body), system-ui, sans-serif; font-size:13px }}
.mbar {{ display:flex; align-items:center; gap:9px; padding:8px 12px; border-bottom:1px solid var(--line); background:var(--surf) }}
.wm {{ font-family:var(--logo); font-weight:var(--lw); font-size:16px }}
.mnav {{ display:flex; gap:4px; margin-left:8px }}
.mnav b, .mnav i {{ font-style:normal; font-weight:500; padding:3px 9px; border-radius:6px; color:var(--muted) }}
.mnav b {{ background:var(--soft); color:var(--ink) }}
.mpill {{ margin-left:auto; display:flex; align-items:center; gap:6px; border:1px solid var(--line); border-radius:999px; padding:3px 10px; color:var(--muted); font-size:12px }}
.dot {{ width:8px; height:8px; border-radius:50%; background:var(--acc) }}
.mbody {{ padding:12px 14px; display:grid; gap:8px }}
.seg {{ display:grid; grid-template-columns:auto auto 1fr; gap:9px; align-items:baseline; background:var(--surf); border:1px solid var(--line); border-radius:8px; padding:8px 10px }}
.seg p {{ margin:0 }}
.tg {{ font-size:11px; font-weight:700; border-radius:5px; padding:1px 6px }}
.ts {{ font-family:'JetBrains Mono', monospace; font-size:11.5px; color:var(--muted) }}
.lowc {{ background:var(--low); border-bottom:2px dotted var(--t2); border-radius:3px; padding:0 2px }}
.mact {{ display:flex; gap:8px; justify-content:flex-end }}
.btn {{ border:1px solid var(--line); border-radius:7px; padding:5px 11px; background:var(--surf) }}
.btn.pri {{ background:var(--acc); color:var(--onacc); border-color:var(--acc); font-weight:600 }}
.palette {{ display:grid; grid-template-columns:repeat(8,1fr); gap:8px; margin-top:16px }}
@media (max-width:900px) {{ .palette {{ grid-template-columns:repeat(4,1fr) }} }}
.sw {{ display:flex; flex-direction:column; font-size:12px }}
.sw span {{ height:46px; border-radius:8px; border:1px solid rgba(0,0,0,.08); margin-bottom:5px }}
.sw code {{ font-family:'JetBrains Mono', monospace; color:var(--muted); font-size:11.5px }}
.ratios {{ display:flex; flex-wrap:wrap; gap:8px 18px; margin-top:12px; font-size:12.5px; color:var(--muted) }}
.ratio {{ font:600 11px 'JetBrains Mono', monospace; border-radius:5px; padding:2px 6px; margin-left:4px }}
.ratio.aaa, .ratio.aa {{ background:#e4f3ec; color:#17654a }}
.ratio.lg {{ background:#fdf3e2; color:#8a5200 }}
.ratio.fail {{ background:#fdeceb; color:#a32020 }}
footer {{ padding:20px 6vw 60px; color:var(--muted); font-size:13px }}
</style></head>
<body>
<div class="top">
  <h1>Local Scribe: 20 brand concepts</h1>
  <p>Each concept has a logo mark (shown as an app-icon tile at 16–128 px), a wordmark typeface, a UI type pairing,
  an 8-token palette with WCAG contrast checks, and light and dark previews of the real app's top bar and transcript editor.
  All typefaces are SIL Open Font License and would be <b>bundled inside the app</b>, since Local Scribe never loads remote fonts.</p>
  <p>Tick <b>Shortlist</b> on the ones you like, then press <b>Copy shortlist</b> and paste it back to Claude. Blends are welcome too
  (e.g. "mark from 03, palette from 16, font from 01").</p>
  <p><b>Selected:</b> <a href="#c03">03 · Chain of Custody</a>, now applied to the app, README and docs (see <code>BRAND.md</code>).</p>
  <p class="small">Created for Jeremy Riel · UIC TRAILblazer Lab · <a href="https://www.trailblazerlab.org">trailblazerlab.org</a></p>
</div>
<div class="picks"><button id="copy">Copy shortlist</button><span id="picklist">Nothing shortlisted yet.</span></div>
<nav class="thumbs">{thumbs}</nav>
{cards}
<footer>Generated by <code>branding/make_concepts.py</code>. Contrast ratios follow WCAG 2.x relative luminance.
Dark previews derive their accent automatically (lightened until it reaches at least 4.5:1) unless the concept defines one.</footer>
<script>
const boxes=[...document.querySelectorAll('.fav input')];
const KEY='ls-brand-shortlist';
const saved=JSON.parse(localStorage.getItem(KEY)||'[]');
boxes.forEach(b=>{{b.checked=saved.includes(b.dataset.key);b.addEventListener('change',upd)}});
function picks(){{return boxes.filter(b=>b.checked).map(b=>b.dataset.key)}}
function upd(){{const p=picks();localStorage.setItem(KEY,JSON.stringify(p));
 document.getElementById('picklist').textContent=p.length?'Shortlist: '+p.join(' · '):'Nothing shortlisted yet.'}}
document.getElementById('copy').onclick=()=>{{navigator.clipboard.writeText('Brand shortlist: '+picks().join('; '));
 document.getElementById('copy').textContent='Copied ✓';setTimeout(()=>document.getElementById('copy').textContent='Copy shortlist',1500)}};
upd();
</script>
</body></html>
"""


if __name__ == "__main__":
    out = HERE / "concepts.html"
    out.write_text(page(), encoding="utf-8")
    print(f"wrote {out}")
