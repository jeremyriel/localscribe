# Accessibility (WCAG 2.1 AA)

Local Scribe's target is **WCAG 2.1 Level AA** for its whole browser
interface: projects, project, transcript editor, Settings, Activity &
Diagnostics, and About pages.

Two automated suites run on every change and must pass. They catch a large and
useful set of failures, but **automated testing cannot prove conformance**.
Many success criteria need human judgement (whether a label is meaningful,
whether focus order makes sense, how a screen reader announces a live update).
Local Scribe has not been independently audited or certified, and it should not
be described as "certified" or "fully conformant". The manual checks below
still apply before each release.

## What is tested automatically

### 1. Static checks: `tests/test_accessibility.py`

No browser needed. Run:

```bash
python -m tests.test_accessibility
```

It reads the templates, scripts and `app/static/css/app.css` and checks:

- **Structure and keyboard entry.** Skip link to the `main` landmark, named
  primary navigation with `aria-current`, labelled transcript controls, the
  waveform exposed as a slider with name and value, tool panels as
  `<details>`/`<summary>` placed after the transcript, a named sticky Save bar
  with a polite status region.
- **Text contrast matrix (1.4.3).** Every text token (`--ink`, `--ink-2`,
  `--ink-3`, `--accent`, `--accent-dark`, `--warn`, `--error`, `--ok`) on every
  surface (`--paper`, `--surface`, `--surface-2`, and the `--accent-soft`,
  `--warn-soft`, `--error-soft`, `--ok-soft` backgrounds) at 4.5:1 or more;
  white text on the accent (`.btn-primary`), accent-dark and error fills; every
  speaker palette colour, as text on light surfaces and behind white chip text.
- **Dark console contrast.** Every text colour in the activity console
  (timestamps, levels, meters, controls, status pill) at 4.5:1 or more on its
  dark background.
- **Non-text contrast (1.4.11).** Inputs, selects, textareas and the speaker
  stepper draw their border with `--field-line`, which reaches 3:1 on every
  light surface (the decorative `--line` divider does not). The focus ring is at
  least 2px and reaches 3:1 on every light surface; in the dark console it
  switches to mint. The console select border and the low-confidence word
  underline reach 3:1.
- **Resize and reflow rules (1.4.4, 1.4.10).** The segment time column is sized
  in `em` and its tool buttons wrap; no grid demands a fixed minimum wider than
  the viewport. In-text links are underlined, so they are not told apart by
  colour alone (1.4.1).
- **Preferences.** Base type in `rem`, visible `:focus-visible` styles,
  `forced-colors` and `prefers-reduced-motion` rules.
- **Fonts and text size.** Space Grotesk and Lexend `@font-face` rules point at
  the bundled files in `app/static/fonts/` (the UI never loads anything from
  the internet). The A− and A+ buttons have accessible names that start with
  their visible text.

### 2. Dynamic audit: `tests/test_wcag.py`

This suite runs the real app in headless Chromium through Playwright:

```bash
pip install playwright
python -m playwright install chromium
python -m tests.test_wcag
```

It starts a private copy of the app on a free port with a temporary data
folder, so it never touches your projects, your settings, or an instance that
is already running. It imports a synthetic project with one transcribed
interview (words, low-confidence words, a flagged segment, a pause, and a
two-person speaker roster) and a short silent recording. No Whisper model is
needed. Then it runs:

- **axe-core** (version 4.14.1, vendored in `tests/vendor/axe-core/` so the
  audit runs offline) with the rule tags `wcag2a`, `wcag2aa`, `wcag21a` and
  `wcag21aa`, on:
  - the Projects page while empty, with a project, with the New project form
    open, with the console open, and with the engine popover open;
  - the Project page;
  - the transcript editor with every `<details>` tool panel open, and with the
    find bar open;
  - Settings, Activity & Diagnostics, and About.

  The editor and Settings audits run again with the Lexend font on, and again
  with the transcript text size at 200%.
- **Reflow and resize text (1.4.4, 1.4.10).** No horizontal page scrolling on
  any main page at 320 CSS px wide (with the transcript text at 200%, with and
  without Lexend), at 640 px (200% browser zoom) with Lexend and 200% text, and
  at 1280 px with the browser's text size doubled. Data tables inside a
  scrollable `.table-wrap` are allowed to scroll.
- **Segment tools stay clear of the text.** In every one of those layouts, and
  at the default size, the bounding boxes of each segment's time column and its
  loop/replay/merge/flag buttons must not overlap the transcript text or spill
  out of the segment.
- **Keyboard and focus (2.1.1, 2.4.7).** Tab is pressed through each page and
  must reach the main controls: skip link, navigation, New project and Import,
  the engine pill and console button, project cards, the A−/A+ buttons, the
  waveform slider, segment timestamps, tools and text, tool-panel summaries, and
  Save settings. Every tab stop must show a focus indicator (outline or ring)
  of at least 3:1 against its background, including the controls in the dark
  console.
- No uncaught script errors on any page.

Results print as `ok`/`FAIL` lines, with the failing rule, the elements it
found, and axe's summary. The suite exits non-zero on any failure. Without
Playwright or Chromium it prints `SKIP` and exits 0. With `LS_REQUIRE_WCAG=1`
set, as in CI, a missing browser is a failure.

### Continuous integration

`.github/workflows/regression.yml` runs `test_accessibility` with the other
Python suites. A separate `wcag` job installs Playwright and Chromium and runs
`LS_REQUIRE_WCAG=1 python3 -m tests.test_wcag`.

## Manual checks before each release

Automated checks do not replace these:

- **Keyboard only.** Do the main workflows without a mouse: create or import a
  project, add and transcribe a recording, edit and review segments, assign
  speakers, validate, export, restore a snapshot, and answer the confirmation
  prompts. Check that focus order is logical, focus never gets trapped or lost,
  and after an action focus lands on a useful control.
- **Screen readers.** At least one per release platform: VoiceOver on macOS,
  NVDA or Narrator on Windows, Orca on Linux where available. Check the
  waveform slider's name and value, live status messages (save state, engine
  pill, toasts, text size), labels on generated controls (speaker rows, segment
  tools), and the confirmation dialogs.
- **Zoom and text size.** Browser zoom at 200% and 400%, and the operating
  system's text-size setting, on the project and transcript pages. Nothing
  should be cut off, overlap, or need two-dimensional scrolling for ordinary
  tasks.
- **Forced colours / high contrast.** Windows High Contrast (or a forced-colors
  emulation) on every page. Focus rings, control borders, speaker chips and the
  current navigation item must stay visible. (Not covered by the automated
  suites.)
- **Reduced motion.** With the system's reduce-motion setting on, the engine
  and heartbeat animations should effectively stop.
- **Content.** Headings and labels describe their purpose, and error messages
  say how to fix the problem. Record findings and any unresolved limitations in
  the PR or release notes.

## Accessibility features

- **Keyboard.** A skip link goes to the main content, and every control is a
  native button, link, input or `<details>` summary. In the transcript editor
  (outside text fields): <kbd>Space</kbd> play/pause, <kbd>←</kbd>/<kbd>→</kbd>
  seek 2 s (<kbd>Shift</kbd> for 5 s), <kbd>R</kbd> replay segment,
  <kbd>L</kbd> loop segment, <kbd>+</kbd>/<kbd>−</kbd> waveform zoom,
  <kbd>Home</kbd>/<kbd>End</kbd> start/end, <kbd>1</kbd>–<kbd>9</kbd> assign
  the focused turn to a speaker, <kbd>Ctrl</kbd>+<kbd>F</kbd> find and
  replace, and <kbd>Esc</kbd> to leave a text field. The waveform is a
  focusable slider operated with the arrow keys. The full list is in the
  editor's **Help: shortcuts and highlight legend** panel.
- **Lexend reading font.** Settings > Accessibility and display > *Use the
  Lexend reading font* switches the whole interface, including transcript
  text, to Lexend. It is bundled and works offline.
- **Transcript text size.** The A− and A+ buttons above the transcript, or the
  *Transcript text size* setting, scale the transcript from 80% to 200%. Segment
  timestamps and tool buttons scale with it and wrap instead of overlapping the
  text. Browser zoom and the browser's own text size also work.
- **Colour is never the only cue.** Speaker chips always show the speaker's
  short tag as text, links in running text are underlined, and review states
  have text labels.
- **Forced colours.** In Windows High Contrast and other forced-colors modes,
  buttons, cards, badges, notices, speaker keys and the current navigation
  item keep visible borders, and focus uses the system Highlight colour.
- **Reduced motion.** `prefers-reduced-motion: reduce` turns off animations
  and smooth scrolling.

## Known limits

- The waveform is a keyboard-operated slider, but its visual detail (where
  speech and silence fall) is not presented as text.
- Some destructive actions use the browser's native confirmation prompts. How
  these are announced depends on the browser and screen reader.
- Segment tool buttons ("loop", "replay", "merge", "flag") are short and repeat
  on every segment. They sit inside each segment, after its timestamp, but their
  names do not say which segment they belong to.
- The automated suites run in Chromium only. Firefox and Safari are checked
  manually.
