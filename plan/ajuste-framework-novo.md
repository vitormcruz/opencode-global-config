Status: FINALIZAÇÃO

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
   framework; redação da pasta de planos (plan/, não /plan). Inclui também o
   acréscimo de escopo aprovado em 2026-10-26: regra de testes pontuais do
   executor na fase Construção do framework, com gate de aprovação de
   redação antes de persistir.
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
- Subseções de Instruções por Agente para `devflow`, `analista` e
  `revisor-historia`: `SEM INSTRUÇÕES A PEDIDO DO HUMANO` para os três.
  Decisão humana de 2026-10-25, dada ao devflow na conversa, literal: "Só o
  que estiver no template, fora isso, fica sem instrução específica".
- Regra de testes pontuais na Construção do framework: incluir no ciclo, como
  task própria, antes das tasks que reescrevem as regras de teste dos agentes.
  Decisão humana de 2026-10-26, dada ao devflow na apresentação do plano:
  o framework novo não traz a regra "executar testes automatizados
  relacionados às modificações" (hoje só nas Instruções por Agente de
  `eng-software` e `front`); teor aprovado, literal: "acrescento uma tarefa
  no plano para incluir essa regra no framework (você aprova a redação antes
  de persistir), antes das tarefas que reescrevem os agentes" — resposta
   "SIm". Gate explícito: a redação é aprovada pelo humano antes de persistir
  no framework.
- Redação da Task 5 aprovada pelo humano em 2026-10-26, antes de persistir no
  framework. Texto aprovado, verbatim:
  > Durante a Construção e as correções, o executor aplica TDD e roda testes
  > pontuais relacionados às próprias modificações. Esses testes são incluídos
  > junto com o artefato alterado e verificam a regressão local.
  >
  > A suíte completa não é executada durante a Construção nem a cada correção.
  > Ela roda somente na execução final da fase de Testes, depois de todas as
  > construções e revisões, sobre o conjunto acumulado de alterações do ciclo.
- Papel do `devflow`: deixa de ser definido como roteador sem ferramentas
  ("stateless"). Mantém a função principal de roteador, orientado a repassar
  ao máximo o trabalho aos subagentes, mas passa a ter `bash` e pesquisa web
  disponíveis quando a interação com o humano exigir. Decisão humana de
  2026-10-26, registrada para execução na Task 11; a redação será revisada
  pelo humano depois da execução, com aprovação pós-fato registrada na task.
- Aprovação pós-fato da redação do novo papel do `devflow` (Task 11), dada
  pelo humano em 2026-10-26, após as correções da 1ª revisão da construção:
  a redação apresentada pelo devflow (corpo do `harness-conf/agents/devflow.md`
  e Premissa 2 do framework) foi aprovada sem ajustes, literal "aprovado.".
  Achado 5 da Revisão da Construção encerrado.
- Aprovações humanas da Task 9 (frente 2), 2026-10-26, mediadas pelo devflow,
  propostas da curadoria apresentadas por seção: (a) linha do elemento
  Registro de Alterações na tabela de Elementos de Especificação e (b) subseção
  `##### Registro de Alterações` nas Regras de Documentação aprovadas sem
  ajustes; (c) índice `## Índice dos Documentos de Especificação` aprovado com
  ajuste — a linha de Regras de Produto no índice usa "armazenado no
  planejamento e descartado depois" (antes "não armazenado"). Decisão
  adicional do humano: o rótulo de Regras de Produto muda também na célula
  Destino da tabela de Elementos (de "nenhum" para "armazenado no planejamento
  e descartado depois"); o comportamento permanece — as regras continuam
  vivendo no arquivo de planejamento e descartadas ao fim do ciclo, com a
  subseção existente permanecendo a explicação. Consolidação da abrangência
  decidida pelo humano: "vamos mudar, inclusive no template, para não
  confundir depois"; o rótulo vale nos três lugares, `docs/README.md`,
  `harness-conf/agents/default-artifacts/doc-readme-template.md` e
  `src/opencode_config/cli/scaffold_mapa.py`. O comportamento não muda.
- Correção pontual do índice da Especificação do Produto, decisão humana de
  2026-10-26 (Finalização), literal: "Só um detalhe errado: o índice de
  elementos de especificação não precisa er as regras de produto, porque elas
  não ficam em lugar nenhum, diferente dos elementos de especificação."
  Aplicação: a linha de Regras de Produto sai do Índice dos Documentos de
  Especificação em `docs/README.md` e do índice gerado pelo scaffold
  (`src/opencode_config/cli/scaffold_mapa.py`); o índice lista apenas
  documentos persistentes. A linha de Regras de Produto na tabela de
  Elementos de Especificação permanece com o rótulo "armazenado no
  planejamento e descartado depois" (decisão anterior mantida); o template
  `doc-readme-template.md` não listava Regras de Produto no índice e não
  mudou. Teste `tests/docs/test_registro_alteracoes.py` atualizado com assert
  negativo ("Regras de Produto" não aparece no índice).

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
- 2026-10-25 · qa · zai-coding-plan/glm-5.3 · planejamento de testes do ciclo:
  execução final única via agregador `testes-produto` (contém o `-m all`),
  preflight de ferramentas, verificação por task, critérios de aprovação e
  fluxo de falha com roteamento por especialidade; suíte meta não roda
  (contingência por diff); sem teste manual de agente. Skills:
  test-driven-development, tests-as-spec.
- 2026-10-25 · eng-software · zai-coding-plan/glm-5.3 · impedimento: primeira
  retomada de correção pós-revisão devolveu resumo vazio sem aplicar edições;
  retentativa na mesma instância.
- 2026-10-25 · eng-software · zai-coding-plan/glm-5.3 · correções no plano após
  a 1ª revisão (achados 2-5): D5 estendida aos quatro artefatos com eco da
  política antiga e eng-software.md removido da lista de aderentes; bloco "Dois
  níveis de teste" do devflow incluído na Task 5; Task 7 ampliada para qa.md,
  eng-software.md e curador-produto.md; decisão das subseções consolidada em
  Decisões e pendência removida de Perguntas; test_executores_instrucoes.py nas
  Verification das Tasks 4, 5 e 7;   rótulo "suíte local (`-m all`)" nos
  checkpoints. Skills: planning-and-task-breakdown.
- 2026-10-25 · curador-produto · zai-coding-plan/glm-5.3 · task da frente 2 inserida
  como Task 8 (elemento Registro de Alterações na Especificação do Produto) e
  finalização renumerada de Task 8 para Task 9; referências atualizadas fora de
  Plano de Testes/Revisão do Plano (intro do Task List, checkpoint Tasks 6-9,
  dependência da Task 9, ordem sequencial e risco de destino nos Riscos, escopo das
  Regras de Produto). Pendências para o qa atualizar no Plano de Testes: item "Task 8
  (Registro de Alterações na finalização)" passa a Task 9; acrescentar verificação
  por task para a nova Task 8 (curadoria); nota — na seção Revisão do Plano, o achado
  1 cita "Task 8" com o sentido da ex-Task 8 (agora Task 9). Verificação do curador:
  nenhum teste existente lê o `docs/README.md` real (scaffold e templates cobrem o
  elemento); a Task 8 propõe teste novo `tests/docs/test_registro_alteracoes.py`.
  Skills: documentation-and-adrs.
- 2026-10-25 · qa · zai-coding-plan/glm-5.3 · atualização do Plano de Testes
  na Revisão do Plano: renumeração da finalização para Task 9, verificação
  por task da nova Task 8 (frente 2; teste novo
  `tests/docs/test_registro_alteracoes.py` e rastro das aprovações por
  seção), checagem transversal do eco da política antiga nos quatro
  artefatos e itens das Tasks 4, 5 e 7 ampliados (test_executores_instrucoes
  e blocos estendidos). Skills: test-driven-development, tests-as-spec.
- 2026-10-25 · eng-software · zai-coding-plan/glm-5.3 · aplicado o achado
  baixa da 2ª revisão: Task 7 declarada antes da Task 9 nas Dependencies
  (mesmo arquivo `curador-produto.md`, regiões distintas); sem nova revisão
  (baixa na segunda rodada, o Fluxo segue nos termos do framework). Skills:
  planning-and-task-breakdown.
- 2026-10-26 · eng-software · zai-coding-plan/glm-5.3 · decisão humana
  aplicada: task nova inserida como Task 5 (contraste de níveis de teste na
  Construção do framework, com gate de aprovação de redação antes de
  persistir), divergência D9 acrescentada à tabela, ex-Tasks 5-9 renumeradas
  para 6-10 (títulos, checkpoints "após Tasks 4-6" e "após Tasks 7-10",
  dependências, riscos, Overview, intro do Task List, Regras de Produto).
  PENDÊNCIA para o qa atualizar o `## Plano de Testes` (fora do meu escopo):
  renumerar os itens por task (antiga 5→6, 6→7, 7→8, 8→9, 9→10), acrescentar
  verificação por task da Task 5 nova (gate de aprovação da redação; leitura
  comparativa) e conferir referências a checkpoints ("após Tasks 4-5" virou
  "após Tasks 4-6"; "após Tasks 6-9" virou "após Tasks 7-10"). Na seção
  `## Revisão do Plano`, as numerações antigas permanecem como registro
  histórico (pareceres intocados; a 2ª revisão já registra o mapeamento
  vigente à época). Skills: planning-and-task-breakdown.
- 2026-10-26 · qa · zai-coding-plan/glm-5.3 · atualização do Plano de Testes
  pela decisão humana de 2026-10-26: itens por task renumerados (ex-5→6,
  6→7, 7→8, 8→9, 9→10), verificação por task da Task 5 nova (contraste de
  níveis de teste na Construção do framework: testes existentes que leem o
  conteúdo do framework, leitura comparativa do contraste e rastro do gate
  de aprovação da redação) e referência da frente 2 corrigida para Task 9.
  Skills: test-driven-development, tests-as-spec.
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 1:
  `docs/framework-desenvolvimento-agentico.md` e o teste novo
  `tests/agents/test_framework_anchors.py`. Teste vermelho antes da correção:
  1 falha; teste verde depois: 1 passou. `git diff --check` verde. Commit:
  `c947d9e7` (`fix(framework): corrige âncoras internas`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 2:
  `docs/framework-desenvolvimento-agentico.md`,
  `harness-conf/agents/devflow.md` e `tests/agents/test_devflow.py`. Testes
  vermelhos após atualizar a spec: 3 falhas; teste verde depois: 40 passaram.
  Busca literal por "pasta `/plan`" vazia e `git diff --check` verde. Commit:
  `65aabaa7` (`fix(agentes): corrige pasta de planos`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 3:
  `AGENTS.md`, `tests/test_agents_md.py` e
  `tests/agents/test_executores_instrucoes.py`. Teste vermelho antes da
  redação: 1 falha; testes verdes depois: 238 passaram. `git diff --check`
  verde. Commit: `40fe79bb` (`fix(docs): adiciona instruções dos agentes de workflow`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max ·
  checkpoint após Tasks 1-3: `.venv/bin/pytest -m all` selecionou 1.067 testes
  (31 deselecionados) e atingiu 54% durante a integração; a ferramenta encerrou
  por timeout de 120 segundos, sem relatório de falha de teste. Checkpoint
  inconclusivo; nova execução com espera maior aguarda confirmação humana.
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max ·
  checkpoint após Tasks 1-3 reexecutado: `.venv/bin/pytest -m all` verde, com
  1.066 passed, 0 failed, 1 skipped, 31 deselected e 1 warning em 209,92
  segundos (3:29). Nenhuma correção foi necessária; o timeout anterior foi
  superado com a espera de 600 segundos. Commit da evidência: `12259990`.
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 4:
  `harness-conf/agents/devflow.md`, `tests/agents/test_devflow.py` e
  `tests/agents/test_review_suites_gate.py`. Testes vermelhos após reescrever
  a spec: 3 falhas; testes verdes finais: 53 passaram. Também passaram o teste
  de largura, ruff, busca do modelo antigo e `git diff --check`. Commit:
  `433381cc` (`fix(agentes): aplica re-revisão por severidade`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 5:
  aprovação humana da redação recebida em 2026-10-26; persistidos os dois
  parágrafos aprovados em `docs/framework-desenvolvimento-agentico.md` e
  atualizados `tests/agents/test_devflow.py` e
  `tests/agents/test_workflow_consistency.py`. Testes vermelhos antes do texto:
  2 falhas; testes verdes finais: 76 passaram, incluindo
  `test_executores_instrucoes.py` e `test_framework_anchors.py`. Commit:
  `c2326c90` (`feat(framework): registra testes pontuais na construção`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 6:
  `harness-conf/agents/devflow.md`, `tests/agents/test_devflow.py` e
  `tests/agents/test_review_suites_gate.py`. Testes vermelhos após reescrever
  a spec: 2 falhas; testes verdes finais: 54 passaram. A verificação conjunta
  das Tasks 5-6 passou com 83 testes, ruff, largura e `git diff --check` verdes.
  Commit: `15ad241d` (`fix(agentes): aplica execução final única`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 11:
  `harness-conf/agents/devflow.md`, `docs/framework-desenvolvimento-agentico.md`,
  `tests/agents/test_devflow.py`, `test_workflow_consistency.py` e
  `test_planning_agents_websearch.py`. Testes vermelhos após atualizar a spec:
  3 falhas; verificação final conjunta: 100 passaram. Também passaram
  `test_framework_anchors.py`, `test_executores_instrucoes.py`, ruff, largura,
  busca das menções antigas e `git diff --check`. Redação submetida à revisão
  humana pós-fato; aprovação ainda pendente. Commit:
  `ef08558d` (`feat(agentes): amplia ferramentas do devflow`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max ·
  checkpoint do grupo 2 após Tasks 4-6 e 11: `.venv/bin/pytest -m all` verde,
  com 1.071 passed, 0 failed, 1 skipped, 31 deselected e 1 warning em 214,83
  segundos (3:34), de 1.103 testes coletados. Nenhuma falha exigiu correção;
  commit da evidência: `89d065c2`.
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 7:
  `docs/testes-por-especialidade.md` e `tests/test_agents_md.py`. Teste vermelho
  antes da redação: 1 falha; testes verdes: 8 passaram, incluindo
  `tests/cli/test_scaffold_mapa_curadoria.py`. Comparação manual com o template
  novo confirmou o item 1 atualizado e o item 2 intacto. Commit:
  `11cec121` (`feat(testes): atualiza política de execução final`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 8:
  `harness-conf/agents/qa.md`, `eng-software.md`, `curador-produto.md` e
  `tests/agents/test_executores_instrucoes.py`. Teste vermelho após atualizar a
  spec: 1 falha; testes verdes: 240 passaram em `tests/agents/`. Blocos de
  boilerplate, largura, ruff, busca do eco antigo e `git diff --check` verdes.
  Commit: `de1d9d47` (`fix(agentes): alinha política de testes`).
- 2026-10-26 · curador-produto · zai-coding-plan/glm-5.3 · Task 9, rodada de
  preparação (sem persistência no produto): propostas exatas dos três trechos
  da Especificação do Produto (linha da tabela, subseção nas Regras de
  Documentação, índice apontando `docs/changes/`) e esboço das asserções do
  teste novo `tests/docs/test_registro_alteracoes.py` redigidas e persistidas
  em `## Perguntas` ("Task 9 — propostas por seção"), aguardando aprovação
  humana por seção mediada pelo devflow; `docs/README.md`, `docs/changes/` e o
  teste seguem intocados. Skills: documentation-and-adrs.
- 2026-10-26 · curador-produto · zai-coding-plan/glm-5.3 · Task 9, rodada de
  persistência (aprovações humanas por seção registradas em `## Decisões`):
  `docs/README.md` editado nos quatro pontos (linha do elemento na tabela,
  célula Destino de Regras de Produto com o rótulo novo "armazenado no
  planejamento e descartado depois", subseção `##### Registro de Alterações`
  nas Regras de Documentação, índice `## Índice dos Documentos de
  Especificação` com a linha de Regras de Produto ajustada);
  `docs/changes/README.md` criado como índice inicial (vazio, aguardando o
  primeiro registro); teste novo `tests/docs/test_registro_alteracoes.py`
  criado (4 asserções do esboço + rótulo novo no índice). Testes pontuais:
  `.venv/bin/pytest tests/docs/test_registro_alteracoes.py
  tests/scaffold/test_mapa_produto.py tests/cli/test_scaffold_mapa_curadoria.py
  tests/test_agents_md.py -q` → 46 passed em 0,90s. Propostas removidas de
  `## Perguntas`. Templates de default-artifacts e scaffold intocados (o
  rótulo novo neles é aplicação do eng-software). Skills:
  documentation-and-adrs. Commit da unidade: `1106a06b` (`feat(docs): prevê
  registro de alterações na especificação do produto`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · rótulo de
  Regras de Produto: `harness-conf/agents/default-artifacts/doc-readme-template.md`,
  `src/opencode_config/cli/scaffold_mapa.py`,
  `tests/scaffold/test_mapa_produto.py` e
  `tests/cli/test_scaffold_mapa_curadoria.py`. Testes vermelhos antes da
  atualização: 2 falhas; verificação final: 43 passaram, ruff e
  `git diff --check` verdes. Commit: `977dc9b2` (`fix(scaffold): esclarece
  destino das regras de produto`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max · Task 10:
  `harness-conf/agents/devflow.md`, `harness-conf/agents/curador-produto.md`,
  `tests/agents/test_review_suites_gate.py` e
  `tests/agents/test_curador_produto.py`. Testes vermelhos antes da redação:
  2 falhas; testes verdes finais: 241 passaram em `tests/agents/`. Comparação
  manual com o passo 7.3, ruff, largura e `git diff --check` verdes. Commit:
  `b8e05f40` (`feat(finalizacao): autoriza registro de alteracoes`).
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · reasoning max ·
  checkpoint do grupo 3 após Tasks 7-10: `.venv/bin/pytest -m all` verde,
  com 1.079 passed, 0 failed, 1 skipped, 31 deselected e 1 warning em 210,62
  segundos (3:30), de 1.111 testes coletados. Nenhuma falha exigiu correção;
  commit da evidência: `8916eb33`.
- 2026-10-26 · eng-software · opencode-go/gpt-5.6-luna · correção dos achados
  1-4 da Revisão da Construção: `harness-conf/agents/devflow.md`,
  `tests/agents/test_devflow.py`, `tests/agents/test_review_suites_gate.py` e
  este plano. Testes vermelhos antes da correção: 2 falhas; testes verdes
  finais: 241 passaram em `tests/agents/`. Achados 1-3 corrigidos nos artefatos
  e testes; achado 4 consolidado em Decisões, Acceptance criterion e nota de
  resolução. Commit: `8401f49b` (`fix(agentes): corrige achados da revisão da
  construção`).
- 2026-10-26 · curador-produto · zai-coding-plan/glm-5.3 · fase de Testes,
  passo 6.2: validação da evidência do agregador `testes-produto` registrada
  pelo qa em `## Evidências de Testes — Testes`, contra o `## Plano de
  Testes` (completude, consistência com o repo, integridade dos artefatos de
  especificação e gates do framework). Veredicto: OK, sem falhas nem lacunas;
  parecer persistido como `### Validação da evidência (curador-produto)` na
  própria seção de evidências. Verificação pontual, sem suíte: diff
  `1a2e861f..a4cada85` sob `testes-produto/` vazio, 13 destinos do índice da
  spec resolvendo, grep de integridade em `docs/README.md` e
  `docs/testes-por-especialidade.md`. Skills: documentation-and-adrs.
- 2026-10-26 · curador-produto · zai-coding-plan/glm-5.3 · fase de
  Finalização, passo 7.1: revisão de finalização do produto em seis
  conferências pontuais, sem suíte (Especificação do Produto, spec de testes
  por especialidade, artefatos do framework, agents, elemento Registro de
  Alterações e subseção do `AGENTS.md` raiz). Veredicto: OK, sem lacunas;
  parecer persistido em `## Revisão da Finalização`. Falso negativo de grep
  esclarecido por leitura ("testes pontuais" quebra linha no framework,
  L206-207). Skills: documentation-and-adrs.
- 2026-10-26 · curador-produto · zai-coding-plan/glm-5.3 · Finalização,
  correção pontual por decisão humana: linha de Regras de Produto removida do
  Índice dos Documentos de Especificação em `docs/README.md` e do índice
  gerado pelo scaffold (`scaffold_mapa.py`); tabela de elementos e rótulo
  mantidos; template não listava Regras de Produto no índice e ficou
  intocado. Teste `tests/docs/test_registro_alteracoes.py` atualizado (assert
  negativo no índice). Verificado por grep: nenhum teste existente exigia a
  linha do índice (os asserts do rótulo apontam à tabela de elementos).
  Testes pontuais: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py
  tests/scaffold/test_mapa_produto.py tests/cli/test_scaffold_mapa_curadoria.py
  -q` → 42 passed. Skills: documentation-and-adrs.

## Registro de instâncias

- eng-software (integração da bundle): instância única reutilizada entre a
  análise e o merge (mesma unidade de trabalho, continuação direta, estado
  confiável).
- curador-produto (verificação das diretrizes): instância nova, papel
  distinto de leitura.
- revisor-comunicacao (pré-envio): instância nova por rodada.
- eng-software (planejamento da frente 1): instância nova; unidade de
  trabalho distinta da integração da bundle (objetivo novo: planejar).
- qa (planejamento de testes): instância nova; papel próprio.
- rev (revisão do plano): instância nova e independente, sem contexto do
  executor, conforme o Framework.
- eng-software (correções pós-1ª revisão do plano): instância reutilizada —
  continuação da mesma unidade de trabalho de planejamento, corrigindo o
  próprio plano estruturado por ela (achados 2-5); falha anterior foi
  transitória, com estado confiável.
- curador-produto (task da frente 2 na revisão do plano): instância nova;
  unidade de trabalho distinta da verificação inicial das diretrizes (agora
  redige a task e edita o plano).
- qa (atualização do Plano de Testes na revisão do plano): instância
  reutilizada — mesma unidade de trabalho (o Plano de Testes do ciclo),
  correção decorrente da 1ª revisão com estado confiável.
- eng-software (achado baixa da 2ª revisão): instância reutilizada —
  continuação da mesma unidade de trabalho de planejamento (ajuste pontual
  de dependência na Task 9, no próprio plano estruturado por ela).
- eng-software (inclusão da Task 5 por decisão humana de 2026-10-26):
  instância reutilizada — mesma unidade de trabalho de planejamento
  (manutenção da estrutura do plano: task nova, divergência D9 e
  renumeração 5-9 → 6-10).
- qa (renumeração e Task 5 nova na revisão do plano): instância reutilizada —
  mesma unidade de trabalho (o Plano de Testes do ciclo), segunda
  atualização por decisão humana com estado confiável.
- eng-software (Construção, preâmbulo e grupo 1, Tasks 1-3): instância nova,
  criada por troca de modelo para Luna 5.6, ref `opencode-go/gpt-5.6-luna`,
  reasoning max, por decisão humana de 2026-10-26. Unidade de trabalho:
  preâmbulo e execução do grupo 1, Tasks 1-3. Último handoff: plano aprovado,
  sem ressubmissão da revisão.
- curador-produto (execução da Task 9, rodada de propostas): instância
  reutilizada da revisão do plano (mesma sessão do curador); unidade de
  trabalho distinta (execução da frente 2: preparação das propostas por
  seção, sem persistência no produto).
- curador-produto (validação da evidência do agregador, fase Testes):
  instância reutilizada (mesma sessão da execução da Task 9); papel próprio
  do passo 6.2, sem edição de artefatos de especificação — parecer no plano.
- curador-produto (revisão da finalização, passo 7.1): instância reutilizada
  (mesma sessão); papel próprio da Finalização, sem edição de artefatos de
  especificação — parecer no plano.

## Task List

Plano da frente 1 (implementar o framework nos agentes), produzido pela skill
`planning-and-task-breakdown`. Auditoria em modo leitura sobre o estado pós-merge
`1a2e861f` (inclui os 4 commits locais em `revisor-comunicacao.md` e
`AGENTS.base.md`, sem conflito com as regras novas: régua de volume no revisor de
comunicação e seção "Ferramenta de pergunta" no base). A Task 9 (frente 2, curadoria)
foi incluída pelo curador-produto na revisão do plano (achado 1 da 1ª revisão; na
época, Task 8). A Task 5 (contraste de níveis de teste na Construção do framework) foi
incluída por decisão humana de 2026-10-26; as ex-Tasks 5-9 foram renumeradas para
6-10, com checkpoints e dependências atualizados. A Task 11 (novo papel do `devflow`)
foi incluída pela decisão humana de 2026-10-26 e será executada no grupo 2, junto das
Tasks 4-6.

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
<td>Mesma política refletida nos agentes (eco da política antiga de execução)</td>
<td><code>harness-conf/agents/qa.md</code>;
<code>harness-conf/agents/eng-software.md</code>;
<code>harness-conf/agents/curador-produto.md</code>;
<code>harness-conf/agents/devflow.md</code></td>
<td>
<strong>Diverge</strong> (baixa): eco da política antiga ("sempre que se desenvolve
funcionalidade" e/ou reexecução imediata pós-correção) em quatro artefatos:
<code>qa.md</code> capacidade 3 ("Executar testes", com "Depois de uma correção,
reexecute os testes automáticos determinísticos quando quem o acionou solicitar");
<code>eng-software.md</code> bloco "Scripts de testes-produto" (L285-289);
<code>curador-produto.md</code> orientação ao humano na entrevista (L132-144);
<code>devflow.md</code> bloco "Dois níveis de teste" da seção 6 (L484-491). Nenhum
teste pega a frase antiga
(<code>test_executores_instrucoes.py::test_key_agents_declare_two_test_levels</code>
exige só os termos do bloco); a checagem manual correspondente no roteiro do qa
será acrescentada por ele ao Plano de Testes (fora desta edição).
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
<tr>
<td>D9</td>
<td>Testes pontuais do executor na Construção, em contraste com a execução
final única (acréscimo de escopo, decisão humana de 2026-10-26)</td>
<td><code>docs/framework-desenvolvimento-agentico.md</code></td>
<td>
<strong>Lacuna</strong> (média): a fase Construção do framework novo só menciona
"TDD"; a regra "executar testes automatizados relacionados às modificações"
(regressão local) vive apenas nas Instruções por Agente do
<code>AGENTS.md</code> (<code>eng-software</code> e <code>front</code>), sem o
contraste com a suíte completa da execução final única da fase de Testes.
Mapeada à Task 5, com gate: redação aprovada pelo humano antes de persistir.
</td>
</tr>
</table>

Sem divergência (aderente pós-merge): `rev.md` (bash para verificação pontual aplicado
pela bundle, com permissões e testes); `docs/workflow-definicao-escopo.md`;
`docs/workflow-agentico-simples.md` (workflow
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
Conteúdo conforme decisão humana de 2026-10-25 (ver `## Decisões`):
`SEM INSTRUÇÕES A PEDIDO DO HUMANO` para os três. Template default-artifacts não
muda.

**Acceptance criteria:**
- [ ] Três subseções presentes, cada uma com o literal
      `SEM INSTRUÇÕES A PEDIDO DO HUMANO`.
- [ ] Seção continua sem comando de suíte; testes que leem o `AGENTS.md` verdes.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/test_agents_md.py tests/agents/ -q`.

**Dependencies:** None.

**Files likely touched:**
- `AGENTS.md`

**Estimated scope:** XS

### Checkpoint: após Tasks 1-3 (pontos menores)

- [ ] Suíte local (`-m all`) verde.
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
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py
      tests/agents/test_review_suites_gate.py
      tests/agents/test_executores_instrucoes.py -q` (o último guarda o bloco
      "Dois níveis de teste" do devflow, adjacente aos trechos reescritos).
- [ ] Manual: leitura comparativa dos trechos revisados contra a fase Revisão.

**Dependencies:** Task 2 (mesmo arquivo).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `tests/agents/test_devflow.py`
- `tests/agents/test_review_suites_gate.py`

**Estimated scope:** M

### Task 5: Contraste de níveis de teste na Construção do framework

**Description:** editar `docs/framework-desenvolvimento-agentico.md` para
estabelecer o contraste entre os dois níveis de teste: durante a Construção e as
correções, o executor roda testes pontuais relacionados às próprias modificações
(regressão local, hoje prevista nas Instruções por Agente do `AGENTS.md` para
`eng-software` e `front`); a suíte completa roda somente na execução final da fase
de Testes, sobre o conjunto acumulado. A redação é proposta ao devflow e aprovada
pelo humano ANTES de persistir no framework (gate explícito; mudança de conteúdo em
workflow exige aprovação). Coerência exigida: com o "TDD" já citado na fase
Construção e com a política de execução final única, sem duplicar nem contradizer as
Instruções por Agente do `AGENTS.md` (a regra do framework é a fonte; as Instruções
continuam como endereçamento por agente).

**Acceptance criteria:**
- [ ] Redação aprovada pelo humano antes de persistir (gate registrado na
      conversa mediada pelo devflow).
- [ ] Contraste explícito no framework: testes pontuais do executor na
      Construção e nas correções vs. suíte completa somente na execução final
      da fase de Testes.
- [ ] Coerente com o "TDD" da fase Construção e com a execução final única; sem
      duplicar nem contradizer as Instruções por Agente do `AGENTS.md`.

**Verification:**
- [ ] Manual: leitura comparativa da redação aprovada com a fase Construção, a
      fase Testes e as Instruções por Agente do `AGENTS.md`.
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py
      tests/agents/test_workflow_consistency.py
      tests/agents/test_framework_anchors.py -q` (testes existentes que leem o
      conteúdo do framework; o último é o criado na Task 1).

**Dependencies:** Tasks 1-2 antes (mesmo arquivo framework). Antes das Tasks 6 e
8, que reescrevem as regras de teste dos agentes (a regra nova baliza a redação).

**Files likely touched:**
- `docs/framework-desenvolvimento-agentico.md`

**Estimated scope:** S

### Task 6: Execução final única com gate de 2 falhas no devflow

**Description:** reescrever a seção "#### Testes determinísticos" e o texto
pós-tabela da seção 6 do devflow.md para o passo 6.3 do framework: execução final
somente depois de todas as construções e revisões, sobre o conjunto acumulado; a
suíte final não é executada a cada correção pequena; falha devolve o ciclo à
Construção e à Revisão antes de voltar a Testes; depois de duas execuções finais com
falha, antes da terceira, o devflow apresenta a situação ao humano e pergunta entre
nova rodada e outra intervenção (vale para qualquer falha); sem avanço sem aprovação
dos testes. Remover o gate antigo ("três falhas consecutivas" + "análise diagnóstica
adicional"). Reescrever também, na mesma seção 6, o bloco **Dois níveis de teste**
(L484-491): sair o eco "sempre que se desenvolve funcionalidade" e valer a execução
final única da fase (testes da aplicação nesta fase, sobre o conjunto acumulado do
ciclo), preservando os termos exigidos por `tests/agents/test_executores_instrucoes.py`.
Atualizar juntos: `test_devflow_requires_deterministic_retries_and_blocks_finalization`
(Devflow) e `test_deterministic_failure_retries_block_finalization` (review suites
gate); conferir `test_devflow_evidence_validated_at_end_of_test_phase` (exige
"re-executar" — manter equivalente na redação nova ou ajustar o teste).

**Acceptance criteria:**
- [ ] devflow sem o gate de três falhas; regra de retorno Construção → Revisão →
      Testes explícita; pergunta ao humano antes da terceira execução final.
- [ ] Bloco "Dois níveis de teste" sem o eco antigo, preservando os termos
      exigidos pelo teste de conteúdo.
- [ ] Testes atualizados verdes.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py
      tests/agents/test_review_suites_gate.py
      tests/agents/test_executores_instrucoes.py -q`.
- [ ] Manual: leitura comparativa contra o passo 6.3 e a fase Testes.

**Dependencies:** Task 4 (mesma região de gates; redação coerente) e Task 5
(contraste de níveis definido no framework baliza a redação).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `tests/agents/test_devflow.py`
- `tests/agents/test_review_suites_gate.py`

**Estimated scope:** M

### Task 11: Atualizar o papel do devflow e suas ferramentas

**Description:** ajustar a definição do `devflow` em
`harness-conf/agents/devflow.md`, no Framework e em outros arquivos que
reproduzam a restrição de roteador sem ferramentas. O `devflow` continua com
função principal de roteador e deve repassar ao máximo o trabalho aos
subagentes, mas passa a ter `bash` e pesquisa web disponíveis quando a
interação com o humano exigir. A redação deve ser natural; o humano revisará
o texto depois da execução e a aprovação pós-fato será registrada nesta task.
Atualizar os testes de conteúdo que codificarem a definição antiga, incluindo
as verificações de `test_devflow.py` e `test_workflow_consistency.py`.

**Acceptance criteria:**
- [ ] `devflow` continua definido como roteador, com delegação máxima aos
      subagentes, sem a restrição de ferramenta "stateless" ou sem terminal.
- [ ] `bash` e pesquisa web ficam disponíveis no agente quando a interação
      com o humano exigir.
- [ ] Framework, agente e demais menções correlatas usam a definição nova;
      testes de conteúdo não guardam mais a definição antiga.
- [ ] A aprovação humana pós-fato da redação fica registrada nesta task.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py
      tests/agents/test_workflow_consistency.py
      tests/agents/test_planning_agents_websearch.py -q`.
- [ ] Manual: busca das menções à restrição antiga em documentos, agentes e
      testes; leitura comparativa do papel de roteador, da delegação e das
      permissões de `bash` e pesquisa web.

**Dependencies:** Tasks 2, 4, 5 e 6 (mesmos arquivos `devflow.md` e Framework;
executar como última task do grupo 2). Task 10 deve ocorrer depois desta task.

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `docs/framework-desenvolvimento-agentico.md`
- `tests/agents/test_devflow.py`
- `tests/agents/test_workflow_consistency.py`
- `tests/agents/test_planning_agents_websearch.py`

**Estimated scope:** M

### Checkpoint: após Tasks 4-6 e 11 (regras de revisão, testes e papel do devflow)

- [ ] Suíte local (`-m all`) verde.
- [ ] Trechos revisados conferidos contra o framework; apresentação ao humano.

### Task 7: Política de execução final única na spec local de testes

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

**Dependencies:** None (recomendado após a Task 6, por vocabulário comum).

**Files likely touched:**
- `docs/testes-por-especialidade.md`

**Estimated scope:** S

### Task 8: Alinhar o eco da política antiga de execução nos agentes

**Description:** remover o eco da política antiga ("sempre que se desenvolve
funcionalidade" e reexecução imediata pós-correção) em três agentes, preservando os
termos exigidos por `tests/agents/test_executores_instrucoes.py` ("dois níveis de
teste", "testes da aplicação", "testes dos scripts", "somente quando os scripts
mudam"): (a) `qa.md`, capacidade 3 — testes da aplicação executados na fase de
Testes sobre o conjunto acumulado; após falha, o reteste acontece somente depois de
Construção e Revisão, quando acionado; manter "Não execute suítes por especialidade
por conta própria"; (b) `eng-software.md`, bloco "Scripts de testes-produto"
(L285-289); (c) `curador-produto.md`, orientação ao humano na entrevista (L132-144,
trecho que explica os dois níveis). Os blocos guardados por
`test_boilerplate_consistency.py` (Contrato Operacional e introdução de Evidências,
idênticos entre agentes) permanecem intactos.

**Acceptance criteria:**
- [ ] Os três agentes sem o eco da política antiga de reexecução imediata
      pós-correção.
- [ ] Blocos de boilerplate inalterados; `test_executores_instrucoes.py` verde.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_boilerplate_consistency.py
      tests/agents/test_executores_instrucoes.py tests/agents/ -q`.

**Dependencies:** Task 7 (vocabulário da spec); Task 6 (mesmo padrão de redação
já aplicado ao bloco do devflow).

**Files likely touched:**
- `harness-conf/agents/qa.md`
- `harness-conf/agents/eng-software.md`
- `harness-conf/agents/curador-produto.md`

**Estimated scope:** M

### Task 9: Elemento Registro de Alterações na Especificação do Produto (frente 2)

**Description:** editar `docs/README.md` (Especificação do Produto) com aprovação
humana explícita por seção, mediada pelo devflow (curador-produto conduz a entrevista;
nenhum trecho persiste sem aprovação da seção correspondente): (a) linha do elemento
**Registro de Alterações** na tabela de Elementos de Especificação — formato "Markdown
curto por ciclo + índice", responsável `curador-produto`, destino `docs/changes/` —
espelhando o contrato já previsto no template `default-artifacts/doc-readme-template.md`
e no scaffold `src/opencode_config/cli/scaffold_mapa.py` (linhas 26, 49 e 116-127);
(b) subseção `##### Registro de Alterações` nas Regras de Documentação: registro
histórico derivado do plano, resumo com as especificações relacionadas e todas as
pessoas participantes com seus papéis (ao menos uma), um arquivo por ciclo e entrada no
índice, destino registrado na própria spec, texto conciso que não é editado depois de
escrito, produzido na finalização autorizada; (c) índice dos documentos de
especificação apontando `docs/changes/` (a spec local hoje não tem índice). Criar
`docs/changes/` com o índice no formato que a spec aprovada definir (referência do
template: `docs/changes/README.md`). O conteúdo exato de cada trecho é decidido com o
humano na execução; templates de `default-artifacts/` não mudam (evolução deles exige
decisão e escopo próprios). Insumos de conformidade: seção "Registro de alterações" do
framework (linhas 54-68) e passo 7.3.

**Acceptance criteria:**
- [ ] `docs/README.md` prevê o elemento nos três pontos (linha na tabela com destino
      `docs/changes/`, subseção nas Regras de Documentação, índice apontando o
      destino), cada um aprovado pelo humano antes de persistir.
- [ ] `docs/changes/` criado com o índice no formato definido pela spec aprovada.
- [ ] Templates de `default-artifacts/` inalterados, exceto o rótulo de Regras de
      Produto decidido pelo humano no template e no scaffold; teste novo verde;
      linhas ≤ 120 colunas; PT-BR com acentuação.

**Verification:**
- [ ] Testes existentes (guardam o contrato do elemento no scaffold e no template;
      verificação do curador: NENHUM teste existente lê o `docs/README.md` real):
      `.venv/bin/pytest tests/scaffold/test_mapa_produto.py
      tests/cli/test_scaffold_mapa_curadoria.py -q`.
- [ ] Teste novo (criar na execução): `tests/docs/test_registro_alteracoes.py` lendo
      `docs/README.md` (elemento na tabela, subseção, índice → `docs/changes/`) e a
      existência do índice em `docs/changes/`.
- [ ] Manual: leitura comparativa com a seção "Registro de alterações" do framework
      (linhas 54-68), o passo 7.3 e o template `doc-readme-template.md`.

**Dependencies:** None. Executar antes da Task 10 (finalização), que depende do
elemento existir; sem sobreposição de arquivos com as Tasks 1-8.

**Files likely touched:**
- `docs/README.md`
- `docs/changes/` (índice novo no formato da spec aprovada; ex.: `README.md`)
- `tests/docs/test_registro_alteracoes.py` (novo)

**Estimated scope:** S

### Task 10: Registro de Alterações na finalização (devflow e curador-produto)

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

**Dependencies:** Task 9 (frente 2; curadoria) para o elemento existir na
Especificação do Produto; a implementação é condicional e não bloqueia. Tasks 4, 6 e
11 antes (mesmo arquivo `devflow.md`). Task 8 antes (mesmo arquivo
`curador-produto.md`: a Task 8 edita a orientação ao humano na entrevista e a
Task 10(b) acrescenta capacidade nova — regiões distintas, ordem declarada para
evitar churn de edição; achado baixa da 2ª revisão, numeração da época: Tasks 7 e
9).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `harness-conf/agents/curador-produto.md`
- `tests/agents/test_review_suites_gate.py` (se marcadores mudarem)

**Estimated scope:** M

### Checkpoint: após Tasks 7-10 (políticas correlatas, curadoria e finalização)

- [ ] Suíte local (`-m all`) verde.
- [ ] Fechamento das frentes 1 e 2; validação com suíte completa na fase de Testes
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
<td>ordem sequencial (2 → 4 → 6 → 11 → 10); commits atômicos por task</td>
</tr>
<tr>
<td>Edição do framework em quatro tasks (âncoras, plan/, regra de testes e papel do devflow)</td>
<td>conflito de redação</td>
<td>ordem sequencial (1 → 2 → 5 → 11); commits atômicos por task</td>
</tr>
<tr>
<td>Redação da regra nova persistida sem aprovação prévia</td>
<td>viola regra de conteúdo em workflow</td>
<td>
gate explícito na Task 5: aprovação do humano antes de persistir, mediada pelo
devflow
</td>
</tr>
<tr>
<td>Registro de Alterações sem destino definido</td>
<td>curador sem onde gravar</td>
<td>
implementação lê o destino da Especificação do Produto (Task 9, frente 2); sem
hardcode
</td>
</tr>
</table>

## Regras de Produto

Regras aplicáveis às frentes 1 e 2, extraídas dos requisitos e do repo:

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
- Contraste de níveis de teste no framework (decisão humana de 2026-10-26):
  durante a Construção e as correções, o executor roda testes pontuais
  relacionados às próprias modificações (regressão local, endereçada nas
  Instruções por Agente); a suíte completa é a execução final única da fase de
  Testes, sobre o conjunto acumulado. Redação persistida no framework somente
  após aprovação humana.
- Papel do `devflow`: função principal de roteador, com delegação máxima aos
  subagentes; `bash` e pesquisa web disponíveis quando a interação com o humano
  exigir. A redação da Task 11 recebe aprovação humana pós-fato.
- Subseções de Instruções por Agente para `devflow`, `analista` e
  `revisor-historia`: literal `SEM INSTRUÇÕES A PEDIDO DO HUMANO` (decisão
  humana de 2026-10-25, ver `## Decisões`).
- Frente 2: cada seção da Especificação do Produto editada pela curadoria exige
  aprovação humana explícita antes de persistir (mediação do devflow); destino do
  Registro de Alterações registrado na própria spec (`docs/changes/`); templates de
  `default-artifacts/` permanecem inalterados.

## Plano de Testes

Plano do `qa` para o ciclo, produzido na fase de Planejamento. Execução na
fase de Testes (frente 3), conforme a política nova do framework: execução
final única, depois de todas as construções e revisões, avaliando o conjunto
acumulado. Insumos: Task List acima, `docs/testes-por-especialidade.md`,
regras de teste do `AGENTS.md` e a decisão humana de 2026-10-25 sobre as
subseções de Instruções por Agente (padrão `SEM INSTRUÇÕES A PEDIDO DO
HUMANO`, informada pelo devflow).

Atualizado na Revisão do Plano (2026-10-25): achado 2 da 1ª revisão (eco da
política antiga estendido a quatro artefatos), Task 8 nova da frente 2
(curadoria) e renumeração da finalização para Task 9.

Atualizado na Revisão do Plano (2026-10-26, decisão humana): Task 5 nova
(contraste de níveis de teste na Construção do framework) e renumeração das
ex-Tasks 5-9 para 6-10; total de 10 tasks.

Atualizado na Construção (2026-10-26, decisão humana): Task 11 incluída para
atualizar o papel do `devflow`, com execução no grupo 2 junto das Tasks 4-6,
verificação de conteúdo em `test_devflow.py` e `test_workflow_consistency.py`,
e registro da aprovação humana pós-fato da redação.

### Composição da execução

- **Testes locais por task (Construção; executores, não o qa):** testes
  listados em Verification de cada task e suíte `-m all` nos checkpoints.
  Teste aprovado em plano é spec: falha na Construção corrige código ou
  artefato, nunca o teste.
- **Fase de Testes (qa; `Status: TESTES`), nesta ordem:**
  1. Preflight de ambiente (checagem leve, sem executar suíte): conferir as
     ferramentas da spec (pytest da `.venv`, ruff, shellcheck,
     PSScriptAnalyzer, pytest-cov, Concordion, gitleaks, pip-audit, bandit).
     Ferramenta ausente é reportada ao devflow ANTES da execução final —
     evita gastar uma execução do gate com falha de ambiente (a spec trata
     ferramenta ausente como finding bloqueante com instrução de instalação).
  2. Execução final única do agregador: `python testes-produto`, sem
     argumentos, na raiz do checkout. Engloba as suítes `backend` (pytest
     `-m all` completo do ambiente corrente, ruff, shellcheck,
     PSScriptAnalyzer, cobertura total ≥ 70%, specs Concordion) e `seguranca`
     (gitleaks, pip-audit, bandit, specs Concordion). A suíte
     `.venv/bin/pytest -m all` não roda à parte nesta fase: está contida na
     suíte backend; execução separada duplicaria a execução final e violaria
     a política de execução única.
  3. Roteiro manual do qa (buscas e leitura; verificação por task abaixo).
  4. Contingência da suíte meta: `testes-produto/tests/` não roda neste
     ciclo porque os scripts de suíte e o agregador não mudam (item 2 da
     spec). Verificação: `git diff --name-only <commit-do-merge>..HEAD --
     testes-produto/` vazio (commit do merge obtido com `git log --merges
     -1`); qualquer alteração sob `testes-produto/` torna a suíte meta
     exigível antes do veredicto final.
- **Fora do escopo do qa, orquestrados pelo devflow (passo 6.2):** roteiro
  manual de segurança (`sec`) e validação da evidência do agregador pelo
  `curador-produto`.
- **Frente 2 (Task 9; Registro de Alterações na Especificação do Produto):**
  cobertura automatizada pelo teste novo `tests/docs/test_registro_alteracoes.py`
  (a criar na execução; roda no `-m all` do agregador) e pelos testes do
  scaffold e do template; nenhum teste existente lê o `docs/README.md` real.
  Verificação manual do qa no item Task 9 abaixo; a validação de aderência
  das diretrizes na fase de Testes (passo 6.2) permanece do curador-produto.

### Checagens transversais do roteiro manual

Sobre o estado final, depois de todas as tasks (complementam os itens por
task):

1. Eco da política antiga ausente nos quatro artefatos: busca de "sempre
   que se desenvolve funcionalidade" e da reexecução-pós-correção como
   política em `harness-conf/agents/devflow.md` (incluído o bloco "Dois
   níveis de teste", L484-491), `harness-conf/agents/qa.md`,
   `harness-conf/agents/eng-software.md` (L285-289) e
   `harness-conf/agents/curador-produto.md` (L132-144): nenhuma ocorrência.
2. Termos exigidos por `test_key_agents_declare_two_test_levels`
   (`tests/agents/test_executores_instrucoes.py`) presentes nos quatro
   agentes: "dois níveis de teste" (exatamente uma ocorrência por agente),
   "testes da aplicação", "testes dos scripts", "somente quando os scripts
   mudam" — o teste guarda o contrato; a checagem manual confirma a leitura
   natural dos blocos reescritos.

### Verificação por task

- **Task 1 (âncoras):** automatizado — teste novo
  `tests/agents/test_framework_anchors.py` (criado na Construção; roda no
  `-m all` do agregador). Manual qa — amostra dos 4 links corrigidos (linhas
  10, 87, 88, 122 do framework) resolvendo para os títulos reais.
- **Task 2 (redação `plan/`):** automatizado — 3 testes de
  `tests/agents/test_devflow.py` atualizados. Manual qa — busca do caminho
  `/plan` (barra inicial) em `docs/framework-desenvolvimento-agentico.md` e
  `harness-conf/agents/devflow.md` sem ocorrências.
- **Task 3 (subseções de Instruções por Agente):** automatizado —
  `tests/test_agents_md.py` e suíte `tests/agents/` (inclui
  `test_workflow_consistency.py`). Manual qa — subseções `#### devflow`,
  `#### analista` e `#### revisor-historia` presentes com o literal
  `SEM INSTRUÇÕES A PEDIDO DO HUMANO` (decisão humana) e sem comando de
  suíte na seção.
- **Task 4 (re-revisão por severidade):** automatizado — `test_devflow.py` e
  `test_review_suites_gate.py` reescritos;
  `tests/agents/test_executores_instrucoes.py` verde (bloco "Dois níveis de
  teste" adjacente aos trechos reescritos). Manual qa — devflow sem a
  pergunta universal "Resubmeter para revisão?"; presença da revisão
  automática pós-bloqueante corrigido, da pergunta ao humano nos pontos da
  regra nova e da contagem da série que não reinicia.
- **Task 5 (contraste de níveis de teste na Construção do framework):**
  automatizado — testes existentes que leem o conteúdo do framework
  (`tests/agents/test_devflow.py`,
  `tests/agents/test_workflow_consistency.py`,
  `tests/agents/test_framework_anchors.py`, criado na Task 1), verdes no
  `-m all` do agregador; nenhum teste novo proposto (a redação nova não é
  guardada por teste de conteúdo). Manual qa — leitura comparativa da
  redação aprovada: contraste explícito entre testes pontuais do executor na
  Construção e nas correções vs. suíte completa somente na execução final da
  fase de Testes; coerência com o "TDD" da fase Construção, com a execução
  final única e com as Instruções por Agente do `AGENTS.md` (sem duplicar
  nem contradizer); rastro do gate — a aprovação humana da redação ANTES de
  persistir registrada no plano (`## Decisões`/`## Registros de trabalho`);
  sem rastro, reportar ao devflow como falha de processo (não é finding de
  suíte).
- **Task 6 (execução final única):** automatizado — mesmos arquivos, testes
  atualizados, e `tests/agents/test_executores_instrucoes.py` verde (bloco
  "Dois níveis de teste", L484-491, reescrito preservando os termos
  exigidos). Manual qa — devflow sem "três falhas consecutivas" nem
  "análise diagnóstica adicional"; bloco "Dois níveis de teste" sem o eco
  antigo; presença do gate de duas execuções finais com falha, da pergunta
  antes da terceira e do retorno Construção → Revisão → Testes.
- **Task 11 (papel do `devflow` e ferramentas disponíveis):** automatizado —
  `tests/agents/test_devflow.py`, `tests/agents/test_workflow_consistency.py`
  e os testes de permissões de pesquisa web que forem atualizados na task.
  Manual qa — `devflow` preserva a função principal de roteador e a delegação
  máxima, deixa de declarar a restrição sem ferramentas e disponibiliza `bash`
  e pesquisa web quando a interação com o humano exigir; conferir também as
  menções correlatas em documentos e testes. Registrar a aprovação humana
  pós-fato da redação na própria task.
- **Task 7 (spec local de testes):** automatizado — `tests/test_agents_md.py`
  e `tests/cli/test_scaffold_mapa_curadoria.py` verdes (nenhum teste valida
  o item 1). Manual qa — leitura comparativa do item 1 de
  `docs/testes-por-especialidade.md` com o template novo
  (`default-artifacts/testes-por-especialidade-template.md`); item 2
  intacto.
- **Task 8 (eco da política antiga nos agentes):** automatizado —
  `tests/agents/test_boilerplate_consistency.py`,
  `tests/agents/test_executores_instrucoes.py` e suíte `tests/agents/`
  (blocos de boilerplate intactos). Manual qa — os três agentes sem o eco da
  política antiga ("sempre que se desenvolve funcionalidade"; reexecução
  imediata pós-correção): `qa.md` capacidade 3 (mantendo "Não execute suítes
  por especialidade por conta própria"), `eng-software.md` bloco "Scripts de
  testes-produto" (L285-289) e `curador-produto.md` (L132-144), com os
  termos do bloco "Dois níveis de teste" preservados.
- **Task 9 (frente 2 — elemento Registro de Alterações na Especificação do
  Produto):** automatizado — teste novo `tests/docs/test_registro_alteracoes.py`
  (a criar na execução; lê `docs/README.md`: elemento na tabela, subseção
  nas Regras de Documentação, índice apontando `docs/changes/`; confirma a
  existência do índice) e testes existentes do scaffold e do template
  (`tests/scaffold/test_mapa_produto.py`,
  `tests/cli/test_scaffold_mapa_curadoria.py`). Manual qa — leitura
  comparativa da spec editada com a seção "Registro de alterações" do
  framework (linhas 54-68), o passo 7.3 e o template
  `default-artifacts/doc-readme-template.md` (três pontos: linha na tabela
  com destino `docs/changes/`, subseção, índice); rastro de aprovação — as
  aprovações humanas por seção registradas no plano pela curadoria
  (`## Decisões`/`## Registros de trabalho`); sem rastro, reportar ao
  devflow como falha de processo (não é finding de suíte).
- **Task 10 (Registro de Alterações na finalização):** automatizado — suíte
  `tests/agents/` (inclui `test_review_suites_gate.py` se os marcadores
  mudarem). Manual qa — leitura comparativa contra a seção "Registro de
  alterações" e o passo 7.3 do framework: dois ramos (elemento previsto e
  não previsto) na autorização de finalização; curador-produto produz
  registro e índice somente quando solicitado, com destino lido da
  Especificação do Produto.

### Critérios de aprovação da fase de Testes

1. Agregador com `status: pass` (exit 0) e nenhum finding bloqueante;
   evidência JSON `{ status, findings[] }` registrada em
   `## Evidências de Testes — Testes`.
2. Cobertura total ≥ 70% (bloqueante abaixo; critério interno da suíte
   backend).
3. Roteiro manual do qa com todos os itens verdes.
4. Contingência da suíte meta verificada (diff do ciclo sob
   `testes-produto/` vazio, ou suíte meta executada).
5. Skips apenas os de plataforma declarados nos próprios testes
   (`requires_posix`, `requires_windows`), com motivo; nenhum teste deixado
   de fora da suíte.
6. Validação da evidência pelo curador-produto concluída (passo 6.2; gate
   para a transição à Finalização).

### Fluxo em caso de falha

1. Registrar o finding na evidência (JSON do agregador e contexto); teste
   aprovado é spec, nunca alterado para passar.
2. Roteamento por especialidade (passo 6.3 do framework): backend →
   `eng-software`; dados → `dba`; segurança automática → `sec`; frontend →
   `front`. Neste ciclo as mudanças são Markdown e testes de conteúdo:
   falhas esperadas são de backend; dados e frontend não estão no escopo.
3. Após a correção, o ciclo volta à Construção e passa pela Revisão antes de
   nova execução final; a suíte final não é reexecuída a cada correção
   pequena.
4. Após duas execuções finais com falha, antes da terceira, o devflow
   apresenta a situação ao humano (nova rodada ou outra intervenção).
5. Contradição entre testes (redação antiga convivendo com a nova) volta ao
   Planejamento como mudança de spec, registrada neste plano; nunca é
   resolvida alterando teste na Construção.

### Testes manuais de agente

Não se aplicam a este ciclo. As tasks alteram texto de prompts e testes de
conteúdo; nenhum critério de aceitação exige rodada com agentes, o efeito
comportamental das políticas novas só é observável em ciclos futuros e a
aderência textual fica guardada pelos testes de conteúdo e pela revisão.
Rodada de fumaça com o devflow real seria opcional, não determinística e
fora deste plano; se o humano quiser, é decisão de escopo mediada pelo
devflow (não bloqueia este planejamento). Se aplicasse em ciclo futuro, a
evidência seria registrada em `## Evidências de Testes — Testes` como
cenário manual, com roteiro, resultado por passo e instância usada.

## Perguntas

(Nenhuma pendente.)

## Revisão do Plano

Parecer do `rev` (instância nova e independente, sem contexto do executor),
2026-10-25. Fontes: este plano, o pedido original do humano (ajustar o repo ao
framework novo da bundle e adotar o Registro de Alterações),
`docs/framework-desenvolvimento-agentico.md` pós-merge,
`docs/testes-por-especialidade.md`, `AGENTS.md` e verificação pontual
(leitura, grep e git) dos artefatos auditados. Sem suíte, agregador ou teste
demorado, conforme a regra da fase Revisão.

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|--------|------------------|------------|
| 1 | Lacuna de cobertura do escopo: a frente 2 (adotar Registro de Alterações editando a Especificação do Produto `docs/README.md`, com aprovação humana por seção e destino `docs/changes/`) não tem task na Task List, nem critérios de aceitação, verificação ou momento de execução; a Task 8 depende do elemento existir e o Plano de Testes não tem verificação por task para ela. Verificação pontual: `docs/README.md` não traz o elemento (tabela de Elementos de Especificação e Regras de Documentação) e `docs/changes/` não existe; `src/opencode_config/cli/scaffold_mapa.py` (linhas 26, 49 e 116-120) já prevê o elemento, o que torna a inconsistência visível | `devflow` registra a frente 2 como task (curador-produto mediado pelo `devflow`, aprovação por seção; critérios: elemento na tabela, subseção nas Regras de Documentação e índice criado; verificação: testes que leem `docs/README.md`), ordenada antes da Task 8 e da finalização, ou leva ao humano a decisão explícita de aceitar a ausência | bloqueante |
| 2 | Inconsistência da auditoria: o eco da política antiga de execução ("sempre que se desenvolve funcionalidade" com reexecução pós-correção), o mesmo padrão da divergência D5 do `qa.md`, também está em `harness-conf/agents/eng-software.md` (linhas 285-289), `harness-conf/agents/curador-produto.md` (linhas 132-144) e no bloco "Dois níveis de teste" da seção 6 do `devflow.md` (linhas 484-491), sem divergência na tabela e sem cobertura em task; `eng-software` consta na lista "Sem divergência (aderente pós-merge)", em desacordo com o artefato real. Nenhum teste guarda essa frase (`test_key_agents_declare_two_test_levels` exige só os termos do bloco), então a execução final não pegaria o furo | Estender a tabela de divergências (D5 passa a cobrir os quatro artefatos, ou nova entrada D9) e cobrir com task: ajustar `eng-software.md` e `curador-produto.md` (nova micro-task ou extensão da Task 7), incluir explicitamente o bloco "Dois níveis de teste" do devflow no escopo da Task 5 e acrescentar a checagem no roteiro manual do qa | bloqueante |
| 3 | Contradição interna sobre a decisão das subseções de Instruções por Agente: `## Perguntas` mantém a decisão pendente e a Task 3 declara depender dela, mas o `## Histórico` registra "Decisão humana: subseções de Instruções por Agente no padrão do template" e o Plano de Testes afirma "a decisão humana de 2026-10-25 sobre as subseções de Instruções por Agente (padrão `SEM INSTRUÇÕES A PEDIDO DO HUMANO`, informada pelo devflow)"; o executor não consegue determinar se a decisão existe | `devflow` esclarece com o humano e consolida o plano: decisão confirmada vai para `## Decisões`, `## Perguntas` é limpa e a Task 3 com a seção Regras de Produto perdem o "(a definir)"; decisão não confirmada corrige o Histórico e o Plano de Testes | média |
| 4 | Lacuna de verificação local: as Verification das Tasks 4, 5 e 7 não citam `tests/agents/test_executores_instrucoes.py`, cujo `test_key_agents_declare_two_test_levels` exige em devflow, qa, eng-software e curador-produto exatamente uma ocorrência de "dois níveis de teste" e os termos "testes da aplicação", "testes dos scripts" e "somente quando os scripts mudam"; as reescritas desses blocos (Tasks 5 e 7 e a correção do achado 2) podem quebrar o teste fora da verificação da task | Incluir esse arquivo de teste nas Verification das tasks que editam esses blocos | baixa |
| 5 | Desvio de rótulo: os três checkpoints chamam a execução `-m all` de "suíte unit local"; o atalho cobre `unit or integration` (conforme `AGENTS.md` e o conftest). O comando está correto, o rótulo não | Ajustar o rótulo para "suíte local (`-m all`)" nos checkpoints | baixa |

### Pontos que exigem decisão humana antes de prosseguir

- Achado 1: aceitar a ausência de task para a frente 2 ou registrar a task.
- Achado 3: confirmar qual versão vale sobre a decisão das subseções
  (decidida em 2026-10-25 ou ainda pendente).

### Veredicto

[ ] Aprovado sem ressalvas
[ ] Aprovado com melhorias opcionais
[x] Bloqueado — resolver achados bloqueantes antes de prosseguir
    (achados 1 e 2 são ajustes no próprio plano: cobertura da frente 2 e
    extensão do mapeamento de divergências; o achado 3 pede consolidação de
    decisão antes da Construção)

### Evidências (rev)

- [x] Artefato lido: `plan/ajuste-framework-novo.md` (completo).
- [x] Plano ou insumos originais recebidos consultados: sim
      (`plan/analise-diferencas-framework.md`, framework pós-merge,
      `docs/testes-por-especialidade.md`, `AGENTS.md`, `docs/README.md`).
- [x] Checklist integrativo: 7 dimensões aplicáveis verificadas
      (cobertura de testes frente a requisitos; documentação frente a
      Diretrizes e Regras de Produto; spec frente a Especificação do
      Produto; aderência ao escopo; cobertura total do escopo recebido;
      contradições e lacunas; coerência do plano de testes com a política
      nova de execução final única e com as regras de teste do repo).
- [x] Verificação pontual (sem suíte): devflow.md, qa.md, eng-software.md,
      curador-produto.md, `tests/agents/test_devflow.py`,
      `tests/agents/test_review_suites_gate.py`,
      `tests/agents/test_executores_instrucoes.py`,
      `src/opencode_config/cli/scaffold_mapa.py`, `testes-produto/`,
      `docs/changes/` (inexistente), git log (merge `1a2e861f`; save point
      `c402ba2b`).
- [x] Achados encontrados: 5 total, 2 bloqueantes, 1 média, 2 baixas.

### 2ª revisão — 2026-10-25

Parecer do `rev` (instância nova e independente, sem contexto dos
executores), fase Revisão do Plano. Objeto: correções aplicadas após a 1ª
revisão e integridade global do consolidado (coesão das seções, numeração e
referências cruzadas pós-renumeração, critérios testáveis, dependências,
cobertura do escopo aprovado e compatibilidade do Plano de Testes com as
tasks). Fontes: este plano, os insumos originais do ciclo e verificação
pontual (leitura e grep) dos artefatos citados. Sem suíte, agregador ou
teste demorado, conforme a regra da fase Revisão.

#### Conferência das correções da 1ª revisão (5/5 aplicadas)

1. Achado 1 (bloqueante) aplicado: Task 8 criada para a frente 2, com teste
   novo `tests/docs/test_registro_alteracoes.py`, insumos de conformidade
   (framework, linhas 54-68, e passo 7.3), três pontos na spec e criação de
   `docs/changes/` com índice; ex-Task 8 renumerada para Task 9; checkpoint
   final passou a Tasks 6-9; Plano de Testes ganhou verificação por task da
   Task 8 com rastro das aprovações por seção. Verificação pontual:
   `docs/README.md` não traz o elemento nem índice e `docs/changes/` não
   existe (premissa procede); o contrato já está no scaffold
   (`src/opencode_config/cli/scaffold_mapa.py`, linhas 26, 49 e faixa
   114-128) e no template `doc-readme-template.md`.
2. Achado 2 (bloqueante) aplicado: D5 estendida aos quatro artefatos; bloco
   "Dois níveis de teste" do devflow (L484-491, conferido) incluído na
   Task 5; Task 7 ampliada a `qa.md`, `eng-software.md` e
   `curador-produto.md`; `eng-software.md` fora da lista de aderentes;
   checagens transversais no roteiro manual do qa. Ecos da política antiga
   confirmados por grep nos quatro arquivos (`qa.md` L227;
   `eng-software.md` ~L285-289; `curador-produto.md` ~L132-144;
   `devflow.md` L484-491).
3. Achado 3 (média) aplicado: decisão humana consolidada em `## Decisões`
   (com o literal), `## Perguntas` limpa e "(a definir)" removido da Task 3
   e das Regras de Produto. As duas ocorrências restantes de "a definir" no
   plano são prosa legítima da Task 8 (linha 523) e citação histórica no
   parecer da 1ª revisão (registro permanente, corretamente preservado).
4. Achado 4 (baixa) aplicado: `test_executores_instrucoes.py` nas
   Verification das Tasks 4, 5 e 7; conferido que
   `test_key_agents_declare_two_test_levels` exige exatamente uma ocorrência
   de "dois níveis de teste" e os termos citados nos quatro agentes.
5. Achado 5 (baixa) aplicado: os três checkpoints usam o rótulo "Suíte
   local (`-m all`)".

#### Integridade global conferida

- Numeração e referências cruzadas pós-renumeração coerentes: intro do Task
  List, checkpoint "após Tasks 6-9", dependências da Task 9, ordem
  sequencial nos Riscos (2 → 4 → 5 → 9), risco de destino citando a Task 8,
  escopo das Regras de Produto, itens por task 1-9 do Plano de Testes e
  nota de atualização; registros históricos de "8 tasks" preservados como
  histórico, com o registro posterior do curador explicando as 9 atuais.
- Todos os nomes de testes citados existem (conferido em
  `tests/agents/test_devflow.py` e `test_review_suites_gate.py`, incluindo
  `test_devflow_evidence_validated_at_end_of_test_phase`, que de fato exige
  "re-executar", como a Task 5 registra).
- Mapeamento divergência ↔ task completo: D1→T4, D2→T5, D3→T9, D4→T6,
  D5→T7 (e bloco do devflow na T5), D6→T2, D7→T1, D8→T3.
- Cobertura do escopo aprovado: pontos menores nas Tasks 1-3; frente 2 na
  Task 8; frente 3 no Plano de Testes (execução final única na fase de
  Testes); mapa de modelos registrado no arquivo (premissa 9 do framework
  atendida).
- Plano de Testes compatível com `docs/testes-por-especialidade.md`
  (agregador sem argumentos, JSON `{ status, findings[] }`, cobertura
  ≥ 70%, ferramentas do preflight) e com a política nova de execução final
  única; `tests/docs/` será coletado pelo `-m all` (`testpaths = ["tests"]`
  no `pyproject.toml`).

#### Achados

<table>
<tr>
<th>#</th><th>Achado</th><th>Ação recomendada</th><th>Severidade</th>
</tr>
<tr>
<td>1</td>
<td>
Lacuna de ordenação em arquivo compartilhado: <code>curador-produto.md</code> é
editado pela Task 7 (orientação ao humano na entrevista, L132-144, dentro da
capacidade 2) e pela Task 9(b) (acréscimo de capacidade na seção de
capacidades, hoje numeradas 1-6), sem ordem relativa declarada entre as duas
tasks; a tabela de riscos mapeia apenas a edição multi-task do
<code>devflow.md</code>. Verificação pontual: as regiões são distintas, a
capacidade nova não desloca as referências de linha da Task 7 e os commits
atômicos por task mitigam conflito; risco residual baixo.
</td>
<td>
`eng-software` declara a ordem (Task 7 antes da Task 9) na dependência da
Task 9, ou registra no plano nota de que as regiões editadas são
independentes
</td>
<td>baixa</td>
</tr>
</table>

#### Veredicto

[ ] Aprovado sem ressalvas
[x] Aprovado com melhorias opcionais
[ ] Bloqueado — resolver achados bloqueantes antes de prosseguir

Segunda revisão com somente baixas, nos termos da fase Revisão do framework:
o Fluxo segue em frente ou pergunta ao humano se considerar o conjunto
relevante; a mediação é do `devflow`.

#### Evidências (rev — 2ª revisão)

- [x] Artefato lido: `plan/ajuste-framework-novo.md` (completo).
- [x] Plano ou insumos originais recebidos consultados: sim
      (`docs/framework-desenvolvimento-agentico.md` pós-merge,
      `docs/workflow-definicao-escopo.md`, `AGENTS.md` da raiz,
      `plan/analise-diferencas-framework.md`,
      `docs/testes-por-especialidade.md`).
- [x] Correções da 1ª revisão conferidas: 5/5 aplicadas.
- [x] Checklist integrativo: 9 dimensões verificadas (correções da 1ª
      revisão; numeração e referências cruzadas; cobertura de testes frente
      às tasks; documentação frente a Diretrizes e Regras de Produto; spec
      frente à Especificação do Produto; aderência ao framework novo;
      cobertura total do escopo nas três frentes; contradições e lacunas;
      coerência do Plano de Testes com a spec de testes e a execução final
      única). BD ↔ código, segurança ↔ implementação e UI ↔ identidade
      visual: não aplicáveis ao escopo (sem modelo de dados e sem UI;
      segurança sem matéria, conforme avaliação da frente 1).
- [x] Verificação pontual (sem suíte): `devflow.md` (`/plan` L106/191;
      "Resubmeter" L326/423/428/468; "três falhas" L338/501; bloco "Dois
      níveis de teste" L484-491), `qa.md` L227, `eng-software.md` L283-291,
      `curador-produto.md` L130-146 e estrutura de capacidades, `AGENTS.md`
      (subseções atuais), `docs/README.md` (sem o elemento), `docs/changes/`
      (inexistente), `scaffold_mapa.py`, `tests/agents/` (nomes citados
      existem), `pyproject.toml` (`testpaths`).
- [x] Achados encontrados: 1 total, 0 bloqueantes, 0 médias, 1 baixa.

## Revisão da Construção

Parecer do `rev` (instância nova e independente, sem acesso ao histórico do
executor), 2026-10-26. Objeto: a construção das Tasks 1-11 — atendimento dos
Acceptance criteria nos artefatos reais, fidelidade às decisões humanas de
`## Decisões`, consistência integrativa framework ↔ agentes ↔ spec de testes ↔
`AGENTS.md`, coerência dos testes de conteúdo e escopo do diff
(`7a72f89d..7da22ef3`). Fontes: este plano completo, os artefatos editados e
verificação pontual (leitura, grep e git show/diff por commit; sem suíte,
conforme a regra da fase Revisão).

### Conferência por task (Acceptance criteria)

- Task 1 (âncoras): atendida. Âncoras acentuadas no framework (linhas 10-11,
  88, 89 e 123: `#governança-de-produto`, `#ideação`, `#construção`,
  `#revisão`); `tests/agents/test_framework_anchors.py` guarda a regra geral
  (toda âncora interna resolve para título existente).
- Task 2 (`plan/`): atendida. Framework linha 136-137 e devflow linhas 109 e
  194 usam `plan/`; busca literal por "pasta `/plan`" vazia em `docs/` e
  `harness-conf/`.
- Task 3 (subseções): atendida. `AGENTS.md` linhas 261, 265 e 269
  (`#### devflow`, `#### analista`, `#### revisor-historia`), cada uma com o
  literal `SEM INSTRUÇÕES A PEDIDO DO HUMANO`; seção sem comando de suíte.
- Task 4 (re-revisão por severidade): atendida. Seção "Re-revisão"
  (linhas 326-350), passo 3.3 e parágrafo da seção 3 (linhas 444-458),
  itens pós-correção da seção 5 (linhas 492-503) e bullet de Governança
  (linhas 575-577) com a regra nova, revisão automática pós-bloqueante
  corrigido e contagem que não reinicia; zero ocorrências de "Resubmeter" e
  de "Somente uma resposta afirmativa".
- Task 5 (contraste de níveis de teste): atendida. Os dois parágrafos
  aprovados estão no framework (linhas 206-212) verbatim, conferidos palavra
  por palavra contra `## Decisões`; gate de aprovação prévia registrado em
  `## Decisões` e Registros de trabalho (commit `c2326c90`); sem contradição
  com as Instruções por Agente do `AGENTS.md` nem com o "TDD" da Construção.
- Task 6 (execução final única): PARCIAL — ver achado 1. O texto pós-tabela
  da seção 6 (linhas 516-540) foi reescrito corretamente (bloco "Dois níveis
  de teste" sem o eco antigo e com os termos exigidos, execução final única,
  retorno Construção → Revisão → Testes, pergunta antes da terceira execução),
  mas a seção "#### Testes determinísticos" dos Gates (linhas 352-365) não
  foi reescrita, como o Description da task exigia.
- Task 7 (spec local de testes): atendida. Item 1 de "Dois níveis de teste"
  em `docs/testes-por-especialidade.md` com a redação do template novo
  (diff `11cec121`); item 2 intacto no mesmo diff.
- Task 8 (eco da política antiga): atendida. Diffs `de1d9d47` nos três
  agentes (`qa.md` capacidade 3 com reexecução somente após Construção e
  Revisão e mantendo "Não execute suítes por especialidade por conta
  própria" na linha 267; `eng-software.md` bloco "Scripts de
  testes-produto"; `curador-produto.md` orientação ao humano); grep global
  de "sempre que se desenvolve funcionalidade" vazio no repo; teste novo
  `test_key_agents_use_final_suite_policy_without_legacy_echo`.
- Task 9 (elemento Registro de Alterações): atendida nos três pontos, com
  uma ressalva de escopo (achado 4). `docs/README.md`: linha do elemento na
  tabela (linha 76, "Markdown curto por ciclo + índice | curador-produto |
  docs/changes/"), subseção "##### Registro de Alterações" (linhas 123-136)
  conforme aprovado, índice com a linha de Regras de Produto usando o rótulo
  novo "armazenado no planejamento e descartado depois" (linha 16) e célula
  Destino da tabela com o mesmo rótulo (linha 68); subseção existente de
  Regras de Produto preservada (comportamento intacto, linhas 117-121);
  `docs/changes/README.md` criado como índice vazio;
  `tests/docs/test_registro_alteracoes.py` com as 4 asserções do esboço e o
  rótulo novo no índice.
- Task 10 (finalização): atendida. Devflow "Fluxo posterior — FINALIZAÇÃO"
  item 5 com os dois ramos (previsto/não previsto; diff `b8e05f40`);
  curador-produto capacidade 5 (produzir registro e índice na finalização
  autorizada, por solicitação, destino lido da Especificação do Produto);
  marcadores "4. Se o humano recusar" e "5. Quando o curador retornar OK"
  preservados; testes `test_finalization_authorization_handles_change_record_branches`
  e `test_curador_produto_waits_for_caller_before_revalidation_or_deletion`
  atualizados.
- Task 11 (papel do devflow): PARCIAL — ver achado 2. Frontmatter com
  `bash: allow` e `websearch: allow`, corpo e description sem "stateless"
  (diff `ef08558d`), premissa 2 do framework atualizada, testes
  `test_devflow_routes_with_tools_for_human_interaction` e
  `test_planning_agents_websearch.py` (devflow em PLANNING_AGENTS);
  aprovação pós-fato ainda pendente (achado 5).

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|--------|------------------|------------|
| 1 | Desvio da Task 6: a seção "#### Testes determinísticos" dos Gates controlados pelo humano (`harness-conf/agents/devflow.md`, linhas 354-365) mantém o modelo antigo — "reexecução obrigatória" a cada correção e o gate de "três falhas consecutivas" com "análise diagnóstica adicional" — que a task mandava remover. O devflow passa a carregar duas regras de gate contraditórias no mesmo arquivo (seção 6: pergunta antes da terceira execução para qualquer falha; Gates: pergunta após três falhas consecutivas da mesma falha), em desacordo com o passo 6.3 do framework. O Acceptance criterion "devflow sem o gate de três falhas" não foi atendido no artefato real | `eng-software` reescreve a seção "#### Testes determinísticos" para a regra da execução final única (mesma unidade lógica da Task 6), atualizando os testes de conteúdo correspondentes | bloqueante |
| 2 | Desvio da Task 11: o corpo do devflow (linhas 220-222) mantém "o `devflow` não recebe permissão de terminal e não commita", a restrição de roteador sem ferramentas que a task mandava remover de "outros arquivos que reproduzam a restrição" — no caso, o próprio agente. Contradição interna com o frontmatter `bash: allow` e com a decisão humana de 2026-10-26; o teste novo não cobre a frase (quebra de linha a torna invisível a greps de linha única e o assert nega apenas "roteador stateless"). A parte verdadeira da frase (não commita; único committer é `eng-software`) deve permanecer, com a justificativa reescrita | `eng-software` reescreve a justificativa do checkpoint (delegação a comitador sem negar a permissão de terminal), aproveitando a revisão humana pós-fato da redação da Task 11 como janela de correção | bloqueante |
| 3 | Cobertura falsa nos testes da Task 6: `test_devflow_requires_deterministic_retries_and_blocks_finalization` (`tests/agents/test_devflow.py`) e `test_deterministic_failure_retries_block_finalization` (`tests/agents/test_review_suites_gate.py`) aplicam os asserts negativos ("três falhas consecutivas" / "análise diagnóstica adicional" `not in`) apenas ao slice "### 6. TESTES" do devflow, razão pela qual o achado 1 passou verde. O contrato automatizado "devflow sem o gate antigo" não vale para o arquivo todo; a checagem manual do qa na fase de Testes cobriria o furo, mas tarde | Na mesma correção do achado 1, estender os asserts negativos ao arquivo inteiro (ou incluir a seção dos Gates no slice), codificando o contrato na abrangência que o critério declara | média |
| 4 | Desvio do Acceptance criterion da Task 9 ("Templates de `default-artifacts/` inalterados"): o commit `977dc9b2` alterou `harness-conf/agents/default-artifacts/doc-readme-template.md` e `src/opencode_config/cli/scaffold_mapa.py` para o rótulo novo de Regras de Produto. A mudança é coerente com a decisão humana do rótulo (manter o scaffold gerando "não armazenado"/"nenhum" contradiria a spec aprovada) e está registrada nos Registros de trabalho, mas a decisão registrada em `## Decisões` nomeia a célula Destino da tabela de Elementos sem citar template e scaffold, e a regra do repo exige decisão e escopo próprios para evoluir artefato default | `devflow` submete a ratificação humana explícita da mudança em `default-artifacts/` e do scaffold; ratificada, atualizar o critério da Task 9 e o registro para deixar a decisão rastreável | média |
| 5 | Pendência de processo da Task 11: o critério "aprovação humana pós-fato da redação fica registrada nesta task" ainda não pode ser encerrado — o registro de trabalho declara "Redação submetida à revisão humana pós-fato; aprovação ainda pendente". Não é falha de construção; a task permanece aberta até o registro | `devflow` conduz a revisão pós-fato com o humano (idealmente já com os achados 2 e 3 resolvidos, para revisar a redação final) e registra a decisão na task | baixa |

### Notas de resolução dos achados

- Achado 4 resolvido: a decisão humana de 2026-10-26 foi consolidada em
  `## Decisões`, com o literal "vamos mudar, inclusive no template, para não
  confundir depois" e abrangência nos três lugares do rótulo de Regras de
  Produto. O Acceptance criterion da Task 9 registra a exceção; o restante
  dos templates permanece inalterado.
- Achados 1, 2 e 3 resolvidos pelo `eng-software` (commit `8401f49b`): seção
  "Testes determinísticos" dos Gates reescrita para a execução final única,
  justificativa do checkpoint sem negar permissão de terminal (mantendo o
  `eng-software` como único committer) e asserts negativos estendidos ao
  arquivo inteiro nos testes da Task 6. Suíte de agentes verde (241 passed).
- Achado 5 resolvido: revisão pós-fato conduzida pelo devflow; o humano
  aprovou a redação em 2026-10-26 (literal "aprovado."), registrada em
  `## Decisões`.

### Veredicto

[ ] Aprovado sem ressalvas
[ ] Aprovado com melhorias opcionais
[x] Bloqueado — resolver achados bloqueantes antes de prosseguir
    (achados 1 e 2 são critérios de aceitação não atendidos nos artefatos
    reais; a correção roteia por `eng-software`, com os testes na mesma
    unidade lógica. Escopo do diff verificado: fora os commits de `plan/`
    (registro de hash e evidências, esperados), nenhuma alteração fora do
    previsto no plano)

### Evidências (rev — Revisão da Construção)

- [x] Artefato lido: `plan/ajuste-framework-novo.md` (completo).
- [x] Plano ou insumos originais recebidos consultados: sim
      (`docs/framework-desenvolvimento-agentico.md` pós-construção,
      `docs/README.md`, `docs/changes/README.md`,
      `docs/testes-por-especialidade.md`, `AGENTS.md` da raiz,
      `harness-conf/agents/{devflow,qa,eng-software,curador-produto}.md`,
      `harness-conf/agents/default-artifacts/doc-readme-template.md`,
      `src/opencode_config/cli/scaffold_mapa.py`).
- [x] Checklist integrativo: 9 dimensões verificadas (Acceptance criteria
      por task 1-11; fidelidade às decisões humanas — Task 5 verbatim e as
      três seções da Task 9 com o rótulo novo sem mudança de comportamento;
      consistência framework ↔ agentes ↔ spec ↔ `AGENTS.md`; coerência dos
      testes de conteúdo; cobertura total do escopo; contradições e lacunas;
      escopo do diff). BD ↔ código, segurança e UI: não aplicáveis (sem
      modelo de dados, sem código de produção novo além do rótulo no
      scaffold, sem UI).
- [x] Verificação pontual (sem suîte): `git log`/`git diff --name-only`
      `7a72f89d..7da22ef3`; `git show` dos commits `c947d9e7`, `65aabaa7`,
      `40fe79bb`, `433381cc`, `c2326c90`, `15ad241d`, `ef08558d`, `11cec121`,
      `de1d9d47`, `1106a06b`, `977dc9b2`, `b8e05f40`; greps de "Resubmeter",
      "três falhas", "análise diagnóstica", "stateless", "pasta `/plan`",
      "sempre que se desenvolve funcionalidade", "Somente uma resposta
      afirmativa"; leitura de `tests/agents/test_devflow.py`,
      `test_review_suites_gate.py`, `test_executores_instrucoes.py`,
      `test_framework_anchors.py`, `test_workflow_consistency.py`,
      `test_planning_agents_websearch.py`, `test_curador_produto.py`,
      `tests/docs/test_registro_alteracoes.py`; conferência de linhas
      adicionadas > 120 colunas (nenhuma).
- [x] Achados encontrados: 5 total, 2 bloqueantes, 2 médias, 1 baixa.

### 2ª revisão da construção

Parecer do `rev` (instância nova e independente), 2026-10-26. Objeto: as
correções dos 5 achados da 1ª revisão — commit `8401f49b` (artefatos) e
registro `a4cada85` (plano). Escopo fechado `7da22ef3..a4cada85`; a
construção aprovada na 1ª revisão (`7a72f89d..7da22ef3`) não foi
revisitada. Verificação por leitura, grep, git show/diff e teste pontual
dos dois testes corrigidos; sem suíte.

#### Conferência por achado

- **Achado 1 (bloqueante) — resolvido.** A seção "#### Testes
  determinísticos" dos Gates (`harness-conf/agents/devflow.md`, linhas
  355-364) foi reescrita no commit `8401f49b` para o gate novo: execução
  final sobre o conjunto acumulado de alterações, retorno Construção →
  Revisão → Testes e pergunta ao humano antes da terceira execução
  depois de duas execuções finais com falha, valendo para qualquer
  falha. Grep no arquivo inteiro: zero ocorrências de "três falhas",
  "análise diagnóstica" e "reexecução obrigatória". Coerente com a
  seção 6 do mesmo arquivo (linhas 522-539: mesma regra, mesmos
  termos) e com o Description e os Acceptance criteria da Task 6
  (linhas 680-699).
- **Achado 2 (bloqueante) — resolvido.** A frase "não recebe permissão
  de terminal" não existe mais no arquivo (grep vazio no arquivo
  inteiro). A justificativa do checkpoint (linhas 220-225) delega o
  commit ao `eng-software` como único committer, mantém "não commita,
  por separação de papéis" e situa a permissão de terminal nas
  verificações pontuais — sem contradição com o frontmatter
  `bash: allow` (linha 22) nem com a Premissa 2 do framework (linhas
  300-304).
- **Achado 3 (média) — resolvido.** Os dois testes aplicam agora
  asserts negativos sobre o arquivo inteiro (`normalized_file`):
  `tests/agents/test_devflow.py` linhas 421 e 452-455 (inclui "não
  recebe permissão de terminal" ausente e "não commita" presente, mais
  asserts positivos sobre o slice dos Gates, linhas 419-451) e
  `tests/agents/test_review_suites_gate.py` linhas 176 e 199-200.
  "Testes determinísticos" ocorre uma única vez no devflow, portanto o
  slice dos Gates cobre a seção certa. Execução pontual dos dois
  testes: 2 passed.
- **Achado 4 (média) — resolvido.** Decisão consolidada em `##
  Decisões` (linhas 82-97) com o literal "vamos mudar, inclusive no
  template, para não confundir depois" e abrangência do rótulo nos
  três lugares; exceção registrada no critério da Task 9 (linhas
  853-855); nota de resolução nas linhas 1506-1510. Rótulo
  "armazenado no planejamento e descartado depois" conferido no HEAD
  nos três artefatos (`docs/README.md` linhas 16 e 68,
  `doc-readme-template.md` linha 72, `scaffold_mapa.py` linhas 19 e
  43).
- **Achado 5 (baixa) — resolvido.** Aprovação pós-fato registrada em
  `## Decisões` (linhas 77-81) com o literal "aprovado." (2026-10-26) e
  escopo da redação aprovada (corpo do `devflow` e Premissa 2 do
  framework, conferida nas linhas 300-304); nota de resolução nas
  linhas 1516-1518.

#### Achados novos

Nenhum. Escopo do diff de correção conforme o esperado: `8401f49b`
toca exatamente `harness-conf/agents/devflow.md`,
`tests/agents/test_devflow.py`, `tests/agents/test_review_suites_gate.py`
e este plano; `a4cada85` apenas o plano. Nenhuma linha acima de 120
colunas nos arquivos alterados.

#### Veredicto

[x] Aprovado sem ressalvas
[ ] Aprovado com melhorias opcionais
[ ] Bloqueado — resolver achados bloqueantes antes de prosseguir
    (os 5 achados da 1ª revisão estão resolvidos, sem achados novos)

### Evidências (rev — 2ª revisão da construção)

- [x] Artefato lido: `plan/ajuste-framework-novo.md` (parecer da 1ª
      revisão, `## Decisões`, Tasks 6 e 9), `harness-conf/agents/devflow.md`,
      `tests/agents/test_devflow.py`, `tests/agents/test_review_suites_gate.py`,
      `docs/framework-desenvolvimento-agentico.md` (Premissas).
- [x] Plano ou insumos originais recebidos consultados: sim (Description e
      Acceptance criteria das Tasks 6, 9 e 11; decisões humanas).
- [x] Checklist integrativo: dimensões aplicáveis a esta rodada —
      aderência ao plano de correção (5/5 achados), consistência
      framework ↔ devflow ↔ testes de conteúdo, contradições internas,
      escopo do diff. BD, segurança e UI: não aplicáveis.
- [x] Verificação pontual: `git show 8401f49b` (diff completo) e
      `git show --stat a4cada85`; greps de "três falhas", "análise
      diagnóstica", "reexecução obrigatória", "permissão de terminal",
      "Testes determinísticos" e do rótulo de Regras de Produto nos
      três lugares; teste pontual dos dois testes corrigidos
      (2 passed); conferência de linhas > 120 colunas (nenhuma).
- [x] Achados encontrados: 0 novos.

## Evidências de Testes — Testes

### Preflight

- [x] `.venv/bin/python` presente, Python 3.12.3, `pytest` 9.1.1 e
      `pytest-cov` 7.1.0 importáveis.
- [x] `ruff` 0.16.8, `shellcheck` 0.11.0, `pwsh` 7.4.6 com
      `PSScriptAnalyzer` carregável, `gitleaks` 8.24.2, `pip-audit` 2.10.1 e
      `bandit` 1.9.4 presentes.
- [x] `java` 21.0.6 e `gradle` 8.10.2 presentes para as specs Concordion.
- [x] O launcher global `python` não está instalado. O comando foi resolvido
      pela `.venv`, sem alterar o repositório: `PATH="$PWD/.venv/bin:$PATH"
      python testes-produto`.

### Execução final única

- [x] Comando: `PATH="$PWD/.venv/bin:$PATH" python testes-produto`, timeout de
      600 segundos, executado uma única vez na raiz do checkout.
- [x] Resultado: exit 0, agregador com `{"status":"pass","findings":[]}`.
- [x] Contagens disponíveis: 2 suítes executadas, 0 findings, 0 findings
      bloqueantes; três fixtures Concordion passaram, sem falhas ou skips.
      A interface do agregador não expõe a contagem individual de casos pytest.
- [x] Cobertura do artefato `.coverage`: 4.518 statements, 638 não cobertos,
      86% total. O mínimo de 70% foi atendido; não há baseline deste ciclo
      para calcular delta.
- [x] Artefatos gerados: JSON em stdout, `.coverage`, três XML em
      `build/test-results/test/` e relatório HTML em
      `build/reports/tests/test/index.html`.

### Suíte meta

- [x] Não aplicável. `git diff --stat 1a2e861f..a4cada85 -- testes-produto/`
      não produziu saída e não houve alteração em `testes-produto/` no ciclo.
      A suíte `testes-produto/tests/` não foi executada.

### Roteiro manual por task

- [x] Task 1: os quatro links amostrados usam `#governança-de-produto`,
      `#ideação`, `#construção` e `#revisão`, correspondendo aos títulos reais.
- [x] Task 2: não há ocorrência da redação antiga `pasta /plan` no framework
      ou no `devflow`; a redação vigente usa `plan/`.
- [x] Task 3: `AGENTS.md` contém `devflow`, `analista` e `revisor-historia`,
      cada um com `SEM INSTRUÇÕES A PEDIDO DO HUMANO`; não há comando de suíte
      nessa seção.
- [x] Task 4: `devflow` aplica severidade, revisão automática após bloqueante
      corrigido, perguntas humanas nos demais pontos e contagem sem reinício.
- [x] Task 5: a leitura comparativa confirmou TDD e testes pontuais na
      Construção e nas correções, contra suíte completa somente na execução final
      da fase de Testes. O gate de aprovação humana anterior à persistência está
      registrado em `## Decisões` antes dos registros de execução da task.
- [x] Task 6: não há “três falhas consecutivas” nem “análise diagnóstica
      adicional”. O texto exige retorno Construção, Revisão e Testes, pergunta ao
      humano antes da terceira execução e remove o eco da política antiga.
- [x] Task 7: o item 1 da spec local coincide com a política do template novo;
      o item 2 permaneceu intacto, inclusive a execução da suíte meta só quando
      os scripts mudam.
- [x] Task 8: `qa.md`, `eng-software.md` e `curador-produto.md` não contêm o
      eco antigo nem reexecução imediata. Os termos dos dois níveis e os blocos
      de boilerplate foram preservados.
- [x] Task 9: `docs/README.md` prevê Registro de Alterações na tabela, nas
      Regras de Documentação e no índice; `docs/changes/README.md` existe. As
      aprovações humanas por seção estão registradas em `## Decisões` e nos
      `## Registros de trabalho` do plano.
- [x] Task 10: `devflow` cobre os ramos com e sem Registro de Alterações;
      `curador-produto` só produz registro e índice quando solicitado e lê o
      destino da Especificação do Produto. A leitura bate com o passo 7.3.
- [x] Task 11: `devflow` continua roteador com delegação máxima, tem `bash` e
      `websearch` para interação humana e não declara restrição `stateless` ou
      ausência de ferramentas. A aprovação pós-fato está registrada no plano.

### Checagens transversais

- [x] O eco “sempre que se desenvolve funcionalidade” e a reexecução imediata
      pós-correção estão ausentes em `devflow.md`, `qa.md`, `eng-software.md` e
      `curador-produto.md`. Os quatro blocos preservam os termos exigidos.
- [x] O rótulo `armazenado no planejamento e descartado depois` está presente
      em `docs/README.md`, no template `doc-readme-template.md` e em
      `src/opencode_config/cli/scaffold_mapa.py`.
- [x] Testes manuais de agente não se aplicam, conforme o Plano de Testes.
- [x] O campo `Status: TESTES` foi preservado.

### Observações de execução

- A primeira consulta pós-execução tentou `coverage report --format=term-missing`,
  opção não aceita pela versão instalada. O diagnóstico foi corrigido com
  `coverage report -m`, sem nova execução de testes.
- Validação da evidência pelo `curador-produto` permanece como gate posterior,
  fora desta execução do `qa`.

### Validação da evidência (curador-produto)

Parecer do curador-produto, 2026-10-26, passo 6.2 do Fluxo (instância
reutilizada da Task 9): validação objetiva da evidência do agregador
registrada pelo `qa` nesta seção, contra o `## Plano de Testes`. Sem
execução de suítes; verificação pontual (leitura, grep e git).

| Item | Esperado | Evidência | Status |
|------|----------|-----------|--------|
| preflight | ferramentas da spec | Presente e completa (todas com versão; launcher via `.venv`) | OK |
| agregador | `testes-produto` único, JSON `{ status, findings[] }` | Presente e completa (exit 0; pass; sem findings) | OK |
| cobertura | total ≥ 70% | Presente (86%: 4.518 statements, 638 não cobertos) | OK |
| suíte meta | diff vazio sob `testes-produto/` ou meta executada | Presente (diff vazio; não executada, justificada) | OK |
| roteiro manual | Tasks 1-11 + checagens transversais | Presente e completa (todos verdes; observações) | OK |

Conferências realizadas:

- Completude: toda verificação prevista no Plano de Testes tem evidência
  correspondente (preflight, execução final única, cobertura, suíte meta,
  roteiro manual das Tasks 1-11, checagens transversais e observações);
  nada além do previsto foi exigido do executor (as checagens extras do
  rótulo novo de Regras de Produto derivam de decisão humana registrada em
  `## Decisões`).
- Consistência (spot-checks independentes, sem suíte): `git diff --name-only
  1a2e861f..a4cada85 -- testes-produto/` vazio e `1a2e861f` é o último
  merge, confirmando a não aplicação da suíte meta; HEAD `a4cada85` bate com
  o registrado; os commits finais do ciclo tocam apenas devflow, testes de
  conteúdo e o plano, conforme a 2ª revisão da construção.
- Integridade de especificação: `docs/README.md` prevê o elemento Registro de
  Alterações nos três pontos (tabela, Regras de Documentação, índice) e o
  rótulo novo de Regras de Produto nas duas tabelas; os 13 destinos do índice
  resolvem no checkout; `docs/changes/README.md` presente;
  `docs/testes-por-especialidade.md` com o item 1 na política nova (conjunto
  acumulado, execução final) e o item 2 intacto ("somente quando os scripts
  mudam").
- Gates do framework: execução final ÚNICA (uma execução, exit 0; o
  retrabalho pós-execução registrado é diagnóstico de cobertura, não
  reexecução de teste); `status: pass` sem findings; suíte meta com
  justificativa de não aplicação. A nota do qa sobre a interface do agregador
  não expor a contagem pytest individual é transparente e não compromete os
  critérios (fixtures Concordion sem falhas ou skips; skips de plataforma
  seguem declarados nos próprios testes).

#### Falhas

(nenhuma)

#### Lacunas

(nenhuma)

#### Veredicto

[x] Todos OK — validação concluída; gate do passo 6.2 atendido, ciclo pronto
    para a apresentação da transição à Finalização ao humano.

## Revisão da Finalização

Parecer do curador-produto, 2026-10-26, passo 7.1 do Fluxo (instância
reutilizada): revisão de coerência e completude do produto após o ciclo,
complementar à validação da evidência do agregador e às duas revisões
independentes da construção. Sem suíte; verificação pontual (leitura, grep e
git) no HEAD `a4cada85`.

1. Especificação do Produto (`docs/README.md`): índice e tabela de Elementos
   refletem o estado real pós-ciclo — os 13 destinos do índice resolvem
   (conferidos na validação da evidência e reamostrados no HEAD); os 12
   elementos da tabela têm subseção correspondente nas Regras de
   Documentação (incluída a nova `##### Registro de Alterações`, L123);
   rótulo novo de Regras de Produto nas duas tabelas.
2. Spec de Testes por Especialidade: item 1 de "Dois níveis de teste" com a
   política completa (conjunto acumulado, execução final após todas as
   construções e revisões, retorno Construção → Revisão → Testes, gate de
   duas execuções finais com falha com decisão humana); item 2 intacto
   ("somente quando os scripts mudam"); as duas suítes da spec (backend e
   segurança) batem com as duas suítes da evidência do agregador; sem links
   internos a validar.
3. Artefatos obrigatórios do framework: âncoras acentuadas presentes (5
   ocorrências) e nenhuma âncora sem acento; `pasta /plan` ausente; a
   redação aprovada da Task 5 está persistida verbatim na fase Construção
   (L206-212: testes pontuais com TDD e regressão local vs. suíte completa
   somente na execução final — o literal "testes pontuais" quebra linha,
   conferido por leitura); `AGENTS.md` com `#### devflow`, `#### analista` e
   `#### revisor-historia`, cada um com `SEM INSTRUÇÕES A PEDIDO DO HUMANO`.
4. Agents: eco da política antiga ausente nos quatro agentes (grep vazio);
   bloco "níveis de teste" preservado nos quatro (devflow L515, qa L206,
   eng-software L285, curador-produto L135-136); devflow com o papel novo
   (roteador com delegação máxima, `bash` e `websearch` permitidos, sem
   restrição "stateless"); agentes fantasmas e permissões órfãs cobertos
   pela suíte verde na execução final — nada novo a apontar.
5. Elemento Registro de Alterações: previsto na spec nos três pontos (tabela,
   subseção, índice); `docs/changes/README.md` presente como índice (vazio,
   aguardando o primeiro registro deste ciclo); template
   `doc-readme-template.md` (L72) e scaffold `scaffold_mapa.py` (L19 e L43)
   com o rótulo novo de Regras de Produto.
6. `AGENTS.md` raiz: a subseção "### Testes por Especialidade" apenas
   referencia `docs/testes-por-especialidade.md` com link, sem reproduzir o
   conteúdo — coerente com a própria spec (L16-17).

### Veredicto da finalização

[x] OK — produto coerente e completo após o ciclo; pronto para a autorização
    de finalização pelo humano (passo 7.3). Sem lacunas.

## Histórico

- 2026-10-25: inicialização concluída; merge da bundle aplicado (--no-ff);
  diretrizes verificadas; escopo confirmado pelo humano; plano criado.
- 2026-10-25: mapa de modelos definido pelo humano (glm-flash nas
  execuções; modelo corrente nas demais etapas); iniciada a fase de
  Planejamento com o eng-software (instância nova; unidade de trabalho
  distinta da integração da bundle).
- 2026-10-25: Planejamento concluído. eng-software: 8 divergências, 8
  tasks em 3 fases (commit c402ba2b do save point de plan/). Decisão
  humana: subseções de Instruções por Agente no padrão do template. qa:
  plano de testes (execução final única via agregador, preflight, roteiro
  manual, evidências por fase). front, dba e sec sem matéria no ciclo.
  Status: REVISÃO DO PLANO.
- 2026-10-25: 1ª revisão do plano (rev, instância independente): veredicto
  bloqueado com 5 achados. eng-software corrigiu no plano os achados 2-5
  (mapeamento do eco antigo ampliado a quatro artefatos, decisão das subseções
  consolidada, verificação local ampliada, rótulo dos checkpoints); achado 1
  (task da frente 2) fica com o curador-produto. Nova rodada de revisão após
  as correções restantes.
- 2026-10-25: curador-produto atendeu o achado 1 no plano: task da frente 2
  inserida como Task 8 (elemento Registro de Alterações na Especificação do
  Produto, com aprovação humana por seção e destino `docs/changes/`), finalização
  renumerada para Task 9 (total: 9 tasks, 3 checkpoints). Plano de Testes e
  Revisão do Plano intocados; pendências para o qa listadas em Registros de
  trabalho. Status: REVISÃO DO PLANO.
- 2026-10-25: qa atualizou o Plano de Testes (retomada da mesma instância):
  finalização renumerada para Task 9, verificação por task da Task 8 (frente
  2, com rastro das aprovações por seção), checagem transversal do eco da
  política antiga nos quatro artefatos e preservação dos termos exigidos por
  test_executores_instrucoes.py. Status: REVISÃO DO PLANO.
- 2026-10-25: 2ª revisão do plano (rev, instância nova): aprovado com
  melhorias opcionais, 1 achado baixa (ordem entre Tasks 7 e 9 no
  `curador-produto.md`). eng-software aplicou o achado (Task 7 antes da
  Task 9 nas Dependencies); sem nova revisão — baixa na segunda rodada, o
  Fluxo segue nos termos do framework. Save point do plano consolidado.
- 2026-10-26: decisão humana na apresentação do plano: incluir a regra de
  testes pontuais do executor na fase Construção do framework (hoje só nas
  Instruções por Agente), com gate de aprovação de redação antes de persistir.
  eng-software registrou a decisão, criou a Task 5 (contraste de níveis),
  acrescentou a divergência D9 e renumerou as ex-Tasks 5-9 para 6-10 (total:
  10 tasks, 3 checkpoints); pendências para o qa em Registros de trabalho.
  Status: REVISÃO DO PLANO.
- 2026-10-26: qa atualizou o Plano de Testes (mesma instância): itens por
  task renumerados para as Tasks 6-10, verificação por task da Task 5 nova
  (testes existentes do framework, leitura comparativa do contraste e rastro
  do gate de aprovação da redação) e frente 2 referida como Task 9. Status:
  REVISÃO DO PLANO.
