"""Valida o conteúdo do agente devflow."""

import re
from pathlib import Path

import pytest


def devflow_content(repo_root: Path) -> str:
    """Lê o agente devflow como texto UTF-8."""

    return (repo_root / "harness-conf/agents/devflow.md").read_text(
        encoding="utf-8"
    )


def question_protocol_content(repo_root: Path) -> str:
    """Lê o protocolo compartilhado de perguntas."""

    return (repo_root / "harness-conf/skills/question-orchestration/SKILL.md").read_text(
        encoding="utf-8"
    )


def framework_content(repo_root: Path) -> str:
    """Lê o Framework commitado, fonte de verdade do desenvolvimento."""

    return (
        repo_root / "docs/specs/framework-desenvolvimento-agentico.md"
    ).read_text(encoding="utf-8")


@pytest.mark.unit
def test_devflow_has_mediation_section(repo_root: Path) -> None:
    assert "Função de mediação" in devflow_content(repo_root)


@pytest.mark.unit
def test_framework_agnosticism_does_not_name_devflow_in_specialists(
    repo_root: Path,
) -> None:
    content = framework_content(repo_root)

    assert "Apenas o `devflow` conhece o Fluxo." in content
    assert "não o mencionam e não encaminham pergunta nem falha a ele" in content
    assert "No Fluxo, o `devflow` sempre medeia." in content
    assert "o agente responde a quem o acionou e segue utilizável" in content


@pytest.mark.unit
def test_question_protocol_adapts_presentation_without_grill_me(
    repo_root: Path,
) -> None:
    content = question_protocol_content(repo_root)

    assert "Pergunta curta e objetiva" in content
    assert "Pergunta elaborada, múltipla ou volumosa" in content
    assert "grill-me" not in content


@pytest.mark.unit
def test_devflow_delegates_question_protocol_to_skill(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)

    assert "question-orchestration" in content
    assert "fonte única" in content
    assert "no máximo 4 perguntas por rodada" not in content


@pytest.mark.unit
def test_devflow_keeps_its_operational_mediation_controls(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)

    assert "grill-me" not in content
    assert "Checklist estrutural" in content
    assert "Máximo 2 rodadas" in content
    assert "Continuidade da mediação" in content
    assert re.search(
        r"Nunca encerre a mediação\s+por conta própria",
        content,
    ) is not None
    assert "`prompt-improver`" in content
    assert "autonomamente" in content
    assert "insumo original" in content
    assert "Não invente decisões" in content


@pytest.mark.unit
def test_devflow_does_not_reference_smart_planner(repo_root: Path) -> None:
    assert "smart-planner" not in devflow_content(repo_root)


@pytest.mark.unit
def test_framework_references_question_protocol_skill(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)

    assert "question-orchestration" in framework
    assert "Perguntas dos agentes passam pelo `devflow`." in framework
    assert "grill-me" not in framework.lower()


@pytest.mark.unit
def test_devflow_mediates_curator_ownership(repo_root: Path) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert "aciona e medeia a definição das diretrizes e regras de produto" in (
        normalized
    )
    assert "curador-produto" in content
    assert "não edita nem valida os artefatos das diretrizes e regras de produto" in (
        normalized
    )


@pytest.mark.unit
def test_devflow_mediates_product_rules_definition_without_editing_docs(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert "aciona e medeia a definição das diretrizes e regras de produto" in (
        normalized
    )
    assert "não edita nem valida os artefatos das diretrizes e regras de produto" in (
        normalized
    )
    assert "AGENTS.md" in content
    assert "docs/README.md" not in content
    assert '"*": allow' in content


@pytest.mark.unit
def test_devflow_contract_has_item_six(repo_root: Path) -> None:
    content = devflow_content(repo_root)
    assert re.search(r"^6\.", content, re.MULTILINE) is not None
    assert "Não precisa concluir a tarefa" in content


@pytest.mark.unit
def test_devflow_informs_spawned_agents_of_evidence_phase(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert (
        "informar a cada agente acionado o valor de `<fase>` do título "
        "`## evidências de testes — <fase>`, conforme definido pelo framework"
        in normalized
    )


@pytest.mark.unit
def test_devflow_contract_does_not_instruct_agents_to_use_grill_me(
    repo_root: Path,
) -> None:
    lines = devflow_content(repo_root).splitlines()
    try:
        start = next(
            index
            for index, line in enumerate(lines)
            if "Contrato com agentes spawnados" in line
        )
    except StopIteration:
        start = len(lines)

    contract_window = "\n".join(lines[start : start + 21])
    assert "grill-me" not in contract_window


@pytest.mark.unit
def test_devflow_construction_routes_product_rules_when_in_scope(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    lower = " ".join(content.lower().split())

    assert "evidências de harness" not in lower or "fase testes" in lower
    assert "sem modificações — harness não executado" not in content
    assert "`curador-produto`" in content
    assert "4.1" in content
    assert "`dba`" in content
    assert "`front`" in content
    assert "normaliza" in lower
    assert "se esse for o escopo" not in lower


@pytest.mark.unit
def test_devflow_validates_product_rules_before_scope_confirmation(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)

    assert "Verificação inicial das Diretrizes e Regras de Produto" in content
    assert "Ao receber uma solicitação e antes de confirmar ou completar o" in content
    assert (
        "Deseja transformar o escopo deste ciclo na definição das"
        in content
    )
    assert "Status: PLANEJAMENTO" in content
    assert "Se a resposta for sim" in content
    assert "curador-produto" in content
    assert "docs/README.md" not in content
    assert "Especificação do Produto" in content
    assert "Diretrizes e Regras de Produto" in content
    assert "### 1. INICIALIZAÇÃO" in content
    assert "### 2. PLANEJAMENTO" in content
    assert content.index("Verificação inicial das Diretrizes") < content.index(
        "### Definição de escopo antes do plano"
    )


@pytest.mark.unit
def test_devflow_distinguishes_missing_product_artifacts_from_gaps(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    verification = _slice(
        content,
        "### Verificação inicial das Diretrizes e Regras de Produto",
        "### Definição de escopo antes do plano",
    )
    normalized = " ".join(verification.lower().split())

    assert "artefatos estão ausentes" in normalized
    assert "deseja inicializar as diretrizes e regras de produto" in normalized
    assert "a partir dos templates" in normalized
    assert "personalizar" in normalized
    assert "se o curador informar uma lacuna" in normalized
    assert "deseja transformar o escopo deste ciclo na definição" in normalized


@pytest.mark.unit
def test_devflow_passes_creation_approval_to_curator_for_missing_artifacts(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert "com o sim, repasse ao curador o aval humano registrado" in normalized
    assert (
        "o curador executa o script `opencode-iniciar-diretrizes` sem exibir a mensagem"
        " de ausência"
    ) in normalized
    assert "pergunta do primeiro commit depois da criação dos arquivos" in normalized


@pytest.mark.unit
def test_devflow_initialization_table_distinguishes_absence_from_gap(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    initialization = _slice(content, "### 1. INICIALIZAÇÃO", "### 2. PLANEJAMENTO")

    assert "ausente" in initialization.lower()
    assert "lacuna" in initialization
    assert "inicialização" in initialization


@pytest.mark.unit
def test_devflow_forwards_curator_commit_question_to_human(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert "se o retorno do curador trouxer a pergunta do commit inicial" in normalized
    assert "repassa a pergunta ao humano, com os três caminhos criados" in normalized
    assert "não responde pelo humano" in normalized
    assert "não reaproveita o aval" in normalized
    assert "se a resposta for sim, retome o curador" in normalized
    assert "humano aprovou:" in normalized
    assert "repasse a recusa e retome o curador com ela" in normalized


@pytest.mark.unit
def test_framework_product_contract_describes_missing_artifact_setup(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)
    contract = _slice(
        framework,
        "#### 1. Diretrizes e Regras de Produto",
        "#### 2. Novo escopo",
    )
    initialization = _slice(
        framework,
        "1. **Inicialização**",
        "2. **Planejamento**",
    )
    normalized_contract = " ".join(contract.lower().split())
    normalized_initialization = " ".join(initialization.lower().split())

    assert "A fonte única dos templates fica em `harness-conf/templates/`." in framework
    for text in (normalized_contract, normalized_initialization):
        assert "artefatos" in text and "ausentes" in text
        assert "opencode-iniciar-diretrizes" in text
        assert "posso fazer o commit com os três arquivos criados?" in text
        assert "pasta do projeto é a raiz de um repositório git" in text
        assert "personalização por entrevista" in text


@pytest.mark.unit
def test_framework_committer_premise_matches_devflow_and_curator_rule(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)
    devflow = devflow_content(repo_root)
    premises = _slice(framework, "#### Premissas", "\n2. **Papel do `devflow`**")
    normalized_premises = " ".join(premises.split())
    shared_sentence = (
        "Committers do Fluxo: o `eng-software` commita código, configuração e os "
        "checkpoints do Arquivo de Planejamento; o `curador-produto` commita a "
        "documentação e a especificação que edita, inclusive o commit inicial das "
        "Diretrizes e Regras de Produto no repositório em que trabalha, quando a "
        "pasta do projeto é a raiz de um repositório git."
    )

    assert shared_sentence in " ".join(devflow.split())
    assert shared_sentence in normalized_premises
    assert (
        "Especialistas (`dba`, `sec`, `qa`, `front`, `rev`) apenas editam arquivos"
        in normalized_premises
    )
    assert (
        "Especialistas (`dba`, `sec`, `qa`, `front`, `rev`, `curador-produto`)"
        not in normalized_premises
    )
    assert "git-workflow-and-versioning" in normalized_premises
    assert "git push` sem confirmação explícita do humano" in normalized_premises


@pytest.mark.unit
def test_devflow_defines_two_committers_and_preserves_its_no_commit_rule(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.split())

    assert (
        "Committers do Fluxo: o `eng-software` commita código, configuração e os "
        "checkpoints do Arquivo de Planejamento; o `curador-produto` commita a "
        "documentação e a especificação que edita, inclusive o commit inicial das "
        "Diretrizes e Regras de Produto no repositório em que trabalha, quando a "
        "pasta do projeto é a raiz de um repositório git."
    ) in normalized
    assert "único committer" not in normalized
    assert "o `devflow` roteia e não commita" in normalized
    assert "o checkpoint do arquivo é delegado ao `eng-software`" in normalized.lower()


@pytest.mark.unit
def test_devflow_defines_scope_before_creating_plan(repo_root: Path) -> None:
    content = devflow_content(repo_root)

    assert "## Definição de escopo antes do plano" in content
    assert "Só depois que o humano confirmar que o escopo está definido" in content
    assert "crie o Arquivo de Planejamento com" in content
    assert "`Status: PLANEJAMENTO`" in content
    assert "registre nele o escopo recebido, a verificação das Diretrizes" in content


@pytest.mark.unit
def test_devflow_requires_human_confirmation_before_rereview(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.split())

    rereview = _slice(content, "#### Re-revisão", "#### Testes determinísticos")
    normalized_rereview = " ".join(rereview.lower().split())

    assert "a maior severidade define a transição" in normalized_rereview
    assert "na primeira revisão" in normalized_rereview
    assert (
        "bloqueante: depois de corrigido, aciona automaticamente a segunda revisão"
        in normalized_rereview
    )
    assert (
        "média, sem bloqueante: pergunta ao humano se haverá segunda revisão"
        in normalized_rereview
    )
    assert "somente baixas: segue em frente ou pergunta ao humano" in normalized_rereview
    assert "da segunda revisão em diante" in normalized_rereview
    assert "ausência de achados: encerra a etapa" in normalized_rereview
    assert (
        "bloqueante ou média: pergunta ao humano se haverá a próxima revisão"
        in normalized_rereview
    )
    assert "conjunto de baixas relevante" in normalized_rereview
    assert "resubmeter para revisão?" not in normalized
    assert "a contagem da série não reinicia" in normalized
    assert "humano controla as re-revisões que exigem decisão" in normalized


@pytest.mark.unit
def test_framework_classifies_findings_and_limits_autonomous_reviews(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)
    review = _slice(framework, "#### Revisão", "#### Testes")
    normalized = " ".join(review.lower().split())

    assert "bloqueante, média ou baixa" in normalized
    assert "a maior severidade define a transição" in normalized
    assert "na primeira revisão" in normalized
    assert "bloqueante: depois de corrigido, aciona automaticamente a segunda revisão" in (
        normalized
    )
    assert "média, sem bloqueante: pergunta ao humano se haverá segunda revisão" in (
        normalized
    )
    assert "somente baixas: segue em frente ou pergunta ao humano" in normalized
    assert "da segunda revisão em diante" in normalized
    assert "ausência de achados: encerra a etapa" in normalized
    assert "bloqueante ou média: pergunta ao humano se haverá a próxima revisão" in (
        normalized
    )
    assert "conjunto de baixas relevante" in normalized
    assert "todo achado de revisão recebe uma classificação de severidade" in (
        normalized
    )


@pytest.mark.unit
def test_framework_defines_change_record_before_plan_deletion(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)
    record = _slice(framework, "### Registro de alterações", "## Ideação")
    normalized_record = " ".join(record.lower().split())
    plan = _slice(
        framework,
        "#### 3. Arquivo de Planejamento",
        "##### Formato do arquivo",
    )
    finalization = framework.split(
        "7.3. **Conclusão, registro e exclusão do planejamento**",
        1,
    )[1]
    normalized_finalization = " ".join(finalization.lower().split())

    assert (
        "arquivo próprio e uma entrada no índice do destino definido pelo projeto"
        in normalized_record
    )
    assert "esse elemento é o único referenciado aqui" in normalized_record
    assert "é um resumo histórico" in normalized_record
    assert "docs/changes/" not in normalized_record
    assert "não é um plano de execução, adr ou especificação executável" not in (
        normalized_record
    )
    assert "todo registro identifica ao menos uma pessoa" in normalized_record
    assert "não reproduz o conteúdo operacional do ciclo" not in normalized_record
    assert "temporário durante o ciclo" in " ".join(plan.lower().split())
    assert "autorização de finalização" in normalized_finalization
    assert "sem pedido separado" in normalized_finalization
    assert (
        "conferir tamanho e conteúdo proibido antes de commitar"
        in normalized_finalization
    )
    assert (
        normalized_finalization.index("transformar o plano temporário")
        < normalized_finalization.index("atualizar ou criar o índice")
        < normalized_finalization.index("verificar o registro e o índice")
        < normalized_finalization.index("excluir o arquivo de planejamento")
    )


@pytest.mark.unit
def test_framework_defers_final_tests_until_accumulated_cycle_is_ready(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)
    tests = _slice(framework, "#### Testes", "### Fluxo das Etapas/Fases")
    normalized = " ".join(tests.lower().split())

    assert (
        "a execução final acontece somente depois de todas as construções "
        "e revisões"
    ) in normalized
    assert "o resultado é um conjunto de evidências sobre a implementação" in (
        normalized
    )
    assert "conjunto acumulado de alterações" in normalized
    assert "se encontrar problemas, o fluxo volta para construção, passa pela revisão e" in (
        normalized
    )
    assert "não é repetida a cada correção pequena" in normalized
    assert "depois de duas execuções finais com falha" in normalized
    assert "pergunta se realiza uma nova rodada ou se faz outra intervenção" in (
        normalized
    )
    assert "qualquer falha" in normalized


@pytest.mark.unit
def test_framework_construction_requires_targeted_tests_before_final_suite(
    repo_root: Path,
) -> None:
    framework = framework_content(repo_root)
    construction = _slice(framework, "#### Construção", "#### Revisão")
    normalized = " ".join(construction.lower().split())

    assert (
        "durante a construção e as correções, o executor aplica tdd e roda "
        "testes pontuais relacionados às próprias modificações."
    ) in normalized
    assert (
        "esses testes são incluídos junto com o artefato alterado e verificam "
        "a regressão local."
    ) in normalized
    assert (
        "a suíte completa não é executada durante a construção nem a cada "
        "correção."
    ) in normalized
    assert (
        "ela roda somente na execução final da fase de testes, depois de todas "
        "as construções e revisões, sobre o conjunto acumulado de alterações "
        "do ciclo."
    ) in normalized


@pytest.mark.unit
def test_review_diagrams_show_the_automatic_second_review_rule(
    repo_root: Path,
) -> None:
    diagram_paths = (
        repo_root / "docs/specs/svgImage/FluxoDesenvolvimento.svg",
        repo_root / "docs/specs/svgImage/FluxoDetalhado.svg",
    )

    for path in diagram_paths:
        content = path.read_text(encoding="utf-8")
        normalized = " ".join(content.lower().split())
        assert "autoriza cada nova revisão" not in normalized
        assert "nova revisão só com autorização humana" not in normalized

    flow = diagram_paths[0].read_text(encoding="utf-8").lower()
    assert "um bloqueante corrigido aciona automaticamente a segunda" in (
        flow
    )
    assert "após duas execuções finais com falha" in flow
    assert "nova rodada ou outra intervenção antes da terceira" in flow


@pytest.mark.unit
def test_devflow_requires_deterministic_retries_and_blocks_finalization(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    tests = _slice(content, "### 6. TESTES", "## Fluxo posterior — FINALIZAÇÃO")
    normalized = " ".join(tests.lower().split())
    gates = _slice(content, "#### Testes determinísticos", "---")
    normalized_gates = " ".join(gates.lower().split())
    normalized_file = " ".join(content.lower().split())

    assert "a execução final acontece somente depois de todas as construções e revisões" in (
        normalized
    )
    assert "a execução final avalia o conjunto acumulado de alterações do ciclo" in (
        normalized
    )
    assert "não é repetida a cada correção pequena" in normalized
    assert "se encontrar problemas, o fluxo volta para construção, passa pela revisão" in (
        normalized
    )
    assert "depois de duas execuções finais com falha" in normalized
    assert "pergunta se realiza uma nova rodada ou se faz outra intervenção" in (
        normalized
    )
    assert "qualquer falha" in normalized
    assert "sem aprovação dos testes" in normalized
    assert "três falhas consecutivas" not in normalized
    assert "análise diagnóstica adicional" not in normalized
    assert "sempre que se desenvolve funcionalidade" not in normalized
    assert "a execução final avalia o conjunto acumulado de alterações do ciclo" in (
        normalized_gates
    )
    assert "retorna à construção, passa pela revisão e só então retorna a testes" in (
        normalized_gates
    )
    assert "depois de duas execuções finais com falha" in normalized_gates
    assert "pergunta se realiza uma nova rodada ou se faz outra intervenção" in (
        normalized_gates
    )
    assert "três falhas consecutivas" not in normalized_file
    assert "análise diagnóstica adicional" not in normalized_file
    assert "não recebe permissão de terminal" not in normalized_file
    assert "não commita" in normalized_file


@pytest.mark.unit
def test_devflow_mediates_the_three_option_refactoring_gate(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert "gate de refatoração" in normalized
    assert "manter o plano e ajustar apenas a implementação" in normalized
    assert "aprovar um ajuste mínimo do plano e registrá-lo" in normalized
    assert "retornar ao planejamento" in normalized
    assert "medeia a decisão" in normalized
    assert "executor não escolhe" in normalized
    assert "só prossegue depois da resposta humana" in normalized


@pytest.mark.unit
def test_devflow_does_not_silently_skip_agent_failures(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.lower().split())

    assert "falha de agente" in normalized
    assert "não pode ser pulada silenciosamente" in normalized
    assert "corrigir e retentar" in normalized
    assert "encaminhe o trabalho a outro agente" in normalized
    assert "pular com registro" not in normalized


@pytest.mark.unit
def test_devflow_has_human_stop_gate_for_finalization_revalidation(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.split())

    assert '"Continuar a revalidação?"' in normalized
    assert "interromper o Fluxo" in normalized
    assert "registrar as lacunas restantes" in normalized
    assert "preservar o Arquivo de Planejamento" in normalized


@pytest.mark.unit
def test_devflow_applies_instance_policy(repo_root: Path) -> None:
    content = devflow_content(repo_root)
    normalized = " ".join(content.split())

    assert "unidade de trabalho coerente" in content
    assert (
        "**Criar** para toda revisão, sem reutilizar a instância do executor"
        in normalized
    )
    assert (
        "Quando houver dúvida entre reutilizar e criar, crie uma instância nova"
        in normalized
    )
    assert "Só faça o spawn ou a retomada depois" in content


@pytest.mark.unit
def test_scope_workflow_is_independent_and_has_no_plan_contract(
    repo_root: Path,
) -> None:
    content = (
        repo_root / "docs" / "specs" / "workflow-definicao-escopo.md"
    ).read_text(encoding="utf-8")
    normalized = " ".join(content.split())

    assert "devflow" not in content
    assert "Arquivo de Planejamento" not in content
    assert "seção Definição de Escopo da Especificação do Produto" in content
    assert "nenhum arquivo é criado" in normalized


@pytest.mark.unit
def test_framework_links_scope_workflow_from_ideation(
    repo_root: Path,
) -> None:
    content = framework_content(repo_root)
    normalized = " ".join(content.split())

    assert "[Consultar o Fluxo de Definição de Escopo]" in content
    assert "./workflow-definicao-escopo.md" in content
    assert "O plano só nasce depois dessa definição." in normalized


@pytest.mark.unit
def test_devflow_findings_flow_rev_to_specialist(repo_root: Path) -> None:
    content = devflow_content(repo_root)

    assert "rev" in content
    assert "especialista" in content
    assert "achado" in content.lower()
    assert "nova instância" in content


@pytest.mark.unit
def test_devflow_no_debug_mode_or_legacy_references(repo_root: Path) -> None:
    content = devflow_content(repo_root)

    assert "Modo Debug" not in content
    assert "DevFlowNotes" not in content
    assert "val-harness" not in content
    assert "curador-produto-editor" not in content


@pytest.mark.unit
def test_devflow_evidence_validated_at_end_of_test_phase(
    repo_root: Path,
) -> None:
    content = devflow_content(repo_root)
    lower = " ".join(content.lower().split())

    assert "curador-produto" in content
    assert "testes-produto" in content
    assert "roteador" in lower
    assert "delegação máxima aos subagentes" in lower
    assert "bash: allow" in lower
    assert "websearch: allow" in lower
    assert "roteador stateless" not in lower
    assert "val-harness" not in content
    assert "re-executar" in lower


@pytest.mark.unit
def test_devflow_routes_suite_failure_by_specialty(repo_root: Path) -> None:
    content = devflow_content(repo_root)
    lower = " ".join(content.lower().split())

    assert "backend" in lower and "eng-software" in lower
    assert "dados" in lower and "dba" in lower
    assert "segurança" in lower and "sec" in lower
    assert "frontend" in lower and "front" in lower


def model_selection_window(repo_root: Path) -> str:
    """Extrai a janela da seção 'Seleção de modelo por fase'."""

    lines = devflow_content(repo_root).splitlines()
    try:
        start = next(
            index
            for index, line in enumerate(lines)
            if "Seleção de modelo por fase" in line
        )
    except StopIteration:
        pytest.fail("seção 'Seleção de modelo por fase' ausente no devflow")
    return "\n".join(lines[start : start + 30])


@pytest.mark.unit
def test_devflow_model_selection_suggests_pattern_and_allows_choice(
    repo_root: Path,
) -> None:
    window = model_selection_window(repo_root)
    lower = " ".join(window.lower().split())

    assert "sugere um padrão" in lower
    assert "planejamento, execução, testes e revisão" in lower
    assert "define como preferir" in lower
    assert "arranjo próprio" in lower
    assert "mapa combinado" in lower


@pytest.mark.unit
def test_devflow_model_selection_has_no_rigid_numbered_menu(
    repo_root: Path,
) -> None:
    window = model_selection_window(repo_root)

    assert "1-VALIDAÇÃO" not in window
    assert "7-FINALIZAÇÃO" not in window
    assert "Modelo atual para todas as fases" not in window
    assert re.search(r"^1\. ", window, re.MULTILINE) is None


@pytest.mark.unit
def test_devflow_model_selection_keeps_pause_before_model_change(
    repo_root: Path,
) -> None:
    window = model_selection_window(repo_root)
    lower = " ".join(window.lower().split())

    assert "pausa antes de fases" in lower
    assert "`/model`" in window
    assert "`model`" in window
    assert "solicite a troca ao humano" in lower


_REVIEW_CAN_READ = (
    "pode ler arquivos, dar parecer e usar bash para verificação pontual"
)
_REVIEW_CANNOT_RUN = "não pode rodar teste completo nem demorado"
_REVIEW_REASON = "o motivo é evitar execução longa"
_PLAIN_LANGUAGE = "linguagem comum"
_TRANSLATES_INTERNAL = "traduz número interno"
_DOES_NOT_PASTE = "não cola o arquivo"
_PLANS_FOLDER = "os planos ficam na pasta `plan/`"
_FOLDER_TOKEN = "`plan/`"
_LEGACY_FOLDER_TOKEN = "`/plan`"
_CREATE_PLAN = "crie o Arquivo de Planejamento com"
_SUPERSEDED_REVIEW = ("não executa teste algum", "só lê arquivos")
_STEP_BANS = (
    _REVIEW_CAN_READ,
    _REVIEW_CANNOT_RUN,
    _REVIEW_REASON,
    "testes-produto",
    "executar teste",
    "execute os testes",
    "pytest",
    "suíte",
    "agregador",
)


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


def _slice(content: str, start: str, end: str | None = None) -> str:
    assert start in content, start
    start_index = content.index(start)
    if end is None:
        return content[start_index:]
    remainder = content[start_index + len(start) :]
    assert end in remainder, end
    return content[start_index : start_index + len(start) + remainder.index(end)]


def _paragraph(content: str, needle: str) -> str:
    for block in re.split(r"\n\s*\n", content.replace("\r", "")):
        if _contains_literal(block, needle):
            return block
    raise AssertionError(needle)


def _sentence(content: str, needle: str) -> str:
    for sentence in re.split(r"(?<=[.!?])\s+", _normalized(content)):
        if _contains_literal(sentence, needle):
            return sentence
    raise AssertionError(needle)


@pytest.mark.unit
def test_review_phase_states_current_rule_and_steps_only_point(
    repo_root: Path,
) -> None:
    """A fase Revisão declara a regra vigente; os passos só apontam."""

    framework = framework_content(repo_root)
    review = _slice(framework, "#### Revisão", "#### Testes")
    _require_literals(
        review,
        (_REVIEW_CAN_READ, _REVIEW_CANNOT_RUN, _REVIEW_REASON),
    )
    _reject_literals(review, _SUPERSEDED_REVIEW)

    for step in (
        _slice(framework, "3.1. **Revisão e achados**", "3.2. **"),
        _slice(framework, "5.1. **Revisão e achados**", "5.2. **"),
    ):
        _reject_literals(step, _STEP_BANS)

    assert "#### Testes" in framework
    execution = _slice(framework, "6.1. **Execução e evidência**", "6.2. **")
    assert "`qa`" in execution
    assert "testes-produto" in execution


@pytest.mark.unit
def test_plan_section_names_folder_and_keeps_format(repo_root: Path) -> None:
    """A seção 3 nomeia `plan/` e mantém o formato já definido."""

    framework = framework_content(repo_root)
    section = _slice(framework, "#### 3. Arquivo de Planejamento", "### Etapas/Fases")
    _require_literals(section, (_PLANS_FOLDER,))
    assert "planning-and-task-breakdown" in section
    assert "`Status` no topo" in section
    assert "## Perguntas" in section
    assert "## Evidências de Testes — <fase>" in section
    assert "o executor e o modelo utilizados nos registros de trabalho" in section
    assert "o histórico das alterações relevantes" in section
    folder_sentence = _sentence(section, _PLANS_FOLDER)
    assert _FOLDER_TOKEN in folder_sentence
    assert _LEGACY_FOLDER_TOKEN not in section
    assert _LEGACY_FOLDER_TOKEN not in _slice(framework, "#### Fluxo Detalhado")


@pytest.mark.unit
def test_devflow_plan_section_knows_format_and_folder(repo_root: Path) -> None:
    """O devflow lista o formato da seção 3 e a pasta `plan/`."""

    content = devflow_content(repo_root)
    section = _slice(
        content,
        "## Arquivo de planejamento",
        "## Contrato com agentes spawnados",
    )
    _require_literals(section, (_PLANS_FOLDER,))
    assert "planning-and-task-breakdown" in section
    assert "`Status` no topo" in section
    assert "## Perguntas" in section
    assert "## Evidências de Testes — <fase>" in section
    assert "o executor e o modelo" in section
    assert "o histórico" in section
    folder_sentence = _sentence(section, _PLANS_FOLDER)
    assert _FOLDER_TOKEN in folder_sentence
    assert _LEGACY_FOLDER_TOKEN not in section
    assert _CREATE_PLAN not in _normalized(section)
    normalized = _normalized(content)
    assert (
        "Não executar suítes por especialidade na Construção "
        "nem na Revisão da Construção"
    ) in normalized
    assert "`Status: PLANEJAMENTO`" in content
    assert "apenas o campo `Status`" in normalized


@pytest.mark.unit
def test_devflow_creates_plan_in_folder_without_duplicating_phrase(
    repo_root: Path,
) -> None:
    """A criação fica na definição de escopo e usa `plan/`."""

    content = devflow_content(repo_root)
    scope = _slice(
        content,
        "### Definição de escopo antes do plano",
        "## Arquivo de planejamento",
    )
    assert _CREATE_PLAN in scope
    assert _FOLDER_TOKEN in _sentence(scope, _CREATE_PLAN)
    plan_section = _slice(
        content,
        "## Arquivo de planejamento",
        "## Contrato com agentes spawnados",
    )
    assert _CREATE_PLAN not in _normalized(plan_section)


@pytest.mark.unit
def test_framework_plan_presentation_is_plain_language(
    repo_root: Path,
) -> None:
    """O recorte do plano é apresentado em linguagem comum."""

    framework = framework_content(repo_root)
    paragraph = _paragraph(framework, "apresenta ao humano o recorte")
    _require_literals(
        paragraph,
        (_PLAIN_LANGUAGE, _TRANSLATES_INTERNAL, _DOES_NOT_PASTE),
    )
    step = _slice(framework, "3.3. **Aprovação e transição**", "4. **Construção**")
    _reject_literals(
        step,
        (_PLAIN_LANGUAGE, _TRANSLATES_INTERNAL, _DOES_NOT_PASTE),
    )


@pytest.mark.unit
def test_devflow_presents_consolidated_plan_in_plain_language(
    repo_root: Path,
) -> None:
    """O plano consolidado segue a mesma apresentação do framework."""

    content = devflow_content(repo_root)
    paragraph = _paragraph(content, "apresenta o plano consolidado")
    _require_literals(
        paragraph,
        (_PLAIN_LANGUAGE, _TRANSLATES_INTERNAL, _DOES_NOT_PASTE),
    )
    approval = _sentence(content, "plano apresentado na conversa")
    assert "não do arquivo" in approval
    _reject_literals(
        approval,
        (_PLAIN_LANGUAGE, _TRANSLATES_INTERNAL, _DOES_NOT_PASTE),
    )
