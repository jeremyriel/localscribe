# Vocabulary profiles and study presets

A **vocabulary profile** is a reusable list of names, places and jargon that
helps Whisper spell them correctly. It can also carry a **study preset**:
transcription settings that apply whenever the profile is assigned. Profiles
live in this computer's settings and can be reused across projects.

## Create a profile

1. On the project page, find **Vocabulary profile and study preset**.
2. Open **Create a profile or study preset**.
3. Fill in:
   - **Profile name**, for example *Garden study terms*.
   - **Use terms as**:
     - **Initial prompt context**: terms are given to Whisper as preceding
       text. This is a gentle nudge and usually the best choice.
     - **Hotwords**: terms are boosted more strongly. Try this if prompt
       context isn't enough.
   - **Terms**, one per line.
   - Optional preset values: **Preset language**, **Preset task**
     (Transcribe or Translate to English), **Allow language switching**,
     **Preset beam size**, **Preset best-of** and **Preset VAD filter**. Leave
     them on "Use current AI setting" to keep your global settings.
4. Click **Create and assign profile**.

![Vocabulary profile card](../assets/screenshots/vocabulary/01-vocabulary-card.png){ .shot }

## Import terms from a file

1. Open **Import profile terms from CSV or TXT**.
2. Choose a UTF-8 `.txt` file (one term per line) or a `.csv` file with a
   `term`, `terms`, `word` or `words` column.
3. Optionally name the profile, and choose how the terms are used.
4. Click **Import and assign**.

!!! tip "Build a profile from the uncertain-term report"
    After a first transcription, download **Uncertain-term report (CSV)** from
    the Recordings card. Correct the spellings, keep the real names and terms,
    and import the list as a profile for the rest of the study.

## Assign, switch or delete

- **Assigned profile** chooses this project's profile, or **No profile**.
  Click **Assign to project**.
- **Delete selected profile** removes it from this computer. A profile that is
  still assigned to any project can't be deleted.

## How profiles combine with other settings

- Profile terms are **added to** the matching global setting
  (**Settings > Language and vocabulary > Initial prompt** or **Hotwords**)
  rather than replacing it. The project glossary still applies.
- Project archives and transcription provenance record **which** profile and
  settings were used, but **not** the profile's terms. The profile library
  itself isn't included in project exports.
- Assignments affect only recordings transcribed afterwards.

**Next:** [Project archives and import](archives-and-import.md)
