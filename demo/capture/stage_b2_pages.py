"""Stage B2: edit history, validation, the other recordings, the project page,
Settings, Activity & Diagnostics, Lexend and About. Run after stage_b_review.py.
"""
from __future__ import annotations

import asyncio

from playwright.async_api import async_playwright

from common import BASE, SCALE, VIEWPORT, api, close_console, hide_cursor_noise, load_state, shot
from stage_b_review import ROSTERS, assign_all, open_doc, setup_roster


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
        await open_doc(page, slug, focus)  # reload: Edit history is rendered server-side

        # ---- Edit history -------------------------------------------------
        await page.evaluate("() => { const d = [...document.querySelectorAll('details')].find(e => "
                            "e.querySelector('summary')?.textContent.includes('Edit history')); if (d) d.open = true; }")
        await page.wait_for_timeout(400)
        await shot(page, "editor/06-edit-history",
                   clip_to="details:has(summary:has-text('Edit history'))", pad=12)

        # ---- Validation ------------------------------------------------------
        await page.click("#review-start")
        await page.wait_for_timeout(1200)
        await page.fill("#validation-reviewer", "Reviewer A (demo)")
        await page.fill("#validation-notes", "Full pass against the audio; names checked.")
        await shot(page, "validation/01-signoff-panel", clip_to="#validation-panel", pad=12,
                   callouts=[{"sel": "#validation-sign", "n": 1, "side": "right"}])

        # ---- Interview video: roster only (turns are tagged in the GIF) ------
        await open_doc(page, slug, video)
        await setup_roster(page, ROSTERS["02-garden-interview-video.mp4"])

        # ---- Spanish translation -----------------------------------------
        await open_doc(page, slug, spanish)
        sp_ids = await setup_roster(page, ROSTERS["03-entrevista-es.m4a"])
        await assign_all(page, slug, spanish, "03-entrevista-es.m4a", sp_ids)
        await open_doc(page, slug, spanish)
        await shot(page, "languages/02-translated-document")

        # ---- Project page: vocabulary, recovery ------------------------------
        await page.goto(f"{BASE}/project/{slug}")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(1000)
        await close_console(page)
        await page.evaluate("document.querySelector('#vocabulary-create-form')?.closest('details')?.setAttribute('open', '')")
        await page.fill("#vocabulary-name", "Garden study terms")
        await page.fill("#vocabulary-terms", "rototiller\nvermicompost\nhugelkultur\nLakeside Neighbourhood Fund\n"
                                             "Jefferson Elementary\nProfessor Beans")
        await shot(page, "vocabulary/01-vocabulary-card", clip_to="#vocabulary-card", pad=12)
        await page.click("#vocabulary-create-form button[type=submit]")
        await page.wait_for_timeout(1500)
        await page.goto(f"{BASE}/project/{slug}")
        await hide_cursor_noise(page)
        await page.click("#create-snapshot-btn")
        await page.wait_for_timeout(4000)
        await close_console(page)
        await shot(page, "recovery/01-recovery-backup", clip_to="#recovery-backup", pad=12)

        # ---- Settings ------------------------------------------------------
        await page.goto(f"{BASE}/settings")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(1200)
        await close_console(page)
        card = page.locator(".card", has_text="This machine").first
        await shot(page, "settings/01-this-machine", selector=".card:has-text('This machine')")
        await shot(page, "settings/02-models-table", clip_to="table.model-table", pad=16, max_h=1150)
        await page.evaluate("document.querySelectorAll('details').forEach(d => { if (d.id && d.id.includes('display')) d.open = true; })")
        await page.wait_for_timeout(300)
        await shot(page, "settings/05-accessibility-display", clip_to="[id*='display']", pad=12)
        await shot(page, "settings/06-health-checks", clip_to="#local-health", pad=12)
        # Offline lock on, saved, so the badge shows too.
        await api(page, "POST", "/api/settings", {"values": {"offline_lock": True}})
        for _ in range(5):  # the page can render before the new setting is applied
            await page.goto(f"{BASE}/settings#privacy-network")
            await hide_cursor_noise(page)
            await page.wait_for_timeout(1000)
            if await page.locator("#f-offline_lock").is_checked():
                break
        await page.evaluate("document.querySelectorAll('details').forEach(d => { if (d.id && d.id.includes('privacy')) d.open = true; })")
        await page.locator("#f-offline_lock").scroll_into_view_if_needed()
        await page.evaluate("window.scrollBy(0, -140)")
        await page.wait_for_timeout(300)
        await shot(page, "settings/03-offline-lock",
                   callouts=[{"sel": "#f-offline_lock", "n": 1, "pad": 6}, {"sel": ".lock-badge", "n": 2}])
        await page.evaluate("window.scrollTo(0, 0)")
        await page.click("#engine-pill")
        await page.wait_for_timeout(1200)
        await shot(page, "settings/04-engine-popover", clip_to="#engine-panel", pad=14)

        # ---- Activity & Diagnostics -------------------------------------
        await page.goto(f"{BASE}/privacy")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(1000)
        await close_console(page)
        await shot(page, "activity/01-activity")
        await page.evaluate("document.getElementById('diagnostics').open = true")
        await page.click("#preview-diagnostics")
        await page.wait_for_timeout(1500)
        await shot(page, "activity/02-diagnostics", clip_to="#diagnostics", pad=12)

        # ---- Lexend --------------------------------------------------------
        await api(page, "POST", "/api/settings", {"values": {"readable_font": True}})
        await open_doc(page, slug, focus)
        await shot(page, "editor/07-lexend")
        await api(page, "POST", "/api/settings", {"values": {"readable_font": False}})

        # ---- About ---------------------------------------------------------
        await page.goto(f"{BASE}/about")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(800)
        await close_console(page)
        await shot(page, "about/01-about")

        await ctx.close()
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
