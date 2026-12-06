"""Stage B: review the demo transcripts the way a researcher would, capturing
every editor feature, then the project, Settings and Activity pages.

Run after stage_a_setup.py. Every action goes through the real UI or its API.
"""
from __future__ import annotations

import asyncio
import re
from pathlib import Path

from playwright.async_api import async_playwright

from common import (BASE, ROOT, SCALE, VIEWPORT, api, close_console, hide_cursor_noise,
                    load_state, save_state, scroll_below_sticky, shot)

TALL = {"width": 1440, "height": 1150}  # editor views: room below the sticky player

SCRIPTS = ROOT / "demo" / "scripts"
ROSTERS = {
    "01-garden-focus-group.m4a": [("Interviewer", "INT", "INT"), ("Participant 01", "P01", "P1"),
                                  ("Participant 02", "P02", "P2")],
    "02-garden-interview-video.mp4": [("Interviewer", "INT", "INT"), ("Participant 04", "P04", "P1")],
    "03-entrevista-es.m4a": [("Interviewer", "INT", "INT"), ("Participant 07", "P07", "P1")],
}
SCRIPT_FOR = {
    "01-garden-focus-group.m4a": "01-garden-focus-group.txt",
    "02-garden-interview-video.mp4": "02-garden-interview-video.txt",
    "03-entrevista-es.m4a": None,  # translated: alternate by question marks instead
}


def words(text: str) -> set[str]:
    return set(re.findall(r"[a-z']+", text.lower()))


def script_lines(name: str) -> list[tuple[str, set[str]]]:
    out = []
    for raw in (SCRIPTS / name).read_text(encoding="utf-8").splitlines():
        if raw.strip() and not raw.startswith(("#", "@")):
            speaker, _voice, text = (p.strip() for p in raw.split("|", 2))
            out.append((speaker, words(text)))
    return out


def guess_speaker(text: str, lines, previous: str | None) -> str:
    w = words(text)
    if not w:
        return previous or "INT"
    best = max(lines, key=lambda line: len(w & line[1]) / (len(w) or 1))
    score = len(w & best[1]) / (len(w) or 1)
    return best[0] if score >= 0.35 else (previous or best[0])


async def open_doc(page, slug: str, doc_id: str) -> None:
    await page.goto(f"{BASE}/project/{slug}/document/{doc_id}")
    await hide_cursor_noise(page)
    await page.wait_for_selector("#segments .seg")
    await page.wait_for_timeout(1200)
    await close_console(page)


async def open_tool(page, tool_id: str) -> None:
    await page.evaluate("(id) => { const d = document.getElementById(id); if (d) d.open = true; }", tool_id)
    await page.wait_for_timeout(400)


async def setup_roster(page, roster) -> list[str]:
    await open_tool(page, "tool-speakers")
    await page.fill("#spk-count", str(len(roster)))
    await page.dispatch_event("#spk-count", "change")
    await page.wait_for_timeout(900)
    rows = page.locator("#speaker-rows .speaker-row")
    for i, (name, short, _key) in enumerate(roster):
        await rows.nth(i).locator("input.speaker-name").fill(name)
        await rows.nth(i).locator("input.speaker-name").dispatch_event("input")
        await rows.nth(i).locator("input.speaker-short").fill(short)
        await rows.nth(i).locator("input.speaker-short").dispatch_event("input")
    await page.wait_for_timeout(1800)  # speakers autosave after 0.7 s
    return [await rows.nth(i).get_attribute("data-id") for i in range(len(roster))]


async def assign_all(page, slug, doc_id, filename, ids) -> None:
    roster = ROSTERS[filename]
    key_to_id = {key: ids[i] for i, (_n, _s, key) in enumerate(roster)}
    segs = await page.evaluate(
        "() => [...document.querySelectorAll('#segments .seg')].map(s => "
        "({id: Number(s.dataset.id), text: s.querySelector('.seg-text').innerText}))")
    lines = script_lines(SCRIPT_FOR[filename]) if SCRIPT_FOR[filename] else None
    previous = None
    for i, seg in enumerate(segs):
        if lines:
            key = guess_speaker(seg["text"], lines, previous)
        else:  # translated interview: questions are the interviewer's
            key = "INT" if seg["text"].strip().endswith("?") or i == 0 or "Thank you very much" in seg["text"] else "P1"
        previous = key
        await api(page, "POST", f"/api/projects/{slug}/documents/{doc_id}/assign",
                  {"segments": [seg["id"]], "speaker_id": key_to_id[key]})


async def seg_with(page, needle: str):
    return page.locator("#segments .seg", has_text=needle).first


async def main() -> None:
    st = load_state()
    slug, docs = st["slug"], st["docs"]
    focus, video, spanish = (docs["01-garden-focus-group.m4a"], docs["02-garden-interview-video.mp4"],
                             docs["03-entrevista-es.m4a"])
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(viewport=VIEWPORT, device_scale_factor=SCALE)
        page = await ctx.new_page()
        page.on("dialog", lambda d: asyncio.ensure_future(d.accept()))

        # ---- Projects list ------------------------------------------------
        await page.goto(f"{BASE}/")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(800)
        await shot(page, "projects/04-projects-list",
                   callouts=[{"sel": "#import-btn", "n": 1, "side": "right"}])

        # ---- Focus group: speakers ----------------------------------------
        await open_doc(page, slug, focus)
        ids = await setup_roster(page, ROSTERS["01-garden-focus-group.m4a"])
        save_state(focus_speakers=ids)
        await shot(page, "speakers/01-speaker-panel", clip_to="#tool-speakers", pad=12)
        await assign_all(page, slug, focus, "01-garden-focus-group.m4a", ids)
        await open_doc(page, slug, focus)

        # ---- Overview and player -----------------------------------------
        await page.set_viewport_size(TALL)
        await page.wait_for_timeout(400)
        await shot(page, "editor/01-editor-overview")
        await shot(page, "editor/02-player-ribbon", clip_to=".player-card", pad=10)
        await page.set_viewport_size(TALL)
        await scroll_below_sticky(page, "#segments .turn:nth-child(2)")
        await shot(page, "speakers/02-tagged-turns",
                   callouts=[{"sel": "#segments .turn:nth-child(3) .chips", "n": 1}])

        # ---- Word confidence hover card ----------------------------------
        low = page.locator("#segments span.w.low").first
        await low.scroll_into_view_if_needed()
        await page.evaluate("(el) => el.setAttribute('id', '__lowword')", await low.element_handle())
        await scroll_below_sticky(page, "#__lowword", margin=160)
        await low.hover()
        await page.wait_for_timeout(1500)
        await shot(page, "editor/03-word-confidence")
        await page.mouse.move(5, 5)

        # ---- Edit a misheard segment -------------------------------------
        seg = await seg_with(page, "road at Allah")
        await seg.scroll_into_view_if_needed()
        text_el = seg.locator(".seg-text")
        await text_el.click()
        await page.wait_for_timeout(500)
        current = await text_el.inner_text()
        await page.keyboard.press("Meta+A")
        await page.keyboard.type(current.replace("road at Allah", "rototiller"), delay=4)
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(2500)
        seg = await seg_with(page, "borrowed rototiller")
        await page.evaluate("(el) => el.setAttribute('id', '__edited')", await seg.element_handle())
        await scroll_below_sticky(page, "#__edited", margin=140)
        await shot(page, "editor/04-editing-segment")
        await shot(page, "exports/01-stale-timings", clip_to="#stale-warning", pad=12)

        # ---- Text size ------------------------------------------------------
        await page.locator("#text-larger").scroll_into_view_if_needed()
        await page.click("#text-larger")
        await page.click("#text-larger")
        await page.wait_for_timeout(500)
        await scroll_below_sticky(page, ".text-size", margin=30)
        await shot(page, "editor/05-text-size", callouts=[{"sel": ".text-size", "n": 1, "pad": 6}])
        await page.click("#text-smaller")
        await page.click("#text-smaller")
        await page.wait_for_timeout(1200)

        # ---- Find and replace: neighbor -> neighbour -----------------------
        await page.keyboard.press("Control+f")
        await page.wait_for_timeout(300)
        await page.fill("#find-input", "neighbor")
        await page.fill("#replace-input", "neighbour")
        await page.wait_for_timeout(700)
        await page.evaluate("window.scrollTo(0, 0)")
        await page.wait_for_timeout(300)
        await page.keyboard.press("Enter")  # jump to the first match below the sticky bars
        await page.wait_for_timeout(500)
        await shot(page, "find-replace/01-findbar",
                   callouts=[{"sel": "#find-input", "n": 1}, {"sel": "#replace-input", "n": 2},
                             {"sel": "#replace-all", "n": 3, "side": "right"}])
        await page.click("#replace-all")
        await page.wait_for_timeout(1500)
        await page.click("#find-close")

        # ---- Proofreading menu ---------------------------------------------
        await page.wait_for_timeout(3000)  # let the background sweep flag words
        point = await page.evaluate("""() => {
            for (const name of ['ls-spell', 'ls-artefact']) {
                const h = CSS.highlights && CSS.highlights.get(name);
                if (!h) continue;
                for (const range of h) {
                    const el = range.startContainer.parentElement;
                    if (!el || !el.closest('#segments')) continue;
                    el.scrollIntoView({block: 'center'});
                    const r = range.getBoundingClientRect();
                    if (r.width) return {x: r.x + r.width / 2, y: r.y + r.height / 2};
                }
            }
            return null;
        }""")
        if point:
            await page.wait_for_timeout(400)
            point = await page.evaluate("""() => {
                for (const name of ['ls-spell', 'ls-artefact']) {
                    const h = CSS.highlights && CSS.highlights.get(name);
                    if (!h) continue;
                    for (const range of h) {
                        const r = range.getBoundingClientRect();
                        if (r.width && r.top > 560 && r.bottom < innerHeight - 80)
                            return {x: r.x + r.width / 2, y: r.y + r.height / 2};
                    }
                }
                return null;
            }""") or point
            await page.mouse.click(point["x"], point["y"], button="right")
            await page.wait_for_timeout(900)
            await shot(page, "find-replace/02-proofread-menu")
            await page.keyboard.press("Escape")
        else:
            print("  WARN no proofreading flags found")

        # ---- Flag the garbled line, then Review Mode -------------------------
        garbled = await seg_with(page, "Professor Beans.")
        lines = page.locator("#segments .seg")
        count = await lines.count()
        for i in range(count):
            t = (await lines.nth(i).locator(".seg-text").inner_text()).strip()
            if t.lower().startswith("and professor beans") or "help from and" in t:
                await lines.nth(i).locator("button[data-act=flag]").click()
                await page.wait_for_timeout(400)
        await open_tool(page, "tool-review")
        await page.click("#review-next")
        await page.wait_for_timeout(800)
        first_done = page.locator("#review-items button", has_text="Reviewed").first
        if await first_done.count():
            await first_done.click()
            await page.wait_for_timeout(800)
        await shot(page, "review/01-review-panel", clip_to="#tool-review", pad=12, max_h=1000)

        # ---- Comments ------------------------------------------------------
        await open_tool(page, "tool-notes")
        garble_start = await page.evaluate(
            "() => { const s = [...document.querySelectorAll('#segments .seg')].find(e => "
            "e.innerText.includes('help from')); return s ? Number(s.querySelector('.seg-stamp').dataset.play) : 110; }")
        for t, kind, text, author in (
            (round(garble_start, 1), "question", "Two names here are unclear. Please check the spelling against the audio.", "Reviewer A"),
            (61.0, "comment", "Good example of community-building theme; tag for coding.", "Reviewer A"),
        ):
            await page.fill("#annotation-time", str(t))
            await page.select_option("#annotation-kind", kind)
            await page.fill("#annotation-text", text)
            await page.fill("#annotation-author", author)
            await page.click("#annotation-add")
            await page.wait_for_timeout(700)
        await shot(page, "comments/01-notes-panel", clip_to="#tool-notes", pad=12)

        # ---- De-identification -------------------------------------------
        await open_tool(page, "tool-deid")
        await page.fill("#deid-custom-patterns",
                        "Name: \\b(Marisol Okafor|Delgado)\\b\nSchool: Jefferson Elementary")
        await page.click("#deid-scan")
        await page.wait_for_timeout(1800)
        rep = page.locator("#deid-items button", has_text="Replace").first
        if await rep.count():
            await rep.click()
            await page.wait_for_timeout(1500)
        await shot(page, "deid/01-deid-results", clip_to="#tool-deid", pad=12)

        # ---- Handoff panel -------------------------------------------------
        await page.fill("#handoff-instructions", "Please check speaker turns 3-6 and the two flagged lines.")
        await shot(page, "comments/02-handoff-panel", clip_to="#offline-handoff", pad=12)

        # ---- Re-timestamp and downloads ------------------------------------
        await page.click("#retimestamp")
        await page.wait_for_timeout(4000)
        await close_console(page)
        await shot(page, "exports/02-downloads", clip_to=".card:has(#outputs)", pad=12)

        await ctx.close()
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
