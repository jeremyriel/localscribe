# Review Mode

Review Mode collects everything in a transcript that needs a human decision
into one queue, so nothing is missed.

## What goes in the queue

| Category | Included when |
|---|---|
| **Low confidence** | A segment contains a word below 55% model confidence |
| **Possible artifacts** | Proofreading found a probable transcription slip (blue). This count can grow while the background check runs |
| **Unassigned speakers** | A turn has no speaker |
| **Flags** | You pressed a segment's **flag** button |
| **Changed since validation** | A segment's text or speaker was edited since it was last marked reviewed |

## Work through it

1. Open **Review Mode** in the side panel (or **Tools: Review**).
2. Click **Next unresolved**. The editor jumps to the next item and plays it.
3. Listen, and correct the text or speaker if needed.
4. Click **Reviewed** on the item (or **Clear flag** for a flag). The next
   item is selected automatically.

![Working through the Review Mode queue](../assets/gifs/review-mode.gif)

![Review Mode with progress, filters and the item list](../assets/screenshots/review/01-review-panel.png){ .shot }

The progress line reads, for example, *"12 of 30 review items complete · 18
unresolved"*.

## Filter the list

Untick categories to focus. For example, show only **Low confidence** first,
then **Unassigned speakers**. Filters change what is listed, not the counts or
the progress. Up to 100 items are listed at a time.

## How review state is kept

- Flags and review state are stored with each segment in `transcript.json`,
  so they travel with [project archives](archives-and-import.md),
  [snapshots](recovery-snapshots.md) and
  [review packages](comments-and-offline-handoff.md).
- **Editing** a segment's text or speaker clears its earlier "reviewed" state
  and puts it under **Changed since validation**.

## Editor layout notes

- On windows wider than 1000 px the tools sit in a column to the right of the
  transcript; on narrower windows they stack below it.
- Playback shortcuts are ignored while focus is in a form control or a panel
  title, so <kbd>Space</kbd> and the arrow keys don't trigger playback while
  you work in a panel.
- Printing outputs the transcript only.

**Next:** [Comments and offline handoff](comments-and-offline-handoff.md)
