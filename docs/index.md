# safe-whale

`safe-whale` runs Python command-line tools in hardened container images and can install wrapper commands for repeated use. It is intentionally close to `pipx` in vocabulary, but the isolation boundary is a container image instead of a Python virtual environment.

For a first run, use the [browser builder guide](usage/browser-builder.md). It walks through linting one
line with Ruff in Bash or PowerShell and installing a self-contained launcher on PATH.

For saved profiles, run history, and managed wrappers, [install the Python app](installation.md).
Run `safe-whale` to open the desktop app or `safe-whale --help` for terminal commands.

## First run in the desktop app

Open **Catalog**, select Ruff, and set its arguments to `--version`. **Show Dockerfile** previews
what will be built. For Ruff, **Sample Run** builds the image and shows the output. For full-screen terminal tools,
use **Run in Terminal**.

[![Safe Whale’s Tkinter Catalog with Ruff selected, its container settings, and the generated Dockerfile in the output panel.](assets/tkinter-catalog.png)](assets/tkinter-catalog.png)

Choose **Save as Profile** to reuse the settings. **Profiles** can reopen a saved configuration
in the catalog. **Launchers** lets you choose a wrapper directory and install the selected profile.
**Activity** shows run history, and **Cleanup** lists tracked assets.

## Current Feature Set

- Tkinter UI for catalog discovery, saved profiles, launch wrappers, history, cleanup, and browser Python experiments.
- CLI commands for one-shot runs, installs, rebuilds, listing, uninstalling, cleanup, environment diagnostics, and wrapper PATH guidance.
- Dockerfile generation with deterministic image tags.
- Runtime hardening for read-only roots, non-root execution, no-new-privileges, dropped capabilities, process, CPU, and memory limits, optional network blocking, and optional bind mounts.
- Entry-point discovery that installs one wrapper per `console_scripts` / `gui_scripts` command, pipx-style.
- `.cmd` plus `.ps1` wrappers on Windows and POSIX shell wrappers elsewhere.
- Local profile, history, generated Dockerfile, and managed-asset storage under the safe-whale data directory.
- Browser-hosted PyScript and Pyodide scaffolds for browser-compatible Python experiments.

## Status

Docker is the most exercised container path. The Python app also detects Podman, nerdctl, and Finch.
The standalone builder lets you choose an engine manually.

Browser Python is experimental and separate from the container workflow. It can run browser-compatible Python and pure-Python packages, but it is not a general replacement for container-backed PyPI CLI tools.

## Start Here

- [Installation](installation.md)
- [CLI usage](usage/cli.md)
- [pipx compatibility](usage/pipx-compatibility.md)
- [Host runtime setup](hosts.md)
- [Prior art](PRIOR_ART.md)
