"""Shared helpers for the documentation capture scripts.

These scripts drive a running Local Scribe instance with Playwright to
produce the screenshots and GIFs in docs/assets/. Point them at an instance
that uses a throwaway data folder, so no real project ever appears:

    LOCALSCRIBE_DATA_DIR=/tmp/ls-demo ./run.sh --no-browser --port 43712
    LS_URL=http://127.0.0.1:43712 python demo/capture/stage_a_setup.py

Requires: pip install playwright imageio-ffmpeg pillow && playwright install chromium
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = os.environ.get("LS_URL", "http://127.0.0.1:43712").rstrip("/")
SHOTS = ROOT / "docs" / "assets" / "screenshots"
GIFS = ROOT / "docs" / "assets" / "gifs"
VIDEO = Path(os.environ.get("LS_VIDEO_DIR", ROOT / "demo" / "capture" / "_video"))
MEDIA = ROOT / "demo" / "media"
STATE = ROOT / "demo" / "capture" / "_state.json"

VIEWPORT = {"width": 1440, "height": 900}
SCALE = 2  # device pixel ratio: 2880x1800 screenshots

# Callout overlay: numbered badges and outlines drawn over the page, for
# step-by-step guides. Injected per screenshot and removed afterwards.
CALLOUT_JS = """
([items]) => {
  const layer = document.createElement('div');
  layer.id = '__callouts';
  layer.style.cssText = 'position:absolute;left:0;top:0;width:0;height:0;z-index:99999;pointer-events:none';
  document.body.appendChild(layer);
  for (const it of items) {
    const el = document.querySelector(it.sel);
    if (!el) continue;
    const r = el.getBoundingClientRect();
    const pad = it.pad ?? 4;
    const box = document.createElement('div');
    box.style.cssText = `position:absolute;left:${r.left + scrollX - pad}px;top:${r.top + scrollY - pad}px;` +
      `width:${r.width + pad * 2}px;height:${r.height + pad * 2}px;border:3px solid #e8590c;` +
      `border-radius:10px;box-shadow:0 0 0 4px rgba(232,89,12,.18)`;
    layer.appendChild(box);
    if (it.n != null) {
      const b = document.createElement('div');
      b.textContent = it.n;
      const side = it.side || 'left';
      const x = side === 'right' ? r.right + scrollX + pad + 6 : r.left + scrollX - pad - 34;
      b.style.cssText = `position:absolute;left:${x}px;top:${r.top + scrollY - pad - 6}px;width:28px;height:28px;` +
        `border-radius:50%;background:#e8590c;color:#fff;font:700 15px/28px system-ui;text-align:center;` +
        `box-shadow:0 2px 6px rgba(0,0,0,.25)`;
      layer.appendChild(b);
    }
  }
}
"""


def save_state(**kw) -> None:
    data = load_state()
    data.update(kw)
    STATE.write_text(json.dumps(data, indent=2))


def load_state() -> dict:
    return json.loads(STATE.read_text()) if STATE.exists() else {}


class Marks:
    """Record wall-clock marks relative to video start, for cutting GIFs."""

    def __init__(self, name: str):
        self.name = name
        self.t0 = time.monotonic()
        self.items: dict[str, float] = {}

    def __call__(self, label: str) -> None:
        self.items[label] = round(time.monotonic() - self.t0, 2)
        print(f"  mark {label} @ {self.items[label]}s")

    def save(self, video_path: str | None) -> None:
        marks = load_state().get("marks", {})
        marks[self.name] = {"video": str(video_path) if video_path else None, "marks": self.items}
        save_state(marks=marks)


async def shot(page, rel: str, *, full: bool = False, selector: str | None = None,
               callouts: list | None = None, clip_to=None, pad: int = 16,
               max_h: int | None = None) -> None:
    """Screenshot into docs/assets/screenshots/<rel>.png, optionally annotated.

    clip_to may be one selector or a list (their union). max_h caps a clip's
    height in CSS pixels so very long panels stay readable.
    """
    out = SHOTS / f"{rel}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Toasts are transient; never let them cover a documentation image.
    await page.add_style_tag(content="#toasts { visibility: hidden !important; }")
    if clip_to:
        # Sticky bars would float over a page-coordinate clip; flatten them.
        await page.add_style_tag(content=".topbar, .player-card, .findbar { position: static !important; }")
    if callouts:
        await page.evaluate(CALLOUT_JS, [callouts])
    try:
        if selector:
            await page.locator(selector).first.screenshot(path=str(out))
        elif clip_to:
            sels = [clip_to] if isinstance(clip_to, str) else list(clip_to)
            await page.locator(sels[0]).first.scroll_into_view_if_needed()
            await page.wait_for_timeout(200)
            sy = await page.evaluate("window.scrollY")
            sx = await page.evaluate("window.scrollX")
            boxes = [await page.locator(sel).first.bounding_box() for sel in sels]
            boxes = [b for b in boxes if b]
            x0 = min(b["x"] for b in boxes); y0 = min(b["y"] for b in boxes)
            x1 = max(b["x"] + b["width"] for b in boxes); y1 = max(b["y"] + b["height"] for b in boxes)
            h = (y1 - y0) + 2 * pad
            if max_h:
                h = min(h, max_h)
            await page.screenshot(path=str(out), full_page=True, clip={
                "x": max(0, x0 + sx - pad), "y": max(0, y0 + sy - pad),
                "width": (x1 - x0) + 2 * pad, "height": h})
        else:
            await page.screenshot(path=str(out), full_page=full)
    finally:
        await page.evaluate("() => document.getElementById('__callouts')?.remove()")
        if clip_to:
            await page.evaluate("() => document.querySelectorAll('style').forEach(s => { "
                                "if (s.textContent.includes('position: static !important')) s.remove(); })")
    print(f"  shot {out.relative_to(ROOT)}")


async def scroll_below_sticky(page, selector: str, margin: int = 24) -> None:
    """Scroll so `selector` sits just below the sticky top bar and player."""
    await page.evaluate("""([sel, margin]) => {
        const el = document.querySelector(sel);
        if (!el) return;
        el.scrollIntoView({block: 'start'});
        const sticky = [...document.querySelectorAll('.topbar, .player-card, .findbar:not([hidden])')]
          .map(e => e.getBoundingClientRect()).filter(r => r.top < 400)
          .reduce((m, r) => Math.max(m, r.bottom), 0);
        window.scrollBy(0, -(sticky + margin));
    }""", [selector, margin])
    await page.wait_for_timeout(350)


async def hide_cursor_noise(page) -> None:
    """Hide the blinking caret and smooth scrolling, for stable captures."""
    await page.add_style_tag(content=(
        "* { caret-color: transparent !important; scroll-behavior: auto !important; }"
        # The console's grey key=value details include this computer's folder
        # paths; keep them out of published images.
        " .console-log .kv { display: none !important; }"))


async def close_console(page) -> None:
    """Hide the console so clean screenshots show the page (and no local paths)."""
    btn = page.locator("#console-close")
    if await btn.is_visible():
        await btn.click()
        await page.wait_for_timeout(400)


async def wait_jobs_idle(page, timeout: float = 900) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        r = await page.request.get(f"{BASE}/api/jobs")
        data = await r.json()
        active = [j for j in data["jobs"] if j["kind"] != "download" and j["status"] in ("queued", "running")]
        if not active:
            return
        await page.wait_for_timeout(1500)
    raise TimeoutError("jobs did not finish")


async def api(page, method: str, path: str, body: dict | None = None):
    r = await page.request.fetch(f"{BASE}{path}", method=method,
                                 data=json.dumps(body) if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    if not r.ok:
        raise RuntimeError(f"{method} {path} -> {r.status}: {await r.text()}")
    return await r.json()


# --------------------------------------------------------------------- GIFs

def ffmpeg_exe() -> str:
    import shutil
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg  # type: ignore
    return imageio_ffmpeg.get_ffmpeg_exe()


def make_gif(video: str, out_name: str, clips: list[tuple[float, float, float]],
             width: int = 960, fps: int = 12) -> Path:
    """Cut `clips` [(start, end, speed), ...] from a Playwright .webm into one GIF.

    A two-pass palette keeps text crisp, and speed > 1 fast-forwards dull stretches
    such as waiting for transcription.
    """
    import subprocess
    GIFS.mkdir(parents=True, exist_ok=True)
    out = GIFS / f"{out_name}.gif"
    parts, labels = [], []
    for i, (a, b, speed) in enumerate(clips):
        parts.append(f"[0:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{speed}[c{i}]")
        labels.append(f"[c{i}]")
    chain = ";".join(parts) + f";{''.join(labels)}concat=n={len(clips)}:v=1:a=0[cat];" \
        f"[cat]fps={fps},scale={width}:-1:flags=lanczos,split[s0][s1];" \
        f"[s0]palettegen=max_colors=192:stats_mode=diff[p];[s1][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle[out]"
    subprocess.run([ffmpeg_exe(), "-loglevel", "error", "-y", "-i", video, "-filter_complex", chain,
                    "-map", "[out]", "-loop", "0", str(out)], check=True)
    print(f"  gif  {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
    return out
