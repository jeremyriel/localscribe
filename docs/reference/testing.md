# Running the tests

The tests are plain Python modules (no test framework is needed) plus two
small Node scripts. Continuous integration runs them on every push and pull
request (`.github/workflows/regression.yml`).

## Set up

From a source checkout, after running Local Scribe once so `.venv` exists:

```bash
# macOS / Linux
.venv/bin/python -m pip install -r requirements-dev.txt
# Windows
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

## Run

Run each module from the repository root. On Windows use
`.venv\Scripts\python.exe` instead of `.venv/bin/python`.

```bash
.venv/bin/python -m tests.test_realign            # re-timestamping
.venv/bin/python -m tests.test_exporters          # captions and exports
.venv/bin/python -m tests.test_assets             # front-end asset guards (no external resources)
.venv/bin/python -m tests.test_accessibility      # static WCAG checks: contrast matrix, landmarks, focus
.venv/bin/python -m tests.test_wcag               # browser WCAG 2.1 AA audit (axe-core + reflow); needs Playwright
.venv/bin/python -m tests.test_sensitivity        # project declarations and backup policy
.venv/bin/python -m tests.test_project_archives   # archive integrity and legacy compatibility
.venv/bin/python -m tests.test_handoff            # offline review packages and conflicts
.venv/bin/python -m tests.test_recovery           # snapshots and recovery safeguards
.venv/bin/python -m tests.test_privacy_center     # sanitised diagnostics and activity history
.venv/bin/python -m tests.test_health             # local health and model disk estimates
.venv/bin/python -m tests.test_box_sync           # Box Sync copy safeguards
.venv/bin/python -m tests.test_speakers           # roster and speaking turns
.venv/bin/python -m tests.test_proofread          # spelling and artefacts
.venv/bin/python -m tests.test_deidentification   # de-identification assistance
.venv/bin/python -m tests.test_vocabulary         # reusable profiles and presets
.venv/bin/python -m tests.test_review             # Review Mode and validation model
.venv/bin/python -m tests.test_validation         # validation workflow
.venv/bin/python -m tests.test_project_operations # project create/edit/delete operations
.venv/bin/python -m tests.test_settings_navigation # Settings page structure
.venv/bin/python -m tests.test_range_media        # media seeking and container names
.venv/bin/python -m tests.test_update_check       # version comparison
.venv/bin/python -m tests.test_engine_mlx_normalization # Apple GPU engine output
.venv/bin/python -m tests.test_winlibs            # Windows DLL discovery
.venv/bin/python -m tests.test_engine_fallback    # GPU-to-CPU fallback
.venv/bin/python -m tests.test_workflow_e2e       # synthetic workflow + golden exports
.venv/bin/python -m tests.test_languages          # spoken-language selection
.venv/bin/python -m tests.test_operations         # Transcribe / Translate to English
node tests/test_history_filter.js
node tests/test_playback.js
```

## The WCAG audit

`tests.test_wcag` starts a private copy of the app with a temporary data
folder and a synthetic project. It then audits every page with axe-core (WCAG
2.0/2.1 A and AA rules) in headless Chromium, including variants with the
Lexend font and 200% transcript text, and checks reflow at 320 px. It needs:

```bash
.venv/bin/python -m pip install playwright
.venv/bin/python -m playwright install chromium
```

Without Playwright it prints `SKIP`. Set `LS_REQUIRE_WCAG=1` to make that a
failure instead, as CI does. See [Accessibility](../accessibility.md).

More detail on the regression approach is in the
[regression testing record](../design-records/regression-testing.md).
