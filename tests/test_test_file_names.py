"""Guards the test suite against duplicate test file basenames.

Sem `__init__.py` nas pastas de teste, o pytest importa dois arquivos
`test_*.py` com o mesmo nome como um único módulo e a coleta da suíte
falha com "import file mismatch".
"""

from __future__ import annotations

from pathlib import Path

import pytest


def duplicate_test_basenames(tests_root: Path) -> dict[str, list[str]]:
    """Devolve basenames repetidos de `test_*.py` com os caminhos relativos.

    A varredura desce por toda a árvore a partir de `tests_root` e ignora
    pastas de cache (`__pycache__` e pastas ocultas).
    """
    caminhos_por_nome: dict[str, list[str]] = {}
    for arquivo in sorted(tests_root.rglob("test_*.py")):
        caminho_relativo = arquivo.relative_to(tests_root)
        if any(
            parte == "__pycache__" or parte.startswith(".")
            for parte in caminho_relativo.parts[:-1]
        ):
            continue
        caminhos_por_nome.setdefault(arquivo.name, []).append(
            caminho_relativo.as_posix()
        )
    return {
        nome: caminhos
        for nome, caminhos in caminhos_por_nome.items()
        if len(caminhos) > 1
    }


@pytest.mark.unit
def test_lists_duplicated_basenames_with_every_path(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    for relative in ("a/test_exemplo.py", "b/test_exemplo.py", "a/test_outro.py"):
        arquivo = base / relative
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        arquivo.write_text("", encoding="utf-8")

    duplicados = duplicate_test_basenames(base)

    assert duplicados == {
        "test_exemplo.py": ["a/test_exemplo.py", "b/test_exemplo.py"],
    }


@pytest.mark.unit
def test_unique_basenames_produce_no_duplicate(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    for relative in ("a/test_exemplo.py", "b/test_outro.py"):
        arquivo = base / relative
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        arquivo.write_text("", encoding="utf-8")

    duplicados = duplicate_test_basenames(base)

    assert duplicados == {}


@pytest.mark.unit
def test_cache_directories_are_ignored(tmp_path: Path) -> None:
    base = tmp_path / "tests"
    original = base / "a" / "test_exemplo.py"
    original.parent.mkdir(parents=True)
    original.write_text("", encoding="utf-8")
    for cache_relative in ("a/__pycache__/test_exemplo.py", ".pytest_cache/test_exemplo.py"):
        arquivo = base / cache_relative
        arquivo.parent.mkdir(parents=True)
        arquivo.write_text("", encoding="utf-8")

    duplicados = duplicate_test_basenames(base)

    assert duplicados == {}


@pytest.mark.unit
def test_repository_test_files_have_unique_basenames(repo_root: Path) -> None:
    duplicados = duplicate_test_basenames(repo_root / "tests")
    detalhes = "; ".join(
        f"{nome}: {', '.join('tests/' + caminho for caminho in caminhos)}"
        for nome, caminhos in sorted(duplicados.items())
    )

    assert not duplicados, f"basenames repetidos de arquivo de teste: {detalhes}"
