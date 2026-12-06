# Synthetic demo data

Everything in this folder is **synthetic**. The "Maple Street Community
Garden Study" and every person, school, organisation and place in it are
fictional. The voices are macOS text-to-speech. No real research data or
participant recordings are included, so these files are safe to share,
import, and use in training sessions, bug reports and screenshots.

| Path | What it is |
|---|---|
| `media/01-garden-focus-group.m4a` | About 2 min: an interviewer and two participants (en-US, en-GB and en-IE voices) |
| `media/02-garden-interview-video.mp4` | About 1 min: a one-to-one interview, as a video with a title card |
| `media/03-entrevista-es.m4a` | About 40 s: a Spanish interview for **Translate to English** |
| `scripts/*.txt` | The scripts the recordings are voiced from (`SPEAKER \| voice \| text`) |
| `make_demo_audio.py` | Regenerates `media/` from the scripts (needs macOS and ffmpeg) |
| `LocalScribe-Demo.lsproj` | The fully transcribed and reviewed demo project. Import it with **Projects > Import project** |
| `capture/` | Playwright scripts that produce the documentation's screenshots and GIFs |

## Use the demo

**Quickest:** in Local Scribe, click **Projects > Import project** and choose
`LocalScribe-Demo.lsproj`. Every feature then has data to explore, with no
transcription needed.

**Full walkthrough:** create a project, add the three files in `media/`, and
follow the [10-minute walkthrough](../docs/getting-started/quickstart.md).

## Regenerate the recordings

```bash
pip install imageio-ffmpeg pillow    # if ffmpeg isn't installed
python3 demo/make_demo_audio.py
```

Edit the scripts in `scripts/` to make your own training material. Pick voices
from `say -v '?'`.

## Regenerate the screenshots and GIFs

The capture scripts drive a **separate** Local Scribe instance that has its own
throwaway data folder, so your real projects can't appear in the images:

```bash
# 1. A clean instance on another port, with a temporary data folder
LOCALSCRIBE_DATA_DIR=/tmp/ls-demo ./run.sh --no-browser --port 43712

# 2. In that instance's Settings, download large-v3-turbo (or the -mlx-4bit
#    variant on a Mac) and small (for translation)

# 3. Capture tooling, in its own virtual environment
python3 -m venv /tmp/capvenv
/tmp/capvenv/bin/pip install playwright imageio-ffmpeg pillow
/tmp/capvenv/bin/python -m playwright install chromium

# 4. Run the stages in order
cd demo/capture
LS_URL=http://127.0.0.1:43712 /tmp/capvenv/bin/python stage_a_setup.py
LS_URL=http://127.0.0.1:43712 /tmp/capvenv/bin/python stage_b_review.py
LS_URL=http://127.0.0.1:43712 /tmp/capvenv/bin/python stage_b2_pages.py
LS_URL=http://127.0.0.1:43712 /tmp/capvenv/bin/python stage_c_gifs.py   # or name some: hero speakers
/tmp/capvenv/bin/python optimize_pngs.py
```

Notes:
- Stage B edits the demo project, so run stages A to C in order on a fresh
  instance; stage B is not meant to be run twice on the same data.
- The capture instance had **Settings > Quality gates > Condition on previous
  text** turned off. With it on, the 4-bit Apple GPU model fell into a
  repetition loop on these synthetic recordings, which is the problem the
  troubleshooting guide describes.
- Published images hide the console's grey technical details, because they
  include local folder paths.

Screenshots are written to `docs/assets/screenshots/` at 2× resolution
(2880×1800), and GIFs to `docs/assets/gifs/`.
