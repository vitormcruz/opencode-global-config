Status: CONSTRUÇÃO

# Plano: Critérios Objetivos para o Registro de Alterações

Este plano é artefato de trabalho do agente. O humano não o lê: todo conteúdo que dependa de decisão ou validação
humana é apresentado na conversa, com referência a este arquivo apenas para leitura opcional.

## 1. Escopo Confirmado pelo Humano

Origem: conversa direta com o humano em 2026-12-16, logo depois do encerramento do ciclo de validação de
especificações (registro em `docs/changes/2026-12-16-validacao-especificacoes-agents-global.md`).

**Motivo (falas do humano, fonte de verdade):**

- "Ficou estupidamente grande o changelog, horrível [...] Tem uma monte de informação irrelevante sobre qual modelo
  utilizado, quais agentes, nada disso é informação de alto nível, conceitual, do que foi modificado."
- "sim, eu quero melhorar essa regra, as especificações precisam ficar humanizadas, sintéticas, focar em conceitos."

**Escopo (proposta apresentada na conversa e confirmada pelo humano com "ok" em 2026-12-16):**

1. Regra do Registro de Alterações com critérios objetivos: o que entra (o que mudou em nível conceitual, as
   especificações tocadas, as pessoas), o que fica fora (agentes e modelos usados, hashes, evidências de teste,
   histórico de tarefas), tamanho máximo e seções fixas.
2. O registro escrito em estilo humanizado e sintético, por orientação textual na própria regra, sem uso da skill
   `humanizer-br` (mesma decisão do ciclo anterior).
3. A regra espelhada no template de README que este repositório entrega para outros projetos, e o Framework (documento
   que define as fases e a interação dos agentes) e o prompt do curador alinhados a ela.
4. Teste automatizado que guarda tamanho e conteúdo proibido nos registros novos. Os registros antigos ficam como
   estão, porque a regra vigente diz que registro escrito não se edita.

**Consequência registrada:** o registro de alterações produzido na finalização deste próprio ciclo segue a regra nova.

**Fora do escopo (com autorização do humano):**

- Teto numérico para os demais tipos de especificação (as regras gerais de documentação já pedem síntese e um conceito
  por item, sem número). Vira ciclo à parte se o humano pedir.
- Lacunas já conhecidas das Diretrizes: 14 referências quebradas e threat model ausente em `docs/specs/Seguranca.md`
  (tratamento combinado para outra sessão); orçamento de tempo ausente na especificação de testes (dispensado pelo
  humano); idioma declarado nos 12 `UPSTREAM.md` das skills addyosmani (ciclo à parte).

**Regra obrigatória deste ciclo:** toda alteração em Diretrizes, Framework, template e prompt é apresentada ao humano na
conversa e validada antes de qualquer commit (regra genérica de validação de especificações, passos 2.2 e 4.2 do
Framework, criada no ciclo anterior).

## 2. Verificação Inicial das Diretrizes e Regras de Produto

- **Executor / Modelo:** `curador-produto` (`zai-coding-plan/glm-5.3-flash`, esforço `medium`, sessão
  `ses_d7ec939c5ffeSX3pEVHr1aUZNF`).
- **Resultado:** `OK`. Artefatos presentes (`docs/README.md` com 266 linhas e 14 elementos de especificação;
  `docs/specs/testes/testes-validacao-produto.md`; Instruções por Agente com 10 subseções) e zero link quebrado nos
  documentos verificados.
- **Achado que motiva o ciclo (não é lacuna de completude, é o alvo do escopo):**
  - A regra do Registro de Alterações (`docs/README.md`, linha 88 da tabela e seção das linhas 252-265) só tem
    adjetivos: "curto", "É conciso, não reproduz o conteúdo operacional do ciclo". Não fixa limite de linhas, nem
    conteúdo obrigatório além de "resumo, especificações relacionadas, pessoas com papéis, no mínimo uma pessoa", nem
    lista de conteúdo proibido.
  - Registros existentes: `2026-10-26` com 42 linhas (participantes sem modelos, seção de evidência final);
    `2026-11-15` com 71 linhas (modelos nos participantes, 8 hashes, contagens de teste); `2026-12-16` com 28 linhas
    (Resumo e Pessoas, sem modelos nem hashes), reescrito como exemplo do formato desejado.
  - Framework, linhas 57-71: "É um resumo histórico", sem tamanho objetivo nem seções fixas.
  - Template `harness-conf/templates/doc-readme-template.md`, linhas 207-219: espelho da regra, sem critério objetivo.
  - Prompts (`harness-conf/agents/curador-produto.md`, linhas 340-345; `harness-conf/agents/devflow.md`, linhas
    608-616): nenhum traz critério objetivo.
  - Guard `tests/docs/test_registro_alteracoes.py` (57 linhas): protege a linha da tabela, 6 frases-chave da seção, o
    link no índice e a existência do índice. Não valida tamanho nem conteúdo dos registros.

## 3. Mapa de Modelos e Esforço Combinado

### Modelos por etapa (preferência do humano definida na conversa em 2026-12-12 e mantida em 2026-12-16)

| Etapa / Papel | Modelo |
|---|---|
| `devflow` (sessão atual) | `zai-coding-plan/glm-5.4` |
| Revisão (`Revisão do Plano` e `Revisão da Construção`, agente `rev`) | `zai-coding-plan/glm-5.4` |
| Demais etapas (todas as fases e especialistas) | `zai-coding-plan/glm-5.3-flash` |

### Esforço por fase (padrão do `AGENTS.md`, Instruções por Agente, seção `devflow`)

| Fase | Agente | Esforço |
|---|---|---|
| Inicialização | `devflow` | `low` |
| Inicialização | `curador-produto` (verificar diretrizes) | `medium` |
| Planejamento | `eng-software`, `qa` | `medium` |
| Planejamento | `sec` | `high` |
| Revisão do plano | `rev` | `high` |
| Construção | todos (`dba`, `front`, `eng-software`) | `low` |
| Revisão da construção | `rev` | `high` |
| Correção de achado (qualquer fase) | especialista responsável | `medium` |
| Testes | `qa` | `low` |
| Testes | `sec` (roteiro manual), `curador-produto` (evidência) | `medium` |
| Finalização | `curador-produto`, `eng-software` | `medium` |

Agentes ou fases sem linha no mapa usam `medium`. Alteração de esforço exige proposta ao humano antes do spawn e
registro neste plano.

## 4. Registro de Instâncias e Handoffs

Lista em vez de tabela: os identificadores de sessão têm 30 caracteres e não cabem na largura de 120 colunas.

- **V1, Verificação das Diretrizes.** Papel: `curador-produto`. Instância:
  `ses_d7ec939c5ffeSX3pEVHr1aUZNF`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: criar (ciclo novo; as
  instâncias do curador do ciclo anterior carregam contexto longo do plano excluído). Último handoff: veredicto `OK`
  com a evidência da seção 2.
- **V1 (reuso), Proposta da regra do Registro de Alterações.** Papel: `curador-produto`. Mesma instância
  `ses_d7ec939c5ffeSX3pEVHr1aUZNF`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (mesmo
  objetivo e papel; contexto curto e confiável, que já leu a regra atual, os três registros, o template, os prompts e
  o guard). Último handoff: veredicto `OK` da verificação. Entrega esperada: seção 6.1 deste plano.
- **V1 (reuso 2), Atualização da proposta com as decisões D1 e D2.** Papel: `curador-produto`. Mesma instância
  `ses_d7ec939c5ffeSX3pEVHr1aUZNF`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (correção
  pontual do texto que a própria instância escreveu). Último handoff: seção 6.1 com o teto de 40 linhas. Entrega
  esperada: seção 6.1 com o teto de 50 e a definição de pessoa aprovada. Handoff cumprido: 6.1 com D1 e D2 aplicadas.
- **E1, Plano de implementação.** Papel: `eng-software`. Instância: `ses_d7aa0e5d2ffejFj3QyQKdrdTpx`.
  Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: criar (unidade nova: planejamento da implementação; as
  instâncias do ciclo anterior têm contexto longo e ligado a um plano já excluído). Último handoff: seção 6.1 pronta.
  Entrega cumprida: seção 6.2 (8 tasks, Checkpoint B bloqueador, P2 devolvida).
- **Q1, Plano de testes.** Papel: `qa`. Instância: `ses_d7a97ba4effeq6Q82Tj2FoOfAI`. Modelo / esforço:
  `glm-5.3-flash` / `medium`. Decisão: criar (papel novo neste ciclo; nenhuma instância de `qa` disponível com
  contexto confiável). Último handoff: seções 6.1 e 6.2 prontas. Entrega cumprida: seção 6.3, com três ajustes
  recomendados ao desenho da Task 2.
- **E1 (reuso), Alinhamento da 6.2 às decisões D3 e D4 e aos ajustes do `qa`.** Papel: `eng-software`. Mesma
  instância `ses_d7aa0e5d2ffejFj3QyQKdrdTpx`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar
  (correção pontual do plano que a própria instância escreveu; contexto curto e confiável). Último handoff: seção
  6.2 entregue. Entrega esperada: 6.2 revisada.
- **R1, Revisão do plano.** Papel: `rev`. Instância: `ses_d7a90012affe6woLn5T6lTQ9mK`. Modelo / esforço:
  `glm-5.4` / `high`. Decisão: criar (toda revisão usa instância independente do executor). Último handoff: plano
  nas seções 1 a 6. Entrega cumprida: seção 7 (2 Bloqueantes, 4 Médias, 5 Baixas; perguntas P3 a P6).
- **V1 (reuso 3), Correção da 6.1 (achados A5, A7 e A9).** Papel: `curador-produto`. Mesma instância
  `ses_d7ec939c5ffeSX3pEVHr1aUZNF`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (correção do
  texto que a própria instância escreveu; contexto curto e confiável). Último handoff: 6.1 com D1 e D2 aplicadas.
  Entrega esperada: 6.1 com D3 aplicada e a redação corrigida. Handoff cumprido: 6.1 corrigida (A5, A7, A9).
- **E1 (reuso 2), Correção da 6.2 (achados A2, A3, A4, A6, A8 e A10a).** Papel: `eng-software`. Mesma instância
  `ses_d7aa0e5d2ffejFj3QyQKdrdTpx`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (mesmo
  motivo). Último handoff: 6.2 entregue. Entrega esperada: 6.2 corrigida, com os textos verbatim das Tasks 5 a
  7. Handoff cumprido: 6.2 corrigida (A1, A2, A3, A4, A6, A8, A10a).
- **Q1 (reuso), Correção da 6.3 (achados A4 e A8).** Papel: `qa`. Mesma instância `ses_d7a97ba4effeq6Q82Tj2FoOfAI`.
  Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (mesmo motivo). Último handoff: 6.3 entregue.
  Entrega esperada: 6.3 alinhada ao desenho corrigido. Handoff cumprido: 6.3 corrigida (A4 e A8).
- **R2, Revisão do plano, 2ª rodada.** Papel: `rev`. Instância: `ses_d79d684f7ffexWnj3x7XiGGmdC`. Modelo /
  esforço: `glm-5.4` / `high`. Decisão: criar (cada revisão usa instância independente; a da 1ª rodada não é
  reutilizada). Último handoff: correções de A1 a A10 aplicadas nas seções 5 e 6 e P6 decidida pelo humano (frase
  absoluta). Entrega cumprida: relatório da 2ª rodada na seção 7 (não bloqueado; B1 média, B2 a B7 baixas),
  evidências na 8.5 e entrada na seção 9.
- **E2, Correção da 6.2 (achados B1, B2, B4, B7a e a parte da Task 2 do B6).** Papel: `eng-software`.
  Instância: `ses_d79bea613ffeoTy8FfPDcFTFeb`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: criar
  (contexto da E1 longo, depois de três rodadas na 6.2; o B1 pede raciocínio novo sobre o estado do worktree
  entre tasks). Último handoff: relatório da 2ª rodada na seção 7. Entrega cumprida: 6.2 corrigida (B1, B2, B4,
  B7a e Task 2 do B6), evidências na 8.2 e entrada na seção 9.
- **V1 (reuso 4), Correção da 6.1 (achados B3, B7c e B7d).** Papel: `curador-produto`. Mesma instância
  `ses_d7ec939c5ffeSX3pEVHr1aUZNF`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (edição
  pontual do texto que a própria instância escreveu). Último handoff: 6.1 corrigida (A5, A7, A9). Entrega
  cumprida: 6.1.7, 6.1.8 e nota datada na 8.1 corrigidas.
- **Q1 (reuso 2), Correção da 6.3 (achados B5 e B6).** Papel: `qa`. Mesma instância
  `ses_d7a97ba4effeq6Q82Tj2FoOfAI`. Modelo / esforço: `glm-5.3-flash` / `medium`. Decisão: reutilizar (edição
  pontual da seção que a própria instância escreveu). Último handoff: 6.3 corrigida (A4, A8). Entrega cumprida:
  6.3.1, 6.3.2, 6.3.4 e 6.3.5 ajustadas, evidências na 8.3 e entrada na seção 9.
- **E3, Construção (`eng-software`): Tasks 1, 2, 4, 5, 6, 7 e 8.** Papel: `eng-software`. Instância:
  `ses_d74f2ccbaffe7ZlMoJMwxa463f`. Modelo / esforço: `glm-5.3-flash` / `low` na Construção, `medium` em
  correção. Retomadas pela mesma chave, cada uma com id de sessão próprio:
  `ses_d74ed479cffeKlgL6s5lq11e5j` (Tasks 4 a 7 e suíte relacionada),
  `ses_d74e83cacffewrIi6vuSEbsghg` (correção do detector de hash, em `medium`) e
  `ses_d7474de79ffevRcOSAcag3v3Lc` (primeira tentativa do commit 1: `-m all` verde, `-m agent_eval` com
  impedimento de ambiente, árvore devolvida sem commit) e retomada pela mesma chave em 2026-12-18, depois da
  D9 (commit 1 `4a078334` com `-m all` verde na árvore; árvore do commit 2 validada; árvore devolvida completa).
  Decisão: criar (unidade nova, de implementação; a E2 encerrou na correção da 6.2). Último handoff: commits 3,
  4 e 5 feitos com regressão verde na própria árvore (10.8); árvore devolvida ao estado completo (quatro
  arquivos modificados e dois planos untracked). Entregas cumpridas: Tasks 1 e 2 (RED de quatro e guard
  verde); Tasks 4 a 7 e suíte relacionada (Checkpoint B); Task 8, commits 1, 3, 4 e 5. Entrega restante: Task 8,
  commits 6 e 7 (retomada pela mesma chave).
- **C1, Construção (`curador-produto`): Task 3, commit 2 e registro da Finalização.** Papel: `curador-produto`.
  Instância: `ses_d74eed49affept2ehUz5ZmSOqt`. Modelo / esforço: `glm-5.3-flash` / `low`. Decisão: criar (unidade
  nova: aplicar o texto validado em `docs/README.md`; a V1 encerrou no planejamento, com contexto longo).
  Último handoff: Task 3 aplicada sem commit (10.2); árvore do commit 2 com regressão completa verde (10.6,
  pela E3). Decisão: reutilizar para o commit 2 (mesmo artefato `docs/README.md`, contexto curto e
  confiável). Entrega cumprida: commit 2 `13047430`, só de `docs/README.md` (10.7). Entrega restante: o
  registro do ciclo, na Finalização.

## 5. Perguntas e Decisões

### 5.1 Perguntas (P1 valida-se no Checkpoint V; P2 a P7 estão resolvidas)

- **P1.** Texto novo da regra do Registro de Alterações (proposta do `curador-produto` na seção 6.1, a validar pelo
  humano antes de qualquer persistência em `docs/README.md`).
  - Conteúdo aprovado na conversa em 2026-12-16: o que entra, o que fica fora, estrutura fixa, estilo e guard com
    vigência a partir de 2026-12-16 (D0, D1 e D2). O texto verbatim volta ao humano antes da aplicação (Checkpoint
    V), e o diff é confirmado antes do commit (Checkpoint B).
  - Checkpoint V, parte 1 (2026-12-17): linha da tabela e seção da regra, em `docs/README.md`, apresentadas
    verbatim na conversa; o humano respondeu "ok".
  - Checkpoint V, parte 2 (2026-12-17): espelhos apresentados verbatim na conversa (dois itens do template,
    parágrafo e trecho do passo 7.3 do Framework, item 5 do prompt do `curador-produto` e a mesma troca no
    passo 5 do prompt do `devflow`); o humano respondeu "sim". Checkpoint V cumprido antes da Construção: as
    Tasks 3 a 7 aplicam exatamente os textos validados; qualquer mudança neles volta ao humano.
  - Validam-se junto com o texto da regra, antes da aplicação, sem pergunta própria: linha final apontando o plano
    no histórico do git (Q3) e troca da linha 88 da tabela para declarar o teto (Q4).
- **P2 (2026-12-16, `eng-software`; resolvida).** Teto no espelho do template: a proposta do `curador-produto`
  tinha duas leituras para o bullet de teto. Resolvida pelo `devflow` pela D3 (5.2): o template carrega o teto
  como padrão declarado e personalizável. O texto verbatim volta ao humano antes da aplicação.
- **P3 (2026-12-16, `rev`; achado A1, bloqueante).** Validação de agentes e workflow antes da aplicação. O
  `AGENTS.md` do repo (linhas 143-144) exige aprovação humana antes da aplicação de mudança de conteúdo em
  agentes ou workflows. O plano aplica o parágrafo do Framework e os dois prompts (Tasks 5 a 7) e só valida no
  Checkpoint B, antes do commit; `harness-conf/` é link na configuração viva do harness, então a edição produz
  efeito antes da aprovação. Decisão: (a) o humano valida o texto verbatim dos três trechos antes de as Tasks
  5 a 7 aplicarem, e o Checkpoint B confirma o diff; ou (b) o humano dispensa, neste ciclo, a validação antes
  da aplicação. Recomendação do `rev`: (a). Para as duas opções faltam no plano as frases completas do passo 5
  do `devflow` e do item 5 do `curador-produto`.
  - Resolvida pelo `devflow` (2026-12-16): opção (a), por ser o caminho conforme à regra do repo. As Tasks 5 a 7
    só aplicam depois de o humano validar o texto verbatim dos trechos, apresentado na conversa junto com o texto
    da regra; o Checkpoint B confirma o diff antes do commit. O `eng-software` escreve as frases completas na 6.2.
- **P4 (2026-12-16, `rev`; achado A2, bloqueante).** Dono do commit da unidade indivisível `docs/README.md` +
  `tests/docs/test_registro_alteracoes.py` (D4). O `curador-produto` só commita o que editou e nunca commita
  código; o `eng-software` não commita sem teste verde nem especificação editada pelo curador. Opções:
  (a) exceção pontual, autorizada pelo humano, para um dos dois agentes commitar a unidade (dizer qual);
  (b) o próprio humano commita a unidade;
  (c) sequência de commits que mantenha cada commit verde e os papéis, a desenhar pelo `eng-software` (teste
  tolerante às duas redações, depois a especificação, depois o teste restrito); altera a Task 1.
  Em (a) e (b) a suíte fica verde em cada commit e a unidade segue indivisível.
  - Resolvida pelo `devflow` (2026-12-16): opção (c), por manter os papéis e a suíte verde em cada commit sem
    exceção. Sequência registrada na D4 e desenhada na 6.2.
- **P5 (2026-12-16, `rev`; achado A6).** Linha 81 do template ("Markdown curto por ciclo + índice"): com a D3,
  a seção do template declara 50 linhas como padrão personalizável e a linha da tabela continua só com
  "curto". Decisão: a linha também declara o teto, ou fica como está.
  - Resolvida pelo `devflow` (2026-12-16), dentro da D3: a linha 81 do template também declara o teto, com o
    mesmo texto da linha 88 de `docs/README.md`. O trecho volta ao humano com o texto verbatim do template.
- **P6 (2026-12-16, `rev`; achado A11, não bloqueante).** A regra mantém "Depois de escrito, não é editado"
  sem exceção. O registro de 2026-12-16 foi reescrito depois de escrito, a pedido do humano. Decisão: manter
  como está, ou prever reescrita só por decisão humana registrada. O `devflow` pode arquivar a pergunta se o
  humano preferir não reabrir o ponto.
  - Resolvida pelo humano (2026-12-17): manter como está; a frase continua absoluta, sem exceção. Motivo, nas
    palavras do humano: "acho interessante deixar a frase absoluta, porque assim o agente não se embola entre os
    subagentes nem acaba achando que uma pessoa humana aprovou a reescrita e vai lá reescrever sem conversar
    comigo antes". A reescrita de 2026-12-16 fica fora da regra, sem previsão de repetição; a 6.1.2 não muda.
- **P7 (2026-12-18, `eng-software` via `devflow`; impedimento na Task 8).** A nota da D4 pede `-m agent_eval`
  na árvore de cada commit, no ambiente com Docker e o llama-server. Na árvore do commit 1 o `-m all` passou
  (`1404 passed, 2 skipped` de plataforma, 314 s) e o `-m agent_eval` falhou na preparação (`31 errors`):
  o Docker roda em modo rootless (`unix:///run/user/1000/docker.sock`; a fixture procura
  `unix:///var/run/docker.sock`) e, mesmo com `DOCKER_HOST` correto, o `opencode serve` dentro do contêiner
  imprime USAGE e não sobe. Problema anterior ao ciclo, fora das alterações (evidência na 10.5). Fatos
  conferidos pelo `devflow`: o agregador `testes-produto` e a spec de Testes de Validação de Produto não
  incluem `agent_eval`; o ciclo anterior fechou sem essa suíte. Decisão: (1) seguir com `-m all` nas sete
  árvores e registrar o impedimento (recomendação do `devflow`), ou (2) parar para corrigir o ambiente.
  Nenhum commit foi feito; a árvore voltou ao estado completo.
  - Resolvida pelo humano (2026-12-18): "sim" à opção (1). Os sete commits seguem com a regressão completa
    `-m all` na árvore de cada um; o impedimento do `-m agent_eval` fica registrado neste plano e no
    fechamento do ciclo, sem skip silencioso. Corrigir o ambiente do contêiner de teste (Docker rootless e
    `opencode serve`) fica fora deste ciclo.

### 5.2 Decididas

- **D0 (2026-12-16).** Escopo da seção 1 confirmado pelo humano ("ok"), incluindo o que ficou fora.
- **D1 (2026-12-16).** Teto do Registro de Alterações: 50 linhas por arquivo. Fala do humano: "bota 50". Vale para a
  regra, para a linha da tabela, para o template e para o guard. Framework e prompts remetem à Especificação do
  Produto do projeto sem citar número (ver D3).
- **D2 (2026-12-16).** Pessoa, no Registro de Alterações, é ser humano que participou das decisões do ciclo. Agentes e
  modelos ficam fora do registro. Fala do humano: "sim" à pergunta "Fica assim, só seres humanos na seção Pessoas?".
- **D3 (2026-12-16, decisão do `devflow`, a validar com o diff).** P2: o template carrega o teto de 50 linhas como
  padrão declarado e personalizável, no mesmo formato já usado pelo template para o modelo de diagramas ("Padrão
  personalizável deste template: ..."). Motivo: o template é a semente da Especificação do Produto do projeto que o
  recebe; sem número, o projeto nasce com a mesma vagueza que gerou este ciclo. O Framework e os prompts, que valem
  para qualquer projeto, continuam sem número e remetem à Especificação do Produto do projeto. Resolve a leitura
  "mesmo texto da 6.1.2" para o template e "nenhum espelho cita o número" para Framework e prompts.
- **D4 (2026-12-16, decisão do `devflow`; reformulada depois do achado A2 da revisão do plano).** A unidade
  "texto novo em `docs/README.md` + testes que o protegem" entra por sequência de três commits que mantém os
  papéis e a suíte verde em cada commit, sem exceção: (1) o `eng-software` commita
  `tests/docs/test_registro_alteracoes.py` com a asserção da linha da tabela tolerante às duas
  redações (antiga e nova) mais o guard de vigência; (2) o
  `curador-produto` aplica o texto e commita só `docs/README.md`; (3) o `eng-software` commita a asserção restrita
  à redação nova. Demais commits com o `eng-software`: Framework; template; prompts com os testes dos prompts;
  checkpoint do plano. Nenhum push sem confirmação do humano.
  - B2 da 2ª rodada (2026-12-17, decisão do `devflow`): leitura mantida, sem pergunta ao humano neste momento.
    Evidência de commit verde é a regressão completa na árvore de cada commit, antes dele, como a Task 8 já
    define (`-m all`, e `-m agent_eval` com os pré-requisitos disponíveis). A regra e o custo (sete execuções)
    voltam ao humano na apresentação do plano.
- **D5 (2026-12-16, decisão do `devflow`).** Execução pontual do `curador-produto` na Construção (aplicar o texto
  da regra em `docs/README.md`): amparada pela regra do `devflow` de acionar outro agente na fase correspondente,
  conforme a capacidade dele, sem criar variação do Fluxo. A tabela de agentes da Construção no Framework não
  muda neste ciclo.
- **D6 (2026-12-17, decisão do humano).** Terceira rodada da revisão do plano dispensada. Fala do humano:
  "seguir". Contexto: a 2ª rodada não bloqueou (B1 média e B2 a B7 baixas) e as correções foram aplicadas.
- **D7 (2026-12-17, decisão do humano).** Plano aprovado na conversa para iniciar a Construção. Fala do humano:
  "pode iniciar.". O resumo apresentado incluiu a regra de commit verde da D4 (regressão completa na árvore de
  cada commit), o risco de outra sessão na mesma árvore e o risco de falso positivo do guard; nada foi
  contestado. Aprovação do plano apresentado, não do arquivo.
- **D8 (2026-12-18, decisão do humano).** Diff da construção aprovado na conversa: Checkpoint B cumprido.
  Fala do humano: "aprovo.". A mensagem apresentou a conferência byte a byte dos textos aplicados contra os
  validados, o resultado da suíte relacionada (236 testes), o resumo do guard (inclusive o detector de hash
  com dígito, ajuste pedido pelo `devflow` depois da conferência) e a ordem dos sete commits com regressão
  completa e sem push. Libera a Task 8.
- **D9 (2026-12-18, decisão do humano).** Suíte de avaliação com agente dispensada neste ciclo por impedimento
  de ambiente (P7). Fala do humano: "sim" à opção recomendada. Os sete commits entram com a regressão completa
  `-m all` verde na árvore de cada um; o `-m agent_eval` fica registrado como impedimento (31 erros de
  preparação: Docker rootless e `opencode serve` que não sobe no contêiner de teste), sem skip silencioso.
  A nota da D4 passa a valer como: `-m all` em todas as árvores; `-m agent_eval` só onde os pré-requisitos
  existirem.

## 6. Planejamento

### 6.1 Proposta da regra (`curador-produto`)

Proposta completa para a P1, pronta para validação humana e para a implementação da 6.2. Nada foi aplicado:
`docs/README.md`, template, Framework, prompts e testes seguem intocados. Referência de formato aprovada pelo
humano: `docs/changes/2026-12-16-validacao-especificacoes-agents-global.md` (28 linhas, Resumo e Pessoas).

#### 6.1.1 Linha 88 da tabela de Elementos de Especificação

Trocar "curto" pelo teto objetivo, para que o índice da especificação já declare o critério:

```markdown
| Registro de Alterações | Markdown de até 50 linhas por ciclo + índice | curador-produto | docs/changes/ |
```

O guard atual protege esta linha literal (`test_spec_table_declares_change_record_element`); a troca exige
atualização do teste na mesma mudança (ver 6.1.6).

#### 6.1.2 Seção `###### Registro de Alterações` (substitui as linhas 252-265)

```markdown
###### Registro de Alterações
- É o registro histórico do ciclo, derivado do arquivo de planejamento.
- Conta o que mudou no produto em nível conceitual: a decisão ou regra nova, o motivo dela e as especificações
  que mudaram junto, linkadas no texto. Detalhe operacional fica no plano e não entra no registro: agentes e
  modelos usados, hashes de commit, evidências de teste, histórico de tarefas e caminhos de código.
- Todo registro identifica pelo menos uma pessoa. Pessoa é ser humano que participou das decisões do ciclo;
  agentes e modelos não são pessoas do registro.
- Estrutura fixa, nesta ordem:
  - Título curto, com o nome conceitual da mudança;
  - Linha "Encerrado em AAAA-MM-DD.";
  - `## Resumo`: parágrafos curtos, com links para as especificações alteradas;
  - `## Pessoas`: uma linha por pessoa, com o papel que exerceu;
  - Linha final apontando o arquivo de planejamento no histórico do git.
- Até 50 linhas físicas no arquivo, contadas pelo guard, cada linha dentro do limite de 120 colunas do
  repositório. Se passar do teto, o registro tem excesso; corte o que não for mudança conceitual; conceito não
  se corta sem decisão do humano.
- Escrita sintética e direta: frases curtas, um conceito por parágrafo, linguagem de pessoa fora do ciclo, sem
  jargão de execução nem lista técnica. Quem ler só o registro entende o que mudou no produto e por quê.
- Cada ciclo tem um arquivo próprio e uma entrada no índice. O destino deste produto é `docs/changes/`,
  registrado nesta Especificação do Produto. A entrada do índice traz a data, o título linkado ao arquivo e
  uma frase com a mudança conceitual.
- O registro não substitui as especificações nem o plano durante a execução. Não é um plano de execução, ADR
  ou especificação executável. Depois de escrito, não é editado; o ciclo seguinte cria outro.
- Na finalização autorizada, o `curador-produto`, sempre por solicitação de quem o acionou, transforma o plano
  em registro dentro desta regra, atualiza ou cria o índice, verifica ambos e só então exclui o plano e os
  artefatos auxiliares.
```

#### 6.1.3 Critérios objetivos (resumo verificável)

- O que entra: mudança conceitual e motivo; especificações alteradas, linkadas no Resumo; pessoas humanas com
  papel; linha final apontando o plano no histórico do git.
- O que fica fora (lista explícita): agentes e modelos usados; hashes de commit; evidências de teste (contagens,
  cobertura, status de suíte); histórico de tarefas e decisões operacionais; caminhos de arquivos de código.
- Tamanho máximo: 50 linhas no arquivo inteiro. Justificativa: o registro reescrito hoje tem 28 linhas e os
  dois antigos têm 42 e 71; com 50, o de 42 passaria no teste se fosse verificado, mas fica fora pela data de
  corte, e o de 71 fica fora do limite.
- Formato da entrada no índice `docs/changes/README.md`: uma entrada por ciclo, em ordem cronológica
  decrescente, com a data (AAAA-MM-DD), o título conceitual linkado ao arquivo e uma frase com a mudança;
  verificável por leitura (data e link presentes na entrada).

#### 6.1.4 Ponto "pessoas" (decidido pelo humano, D2)

A regra atual diz "identifica todas as pessoas participantes conhecidas do ciclo, com os papéis que exerceram".
Na prática isso virou lista de agentes com modelo (registro `2026-11-15`, linhas 24-39), exatamente o que o
humano reclamou. A proposta define: pessoa é ser humano que participou das decisões; agentes e modelos não são
pessoas do registro e ficam fora, com o restante do detalhe operacional, no plano. Decidida pelo humano
(D2, 2026-12-16): só seres humanos.

#### 6.1.5 Vigência do guard

Proposta: constante de data de corte no teste, `2026-12-16` (data da aprovação da regra). A checagem de tamanho
(máximo 50 linhas) e de conteúdo proibido vale para todo arquivo de `docs/changes/` cuja data no nome seja
posterior ou igual ao corte. Os registros `2026-10-26` (42 linhas) e `2026-11-15` (71 linhas) ficam preservados,
como decidido; o exemplo `2026-12-16` (28 linhas) já cumpre a regra e passa na checagem. O registro da
finalização deste ciclo é o primeiro escrito sob vigência plena. Alternativa descartada: lista fixa de nomes de
arquivos legados no teste, que exigiria manutenção a cada ciclo antigo. Corte fixado pelo humano
(Q4, 2026-12-16, ver 6.1.8).

#### 6.1.6 Guard atual: frases mantidas e mudanças

- Mantidas verbatim no texto novo (as asserções atuais seguem passando): "registro histórico do ciclo", "pelo
  menos uma pessoa", "`docs/changes/`", "não é editado", "finalização autorizada", "atualiza ou cria o índice".
- Muda: a linha literal da tabela em `test_spec_table_declares_change_record_element`, que passa a esperar
  "Markdown de até 50 linhas por ciclo + índice".
- A acrescentar à proteção da seção: "Pessoa é ser humano"; "agentes e modelos não são pessoas do registro";
  "Até 50 linhas"; "`## Resumo`"; "`## Pessoas`"; "hashes de commit"; "evidências de teste"; "histórico de
  tarefas".
- Novo escopo para o `qa` detalhar na 6.3: para arquivos com data no nome posterior ou igual ao corte, contar as
  linhas do arquivo (máximo 50) e falhar em conteúdo proibido (cabeçalho fora de Resumo e Pessoas, padrão de
  nome de modelo, hash hexadecimal isolado, seções de evidência).

#### 6.1.7 Espelhos

- **Template `harness-conf/templates/doc-readme-template.md` (linhas 207-219):** substituir a seção pelo texto
  verbatim abaixo, derivado da 6.1.2 com exatamente duas diferenças: o bullet de destino (`docs/changes/` é
  recomendação, não caminho obrigatório) e o bullet de teto, que vira padrão personalizável no formato que o
  arquivo já usa na linha 180 ("Padrão personalizável deste template: ...").

```markdown
###### Registro de Alterações
- É o registro histórico do ciclo, derivado do arquivo de planejamento.
- Conta o que mudou no produto em nível conceitual: a decisão ou regra nova, o motivo dela e as especificações
  que mudaram junto, linkadas no texto. Detalhe operacional fica no plano e não entra no registro: agentes e
  modelos usados, hashes de commit, evidências de teste, histórico de tarefas e caminhos de código.
- Todo registro identifica pelo menos uma pessoa. Pessoa é ser humano que participou das decisões do ciclo;
  agentes e modelos não são pessoas do registro.
- Estrutura fixa, nesta ordem:
  - Título curto, com o nome conceitual da mudança;
  - Linha "Encerrado em AAAA-MM-DD.";
  - `## Resumo`: parágrafos curtos, com links para as especificações alteradas;
  - `## Pessoas`: uma linha por pessoa, com o papel que exerceu;
  - Linha final apontando o arquivo de planejamento no histórico do git.
- Padrão personalizável deste template: até 50 linhas físicas no arquivo, contadas pelo guard do projeto, cada
  linha dentro do limite de 120 colunas. Se passar do teto, o registro tem excesso; corte o que não for mudança
  conceitual; conceito não se corta sem decisão do humano.
- Escrita sintética e direta: frases curtas, um conceito por parágrafo, linguagem de pessoa fora do ciclo, sem
  jargão de execução nem lista técnica. Quem ler só o registro entende o que mudou no produto e por quê.
- Cada ciclo tem um arquivo próprio e uma entrada no índice. `docs/changes/` é recomendação, não caminho
  obrigatório; outro destino deve ser registrado nas próprias Diretrizes e Regras de Produto. A entrada do
  índice traz a data, o título linkado ao arquivo e uma frase com a mudança conceitual.
- O registro não substitui as especificações nem o plano durante a execução. Não é um plano de execução, ADR
  ou especificação executável. Depois de escrito, não é editado; o ciclo seguinte cria outro.
- Na finalização autorizada, o `curador-produto`, sempre por solicitação de quem o acionou, transforma o plano
  em registro dentro desta regra, atualiza ou cria o índice, verifica ambos e só então exclui o plano e os
  artefatos auxiliares.
```

A linha 81 da tabela de elementos do template passa a declarar o teto, com o mesmo texto da linha 88 de
`docs/README.md` (P5, dentro da D3); as outras células ficam como estão:

```markdown
| Registro de Alterações | Markdown de até 50 linhas por ciclo + índice | curador-produto | docs/changes/ |
```

- **Framework `docs/specs/framework-desenvolvimento-agentico.md`:** duas edições. (1) Segundo parágrafo da seção
  `### Registro de alterações` (linhas 66-71), substituído por: "O registro é um resumo conceitual e sintético da
  mudança: o que mudou no produto, as especificações alteradas e as pessoas humanas participantes, com o papel que
  exerceram. Todo registro identifica ao menos uma pessoa. Tamanho máximo, seções fixas e o que fica de fora são
  definidos na Especificação do Produto do projeto. É um resumo histórico: depois de escrito, o arquivo não é
  editado; o ciclo seguinte cria outro. Se o elemento não estiver previsto, o Fluxo não cria nem atualiza esse
  registro." (2) Passo 7.3 (linhas 644-645): o trecho "transformar o plano temporário em um registro curto,
  atualizar ou criar o índice, verificar o registro e o índice e só então excluir o Arquivo de Planejamento e os
  artefatos auxiliares" passa a ser "transformar o plano temporário em um registro conforme a regra da
  Especificação do Produto (sintético, conceitual, dentro do teto), atualizar ou criar o índice, conferir tamanho
  e conteúdo proibido antes de commitar, verificar o registro e o índice e só então excluir o Arquivo de
  Planejamento e os artefatos auxiliares". O primeiro parágrafo da seção (linhas 59-64) fica intacto; a redação
  do trecho novo é a mesma do passo 5 do prompt do `devflow`.
- **`harness-conf/agents/curador-produto.md` (item 5, linhas 340-342):** "...produzir o registro de alterações
  dentro da regra da Especificação do Produto (seções fixas, teto de linhas, sem conteúdo proibido), atualizar o
  índice no destino lido da Especificação do Produto e conferir tamanho e conteúdo do registro e do índice antes
  de commitar; verificar ambos antes de excluir."
- **`harness-conf/agents/devflow.md` (passo 5, linhas 607-616):** trocar "registro curto" por "registro conforme a regra
  da Especificação do Produto (sintético, conceitual, dentro do teto)" e acrescentar que a conferência de tamanho
  e conteúdo proibido acontece antes do commit.

Conferido contra D1, D2 e D3 (2026-12-16): o template carrega o teto como padrão declarado e personalizável, no
formato da linha 180, e a linha 81 da tabela declara o mesmo teto de `docs/README.md`; o Framework e os prompts
não citam número e remetem à Especificação do Produto do projeto; o texto espelhado já declara pessoa humana.

#### 6.1.8 Decisões do humano (2026-12-16)

- **D1, teto de linhas.** 50 linhas por arquivo. Fala do humano: "bota 50". Substitui os 40 propostos em toda a
  seção: 6.1.1, 6.1.2, 6.1.3, 6.1.5, 6.1.6 e espelho do template na 6.1.7.
- **D2, pessoas.** Só seres humanos na seção Pessoas; agentes e modelos ficam fora. Fala do humano: "sim" à
  pergunta "Fica assim, só seres humanos na seção Pessoas?".
- **Q3, linha final apontando o plano.** Fica no texto; validada junto com o diff antes do commit, sem pergunta
  própria.
- **Q4, linha da tabela e data de corte.** Confirmadas: tabela declara o teto e corte fica em 2026-12-16;
  validadas junto com o diff antes do commit, sem pergunta própria.
- **D3, decisão do `devflow` (resolve P2 e P5).** O template carrega o teto como padrão declarado e
  personalizável, e a linha 81 da tabela dele declara o mesmo teto; Framework e prompts seguem sem número.
  Aplicada na 6.1.7.

Validação humana pendente e bloqueadora: o Checkpoint V aprova os textos verbatim desta seção antes da
aplicação (ver 6.2); fora ele, nenhuma pergunta pendente ao humano.

### 6.2 Implementação (`eng-software`)

Plano de implementação da proposta da 6.1, no formato de tasks com critérios de aceitação, verificação,
dependências, arquivos prováveis e tamanho (S: 1-2 arquivos, M: 3-5, L: 5+). Duas validações humanas
bloqueiam o ciclo: os textos verbatim são aprovados antes de qualquer aplicação (Checkpoint V; as edições
em `harness-conf/` produzem efeito imediato na configuração viva do harness) e o diff completo é
confirmado antes de qualquer commit (Checkpoint B). Artefato de produção não cita identificadores deste
plano (números de task, decisões, seções): vale para o texto dos testes e dos prompts propostos aqui.

#### Separação de papéis

- `curador-produto` edita `docs/README.md` (Task 3) e commita só esse arquivo (commit 2 da Task 8);
  produz o registro da finalização sob a regra nova. Execução pontual na Construção, amparada pela D5.
  Não roda `pytest`: as verificações de teste da Task 3 e do registro da finalização ficam com o
  `eng-software`.
- `eng-software` edita e commita testes, Framework, template, prompts e os checkpoints deste plano
  (Tasks 1, 2, 4, 5, 6, 7 e 8; commits 1 e 3 a 7 da Task 8).
- `git push` só com confirmação explícita do humano: nenhuma task desta seção faz push.
- Unidade "texto novo em `docs/README.md` + testes que o protegem" (D4 reformulada): três commits, sem
  exceção de papel — (1) o `eng-software` comita `tests/docs/test_registro_alteracoes.py` com a asserção
  da linha da tabela tolerante às duas redações e o guard de vigência; (2) o `curador-produto` aplica o
  texto e comita só `docs/README.md`; (3) o `eng-software` comita a asserção restrita à redação nova.
  Cada commit deixa a suíte verde (testes por commit na Task 8).

#### Grafo de dependências e ordem

```
Task 1 (quatro testes no estado final, RED)     Task 2 (guard novo, red-green por fixtures)
        \                                          /
         Checkpoint A: RED confirmado, guard verde no worktree
                 |
         Checkpoint V (BLOQUEADOR): validação humana dos textos verbatim
                 |
         Tasks 3-7 (aplicar textos; cada task deixa o próprio teste verde)
                 |
         Checkpoint B (BLOQUEADOR): validação humana do diff antes do commit
                 |
         Task 8 (sete commits com dono e ordem; checkpoint do plano)
```

Checkpoint após as Tasks 1-2:

- [x] RED confirmado nos quatro testes alterados; guard com fixtures sintéticos verde no worktree.
- [x] Revisão do plano pelo `rev` concluída antes de entrar na Construção.

#### Checkpoint V: validação humana dos textos verbatim (bloqueador, antes das Tasks 3 a 7)

- [ ] O `devflow` apresenta na conversa os textos verbatim que as Tasks 3 a 7 aplicarão: seção e linha
  88 de `docs/README.md` (6.1.2 corrigida), seção do template e linha 81 da tabela (texto verbatim em
  6.1.7), parágrafo da seção `### Registro de alterações` e frase do passo 7.3 do Framework (Task 5),
  item 5 do prompt do `curador-produto` (Task 6) e passo 5 do prompt do `devflow` (Task 7).
- [ ] Nenhuma task que edita Diretrizes, Framework, template ou prompts roda sem o veredito humano.
  Motivo: o `AGENTS.md` do repo exige aprovação humana antes da aplicação de mudança de conteúdo em
  agentes ou workflows, e `harness-conf/` é link na configuração viva do harness (achado A1, P3).

#### Task 1: Atualizar quatro testes para as frases novas (RED de quatro)

**Description:** mudança de spec registrada no planejamento (único momento de alterar teste). A Task 1
edita quatro testes para o estado final e confirma o RED antes de qualquer aplicação:
- `test_spec_table_declares_change_record_element` (tests/docs/test_registro_alteracoes.py): asserção
  da linha da tabela restrita à redação nova ("Markdown de até 50 linhas por ciclo + índice").
- `test_documentation_rules_declare_change_record_section` (mesmo arquivo): além das seis frases
  atuais, exige as oito frases novas da 6.1.6 ("Pessoa é ser humano"; "agentes e modelos não são
  pessoas do registro"; "Até 50 linhas"; "`## Resumo`"; "`## Pessoas`"; "hashes de commit"; "evidências
  de teste"; "histórico de tarefas"). A forma final de cada frase é conferida contra a 6.1.2 corrigida
  pelo `curador-produto` (a redação do bullet de teto pode mudar levemente no diff da P1).
- `test_curador_produto_waits_for_caller_before_revalidation_or_deletion`
  (tests/agents/test_curador_produto.py): troca "produzir o registro de alterações e atualizar o
  índice" pela frase do item 5 novo ("produzir o registro de alterações dentro da regra da
  Especificação do Produto"); "destino lido da especificação do produto" e "finalização autorizada"
  permanecem.
- `test_finalization_authorization_handles_change_record_branches`
  (tests/agents/test_review_suites_gate.py): troca "transformar o plano temporário em um registro
  curto" pela redação nova ("registro conforme a regra da Especificação do Produto (sintético,
  conceitual, dentro do teto)"); as demais oito frases do passo permanecem.

**RED:** contra o estado atual (docs e prompts antigos), os quatro falham: a tabela restrita não casa a
linha antiga, as oito frases novas não existem e as duas frases de prompt não existem. O A4 contava
quatro testes no RED; este desenho os produz com a tabela restrita no momento do RED.

**Preparação para o commit 1 (D4):** confirmado o RED, com a versão final vigente no worktree, o
`eng-software` guarda duas cópias temporárias fora do repo e devolve a versão final ao worktree:
1. `cp tests/docs/test_registro_alteracoes.py /tmp/opencode/test_registro_alteracoes.final.py`.
2. Editar o arquivo para a versão de commit 1: asserção da linha da tabela tolerante às duas
   redações, proteção de frases com as seis antigas, guard da Task 2 intacto. Asserções que continuam
   válidas não mudam.
3. `cp tests/docs/test_registro_alteracoes.py /tmp/opencode/test_registro_alteracoes.commit1.py`.
4. `cp /tmp/opencode/test_registro_alteracoes.final.py tests/docs/test_registro_alteracoes.py`.

A versão final é a vigente no worktree do fim da Task 1 até o fim do ciclo; a regressão completa e o
Checkpoint B rodam com ela. A versão de commit 1 só entra na preparação do commit 1 (Task 8). As
cópias vivem fora do repo e são removidas após o commit 3.

**Acceptance criteria:**
- [ ] RED confirmado nos quatro testes, com o arquivo no estado final.
- [ ] Versão de commit 1 do arquivo preparada: asserção tolerante às duas redações e proteção com as
  seis frases antigas.
- [ ] Cópias da versão final e da versão de commit 1 guardadas fora do repo; a versão final segue
  vigente no worktree.
- [ ] Nenhum outro teste existente é alterado.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py
  tests/agents/test_curador_produto.py tests/agents/test_review_suites_gate.py -m unit`
  (vermelho nos quatro, com o arquivo de docs no estado final do RED).

**Dependencies:** nenhuma.

**Files likely touched:**
- `tests/docs/test_registro_alteracoes.py`
- `tests/agents/test_curador_produto.py`
- `tests/agents/test_review_suites_gate.py`

**Estimated scope:** S.

#### Task 2: Guard de vigência por tamanho e conteúdo nos registros

**Description:** estende `tests/docs/test_registro_alteracoes.py` (mesmo domínio; o arquivo já valida
artefatos de registro). Constantes de módulo: data de corte `date(2026, 12, 16)` (aprovação da regra,
comentário declara a vigência) e teto `50`. Função de validação que devolve uma mensagem por regra.
Cobertura:
- Registros reais de `docs/changes/` cujo nome casa `AAAA-MM-DD` com data posterior ou igual ao corte,
  coletados por glob em runtime (registros futuros entram sozinhos): máximo 50 linhas, contadas por
  `count("\n")` mais um quando o texto não termina em newline (a última linha física é contada; a base
  `wc -l` da 6.1.3 subconta arquivos sem newline final, motivo registrado no teste; ajustes do `qa` na
  6.3.2 e do A8); presença obrigatória de `## Resumo` e `## Pessoas`, sem as quais o registro falha
  (falso negativo corrigido pelo ajuste do `qa` na 6.3.2); nenhum cabeçalho de nível 2 fora de
  `## Resumo` e `## Pessoas`; nenhum padrão de nome de modelo (lista de regex com word boundary e
  case-insensitive: glm, qwen, claude, gpt, gemini, llama, sonnet, opus, haiku, deepseek, mistral; a
  lista não recebe nomes de harness deste produto, `opencode` e `copilot`, que aparecem legitimamente
  em registro conceitual, conforme a 6.3.2); nenhum hash hexadecimal isolado: token de 7 a 64
  caracteres com word boundary que contenha ao menos uma letra de `a` a `f` (um número puro como
  "2000000" não é hash), casado sem diferenciar maiúsculas de minúsculas, faixa ampliada pelo ajuste do
  `qa` na 6.3.2 para cobrir SHA-256; nenhum cabeçalho contendo "evidência", com o acento ignorado na
  comparação (o repo aceita ASCII, e "Evidencias" sem acento não escapa). Mensagem de falha aponta
  linha e trecho, para revisão humana rápida em falso positivo (6.3.2).
- Fixtures sintéticos em `tmp_path` com nome `AAAA-MM-DD-exemplo.md`, gravados com newline final para
  bater com a base `wc -l`, testam a lógica do guard com ciclo red-green: 51 linhas falha; 50 linhas
  passa; registro sem `## Resumo` falha (função de teste e fixture próprios, no estilo dos casos
  existentes); registro sem `## Pessoas` falha; `## Evidências` falha; `## Detalhes` falha; hash
  `a3f9c2e` falha; menção a modelo falha; registro limpo passa. Um fixture para cada caso do A8:
  número inteiro de oito dígitos sem letra (por exemplo "2000000") não é tratado como hash (passa);
  hash em maiúsculas (por exemplo `A3F9C2E`) falha; `## Evidencias` sem acento falha; registro de 51
  linhas sem newline final falha. Ordem TDD: testes sintéticos primeiro (RED sem a função), função
  depois (GREEN), então a checagem dos registros reais.
- O exemplo aprovado `2026-12-16-validacao-especificacoes-agents-global.md` (28 linhas) passa. Os
  registros de 2026-10-26 (42 linhas) e 2026-11-15 (71 linhas) ficam fora da coleta pela data de corte,
  como decidido.

**Acceptance criteria:**
- [ ] Testes sintéticos violadores falham antes da função existir e passam depois.
- [ ] Guard exige `## Resumo` e `## Pessoas` presentes, conta também a última linha sem newline final,
  exige letra de `a` a `f` no hash em 7 a 64 caracteres sem diferenciar maiúsculas e ignora o acento em
  "evidência", conforme os ajustes da 6.3.2 e do A8.
- [ ] Caso de registro sem `## Resumo` com função de teste e fixture próprios, no estilo dos casos
  existentes, falhando antes da função e passando depois.
- [ ] Registros reais vigentes verdes; nome e docstring autocontidos, sem identificador deste plano;
  marcador `unit` em todos os testes novos.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py -m unit`.

**Dependencies:** nenhuma (o guard não depende de `docs/README.md`).

**Files likely touched:**
- `tests/docs/test_registro_alteracoes.py`

**Estimated scope:** M (1 arquivo, cerca de 100 linhas novas).

#### Task 3: Texto novo da regra em `docs/README.md`

**Description:** o `curador-produto` aplica a linha 88 da tabela ("Markdown de até 50 linhas por ciclo +
índice") e substitui a seção `###### Registro de Alterações` (linhas 252-265) pelo texto da 6.1.2
corrigida, com até 120 colunas por linha. O diff deste arquivo é a peça central da validação humana
(P1). O commit deste arquivo acontece na Task 8 (commit 2, do `curador-produto`), depois do commit 1
do `eng-software`; a Task 3 só aplica o texto.

**Acceptance criteria:**
- [ ] `test_spec_table_declares_change_record_element` e
  `test_documentation_rules_declare_change_record_section` verdes na versão final do arquivo de testes:
  asserção restrita à redação nova e catorze frases (as seis antigas e as oito novas da 6.1.6, na forma
  conferida contra a 6.1.2 corrigida). Verificação rodada pelo `eng-software` (o `curador-produto` não
  roda `pytest`).
- [ ] Nenhuma linha acima de 120 colunas.

**Verification:**
- [ ] Testes: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py -m unit` no worktree, rodado
  pelo `eng-software` com a versão final do arquivo de testes; a árvore do commit 2 é verificada na
  Task 8.

**Dependencies:** Checkpoint V; Tasks 1 e 2. O commit do arquivo acontece na Task 8 (commit 2, só
`docs/README.md`).

**Files likely touched:**
- `docs/README.md`

**Estimated scope:** XS (1 arquivo; aplicação de texto pronto). Papel: `curador-produto` (D5).

#### Task 4: Espelho no template `doc-readme-template.md`

**Description:** aplica na seção `###### Registro de Alterações` (linhas 207-219) o texto verbatim da
6.1.7, com a D3 aplicada: bullet de destino com `docs/changes/` como recomendação e teto de 50 linhas
declarado como padrão personalizável do template ("Padrão personalizável deste template: ...", formato
já usado para o modelo de diagramas). Troca também a linha 81 da tabela de elementos pelo texto
verbatim da 6.1.7 ("Markdown de até 50 linhas por ciclo + índice", mesmo texto da linha 88 de
`docs/README.md`, decisão da P5). O índice do template (linha 27) não muda.

**Acceptance criteria:**
- [x] As sete frases de `test_doc_readme_template_declares_change_record_contract` verbatim no texto
  aplicado (conferidas na 8.2).
- [x] Teto de 50 linhas presente na seção como padrão personalizável e na linha 81; conferidos na
  leitura do diff (nenhum teste protege essas literais no template neste ciclo).
- [x] `test_default_artifacts_contains_key_elements` verde; agnosticismo verde (sem "devflow", sem
  termos de roteamento); nenhuma linha acima de 120 colunas.

**Verification:**
- [x] Testes: `.venv/bin/pytest tests/scaffold/test_mapa_produto.py
  tests/agents/test_agnosticismo_agentes.py tests/agents/test_executores_instrucoes.py
  tests/agents/test_line_width.py -m unit`.

**Dependencies:** Checkpoint V; texto verbatim em 6.1.7.

**Files likely touched:**
- `harness-conf/templates/doc-readme-template.md`

**Estimated scope:** S. Papel: `eng-software`.

#### Task 5: Espelho no Framework

**Description:** aplica duas edições verbatim no Framework:
1. Segundo parágrafo da seção `### Registro de alterações` (linhas 66-71), substituído por: "O registro
   é um resumo conceitual e sintético da mudança: o que mudou no produto, as especificações alteradas e
   as pessoas humanas participantes, com o papel que exerceram. Todo registro identifica ao menos uma
   pessoa. Tamanho máximo, seções fixas e o que fica de fora são definidos na Especificação do Produto
   do projeto. É um resumo histórico: depois de escrito, o arquivo não é editado; o ciclo seguinte cria
   outro. Se o elemento não estiver previsto, o Fluxo não cria nem atualiza esse registro." O primeiro
   parágrafo (linhas 59-64) fica intacto.
2. Passo 7.3 (linhas 644-645): o trecho "transformar o plano temporário em um registro curto, atualizar
   ou criar o índice, verificar o registro e o índice e só então excluir o Arquivo de Planejamento e os
   artefatos auxiliares" passa a ser "transformar o plano temporário em um registro conforme a regra da
   Especificação do Produto (sintético, conceitual, dentro do teto), atualizar ou criar o índice,
   conferir tamanho e conteúdo proibido antes de commitar, verificar o registro e o índice e só então
   excluir o Arquivo de Planejamento e os artefatos auxiliares". Mesma redação do passo 5 do prompt do
   `devflow` (Task 7).

**Acceptance criteria:**
- [x] `test_framework_defines_change_record_before_plan_deletion` verde sem alteração do teste.
- [x] Asserções de ordem conferidas e preservadas pela redação nova: os quatro marcadores ("transformar
  o plano temporário", "atualizar ou criar o índice", "verificar o registro e o índice", "excluir o
  arquivo de planejamento") permanecem, nesta ordem, na seção de finalização, assim como "autorização
  de finalização" e "sem pedido separado".
- [x] O texto novo não cita `docs/changes/` nem "não reproduz o conteúdo operacional do ciclo";
  nenhuma linha acima de 120 colunas.

**Verification:**
- [x] Testes: `.venv/bin/pytest tests/agents/test_devflow.py -m unit`.

**Dependencies:** Checkpoint V; texto da 6.1.7.

**Files likely touched:**
- `docs/specs/framework-desenvolvimento-agentico.md`

**Estimated scope:** XS. Papel: `eng-software`.

#### Task 6: Prompt do `curador-produto`

**Description:** substitui o item 5 da seção de finalização (linhas 340-342) pelo texto verbatim:

```markdown
5. Na finalização autorizada, por solicitação de quem o acionou, produzir o
   registro de alterações dentro da regra da Especificação do Produto (seções
   fixas, teto de linhas, sem conteúdo proibido), atualizar o índice no
   destino lido da Especificação do Produto e conferir tamanho e conteúdo do
   registro e do índice antes de commitar; verificar ambos antes de excluir.
```

O prompt não pode citar `devflow` nem os caminhos proibidos pelo agnosticismo (conferido no texto
acima).

**Acceptance criteria:**
- [x] `test_curador_produto_waits_for_caller_before_revalidation_or_deletion` verde (com o teste da
  Task 1).
- [x] `test_agentes_operacionais_sao_agnosticos_e_devolvem_ao_caller` verde; nenhuma linha acima de
  120 colunas.

**Verification:**
- [x] Testes: `.venv/bin/pytest tests/agents/test_curador_produto.py
  tests/agents/test_agnosticismo_agentes.py tests/agents/test_line_width.py -m unit`.

**Dependencies:** Checkpoint V; Task 1.

**Files likely touched:**
- `harness-conf/agents/curador-produto.md`

**Estimated scope:** XS. Papel: `eng-software`.

#### Task 7: Prompt do `devflow`

**Description:** substitui o passo 5 da finalização (linhas 607-616) pelo texto verbatim:

```markdown
5. Quando o curador retornar OK, informe ao humano que o Fluxo está pronto
   para finalização e pergunte: **"Autorizar finalização?"**. Se o Registro
   de Alterações estiver previsto na Especificação do Produto, a autorização
   já inclui transformar o plano temporário em um registro conforme a regra
   da Especificação do Produto (sintético, conceitual, dentro do teto),
   atualizar ou criar o índice, conferir tamanho e conteúdo proibido antes de
   commitar, verificar o registro e o índice e só então excluir o Arquivo de
   Planejamento e os artefatos auxiliares. Se o registro não estiver
   previsto, o Fluxo não o cria nem atualiza, e a autorização cobre apenas a
   exclusão ordenada do plano e dos artefatos auxiliares. Após a autorização,
   o curador executa as ações aplicáveis na ordem indicada. Sem autorização
   de finalização, o plano e os artefatos auxiliares permanecem preservados.
```

Mesma redação da frase do passo 7.3 do Framework (Task 5). As demais frases do passo permanecem
verbatim.

**Acceptance criteria:**
- [x] `test_finalization_authorization_handles_change_record_branches` verde (com o teste da Task 1).
- [x] As outras frases protegidas do passo não mudam; nenhuma linha acima de 120 colunas.

**Verification:**
- [x] Testes: `.venv/bin/pytest tests/agents/test_review_suites_gate.py
  tests/agents/test_line_width.py -m unit`.

**Dependencies:** Checkpoint V; Task 1.

**Files likely touched:**
- `harness-conf/agents/devflow.md`

**Estimated scope:** XS. Papel: `eng-software`.

#### Checkpoint B: validação humana antes do commit (bloqueador)

- [x] Suíte relacionada verde com todos os textos aplicados (Tasks 3 a 7), rodada pelo `eng-software`
  com a versão final do arquivo de testes de docs vigente no worktree.
- [x] O `devflow` apresenta ao humano o diff completo de especificação: `docs/README.md`, Framework,
  template e os dois prompts, incluindo o teto de 50 linhas no template como padrão personalizável
  (D3). Nenhum commit antes do veredito humano.

#### Task 8: Regressão completa, sete commits e checkpoint do plano

**Description:** depois do Checkpoint B, sete commits atômicos. Evidência de commit verde (decisão da
D4, nota de 2026-12-17 sobre o B2): regressão completa pela `.venv` do checkout (`-m all`;
`-m agent_eval` no ambiente com Docker e o llama-server do Qwen; sem skip silencioso) na árvore de
cada commit, antes dele; sete execuções. A lista "Testes antes" de cada commit é o cheque rápido
relacionado que roda primeiro, para feedback imediato; a evidência prometida é a regressão completa.
Preparação da árvore de cada commit: os arquivos dos commits seguintes voltam temporariamente ao HEAD
com `git stash push` por caminhos explícitos e voltam ao worktree com `git stash pop` após o commit.
Stage sempre por caminho explícito, nunca `git add -A` nem `git add .`; o plano de outra sessão
(`plan/seguranca-links-threat-model.md`) não é editado e não entra em stash. Estado do arquivo de
testes de docs: a versão final é a vigente no worktree desde o fim da Task 1, e a regressão completa e
o Checkpoint B rodam com ela; a versão de commit 1, guardada em `/tmp/opencode/` pela Task 1, só entra
na preparação do commit 1. Ordem e dono (D4 reformulada):
1. **Commit 1 (`eng-software`):** `tests/docs/test_registro_alteracoes.py` na versão de commit 1
   (asserção da tabela tolerante às duas redações, proteção com as seis frases antigas, guard de
   vigência). Preparação: `cp /tmp/opencode/test_registro_alteracoes.commit1.py
   tests/docs/test_registro_alteracoes.py` e `git stash push` por caminhos explícitos de
   `docs/README.md`, do Framework, do template, dos dois prompts e deste plano. Testes antes:
   `.venv/bin/pytest tests/docs/test_registro_alteracoes.py -m unit` na árvore do commit; depois a
   regressão completa na mesma árvore. Stage e commit por caminho explícito. Se o commit falhar (por
   exemplo, hook rejeita): o arquivo permanece na versão de commit 1, a falha é diagnosticada e o
   commit repetido; a versão final só volta ao worktree depois do commit 1 bem-sucedido. Devolução
   antes do commit 2: `git stash pop` devolve os caminhos e
   `cp /tmp/opencode/test_registro_alteracoes.final.py tests/docs/test_registro_alteracoes.py`
   devolve a versão final.
2. **Commit 2 (`curador-produto`):** só `docs/README.md` (Task 3). Testes antes, rodados pelo
   `eng-software` (o `curador-produto` não roda `pytest`), com a versão final do arquivo de testes:
   `.venv/bin/pytest tests/docs/test_registro_alteracoes.py
   tests/agents/test_workflow_consistency.py -m unit`; depois a regressão completa na árvore do
   commit. A asserção restrita casa a tabela nova, e a versão tolerante do commit 1 fica provada por
   subconjunto: ela aceita a tabela nova e as seis frases antigas estão no texto novo. Stage e commit
   do README pelo `curador-produto`, conforme a regra 1 dele.
3. **Commit 3 (`eng-software`):** a versão final do arquivo de testes (asserção restrita à redação
   nova e as oito frases novas, catorze no total), já vigente no worktree. Testes antes:
   `.venv/bin/pytest tests/docs/test_registro_alteracoes.py -m unit` contra o texto novo; depois a
   regressão completa na árvore do commit. Depois do commit, remover as duas cópias de
   `/tmp/opencode/` e conferir que nenhum estado temporário sobrou (`git status` sem arquivo alheio).
4. **Commit 4 (`eng-software`, Framework):** as duas edições da Task 5. Testes antes:
   `.venv/bin/pytest tests/agents/test_devflow.py tests/agents/test_framework_anchors.py
   tests/agents/test_validacao_especificacao_framework.py
   tests/agents/test_question_orchestration_adoption.py
   tests/agents/test_workflow_consistency.py -m unit`; depois a regressão completa na árvore do
   commit.
5. **Commit 5 (`eng-software`, template):** seção e linha 81 da Task 4. Testes antes:
   `.venv/bin/pytest tests/scaffold/test_mapa_produto.py tests/agents/test_agnosticismo_agentes.py
   tests/agents/test_executores_instrucoes.py tests/agents/test_line_width.py
   tests/agents/test_curador_produto.py -m unit` (`test_curador_produto.py` lê o template); depois a
   regressão completa na árvore do commit.
6. **Commit 6 (`eng-software`, prompts com os testes dos prompts):** os dois prompts (Tasks 6 e 7) e
   `tests/agents/test_curador_produto.py` com `tests/agents/test_review_suites_gate.py`. Testes
   antes: `.venv/bin/pytest tests/agents/test_curador_produto.py
   tests/agents/test_review_suites_gate.py tests/agents/test_agnosticismo_agentes.py
   tests/agents/test_executores_instrucoes.py tests/agents/test_line_width.py
   tests/agents/test_validacao_especificacao_prompts.py tests/agents/test_devflow.py
   tests/scaffold/test_mapa_produto.py tests/agents/test_workflow_consistency.py -m unit` (os quatro
   últimos leem os prompts alterados); depois a regressão completa na árvore do commit.
7. **Commit 7 (`eng-software`, `chore(plano)`):** checkpoint do plano. Último commit: nenhum stash
   necessário; a árvore é o worktree final. Testes antes: regressão completa na árvore, antes do
   commit; a árvore deste commit é igual à do worktree final.

Nenhum push.

**Acceptance criteria:**
- [ ] Regressão completa verde na árvore de cada um dos sete commits, antes dele (`-m all`; e
  `-m agent_eval` com Docker e o llama-server disponíveis), conforme a D4 e a nota de 2026-12-17;
  sete execuções.
- [ ] Versão final do arquivo de testes de docs vigente no worktree até o commit 3; versão de commit 1
  usada só na preparação do commit 1; nenhuma cópia temporária sobra após o commit 3.
- [ ] `test_line_width` verde; edições em `docs/` também dentro de 120 colunas.
- [ ] Sete commits atômicos com Conventional Commits em PT-BR; stage só por caminho explícito; só
  arquivos reportados; push não executado.

**Verification:**
- [ ] Testes: `.venv/bin/pytest -m all` (e `-m agent_eval` com pré-requisitos disponíveis) na árvore
  de cada commit, antes dele; as listas "Testes antes" são o cheque rápido que roda primeiro em cada
  commit; a evidência prometida é a regressão completa.
- [ ] Git: `git log --oneline` e `git status` conferidos; worktree limpo após os commits, sem estado
  temporário.

**Dependencies:** Tasks 3 a 7 e Checkpoints V e B.

**Files likely touched:**
- `plan/registro-alteracoes-criterios-objetivos.md` (checkpoints da construção)

**Estimated scope:** S. Papel: `eng-software` (checkpoints); dono e ordem dos commits conforme D4
reformulada.

#### Sincronização Workflow e agentes

Alteração no Framework exige listar os agentes a atualizar (regra do `AGENTS.md` do repo). Lista
conferida por busca em `harness-conf/`: `curador-produto` (item 5 da finalização, Task 6) e `devflow`
(passo 5 da finalização, Task 7). `smart-planner-v2.md` (linha 64) cita o Registro de Alterações apenas
para proibir que o smart-planner o exija; não cita critérios e fica sem alteração. Nenhum outro prompt
cita o registro. Guardas que protegem a sincronização: `test_workflow_consistency.py` (sem agente
fantasma, skill inexistente ou permission órfã), `test_agnosticismo_agentes.py` e
`test_executores_instrucoes.py`. A lista dos agentes a atualizar vai ao humano antes da aplicação,
junto com os textos verbatim apresentados no Checkpoint V; o Checkpoint B confirma o diff das edições
aplicadas.

#### Consequência para a finalização deste ciclo

O registro produzido na finalização é o primeiro sob vigência plena do guard: nome com data posterior
ou igual ao corte, até 50 linhas, seções `## Resumo` e `## Pessoas`, sem conteúdo proibido. Critério de
aceite da Finalização: o guard passa sobre o registro novo, executado pelo `eng-software` (o
`curador-produto` não roda `pytest`), e o `curador-produto` confere tamanho e conteúdo antes de
commitar, conforme o prompt atualizado na Task 6.

#### Riscos e o que fica fora

Riscos:
- Edição em `harness-conf/` entra na configuração viva do harness antes de qualquer aprovação:
  efeito em prompts de uso imediato. Mitigação: Checkpoint V valida os textos verbatim antes das
  Tasks 3 a 7 aplicarem (A1, P3).
- Troca temporária do arquivo de testes de docs na preparação do commit 1: risco de devolver ao
  worktree a versão errada (asserção ou frases). Mitigação: duas cópias nomeadas fora do repo, feitas
  no fim da Task 1; a devolução usa a cópia final; o commit 3 só entra com o teste restrito verde na
  árvore; cópias removidas após o commit 3.
- Stage ou stash com arquivo alheio (há em `plan/` um plano de outra sessão): commit sujo ou estado
  temporário perdido. Mitigação: nunca `git add -A` nem `git add .`; stage e stash só por caminhos
  explícitos; o plano alheio não é editado nem entra em stash; `git status` conferido antes de cada
  commit.
- Falso positivo do guard (hash ou marca de modelo em texto conceitual): registro futuro travado
  indevidamente. Mitigação: word boundary, exigência de letra de `a` a `f` e lista explícita de
  padrões; ajuste só como mudança de spec no planejamento.
- Registro com data retroativa no nome escapa à vigência: registro longo fora do guard. Mitigação:
  vigência por data é a decisão aprovada; a alternativa de lista de legados foi descartada na 6.1.5.
- Linha acima de 120 colunas em prompt ou template: `test_line_width` vermelho. Mitigação: wrap na
  escrita; teste roda nas Tasks 4, 6, 7 e 8.

Fora do escopo: os dois registros antigos (42 e 71 linhas) não são tocados; nenhum lint de estilo além
do guard (sem humanizer-br, sem checagem de tom); teto para os demais tipos de especificação; lacunas
conhecidas das Diretrizes (referências quebradas, threat model, orçamento de tempo); guard automatizado
para o índice de `docs/changes/` (a conferência segue manual pelo curador na finalização).

### 6.3 Testes (`qa`)

Plano de testes do ciclo. O desenho de teste é o das Tasks 1 e 2 da 6.2; esta seção organiza a
cobertura por critério, registra o desenho aceito do guard, fixa o que a fase de Testes executa, o
roteiro manual e a pirâmide resultante.

#### 6.3.1 Cobertura da regra por critério

Cada critério da regra nova (6.1.2 e 6.1.3) e o que o verifica. Três formas: teste automatizado
(guard ou teste de frase), roteiro manual da fase de Testes (6.3.4) e conferência do
`curador-produto` na finalização (prompt atualizado na Task 6).

- **Teto de 50 linhas no arquivo inteiro:** guard (Task 2) sobre os registros vigentes, com fixtures
  sintéticos de 50 e 51 linhas; e teste de frase (Task 1: "Até 50 linhas" entre as oito frases
  acrescentadas a `test_documentation_rules_declare_change_record_section`) sobre o texto da regra.
- **Cada linha do registro dentro de 120 colunas:** sem automação neste ciclo: o guard não mede
  largura e `test_line_width` cobre `harness-conf/`, não `docs/`; guard de largura é extensão do
  item 4 do escopo e só entra com pedido do humano (lacuna B5 da 2ª rodada). A verificação fica no
  roteiro manual (6.3.4, item 4); o registro de 2026-12-16 já cumpre (linha mais longa com 78
  colunas).
- **Seções fixas, só `## Resumo` e `## Pessoas` em nível 2:** guard (Task 2): cabeçalho de nível 2
  fora delas falha e a presença das duas é exigida (desenho na 6.3.2). Texto da regra protegido por
  frase (Task 1: "`## Resumo`" e "`## Pessoas`").
- **Proibido: agentes e modelos usados:** guard (Task 2): lista de padrões com word boundary e
  case-insensitive; nome de modelo fora da lista fica para o curador (lista não exaustiva por
  desenho; ver 6.3.2). Texto da regra protegido por frase (Task 1: "agentes e modelos não são
  pessoas do registro").
- **Proibido: hashes de commit:** guard (Task 2): padrão hexadecimal isolado (desenho na 6.3.2).
  Texto da regra protegido por frase (Task 1: "hashes de commit").
- **Proibido: evidências de teste:** guard (Task 2): cabeçalho contendo "evidência", em qualquer
  nível, sem diferenciar acento. Texto da regra protegido por frase (Task 1: "evidências de
  teste"). Contagens de teste soltas em prosa ficam para o curador: regex de contagem teria falso
  positivo alto em texto conceitual legítimo.
- **Proibido: histórico de tarefas e decisões operacionais:** guard (Task 2): seção de tarefa é
  cabeçalho fora das seções fixas e falha. Texto da regra protegido por frase (Task 1: "histórico
  de tarefas"). Lista de tarefas sem cabeçalho fica para o curador.
- **Proibido: caminhos de arquivos de código:** sem automação e sem frase protegida no teste de
  frase (a lista de oito frases não a inclui). Regex de caminho colidiria com os links legítimos
  de especificação, que a regra exige no Resumo (`docs/README.md`, `docs/specs/...`): falso
  positivo garantido. Fica para o curador.
- **Pessoa é ser humano (texto da regra):** teste de frase (Task 1: "Pessoa é ser humano").
- **Pessoa é ser humano (aplicação no registro):** sem automação: regex não distingue nome humano
  de agente com confiança. Fica para o curador na finalização e para a validação humana do diff.
- **Linha "Encerrado em AAAA-MM-DD.":** sem automação por custo-benefício: regex trivial, mas de
  baixa guarda (o formato é fixo pela regra e o guard de estrutura já protege o arquivo). Fica
  para o curador e para a validação humana.
- **Título curto, estilo sintético, um conceito por parágrafo:** sem automação: julgamento de
  escrita, e lint de tom está fora do escopo autorizado (decisão registrada na seção 1: sem
  `humanizer-br`). Fica para o curador e para a validação humana.
- **Linha final apontando o plano no histórico do git:** sem automação: frase varia e regex seria
  frágil. Validação humana do diff cobre (Q3, já prevista na 5.1).
- **Formato da entrada no índice `docs/changes/README.md`:** sem automação neste ciclo: guard de
  índice ficou fora do escopo autorizado (registrado na 6.2, "Riscos e o que fica fora"; o A7 da
  revisão confirma o desenho). A conferência segue manual, pelo curador, na finalização, como a
  própria regra exige ("verifica ambos").
- **Vigência por data de corte:** guard (Task 2): coleta por glob com parse da data do nome.
  Registros de 2026-10-26 e 2026-11-15 fora da coleta, como decidido.
- **Registros antigos preservados:** guard (Task 2, exclusão por data) + roteiro manual (6.3.4,
  item 2: nenhum registro antigo alterado).

As oito frases da regra ("Pessoa é ser humano", "agentes e modelos não são pessoas do registro",
"Até 50 linhas", "`## Resumo`", "`## Pessoas`", "hashes de commit", "evidências de teste" e
"histórico de tarefas") entram na Task 1, em `test_documentation_rules_declare_change_record_section`
(achado A4 da revisão do plano): sem isso, uma edição futura poderia remover o teto ou a lista de
proibidos de `docs/README.md` com a suíte verde.

#### 6.3.2 Desenho do guard (6.2, Task 2) e riscos residuais

Os ajustes da primeira revisão desta seção foram adotados na Task 2: exigência de presença de
`## Resumo` e `## Pessoas` e faixa de hash ampliada para `{7,64}`. A contagem evoluiu com o
achado A8 da revisão do plano. O desenho final do guard, registrado como aceito, com um fixture
sintético por caso:

- **Contagem de linhas:** conta também a última linha sem newline final. Motivo: um arquivo de 51
  linhas sem newline final não pode passar por ter 50 `count("\n")` (falso negativo do A8,
  variante `d`). Caso coberto por fixture próprio (51 linhas sem newline final falha).
- **Hash hexadecimal:** `\b[0-9a-f]{7,64}\b` exige ao menos uma letra de `a` a `f` no token, para
  não tratar número inteiro longo como hash (`2000000` passa; variante `a` do A8). O casamento
  não diferencia maiúsculas de minúsculas: hash em maiúsculas também falha (variante `b`). Casos
  cobertos por fixtures próprios.
- **Cabeçalho de evidência:** padrão ignora acento: "Evidencias" sem acento também falha
  (variante `c` do A8; o repo aceita ASCII). Caso coberto por fixture próprio.
- **Presença de `## Resumo` e `## Pessoas`:** exigida pelo guard; registro sem `## Pessoas` falha
  (falso negativo estrutural corrigido na primeira revisão: sem a seção, não há linha de pessoa) e
  registro sem `## Resumo`, com `## Pessoas`, também falha (lacuna B6 da 2ª rodada): os dois casos
  cobertos por fixtures próprios, no estilo dos demais.

Riscos avaliados sem ajuste:

- **Lista de padrões de modelo.** Word boundary e case-insensitive corretos. Falso positivo é
  improvável neste domínio: o registro, por regra, fala de especificação, não de modelo. Palavra
  curta legítima em outro sentido (`opus` em inglês) travaria o registro com falha visível, linha
  apontada, e revisão humana resolve: custo aceitável. Restrição de evolução: a lista não deve
  receber nomes de harness deste produto (`opencode`, `copilot`), que aparecem legitimamente em
  registro conceitual. Falso negativo de nomes fora da lista (`grok`, `codex`, `kimi`) é coberto
  pela regra textual e pela conferência do curador: lista enxuta é decisão correta.
- **Hash hexadecimal.** Datas `AAAA-MM-DD` não casam: o hífen quebra o token, e cada segmento tem
  menos de 7 caracteres. Data compacta (`20261216`) deixa de casar com a exigência de letra de
  `a` a `f` no token. Falso positivo restante é palavra de 7 a 64 caracteres só com dígitos e
  letras de `a` a `f` (ex.: "defaced"): rara em registro conceitual, e a mensagem de falha
  aponta linha e trecho, para revisão humana rápida.
- **Data de corte lida do nome.** Parse do trecho `AAAA-MM-DD` do nome com `date.fromisoformat`;
  nome sem data válida (ex.: o `README.md` do índice) fica fora da vigência, desejado. Registro
  com data retroativa no nome escaparia: risco já registrado na 6.2, decisão aprovada, sem ajuste.

Ajuste de desenho de 2026-12-18 (`eng-software`, achado do `devflow` na conferência do diff, antes do
Checkpoint B): o detector de hash exigia só uma letra de `a` a `f` no token e acusava como hash palavra
portuguesa de 7 letras formada só por a, b, c, d, e, f ("acabada", "faceada", "cabeada"), inclusive em
maiúsculas: falso positivo confirmado, e um registro conceitual legítimo com uma dessas palavras falharia.
O detector passa a exigir no token ao menos um dígito E ao menos uma letra de `a` a `f`, mantida a regra
do produto (nenhum hash de commit no registro): número inteiro longo segue passando (não tem letra) e a
palavra comum deixa de casar (não tem dígito); hash real sem nenhum dígito é raríssimo (cerca de 0,1%
para 7 caracteres). Fixtures novos: "acabada" em registro limpo passa e hash de 40 caracteres com dígito
falha; o caso hash de 7 caracteres com dígito segue provado pelos fixtures existentes (`a3f9c2e` e
`A3F9C2E`). O risco residual do bullet "Hash hexadecimal" acima ("defaced") deixa de valer: palavra sem
dígito não casa mais. Os dois bullets de hash desta seção e o texto da Task 2 (6.2) mantêm a redação
anterior como registro histórico do desenho original, superado por esta nota; a contagem de fixtures da
6.3.5 (14 `unit` novos) passa a 16 e cabe ao `qa` atualizar.

#### 6.3.3 O que a fase de Testes executa

Dois níveis do Framework:

- **Testes da aplicação.** O agregador, pelo comando `python3 testes-produto`, chama as suítes
  definidas na especificação de Testes de Validação de Produto (`docs/specs/testes/
  testes-validacao-produto.md`), incluindo a suíte pytest completa do ambiente corrente (`-m all`,
  executável da `.venv`), ruff, shellcheck, PSScriptAnalyzer, cobertura e Concordion. Para
  relatório detalhado do escopo, os arquivos pytest relacionados ao ciclo:

  ```text
  .venv/bin/pytest tests/docs/test_registro_alteracoes.py \
    tests/agents/test_curador_produto.py tests/agents/test_review_suites_gate.py \
    tests/scaffold/test_mapa_produto.py tests/agents/test_devflow.py \
    tests/agents/test_agnosticismo_agentes.py tests/agents/test_executores_instrucoes.py \
    tests/agents/test_line_width.py tests/agents/test_workflow_consistency.py -m all
  ```

- **Suíte meta de `testes-produto/tests/`: não executa neste ciclo.** Decisão: nenhum script sob
  `testes-produto/` muda (as tasks tocam `docs/`, `harness-conf/`, `tests/` e `plan/`); a regra
  do repo determina que a suíte meta roda somente quando esses scripts mudam.

A lista de arquivos pytest não muda com os ajustes da revisão do plano: as oito frases da regra
entram em teste existente (Task 1), e o passo 7.3 do Framework e a linha 81 da tabela do template
não têm teste novo (conferência no roteiro manual, 6.3.4, item 1).

A regressão completa da Task 8 (construção) já cobre `-m all` com `-m agent_eval` onde houver
Docker e o llama-server do Qwen, sem skip silencioso; o agregador a abrange novamente na fase de
Testes.

#### 6.3.4 Roteiro manual da fase de Testes

Itens verificáveis, um resultado objetivo cada:

1. **Cinco diffs validados pelo humano antes do commit** (`docs/README.md`, Framework, template,
   prompt do `curador-produto`, prompt do `devflow`): para cada commit que toca esses arquivos,
   `git show` conferido contra o diff aprovado na conversa e data do commit posterior à validação
   registrada no plano. No Framework, conferir também o passo 7.3 (frase trocada junto com o
   parágrafo da seção; achado A3). No template, conferir também a linha 81 da tabela de elementos
   (teto declarado; P5). Os trechos de Framework e prompts foram validados pelo humano antes da
   aplicação (P3); o Checkpoint B confirmou o diff antes do commit.
2. **Guard verde sobre os registros reais:** comando do bloco da 6.3.3 verde no arquivo
   `tests/docs/test_registro_alteracoes.py`; o registro de 2026-12-16 (28 linhas) aprovado dentro
   da vigência; os de 2026-10-26 e 2026-11-15 fora da vigência e sem diff (não editados).
3. **Bootstrap com o template espelhado:** `./scripts/bootstrap_repo/configurar-repo.sh --yes`
   com saída 0; depois `diff ~/.config/opencode/templates/doc-readme-template.md
   ~/.copilot/templates/doc-readme-template.md` vazio (destino OpenCode é symlink ao repo; a
   cópia Copilot é sincronizada pelo bootstrap).
4. **Largura de linha:** nenhuma linha Markdown nova acima de 120 colunas nos arquivos tocados e
   nenhuma linha dos registros em `docs/changes/` dentro da vigência acima do mesmo teto (critério
   da regra sem verificação automatizada neste ciclo; guard de largura é extensão do item 4 do
   escopo, só com pedido do humano; registro de 2026-12-16 já cumpre, linha mais longa com 78
   colunas). `test_line_width` cobre `harness-conf/` e não cobre `docs/` (registrado na 8.2): as
   linhas novas de `docs/README.md` e do Framework e as dos registros vigentes são conferidas
   aqui, por filtro de largura sobre o diff dos commits e sobre os arquivos vigentes.
5. **Superfície de alteração:** `git status` limpo no fim e arquivos dos commits do ciclo iguais
   à lista da 6.2 (Tasks 1 a 8): `docs/README.md`, Framework, template, dois prompts, três
   arquivos de teste e o checkpoint do plano. A unidade da regra entra por três commits (D4
   reformulada): asserção tolerante na linha da tabela com o guard; `docs/README.md` com o texto
   novo; asserção restrita à redação nova, cada commit com a suíte verde.

#### 6.3.5 Pirâmide de testes

Método: contagem por AST das funções `test_*` por marker (na função e via `pytestmark` de
módulo), com conferência possível por `--collect-only` na execução. Baseline medida em
2026-12-16, antes da construção.

- **Testes novos: todos `unit`.** Task 1 não cria teste (atualiza 3 existentes com as trocas de
  frase e acrescenta as oito frases a um quarto, mudança de spec registrada na 6.2). Task 2 cria
  14 `unit`, um por caso do desenho aceito na 6.3.2: 13 fixtures sintéticos (os 8 casos originais
  de teto, seções, evidência, detalhes, hash, modelo e registro limpo, mais os 4 do A8: número
  longo passa, hash em maiúsculas falha, "Evidencias" sem acento falha e 51 linhas sem newline
  final falha, mais 1 do B6 da 2ª rodada: registro sem `## Resumo`, com `## Pessoas`, falha)
  + 1 verificação dos registros vigentes.
- **Repositório após a construção (estimado):** 1126 `unit` (88.9%), 112 `integration` (8.8%),
  29 `agent_eval` (2.3%), total 1267. Baseline atual: 1112 `unit` (88.7%), 112 `integration`
  (8.9%), 29 `agent_eval` (2.3%), total 1253. Faixas aceitas: `unit` >= 70%, `integration`
  <= 25%, E2E <= 15%. Dentro das faixas, com folga.
- **Escopo (9 arquivos de teste relacionados ao ciclo):** 208 testes após a construção (194 na
  baseline + 14 novos), 100% `unit`. Dentro das faixas (`unit` >= 70%; `integration` 0%; E2E 0%).

Na leitura da pirâmide, `agent_eval` conta como E2E.

## 7. Revisão do Plano

Revisão integrativa do `rev` em instância independente dos executores (`glm-5.4`, esforço `high`, 2026-12-16).
Insumos comparados: seções 1 e 5.2 (falas e decisões do humano), proposta da regra (6.1), plano de
implementação (6.2), plano de testes (6.3) e o estado do repo. Severidade usada: **Bloqueante** exige correção
do plano ou decisão humana antes de a Construção prosseguir nos pontos afetados; **Média** é inconsistência a
corrigir no plano antes da task correspondente, sem decisão humana nova; **Baixa** é ajuste de texto ou risco
residual.

### Achados

**Bloqueantes**

1. **A1 · Desvio · Bloqueante** — validação humana depois da aplicação em agente e workflow.
   - Onde: `AGENTS.md`, linhas 143-144; plano, seção 1 ("Regra obrigatória deste ciclo"), 6.2 (introdução,
     grafo, Tasks 5, 6 e 7) e Checkpoint B.
   - O que está errado: o `AGENTS.md` exige aprovação humana "antes da aplicação" de mudança de conteúdo em
     agentes ou workflows. O plano aplica o parágrafo do Framework, o item 5 do `curador-produto` e o passo 5
     do `devflow` (Tasks 5 a 7) e só apresenta o diff no Checkpoint B, antes do commit. Como `harness-conf/`
     é link na configuração viva do harness (`AGENTS.md`, linhas 31-37), a edição produz efeito antes da
     aprovação. O plano também não traz o texto verbatim desses dois prompts: o item 5 do curador aparece com
     reticências iniciais e o passo 5 do devflow como troca de frase mais um "acrescentar que", sem a frase.
   - Ação: validar com o humano o texto verbatim dos três trechos antes de as Tasks 5 a 7 aplicarem; o
     Checkpoint B passa a confirmar o diff. Alternativa: dispensa explícita do humano (P3 em 5.1).
   - Responsável: `devflow`.
2. **A2 · Inconsistência · Bloqueante** — a D4 é inexequível sob as regras de commit dos agentes.
   - Onde: seção 5.2 (D4), 6.2 ("Separação de papéis", Tasks 3 e 8); `harness-conf/agents/curador-produto.md`,
     linhas 11 e 55-64; `harness-conf/agents/eng-software.md`, linhas 104-110 e 116.
   - O que está errado: a D4 manda o `curador-produto` commitar `tests/docs/test_registro_alteracoes.py`,
     arquivo de código editado pelo `eng-software`. A regra inviolável 1 do curador manda fazer stage só dos
     caminhos que ele editou e diz "Nunca commite código". O eng não resolve: não commita sem testes verdes e
     não commita especificação editada pelo curador. Com a unidade indivisível, nenhum dos dois agentes tem
     caminho conforme. A permissão de bash do curador até permite o comando; a regra do prompt é que proíbe.
   - Ação: aplicar em D4, nas Tasks 3 e 8, a escolha do humano sobre o dono do commit (P4 em 5.1).
   - Responsável: `devflow`.

**Médias**

3. **A3 · Lacuna · Média** — a segunda ocorrência de "registro curto" no Framework fica sem tratamento.
   - Onde: `docs/specs/framework-desenvolvimento-agentico.md`, linhas 644-645 (passo 7.3); plano, 6.1.7 (bullet
     do Framework), Task 5 e "Sincronização Workflow e agentes".
   - O que está errado: o plano troca só o segundo parágrafo da seção "Registro de alterações". O passo 7.3
     repete "transformar o plano temporário em um registro curto", o mesmo adjetivo vago que o ciclo elimina,
     e esse passo é o espelho do passo 5 do prompt do `devflow`, que muda na Task 7. Depois do ciclo, Framework
     e prompt ficam dessincronizados e o Framework se contradiz: o parágrafo novo remete ao teto e o 7.3 diz só
     "curto". O item 3 do escopo aprovado pede o Framework alinhado à regra. A busca registrada na 8.2 cobriu
     `tests/` e `harness-conf/`, não `docs/specs/`.
   - Ação: a Task 5 passa a trocar também a frase da linha 645 pela redação do prompt e a acrescentar a
     conferência de tamanho e conteúdo antes do commit. Nenhum teste muda: as asserções de ordem em
     `tests/agents/test_devflow.py` (linhas 464-470) continuam válidas.
   - Responsável: `eng-software` (plano 6.2); `devflow` inclui o trecho no diff apresentado ao humano.
4. **A4 · Lacuna · Média** — as frases novas da proteção da regra não têm task.
   - Onde: 6.1.6 ("A acrescentar à proteção da seção"), Task 1 (critérios de aceite e RED), Task 3 ("as seis
     frases protegidas") e 6.3.1 (item "Pessoa é ser humano (texto da regra)").
   - O que está errado: a 6.1.6 lista oito frases a proteger no texto de `docs/README.md` ("Pessoa é ser
     humano", "agentes e modelos não são pessoas do registro", "Até 50 linhas", "`## Resumo`", "`## Pessoas`",
     "hashes de commit", "evidências de teste" e "histórico de tarefas"). A 6.3.1 atribui a tarefa à Task 1,
     mas a Task 1 só altera três testes e fixa "nenhum outro teste existente é alterado"; a Task 2 cuida só
     dos registros. Executando como escrito, o teto e a lista de proibidos ficam sem guard na regra: uma
     edição futura remove "Até 50 linhas" de `docs/README.md` e a suíte segue verde.
   - Ação: a Task 1 passa a acrescentar as oito frases em
     `test_documentation_rules_declare_change_record_section`; o RED conta quatro testes e a Task 3 passa a
     exigir catorze frases.
   - Responsável: `eng-software` (plano 6.2).
5. **A5 · Contradição · Média** — a 6.1.7 não acompanhou a D3.
   - Onde: 6.1.7 (bullet do template e parágrafo "Conferido contra D1 e D2"), 5.2 (D1 e D3), Task 4 e
     Checkpoint B.
   - O que está errado: três trechos divergem do que as tasks mandam aplicar. (a) O bullet do template diz "com
     uma única diferença"; com a D3 são duas (destino e teto como padrão personalizável). (b) O parágrafo
     final diz "nenhum espelho cita o número do teto; template e Framework remetem à Especificação do
     Produto"; a D3 e a Task 4 põem o número 50 no template. (c) A D1 declara que o teto "vale para a regra,
     para a linha da tabela, para o texto dos espelhos e para o guard"; a D3 mantém Framework e prompts sem
     número. Além disso, o texto verbatim do bullet de teto do template não existe: a Task 4 depende de "texto
     da 6.1.2 com D3 aplicado", que ninguém escreveu.
   - Ação: reescrever a 6.1.7 com a D3 aplicada, com o texto verbatim do bullet de teto no formato "Padrão
     personalizável deste template: ..." (já usado na linha 180 do template), e ajustar a cláusula de escopo
     da D1 para "regra, linha da tabela, template e guard".
   - Responsável: `devflow` (a D3 é decisão sua); `curador-produto` revisa o texto da 6.1.7.
6. **A6 · Inconsistência · Média** — a tabela de elementos do template fica sem o teto.
   - Onde: Task 4 ("A tabela de elementos do template (linha 81) e o índice (linha 27) não mudam nesta task");
     `harness-conf/templates/doc-readme-template.md`, linha 81.
   - O que está errado: a linha 81 do template continua "Markdown curto por ciclo + índice" enquanto a seção do
     template passa a declarar 50 linhas como padrão personalizável. É a mesma vagueza que a 6.1.1 corrige na
     linha 88 de `docs/README.md`, e o motivo da D3 ("sem número, o projeto nasce com a mesma vagueza") vale
     também para a linha. Nenhum teste protege a literal no template, então a troca não exigiria alteração de
     teste.
   - Ação: decidir com o diff da D3 se a linha 81 declara o teto (P5 em 5.1); se sim, entra na Task 4.
   - Responsável: `devflow`.

**Baixas**

7. **A7 · Contradição · Baixa** — teste do índice prometido na proposta e excluído do plano de testes.
   - Onde: 6.1.3 (último bullet) contra 6.3.1 (item "Formato da entrada no índice") e 6.2 ("Riscos e o que
     fica fora").
   - O que está errado: a 6.1.3 diz que a entrada do índice é "verificável por leitura e por teste (data e link
     presentes na entrada)"; a 6.3.1 e a 6.2 dizem que não há automação do índice neste ciclo. O item 4 do
     escopo aprovado não inclui o índice, então o desenho de testes está certo e o que sobra é a 6.1.3.
   - Ação: corrigir a 6.1.3 para "verificável por leitura"; guard do índice só por extensão de escopo aprovada
     pelo humano.
   - Responsável: `curador-produto`.
8. **A8 · Lacuna · Baixa** — padrões do guard com falso positivo e falso negativo conhecidos.
   - Onde: Task 2 e 6.3.2.
   - O que está errado: (a) `\b[0-9a-f]{7,64}\b` casa qualquer número inteiro de 7 ou mais dígitos (por
     exemplo "2000000"); (b) hash em maiúsculas não casa; (c) se o padrão de cabeçalho for literal,
     "Evidencias" sem acento escapa, e o repo aceita ASCII; (d) `count("\n")` conta 50 em arquivo de 51 linhas
     sem newline final. Nenhum afeta o registro real de 2026-12-16.
   - Ação: exigir ao menos uma letra de `a` a `f` no token; casar hexadecimal sem diferenciar maiúsculas;
     normalizar o acento em "evidência"; manter `count("\n")` com o motivo registrado.
   - Responsável: `qa` (desenho); `eng-software` aplica na Task 2.
9. **A9 · Dupla leitura · Baixa** — três pontos de redação no texto da 6.1.2.
   - Onde: 6.1.2, bullets "Estrutura fixa", "Até 50 linhas" e "Escrita sintética e direta".
   - O que está errado: (a) "Se o teto estourar, corta detalhe operacional" pode ser lido como licença para
     incluir detalhe operacional até o teto bater, contra a proibição do bullet anterior; (b) "Até 50 linhas"
     não diz que são linhas físicas, contadas pelo guard, com o limite de 120 colunas do repo; (c) "um conceito
     por parágrafo" aparece duas vezes.
   - Ação: ajustar a redação no diff da P1; o humano valida.
   - Responsável: `curador-produto`.
10. **A10 · Inconsistência · Baixa** — resíduos de estado no plano.
    - Onde: 5.1 (P2), 8.2 (último bullet) e Framework, linha 285, contra a Task 3.
    - O que está errado: (a) a P2 segue em "Pendentes" com o corpo da recomendação não adotada e uma sub-bala
      "Resolvida"; a 8.2 cita a D4 como resolução da P2, mas a D4 trata de commit; (b) a Task 3 dá ao
      `curador-produto` execução na Construção, fase em que a tabela de agentes do Framework não lhe atribui
      papel; o fato é coerente com a regra de commit do curador (commita o que edita), mas não está registrado
      como exceção.
    - Ação: mover a P2 para 5.2 com o estado "resolvida por D3, a validar com o diff"; registrar a execução
      pontual do curador na Construção, sem alterar o Framework neste ciclo.
    - Responsável: `devflow`.
11. **A11 · Lacuna · Baixa** — "Depois de escrito, não é editado" sem exceção, depois de uma reescrita.
    - Onde: 6.1.2 (penúltimo bullet); `docs/changes/2026-12-16-validacao-especificacoes-agents-global.md`.
    - O que está errado: o ciclo respeita a frase, porque não toca os registros antigos e escreve um novo na
      finalização. Mas o registro tomado como exemplo aprovado foi reescrito depois de escrito, a pedido do
      humano (commits `2ffda447` e `117d7bc5`), e a regra mantém a frase sem prever reescrita autorizada. A
      frase é protegida por teste ("não é editado").
    - Ação: decisão do humano (P6 em 5.1): manter como está ou prever reescrita só por decisão humana.
    - Responsável: `devflow`.

### Conferência sem achado

- **Escopo:** os quatro itens da seção 1 estão cobertos e nada os excede. A mudança no prompt do `devflow`
  (Task 7) não consta do item 3, mas é consequência da regra de sincronização do `AGENTS.md`, e o plano lista
  o agente para o humano. Os "40" só aparecem como histórico (seções 4 e 6.1.8). D0, D1 e D2 estão aplicadas,
  inclusive a D2 nos espelhos. Sem `humanizer-br`.
- **Frases do guard atual:** as seis frases de `test_documentation_rules_declare_change_record_section` estão
  verbatim no texto da 6.1.2 (primeiro bullet, bullet de pessoa, bullet de destino e os dois últimos);
  as oito frases novas da 6.1.6 também.
- **Registro real de 2026-12-16:** passa em todos os padrões planejados na Task 2 (28 linhas por
  `count("\n")`; nível 2 só `## Resumo` e `## Pessoas`; sem token de modelo; sem hexadecimal de 7 a 64
  caracteres; sem cabeçalho com "evidência"). Os registros de 2026-10-26 e 2026-11-15 ficam fora pela data e
  falhariam (42 e 71 linhas, `## Participantes`, `## Evidência final`, `glm`, nove hashes). O `README.md` do
  índice não tem data no nome e fica fora. Não há falso positivo sobre o registro real.
- **Testes que protegem os textos alterados:** são só os três da Task 1
  (`tests/docs/test_registro_alteracoes.py:18`, `tests/agents/test_curador_produto.py:129` e
  `tests/agents/test_review_suites_gate.py:240`). As sete frases do template
  (`tests/scaffold/test_mapa_produto.py:174-180`) e as do Framework (`tests/agents/test_devflow.py:453-462`)
  sobrevivem aos textos novos, conferidas uma a uma; as oito frases restantes do passo 5 do devflow permanecem.
- **Agnostismo:** o texto do template e o item 5 do curador não contêm nenhum termo de `FORBIDDEN_CONCEPTS`
  (`tests/agents/test_agnosticismo_agentes.py`, linhas 22-26); `curador-produto` já aparece no template
  (linhas 81 e 204). O prompt do `devflow` não está na lista de arquivos do guard.
- **Ordem dos commits:** na sequência da Task 8 cada commit fica verde, desde que a unidade do curador seja
  commitada (ver A2): `docs/README.md` com o teste do registro; Framework; template; prompts com os dois
  testes de prompt.
- **Regras vizinhas:** o Checkpoint B atende ao passo 4.2 do Framework e à regra geral de `docs/README.md`
  (linhas 98-104) para especificação. Nenhum ADR, template ou prompt fora dos listados cita o registro.
- **Pirâmide de testes (instrução do `rev`):** medi por AST. Escopo: 194 testes em 9 arquivos, 100% `unit`.
  Repo: 1112 `unit`, 112 `integration` e 29 `agent_eval` (1253), ou 88,7%, 8,9% e 2,3%, igual à linha de base
  da 6.3.5; estimativa depois da construção, 88,8%, 8,9% e 2,3%. Todas dentro das faixas (unit >= 70%,
  integration <= 25%, E2E <= 15%), com `agent_eval` contado como E2E. O marker `unit` é coerente com a
  ADR-0005 (teste sem premissa externa). Nota: a Task 2 lista oito fixtures sintéticos mais a checagem dos
  registros reais, nove testes se um por caso, e não "cerca de 8"; sem efeito nas faixas.
- **Largura de linha:** nenhuma linha do plano acima de 120 colunas.
- **Dimensões não aplicáveis:** banco de dados, segurança e interface visual; o ciclo muda documentação,
  prompts e testes de conteúdo.

### Veredicto

[ ] Aprovado sem ressalvas
[ ] Aprovado com melhorias opcionais
[x] Bloqueado — resolver A1 e A2 antes de prosseguir; A3 a A6 antes das tasks correspondentes

### Revisão do plano, 2ª rodada

Revisão integrativa do `rev` em instância independente dos executores (R2, `glm-5.4`, esforço `high`,
2026-12-17). Objetivo: conferir se as correções da 1ª rodada resolveram A1 a A11 sem introduzir problema novo.
Insumos comparados: seção 1, perguntas P1 a P6 e decisões D0 a D5; as seções 6.1, 6.2 e 6.3 entre si; e o estado
real do repo (`docs/README.md`, template, Framework, prompts do `curador-produto`, do `devflow` e do
`eng-software`, registros em `docs/changes/` e testes que leem esses arquivos). Vale a escala de severidade
definida no topo desta seção.

#### Veredicto

[ ] Aprovado sem ressalvas
[x] Aprovado com melhorias opcionais
[ ] Bloqueado: resolver achados bloqueantes antes de prosseguir

Não bloqueado: nenhum achado bloqueante. B1 é média e deve ser corrigido na 6.2 antes das Tasks 1, 3 e 8. B2 a
B7 são ajustes de texto ou de cobertura, sem decisão nova, exceto a pergunta condicionada do B2. Pela regra 3.2
do Framework, achado médio em rodada posterior à primeira exige que o `devflow` pergunte ao humano se haverá
próxima revisão.

#### Achados novos

**Médias**

1. **B1 · Inconsistência · Média**: estado do arquivo de testes de docs ao longo das tasks e executor da
   verificação da Task 3.
   - Onde: 6.2, Task 1 ("Preparação para o commit 1"), Task 3 (Acceptance criteria e Verification), Checkpoint B,
     Task 8 (Description, commits 1 e 3, aceite 1).
   - O que está errado: três trechos divergem sobre quando a versão final de
     `tests/docs/test_registro_alteracoes.py` volta ao worktree. (a) A Task 1 diz que a versão final só é
     restaurada no commit 3 da Task 8. (b) A Task 3 manda verificar o texto novo "com a versão final do arquivo
     de testes", bem antes do commit 3. (c) A Task 8 roda a regressão completa no worktree final antes do
     primeiro commit e afirma que a árvore do commit 7 é igual ao worktree final; as duas só coincidem se a
     versão final já estiver no worktree. Seguindo (a) de forma literal, a regressão completa e o Checkpoint B
     rodam com a versão de commit 1 (tabela tolerante e seis frases) e a asserção restrita com as catorze frases
     só roda no commit 3. A Task 8 também não descreve como o commit 1 obtém a versão de commit 1 quando o
     worktree está na versão final: o `git stash push` dos caminhos cobre só os arquivos que ficam fora do
     commit. Segundo ponto: a Verification da Task 3 roda `pytest`, mas a task é do `curador-produto`, cuja
     restrição de bash só permite os comandos de git da regra 1, `opencode-iniciar-diretrizes` e scripts de
     `testes-produto/` e `scripts/`. O plano não diz quem roda esse teste.
   - Ação: uniformizar a 6.2: a versão final do arquivo é a vigente no worktree desde o fim da Task 1, com a
     versão de commit 1 guardada como cópia ou stash; descrever no commit 1 a troca temporária para a versão de
     commit 1 e a devolução da versão final antes do commit 2; atribuir a Verification da Task 3, os "Testes
     antes" do commit 2 e a execução do guard sobre o registro da finalização ao `eng-software`.
   - Responsável: `eng-software` (plano 6.2).

**Baixas**

2. **B2 · Inconsistência · Baixa**: qual evidência prova que cada commit fica verde.
   - Onde: Task 8 (Description, aceite 1 e Verification); 5.2, D4.
   - O que está errado: o aceite 1 e a D4 prometem a suíte completa verde "na árvore de cada commit"; o
     Verification e as listas "Testes antes" definem, por commit, só os testes relacionados. O custo das duas
     leituras difere muito: sete execuções de `-m all`, mais `-m agent_eval`, contra testes pontuais. As listas
     por commit também deixam de fora testes que leem os mesmos artefatos:
     `tests/agents/test_framework_anchors.py`, `tests/agents/test_validacao_especificacao_framework.py` e
     `tests/agents/test_question_orchestration_adoption.py` (Framework), além de
     `tests/agents/test_validacao_especificacao_prompts.py` (prompts). Nenhuma asserção literal desses arquivos é
     afetada pelos textos novos (ver "Conferência sem achado").
   - Ação: fixar uma única regra na Task 8 e repeti-la no aceite, no Verification e na D4. Prevalecendo a suíte
     completa por árvore, dizer isso no Verification. Prevalecendo os testes relacionados, corrigir o aceite e a
     D4 e acrescentar os arquivos acima às listas; essa troca reduz a garantia prometida na D4 e é decisão do
     humano (pergunta registrada no fim desta subseção).
   - Responsável: `eng-software` (texto da Task 8); `devflow` (D4 e pergunta ao humano, se for o caso).
3. **B3 · Contradição · Baixa**: a 6.1.7 não registra a segunda edição do Framework.
   - Onde: 6.1.7 (bullet do Framework, só "linhas 66-71"; bullet do `devflow`, "linhas 608-616") contra a Task 5
     (duas edições; passo 5 nas linhas 607-616), o Checkpoint V e a 6.3.4, item 1.
   - O que está errado: a 6.1 se apresenta como proposta completa, mas só a 6.2 carrega a troca do passo 7.3
     (A3). O intervalo do prompt do `devflow` também diverge: o passo começa na linha 607.
   - Ação: acrescentar na 6.1.7 a frase nova do passo 7.3 e corrigir o intervalo para 607-616.
   - Responsável: `curador-produto`.
4. **B4 · Inconsistência · Baixa**: dependências declaradas nas tasks que editam prompt.
   - Onde: linhas "Dependencies" das Tasks 3, 6 e 7.
   - O que está errado: o grafo e o Checkpoint V bloqueiam as Tasks 3 a 7 até o veredito humano; as Tasks 3, 4
     e 5 declaram a dependência do Checkpoint V e as Tasks 6 e 7 declaram só "Task 1". A Task 3 declara
     dependência do "commit 2 da Task 8", e a Task 8 depende das Tasks 3 a 7: circularidade textual.
   - Ação: acrescentar "Checkpoint V" nas Tasks 6 e 7; na Task 3, trocar a dependência do commit por nota de que
     o commit do arquivo acontece na Task 8.
   - Responsável: `eng-software`.
5. **B5 · Lacuna · Baixa**: largura de linha do registro sem verificação atribuída.
   - Onde: 6.1.2 (bullet de teto) e 6.1.7; 6.3.1; Task 2; 6.3.4.
   - O que está errado: a regra exige "cada linha dentro do limite de 120 colunas". A 6.3.1, que declara cobrir
     cada critério da regra, não lista esse critério; o guard não mede largura e `test_line_width` não cobre
     `docs/`. O registro de 2026-12-16 cumpre (linha mais longa com 78 colunas).
   - Ação: o `qa` registra a verificação em uma das formas já previstas: item do roteiro manual ou conferência do
     curador na finalização. Guard de largura é extensão do item 4 do escopo e só entra com pedido do humano.
   - Responsável: `qa`.
6. **B6 · Lacuna · Baixa**: guard sem caso para a ausência de `## Resumo`.
   - Onde: Task 2, 6.3.2, 6.3.5.
   - O que está errado: o guard exige `## Resumo` e `## Pessoas`; há fixture só para a ausência de `## Pessoas`.
     Registro sem `## Resumo` e com `## Pessoas` não tem teste que prove a falha.
   - Ação: acrescentar o caso (função própria ou parametrização dos dois lados) e atualizar a contagem da 6.3.5
     se o número de funções mudar.
   - Responsável: `qa`.
7. **B7 · Inconsistência · Baixa**: resíduos do estado anterior ao Checkpoint V e rótulos defasados.
   - Onde e o que está errado:
     - (a) 6.2, "Sincronização Workflow e agentes": "A lista vai ao humano com o diff". Com o Checkpoint V, a
       lista dos agentes a atualizar vai ao humano antes da aplicação, junto com os textos verbatim, e o
       Checkpoint B confirma o diff. Responsável: `eng-software`.
     - (b) 5.1, P1: "O texto verbatim do diff ainda volta ao humano antes do commit". O texto da regra agora
       volta antes da aplicação (Checkpoint V). Responsável: `devflow`.
     - (c) 6.1.8: "Nenhuma pergunta pendente ao humano". O Checkpoint V é validação humana pendente e
       bloqueadora dos textos da 6.1. Responsável: `curador-produto`.
     - (d) 8.1: "P6/A11 pendente do humano". A P6 foi decidida em 2026-12-17. Responsável: `curador-produto`
       (nota datada, sem reescrever a evidência).
     - (e) 5.1, título "Pendentes": abriga a P1 e cinco perguntas resolvidas (P2 a P6). Responsável: `devflow`.
     - (f) Seção 4: a R2 aponta "evidências na 8.4", e as da 2ª rodada ficam na 8.5; V1 (reuso 3) e E1 (reuso 2)
       não registram "Handoff cumprido". Responsável: `devflow`.
   - Ação: ajustes de texto, sem mudança de decisão.

#### Pergunta ao humano

- **Pergunta da 2ª rodada, condicionada ao B2** (a registrar na 5.1 pelo `devflow`). Evidência de que cada um dos
  sete commits fica verde: a suíte completa do ambiente em cada uma das sete árvores, leitura do aceite 1 da
  Task 8 e da D4, ou só os testes relacionados ao commit, leitura do Verification e das listas "Testes antes"?
  Só precisa de resposta se o `devflow` pretender adotar a segunda leitura. Recomendação do `rev`: manter a
  suíte completa por árvore, como já dizem a D4 e o aceite; a segunda leitura custa menos e reduz a garantia de
  que cada commit do histórico roda verde.

#### Resolução da 1ª rodada (A1 a A11)

- **A1: resolvido.** Checkpoint V criado na 6.2, antes das Tasks 3 a 7, com o texto verbatim do parágrafo e do
  passo 7.3 do Framework (Task 5), do item 5 do `curador-produto` (Task 6) e do passo 5 do `devflow` (Task 7);
  o Checkpoint B passou a confirmar o diff. Resíduo nas dependências das Tasks 6 e 7 (B4).
- **A2: resolvido.** D4 reformulada: três commits, sem exceção de papel. Commits 1 e 3 do `eng-software`, só
  com o arquivo de teste; commit 2 do `curador-produto`, só com `docs/README.md`, que ele editou. Conforme a
  regra 1 dos dois prompts. Ressalva sobre a troca de versão do arquivo de teste em B1.
- **A3: resolvido na 6.2.** A Task 5 troca também a frase do passo 7.3, com a mesma redação do passo 5 do
  `devflow`; as asserções de ordem de `tests/agents/test_devflow.py:464-471` continuam válidas. A 6.1.7 ficou
  sem a segunda edição (B3).
- **A4: resolvido.** A Task 1 acrescenta as oito frases a `test_documentation_rules_declare_change_record_section`,
  com RED de quatro testes; a Task 3 exige catorze frases; 6.3.1 e 6.3.5 alinhadas. As oito frases estão
  verbatim e em linha única na 6.1.2.
- **A5: resolvido.** 6.1.7 reescrita com o texto verbatim do template, que difere da 6.1.2 em exatamente dois
  bullets (teto e destino); a cláusula de escopo da D1 foi corrigida; Task 4 e Checkpoint B alinhados.
- **A6: resolvido.** A linha 81 do template declara o teto com o mesmo texto da linha 88 (blocos idênticos);
  P5 resolvida; a Task 4 aplica seção e linha.
- **A7: resolvido.** A 6.1.3 registra "verificável por leitura".
- **A8: resolvido.** (a) letra de `a` a `f` exigida no token; (b) casamento sem diferenciar maiúsculas;
  (c) acento ignorado em "evidência"; (d) a contagem passou a incluir a última linha sem newline final, mais
  estrito do que a ação da 1ª rodada (manter `count("\n")`). Um fixture por caso; 6.3.2 e 6.3.5 alinhadas.
  Ressalva em B6.
- **A9: resolvido.** (a) "Se passar do teto, o registro tem excesso; corte o que não for mudança conceitual;
  conceito não se corta sem decisão do humano"; (b) "Até 50 linhas físicas no arquivo, contadas pelo guard,
  cada linha dentro do limite de 120 colunas do repositório"; (c) "um conceito por parágrafo" só no bullet de
  estilo. O template recebeu as mesmas correções.
- **A10: resolvido.** (a) A 8.2 foi corrigida ("a D4 não resolve a P2") e a P2 traz o estado resolvido, sem a
  recomendação não adotada; (b) a D5 registra a execução pontual do `curador-produto` na Construção e a Task 3
  a cita. Resíduo de organização em B7 (e).
- **A11: encerrado por decisão humana (P6, 2026-12-17).** A frase fica absoluta, sem exceção. O registro é
  consistente: a 5.1 traz a decisão com o motivo; 6.1.2, 6.1.7 e o parágrafo novo do Framework mantêm a frase;
  o teste continua protegendo "não é editado"; o item 4 da seção 1 e a 6.1.5 tratam os registros antigos como
  preservados; a 6.1.2 não mudou. Resíduo datado na 8.1 (B7, d).

#### Conferência sem achado

- **Decisões humanas em vigor:** D0 a D5 e P6 aplicadas, nenhuma reaberta. O teto de 50 aparece na regra, na
  linha 88, no template (seção e linha 81), no guard e nas frases de teste; Framework e prompts não citam número
  e remetem à Especificação do Produto. "40" só em registro histórico (seções 4, 6.1.8, 7 e 8.1). O que ficou
  fora do escopo autorizado continua fora.
- **Textos verbatim entre seções:** linha 88 (6.1.1) e linha 81 (6.1.7) idênticas; item 5 do `curador-produto`
  idêntico na 6.1.7 e na Task 6; parágrafo do Framework idêntico na 6.1.7 e na Task 5; frase do passo 7.3
  (Task 5) presente, literal, no passo 5 do `devflow` (Task 7); 6.1.2 e 6.1.7 diferem em exatamente dois
  bullets; as demais frases do passo 5 do `devflow` estão preservadas, só a quebra de linha da última frase
  mudou.
- **Testes existentes contra os textos novos:** simulei as cinco substituições (README, template, Framework e
  dois prompts) e comparei o resultado com todos os literais das asserções `in` e `not in` dos arquivos de teste
  que leem esses artefatos. Só três asserções mudam de estado, as mesmas previstas na Task 1:
  `tests/docs/test_registro_alteracoes.py:18`, `tests/agents/test_curador_produto.py:129` e
  `tests/agents/test_review_suites_gate.py:240`. As sete frases do template
  (`tests/scaffold/test_mapa_produto.py:174-180`) e as do Framework (`tests/agents/test_devflow.py:451-471`)
  sobrevivem, inclusive a ordem dos quatro marcadores do passo 7.3. Nenhuma asserção de ausência (Mermaid, C4,
  `devflow`, caminhos de especificação) é violada.
- **Agnostismo:** o texto novo do template e o item 5 do `curador-produto` não contêm termo de
  `FORBIDDEN_CONCEPTS` nem das expressões de `FORBIDDEN_BRANCHES` (`tests/agents/test_agnosticismo_agentes.py`);
  o template não nomeia o `devflow`.
- **Largura de linha:** blocos verbatim com no máximo 111 colunas (6.1.2: 110; 6.1.7: 111; linha 81: 107; Tasks 6
  e 7: 77); nenhuma linha do plano acima de 120 colunas; nenhuma linha do registro de 2026-12-16 acima.
- **Guard planejado sobre os registros reais** (padrões da 6.3.2, aplicados por script de leitura): o registro
  de 2026-12-16 passa em todas as regras (28 linhas; só `## Resumo` e `## Pessoas` em nível 2; sem nome de
  modelo, hash ou cabeçalho de evidência) e tem a estrutura fixa da regra: título, linha de encerramento, Resumo,
  Pessoas e linha final com o plano no histórico do git. Os registros de 2026-10-26 e 2026-11-15 ficam fora pela
  data e falhariam (42 e 71 linhas, `## Participantes`, `## Evidência final`, sete menções a modelo, um e nove
  hashes). O `README.md` do índice fica fora por não ter data no nome.
- **Sete commits:** com as listas "Testes antes", cada árvore fica verde. No commit 1, o teste tolerante aceita
  a tabela antiga e encontra as seis frases antigas. No commit 2, aceita a tabela nova e encontra as seis frases
  no texto novo. Do commit 3 em diante, a asserção restrita e as catorze frases rodam contra o texto novo.
  Framework, template e prompts entram com os próprios testes. O `git stash push` dos caminhos e os testes do
  commit 2 cabem ao `eng-software`: o `curador-produto` não executa `git stash` nem `pytest`.
- **Checkpoint V:** vem antes de toda task que edita Diretrizes, Framework, template ou prompts e cobre o que o
  `AGENTS.md` (linhas 143-144) e o link vivo de `harness-conf/` exigem. A lista de agentes a atualizar
  (`curador-produto` e `devflow`) está na 6.2. `smart-planner-v2.md:64` segue sem alteração. Nenhum outro
  arquivo versionado cita critério do registro (busca no repo inteiro; `build/` está no `.gitignore`).
- **Testes como especificação:** a alteração de quatro testes existentes (Task 1) está registrada como mudança de
  spec, com a frase antiga e a nova de cada um, e depende da aprovação humana do plano (passo 3.3 do Framework).
  Nenhum teste é removido e a cobertura só aumenta.
- **Dimensões não aplicáveis:** banco de dados, segurança e interface visual.

#### Pirâmide de testes (instrução do `rev` no `AGENTS.md`)

- **Escopo (9 arquivos da 6.3.3):** 194 testes na coleta (`pytest --collect-only -q`): 194 `unit`, 0
  `integration`, 0 `agent_eval`, ou 100% `unit`. Depois da construção, 207 com os 13 `unit` novos, 100% `unit`.
  Dentro das faixas (`unit` >= 70%, `integration` <= 25%, E2E <= 15%).
- **Repo, por AST** (funções `test_*`, marker na função ou no `pytestmark` do módulo): 1253 funções em 105
  arquivos, com 1112 `unit` (88,7%), 112 `integration` (8,9%) e 29 `agent_eval` (2,3%), iguais à linha de base
  da 6.3.5. Estimativa depois da construção: 1266 testes, com 1125 `unit` (88,9%), 112 `integration` (8,8%) e
  29 `agent_eval` (2,3%), iguais à 6.3.5.
- **Repo, por coleta** (`--collect-only`, conta cada caso parametrizado): 1421 itens, com 1270 `unit` (89,4%),
  120 `integration` (8,4%) e 31 `agent_eval` (2,2%).
- **Leitura:** as duas medições ficam dentro das faixas, com `agent_eval` contado como E2E. Os 13 testes novos
  são `unit`, o que é coerente com a ADR-0005 (teste sem premissa externa, roda em qualquer ambiente) e com os
  testes do escopo, que já leem arquivos do repo sob esse marker. Pela skill `test-driven-development`, teste
  que grava e lê arquivo seria de integração; prevalece a taxonomia do repo.

## 8. Evidências de Testes — PLANEJAMENTO

A preencher pelos executores (o marcador de fase recebe o valor da fase corrente: `PLANEJAMENTO`, `CONSTRUÇÃO`,
`REVISÃO DA CONSTRUÇÃO`, `TESTES`).

### 8.1 Proposta da regra (`curador-produto`, 2026-12-16)

Tarefa de planejamento, sem execução de suíte (proibida nesta fase). Evidência produzida:

- Texto completo da proposta na seção 6.1: linha 88 da tabela, seção `###### Registro de Alterações`, critérios
  objetivos, vigência do guard, espelhos e decisões (D0 a D5, Q3 e Q4).
- Frases do guard conferidas contra `tests/docs/test_registro_alteracoes.py`: as 6 frases atuais permanecem
  verbatim no texto proposto; a linha da tabela muda e a atualização do teste está prevista na 6.1.6.
- Contagem das linhas dos três registros refeita por `wc -l` na verificação inicial (28, 42, 71) e usada como
  base do teto proposto.
- Largura conferida: nenhuma linha nova deste plano passa de 120 colunas.
- Correção da 6.1 pelos achados A5, A7 e A9 do `rev`: texto verbatim do template na 6.1.7 com exatamente duas
  diferenças (bullet de destino; bullet de teto como padrão personalizável no formato da linha 180), linha 81
  da tabela com o teto (P5), entrada do índice "verificável por leitura", bullet de teto reescrito (linhas
  físicas contadas pelo guard, 120 colunas, corte do que não é mudança conceitual) e "um conceito por
  parágrafo" só no bullet de estilo.
- Conferência final da 6.1: nenhum trecho diz que o template não cita número, nenhum trata P2 como aberta e
  nenhum contém o teto de 40. "Depois de escrito, não é editado" fica sem exceção (P6/A11 pendente do humano).
- Nota de 2026-12-17: a P6 foi decidida pelo humano; "Depois de escrito, não é editado" fica absoluta, sem
  exceção. O bullet anterior registra a pendência como estava na data em que foi escrito.

### 8.2 Plano de implementação (`eng-software`, 2026-12-16)

Tarefa de planejamento, sem execução de suíte (proibida nesta fase). Descoberta e evidência produzida:

- Guard principal lido integralmente: `tests/docs/test_registro_alteracoes.py` (4 testes `unit`; 1 exige
  a linha literal da tabela que muda).
- Busca por "Registro de Altera" e "docs/changes" em `tests/` e `harness-conf/` localizou os guards de
  espelho além dos citados no briefing:
  - `tests/agents/test_curador_produto.py`, linha 129: exige a frase do item 5 do curador que muda
    (atualização planejada na Task 1 da 6.2).
  - `tests/agents/test_review_suites_gate.py`, linha 240: exige "transformar o plano temporário em um
    registro curto" no prompt do devflow (atualização planejada na Task 1 da 6.2).
  - `tests/scaffold/test_mapa_produto.py`, linhas 162-180: as 7 frases do template conferidas uma a uma
    contra o texto da 6.1.2: todas sobrevivem; nenhum teste do template precisa mudar.
  - `tests/agents/test_devflow.py`, linhas 434-471: frases do Framework conferidas: todas sobrevivem ao
    texto da 6.1.7; `docs/changes/` e "não reproduz o conteúdo operacional do ciclo" continuam ausentes;
    nenhum teste do Framework precisa mudar.
  - `tests/agents/test_agnosticismo_agentes.py` e `tests/agents/test_executores_instrucoes.py`: textos
    novos conferidos contra termos de roteamento, "devflow" e caminhos proibidos: sem conflito.
  - `tests/agents/test_line_width.py`: cobre `harness-conf/agents`, `harness-conf/templates`,
    `harness-conf/references` e `AGENTS.base.md`; não cobre `docs/`.
  - `tests/agents/test_workflow_consistency.py`: nenhuma referência nova de agente ou skill; segue verde
    sem alteração.
- `harness-conf/agents/smart-planner-v2.md`, linha 64: cita o registro só para proibir que o
  smart-planner o exija; sem alteração. Nenhum outro prompt além de `curador-produto.md` e `devflow.md`
  cita critérios do registro.
- Registros em `docs/changes/`: `2026-10-26-ajuste-framework-novo.md` (42 linhas),
  `2026-11-15-ai-memory-rootless-sidecar.md` (71 linhas),
  `2026-12-16-validacao-especificacoes-agents-global.md` (28 linhas, exemplo aprovado).
- Histórico de commits consultado (`git log`): checkpoints do plano viram commits `chore(plano)`
  separados; especificação e testes vão em commits atômicos por domínio.
- Helper de guards vive em `tests/guards_md.py`; o guard novo não o usa (valida conteúdo proibido, não
  exige frases).
- Pendência P2 (teto no template) registrada na 5.1 e devolvida ao `devflow`; resolvida pela D3 (teto
  no template como padrão personalizável). A nota de execução sobre a unidade de commit foi resolvida
  pela D4 reformulada (três commits, sem exceção de papel), em razão do achado A2 (P4): a D4 não
  resolve a P2; cada pendência tem a sua decisão.
- Revisão de 2026-12-16 (mesma instância): ajustes do `qa` (6.3.2) aplicados à Task 2 da 6.2 (presença
  de `## Resumo` e `## Pessoas`, contagem por `count("\n")`, hash até 64 caracteres, lista de modelos
  sem nomes de harness deste produto); D3 aplicado à Task 4 e ao Checkpoint B; D4 aplicado à separação
  de papéis, Tasks 3 e 8; risco da P2 removido da lista de riscos.
- Revisão de 2026-12-16, segunda rodada (mesma instância): achados A1, A2, A3, A4, A6, A8 e A10a
  aplicados à 6.2: Checkpoint V de validação verbatim antes da aplicação; textos verbatim das Tasks 5
  a 7 escritos na 6.2 (item 5 do curador, passo 5 do devflow e frase do passo 7.3 do Framework); Task 1
  com quatro testes (RED de quatro, com a tabela restrita; versão de commit 1 com asserção tolerante);
  Task 5 incorpora o passo 7.3 do Framework, encontrado por busca complementar em `docs/specs/` (a
  primeira busca desta subseção cobriu `tests/` e `harness-conf/` e não o achou); Task 4 com a linha 81
  do template; Task 2 com os refinamentos do A8 (letra de `a` a `f` no hash, comparação sem diferenciar
  maiúsculas, acento ignorado em "evidência", última linha sem newline contada, fixture por caso);
  sete commits com dono, ordem e testes por commit; conferidas as asserções de ordem de
  `tests/agents/test_devflow.py` diante da redação nova do passo 7.3 (preservadas).
- Correção de 2026-12-17 (instância nova, E2): achados B1, B2, B4, B7a e a parte da Task 2 do B6 da
  2ª rodada aplicados à 6.2. B1: estado do arquivo de testes de docs uniformizado (versão final
  vigente desde o fim da Task 1; versão de commit 1 guardada em cópia temporária fora do repo, usada
  só na preparação do commit 1; cópias removidas após o commit 3); Verification da Task 3, testes do
  commit 2 e guard sobre o registro da finalização atribuídos ao `eng-software`; conduta em falha do
  commit 1 descrita. B2: evidência de commit verde fixada na regressão completa por árvore, antes
  dele, repetida no aceite e no Verification; listas "Testes antes" completadas com os leitores dos
  artefatos alterados conferidos no repo (`test_framework_anchors.py`,
  `test_validacao_especificacao_framework.py`, `test_question_orchestration_adoption.py`,
  `test_validacao_especificacao_prompts.py` e ainda `test_workflow_consistency.py`,
  `test_devflow.py`, `test_curador_produto.py` e `test_mapa_produto.py` nos commits que alteram o que
  eles leem; `test_iniciar_diretrizes.py` e `test_copilot.py` só citam nomes ou usam fixture próprio,
  sem ler o conteúdo alterado). B4: Checkpoint V nas dependências das Tasks 6 e 7; Task 3 com nota de
  que o commit acontece na Task 8, sem dependência circular. B7a: lista dos agentes a atualizar vai ao
  humano antes da aplicação, junto com os textos verbatim do Checkpoint V; Checkpoint B confirma o
  diff. B6 (Task 2): caso de registro sem `## Resumo` com função de teste e fixture próprios; 14
  `unit` novos no guard (13 fixtures + 1 verificação dos registros vigentes); contagem da 6.3.5 a
  atualizar pelo `qa`.

Evidências (eng-software):
- [ ] Testes novos: 0 criados nesta fase; a Task 2 da 6.2 planeja o guard novo com ciclo red-green
      descrito.
- [ ] Testes totais: 0 executados (suíte proibida na fase de planejamento; `--collect-only` não foi
      necessário).
- [ ] Análise estática: não aplicável à fase (nenhum código escrito).
- [ ] Regressão incremental: não aplicável à fase.
- [ ] Decisão recebida de quem o acionou: escopo da seção 1 e decisões D0 a D2; P2 resolvida pela D3;
      nota de execução de commit resolvida pela D4 reformulada (achado A2, P4).

### 8.3 Plano de testes (`qa`, 2026-12-16)

Tarefa de planejamento. Execução limitada ao autorizado: contagem AST e leitura de arquivos; nenhuma
suíte executada; nenhum arquivo de produto ou teste editado; `--collect-only` dispensado. Evidência
produzida em três passadas:

- **Primeira passada:** seção 6.3 escrita: cobertura por critério (6.3.1), revisão do desenho com 3
  ajustes recomendados e riscos aceitos (6.3.2), execução da fase de Testes nos dois níveis com a
  decisão sobre a suíte meta (6.3.3), roteiro manual com 5 itens verificáveis (6.3.4) e pirâmide
  (6.3.5).
- **Segunda passada (ajustes da revisão do plano, A4 e A8):** 6.3.1 atribui as oito frases da regra
  à Task 1 (`test_documentation_rules_declare_change_record_section`) e mantém explícito o que não
  tem automação (linha de encerramento, entrada do índice, estilo, linha final do git, caminhos de
  código); 6.3.2 registrada como desenho aceito do guard: hash exige letra de `a` a `f` no token e
  casa sem diferenciar maiúsculas, padrão de evidência ignora acento, contagem inclui a última
  linha sem newline final (51 linhas sem newline não pode passar por 50 `count("\n")`), um fixture
  por caso; 6.3.3 registra a lista de arquivos pytest inalterada pelos ajustes; 6.3.4 acrescenta ao
  item 1 o passo 7.3 do Framework e a linha 81 da tabela do template e registra os três commits da
  unidade (D4 reformulada); 6.3.5 revisada para 13 `unit` novos.
- **Terceira passada (lacunas B5 e B6 da 2ª rodada de revisão):** 6.3.1 lista o critério "cada
  linha do registro dentro de 120 colunas" como sem automação: guard não mede largura e
  `test_line_width` não cobre `docs/`; guard de largura é extensão do item 4 do escopo, só com
  pedido do humano; verificação atribuída ao roteiro manual (6.3.4, item 4 ampliado com as linhas
  dos registros vigentes). 6.3.2 ganha o caso do B6: registro sem `## Resumo`, com `## Pessoas`,
  falha, fixture próprio no estilo dos demais. 6.3.5 revisada para 14 `unit` novos (13 fixtures
  + 1 de registros vigentes): repo estimado 1267 testes, 1126 `unit` (88.9%); escopo 208, 100%
  `unit`. Nenhuma suíte executada.
- Correção mecânica fora da minha seção, autorizada pela regra do repo (formatação em qualquer
  arquivo, com registro no plano): linha da D4 na 5.2 com 123 colunas, wrap aplicado sem mudança
  de conteúdo.
- Guard atual lido integralmente: `tests/docs/test_registro_alteracoes.py` (57 linhas, 4 testes
  `unit`).
- Pirâmide por AST (marker na função e `pytestmark` de módulo), repo inteiro: 1112 `unit` (88.7%),
  112 `integration` (8.9%), 29 `agent_eval` (2.3%), 1253 funções de teste em 105 arquivos. Escopo
  (9 arquivos relacionados ao ciclo): 194 testes, 100% `unit`.
- Agregador confirmado: pacote `testes-produto/` com `__main__.py`; comando `python3
  testes-produto`; suítes conforme `docs/specs/testes/testes-validacao-produto.md` (seção 8.2
  registra `test_line_width` não cobre `docs/`, confirmado e tratado no roteiro 6.3.4, item 4).
- Destinos do template confirmados no SO corrente: `~/.config/opencode/templates` é symlink ao
  repo; `~/.copilot/templates/doc-readme-template.md` é cópia sincronizada (base do item 3 do
  roteiro).
- Largura conferida nas duas passadas: nenhuma linha nova deste plano passa de 120 colunas.

Evidências (qa):
- [ ] Plano de testes: cobertura mapeada para os critérios da 6.1.2 e 6.1.3 (guard, teste de frase,
      roteiro manual ou curador), sem critério sem verificação atribuída.
- [ ] Testes executados: 0 (fase de planejamento; suíte proibida nas três passadas).
- [ ] Cobertura: baseline de pirâmide medida por AST (repo e escopo); delta estimado
      pós-construção na 6.3.5 (+14 `unit`, revisado na terceira passada).
- [ ] Cenários sem automação por decisão registrada na 6.3.1: linha de encerramento, entrada do
      índice, estilo de escrita, aplicação de "pessoa humana", linha final do git, caminhos de
      código e contagens soltas.
- [ ] Desenho do guard (6.3.2): três ajustes da primeira revisão adotados pela Task 2; A8
      registrado como desenho aceito (letra de `a` a `f` no hash, case-insensitive, acento em
      evidência, última linha sem newline final).

### 8.4 Revisão do plano (`rev`, 2026-12-16)

Revisão integrativa em instância independente. Só leitura e comandos de descoberta; nenhuma suíte executada;
nenhum arquivo de produto ou teste editado. Evidência produzida:

- Relatório na seção 7: 11 achados, 2 bloqueantes (A1 e A2), 4 médios (A3 a A6) e 5 baixos (A7 a A11).
- Descoberta: `codebase-memory-mcp cli list_projects` devolveu `"projects": []` (repo sem índice); a busca
  seguiu por `grep`, como prevê a skill `code-explorer-priority`.
- Padrões planejados na Task 2 aplicados por script pontual aos arquivos de `docs/changes/`: o registro
  `2026-12-16` passa em todos (28 linhas por `count("\n")`, nível 2 só `Resumo` e `Pessoas`, sem token de
  modelo, sem hexadecimal de 7 a 64 caracteres, sem cabeçalho com "evidência"); os registros `2026-10-26` e
  `2026-11-15` ficam fora pela data e falhariam (42 e 71 linhas, `## Participantes`, `## Evidência final`,
  `glm`, nove hashes); `README.md` não tem data no nome e fica fora.
- Busca em `tests/`, `src/`, `harness-conf/`, `docs/` e `testes-produto/`: só três asserções protegem os
  textos que mudam (`tests/docs/test_registro_alteracoes.py:18`, `tests/agents/test_curador_produto.py:129` e
  `tests/agents/test_review_suites_gate.py:240`). A segunda ocorrência de "registro curto" no Framework
  (linha 645) não apareceu na busca registrada na 8.2.
- Pirâmide por AST (marker na função e `pytestmark` de módulo): escopo 194 testes em 9 arquivos, 100% `unit`;
  repo 1112 `unit`, 112 `integration` e 29 `agent_eval` (1253), iguais à linha de base da 6.3.5.
- Histórico do git: o registro de 2026-12-16 foi reescrito depois de escrito (`2ffda447` e `117d7bc5`).

Evidências (rev):
- [x] Artefato lido: `plan/registro-alteracoes-criterios-objetivos.md` (seções 1 a 9).
- [x] Plano ou insumos originais recebidos consultados: sim (seção 1 e decisões da seção 5.2).
- [x] Checklist integrativo: 10 dimensões, 7 aplicáveis verificadas (cobertura de testes, documentação,
      especificação, validação humana, aderência ao plano, cobertura do escopo, contradições e lacunas) e 3
      não aplicáveis (banco de dados, segurança e interface visual); mais a pirâmide de testes do `rev`.
- [x] Achados encontrados: 11 no total, 2 bloqueantes.
- [x] Testes executados: 0 (suíte proibida na revisão; só verificação pontual por script de leitura).

### 8.5 Revisão do plano, 2ª rodada (`rev`, 2026-12-17)

Revisão integrativa em instância independente (R2). Só leitura, scripts de leitura sobre arquivos e coleta
(`pytest --collect-only -q`); nenhuma suíte executada; nenhum arquivo de produto ou de teste editado. Evidência
produzida:

- Relatório na seção 7: A1 a A10 resolvidos e A11 encerrado por decisão humana; 7 achados novos, nenhum
  bloqueante (1 médio, B1; 6 baixos, B2 a B7); 1 pergunta condicionada ao humano (B2).
- Descoberta: `codebase-memory-mcp cli list_projects` devolveu `"projects": []`; a busca seguiu por `grep -n`
  em arquivo único, como prevê a skill `code-explorer-priority`.
- Textos verbatim do plano comparados por script: linha 88 e linha 81 idênticas; 6.1.2 e 6.1.7 com duas
  diferenças; item 5 do curador e parágrafo do Framework iguais entre a 6.1.7 e as Tasks 6 e 5; frase do passo
  7.3 igual na Task 5 e no passo 5 da Task 7; largura máxima dos blocos de 111 colunas; nenhuma linha do plano
  acima de 120 colunas.
- Testes existentes: as cinco substituições simuladas em memória e comparadas, por AST, com os literais das
  asserções `in` e `not in` de todos os arquivos de `tests/` que leem os artefatos alterados. Só três asserções
  mudam de estado, as previstas na Task 1.
- Guard de agnosticismo (`FORBIDDEN_CONCEPTS` e `FORBIDDEN_BRANCHES`) aplicado por script ao texto novo do
  template e ao item 5 do curador: sem casamento.
- Guard planejado (Task 2) aplicado por script aos quatro arquivos de `docs/changes/`: o registro de 2026-12-16
  passa em todas as regras; os de 2026-10-26 e 2026-11-15 ficam fora da vigência e falhariam; o `README.md` do
  índice fica fora.
- Pirâmide: por AST, repo com 1112 `unit`, 112 `integration` e 29 `agent_eval` (1253 funções em 105 arquivos);
  por coleta, 1421 itens (1270, 120 e 31); escopo com 194 itens coletados, todos `unit`.
- Histórico do git: `git show --stat` confirma que `2ffda447` e `117d7bc5` reescreveram o registro de
  2026-12-16 depois de escrito (base do A11, já decidido).

Evidências (rev):
- [x] Artefato lido: `plan/registro-alteracoes-criterios-objetivos.md` (seções 1 a 9) e os trechos pertinentes de
      `docs/README.md`, do template `doc-readme-template.md`, do Framework, dos prompts do `curador-produto`, do
      `devflow` e do `eng-software`, dos quatro arquivos de `docs/changes/` e dos testes que leem esses arquivos.
- [x] Plano ou insumos originais recebidos consultados: sim (seção 1, P1 a P6 e D0 a D5).
- [x] Checklist integrativo: 10 dimensões, 7 aplicáveis verificadas (cobertura de testes, documentação,
      especificação, validação humana, aderência ao plano, cobertura do escopo, contradições e lacunas) e 3 não
      aplicáveis (banco de dados, segurança e interface visual); mais a pirâmide de testes do `rev`.
- [x] Achados encontrados: 7 novos no total, 0 bloqueantes.
- [x] Testes executados: 0 (suíte proibida na revisão; só coleta e scripts de leitura).

## 9. Histórico

- 2026-12-16: `devflow` (`glm-5.4`): inicialização do ciclo. Verificação das Diretrizes (`curador-produto`,
  `glm-5.3-flash`, `medium`): `OK`. Escopo confirmado pelo humano. Plano criado com `Status: PLANEJAMENTO`.
- 2026-12-16: `curador-produto` (`glm-5.3-flash`, `medium`): proposta da regra do Registro de Alterações escrita
  na seção 6.1 (P1), pendente de validação humana.
- 2026-12-16: `curador-produto` (`glm-5.3-flash`, `medium`): decisões D1 (teto de 50 linhas) e D2 (só seres
  humanos) aplicadas à seção 6.1; Q3 e Q4 encerradas; sem pergunta pendente.
- 2026-12-16: `eng-software` (`glm-5.3-flash`, `medium`): plano de implementação escrito na seção 6.2
  (8 tasks, checkpoint bloqueador de validação humana antes de commit); atualização de 3 testes
  existentes registrada como mudança de spec; pendência P2 registrada na 5.1 e devolvida ao `devflow`.
- 2026-12-16: `eng-software` (`glm-5.3-flash`, `medium`): seção 6.2 atualizada com D3 (teto no template
  como padrão personalizável), D4 (dono e ordem dos commits) e os três ajustes do `qa` (6.3.2) na Task 2
  (presença de `## Resumo` e `## Pessoas`, contagem por `\n`, hash até 64); risco da P2 removido;
  nenhuma contradição com o aprovado pelo humano; nada fora da seção 6.2, da subseção 8.2 e deste
  histórico foi alterado.
- 2026-12-16: `qa` (`glm-5.3-flash`, `medium`): plano de testes escrito na seção 6.3 (cobertura por
  critério, revisão do desenho das Tasks 1 e 2 com 3 ajustes recomendados ao `eng-software`, fase de
  Testes definida nos dois níveis, roteiro manual de 5 itens e pirâmide por AST). Suíte meta de
  `testes-produto/tests/` não roda neste ciclo: nenhum script de `testes-produto/` muda. Nenhuma
  suíte executada; nada fora da seção 6.3, da subseção 8.3 e deste histórico foi alterado.
- 2026-12-16: `qa` (`glm-5.3-flash`, `medium`): ajustes da revisão do plano (A4 e A8) aplicados à
  seção 6.3: cobertura das oito frases atribuída à Task 1, desenho do guard registrado como aceito
  (hash com letra de `a` a `f` e case-insensitive, evidência ignora acento, contagem com a última
  linha sem newline, um fixture por caso), roteiro manual com o passo 7.3 do Framework e a linha 81
  do template, pirâmide revisada para 13 `unit` novos. Nenhuma suíte executada.
- 2026-12-16: `rev` (`glm-5.4`, `high`): revisão do plano concluída na seção 7; veredicto bloqueado. 11 achados:
  2 bloqueantes (validação de agentes e workflow antes da aplicação; D4 contra as regras de commit dos
  agentes), 4 médios e 5 baixos. Perguntas P3 a P6 registradas na 5.1; evidências na 8.4. Pirâmide dentro das
  faixas. Nada fora das seções 5.1, 7 e 8.4 e deste histórico foi alterado.
- 2026-12-16: `eng-software` (`glm-5.3-flash`, `medium`): seção 6.2 corrigida pelos achados A1, A2, A3, A4,
  A6, A8 e A10a: Checkpoint V de validação humana dos textos verbatim antes da aplicação (Tasks 3 a 7
  bloqueadas); textos verbatim das Tasks 5 a 7 escritos na 6.2 (parágrafo e passo 7.3 do Framework, item 5
  do curador, passo 5 do devflow); Task 1 com quatro testes (RED de quatro; versão de commit 1 com asserção
  tolerante); Task 5 cobre o passo 7.3 do Framework; Task 4 aplica o texto verbatim da 6.1.7 na seção e na
  linha 81 do template; Task 2 com os refinamentos do A8; Task 8 com sete commits, dono, ordem e testes por
  commit; 8.2 corrigida (P2 resolvida pela D3). Nada fora da seção 6.2, da subseção 8.2 e deste histórico
  foi alterado.
- 2026-12-16: `curador-produto` (`glm-5.3-flash`, `medium`): correção da 6.1 pelos achados A5, A7 e A9 (D3
  aplicada ao espelho do template com texto verbatim; P6/A11 intocado, pendente do humano). Nada fora da
  seção 6.1, da subseção 8.1 e deste histórico foi alterado.
- 2026-12-17: `devflow` (`glm-5.4`): P6 decidida pelo humano; a frase "Depois de escrito, não é editado" fica
  absoluta, sem exceção (motivo registrado na 5.1). 2ª rodada da revisão do plano convocada pela regra do Fluxo
  (bloqueante corrigido na primeira revisão); instância R2 registrada na seção 4. Observação: há na árvore o
  plano de outra sessão (`plan/seguranca-links-threat-model.md`), fora deste ciclo; os agentes deste ciclo não
  o editam nem o incluem em stage.
- 2026-12-17: `rev` (`glm-5.4`, `high`): 2ª rodada da revisão do plano concluída na seção 7; veredicto não
  bloqueado (aprovado com melhorias opcionais). A1 a A10 resolvidos; A11 encerrado pela decisão humana da P6.
  7 achados novos: 1 médio (estado do arquivo de testes de docs e executor da verificação da Task 3) e 6
  baixos. Uma pergunta condicionada ao humano (evidência de commit verde, B2). Pirâmide dentro das faixas.
  Evidências na 8.5. Nada fora das seções 7, 8.5 e deste histórico foi alterado.
- 2026-12-17: `devflow` (`glm-5.4`): 2ª rodada roteada sem pergunta obrigatória ao humano. B2 decidido pelo
  `devflow` (manter a regressão completa por árvore de commit; regra e custo voltam ao humano com o plano).
  Correções B1, B2, B4, B7a e Task 2 do B6 para o `eng-software` (E2, instância nova); B3, B7c e B7d para o
  `curador-produto` (V1, reuso 4); B5 e B6 para o `qa` (Q1, reuso 2); B7b, B7e e B7f aplicados aqui mesmo
  (5.1 e seção 4). Pendente com o humano depois das correções: decisão sobre a 3ª rodada de revisão (achado
  médio em rodada posterior à primeira).
- 2026-12-17: `curador-produto` (`glm-5.3-flash`, `medium`): correção da 6.1 pelos achados B3, B7c e B7d da 2ª
  rodada (segunda edição do Framework com o texto verbatim do passo 7.3 na 6.1.7; intervalo do passo 5 do
  `devflow` corrigido para 607-616; pendência do Checkpoint V registrada na 6.1.8; nota da P6 decidida na 8.1).
  Nada fora da seção 6.1, da subseção 8.1 e deste histórico foi alterado.
- 2026-12-17: `eng-software` (`glm-5.3-flash`, `medium`): seção 6.2 corrigida pelos achados B1, B2, B4, B7a e
  pela parte da Task 2 do B6 da 2ª rodada. B1: versão final do arquivo de testes de docs vigente no worktree
  desde o fim da Task 1; versão de commit 1 guardada em cópia temporária fora do repo, usada só na preparação
  do commit 1, com conduta em falha descrita; cópias removidas após o commit 3; Verification da Task 3, testes
  do commit 2 e guard sobre o registro da finalização atribuídos ao `eng-software`. B2: regressão completa por
  árvore, antes de cada commit, como evidência única (aceite e Verification repetem a regra); listas "Testes
  antes" completadas com os leitores conferidos no repo. B4: Checkpoint V nas Tasks 6 e 7; Task 3 sem
  dependência circular do commit. B7a: lista dos agentes vai ao humano antes da aplicação, com os textos
  verbatim (Checkpoint V); Checkpoint B confirma o diff. B6: caso de registro sem `## Resumo` com função de
  teste e fixture próprios na Task 2 (14 `unit` novos no guard; 6.3.5 a atualizar pelo `qa`). Nada fora da
  seção 6.2, da subseção 8.2 e deste histórico foi alterado.
- 2026-12-17: `qa` (`glm-5.3-flash`, `medium`): lacunas B5 e B6 da 2ª rodada aplicadas à seção 6.3. B5: critério
  "cada linha do registro dentro de 120 colunas" registrado como sem automação na 6.3.1 e conferido no roteiro
  manual (6.3.4, item 4 ampliado com as linhas dos registros vigentes); guard de largura só com pedido do humano.
  B6: caso novo na 6.3.2, registro sem `## Resumo` com `## Pessoas` falha, fixture próprio. 6.3.5 revisada para
  14 `unit` novos (13 fixtures + 1 de registros vigentes): repo estimado 1267 testes, 1126 `unit` (88.9%);
  escopo 208, 100% `unit`. Nenhuma suíte executada; nada fora da seção 6.3, da subseção 8.3 e deste histórico
  foi alterado.
- 2026-12-17: `devflow` (`glm-5.4`): correções da 2ª rodada recebidas (E2, instância nova; V1, reuso 4; Q1,
  reuso 2) e conferidas; as três entradas de histórico estão presentes; linha da seção 4 acima de 120 colunas
  corrigida. O humano dispensou a 3ª rodada da revisão do plano ("seguir"; D6). `Status` posto em
  `REVISÃO DO PLANO`, com atraso: as duas rodadas de revisão ocorreram ainda com o status anterior. Próximo
  passo: Checkpoint V (textos verbatim na conversa) e apresentação do plano para aprovação.
- 2026-12-17: `devflow` (`glm-5.4`): Checkpoint V cumprido na conversa antes da Construção. Parte 1: linha da
  tabela e seção da regra em `docs/README.md` (humano: "ok"). Parte 2: espelhos, com dois itens do template,
  parágrafo e trecho do passo 7.3 do Framework, item 5 do prompt do `curador-produto` e a mesma troca no passo 5
  do prompt do `devflow` (humano: "sim"). Plano apresentado em linguagem comum (o que o guard exige, ordem da
  construção, sete commits com regressão completa, fora do escopo e riscos) e aprovado pelo humano ("pode
  iniciar."; D7). `Status: CONSTRUÇÃO`. Instâncias E3 e C1 registradas na seção 4.
- 2026-12-17: `eng-software` (`glm-5.3-flash`, `low`): Tasks 1 e 2 executadas (evidências na 10.1). Task 1:
  quatro testes existentes no estado final, RED de quatro confirmado contra docs e prompts atuais; cópias da
  versão final e da versão de commit 1 guardadas fora do repo, versão final vigente no worktree. Task 2: guard
  de vigência em ciclo red-green por fixtures sintéticos, verde contra os registros reais de `docs/changes/`.
  Checkpoint A cumprido (RED de quatro; guard verde; revisão do plano já concluída antes da Construção).
  Tasks 3 a 7 não aplicadas: nada em `docs/README.md`, Framework, template ou prompts. Sem commit, sem push.
  Nada fora dos três arquivos de teste, da seção 10 e deste histórico foi alterado.
- 2026-12-17: `curador-produto` (`glm-5.3-flash`, `low`): Task 3 executada (evidências na 10.2): linha 88 da
  tabela e seção `###### Registro de Alterações` de `docs/README.md` com o texto verbatim validado no
  Checkpoint V, parte 1. Sem commit (o commit 2 da Task 8 acontece depois do Checkpoint B), sem `pytest`
  (verificação com o `eng-software`). Nada fora de `docs/README.md`, da seção 10.2 e deste histórico foi
  alterado.
- 2026-12-17: `eng-software` (`glm-5.3-flash`, `low`): Tasks 4 a 7 executadas (evidências na 10.3): template,
  Framework e os dois prompts com os textos verbatim validados no Checkpoint V, parte 2. Suíte relacionada
  verde: 234 passed (`-m unit`, versão final do arquivo de testes), inclusive os quatro testes antes em RED.
  Checkpoint após as Tasks 1-2 marcado como cumprido. Sem commit, sem push; Checkpoint B pendente.
- 2026-12-18: `eng-software` (`glm-5.3-flash`, `medium`): correção do detector de hash do guard, achado do
  `devflow` na conferência do diff antes do Checkpoint B (falso positivo com palavra de 7 letras só com
  a, b, c, d, e, f): o token agora exige dígito e letra de `a` a `f`; typo do comentário de vigência
  corrigido; 2 fixtures novos; ajuste de desenho registrado na 6.3.2; cópias final e commit1 regeradas
   (passos 1 a 4 da Task 1); evidências na 10.4. Suíte dos 13 arquivos verde (`236 passed`, `-m unit`).
   Nada fora do arquivo do guard, da 6.3.2, da 10.4 e deste histórico foi alterado; sem commit, sem push.
- 2026-12-18: `devflow` (`glm-5.4`): retorno da Construção recebido (Tasks 1 a 7 aplicadas). Conferência
  própria para o Checkpoint B: os seis blocos de texto verbatim do plano (linha da tabela, seção da regra,
  seção e linha do template, item do curador, passo 5 do `devflow`) e o parágrafo e o trecho do passo 7.3
  do Framework (Task 5) são idênticos aos aplicados nos arquivos; `git status` com os oito arquivos
  previstos e os dois planos untracked (o de outra sessão intocado). Checkpoint B apresentado ao humano
  na conversa; aguardando o aval antes da Task 8.
- 2026-12-18: `devflow` (`glm-5.4`): Checkpoint B cumprido. O humano aprovou o diff ("aprovo."; D8). Task 8
  liberada: primeira retomada da E3 cobre o commit 1 e a regressão da árvore do commit 2; o commit 2 é da
  C1 (`curador-produto`); commits 3 a 7 voltam à E3.
- 2026-12-18: `devflow` (`glm-5.4`): impedimento da E3 na árvore do commit 1 (`-m agent_eval` com 31 erros de
  preparação) levado ao humano como P7. Decisão do humano: "sim" (D9): commits com `-m all` nas sete árvores e
  impedimento registrado. Task 8 retomada com a E3.
- 2026-12-18: `eng-software` (`glm-5.3-flash`, `low`): primeira retomada da E3 da Task 8 (evidências na
  10.5): Checkpoint B marcado cumprido; árvore do commit 1 preparada (versão commit 1 do arquivo de
  testes, stash dos sete caminhos, planos fora do stash por desvio registrado); cheque rápido e `-m all`
  verdes; `-m agent_eval` bloqueado por pré-requisito (Docker rootless não alcançado pelo fixture e
  `opencode serve` falhando no container). Sem commit, sem skip: árvore devolvida ao estado completo
  (oito arquivos modificados e dois planos untracked) e retorno para decisão.
- 2026-12-18: `eng-software` (`glm-5.3-flash`, `low`): segunda retomada da E3 da Task 8, primeira parte
  (evidências na 10.6): commit 1 executado com regressão completa `-m all` verde na árvore, conforme a
  D9 (`-m agent_eval` dispensado); árvore do commit 2 preparada e validada com cheque rápido e `-m all`
   verdes; devolução completa conferida. Pendente: commit 2 (dono: `curador-produto`) e commits 3 a 7.
- 2026-12-18: `devflow` (`glm-5.4`): commit 1 `4a078334` conferido localmente (um arquivo, 282 inserções; stashes
  antigos de `master` intactos; cópia final idêntica ao worktree). Nota de registro: depois do commit 1, o
  arquivo de testes aparece como modificado em relação ao `HEAD` (versão final no worktree contra a versão de
  commit 1), portanto o worktree tem oito arquivos modificados e dois planos untracked. Decisão de instância:
  reutilizar a C1 para o commit 2 (mesmo artefato `docs/README.md`, contexto curto e confiável); commits 3 a 7
  voltam à E3 pela mesma chave.
- 2026-12-18: `curador-produto` (`glm-5.3-flash`, `low`): commit 2 da Task 8 executado (evidências na 10.7):
  diff de `docs/README.md` conferido contra a 10.2 (exatamente as duas edições da Task 3, validadas no
  Checkpoint V e no B); stage só de `docs/README.md` por caminho explícito; commit `13047430`
  (`docs(readme): define critérios objetivos para o registro de alterações`), um arquivo, sem push. `pytest`
   não rodado por mim (evidência da árvore do commit 2 na 10.6, pelo `eng-software`). Nada fora de
   `docs/README.md` (já commitado), da 10.7 e deste histórico foi alterado.
- 2026-12-18: `devflow` (`glm-5.4`): commit 2 `13047430` conferido localmente (um arquivo, 25 inserções e 13
  remoções; `HEAD` = `13047430`; sete arquivos modificados e dois planos untracked; stashes antigos de `master`
  intactos; nenhuma linha do plano acima de 120 colunas). Decisão de instância: reutilizar a E3 pela mesma chave
  para os commits 3 a 7, em duas retomadas (3 a 5 e, depois dos registros, 6 e 7), por causa do volume de
  regressões completas (cinco execuções de `-m all`, cerca de 5 minutos cada).
- 2026-12-18: `eng-software` (`glm-5.3-flash`, `low`): segunda parte da Task 8 na E3 (evidências na 10.8):
  commits 3 (`2ff25ec0`, versão final do arquivo de testes de docs), 4 (`202b6e56`, Framework) e 5
  (`a14fc356`, template), cada um com cheque rápido e `-m all` verde na própria árvore, antes dele; cópias
  de `/tmp/opencode/` removidas após o commit 3; stashes temporários consumidos pelos pops e os antigos de
   `master` intocados. Pendente: commits 6 e 7 na próxima retomada.
- 2026-12-18: `devflow` (`glm-5.4`): commits 3 (`2ff25ec0`), 4 (`202b6e56`) e 5 (`a14fc356`) conferidos
  localmente (um arquivo por commit, 8, 13 e 25 inserções; `HEAD` = `a14fc356`, cinco commits à frente de
  `origin/master-nova`, sem push; quatro arquivos modificados e dois planos untracked; cópias de
  `/tmp/opencode/` removidas; stashes antigos de `master` intactos; nenhuma linha do plano acima de 120
  colunas). E3 retomada pela mesma chave para os commits 6 e 7.
- 2026-12-18: `eng-software` (`glm-5.3-flash`, `low`): terceira parte da Task 8 na E3 (evidências na 10.9):
  commit 6 (`0783f5da`, os dois prompts com os dois arquivos de teste dos prompts, cheque rápido 200/200) e
  commit 7 (checkpoint deste plano), cada um com `-m all` verde na própria árvore, antes dele; Task 8
  encerrada com os sete commits completos, sem push e sem skip silencioso. Restam do ciclo as fases de
  Testes e Finalização.

## 10. Evidências de Testes — CONSTRUÇÃO

### 10.1 Tasks 1 e 2 (eng-software, 2026-12-17)

**Comandos executados (`.venv/bin/pytest`, checkout atual):**

1. `.venv/bin/pytest tests/docs/test_registro_alteracoes.py tests/agents/test_curador_produto.py
   tests/agents/test_review_suites_gate.py -m unit`, após a Task 1 (testes no estado final, docs e prompts
   ainda antigos): `4 failed, 81 passed`. RED exatamente nos quatro testes alterados
   (`test_spec_table_declares_change_record_element`,
   `test_documentation_rules_declare_change_record_section`,
   `test_curador_produto_waits_for_caller_before_revalidation_or_deletion`,
   `test_finalization_authorization_handles_change_record_branches`); nenhum outro teste quebrou.
2. Mesma seleção após os testes sintéticos do guard, antes da função existir: `15 failed, 2 passed` no arquivo
   de docs. RED confirmado nos 13 testes sintéticos (`NameError`, função de validação ainda inexistente) e nos
   dois testes de frase.
3. Mesma seleção com a função de validação implementada e o teste dos registros reais acrescentado:
   `4 failed, 95 passed`. GREEN do guard: 14 testes novos verdes, incluindo
   `test_registros_vigentes_passam_no_guard` contra os três registros reais de `docs/changes/` (só o registro
   de 2026-12-16 entra na vigência; os de 2026-10-26 e 2026-11-15 ficam fora pela data de corte). Os 4 RED
   seguem nos quatro testes da Task 1, contra docs e prompts ainda não alterados.

**Cópias temporárias (fora do repo):**

- `/tmp/opencode/test_registro_alteracoes.final.py` (versão final; vigente no worktree até o commit 3).
- `/tmp/opencode/test_registro_alteracoes.commit1.py` (versão de commit 1: asserção da linha da tabela
  tolerante às duas redações, proteção com as seis frases antigas, guard intacto; sintaxe conferida por
  `python -m py_compile`). Usada só na preparação do commit 1 (Task 8); ambas removidas após o commit 3.

**Contagem de testes novos:** 14 `unit` (13 fixtures sintéticos + 1 de registros vigentes), conforme a 6.3.5.
A Task 1 não cria teste: altera os quatro existentes como spec registrada no planejamento.

**Ficou sem automação (por desenho aceito na 6.3.1):** largura de linha do registro; pessoa humana na
aplicação do registro; linha "Encerrado em AAAA-MM-DD."; título curto e estilo sintético; linha final
apontando o plano no histórico do git; formato da entrada do índice de `docs/changes/`. Verificação manual
no roteiro da 6.3.4 e conferência do curador na finalização.

**Checklist de evidências:**

- [x] Testes novos: 14 criados (sintéticos todos falharam antes da função: `NameError`).
- [x] Testes totais da seleção: 99 executados (`4 failed` de RED esperado + 95 passed); guard verde.
- [x] Análise estática: `python -m py_compile` na cópia de commit 1 (sem erro); sem lint de projeto
  bloqueante para testes nesta rodada (`ruff` roda no agregador na fase de Testes).
- [x] Regressão incremental: sim, pytest rodado após cada passo (Task 1, RED sintético, GREEN da função,
  registros reais).
- [x] Decisão recebida de quem o acionou: escopo fixado pelo `devflow` (só Tasks 1 e 2; Checkpoint B e
  Tasks 3 a 7 na próxima rodada).

### 10.2 Task 3 (curador-produto, 2026-12-17)

Tarefa de Construção (execução pontual, D5), sem `pytest` (verificação de teste atribuída ao
`eng-software`). Aplicado em `docs/README.md` o texto validado pelo humano no Checkpoint V, parte 1:

- **Linha 88 da tabela de Elementos de Especificação (6.1.1):** "Markdown curto por ciclo + índice"
  substituído por "Markdown de até 50 linhas por ciclo + índice". As demais células intactas.
- **Seção `###### Registro de Alterações` (6.1.2):** texto antigo (14 linhas) substituído pelo texto
  verbatim da 6.1.2 (26 linhas); a seção agora ocupa as linhas 252-277 do arquivo (278 linhas no total).
- Nenhuma outra linha do arquivo mudou.

**Conferências feitas (sem pytest):**

- Releitura do trecho editado contra a 6.1.1 e a 6.1.2: texto idêntico, caractere a caractere; nenhuma
  divergência entre o texto validado e o estado do arquivo encontrado (a seção antiga esperada pela 6.1.2
  estava presente e foi substituída integralmente).
- Largura de linha: filtro de linhas acima de 120 colunas sobre `docs/README.md` retorna só quatro linhas
  pré-existentes (20, 23, 76 e 81, tabelas fora do trecho editado); nenhuma linha nova passa do teto.
- Links: a seção editada não contém link Markdown e a linha 88 não contém link; nenhum link pôde quebrar.
  O caminho `docs/changes/` citado no texto é literal da regra, não link.
- `git diff --stat`: quatro arquivos modificados na árvore; só `docs/README.md` mudou por minha ação
  (os três arquivos de teste vieram do `eng-software`, Tasks 1 e 2, evidência na 10.1). Sem commit, sem
  stage, sem push; o commit deste arquivo é o commit 2 da Task 8, depois do Checkpoint B.

### 10.3 Tasks 4 a 7 e suíte relacionada (eng-software, 2026-12-17)

Aplicação dos textos verbatim validados pelo humano no Checkpoint V, parte 2. Antes de editar, cada
trecho alvo foi relido no arquivo e conferido contra o pressuposto da task (todas as âncoras presentes,
nenhuma divergência). Skill `writing-for-agents` carregada antes das edições em prompts (nenhuma decisão
de redação: texto aplicado caractere a caractere).

- `harness-conf/templates/doc-readme-template.md` (Task 4): seção `###### Registro de Alterações`
  (linhas 207-219, 12 linhas) substituída pelo texto verbatim da 6.1.7 (31 linhas; D3 aplicada: teto como
  "Padrão personalizável deste template", `docs/changes/` como recomendação) e linha 81 da tabela trocada
  para "Markdown de até 50 linhas por ciclo + índice". Índice da linha 27 intocado.
- `docs/specs/framework-desenvolvimento-agentico.md` (Task 5): segundo parágrafo da seção
  `### Registro de alterações` (linhas 66-71) substituído pelo parágrafo verbatim (linhas 66-72 no
  arquivo novo); primeiro parágrafo intacto. Passo 7.3 (linhas 644-651): trecho "registro curto"
  substituído pela redação nova, com "conferir tamanho e conteúdo proibido antes de commitar". As 19
  linhas acima de 120 colunas do arquivo são pré-existentes e nenhuma linha adicionada passa do teto.
- `harness-conf/agents/curador-produto.md` (Task 6): item 5 da finalização (linhas 340-342, 3 linhas)
  substituído pelo texto verbatim (5 linhas).
- `harness-conf/agents/devflow.md` (Task 7): passo 5 da finalização (linhas 607-616, 10 linhas)
  substituído pelo texto verbatim (12 linhas); demais frases do passo preservadas.

**Suíte relacionada** (lista da 6.3.3 mais os arquivos das listas "Testes antes" dos commits 4 a 6 da
Task 8: `test_framework_anchors.py`, `test_validacao_especificacao_framework.py`,
`test_question_orchestration_adoption.py`, `test_validacao_especificacao_prompts.py`), com a versão
final do arquivo de testes:

```text
.venv/bin/pytest tests/docs/test_registro_alteracoes.py \
  tests/agents/test_curador_produto.py tests/agents/test_review_suites_gate.py \
  tests/scaffold/test_mapa_produto.py tests/agents/test_devflow.py \
  tests/agents/test_agnosticismo_agentes.py tests/agents/test_executores_instrucoes.py \
  tests/agents/test_line_width.py tests/agents/test_workflow_consistency.py \
  tests/agents/test_framework_anchors.py tests/agents/test_validacao_especificacao_framework.py \
  tests/agents/test_question_orchestration_adoption.py \
  tests/agents/test_validacao_especificacao_prompts.py -m unit -q
```

**Saída resumida:** `234 passed in 4.04s`. Os quatro testes antes em RED passaram
(`test_spec_table_declares_change_record_element`,
`test_documentation_rules_declare_change_record_section`,
`test_curador_produto_waits_for_caller_before_revalidation_or_deletion`,
`test_finalization_authorization_handles_change_record_branches`).

**Conferências de git:** `git status --short` e `git diff --stat` com exatamente os oito arquivos
previstos (três de teste, `docs/README.md` da Task 3, template, Framework e dois prompts) e os dois
planos untracked; `git diff --check` sem conflito de whitespace. Sem `git add`, sem commit, sem stash,
sem push.

**Checklist de evidências:**

- [x] Testes novos: 0 nesta rodada (Tasks 4 a 7 aplicam só textos de especificação).
- [x] Testes totais da seleção: 234 executados, 234 passed, 0 failed.
- [x] Análise estática: largura de linha conferida por `awk` nos quatro arquivos editados (0 linhas
  novas acima de 120 colunas; as 19 do Framework são pré-existentes); `git diff --check` limpo.
- [x] Regressão incremental: suíte única relacionada após a aplicação das quatro tasks.
- [x] Decisão recebida de quem o acionou: textos verbatim aprovados no Checkpoint V (parte 2, "sim");
  plano aprovado ("pode iniciar."); escopo da rodada fixado pelo `devflow` (Tasks 4 a 7 + suíte).

### 10.4 Correção do detector de hash (eng-software, 2026-12-18)

Correção do achado do `devflow` na conferência do diff, antes do Checkpoint B. Falso positivo confirmado
em TDD: fixture novo com "acabada" falhou no detector antigo, acusando `possível hash: 'acabada'`, e
passou depois do ajuste. Alterações em `tests/docs/test_registro_alteracoes.py`:

- **Detector de hash endurecido**, regra do produto mantida (nenhum hash de commit no registro): o token
  de 7 a 64 caracteres agora exige ao menos um dígito E ao menos uma letra de `a` a `f`. Comentário do
  detector atualizado; número inteiro longo segue passando e a palavra comum sem dígito deixa de casar.
- **Typo do comentário de vigência** corrigido: "posterior ou igual à corte" passou a "posterior ou
  igual ao corte".
- **Fixtures novos (2):** `test_palavra_sem_digito_nao_e_hash` ("acabada" em registro limpo passa) e
  `test_hash_de_40_caracteres_falha` (hash de 40 caracteres com dígito falha; passa antes e depois do
  ajuste, pois ambos os detectores o acusam: prova que a exigência de dígito não abre lacuna na faixa
  ampliada). O caso hash de 7 caracteres com dígito segue provado pelos fixtures existentes
  `test_hash_hexadecimal_falha` (`a3f9c2e`) e `test_hash_em_maiusculas_falha` (`A3F9C2E`), verdes com o
  detector novo.

**Suíte relacionada** (mesmos 13 arquivos da 10.3), `-m unit`: `236 passed` (234 da rodada anterior +
os 2 fixtures novos). Nenhum teste de fora do arquivo alterado.

**Cópias regeradas (passos 1 a 4 da Task 1):** `/tmp/opencode/test_registro_alteracoes.final.py`
(idêntica ao worktree, conferida por `cmp`) e `/tmp/opencode/test_registro_alteracoes.commit1.py`
(mesma lógica do guard corrigido; asserção da linha da tabela tolerante às duas redações; só as seis
frases antigas; sintaxe conferida por `python -m py_compile`). A versão final segue vigente no
worktree; as cópias mantêm o destino previsto na Task 8 e são removidas após o commit 3.

**Análise estática:** `ruff check` no arquivo, limpo; nenhuma linha nova acima de 88 colunas (limite do
ruff) nem de 120 (limite Markdown do repo), conferida por filtro de largura.

**Checklist de evidências:**

- [x] Testes novos: 2 criados; o fixture de comportamento novo ("acabada") falhou antes do ajuste do
      detector; o de 40 caracteres guarda regressão da faixa ampliada.
- [x] Testes totais da seleção: 236 executados, 236 passed, 0 failed; arquivo do guard com 20 `unit`.
- [x] Análise estática: ruff limpo; largura dentro dos dois tetos.
- [x] Regressão incremental: suíte do arquivo após cada passo (fixtures no RED; detector no GREEN) e
      suíte dos 13 arquivos ao fim.
- [x] Decisão recebida de quem o acionou: endurecer o detector exigindo dígito e letra de `a` a `f`
      (achado do `devflow`); não alterar `docs/README.md`; nada commitado.

### 10.5 Commit 1 e árvore do commit 2 (eng-software, 2026-12-18)

Primeira retomada da E3 da Task 8. **Nenhum commit realizado:** a regressão `-m agent_eval` da
árvore do commit 1 falhou por pré-requisito ambiental, e a conduta acordada determina devolver a
árvore ao estado completo e retornar para decisão sem commitar.

**Checkpoint B:** dois itens marcados como cumpridos (D8, aprovação do humano em 2026-12-18).

**Árvore do commit 1 (preparação):**
- `cp /tmp/opencode/test_registro_alteracoes.commit1.py tests/docs/test_registro_alteracoes.py`.
- `git stash push -m task8-commit1` com os sete caminhos rastreados alterados explicitamente
  (`docs/README.md`, Framework, `curador-produto.md`, `devflow.md`, template,
  `tests/agents/test_curador_produto.py`, `tests/agents/test_review_suites_gate.py`).
  **Desvio da letra da Task 8:** o stash NÃO incluiu o plano deste ciclo
  (`plan/registro-alteracoes-criterios-objetivos.md`): ele é untracked e o `devflow` pode editá-lo
  durante a execução; o plano da outra sessão (`plan/seguranca-links-threat-model.md`) ficou
  intocado, como a Task 8 já exigia. Nenhum plano entrou em stash.
- `git status` pós-preparação: só `tests/docs/test_registro_alteracoes.py` modificado e os dois
  planos untracked.

**Execuções na árvore do commit 1:**
- Cheque rápido: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py -m unit` →
  `20 passed in 0.59s`.
- Regressão `-m all`: `1404 passed, 2 skipped, 31 deselected in 314.60s` (os 2 skips são os
  marcadores de plataforma `requires_windows` declarados nos próprios testes).
- Regressão `-m agent_eval`: FALHOU no setup, `31 errors in 436.36s` (e `284.72s` na repetição com
  `DOCKER_HOST`). Diagnóstico: o Docker daemon do ambiente roda em modo rootless no socket
  `unix:///run/user/1000/docker.sock` (contexto `rootless`); o fixture dos testes de integração
  procura `unix:///var/run/docker.sock` e, mesmo com `DOCKER_HOST` apontado ao socket correto, os
  containers sobem mas o `opencode serve` dentro do container falha na inicialização, imprimindo o
  USAGE do comando e a mensagem "Instale/inicie Docker e execute novamente os testes OpenCode"
  (exemplo: `ERROR tests/integration/test_skills_activation.py::test_test_driven_development_skill_has_tdd_trigger`).
  Pré-requisito do `agent_eval` indisponível; sem skip, sem ignore. Não há execução anterior de
  `agent_eval` registrada neste plano para comparação.

**Restauração do estado completo (sem commit):**
- `cp /tmp/opencode/test_registro_alteracoes.final.py tests/docs/test_registro_alteracoes.py`;
  `git stash pop` devolveu os sete caminhos; `cmp` confirmou o arquivo idêntico à cópia final.
- `git status` final: os oito arquivos modificados previstos e os dois planos untracked; nenhum
  estado intermediário.

**Checklist de evidências:**

- [ ] Testes novos: 0 (nenhum nesta etapa).
- [ ] Testes totais: cheque rápido 20/20 passed; `-m all` 1404/1404 passed (2 skips de plataforma);
      `-m agent_eval` bloqueado (31 erros de setup, pré-requisito ambiental).
- [ ] Análise estática: não aplicável nesta etapa (nenhum código novo).
- [ ] Regressão incremental: `-m all` rodado na árvore do commit 1 antes da tentativa de commit.
- [ ] Decisão recebida de quem o acionou: Checkpoint B aprovado pelo humano (D8); devolução para
      decisão sobre o pré-requisito do `agent_eval` antes do commit 1.
- [ ] Pendências: commit 1 (com regressão completa verde, inclusive `-m agent_eval`), árvore do
      commit 2, commits 2 a 7.

### 10.6 Commit 1 e árvore do commit 2, 2ª retomada (eng-software, 2026-12-18)

Segunda retomada da E3 da Task 8, primeira parte (passos 1 a 8). **Commit 1 realizado** com a
evidência de commit verde da D9: regressão completa `-m all` verde na árvore de cada commit, antes
dele; `-m agent_eval` não executado (dispensado pelo humano por impedimento de ambiente).

**Estado inicial conferido (passo 1):**
- `HEAD` = `117d7bc5`; oito arquivos modificados e os dois planos untracked, como previsto.
- `cmp /tmp/opencode/test_registro_alteracoes.final.py tests/docs/test_registro_alteracoes.py`
  sem diferença.
- `git stash list` com as duas entradas antigas em `master` (não tocadas, não removidas).

**Árvore do commit 1 (passo 2):** `cp` da cópia commit 1 para o arquivo de testes de docs e
`git stash push -m task8-commit1` com os sete caminhos rastreados alterados, por lista explícita.
`git status --short` pós-preparação: só ` M tests/docs/test_registro_alteracoes.py` e os dois
planos untracked. Nenhum plano entrou em stash.

**Execuções na árvore do commit 1 (passo 3):**
- Cheque rápido: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py -m unit` →
  `20 passed in 0.52s`.
- Regressão completa: `.venv/bin/pytest -m all` → `1404 passed, 2 skipped, 31 deselected in
  275.67s` (4m38s; os 2 skips são os marcadores de plataforma `requires_windows` declarados nos
  próprios testes). Verde, conforme o esperado.

**Commit 1 (passo 5):** stage só de `tests/docs/test_registro_alteracoes.py`
(`git diff --cached --name-only` conferido com um único caminho); commit
`4a078334` — `test(docs): adiciona guard de vigência do registro de alterações`
(`1 file changed, 282 insertions(+), 1 deletion(-)`), sem hook rejeitar, sem push. O branch
(`master-nova`) ficou 1 commit à frente de `origin/master-nova`.

**Árvore do commit 2 (passos 6 a 7):** `git stash pop` do stash `task8-commit1` devolveu os sete
caminhos; `git stash push -m task8-commit2` com os seis caminhos dos commits seguintes, por lista
explícita. `git status --short`: só ` M docs/README.md` e os dois planos untracked, como previsto.
Execuções:
- Cheque rápido: `.venv/bin/pytest tests/docs/test_registro_alteracoes.py
  tests/agents/test_workflow_consistency.py -m unit` → `52 passed in 2.55s`.
- Regressão completa: `.venv/bin/pytest -m all` → `1404 passed, 2 skipped, 31 deselected in
  271.15s` (4m34s). Verde, conforme o esperado. O commit 2 fica pronto para o `curador-produto`
  (C1), com a evidência gerada nesta árvore.

**Devolução completa (passo 8):** `git stash pop` do stash `task8-commit2` e `cp` da cópia final
para o arquivo de testes de docs; `cmp` sem diferença. `git status --short` final: sete arquivos
modificados (todos menos o arquivo de testes, já commitado) e os dois planos untracked; nenhum
estado intermediário. `git stash list` volta às duas entradas antigas em `master`; os stashes
temporários desta rodada foram consumidos pelos pops. As duas cópias de `/tmp/opencode/`
permanecem (saem depois do commit 3).

**Checklist de evidências:**

- [x] Testes novos: 0 (nenhum nesta etapa).
- [x] Testes totais: árvores dos commits 1 e 2 com `-m all` verde cada
      (1404/1404 passed, 2 skips de plataforma); cheques rápidos 20/20 e 52/52 passed.
- [x] Análise estática: não aplicável nesta etapa (nenhum código novo).
- [x] Regressão incremental: `-m all` rodado na árvore de cada commit, antes dele (D9;
      `-m agent_eval` não executado, dispensado pelo humano).
- [x] Decisão recebida de quem o acionou: D9 (2026-12-18), `-m agent_eval` dispensado por
      impedimento de ambiente; commits com `-m all` verde por árvore.
- [x] Pendências: commit 2 na árvore preparada (dono: `curador-produto`, com o `eng-software`
      rodando os testes); commits 3 a 7; remoção das cópias de `/tmp/opencode/` após o commit 3.

### 10.7 Commit 2 (curador-produto, 2026-12-18)

Retomada da C1 para o commit 2 da Task 8 (dono pela D4 reformulada: o `curador-produto` commita só
o arquivo que editou). Nenhum `pytest` nesta etapa: a evidência de commit verde da árvore do
commit 2 foi gerada pelo `eng-software` e está registrada na 10.6 (cheque rápido `52 passed`;
`-m all` com `1404 passed, 2 skipped`, 4m34s).

**Estado inicial conferido:** `git rev-parse --show-toplevel` na raiz do repo; `HEAD` = `4a078334`
em `master-nova` (commit 1, já realizado); `git status --short` com oito arquivos modificados e os
dois planos untracked, como o briefing indicou.

**Conferência do diff (passo da regra 1):** `git diff -- docs/README.md` mostra exatamente as duas
edições da Task 3, idênticas ao texto aplicado e registrado na 10.2 e validado pelo humano no
Checkpoint V e no Checkpoint B: linha 88 da tabela ("Markdown de até 50 linhas por ciclo + índice")
e seção `###### Registro de Alterações` substituída pelo texto da 6.1.2 (25 inserções, 13
exclusões). Nenhuma terceira edição no arquivo.

**Stage e commit:**
- `git add -- docs/README.md` (caminho explícito, sem curinga); `git diff --cached --name-only`
  com um único caminho (`docs/README.md`) e `git diff --cached --stat` igual ao diff integral.
- Commit `13047430` — `docs(readme): define critérios objetivos para o registro de alterações`
  (assunto único, Conventional Commits em PT-BR; sem `--no-verify`, sem push; hook não rejeitou).

**Conferências pós-commit:**
- `git show --stat HEAD`: um único arquivo (`docs/README.md`, `1 file changed, 25 insertions(+),
  13 deletions(-)`), mensagem igual à do commit.
- `git status --short`: sete arquivos modificados restantes (Framework, template, dois prompts,
  três arquivos de teste, todos do `eng-software` para os commits 3 a 7) e os dois planos
  untracked; nenhum arquivo do commit 2 sobrando; o plano de outra sessão intocado.

**Checklist de evidências:**

- [x] Testes novos: 0 (nenhum nesta etapa); teste não executado por mim, conforme a separação de
      papéis (evidência na 10.6).
- [x] Testes totais: herdados da árvore do commit 2 (10.6): `-m all` verde, `1404 passed,
      2 skipped`; a árvore do commit é a mesma validada.
- [x] Análise estática: não aplicável (nenhum código novo; só a especificação editada por mim).
- [x] Regressão incremental: cobertura completa da árvore do commit 2 feita pelo `eng-software`
      antes do commit, conforme a D9 (10.6).
- [x] Decisão recebida de quem o acionou: Checkpoint B cumprido pelo humano (diff validado);
      ordem de commit e mensagem sugeridas pelo `devflow`.
- [x] Pendências: commits 3 a 7 (`eng-software`); remoção das cópias de `/tmp/opencode/` após o
      commit 3.

### 10.8 Commits 3, 4 e 5 (eng-software, 2026-12-18)

Segunda parte da Task 8 na E3: commits 3 (versão final do arquivo de testes de docs), 4
(Framework) e 5 (template). Regra de evidência da D9: `.venv/bin/pytest -m all` verde na árvore
de cada commit, antes dele; `-m agent_eval` não executado.

**Estado inicial conferido:** `HEAD` = `13047430` (commit 2 do `curador-produto`); sete arquivos
modificados e dois planos untracked; `cmp` sem diferença entre a cópia final e o arquivo de
testes no worktree; os dois stashes antigos em `master` no lugar, intocados.

**Commit 3 — `2ff25ec0` (`test(docs): restringe as asserções do registro de alterações ao texto
novo`):**
- Árvore: `git stash push -m task8-commit3` com os seis caminhos dos commits seguintes, por lista
  explícita; `git status --short` com só o arquivo de testes modificado e os dois planos
  untracked. Nenhum plano em stash.
- Cheque rápido: `tests/docs/test_registro_alteracoes.py -m unit` → `20 passed in 2.63s`.
- Regressão: `-m all` → `1404 passed, 2 skipped, 31 deselected in 494.61s` (8m14s). Verde.
- Stage e commit por caminho explícito; nenhum hook rejeitou.
- Pós-commit: `git stash pop` devolveu os seis caminhos; as duas cópias de `/tmp/opencode/`
  (`test_registro_alteracoes.commit1.py` e `.final.py`) removidas e a ausência conferida por
  `ls`; `git status --short` com os seis arquivos modificados restantes e os dois planos.

**Commit 4 — `202b6e56` (`docs(framework): encurta o registro de alterações e o confere antes do
commit`):**
- Árvore: `git stash push -m task8-commit4` com os cinco caminhos restantes, exceto o Framework;
  `git status --short` com só o Framework modificado e os dois planos untracked.
- Cheque rápido: `test_devflow.py`, `test_framework_anchors.py`,
  `test_validacao_especificacao_framework.py`, `test_question_orchestration_adoption.py` e
  `test_workflow_consistency.py`, `-m unit` → `96 passed in 8.40s`.
- Regressão: `-m all` → `1404 passed, 2 skipped, 31 deselected in 378.82s` (6m18s). Verde.
- Stage e commit só do Framework; `git stash pop` devolveu os cinco caminhos.

**Commit 5 — `a14fc356` (`docs(templates): registra o teto do registro de alterações no template
de README`):**
- Árvore: `git stash push -m task8-commit5` com os quatro caminhos restantes; `git status
  --short` com só o template modificado e os dois planos untracked.
- Cheque rápido: `test_mapa_produto.py`, `test_agnosticismo_agentes.py`,
  `test_executores_instrucoes.py`, `test_line_width.py` e `test_curador_produto.py`, `-m unit` →
  `102 passed in 5.42s`.
- Regressão: `-m all` → `1404 passed, 2 skipped, 31 deselected in 373.32s` (6m13s). Verde.
- Stage e commit só do template; `git stash pop` devolveu os quatro caminhos.

**Estado final:** `git status --short` com quatro arquivos modificados (os dois prompts e os
dois arquivos de teste) e os dois planos untracked; `git stash list` volta às duas entradas
antigas em `master`, intocadas; branch `master-nova` 5 commits à frente de `origin/master-nova`,
sem push. Parada aqui: commits 6 e 7 ficam para a próxima retomada.

**Checklist de evidências:**

- [x] Testes novos: 0 (nenhum nesta etapa).
- [x] Testes totais: três árvores com `-m all` verde cada (1404/1404 passed, 2 skips de
      plataforma); cheques rápidos 20/20, 96/96 e 102/102 passed.
- [x] Análise estática: não aplicável nesta etapa (nenhum código novo); `test_line_width` verde
      no cheque rápido do commit 5.
- [x] Regressão incremental: `-m all` rodado na árvore de cada um dos três commits, antes dele.
- [x] Decisão recebida de quem o acionou: D9 mantida (`-m agent_eval` dispensado); escopo da
      retomada fixado pelo `devflow` (parar após o commit 5 e a devolução).
- [x] Pendências: commit 6 (os dois prompts com os dois arquivos de teste de prompts) e commit 7
      (checkpoint do plano, com a regressão completa na árvore final antes dele).

### 10.9 Commits 6 e 7 (eng-software, 2026-12-18)

Terceira parte da Task 8 na E3: commits 6 (os dois prompts com os testes dos prompts) e 7
(checkpoint do plano), os dois últimos do ciclo. Regra de evidência da D9 mantida:
`.venv/bin/pytest -m all` verde na árvore de cada commit, antes dele; `-m agent_eval` não
executado.

**Estado inicial conferido:** `HEAD` = `a14fc356`; exatamente os quatro arquivos modificados e
os dois planos untracked; os dois stashes antigos em `master` no lugar, intocados. Nenhum stash
foi necessário nesta etapa.

**Commit 6 — `0783f5da` (`docs(agentes): encurta o registro de alterações nos prompts do
curador e do devflow`):**
- Cheque rápido: `test_curador_produto.py`, `test_review_suites_gate.py`,
  `test_agnosticismo_agentes.py`, `test_executores_instrucoes.py`, `test_line_width.py`,
  `test_validacao_especificacao_prompts.py`, `test_devflow.py`, `test_mapa_produto.py` e
  `test_workflow_consistency.py`, `-m unit` → `200 passed in 13.22s`.
- Regressão: `-m all` → `1404 passed, 2 skipped, 31 deselected in 421.28s` (7m01s). Verde.
- Stage dos quatro caminhos por lista explícita; `git diff --cached --name-only` conferido com
  exatamente os quatro; `4 files changed, 20 insertions(+), 9 deletions(-)`; nenhum hook
  rejeitou.

**Commit 7 — checkpoint do plano:** antes do commit, esta subseção e a entrada da seção 9
foram escritas (o hash do commit 7 não entra no plano, para evitar autorreferência). Regressão
completa `-m all` rodada na árvore final (o worktree com o plano): `1404 passed, 2 skipped,
31 deselected in 493.53s` (8m13s). Stage só de
`plan/registro-alteracoes-criterios-objetivos.md`, com
`git diff --cached --name-only` conferido com um único caminho; commit
`chore(plano): checkpoint da construção do ciclo de registro de alterações`, no padrão do
histórico. Depois do commit, o plano não foi mais editado.

**Estado final do ciclo:** os sete commits da Task 8 completos, sem push e sem skip silencioso;
os dois stashes antigos em `master` intocados; `git status --short` com apenas
`?? plan/seguranca-links-threat-model.md` (plano da outra sessão, nunca tocado neste ciclo).

**Checklist de evidências:**

- [x] Testes novos: 0 (nenhum nesta etapa).
- [x] Testes totais: cheque rápido 200/200 passed; `-m all` verde nas duas árvores
      (1404/1404 passed, 2 skips de plataforma, em 7m01s na do commit 6).
- [x] Análise estática: não aplicável nesta etapa (nenhum código novo); `test_line_width` verde
      no cheque rápido do commit 6.
- [x] Regressão incremental: `-m all` rodado na árvore de cada um dos dois commits, antes dele.
- [x] Decisão recebida de quem o acionou: D9 mantida (`-m agent_eval` dispensado); escopo da
      retomada fixado pelo `devflow` (commits 6 e 7, encerrando a Task 8).
- [x] Pendências: nenhuma da Task 8. Restam do ciclo as fases de Testes e Finalização
      (`qa`, `sec`, `curador-produto`), conforme o Fluxo.
