# Installation

## Requirements

- Python 3.11 or newer for the current source tree, which uses only the Python standard library at runtime.
  The [published 0.1.0 release metadata](https://pypi.org/pypi/safe-whale/0.1.0/json) specifies Python 3.10+
  and declares `platformdirs` as a dependency.
- A working Tkinter desktop environment if you want the GUI
- At least one supported container engine for container-backed runs
- Network access when building images or loading browser Python assets

Docker is the recommended runtime today. See [Host Runtimes](hosts.md) for Docker, Podman, and Browser Python setup notes.

## Install From PyPI

Install the published package with `pipx`:

```bash
pipx install safe-whale
```

Run `safe-whale` to open the desktop app, `safe-whale --help` to list terminal commands,
or `safe-whale run ruff -- --version` to print Ruff’s version from inside a container.

You can also use `pip`:

```bash
pip install safe-whale
```

`pipx` installs `safe-whale` itself into an isolated virtual environment. Tools installed by `safe-whale install` are still built into container images and exposed through generated wrapper commands.

## Install From Source

```bash
git clone https://github.com/matthewdeanmartin/safe_whale.git
cd safe_whale
python -m safe_whale
```

That opens the GUI. For CLI help from the same checkout:

```bash
python -m safe_whale --help
```

## Wrapper PATH Setup

For a standalone Bash or PowerShell launcher downloaded from the website, follow
[Install a command on PATH](usage/browser-builder.md#install-a-command-on-path).

`safe-whale install` can create wrapper commands. The wrapper directory is chosen in this order:

1. `--wrapper-dir`
1. `SAFE_WHALE_BIN_DIR`
1. The saved GUI setting
1. The platform default

The default is `%LOCALAPPDATA%\safe-whale\bin` on Windows and `~/.local/bin` on macOS/Linux.

Check whether the resolved wrapper directory is on `PATH`:

```bash
safe-whale ensurepath
```

Show the resolved storage and wrapper locations:

```bash
safe-whale environment
```

Set `SAFE_WHALE_DATA_DIR` to choose where the current source version stores profiles, generated
Dockerfiles and history. This is separate from the bin folder used for executable wrappers.
