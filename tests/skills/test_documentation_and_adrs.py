"""Guards da skill documentation-and-adrs (caso 5 da seção 7.4 do
ciclo; decisões P2/P3 e RC-05d).

Cobertura: ciclo esboço (na conversa, copiado no arquivo de
planejamento, sem arquivo provisório) e diagrama definitivo,
validação humana em mudança de alto nível, regeneração do artefato
gerado, disciplina de escrita sem `humanizer-br`, gatilhos de esboço
de diagrama e diagrama definitivo na description (RC-05d) e largura
de 120 colunas. Asserts literais: mexer no texto que o guard cita
quebra o teste.
"""

from pathlib import Path

import pytest

from guards_md import flat, read, require


@pytest.fixture
def skill_content(repo_root: Path) -> str:
    return read(repo_root, "harness-conf/skills/documentation-and-adrs/SKILL.md")


@pytest.mark.unit
def test_documentation_skill_has_sketch_cycle_and_writing_discipline(
    skill_content: str,
) -> None:
    content = flat(skill_content)

    require(
        content,
        (
            "produza um esboço curto do diagrama proposto e copie o"
            " esboço no arquivo de planejamento",
            "Em fluxo orquestrado, entregue o esboço pronto no retorno,"
            " e quem apresenta na conversa é o agente que conversa com"
            " o humano; em sessão direta, apresente-o na conversa",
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
    assert "humanizer-br" not in skill_content, "P3: não citar humanizer-br"


@pytest.mark.unit
def test_description_triggers_cover_sketch_and_final_diagram(
    skill_content: str,
) -> None:
    """RC-05d: a description dispara no ramo novo de esboço e diagrama
    definitivo, sem citar Mermaid nem C4."""
    frontmatter = skill_content.split("---", 2)[1]

    for trigger in ("esboço de diagrama", "diagrama definitivo"):
        assert trigger in frontmatter, f"trigger ausente: {trigger}"
    assert "Mermaid" not in frontmatter, "P6: agnóstico de formato"
    assert "C4" not in frontmatter, "P6: agnóstico de formato"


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
