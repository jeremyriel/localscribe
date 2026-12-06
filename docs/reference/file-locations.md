# Where files live

## Data folder by installation type

| Installation | Data folder |
|---|---|
| Windows installer | `%LOCALAPPDATA%\Local Scribe\` |
| macOS app | `~/Library/Application Support/Local Scribe/` |
| Linux AppImage | `$XDG_DATA_HOME/localscribe/` (usually `~/.local/share/localscribe/`) |
| Run from source | The folder you cloned or unzipped |
| Custom | Whatever `LOCALSCRIBE_DATA_DIR` points to |

**Activity & Diagnostics > Storage locations** shows the exact paths on your
computer.

## Inside the data folder

```text
projects/                    your projects: media, transcripts, exports
  <project-slug>/
    project.json             project details
    media/                   copies of your recordings (originals are never modified)
    documents/<id>/          one folder per recording
      document.json          file facts and processing status
      transcript.json        the transcript, speakers, review state and notes
      waveform.json          the waveform drawn in the editor
      outputs/               transcript.txt, .md, .docx, .vtt, .srt, .json
      revisions/             edit history
      deidentification.local.json   de-identification map (only if used; never exported)
  .snapshots/                recovery snapshots
models/                      downloaded Whisper models
logs/                        rotating application log and pidfile
settings.json                your settings
vocabulary_profiles.json     reusable vocabulary profiles and presets
.venv/                       Local Scribe's private Python environment
```

A project is **plain files**. You can inspect them, copy a project to an
encrypted drive, or recover a transcript with a text editor.

!!! warning "Logs contain transcript text"
    The application log records transcript text as it is produced, so treat
    `logs/` as protected data, just like `projects/`.

## Back up and move

- To move or back up one project, use [project archives](../guides/archives-and-import.md).
- To move everything, quit Local Scribe and copy the whole data folder.
