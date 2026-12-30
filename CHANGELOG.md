# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- The browser builder generates Bash and PowerShell runners. Its **Install on PATH** option downloads a
  self-contained launcher for a user-selected bin folder, such as `safe-ruff` or `safe-ruff.ps1`.
- Python 3.15 support.
- Release checks install the built wheel in a fresh environment and exercise both CLI launchers.
  A browser check downloads both generated files and uses them to lint Python input with Docker.

### Changed
- Safe Whale now requires Python 3.11 or newer and has zero third-party Python runtime dependencies.
  Profiles and history use the existing per-user data directories.
- The browser builder previews and downloads a matching `Dockerfile` and shell script. Packages install during
  the image build. Runtime networking starts disabled, and advanced settings are collapsed initially.
- The Ruff example is visible alongside the generated files. CLI help and the installation guide now explain
  that running `safe-whale` without arguments opens the desktop app.

### Fixed
- The browser downloads the extensionless `Dockerfile` under the name expected by `run.sh` on Windows.
- The Python app honors `SAFE_WHALE_DATA_DIR` for profile and history storage.

## [0.1.0] - 2026-05-31
### Added
- Initial release of `safe_whale`: run Python CLI tools safely in Docker containers, as easy as pipx.
