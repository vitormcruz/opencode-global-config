from pathlib import Path

import pytest


DIRECT_CONSUMERS = ("analista",)
FORMER_GRILL_ME_CONSUMERS = ("dba", "eng-software", "front", "qa", "sec")
CONTEXTUALIZATION_MARKER = "Nunca presuma que o humano conhece"


def agent_content(repo_root: Path, name: str) -> str:
    return (repo_root / "harness-conf/agents" / f"{name}.md").read_text(
        encoding="utf-8"
    )


def skill_content(repo_root: Path) -> str:
    return (
        repo_root / "harness-conf/skills/question-orchestration/SKILL.md"
    ).read_text(encoding="utf-8")


@pytest.mark.unit
def test_direct_consumers_use_question_orchestration(
    repo_root: Path,
) -> None:
    for name in DIRECT_CONSUMERS:
        content = agent_content(repo_root, name)

        assert "question-orchestration" in content
        assert "modo direto" in content.lower()
        assert "grill-me" not in content


@pytest.mark.unit
def test_analista_delegates_question_limits_to_shared_protocol(
    repo_root: Path,
) -> None:
    content = agent_content(repo_root, "analista")

    assert "máx 5 por rodada" not in content
    assert "question-orchestration" in content


@pytest.mark.unit
def test_domain_agents_no_longer_reference_grill_me(
    repo_root: Path,
) -> None:
    for name in FORMER_GRILL_ME_CONSUMERS:
        assert "grill-me" not in agent_content(repo_root, name)


@pytest.mark.unit
def test_framework_matches_question_orchestration_adoption(
    repo_root: Path,
) -> None:
    framework = (
        repo_root / "docs" / "specs" / "framework-desenvolvimento-agentico.md"
    ).read_text(encoding="utf-8")

    assert "question-orchestration" in framework
    assert "Perguntas dos agentes passam pelo `devflow`." in framework
    assert "grill-me" not in framework.lower()


@pytest.mark.unit
def test_scope_definition_workflow_references_question_orchestration(
    repo_root: Path,
) -> None:
    workflow = (repo_root / "docs/specs/workflow-definicao-escopo.md").read_text(
        encoding="utf-8"
    )

    assert "question-orchestration" in workflow


@pytest.mark.unit
def test_scope_definition_workflow_does_not_reference_curation(
    repo_root: Path,
) -> None:
    workflow = (
        repo_root / "docs" / "specs" / "workflow-definicao-escopo.md"
    ).read_text(encoding="utf-8").lower()

    assert "curadoria" not in workflow
    assert "curador-produto" not in workflow


@pytest.mark.unit
def test_question_protocol_has_persisted_artifact_context_clause(
    repo_root: Path,
) -> None:
    content = " ".join(skill_content(repo_root).split())

    assert "artefato de planejamento" in content
    assert "traz o ponto de que ela depende" in content
    assert "o que é pedido e o que muda com a resposta" in content
    assert "não aparecer há mais de dez mensagens" in content
    assert "não está lendo" in content
    assert CONTEXTUALIZATION_MARKER in content
    assert "a fase atual" not in content


@pytest.mark.unit
def test_persisted_artifact_context_clause_is_single_sourced(
    repo_root: Path,
) -> None:
    agents_dir = repo_root / "harness-conf/agents"

    for agent_file in sorted(agents_dir.glob("*.md")):
        content = agent_file.read_text(encoding="utf-8")
        assert CONTEXTUALIZATION_MARKER not in content, (
            f"{agent_file.name} duplica a cláusula de contextualização "
            "que pertence à skill question-orchestration"
        )
