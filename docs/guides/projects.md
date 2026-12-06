# Projects

A **project** holds one study, interview wave or dataset: its recordings,
transcripts, speakers, review progress and exports, plus descriptive
information for your records.

## Create a project

1. Click **Projects** in the top bar.
2. Click **New project** (or **Create your first project** if the list is
   empty).
3. Fill in the form:

    | Field | Required | Notes |
    |---|---|---|
    | **Source media data sensitivity** | Yes | **No PHI in source media**, **Source media may contain PHI**, or **Unknown — treat as PHI** (the default). This is your own declaration. It controls backup safeguards and is not a compliance determination. |
    | **Project title** | Yes | Becomes the folder name (as a "slug"). |
    | **Principal investigator** | No | |
    | **IRB protocol number** | No | |
    | **Description** | No | Shown on the project card. |

4. Click **Create project**. The project page opens.

![The New project form](../assets/screenshots/projects/01-new-project-form.png){ .shot }

## The project page

![An empty project page](../assets/screenshots/projects/02-project-page-empty.png){ .shot }

From top to bottom:

- **Header:** title, declared sensitivity, statistics (files, minutes of audio,
  words), and the **Edit details**, **Export project** and **Delete** buttons.
- **Recovery & Backup:** [snapshots](recovery-snapshots.md) and the project's
  [backup folder](box-sync-backup.md).
- **Vocabulary profile and study preset:** see
  [Vocabulary profiles](vocabulary-profiles.md).
- **Add recordings:** see [Adding recordings](adding-recordings.md).
- **Recordings:** the file table, the operation and language choices, and
  the main **Transcribe** button. See [Transcribing](transcribe.md).

## Edit project details

1. Click **Edit details**.
2. Update any of these fields:
   - Title, description, principal investigator and IRB protocol.
   - **Participant ID scheme**, for example `P01, P02`.
   - **Tags**, separated by commas. They appear on the project card.
   - **Project glossary**: names, places and jargon to give Whisper as
     context. This improves the spelling of unusual words. Leave it blank to
     use the global initial prompt from Settings.
   - **Consent and handling notes**: your own record of restrictions.
3. Click **Save details**.

![Project details, including the glossary](../assets/screenshots/projects/03-project-details.png){ .shot }

!!! tip "Use the glossary"
    Whisper guesses at names it hasn't heard. Listing *Jefferson Elementary,
    vermicompost, Lakeside Neighbourhood Fund* in the glossary makes it much
    more likely to spell them correctly. Glossary changes affect only
    recordings transcribed afterwards.

## The projects list

Each card shows the title, declared sensitivity, description, tags, the number
of files and words, how many recordings are left **to do** and how many are
**reviewed**, and when the project was last updated.

![Projects list with the demo project](../assets/screenshots/projects/04-projects-list.png){ .shot }

## Delete a project

1. On the project page, click **Delete**.
2. Choose one of:
   - **Keep it**: cancel.
   - **Remove without a snapshot**: deletes permanently.
   - **Create snapshot, then remove**: saves a recoverable
     [snapshot](recovery-snapshots.md) first. If the snapshot fails, nothing
     is deleted.

Removing one recording (the **Remove** button in its row) offers the same three
choices.

**Next:** [Adding recordings](adding-recordings.md)
