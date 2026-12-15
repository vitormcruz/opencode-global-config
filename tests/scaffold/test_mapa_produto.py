from pathlib import Path
import re

import pytest

from guards_md import flat_read, read, require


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
        repo_root / "harness-conf" / "templates/doc-readme-template.md"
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
        repo_root / "harness-conf" / "templates/doc-readme-template.md"
    ).read_text(encoding="utf-8")

    assert "docs/specs/" in content


@pytest.mark.unit
def test_testes_produto_template_declares_specialty_contract(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/templates/testes-validacao-produto-template.md"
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
def test_testes_produto_template_explains_lint_customization(
    repo_root: Path,
) -> None:
    content = (
        repo_root
        / "harness-conf/templates/testes-validacao-produto-template.md"
    ).read_text(encoding="utf-8")
    specialties = content.split("## Especialidades", 1)[1].split(
        "## Agregador", 1
    )[0]
    expected_sentence = (
        "As operações de lint dependem da plataforma e da forma de desenvolvimento "
        "e são definidas na personalização, em **Ferramentas** por especialidade."
    )

    assert content.splitlines()[0].startswith("<!-- TEMPLATE:")
    assert "<nome do projeto>" not in content
    assert expected_sentence in " ".join(specialties.split())


@pytest.mark.unit
def test_doc_readme_template_references_separate_test_spec(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "harness-conf" / "templates/doc-readme-template.md"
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
        / "harness-conf/templates/"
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
        / "harness-conf/templates/doc-readme-template.md"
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
        / "harness-conf/templates/doc-readme-template.md"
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
        / "harness-conf/templates/"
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
        / "harness-conf/templates/"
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
        repo_root / "harness-conf" / "references/interface-testes-produto.md"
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
        / "harness-conf/templates/"
        "instrucoes-por-agente-template.md"
    ).exists()

    roles = {
        "harness-conf/templates/doc-readme-template.md": (
            "documentação do projeto-alvo que vira o readme.md da pasta de"
            " documentação"
        ),
        (
            "harness-conf/templates/"
            "testes-validacao-produto-template.md"
        ): (
            "especificação própria das suítes de validação do projeto-alvo"
        ),
        (
            "harness-conf/templates/"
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
        "harness-conf/templates/doc-readme-template.md",
        "harness-conf/templates/testes-validacao-produto-template.md",
        (
            "harness-conf/templates/"
            "diretrizes-regras-produto-agents-md-template.md"
        ),
        "harness-conf/references/interface-testes-produto.md",
    )
    for relative_path in artifact_paths:
        content = (repo_root / relative_path).read_text(encoding="utf-8")
        assert plan_id_pattern.search(content) is None, relative_path


# ---------------------------------------------------------------------------
# Guards do ciclo de validação de especificações (divisão RC-03/P9):
# `docs/README.md` (caso 1, P5) e o template de README (P2/P7). O
# template de Instruções por Agente ficou sem alteração no ciclo
# (revogação da P4) e não recebe assert de conteúdo novo.
# ---------------------------------------------------------------------------

TEMPLATE_README = "harness-conf/templates/doc-readme-template.md"


@pytest.mark.unit
def test_docs_readme_indexes_security_spec_with_human_validation(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, "docs/README.md")

    require(
        content,
        (
            "[Segurança (Threat Model e Requisitos)](specs/Seguranca.md)",
            "| Threat Model e Requisitos de Segurança | Concordion-Markdown"
            " — spec executável | sec | docs/specs/Seguranca.md |",
            "###### Threat Model e Requisitos de Segurança",
            "toda versão é sempre apresentada ao humano para validação",
        ),
        "docs/README.md",
    )


@pytest.mark.unit
def test_doc_readme_template_has_shostack_stride_and_rnf_measure(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, TEMPLATE_README)

    require(
        content,
        (
            "as quatro perguntas de Shostack",
            "What are we building?",
            "What can go wrong?",
            "What are we going to do about it?",
            "Did we do a good enough job?",
            "`ID | STRIDE | Componente | Vetor | Impacto | Mitigação |"
            " Risco residual`",
            "Cada RNF declara sua medida quantitativa objetiva em frase"
            " curta",
            "é sempre apresentada ao humano para validação antes de"
            " considerar o trabalho concluído",
            "um conceito por item",
            "glossário fixo, sem sinônimos",
            "EARS é referência opcional",
        ),
        "doc-readme-template.md",
    )


@pytest.mark.unit
def test_doc_readme_template_keeps_diagram_cycle_and_mermaid_default(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, TEMPLATE_README)

    require(
        content,
        (
            "apresenta na conversa um esboço curto do diagrama",
            "nenhum arquivo provisório de documentação é criado para o"
            " esboço",
            "Na construção, o diagrama definitivo é gerado e o esboço é"
            " descartado",
            "mudança de alto nível que altere o diagrama acordado é"
            " sempre apresentada ao humano para validação",
            "Padrão personalizável deste template: modelo C4",
        ),
        "doc-readme-template.md diagramas",
    )


@pytest.mark.unit
@pytest.mark.parametrize("relative", [TEMPLATE_README])
def test_edited_template_respects_120_columns(
    repo_root: Path, relative: str
) -> None:
    long_lines = [
        f"{number}: {line}"
        for number, line in enumerate(
            read(repo_root, relative).splitlines(), start=1
        )
        if len(line) > 120
    ]
    assert long_lines == [], f"{relative}: linhas acima de 120 colunas"
