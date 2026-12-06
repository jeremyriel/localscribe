<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="branding/logo/local-scribe-banner-dark.svg">
    <img src="branding/logo/local-scribe-banner.svg" alt="Local Scribe: private, offline transcription for research" width="860">
  </picture>
</p>

<p align="center">
  <strong>Free, open-source AI transcription, translation and transcript review for researchers.</strong><br>
  Runs entirely on your own computer: full data custody, zero uploads.
</p>

<p align="center">
  <a href="https://github.com/jeremyriel/localscribe/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/jeremyriel/localscribe?color=1b3a6b&label=release"></a>
  <a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-1b3a6b"></a>
  <img alt="Windows, macOS, Linux" src="https://img.shields.io/badge/platforms-Windows%20%7C%20macOS%20%7C%20Linux-0d1b2a">
  <a href="docs/accessibility.md"><img alt="WCAG 2.1 AA tested" src="https://img.shields.io/badge/WCAG%202.1-AA%20tested-2ec4a6"></a>
  <a href="https://github.com/jeremyriel/localscribe/actions/workflows/regression.yml"><img alt="Regression tests" src="https://github.com/jeremyriel/localscribe/actions/workflows/regression.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="https://github.com/jeremyriel/localscribe/releases/latest/download/LocalScribe-1.02-Windows-x86_64.exe"><strong>⬇ Windows</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/jeremyriel/localscribe/releases/latest/download/LocalScribe-1.02-macOS-arm64.dmg"><strong>⬇ macOS (Apple Silicon)</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/jeremyriel/localscribe/releases/latest/download/LocalScribe-1.02-Linux-x86_64.AppImage"><strong>⬇ Linux</strong></a>
  <br>
  <sub><a href="docs/getting-started/index.md">Installation guide</a> · <a href="https://github.com/jeremyriel/localscribe/releases/latest">All releases</a> · <a href="docs/index.md">Documentation</a></sub>
</p>

<p align="center">
  <img src="docs/assets/gifs/hero.gif" alt="Adding recordings, transcribing them locally, and reviewing the transcript with click-to-play words and speaker tags" width="900">
</p>

## Why Local Scribe?

Commercial transcription services need you to upload interviews and focus
groups to someone else's servers. For human-subjects research, that is often
the hardest part to get approved. **Local Scribe runs OpenAI's Whisper models
on your own computer**, so recordings never leave it.

- 🔒 **Full data custody.** No cloud, accounts or telemetry. An **offline
  lock** blocks all network access once your model is downloaded.
- ⚡ **Fast first drafts.** GPU-accelerated on NVIDIA and Apple Silicon. An
  hour of audio typically takes minutes, in about 100 languages, with optional
  translation to English.
- 🧑‍🔬 **Humans validate.** Click any word to hear it, see what the AI was
  unsure of, tag speakers with number keys, and work through a Review Mode
  queue, then sign off.
- 📄 **Research-ready outputs.** Text, Word, Markdown, captions (VTT/SRT) and
  word-level JSON, with provenance. Checksummed project archives for backup
  and handoff.

## A quick tour

<table>
  <tr>
    <td width="50%"><img src="docs/assets/screenshots/editor/01-editor-overview.png" alt="Transcript editor"><br><b>Review against the audio.</b> The waveform ribbon, click-a-word playback and uncertain-word highlighting.</td>
    <td width="50%"><img src="docs/assets/screenshots/speakers/02-tagged-turns.png" alt="Speaker tagging"><br><b>Tag speakers in seconds.</b> Name your roster, then press 1 to 9 on each turn. Colour-blind-safe colours.</td>
  </tr>
  <tr>
    <td><img src="docs/assets/screenshots/review/01-review-panel.png" alt="Review Mode"><br><b>Review Mode.</b> Low-confidence words, likely slips, unassigned turns and flags in one queue.</td>
    <td><img src="docs/assets/screenshots/find-replace/02-proofread-menu.png" alt="Proofreading"><br><b>Find, replace and proofread.</b> Fix a recurring error everywhere; spelling and slip checks for English.</td>
  </tr>
  <tr>
    <td><img src="docs/assets/screenshots/deid/01-deid-results.png" alt="De-identification"><br><b>De-identification assistance.</b> Flag possible identifiers and replace them with tokens, one decision at a time.</td>
    <td><img src="docs/assets/screenshots/settings/02-models-table.png" alt="Models"><br><b>Pick the right model.</b> Hardware-aware recommendations, and one-click downloads.</td>
  </tr>
  <tr>
    <td><img src="docs/assets/screenshots/languages/02-translated-document.png" alt="Translation"><br><b>Many languages, plus English translation.</b> Each translation is checked before it's labelled as one.</td>
    <td><img src="docs/assets/screenshots/exports/02-downloads.png" alt="Exports"><br><b>Export anywhere.</b> .txt, .docx, .md, .vtt, .srt and .json, ready for NVivo, ATLAS.ti or MAXQDA.</td>
  </tr>
</table>

<p align="center">
  <img src="docs/assets/gifs/speakers.gif" alt="Assigning speakers to turns with the number keys" width="440">
  <img src="docs/assets/gifs/find-replace.gif" alt="Find and replace across the transcript" width="440">
</p>

## Quick start

1. **Install** from the links above (or [run from source](docs/getting-started/install-from-source.md)).
   The installers aren't code-signed yet; see the first-launch steps for
   [Windows](docs/getting-started/install-windows.md) and
   [macOS](docs/getting-started/install-macos.md).
2. **Download a model** in **Settings**. The recommended one suits your
   hardware. Then turn on the **Offline lock**.
3. **Create a project**, then drag in audio or video files.
4. Press **Transcribe**. Leave **Spoken language** on *Detect automatically*,
   or choose **Translate to English**.
5. Click **Review**: listen, correct, tag speakers, **Re-timestamp**, then
   download your transcripts.

Try it risk-free with the **[synthetic demo project](demo/)**: fictional
interviews voiced by text-to-speech, with no real data.
The **[10-minute walkthrough](docs/getting-started/quickstart.md)** uses it
step by step.

## Documentation

| | |
|---|---|
| 🚀 [Getting started](docs/getting-started/index.md) | Install on Windows, macOS or Linux, and choose your first model |
| 🧭 [Guides](docs/guides/index.md) | Step-by-step instructions for every feature, with screenshots |
| 📚 [Reference](docs/reference/index.md) | Settings, output files, formats, file locations, command-line options |
| 🏛️ [Research data and IRB](docs/research/data-security-and-irb.md) | What stays local, what doesn't, and sample text for protocols |
| ♿ [Accessibility](docs/accessibility.md) | WCAG 2.1 AA testing, the Lexend font, text size, keyboard use |
| 🛠️ [Troubleshooting](docs/troubleshooting.md) · ❓ [FAQ](docs/faq.md) | Fixes for common problems, and answers to common questions |

## FAQ highlights

**Does my audio get uploaded anywhere?** No. Transcription runs on your
computer. The only network actions are ones you start (model downloads,
update checks, backups), and the offline lock blocks even those.

**Is it accurate?** With the recommended models, clear English recordings
usually need only light correction. Always review against the audio; the
editor shows you where to look.

**Which languages?** Whisper handles about 100 languages and can translate to
English. English is the only language with a fully validated review workflow,
including proofreading. See [language support](docs/reference/language-support.md).

**Does it identify speakers automatically?** No, on purpose. You name
speakers and tag turns, quickly, with the keyboard.

[More questions →](docs/faq.md)

## Data security and disclaimer

Transcription and editing run locally, and nothing is sent to an external
service automatically. You can deliberately export an archive, review package
or backup, and you're responsible for choosing an approved destination. Local
Scribe doesn't encrypt your disk or guarantee de-identification. See
[Research data and IRB](docs/research/data-security-and-irb.md).

> **Disclaimer.** Local Scribe is provided **"AS IS", without warranty of any
> kind**, express or implied. The authors and the UIC TRAILblazer Lab are
> **not responsible or liable** for any data loss, data breach, or other harm
> arising from installing, configuring, or using this software. **You are
> solely responsible for how you use this application**, including compliance
> with your IRB protocol, institutional data-security policy and applicable
> law, and for securing the computer it runs on. See [LICENSE](LICENSE).

## About

<img src="docs/assets/brand/mark.svg" alt="" width="56" align="left" style="margin-right:12px">

**Local Scribe** is created by **Jeremy Riel** at the
**[UIC TRAILblazer Lab](https://www.trailblazerlab.org)**, University of
Illinois Chicago. It is designed for researchers, by researchers, to speed up
transcription while keeping data in the researcher's custody and humans as
the validators of the data.

<br clear="left">

- **Cite:** use GitHub's *Cite this repository* button ([CITATION.cff](CITATION.cff)). A citation is appreciated but not required.
- **Licence:** [MIT](LICENSE), © 2026 Jeremy Riel, UIC TRAILblazer Lab. Third-party components are in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
- **Contribute:** issues and pull requests are welcome. Please never include real recordings or transcripts; use [`demo/`](demo/).
- **Version:** 1.02 ([versioning and release history](docs/reference/versioning.md)).
- **Brand:** [brand guide](branding/BRAND.md) and [all 20 concepts](branding/concepts.html).
