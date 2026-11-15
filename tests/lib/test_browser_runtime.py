"""Injecao do LD_LIBRARY_PATH do navegador user-space nos processos."""

from pathlib import Path

import pytest

from opencode_config.lib.browser_runtime import (
    browser_library_directory,
    with_browser_library_path,
)


def make_library_directory(tmp_path: Path) -> Path:
    directory = tmp_path / "chromium-deps" / "usr" / "lib" / "x86_64-linux-gnu"
    directory.mkdir(parents=True)
    return directory


@pytest.mark.unit
def test_browser_library_directory_is_none_without_provision(tmp_path: Path) -> None:
    assert browser_library_directory(tmp_path) is None


@pytest.mark.unit
def test_browser_library_directory_is_provisioned_subpath(tmp_path: Path) -> None:
    directory = make_library_directory(tmp_path)

    assert browser_library_directory(tmp_path) == directory


@pytest.mark.unit
def test_with_browser_library_path_sets_ld_library_path(tmp_path: Path) -> None:
    directory = make_library_directory(tmp_path)
    environ: dict[str, str] = {"PATH": "/usr/bin"}

    with_browser_library_path(environ, directory)

    assert environ["LD_LIBRARY_PATH"] == str(directory)


@pytest.mark.unit
def test_with_browser_library_path_keeps_existing_entries(tmp_path: Path) -> None:
    directory = make_library_directory(tmp_path)
    environ: dict[str, str] = {"LD_LIBRARY_PATH": "/opt/libs"}

    with_browser_library_path(environ, directory)

    assert environ["LD_LIBRARY_PATH"] == f"{directory}:/opt/libs"


@pytest.mark.unit
def test_with_browser_library_path_is_idempotent(tmp_path: Path) -> None:
    directory = make_library_directory(tmp_path)
    environ: dict[str, str] = {}

    with_browser_library_path(environ, directory)
    with_browser_library_path(environ, directory)

    assert environ["LD_LIBRARY_PATH"] == str(directory)


@pytest.mark.unit
def test_with_browser_library_path_without_provision_keeps_environ(
    tmp_path: Path,
) -> None:
    environ: dict[str, str] = {"PATH": "/usr/bin"}

    with_browser_library_path(environ, tmp_path / "chromium-deps-ausente")

    assert "LD_LIBRARY_PATH" not in environ
