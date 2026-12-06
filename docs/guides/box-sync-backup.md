# Box Sync backup

Optionally, Local Scribe can copy a verified project archive into a folder
**you choose** for each project, for example a folder that your institution's
Box Sync (or a similar sync client) uploads to approved storage.

!!! info "What Local Scribe does and doesn't do"
    Local Scribe writes a checksummed archive to the folder and verifies **its
    own local copy**. It never chooses a folder for you, signs in to Box,
    checks that Box Sync is running, or sees whether Box has uploaded the
    file. Whether the destination is approved for your data is your decision.

## Set the backup folder

1. On the project page, open **Recovery & Backup > Backup folder for this
   project**.
2. Click **Browse…** and choose the folder. Or open **Enter a folder path
   instead**, type the path, and click **Save folder**.
3. The status line should read *"Folder is available and writable."*

![The backup folder card](../assets/screenshots/recovery/01-recovery-backup.png){ .shot }

## Back up

1. Turn **off** the offline lock (**Settings > Privacy & Network**). Backups
   to a synced folder count as a network-affecting action.
2. Tick **This folder belongs to my existing Box Sync client.**
3. If the project's sensitivity isn't "No PHI", also tick the confirmation
   that you independently verified the folder is approved for this data.
4. Choose whether to **Include original source media**.
5. Click **Back up to this folder**. Progress shows *"Building checksummed
   archive…"*, then *"Copying archive…"*, then *"Local copy verified by
   checksum"*.
6. Turn the offline lock back on.

**Backup history** lists each backup's time, result and local copy. The
**Box upload** column always reads *"Unknown - Local Scribe cannot see Box"*,
on purpose.

## Change or clear the folder

**Change folder…** picks a new folder. **Clear folder** removes the setting;
existing backups in that folder are left untouched.

More background is in the
[Box Sync decision record](../design-records/box-sync-decision.md).

**Next:** [Activity and diagnostics](activity-and-diagnostics.md)
