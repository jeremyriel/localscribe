# Transcribing

**Before you start:** a model must be downloaded and selected in Settings
([First run](../getting-started/first-run.md)).

## Start a transcription

1. Open the project and scroll to **Recordings**.
2. Under **What do you want to do?**, choose:
   - **Transcribe**: writes what was said, in the language spoken (the usual
     choice for research), or
   - **Translate to English**: see
     [Languages and translation](languages-and-translation.md).
3. Choose the **Spoken language**. **Detect automatically** works for most
   recordings.
4. Start the work:
   - The big **Transcribe** button queues **every** file that is ready. Its
     badge shows how many.
   - The **Transcribe** button in a single row queues just that file.

![Operation, spoken language and the Transcribe button](../assets/screenshots/transcribe/01-operation-and-language.png){ .shot }

The summary under the button says exactly what will happen: the operation,
the language, what you'll get, and which model. If the selected model can't do
what you asked (for example Turbo can't translate), the button is disabled and
a note suggests a suitable model.

## Watch progress

The **console** slides up from the bottom of the screen automatically. It
shows:

- **Status**, **Progress** and **Time remaining**.
- **Speed**, as a multiple of real time, plus **Words/s** and **Tokens/s**.
- A live log. Use the severity filter to show **Warnings and errors** only.

![Transcription in progress, with the console open](../assets/screenshots/transcribe/02-transcribing-console.png){ .shot }

Close it with **Close console**, and reopen it with **Console** in the top bar.
The green dot beside **Console** is the heartbeat, showing the server is alive.

Each file's status badge moves through **Queued**, **Inspecting**,
**Decoding audio**, **Transcribing** and finally **Transcribed**. You can keep
working in other projects or transcripts while the queue runs.

## When it's done

![Finished transcriptions](../assets/screenshots/transcribe/03-transcribed.png){ .shot }

Finished rows show:

- the word count
- the detected language
- the number of **low-confidence words**: words the model was less than 55%
  sure about, which are worth checking
- a **Review** button that opens the [editor](editor.md)

The transcript files (`transcript.txt`, `.docx`, `.srt` and so on) are written
straight away. They are rewritten as you edit and
[re-timestamp](retimestamp-and-exports.md).

## Redo a transcription

**Redo** in a finished row transcribes the file again, for example after
changing the model or the glossary. You'll be asked to confirm. The earlier
transcript is **kept in that recording's Edit history** and can be restored.

## Stopping the queue

The interface doesn't have a per-job Cancel button yet. To stop work in
progress, quit Local Scribe, or run the launcher again, which restarts it.
Files that hadn't finished can be started again from their row afterwards.
Finished transcripts are unaffected.

## Tips for better transcripts

- Add names and jargon to the **Project glossary** (in **Edit details**) or a
  [vocabulary profile](vocabulary-profiles.md) *before* transcribing.
- If a recording starts with music or silence, choose the spoken language
  instead of auto-detecting it.
- If the transcript repeats a phrase over and over, turn off **Condition on
  previous text** in **Settings > Quality gates** and redo the file.
- Use the most accurate model your computer runs comfortably. Accuracy matters
  more than speed for research transcripts.

**Next:** [The transcript editor](editor.md)
