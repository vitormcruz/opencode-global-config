"""Guards dos prompts de agentes com a regra de validação humana de
especificação (caso 7 da seção 7.4 do ciclo).

Cobertura: os oito prompts alterados (`devflow`, `eng-software`,
`dba`, `sec`, `rev`, `front`, `qa`, `curador-produto`), a ordem
validação-antes-de-commit na tabela da Construção do `devflow.md`
(RC-01), caminhos proibidos e largura de 120 colunas. Asserts
literais: mexer no texto que o guard cita quebra o teste. Guards de
Framework, skills, template de README e `docs/README.md` vivem em
`test_validacao_especificacao_framework.py`, `tests/skills/` e
`tests/scaffold/test_mapa_produto.py` (divisão da RC-03/P9).
"""

from pathlib import Path

import pytest

from guards_md import flat_read, read, require

PROMPT_FILES = (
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
def test_devflow_routes_spec_validation_in_planning_and_construction(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, "harness-conf/agents/devflow.md")

    require(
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
def test_devflow_construction_table_orders_validation_before_commit(
    repo_root: Path,
) -> None:
    """RC-01: na tabela da Construção, a apresentação e a validação
    pelo `devflow` (4.4) precedem o commit do lote pelo `eng-software`
    (4.5)."""
    content = flat_read(repo_root, "harness-conf/agents/devflow.md")

    require(
        content,
        (
            "| 4.3 | `eng-software` | TDD próprio, integra e normaliza o"
            " lote |",
            "| 4.4 | `devflow` | Apresentar alteração de especificação e"
            " obter validação humana |",
            "| 4.5 | `eng-software` | Commitar o lote, depois das"
            " validações do passo 4.4 |",
        ),
        "devflow.md tabela da Construção",
    )
    assert (
        content.index("Apresentar alteração de especificação e obter")
        < content.index("Commitar o lote")
    ), "commit deve vir depois da apresentação e validação"


@pytest.mark.unit
def test_eng_software_validates_specs_with_agnostic_sketch_format(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, "harness-conf/agents/eng-software.md")

    require(
        content,
        (
            "entregar no retorno um esboço curto e copiá-lo no arquivo"
            " de planejamento, sem criar arquivo provisório de"
            " documentação",
            "O formato do esboço e do diagrama definitivo é o definido na"
            " Especificação do Produto do projeto",
            "mudança de alto nível que altere o diagrama acordado é sempre"
            " apresentada ao humano para validação",
            "Entregar no retorno a apresentação pronta de toda"
            " especificação que você produziu ou alterou",
            "**Alteração de especificação**: Se a construção produzir ou"
            " alterar qualquer especificação",
            "informe quem o acionou, entregue a apresentação pronta e"
            " obtenha a validação antes de prosseguir e antes do commit",
            "Essa regra vale para toda a construção, não só para a"
            " acomodação do código novo",
            "sem consultar o humano, salvo a apresentação e a validação"
            " de especificação exigidas acima",
        ),
        "eng-software.md",
    )
    assert "Mermaid" not in content, "prompt deve ser agnóstico de formato"
    assert "C4" not in content, "prompt deve ser agnóstico de formato"


@pytest.mark.unit
def test_dba_validates_data_model_change_before_commit(repo_root: Path) -> None:
    content = flat_read(repo_root, "harness-conf/agents/dba.md")

    require(
        content,
        (
            "entregue no retorno a apresentação pronta do modelo de"
            " dados que você produziu ou alterou",
            "informe quem o acionou, entregue a apresentação pronta e"
            " obtenha a validação do humano antes de prosseguir e antes"
            " do commit",
        ),
        "dba.md",
    )


@pytest.mark.unit
def test_sec_validates_threat_model_without_diagram_workflow(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, "harness-conf/agents/sec.md")

    require(
        content,
        (
            "Entregar no retorno a apresentação pronta de toda"
            " especificação de segurança que você produziu ou alterou,"
            " abrangendo qualquer artefato de especificação de"
            " segurança, como threat model e requisitos de segurança,"
            " entre outros",
            "a auto-revisão não substitui essa validação",
            "Se a correção produzir ou alterar especificação de"
            " segurança (threat model, requisitos), informe quem o"
            " acionou, entregue a apresentação pronta e obtenha a"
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
    content = flat_read(repo_root, "harness-conf/agents/rev.md")

    require(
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
    content = flat_read(repo_root, "harness-conf/agents/front.md")

    require(
        content,
        (
            "Entregar no retorno a apresentação pronta de toda"
            " especificação que você produziu ou alterou, abrangendo"
            " qualquer artefato de especificação do produto, como"
            " especificação de componentes visuais, entre outros",
            "a auto-revisão não substitui essa validação",
            "Se a implementação produzir ou alterar qualquer especificação",
            "informe quem o acionou, entregue a apresentação pronta e"
            " obtenha a validação antes de prosseguir e antes do commit",
        ),
        "front.md",
    )
    assert "esboço" not in content.lower(), (
        "front.md não roteia o formato do esboço de diagrama (domínio do"
        " eng-software)"
    )
    assert "Apresentar ao humano, para validação" not in content, (
        "RC-05b/RC-05c: o item 11 não pede validação de identidade"
        " visual nem apresenta direto ao humano"
    )


@pytest.mark.unit
def test_qa_validates_test_specifications(repo_root: Path) -> None:
    content = flat_read(repo_root, "harness-conf/agents/qa.md")

    require(
        content,
        (
            "Entregar no retorno a apresentação pronta de toda"
            " especificação de teste que você produziu ou alterou,"
            " abrangendo qualquer artefato de especificação de teste,"
            " como plano de testes, critérios de aceite e especificação"
            " de suítes, entre outros",
            "a auto-revisão não substitui essa validação",
            "Se a correção produzir ou alterar especificação de teste",
            "informe quem o acionou, entregue a apresentação pronta e"
            " obtenha a validação antes de prosseguir e antes do commit",
        ),
        "qa.md",
    )
    assert "esboço" not in content.lower(), (
        "qa.md não roteia o formato do esboço de diagrama (domínio do"
        " eng-software)"
    )


@pytest.mark.unit
def test_curador_validates_product_specifications(repo_root: Path) -> None:
    content = flat_read(repo_root, "harness-conf/agents/curador-produto.md")

    require(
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
    scoped = {"curador-produto.md": tokens[:-1]}
    for relative in PROMPT_FILES:
        content = read(repo_root, relative)
        name = relative.rsplit("/", 1)[1]
        for token in scoped.get(name, tokens):
            assert token not in content, f"{name} cita caminho: {token}"


@pytest.mark.unit
@pytest.mark.parametrize("relative", PROMPT_FILES)
def test_edited_prompts_respect_120_columns(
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
