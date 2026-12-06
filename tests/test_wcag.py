"""Dynamic WCAG 2.1 AA audit of the running interface (axe-core + Playwright).

Run with: python -m tests.test_wcag

What it does:
  * starts the app in a subprocess on a free port with a throwaway data folder
    (never the real projects/ or settings.json, and never the instance on the
    default port);
  * seeds a synthetic project by importing a generated .lsproj archive: one
    transcribed document with words, a speaker roster and a short silent WAV,
    so no Whisper model is needed;
  * runs axe-core (vendored in tests/vendor/axe-core, so it works offline) in
    headless Chromium with the wcag2a, wcag2aa, wcag21a and wcag21aa rule tags
    on every page, including variants with the Lexend font and with the
    transcript text size at 200%;
  * adds checks axe cannot make: no horizontal page scroll at 320 CSS px and
    with text enlarged (1.4.4 / 1.4.10), segment tools never overlapping the
    transcript text, and keyboard Tab reaching the main controls with a
    visible focus indicator of at least 3:1 contrast (2.1.1 / 2.4.7).

Automated checks find a subset of WCAG failures; passing them does not prove
conformance. See docs/accessibility.md for the manual checks that remain.

Requires Playwright with Chromium:
    pip install playwright && python -m playwright install chromium
Without it the suite prints SKIP and exits 0, unless LS_REQUIRE_WCAG=1.
"""

from __future__ import annotations

import io
import json
import os
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import uuid
import wave
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

AXE = ROOT / "tests" / "vendor" / "axe-core" / "axe.min.js"
WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]
SLUG = "wcag-audit"
DOC_ID = "wcag-doc"
FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    if condition:
        print(f"  ok   {label}")
    else:
        print(f"  FAIL {label}")
        if detail:
            for line in detail.rstrip().splitlines():
                print(f"         {line}")
        FAILURES.append(label)


# ---------------------------------------------------------------------------
# Synthetic project
# ---------------------------------------------------------------------------

SENTENCES = [
    ("s1", "Thank you for joining us today. Could you start by describing your role?"),
    ("s2", "Sure. I coordinate the after-school programme and train new volunteers."),
    ("s2", "Most of my week is spent planning sessions with the teaching staff."),
    ("s1", "What changed for you when the programme moved to the new building?"),
    ("s2", "Honestly, the biggest change was having a quiet room for reading."),
    ("", "Background noise and an unclear phrase that nobody has assigned yet."),
]


def _silent_wav(seconds: float) -> bytes:
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(8000)
        out.writeframes(struct.pack("<h", 0) * int(8000 * seconds))
    return buffer.getvalue()


def _transcript() -> dict:
    from app import transcript

    segments = []
    clock = 0.0
    for index, (speaker, text) in enumerate(SENTENCES):
        words = []
        cursor = clock
        for position, token in enumerate(text.split()):
            # A couple of low-confidence words so the "unsure" styling renders.
            probability = 0.42 if position == 3 and index % 2 else 0.97
            words.append(transcript.make_word(token, cursor, cursor + 0.3, probability))
            cursor += 0.34
        segments.append(transcript.make_segment(
            index, clock, cursor, text, words, speaker_id=speaker,
            review={"flagged": index == 4},
        ))
        clock = cursor + (2.0 if index == 2 else 0.4)
    doc = transcript.new_document(
        duration=clock, model="synthetic-fixture", language="en",
        language_probability=0.99, engine={"name": "synthetic-fixture"},
        operation="transcribe",
    )
    doc["speakers"] = [
        {"id": "s1", "name": "Interviewer", "short": "INT", "color": transcript.PALETTE[0]},
        {"id": "s2", "name": "Participant 01", "short": "P01", "color": transcript.PALETTE[1]},
    ]
    doc["segments"] = segments
    doc["text"] = " ".join(segment["text"] for segment in segments)
    return doc


def _archive() -> bytes:
    doc = _transcript()
    media = f"media/{DOC_ID}__interview.wav"
    files = {
        "localscribe-manifest.json": {
            "format": "localscribe-project", "format_version": 1,
            "slug": SLUG, "title": "WCAG audit project",
        },
        "project.json": {
            "slug": SLUG, "title": "WCAG audit project",
            "description": "Synthetic interview used by the accessibility audit.",
            "principal_investigator": "Test Investigator", "irb_protocol": "TEST-001",
            "tags": ["synthetic", "audit"],
            "created": "2026-01-02T03:04:05+00:00", "updated": "2026-01-02T03:04:05+00:00",
        },
        f"documents/{DOC_ID}/document.json": {
            "id": DOC_ID, "filename": "interview.wav", "media_path": media,
            "status": "transcribed", "duration": doc["duration"],
            "created": "2026-01-02T03:04:05+00:00",
            "engine": {"name": "synthetic-fixture"},
        },
        f"documents/{DOC_ID}/transcript.json": doc,
    }
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, payload in files.items():
            archive.writestr(name, json.dumps(payload, indent=2))
        archive.writestr(media, _silent_wav(doc["duration"] + 0.5))
    return buffer.getvalue()


# ---------------------------------------------------------------------------
# App instance
# ---------------------------------------------------------------------------

def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class Instance:
    def __init__(self, data_dir: Path):
        self.port = _free_port()
        self.base = f"http://127.0.0.1:{self.port}"
        (data_dir / "settings.json").write_text(json.dumps({
            # Keep the test instance off the network entirely.
            "check_for_updates": False,
            "offline_lock": True,
        }), encoding="utf-8")
        env = dict(os.environ, LOCALSCRIBE_PORT=str(self.port),
                   LOCALSCRIBE_DATA_DIR=str(data_dir), PYTHONUNBUFFERED="1")
        self.log = (data_dir / "server.log").open("w", encoding="utf-8")
        self.process = subprocess.Popen(
            [sys.executable, "-m", "app.server"], cwd=ROOT, env=env,
            stdout=self.log, stderr=subprocess.STDOUT,
        )
        deadline = time.time() + 60
        while time.time() < deadline:
            if self.process.poll() is not None:
                raise RuntimeError(f"server exited early; see {data_dir / 'server.log'}")
            try:
                with urllib.request.urlopen(f"{self.base}/api/instance", timeout=1):
                    return
            except (urllib.error.URLError, OSError):
                time.sleep(0.25)
        raise RuntimeError("server did not start within 60 seconds")

    def request(self, method: str, path: str, body: bytes | None = None,
                content_type: str = "application/json") -> dict:
        request = urllib.request.Request(
            self.base + path, data=body, method=method,
            headers={"Content-Type": content_type, "Origin": self.base},
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))

    def settings(self, **values) -> None:
        self.request("POST", "/api/settings", json.dumps({"values": values}).encode())

    def import_project(self, archive: bytes) -> dict:
        boundary = uuid.uuid4().hex
        body = b"".join([
            f"--{boundary}\r\n".encode(),
            b'Content-Disposition: form-data; name="mode"\r\n\r\nrename\r\n',
            f"--{boundary}\r\n".encode(),
            b'Content-Disposition: form-data; name="file"; filename="wcag.lsproj"\r\n',
            b"Content-Type: application/octet-stream\r\n\r\n",
            archive, b"\r\n",
            f"--{boundary}--\r\n".encode(),
        ])
        return self.request("POST", "/api/projects/import", body,
                            f"multipart/form-data; boundary={boundary}")

    def stop(self) -> None:
        self.process.terminate()
        try:
            self.process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        self.log.close()


# ---------------------------------------------------------------------------
# Browser helpers
# ---------------------------------------------------------------------------

def _open_page(page, url: str) -> None:
    page.goto(url, wait_until="load")
    page.wait_for_load_state("networkidle")
    # Let scripts render (the transcript is drawn client-side) and fonts settle.
    page.evaluate("document.fonts.ready.then(() => true)")
    page.wait_for_timeout(250)


def _open_all_details(page) -> None:
    page.evaluate("document.querySelectorAll('details').forEach(d => { d.open = true; })")
    page.wait_for_timeout(150)


def _axe(page, label: str) -> None:
    if not page.evaluate("typeof window.axe !== 'undefined'"):
        page.add_script_tag(path=str(AXE))
    result = page.evaluate(
        """(tags) => axe.run(document, {
             runOnly: {type: 'tag', values: tags},
             resultTypes: ['violations'],
           }).then(r => r.violations.map(v => ({
             id: v.id, impact: v.impact, help: v.help,
             nodes: v.nodes.slice(0, 6).map(n => ({
               target: n.target.join(' '),
               summary: (n.failureSummary || '').split('\\n').slice(1, 3).join(' ').trim(),
             })),
             count: v.nodes.length,
           })))""",
        WCAG_TAGS,
    )
    detail = []
    for violation in result:
        detail.append(f"[{violation['impact']}] {violation['id']}: {violation['help']} "
                      f"({violation['count']} node(s))")
        for node in violation["nodes"]:
            detail.append(f"    {node['target']}  -- {node['summary'][:200]}")
    check(f"axe WCAG 2.1 A/AA: {label}", not result, "\n".join(detail))


def _no_horizontal_scroll(page, label: str) -> None:
    sizes = page.evaluate("""() => {
        const root = document.documentElement;
        const wide = [];
        for (const el of document.querySelectorAll('main *, header *')) {
          const r = el.getBoundingClientRect();
          if (r.width && r.right > root.clientWidth + 1 && !el.closest('.table-wrap')) {
            wide.push(`${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}.${[...el.classList].join('.')} right=${Math.round(r.right)}`);
          }
        }
        return {scroll: root.scrollWidth, client: root.clientWidth, wide: wide.slice(0, 8)};
    }""")
    check(f"no horizontal scroll: {label}", sizes["scroll"] <= sizes["client"] + 1,
          f"scrollWidth={sizes['scroll']} clientWidth={sizes['client']}\n"
          + "\n".join(sizes["wide"]))


def _seg_tools_clear_of_text(page, label: str) -> None:
    overlaps = page.evaluate("""() => {
        const hits = [];
        const segs = document.querySelectorAll('#segments .seg');
        segs.forEach((seg) => {
          const text = seg.querySelector('.seg-text').getBoundingClientRect();
          const boxes = [seg.querySelector('.seg-time'), ...seg.querySelectorAll('.seg-tools button')];
          boxes.forEach((el) => {
            const r = el.getBoundingClientRect();
            const overlap = r.left < text.right - 0.5 && r.right > text.left + 0.5
              && r.top < text.bottom - 0.5 && r.bottom > text.top + 0.5;
            if (overlap) hits.push(`seg ${seg.dataset.id}: ${el.className || el.textContent}`);
          });
          // Nothing in the time column may spill out of its segment either.
          const box = seg.getBoundingClientRect();
          seg.querySelectorAll('.seg-time *').forEach((el) => {
            const r = el.getBoundingClientRect();
            if (r.right > box.right + 0.5 || r.bottom > box.bottom + 0.5) {
              hits.push(`seg ${seg.dataset.id}: ${el.className || el.tagName} spills out`);
            }
          });
        });
        return {count: segs.length, hits: hits.slice(0, 10)};
    }""")
    check(f"segment tools do not overlap transcript text: {label}",
          overlaps["count"] > 0 and not overlaps["hits"],
          f"segments={overlaps['count']}\n" + "\n".join(overlaps["hits"]))


FOCUS_PROBE = """() => {
  const el = document.activeElement;
  if (!el || el === document.body) return null;
  const parse = (c) => {
    const m = c.match(/rgba?\\(([^)]+)\\)/);
    if (!m) return null;
    const p = m[1].split(',').map(s => parseFloat(s));
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1};
  };
  const lum = ({r, g, b}) => {
    const f = (v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };
  const ratio = (a, b) => {
    const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
    return (x + 0.05) / (y + 0.05);
  };
  const backdrop = (node) => {
    for (let n = node.parentElement; n; n = n.parentElement) {
      const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0.5) return c;
    }
    return {r: 255, g: 255, b: 255, a: 1};
  };
  const s = getComputedStyle(el);
  const name = `${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}`
    + `${el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).join('.') : ''}`
    + ` "${(el.getAttribute('aria-label') || el.textContent || '').trim().slice(0, 30)}"`;
  const width = parseFloat(s.outlineWidth) || 0;
  let indicator = null;
  if (s.outlineStyle !== 'none' && width >= 1) {
    const colour = parse(s.outlineColor);
    if (colour) indicator = {kind: 'outline', width, contrast: ratio(colour, backdrop(el))};
  } else if (s.boxShadow && s.boxShadow !== 'none') {
    const colour = parse(s.boxShadow);
    if (colour) indicator = {kind: 'shadow', width: 2, contrast: ratio(colour, backdrop(el))};
  }
  const r = el.getBoundingClientRect();
  return {name, indicator, visible: r.width > 0 && r.height > 0};
}"""


def _keyboard_walk(page, label: str, expected: list[str], limit: int = 250) -> None:
    """Tab through the page; every stop needs a visible >= 3:1 indicator."""
    page.evaluate("document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0)")
    page.mouse.click(1, 1)
    reached: set[str] = set()
    weak: list[str] = []
    seen = 0
    first = None
    for _ in range(limit):
        page.keyboard.press("Tab")
        probe = page.evaluate(FOCUS_PROBE)
        if probe is None:
            continue
        if probe["name"] == first:
            break  # wrapped around
        first = first or probe["name"]
        seen += 1
        for selector in expected:
            if selector not in reached and page.evaluate(
                    "(s) => document.activeElement.matches(s)", selector):
                reached.add(selector)
        indicator = probe["indicator"]
        if not probe["visible"]:
            continue
        if not indicator or indicator["contrast"] < 3:
            info = ("none" if not indicator else
                    f"{indicator['kind']} contrast {indicator['contrast']:.2f}:1")
            weak.append(f"{probe['name']}: {info}")
    missing = [selector for selector in expected if selector not in reached]
    check(f"keyboard reaches the main controls: {label}", not missing,
          f"tab stops={seen}; not reached: {missing}")
    check(f"focus indicator visible at >= 3:1 on every tab stop: {label}", not weak,
          "\n".join(sorted(set(weak))[:15]))


# ---------------------------------------------------------------------------
# Suites
# ---------------------------------------------------------------------------

def run(playwright, app: Instance) -> None:
    browser = playwright.chromium.launch()
    # No reduced_motion emulation here: in this Chromium build it also made
    # the forced-colors rules apply to computed styles, which skews the probes.
    context = browser.new_context(viewport={"width": 1280, "height": 900})
    page = context.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    base = app.base
    document_url = f"{base}/project/{SLUG}/document/{DOC_ID}"

    print("\naxe-core audit, default settings")
    _open_page(page, base + "/")
    _axe(page, "projects index (empty)")
    app.import_project(_archive())
    _open_page(page, base + "/")
    _axe(page, "projects index (with a project)")
    page.click("#new-project-btn")
    page.wait_for_timeout(150)
    _axe(page, "projects index (new project form open)")
    page.click("#console-toggle")
    page.wait_for_selector("#console:not([hidden])")
    page.wait_for_timeout(400)
    _axe(page, "projects index (console open)")
    page.click("#console-close")
    page.click("#engine-pill")
    page.wait_for_timeout(300)
    _axe(page, "projects index (engine popover open)")

    _open_page(page, f"{base}/project/{SLUG}")
    _open_all_details(page)
    _axe(page, "project page")
    _open_page(page, document_url)
    check("editor rendered segments with words and speakers",
          page.locator("#segments .seg").count() == len(SENTENCES)
          and page.locator("#segments .w").count() > 20
          and page.locator("#segments .turn.tagged").count() > 0)
    _seg_tools_clear_of_text(page, "1280px, default text size")
    _open_all_details(page)
    _axe(page, "document editor (all tool panels open)")
    # Functional regression: findings rendered by a scan must be actionable
    # without reloading (their buttons were once left disabled).
    page.fill("#deid-custom-patterns", r"Role word: \b(coordinate|programme)\b")
    page.click("#deid-scan")
    page.wait_for_selector("#deid-items button", timeout=10000)
    page.wait_for_timeout(300)
    check("de-identification findings can be replaced or skipped right after a scan",
          page.locator("#deid-items button").count() > 0
          and page.locator("#deid-items button:disabled").count() == 0)
    _axe(page, "document editor (de-identification findings listed)")
    page.keyboard.press("Control+f")
    page.wait_for_timeout(200)
    if page.locator("#findbar:not([hidden])").count():
        _axe(page, "document editor (find bar open)")
    for path, label in (("/settings", "settings"), ("/privacy", "activity & diagnostics"),
                        ("/about", "about")):
        _open_page(page, base + path)
        _open_all_details(page)
        _axe(page, label)

    print("\naxe-core audit, Lexend reading font")
    app.settings(readable_font=True)
    for url, label in ((document_url, "document editor"), (base + "/settings", "settings")):
        _open_page(page, url)
        check(f"Lexend is applied: {label}",
              page.evaluate("document.body.classList.contains('font-readable')"))
        _open_all_details(page)
        _axe(page, f"{label} (Lexend)")
    app.settings(editor_text_size=200)
    _open_page(page, document_url)
    _seg_tools_clear_of_text(page, "1280px, Lexend, text size 200%")
    app.settings(readable_font=False)

    print("\naxe-core audit, transcript text size 200%")
    for url, label in ((document_url, "document editor"), (base + "/settings", "settings")):
        _open_page(page, url)
        _open_all_details(page)
        _axe(page, f"{label} (text size 200%)")
    _open_page(page, document_url)
    _seg_tools_clear_of_text(page, "1280px, text size 200%")

    print("\nKeyboard access and focus visibility (2.1.1, 2.4.7)")
    app.settings(editor_text_size=100)
    walks = (
        ("/", "projects index", ["a.skip-link", ".nav a", "#new-project-btn",
                                 "#import-btn", "#engine-pill", "#console-toggle",
                                 "a.proj-card"]),
        (f"/project/{SLUG}", "project page", ["a.skip-link", ".nav a"]),
        (f"/project/{SLUG}/document/{DOC_ID}", "document editor",
         ["#text-smaller", "#text-larger", "canvas.ribbon", ".seg-stamp",
          ".seg-tools button", ".seg-text", "#tool-speakers > summary"]),
        ("/settings", "settings", [".nav a", "summary", "button[form='settings-form']"]),
        ("/privacy", "activity & diagnostics", [".nav a"]),
        ("/about", "about", [".nav a"]),
    )
    for path, label, expected in walks:
        _open_page(page, base + path)
        _keyboard_walk(page, label, expected)
    _open_page(page, base + "/")
    page.click("#console-toggle")
    page.wait_for_selector("#console:not([hidden])")
    page.wait_for_timeout(300)
    page.focus("#console-autoscroll")
    page.keyboard.press("Shift+Tab")
    _keyboard_walk_console(page)

    print("\nReflow and resize text (1.4.4, 1.4.10)")
    pages = [("/", "projects index"), (f"/project/{SLUG}", "project page"),
             (f"/project/{SLUG}/document/{DOC_ID}", "document editor"),
             ("/settings", "settings"), ("/privacy", "activity & diagnostics"),
             ("/about", "about")]
    variants = (
        ("320px wide, transcript text 200%", {"width": 320, "height": 640},
         {"editor_text_size": 200}, False),
        ("320px wide, Lexend, transcript text 200%", {"width": 320, "height": 640},
         {"editor_text_size": 200, "readable_font": True}, False),
        ("640px wide (200% zoom), Lexend, text 200%", {"width": 640, "height": 450},
         {"editor_text_size": 200, "readable_font": True}, False),
        ("1280px wide, browser text size 200%", {"width": 1280, "height": 900},
         {"editor_text_size": 100, "readable_font": False}, True),
    )
    for name, viewport, settings, root_text in variants:
        app.settings(**settings)
        page.set_viewport_size(viewport)
        print(f"  -- {name}")
        for path, label in pages:
            _open_page(page, base + path)
            if root_text:
                # Emulates the browser's text-only zoom (default font size 32px).
                page.add_style_tag(content="html { font-size: 200% !important; }")
                page.wait_for_timeout(150)
            if path.endswith(DOC_ID):
                _open_all_details(page)
                _seg_tools_clear_of_text(page, f"{name}")
            _no_horizontal_scroll(page, f"{label}, {name}")
    app.settings(editor_text_size=100, readable_font=False)

    check("no uncaught script errors on any page", not errors, "\n".join(errors[:5]))
    context.close()
    browser.close()


def _keyboard_walk_console(page) -> None:
    """The console is dark: focus rings there must contrast with #111820."""
    weak = []
    for selector in ("#console-autoscroll", "#console-debug", "#console-filter",
                     "#console-copy", "#console-clear", "#console-close", "#console-log"):
        page.focus(selector)
        page.keyboard.press("Shift+Tab")
        page.keyboard.press("Tab")  # keyboard modality, so :focus-visible applies
        probe = page.evaluate(FOCUS_PROBE)
        indicator = probe and probe["indicator"]
        if not indicator or indicator["contrast"] < 3:
            info = ("none" if not indicator else
                    f"{indicator['kind']} contrast {indicator['contrast']:.2f}:1")
            weak.append(f"{selector}: {info}")
    check("focus indicator visible at >= 3:1 in the dark console", not weak, "\n".join(weak))


def main() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        if os.environ.get("LS_REQUIRE_WCAG") == "1":
            print("FAIL Playwright is not installed and LS_REQUIRE_WCAG=1")
            return 1
        print("SKIP Playwright is not installed "
              "(pip install playwright && python -m playwright install chromium)")
        return 0
    if not AXE.is_file():
        print(f"FAIL vendored axe-core is missing: {AXE}")
        return 1

    with tempfile.TemporaryDirectory(prefix="ls-wcag-") as temporary:
        app = Instance(Path(temporary))
        try:
            with sync_playwright() as playwright:
                try:
                    run(playwright, app)
                except Exception as exc:  # a missing browser, typically
                    if "Executable doesn't exist" in str(exc) and \
                            os.environ.get("LS_REQUIRE_WCAG") != "1":
                        print("SKIP Chromium for Playwright is not installed "
                              "(python -m playwright install chromium)")
                        return 0
                    raise
        finally:
            app.stop()

    print()
    if FAILURES:
        print(f"{len(FAILURES)} check(s) failed: {FAILURES}")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
