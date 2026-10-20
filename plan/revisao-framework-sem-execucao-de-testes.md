Status: REVISÃO DA CONSTRUÇÃO

# Plano: revisão sem execução de testes

## Overview

A revisão pode ler arquivos, dar parecer e usar bash para verificação pontual. Não pode rodar teste completo nem demorado. O motivo é evitar execução longa. Essa redação substitui a anterior, "não executa teste algum" e "só lê arquivos". O humano confirmou em 2026-10-20.

Acréscimo confirmado pelo humano: o `devflow` passa a conhecer o formato do arquivo de planejamento que o framework já define e a pasta dos planos. Na seção 3. Arquivo de Planejamento do framework, fica escrito que os planos ficam na pasta `/plan`, em sincronia com essa atualização do `devflow`.

Acréscimo confirmado pelo humano: na parte em que o `devflow` apresenta o plano, a apresentação é em linguagem comum, traduz número interno e não cola o arquivo. A adequação do `devflow` à mesma regra fica planejada. Não é aplicada nesta fase.

## Escopo recebido

Origem: conversa com o humano, em 2026-10-20. Não veio de história nem de outro artefato.

Insumo original:

> Quero revisar o framework de desenvolvimento. Quero verificar está claro que a revisão não deve executar qualquer teste, apenas olhar os arquivos e dar um parecer, evitando gastar muito tempo com execuções longas. o escopo, se tiver alguma alteração, é esse.

Confirmação do humano, depois da leitura mediada: registrar esse escopo e seguir para o plano. A leitura mediada incluiu o agente `rev` quando ele repetir a mesma regra. O humano aceitou essa leitura.

Critérios do ciclo:

- A revisão não executa teste algum.
- A revisão só lê arquivos e emite parecer.
- O motivo da regra é evitar execução longa.
- Texto já claro: nenhuma alteração.
- Texto ambíguo: a alteração se limita a explicitar essa regra no framework e, se o agente `rev` repetir a regra, nele também.

Superados em 2026-10-20 os dois primeiros critérios, pela confirmação do humano. A regra vigente está em `## Decisões` e em `## Regras de Produto`. O motivo permanece. O ramo de explicitar, e não de deixar como está, permanece.

Acréscimo, registrado a pedido do humano em 2026-10-20:

> Registrar esse acréscimo e, além disso, adicionar que os planos ficam na pasta /plan em 3. Arquivo de Planejamento, do framework, para sincronizar com a atualização do devflow.

Leitura registrada, sem reinterpretar o pedido:

- O `devflow` passa a carregar o formato já definido no framework, seção 3. Arquivo de Planejamento: template da skill `planning-and-task-breakdown`, `Status` no topo, `## Perguntas`, `## Evidências de Testes — <fase>`, executor, modelo e histórico.
- O `devflow` passa a saber que os planos ficam na pasta `/plan`.
- O framework, na mesma seção 3, passa a dizer que os planos ficam na pasta `/plan`, para ficar sincronizado com o `devflow`.
- No repositório, essa pasta é `plan/` na raiz. O texto a escrever no framework é o que o humano pediu: os planos ficam na pasta `/plan`.

Fora deste ciclo: redefinir Diretrizes e Regras de Produto; mudar a fase de Testes, o `qa` ou o agregador `testes-produto`; executar suíte para concluir a verificação de clareza.

## Verificação das Diretrizes e Regras de Produto

Resultado: adequadas. Escopo original mantido. Não houve pergunta de troca de escopo.

Verificado pelo `curador-produto`: `docs/README.md`, `docs/testes-por-especialidade.md`, Instruções por Agente no `AGENTS.md`, links e destinos dessas especificações.

Executor: `curador-produto`. Modelo: padrão da sessão, não sobrescrito. Skills: documentation-and-adrs.

Essa verificação ocorreu antes da existência deste arquivo. Não é fase de Desenvolvimento e não tem `Status` próprio.

## Decisões

- Mapa de modelos, definido pelo humano: um modelo só, `grok-4.7`, em planejamento, execução, testes e revisão. O harness seleciona modelo por chamada. Aplicar direto, sem pausa de troca.
- Pasta dos planos: `/plan`, determinada pelo humano. No repositório, é `plan/` na raiz. Este arquivo: `plan/revisao-framework-sem-execucao-de-testes.md`.
- O framework ainda não nomeia essa pasta. O humano mandou nomeá-la na seção 3. Arquivo de Planejamento, em sincronia com o `devflow`.
- Mudança de conteúdo em agente ou workflow só entra em aplicação depois da aprovação humana do plano.
- Regra da revisão, confirmada pelo humano com "sim" em 2026-10-20: a revisão pode ler arquivos, dar parecer e usar bash para verificação pontual. Não pode rodar teste completo nem demorado. O motivo é evitar execução longa. `bash: allow` e `edit: allow` permanecem.
- Apresentação do plano, pedida pelo humano em 2026-10-20: colocar no framework, na parte em que o `devflow` apresenta o plano, que a apresentação é em linguagem comum, traduz número interno e não cola o arquivo. Planejar a adequação do `devflow` à mesma regra. Não aplicar antes da aprovação do plano.

## Architecture Decisions

- A verificação de clareza é leitura de artefato, parecer e verificação pontual. Não é teste completo nem demorado.
- A decomposição em tasks fica com o `eng-software` nesta fase. Este arquivo não antecipa o diff.
- Leitura revalidada em 2026-10-20, sem copiar a instância anterior como fato: a fase Revisão do framework não proíbe executar teste. O `rev` diz que não executa teste, mas autoriza `bash` e não diz que a revisão só lê arquivos e emite parecer, nem cita o motivo. A regra não está clara. O ramo aprovado é explicitá-la, não deixá-la como está. Superado em 2026-10-20 o alvo "só lê arquivos e emite parecer" e "não executa teste algum". A explicitação usa a regra confirmada.
- A explicitação não muda permissão. `bash: allow` e `edit: allow` do `rev` permanecem. Superado em 2026-10-20: o texto não diz que o `bash` não executa nada. O `bash` pode fazer verificação pontual. Não pode rodar teste completo nem demorado.
- A introdução compartilhada de `## Evidências de Execução` não é lugar da regra. O teste estrutural exige que ela seja idêntica entre os agentes do workflow. Alterá-la no `rev` quebraria essa spec e mudaria outros agentes.
- O `rev` permanece agnóstico do Fluxo. O texto novo não nomeia fase, etapa, Fluxo, workflow nem `devflow`, e não contém o caminho `plan/`.
- Não há ADR nem spec Concordion neste ciclo. A Especificação do Produto trata o Framework e os workflows como especificação documental, não executável. As decisões já foram tomadas pelo humano; este plano não escolhe alternativa nova.
- Nenhuma task abaixo era aplicada na fase de planejamento. A aplicação entrou na construção, depois da aprovação humana de 2026-10-20. Mudança de conteúdo em agente ou workflow só entrou depois dessa aprovação.

## Regras de Produto

| Regra | Descrição | Exceção |
| --- | --- | --- |
| Revisão sem teste completo | A revisão pode ler arquivos, dar parecer e usar bash para verificação pontual. Não pode rodar teste completo nem demorado | A fase Testes, o `qa` e o agregador continuam como estão |
| Meio da revisão | `bash: allow` e `edit: allow` permanecem. O bash pode verificação pontual. Não pode suíte, agregador nem teste completo e demorado | Não troca a permissão por negação |
| Motivo | Evitar execução longa | Nenhuma |
| Apresentação do plano | A apresentação do plano ao humano é em linguagem comum, traduz número interno e não cola o arquivo | Fica no framework, na parte em que o `devflow` apresenta o plano. A adequação do `devflow` é planejada, não aplicada nesta fase |
| Pasta no texto | Os planos ficam na pasta `/plan` | No repositório, a pasta é `plan/` na raiz. O texto do framework e do `devflow` usa `/plan` |
| Formato do arquivo | Template da skill `planning-and-task-breakdown`, `Status` no topo, `## Perguntas`, `## Evidências de Testes — <fase>`, executor, modelo e histórico | O `devflow` continua alterando só o `Status` depois da criação |
| Agnosticismo | Agente que não é o `devflow` não recebe a pasta nem vocabulário do Fluxo | O `devflow` conhece o Fluxo e a pasta |

Nenhum campo ficou `(a definir)`.

## Task List

As tasks foram aplicadas na construção, depois da aprovação humana de 2026-10-20. O texto gravado no framework e nos agentes não cita task, este arquivo nem identificador interno do plano.

Grafo:

```text
Task 1 — regra vigente da revisão no framework
    ├── Task 2 — mesma regra no rev
    └── Task 3 — pasta /plan na seção 3
            └── Task 4 — formato e pasta no devflow
                    └── Task 6 — apresentação do plano
Task 1 + 2 + 3 + 4 + 6
    └── Task 5 — asserções estruturais
```

Task 1, Task 3 e Task 6 editam o mesmo arquivo do framework. Task 4 e Task 6 editam o mesmo arquivo do `devflow`. A ordem entre elas é só por isso. O tamanho cabe numa revisão humana; não há sugestão de dividir nem de agregar.

### Task 1: Explicitar a regra vigente da revisão no framework

**Description:** A fase Revisão passa a dizer, no próprio framework, que pode ler arquivos, dar parecer e usar bash para verificação pontual, que não pode rodar teste completo nem demorado, e que o motivo é evitar execução longa. Os dois passos que acionam o `rev` apontam para essa regra. A redação anterior, "não executa teste algum" e "só lê arquivos", não entra.

**Acceptance criteria:**
- [ ] Em `#### Revisão`, uma leitura sem inferência encontra: "pode ler arquivos, dar parecer e usar bash para verificação pontual"; "não pode rodar teste completo nem demorado"; "o motivo é evitar execução longa".
- [ ] Essa seção não traz "não executa teste algum" nem "só lê arquivos" como regra.
- [ ] O passo `3.1` de `3. Revisão do plano` e o passo `5.1` de `5. Revisão da construção` apontam para essa regra, sem segundo texto longo e sem autorizar teste completo, teste demorado, suíte ou agregador.
- [ ] `#### Testes`, o papel do `qa` e o agregador `testes-produto` permanecem como estão.
- [ ] A regra fica colada à definição da fase. Os passos só apontam; não espalham outra redação.

**Verification:**
- [ ] Leitura de `docs/framework-desenvolvimento-agentico.md` nas três âncoras acima. Sem suíte.

**Dependencies:** Nenhuma. Gate: aprovação humana deste plano.

**Files likely touched:**
- `docs/framework-desenvolvimento-agentico.md`

**Estimated scope:** S

### Task 2: Explicitar a mesma regra no rev

**Description:** O `rev` já diz que não executa teste, mas o texto não fecha a regra vigente e a permissão de `bash` deixa o meio ambíguo. A task alinha só os trechos próprios do agente. Não grava "bash não executa teste".

**Acceptance criteria:**
- [ ] O parágrafo de "executa testes, planeja" e o item que mantém "responsabilidade do `qa`" passam a dizer que a revisão pode ler arquivos, dar parecer e usar bash para verificação pontual, que não pode rodar teste completo nem demorado, e que o motivo é evitar execução longa.
- [ ] Esses dois trechos não trazem "não executa teste algum" nem "só lê arquivos" como regra.
- [ ] O parágrafo de "read/glob/grep/bash/edit" deixa explícito que o bash pode verificação pontual e que não pode suíte, agregador nem teste completo e demorado.
- [ ] Esse parágrafo não diz que o bash não executa teste.
- [ ] O item `Cobertura de testes ↔ requisitos` permanece. O meio não fica limitado a só ler arquivos. O item não manda suíte, agregador nem teste completo ou demorado.
- [ ] `bash: allow` e `edit: allow` permanecem.
- [ ] A introdução de `## Evidências de Execução` permanece idêntica à de `eng-software.md`, inclusive a frase de suíte por especialidade.
- [ ] O texto novo não contém `devflow`, `workflow`, `Fluxo`, `fase`, `etapa` nem o caminho `plan/`, fora da exceção já existente `**Fluxo de achados**`.
- [ ] A frase de que executar teste é responsabilidade do `qa` permanece.

**Verification:**
- [ ] Leitura de `harness-conf/agents/rev.md` nos quatro trechos próprios e comparação da introdução de evidências com `eng-software.md`. Sem suíte.

**Dependencies:** Task 1, para a redação da regra vigente coincidir com o framework.

**Files likely touched:**
- `harness-conf/agents/rev.md`

**Estimated scope:** S

### Task 3: Nomear a pasta na seção 3 do framework

**Description:** A seção 3 passa a dizer que os planos ficam na pasta `/plan`, em sincronia com o que o `devflow` vai conhecer. O formato já definido nessa seção não muda.

**Acceptance criteria:**
- [ ] `#### 3. Arquivo de Planejamento` diz que os planos ficam na pasta `/plan`.
- [ ] O texto usa `/plan`. Não troca essa grafia por `plan/`.
- [ ] Permanecem o template da skill `planning-and-task-breakdown`, `Status` no topo, `## Perguntas`, `## Evidências de Testes — <fase>`, executor, modelo e histórico.
- [ ] A pasta não é repetida nos passos do fluxo detalhado.

**Verification:**
- [ ] Leitura da seção 3 e busca de `/plan` só nessa seção do framework. Sem suíte.

**Dependencies:** Task 1, apenas porque os dois edits são no mesmo arquivo.

**Files likely touched:**
- `docs/framework-desenvolvimento-agentico.md`

**Estimated scope:** XS

### Task 4: Fazer o devflow conhecer o formato e a pasta

**Description:** A seção de arquivo de planejamento do `devflow` passa a carregar o formato já definido na seção 3 e a pasta `/plan`. Não reescreve a restrição mais estreita de suíte por especialidade.

**Acceptance criteria:**
- [ ] `## Arquivo de planejamento` lista o formato da seção 3: template da skill `planning-and-task-breakdown`, `Status` no topo, `## Perguntas`, `## Evidências de Testes — <fase>`, executor, modelo e histórico.
- [ ] A mesma seção diz que os planos ficam na pasta `/plan`, com a mesma formulação da seção 3.
- [ ] A frase `crie o Arquivo de Planejamento com` permanece em `### Definição de escopo antes do plano` e passa a usar `/plan`. Não é duplicada em `## Arquivo de planejamento`.
- [ ] Depois da criação, o `devflow` continua alterando só o `Status`.
- [ ] Permanece a frase `Não executar suítes por especialidade na Construção nem na Revisão da Construção`.
- [ ] Permanece a frase já assertada `` `Status: PLANEJAMENTO` ``.

**Verification:**
- [ ] Leitura de `harness-conf/agents/devflow.md` na seção `## Arquivo de planejamento` e no contrato de spawn. Sem suíte.

**Dependencies:** Task 3, para a formulação da pasta coincidir com o framework.

**Files likely touched:**
- `harness-conf/agents/devflow.md`

**Estimated scope:** S

### Task 6: Explicitar a apresentação do plano e adequar o devflow

**Description:** O framework passa a dizer, na parte em que o `devflow` apresenta o plano, que a apresentação é em linguagem comum, traduz número interno e não cola o arquivo. O `devflow` recebe a mesma adequação no parágrafo em que apresenta o plano consolidado. Aplicada na construção, depois da aprovação.

**Acceptance criteria:**
- [ ] Em `#### 3. Arquivo de Planejamento`, o parágrafo que já diz que o `devflow` apresenta ao humano o recorte do planejamento contém "linguagem comum", "traduz número interno" e "não cola o arquivo".
- [ ] O passo `3.3` aponta para essa frase e não recebe segundo texto longo.
- [ ] No `devflow`, o parágrafo que contém "apresenta o plano consolidado" usa a mesma formulação.
- [ ] A frase "plano apresentado na conversa, não do arquivo" permanece. Não recebe segundo texto longo.
- [ ] Outras apresentações ao humano, como correção e re-revisão, não entram nesta task.
- [ ] O texto gravado não cita task, este arquivo nem identificador interno do plano.

**Verification:**
- [ ] Leitura do parágrafo do recorte, do passo `3.3` e do parágrafo "apresenta o plano consolidado". Sem suíte.

**Dependencies:** Tasks 3 e 4, apenas porque os edits são nos mesmos arquivos. Gate: aprovação humana deste plano.

**Files likely touched:**
- `docs/framework-desenvolvimento-agentico.md`
- `harness-conf/agents/devflow.md`

**Estimated scope:** S

### Task 5: Travar as frases novas nos testes estruturais

**Description:** A Especificação do Produto exige que a consistência entre Framework e agentes seja verificada pelos testes estruturais. A task acrescenta asserções de presença. Não enfraquece asserção existente.

**Acceptance criteria:**
- [ ] Há asserção que falha se a regra vigente da revisão sumir de `#### Revisão` ou dos trechos próprios do `rev`.
- [ ] Há asserção que falha se a apresentação do plano sumir do parágrafo do recorte no framework ou do parágrafo do `devflow` que apresenta o plano consolidado.
- [ ] Há asserção que falha se `/plan` ou o formato sumir da seção 3 ou da seção correspondente do `devflow`.
- [ ] A janela que procura `crie o Arquivo de Planejamento com` aponta para `### Definição de escopo antes do plano`, sem duplicar a frase.
- [ ] Nenhuma asserção existente é removida ou enfraquecida.
- [ ] Não se trava como regra vigente "não executa teste algum", "só lê arquivos" nem "bash não executa teste".
- [ ] A introdução compartilhada de evidências continua exigida idêntica.
- [ ] `docs/workflow-definicao-escopo.md` continua sem `Arquivo de Planejamento`.

**Verification:**
- [ ] Leitura dos testes alterados, conferindo presença das asserções novas e permanência das antigas. A execução da suíte fica para a construção, depois da aprovação. Não é evidência desta fase.

**Dependencies:** Tasks 1, 2, 3, 4 e 6.

**Files likely touched:**
- `tests/agents/test_devflow.py`
- `tests/agents/test_boilerplate_consistency.py`

**Estimated scope:** S

Complemento do `qa`: a Task 5 fica confirmada. Os dois arquivos bastam. O detalhe do que cada um trava, o token da pasta e as frases de preservação estão em `## Plano de Testes`. Não é requisito novo. Não entra terceiro arquivo obrigatório. `test_workflow_consistency.py` e `test_agnosticismo_agentes.py` permanecem como estão. A apresentação do plano entra nesses mesmos dois arquivos: framework e `devflow` em `test_devflow.py`; trechos do `rev` em `test_boilerplate_consistency.py`.

### Checkpoint: depois das Tasks 1 e 2

- [ ] A regra vigente da revisão está legível no framework e no `rev`.
- [ ] Não ficou "não executa teste algum", "só lê arquivos" nem "bash não executa teste".
- [ ] Fase Testes, `qa` e agregador intactos.
- [ ] Permissões do `rev` intactas.

### Checkpoint: depois das Tasks 3 e 4

- [ ] Framework e `devflow` dizem que os planos ficam na pasta `/plan`.
- [ ] O `devflow` lista o formato da seção 3.
- [ ] A frase de criação permanece em `### Definição de escopo antes do plano` e não é duplicada.
- [ ] A frase de suíte por especialidade do `devflow` permanece.

### Checkpoint: depois da Task 6

- [ ] A apresentação do plano está no framework e no `devflow`, com as três condições.
- [ ] O passo `3.3` só aponta.

### Checkpoint: depois da Task 5

- [ ] Asserções novas existem e as antigas permanecem.
- [ ] Frases superadas não viram regra travada.
- [ ] Aplicação ainda depende da aprovação humana já exigida antes da Task 1.

## Agentes e artefatos que repetem as regras

Regra da revisão — precisam de ajuste:

- `docs/framework-desenvolvimento-agentico.md`: a fase Revisão não declara a regra vigente. Task 1.
- `harness-conf/agents/rev.md`: diz que não executa teste, autoriza `bash` e não fecha a regra vigente. Task 2.

Regra da apresentação — precisam de ajuste:

- `docs/framework-desenvolvimento-agentico.md`: a parte em que o `devflow` apresenta o plano não diz linguagem comum, número interno nem que não cola o arquivo. Task 6.
- `harness-conf/agents/devflow.md`: apresenta o plano consolidado sem essa regra. Task 6.

Regra da revisão — fragmento, sem ajuste neste ciclo:

- `harness-conf/agents/devflow.md`: no contrato de spawn, proíbe suíte por especialidade na Construção e na Revisão da Construção. Não é a regra completa. O recorte fechado não manda reescrever essa frase.

Regra da revisão — lidos, não repetem, sem ajuste:

- `qa`, `sec`, `eng-software`, `front`, `dba`, `curador-produto`, `smart-planner`, `revisor-historia` e `analista`.
- `docs/workflow-definicao-escopo.md`.
- `docs/workflow-agentico-simples.md`: o revisor não corrige; não diz que a revisão deixa de executar teste.

Regra do plano — precisam de ajuste:

- `docs/framework-desenvolvimento-agentico.md`, seção 3: tem o formato e não nomeia a pasta. Task 3.
- `harness-conf/agents/devflow.md`: tem `Status`, executor e modelo espalhados; não tem o formato completo nem a pasta. Task 4.

Regra do plano — lidos, sem ajuste:

- Os demais agentes persistem no arquivo indicado. Não escolhem a pasta.
- `curador-produto`: exclui o arquivo quando solicitado. Não define pasta. Não pode receber `plan/`: o teste de agnosticismo proíbe esse caminho no prompt.
- `docs/workflow-definicao-escopo.md`: não tem o contrato. O teste exige a ausência de `Arquivo de Planejamento`.
- `AGENTS.md` e `README.md`: citam `plan/` como layout do repositório, não como contrato do Fluxo.
- `harness-conf/agents/default-artifacts/`: saída para outros projetos. Fora deste ciclo.

## Risks and Mitigations

| Risco | Impacto | Mitigação |
| --- | --- | --- |
| A regra ficar só no framework e o `rev` continuar ambíguo | A revisão volta a rodar teste completo ou demorado | Task 2 alinha os trechos próprios do `rev` |
| Tratar a fase de Testes como revisão | O `qa` deixaria de executar o que lhe cabe | Fora de escopo: não alterar Testes, `qa` nem agregador |
| Trocar `bash: allow` por negação | Muda permissão, fora do recorte de explicitar | O texto permite verificação pontual e proíbe suíte, agregador e teste completo ou demorado; a permissão fica |
| Editar a introdução compartilhada de evidências | O teste de identidade falha e outros agentes mudam | Task 2 não toca nesse bloco |
| Escrever `plan/` ou vocabulário de Fluxo no `rev` | O teste de agnosticismo falha | A pasta fica só no framework e no `devflow` |
| O `devflow` continuar com a restrição estreita de suíte | O briefing é mais fraco que o prompt do `rev` | A regra completa fica em quem revisa. A frase estreita não muda neste ciclo |
| Remover frase já assertada ao acrescentar texto | A suíte estrutural quebra na construção | Tasks 2 e 4 preservam as frases citadas |

## Plano de Testes

Verificação desta fase: leitura. Não houve suíte, teste, agregador nem comando. A execução das asserções fica para a construção, depois da aprovação humana.

Task 5: confirmada, com complemento de trava. Não muda premissa, escopo, comportamento nem risco. Não há critério não-testável. Não há teste manual. Não há spec Concordion: o Framework é especificação documental. Não extrair este plano para arquivo permanente. A Especificação do Produto não destina plano de testes. O artefato de teste nasce na construção, nos arquivos da Task 5.

As asserções novas são de presença ou ausência de literal. Não substituem asserção existente. Não se edita teste existente para o texto passar. Busca dos literais vigentes ignora maiúscula inicial. Não aceita sinônimo.

Literais vigentes da revisão: "pode ler arquivos, dar parecer e usar bash para verificação pontual"; "não pode rodar teste completo nem demorado"; "o motivo é evitar execução longa". No parágrafo de bash do `rev`: "verificação pontual", "suíte", "agregador" e "teste completo e demorado". "Não executa testes" sozinho não satisfaz a regra vigente. As frases "não executa teste algum", "só lê arquivos" e "bash não executa teste" estão superadas e não são a regra a travar.

Literais vigentes da apresentação: "linguagem comum", "traduz número interno" e "não cola o arquivo".

O token da pasta é `` `/plan` ``, delimitado. O substring `/plan` não serve: em `rev.md`, `produzidas/planejadas` já contém `/plan`. O teste de agnosticismo procura `plan/`, com barra final, e não vê `` `/plan` ``. A trava nova é o token delimitado. A lista de tokens desse teste não muda.

Homes, sem terceiro arquivo obrigatório:

- `tests/agents/test_devflow.py`: framework e `devflow`. O arquivo já lê os dois.
- `tests/agents/test_boilerplate_consistency.py`: trechos próprios do `rev`.

Marker das asserções novas: `unit`, como as estruturais vizinhas. Sem `skip`.

### Aceitação

```gherkin
# language: pt
Cenário: a fase Revisão declara a regra vigente (origem: Revisão sem teste completo, Meio da revisão, Motivo)
  Dado que o framework está em "docs/framework-desenvolvimento-agentico.md"
  Quando tento ler o texto entre "#### Revisão" e "#### Testes"
  Então encontro "pode ler arquivos, dar parecer e usar bash para verificação pontual"
  E encontro "não pode rodar teste completo nem demorado"
  E encontro "o motivo é evitar execução longa"
  E não encontro "não executa teste algum"
  E não encontro "só lê arquivos"
```

```gherkin
# language: pt
Cenário: os passos apontam sem repetir a regra nem autorizar teste completo (origem: Task 1)
  Dado que a regra vigente está em "#### Revisão"
  Quando tento ler o passo "3.1" e o passo "5.1"
  Então nenhum dos dois contém "pode ler arquivos, dar parecer e usar bash para verificação pontual"
  E nenhum contém "não pode rodar teste completo nem demorado"
  E nenhum contém "o motivo é evitar execução longa"
  E nenhum contém "testes-produto"
  E nenhum contém "executar teste"
  E nenhum contém "execute os testes"
  E nenhum contém "pytest"
  E nenhum contém "suíte"
  E nenhum contém "agregador"
```

O plano não fixa a frase do ponteiro. Esta fase não antecipa o diff. A leitura na construção confere que cada passo encaminha à regra da fase. Isso não é teste manual e não é frase inventada. O ban de autorização vale só nos passos `3.1` e `5.1`. O passo `6.1` continua mandando executar o agregador.

```gherkin
# language: pt
Cenário: a fase Testes continua com o qa e o agregador (origem: exceção da revisão sem teste)
  Dado que o framework separa Revisão e Testes
  Quando tento ler "#### Testes" e o passo "6.1"
  Então "#### Testes" permanece
  E o passo "6.1" ainda manda o "qa" executar "testes-produto"
```

```gherkin
# language: pt
Cenário: os trechos próprios do rev fecham a regra vigente (origem: Revisão sem teste completo, Meio da revisão, Motivo)
  Dado que o rev tem o parágrafo de "executa testes, planeja" e o item com "responsabilidade do `qa`"
  Quando tento ler esses dois trechos
  Então cada um contém "pode ler arquivos, dar parecer e usar bash para verificação pontual"
  E cada um contém "não pode rodar teste completo nem demorado"
  E cada um contém "o motivo é evitar execução longa"
  E o item mantém "responsabilidade do `qa`"
  E nenhum dos dois contém "não executa teste algum"
  E nenhum dos dois contém "só lê arquivos"
```

Fora dessa janela fica a introdução compartilhada de `## Evidências de Execução`.

```gherkin
# language: pt
Cenário: o bash do rev faz verificação pontual e a permissão fica (origem: Meio da revisão)
  Dado que o rev lista tooling para inspecionar
  Quando tento ler o parágrafo de "read/glob/grep/bash/edit"
  Então esse parágrafo contém "verificação pontual"
  E contém "suíte"
  E contém "agregador"
  E contém "teste completo e demorado"
  E não contém "não executa teste"
  E o bloco de permissão mantém "bash: allow"
  E mantém "edit: allow"
```

```gherkin
# language: pt
Cenário: a cobertura do rev não manda teste completo (origem: Task 2)
  Dado que o rev tem o item de cobertura
  Quando tento ler o item "Cobertura de testes ↔ requisitos"
  Então o item permanece
  E o mesmo item contém "verificação pontual"
  E o item não contém "só lê arquivos"
  E o item não contém "executar teste"
  E o item não contém "suíte"
  E o item não contém "agregador"
  E o item não contém "pytest"
```

```gherkin
# language: pt
Cenário: a seção 3 nomeia a pasta e mantém o formato (origem: Pasta no texto, Formato do arquivo)
  Dado que "#### 3. Arquivo de Planejamento" vai até "### Etapas/Fases"
  Quando tento ler essa seção
  Então encontro "os planos ficam na pasta `/plan`"
  E encontro "planning-and-task-breakdown"
  E encontro "`Status` no topo"
  E encontro "## Perguntas"
  E encontro "## Evidências de Testes — <fase>"
  E encontro "o executor e o modelo utilizados nos registros de trabalho"
  E encontro "o histórico das alterações relevantes"
  E a frase da pasta não usa "plan/" no lugar de "`/plan`"
```

```gherkin
# language: pt
Cenário: a pasta não se repete no fluxo detalhado (origem: Task 3)
  Dado que a pasta está na seção 3
  Quando tento ler "#### Fluxo Detalhado" até o fim do framework
  Então não encontro o token delimitado "`/plan`"
```

```gherkin
# language: pt
Cenário: o devflow conhece o formato e a pasta (origem: Formato do arquivo, Pasta no texto)
  Dado que "## Arquivo de planejamento" vai até "## Contrato com agentes spawnados"
  Quando tento ler essa seção
  Então encontro "os planos ficam na pasta `/plan`"
  E encontro "planning-and-task-breakdown"
  E encontro "`Status` no topo"
  E encontro "## Perguntas"
  E encontro "## Evidências de Testes — <fase>"
  E encontro o executor e o modelo
  E encontro o histórico
  E a frase da pasta não usa "plan/" no lugar de "`/plan`"
  E não encontro "crie o Arquivo de Planejamento com"
```

```gherkin
# language: pt
Cenário: o devflow preserva a restrição estreita e o Status (origem: Task 4)
  Dado que o devflow já tem essas frases
  Quando tento ler o contrato de spawn e a seção do arquivo
  Então encontro "Não executar suítes por especialidade na Construção nem na Revisão da Construção"
  E encontro "`Status: PLANEJAMENTO`"
  E encontro "apenas o campo `Status`"
```

A frase de suíte está quebrada em duas linhas. A asserção lê o texto com espaços normalizados, como as asserções vizinhas. Asserção que já passa hoje não prova a pasta nova.

```gherkin
# language: pt
Cenário: a criação do arquivo usa a pasta sem duplicar a frase (origem: Pasta no texto)
  Dado que "### Definição de escopo antes do plano" contém "crie o Arquivo de Planejamento com"
  Quando tento ler essa seção até "## Arquivo de planejamento"
  Então a frase "crie o Arquivo de Planejamento com" permanece nessa seção
  E essa frase usa "`/plan`"
  E "## Arquivo de planejamento" não repete "crie o Arquivo de Planejamento com"
```

```gherkin
# language: pt
Cenário: o framework declara a apresentação do plano (origem: Apresentação do plano)
  Dado que "#### 3. Arquivo de Planejamento" contém o parágrafo do recorte
  Quando tento ler o parágrafo que contém "apresenta ao humano o recorte"
  Então encontro "linguagem comum"
  E encontro "traduz número interno"
  E encontro "não cola o arquivo"
```

```gherkin
# language: pt
Cenário: o passo 3.3 aponta sem repetir a apresentação (origem: Task 6)
  Dado que a apresentação está no parágrafo do recorte
  Quando tento ler o passo "3.3"
  Então não encontro "linguagem comum"
  E não encontro "traduz número interno"
  E não encontro "não cola o arquivo"
```

```gherkin
# language: pt
Cenário: o devflow apresenta o plano na mesma regra (origem: Apresentação do plano)
  Dado que o devflow tem o parágrafo de "apresenta o plano consolidado"
  Quando tento ler esse parágrafo
  Então encontro "linguagem comum"
  E encontro "traduz número interno"
  E encontro "não cola o arquivo"
```

```gherkin
# language: pt
Cenário: a aprovação do devflow continua do plano apresentado (origem: Task 6)
  Dado que o devflow já separa plano apresentado e arquivo
  Quando tento ler a frase "plano apresentado na conversa"
  Então encontro "não do arquivo"
  E essa frase não contém "linguagem comum"
  E não contém "traduz número interno"
  E não contém "não cola o arquivo"
```

```gherkin
# language: pt
Cenário: o rev não recebe a pasta (origem: Agnosticismo)
  Dado que a pasta fica no framework e no devflow
  Quando tento ler "harness-conf/agents/rev.md"
  Então não encontro o token delimitado "`/plan`"
```

### Cenários superados

Superados em 2026-10-20. Contradizem a regra confirmada. Não são spec. Não viram asserção.

```gherkin
# language: pt
Cenário: a fase Revisão declara a regra (origem: Revisão sem teste, Meio da revisão, Motivo)
  Dado que o framework está em "docs/framework-desenvolvimento-agentico.md"
  Quando tento ler o texto entre "#### Revisão" e "#### Testes"
  Então encontro "não executa teste algum"
  E encontro "só lê arquivos e emite parecer"
  E encontro "o motivo é evitar execução longa"
```

```gherkin
# language: pt
Cenário: os passos apontam sem repetir a regra nem autorizar teste (origem: Task 1)
  Dado que a regra está em "#### Revisão"
  Quando tento ler o passo "3.1" e o passo "5.1"
  Então nenhum dos dois contém "não executa teste algum"
  E nenhum contém "só lê arquivos e emite parecer"
  E nenhum contém "o motivo é evitar execução longa"
  E nenhum contém "testes-produto"
  E nenhum contém "executar teste"
  E nenhum contém "execute os testes"
  E nenhum contém "pytest"
```

```gherkin
# language: pt
Cenário: os trechos próprios do rev fecham as três condições (origem: Revisão sem teste, Meio da revisão, Motivo)
  Dado que o rev já diz que executa testes em dois trechos próprios
  Quando tento ler o parágrafo de "executa testes, planeja" e o item de "Não executa testes"
  Então cada um contém "não executa teste algum"
  E cada um contém "só lê arquivos e emite parecer"
  E cada um contém "o motivo é evitar execução longa"
  E o item mantém "responsabilidade do `qa`"
```

```gherkin
# language: pt
Cenário: o bash do rev não executa teste e a permissão fica (origem: Meio da revisão)
  Dado que o rev lista tooling para inspecionar
  Quando tento ler o parágrafo de "read/glob/grep/bash/edit"
  Então esse parágrafo contém "bash" e "não executa teste"
  E o bloco de permissão mantém "bash: allow"
  E mantém "edit: allow"
```

```gherkin
# language: pt
Cenário: a cobertura do rev permanece por leitura (origem: Task 2)
  Dado que o rev tem o item de cobertura
  Quando tento ler o item "Cobertura de testes ↔ requisitos"
  Então o item permanece
  E o mesmo item limita o meio a "lê arquivos" ou "leitura de arquivos"
  E o item não manda executar teste nem suíte
```

### Preservação

Estas asserções já existem. Não são removidas nem enfraquecidas. Não se reescreve a lista de tokens do agnosticismo para incluir o substring `/plan`.

- `test_evidencias_intro_is_identical_between_all_workflow_agents`: a introdução de `## Evidências de Execução` continua idêntica à de `eng-software.md`, com "suítes por especialidade", e sem "na Construção" nem "na Revisão" nessa introdução. A regra nova não entra nesse bloco.
- `test_scope_workflow_is_independent_and_has_no_plan_contract`: `docs/workflow-definicao-escopo.md` continua sem "Arquivo de Planejamento".
- `test_rev_is_read_only`: permanecem "read-only" e "nunca editar código" ou "nunca corrige".
- `test_framework_work_records_require_executor_and_model`: permanece o literal do executor e do modelo em `##### Formato do arquivo`.
- `test_agentes_operacionais_sao_agnosticos_e_devolvem_ao_caller`: o texto novo do `rev` continua sem `devflow`, `workflow`, `Fluxo`, `fase`, `etapa` e `plan/`, fora da exceção já existente `**Fluxo de achados**`.

Na construção, a leitura do diff dos testes confere que nenhuma asserção antiga sumiu ou ficou mais fraca. Isso não é suíte desta fase.

### Exploratórios

Já cobertos pelos literais acima, sem requisito novo:

- "Não executa testes" sozinho não fecha a regra vigente.
- "não executa teste algum", "só lê arquivos" e "bash não executa teste" não voltam como regra.
- `` `/plan` `` não é substituído por `plan/`.
- O substring `/plan` não é a trava do `rev`.
- A proibição de autorizar teste completo não alcança o passo `6.1`.
- A introdução compartilhada de evidências não recebe a regra nova.
- A frase de criação não é duplicada fora de `### Definição de escopo antes do plano`.

### Manual

Nenhum. Todo critério fixado vira asserção estrutural. A leitura do ponteiro, na construção, só confere o encaminhamento que a Task 1 gravar. Não é roteiro manual.

## Revisão Integrativa

Leitura cruzada com os insumos do humano, o framework, o `rev`, o `devflow` e as travas citadas. Nenhum diff aplicado. Nenhuma suíte, teste, agregador ou comando de execução.

A conclusão de que a regra não está clara se sustenta. `#### Revisão` não traz as três frases. Os passos `3.1` e `5.1` não proíbem teste. O `rev` diz que não executa teste, mas autoriza `bash` e `edit`, não diz que só lê arquivos e emite parecer, e não cita o motivo. Explicitar, em vez de deixar como está, adere ao insumo.

O acréscimo está coberto: a seção 3 passa a dizer que os planos ficam na pasta `/plan`; o `devflow` passa a conhecer o formato dessa seção e a pasta. Fase Testes, `qa`, agregador, permissões do `rev` e Diretrizes de Produto permanecem fora. As tasks não são aplicadas nesta fase.

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|--------|------------------|------------|
| 1 | Lacuna: o cenário "os passos apontam" só trava ausências que já passam hoje. Não falha se `3.1` e `5.1` não encaminharem à regra. A Task 1 exige o ponteiro; o plano não fixa a frase e adia a prova à leitura. | Na construção, o `qa` não usar esse cenário como prova do ponteiro. A leitura da Task 1 continua obrigatória. Não reabre escopo. | não bloqueante |
| 2 | Inconsistência: os cenários do `devflow` localizam `crie o Arquivo de Planejamento com` em `## Arquivo de planejamento` ou no contrato de spawn. A frase está em `### Definição de escopo antes do plano`, antes dessa seção. | O `qa` alinhar a janela ao trecho real antes de a aprovação virar spec executável, sem duplicar a frase e sem ampliar escopo. | não bloqueante |

1. Lacuna do ponteiro nos passos `3.1` e `5.1` · `qa` não tratar o cenário de ausências como prova do encaminhamento · não bloqueante
2. Janela do Gherkin fora da frase de criação do `devflow` · `qa` alinhar a janela ao trecho real, sem duplicar a frase · não bloqueante

### Veredicto

Não há achado bloqueante.

[ ] Aprovado sem ressalvas
[x] Aprovado com melhorias opcionais
[ ] Bloqueado — resolver achados bloqueantes antes de prosseguir

Nota posterior, sem reabrir o parecer: o alvo "não executa teste algum" e "só lê arquivos" foi superado pela confirmação do humano. A janela de `crie o Arquivo de Planejamento com` foi alinhada a `### Definição de escopo antes do plano`, sem duplicar a frase. Isso aplica o detalhe já decidido do achado 2. Não é pergunta.

## Perguntas

Nenhuma pendente.

A formulação da regra da revisão foi confirmada com "sim". A apresentação em linguagem comum entrou no escopo por pedido do humano: colocar no framework e planejar a adequação do `devflow`. As tasks foram reescritas com essa regra. Não há decisão nova.

Detalhe de implementação, sem pergunta ao humano: a janela de teste que procura `crie o Arquivo de Planejamento com` aponta para `### Definição de escopo antes do plano`, sem duplicar a frase.

## Evidências de Testes — PLANEJAMENTO

Nenhuma execução. Esta fase não rodou suíte, teste, agregador nem comando de verificação.

### Evidências (qa)
- [x] Plano de testes: 11 cenários, em `## Plano de Testes`
- [x] Testes executados: nenhum nesta fase
- [x] Cobertura: não medida
- [x] Cenários não cobertos: nenhum critério ficou sem verificação
- [x] Teste manual: nenhum
- [x] Extração permanente: não. As asserções nascem na construção, em `tests/agents/`

## Evidências de Testes — REVISÃO DO PLANO

Nenhuma execução. A revisão foi só leitura de arquivos. Não houve suíte, teste, agregador, pytest nem comando de verificação.

### Evidências (rev)
- [x] Artefato lido: `plan/revisao-framework-sem-execucao-de-testes.md`
- [x] Plano ou insumos originais recebidos consultados: sim
- [x] Especificações lidas: framework, `rev`, `devflow`, `docs/README.md` e travas em `tests/agents/`
- [x] Checklist integrativo: 7 dimensões verificadas (aderência, escopo, clareza da regra, pasta e formato, fora de escopo, ausência de diff, testes como spec)
- [x] Achados encontrados: 2 total, 0 bloqueantes
- [x] Execução de teste: nenhuma

### Evidências (eng-software)
- [x] Testes novos: nenhum. Esta fase só reescreveu o plano.
- [x] Testes totais: nenhum executado.
- [x] Análise estática: não se aplica. Nenhum código alterado.
- [x] Regressão incremental: não. Não houve modificação de código.
- [x] Decisão recebida de quem o acionou: regra vigente da revisão; apresentação do plano no framework e adequação do `devflow` planejadas; janela de criação em `### Definição de escopo antes do plano`.
- [x] Execução de teste: nenhuma

## Evidências de Testes — CONSTRUÇÃO

Aplicação das Tasks 1 a 6, depois da aprovação humana. O gate de refatoração não disparou: o texto coube nas âncoras do plano, sem mudar permissão, fase Testes, `qa`, agregador nem a introdução de evidências.

Leitura dos ponteiros, que o teste não trava por frase: o passo `3.1` e o passo `5.1` dizem que o `rev` segue a regra da fase Revisão. O passo `3.3` diz que a apresentação segue a regra do recorte na seção 3. Nenhum dos três repete o texto longo.

Hunk alheio, não desta construção: `harness-conf/agents/rev.md` já trazia `docker-build-good-practices` no worktree antes desta edição. Não foi alterado aqui. Não houve commit.

### Evidências (eng-software)
- [x] Testes novos: 9 criados, todos falharam antes do texto
- [x] Testes totais: 49 executados, 49 passaram
- [x] Análise estática: ruff ausente na `.venv` do checkout; não instalado
- [x] Regressão incremental: sim, nos dois arquivos de teste tocados, depois do texto
- [x] Decisão recebida de quem o acionou: plano aprovado com "aprovo"; regra vigente da revisão; pasta `/plan`; apresentação em linguagem comum
- [x] Comando: `.\.venv\Scripts\pytest.exe tests/agents/test_devflow.py tests/agents/test_boilerplate_consistency.py -q --tb=short`
- [x] Resultado: 49 passed
- [x] Gate de refatoração: não disparou
- [x] Pergunta pendente: nenhuma

## Revisão Integrativa — REVISÃO DA CONSTRUÇÃO

Leitura da construção contra o plano aprovado e os insumos do humano. Sem suíte, pytest, agregador ou teste completo. Verificação pontual só de leitura: diff e trechos.

A regra vigente está em `#### Revisão` e nos trechos próprios do `rev`. Os passos `3.1` e `5.1` apontam para a fase e não repetem o texto longo. `bash: allow` e `edit: allow` permanecem. A pasta `/plan` e o formato estão na seção 3 e no `devflow`, com a grafia pedida. A apresentação em linguagem comum está no recorte do framework, no passo `3.3` só como ponteiro, e no parágrafo do plano consolidado do `devflow`. Fase Testes, `qa`, agregador, permissões, diretrizes e a introdução compartilhada de evidências não foram alterados por esta regra. O hunk alheio de `docker-build-good-practices` em `rev.md` não foi misturado ao texto da regra.

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|--------|------------------|------------|
| 1 | Desvio: `test_rev_has_domain_skill_anchors` passou a exigir `docker-build-good-practices`. Essa skill está fora do plano. A linha mistura o hunk alheio no diff do teste desta regra. As asserções novas da regra não dependem dela. | `eng-software` retirar só essa linha da lista, sem tratar o hunk alheio de `rev.md` como parte desta construção. | não bloqueante |

1. Desvio no teste estrutural do `rev` · `eng-software` retirar a âncora de `docker-build-good-practices` · não bloqueante

### Veredicto

Não há achado bloqueante.

[ ] Aprovado sem ressalvas
[x] Aprovado com melhorias opcionais
[ ] Bloqueado — resolver achados bloqueantes antes de prosseguir

## Evidências de Testes — REVISÃO DA CONSTRUÇÃO

Nenhuma execução. Esta revisão não rodou suíte, teste, pytest, agregador nem comando de verificação. A leitura do diff não revalida o resultado declarado na construção.

### Evidências (rev)
- [x] Artefato lido: `plan/revisao-framework-sem-execucao-de-testes.md`, framework, `rev`, `devflow` e os dois testes estruturais
- [x] Plano ou insumos originais recebidos consultados: sim
- [x] Checklist integrativo: 9 itens; BD e UI não se aplicam; 7 dimensões verificadas
- [x] Achados encontrados: 1 total, 0 bloqueantes
- [x] Execução de teste: nenhuma

## Histórico

- 2026-10-20: arquivo criado pelo `devflow` depois da confirmação de escopo e do mapa de modelos. Executor: `devflow`. Modelo: `grok-4.7`.
- 2026-10-20: o humano ampliou o escopo. O `devflow` registrou o acréscimo antes de qualquer especialista gravar tasks. Executor: `devflow`. Modelo: `grok-4.7`.
- 2026-10-20: instância `eng-software` `ce8fa1f7-2d22-46c4-b2f2-7d1bb372bbbd` foi interrompida pela mudança de escopo. Não gravou o arquivo. Leitura não persistida, a revalidar no plano novo: a revisão ainda não proíbe executar teste; o `rev` diz que não executa, mas autoriza `bash`. Essa leitura não é decisão.
- 2026-10-20: plano do escopo ampliado gravado. Leitura revalidada: a fase Revisão não proíbe executar teste; o `rev` diz que não executa teste, mas autoriza `bash` e não fecha as três condições. Sem aplicação de diff. Executor: `eng-software`. Modelo: `grok-4.7`.
- 2026-10-20: plano de testes gravado. Task 5 confirmada, com complemento de trava. Sem execução. Executor: `qa`. Modelo: `grok-4.7`. Skills: test-driven-development, tests-as-spec, spec-executavel, planning-and-task-breakdown.
- 2026-10-20: planejamento encerrado. Status passa a REVISÃO DO PLANO. Executor: `devflow`. Modelo: `grok-4.7`.
- 2026-10-20: revisão do plano por leitura. A regra não está clara nos artefatos; o plano explicita sem aplicar diff. Achados: 2, nenhum bloqueante. Executor: `rev`. Modelo: `grok-4.7`. Skills: code-review-and-quality, tests-as-spec.
- 2026-10-20: humano confirmou a regra da revisão com "sim" e mandou colocar no framework a apresentação em linguagem comum, com adequação do `devflow` planejada. A redação "não executa teste algum" e "só lê arquivos" fica superada. Executor: `devflow`. Modelo: `grok-4.7`. Tasks ainda não reescritas.
- 2026-10-20: humano recusou nova revisão do plano ("ok, pode seguir sem nova revisão"). A recusa não aprova a construção. Status permanece REVISÃO DO PLANO até aprovação explícita do plano apresentado na conversa. Executor: `devflow`. Modelo: `grok-4.7`.
- 2026-10-20: humano aprovou o plano apresentado na conversa ("aprovo"). Status passa a CONSTRUÇÃO. Commit fica para pedido explícito. Executor: `devflow`. Modelo: `grok-4.7`.
- 2026-10-20: tasks, regras e cenários reescritos com a regra confirmada. Task 6 planeja a apresentação do plano no framework e a adequação do `devflow`. Sem aplicação e sem execução. Executor: `eng-software`. Modelo: `grok-4.7`. Skills: planning-and-task-breakdown, spec-executavel, writing-for-agents.
- 2026-10-20: construção concluída. Tasks 1 a 6 aplicadas. Testes dos arquivos tocados: 49 passed. Sem commit. Sem gate de refatoração. Status passa a REVISÃO DA CONSTRUÇÃO. Executor da construção: `eng-software`, instância `eb316a2d-dd59-440a-847f-0851732efe4b`, modelo `grok-4.7`. Transição: `devflow`.
- 2026-10-20: humano manteve o achado opcional registrado e autorizou o commit. O hunk de `docker-build-good-practices` em `rev.md` não entra neste commit. É outro trabalho. Executor da decisão: `devflow`. Modelo: `grok-4.7`.
- 2026-10-20: construção do plano aprovado. Regra vigente da revisão no framework e no `rev`. Pasta `/plan` e formato na seção 3 e no `devflow`. Apresentação do plano em linguagem comum no framework e no `devflow`. Asserções novas nos dois arquivos de teste. Sem commit. Executor: `eng-software`. Modelo: `grok-4.7`. Skills: code-explorer-priority, test-driven-development, clean-code, code-simplification, tests-as-spec, spec-executavel, writing-for-agents.
- 2026-10-20: revisão da construção por leitura. A regra, a pasta `/plan`, o formato e a apresentação aderem ao plano. Achados: 1, nenhum bloqueante. Sem execução de teste. Executor: `rev`. Modelo: `grok-4.7`. Skills: code-review-and-quality, tests-as-spec, documentation-and-adrs, code-explorer-priority.

## Instâncias

### Unidade encerrada: planejar só a verificação de clareza da revisão

- Papel: `eng-software`
- Instância: `ce8fa1f7-2d22-46c4-b2f2-7d1bb372bbbd`
- Modelo: `grok-4.7`
- Último handoff: nada gravado no arquivo. Leitura oral: a revisão não proíbe executar teste; o `rev` diz que não executa, mas autoriza `bash`.
- Decisão: não reutilizar.
- Motivo: o escopo mudou. O contexto dessa instância não cobre o acréscimo do `devflow` nem a nomeação da pasta no framework.

### Unidade concluída: planejar o escopo ampliado

- Papel: `eng-software`
- Modelo: `grok-4.7`
- Último handoff: plano do escopo ampliado gravado neste arquivo. Sem aplicação de diff. Sem pergunta pendente.
- Decisão: não reutilizar para revisão nem para o plano de testes.
- Motivo: a unidade de planejamento terminou. Revisão exige instância nova. O plano de testes é outro papel.

### Unidade concluída: planejar os testes do ciclo

- Papel: `qa`
- Modelo: `grok-4.7`
- Último handoff: plano de testes gravado em `## Plano de Testes`. Task 5 confirmada. Sem execução. Sem pergunta pendente.
- Decisão: não reutilizar para construção nem para revisão.
- Motivo: a unidade de planejamento dos testes terminou. Construção e revisão exigem instância nova.

### Unidade concluída: revisar o plano

- Papel: `rev`
- Modelo: `grok-4.7`
- Último handoff: parecer gravado em `## Revisão Integrativa`. Só leitura. Sem execução. Sem pergunta nova. 2 achados, nenhum bloqueante.
- Decisão: não reutilizar para construção.
- Motivo: a unidade de revisão terminou. Construção exige instância nova. Revisão não reutiliza o executor.

### Unidade: reescrever o plano com a regra confirmada

- Papel: `eng-software`
- Modelo: `grok-4.7`
- Último handoff: plano reescrito neste arquivo. Tasks 1, 2 e 5 alinhadas à regra vigente. Task 6 acrescentada. Cenários antigos marcados como superados. Sem aplicação e sem execução. Sem pergunta pendente.
- Decisão: não reutilizar para construção.
- Motivo: a unidade de reescrita do plano terminou. Construção exige instância nova e aprovação humana. Não aplicar diff no framework nem nos agentes antes dessa aprovação.

### Unidade concluída: construir o plano aprovado

- Papel: `eng-software`
- Modelo: `grok-4.7`
- Último handoff: Tasks 1 a 6 aplicadas. Testes dos arquivos tocados: 49 passed. Gate de refatoração não disparou. Sem commit. Sem pergunta pendente.
- Instância: `eb316a2d-dd59-440a-847f-0851732efe4b`
- Decisão: não reutilizar para revisão da construção.
- Motivo: a unidade de construção terminou. Revisão exige instância nova.

### Unidade concluída: revisar a construção

- Papel: `rev`
- Modelo: `grok-4.7`
- Último handoff: parecer gravado em `## Revisão Integrativa — REVISÃO DA CONSTRUÇÃO`. Leitura e verificação pontual. Sem execução de teste. 1 achado, nenhum bloqueante.
- Decisão: não reutilizar para correção.
- Motivo: a unidade de revisão terminou. Correção, se o humano aceitar o achado, fica com `eng-software`.
