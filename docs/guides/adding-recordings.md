# Adding recordings

## Supported files

**Audio:** wav, mp3, m4a, aac, flac, ogg, opus, wma, aiff, amr, ac3, mka, caf, au

**Video:** mp4, mov, m4v, mkv, avi, webm, wmv, flv, mpg, mpeg, mts, m2ts, ts,
3gp, 3g2, ogv, asf, vob, divx, f4v, rm, rmvb

- Audio is extracted from video automatically.
- Files are checked by their **contents**, not their extension, so a
  mislabelled file still works.
- **Your original files are never modified.** Local Scribe works on its own
  copy inside the project.

See [Supported input formats](../reference/supported-formats.md) for details.

## Upload

1. Open the project.
2. In **Add recordings**, either:
   - drag files from your file manager onto **Drop audio or video files here**, or
   - click **choose files** and select one or more files.
3. A progress bar shows the upload. When it finishes you'll see
   *"Added N files. Press Transcribe when ready."*

![The Add recordings drop zone](../assets/screenshots/recordings/01-add-recordings.png){ .shot }

Each file appears in the **Recordings** table with its type, length and the
status **Ready to transcribe**.

![Recordings ready to transcribe](../assets/screenshots/recordings/02-recordings-uploaded.png){ .shot }

## If a file is rejected

- *"'.xyz' is not a supported audio or video format"*: convert the file to a
  common format first, or check that it is actually media.
- *"The file was empty"*: the copy is incomplete; copy it again.
- **Unusable file** status: the file couldn't be decoded. Try opening it in a
  media player. If that also fails, the file is damaged.

## Playback of unusual formats

Browsers can't play formats such as `.mkv`, `.avi` and `.wmv`. For those, a
small `.m4a` preview copy is made during transcription so the editor can play
the audio. This needs **Settings > Application > Keep browser preview audio**
to be on (the default).

**Next:** [Transcribing](transcribe.md)
