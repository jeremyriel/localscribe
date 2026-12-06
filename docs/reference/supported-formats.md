# Supported input formats

| Kind | Extensions |
|---|---|
| Audio | wav, mp3, m4a, aac, flac, ogg, opus, wma, aiff, amr, ac3, mka, caf, au |
| Video | mp4, mov, m4v, mkv, avi, webm, wmv, flv, mpg, mpeg, mts, m2ts, ts, 3gp, 3g2, ogv, asf, vob, divx, f4v, rm, rmvb |

- Media is decoded with FFmpeg (through PyAV), which is built in. You don't
  need to install `ffmpeg`.
- Files are validated by **inspecting their contents**, not trusting the
  extension.
- Audio is extracted from video automatically. Video frames aren't analysed.
- Originals are never modified. Local Scribe stores its own copy in the
  project.
- For formats a browser can't play (for example `.mkv`, `.avi`, `.wmv`), a
  small `.m4a` preview copy is made for the editor when **Keep browser preview
  audio** is on.

**Recording tips for better accuracy:** use a separate microphone close to the
speakers, record in a quiet room, avoid people talking over each other, and
keep the original sample rate. Any common rate works; Whisper resamples to
16 kHz internally.
