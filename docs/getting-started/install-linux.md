# Install on Linux

**Time:** about 5 minutes, plus a model download.
**You need:** a recent 64-bit (x86_64) distribution and an internet connection
for setup.

## 1. Download the AppImage

1. Open the [latest release](https://github.com/TRAILblazer-Lab-UIC/localscribe/releases/latest).
2. Under **Assets**, download `LocalScribe-<version>-Linux-x86_64.AppImage`.

## 2. Make it executable and run it

```bash
chmod +x LocalScribe-*-Linux-x86_64.AppImage
./LocalScribe-*-Linux-x86_64.AppImage
```

Or right-click the file in your file manager, open **Properties >
Permissions**, tick **Allow executing file as program**, then double-click it.

Some distributions need FUSE to run AppImages. On Ubuntu 22.04 and later:

```bash
sudo apt install libfuse2
```

The first launch takes a minute or two while Local Scribe prepares its private
Python environment.

## NVIDIA GPU (optional)

Local Scribe uses an NVIDIA GPU through CUDA when the driver and CUDA libraries
are available. **Settings > This machine** shows what was detected, and offers
**Install GPU support** when libraries are missing. Otherwise it uses the CPU.

## Where your data is stored

The AppImage keeps data in `$XDG_DATA_HOME/localscribe/`, which is
`~/.local/share/localscribe/` on most systems. See
[Where files live](../reference/file-locations.md).

**Next:** [First run and models](first-run.md)
