"""Valida blocos de boilerplate compartilhados entre agentes do workflow."""

from pathlib import Path

import pytest


def extract_section(path: Path, heading: str, end_marker: str) -> str:
    """Extrai uma seção até a primeira linha que contém o marcador final."""

    lines = path.read_text(encoding="utf-8").replace("\r", "").splitlines()
    try:
        start = lines.index(heading)
    except ValueError:
        return ""

    try:
        end = next(
            index
            for index in range(start, len(lines))
            if lines[index] == end_marker
        )
    except StopIteration:
        end = len(lines)

    return "\n".join(lines[start : end + 1])


def extract_contrato(path: Path) -> str:
    """Extrai o Contrato Operacional até o separador de seção."""

    return extract_section(path, "## Contrato Operacional", "---")


def extract_evidencias_intro(path: Path) -> str:
    """Extrai a introdução de Evidências de Execução até o bloco de código."""

    lines = path.read_text(encoding="utf-8").replace("\r", "").splitlines()
    try:
        start = lines.index("## Evidências de Execução")
    except ValueError:
        return ""

    intro = []
    for line in lines[start:]:
        if line.startswith("```"):
            break
        intro.append(line)
    return "\n".join(intro)


def extract_regras_inviolaveis(path: Path) -> str:
    """Extrai o bloco Regras Invioláveis até o próximo heading ou separador."""

    lines = path.read_text(encoding="utf-8").replace("\r", "").splitlines()
    try:
        start = lines.index("## Regras Invioláveis")
    except ValueError:
        return ""

    end = len(lines)
    for index in range(start + 1, len(lines)):
        line = lines[index]
        if line.startswith("## ") or line == "---":
            end = index
            break

    return "\n".join(lines[start:end])


@pytest.mark.unit
def test_contrato_operacional_is_identical_between_specialists(
    repo_root: Path,
) -> None:
    """Cláusulas de boilerplate do Contrato Operacional por papel.

    Executores (front, dba, sec, eng-software, rev) compartilham o
    boilerplate comum e a cláusula enxuta de Testes de Validação de
    Produto; cláusulas exclusivas do papel são permitidas. O `qa` e o
    `curador-produto` mantêm a cláusula de navegação ao spec vigente,
    pois executam e mantêm as suítes.
    """

    agents_dir = repo_root / "harness-conf" / "agents"
    boilerplate_executores = (
        "- Persista o resultado no arquivo indicado, quando houver, e",
        "- Responda a quem o acionou.",
        "- Devolva pergunta, falha e decisão a quem o acionou.",
    )
    clausula_enxuta = (
        "não são sua ferramenta de trabalho individual",
        "testes pontuais locais",
    )
    for agent in ("dba", "front", "sec", "eng-software", "rev"):
        contrato = extract_contrato(agents_dir / f"{agent}.md")
        for bullet in boilerplate_executores:
            assert bullet in contrato, f"{agent}.md: falta {bullet!r}"
        for trecho in clausula_enxuta:
            assert trecho in contrato, f"{agent}.md: falta cláusula enxuta"

    # qa executa as suítes: precisa da cláusula de navegação ao spec.
    qa_content = (agents_dir / "qa.md").read_text(encoding="utf-8")
    assert "Localize a subseção" in qa_content, "qa"
    assert "sem presumir o nome ou a pasta do arquivo" in qa_content, "qa"


@pytest.mark.unit
def test_specialists_have_subagent_no_commit_rule(repo_root: Path) -> None:
    """Especialistas têm regra de subagente — não commitar."""

    agents_dir = repo_root / "harness-conf" / "agents"
    specialists = ("dba", "front", "qa", "sec", "rev")

    for agent in specialists:
        content = (agents_dir / f"{agent}.md").read_text(encoding="utf-8")
        assert "Subagente — não commitar" in content, (
            f"{agent}.md: falta regra 'Subagente — não commitar' "
            "no Contrato Operacional"
        )


@pytest.mark.unit
def test_evidencias_intro_is_identical_between_all_workflow_agents(
    repo_root: Path,
) -> None:
    """Introdução de Evidências é idêntica entre os seis agentes."""

    agents_dir = repo_root / "harness-conf" / "agents"
    baseline = extract_evidencias_intro(agents_dir / "eng-software.md")

    for agent in ("front", "qa", "sec", "dba", "rev"):
        current = extract_evidencias_intro(agents_dir / f"{agent}.md")
        assert current == baseline, (
            f"{agent}.md: Evidências intro divergiu do baseline "
            "(eng-software.md)"
        )

    assert "suítes por especialidade" in baseline
    assert "## Evidências de Testes — <fase>" in baseline
    assert "Preencha o marcador com o valor indicado por quem o acionou." in (
        baseline
    )
    assert "por conta própria" in baseline
    assert "na Construção" not in baseline
    assert "na Revisão" not in baseline
    assert "Evidências de Testes" in baseline
    assert "Evidências de Harness" not in baseline


@pytest.mark.unit
def test_commit_enabled_agents_reference_git_workflow_skill(
    repo_root: Path,
) -> None:
    """Apenas committers referenciam git-workflow."""

    agents_dir = repo_root / "harness-conf" / "agents"
    agents = ("eng-software", "curador-produto")

    for agent in agents:
        content = (agents_dir / f"{agent}.md").read_text(encoding="utf-8")
        assert "git-workflow-and-versioning" in content, (
            f"{agent}.md: não referencia git-workflow-and-versioning"
        )


@pytest.mark.unit
def test_five_agents_name_both_committers_consistently(repo_root: Path) -> None:
    agents_dir = repo_root / "harness-conf" / "agents"
    expected_phrase = (
        "Commitam só o `eng-software` (código, configuração e checkpoints do "
        "Arquivo de Planejamento) e o `curador-produto` (documentação e "
        "especificação que edita)"
    )
    expected_occurrences = {
        "sec": 2,
        "qa": 2,
        "rev": 2,
        "dba": 1,
        "front": 2,
    }

    for agent, occurrence_count in expected_occurrences.items():
        content = (agents_dir / f"{agent}.md").read_text(encoding="utf-8")
        normalized = " ".join(content.split())
        assert normalized.count(expected_phrase) == occurrence_count
        assert "`eng-software` é o único agente que commita" not in normalized


@pytest.mark.unit
def test_specialists_do_not_have_git_workflow_in_mandatory(
    repo_root: Path,
) -> None:
    """Especialistas não têm git-workflow na tabela de obrigatórias."""

    agents_dir = repo_root / "harness-conf" / "agents"
    specialists = ("dba", "front", "qa", "sec", "rev")

    for agent in specialists:
        content = (agents_dir / f"{agent}.md").read_text(encoding="utf-8")
        lines = content.replace("\r", "").splitlines()

        try:
            start = lines.index(
                "### Obrigatórias (carregar ANTES da capacidade indicada)"
            )
        except ValueError:
            continue

        end = len(lines)
        for index in range(start + 1, len(lines)):
            if lines[index].startswith("### "):
                end = index
                break

        mandatory_section = "\n".join(lines[start:end])
        assert "git-workflow-and-versioning" not in mandatory_section, (
            f"{agent}.md: git-workflow-and-versioning não deve estar "
            "na tabela de obrigatórias (especialistas não commitam)"
        )


@pytest.mark.unit
def test_specialists_have_regras_inviolaveis_block(repo_root: Path) -> None:
    """Agentes do workflow têm bloco Regras Invioláveis com ≤10 linhas."""

    agents_dir = repo_root / "harness-conf" / "agents"
    agents = ("dba", "front", "qa", "sec", "rev", "eng-software")

    for agent in agents:
        path = agents_dir / f"{agent}.md"
        block = extract_regras_inviolaveis(path)
        assert block, (
            f"{agent}.md: falta bloco '## Regras Invioláveis'"
        )

        rule_lines = [
            line
            for line in block.splitlines()
            if line.strip() and not line.startswith("## ")
        ]
        assert len(rule_lines) <= 10, (
            f"{agent}.md: Regras Invioláveis tem {len(rule_lines)} "
            "linhas (máximo 10)"
        )


@pytest.mark.unit
def test_dba_references_data_modeling_skill(repo_root: Path) -> None:
    """dba referencia a skill data-modeling."""

    content = (repo_root / "harness-conf" / "agents/dba.md").read_text(encoding="utf-8")
    assert "data-modeling" in content


@pytest.mark.unit
def test_rev_has_domain_skill_anchors(repo_root: Path) -> None:
    """rev tem âncoras às skills de domínio para revisão."""

    content = (repo_root / "harness-conf" / "agents/rev.md").read_text(encoding="utf-8")
    domain_skills = (
        "security-and-hardening",
        "data-modeling",
        "frontend-ui-engineering",
        "accessibility-audit",
        "tests-as-spec",
        "api-and-interface-design",
        "documentation-and-adrs",
        "docker-build-good-practices",
    )

    for skill in domain_skills:
        assert skill in content, (
            f"rev.md: falta âncora à skill '{skill}'"
        )


@pytest.mark.unit
def test_rev_is_read_only(repo_root: Path) -> None:
    """rev é read-only — nunca edita código em revisão."""

    content = (repo_root / "harness-conf" / "agents/rev.md").read_text(encoding="utf-8")
    assert "Read-only" in content or "read-only" in content
    assert "nunca editar código" in content or "nunca corrige" in content


@pytest.mark.unit
def test_eng_software_has_committer_unico_rule(repo_root: Path) -> None:
    """eng-software é o committer único do workflow."""

    content = (repo_root / "harness-conf" / "agents/eng-software.md").read_text(
        encoding="utf-8"
    )
    assert "Committer único" in content
    assert "git-workflow-and-versioning" in content


_REVIEW_CAN_READ = (
    "pode ler arquivos, dar parecer e usar bash para verificação pontual"
)
_REVIEW_CANNOT_RUN = "não pode rodar teste completo nem demorado"
_REVIEW_REASON = "o motivo é evitar execução longa"
_REVIEW_LITERALS = (_REVIEW_CAN_READ, _REVIEW_CANNOT_RUN, _REVIEW_REASON)
_SUPERSEDED_REVIEW = ("não executa teste algum", "só lê arquivos")
_FORBIDDEN_REV_TOKENS = {
    "devflow",
    "workflow",
    "fluxo",
    "fluxos",
    "fase",
    "fases",
    "etapa",
    "etapas",
    "plan/",
}


def _normalized(content: str) -> str:
    return " ".join(content.split())


def _contains_literal(content: str, literal: str) -> bool:
    """Aceita o literal ou a mesma frase com maiúscula inicial."""

    normalized = _normalized(content)
    capitalized = literal[:1].upper() + literal[1:]
    return literal in normalized or capitalized in normalized


def _require_literals(content: str, literals: tuple[str, ...]) -> None:
    for literal in literals:
        assert _contains_literal(content, literal), literal


def _reject_literals(content: str, literals: tuple[str, ...]) -> None:
    normalized = _normalized(content)
    for literal in literals:
        capitalized = literal[:1].upper() + literal[1:]
        assert literal not in normalized, literal
        assert capitalized not in normalized, capitalized


def _rev_text(repo_root: Path) -> str:
    return (repo_root / "harness-conf" / "agents" / "rev.md").read_text(
        encoding="utf-8"
    )


def _paragraph(content: str, needle: str) -> str:
    for block in content.replace("\r", "").split("\n\n"):
        if _contains_literal(block, needle):
            return block
    raise AssertionError(needle)


def _list_item(content: str, needle: str) -> str:
    lines = content.replace("\r", "").splitlines()
    start = next(index for index, line in enumerate(lines) if needle in line)
    while start > 0 and not lines[start].lstrip().startswith("- "):
        start -= 1
    end = start + 1
    while end < len(lines):
        if lines[end].lstrip().startswith("- ") or lines[end].startswith("## "):
            break
        if lines[end].strip() == "":
            break
        end += 1
    return "\n".join(lines[start:end])


def _tokens(content: str) -> set[str]:
    cleaned = "".join(
        char if char.isalnum() or char == "/" else " " for char in content.lower()
    )
    return set(cleaned.split())


def _assert_rev_window_stays_agnostic(content: str) -> None:
    assert _FORBIDDEN_REV_TOKENS.isdisjoint(_tokens(content))
    assert "`/plan`" not in content


@pytest.mark.unit
def test_rev_own_sections_state_current_review_rule(repo_root: Path) -> None:
    """Os trechos próprios do rev fecham a regra vigente."""

    content = _rev_text(repo_root)
    windows = (
        _paragraph(content, "executa testes, planeja"),
        _list_item(content, "responsabilidade do `qa`"),
    )
    for window in windows:
        _require_literals(window, _REVIEW_LITERALS)
        _reject_literals(window, _SUPERSEDED_REVIEW)
        _assert_rev_window_stays_agnostic(window)
    assert "responsabilidade do `qa`" in windows[1]
    assert "`/plan`" not in content


@pytest.mark.unit
def test_rev_bash_allows_spot_check_and_keeps_permission(
    repo_root: Path,
) -> None:
    """O bash faz verificação pontual e a permissão permanece."""

    content = _rev_text(repo_root)
    paragraph = _paragraph(content, "read/glob/grep/bash/edit")
    normalized = _normalized(paragraph)
    assert "verificação pontual" in normalized
    assert "suíte" in normalized
    assert "agregador" in normalized
    assert "teste completo e demorado" in normalized
    assert "não executa teste" not in normalized.lower()
    _assert_rev_window_stays_agnostic(paragraph)
    permission = content.split("permission:", 1)[1].split("\n---", 1)[0]
    assert "bash: allow" in permission
    assert "edit: allow" in permission


@pytest.mark.unit
def test_rev_coverage_item_uses_spot_check(repo_root: Path) -> None:
    """A cobertura permanece e não manda teste completo."""

    content = _rev_text(repo_root)
    item = _list_item(content, "Cobertura de testes ↔ requisitos")
    assert "Cobertura de testes ↔ requisitos" in item
    assert "verificação pontual" in _normalized(item)
    _reject_literals(
        item,
        ("só lê arquivos", "executar teste", "suíte", "agregador", "pytest"),
    )
    _assert_rev_window_stays_agnostic(item)
