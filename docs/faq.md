# Frequently asked questions

## General

**What is Local Scribe?**
Free, open-source software that transcribes audio and video on your own
computer using OpenAI's Whisper models, and gives you a workbench to review,
correct, speaker-tag, de-identify and export transcripts. It was built for
researchers working with human-subjects data.

**Is it really free?**
Yes. It's MIT-licensed: free to use, modify and redistribute, including
commercially. There are no subscriptions, accounts or usage limits.

**Who makes it?**
Jeremy Riel at the UIC TRAILblazer Lab, University of Illinois Chicago. See
[About](about.md).

**Which systems does it run on?**
Windows 10/11, macOS 12+ (Apple Silicon recommended) and 64-bit Linux.

## Privacy and security

**Does my audio get uploaded anywhere?**
No. Transcription runs on your computer. The only network activity is
downloading models, optional update checks, optional GPU-library installation,
and backups you start yourself. The **offline lock** blocks even those.

**Can I use it with IRB-protected or HIPAA-covered data?**
Local Scribe removes the third-party transcription transfer, which is often
the main obstacle. Whether it is acceptable for your study is decided by your
IRB and institution, together with your device's encryption and access
controls. See [Research data and IRB](research/data-security-and-irb.md).

**Does it collect analytics or telemetry?**
No. Nothing measures or reports your usage.

**Is my data encrypted?**
Local Scribe doesn't encrypt files itself. Use full-disk encryption
(BitLocker, FileVault, LUKS) or an approved encrypted volume.

**Does it automatically anonymise transcripts?**
No. The [de-identification assistant](guides/de-identification.md) flags
possible identifiers for you to review and replace. It can miss things, and it
doesn't detect names unless you add a pattern for them.

## Accuracy and languages

**How accurate is it?**
With the Large v3 Turbo or Large v3 models, clear English recordings usually
need only light correction. Accuracy drops with background noise, overlapping
speech, strong accents, poor microphones and specialised vocabulary. Always
review against the audio. Review Mode and the uncertain-word highlighting
show you where to look.

**Which languages are supported?**
Whisper recognises about 100 languages. English is the only language with an
end-to-end validated workflow in Local Scribe, and proofreading is
English-only. See the [language support boundary](reference/language-support.md).

**Can it translate?**
It can translate speech in any supported language **into English** (with
Small, Medium or Large v3, but not Turbo). It can't translate between other
languages. Translations are machine output and should be checked.

**Does it identify speakers automatically?**
No. You name speakers and assign turns yourself, quickly, with the number
keys. That keeps the identification decision with a human. See
[Speakers](guides/speakers.md).

## Practical

**How long does transcription take?**
On an Apple Silicon or NVIDIA GPU, a one-hour recording typically takes a few
minutes with Large v3 Turbo. On a CPU alone, expect around real time or
slower. Smaller models are faster but less accurate.

**How much disk space do I need?**
About 2 GB for the app and a model, plus the size of your recordings. Larger
models are up to 3 GB each.

**Can I use it without internet?**
Yes, after downloading a model once.

**Can two people work on the same transcript?**
Not simultaneously. Use the [offline review handoff](guides/comments-and-offline-handoff.md)
to exchange a transcript as a file, with conflicts detected on import.

**Which formats can I export?**
Plain text, Markdown, Word (.docx), WebVTT and SubRip captions, and JSON. See
[Output files](reference/output-formats.md).

**Will it work with NVivo, ATLAS.ti, MAXQDA or Dedoose?**
Yes. Import the `.txt` or `.docx` export. Speaker labels start each turn,
which those tools can use for auto-coding by speaker.

**How do I move my projects to a new computer?**
Export each project as a `.lsproj` archive and import it on the new computer.
Or quit Local Scribe and copy the whole [data folder](reference/file-locations.md).

**Is there a font for readers with dyslexia?**
Yes. Turn on the **Lexend** reading font in **Settings > Accessibility and
display**, and use **A−/A+** in the editor to resize the transcript. See
[Accessibility and display](guides/accessibility-and-display.md).

**How do I cite Local Scribe?**
Use GitHub's **Cite this repository** button (from `CITATION.cff`), or see
[About](about.md#citing-local-scribe).

**How do I report a bug or request a feature?**
Open an issue on [GitHub](https://github.com/TRAILblazer-Lab-UIC/localscribe/issues).
Never attach real recordings or transcripts.
