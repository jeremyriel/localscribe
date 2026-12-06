# 10-minute walkthrough

This walkthrough takes you from an empty install to an exported, reviewed
transcript. It uses the **synthetic demo recordings** that ship with the
source code, so you can learn the whole workflow without real participant
data.

**Before you start:** install Local Scribe and download a model
([First run](first-run.md)).

## Get the demo recordings

The recordings are in the repository's
[`demo/media/`](https://github.com/TRAILblazer-Lab-UIC/localscribe/tree/main/demo/media)
folder. Download them from GitHub, or regenerate them on a Mac with
`python3 demo/make_demo_audio.py`.

| File | What it is |
|---|---|
| `01-garden-focus-group.m4a` | A 2-minute fictional focus group: an interviewer and two participants |
| `02-garden-interview-video.mp4` | A fictional one-to-one interview, as a video file |
| `03-entrevista-es.m4a` | A short Spanish interview, for trying **Translate to English** |

All the voices are computer text-to-speech, and every person, place and
organisation is invented.

Or skip transcription and import the ready-made demo project:
`demo/LocalScribe-Demo.lsproj` (see
[Project archives and import](../guides/archives-and-import.md)).

---

## Step 1: Create a project

1. Click **Projects** in the top bar, then **New project**.
2. Choose **Source media data sensitivity**. For this synthetic demo, pick
   **No PHI in source media**. For real studies, choose honestly, and if you
   are unsure, use **Unknown — treat as PHI**.
3. Type a **Project title**, for example *Maple Street Community Garden Study*.
4. Optionally fill in the principal investigator, IRB protocol number and a
   description.
5. Click **Create project**.

![The New project form, with the three steps numbered](../assets/screenshots/projects/01-new-project-form.png){ .shot }

## Step 2: Add the recordings

1. On the project page, find **Add recordings**.
2. Drag the three demo files onto **Drop audio or video files here**, or click
   **choose files**.
3. They appear in the **Recordings** table as **Ready to transcribe**.

![The recordings table after uploading](../assets/screenshots/recordings/02-recordings-uploaded.png){ .shot }

## Step 3: Transcribe

1. Under **What do you want to do?**, leave **Transcribe** selected.
2. Leave **Spoken language** on **Detect automatically**.
3. Click **Transcribe** on the two English files' rows (or the big
   **Transcribe** button to queue everything).
4. The console opens and shows progress, speed and time remaining. Status
   badges change from **Queued** to **Transcribing** to **Transcribed**.

![Choosing the operation and language, then pressing Transcribe](../assets/screenshots/transcribe/01-operation-and-language.png){ .shot }

## Step 4: Open the transcript

Click **Review** on `01-garden-focus-group.m4a`. The editor shows the player,
a clickable waveform ("time ribbon") and the transcript.

![The transcript editor](../assets/screenshots/editor/01-editor-overview.png){ .shot }

Try these:

- **Click any word** to hear it.
- Words with a **tinted background** are ones the AI was unsure about. Click
  **Next uncertain word** to step through them.
- Click into a segment and **type** to fix a mistake. Edits save automatically.
- Use **A−** and **A+** to change the transcript text size.

## Step 5: Name and tag speakers

1. In the side panel, open **Speakers** and set the count to **3**.
2. Name them *Interviewer*, *Participant 01* and *Participant 02*. Short tags
   such as *INT*, *P01* and *P02* are filled in for you.
3. In the transcript, click a turn and press **1**, **2** or **3** to assign
   it, or click the tag chips on each turn.

![Speakers panel and colour-coded speaking turns](../assets/screenshots/speakers/02-tagged-turns.png){ .shot }

## Step 6: Fix a recurring error everywhere

Press <kbd>Ctrl</kbd>+<kbd>F</kbd> (<kbd>Cmd</kbd>+<kbd>F</kbd> on a Mac),
type a word, type its replacement, and click **Replace all**. A snapshot is
taken first, so you can undo it from **Edit history**.

## Step 7: Work through Review Mode

Open **Review Mode** in the side panel and click **Next unresolved**. Each item
plays its segment. Correct it if needed, then click **Reviewed**.

## Step 8: Re-timestamp and export

1. Under **Finish the review**, click **Re-timestamp and rewrite captions**.
   This realigns the word timings with your corrected text.
2. Under **Download transcripts**, click a format, or **Download all as .zip**.

![Downloads after re-timestamping](../assets/screenshots/exports/02-downloads.png){ .shot }

**Done.** You've created a project, transcribed, reviewed, speaker-tagged and
exported. Next, explore [Validation sign-off](../guides/validation.md),
[De-identification assistance](../guides/de-identification.md) and
[Translation](../guides/languages-and-translation.md).
