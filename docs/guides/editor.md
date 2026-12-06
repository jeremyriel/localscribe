# The transcript editor

The editor is where a person checks the AI's draft against the audio. Open it
with **Review** on a finished row of the project's **Recordings** table.

![The transcript editor](../assets/screenshots/editor/01-editor-overview.png){ .shot }

## Layout

- **Header:** file name, a summary (words, segments, length, language, model),
  **Tools:** links that open each side panel, and the workflow stages
  **Draft › Transcribed › In review › Validated › Exported**.
- **Player and time ribbon**, which stay in view as you scroll on larger
  screens.
- **Transcript**, made up of speaking turns and timed segments.
- **Side panel** (stacked below the transcript on narrow windows), with
  collapsible tools: [Review Mode](review-mode.md), [Speakers](speakers.md),
  [De-identification](de-identification.md),
  [Comments](comments-and-offline-handoff.md) and **Help**. Below them sit
  [Validation sign-off](validation.md), Offline review handoff, Finish the
  review, Download, Document facts and Edit history.

## Play the audio

![Player, transport buttons and the waveform time ribbon](../assets/screenshots/editor/02-player-ribbon.png){ .shot }

| Control | What it does |
|---|---|
| **Play** / **Pause** | Start or stop playback (<kbd>Space</kbd>) |
| **−2s** / **+2s** | Jump back or forward 2 seconds (<kbd>←</kbd> / <kbd>→</kbd>; add <kbd>Shift</kbd> for 5 s) |
| **Replay segment** | Replay the current segment, with pre- and post-roll (<kbd>R</kbd>) |
| **Loop segment** | Repeat the current segment (<kbd>L</kbd>) |
| **Follow audio** | Keep the playing segment scrolled into view |
| **Speed** | 0.5× to 2× |
| **Pre-roll** / **Post-roll** | Extra context, 0 to 3 s, added when replaying a word or segment |
| **Waveform zoom −/+ / Fit** | Magnify the ribbon around the playhead, up to 8× (<kbd>+</kbd> / <kbd>−</kbd>) |

The **time ribbon** draws the waveform, the segment boundaries and the
current segment. **Click anywhere on it to jump there.** It can be operated
from the keyboard: Tab to it and use the arrow keys.

## Hear any word

- **Click a word** to play exactly that word, with pre- and post-roll.
  After a moment the cursor moves into the segment so you can correct it.
- **Hover over a word** for a second to see a card with the model's confidence
  (for example *"42% model confidence"*) and how many times the word appears
  elsewhere.
- **Double-click a word** to open Find & Replace with that word filled in.

![Hover card showing a word's model confidence](../assets/screenshots/editor/03-word-confidence.png){ .shot }

## Uncertain words

Words the model was less than **55%** sure of have an amber tint and
underline. Click **Next uncertain word** to step through them. Each is
scrolled into view and played.

![Stepping through uncertain words](../assets/gifs/uncertain-words.gif)
 Highlighting is hidden for machine
translations, where the confidence scores don't mean the same thing.

## Edit text

1. Click into a segment. It becomes plain editable text.
2. Type your correction.
3. Click elsewhere or press <kbd>Esc</kbd>. The change **saves
   automatically** (watch **Saved** / **Saving...** beside the Transcript
   heading).

![A corrected segment, marked as needing re-timestamping](../assets/screenshots/editor/04-editing-segment.png){ .shot }

Edited segments are tinted yellow: their word timings are now **out of date**.
A banner offers **Re-timestamp** whenever any timings are stale. See
[Re-timestamp and export](retimestamp-and-exports.md).

### Segment tools

Each segment's left column has its timestamp (click it to play from there),
its duration, and four small buttons:

- **loop**: repeat this segment.
- **replay**: play it again.
- **merge**: join it to the next segment.
- **flag**: mark it for attention in [Review Mode](review-mode.md).

Long silences show as a **pause marker**, for example *"4.2s pause"*.

## Make the text bigger or smaller

Use the **A−** and **A+** buttons above the transcript to change the text size,
from 80% to 200%. Your choice is remembered for every transcript. See
[Accessibility and display](accessibility-and-display.md), which also covers
the Lexend reading font.

![The A− / A+ text size buttons](../assets/screenshots/editor/05-text-size.png){ .shot }

## Edit history

Every autosave keeps the previous version. Open **Edit history** near the
bottom of the side panel and click **Restore** on any revision. The version
you're replacing is kept too, so restoring can itself be undone. Earlier
transcripts and translations replaced by **Redo** are labelled **earlier
transcript** or **earlier English translation**.

![Edit history with restorable revisions](../assets/screenshots/editor/06-edit-history.png){ .shot }

The number of autosave revisions kept is set in **Settings > Application >
Autosave revisions to keep** (default 20). Earlier transcripts or
translations replaced by **Redo** are never pruned automatically.

## Document facts

The **Document facts** card lists the source file, video and audio details,
model, operation, spoken and text language, processing time, the number of
uncertain words, and the review state.

**Next:** [Speakers](speakers.md)
