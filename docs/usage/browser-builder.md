# Run a tool from the browser builder

The [Safe Whale builder](https://matthewdeanmartin.github.io/safe_whale/demo/) generates files in your
browser. You need a local container engine to run them. Docker is the tested default.
You can use this workflow without installing Safe Whale or Python.
From a source checkout, open `homepage/demo/index.html` to use the builder from that revision.

## Try Ruff

Choose **ruff** and select your shell under **Your files**. Download the two files into the same folder,
keep their filenames, start Docker, and open a terminal in that folder.

| Shell | Files | Print Ruff’s version |
| --- | --- | --- |
| Bash (including Git Bash on Windows) | `Dockerfile` and `run.sh` | `sh run.sh` |
| PowerShell | `Dockerfile` and `run.ps1` | `.\run.ps1` |

The script asks the engine to build the image, then runs Ruff inside it. The first build usually
downloads the base image and the package. Later builds can reuse the engine’s cache.
Arguments passed to the script replace the default `--version` argument.

To lint one line in Bash:

```bash
printf 'import os\n' | sh run.sh check --no-cache -
```

In PowerShell:

```powershell
'import os' | .\run.ps1 check --no-cache -
```

Ruff should report **F401** and exit with status **1** because the import is unused.
Ruff receives the line through standard input. This example shares no host directory.

## Install a command on PATH

1. Choose the tool and shell, then open **Install on PATH**. Download the named launcher.
   This single file embeds the Dockerfile and the settings currently shown in the builder.
2. Review the file. From your downloads folder, run the displayed installation commands.
   The first line selects the destination, initially `.local/bin` under your home directory.
   You can substitute an existing folder on your PATH. Reinstalling replaces the same-named launcher there.
3. If needed, run the displayed PATH command in that shell. For future sessions, add the bin folder
   to your user PATH on Windows, or put the bin assignment and PATH setting in your shell profile.
4. From another directory, run `safe-ruff --version` in Bash or `safe-ruff.ps1 --version` in PowerShell.

The browser launcher is independent of Python CLI profiles. To change its settings, generate and
install it again. To uninstall, delete the named launcher from the bin folder. Its image can remain in
the engine cache.

## Package and runtime settings

Select **Custom package…** for another PyPI tool. Supply its package name and the executable it installs
(for example, `httpie` installs `http`). Add any default arguments one per line. Debian packages are
installed while building the image.

Runtime networking starts disabled. Enable **Allow network while running** for tools that need to
contact a service. The tool runs as UID 10001 with a read-only root filesystem, temporary scratch space,
dropped capabilities, and limits on CPU, memory, and processes. To read project files, set **Share a
host directory** to an absolute path. That directory becomes the read-only working directory `/work`.
For piped input choose **Read from stdin** (already selected for Ruff).

## If it doesn’t start

- **Dockerfile missing:** Check that both files are together and the filename is exactly `Dockerfile`.
- **Engine unavailable:** Start your selected engine. For Docker, run `docker info` in the same terminal.
- **PowerShell blocks the download:** Under RemoteSigned on Windows, review the script, then run
  `Unblock-File -LiteralPath .\run.ps1` for that file. The PATH installation instructions do this for the installed launcher.
- **Installed command missing:** Check `command -v safe-ruff` in Bash or `Get-Command safe-ruff.ps1` in
  PowerShell. The selected bin folder must be on that shell’s PATH.
