Status: PLANEJAMENTO

# Ajuste do repo ao framework novo (bundle master-nova)

## Overview

Escopo confirmado pelo humano em 2026-10-25. O repo implementa o framework
de desenvolvimento (agentes e artefatos que distribui) e se desenvolve por
ele; o ciclo cobre três frentes:

1. Implementar o framework nos agentes: auditar divergências entre o
   framework novo (`docs/framework-desenvolvimento-agentico.md`, pós-merge)
   e a implementação (`harness-conf/agents/`, workflows, spec local de
   testes por especialidade, Instruções por Agente) e implementar o que
   faltar. Inclui os três pontos menores aprovados: subseções de Instruções
   por Agente para devflow, analista e revisor-historia; âncoras internas do
   framework; redação da pasta de planos (plan/, não /plan).
2. Adotar as novidades de produto: Registro de Alterações. O curador edita
   a Especificação do Produto (`docs/README.md`) com aprovação humana por
   seção; destino `docs/changes/`.
3. Validar: suíte completa na fase de Testes sobre o repo pós-merge já com
   os ajustes.

Origem: pedido do humano com a bundle
`C:\Users\Vitor\Downloads\master-nova.bundle`.

## Verificação das Diretrizes

Curador-produto, 2026-10-25: sem lacunas bloqueantes; uma média (elemento
Registro de Alterações não previsto na Especificação do Produto; tratado na
frente 2) e três baixas (incluídas na frente 1). Detalhe completo em
`plan/analise-diferencas-framework.md`, seção "Verificação das Diretrizes".

## Decisões

- Merge da bundle: sem fast-forward (fast-forward impossível; humano
  escolheu merge comum entre as opções apresentadas). Merge commit aplicado
  sem conflitos.
- Pontos menores apontados pelo curador: corrigir dentro deste ciclo.
- Registro de Alterações: adotar (frente 2).
- Escopo nas três frentes: confirmado pelo humano.
- Mapa de modelos: glm-flash (Z.AI) nas execuções; modelo corrente
  (glm-5.3) nas demais etapas (orquestração, planejamento, testes,
  revisão, curadoria). Definido pelo humano em 2026-10-25.

## Mapa de modelos

- Execuções (Construção e operações técnicas correlatas): glm-flash
  (Z.AI).
- Demais etapas (orquestração, planejamento, testes, revisão,
  curadoria): modelo corrente (zai-coding-plan/glm-5.3).
- Aplicação: parâmetro `model` da tool task em cada acionamento; sem
  pausa manual. Se o ref do modelo falhar no primeiro spawn de execução,
  tentar variante de provider antes de escalar ao humano.

## Registros de trabalho

- 2026-10-25 · devflow · zai-coding-plan/glm-5.3 · inicialização,
  verificação, mediação de escopo e criação deste plano.
- 2026-10-25 · eng-software · zai-coding-plan/glm-5.3 · análise da bundle,
  merge --no-ff; detalhe em `plan/analise-diferencas-framework.md`.
- 2026-10-25 · curador-produto · zai-coding-plan/glm-5.3 · verificação
  inicial das diretrizes; detalhe no mesmo artefato.
- 2026-10-25 · revisor-comunicacao · zai-coding-plan/glm-5.3 · pré-envio
  das mensagens decisórias ao humano.
- 2026-10-25 · eng-software · zai-coding-plan/glm-5.3 · planejamento da
  frente 1 em modo leitura: auditoria de aderência pós-merge (8 divergências,
  tabela na Task List), Task List com 8 tasks e 3 checkpoints, seção Regras de
  Produto iniciada, avaliação de segurança (sem matéria para sec). Skills:
  planning-and-task-breakdown.

## Registro de instâncias

- eng-software (integração da bundle): instância única reutilizada entre a
  análise e o merge (mesma unidade de trabalho, continuação direta, estado
  confiável).
- curador-produto (verificação das diretrizes): instância nova, papel
  distinto de leitura.
- revisor-comunicacao (pré-envio): instância nova por rodada.
- Próximos spawns: decidir reutilizar/criar por unidade de trabalho e
  registrar aqui (papel, último handoff, motivo).

## Task List

Plano da frente 1 (implementar o framework nos agentes), produzido pela skill
`planning-and-task-breakdown`. Auditoria em modo leitura sobre o estado pós-merge
`1a2e861f` (inclui os 4 commits locais em `revisor-comunicacao.md` e
`AGENTS.base.md`, sem conflito com as regras novas: régua de volume no revisor de
comunicação e seção "Ferramenta de pergunta" no base).

### Tabela de divergências (auditoria pós-merge)

Regras novas ou alteradas do framework vs. artefatos da implementação:

<table>
<tr>
<th>ID</th><th>Regra do framework novo</th><th>Artefato auditado</th><th>Situação</th>
</tr>
<tr>
<td>D1</td>
<td>Severidades e re-revisão (fase Revisão; passos 3.1/3.2, 5.1/5.2; contagem
da série não reinicia)</td>
<td><code>harness-conf/agents/devflow.md</code></td>
<td>
<strong>Diverge</strong> (alta): mantém o modelo antigo em 5 trechos — seção
"Re-revisão" (pergunta sempre; "Somente uma resposta afirmativa... em cada
ocorrência"), passo 3.3 da tabela e parágrafo da seção 3, frase "Quando a revisão
estiver sem achados bloqueantes...", itens pós-correção da seção 5, bullet de
Governança "Humano controla re-revisões". Falta a regra da contagem da série (5.2).
</td>
</tr>
<tr>
<td>D2</td>
<td>Execução final única com gate de 2 falhas (fase Testes; passo 6.3)</td>
<td><code>harness-conf/agents/devflow.md</code></td>
<td>
<strong>Diverge</strong> (alta): seção "Testes determinísticos" e texto da seção 6
mandam reexecutar após cada correção, usam gate de "três falhas consecutivas" da
mesma falha com "análise diagnóstica adicional" e não passam pela Revisão antes de
retornar a Testes.
</td>
</tr>
<tr>
<td>D3</td>
<td>Registro de Alterações na finalização (seção "Registro de alterações";
Arquivo de Planejamento; passo 7.3)</td>
<td><code>harness-conf/agents/devflow.md</code>;
<code>harness-conf/agents/curador-produto.md</code></td>
<td>
<strong>Diverge</strong> (média): devflow pergunta apenas "Excluir plano e artefatos
auxiliares?" (sem autorização de finalização com registro/índice/verificação; ciclo
de vida do plano cita só "encerramento com autorização humana"); curador-produto não
tem capacidade de transformar plano em registro histórico nem de atualizar/verificar
índice.
</td>
</tr>
<tr>
<td>D4</td>
<td>Política de execução final única no elemento Testes por Especialidade
(template novo da bundle)</td>
<td><code>docs/testes-por-especialidade.md</code></td>
<td>
<strong>Diverge</strong> (média): item 1 de "Dois níveis de teste" mantém "sempre
que uma funcionalidade é desenvolvida", sem execução final única, sem retorno pela
Revisão e sem gate de 2 execuções finais. O template
<code>default-artifacts/testes-por-especialidade-template.md</code> já foi
atualizado pela bundle.
</td>
</tr>
<tr>
<td>D5</td>
<td>Mesma política refletida nos agentes que executam suítes</td>
<td><code>harness-conf/agents/qa.md</code></td>
<td>
<strong>Diverge</strong> (baixa): capacidade 3 repete "sempre que se desenvolve
funcionalidade" e "Depois de uma correção, reexecute os testes automáticos
determinísticos quando quem o acionou solicitar; essa reexecução é obrigatória"
(modelo de reexecução pós-correção).
</td>
</tr>
<tr>
<td>D6</td>
<td>Pasta de planos <code>plan/</code> (ponto menor aprovado)</td>
<td><code>docs/framework-desenvolvimento-agentico.md</code>;
<code>harness-conf/agents/devflow.md</code></td>
<td>
<strong>Diverge</strong> (baixa): redação <code>/plan</code> no framework (linha
136) e no devflow (linhas 106 e 191); caminho real é <code>plan/</code>.
</td>
</tr>
<tr>
<td>D7</td>
<td>Âncoras internas do framework (ponto menor aprovado)</td>
<td><code>docs/framework-desenvolvimento-agentico.md</code></td>
<td>
<strong>Diverge</strong> (baixa): 4 links sem acento divergem dos títulos reais —
linha 10 (<code>#governanca</code>, <code>#ideacao</code>), 87
(<code>#construcao</code>), 88 (<code>#revisao</code>), 122
(<code>#ideacao</code>). Proposta: corrigir as âncoras mantendo os títulos
acentuados (<code>#governança-de-produto</code>, <code>#ideação</code>,
<code>#construção</code>, <code>#revisão</code>).
</td>
</tr>
<tr>
<td>D8</td>
<td>Instruções por Agente cobrem agentes usados pelos workflows (ponto menor
aprovado)</td>
<td><code>AGENTS.md</code> (raiz)</td>
<td>
<strong>Diverge</strong> (baixa): faltam subseções para <code>devflow</code>,
<code>analista</code> e <code>revisor-historia</code>. O template
<code>default-artifacts/diretrizes-regras-produto-agents-md-template.md</code> NÃO
muda (evolução de artefato default exige decisão e escopo próprios).
</td>
</tr>
</table>

Sem divergência (aderente pós-merge): `rev.md` (bash para verificação pontual aplicado
pela bundle, com permissões e testes); `eng-software.md` (skill docker nova; política
de testes locais compatível com "testes locais podem orientar o trabalho");
`docs/workflow-definicao-escopo.md`; `docs/workflow-agentico-simples.md` (workflow
genérico que declara não substituir nem definir fases do framework; nenhuma regra
nova do framework se aplica a ele); SVGs de fluxo (bundle atualizou; teste
`test_review_diagrams_show_the_automatic_second_review_rule` cobre); apresentação do
plano em linguagem comum (bundle aplicou no framework e no devflow).

**Nota sobre testes existentes**: parte dos testes novos da bundle
(`tests/agents/test_devflow.py`, `tests/agents/test_review_suites_gate.py`) codifica a
redação ANTIGA do devflow (pergunta "Resubmeter para revisão?" como regra universal,
"três falhas consecutivas", `/plan` literal), enquanto outros testes do mesmo arquivo
codificam o framework NOVO — a contradição entre eles é exatamente a divergência D1,
D2 e D6. As tasks abaixo atualizam esses testes de conteúdo JUNTO com a mudança
correspondente do artefato, na mesma unidade lógica; os novos asserts codificam as
frases do framework novo. Cobertura: aprovação deste plano (escopo confirmado pelo
humano em 2026-10-25 + regra do repo de aprovação de mudança de conteúdo).

### Task 1: Corrigir âncoras internas do framework

**Description:** corrigir os 4 links de âncora do framework para os títulos reais
(títulos acentuados permanecem): linha 10 `#governanca` → `#governança-de-produto` e
`#ideacao` → `#ideação`; linha 87 `#construcao` → `#construção`; linha 88 `#revisao`
→ `#revisão`; linha 122 `#ideacao` → `#ideação`. Criar teste que guarda a regra:
toda âncora de link interno do framework corresponde a um título existente no
documento.

**Acceptance criteria:**
- [ ] Nenhuma âncora interna sem acento restante; links resolvem para títulos reais.
- [ ] Teste novo de âncoras passa; linhas ≤ 120 colunas.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_framework_anchors.py -q` (novo).
- [ ] Manual: renderização dos links no editor conferida por leitura.

**Dependencies:** None.

**Files likely touched:**
- `docs/framework-desenvolvimento-agentico.md`
- `tests/agents/test_framework_anchors.py` (novo)

**Estimated scope:** S

### Task 2: Redação `plan/` no framework e no devflow

**Description:** substituir a redação `/plan` por `plan/` no framework (linha 136) e
no devflow (linhas 106 e 191), atualizando junto as constantes e os 3 testes de
`tests/agents/test_devflow.py` que codificam `/plan` literal
(`test_plan_section_names_folder_and_keeps_format`,
`test_devflow_plan_section_knows_format_and_folder`,
`test_devflow_creates_plan_in_folder_without_duplicating_phrase`) para codificar
`plan/`.

**Acceptance criteria:**
- [ ] Zero ocorrências de "`/plan`" no framework e no devflow.
- [ ] Testes de conteúdo atualizados e verdes.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py -q`.
- [ ] Busca: `grep -n 'pasta \`/plan\`' docs/ harness-conf/` vazio.

**Dependencies:** None (executar antes das Tasks 4-5 para reduzir churn no devflow).

**Files likely touched:**
- `docs/framework-desenvolvimento-agentico.md`
- `harness-conf/agents/devflow.md`
- `tests/agents/test_devflow.py`

**Estimated scope:** S

### Task 3: Subseções de Instruções por Agente

**Description:** adicionar as subseções `#### devflow`, `#### analista` e
`#### revisor-historia` na seção Instruções por Agente do `AGENTS.md` da raiz
(agentes existem em `harness-conf/agents/`; nenhum teste guarda a lista de subseções).
Conteúdo conforme decisão pendente registrada em `## Perguntas` (proposta:
`SEM INSTRUÇÕES A PEDIDO DO HUMANO` para os três). Template default-artifacts não
muda.

**Acceptance criteria:**
- [ ] Três subseções presentes, com o conteúdo decidido.
- [ ] Seção continua sem comando de suíte; testes que leem o `AGENTS.md` verdes.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/test_agents_md.py tests/agents/ -q`.

**Dependencies:** decisão de `## Perguntas` (conteúdo das subseções).

**Files likely touched:**
- `AGENTS.md`

**Estimated scope:** XS

### Checkpoint: após Tasks 1-3 (pontos menores)

- [ ] Suíte unit local verde (`-m all`).
- [ ] Pontos menores aprovados concluídos; apresentação ao humano antes das regras.

### Task 4: Regras de re-revisão por severidade no devflow

**Description:** reescrever o devflow.md para a regra da fase Revisão do framework:
maior severidade define a transição; na primeira revisão, bloqueante corrigido aciona
automaticamente a segunda revisão, média sem bloqueante pergunta ao humano, somente
baixas segue em frente ou pergunta se o conjunto for relevante; da segunda em diante,
ausência de achados encerra, bloqueante ou média pergunta, somente baixas segue ou
pergunta; a contagem da série não reinicia quando falha de testes devolve o ciclo à
Construção e a esta revisão. Trechos: (a) seção "#### Re-revisão" dos gates;
(b) passo 3.3 da tabela e parágrafo da seção 3 (inclui a frase "Quando a revisão
estiver sem achados bloqueantes..."); (c) itens pós-correção da seção 5; (d) bullet
de Governança "Humano controla re-revisões". Reescrever os testes que codificam o
modelo antigo para codificar as transições novas: `test_devflow_requires_human_confirmation_before_rereview`
(Devflow) e, em `test_review_suites_gate.py`,
`test_plan_review_refusal_still_requires_plan_approval_before_construction` e
`test_plan_review_requires_affirmative_rereview_but_does_not_skip_approval`
(a pergunta ao humano continua existindo nos pontos em que a regra nova manda
perguntar).

**Acceptance criteria:**
- [ ] As transições do devflow espelham a fase Revisão do framework, inclusive a
      revisão automática pós-bloqueante corrigido e a contagem que não reinicia.
- [ ] Testes reescritos verdes; nenhum teste antigo do modelo "Resubmeter sempre".

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py tests/agents/test_review_suites_gate.py -q`.
- [ ] Manual: leitura comparativa dos trechos revisados contra a fase Revisão.

**Dependencies:** Task 2 (mesmo arquivo).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `tests/agents/test_devflow.py`
- `tests/agents/test_review_suites_gate.py`

**Estimated scope:** M

### Task 5: Execução final única com gate de 2 falhas no devflow

**Description:** reescrever a seção "#### Testes determinísticos" e o texto
pós-tabela da seção 6 do devflow.md para o passo 6.3 do framework: execução final
somente depois de todas as construções e revisões, sobre o conjunto acumulado; a
suíte final não é executada a cada correção pequena; falha devolve o ciclo à
Construção e à Revisão antes de voltar a Testes; depois de duas execuções finais com
falha, antes da terceira, o devflow apresenta a situação ao humano e pergunta entre
nova rodada e outra intervenção (vale para qualquer falha); sem avanço sem aprovação
dos testes. Remover o gate antigo ("três falhas consecutivas" + "análise diagnóstica
adicional"). Atualizar juntos: `test_devflow_requires_deterministic_retries_and_blocks_finalization`
(Devflow) e `test_deterministic_failure_retries_block_finalization` (review suites
gate); conferir `test_devflow_evidence_validated_at_end_of_test_phase` (exige
"re-executar" — manter equivalente na redação nova ou ajustar o teste).

**Acceptance criteria:**
- [ ] devflow sem o gate de três falhas; regra de retorno Construção → Revisão →
      Testes explícita; pergunta ao humano antes da terceira execução final.
- [ ] Testes atualizados verdes.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py tests/agents/test_review_suites_gate.py -q`.
- [ ] Manual: leitura comparativa contra o passo 6.3 e a fase Testes.

**Dependencies:** Task 4 (mesma região de gates; redação coerente).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `tests/agents/test_devflow.py`
- `tests/agents/test_review_suites_gate.py`

**Estimated scope:** M

### Checkpoint: após Tasks 4-5 (regras de revisão e testes no devflow)

- [ ] Suíte unit local verde.
- [ ] Trechos revisados conferidos contra o framework; apresentação ao humano.

### Task 6: Política de execução final única na spec local de testes

**Description:** atualizar o item 1 de "Dois níveis de teste" em
`docs/testes-por-especialidade.md` para a política do template novo da bundle:
testes da aplicação validam o conjunto acumulado de alterações do ciclo; testes
locais na Construção orientam o trabalho e não substituem a execução final; suítes e
agregador executam somente depois de todas as construções e revisões; problemas
retornam à Construção e à Revisão antes de nova execução final; após duas execuções
finais com falha, antes da terceira, a situação vai ao humano. Item 2 (testes dos
scripts) permanece inalterado. Conteúdo da spec de Testes por Especialidade é
Diretriz; a aprovação humana deste plano cobre a edição.

**Acceptance criteria:**
- [ ] Item 1 aderente ao template novo; item 2 intacto.
- [ ] Nenhum teste existente quebrado (nenhum teste valida o conteúdo do item 1).

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/test_agents_md.py tests/cli/test_scaffold_mapa_curadoria.py -q`.
- [ ] Manual: leitura comparativa com `default-artifacts/testes-por-especialidade-template.md`.

**Dependencies:** None (recomendado após a Task 5, por vocabulário comum).

**Files likely touched:**
- `docs/testes-por-especialidade.md`

**Estimated scope:** S

### Task 7: Alinhar qa.md à política nova de execução

**Description:** ajustar a capacidade 3 ("Executar testes") do qa.md: dois níveis com
os testes da aplicação executados na fase de Testes sobre o conjunto acumulado (sem
"sempre que se desenvolve funcionalidade"); após falha, o reteste acontece somente
depois de Construção e Revisão, quando acionado; manter "Não execute suítes por
especialidade por conta própria". Os blocos guardados por
`test_boilerplate_consistency.py` (Contrato Operacional e introdução de Evidências,
idênticos entre agentes) permanecem intactos.

**Acceptance criteria:**
- [ ] qa.md sem o eco da política antiga de reexecução imediata pós-correção.
- [ ] Blocos de boilerplate inalterados; testes verdes.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_boilerplate_consistency.py tests/agents/ -q`.

**Dependencies:** Task 6 (vocabulário da spec).

**Files likely touched:**
- `harness-conf/agents/qa.md`

**Estimated scope:** S

### Task 8: Registro de Alterações na finalização (devflow e curador-produto)

**Description:** (a) no devflow.md, "Fluxo posterior — FINALIZAÇÃO" item 5 e o ciclo
de vida do plano: substituir a pergunta "Excluir plano e artefatos auxiliares?" pela
autorização de finalização do passo 7.3 — quando o elemento Registro de Alterações
estiver previsto na Especificação do Produto, a autorização já inclui transformar o
plano em registro curto, atualizar ou criar o índice, verificar registro e índice e
só então excluir plano e artefatos auxiliares; sem o elemento, a autorização cobre
apenas a exclusão ordenada. (b) no curador-produto.md, acrescentar a capacidade de
produzir o registro de alterações e o índice na finalização autorizada, seguindo o
destino definido na Especificação do Produto (sem caminho fixo), sempre por
solicitação de quem o acionou (nunca por conta própria). Preservar os marcadores
usados por `test_revalidation_refusal_preserves_lacunas_without_completion`
("4. Se o humano recusar", "5. Quando o curador retornar OK", bloco sem "exclu") ou
atualizar o teste junto na mesma unidade.

**Acceptance criteria:**
- [ ] devflow cobre os dois ramos (elemento previsto e não previsto) na autorização
      de finalização.
- [ ] curador-produto executa registro/índice somente quando solicitado, com
      destino lido da Especificação do Produto.
- [ ] Testes verdes (com atualização conjunta, se necessária).

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/ -q`.
- [ ] Manual: leitura comparativa contra a seção "Registro de alterações" e o passo 7.3.

**Dependencies:** frente 2 (curador-produto) para o elemento existir na Especificação
do Produto; a implementação é condicional e não bloqueia. Tasks 4-5 antes (mesmo
arquivo devflow).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `harness-conf/agents/curador-produto.md`
- `tests/agents/test_review_suites_gate.py` (se marcadores mudarem)

**Estimated scope:** M

### Checkpoint: após Tasks 6-8 (políticas correlatas e finalização)

- [ ] Suíte unit local verde.
- [ ] Fechamento da frente 1; validação com suíte completa na fase de Testes
      (frente 3, qa), conforme a política nova de execução final única.

### Segurança (avaliação da frente 1)

Sem matéria de segurança: as mudanças são edições de Markdown de agentes, workflows
e specs, mais testes de conteúdo; nenhum código de produção novo, autenticação,
dado, dependência ou superfície de ataque. A mudança de segurança da bundle
(`src/opencode_config/product_tests/security.py`, propagação de CA ao pip-audit) já
veio aplicada pelo merge com testes próprios. Passos de `front`, `dba` e `sec` não se
aplicam na fase de Planejamento desta frente.

### Riscos e mitigações

<table>
<tr>
<th>Risco</th><th>Impacto</th><th>Mitigação</th>
</tr>
<tr>
<td>Testes de conteúdo codificam a redação antiga</td>
<td>suíte vermelha ao corrigir artefatos</td>
<td>
atualizar artefato e teste na mesma unidade lógica; novos asserts codificam frases
do framework novo
</td>
</tr>
<tr>
<td>Mudança de conteúdo em agentes/workflows sem aprovação</td>
<td>viola regra do repo</td>
<td>aprovação humana deste plano cobre; checkpoints apresentam ao humano</td>
</tr>
<tr>
<td>Edição do devflow.md em várias tasks</td>
<td>conflito de redação</td>
<td>ordem sequencial (2 → 4 → 5 → 8); commits atômicos por task</td>
</tr>
<tr>
<td>Registro de Alterações sem destino definido</td>
<td>curador sem onde gravar</td>
<td>
implementação lê o destino da Especificação do Produto (frente 2); sem hardcode
</td>
</tr>
</table>

## Regras de Produto

Regras aplicáveis à frente 1, extraídas dos requisitos e do repo:

- Linhas de Markdown limitadas a 120 colunas; PT-BR com acentuação.
- Commits Conventional Commits em PT-BR (`tipo(escopo): descrição curta`), atômicos
  por unidade lógica; `git push` só com confirmação explícita do humano.
- Seção Instruções por Agente nunca contém comando de suíte; subseção sem instrução
  usa o literal `SEM INSTRUÇÕES A PEDIDO DO HUMANO`.
- Âncoras internas do framework correspondem aos títulos reais (acentuados).
- Redação da pasta de planos: `plan/` (sem barra inicial).
- Testes: suíte unit/integration local por task relacionada; suíte completa
  (`testes-produto`) somente na fase de Testes pela frente 3; suíte meta dos scripts
  não roda (scripts de suíte não mudam).
- (a definir) Conteúdo das subseções `devflow`, `analista` e `revisor-historia` em
  Instruções por Agente (ver `## Perguntas`).

## Perguntas

- Conteúdo das três subseções novas de Instruções por Agente (`devflow`, `analista`,
  `revisor-historia` — Task 3): manter `SEM INSTRUÇÕES A PEDIDO DO HUMANO` para os
  três (proposta do eng-software, mesmo estado de `dba`/`sec`/`qa`/`rev`) ou definir
  instrução real para algum deles? Decisão do humano, mediada pelo devflow.

## Evidências de Testes

(Nenhuma ainda. Seções por fase serão acrescentadas no formato
`## Evidências de Testes — <fase>`.)

## Histórico

- 2026-10-25: inicialização concluída; merge da bundle aplicado (--no-ff);
  diretrizes verificadas; escopo confirmado pelo humano; plano criado.
- 2026-10-25: mapa de modelos definido pelo humano (glm-flash nas
  execuções; modelo corrente nas demais etapas); iniciada a fase de
  Planejamento com o eng-software (instância nova; unidade de trabalho
  distinta da integração da bundle).
