# Install on Windows

**Time:** about 5 minutes, plus a model download.
**You need:** Windows 10 or 11 (64-bit) and an internet connection for setup.

## 1. Download the installer

1. Open the [latest release](https://github.com/TRAILblazer-Lab-UIC/localscribe/releases/latest).
2. Under **Assets**, download `LocalScribe-<version>-Windows-x86_64.exe`.

## 2. Run the installer

1. Double-click the downloaded `.exe`.
2. Windows may show **"Windows protected your PC"**. The installer is safe but
   not yet code-signed, so SmartScreen doesn't recognise it. Click
   **More info**, then **Run anyway**.
3. Follow the installer. Tick **Create a desktop shortcut** if you want one.
4. Finish the installer, and Local Scribe opens in its own window.

!!! info "Why isn't it signed?"
    Code signing needs a paid, identity-verified certificate that hasn't been
    set up yet. The installer is built by the project's public GitHub Actions
    workflow from the source you can read. See the
    [distribution record](../design-records/distribution-feasibility.md).

## 3. The first launch

The first launch takes a minute or two while Local Scribe prepares its private
Python environment. Later launches take seconds.

Antivirus software may notice packages being installed on the first run. This
is expected.

## 4. NVIDIA GPU (optional)

If your PC has an NVIDIA GPU, Local Scribe uses it automatically once two CUDA
libraries are present:

1. Open **Settings**. The **This machine** card shows what was detected.
2. If it reports that cuBLAS or cuDNN is missing, click **Install GPU support**
   (about 700 MB), then restart Local Scribe.
3. You need NVIDIA driver 527 or newer.

Without these, Local Scribe simply uses the CPU.

## Where your data is stored

The installed app keeps projects, models, settings and logs in
`%LOCALAPPDATA%\Local Scribe\`, so they survive updates and reinstalls.
See [Where files live](../reference/file-locations.md).

## Uninstall

Use **Settings > Apps > Installed apps > Local Scribe > Uninstall**.
Uninstalling does **not** delete `%LOCALAPPDATA%\Local Scribe\`. Delete that
folder yourself if you also want to remove your projects and models, after
backing up anything you need.

**Next:** [First run and models](first-run.md)
