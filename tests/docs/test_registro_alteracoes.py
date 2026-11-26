from pathlib import Path

import pytest


def _read_spec(repo_root: Path) -> str:
    return (repo_root / "docs" / "README.md").read_text(encoding="utf-8")


@pytest.mark.unit
def test_spec_table_declares_change_record_element(repo_root: Path) -> None:
    content = _read_spec(repo_root)
    table = content.split("### Elementos de Especificação", 1)[1].split(
        "#### Regras de Documentação", 1
    )[0]

    assert (
        "| Registro de Alterações | Markdown curto por ciclo + índice "
        "| curador-produto | docs/changes/ |" in table
    )


@pytest.mark.unit
def test_documentation_rules_declare_change_record_section(
    repo_root: Path,
) -> None:
    content = _read_spec(repo_root)
    section = content.split("###### Registro de Alterações", 1)[1]

    for phrase in (
        "registro histórico do ciclo",
        "pelo menos uma pessoa",
        "`docs/changes/`",
        "não é editado",
        "finalização autorizada",
        "atualiza ou cria o índice",
    ):
        assert phrase in section


@pytest.mark.unit
def test_specification_index_points_to_change_records(repo_root: Path) -> None:
    content = _read_spec(repo_root)
    index = content.split("## Índice dos Documentos de Especificação", 1)[
        1
    ].split("### Definição de Escopo", 1)[0]

    assert "[Registro de Alterações](changes/README.md)" in index
    assert "`docs/changes/`" in index
    # Regras de Produto não tem documento persistente e não integra o índice
    # (decisão humana de 2026-10-26).
    assert "Regras de Produto" not in index


@pytest.mark.unit
def test_change_record_index_file_exists(repo_root: Path) -> None:
    assert (repo_root / "docs" / "changes" / "README.md").is_file()
