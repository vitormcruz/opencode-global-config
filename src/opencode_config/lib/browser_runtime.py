"""Diretorio de bibliotecas de sistema do navegador em user-space."""

from collections.abc import MutableMapping
from pathlib import Path

from opencode_config.lib.environment import detect_environment
from opencode_config.lib.paths import resolve_user_space_paths

_LIBRARY_SUBPATH = ("chromium-deps", "usr", "lib", "x86_64-linux-gnu")


def browser_library_directory(data_dir: Path | None = None) -> Path | None:
    """Devolve o diretorio de libs do chromium provisionado, se existir.

    O reparo user-space extrai as bibliotecas de sistema do chromium
    (libnspr4, libnss3, libasound2) sem sudo; o bootstrap nao provisiona
    este diretorio (procedimento manual na secao de dependencias do
    README). Shells nao interativos nao aplicam o LD_LIBRARY_PATH do
    perfil, entao os processos que executam o navegador precisam
    injeta-lo.
    """

    if data_dir is None:
        data_dir = resolve_user_space_paths(detect_environment()).data_dir
    directory = data_dir.joinpath(*_LIBRARY_SUBPATH)
    return directory if directory.is_dir() else None


def with_browser_library_path(
    environ: MutableMapping[str, str],
    directory: Path | None = None,
) -> MutableMapping[str, str]:
    """Prefixa LD_LIBRARY_PATH com o diretorio de libs, quando existe."""

    directory = (
        directory if directory is not None else browser_library_directory()
    )
    if directory is None or not directory.is_dir():
        return environ
    existing = environ.get("LD_LIBRARY_PATH")
    if not existing:
        environ["LD_LIBRARY_PATH"] = str(directory)
        return environ
    if directory.as_posix() in existing.split(":"):
        return environ
    environ["LD_LIBRARY_PATH"] = f"{directory}:{existing}"
    return environ
