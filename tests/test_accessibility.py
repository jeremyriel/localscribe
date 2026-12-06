"""Static accessibility baseline checks for the server-rendered interface.

Run with: python -m tests.test_accessibility
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

CSS = ROOT / "app" / "static" / "css" / "app.css"
BASE = ROOT / "app" / "templates" / "base.html"
DOCUMENT = ROOT / "app" / "templates" / "document.html"
SETTINGS = ROOT / "app" / "templates" / "settings.html"
EDITOR = ROOT / "app" / "static" / "js" / "editor.js"
SPEAKERS = ROOT / "app" / "static" / "js" / "speakers.js"

FAILURES: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    if condition:
        print(f"  ok   {label}")
    else:
        print(f"  FAIL {label} {detail}")
        FAILURES.append(label)


def _color(css: str, name: str) -> str | None:
    match = re.search(rf"--{re.escape(name)}:\s*(#[0-9a-fA-F]{{6}})", css)
    return match.group(1) if match else None


def _luminance(color: str) -> float:
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [
        value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
        for value in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast(first: str, second: str) -> float:
    a, b = sorted((_luminance(first), _luminance(second)), reverse=True)
    return (a + 0.05) / (b + 0.05)


def test_landmarks_and_keyboard_entry():
    base = BASE.read_text(encoding="utf-8")
    document = DOCUMENT.read_text(encoding="utf-8")
    settings = SETTINGS.read_text(encoding="utf-8")
    check("skip link targets the main landmark",
          'href="#main-content"' in base and 'id="main-content" tabindex="-1"' in base)
    check("primary navigation has a name and active page state",
          '<nav class="nav" aria-label="Primary navigation">' in base
          and 'aria-current="page"' in base)
    check("main transcript controls expose labels and the waveform slider",
          'aria-label="Number of speakers"' in document
          and 'role="slider"' in document
          and 'aria-valuemin="0"' in document
          and 'aria-valuenow="0"' in document)
    check("non-English proofreading limitations are visible",
          "Proofreading is currently supported for English transcripts only."
          in document
          and "not validated" in settings
          and "model marked multilingual" in settings)


def test_transcript_precedes_collapsed_tool_panels():
    document = DOCUMENT.read_text(encoding="utf-8")
    css = CSS.read_text(encoding="utf-8")
    editor = EDITOR.read_text(encoding="utf-8")
    tools = (ROOT / "app" / "static" / "js" / "tools.js").read_text(encoding="utf-8")
    panels = ("tool-review", "tool-speakers", "tool-deid", "tool-notes", "tool-help")

    check("the transcript comes before every secondary tools panel",
          all(document.index('id="segments"') < document.index(f'id="{panel}"')
              for panel in panels))
    check("secondary tools are collapsed details with a summary",
          all(re.search(rf'<details class="settings-group" id="{panel}">\s*<summary',
                        document) for panel in panels))
    moved = ("review-queue", "review-next", "speaker-rows", "spk-count", "spk-plus",
             "spk-minus", "spk-state", "deidentification-review", "deid-scan",
             "deid-items", "annotations-panel", "annotation-add", "annotations-list")
    check("moved controls keep the ids the scripts bind to, once each",
          all(document.count(f'id="{name}"') == 1 for name in moved))
    check("each tools panel has a header link that opens it",
          all(f'href="#{panel}" data-open-tool' in document for panel in panels)
          and "a[data-open-tool]" in tools and "panel.open = true" in tools)
    check("the de-identification warning stays inside its panel and summary",
          document.index("Assistive flags only: findings can be missed")
          > document.index('id="tool-deid"')
          and "(assistive flags only)</summary>" in document)
    check("global shortcuts ignore focused panel summaries",
          editor.count("button, summary, [contenteditable") == 2)
    check("the player is sticky only where the viewport has room",
          "@media (min-width: 761px) and (min-height: 600px)" in css
          and re.search(r"\.player-card \{ position: sticky; top: 3\.6rem; \}", css))
    check("print hides the skip link and the tools column",
          re.search(r"@media print \{\s*\.skip-link,[^}]*\.side-panel", css))


def test_settings_save_controls_stay_reachable():
    settings = SETTINGS.read_text(encoding="utf-8")
    script = (ROOT / "app" / "static" / "js" / "settings.js").read_text(encoding="utf-8")
    check("the Save button submits the settings form from the sticky bar",
          'type="submit" form="settings-form"' in settings
          and settings.index("</form>") < settings.index('id="settings-actions"'))
    check("the sticky bar is a named region with a polite status",
          'aria-label="Save or restore settings"' in settings
          and 'id="settings-state" role="status" aria-live="polite"' in settings)
    check("unsaved changes are shown with text and a visual state",
          "is-dirty" in script and "'dirty'" in script)


def test_keyboard_speaker_workflow_and_color_cues():
    editor = EDITOR.read_text(encoding="utf-8")
    speakers = SPEAKERS.read_text(encoding="utf-8")
    check("speaker assignment supports focused-turn number shortcuts",
          "focusedTurn()" in editor and "assignTurn(turnEl, speaker.id)" in editor)
    check("speaker rows include visible text labels independent of color",
          "speaker.short || speaker.name" in editor
          and "class=\"speaker-key\"" in speakers)


def test_focus_scaling_contrast_and_motion_preferences():
    css = CSS.read_text(encoding="utf-8")
    check("default type scales with the user's root font size",
          bool(re.search(r"body\s*\{[^}]*font:\s*1rem/", css, re.S)))
    check("keyboard focus is visible",
          ":focus-visible" in css and "outline-offset" in css)
    check("forced-colors mode preserves focus and control boundaries",
          "@media (forced-colors: active)" in css
          and "outline: 3px solid Highlight" in css)
    check("only a notice's leading <strong> becomes a block heading (bold words stay inline)",
          ".notice > strong:first-child" in css
          and not re.search(r"\.notice strong\s*\{[^}]*display:\s*block", css))
    check("reduced-motion preference is respected",
          "@media (prefers-reduced-motion: reduce)" in css)

    ink = _color(css, "ink-3")
    surfaces = [_color(css, token) for token in ("paper", "surface", "surface-2")]
    check("muted text reaches 4.5:1 on standard surfaces",
          bool(ink and all(surface and _contrast(ink, surface) >= 4.5
                           for surface in surfaces)),
          f"ink-3={ink}, surfaces={surfaces}")


def _rule(css: str, selector: str) -> str:
    """The declarations of the first rule whose selector list is exactly `selector`."""
    match = re.search(rf"(?:^|\}}|\n)\s*{re.escape(selector)}\s*\{{([^}}]*)\}}", css)
    return match.group(1) if match else ""


def _rule_color(css: str, selector: str, prop: str = "color") -> str | None:
    match = re.search(rf"(?<![-\w]){prop}:\s*(#[0-9a-fA-F]{{6}})", _rule(css, selector))
    return match.group(1) if match else None


TEXT_TOKENS = ("ink", "ink-2", "ink-3", "accent", "accent-dark", "warn", "error", "ok")
SURFACES = ("paper", "surface", "surface-2",
            "accent-soft", "warn-soft", "error-soft", "ok-soft")
CONSOLE_BG = ("#111820", "#0d131a")


def test_text_contrast_matrix():
    """WCAG 1.4.3: every text token on every surface it can appear on, at 4.5:1."""
    css = CSS.read_text(encoding="utf-8")
    failures = []
    for fg in TEXT_TOKENS:
        for bg in SURFACES:
            a, b = _color(css, fg), _color(css, bg)
            if not (a and b) or _contrast(a, b) < 4.5:
                failures.append(f"{fg} on {bg}: "
                                f"{_contrast(a, b):.2f}" if a and b else f"{fg}/{bg} missing")
    check(f"{len(TEXT_TOKENS)} text tokens x {len(SURFACES)} surfaces reach 4.5:1",
          not failures, "; ".join(failures))

    white = "#ffffff"
    filled = {name: _color(css, name) for name in ("accent", "accent-dark", "error")}
    check("white text on accent, accent-dark (btn-primary) and error fills reaches 4.5:1",
          all(colour and _contrast(white, colour) >= 4.5 for colour in filled.values()),
          str({k: round(_contrast(white, v), 2) for k, v in filled.items() if v}))
    check("btn-primary is white on the accent token",
          "var(--accent)" in _rule(css, ".btn-primary") and "#fff" in _rule(css, ".btn-primary"))

    from app.transcript import PALETTE
    paper, surface = _color(css, "paper"), _color(css, "surface")
    weak = [colour for colour in PALETTE
            if min(_contrast(colour, paper), _contrast(colour, surface),
                   _contrast(colour, white)) < 4.5]
    check("speaker palette colours work as text on light surfaces and behind white text",
          not weak, str(weak))


def test_dark_console_contrast():
    css = CSS.read_text(encoding="utf-8")
    selectors = (".console", ".console-head h2", ".console-tools .btn-quiet",
                 ".console-tools .chk", ".meter-label", ".meter-value",
                 ".console-log .ts", ".console-log .kv", ".lv-debug", ".lv-info",
                 ".lv-stat", ".lv-warn", ".lv-error", ".lv-success")
    failures = []
    for selector in selectors:
        colour = _rule_color(css, selector)
        if not colour:
            failures.append(f"{selector}: no colour found")
        elif min(_contrast(colour, bg) for bg in CONSOLE_BG) < 4.5:
            failures.append(f"{selector} {colour}: "
                            f"{min(_contrast(colour, bg) for bg in CONSOLE_BG):.2f}")
    status = re.search(r"\.console-status \{[^}]*background: (#[0-9a-f]{6}); color: (#[0-9a-f]{6})", css)
    if not status or _contrast(status.group(1), status.group(2)) < 4.5:
        failures.append("console-status pill")
    check("console text colours reach 4.5:1 on the dark console", not failures,
          "; ".join(failures))


def test_non_text_contrast():
    """WCAG 1.4.11: control boundaries and focus indicators at 3:1."""
    css = CSS.read_text(encoding="utf-8")
    field = _color(css, "field-line")
    light = [_color(css, name) for name in ("paper", "surface", "surface-2")]
    check("--field-line reaches 3:1 on paper, surface and surface-2",
          bool(field and all(bg and _contrast(field, bg) >= 3 for bg in light)),
          f"field-line={field}")
    fields = _rule(css, "input[type=text], input[type=number], input[type=search], select, textarea")
    check("inputs, selects and textareas draw their border with --field-line",
          "border: 1px solid var(--field-line)" in fields)
    check("the speaker-count stepper uses --field-line",
          "var(--field-line)" in _rule(css, ".speaker-card .stepper"))
    check("checkboxes and radios use the accent colour",
          "accent-color: var(--accent)" in _rule(css, "input[type=checkbox], input[type=radio]"))

    focus = re.search(r"button:focus-visible[^{]*\{\s*outline: (\d)px solid var\(--(\w[\w-]*)\)", css)
    ring = focus and _color(css, focus.group(2))
    surfaces = [_color(css, name) for name in ("paper", "surface", "surface-2", "accent-soft")]
    check("focus ring is at least 2px and reaches 3:1 on every light surface",
          bool(focus and int(focus.group(1)) >= 2 and ring
               and all(bg and _contrast(ring, bg) >= 3 for bg in surfaces)),
          f"ring={ring}")
    check("focus ring covers summaries, the audio player and tabindex widgets",
          "summary:focus-visible" in css and "audio:focus-within" in css
          and "[tabindex]:focus-visible" in css)
    mint = _color(css, "mint")
    check("console focus ring switches to mint, 3:1 on the dark console",
          ".console :focus-visible { outline-color: var(--mint); }" in css
          and bool(mint and all(_contrast(mint, bg) >= 3 for bg in CONSOLE_BG)))
    select_border = _rule_color(css, ".console-tools select", "border-color")
    check("console select boundary reaches 3:1",
          bool(select_border and all(_contrast(select_border, bg) >= 3 for bg in CONSOLE_BG)),
          f"border={select_border}")
    low = re.search(r"\.w\.low \{ background: (#[0-9a-f]{6}); box-shadow: inset 0 -2px 0 (#[0-9a-f]{6})", css)
    check("the low-confidence word underline reaches 3:1 against its tint",
          bool(low and _contrast(low.group(1), low.group(2)) >= 3))


def test_resize_and_reflow_rules():
    css = CSS.read_text(encoding="utf-8")
    check("segment time column is sized in em and its tools wrap (1.4.4)",
          "flex: 1 0 6.6em" in _rule(css, ".seg-time")
          and "flex-wrap: wrap" in _rule(css, ".seg-tools")
          and "font-size: .68em" in _rule(css, ".seg-tools button")
          and "grid-template-columns: 92px" not in css)
    check("auto-fit grids never demand more than the viewport (1.4.10)",
          not re.search(r"minmax\((?!min\()\d+px", css))
    check("in-text links are underlined, not distinguished by colour alone (1.4.1)",
          "a:not([class]) { text-decoration: underline" in css)


def test_bundled_fonts_and_text_size_controls():
    css = CSS.read_text(encoding="utf-8")
    document = DOCUMENT.read_text(encoding="utf-8")
    faces = dict(re.findall(
        r'@font-face\s*\{[^}]*font-family:\s*"([^"]+)"[^}]*src:\s*url\("([^"]+)"\)', css))
    for family, path in (("Space Grotesk", "/static/fonts/SpaceGrotesk-600.woff2"),
                         ("Lexend", "/static/fonts/Lexend-Variable.woff2")):
        check(f"{family} @font-face loads the bundled local file",
              faces.get(family) == path
              and (ROOT / "app" / path.lstrip("/")).is_file(), str(faces.get(family)))
    for button, visible in (("text-smaller", "A&minus;"), ("text-larger", "A+")):
        match = re.search(rf'id="{button}"\s+aria-label="([^"]+)"[^>]*>([^<]+)</button>', document)
        check(f"#{button} has an accessible name that starts with its visible text",
              bool(match and match.group(2).strip() == visible
                   and match.group(1).startswith(visible) and len(match.group(1)) > 10))
    check("the text-size readout is a live output inside a named group",
          'role="group" aria-label="Transcript text size"' in document
          and '<output id="text-size-value" aria-live="polite">' in document)


def main() -> int:
    for test in (
        test_landmarks_and_keyboard_entry,
        test_transcript_precedes_collapsed_tool_panels,
        test_settings_save_controls_stay_reachable,
        test_keyboard_speaker_workflow_and_color_cues,
        test_focus_scaling_contrast_and_motion_preferences,
        test_text_contrast_matrix,
        test_dark_console_contrast,
        test_non_text_contrast,
        test_resize_and_reflow_rules,
        test_bundled_fonts_and_text_size_controls,
    ):
        print(f"\n{test.__name__}")
        test()
    print()
    if FAILURES:
        print(f"{len(FAILURES)} check(s) failed: {FAILURES}")
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
