"""Protect existing profile locations when updating Safe Whale."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from safe_whale import storage


@pytest.mark.parametrize(
    ("platform", "relative_path"),
    [
        ("win32", "AppData/Local/matthewdeanmartin/safe-whale"),
        ("darwin", "Library/Application Support/safe-whale"),
        ("linux", ".local/share/safe-whale"),
    ],
)
def test_default_location(platform: str, relative_path: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "platform", platform)
    monkeypatch.delenv("LOCALAPPDATA", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", "relative-path")
    assert storage._default_data_dir() == Path.home() / relative_path


@pytest.mark.parametrize("platform", ["darwin", "linux", "win32"])
def test_redirected_data_location(platform: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "platform", platform)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    expected = tmp_path / "local/matthewdeanmartin" if platform == "win32" else tmp_path / "xdg"
    assert storage._default_data_dir() == expected / "safe-whale"
