"""Guards for executable skill paths documented in AGENTS.md."""

from __future__ import annotations

import re
from pathlib import Path

import pytest


@pytest.mark.unit
def test_agents_md_skill_paths_reference_existing_skills(repo_root: Path) -> None:
    """Every concrete skills/<name> path in AGENTS.md must resolve locally."""

    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")
    skill_names = sorted(set(re.findall(r"skills/([a-z0-9][a-z0-9-]*)", agents)))

    for skill_name in skill_names:
        skill_file = repo_root / "harness-conf" / "skills" / skill_name / "SKILL.md"
        assert skill_file.is_file(), (
            f"AGENTS.md referencia skills/{skill_name}, "
            f"mas {skill_file} nao existe"
        )


@pytest.mark.unit
def test_agents_references_product_guidelines(repo_root: Path) -> None:
    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")

    assert "[`docs/README.md`](docs/README.md)" in agents
    assert (repo_root / "docs" / "README.md").is_file()


@pytest.mark.unit
def test_agents_md_lists_templates_and_references_for_opencode(
    repo_root: Path,
) -> None:
    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")
    configuration = agents.split("## Configuração Global dos Harnesses", 1)[1]
    guidelines = agents.split("## Diretrizes e Regras de Produto", 1)[1]

    assert "harness-conf/templates/" in guidelines
    assert "agents/" + "default-artifacts" not in agents
    assert "`templates`" in configuration
    assert "`references`" in configuration


@pytest.mark.unit
def test_agents_references_specialty_tests_without_copying_spec(
    repo_root: Path,
) -> None:
    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")

    assert "### Testes de Validação de Produto" in agents
    assert (
        "[`docs/specs/testes/testes-validacao-produto.md`]"
        "(docs/specs/testes/testes-validacao-produto.md)"
    ) in agents
    assert "| Especialidade | Script |" not in agents
    assert "testes-produto/backend" not in agents
    assert "testes-produto/seguranca" not in agents
    assert (
        repo_root / "docs" / "specs" / "testes" / "testes-validacao-produto.md"
    ).is_file()
    assert "### Instruções por Agente" in agents
    assert "AGENTS.base.md" not in agents
    assert "testes automatizados relacionados às modificações" in agents
    assert "script agregador" not in agents.lower()
    assert "etapa de Testes apenas" not in agents


@pytest.mark.unit
def test_agents_declares_unconfigured_workflow_agents(repo_root: Path) -> None:
    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")

    for agent in ("analista", "revisor-historia"):
        heading = f"#### {agent}"
        assert heading in agents
        section = agents.split(heading, 1)[1].split("\n#### ", 1)[0]
        assert "SEM INSTRUÇÕES A PEDIDO DO HUMANO" in section


@pytest.mark.unit
def test_agents_devflow_instruction_declares_effort_map(repo_root: Path) -> None:
    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")
    heading = "#### devflow"
    assert heading in agents
    section = agents.split(heading, 1)[1].split("\n#### ", 1)[0]

    assert "Níveis de esforço (effort) por fase" in section
    assert "| Fase | Agente | Esforço |" in section
    assert "`devflow` | low |" in section
    assert "`rev` | high |" in section
    assert "`curador-produto` e `eng-software` | medium |" in section
    assert "SEM INSTRUÇÕES A PEDIDO DO HUMANO" not in section


@pytest.mark.unit
def test_agents_rev_instruction_declares_pyramid_validation(
    repo_root: Path,
) -> None:
    agents = (repo_root / "AGENTS.md").read_text(encoding="utf-8")
    heading = "\n#### rev\n"
    assert heading in agents
    section = agents.split(heading, 1)[1].split("\n#### ", 1)[0]

    assert "pirâmide de testes" in section
    assert "`test-driven-development`" in section
    assert "unit ~80%, integration ~15%, E2E ~5%" in section
    assert "10 pontos percentuais" in section
    assert "reporte como achado" in section
    assert "SEM INSTRUÇÕES A PEDIDO DO HUMANO" not in section


@pytest.mark.unit
def test_specialty_tests_spec_uses_accumulated_final_execution_policy(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "docs"
        / "specs"
        / "testes"
        / "testes-validacao-produto.md"
    ).read_text(encoding="utf-8")
    item = content.split("1. **Testes da aplicação**:", 1)[1].split(
        "2. **Testes dos scripts de teste**:", 1
    )[0]
    normalized = " ".join(item.lower().split())

    assert "validam o conjunto acumulado de alterações do ciclo" in normalized
    assert "testes locais durante a construção podem orientar o trabalho" in (
        normalized
    )
    assert "mas não substituem a execução final" in normalized
    assert "somente depois de todas as construções e revisões" in normalized
    assert "retorna à construção, passa pela revisão" in normalized
    assert "depois de duas execuções finais com falha" in normalized
    assert "sempre que uma funcionalidade é desenvolvida" not in normalized
