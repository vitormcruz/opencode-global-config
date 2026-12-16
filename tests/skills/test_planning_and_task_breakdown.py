"""Valida a skill local planning-and-task-breakdown."""

from pathlib import Path

import pytest

from guards_md import require


@pytest.fixture
def skill_content(repo_root: Path) -> str:
    return (
        repo_root / "harness-conf"
        / "skills/planning-and-task-breakdown/SKILL.md"
    ).read_text(encoding="utf-8")


@pytest.mark.unit
def test_planning_skill_exists(repo_root: Path) -> None:
    assert (
        repo_root / "harness-conf"
        / "skills/planning-and-task-breakdown/SKILL.md"
    ).is_file()


@pytest.mark.unit
def test_planning_has_separacao_plano_artefato(
    skill_content: str,
) -> None:
    """Garante a seção que separa plano de artefato de
    produção."""
    assert "Separação plano" in skill_content


@pytest.mark.unit
def test_planning_separacao_proibe_identificadores(
    skill_content: str,
) -> None:
    """A regra deve citar explicitamente os identificadores
    proibidos nos artefatos de produção."""
    normalized = skill_content.lower()

    assert "códigos de decisão" in normalized
    assert "autocontido" in normalized
    assert "plano" in normalized


@pytest.mark.unit
def test_planning_checklist_menciona_identificadores(
    skill_content: str,
) -> None:
    """O checklist de verificação deve incluir item sobre
    não citar identificadores do plano."""
    assert (
        "Nenhum artefato de produção cita identificadores do plano"
        in skill_content
    )


@pytest.mark.unit
def test_planning_skill_plan_is_agent_artifact_shown_in_conversation(
    skill_content: str,
) -> None:
    """Guard do ciclo de validação de especificações (caso 3 da seção
    7.4): o plano é artefato do agente, mostrado na conversa. Movido
    do guard único pela divisão RC-03/P9."""
    content = " ".join(skill_content.split())

    require(
        content,
        (
            "O humano não lê o plano; no máximo lê as especificações"
            " produzidas no ciclo",
            "sempre prefira que o texto, trecho ou diagrama que o"
            " humano precisa julgar seja mostrado na conversa",
            "Em fluxo orquestrado, entregue o material pronto no"
            " retorno, e quem apresenta na conversa é o agente que"
            " conversa com o humano; em sessão direta, apresente-o na"
            " conversa",
            "referência ao arquivo onde ele vive para leitura opcional",
            "Nunca peça ao humano que abra o plano para decidir algo",
            "`question-orchestration`",
        ),
        "planning-and-task-breakdown/SKILL.md",
    )


@pytest.mark.unit
def test_lines_respect_120_columns(skill_content: str) -> None:
    long_lines = [
        f"{number}: {line}"
        for number, line in enumerate(skill_content.splitlines(), start=1)
        if len(line) > 120
    ]
    assert long_lines == [], "linhas acima de 120 colunas:\n" + "\n".join(
        long_lines
    )
