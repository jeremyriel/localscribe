"""Generate Local Scribe's social sharing cards.

Each card is laid out in HTML with the brand assets (padlock mark, Space
Grotesk wordmark, navy and mint palette, a real editor screenshot), then
rendered with headless Chromium at 2x and downsampled for crisp text.

Run:  python assets/social/make_social_cards.py
Needs: pip install playwright pillow && python -m playwright install chromium
Outputs to assets/social/:
  social-preview.png        1280x640   GitHub (Settings > General > Social preview)
  cards/og-1200x630.png     1200x630   Open Graph: LinkedIn, Facebook, Slack, Discord,
                                       Bluesky, Mastodon, Teams, iMessage
  cards/x-1200x675.png      1200x675   X / Twitter (summary_large_image)
  cards/square-1080x1080.png 1080x1080 Instagram, LinkedIn and Facebook feed posts
  cards/story-1080x1920.png 1080x1920  Instagram / Facebook / LinkedIn stories
"""
from __future__ import annotations

import asyncio
import base64
import io
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "assets" / "icon"))
import make_icons  # noqa: E402  (shared mark geometry)

REPO = "github.com/TRAILblazer-Lab-UIC/localscribe"
SCREENSHOT = ROOT / "docs" / "assets" / "screenshots" / "editor" / "01-editor-overview.png"
SPACE = ROOT / "app" / "static" / "fonts" / "SpaceGrotesk-600.woff2"
INTER = ROOT / "branding" / "fonts" / "Inter-400.woff2"

CARDS = {
    "social-preview.png": (1280, 640, "wide"),
    "cards/og-1200x630.png": (1200, 630, "wide"),
    "cards/x-1200x675.png": (1200, 675, "wide"),
    "cards/square-1080x1080.png": (1080, 1080, "square"),
    "cards/story-1080x1920.png": (1080, 1920, "story"),
}

CHIPS = ["100% offline", "Free &amp; open source", "~100 languages", "Windows · macOS · Linux"]
POINTS = [
    ("Your recordings never leave your computer", "No cloud, accounts or uploads. Offline lock blocks the network."),
    ("Fast AI first drafts", "Whisper on NVIDIA or Apple Silicon GPUs, with English translation."),
    ("Humans validate every word", "Click-to-hear words, speaker tags, Review Mode, sign-off."),
]


def data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def screenshot_uri() -> str:
    """Top of the editor screenshot (header, player, first turns) as a JPEG data URI."""
    img = Image.open(SCREENSHOT).convert("RGB")
    w, h = img.size
    img = img.crop((int(w * 0.06), 0, int(w * 0.94), int(h * 0.80)))
    img.thumbnail((1500, 1500), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=88)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def mark_svg() -> str:
    return make_icons.svg().split("?>")[-1]


def waveform_bg(width: int, height: int) -> str:
    """Faint full-width waveform across the bottom of the card."""
    import math
    bars, n = [], 120
    step = width / n
    for i in range(n):
        amp = (0.25 + 0.75 * abs(math.sin(i * 0.37) * math.cos(i * 0.11))) * height * 0.16
        x = i * step + step * 0.25
        bars.append(f'<rect x="{x:.1f}" y="{height * 0.86 - amp / 2:.1f}" width="{step * 0.5:.1f}" '
                    f'height="{amp:.1f}" rx="{step * 0.25:.1f}"/>')
    return (f'<svg class="wave" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'fill="#2ec4a6" opacity=".09">{"".join(bars)}</svg>')


def html(width: int, height: int, layout: str, shot: str) -> str:
    chips = "".join(f"<span>{c}</span>" for c in CHIPS)
    points = "".join(f"<li><b>{t}</b><i>{d}</i></li>" for t, d in POINTS)
    s = width / 1280 if layout == "wide" else width / 1080  # scale factor
    common = f"""
@font-face {{ font-family: 'Space Grotesk'; font-weight: 600; src: url('{data_uri(SPACE, "font/woff2")}'); }}
@font-face {{ font-family: 'Inter'; font-weight: 400; src: url('{data_uri(INTER, "font/woff2")}'); }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {width}px; height: {height}px; overflow: hidden; }}
body {{ background: radial-gradient(120% 140% at 0% 0%, #1b3a6b 0%, #0d1b2a 55%, #08121c 100%);
        color: #eef2f7; font-family: 'Inter', system-ui, sans-serif; position: relative; }}
.wave {{ position: absolute; left: 0; top: 0; }}
.rule {{ position: absolute; left: 0; right: 0; bottom: 0; height: {10 * s:.0f}px; background: #2ec4a6; }}
.mark svg {{ display: block; width: 100%; height: 100%; border-radius: 22%;
             box-shadow: 0 {14 * s:.0f}px {40 * s:.0f}px rgba(0,0,0,.45), 0 0 0 {2 * s:.1f}px rgba(46,196,166,.35); }}
.word {{ font-family: 'Space Grotesk'; font-weight: 600; letter-spacing: -.02em; line-height: .95; }}
.tag {{ color: #cfe9e3; }}
.chips {{ display: flex; flex-wrap: wrap; gap: {10 * s:.0f}px; }}
.chips span {{ font-family: 'Space Grotesk'; font-weight: 600; color: #0d1b2a; background: #2ec4a6;
               border-radius: 999px; padding: {6 * s:.0f}px {16 * s:.0f}px; font-size: {19 * s:.0f}px; }}
.chips span:nth-child(n+2) {{ background: rgba(255,255,255,.08); color: #e6f6f2;
               box-shadow: inset 0 0 0 {1.5 * s:.1f}px rgba(46,196,166,.55); }}
.foot {{ color: #a9b6c4; font-size: {20 * s:.0f}px; }}
.foot b {{ color: #eef2f7; font-weight: 400; }}
.shot {{ position: absolute; border-radius: {16 * s:.0f}px; overflow: hidden;
         box-shadow: 0 {30 * s:.0f}px {80 * s:.0f}px rgba(0,0,0,.55), 0 0 0 {1.5 * s:.1f}px rgba(255,255,255,.12); }}
.shot img {{ display: block; width: 100%; }}
.shot::after {{ content: ''; position: absolute; inset: 0;
                background: linear-gradient(180deg, rgba(13,27,42,0) 60%, rgba(13,27,42,.85) 100%); }}
ul {{ list-style: none; display: grid; }}
li b {{ display: block; font-family: 'Space Grotesk'; font-weight: 600; color: #fff; }}
li i {{ display: block; font-style: normal; color: #b9c7d4; }}
li {{ padding-left: {30 * s:.0f}px; position: relative; }}
li::before {{ content: ''; position: absolute; left: 0; top: .35em; width: {14 * s:.0f}px; height: {14 * s:.0f}px;
              border-radius: 50%; background: #2ec4a6; box-shadow: 0 0 0 {5 * s:.0f}px rgba(46,196,166,.18); }}
"""
    if layout == "wide":
        # Keep key content inside the central 1.91:1 area that every network shows.
        body = f"""
{waveform_bg(width, height)}
<div class="shot" style="left:{width * 0.555:.0f}px; top:{height * 0.15:.0f}px; width:{width * 0.52:.0f}px;
     transform: perspective({1400 * s:.0f}px) rotateY(-14deg) rotateX(4deg); transform-origin: left center;">
  <img src="{shot}"></div>
<div style="position:absolute; left:{72 * s:.0f}px; top:{height * 0.5:.0f}px; transform: translateY(-54%); width:{width * 0.52:.0f}px;">
  <div style="display:flex; align-items:center; gap:{26 * s:.0f}px; margin-bottom:{24 * s:.0f}px">
    <div class="mark" style="width:{128 * s:.0f}px; height:{128 * s:.0f}px; flex:none">{mark_svg()}</div>
    <div class="word" style="font-size:{92 * s:.0f}px">Local<br>Scribe</div>
  </div>
  <div class="tag" style="font-size:{33 * s:.0f}px; line-height:1.25; margin-bottom:{26 * s:.0f}px; max-width:{620 * s:.0f}px">
    Private, offline AI transcription &amp; transcript review for researchers.</div>
  <div class="chips" style="margin-bottom:{30 * s:.0f}px; max-width:{640 * s:.0f}px">{chips}</div>
  <div class="foot">A <b>UIC TRAILblazer Lab</b> project<br><b>{REPO}</b></div>
</div>
<div class="rule"></div>"""
    elif layout == "square":
        body = f"""
{waveform_bg(width, height)}
<div class="shot" style="left:{width * 0.30:.0f}px; top:{height * 0.565:.0f}px; width:{width * 0.86:.0f}px;
     transform: perspective({1600 * s:.0f}px) rotateY(-12deg) rotateX(6deg) rotateZ(-2deg);">
  <img src="{shot}"></div>
<div style="position:absolute; left:{72 * s:.0f}px; top:{78 * s:.0f}px; right:{72 * s:.0f}px;">
  <div style="display:flex; align-items:center; gap:{28 * s:.0f}px; margin-bottom:{30 * s:.0f}px">
    <div class="mark" style="width:{150 * s:.0f}px; height:{150 * s:.0f}px; flex:none">{mark_svg()}</div>
    <div class="word" style="font-size:{104 * s:.0f}px">Local<br>Scribe</div>
  </div>
  <div class="tag" style="font-size:{38 * s:.0f}px; line-height:1.25; margin-bottom:{30 * s:.0f}px">
    Private, offline AI transcription &amp; transcript review for researchers.</div>
  <div class="chips" style="margin-bottom:{26 * s:.0f}px">{chips}</div>
  <div class="foot" style="font-size:{24 * s:.0f}px">A <b>UIC TRAILblazer Lab</b> project<br><b>{REPO}</b></div>
</div>
<div class="rule"></div>"""
    else:  # story 9:16
        body = f"""
{waveform_bg(width, height)}
<div style="position:absolute; left:{80 * s:.0f}px; right:{80 * s:.0f}px; top:{140 * s:.0f}px;">
  <div class="mark" style="width:{200 * s:.0f}px; height:{200 * s:.0f}px; margin-bottom:{40 * s:.0f}px">{mark_svg()}</div>
  <div class="word" style="font-size:{132 * s:.0f}px; margin-bottom:{30 * s:.0f}px">Local<br>Scribe</div>
  <div class="tag" style="font-size:{46 * s:.0f}px; line-height:1.25; margin-bottom:{44 * s:.0f}px">
    Private, offline AI transcription &amp; transcript review for researchers.</div>
  <ul style="gap:{30 * s:.0f}px; margin-bottom:{48 * s:.0f}px; font-size:{30 * s:.0f}px">{points}</ul>
  <div class="chips">{chips}</div>
</div>
<div class="shot" style="left:{80 * s:.0f}px; right:{80 * s:.0f}px; top:{height * 0.735:.0f}px;
     transform: perspective({1600 * s:.0f}px) rotateX(10deg);">
  <img src="{shot}"></div>
<div class="foot" style="position:absolute; left:{80 * s:.0f}px; right:{80 * s:.0f}px; bottom:{70 * s:.0f}px;
     font-size:{30 * s:.0f}px; text-align:center; background:rgba(8,18,28,.82); padding:{18 * s:.0f}px; border-radius:{16 * s:.0f}px">
  A <b>UIC TRAILblazer Lab</b> project<br><b>{REPO}</b></div>
<div class="rule"></div>"""
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{common}</style></head><body>{body}</body></html>"


async def render() -> None:
    from playwright.async_api import async_playwright

    shot = screenshot_uri()
    (OUT / "cards").mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for name, (w, h, layout) in CARDS.items():
            page = await browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            await page.set_content(html(w, h, layout, shot))
            await page.evaluate("document.fonts.ready")
            await page.wait_for_timeout(300)
            raw = await page.screenshot(type="png")
            await page.close()
            img = Image.open(io.BytesIO(raw)).convert("RGB").resize((w, h), Image.LANCZOS)
            target = OUT / name
            img.save(target, "PNG", optimize=True)
            if target.stat().st_size > 1_000_000:  # GitHub caps social previews at 1 MB
                img.quantize(colors=256, method=Image.Quantize.MEDIANCUT).save(target, "PNG", optimize=True)
            print(f"wrote {target.relative_to(ROOT)} {w}x{h} ({target.stat().st_size // 1024} KB)")
        await browser.close()


if __name__ == "__main__":
    asyncio.run(render())
