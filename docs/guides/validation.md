# Validation sign-off

Validation records **who checked a transcript, when, and with what notes**.
It also locks the transcript against accidental edits afterwards.

## The workflow stages

The editor header shows the stages:

**Draft › Transcribed › In review › Validated › Exported**

| Stage | Reached when |
|---|---|
| Draft | A recording exists but has no transcript |
| Transcribed | The AI draft is finished |
| In review | You clicked **Begin review** |
| Validated | A reviewer signed off with **Validate transcript** |
| Exported | A validated transcript was exported |

## Sign off a transcript

1. In the side panel, find **Validation sign-off**.
2. Click **Begin review**. This is recorded in the audit history.
3. Review the transcript, for example using [Review Mode](review-mode.md).
4. Enter your name under **Reviewer**, and optionally **Notes**.
5. Click **Validate transcript**.

![Validation sign-off panel](../assets/screenshots/validation/01-signoff-panel.png){ .shot }

Once validated, editing, re-timestamping, restoring revisions, applying
de-identification and importing review packages are **blocked**, and a notice
explains why.

## Reopen a validated transcript

1. Enter a **Reviewer** name and a **reason** in **Notes / reason for
   reopening**.
2. Click **Reopen validation** and confirm.

The reopening is recorded in the history.

## History and provenance

**Validation and export history** lists review starts, sign-offs, reopenings
and exports. Exports of a validated transcript record the time, formats and a
fingerprint of the source. Text, Markdown, Word, JSON and WebVTT outputs
include the workflow and provenance fields. SubRip has no standard metadata
field, so it doesn't.

Exports made before sign-off stay available, but don't advance the stage past
**In review**.

**Next:** [Re-timestamp and export](retimestamp-and-exports.md)
