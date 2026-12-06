# Comments and offline handoff

## Timestamped comments and questions

Leave notes pinned to moments in the recording, for yourself or for another
reviewer.

1. Open **Timestamped comments and questions** in the side panel.
2. Play to the moment you want to note, then click **Use current playhead**,
   or type the **Recording time (seconds)**.
3. Choose **Type**: **Comment** or **Question**.
4. Type the **Comment or question** and, optionally, an **Author**.
5. Click **Add note**.

![Timestamped comments and questions](../assets/screenshots/comments/01-notes-panel.png){ .shot }

Click a note's timestamp, for example *"Question · 01:12"*, to play from that
moment. **Remove** deletes a note. Notes are stored in the transcript and
travel with archives and review packages.

## Offline review handoff

Send one transcript to a second reviewer, such as a co-coder, a fluent speaker
or a supervisor, **as a file**. There's no account, cloud service or live
sync.

### Send a review package

1. In the editor's side panel, find **Offline review handoff**.
2. Optionally tick **Include original source media**. This is off by default.
   Only include media if the reviewer needs it and the transfer route is
   approved for the data.
3. Optionally write **Instructions for the reviewer**.
4. Click **Export review package**. A file named like
   `01-garden-focus-group-20261205-143000-1a2b3c4d.lsreview` downloads.
5. Send it through a channel approved for your data, such as an encrypted
   drive or an institutional file-transfer service.

![The Offline review handoff panel](../assets/screenshots/comments/02-handoff-panel.png){ .shot }

!!! warning "Review packages are not encrypted"
    A `.lsreview` file is a portable ZIP copy. Anyone who receives it can read
    it. Checksums detect accidental changes, but they don't authenticate who
    made them.

### The reviewer's side

The reviewer can import the package into their own copy of Local Scribe, or
edit the files inside it directly. They add notes and corrections, then return
the file.

### Import the returned package

1. Open the same transcript and click **Import returned package**.
2. Choose the returned `.lsreview` file.
3. Local Scribe verifies the file list and checksums, and rejects packages
   from another project or recording.
   - If your copy hasn't changed since you sent it, the reviewed transcript
     is applied. Your previous version stays in Edit history.
   - If **both** sides changed it, nothing is overwritten. Under **Transcript
     conflicts to resolve**, use **Download current version** and **Download
     imported version** to compare, then choose **Keep current** or **Use
     imported**.
4. Comments and questions are merged even when the transcript conflicts.

A validated transcript must be reopened before a returned package can be
applied ([Validation sign-off](validation.md)). The package format is
described in [.lsreview format](../reference/lsreview-format.md).

**Next:** [De-identification assistance](de-identification.md)
