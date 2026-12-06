"""Stage C: record short screen captures and turn them into GIFs.

Run after stage_b2_pages.py. Each GIF is recorded in its own browser context
(1280x800 video) and cut to its highlights with make_gif().
"""
from __future__ import annotations

import asyncio
import sys
import time

from playwright.async_api import async_playwright

from common import (BASE, MEDIA, VIDEO, api, close_console, hide_cursor_noise, load_state,
                    make_gif, wait_jobs_idle)

SIZE = {"width": 1280, "height": 800}


class Clock:
    def __init__(self):
        self.t0 = time.monotonic()

    def __call__(self) -> float:
        return round(time.monotonic() - self.t0, 2)


async def recorder(browser):
    VIDEO.mkdir(parents=True, exist_ok=True)
    ctx = await browser.new_context(viewport=SIZE, record_video_dir=str(VIDEO), record_video_size=SIZE)
    page = await ctx.new_page()
    page.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
    return ctx, page, Clock()


async def finish(ctx, page) -> str:
    path = await page.video.path()
    await ctx.close()
    return str(path)


async def open_editor(page, slug, doc_id):
    await page.goto(f"{BASE}/project/{slug}/document/{doc_id}")
    await hide_cursor_noise(page)
    await page.wait_for_selector("#segments .seg")
    await page.wait_for_timeout(900)
    await close_console(page)


async def glide_click(page, locator, pause=550):
    """Move the pointer visibly to an element, then click it."""
    box = await locator.bounding_box()
    if box:
        await page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2, steps=18)
    await page.wait_for_timeout(180)
    await locator.click()
    await page.wait_for_timeout(pause)


async def hero(browser, st):
    """Upload -> transcribe -> review, in about 20 seconds."""
    created = await (await browser.new_page()).request.post(
        f"{BASE}/api/projects", data='{"title": "Walkthrough", "data_sensitivity": "no_phi"}',
        headers={"Content-Type": "application/json"})
    temp_slug = (await created.json())["project"]["slug"]
    ctx, page, t = await recorder(browser)
    await page.goto(f"{BASE}/project/{temp_slug}")
    await hide_cursor_noise(page)
    await page.evaluate("document.querySelector('#dropzone').closest('.card').scrollIntoView({block: 'start'}); window.scrollBy(0, -80)")
    await page.wait_for_timeout(900)
    a = t()
    await page.set_input_files("#file-input", [str(MEDIA / "02-garden-interview-video.mp4")])
    await page.wait_for_function("document.querySelectorAll('#doc-rows tr[data-id]').length >= 1")
    await page.wait_for_timeout(1200)
    await page.locator("#operation-picker").scroll_into_view_if_needed()
    await page.wait_for_timeout(500)
    await glide_click(page, page.locator("#transcribe-btn"), pause=300)
    b = t()
    await wait_jobs_idle(page)
    c = t()
    # Close the console at once: its last lines print this computer's folder path.
    await close_console(page)
    await page.wait_for_timeout(1500)
    d = t()
    # Jump to the fully reviewed focus group for the editing highlights.
    await open_editor(page, st["slug"], st["docs"]["01-garden-focus-group.m4a"])
    await page.evaluate("document.querySelector('#segments').scrollIntoView({block: 'start'}); window.scrollBy(0, -420)")
    await page.wait_for_timeout(800)
    e = t()
    words = page.locator("#segments span.w")
    for i in (3, 9, 14):
        await glide_click(page, words.nth(i), pause=650)
    await page.keyboard.press("Escape")
    low = page.locator("#segments span.w.low").first
    await low.scroll_into_view_if_needed()
    await page.mouse.move(5, 5)
    await page.wait_for_timeout(300)
    box = await low.bounding_box()
    await page.mouse.move(box["x"] + 4, box["y"] + 6, steps=20)
    await page.wait_for_timeout(1900)
    f = t()
    video = await finish(ctx, page)
    make_gif(video, "hero", [(a - 0.3, b, 1.0), (b, c - 1.2, max(1.0, (c - b) / 4.0)), (c + 0.8, d, 1.0),
                             (e - 0.2, f, 1.0)],
             width=960, fps=12)
    await (await browser.new_page()).request.delete(f"{BASE}/api/projects/{temp_slug}?snapshot=false")


async def speakers(browser, st):
    """Tag the interview's turns with the chips and number keys."""
    doc = st["docs"]["02-garden-interview-video.mp4"]
    ctx, page, t = await recorder(browser)
    await open_editor(page, st["slug"], doc)
    await page.evaluate("document.querySelector('#segments').scrollIntoView({block: 'start'}); window.scrollBy(0, -420)")
    await page.wait_for_timeout(900)
    a = t()
    turns = page.locator("#segments .turn")
    count = await turns.count()
    for i in range(min(count, 6)):
        turn = page.locator("#segments .turn").nth(i)
        chips = turn.locator(".chip[data-assign]:not(.chip-clear)")
        target = chips.nth(0 if i % 2 == 0 else 1)  # interviewer, participant, ...
        await turn.scroll_into_view_if_needed()
        await glide_click(page, target, pause=700)
    b = t()
    video = await finish(ctx, page)
    make_gif(video, "speakers", [(a - 0.3, b + 0.3, 1.0)], width=880, fps=12)


async def find_replace(browser, st):
    doc = st["docs"]["02-garden-interview-video.mp4"]
    ctx, page, t = await recorder(browser)
    await open_editor(page, st["slug"], doc)
    await page.evaluate("document.querySelector('#segments').scrollIntoView({block: 'start'}); window.scrollBy(0, -250)")
    await page.wait_for_timeout(700)
    a = t()
    await page.keyboard.press("Control+f")
    await page.wait_for_timeout(500)
    await page.locator("#find-input").type("harvest share", delay=100)
    await page.wait_for_timeout(700)
    await page.locator("#replace-input").click()
    await page.locator("#replace-input").type("Harvest Share", delay=100)
    await page.wait_for_timeout(500)
    await glide_click(page, page.locator("#replace-all"), pause=1800)
    b = t()
    await page.click("#find-close")
    video = await finish(ctx, page)
    make_gif(video, "find-replace", [(a - 0.2, b, 1.0)], width=880, fps=12)


async def click_words(browser, st):
    doc = st["docs"]["01-garden-focus-group.m4a"]
    ctx, page, t = await recorder(browser)
    await open_editor(page, st["slug"], doc)
    a = t()
    for _ in range(3):
        await glide_click(page, page.locator("#jump-low"), pause=1300)
    b = t()
    video = await finish(ctx, page)
    make_gif(video, "uncertain-words", [(a - 0.2, b, 1.0)], width=880, fps=12)


async def review(browser, st):
    doc = st["docs"]["01-garden-focus-group.m4a"]
    ctx, page, t = await recorder(browser)
    await open_editor(page, st["slug"], doc)
    a = t()
    await glide_click(page, page.locator("a[data-open-tool][href='#tool-review']"), pause=900)
    for _ in range(3):
        await glide_click(page, page.locator("#review-next"), pause=900)
        done = page.locator("#review-items button", has_text="Reviewed").first
        if await done.count():
            await glide_click(page, done, pause=900)
    b = t()
    video = await finish(ctx, page)
    make_gif(video, "review-mode", [(a - 0.2, b, 1.0)], width=800, fps=10)


async def text_size(browser, st):
    doc = st["docs"]["01-garden-focus-group.m4a"]
    ctx, page, t = await recorder(browser)
    await open_editor(page, st["slug"], doc)
    await page.evaluate("document.querySelector('.text-size').scrollIntoView({block: 'start'}); window.scrollBy(0, -420)")
    await page.wait_for_timeout(700)
    a = t()
    for _ in range(4):
        await glide_click(page, page.locator("#text-larger"), pause=500)
    await page.wait_for_timeout(700)
    for _ in range(4):
        await glide_click(page, page.locator("#text-smaller"), pause=400)
    b = t()
    video = await finish(ctx, page)
    make_gif(video, "text-size", [(a - 0.2, b + 0.4, 1.0)], width=880, fps=12)


async def main() -> None:
    st = load_state()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await api(page, "POST", "/api/settings", {"values": {"offline_lock": False, "readable_font": False,
                                                             "editor_text_size": 100}})
        await page.close()
        wanted = set(sys.argv[1:])  # optionally record only some, e.g. `find_replace review`
        for fn in (hero, speakers, find_replace, click_words, review, text_size):
            if wanted and fn.__name__ not in wanted:
                continue
            print(f"recording {fn.__name__}")
            await fn(browser, st)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
