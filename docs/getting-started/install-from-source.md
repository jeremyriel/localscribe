# Run from source

Running from source works on Windows, macOS and Linux. It opens Local Scribe
in your web browser rather than its own window.

## Requirements

- **Python 3.10, 3.11, 3.12 or 3.13.** Python 3.14 is not supported yet,
  because CTranslate2, which runs the Whisper models, has no 3.14 build. The
  launcher finds a supported Python automatically if one is installed.
- **Git** (optional; you can download a ZIP instead).
- No `ffmpeg` is needed, because media handling is built in.

## 1. Get the code

```bash
git clone https://github.com/TRAILblazer-Lab-UIC/localscribe.git
cd localscribe
```

Or use **Code > Download ZIP** on GitHub, and unzip it.

## 2. Start it

| Platform | How to start |
|---|---|
| Windows | Double-click **`run.bat`** |
| macOS | Double-click **`run.command`** |
| Linux | Run **`./run.sh`** in a terminal |

The first run creates a private Python environment in `.venv` and installs
the dependencies. That's about 250 MB and takes a few minutes. Later runs start
in seconds. Your browser opens at <http://127.0.0.1:43707>.

Running the launcher again shuts down the running copy first, so only one copy
ever runs.

## First-run permission prompts

- **macOS:** if double-clicking `run.command` is blocked, right-click it and
  choose **Open**, then **Open** again. If you downloaded a ZIP, first run
  `chmod +x run.command run.sh` in Terminal.
- **Windows:** at **"Windows protected your PC"**, click **More info** and then
  **Run anyway**.
- **Linux:** run `chmod +x run.sh` once.

## Options

```text
run.bat --no-browser        start without opening a browser
run.bat --port 43711        use a different port
run.bat --reinstall         rebuild the private Python environment
```

On macOS and Linux, use `./run.command` or `./run.sh` with the same options.
See [Command-line options](../reference/cli-options.md) for environment
variables such as `LOCALSCRIBE_PORT` and `LOCALSCRIBE_DATA_DIR`.

## Build an installer yourself

The scripts in `packaging/` are the same ones the release workflow uses:

```bash
packaging/macos/build.sh              # -> dist/macos/*.dmg
packaging/windows/build.ps1           # -> dist/windows/*.exe (needs Inno Setup)
packaging/linux/build-appimage.sh     # -> dist/linux/*.AppImage
```

**Next:** [First run and models](first-run.md)
