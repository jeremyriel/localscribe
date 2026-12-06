# Re-timestamp and export

## Why re-timestamp?

When you correct the text, the word timings from the AI no longer match the
words: you may have added, removed or changed words. **Re-timestamping**
realigns the timings with your corrected text and rewrites the caption files,
so captions and word-level data stay accurate. No model is needed.

## Re-timestamp

1. When segments have been edited, a banner reads **Timings are out of date**.
2. Click **Re-timestamp** in that banner, or **Re-timestamp and rewrite
   captions** under **Finish the review** in the side panel.
3. A message summarises the result, for example *"Timings rebuilt: 342 words
   kept their exact timing (96%), 9 redistributed, 4 interpolated. Caption
   files rewritten."*

![The "Timings are out of date" banner](../assets/screenshots/exports/01-stale-timings.png){ .shot }

Words you didn't touch keep their exact timing. Changed words get timings
redistributed within their segment.

## Download the outputs

Under **Download transcripts**:

- click any file to download it;
- **Download all as .zip** bundles every format;
- **Open folder** shows the files on your computer;
- **Re-export** rewrites the files from the current transcript.

![Downloads: every format, plus a ZIP of all](../assets/screenshots/exports/02-downloads.png){ .shot }

| File | Use |
|---|---|
| `transcript.txt` | Clean prose for reading and qualitative coding |
| `transcript.md` | Markdown with metadata front matter |
| `transcript.docx` | Word document with a metadata table, for circulating and reviewing |
| `transcript.vtt` | WebVTT captions for video players and editors |
| `transcript.srt` | SubRip captions |
| `transcript.json` | Full word-level data for analysis |

A confirmed English translation uses `translation-en.*` instead. Choose which
formats are written in **Settings > Output and captions > Export formats**.
See [Output files](../reference/output-formats.md) for each format's contents.

## Project-level reports

On the project page, **Uncertain-term report (CSV)** downloads every word
below the low-confidence threshold across all recordings, with its file and
time. It's useful for building a glossary or checking spellings of names.

**Next:** [Vocabulary profiles](vocabulary-profiles.md)
