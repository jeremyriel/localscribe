# First run and models

Before transcribing, Local Scribe needs a speech-recognition **model**. You
download it once, and from then on everything runs offline.

## 1. Open Settings

Click **Settings** in the top bar. The **AI & Transcription** section begins
with **This machine**, which lists your CPU and GPU and gives a recommendation
with its reasoning.

![Settings: "This machine" shows the detected hardware and a recommended model](../assets/screenshots/settings/01-this-machine.png){ .shot }

## 2. Download the recommended model

1. Scroll to the **Models** table. A model marked **recommended** suits your
   hardware.
2. Click **Download** on that row. The **Size** column shows the download size
   and a recommended free-space reserve.
3. Progress appears on the button and in the console at the bottom of the
   screen. When it finishes, the row shows **on disk**.
4. Click **Use** on the row (if it isn't already **selected**), then
   **Save settings** at the bottom of the page.

![The Models table with download, use and delete actions](../assets/screenshots/settings/02-models-table.png){ .shot }

### Which model should I choose?

| Model | Download | Good for |
|---|---|---|
| **Large v3 Turbo** (default) | 1.6 GB | The best balance of speed and accuracy for most research transcription. **It cannot translate.** |
| Large v3 | 3.1 GB | The highest accuracy, but slower |
| Medium | 1.5 GB | Good accuracy and **good translation** to English |
| Small | 480 MB | Fast drafts, and acceptable translation on modest computers |
| Base / Tiny | 75 to 145 MB | Testing only. Too error-prone for research transcripts |
| "(English)" variants | varies | English-only recordings. They cannot detect or translate other languages |
| "(Apple GPU)" variants | varies | Apple Silicon Macs (runs through MLX). The 4-bit versions use less memory |

If you plan to use **Translate to English**, also download Small, Medium or
Large v3. See [Languages and translation](../guides/languages-and-translation.md).

## 3. Turn on the offline lock

Once your models are downloaded:

1. In Settings, go to **Privacy & Network**.
2. Tick **Offline lock**.
3. Click **Save settings**. The page reloads, and the top bar shows an
   **Offline lock on** badge.

![Privacy & Network: the Offline lock setting](../assets/screenshots/settings/03-offline-lock.png){ .shot }

With the lock on, Local Scribe refuses every outbound network connection inside
its own process. That covers model downloads, update checks and backups to
synced folders. Turn it off temporarily when you need one of those.

## 4. Check the engine

The status pill at the top right shows the engine's state: **No model**,
**AI ready**, **Loading model**, **Transcribing** and so on. Click it for
details such as the device, precision and queue, and for **Load model now** and
**Unload** buttons.

![The engine popover, opened from the status pill](../assets/screenshots/settings/04-engine-popover.png){ .shot }

**Next:** [10-minute walkthrough](quickstart.md)
