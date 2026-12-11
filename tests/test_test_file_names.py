"""Guarda contra basenames repetidos de arquivos de teste.

Sem `__init__.py` nas pastas de teste, o pytest importa dois arquivos
`test_*.py` com o mesmo nome como um único módulo e a coleta da suíte
falha com "import file mismatch".
"""

from __future__ import annotations

from pathlib import Path

import pytest


def duplicate_test_basenames(tests_root: Path) -> dict[str, list[str]]:
    """Devolve basenames repetidos de `test_*.py` com os caminhos relativos.

    A varredura desce por toda a árvore a partir de `tests_root`,
    considera somente arquivos regulares e ignora pastas de cache
    (`__pycache__` e pastas ocultas).
    """
    paths_by_name: dict[str, list[str]] = {}
    for path in sorted(tests_root.rglob("test_*.py")):
        relative_path = path.relative_to(tests_root)
        if any(
            part == "__pycache__" or part.startswith(".")
            for part in relative_path.parts[:-1]
        ):
            continue
        if not path.is_file():
            continue
        paths_by_name.setdefault(path.name, []).append(relative_path.as_posix())
    return {name: paths for name, paths in paths_by_name.items() if len(paths) > 1}


def _duplicates_message(duplicates: dict[str, list[str]], path_prefix: str) -> str:
    """Formata a mensagem de falha com cada basename e todos os caminhos."""
    details = "; ".join(
        f"{name}: {', '.join(path_prefix + path for path in paths)}"
        for name, paths in sorted(duplicates.items())
    )
    return f"basenames repetidos de arquivo de teste: {details}"


@pytest.mark.unit
def test_lists_duplicated_basenames_with_every_path(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    for relative in ("a/test_exemplo.py", "b/test_exemplo.py", "a/test_outro.py"):
        file = base / relative
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("", encoding="utf-8")

    duplicates = duplicate_test_basenames(base)

    assert duplicates == {
        "test_exemplo.py": ["a/test_exemplo.py", "b/test_exemplo.py"],
    }


@pytest.mark.unit
def test_unique_basenames_produce_no_duplicate(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    for relative in ("a/test_exemplo.py", "b/test_outro.py"):
        file = base / relative
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("", encoding="utf-8")

    duplicates = duplicate_test_basenames(base)

    assert duplicates == {}


@pytest.mark.unit
def test_cache_directories_are_ignored(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    original = base / "a" / "test_exemplo.py"
    original.parent.mkdir(parents=True)
    original.write_text("", encoding="utf-8")
    cache_paths = ("a/__pycache__/test_exemplo.py", ".pytest_cache/test_exemplo.py")
    for cache_relative in cache_paths:
        file = base / cache_relative
        file.parent.mkdir(parents=True)
        file.write_text("", encoding="utf-8")

    duplicates = duplicate_test_basenames(base)

    assert duplicates == {}


@pytest.mark.unit
def test_directory_named_like_test_file_is_ignored(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    directory = base / "a" / "test_x.py"
    directory.mkdir(parents=True)
    regular_file = base / "b" / "test_x.py"
    regular_file.parent.mkdir(parents=True)
    regular_file.write_text("", encoding="utf-8")

    duplicates = duplicate_test_basenames(base)

    # O diretório com nome de arquivo de teste sai da contagem; o arquivo
    # regular que sobra é único e não forma duplicata.
    assert duplicates == {}


@pytest.mark.unit
def test_failure_message_lists_basename_and_every_path(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    for relative in ("a/test_x.py", "b/test_x.py"):
        file = base / relative
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("", encoding="utf-8")

    duplicates = duplicate_test_basenames(base)
    message = _duplicates_message(duplicates, path_prefix="tests/")

    assert "test_x.py" in message
    assert "tests/a/test_x.py" in message
    assert "tests/b/test_x.py" in message


@pytest.mark.unit
def test_repository_test_files_have_unique_basenames(repo_root: Path) -> None:
    duplicates = duplicate_test_basenames(repo_root / "tests")

    assert not duplicates, _duplicates_message(duplicates, path_prefix="tests/")
