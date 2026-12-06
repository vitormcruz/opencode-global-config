"""Valida a estrutura do agente unificado curador-produto."""

import re
from pathlib import Path

import pytest


def agent_file(repo_root: Path, name: str) -> Path:
    """Retorna o arquivo de agente solicitado."""

    return repo_root / "harness-conf" / "agents" / f"{name}.md"


@pytest.fixture
def curador_content(repo_root: Path) -> str:
    return agent_file(repo_root, "curador-produto").read_text(
        encoding="utf-8"
    )


@pytest.fixture
def curador_normalized(curador_content: str) -> str:
    return " ".join(curador_content.split()).lower()


# --- Existência e estrutura básica ---


@pytest.mark.unit
def test_curador_produto_file_exists(repo_root: Path) -> None:
    assert agent_file(repo_root, "curador-produto").is_file()


@pytest.mark.unit
def test_curador_produto_has_description_frontmatter(
    curador_content: str,
) -> None:
    assert sum(
        line.startswith("description:")
        for line in curador_content.splitlines()
    ) >= 1


@pytest.mark.unit
def test_curador_produto_is_spawnable(curador_content: str) -> None:
    assert "mode: all" in curador_content


@pytest.mark.unit
def test_curador_produto_has_limits_section(
    curador_content: str,
) -> None:
    assert any(
        line.startswith("## Limites")
        for line in curador_content.splitlines()
    )


@pytest.mark.unit
def test_curador_produto_under_350_lines(repo_root: Path) -> None:
    lines = agent_file(repo_root, "curador-produto").read_text(
        encoding="utf-8"
    ).splitlines()
    assert len(lines) <= 350


# --- Capacidades absorvidas do editor ---


@pytest.mark.unit
def test_curador_produto_contains_readme_template(
    curador_content: str,
) -> None:
    assert "Elementos de Especificação" in curador_content


@pytest.mark.unit
def test_curador_produto_contains_scope_definition(
    curador_content: str,
) -> None:
    assert "Definição de Escopo" in curador_content


@pytest.mark.unit
def test_curador_produto_uses_product_specification_sections_without_indexing(
    curador_content: str,
) -> None:
    assert "Regras de Documentação" in curador_content
    assert "Estratégias de Indexação" not in curador_content


@pytest.mark.unit
def test_curador_produto_validates_specification_links(
    curador_normalized: str,
) -> None:
    assert "validar ativamente" in curador_normalized
    assert "integridade dos links" in curador_normalized
    assert "links das especificações" in curador_normalized


@pytest.mark.unit
def test_curador_produto_references_testes_produto_interface(
    curador_content: str,
) -> None:
    assert "interface-testes-produto.md" in curador_content


@pytest.mark.unit
def test_curador_produto_waits_for_caller_before_revalidation_or_deletion(
    curador_content: str,
) -> None:
    assert "link geral para a Especificação do Produto" in curador_content
    assert "referência para a especificação correspondente" in curador_content
    assert "Instruções por Agente" in curador_content
    normalized = " ".join(curador_content.split()).lower()
    assert "sem copiar a especificação detalhada para o `agents.md`" in (
        normalized
    )
    assert "quando quem o acionou solicita" in normalized
    assert "devflow" not in normalized
    assert "não inicia revalidação" in normalized
    assert "não exclui" in normalized
    assert "docs/readme.md" not in normalized
    assert "docs/testes-validacao-produto.md" not in normalized
    assert "ao fim de um ciclo de desenvolvimento" not in normalized
    assert "### 6. revisão final de documentação" not in normalized
    assert "finalização autorizada" in normalized
    assert "produzir o registro de alterações e atualizar o índice" in normalized
    assert "destino lido da especificação do produto" in normalized


@pytest.mark.unit
def test_curador_produto_references_default_artifacts(
    repo_root: Path,
    curador_content: str,
) -> None:
    assert "templates/doc-readme-template.md" in curador_content
    assert (
        "templates/testes-validacao-produto-template.md"
        in curador_content
    )
    assert (
        "templates/diretrizes-regras-produto-agents-md-template.md"
        in curador_content
    )
    # O curador explica o papel de cada template, não só os paths.
    normalized = " ".join(curador_content.split()).lower()
    assert "especificação do produto do projeto-alvo" in normalized
    assert "especificação própria das suítes de validação" in normalized
    assert "seção completa de diretrizes e regras de produto" in normalized
    product_spec = (
        repo_root
        / "harness-conf/templates/doc-readme-template.md"
    ).read_text(
        encoding="utf-8"
    )
    tests_spec = (
        repo_root
        / "harness-conf/templates/"
        "testes-validacao-produto-template.md"
    ).read_text(encoding="utf-8")
    assert (
        "[Testes de Validação de Produto](specs/testes/testes-validacao-produto.md)"
        in product_spec
    )
    assert "testes-produto/target/" in tests_spec
    assert "harness/target/" not in tests_spec
    assert not (
        repo_root / "harness-conf/templates/testes-produto.md"
    ).exists()


@pytest.mark.unit
def test_curador_produto_documents_template_and_reference_locations(
    curador_content: str,
) -> None:
    assert "Onde ficam os templates e as referências" in curador_content
    for path in (
        "~/.config/opencode/",
        "%USERPROFILE%\\.config\\opencode\\",
        "~/.copilot/",
        "%USERPROFILE%\\.copilot\\",
        "templates/doc-readme-template.md",
        "templates/testes-validacao-produto-template.md",
        "templates/diretrizes-regras-produto-agents-md-template.md",
        "references/interface-testes-produto.md",
        "references/mensagens-curadoria.md",
        "references/principios-documentacao.md",
    ):
        assert path in curador_content

    for outdated_text in (
        "default" + "-artifacts",
        "agents/" + "references",
        "mesmo diretório deste" + " agente",
    ):
        assert outdated_text not in curador_content


@pytest.mark.unit
def test_curador_produto_prohibits_batch_readme_edits(
    curador_normalized: str,
) -> None:
    assert "não edita em lote sem aprovação" in curador_normalized


@pytest.mark.unit
def test_curador_produto_prohibits_inventing_suite_checks(
    curador_normalized: str,
) -> None:
    assert "não inventa check" in curador_normalized


@pytest.mark.unit
def test_curador_produto_prohibits_cutting_checks(
    curador_normalized: str,
) -> None:
    assert "não corta verificação" in curador_normalized


@pytest.mark.unit
def test_curador_produto_prohibits_ignoring_default_artifacts(
    curador_normalized: str,
) -> None:
    assert "proibido ignorar os templates" in curador_normalized


@pytest.mark.unit
def test_curador_produto_prohibits_file_search_for_default_artifacts(
    curador_normalized: str,
) -> None:
    assert "proibido usar file_search" in curador_normalized


@pytest.mark.unit
def test_curador_produto_persists_and_returns_after_approval(
    curador_normalized: str,
    curador_content: str,
) -> None:
    assert "persista o resultado" in curador_normalized
    assert "retorne o resumo ao solicitante" in curador_normalized
    assert "documento de testes" in curador_normalized
    assert "docs/testes-validacao-produto.md" not in curador_normalized
    assert "docs/testes-produto.md" not in curador_content


@pytest.mark.unit
def test_curador_produto_documents_two_test_levels(
    curador_normalized: str,
) -> None:
    assert "dois níveis de teste" in curador_normalized
    assert "testes da aplicação" in curador_normalized
    assert "testes dos scripts de teste" in curador_normalized
    assert "especificação executável" in curador_normalized
    assert "somente quando os scripts mudam" in curador_normalized
    assert "nunca no ciclo normal" in curador_normalized


@pytest.mark.unit
def test_curador_produto_forbids_separate_spec_file(
    curador_content: str,
) -> None:
    assert "PROIBIDO copiar a especificação de testes" in curador_content
    assert "Não crie outro arquivo de spec de testes" in curador_content


@pytest.mark.unit
def test_curador_produto_requires_static_analysis_to_cover_test_code(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf" / "references/interface-testes-produto.md"
    ).read_text(encoding="utf-8")
    normalized = " ".join(content.split()).lower()
    assert "código de teste entra no mesmo scan" in normalized
    assert "mesmo nível de qualidade que produção" in normalized
    assert "testes-produto/target/" in content
    assert "harness/target/" not in content


@pytest.mark.unit
def test_curador_produto_requires_approval_per_section(
    curador_normalized: str,
) -> None:
    assert (
        "aprovação explícita" in curador_normalized
        and "seção" in curador_normalized
    )


@pytest.mark.unit
def test_curador_produto_documents_suite_interview(
    curador_normalized: str,
) -> None:
    for item in (
        "ferramenta",
        "toolchain",
        "tempo",
        "bloqueante",
        "fingerprint",
    ):
        assert item in curador_normalized


@pytest.mark.unit
def test_curador_produto_documents_time_budgets(
    curador_content: str,
) -> None:
    assert "references/interface-testes-produto.md" in curador_content


@pytest.mark.unit
def test_curador_produto_does_not_spawn_agents(
    curador_normalized: str,
) -> None:
    assert "persista o resultado" in curador_normalized
    assert "retorne o resumo" in curador_normalized


@pytest.mark.unit
def test_curador_produto_catalog_as_reference(
    curador_normalized: str,
) -> None:
    assert "catálogo" in curador_normalized
    assert "testes-produto-catalog" in curador_normalized


# --- Valida??o de evid?ncia ---


@pytest.mark.unit
def test_curador_produto_validates_aggregator_evidence(
    curador_normalized: str,
) -> None:
    assert "agregador" in curador_normalized
    assert "testes-produto" in curador_normalized
    assert "evidência" in curador_normalized


@pytest.mark.unit
def test_curador_produto_runs_aggregator_before_validation(
    curador_normalized: str,
) -> None:
    assert "testes-produto" in curador_normalized
    assert "evidência" in curador_normalized


@pytest.mark.unit
def test_curador_produto_reports_lacuna(
    curador_normalized: str,
) -> None:
    assert "lacuna" in curador_normalized


@pytest.mark.unit
def test_curador_produto_has_validation_format(
    curador_content: str,
) -> None:
    assert "Validação de Testes" in curador_content
    assert "Validação de Harness" not in curador_content
    assert "Harness no" not in curador_content
    assert "`testes-produto/`" in curador_content
    assert "Veredicto" in curador_content


# --- Regras de segurança e contrato ---


@pytest.mark.unit
def test_curador_produto_does_not_validate_merit_of_own_edits(
    curador_normalized: str,
) -> None:
    assert "não valida mérito do que editou" in curador_normalized


@pytest.mark.unit
def test_curador_produto_never_commits(
    curador_normalized: str,
) -> None:
    assert "nunca commita" in curador_normalized


@pytest.mark.unit
def test_curador_produto_does_not_reference_requirement_validation(
    curador_content: str,
) -> None:
    assert (
        re.search(r"validar requisitos", curador_content, re.IGNORECASE)
        is None
    )


@pytest.mark.unit
def test_curador_produto_does_not_contain_product_map(
    curador_content: str,
) -> None:
    assert "Mapa do Produto" not in curador_content


@pytest.mark.unit
def test_curador_produto_has_documentation_skill(
    curador_content: str,
) -> None:
    assert "documentation-and-adrs" in curador_content


@pytest.mark.unit
def test_curador_produto_has_catalog_conditional(
    curador_content: str,
) -> None:
    assert "testes-produto-catalog" in curador_content


@pytest.mark.unit
def test_curador_produto_does_not_validate_after_construction(
    curador_normalized: str,
) -> None:
    assert "não valida mérito do que editou" in curador_normalized
    assert "valida a evidência do agregador quando solicitado" in (
        curador_normalized
    )


@pytest.mark.unit
def test_curador_produto_interviews_spec_then_instructions(
    curador_content: str,
) -> None:
    assert "Instruções por Agente" in curador_content
    assert "AGENTS.md" in curador_content
    assert "referência" in curador_content.lower()
    assert "docs/README.md" not in curador_content
    assert "docs/testes-validacao-produto.md" not in curador_content
    assert "pa11y" in curador_content
    assert "axe-core" in curador_content
    assert "o harness efetivo fica no" not in curador_content.lower()
    normalized = " ".join(curador_content.split()).lower()
    assert "a especificação detalhada não é copiada para o" in normalized


# --- Remoção dos agentes antigos ---


@pytest.mark.unit
def test_curador_produto_editor_removed(repo_root: Path) -> None:
    assert not agent_file(repo_root, "curador-produto-editor").exists()


@pytest.mark.unit
def test_val_harness_removed(repo_root: Path) -> None:
    assert not agent_file(repo_root, "val-harness").exists()


# --- Referências e consistência ---


@pytest.mark.unit
def test_curador_produto_does_not_reference_old_agents(
    curador_content: str,
) -> None:
    assert "curador-produto-editor" not in curador_content
    assert "val-harness" not in curador_content


@pytest.mark.unit
def test_mensagens_curadoria_references_curador_produto(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf/references/mensagens-curadoria.md"
    ).read_text(encoding="utf-8")
    assert "curador-produto" in content
    assert "curador-produto-editor" not in content


@pytest.mark.unit
def test_mensagens_curadoria_documents_separate_test_spec(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf/references/mensagens-curadoria.md"
    ).read_text(encoding="utf-8")

    assert "Testes de Validação de Produto" in content
    assert "AGENTS.md" in content
    assert "referências para esses documentos" in content
    assert "docs/testes-validacao-produto.md" not in content
    assert "índice das suítes" in " ".join(content.split())
    assert "docs/testes-produto.md" not in content


@pytest.mark.unit
def test_interface_testes_produto_reference_exists(repo_root: Path) -> None:
    assert (
        repo_root / "harness-conf" / "references/interface-testes-produto.md"
    ).is_file()


@pytest.mark.unit
def test_testes_produto_artifacts_do_not_expose_plan_ids(
    repo_root: Path,
) -> None:
    artifact_paths = (
        "harness-conf/agents/curador-produto.md",
        "harness-conf/skills/testes-produto-catalog/SKILL.md",
    )
    plan_id_pattern = re.compile(r"\bD(?:[1-9]|1[0-2])\b", re.IGNORECASE)

    for relative_path in artifact_paths:
        content = (repo_root / relative_path).read_text(encoding="utf-8")
        assert plan_id_pattern.search(content) is None, relative_path
        assert (
            re.search(r"ver o plano", content, re.IGNORECASE) is None
        ), relative_path
