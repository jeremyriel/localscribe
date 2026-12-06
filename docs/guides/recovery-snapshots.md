# Recovery snapshots

A **snapshot** is a verified project archive saved on this computer, under
`projects/.snapshots/`, outside the project folder itself. Snapshots protect
against mistakes such as deleting the wrong project. They **don't** protect
against losing the drive: copy important snapshots somewhere else that is
approved for your data.

## Create a snapshot

1. On the project page, open **Recovery & Backup** and find **Recovery
   snapshots**.
2. Keep **Include source media** ticked for a complete copy, or untick it for
   a smaller, transcript-only snapshot.
3. Click **Create snapshot**.

![Recovery snapshots and the backup folder](../assets/screenshots/recovery/01-recovery-backup.png){ .shot }

Snapshots are also offered automatically:

- when you **delete** a project or recording (**Create snapshot, then
  remove**). If the snapshot fails, nothing is deleted;
- when you **replace** a project during import or restore (a "safety
  snapshot").

## Restore a snapshot

From the project page:

1. Choose a snapshot in **Available snapshots**.
2. Choose **If this project already exists**:
   - **Abort (default)**: stop if the project exists;
   - **Restore as a separate project**: restore alongside it;
   - **Replace this project (create safety snapshot)**: replace it, after
     snapshotting the current state.
3. Click **Restore selected snapshot**.

From the **Projects** page (useful after a project was deleted), use the
**Recovery snapshots** card in the same way.

**Open snapshot folder** shows the files on your computer. **Recent recovery
activity** lists the last snapshot, restore and delete actions.

**Next:** [Box Sync backup](box-sync-backup.md)
