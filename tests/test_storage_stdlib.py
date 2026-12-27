"""The data folder must be the same with and without platformdirs."""

from __future__ import annotations

import sys

import pytest

from safe_whale import storage


def test_same_folder_without_platformdirs(monkeypatch: pytest.MonkeyPatch) -> None:
    with_package = storage._default_data_dir()
    monkeypatch.setitem(sys.modules, "platformdirs", None)
    assert storage._default_data_dir() == with_package
