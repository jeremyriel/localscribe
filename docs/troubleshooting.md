# Troubleshooting

Start with **Settings > Application > Local health checks** and **Activity &
Diagnostics**. Most problems show up there. The console (**Console** in the
top bar) shows detailed messages; set its filter to **Warnings and errors**.

## Installing and starting

??? question "macOS says the app is from an unidentified developer, or is damaged"
    Right-click **Local Scribe** in Applications, choose **Open**, then
    **Open** again. On macOS 15+, use **System Settings > Privacy & Security >
    Open Anyway**. If it opened once and now won't open, see
    [Install on macOS](getting-started/install-macos.md#if-the-app-opened-once-but-now-wont-open).

??? question "Windows says "Windows protected your PC""
    Click **More info**, then **Run anyway**. The installer isn't code-signed
    yet.

??? question ""Port 43707 is in use by … which is not Local Scribe""
    Another program is using the port. Local Scribe deliberately won't move to
    a different port. Stop the other program, or start with `--port 43711`
    (or set `LOCALSCRIBE_PORT`).

??? question "The first launch is taking a long time"
    The first run installs Local Scribe's private Python environment, which
    takes a few minutes. If it fails, run the launcher with `--reinstall`.
    Startup problems are logged to `logs/bootstrap.log` and
    `logs/localscribe.log` in the [data folder](reference/file-locations.md).

??? question "Python 3.14 isn't supported"
    CTranslate2 has no 3.14 build yet. Install Python 3.12 or 3.13 alongside
    it, and the launcher finds it automatically. The installers bundle their
    own Python, so this only affects running from source.

## Models and transcription

??? question "The Transcribe button is disabled"
    Read the note under the button:

    - **No model downloaded:** go to Settings and download one.
    - **The model can't do this operation:** for example, Large v3 Turbo and
      English-only models can't translate. Click **Use {model}** or download
      Small, Medium or Large v3.
    - **Source media missing:** the project was imported without media. Add
      the recording again.

??? question "A model download fails or won't start"
    Turn **off** the offline lock (Settings > Privacy & Network), check your
    internet connection and free disk space (the Models table shows the
    reserve needed), then try again.

??? question "Transcription is slower than expected"
    Check the status pill. If it says CPU on a PC with an NVIDIA GPU, open
    Settings: the hardware card explains why. The usual causes are missing
    CUDA libraries (use **Install GPU support**) or an NVIDIA driver older
    than 527. On a Mac, choose an **(Apple GPU)** model. See
    [Hardware acceleration](guides/hardware-acceleration.md).

??? question "Windows: a .dll is missing (cublas64_12.dll, cudnn_ops64_9.dll, msvcp140.dll)"
    For cuBLAS or cuDNN, click **Install GPU support** in Settings and
    restart. Local Scribe uses the CPU in the meantime. For `msvcp140.dll` or
    other `vcruntime`/`msvcp` files, install the
    [Microsoft Visual C++ Redistributable (x64)](https://aka.ms/vs/17/release/vc_redist.x64.exe)
    and restart.

??? question "The transcript repeats a phrase over and over"
    In **Settings > Quality gates**, turn off **Condition on previous text**,
    or raise **Repetition penalty** slightly (1.05 to 1.2). Then **Redo** the
    recording.

??? question "Names and jargon are misspelled"
    Add them to the **Project glossary** (Edit details) or a
    [vocabulary profile](guides/vocabulary-profiles.md), then **Redo**. For
    an existing transcript, use [Find & Replace](guides/find-replace-and-proofreading.md).

??? question "The wrong language was detected"
    Choose the **Spoken language** on the project page instead of **Detect
    automatically**, then **Redo**.

??? question "Translate to English returned the original language"
    The model may not support translation (Turbo doesn't), or the audio was
    too short or mixed for the check to be sure. The editor explains which.
    Use Small, Medium or Large v3. See
    [Languages and translation](guides/languages-and-translation.md).

## The editor

??? question "The audio won't play"
    Browsers can't play `.mkv`, `.avi` or `.wmv`, so a small `.m4a` preview is
    made during transcription. Check that **Settings > Application > Keep
    browser preview audio** is on, then **Redo** the recording.

??? question "I can't edit: the transcript is locked"
    It has been **validated**. Reopen validation with a reviewer name and
    reason. See [Validation sign-off](guides/validation.md).

??? question "No red or blue underlines appear"
    Proofreading only works for English transcripts. Check **Settings >
    Proofreading** too.

??? question "Captions are out of sync after my edits"
    Click **Re-timestamp and rewrite captions**. See
    [Re-timestamp and export](guides/retimestamp-and-exports.md).

??? question "I made a mistake and want an earlier version"
    Open **Edit history** in the editor and click **Restore** on a revision.

## Still stuck?

1. Open **Activity & Diagnostics > Troubleshooting**, click **Generate
   preview**, inspect it, and save the diagnostics JSON. It contains no
   transcript content or paths.
2. Open an issue at
   [github.com/TRAILblazer-Lab-UIC/localscribe/issues](https://github.com/TRAILblazer-Lab-UIC/localscribe/issues).
   Describe what happened, and attach the diagnostics file if you choose.
   **Never attach recordings or transcripts.**
