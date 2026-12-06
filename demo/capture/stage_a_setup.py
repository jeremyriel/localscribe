"""Stage A: create the demo project through the UI, upload the synthetic
recordings, transcribe them, and capture each step.

Expects a fresh instance (no projects) with large-v3-turbo-mlx-4bit (or another
English-capable model) selected and small-mlx downloaded for translation.
"""
from __future__ import annotations

import asyncio

from playwright.async_api import async_playwright

from common import (BASE, MEDIA, SCALE, VIDEO, VIEWPORT, Marks, api, close_console, hide_cursor_noise,
                    save_state, shot, wait_jobs_idle)

TITLE = "Maple Street Community Garden Study"


async def main() -> None:
    VIDEO.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(viewport=VIEWPORT, device_scale_factor=SCALE,
                                        record_video_dir=str(VIDEO), record_video_size=VIEWPORT)
        page = await ctx.new_page()
        marks = Marks("setup")

        # ---- Projects index, empty --------------------------------------
        await page.goto(f"{BASE}/")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(1200)
        marks("index")
        await shot(page, "getting-started/01-projects-empty")

        # ---- New project form ------------------------------------------
        await page.click("#new-project-btn")
        await page.select_option("#np-sensitivity", "no_phi")
        await page.fill("#np-title", TITLE)
        await page.fill("#np-pi", "Dr. Ada Example (fictional)")
        await page.fill("#np-irb", "DEMO-2026-0001")
        await page.fill("#np-desc", "Synthetic demo project: fictional focus groups and interviews about a "
                                    "neighbourhood garden, voiced with text-to-speech.")
        await page.wait_for_timeout(400)
        await shot(page, "projects/01-new-project-form", clip_to="#new-project",
                   callouts=[{"sel": "#np-sensitivity", "n": 1}, {"sel": "#np-title", "n": 2},
                             {"sel": "#new-project button[type=submit]", "n": 3, "side": "right"}])
        marks("create")
        await page.click("#new-project button[type=submit]")
        await page.wait_for_url("**/project/**")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(1200)
        slug = page.url.rstrip("/").split("/project/")[1]
        save_state(slug=slug)
        await shot(page, "projects/02-project-page-empty")

        # ---- Project details (metadata) ---------------------------------
        await page.click("#edit-meta-btn")
        await page.fill("#m-scheme", "P01, P02, ...")
        await page.fill("#m-tags", "demo, community, focus group")
        await page.fill("#m-glossary", "Maple Street, Jefferson Elementary, vermicompost, rototiller, "
                                       "Lakeside Neighbourhood Fund, Professor Beans")
        await page.fill("#m-consent", "Synthetic data only. No real participants.")
        await page.wait_for_timeout(300)
        await shot(page, "projects/03-project-details", clip_to="#meta-form",
                   callouts=[{"sel": "#m-glossary", "n": 1}])
        await page.click("#meta-form button[type=submit]")
        await page.wait_for_timeout(1200)

        # ---- Add recordings ----------------------------------------------
        drop = page.locator("#dropzone")
        await drop.scroll_into_view_if_needed()
        await page.wait_for_timeout(300)
        await shot(page, "recordings/01-add-recordings", clip_to="#dropzone", pad=24,
                   callouts=[{"sel": "#pick-files", "n": 1, "side": "right"}])
        marks("upload")
        await page.set_input_files("#file-input", [
            str(MEDIA / "01-garden-focus-group.m4a"),
            str(MEDIA / "02-garden-interview-video.mp4"),
            str(MEDIA / "03-entrevista-es.m4a"),
        ])
        await page.wait_for_function(
            "document.querySelectorAll('#doc-rows tr[data-id]').length >= 3", timeout=60000)
        await page.wait_for_timeout(2500)
        await page.locator("#operation-picker").scroll_into_view_if_needed()
        await page.wait_for_timeout(500)
        await shot(page, "recordings/02-recordings-uploaded")

        # ---- Transcribe the two English files ------------------------------
        await page.select_option("#language-select", "auto")
        await page.wait_for_timeout(500)
        await shot(page, "transcribe/01-operation-and-language",
                   clip_to=["#operation-picker", "#language-select", "#transcribe-btn"], pad=48,
                   callouts=[{"sel": "#operation-picker", "n": 1}, {"sel": "#language-select", "n": 2},
                             {"sel": "#transcribe-btn", "n": 3, "side": "right"}])
        docs = await api(page, "GET", f"/api/projects/{slug}")
        ids = {d["filename"]: d["id"] for d in docs["documents"]}
        save_state(docs=ids)
        english = [ids["01-garden-focus-group.m4a"], ids["02-garden-interview-video.mp4"]]
        spanish = ids["03-entrevista-es.m4a"]

        marks("transcribe")
        # Start the English pair from their row buttons so the Spanish file waits.
        for doc_id in english:
            await page.click(f'#doc-rows tr[data-id="{doc_id}"] button[data-act=one]')
            await page.wait_for_timeout(800)
        # Wait until a transcription is visibly under way before capturing.
        for _ in range(240):
            jobs = (await api(page, "GET", "/api/jobs"))["jobs"]
            running = [j for j in jobs if j["kind"] == "transcribe" and j["status"] == "running"]
            if running and 0.2 <= (running[0].get("progress") or 0) <= 0.85:
                break
            await page.wait_for_timeout(500)
        await page.wait_for_timeout(800)
        marks("progress")
        await shot(page, "transcribe/02-transcribing-console")
        await wait_jobs_idle(page)
        marks("done")
        await page.goto(f"{BASE}/project/{slug}")
        await hide_cursor_noise(page)
        await page.wait_for_timeout(1500)
        await close_console(page)
        await page.locator("#doc-table").scroll_into_view_if_needed()
        await shot(page, "transcribe/03-transcribed")

        # ---- Translate the Spanish file ------------------------------------
        await api(page, "POST", "/api/settings", {"values": {"model": "small-mlx"}})
        await page.goto(f"{BASE}/project/{slug}")
        await hide_cursor_noise(page)
        await page.check("input[name=operation][value=translate]")
        await page.select_option("#language-select", "es")
        await page.wait_for_timeout(1200)
        await close_console(page)
        await page.locator("#operation-picker").scroll_into_view_if_needed()
        await shot(page, "languages/01-translate-to-english",
                   clip_to=["#operation-picker", "#language-select", "#transcribe-btn"], pad=48,
                   callouts=[{"sel": "input[name=operation][value=translate]", "n": 1, "pad": 10},
                             {"sel": "#language-select", "n": 2}])
        await page.click(f'#doc-rows tr[data-id="{spanish}"] button[data-act=one]')
        await page.wait_for_timeout(1500)
        await wait_jobs_idle(page)

        # Restore: the project defaults back to Transcribe, and Turbo is the model.
        await page.goto(f"{BASE}/project/{slug}")
        await page.check("input[name=operation][value=transcribe]")
        await page.wait_for_timeout(800)
        await api(page, "POST", "/api/settings", {"values": {"model": "large-v3-turbo-mlx-4bit"}})

        video = await page.video.path()
        await ctx.close()
        marks.save(str(video))
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
