"""Contrato dos executores: instruções e suítes por especialidade."""

from pathlib import Path

import pytest

EXECUTORS = ("dba", "front", "rev", "eng-software", "qa", "sec")
INSTRUCTION_AGENTS = (*EXECUTORS, "curador-produto", "devflow")
SPEC_AGENTS = (*EXECUTORS, "curador-produto")


def _strip_devflow_instruction_block(content: str) -> str:
    """Remove o bloco `#### devflow` das Instruções por Agente do template."""

    lines = content.replace("\r", "").splitlines()
    if "#### devflow" not in lines:
        return content
    start = lines.index("#### devflow")
    end = next(
        (
            index
            for index in range(start + 1, len(lines))
            if lines[index].startswith("#### ")
        ),
        len(lines),
    )
    return "\n".join(lines[:start] + lines[end:])


def _agent_text(repo_root: Path, name: str) -> str:
    return (repo_root / "harness-conf/agents" / f"{name}.md").read_text(
        encoding="utf-8"
    )


def _flat(text: str) -> str:
    return " ".join(text.lower().split())


@pytest.mark.unit
def test_executors_do_not_run_suites_in_construction_or_review(
    repo_root: Path,
) -> None:
    forbidden = (
        "localize o harness no agents.md",
        "leia o prompt e execute",
        "execute o script indicado no agents.md",
        "na construção e na revisão da",
    )
    for name in EXECUTORS:
        lower = _agent_text(repo_root, name).lower()
        for phrase in forbidden:
            assert phrase not in lower, f"{name}.md ainda cita: {phrase}"


@pytest.mark.unit
def test_agents_consult_own_instructions_when_used(
    repo_root: Path,
) -> None:
    for name in INSTRUCTION_AGENTS:
        content = _flat(_agent_text(repo_root, name))
        assert "instruções por agente" in content, name
        assert "sempre que" in content and "for utilizado" in content, name
        assert "antes de executar a tarefa" in content, name
        assert "procure instruções específicas" in content, name
        assert "sem instruções a pedido do humano" in content, name


@pytest.mark.unit
def test_devflow_consults_own_instructions_when_used(
    repo_root: Path,
) -> None:
    content = _flat(_agent_text(repo_root, "devflow"))

    assert "instruções por agente" in content
    assert "sempre que" in content and "for utilizado" in content
    assert "antes de executar a tarefa" in content
    assert "procure instruções específicas" in content
    assert "sem instruções a pedido do humano" in content


@pytest.mark.unit
def test_specialists_return_to_caller_without_naming_devflow(
    repo_root: Path,
) -> None:
    specialists = (*EXECUTORS, "curador-produto")
    for name in specialists:
        content = _agent_text(repo_root, name)
        assert "devflow" not in content.lower(), name
        assert "quem o acionou" in content.lower(), name

    silent = (
        repo_root
        / "harness-conf/agents/default-artifacts"
        / "diretrizes-regras-produto-agents-md-template.md",
        repo_root
        / "harness-conf/agents/default-artifacts"
        / "doc-readme-template.md",
    )
    for path in silent:
        content = path.read_text(encoding="utf-8")
        # A subseção `#### devflow` do template de diretrizes é a exceção
        # documentada: descreve a rotina do próprio roteador. Fora dela,
        # nenhum template nomeia o devflow.
        if path.name == "diretrizes-regras-produto-agents-md-template.md":
            content = _strip_devflow_instruction_block(content)
        assert "devflow" not in content.lower(), path.name


@pytest.mark.unit
def test_executors_resolve_suite_spec_via_agents_link(
    repo_root: Path,
) -> None:
    # Executores: cláusula enxuta — as suítes não são ferramenta
    # individual; testes pontuais locais durante a construção.
    for name in ("dba", "front", "rev", "eng-software", "sec"):
        content = _agent_text(repo_root, name)
        lower = _flat(content)
        assert "Testes de Validação de Produto" in content, name
        assert "AGENTS.md" in content, name
        assert "Diretrizes e Regras de Produto" in content, name
        assert "subseção" in lower, name
        assert "não são sua ferramenta de trabalho individual" in lower, name
        assert "testes pontuais locais" in lower, name
        assert "docs/README.md" not in content, name
        assert "docs/testes-validacao-produto.md" not in content, name

    # qa e curador-produto: cláusula de navegação ao spec vigente.
    for name in ("qa", "curador-produto"):
        content = _agent_text(repo_root, name)
        lower = _flat(content)
        assert "Testes de Validação de Produto" in content, name
        assert "AGENTS.md" in content, name
        assert "Diretrizes e Regras de Produto" in content, name
        assert "subseção" in lower, name
        assert "referenciado" in lower or "referência" in lower, name
        assert "docs/README.md" not in content, name
        assert "docs/testes-validacao-produto.md" not in content, name


@pytest.mark.unit
def test_key_agents_declare_two_test_levels(repo_root: Path) -> None:
    for name in ("devflow", "qa", "eng-software", "curador-produto"):
        lower = _flat(_agent_text(repo_root, name))
        assert lower.count("dois níveis de teste") == 1, name
        assert "testes da aplicação" in lower, name
        assert "testes dos scripts" in lower, name
        assert "somente quando os scripts mudam" in lower, name


@pytest.mark.unit
def test_key_agents_use_final_suite_policy_without_legacy_echo(
    repo_root: Path,
) -> None:
    qa = _agent_text(repo_root, "qa")
    qa_execution = qa.split("### 3. Executar testes", 1)[1].split(
        "## Limites", 1
    )[0]
    eng_scripts = _agent_text(repo_root, "eng-software").split(
        "**Scripts de testes-produto**", 1
    )[1].split("---", 1)[0]
    curador_orientation = _agent_text(repo_root, "curador-produto").split(
        "**Orientação ao humano na entrevista**", 1
    )[1].split("**Entrevista**", 1)[0]

    for content in (qa_execution, eng_scripts, curador_orientation):
        lower = _flat(content)
        assert "dois níveis de teste" in lower
        assert "testes da aplicação" in lower
        assert "testes dos scripts" in lower
        assert "somente quando os scripts mudam" in lower
        assert "sempre que se desenvolve funcionalidade" not in lower

    assert "reexecução obrigatória" not in _flat(qa_execution)
    assert "reexecute os testes automáticos determinísticos" not in _flat(
        qa_execution
    )
    assert "não execute suítes por especialidade por conta própria" in _flat(qa)
