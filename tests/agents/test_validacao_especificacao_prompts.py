"""Guards da validação humana de especificação (P5, P2, P6, P7).

Cobertura da seção 7.4 do ciclo de validação de especificações:
casos 1, 2, 7 e 8 mais a disciplina de escrita P7 nos artefatos
editados. Todos os asserts são literais: mexer no texto que o
guard cita quebra o teste.
"""

from pathlib import Path
import re

import pytest


def _flat(text: str) -> str:
    return " ".join(text.split())


def _read(repo_root: Path, relative: str) -> str:
    return (repo_root / relative).read_text(encoding="utf-8")


def _flat_read(repo_root: Path, relative: str) -> str:
    return _flat(_read(repo_root, relative))


def _require(content: str, literals: tuple[str, ...], label: str) -> None:
    for literal in literals:
        assert literal in content, f"{label}: frase ausente: {literal!r}"


# ---------------------------------------------------------------------------
# Caso 1: Framework, validação de especificação (P5)
# ---------------------------------------------------------------------------


@pytest.mark.unit
def test_framework_planning_always_presents_spec_to_human(repo_root: Path) -> None:
    content = _flat_read(
        repo_root, "docs/specs/framework-desenvolvimento-agentico.md"
    )

    _require(
        content,
        (
            "Toda especificação produzida ou alterada nas consultas é sempre"
            " apresentada ao humano para validação",
            "critérios de aceite, requisitos, regras de negócio, RNFs,"
            " decisões de arquitetura, modelo de dados, threat model com"
            " seus requisitos de segurança e diagramas",
            "O ciclo só transita depois da validação do humano sobre o"
            " conjunto apresentado",
        ),
        "Framework Planejamento 2.2",
    )


@pytest.mark.unit
def test_framework_construction_spec_change_validated_before_commit(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "docs/specs/framework-desenvolvimento-agentico.md"
    )

    _require(
        content,
        (
            "Se a construção produzir ou alterar qualquer especificação,"
            " inclusive diagrama que represente design de alto nível",
            "apresenta a alteração ao humano para validação antes de"
            " prosseguir e antes do commit",
        ),
        "Framework Construção 4.2",
    )


@pytest.mark.unit
def test_framework_escalation_premise_covers_spec_change(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "docs/specs/framework-desenvolvimento-agentico.md"
    )

    _require(
        content,
        (
            "o design de alto nível, o planejamento apresentado ou uma"
            " especificação produzida no ciclo",
            "Especificação, aqui, abrange qualquer artefato de"
            " especificação do produto, como critérios de aceite,"
            " requisitos, regras de negócio, RNFs, decisões de"
            " arquitetura, modelo de dados, threat model com seus"
            " requisitos de segurança e diagramas, entre outros",
        ),
        "Framework premissa de escalonamento",
    )


@pytest.mark.unit
def test_framework_spec_lists_are_open_examples_not_closed_lists(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "docs/specs/framework-desenvolvimento-agentico.md"
    )

    assert "entre outros" in content, (
        "lista de tipos de especificação deve ser exemplificação aberta"
    )
    assert "como critérios de aceite" in content
    assert "Abrange qualquer artefato de especificação do produto" in content


@pytest.mark.unit
def test_docs_readme_indexes_security_spec_with_human_validation(
    repo_root: Path,
) -> None:
    content = _flat_read(repo_root, "docs/README.md")

    _require(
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


# ---------------------------------------------------------------------------
# Caso 2: Framework, esboço e diagrama definitivo (P2, P6)
# ---------------------------------------------------------------------------


@pytest.mark.unit
def test_framework_sketch_in_planning_and_final_diagram_in_construction(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "docs/specs/framework-desenvolvimento-agentico.md"
    )

    _require(
        content,
        (
            "o especialista apresenta na conversa um esboço curto no"
            " formato definido pela Especificação do Produto do projeto,"
            " também copiado no Arquivo de Planejamento",
            "o diagrama definitivo é gerado na Construção",
            "O diagrama definitivo previsto no planejamento é gerado nesta"
            " etapa conforme a Especificação do Produto do projeto",
            "Mudança de alto nível que altere o diagrama acordado exige"
            " nova validação do humano",
        ),
        "Framework esboço e diagrama",
    )
    assert "Mermaid" not in content, "Framework deve ser agnóstico de formato"
    assert "C4" not in content, "Framework deve ser agnóstico de formato"


# ---------------------------------------------------------------------------
# Caso 7: prompts dos agentes alterados (5 + extensão P8 de 2026-12-14:
# front, qa e curador-produto, regra genérica por capacidade)
# ---------------------------------------------------------------------------


@pytest.mark.unit
def test_devflow_routes_spec_validation_in_planning_and_construction(
    repo_root: Path,
) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/devflow.md")

    _require(
        content,
        (
            "Apresentar as especificações do ciclo e obter validação humana",
            "toda especificação produzida ou alterada no planejamento",
            "incluindo o esboço de diagrama copiado no arquivo de"
            " planejamento (sem arquivo provisório de documentação)",
            "A transição para revisão do plano só ocorre depois da"
            " validação do humano sobre o conjunto apresentado",
            "Apresentar alteração de especificação e obter validação humana",
            "o especialista informa o `devflow`, que apresenta a alteração"
            " ao humano e só prossegue, e o `eng-software` só commita,"
            " depois da validação",
            "O diagrama definitivo previsto no planejamento é gerado nesta"
            " fase, no formato definido pela Especificação do Produto do"
            " projeto",
            "Mudança de alto nível que altere o diagrama acordado exige"
            " nova validação do humano",
            "**Humano valida especificação**",
        ),
        "devflow.md",
    )


@pytest.mark.unit
def test_eng_software_validates_specs_with_agnostic_sketch_format(
    repo_root: Path,
) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/eng-software.md")

    _require(
        content,
        (
            "apresentar na conversa um esboço curto e copiá-lo no arquivo"
            " de planejamento, sem criar arquivo provisório de"
            " documentação",
            "O formato do esboço e do diagrama definitivo é o definido na"
            " Especificação do Produto do projeto",
            "mudança de alto nível que altere o diagrama acordado é sempre"
            " apresentada ao humano para validação",
            "Apresentar ao humano, para validação, toda especificação que"
            " você produziu ou alterou",
            "Se a construção produzir ou alterar qualquer especificação",
            "obtenha a validação antes de prosseguir e antes do commit",
        ),
        "eng-software.md",
    )
    assert "Mermaid" not in content, "prompt deve ser agnóstico de formato"
    assert "C4" not in content, "prompt deve ser agnóstico de formato"


@pytest.mark.unit
def test_dba_validates_data_model_change_before_commit(repo_root: Path) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/dba.md")

    _require(
        content,
        (
            "apresente ao humano, para validação, o modelo de dados que"
            " você produziu ou alterou",
            "Alteração do modelo surgida durante a construção: informe"
            " quem o acionou, mostre a alteração e obtenha a validação do"
            " humano antes de prosseguir e antes do commit",
        ),
        "dba.md",
    )


@pytest.mark.unit
def test_sec_validates_threat_model_without_diagram_workflow(
    repo_root: Path,
) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/sec.md")

    _require(
        content,
        (
            "Apresentar ao humano, para validação, toda especificação"
            " de segurança que você produziu ou alterou, abrangendo"
            " qualquer artefato de especificação de segurança, como"
            " threat model e requisitos de segurança, entre outros",
            "a auto-revisão não substitui essa validação",
            "Se a correção produzir ou alterar especificação de"
            " segurança (threat model, requisitos), informe quem o"
            " acionou, apresente a alteração ao humano e obtenha a"
            " validação antes de prosseguir",
        ),
        "sec.md",
    )
    assert "esboço" not in content.lower(), (
        "sec.md não roteia o formato do esboço de diagrama (domínio do"
        " eng-software)"
    )


@pytest.mark.unit
def test_rev_reports_unvalidated_spec_as_finding(repo_root: Path) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/rev.md")

    _require(
        content,
        (
            "**Validação humana de especificação**",
            "foi apresentada ao humano para validação?",
            "Alteração surgida na construção sem validação antes do"
            " commit é achado",
        ),
        "rev.md",
    )


@pytest.mark.unit
def test_front_validates_ui_specifications(repo_root: Path) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/front.md")

    _require(
        content,
        (
            "Apresentar ao humano, para validação, toda especificação"
            " que você produziu ou alterou, abrangendo qualquer artefato"
            " de especificação do produto, como identidade visual e"
            " especificação de componentes visuais, entre outros",
            "a auto-revisão não substitui essa validação",
            "Se a implementação produzir ou alterar qualquer especificação",
            "informe quem o acionou, apresente a alteração ao humano",
            "obtenha a validação antes de prosseguir e antes do commit",
        ),
        "front.md",
    )
    assert "esboço" not in content.lower(), (
        "front.md não roteia o formato do esboço de diagrama (domínio do"
        " eng-software)"
    )


@pytest.mark.unit
def test_qa_validates_test_specifications(repo_root: Path) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/qa.md")

    _require(
        content,
        (
            "Apresentar ao humano, para validação, toda especificação de"
            " teste que você produziu ou alterou, abrangendo qualquer"
            " artefato de especificação de teste, como plano de testes,"
            " critérios de aceite e especificação de suítes, entre outros",
            "a auto-revisão não substitui essa validação",
            "Se a correção produzir ou alterar especificação de teste",
            "informe quem o acionou, apresente a alteração ao humano",
            "obtenha a validação antes de prosseguir e antes do commit",
        ),
        "qa.md",
    )
    assert "esboço" not in content.lower(), (
        "qa.md não roteia o formato do esboço de diagrama (domínio do"
        " eng-software)"
    )


@pytest.mark.unit
def test_curador_validates_product_specifications(repo_root: Path) -> None:
    content = _flat_read(repo_root, "harness-conf/agents/curador-produto.md")

    _require(
        content,
        (
            "Toda especificação que você produzir ou alterar é sempre"
            " apresentada ao humano para validação",
            "como Especificação do Produto, especificação de Testes de"
            " Validação de Produto e instruções por agente, entre outros",
            "a auto-revisão não substitui essa validação",
        ),
        "curador-produto.md",
    )
    assert "esboço" not in content.lower(), (
        "curador-produto.md não roteia o formato do esboço de diagrama"
        " (domínio do eng-software)"
    )


@pytest.mark.unit
def test_prompts_new_sections_do_not_cite_repo_doc_paths(repo_root: Path) -> None:
    tokens = (
        "docs/specs/",
        "docs/readme.md",
        "docs/adr/",
        "docs/README.md",
        "testes-validacao-produto",
    )
    # Exceção por agente: `curador-produto.md` cita legitimamente, de
    # forma pré-existente, o nome do template
    # `testes-validacao-produto-template.md` (material de trabalho dele);
    # os demais tokens valem na íntegra.
    scoped = {"curador-produto": tokens[:-1]}
    for name in (
        "devflow",
        "eng-software",
        "dba",
        "sec",
        "rev",
        "front",
        "qa",
        "curador-produto",
    ):
        content = _read(repo_root, f"harness-conf/agents/{name}.md")
        for token in scoped.get(name, tokens):
            assert token not in content, f"{name}.md cita caminho: {token}"


# ---------------------------------------------------------------------------
# Caso 8: removido por decisão humana de 2026-12-14. A regra genérica de
# validação de especificações vive no corpo (prompt) dos agentes; as
# Instruções por Agente do `AGENTS.md` servem para estender comportamento
# com regras específicas do projeto, não para repetir regra genérica.


# ---------------------------------------------------------------------------
# P7: disciplina de escrita nos artefatos editados
# ---------------------------------------------------------------------------


@pytest.mark.unit
def test_doc_readme_template_has_shostack_stride_and_rnf_measure(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "harness-conf/templates/doc-readme-template.md"
    )

    _require(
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
    content = _flat_read(
        repo_root, "harness-conf/templates/doc-readme-template.md"
    )

    _require(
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
def test_security_skill_has_shostack_questions_and_stride_table(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "harness-conf/skills/security-and-hardening/SKILL.md"
    )

    _require(
        content,
        (
            "Shostack's four questions",
            "What are we building?",
            "What can go wrong?",
            "What are we going to do about it?",
            "Did we do a good enough job?",
            "| ID | STRIDE | Componente | Vetor | Impacto | Mitigação |"
            " Risco residual |",
            "Always present the threat model and the derived security"
            " requirements to the human for validation",
        ),
        "security-and-hardening/SKILL.md",
    )


@pytest.mark.unit
def test_spec_executavel_has_writing_discipline_and_human_validation(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "harness-conf/skills/spec-executavel/SKILL.md"
    )

    _require(
        content,
        (
            "Um conceito por cenário; frase curta; glossário fixo, sem"
            " sinônimos",
            "EARS é referência opcional para regras condicionais complexas",
            "Toda especificação produzida ou alterada é sempre apresentada"
            " ao humano para validação",
        ),
        "spec-executavel/SKILL.md",
    )
    assert "humanizer-br" not in content, "P3: não citar humanizer-br"


@pytest.mark.unit
def test_documentation_skill_has_sketch_cycle_and_writing_discipline(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "harness-conf/skills/documentation-and-adrs/SKILL.md"
    )

    _require(
        content,
        (
            "apresente na conversa um esboço curto do diagrama proposto"
            " e copie o esboço no arquivo de planejamento",
            "não crie arquivo provisório de documentação para o esboço",
            "produza o diagrama definitivo no formato definido pela"
            " Especificação do Produto do projeto",
            "Mudança de alto nível que altere o diagrama acordado é sempre"
            " apresentada ao humano para validação",
            "regenere o artefato em vez de editá-lo manualmente",
            "Um conceito por item; frase curta; glossário fixo, sem"
            " sinônimos",
            "sempre apresentada ao humano para validação",
        ),
        "documentation-and-adrs/SKILL.md",
    )
    assert "humanizer-br" not in content, "P3: não citar humanizer-br"


@pytest.mark.unit
def test_planning_skill_plan_is_agent_artifact_shown_in_conversation(
    repo_root: Path,
) -> None:
    content = _flat_read(
        repo_root, "harness-conf/skills/planning-and-task-breakdown/SKILL.md"
    )

    _require(
        content,
        (
            "O humano não lê o plano; no máximo lê as especificações"
            " produzidas no ciclo",
            "sempre prefira mostrar na conversa o texto, trecho ou"
            " diagrama que o humano precisa julgar",
            "referência ao arquivo onde ele vive para leitura opcional",
            "Nunca peça ao humano que abra o plano para decidir algo",
            "`question-orchestration`",
        ),
        "planning-and-task-breakdown/SKILL.md",
    )


# ---------------------------------------------------------------------------
# Largura de linha (120 colunas) nos artefatos Markdown editados
# ---------------------------------------------------------------------------

EDITED_MARKDOWN = (
    "harness-conf/templates/doc-readme-template.md",
    "harness-conf/templates/diretrizes-regras-produto-agents-md-template.md",
    "harness-conf/skills/planning-and-task-breakdown/SKILL.md",
    "harness-conf/skills/spec-executavel/SKILL.md",
    "harness-conf/skills/documentation-and-adrs/SKILL.md",
    "harness-conf/agents/devflow.md",
    "harness-conf/agents/eng-software.md",
    "harness-conf/agents/dba.md",
    "harness-conf/agents/sec.md",
    "harness-conf/agents/rev.md",
    "harness-conf/agents/front.md",
    "harness-conf/agents/qa.md",
    "harness-conf/agents/curador-produto.md",
)


@pytest.mark.unit
@pytest.mark.parametrize("relative", EDITED_MARKDOWN)
def test_edited_markdown_respects_120_columns(
    repo_root: Path, relative: str
) -> None:
    long_lines = [
        f"{number}: {line}"
        for number, line in enumerate(
            _read(repo_root, relative).splitlines(), start=1
        )
        if len(line) > 120
    ]
    assert long_lines == [], f"{relative}: linhas acima de 120 colunas"

# Verificação sintática simples de que nenhum arquivo editado ganhou
# numeração duplicada de passos nas seções novas do Framework.

@pytest.mark.unit
def test_framework_numbering_has_no_duplicate_step_ids(repo_root: Path) -> None:
    content = _read(
        repo_root, "docs/specs/framework-desenvolvimento-agentico.md"
    )
    steps = re.findall(r"^   (\d\.\d)\. ", content, flags=re.MULTILINE)
    assert len(steps) == len(set(steps)), "passos duplicados no Framework"
