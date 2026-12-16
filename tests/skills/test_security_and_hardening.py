"""Guards da skill security-and-hardening (P7-segurança do ciclo,
cobertura da seção 7.4).

Cobertura: as quatro perguntas de Shostack, a tabela STRIDE de
colunas fixas e a apresentação do threat model ao humano para
validação, mais a largura de 120 colunas. Asserts literais: mexer no
texto que o guard cita quebra o teste.
"""

from pathlib import Path

import pytest

from guards_md import flat, read, require


@pytest.fixture
def skill_content(repo_root: Path) -> str:
    return read(repo_root, "harness-conf/skills/security-and-hardening/SKILL.md")


@pytest.mark.unit
def test_security_skill_has_shostack_questions_and_stride_table(
    skill_content: str,
) -> None:
    content = flat(skill_content)

    require(
        content,
        (
            "Shostack's four questions",
            "What are we building?",
            "What can go wrong?",
            "What are we going to do about it?",
            "Did we do a good enough job?",
            "| ID | STRIDE | Componente | Vetor | Impacto | Mitigação |"
            " Risco residual |",
            "The threat model and the derived security requirements are"
            " always presented to the human for validation",
            "In an orchestrated flow, deliver the finished material in"
            " your return, and the agent talking to the human presents"
            " it; in a direct session, present it in the conversation",
        ),
        "security-and-hardening/SKILL.md",
    )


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
