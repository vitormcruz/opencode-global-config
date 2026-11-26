"""Valida o agente smart-planner-v2 (wrapper do devflow com delta)."""

import re
from pathlib import Path

import pytest


def smart_planner_v2_file(repo_root: Path) -> Path:
    """Retorna o arquivo do agente smart-planner-v2."""

    return repo_root / "harness-conf" / "agents" / "smart-planner-v2.md"


def devflow_file(repo_root: Path) -> Path:
    """Retorna o arquivo do agente devflow."""

    return repo_root / "harness-conf" / "agents" / "devflow.md"


def collapsed(text: str) -> str:
    """Junta quebras de linha para comparar frases do contrato."""

    return re.sub(r"\s+", " ", text)


@pytest.mark.unit
def test_smart_planner_v2_file_exists(repo_root: Path) -> None:
    assert smart_planner_v2_file(repo_root).is_file()


@pytest.mark.unit
def test_smart_planner_v2_frontmatter_has_primary_mode(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert re.search(r"^mode: primary", content, re.MULTILINE) is not None


@pytest.mark.unit
def test_smart_planner_v2_frontmatter_has_temperature(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert re.search(r"^temperature:", content, re.MULTILINE) is not None


@pytest.mark.unit
def test_smart_planner_v2_allows_question_edit_bash(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert re.search(r"question: allow", content) is not None
    assert re.search(r"edit: allow", content) is not None
    assert re.search(r"bash: allow", content) is not None


@pytest.mark.unit
def test_smart_planner_v2_denies_webfetch(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert re.search(r"webfetch: deny", content) is not None


@pytest.mark.unit
def test_smart_planner_v2_allows_websearch(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert re.search(r"websearch: allow", content) is not None


@pytest.mark.unit
def test_smart_planner_v2_task_permission_is_open_wildcard(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert re.search(r'^\s{4}"\*": allow\s*$', content, re.MULTILINE)


@pytest.mark.unit
def test_smart_planner_v2_reads_devflow_as_base_instructions(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Leia o arquivo do agente `devflow`" in normalized
    assert "siga-o integralmente" in normalized
    assert "~/.config/opencode/agents/devflow.md" in content
    assert "~/.copilot/agents/devflow.agent.md" in content


@pytest.mark.unit
def test_smart_planner_v2_delta_overrides_devflow(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "este delta vence" in normalized
    assert "PREVALACE" in content


@pytest.mark.unit
def test_smart_planner_v2_never_spawns_curador_produto(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Nunca spawne `curador-produto`" in normalized
    assert "curador-produto" in content


@pytest.mark.unit
def test_smart_planner_v2_skips_guidelines_verification(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Nunca verifique as Diretrizes e Regras de Produto" in normalized


@pytest.mark.unit
def test_smart_planner_v2_has_two_modes_by_task_nature(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Dois modos pela natureza da tarefa" in content
    assert "Modo desenvolvimento" in content
    assert "Modo genérico" in content
    assert "Siga as etapas do devflow como definidas nele" in normalized
    assert "chame os agentes como julgar melhor" in normalized
    assert "nenhuma é pulada sem registro do motivo" in normalized
    assert "ciclo mínimo de planejar, executar e revisar, sem exceção" in (
        normalized
    )
    assert "Na dúvida entre os modos, classifique como desenvolvimento" in (
        normalized
    )


@pytest.mark.unit
def test_smart_planner_v2_has_adaptive_agent_selection(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Seleção adaptativa de agentes" in content
    assert "`eng-software`" in content
    assert "`front`" in content
    assert "`dba`" in content
    assert "`sec`" in content
    assert "`qa`" in content
    assert "agente geral da plataforma" in normalized
    assert "Zero agentes é válido no modo genérico" in normalized


@pytest.mark.unit
def test_smart_planner_v2_has_minimum_cycle_plan_execute_review(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Ciclo mínimo obrigatório" not in content
    assert "ciclo mínimo de planejar, executar e revisar, sem exceção" in (
        normalized
    )
    assert "O resultado executado foi revisado contra o escopo" in content


@pytest.mark.unit
def test_smart_planner_v2_commits_its_own_checkpoints(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Commit dos checkpoints pelo próprio planner" in content
    assert "git-workflow-and-versioning" in content
    assert "Você é o committer do seu fluxo" in normalized
    assert "Nunca inclua alterações alheias da worktree" in normalized
    assert "nunca faça `git push` sem confirmação explícita" in normalized


@pytest.mark.unit
def test_smart_planner_v2_offers_scope_handoff_to_devflow(
    repo_root: Path,
) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Oferta de escopo no encerramento" in content
    assert "arquivo de escopo" in normalized
    assert "formato que o `devflow` aceita como entrada" in normalized
    assert "O humano decide; sem resposta, não gere nada" in normalized


@pytest.mark.unit
def test_smart_planner_v2_has_delta_self_check(repo_root: Path) -> None:
    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    normalized = collapsed(content)

    assert "Auto-verificação do delta" in content
    assert "Este spawn é `curador-produto`? Se sim, cancele." in normalized
    assert "O modo (desenvolvimento ou genérico) está classificado e" in (
        content
    )
    assert "Alguma etapa reduzida tem o motivo registrado?" in normalized


@pytest.mark.unit
def test_smart_planner_v2_uses_accented_portuguese(repo_root: Path) -> None:
    assert "PT-BR" in smart_planner_v2_file(repo_root).read_text(
        encoding="utf-8"
    )


@pytest.mark.unit
def test_smart_planner_v2_does_not_reference_simple_workflow(
    repo_root: Path,
) -> None:
    """O v2 deriva do devflow, não do workflow agêntico simples."""

    content = smart_planner_v2_file(repo_root).read_text(encoding="utf-8")
    assert "workflow-agentico-simples" not in content
    assert "workflow agêntico simples" not in collapsed(content).lower()


@pytest.mark.unit
def test_smart_planner_v2_coexists_with_v1(repo_root: Path) -> None:
    """Coexistência durante a validação: v1 e v2 presentes."""

    agents_dir = repo_root / "harness-conf" / "agents"
    assert (agents_dir / "smart-planner.md").is_file()
    assert (agents_dir / "smart-planner-v2.md").is_file()


@pytest.mark.unit
def test_devflow_does_not_reference_smart_planner_v2(repo_root: Path) -> None:
    """O devflow permanece agnóstico do v2 (handoff por artefato)."""

    content = devflow_file(repo_root).read_text(encoding="utf-8")
    assert "smart-planner-v2" not in content
