# Output files

Each recording's exports are written to
`projects/<project>/documents/<id>/outputs/`, and can be downloaded from the
editor's **Download transcripts** card. Choose which formats are produced in
**Settings > Output and captions > Export formats** (all are on by default).

| File | Best for | Contents |
|---|---|---|
| `transcript.txt` | Reading; qualitative coding software (NVivo, ATLAS.ti, MAXQDA, Dedoose) | A header with metadata, then prose paragraphs with a speaker label per turn. Optional timestamps (**Include timestamps in .txt**) and long-pause markers. |
| `transcript.md` | Notes and documentation tools, static sites | YAML front matter with metadata, then the transcript as Markdown. |
| `transcript.docx` | Circulating, reviewing and printing | A title, a **metadata table** (source file, project, duration, operation, words, segments, language, model, review and validation status, speakers), then the transcript. Right-to-left languages are marked RTL. |
| `transcript.vtt` | Video players, editors and web video | WebVTT captions with `NOTE` provenance blocks and `<v Speaker>` voice tags. |
| `transcript.srt` | Caption tools that expect SubRip | Numbered caption cues. SubRip has no metadata field, so provenance isn't included. |
| `transcript.json` | Analysis and custom scripts | `meta`, `summary`, `speakers` and `transcript` objects, with segment and **word-level** timing and confidence. |

**English translations** whose language was confirmed use the same six
formats, named `translation-en.*`, so they can never be mistaken for an
original-language transcript. Every file's header or metadata states the
operation, the spoken language (and whether it was detected or selected), and
the language the text is actually in.

## Example: the start of a `.docx` metadata table

```text
Synthetic interview
Transcribed locally with OpenAI Whisper - no data left this machine
Source file        synthetic-interview.wav
Duration           00:00:03
Operation          Transcription (text in the language spoken)
Language           Spanish (es)
Review status      Validated
Validated by       Revisor
Speakers           Entrevistadora (E), Participante 01 (P01)
```

## Example: WebVTT

```text
WEBVTT

NOTE Export provenance
Workflow status: Validated
Validated by: Revisor

1
00:00:00.000 --> 00:00:01.200
<v E>Hola, ¿cómo estás?
```

## Caption layout settings

**Settings > Output and captions** controls the caption line length (default
42 characters), lines per cue (2), maximum cue duration, the speaker label
style (name, short tag or none), and paragraph breaks on pauses (1.5 s).

## Project-level exports

| File | Where | Contents |
|---|---|---|
| `<slug>-uncertain-terms.csv` | Project page, **Uncertain-term report (CSV)** | Every word below 55% confidence, with its file and start time |
| `<slug>-YYYYMMDD-HHMMSS.lsproj` | **Export project** | The whole project ([format](lsproj-format.md)) |
| `<file>-…-<hash>.lsreview` | Editor, **Export review package** | One transcript for a reviewer ([format](lsreview-format.md)) |
| `<file>-transcripts.zip` | Editor, **Download all as .zip** | All of a recording's output files |
