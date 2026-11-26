from io import StringIO
from pathlib import Path
import re

import pytest

from opencode_config.cli import scaffold_mapa


def run_scaffold(*arguments: str) -> tuple[int, str, str]:
    output = StringIO()
    error = StringIO()
    status = scaffold_mapa.run(
        list(arguments),
        output=output,
        error=error,
    )
    return status, output.getvalue(), error.getvalue()


@pytest.mark.unit
def test_scaffold_entrypoint_is_registered(repo_root: Path) -> None:
    pyproject = (repo_root / "pyproject.toml").read_text(encoding="utf-8")

    assert (
        'opencode-scaffold-mapa = "opencode_config.cli.scaffold_mapa:main"'
        in pyproject
    )


@pytest.mark.unit
def test_scaffold_fails_without_arguments() -> None:
    status, _, _ = run_scaffold()

    assert status == 1


@pytest.mark.unit
def test_scaffold_fails_when_doc_value_is_missing() -> None:
    status, _, _ = run_scaffold("--doc")

    assert status == 1


@pytest.mark.unit
def test_scaffold_fails_when_testes_produto_value_is_missing() -> None:
    status, _, _ = run_scaffold("--testes-produto")

    assert status == 1


@pytest.mark.unit
def test_scaffold_fails_for_unknown_flag() -> None:
    status, _, _ = run_scaffold("--invalida")

    assert status == 1


@pytest.mark.unit
def test_doc_scaffold_creates_required_sections(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc.md"
    destination.touch()

    status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    assert "## Índice dos Documentos de Especificação" in content
    assert "### Definição de Escopo" in content
    assert "### Elementos de Especificação" in content
    assert "### Regras de Documentação" in content
    assert "#### Regras Gerais" in content
    assert "### Estratégias de Indexação de Código" in content


@pytest.mark.unit
def test_doc_scaffold_is_idempotent(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc.md"
    tests_destination = (
        tmp_path / "specs" / "testes" / "testes-validacao-produto.md"
    )

    first_status, _, _ = run_scaffold("--doc", str(destination))
    second_status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")
    tests_content = tests_destination.read_text(encoding="utf-8")

    assert first_status == 0
    assert second_status == 0
    assert content.count("### Definição de Escopo") == 1
    assert tests_content.count("# Testes de Validação de Produto") == 1


@pytest.mark.unit
def test_scaffold_preserves_existing_content(tmp_path: Path) -> None:
    destination = tmp_path / "existing.md"
    destination.write_text("# Conteúdo existente\n", encoding="utf-8")

    status, _, _ = run_scaffold("--doc", str(destination))

    assert status == 0
    content = destination.read_text(encoding="utf-8")
    assert content.startswith("# Conteúdo existente\n")
    assert "### Definição de Escopo" in content


@pytest.mark.unit
def test_doc_scaffold_contains_defaults_without_empty_placeholders(
    tmp_path: Path,
) -> None:
    destination = tmp_path / "test-doc.md"

    status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    assert "(preencher)" not in content
    assert (
        "|----------|-------------------|-------------------|---------|"
        in content
    )
    for element in (
        "Critérios de Aceite + Requisitos",
        "Regras de Produto",
        "Modelo de Dados",
        "Threat Model",
        "Plano de Testes",
        "Identidade Visual",
        "ADR (Arquitetura)",
    ):
        assert f"| {element} " in content
    for expected in (
        "Concordion",
        "DBML",
        "docs/specs/",
        "docs/modelo.dbml",
        "docs/threat-model.md",
        "plan/ui/",
        "docs/adr/",
        "armazenado no planejamento e descartado depois",
    ):
        assert expected in content


@pytest.mark.unit
def test_doc_scaffold_contains_general_rules(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc.md"

    status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    assert "#### Regras Gerais" in content
    assert "Documentação complementa o código" in content
    assert "Doc derivável do código não se armazena" in content
    assert "Doc desatualizada é pior que ausência" in content


@pytest.mark.unit
def test_doc_scaffold_contains_rules_for_each_element(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc.md"

    status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    for section in (
        "Critérios de Aceite + Requisitos",
        "Regras de Produto",
        "Modelo de Dados",
        "Threat Model",
        "Plano de Testes",
        "Identidade Visual",
        "ADR (Arquitetura)",
    ):
        assert f"#### {section}" in content
    assert "arquivo Concordion" in content
    assert "Seguir template ADR" in content
    assert "schema diff a cada alteração" in content


@pytest.mark.unit
def test_positional_argument_acts_as_doc_destination(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc-legacy.md"

    status, _, _ = run_scaffold(str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    assert "### Definição de Escopo" in content
    assert "### Regras de Documentação" in content


@pytest.mark.unit
def test_positional_doc_scaffold_is_idempotent(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc-legacy.md"

    first_status, _, _ = run_scaffold(str(destination))
    second_status, _, _ = run_scaffold(str(destination))
    content = destination.read_text(encoding="utf-8")

    assert first_status == 0
    assert second_status == 0
    assert content.count("### Definição de Escopo") == 1


SPECIALTIES = ("backend", "dados", "segurança", "frontend")
SPECIALTY_SCRIPTS = (
    "testes-produto/backend",
    "testes-produto/dados",
    "testes-produto/seguranca",
    "testes-produto/frontend",
)
WORKFLOW_AGENTS = (
    "devflow",
    "eng-software",
    "dba",
    "front",
    "sec",
    "qa",
    "rev",
    "curador-produto",
)


@pytest.mark.unit
def test_testes_produto_scaffold_creates_section(tmp_path: Path) -> None:
    destination = tmp_path / "AGENTS.md"
    destination.touch()

    status, _, _ = run_scaffold("--testes-produto", str(destination))

    assert status == 0
    content = destination.read_text(encoding="utf-8")
    assert "## Diretrizes e Regras de Produto" in content
    assert "[Especificação do Produto](docs/README.md)" in content
    assert "### Testes de Validação de Produto" in content
    assert "## Harness por Agente" not in content


@pytest.mark.unit
def test_testes_produto_scaffold_references_separate_specification(
    tmp_path: Path,
) -> None:
    destination = tmp_path / "AGENTS.md"

    status, _, _ = run_scaffold("--testes-produto", str(destination))
    content = destination.read_text(encoding="utf-8")
    assert status == 0
    assert status == 0
    assert "docs/specs/testes/testes-validacao-produto.md" in content
    assert "| Especialidade | Script |" not in content
    for script in SPECIALTY_SCRIPTS:
        assert script not in content


@pytest.mark.unit
def test_testes_produto_scaffold_does_not_list_agents_as_suite_owners(
    tmp_path: Path,
) -> None:
    destination = tmp_path / "AGENTS.md"

    status, _, _ = run_scaffold("--testes-produto", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    for agent in ("eng-software", "dba", "sec", "qa", "front"):
        assert f"| {agent} " not in content
    assert "SEM HARNESS A PEDIDO DO HUMANO" not in content


@pytest.mark.unit
def test_testes_produto_scaffold_is_idempotent(tmp_path: Path) -> None:
    destination = tmp_path / "AGENTS.md"
    destination.touch()

    first_status, _, _ = run_scaffold("--testes-produto", str(destination))
    second_status, _, _ = run_scaffold("--testes-produto", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert first_status == 0
    assert second_status == 0
    assert content.count("## Diretrizes e Regras de Produto") == 1
    assert content.count("### Testes de Validação de Produto") == 1


@pytest.mark.unit
def test_testes_produto_scaffold_is_short_snippet_with_spec_link(
    tmp_path: Path,
) -> None:
    destination = tmp_path / "AGENTS.md"

    status, _, _ = run_scaffold("--testes-produto", str(destination))
    content = destination.read_text(encoding="utf-8")

    assert status == 0
    assert "## Diretrizes e Regras de Produto" in content
    assert "[Especificação do Produto](docs/README.md)" in content
    assert "docs/specs/testes/testes-validacao-produto.md" in content
    assert "docs/README.md#testes-validacao-produto" not in content
    assert "docs/testes-produto.md" not in content
    assert "harness/agregar" not in content
    assert "## Agregador de Harness" not in content
    assert "### Especificação dos Scripts de Harness" not in content
    assert "O que deve conter" not in content
    assert '"prompt"' not in content


@pytest.mark.unit
def test_doc_scaffold_references_testes_por_especialidade_spec(
    tmp_path: Path,
) -> None:
    destination = tmp_path / "test-doc.md"
    tests_destination = (
        tmp_path / "specs" / "testes" / "testes-validacao-produto.md"
    )

    status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")
    tests_content = tests_destination.read_text(encoding="utf-8")

    assert status == 0
    assert "testes-validacao-produto.md" in content
    assert "## Testes de Validação de Produto" in content
    assert "# Testes de Validação de Produto" in tests_content
    assert "## Contrato das Suítes" in tests_content
    assert "testes-produto/backend" in tests_content
    assert "{ status, findings[] }" not in content
    assert "testes-produto/target/" not in content
    assert "PROIBIDO" not in content
    assert "docs/testes-produto.md" not in content


@pytest.mark.unit
def test_doc_scaffold_does_not_absorb_test_spec(tmp_path: Path) -> None:
    destination = tmp_path / "test-doc.md"
    tests_destination = (
        tmp_path / "specs" / "testes" / "testes-validacao-produto.md"
    )

    status, _, _ = run_scaffold("--doc", str(destination))
    content = destination.read_text(encoding="utf-8")
    tests_content = tests_destination.read_text(encoding="utf-8")
    assert status == 0
    assert "## Dois níveis de teste" not in content
    assert "testes-produto/backend" not in content
    assert "testes-produto/seguranca" not in content
    assert "## Dois níveis de teste" in tests_content


@pytest.mark.unit
def test_doc_and_testes_produto_flags_create_both_scaffolds(tmp_path: Path) -> None:
    doc = tmp_path / "doc.md"
    agents = tmp_path / "AGENTS.md"

    status, _, _ = run_scaffold(
        "--doc",
        str(doc),
        "--testes-produto",
        str(agents),
    )

    assert status == 0
    assert "### Definição de Escopo" in doc.read_text(encoding="utf-8")
    assert (
        tmp_path / "specs" / "testes" / "testes-validacao-produto.md"
    ).is_file()
    assert "### Testes de Validação de Produto" in agents.read_text(encoding="utf-8")


@pytest.mark.unit
def test_curador_produto_contains_product_specification_sections(
    repo_root: Path,
) -> None:
    content = (repo_root / "harness-conf" / "agents/curador-produto.md").read_text(
        encoding="utf-8"
    )

    assert "Definição de Escopo" in content
    assert "Elementos de Especificação" in content
    assert "Regras de Documentação" in content
    assert "Estratégias de Indexação de Código" not in content


@pytest.mark.unit
def test_default_artifacts_contains_key_elements(
    repo_root: Path,
) -> None:
    template = (
        repo_root / "harness-conf" / "agents/default-artifacts/doc-readme-template.md"
    ).read_text(encoding="utf-8")

    for element in (
        "Modelo de Dados",
        "Threat Model",
        "Plano de Testes",
        "ADR (Arquitetura)",
        "Registro de Alterações",
    ):
        assert element in template


@pytest.mark.unit
def test_default_artifacts_contains_specs_destination(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf" / "agents/default-artifacts/doc-readme-template.md"
    ).read_text(encoding="utf-8")

    assert "docs/specs/" in content


@pytest.mark.unit
def test_testes_produto_template_declares_specialty_contract(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/agents/default-artifacts/testes-validacao-produto-template.md"
    ).read_text(encoding="utf-8")

    assert "# Testes de Validação de Produto" in content
    assert "## Contrato das Suítes" in content
    assert "## Especialidades" in content
    assert "configuração padrão do template" in content
    for specialty in SPECIALTIES:
        assert f"### {specialty}" in content
    for script in SPECIALTY_SCRIPTS:
        assert script in content
    assert "testes-produto" in content
    assert "docs/testes-produto.md" not in content
    assert "harness/agregar" not in content
    assert '"prompt"' not in content
    assert "O que deve conter" in content


@pytest.mark.unit
def test_doc_readme_template_references_separate_test_spec(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf" / "agents/default-artifacts/doc-readme-template.md"
    ).read_text(encoding="utf-8")

    assert "# Documentação do <nome do projeto>" in content
    assert "## Especificação do Produto" in content
    assert (
        "[Testes de Validação de Produto](specs/testes/testes-validacao-produto.md)"
    ) in content
    assert "| Especialidade | Script |" not in content
    assert "testes-produto/backend" not in content
    assert "testes-produto/seguranca" not in content


@pytest.mark.unit
def test_doc_readme_template_declares_two_test_levels(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/agents/default-artifacts/"
        "testes-validacao-produto-template.md"
    ).read_text(encoding="utf-8")
    normalized = " ".join(content.split()).lower()

    assert "dois níveis de teste" in normalized
    assert "testes da aplicação" in normalized
    assert "testes dos scripts de teste" in normalized
    assert "somente quando esses scripts mudam" in normalized
    assert "conjunto acumulado de alterações" in normalized
    assert "testes locais durante a construção" in normalized
    assert "não deve ser repetida a cada correção pequena" in normalized
    assert "somente depois de todas as construções e revisões" in normalized
    assert "depois de duas execuções finais com falha" in normalized
    assert (
        "a situação é apresentada ao humano, que decide entre realizar uma nova"
        " rodada ou fazer outra intervenção"
    ) in normalized
    assert "qualquer falha" in normalized


@pytest.mark.unit
def test_doc_readme_template_declares_change_record_contract(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/agents/default-artifacts/doc-readme-template.md"
    ).read_text(encoding="utf-8")
    record = content.split("##### Registro de Alterações", 1)[1].split(
        "##### Modelo de Dados", 1
    )[0]
    normalized = " ".join(record.lower().split())

    assert "cada ciclo tem um arquivo próprio e uma entrada no índice" in normalized
    assert "`docs/changes/` é recomendação, não caminho obrigatório" in normalized
    assert "na finalização autorizada" in normalized
    assert "atualiza ou cria o índice" in normalized
    assert "só então exclui o plano" in normalized
    assert "todo registro identifica pelo menos uma pessoa" in normalized
    assert "não é um plano de execução, adr ou especificação executável" in normalized


@pytest.mark.unit
def test_doc_readme_template_indexes_specification_documents(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/agents/default-artifacts/doc-readme-template.md"
    ).read_text(encoding="utf-8")
    index = content.split(
        "## Índice dos Documentos de Especificação", 1
    )[1].split("### Definição de Escopo", 1)[0]

    for link in (
        "specs/regras-negocio.md",
        "specs/",
        "specs/rnf-gerais.md",
        "modelo.dbml",
        "threat-model.md",
        "specs/testes/testes-validacao-produto.md",
        "../plan/ui/",
        "adr/",
        "adr/diagrama-c4-l1.md",
        "changes/README.md",
    ):
        assert link in index


@pytest.mark.unit
def test_guidelines_agents_template_covers_workflow_agents(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/agents/default-artifacts/"
        "diretrizes-regras-produto-agents-md-template.md"
    ).read_text(encoding="utf-8")

    assert "## Diretrizes e Regras de Produto" in content
    assert "docs/README.md" in content
    assert "docs/specs/testes/testes-validacao-produto.md" in content
    assert "### Testes de Validação de Produto" in content
    assert "### Instruções por Agente" in content
    for agent in WORKFLOW_AGENTS:
        assert f"#### {agent}" in content
    assert "SEM INSTRUÇÕES A PEDIDO DO HUMANO" in content
    assert "script agregador" not in content.lower()
    assert "etapa de Testes apenas" not in content
    assert "| Especialidade | Script |" not in content
    assert "testes-produto/backend" not in content
    assert "harness/agregar" not in content


@pytest.mark.unit
def test_guidelines_agents_template_rev_instruction_declares_pyramid(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/agents/default-artifacts/"
        "diretrizes-regras-produto-agents-md-template.md"
    ).read_text(encoding="utf-8")
    heading = "\n#### rev\n"
    assert heading in content
    section = content.split(heading, 1)[1].split("\n#### ", 1)[0]

    assert "pirâmide de testes" in section
    assert "`test-driven-development`" in section
    assert "unit ~80%, integration ~15%, E2E ~5%" in section
    assert "10 pontos percentuais" in section
    assert "reporte como achado" in section
    assert "SEM INSTRUÇÕES A PEDIDO DO HUMANO" not in section


@pytest.mark.unit
def test_curador_produto_does_not_contain_old_suite_interface(
    repo_root: Path,
) -> None:
    content = (repo_root / "harness-conf" / "agents/curador-produto.md").read_text(
        encoding="utf-8"
    )

    assert "harness/<agente>/<fase>" not in content


@pytest.mark.unit
def test_interface_testes_produto_describes_standard_json_interface(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf" / "agents/references/interface-testes-produto.md"
    ).read_text(encoding="utf-8")

    assert '"status"' in content
    assert '"findings"' in content
    assert '"prompt"' not in content
    assert "harness/agregar" not in content
    assert "testes-produto" in content


@pytest.mark.unit
def test_default_artifact_templates_declare_their_role(
    repo_root: Path,
) -> None:
    assert not (
        repo_root
        / "harness-conf/agents/default-artifacts/"
        "instrucoes-por-agente-template.md"
    ).exists()

    roles = {
        "harness-conf/agents/default-artifacts/doc-readme-template.md": (
            "documentação do projeto-alvo que vira o readme.md da pasta de"
            " documentação"
        ),
        (
            "harness-conf/agents/default-artifacts/"
            "testes-validacao-produto-template.md"
        ): (
            "especificação própria das suítes de validação do projeto-alvo"
        ),
        (
            "harness-conf/agents/default-artifacts/"
            "diretrizes-regras-produto-agents-md-template.md"
        ): (
            "seção completa de diretrizes e regras de produto gravada no agents.md"
        ),
    }
    for relative_path, role in roles.items():
        content = (repo_root / relative_path).read_text(encoding="utf-8")
        first_line = content.splitlines()[0]
        assert first_line.startswith("<!-- TEMPLATE:"), relative_path
        header = " ".join(content.splitlines()[:6])
        assert "<!-- TEMPLATE:" in header and "-->" in header, relative_path
        assert role in " ".join(header.split()).lower(), relative_path


@pytest.mark.unit
def test_default_testes_produto_artifacts_do_not_cite_plan_ids(
    repo_root: Path,
) -> None:
    plan_id_pattern = re.compile(r"\bD(?:[1-9]|1[0-2])\b")
    artifact_paths = (
        "harness-conf/agents/default-artifacts/doc-readme-template.md",
        "harness-conf/agents/default-artifacts/testes-validacao-produto-template.md",
        (
            "harness-conf/agents/default-artifacts/"
            "diretrizes-regras-produto-agents-md-template.md"
        ),
        "harness-conf/agents/references/interface-testes-produto.md",
    )
    for relative_path in artifact_paths:
        content = (repo_root / relative_path).read_text(encoding="utf-8")
        assert plan_id_pattern.search(content) is None, relative_path
