# Getting started

Getting from nothing to a first transcript takes four steps:

1. **Install Local Scribe.** Use the installer for your system
   ([Windows](install-windows.md), [macOS](install-macos.md),
   [Linux](install-linux.md)), or [run it from source](install-from-source.md).
2. **[First run](first-run.md):** download a speech-recognition model once,
   then turn on the offline lock.
3. **[Walk through a transcript](quickstart.md)** using the free synthetic demo
   recordings, so you can learn the app without touching real data.
4. Read the [guides](../guides/index.md) for the features your study needs.

## System requirements

| | Minimum | Recommended |
|---|---|---|
| Operating system | Windows 10 (64-bit), macOS 12 Monterey, a recent 64-bit Linux | Windows 11, macOS 14+ on Apple Silicon, Ubuntu 22.04+ |
| Memory | 8 GB RAM | 16 GB or more |
| Disk | 2 GB free (app + a small model) | 10 GB free (larger models, projects) |
| GPU | Not required | NVIDIA GPU with recent drivers (Windows/Linux), or any Apple Silicon Mac |
| Internet | Once, to download a model | Not needed after setup |

Speed depends mostly on the model and the GPU. As a rough guide, the
recommended *Large v3 Turbo* model transcribes an hour of audio in a few
minutes on an Apple Silicon or NVIDIA GPU, and in roughly real time or slower
on a CPU alone. See [Hardware acceleration](../guides/hardware-acceleration.md).

## Installer or source?

| | Installer (recommended) | Run from source |
|---|---|---|
| Who it's for | Most people | Developers, or institutions that build their own copies |
| Needs Python? | No, it's bundled | Python 3.10 to 3.13 |
| Opens in | Its own window | Your web browser |
| Where your data lives | Your per-user application-data folder | Inside the folder you cloned |
| Updates | Download the new installer | `git pull`, or **Settings > Updates > Update now** |
