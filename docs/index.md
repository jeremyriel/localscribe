# Local Scribe documentation

<p align="center">
  <img src="assets/brand/logo-horizontal.svg" alt="Local Scribe" width="460">
</p>

**Local Scribe** is free, open-source software that turns interview, focus-group
and field recordings into research-ready transcripts **entirely on your own
computer**. Whisper speech-recognition models run locally, and a review
workbench helps people check, correct, speaker-tag, de-identify and export
every word. Recordings are never uploaded to a transcription service.

![From upload to transcript to review](assets/gifs/hero.gif)

![The Local Scribe transcript editor with a synthetic focus-group recording](assets/screenshots/editor/01-editor-overview.png){ .shot }

## Where to start

| I want to… | Go to |
|---|---|
| Install Local Scribe | [Install on Windows](getting-started/install-windows.md) · [macOS](getting-started/install-macos.md) · [Linux](getting-started/install-linux.md) |
| Get a first transcript as quickly as possible | [10-minute walkthrough](getting-started/quickstart.md) |
| Learn one feature step by step | [Guides](guides/index.md) |
| Look up a setting, file or format | [Reference](reference/index.md) |
| Explain the data-security model to my IRB or IT office | [Research data and IRB](research/data-security-and-irb.md) |
| Fix a problem | [Troubleshooting](troubleshooting.md) · [FAQ](faq.md) |

## What Local Scribe does

1. **Transcribe** audio and video in about 100 languages, or **translate**
   speech to English, using OpenAI's Whisper models on your CPU, NVIDIA GPU or
   Apple Silicon GPU.
2. **Review** each transcript against the audio. Click any word to hear it,
   see the words the AI was unsure about, tag speakers with number keys, find
   and replace across the transcript, and work through a Review Mode queue.
3. **Protect participants.** The offline lock blocks all network access, an
   optional assistant flags possible identifiers, and every edit is kept in a
   local history.
4. **Export** to plain text, Markdown, Word, WebVTT and SubRip captions, and
   word-level JSON, plus checksummed project archives for backup and handoff.

!!! note "About the screenshots"
    Every screenshot and animation in this documentation was made with a
    **synthetic demo project**: a fictional community-garden study voiced by
    computer text-to-speech. No real participant data appears anywhere. You
    can make the same recordings with
    [`demo/make_demo_audio.py`](https://github.com/TRAILblazer-Lab-UIC/localscribe/tree/main/demo).

---

Local Scribe is created by **Jeremy Riel** at the
**[UIC TRAILblazer Lab](https://www.trailblazerlab.org)**, University of
Illinois Chicago. See [About](about.md).
