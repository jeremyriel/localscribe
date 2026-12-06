# Command-line options

These apply when running from source with `run.bat`, `run.command` or
`run.sh` (all call `bootstrap.py`).

| Option | Effect |
|---|---|
| `--no-browser` | Start without opening a browser tab |
| `--port 43711` | Use a different port (default **43707**) |
| `--reinstall` | Rebuild the private Python environment. Use it if something seems wrongly installed |
| `--desktop` | Open in a desktop window instead of a browser (used by the installers) |

## Environment variables

| Variable | Effect |
|---|---|
| `LOCALSCRIBE_PORT` | Port to listen on (same as `--port`) |
| `LOCALSCRIBE_DATA_DIR` | Where projects, models, logs and settings are stored. The installers set this to the per-user data folder |

Examples:

```bash
# macOS / Linux: a separate data folder for training sessions, on another port
LOCALSCRIBE_DATA_DIR=~/LocalScribeTraining ./run.sh --port 43711

# Windows (Command Prompt)
set LOCALSCRIBE_PORT=43711 && run.bat
```

## Network and port behaviour

- Local Scribe listens on **127.0.0.1 only** (loopback). Other computers on
  your network can't connect to it.
- If the port is held by another program, Local Scribe **refuses to start**
  rather than moving to a different port. Stop the other program or choose
  `--port`.
- Running the launcher again shuts down the running copy first.
