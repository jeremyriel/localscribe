# Versioning and releases

Local Scribe uses a simple `MAJOR.MINOR[.BUILD]` scheme. It is not semantic
versioning.

| Version | What changed |
|---|---|
| **1.00** | The original release |
| **1.01** | Apple Silicon GPU support through MLX, and the Mac/PC hardware-acceleration architecture |
| **1.01.1, 1.01.2** | Small fixes on top of 1.01 |
| **1.02** | Multilingual transcription and Translate to English, Box Sync backups, recovery safeguards, and the transcript-first editor layout |

A build number appears only when there's something to append it to. A release
without one (like 1.02) is the first of that minor version.

The running version is stored in `VERSION` at the repository root. It is shown
on the **About** page and in the window title and console banner.

## Updates

- **Settings > Application > Updates** shows **You have** and **Latest known**.
  **Check now** asks GitHub for the latest release. That is the only request
  it makes, and it is blocked while the offline lock is on.
- A source checkout (git) can use **Update now**. Installed copies get a
  **Download the new version** link instead. Install the new version over the
  old one; your data folder is kept.
- Turn off **Settings > Privacy & Network > Check for updates** to stop the
  once-per-launch check.

All releases, with installers and notes, are on the
[Releases page](https://github.com/TRAILblazer-Lab-UIC/localscribe/releases).
