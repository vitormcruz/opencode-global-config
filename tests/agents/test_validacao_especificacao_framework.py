"""Guards do Framework para a validação humana de especificação
(casos 1 e 2 da seção 7.4 do ciclo; decisões P5 e P2/P6).

Cobertura: passo 2.2 do Planejamento (sempre apresentada ao humano; o
especialista entrega a apresentação pronta no retorno e o `devflow`
apresenta ao humano na conversa, RC-05c; esboço no retorno sem
arquivo provisório de documentação, P10), sub-passo 3 do 4.1 e passo
4.2 da Construção com validação antes do commit (RC-01), premissa de
escalonamento, listas abertas e numeração sem duplicidade. Asserts
literais: mexer no texto que o guard cita quebra o teste. Guards de
prompts vivem em `test_validacao_especificacao_prompts.py`; os de
skills e templates, em `tests/skills/` e `tests/scaffold/`
(divisão da RC-03/P9).
"""

from pathlib import Path
import re

import pytest

from guards_md import flat_read, read, require

FRAMEWORK = "docs/specs/framework-desenvolvimento-agentico.md"


@pytest.mark.unit
def test_framework_planning_always_presents_spec_to_human(repo_root: Path) -> None:
    content = flat_read(repo_root, FRAMEWORK)

    require(
        content,
        (
            "Toda especificação produzida ou alterada nas consultas é sempre"
            " apresentada ao humano para validação",
            "O especialista entrega a apresentação pronta (texto ou esboço)"
            " no retorno, e o `devflow` a apresenta ao humano na conversa",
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
    content = flat_read(repo_root, FRAMEWORK)

    require(
        content,
        (
            "Se a construção produzir ou alterar qualquer especificação,"
            " inclusive diagrama que represente design de alto nível",
            "apresenta a alteração ao humano para validação antes de"
            " prosseguir e antes do commit",
            "conforme a skill `git-workflow-and-versioning`, depois das"
            " validações do passo 4.2, quando a construção produzir ou"
            " alterar especificação",
        ),
        "Framework Construção 4.1/4.2",
    )


@pytest.mark.unit
def test_framework_escalation_premise_covers_spec_change(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, FRAMEWORK)

    require(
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
    content = flat_read(repo_root, FRAMEWORK)

    assert "entre outros" in content, (
        "lista de tipos de especificação deve ser exemplificação aberta"
    )
    assert "como critérios de aceite" in content
    assert "Abrange qualquer artefato de especificação do produto" in content


@pytest.mark.unit
def test_framework_sketch_in_planning_and_final_diagram_in_construction(
    repo_root: Path,
) -> None:
    content = flat_read(repo_root, FRAMEWORK)

    require(
        content,
        (
            "o especialista entrega no retorno um esboço curto no formato"
            " definido pela Especificação do Produto do projeto, também"
            " copiado no Arquivo de Planejamento, sem criar arquivo"
            " provisório de documentação",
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


@pytest.mark.unit
def test_framework_numbering_has_no_duplicate_step_ids(repo_root: Path) -> None:
    content = read(repo_root, FRAMEWORK)
    steps = re.findall(r"^   (\d\.\d)\. ", content, flags=re.MULTILINE)
    assert len(steps) == len(set(steps)), "passos duplicados no Framework"
