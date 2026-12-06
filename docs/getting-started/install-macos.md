# Install on macOS

**Time:** about 5 minutes, plus a model download.
**You need:** macOS 12 or later. Apple Silicon (M1 or newer) is recommended,
and an internet connection is needed for setup.

## 1. Download the disk image

1. Open the [latest release](https://github.com/TRAILblazer-Lab-UIC/localscribe/releases/latest).
2. Under **Assets**, download `LocalScribe-<version>-macOS-arm64.dmg`.

## 2. Install

1. Double-click the `.dmg`.
2. Drag **Local Scribe** into **Applications**.
3. Eject the disk image.

## 3. Open it the first time

Because the app isn't yet notarised by Apple, macOS blocks a plain
double-click the first time:

1. In **Applications**, **right-click** (or Control-click) **Local Scribe** and
   choose **Open**.
2. In the dialog that warns about an unidentified developer, click **Open**.
3. From now on, a normal double-click works.

On macOS 15 Sequoia and later, if there is no **Open** button: try to open the
app once, then go to **System Settings > Privacy & Security**, scroll to the
message about Local Scribe, and click **Open Anyway**.

The first launch takes a minute or two while Local Scribe prepares its private
Python environment.

## If the app opened once but now won't open

macOS's *App Translocation* can run an unsigned app from a temporary location.
Builds from 1.01.2 onwards handle this. On an older build, open **Terminal**
and run:

```bash
xattr -dr com.apple.quarantine "/Applications/Local Scribe.app"
rm -rf ~/Library/Application\ Support/Local\ Scribe/.venv
```

Then reopen the app.

## Apple Silicon GPU acceleration

On M-series Macs, Local Scribe runs Whisper on the GPU through Apple's **MLX**
framework, using unified memory, so no setup is needed. In **Settings**, models
marked **(Apple GPU)** use it, and the recommendation is sized to your Mac's
memory. Intel Macs use the CPU. See
[Hardware acceleration](../guides/hardware-acceleration.md).

## Where your data is stored

`~/Library/Application Support/Local Scribe/`. It survives updates and
reinstalls. See [Where files live](../reference/file-locations.md).

## Uninstall

Drag **Local Scribe** from Applications to the Trash. To remove your projects
and models too, delete `~/Library/Application Support/Local Scribe/` after
backing up anything you need.

**Next:** [First run and models](first-run.md)
