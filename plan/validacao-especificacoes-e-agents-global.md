Status: CONSTRUÇÃO

# Plano: Validação Genérica de Especificações, Skill de Planejamento e Enxugamento do AGENTS.md Global

## 1. Escopo Confirmado pelo Humano

Origem: conversa direta com o humano em 2026-12-12.

1. **Validação genérica de especificações no workflow:** toda especificação produzida ou alterada no ciclo de
   desenvolvimento deve ser revisada ou apresentada ao humano para validação (não apenas modelo de dados e telas).
   Por padrão, isso ocorre no Planejamento; se houver alteração relevante na Construção, o agente avisa o humano
   para perguntar ou mostrar a alteração e pedir validação.
2. **Esboço e validação de diagramas gerados (ADRs e C4):** no Planejamento, produzir esboço da ideia/arquitetura
   que orientará a Construção e apresentá-lo ao humano. Na Construção, gerar o diagrama definitivo; se uma mudança
   de alto nível alterar o diagrama em relação ao acordado, pedir validação ao humano.
3. **Estilo das especificações:** orientar que especificações sejam escritas de maneira humanizada e sintética,
   facilitando leitura e validação pelo humano.
4. **Clareza na skill de planejamento (`planning-and-task-breakdown`):** explicitar que o arquivo de planejamento é
   de uso exclusivo do agente (o humano não lê o plano), que o humano consulta no máximo as especificações e que o
   agente deve sempre preferir mostrar o texto ou diagrama na conversa, acompanhado da referência do arquivo para
   leitura opcional.
5. **Revisão do `AGENTS.md` global:** analisar o `AGENTS.md` global (fonte gerada a partir do repo) e identificar
   conteúdos que podem ser removidos de lá e movidos para skills existentes, sem perda de guardrails essenciais.
6. **Abrangência obrigatória:** atualizar tudo que mude a regra, incluindo o Framework
   (`docs/specs/framework-desenvolvimento-agentico.md`), prompts dos agentes em `harness-conf/agents/`, skills
   afetadas em `harness-conf/skills/`, templates de projetos novos (`harness-conf/templates/doc-readme-template.md` e
   afins), fonte do `AGENTS.md` global e `docs/README.md` (caso haja conflito), além dos testes automatizados
   correspondentes.
7. **Regra obrigatória deste próprio ciclo:** o Framework é documento de especificação; toda alteração no Framework
   (e demais especificações tocadas) deve ser apresentada e validada pelo humano antes de commitar.
8. **Entregável auxiliar ao final do ciclo:** entregar ao humano um prompt pronto para ser usado em outra sessão
   para corrigir os 14 links quebrados em `docs/specs/Seguranca.md` (pendência fora deste ciclo).

## 2. Verificação Inicial das Diretrizes e Regras de Produto

- **Executor / Modelo:** `curador-produto` (`inherit` / `zai-coding-plan/glm-5.4`, esforço `medium`, sessão
  `ses_d93f2151bffeAoErFp1HuP8bzf`).
- **Resultado:** `LACUNA` (estrutura principal e links principais OK; duas lacunas registradas em `## Perguntas`).
- **Decisão do humano:** não transformar o ciclo na definição das Diretrizes. Manter o escopo acima; ignorar a
  lacuna de orçamento de tempo neste ciclo e deixar o link quebrado de `docs/specs/Seguranca.md` apenas registrado
  para gerar um prompt de tratamento em outra sessão ao final.

## 3. Mapa de Modelos e Esforço Combinado

### Modelos por etapa (definido pelo humano)

| Etapa / Papel | Modelo |
|---|---|
| `devflow` (sessão atual) | `zai-coding-plan/glm-5.4` |
| Revisão (`Revisão do Plano` e `Revisão da Construção`, agente `rev`) | `zai-coding-plan/glm-5.4` |
| Demais etapas (todas as fases e especialistas) | `zai-coding-plan/glm-5.3-flash` |

### Esforço por fase (padrão `AGENTS.md` -> `devflow`)

| Fase | Agente | Esforço |
|---|---|---|
| Inicialização | `curador-produto` | `medium` |
| Planejamento | `eng-software`, `front`, `dba`, `qa` | `medium` |
| Planejamento | `sec` | `high` |
| Revisão do plano | `rev` | `high` |
| Construção | `dba`, `front`, `eng-software` | `low` |
| Revisão da construção | `rev` | `high` |
| Correção de achado (qualquer fase) | especialista responsável | `medium` |
| Testes | `qa` | `low` |
| Testes | `sec` (roteiro manual), `curador-produto` (evidência) | `medium` |
| Finalização | `curador-produto`, `eng-software` | `medium` |

## 4. Registro de Instâncias e Handoffs

| Unidade | Papel | Instância (`task_id`) | Modelo / Esforço | Motivo | Handoff |
|---|---|---|---|---|---|
| Verificação | `curador-produto` | `ses_d93f2151bffeAoErFp1HuP8bzf` | `inherit` / `medium` | Inicial | `LACUNA` |
| Plano U1 | `eng-software` | `ses_d92cc0f12ffeOidelSc51k3P8b` | `glm-5.3-flash` / `medium` | Reutilizar | P1-P4 |
| Segurança U2 | `sec` | `ses_d8f41d8b5ffebnkoNmA13ByX5Z` | `glm-5.3-flash` / `high` | Análise de segurança | 7.3 + P5 |
| Testes U3 | `qa` | `ses_d8f41c711ffeqJ5CdOt6QeDy7l` | `glm-5.3-flash` / `medium` | Plano de testes | 7.4 pronto |
| Revisão Plano U4 | `rev` | `ses_d8f38bcabffebHOftIcjS7xb2W` | `glm-5.4` / `high` | 1ª revisão | Bloqueado |
| Revisão Plano U5 | `rev` | `ses_d8f23a14effeBiOYK5L9AO4cAH` | `glm-5.4` / `high` | 2ª revisão | 0 Bloq, 2 Méd |
**Registro de instâncias da Construção (2026-12-14; fora da tabela por limite de largura):**

- U6, `eng-software`, instância nova `ses_d8e888611ffeviJITBmSM5FD5G`, `glm-5.3-flash` / `low`.
  Motivo: unidade nova de Construção (Tasks 1, 2, 4, 5, 6, 7, 8, 10, 13 e P7), plano aprovado.
  Handoff: tasks feitas, sem commit; ajustes de lista aberta e do SVG pedidos pelo humano.
- U7, `curador-produto`, instância nova `ses_d8e8ed2b0ffeJ6PBdDpi30U2Vu`, `glm-5.3-flash` / `medium`.
  Motivo: unidade nova para editar Diretrizes (Tasks 3 e 11), separação de papéis de committer.
  Handoff: Tasks 3 e 11 feitas, sem commit.
- Correção U7 (reuso, `medium`): mesma instância de U7. Motivo: correção local no mesmo
  artefato (`AGENTS.md`), com contexto confiável. Handoff: reverter a extensão da regra de
  validação às Instruções por Agente (decisão humana de 2026-12-14, reverte a P4).
- Correção U6 (reuso, `medium`): mesma instância de U6. Motivo: correção local nos mesmos
  artefatos (template, testes e prompts), com contexto confiável. Handoff: aplicar a mesma
  reversão no template e nos testes, e a redação de lista aberta nos 5 prompts de agentes.
- Prompts U8, `eng-software`, instância nova `ses_d88cb9c70ffeRkkE9f23lARfQ3`, `glm-5.3-flash` /
  `medium`. Motivo: mudança de premissa (regra genérica por capacidade estendida a `front`,
  `qa` e `curador-produto`, decisão humana de 2026-12-14) e contexto longo da U6 após quatro
  rodadas. Handoff: regra genérica em 8 prompts, guard estendido, reflow feito, sem commit;
  344 testes `unit` de `tests/agents` passando; Bloco 3 aprovado pelo humano.
- Commits U7 (reuso, `medium`): mesma instância de U7. Motivo: continuação da mesma unidade (o
  `docs/README.md` que U7 editou), contexto curto e confiável; separação de papéis de committer.
  Handoff: humano aprovou o `docs/README.md` em 2026-12-14 ("sim"); commit só desse arquivo.
- Commits U9, `eng-software`, instância nova (id registrado após o spawn), `glm-5.3-flash` / `low`.
  Motivo: tarefa independente (commit do lote da Construção e checkpoint do plano), abrange
  artefatos feitos por U6 e por U8, e os contextos delas são longos. Handoff: todos os diffs
  aprovados pelo humano em 2026-12-14; commit do `docs/README.md` já feito pelo `curador-produto`.

Notas: U1 reutiliza a instância para incorporar as decisões P1-P4 e revisar os prompts
de agentes; U2 (`sec`) e U3 (`qa`) são unidades novas que partem depois de U1 consolidar
P1-P4. U4 (`rev`) é instância nova obrigatória para a revisão do plano (premissa 4).

## 5. Perguntas e Pendências

### Lacunas das Diretrizes registradas (fora do escopo deste ciclo)
- **Pendência para prompt final (`docs/specs/Seguranca.md`):** linhas 7-8 apontam `[origem-sec]` para
  `../../plan/otimizacao-custo-contexto.md` (arquivo removido), quebrando 14 referências. Ação ao final do ciclo:
  entregar ao humano um prompt pronto para corrigir essa referência em outra sessão (apontando para artefatos
  permanentes como `docs/specs/regras-negocio.md` e ADRs 0008/0013).
- **Orçamento de tempo (`docs/specs/testes/testes-validacao-produto.md`):** ausência de tetos de orçamento
  registrada por decisão humana como fora do escopo deste ciclo.

### Perguntas abertas dos agentes

*(Decididas pelo humano em 2026-12-13. Registro mantido para auditoria; decisões ao fim
de cada bloco.)*

**P1. Blocos a remover do `AGENTS.md` global (fonte: `harness-conf/AGENTS.base.md`, 287
linhas).** O arquivo global é a única instrução carregada em toda sessão; skills só entram
quando a tarefa as ativa. A análise por bloco está na tabela da seção 7.1. Proposta
recomendada: migrar só "Criação de Skills" para `writing-for-agents` (o base fica com
pointer de uma linha) e manter "Revisor de Comunicação" no base, pois o protocolo do
revisor precisa valer em toda mensagem decisória, inclusive quando
`question-orchestration` não está carregada. Alternativas: (a) migrar também
"Revisor de Comunicação" (remove ~30 linhas; exige atualizar o teste que exige texto
idêntico entre base e skill; risco: agentes sem a skill perdem o protocolo); (b) migrar
"Espera por tarefas" para `reliable-async-operations` (ganho de ~5 linhas; risco: espera
com incrementos de 30 segundos é comportamento de conversa, e a skill foca código).
"Compactação de contexto" (47 linhas) não tem skill existente como destino e não migra.
Consequência de cada remoção: o bloco deixa de valer para agentes que não carregam a
skill de destino.

**Decisão do humano (2026-12-13):** "pode manter o agents.md do jeito que está." Nenhuma
migração: o `AGENTS.md` global fica como está; a Task 9 (enxugamento do base) fica
encerrada sem alteração de arquivo; a análise por bloco permanece como registro (seção 7.1).

**P2. Formato do esboço de diagrama no Planejamento.** Proposta: esboço Mermaid curto
mostrado na conversa (sem arquivo), diagrama definitivo C4/Mermaid gerado na Construção
como artefato; mudança de alto nível que altere o diagrama acordado pede validação
humana. Alternativa: esboço salvo como artefato temporário do ciclo. Consequência:
define se o esboço vive só na conversa ou também como artefato versionado.

**Decisão do humano (2026-12-13):** "sigo recomendação." Esboço Mermaid curto apresentado
na conversa e copiado no arquivo interno de planejamento (sem criar arquivo provisório
em `docs/`); diagrama definitivo gerado na Construção; mudança de alto nível que altere
o diagrama pede validação humana.

**P3. Alcance do estilo "humanizado e sintético" das especificações.** Proposta: regra
nas Regras Gerais de documentação (`docs/README.md` e template) com apontadores nas
skills que produzem especificações (`spec-executavel`, `documentation-and-adrs`).
Pergunta: aplicar também `humanizer-br` na escrita de especificações? `humanizer-br` é
editor de comunicação; specs executáveis usam vocabulário controlado e estrutura rígida,
e a aplicação pode conflitar. Recomendação: não aplicar `humanizer-br` automaticamente a
especificações; aplicar o estilo por orientação textual nas skills.

**Decisão do humano (2026-12-13):** "não usar." Não ativar `humanizer-br` em
especificações; aplicar o estilo humanizado e sintético por orientação textual nas regras
de documentação e nas skills (`spec-executavel`, `documentation-and-adrs`).

**P4. Estender a instrução de validação de especificações ao `eng-software` deste
repositório.** O template de Instruções por Agente (projetos-alvo) receberá a regra de
apresentar especificações para validação. O `AGENTS.md` deste repo tem instrução própria
do `eng-software`. Proposta: adicionar a mesma regra à instrução dele aqui. Consequência:
o `AGENTS.md` do repo muda, e mudança de conteúdo em agente exige aprovação humana.

**Decisão do humano (2026-12-13):** "adicionar." A regra de validação de especificações
entra também nas Instruções por Agente do `AGENTS.md` deste repositório (`eng-software`,
`dba`, `sec`), alinhada ao template dos projetos-alvo.

**Revogação da decisão (2026-12-14, durante a validação dos diffs da Construção):** "Mas,
se está no corpo, precisa ficar nas instruções específicas do Agents.MD. Lá, é para usar
mais para estender o comportamento dos agentes." Princípio: as Instruções por Agente do
`AGENTS.md` servem para estender o comportamento dos agentes com regras específicas do
projeto; a regra genérica de validação de especificações já vive no corpo (prompt) dos
agentes em `harness-conf/agents/` e não se repete na seção. Efeito: reversão da Task 11
neste repositório (`AGENTS.md` restaurado ao estado anterior ao ciclo, `git diff` vazio) e
da parte da Task 5 que repetia a regra no template de projetos novos (revertida pelo
`eng-software`). A regra de validação de especificações continua valendo no Framework e no
corpo dos agentes.

**P5. Cobertura das specs de segurança na regra de validação de especificações (achados
SEC-A1 e SEC-A2 do `sec`).** A tabela Elementos de Especificação (`docs/README.md`, linhas
70-86, e o template `doc-readme-template.md`) não lista threat model nem requisitos de
segurança; as specs de segurança do repo vivem em `docs/specs/Seguranca.md`, sem linha na
tabela. A Task 1 pressupõe que a tabela inclui threat model, e a formulação "revisadas ou
apresentadas ao humano" admite leitura em que auto-revisão do agente satisfaz a regra.
Recomendação: definir no Framework que threat model e requisitos de segurança são sempre
apresentados ao humano para validação, e adicionar a linha correspondente à tabela no
`docs/README.md` (Task 3) e no template (Task 4). Consequência: pequena ampliação de
escopo das Tasks 1, 3 e 4; sem mudança de comportamento dos agentes. Registro lateral
(fora do domínio `sec`): a tabela também não tem linha para modelo de dados.

**Decisão do humano (2026-12-13):** "aprovo." No Framework, toda especificação produzida
ou alterada é sempre apresentada ao humano para validação (sem bastar revisão interna do
agente). Em `docs/README.md`, adicionar a linha de threat model e requisitos de segurança
à tabela de Elementos de Especificação (Task 3). No template `doc-readme-template.md`,
as linhas de `Threat Model` e `Modelo de Dados` já existem (fato verificado pelo `rev`,
REV-02; guard `tests/scaffold/test_mapa_produto.py`): a Task 4 não as duplica, apenas
verifica a declaração existente e referencia a regra de validação e o estilo.

**P6 e P7 — Ajustes aprovados pelo humano no fechamento do plano (2026-12-13, "sim"):**
- **P6 (Formato de diagrama agnóstico no Framework e prompts):** o Framework e os prompts
  de agentes não especificam Mermaid nem C4; o esboço no Planejamento e o definitivo na
  Construção seguem o formato definido pela Especificação do Produto do projeto. Mermaid/C4
  permanece apenas em `docs/README.md` e em `harness-conf/templates/doc-readme-template.md`,
  livre para personalização por projeto.
- **P7 (Disciplina de escrita + Threat Model STRIDE — meio-termo enxuto):**
  1. Regras gerais de documentação (`docs/README.md`, `doc-readme-template.md`,
     `spec-executavel`, `documentation-and-adrs`): síntese e clareza (um conceito por item,
     frase curta, glossário fixo sem sinônimos, critério verificável e ID estável; EARS
     apenas como referência opcional para regras condicionais complexas; sem formulários
     longos; sem `humanizer-br`).
  2. RNFs (`docs/README.md`, `doc-readme-template.md`): exigir medida quantitativa
     objetiva em frase curta (sem formulário de 6 campos).
  3. Threat Model (`doc-readme-template.md` e
     `harness-conf/skills/security-and-hardening/SKILL.md`): 4 perguntas de Shostack como
     guia de análise + tabela STRIDE de colunas fixas
     (`ID | STRIDE | Componente | Vetor | Impacto | Mitigação | Risco residual`).
  4. Fora do escopo: lint automatizado de requisitos e reescrita retroativa de specs.
- **Aprovação humana (2026-12-13):** plano aprovado ("sim"), avançado para
  `Status: CONSTRUÇÃO`. Regra do ciclo mantida: diffs do Framework, `FluxoDetalhado.svg`,
  `docs/README.md`, `AGENTS.md` do repo e dos 5 prompts de agentes são apresentados ao
  humano para validação antes de qualquer commit.

**P8. Regra genérica por capacidade — `front`, `qa` e `curador-produto` (2026-12-14).**
Ao validar os diffs da Construção, o humano questionou o alcance da regra: "Por que o QA
e o Front não tiveram essa inclusão para conversar com o humano caso envolva uma
especificação? Não deveria ser algo genérico, porque, se em algum projeto for adicionada
uma especificação que seja responsabilidade do Front e do QA, eles não vão seguir o
comportamento padrão." Perguntado "Incluo o `curador-produto`?", respondeu "ok".
Premissa corrigida: a regra de validação de especificações é genérica e vale pela
capacidade do agente (produzir ou alterar especificação), não pelo papel fixo do agente
neste repositório. Efeito: instrução de capacidade estendida a `front.md`, `qa.md` e
`curador-produto.md` (oito prompts com a regra, guard estendido); `analista` e os agentes
revisores permanecem fora desta rodada.

## 6. Regras de Produto

Extraídas do escopo confirmado pelo humano. Formato: Regra | Descrição | Exceções.

| Regra | Descrição | Exceções |
|---|---|---|
| Validação de especificação | Ao humano antes de avançar (1) | Na Construção: valida antes de commitar (1) |
| Diagramas (ADRs e C4) | Esboço Mermaid curto na conversa + cópia no plano (2) | Alto nível: validação humana (2) |
| Estilo de especificação | Por orientação textual (3) | `humanizer-br` não aplicado a specs (P3) |
| Arquivo de planejamento | Do agente; mostrar na conversa (4) | Nenhuma |
| `AGENTS.md` global | Mantido como está; análise registrada (5) | Nenhum bloco removido (P1) |
| Framework e especificações | Validação humana antes de commitar | Nenhuma |
| Agentes e workflows | Aprovação humana; agentes afetados listados ao humano (6) | Correção mecânica |
| Largura de linha | 120 colunas em Markdown e instruções | Nenhuma |

Detalhes das regras:

1. Toda especificação produzida ou alterada é sempre apresentada ao humano para
    validação (decisão P5: sem bastar revisão interna do agente). Inclui threat model,
    requisitos de segurança e todas as especificações executáveis. Alteração surgida na
    Construção: o agente avisa o humano, mostra ou pergunta a alteração e valida antes
    de commitar.
2. Esboço Mermaid curto apresentado na conversa e copiado no arquivo de planejamento
   (sem arquivo provisório em `docs/`); diagrama definitivo gerado na Construção;
   mudança de alto nível que altere o diagrama acordado pede validação humana (P2).
3. Estilo por orientação textual nas regras de documentação e nas skills
   (`spec-executavel`, `documentation-and-adrs`); `humanizer-br` não é aplicado a
   especificações (P3).
4. Arquivo é de uso do agente; o humano não lê o plano; mostrar texto e diagrama na
   conversa, com referência ao arquivo para leitura opcional.
5. Análise por bloco mantida como registro (tabela da seção 7.1); decisão P1: nenhuma
   migração, o base permanece sem alteração.
6. Regra "Sincronização Workflow ↔ Agentes" do `AGENTS.md` do repo: ao alterar o
   Framework, identificar e listar ao humano os agentes a atualizar (análise por
   agente da seção 7.1); mudança de conteúdo em agente exige aprovação humana.

## 7. Planejamento Técnico

### 7.1. Plano de Implementação (`eng-software`)

#### Fonte canônica do `AGENTS.md` global e seções atuais

- **Fonte:** `harness-conf/AGENTS.base.md` (287 linhas). OpenCode gera o destino
  `~/.config/opencode/AGENTS.md` combinando base + blocos gerenciados de terceiros
  (`src/opencode_config/harnesses/opencode.py`, `_sync_agents_base`). Copilot copia o
  mesmo base para `~/.copilot/AGENTS.md` (`copilot.py`). Edição é sempre no base.
- **Seções atuais:** Comunicação (Língua; Perfil do Humano; Sem abreviações; Concisão;
  Ferramenta de pergunta; Revisor de Comunicação; Escrita natural; Conversa sobre plano;
  Jargão técnico; Tom natural); Descoberta de Código; Autonomia; Geração de arquivos MD;
  Exibição de texto para copiar; Espera por tarefas; Compactação de contexto; Chamadas de
  ferramentas; Tool task; Commits; Criação de Skills.

#### Skills existentes (inventário `harness-conf/skills/`, 35 skills)

agent-introspection-debugging, accessibility-audit, api-and-interface-design,
aws-add-account-sso, aws-sso-login, browser-testing, clean-code, code-explorer-priority,
code-review-and-quality, code-simplification, data-modeling, debugging-and-error-recovery,
docker-build-good-practices, doc-extract, documentation-and-adrs, frontend-ui-engineering,
git-workflow-and-versioning, humanizer-br, md-export, performance-optimization,
planning-and-task-breakdown, portugues-tecnico-controlado, prompt-improver,
question-orchestration, reliable-async-operations, security-and-hardening,
spec-driven-development, spec-executavel, svg-to-image, test-driven-development,
testes-produto-catalog, tests-as-spec, tls-certificate-recovery,
web-research-exa-crawl4ai, writing-for-agents.
Destinos candidatos à migração: `question-orchestration`, `writing-for-agents`,
`reliable-async-operations` (todas as três já citadas pelo base hoje).

#### Tabela de migração: bloco do `AGENTS.base.md` → skill de destino

| Bloco (linhas) | Destino existente | Ganho | Risco | Recomendação |
|---|---|---|---|---|
| Criação de Skills (281-287) | `writing-for-agents` | ~4 linhas | Baixo | Migrar (proposta P1) |
| Revisor de Comunicação (93-123) | `question-orchestration` | ~30 linhas | Alto | Manter (alternativa P1-a) |
| Espera por tarefas (196-202) | `reliable-async-operations` | ~5 linhas | Médio | Manter (alternativa P1-b) |
| Ferramenta de pergunta (84-91) | `question-orchestration` | ~3 linhas | Médio | Manter no base |
| Compactação de contexto (204-250) | Nenhuma | 47 linhas | Sem destino | Não migrar |
| Descoberta de Código (178-183) | `code-explorer-priority` | Nenhum | Guard exige pointer | Não migrar |
| Commits (273-279) | `git-workflow-and-versioning` | Nenhum | Guard exige pointer | Não migrar |
| Demais blocos (ver nota 8) | Skills já apontadas nos blocos | Nenhum real | Núcleo sempre carregado | Não migrar |

Notas da tabela:

1. Criação de Skills: `SKILL-MECHANICS` já define ativação pela description; pointer de
   uma linha no base preserva o gatilho.
2. Revisor de Comunicação: texto hoje idêntico entre base e skill, garantido por teste;
   migrar exige atualizar esse teste e tira o protocolo do contexto sempre carregado.
3. Espera por tarefas: incrementos de 30 segundos e confirmação humana são comportamento
   de conversa; a skill de destino foca código escrito.
4. Ferramenta de pergunta: proteção contra instrução de harness que empurra a tool;
   o conteúdo já está delegado à skill ("Uso da tool de pergunta").
5. Compactação de contexto: não existe skill de destino (critério do item 5 do escopo:
   migração para skills existentes).
6. Descoberta de Código: guard do bootstrap exige o pointer no base e as ferramentas do
   CLI fora dele (`search_graph`, `trace_path` etc.).
7. Commits: guard exige "confirmação explícita do humano" no base.
8. Demais blocos: Comunicação (3-177), Autonomia (185-188), Geração de arquivos MD
   (190-191), Exibição de texto para copiar (193-194), Chamadas de ferramentas
   (252-259, guard de âncoras), Tool task (261-271). `humanizer-br` e
   `portugues-tecnico-controlado` já são apontados dentro dos blocos; migração não
   ganha nada.

Constatação: o base já foi enxugado em ciclos anteriores (descoberta, timeout, ordem de
ferramentas vivem nas skills com guards). O ganho restante pela proposta recomendada é
pequeno (~4 linhas); os blocos de maior volume exigem criar skill nova (fora do escopo) ou
aceitar perder regra sempre carregada. Decisão P1 (2026-12-13): manter o base como está;
a análise permanece como registro para futuras revisões do arquivo global.

#### Guards de teste que protegem o `AGENTS.base.md` (registro da análise P1;
relevante para a regressão da Task 12)

1. `tests/agents/test_workflow_consistency.py::test_approved_agents_base_sections_keep_their_anchors`
   (âncoras de "Compactação de contexto" e "Chamadas de ferramentas"; proíbe "premissa 7").
2. `tests/agents/test_revisor_comunicacao_textos.py` (texto idêntico base↔skill;
   síntese no início; retomada de contexto; frase sobre número interno do plano).
3. `tests/skills/test_reliable_async_operations.py::test_base_does_not_duplicate_the_prohibition`.
4. `tests/agents/test_smart_planner.py::test_base_requires_push_confirmation_and_agents_md_stays_silent`.
5. `tests/scripts/bootstrap_repo/test_repo_structure.py::test_agents_base_documents_conditional_code_discovery`
   (pointer de descoberta no base; ferramentas do CLI fora do base).
6. `tests/agents/test_agnosticismo_agentes.py` (base e templates não descrevem o Fluxo;
   caminhos proibidos em prompts: `docs/readme.md`, `plan/`, `docs/adr/`).
7. `tests/agents/test_line_width.py` (120 colunas em agents, templates, references e base).

#### Agentes verificados e mudanças previstas

Regra "Sincronização Workflow ↔ Agentes" do `AGENTS.md` do repo: ao alterar o Framework,
identificar quais agentes precisam de atualização e listar ao humano. Verificação explícita
dos 14 prompts em `harness-conf/agents/` (leitura dos trechos de produção e validação de
especificação de cada um):

Análise por agente (estado verificado e mudança prevista):

- **`devflow` (muda):** as etapas 2 (passos 2.1-2.6) e 4 (passos 4.1-4.3) não citam
  validação de especificação; o passo 3.4 já apresenta o plano ao humano. Previsto: novo
  passo na etapa 2, apresentar sempre ao humano as especificações do ciclo antes da
  transição; novo passo na etapa 4, alteração de especificação informa o humano e valida
  antes do commit.
- **`eng-software` (muda):** a capacidade 1 produz plano e sugere ADRs, sem regra de
  apresentar especificações para validação. Previsto: instrução de capacidade, apresentar
  ao humano para validação toda especificação produzida ou alterada; alteração durante a
  implementação informa quem o acionou e valida antes de commitar.
- **`sec` (muda):** verifica persistência do threat model na Especificação do Produto e
  usa `spec-executavel`, sem regra de validação humana explícita. Previsto: instrução de
  capacidade equivalente à do `eng-software`.
- **`rev` (muda):** o eixo "Documentação de spec ↔ Especificação do Produto" verifica
  criação e atualização. Previsto: especificação produzida ou alterada sem apresentação e
  validação humana é achado.
- **`dba` (muda, REV-06):** a regra inviolável de devolver o esboço do modelo para
  revisão humana cobre a Capacidade 1 (esboço inicial); a Capacidade 2 (alteração do
  modelo DBML antes de commitar) não tem validação humana explícita. Previsto:
  instrução de capacidade cobrindo também a alteração do modelo na construção, com
  validação antes do commit.
- **`curador-produto` (muda, P8):** produz e altera Especificação do Produto,
  especificação de Testes de Validação de Produto e instruções por agente. Previsto:
  instrução de apresentação ao humano para validação, sem conflito com aprovação por
  seção e aval de commit já existentes.
- **`qa` (muda, P8):** produz plano de testes, critérios de aceite e especificação de
  suítes. Previsto: instrução de capacidade na capacidade 1 e regra de alteração na
  correção de lacunas da capacidade 2.
- **`front` (muda, P8):** produz identidade visual e especificação de componentes
  visuais. Previsto: instrução de capacidade na prototipagem e regra de alteração na
  implementação; aprovação de protótipo e identidade visual continua valendo.
- **Sem mudança, fora do Fluxo:** `analista`, `revisor-historia`, `revisor-comunicacao`,
  `smart-planner`, `smart-planner-v2`, `aws-analista` (Ideação, revisão de histórias e
  comunicação, planejamento interativo).

Guards que disciplinam as mudanças de prompts: `test_agnosticismo_agentes` escaneia 8
agentes (`dba`, `eng-software`, `front`, `qa`, `sec`, `rev`, `curador-produto`,
`analista`) e proíbe citar fases, etapas, Fluxo, `devflow` e os caminhos proibidos
(`docs/readme.md`, `plan/`, `docs/adr/`); `devflow.md` não é escaneado (conhece o Fluxo,
pode citar etapas). `test_executores_instrucoes` exige frases obrigatórias nos prompts
dos executores; mantê-las intactas. `test_workflow_consistency` verifica consistência
Framework ↔ agentes. Novas instruções nos agentes são escritas como capacidade, sem fases.

#### Tarefas

## Task 1: Framework — validação genérica de especificações

**Description:** tornar a validação de especificações etapa explícita no Framework. No
Planejamento (sub-etapa após 2.1), especificações produzidas ou alteradas são sempre
apresentadas ao humano para validação (decisão P5: sem bastar revisão interna) antes da
transição para a revisão do plano. Na Construção, novo passo antes do gate: alteração de
especificação informa o humano, que pergunta ou vê a alteração e valida antes do commit.
A premissa 7 (Escalonamento ao humano) ganha a alteração de especificação como caso.
Especificação inclui os elementos da tabela de Elementos de Especificação (specs
executáveis, regras de negócio, RNFs, ADRs, diagrama C4, threat model, modelo de dados,
workflows); produzidos por `eng-software`, `dba` e `sec`; o protótipo de identidade
visual do `front` já tem aprovação própria. Inclui atualizar o diagrama do Fluxo Detalhado
(`docs/specs/svgImage/FluxoDetalhado.svg`), que resume as regras do Planejamento e da
Construção (REV-08b), para refletir os passos novos.

**Acceptance criteria:**
- [ ] Sub-etapa de validação de especificação no Planejamento (seção 2.x do Fluxo
      Detalhado), com apresentação sempre ao humano
- [ ] Passo de alteração de especificação na Construção (seção 4.x), com validação humana antes do commit
- [ ] Premissa 7 menciona alteração de especificação como caso de escalonamento
- [ ] Premissa 8 preservada: o Framework define as fases; as capacidades novas nos prompts
      de agentes, templates e skills ficam sem fases (o agnosticismo não se aplica ao
      próprio Framework)
- [ ] `FluxoDetalhado.svg` atualizado para citar a validação de especificação nos blocos
      de Planejamento e Construção, com o `desc` sincronizado
- [ ] Alteração apresentada ao humano e validada antes de commitar (regra do ciclo, item 7 do escopo)

**Verification:**
- [ ] `.venv/bin/pytest tests/agents/test_framework_anchors.py tests/agents/test_workflow_consistency.py -m unit -q`

**Dependencies:** nenhuma.

**Files likely touched:**
- `docs/specs/framework-desenvolvimento-agentico.md`
- `docs/specs/svgImage/FluxoDetalhado.svg`

**Estimated scope:** M

## Task 2: Framework — esboço e diagrama definitivo

**Description:** no Planejamento, o executor produz esboço da ideia de implementação
(diagrama) que orienta a Construção, apresentado ao humano; na Construção, gera o diagrama
definitivo. Formato do esboço conforme decisão P2: Mermaid curto apresentado na conversa
e copiado no arquivo de planejamento, sem arquivo provisório em `docs/`. Mudança de alto
nível que altere o diagrama acordado pede validação ao humano. Reconciliar com a regra do
diagrama C4 gerado (artefato gerado, regenerado quando ADR muda): o esboço é apresentação
na conversa; o definitivo é o artefato em `docs/adr/`.

**Acceptance criteria:**
- [ ] Esboço Mermaid curto no Planejamento, apresentado na conversa e copiado no arquivo
      de planejamento (sem arquivo provisório em `docs/`)
- [ ] Diagrama definitivo na Construção
- [ ] Validação humana exigida em mudança de alto nível que altere o diagrama
- [ ] Sem conflito com "não editar manualmente" e "regenerar quando ADR mudar"

**Verification:**
- [ ] `.venv/bin/pytest tests/agents/test_framework_anchors.py -q`

**Dependencies:** Task 1.

**Files likely touched:**
- `docs/specs/framework-desenvolvimento-agentico.md`

**Estimated scope:** S

## Task 3: Especificação do Produto — regras de estilo e validação

**Description:** `docs/README.md` ganha, nas Regras Gerais de documentação, o estilo
humanizado e sintético das especificações e a referência à validação humana das
especificações (fonte da regra: Framework; aqui é referência, não duplicação). P5/REV-01:
incluir `docs/specs/Seguranca.md` no índice dos Documentos de Especificação, na tabela de
Elementos de Especificação (linha de threat model e requisitos de segurança, responsável
`sec`) e nas Regras de Documentação (seção própria de threat model). `docs/README.md` não
ganha linha de Modelo de Dados: este repo não tem banco de dados (fato verificado,
REV-02). Sem conflito com as regras do diagrama C4 já presentes no arquivo.

**Autoria e commit (REV-08d):** `docs/README.md` é a Especificação do Produto, parte das
Diretrizes e Regras de Produto: pelo Framework (Governança de Produto) e pela Premissa 1,
o `curador-produto` edita e commita o arquivo (com o texto aprovado pelo humano; o
conteúdo novo é preparado no plano pelo `eng-software`). O `eng-software` mantém o
Framework, skills, agentes, templates e testes, e commita o que edita.

**Acceptance criteria:**
- [ ] Regras Gerais citam estilo humanizado e sintético
- [ ] Regra de validação de especificação referenciada ao Framework, sem duplicar texto
- [ ] `docs/specs/Seguranca.md` presente no índice, na tabela de Elementos de
      Especificação e nas Regras de Documentação
- [ ] Sem conflito com a regra do diagrama C4 gerado
- [ ] Edição e commit executados pelo `curador-produto`, após validação humana

**Verification:**
- [ ] `.venv/bin/pytest tests/agents/test_workflow_consistency.py tests/test_agents_md.py \
      tests/scaffold/test_mapa_produto.py -m unit -q`
- [ ] Revisão de largura de linha (120 colunas) e leitura das seções alteradas

**Dependencies:** Tasks 1 e 2.

**Files likely touched:**
- `docs/README.md` (edita e commita: `curador-produto`)

**Estimated scope:** S

## Task 4: Template da Especificação do Produto — espelhar regras

**Description:** `doc-readme-template.md` recebe as mesmas regras para projetos-alvo.
REV-02: o template já declara `Modelo de Dados` (linhas 21, 74 e 123) e `Threat Model`
(linhas 22, 75 e 127), validados por `tests/scaffold/test_mapa_produto.py`; nada dessas
linhas é duplicado. A task apenas: (a) referencia nas Regras de Documentação a regra de
validação de especificação (sempre apresentada ao humano, inclui threat model) e o estilo
humanizado e sintético; (b) verifica que a regra de esboço e diagrama definitivo fica
coerente com o item "Arquitetura (Diagrama Gerado)" já existente.

**Restrições de guard (REV-07a):** o template é consumido por projetos-alvo que não têm o
Framework deste repo: a redação é autocontida (sem citar o Framework nem seções internas
deste ciclo) e livre de todos os termos de `FORBIDDEN_CONCEPTS` de
`test_agnosticismo_agentes.py` (`devflow`, `orquestr*`, `workflow*`, `mediaç*`, `mediad*`,
`Fluxo(s)`, `fase(s)`, `etapa(s)`), exceto a exceção já registrada para o template
("Fluxos de autenticação e autorização por perfil").

**Acceptance criteria:**
- [ ] Regras de validação e estilo referenciadas nas Regras de Documentação, em texto autocontido
- [ ] Linhas de `Modelo de Dados` e `Threat Model` preservadas sem duplicação
- [ ] Texto novo livre de `FORBIDDEN_CONCEPTS` (exceto a exceção registrada)
- [ ] Nenhuma linha acima de 120 colunas

**Verification:**
- [ ] `.venv/bin/pytest tests/agents/test_line_width.py tests/agents/test_agnosticismo_agentes.py \
      tests/scaffold/test_mapa_produto.py -m unit -q`

**Dependencies:** Task 3.

**Files likely touched:**
- `harness-conf/templates/doc-readme-template.md`

**Estimated scope:** S

## Task 5: Template de Instruções por Agente — validação de especificações

> **REVERTIDA (2026-12-14, decisão humana):** a regra genérica de validação de
> especificações vive no corpo (prompt) dos agentes; as Instruções por Agente do
> `AGENTS.md` servem para estender o comportamento com regras específicas do projeto,
> não para repetir regra genérica. O template volta ao estado anterior ao ciclo
> (`dba` e `sec` com `SEM INSTRUÇÕES A PEDIDO DO HUMANO`; `eng-software` só com o
> parágrafo de testes). Aplicada pelo `eng-software` na 4ª rodada da Construção;
> asserts do caso 8 removidos.

**Description:** ~~instrução para os produtores de especificação no template de Instruções
por Agente~~ (revertida; ver bloco acima).

**Acceptance criteria:**
- [ ] Instruções presentes para `eng-software`, `dba` e `sec`, sem menção a fases
- [ ] Demais agentes permanecem `SEM INSTRUÇÕES A PEDIDO DO HUMANO`
- [ ] Nenhuma linha acima de 120 colunas

**Verification:**
- [ ] `.venv/bin/pytest tests/agents/test_line_width.py \
      tests/agents/test_agnosticismo_agentes.py tests/scaffold/test_mapa_produto.py \
      tests/test_agents_md.py -m unit -q`

**Dependencies:** Task 1.

**Files likely touched:**
- `harness-conf/templates/diretrizes-regras-produto-agents-md-template.md`

**Estimated scope:** S

## Task 6: Skill de planejamento — arquivo do agente e conversa

**Description:** nova seção em `planning-and-task-breakdown` explicitando: o arquivo de
planejamento é de uso do agente; o humano não lê o plano e no máximo consulta as
especificações; o agente sempre prefere mostrar o texto ou o diagrama na conversa,
acompanhado da referência ao arquivo para leitura opcional. A seção aponta
`question-orchestration` ("Plano abstraído") como fonte do protocolo, sem duplicá-lo.

**Acceptance criteria:**
- [ ] Seção nova com as três afirmações do item 4 do escopo
- [ ] Protocolo de decisão não duplicado (aponta para `question-orchestration`)
- [ ] Nenhuma linha acima de 120 colunas

**Verification:**
- [ ] `.venv/bin/pytest tests/skills/test_planning_and_task_breakdown.py -q` (com asserts novos da Task 12)

**Dependencies:** nenhuma.

**Files likely touched:**
- `harness-conf/skills/planning-and-task-breakdown/SKILL.md`

**Estimated scope:** S

## Task 7: Skill de especificação executável — estilo e validação humana

**Description:** `spec-executavel` ganha orientação de estilo (humanizado e sintético,
para leitura e validação humanas fáceis) e regra de capacidade: apresentar ao humano para
validação a especificação produzida ou alterada; alteração durante a implementação é
avisada a quem o acionou e validada antes de commitar. Decisão P3: `humanizer-br` não é
aplicado a especificações; o estilo entra por orientação textual.

**Acceptance criteria:**
- [ ] Orientação de estilo presente
- [ ] Regra de validação humana presente, como capacidade genérica
- [ ] Checklist de qualidade existente não conflita com o estilo novo

**Restrições de guard (REV-07b):** `test_canonical_checklist_has_ten_items` conta toda
linha numerada após `"Checklist de qualidade"` até o fim do arquivo e exige exatamente 10
itens: o texto novo entra antes dessa seção ou usa bullets, sem numeração nova. Os
outros guards da skill proíbem `"plano"`, `"Task"`, `"Anexo"` e `"fase"` no corpo:
texto novo sem esses termos.

**Verification:**
- [ ] `.venv/bin/pytest tests/skills/test_spec_executavel.py -m unit -q`

**Dependencies:** Task 1 (fonte no Framework); P3 decidida (não usar `humanizer-br` em specs).

**Files likely touched:**
- `harness-conf/skills/spec-executavel/SKILL.md`

**Estimated scope:** S

## Task 8: Skill de documentação e ADRs — esboço e diagrama definitivo

**Description:** `documentation-and-adrs` ganha, na seção de ADRs e diagrama: esboço da
ideia apresentado ao humano antes da construção; diagrama definitivo gerado na
construção; validação humana quando mudança de alto nível altere o diagrama acordado.
Formato do esboço conforme decisão P2: Mermaid curto apresentado na conversa e copiado
no arquivo de planejamento, sem arquivo provisório em `docs/`. REV-03: incluir também a
orientação textual de estilo humanizado e sintético (decisão P3, sem `humanizer-br`).
Coerente com a regra do artefato C4 gerado (fonte: Especificação do Produto do projeto).

**Acceptance criteria:**
- [ ] Regras de esboço (formato P2), diagrama definitivo e validação presentes
- [ ] Orientação de estilo humanizado e sintético presente, sem citar `humanizer-br`
- [ ] Coerente com a regra do artefato gerado (sem duplicar regra de regeneração)
- [ ] Nenhuma linha acima de 120 colunas

**Verification:**
- [ ] `.venv/bin/pytest tests/skills/test_documentation_and_adrs.py -m unit -q` (guard novo da Task 12)

**Dependencies:** Task 2.

**Files likely touched:**
- `harness-conf/skills/documentation-and-adrs/SKILL.md`

**Estimated scope:** S

## Task 9: `AGENTS.md` global — enxugamento (P1) — ENCERRADA SEM ALTERAÇÃO

**Status:** encerrada sem alteração pela decisão P1 (2026-12-13): o
`harness-conf/AGENTS.base.md` permanece como está; nenhuma migração executada. A análise
por bloco e o mapa de guards desta seção permanecem como registro para futuras revisões
do arquivo global. Nenhum arquivo é tocado por esta task.

## Task 10: Prompts dos agentes — validação de especificações e diagramas

**Description:** aplicar a verificação da análise por agente (subseção acima) aos prompts
de `harness-conf/agents/`. `devflow` ganha os passos de roteamento (etapa 2: apresentar
sempre ao humano as especificações do ciclo antes da transição; etapa 4: alteração de
especificação informa o humano e valida antes de commit) e avaliar/atualizar
`## Governança` se os controles citarem aprovações sem a validação de especificação
(REV-07c). `eng-software` e `sec` ganham instrução de capacidade: apresentar ao humano
toda especificação produzida ou alterada para validação; alteração durante a
implementação é avisada a quem o acionou e validada antes de commitar. O formato do
esboço de diagrama conforme P2 (Mermaid curto na conversa e cópia no arquivo de
planejamento, sem criar arquivo provisório de documentação; diagrama definitivo na
construção; mudança de alto nível pede validação) entra somente em `eng-software.md`:
`sec` não produz ADRs nem diagramas C4 (REV2-01). `dba` ganha instrução cobrindo a
alteração do modelo DBML na Capacidade 2, com validação humana antes de commitar
(alinhado às Tasks 5 e 11; REV-06). `rev` ganha no eixo de spec: especificação não
validada pelo humano é achado. Sem mudança: `analista`, `revisor-historia`,
`revisor-comunicacao`, `smart-planner`, `smart-planner-v2`, `aws-analista`
(justificativas na análise por agente; `curador-produto`, `qa` e `front` passam a mudar
pela decisão P8 de 2026-12-14).

**Extensão (P8, decisão humana de 2026-12-14):** a regra é genérica e vale pela
capacidade do agente. `front.md`, `qa.md` e `curador-produto.md` ganham instrução de
capacidade equivalente à dos modelos: apresentar ao humano, para validação, toda
especificação produzida ou alterada; conteúdo na conversa, com referência ao arquivo
para leitura opcional; auto-revisão não substitui a validação. Com item de saída e,
onde o agente atua na construção, a regra de alteração: informe quem o acionou, mostre
a alteração e obtenha a validação antes de prosseguir e antes do commit. Formato P2 do
esboço permanece somente em `eng-software.md`. Aprovação de protótipo e identidade
visual do `front` e os fluxos das Diretrizes do `curador-produto` (aprovação por seção,
aval do humano para o commit, "quem o acionou controla a solicitação") continuam
valendo. Oito prompts com a regra no total.

**Acceptance criteria:**
- [ ] `devflow.md`: passos novos nas etapas 2 e 4, citando validação de especificação e
      validação humana antes de commit de especificação alterada; `## Governança`
      avaliada e atualizada se pertinente
- [ ] `eng-software.md`, `sec.md` e `dba.md`: instrução de capacidade sem citar fases,
      etapas, Fluxo, `devflow` nem caminhos fixos; somente `eng-software.md` inclui o
      formato P2 do esboço, em redação agnóstica de caminho (sem citar `docs/`)
- [ ] `rev.md`: eixo de spec inclui verificação de validação humana da especificação
- [ ] `front.md`, `qa.md` e `curador-produto.md` (P8): instrução de capacidade sem citar
      fases, etapas, Fluxo, `devflow` nem caminhos fixos; item de saída; regra de
      alteração na capacidade de construção do `front` e na correção do `qa`; sem o
      formato P2 do esboço
- [ ] Agentes sem mudança permanecem intocados (conferência por diff)
- [ ] Regra do ciclo: diffs de agentes apresentados ao humano antes de commitar

**Verification:**
- [ ] `.venv/bin/pytest tests/agents/test_agnosticismo_agentes.py \
      tests/agents/test_executores_instrucoes.py tests/agents/test_workflow_consistency.py \
      tests/agents/test_line_width.py -m unit -q`

**Dependencies:** Tasks 1 e 2 (fonte no Framework).

**Files likely touched:**
- `harness-conf/agents/devflow.md`
- `harness-conf/agents/eng-software.md`
- `harness-conf/agents/dba.md`
- `harness-conf/agents/sec.md`
- `harness-conf/agents/rev.md`
- `harness-conf/agents/front.md` (P8)
- `harness-conf/agents/qa.md` (P8)
- `harness-conf/agents/curador-produto.md` (P8)

**Estimated scope:** M

## Task 11: `AGENTS.md` do repositório — Instruções por Agente (P4)

**Description:** adicionar a regra de validação de especificações às instruções de
`eng-software`, `dba` e `sec` na seção Diretrizes e Regras de Produto do `AGENTS.md`
deste repositório, alinhada ao texto do template (Task 5). Escrita como capacidade, sem
fases. Mudança de conteúdo em agente: apresentar ao humano antes de aplicar (regra do
repo e decisão P4).

**Restrições de guard (REV-07d):** preservar exatamente a frase existente
"Sempre execute os testes automatizados relacionados às modificações feitas" nas
instruções de `eng-software` e `front`: `test_workflow_consistency.py` exige
`agents.count(...) == 2` no `AGENTS.md` do repo. A instrução nova é texto adicional e
não altera a frase.

**Autoria e commit (REV-08d):** a seção Diretrizes e Instruções por Agente do
`AGENTS.md` é domínio das Diretrizes e Regras de Produto: pelo Framework (Governança de
Produto) e pela Premissa 1, o `curador-produto` edita e commita o `AGENTS.md` do repo
nesta task (texto aprovado pelo humano; conteúdo preparado no plano pelo
`eng-software`).

**Acceptance criteria (revertidos pela decisão do humano de 2026-12-14; registro na seção 5):**
- [x] **Revertido em 2026-12-14:** as instruções de validação adicionadas a `eng-software`,
      `dba` e `sec` foram removidas das Instruções por Agente do `AGENTS.md` deste repo;
      arquivo restaurado ao estado anterior ao ciclo (`git diff -- AGENTS.md` vazio);
      `dba` e `sec` de volta a `SEM INSTRUÇÕES A PEDIDO DO HUMANO`; frase de testes
      intacta (contagem do guard permanece 2)
- [ ] Critérios originais, atendidos na Construção e sem efeito após a revertição:
  - [ ] Instruções Presentes para `eng-software`, `dba` e `sec`, alinhadas ao template
  - [ ] Frase de testes existente preservada (contagem do guard permanece 2)
  - [ ] Nenhuma linha acima de 120 colunas
  - [ ] Diff apresentado ao humano antes de commitar; edição e commit pelo `curador-produto`

**Verification:**
- [ ] `.venv/bin/pytest tests/test_agents_md.py tests/agents/test_executores_instrucoes.py \
      tests/agents/test_workflow_consistency.py tests/agents/test_line_width.py -m unit -q`

**Dependencies:** Task 5 (texto do template aprovado); decisão P4.

**Files likely touched:**
- `AGENTS.md` (edita e commita: `curador-produto`)

**Estimated scope:** S

## Task 12: Guards de skills e templates (unidade 1 de 2)

**Description:** criar/atualizar os guards de conteúdo novo nas skills e no template da
Especificação do Produto, alinhados aos casos 3 a 6 da seção 7.4 (`qa`): asserts novos em
`test_planning_and_task_breakdown.py` (item 4 do escopo) e `test_spec_executavel.py`
(estilo e validação humana), guard novo `test_documentation_and_adrs.py` (esboço P2,
diagrama definitivo, validação, estilo P3) e asserts de template (regras espelhadas e
instruções de validação) em `test_mapa_produto.py` ou guard unitário novo. Todos os
testes novos com marker `unit` (ADR-0005).

**Acceptance criteria:**
- [ ] Asserts da skill de planejamento presentes (três afirmações + apontador)
- [ ] Asserts de `spec-executavel` presentes (estilo e validação humana)
- [ ] `tests/skills/test_documentation_and_adrs.py` criado (unit)
- [ ] Asserts de template presentes (`Modelo de Dados`/`Threat Model` intactos,
      instruções de validação novas)

**Verification:**
- [ ] `.venv/bin/pytest tests/skills/test_planning_and_task_breakdown.py \
      tests/skills/test_spec_executavel.py tests/skills/test_documentation_and_adrs.py \
      tests/scaffold/test_mapa_produto.py -m unit -q`

**Dependencies:** Tasks 4, 6, 7 e 8.

**Files likely touched:**
- `tests/skills/test_planning_and_task_breakdown.py`
- `tests/skills/test_spec_executavel.py`
- `tests/skills/test_documentation_and_adrs.py` (novo)
- `tests/scaffold/test_mapa_produto.py`

**Estimated scope:** M

## Task 13: Guards de Framework, prompts e `AGENTS.md` do repo + regressão (unidade 2 de 2)

**Description:** completar os guards do escopo (casos 1, 2, 7 e 8 da seção 7.4) e rodar a
regressão pontual: guard de validação de especificação e esboço/diagrama no Framework em
`test_workflow_consistency.py`; asserts de prompts (roteamento do `devflow`; capacidades
de `eng-software`, `dba`, `sec`; achado do `rev`); assert de instrução alinhada no
`AGENTS.md` do repo; regressão pontual do escopo com `-m unit` (evita disparar
`test_web_research.py::test_published_crwl_examples_execute`, marker `integration`).
Suítes por especialidade e `testes-produto` não executam aqui; executam na fase Testes.

**Acceptance criteria:**
- [ ] Guard novo de validação de especificação e esboço/diagrama no Framework
- [ ] Asserts de prompts presentes (5 prompts alterados)
- [ ] Assert de instrução alinhada no `AGENTS.md` do repo (frase de testes intacta,
      contagem 2)
- [ ] Regressão pontual verde no escopo alterado com `-m unit`
- [ ] Todos os testes novos usam marker `unit` (ADR-0005)

**Verification:**
- [ ] `.venv/bin/pytest tests/agents tests/skills tests/test_agents_md.py \
      tests/scaffold -m unit -q`

**Dependencies:** Tasks 1, 2, 10, 11 e 12.

**Files likely touched:**
- `tests/agents/test_workflow_consistency.py` ou `tests/test_agents_md.py`
- `tests/agents/` (asserts de prompts, se separados)

**Estimated scope:** M

## Task 14: Entregável do item 8 do escopo (prompt para os 14 links de `Seguranca.md`)

**Description:** ao final do ciclo (Finalização), `eng-software` prepara e entrega ao
humano um prompt pronto para ser usado em outra sessão para corrigir os 14 links
quebrados em `docs/specs/Seguranca.md` (linhas 7-8 apontam `[origem-sec]` para
`../../plan/otimizacao-custo-contexto.md`, arquivo removido; destino correto aponta para
artefatos permanentes como `docs/specs/regras-negocio.md` e ADRs 0008/0013). Referência:
pendência registrada na seção 5. Fora do escopo de arquivos deste ciclo: nenhum arquivo
produtivo é alterado aqui.

**Acceptance criteria:**
- [ ] Prompt autocontido entregue ao humano na conversa na Finalização
- [ ] Nenhum arquivo produtivo alterado por esta task

**Verification:**
- [ ] Conferência manual: prompt menciona as 14 referências e os destinos permanentes

**Dependencies:** Tasks 1-13 (entrega na Finalização).

**Files likely touched:**
- nenhum (entregável na conversa)

**Estimated scope:** S

#### Ordem e checkpoints

1. Fase A (Tasks 1-5): fundação de especificação, fundação primeiro conforme grafo.
   Tasks 3 e 11 têm edição e commit do `curador-produto` (Diretrizes; Premissa 1).
2. Checkpoint A: Framework, `FluxoDetalhado.svg` e templates prontos; apresentar as
   alterações de especificação ao humano e obter validação antes de commitar (regra do
   ciclo).
3. Fase B (Tasks 6-8): skills; podem paralelizar entre si após a Fase A.
4. Fase C (Tasks 10 e 11): prompts dos agentes e `AGENTS.md` do repo, conforme decisões
   P2-P5; lista de agentes afetados já apresentada (análise por agente); diffs de agentes
   exigem aprovação humana antes de commit.
5. Fase D (Tasks 12 e 13): guards e regressão do escopo, em duas unidades.
6. Checkpoint final: regressão verde; pronto para a revisão da construção (`rev`).
7. Task 9 encerrada sem alteração (decisão P1); sem execução.
8. Task 14 na Finalização: entrega do prompt do item 8 do escopo ao humano.

#### Verificação de ADRs existentes (ausência de conflito)

- ADR-0005 (taxonomia de testes): testes novos com marker `unit`. Sem conflito.
- ADR-0007 (detecção read-only de skills upstream): nenhuma skill afetada está congelada;
  `SKILL.md` locais são adaptações manuais, editáveis por fluxo normal. Sem conflito.
- ADR-0009 (skills de domínio nos perfis Copilot): skills editadas são materializadas no
  Copilot por cópia sincronizada no bootstrap; nenhum contrato muda. Sem conflito.
- Nenhum ADR novo é necessário: as mudanças são conteúdo de especificação documental e
  guardrails operacionais; nenhum contrato de adapter, registry ou strategy muda.
  Decisão P1 encerrou a única frente que poderia gerar skill nova e, com ela, ADR.

#### Riscos e mitigações

| Risco | Impacto | Mitigação |
|---|---|---|
| Caminho proibido em prompt ou template | Guard de agnosticismo quebra | Sem caminhos; testar a cada edição |
| Regra duplicada em três lugares | Manutenção dupla e divergência | Fonte única no Framework; demais referenciam |
| Revisor migrado sem decisão explícita | Encerrado pela decisão P1 (base mantido) | Sem ação; registro na Task 9 |
| Instrução nova citando fases | `test_agnosticismo_agentes` quebra | Capacidade, sem fases; testar a cada edição |
| Copilot não refletir `SKILL.md` alterado | Configurações divergentes | Rodar bootstrap; Copilot na regressão |
| Spec commitada sem validação humana | Viola item 7 do escopo | Checkpoint A obriga validação antes de commit |
| `UPSTREAM.md` desatualizado | Sync futuro diverge | `SKILL.md` locais são manuais; checar no commit |

#### Sem alteração prevista (verificadas, sem conflito)

- `harness-conf/templates/testes-validacao-produto-template.md` e
  `docs/specs/testes/testes-validacao-produto.md`: suítes de validação não mudam.
- `docs/specs/workflow-definicao-escopo.md` (REV-08a): workflow de Ideação; o `analista`
  nunca edita a Especificação do Produto e as histórias são validadas com o humano na
  entrevista; não produz especificações técnicas do Desenvolvimento, portanto a regra
  nova não se aplica a ele.
- `docs/specs/workflow-agentico-simples.md` (REV-08a): ciclo genérico planejar-executar-
  revisar, independente e não substituto do Framework; a transição para execução já exige
  plano aprovado e autorização humana; não cita especificações técnicas nem diagramas
  gerados, portanto nada a alinhar.
- `harness-conf/references/principios-documentacao.md` (REV-08c): filosofia de
  documentação técnica (doc derivável, executável, atualizada); não trata de validação
  humana nem de estilo de especificação. A regra nova tem fonte única no Framework e nas
  Regras de Documentação; duplicar aqui violaria fonte única.
- `src/opencode_config/`: nenhum comportamento de adapter muda; bootstrap só para
  re-sincronizar skills editadas ao Copilot (base global não muda, decisão P1).
- `harness-conf/AGENTS.base.md` e seus 7 guards: sem alteração (decisão P1); análise
  por bloco mantida como registro para futuras revisões do arquivo global.

### 7.2. Protótipos de UI (`front`) e Modelagem de Dados (`dba`)
- **UI (`front`):** não aplicável (repositório de configuração de agentes/docs/scripts, sem interface visual).
- **Dados (`dba`):** não aplicável (sem banco de dados/schema neste escopo).

### 7.3. Análise de Segurança (`sec`)

Análise do plano técnico (7.1) sob a ótica de segurança, com a skill `security-and-hardening`
carregada antes da avaliação. Ciclo documental e de governança: especificações, prompts de
agentes, templates, skills e `AGENTS.md` do repo; nenhum código produtivo, endpoint,
integração ou permissão nova.

#### Checklist de segurança do plano

- [x] Superfície de ataque: sem endpoint, integração, tool ou permissão nova; os blocos
      `permission:` dos agentes não são tocados pelas tasks.
- [x] Validação de entrada: sem nova entrada externa; a regra de limites de campo não se
      aplica (nenhum campo de dados novo neste ciclo).
- [x] Segredos: nenhum segredo novo; pins SHA-256 e digests em `docs/specs/Seguranca.md`
      são material público de integridade, não segredo.
- [x] Prompt injection: conteúdo novo é documental e gerado internamente; nenhum sync
      upstream neste ciclo (a regra de revisão de segurança na importação não é acionada);
      diffs de agentes e de Framework exigem apresentação ao humano antes de commitar.
- [x] Governança: a validação humana de especificação reforça controles existentes
      ("autoridade de validação é o HUMANO" no prompt do `sec`; premissa 7 do Framework
      ganha o caso "alteração de especificação"; `rev` vira segunda linha com achado).
- [x] Agnosticismo e caminhos: instruções novas escritas como capacidade, sem fases;
      guards (`test_agnosticismo_agentes`, `test_executores_instrucoes`,
      `test_line_width`) listados no verification das tasks pertinentes.
- [x] Sincronização Copilot/OpenCode: risco registrado com mitigação (bootstrap após
      edição de skills e prompts; Copilot incluído na regressão).
- [x] Controles do `AGENTS.md` global: decisão P1 mantém o base e seus 7 guards
      intocados; Task 9 encerrada sem alteração; nenhum controle sempre-carregado se
      perde.

#### Achados (formato achado · ação · severidade)

- **SEC-A1 · Achado (corrigido na correção da 1ª Revisão do Plano, REV-02):** a versão
  original afirmava que template e `docs/README.md` não listavam threat model; erro
  factual. O template `doc-readme-template.md` já declara `Modelo de Dados` (linhas 21,
  74 e 123) e `Threat Model` (linhas 22, 75 e 127), validados por
  `tests/scaffold/test_mapa_produto.py`. O achado real: apenas `docs/README.md` não
  lista a spec de segurança do repo (`docs/specs/Seguranca.md`) na tabela Elementos de
  Especificação (sem linha `Modelo de Dados`, pois este repo não tem banco de dados). A
  Task 1 pressupõe que a tabela inclui threat model. Sem a linha, specs de segurança
  podem ficar fora da regra de validação humana e da verificação do `rev`.
  **Ação:** decisão humana registrada (P5, "aprovo.", 2026-12-13): o Framework deixa
  explícito que toda especificação é sempre apresentada ao humano para validação; linha
  de threat model / requisitos de segurança entra na tabela de `docs/README.md` (Task
  3); no template, a declaração já existente de `Threat Model` permanece e a Task 4
  confere o alinhamento. Execução na Construção.
  **Severidade:** melhoria (decidida; não bloqueante).
- **SEC-A2 · Achado:** a formulação "revisadas ou apresentadas ao humano para validação"
  (item 1 do escopo; Task 1) admite leitura em que auto-revisão do agente satisfaz a
  regra, enfraquecendo o controle de validação humana para specs de segurança.
  **Ação:** o texto do Framework define que a validação é do humano; para threat model e
  requisitos de segurança, sempre apresentar ao humano, não apenas revisar. Decisão junto
  de SEC-A1 (P5).
  **Severidade:** melhoria (não bloqueante).

Nenhum achado bloqueante (high/critical). A decisão P5 ("aprovo.", 2026-12-13) cobre
SEC-A1 e SEC-A2; a execução das ações correspondentes ocorre na Construção. A análise da
Task 9 (P1) não gerou achado de perda de controle.

#### Controles preservados e reforçados (sem achado)

- Regras invioláveis do `sec` (achado high/critical bloqueante, não commitar, trade-off
  de segurança ao humano) preservadas; a mudança prevista no prompt é aditiva, com as
  frases obrigatórias protegidas por `test_executores_instrucoes`.
- Validação humana antes de commit para especificação alterada na Construção fecha a
  janela de drift silencioso de especificação (inclui threat model; cobertura confirmada
  pela decisão P5, 2026-12-13).
- A Task 13 cria guard da regra de validação no Framework: o controle não pode regredir
  silenciosamente em ciclos futuros.

#### Roteiro manual de segurança (fase Testes, `sec`, esforço `medium`)

1. Ler os diffs dos prompts alterados (`devflow`, `eng-software`, `dba`, `sec`, `rev`) e
   conferir: nenhum bloco `permission:` alterado; nenhuma regra inviolável removida;
   frases obrigatórias intactas.
2. Grep nos diffs novos (`git diff`, apenas conteúdo acrescentado por este ciclo; não no
   arquivo inteiro, pois `AGENTS.md`, templates e `documentation-and-adrs/SKILL.md` já
   contêm legitimamente referências a caminhos): nenhum caminho proibido
   (`docs/readme.md`, `plan/`, `docs/adr/`) e nenhuma menção nova a fases, etapas ou
   `devflow` fora de `devflow.md`.
3. Grep por segredos e URLs novas nos diffs (`password`, `secret`, `token`, `api_key`,
   `https://`): nenhuma credencial; URL externa nova só com revisão de segurança.
4. Conferir a presença da regra de validação humana de especificação no Framework,
   `docs/README.md`, templates e prompts alterados (guard da Task 13 e grep manual).
5. Conferir largura de linha (120 colunas) nos arquivos alterados.
6. Skills editadas: entre elas, só `documentation-and-adrs` possui `UPSTREAM.md` —
   conferir a consistência desse arquivo e que o `SKILL.md` local não foi sobrescrito;
   `spec-executavel` e `planning-and-task-breakdown` não têm `UPSTREAM.md` — para elas,
   conferir apenas que o `SKILL.md` local não foi sobrescrito por sync.

### 7.4. Plano de Testes (`qa`)

Análise baseada na leitura de `tests/agents/`, `tests/skills/`, `tests/test_agents_md.py`,
`tests/scaffold/test_mapa_produto.py` e na especificação
`docs/specs/testes/testes-validacao-produto.md`. Nenhuma suíte foi executada nesta fase
(restrição da fase PLANEJAMENTO).

#### Cobertura existente (estado verificado)

- **Framework (T1, T2):** protegem hoje `test_framework_anchors.py` (âncoras internas e
  links relativos) e `test_workflow_consistency.py` (executor/modelo nos registros, regra
  da Construção, contrato do devflow). Lacunas: nenhum guard exige validação humana de
  especificação (P5/SEC-A2) nem o formato P2 do esboço; guards novos na T13 (casos 1 e 2).
- **`docs/README.md` (T3):** protegem `test_workflows_are_product_specification_elements`
  (frases exatas), `test_mapa_produto.py`, `test_testes_produto_catalog.py`,
  `test_devflow.py`, `test_curador_produto.py`, `test_executores_instrucoes.py` e
  `test_agents_md.py`. Lacunas (P5/REV-01): `docs/specs/Seguranca.md` ausente do índice,
  da tabela de Elementos de Especificação e das Regras de Documentação; assert de frases
  exatas na T13 (caso 1). O restante do conteúdo novo é referência ao Framework (fonte
  única), sem guard de conteúdo próprio.
- **`doc-readme-template.md` (T4):** protegem `test_mapa_produto.py`,
  `test_agnosticismo_agentes.py` (scan de templates), `test_executores_instrucoes.py` e
  `test_line_width.py`. Lacuna: regras espelhadas sem assert de conteúdo (item da T12).
- **Template de Instruções por Agente (T5):** mesmos guards, com remoção do bloco devflow
  no scan de agnosticismo. Lacuna: instruções de validação para `eng-software`, `dba` e
  `sec` sem assert (item da T12).
- **Skill planning (T6):** protegem `test_planning_and_task_breakdown.py` (4 testes unit).
  Lacuna: asserts novos previstos na T12; suíte da skill não tem teste de 120 colunas.
- **Skill spec-executavel (T7):** protegem `test_spec_executavel.py` (13 testes unit,
  incl. largura de linha e conteúdo fora de escopo). Lacuna: asserts novos para estilo e
  validação humana (item da T12).
- **Skill documentation-and-adrs (T8):** nenhuma suíte dedicada; a skill aparece só em
  mapa de permissions, boilerplate e estrutura do repo. Lacuna: guard novo
  `tests/skills/test_documentation_and_adrs.py` (T12; casos 4 e 5, com P2 e P3).
- **Prompts dos agentes (T10):** protegem `test_agnosticismo_agentes.py` (8 agentes;
  conceitos e caminhos proibidos), `test_executores_instrucoes.py` (frases obrigatórias),
  `test_workflow_consistency.py`, `test_line_width.py` e as suítes por agente
  (`test_devflow.py`, `test_eng_software.py`, `test_sec.py`). Lacuna: asserts de validação
  de especificação nos 5 prompts alterados (`devflow`, `eng-software`,
  `dba` por REV-06, `sec`, `rev`), com formato P2 do esboço restrito a `eng-software.md`
  (REV2-01) — item da T13 (caso 7). Extensão P8 (2026-12-14): os asserts cobrem também
  `front`, `qa` e `curador-produto` (oito prompts no guard
  `test_validacao_especificacao_prompts.py`), com o formato P2 do esboço ausente nos três.
- **`AGENTS.md` do repo (T11):** protegem `test_agents_md.py` (8 testes unit) e a contagem
  de frases em `test_workflow_consistency.py`. Lacuna: assert da instrução nova para
  `eng-software`, `dba` e `sec` (item da T13, caso 8).
- **`AGENTS.base.md` (T9, intocado):** os 7 guards listados na seção 7.1. Sem lacuna; a
  regressão confirma a intocabilidade.

#### Pirâmide de testes (contagem estática, ADR-0005)

Contagem verificada por inspeção estática (AST, sem execução de suíte; números confirmados
pelo `rev` na seção 8, REV-09):

| Escopo | Total | `unit` | `integration` | `agent_eval` (E2E) | Conformidade |
|---|---|---|---|---|---|
| Repositório (`tests/`) | 1226 | 1085 (88,5%) | 112 (9,1%) | 29 (2,4%) | Conforme |
| Escopo revisado (`agents`, `skills`, `scaffold`, `agents_md`) | 428 | 427 (99,8%) | 1 (0,2%) | 0 (0,0%) | Conforme |

- Faixas aceitas (`unit >= 70%`, `integration <= 25%`, `E2E <= 15%`): atendidas nos dois
  recortes. O único teste `integration` do escopo é
  `tests/skills/test_web_research.py::test_published_crwl_examples_execute` (não afetado
  pelo ciclo; regressão usa `-m unit` para não dispará-lo).
- Testes novos deste ciclo são todos `unit` (decisão das T12/T13): verificam regras
  documentais por leitura de arquivo, sem nova fronteira de integração. Nenhum teste
  `integration` ou `agent_eval` novo é necessário neste ciclo.

#### Casos de teste unitários novos ou estendidos (esperados na T12/T13)

Critérios de aceitação são automatizáveis como guards de presença com frases literais
que mudam o veredito (padrão dos guards existentes: o teste cita o texto do documento;
mexer no texto quebra o teste). Estrutura por caso: pré-condição (arquivo no estado
pós-construção), ação (leitura e extração da seção), resultado esperado (assert das
frases da regra). Formato Gherkin não se aplica: as regras documentais deste repo são
especificação documental, e o padrão consolidado de verificação é o guard pytest.

1. **Framework, validação de especificação (T1; T13):** em
   `tests/agents/test_workflow_consistency.py`, teste novo que extrai o Fluxo Detalhado
   e verifica: sub-etapa de validação de especificação no Planejamento; passo de
   alteração de especificação na Construção com validação humana antes do commit;
   premissa de escalonamento citando alteração de especificação. P5/REV-01: o assert é
   literal na frase aprovada que exige que toda especificação produzida ou alterada seja
   **sempre apresentada ao humano** para validação (não pode haver a ambiguidade
   "revisadas ou apresentadas": a formulação que admita bastar revisão interna faz o
   teste falhar). Complemento `docs/README.md` (T3; P5): `docs/specs/Seguranca.md`
   presente no índice, na tabela de Elementos de Especificação (linha de threat model e
   requisitos de segurança, responsável `sec`) e nas Regras de Documentação (seção
   própria de threat model), por frases exatas no mesmo guard.
2. **Framework, esboço e diagrama (T2; T13):** no mesmo arquivo: esboço apresentado ao
   humano no Planejamento; diagrama definitivo na Construção; validação humana em
   mudança de alto nível que altere o diagrama acordado; sem conflito com a regeneração
   do artefato C4. P2/REV-03: assert do formato completo do esboço — Mermaid curto
   apresentado na conversa **e copiado no arquivo de planejamento**, **sem arquivo
   provisório em `docs/`** (o assert literal falha se o texto admitir artefato provisório
   de diagrama em `docs/`).
3. **Skill de planejamento (T6; T12):** asserts novos em
   `tests/skills/test_planning_and_task_breakdown.py`: as três afirmações (arquivo é do
   agente; humano não lê o plano; mostrar texto ou diagrama na conversa com referência
   para leitura opcional) e apontador a `question-orchestration` sem duplicar o
   protocolo; incluir teste de largura de linha para a skill.
4. **Skill spec-executavel (T7; T12):** asserts novos em
   `tests/skills/test_spec_executavel.py`: orientação de estilo (humanizado e sintético)
   e regra de validação humana como capacidade genérica; sem citar `humanizer-br` como
   parte da regra (P3); preservar o guard de conteúdo fora de escopo (texto novo não
   pode conter "plano", "Task", "Anexo" nem "fase"). REV-07: a trava real do guard
   `test_canonical_checklist_has_ten_items` conta **toda linha numerada** após
   `"Checklist de qualidade"` até o fim do arquivo e exige exatamente 10 itens; o texto
   novo entra antes dessa seção ou em bullets, sem numeração nova (o teste falha se uma
   linha numerada for adicionada em qualquer ponto após a seção).
5. **Skill documentation-and-adrs (T8; T12):** guard novo
   `tests/skills/test_documentation_and_adrs.py` (unit): esboço antes da construção,
   diagrama definitivo na construção, validação humana em mudança de alto nível,
   coerência com a regra do artefato C4 (sem duplicar regeneração) e largura de linha.
   P2/REV-03: assert do formato do esboço (Mermaid curto na conversa + cópia no arquivo
   de planejamento, sem arquivo provisório em `docs/`). P3/REV-03: assert da orientação
   textual de estilo humanizado e sintético, sem citar `humanizer-br`.
6. **Templates (T4, T5; T12):** asserts em `tests/scaffold/test_mapa_produto.py` ou guard
   unitário novo: regras espelhadas no template da Especificação do Produto;
   instruções de validação para `eng-software`, `dba` e `sec` no template de Instruções
   por Agente, com os demais agentes preservando `SEM INSTRUÇÕES A PEDIDO DO HUMANO`.
   REV-07: o template da Especificação do Produto é consumido por projetos-alvo sem este
   Framework: asserts de redação autocontida (sem citar o Framework) e de texto livre de
   todos os termos de `FORBIDDEN_CONCEPTS` de `test_agnosticismo_agentes.py`
   (`devflow`, `orquestr*`, `workflow*`, `mediaç*`, `mediad*`, `Fluxo(s)`, `fase(s)`,
   `etapa(s)`), exceto a exceção já registrada ("Fluxos de autenticação e autorização por
   perfil").
7. **Prompts (T10; T13):** asserts novos nos 5 prompts alterados: `devflow.md` roteia
   validação de especificação nas etapas 2 e 4, com `## Governança` avaliada/atualizada
   (REV-07c); `eng-software.md` instrui validação como capacidade, sem conceitos
   proibidos, incluindo o formato P2 do esboço (Mermaid curto na conversa + cópia no
   arquivo de planejamento, sem criar arquivo provisório de documentação; REV-03 e
   REV2-01); `sec.md` instrui validação como capacidade, sem conceitos proibidos e sem
   o formato P2 do esboço (REV2-01: diagrama definitivo é domínio de ADRs/C4 do
   `eng-software`); os asserts de prompt usam redação agnóstica de caminho (o texto
   novo não cita caminho de diretório do repo); `dba.md` (REV-06) instrui validação
   cobrindo a alteração do modelo `DBML` com validação humana antes de commitar;
   `rev.md` classifica especificação não validada pelo humano como achado; os 9 prompts
   sem mudança permanecem intocados (conferência por diff). Extensão P8 (2026-12-14):
   asserts novos em `front.md` (instrução com identidade visual e especificação de
   componentes visuais como exemplos; regra de alteração na implementação), `qa.md`
   (instrução com plano de testes, critérios de aceite e especificação de suítes; regra
   de alteração na correção de lacunas) e `curador-produto.md` (regra
   sempre-apresentada com Especificação do Produto, especificação de Testes de
   Validação de Produto e instruções por agente); os três sem o formato P2 do esboço e
   sem caminho de doc do repo no texto novo (o token de template
   `testes-validacao-produto-template.md`, pré-existente e legítimo do curador, fica
   fora do assert de caminho); largura de 120 colunas cobrindo os três arquivos.
8. **`AGENTS.md` do repo (T11; T13):** assert de instrução alinhada ao template para
   `eng-software`, `dba` e `sec`; REV-07: frases obrigatórias existentes preservadas,
   incluindo a frase de testes de `#### eng-software` exigida com `agents.count(...) == 2`
   pelo guard em `test_workflow_consistency.py` (a instrução nova é texto adicional e não
   altera a frase; contagem diferente de 2 quebra o teste).
9. **Regressão pontual do escopo (T13; REV-04):**
   `.venv/bin/pytest tests/agents tests/skills tests/test_agents_md.py tests/scaffold
   -m unit -q` verde, cobrindo os 427 testes `unit` existentes do escopo revisado mais
   os testes novos do ciclo (REV2-04c). O
   `-m unit` é obrigatório: sem ele, dispara
   `tests/skills/test_web_research.py::test_published_crwl_examples_execute`
   (marker `integration`), que requer ferramentas externas fora do escopo.
   Split: T12 executa os casos 3 a 6;
   T13 executa os casos 1, 2, 7 e 8 e a regressão. Todos os testes novos com marker
   `unit` (conferência na revisão do diff dos testes).

Atenção de construção (não altera teste): os textos novos devem evitar os termos que os
guards proíbem e respeitar as travas reais registradas nos casos 1, 2, 4, 6 e 8. Resumo:
`test_spec_executavel.py` proíbe "plano", "Task", "Anexo" e "fase" no corpo da skill, e o
guard do checklist conta toda linha numerada após "Checklist de qualidade" (caso 4);
`test_agnosticismo_agentes.py` proíbe fases, etapas, Fluxo, devflow, workflow e os
caminhos `docs/readme.md`, `plan/` e `docs/adr/` em agentes e templates (no template da
Especificação do Produto, todos os termos de `FORBIDDEN_CONCEPTS`, caso 6);
`test_executores_instrucoes.py` exige frases obrigatórias intactas; a frase de testes do
`AGENTS.md` do repo é exigida com contagem 2 (caso 8); âncoras internas novas do
Framework exigem slug de título existente (`test_framework_anchors.py`). Os literais dos
asserts P5 (sempre apresentada ao humano) e P2 (esboço Mermaid curto + cópia no arquivo
de planejamento) são citados do texto aprovado do Framework na T13; no Framework e na
skill de documentação o literal pode citar `docs/` (estrutura do repo e regra C4), mas
nos prompts a redação é agnóstica de caminho ("sem criar arquivo provisório de
documentação"; REV2-01). Texto que admita revisão interna como válida ou artefato
provisório quebra o guard.

#### Agregador `testes-produto` na fase TESTES

- Confirmado: o agregador `testes-produto` chama as suítes `backend` (pytest `-m all`
  da `.venv` do SO, ruff, shellcheck, PSScriptAnalyzer, cobertura igual ou acima de 70%,
  specs executáveis backend via Concordion) e `seguranca` (gitleaks, pip-audit, bandit,
  specs executáveis segurança), consolidando `{ status, findings[] }` e falhando se
  qualquer suíte falhar.
- Execução somente depois de todas as construções e revisões, sobre o conjunto
  acumulado; não roda nesta fase (restrição da fase PLANEJAMENTO).
- Suíte meta `testes-produto/tests/` roda somente quando os scripts mudam; nenhum
  script de suíte muda neste ciclo.
- A suíte pytest completa cobre as alterações documentais e de guardrails;
  `testes-produto` cobre o ciclo conforme
  `docs/specs/testes/testes-validacao-produto.md`.

#### Roteiro de verificação manual (fase TESTES)

1. **Validação humana das especificações (item 7 do escopo):** apresentar `git diff` de
   `docs/specs/framework-desenvolvimento-agentico.md`,
   `docs/specs/svgImage/FluxoDetalhado.svg` (T1, REV-08b) e `docs/README.md` (editado e
   commitado pelo `curador-produto`, REV-08d) ao humano; validação registrada antes de
   commitar.
2. **Validação dos diffs de agentes (regra do repo e P4):** apresentar `git diff` dos 5
   prompts alterados (`devflow.md`, `eng-software.md`, `dba.md`, `sec.md`, `rev.md`) e do
   `AGENTS.md` do repo (editado e commitado pelo `curador-produto`) antes de commitar.
3. **Conferência de intocados:** `git diff --name-only` não lista
   `harness-conf/AGENTS.base.md`, os 9 prompts sem mudança, os workflows
   (`workflow-definicao-escopo.md` e `workflow-agentico-simples.md`, REV-08a fechado sem
   alteração), `harness-conf/references/principios-documentacao.md` (REV-08c) nem
   arquivos fora do escopo.
4. **Sincronização dos harnesses (pós-testes):** rodar
   `./scripts/bootstrap_repo/configurar-repo.sh --yes` (WSL/Linux) e conferir que as
   três skills alteradas em `~/.config/opencode/skills/` refletem o conteúdo novo
   (symlinks) e que `~/.copilot/AGENTS.md` e as skills do Copilot materializam cópias
   idênticas. No Windows, conferir as cópias sincronizadas em
   `%USERPROFILE%\.config\opencode` e `%USERPROFILE%\.copilot`.
5. **Largura de linha (120 colunas):** conferência manual dos diffs em Markdown
   complementa os guards (`test_line_width.py` cobre agents, templates, references e
   base; skills são cobertas pelos testes próprios e pelos guards novos da T12).
6. **Entregável da Task 14 (Finalização):** conferir que o prompt entregue ao humano
   menciona as 14 referências quebradas de `docs/specs/Seguranca.md` e os destinos
   permanentes corretos (specs e ADRs 0008/0013), e que nenhum arquivo produtivo foi
   alterado por essa task.

Critérios não automatizáveis: juízo de estilo (humanizado e sintético) e aprovação
humana de conteúdo. Os guards verificam presença e ligação das regras; qualidade
subjetiva de escrita fica no roteiro manual.

## 8. Revisão do Plano (`rev`)

Revisão integrativa executada em instância independente sobre
`plan/validacao-especificacoes-e-agents-global.md`, confrontando escopo e
decisões humanas (itens 1 a 8 e P1 a P5), seções 6, 7.1, 7.3 e 7.4, Framework,
`docs/README.md`, templates, skills, prompts em `harness-conf/agents/`,
`AGENTS.md` e guards em `tests/`. Nenhuma suíte de testes foi executada;
utilizada apenas inspeção estática.

### Achados

| # | Achado (resumo; detalhes abaixo) | Ação recomendada | Severidade |
|---|---|---|---|
| REV-01 | Lacuna/Contradição: P5 não propagada (seção 6, Tasks 1/3/10, 7.4) | `eng-software` e `qa` | Bloqueante |
| REV-02 | Inconsistência factual em SEC-A1/P5 sobre `doc-readme-template.md` | `sec`, `eng-software` | Bloqueante |
| REV-03 | Lacuna P2/P3 nas Tasks 2, 8 (`documentation-and-adrs`), 10 e 7.4 | `eng-software` e `qa` | Bloqueante |
| REV-04 | Desalinhamento Task 12 vs 7.4; `test_mapa_produto` ausente; `-m unit` | `eng-software` e `qa` | Bloqueante |
| REV-05 | Contradição na Task 1 (premissa 8) e omissão do item 8 do escopo | `eng-software` | Bloqueante |
| REV-06 | Inconsistência sobre `dba.md`: fora da Task 10 vs Tasks 5 e 11 | `eng-software` | Média |
| REV-07 | Guards reais omitidos nas Tasks 4, 7, 10, 11 e seção 7.4 | `eng-software` e `qa` | Média |
| REV-08 | Escopo/autoria abertos: workflows, SVG, princípios e `curador-produto` | `eng-software` | Média |
| REV-09 | Números imprecisos da pirâmide na seção 7.4 (faixas conformes) | `qa` | Média |
| REV-10 | Desvios editoriais: Checkpoint final, seção 5, linha 76, `UPSTREAM.md` | `eng-software` e `sec` | Baixa |

### Detalhamento dos achados (`achado · ação · severidade`)

- **REV-01 · Achado:** A decisão P5 (linhas 172-177) não foi propagada para a
  seção 6 (linha 196), Task 1 (linha 346), Task 3 (linhas 396-416), Task 10
  (linhas 309-310 e 541-542) nem seção 7.4 (`qa`, linha 977 confirma pendência
  de asserts literais pós-P5). Mantém-se o texto ambíguo `"revisadas ou
  apresentadas"` e falta na Task 3 incluir `docs/specs/Seguranca.md` no índice,
  na tabela de Elementos de Especificação e nas Regras de Documentação de
  `docs/README.md`.
  **Ação:** Delegar a `eng-software` (atualizar seção 6 e Tasks 1, 3, 4, 10 e
  12) e a `qa` (incluir casos e asserts de P5 na seção 7.4).
  **Severidade:** Bloqueante.
- **REV-02 · Achado:** SEC-A1 (linhas 707-708) e P5 (linhas 161-177) partem de
  premissa factual incorreta sobre `harness-conf/templates/doc-readme-template.md`,
  que já declara `Modelo de Dados` (linhas 21, 74 e 123) e `Threat Model`
  (linhas 22, 75 e 127), ambos validados por
  `tests/scaffold/test_mapa_produto.py`. Apenas `docs/README.md` não lista a
  spec de segurança (`docs/specs/Seguranca.md`), e não possui `Modelo de Dados`
  por não haver BD neste repo.
  **Ação:** Delegar a `sec` (corrigir SEC-A1) e a `eng-software` (ajustar P5 e
  Tasks 3 e 4 para evitar duplicação no template e especificar a inclusão em
  `docs/README.md`); `devflow` deve comunicar o ajuste factual ao humano.
  **Severidade:** Bloqueante.
- **REV-03 · Achado:** A Task 8 (`documentation-and-adrs/SKILL.md`, linhas
  509-529) e o caso 5 do `qa` (linhas 835-838) omitem a orientação textual de
  estilo humanizado e sintético decidida em P3. Além disso, a decisão P2
  (esboço Mermaid curto na conversa e copiado no arquivo de planejamento, sem
  arquivo provisório em `docs/`) está incompleta na Task 2 (linha 378), na
  Task 8 (linhas 511-513) e ausente da atualização de `eng-software.md` na
  Task 10 (linhas 544-546).
  **Ação:** Delegar a `eng-software` (completar Tasks 2, 8 e 10) e a `qa`
  (estender casos 2, 5 e 7 na seção 7.4).
  **Severidade:** Bloqueante.
- **REV-04 · Achado:** A Task 12 (linhas 600-622) prevê apenas 2 arquivos de
  teste, divergindo dos 8 grupos de casos unitários definidos pelo `qa` na
  seção 7.4 (linhas 807-852), que incluem `test_documentation_and_adrs.py`
  (novo), `test_spec_executavel.py`, `test_mapa_produto.py`, testes de prompts
  e `test_agents_md.py`. O comando de Verification das Tasks 4, 5 e 12 não
  executa `tests/scaffold/test_mapa_produto.py`, e rodar `tests/skills` sem
  `-m unit` dispara `test_web_research.py::test_published_crwl_examples_execute`
  (`@pytest.mark.integration`).
  **Ação:** Delegar a `eng-software` (alinhar Task 12 à seção 7.4, avaliar
  split se exceder 5 arquivos e corrigir Verification das Tasks 4, 5 e 12 com
  `tests/scaffold/test_mapa_produto.py` e `-m unit`) e a `qa` (alinhar item 9).
  **Severidade:** Bloqueante.
- **REV-05 · Achado:** O critério 4 da Task 1 (linha 359) aplica ao Framework
  a proibição de descrever fases (premissa 8, agnosticismo), contradizendo os
  critérios 1 e 2 da mesma task (seções 2.x e 4.x do Fluxo Detalhado). Na
  mesma frente de aderência ao escopo, o item 8 confirmado pelo humano
  (entregar ao final do ciclo prompt pronto para corrigir os 14 links quebrados
  de `docs/specs/Seguranca.md`) não consta em nenhuma task nem nos checkpoints.
  **Ação:** Delegar a `eng-software` (corrigir critério 4 da Task 1 e incluir o
  entregável do item 8 em task ou checkpoint explícito).
  **Severidade:** Bloqueante.
- **REV-06 · Achado:** As Tasks 5 e 11 adicionam validação de especificações
  (incluindo alteração na construção) para `eng-software`, `dba` e `sec`, mas a
  Task 10 exclui `harness-conf/agents/dba.md`. Em `dba.md`, a regra inviolável
  cobre a Capacidade 1 (esboço inicial), não a alteração do modelo `DBML` na
  Capacidade 2 antes de commitar.
  **Ação:** Delegar a `eng-software` (reavaliar `dba.md` na análise de agentes
  e incluir na Task 10, ou registrar decisão explícita com aprovação humana).
  **Severidade:** Média.
- **REV-07 · Achado:** Quatro restrições objetivas de guards reais faltam nas
  tasks: (a) Task 4 (`doc-readme-template.md`) precisa de redação autocontida
  (projetos-alvo não têm o Framework deste repo) e livre de todos os termos de
  `FORBIDDEN_CONCEPTS`; (b) Task 7 (`spec-executavel/SKILL.md`) não alerta para
  `test_canonical_checklist_has_ten_items`, que conta toda linha numerada após
  `"Checklist de qualidade"` até o fim do arquivo; (c) Task 10 não avalia
  `## Governança` de `devflow.md`; (d) Task 11 não explicita preservar a frase
  de testes em `#### eng-software` exigida com `count == 2` em `AGENTS.md`.
  **Ação:** Delegar a `eng-software` (atualizar Tasks 4, 7, 10 e 11) e a `qa`
  (registrar a trava de lista numerada de `test_spec_executavel.py` em 7.4).
  **Severidade:** Média.
- **REV-08 · Achado:** Quatro pontos de escopo ou autoria permanecem abertos no
  Planejamento: (a) adiar para a Construção a checagem de
  `workflow-definicao-escopo.md` (já valida escopo com humano) e
  `workflow-agentico-simples.md` (não cita validação de spec alterada) conflita
  com o roteiro do `qa` (linha 885); (b) `docs/specs/svgImage/FluxoDetalhado.svg`
  resume as decisões humanas de Planejamento e Construção e não foi avaliado
  para sincronização; (c) `harness-conf/references/principios-documentacao.md`
  não foi avaliado nem listado em "Sem alteração prevista"; (d) Tasks 3 e 11
  editam `docs/README.md` e Diretrizes do `AGENTS.md` sob `eng-software` sem
  definir o papel de edição/commit do `curador-produto` previsto na Premissa 1.
  **Ação:** Delegar a `eng-software` (fechar avaliação no plano e escalar
  decisões de escopo ao humano via `devflow`).
  **Severidade:** Média.
- **REV-09 · Achado:** Na validação da pirâmide de testes
  (`test-driven-development`: unit ~80%, integration ~15%, E2E ~5%; faixas
  aceitas unit >= 70%, integration <= 25%, E2E <= 15%), tanto o repositório
  (1226 testes: 88,5% unit, 9,1% integration, 2,4% agent_eval) quanto o escopo
  revisado (428 testes: 99,8% unit, 0,2% integration, 0,0% agent_eval) estão
  dentro das faixas aceitas, sem desvio fora dos limites. Entretanto, a seção
  7.4 reporta números imprecisos (`unit ~90%, integration ~7%, agent_eval ~2%`,
  escopo `"100% unit"` e omissão de `tests/scaffold`).
  **Ação:** Delegar a `qa` (corrigir a tabela/texto da pirâmide na seção 7.4).
  **Severidade:** Média.
- **REV-10 · Achado:** Problemas editoriais no próprio plano: Checkpoint final
  (linha 634) aponta `"revisão do plano (rev)"` em vez de `"Revisão da
  Construção (rev)"`; seção 5 duplica blocos de decisão P1-P4 com datas
  divergentes (`2026-12-12` vs `2026-12-13`); linha 76 excede 120 colunas (134);
  item 6 do roteiro manual de segurança (linha 752) presume `UPSTREAM.md` em
  todas as skills editadas, mas apenas `documentation-and-adrs` o possui.
  **Ação:** Delegar a `eng-software` (ajustar linha 634, seção 5 e largura da
  linha 76) e a `sec` (precisar item 6 da seção 7.3).
  **Severidade:** Baixa.

### Validação da pirâmide de testes (instrução `rev` em `AGENTS.md`)

Contagem estática por AST em `tests/` (0 testes sem marker; sem execução de
suíte):

| Escopo | Total | `unit` | `integration` | `agent_eval` (E2E) | Conformidade |
|---|---|---|---|---|---|
| Repositório (`tests/`) | 1226 | 1085 (88,5%) | 112 (9,1%) | 29 (2,4%) | Conforme |
| Escopo revisado (`agents`, `skills`, `scaffold`, `agents_md`) | 428 | 427 (99,8%) | 1 (0,2%) | 0 (0,0%) | Conforme |

Faixas aceitas pela instrução de `rev` (`unit >= 70%`, `integration <= 25%`,
`E2E <= 15%`): atendidas em ambos os recortes. Os guards novos previstos para
a Task 12 verificam regras documentais e pertencem legitimamente ao nível
`unit`. A divergência numérica da seção 7.4 foi registrada em REV-09.

### Veredicto

- [ ] Aprovado sem ressalvas
- [ ] Aprovado com melhorias opcionais
- [x] Bloqueado — resolver achados bloqueantes (REV-01 a REV-05) antes de
      prosseguir (aciona automaticamente a 2ª revisão após correções)

### 2ª Revisão do Plano

Revisão integrativa independente (nova instância) sobre
`plan/validacao-especificacoes-e-agents-global.md` após as correções da 1ª
revisão (`REV-01` a `REV-10`), confrontando seções 5, 6, 7.1, 7.3, 7.4, 9 e 10
contra os insumos originais do humano (itens 1 a 8 e decisões P1 a P5) e os
arquivos reais do repositório (`docs/README.md`,
`docs/specs/framework-desenvolvimento-agentico.md`,
`docs/specs/svgImage/FluxoDetalhado.svg`, `docs/specs/Seguranca.md`,
`docs/specs/workflow-definicao-escopo.md`,
`docs/specs/workflow-agentico-simples.md`, templates, skills, prompts em
`harness-conf/agents/`, `AGENTS.md` e guards em `tests/`). Apenas inspeção
estática (AST e leitura de arquivos); nenhuma suíte foi executada.

#### Conferência das correções da 1ª revisão (`REV-01` a `REV-10`)

- **Resolvidos integralmente:** `REV-02` (erro factual do template corrigido na
  seção 5, Tasks 3/4 e SEC-A1), `REV-05` (premissa 8 na Task 1 corrigida e
  Task 14 criada para o item 8 do escopo), `REV-07` (guards reais registrados nas
  Tasks 4, 7, 10, 11 e seção 7.4), `REV-08` (workflows, `FluxoDetalhado.svg`,
  `principios-documentacao.md` e autoria do `curador-produto` fechados no plano)
  e `REV-09` (números exatos da pirâmide na seção 7.4).
- **Resolvidos na frente principal, com resíduo ou novo desvio:** `REV-01` e
  `REV-06` (propagados em 6, 7.1 e 7.4, mas com resíduos na seção 7.3/9 e linha
  303); `REV-03` (P2 e P3 completos nas Tasks 2, 8 e 7.4, mas P2 foi estendida
  indevidamente a `sec.md` na Task 10 e no caso 7 de 7.4); `REV-04` (split
  T12/T13 e `-m unit` aplicados, mas `test_mapa_produto.py` faltou no
  `Verification` da Task 5 e a seção 7.3 ainda cita `Task 12`); `REV-10`
  (largura de linha zerada em 120 colunas e seção 5/checkpoint corrigidos, mas
  sobram data `2026-12-12` na seção 7.3 e ordem invertida na seção 10).

#### Achados (2ª Revisão)

| # | Achado (resumo; detalhes abaixo) | Ação recomendada | Severidade |
|---|---|---|---|
| REV2-01 | Contradição de papel/caminho: P2 atribuída a `sec.md` e `docs/` em prompts | `eng-software` e `qa` | Média |
| REV2-02 | Desalinhamento em 7.3/9 (`sec`): sem `dba.md`, `Task 12`, P5 e data antiga | `sec` | Média |
| REV2-03 | Lacuna residual de REV-04: `test_mapa_produto.py` ausente na Task 5 | `eng-software` | Baixa |
| REV2-04 | Desvios editoriais/numéricos em 7.1, 7.4 e ordem cronológica na seção 10 | `eng-software` e `qa` | Baixa |

#### Detalhamento dos achados (`achado · ação · severidade`)

- **REV2-01 · Achado:** Contradição de papel e risco de acoplamento a caminho na
  correção de REV-03: a Task 10 (linhas 592-597 e 609-610) e o caso 7 da seção
  7.4 (linhas 1033-1035) atribuem o formato P2 de esboço de diagrama (ADRs e C4;
  diagrama definitivo na construção) também a `sec.md`. Porém `sec.md` não
  produz ADRs nem diagramas C4 (responsabilidade exclusiva de `eng-software` em
  `docs/README.md` e no template), não possui a skill `documentation-and-adrs` e
  na Construção apenas gera configurações de segurança (Framework, tabela de
  agentes). Além disso, ambos os trechos instruem registrar o literal
  `"sem arquivo provisório em docs/"` nos prompts de agentes, contrariando a
  regra do Framework (linha 29) de manter prompts independentes de caminhos
  fixos do repositório.
  **Ação:** Delegar a `eng-software` (restringir o formato P2 a
  `eng-software.md` na Task 10 e usar redação agnóstica de caminho nos prompts,
  como "sem criar arquivo provisório de documentação") e a `qa` (alinhar o caso
  7 da seção 7.4).
  **Severidade:** Média.
- **REV2-02 · Achado:** Inconsistência e lacuna de cobertura na seção 7.3
  (`sec`) e em `### Evidências (sec)` após a 2ª rodada de correções: (a) o item
  1 do roteiro manual de segurança (linha 892) ainda lista apenas 4 prompts
  (`devflow`, `eng-software`, `sec`, `rev`), omitindo `dba.md` (adicionado à
  Task 10 por REV-06); (b) as linhas 887 e 901 referenciam `"Task 12"` para o
  guard do Framework, movido para a `Task 13` no split de REV-04; (c) a linha
  885 (`"se a P5 confirmar a cobertura"`) e a seção 9 (`"decisão pendente P5"`,
  linhas 1300-1301) ainda tratam P5 como aberta; (d) as linhas 861 e 875
  registram a data `2026-12-12`, divergindo da data unificada `2026-12-13` das
  seções 5, 9 e 10. Como nota operacional, o grep do item 2 (linhas 895-897)
  deve inspecionar apenas os diffs novos, pois `AGENTS.md`, templates e
  `documentation-and-adrs/SKILL.md` já contêm legitimamente referências a
  `docs/README.md`, `plan/ui/`, `docs/adr/` e `#### devflow`.
  **Ação:** Delegar a `sec` (incluir `dba.md` no item 1, atualizar `Task 12`
  para `Task 13`, alinhar status e data `2026-12-13` de P5 em 7.3 e 9, e
  escopar o grep do item 2 aos diffs novos).
  **Severidade:** Média.
- **REV2-03 · Achado:** Lacuna residual de REV-04: o bloco `Verification` da
  Task 5 (linhas 489-491) continua sem `tests/scaffold/test_mapa_produto.py`,
  que contém 4 testes unitários cobrindo diretamente
  `diretrizes-regras-produto-agents-md-template.md`, listando
  `tests/test_agents_md.py` no lugar. A cobertura ainda ocorre na Task 12 e na
  regressão da Task 13, mas falta na verificação imediata da Task 5.
  **Ação:** Delegar a `eng-software` (adicionar
  `tests/scaffold/test_mapa_produto.py` ao `Verification` da Task 5).
  **Severidade:** Baixa.
- **REV2-04 · Achado:** Desvios editoriais e numéricos remanescentes: (a) a
  análise de `devflow` na seção 7.1 (linha 303) ainda usa `"apresentadas ou
  validadas"` em vez de `"apresentar sempre ao humano"` (P5 e Task 10); (b) a
  subseção `"Sem alteração prevista"` (linhas 811-814) duplica a entrada de
  `harness-conf/AGENTS.base.md` e mantém `docs/specs/svgImage/FluxoDetalhado.svg`
  dentro da lista de intocados com nota de saída; (c) a seção 7.4 reporta
  contagens imprecisas em `test_spec_executavel.py` (`14` vs 13 reais, linha
  936), `test_agents_md.py` (`7` vs 8 reais, linha 948) e regressão `-m unit` no
  caso 9 (`428` vs 427 unitários existentes mais novos, linha 1047); (d) a seção
  10 (linhas 1390-1403) lista a 2ª rodada do `qa` antes da 1ª Revisão do Plano
  do `rev`, invertendo a ordem cronológica.
  **Ação:** Delegar a `eng-software` (itens a, b e d) e a `qa` (item c).
  **Severidade:** Baixa.

#### Validação da pirâmide de testes (2ª Revisão, instrução `rev` em `AGENTS.md`)

Recontagem estática independente por AST em `tests/` (0 testes sem marker; sem
execução de suíte):

| Escopo | Total | `unit` | `integration` | `agent_eval` (E2E) | Conformidade |
|---|---|---|---|---|---|
| Repositório (`tests/`) | 1226 | 1085 (88,5%) | 112 (9,1%) | 29 (2,4%) | Conforme |
| Escopo revisado (`agents`, `skills`, `scaffold`, `agents_md`) | 428 | 427 (99,8%) | 1 (0,2%) | 0 (0,0%) | Conforme |

Faixas aceitas pela instrução de `rev` (`unit >= 70%`, `integration <= 25%`,
`E2E <= 15%`): atendidas nos dois recortes e números da tabela da seção 7.4
confirmados como exatos (REV-09 resolvido). Todos os guards novos previstos nas
Tasks 12 e 13 pertencem ao nível `unit`.

#### Veredicto (2ª Revisão)

- [ ] Aprovado sem ressalvas
- [x] Aprovado com melhorias opcionais (0 Bloqueantes; 2 Médias e 2 Baixas;
      pela regra da 2ª revisão do Framework, achados de severidade Média exigem
      decisão humana sobre correção e eventual 3ª revisão antes de avançar)
- [ ] Bloqueado — resolver achados bloqueantes antes de prosseguir

## 9. Evidências de Testes — Planejamento

### Evidências (eng-software)

- [ ] Testes novos: 0 criados nesta fase (Planejamento não escreve código nem testes)
- [ ] Testes totais: não executados nesta fase (restrição: somente planejamento;
      suítes por especialidade e `testes-produto` não rodam aqui)
- [ ] Análise estática: conferência manual de largura de linha (120 colunas) no arquivo
      de planejamento editado (nenhuma linha acima do limite)
- [ ] Regressão incremental: não aplicável nesta fase (nenhum código produtivo alterado)
- [ ] Decisão recebida de quem o acionou: P1-P5 decididas pelo humano (2026-12-13);
      Task 9 encerrada sem alteração; verificação explícita dos 14 prompts de agentes
      realizada (análise por agente na seção 7.1: 5 mudam, 9 sem mudança, com
      justificativa); lista de agentes afetados registrada para apresentação ao humano
      conforme a regra "Sincronização Workflow ↔ Agentes"
- [ ] Correção de achados da 1ª revisão: REV-01 a REV-08 e REV-10 aplicadas ao plano
      (seção 5 unificada com data 2026-12-13; "sempre apresentada ao humano" propagada;
      `Seguranca.md` no escopo da Task 3; template sem duplicação, fato verificado;
      estilo e P2 completos nas Tasks 2, 8 e 10; Task 12 dividida em 12 e 13 alinhadas à
      seção 7.4 com `-m unit`; Task 14 para o item 8 do escopo; `dba.md` incluído na
      Task 10; guards reais citados nas Tasks 4, 7, 10 e 11; workflows, SVG e
      `principios-documentacao.md` avaliados agora; autoria de `docs/README.md` e
      `AGENTS.md` do repo definida para o `curador-produto` conforme a Premissa 1;
      checkpoint final corrigido para a revisão da construção). REV-09 (pirâmide) é do
      `qa`.

### Evidências (sec)

- [x] Requisitos analisados: 2 riscos identificados (SEC-A1, SEC-A2), ambos melhoria,
      nenhum bloqueante
- [x] Correções aplicadas: 0 nesta fase (Planejamento registra os achados e a decisão
      P5 aprovada pelo humano em 2026-12-13; as correções pertencem à Construção)
- [x] Roteiro manual de segurança gravado na seção 7.3 (6 itens; execução na fase
      Testes, conforme o ponto de execução definido na especificação)
- [x] Skill obrigatória `security-and-hardening` carregada antes da análise;
      `code-review-and-quality` não acionada (sem revisão de código nesta fase)
- [x] Decisão recebida de quem o acionou: instruções `sec` = `SEM INSTRUÇÕES A PEDIDO DO
      HUMANO` (`AGENTS.md` do repo); esforço `high` conforme o mapa da seção 3
- [x] Suítes e `testes-produto` não executados nesta fase (restrição da fase Planejamento)

### Evidências (qa)

- [ ] Plano de testes: 8 casos de teste unitários novos ou estendidos
      especificados (seção 7.4, itens 1-8) + 1 regressão pontual do escopo
      com `-m unit` alinhada ao split T12/T13 (REV-04); 6 roteiros manuais
      para a fase TESTES (incl. entregável da Task 14)
- [ ] Correção da 1ª Revisão do Plano aplicada na seção 7.4: REV-01 (asserts
      P5 no caso 1: sempre apresentada ao humano, sem "revisadas ou
      apresentadas"; `docs/specs/Seguranca.md` em `docs/README.md`), REV-03
      (casos 2, 5 e 7 com P2 completa e estilo P3), REV-04 (pirâmide e
      regressão alinhadas ao split T12/T13 e ao escopo com `tests/scaffold`),
      REV-07 (trava do checklist numerado, guard `count == 2` e
      `FORBIDDEN_CONCEPTS` no template) e REV-09 (números exatos da pirâmide)
- [ ] Testes executados: 0 nesta fase (restrição da fase PLANEJAMENTO;
      suítes por especialidade e `testes-produto` executam na fase TESTES,
      após todas as construções e revisões)
- [ ] Cobertura: análise estática da pirâmide (repositório: 1226 testes, 88,5%
      unit, 9,1% integration, 2,4% agent_eval; escopo revisado: 428 testes,
      99,8% unit, 0,2% integration, 0,0% agent_eval; conforme ADR-0005);
      lacuna encontrada: skill `documentation-and-adrs` sem suíte dedicada,
      tratada como guard novo na seção 7.4
- [ ] Cenários não cobertos por automação: juízo de estilo e aprovação
      humana de especificações e agentes (roteiro manual na seção 7.4)
- [ ] Skills carregadas: `test-driven-development`, `tests-as-spec`,
      `planning-and-task-breakdown`, `spec-executavel` (checklist aplicado
      aos critérios de aceitação automatizáveis)

## 9.1. Evidências de Testes — Revisão do Plano

### Evidências (rev)

- [x] Artefato lido: `plan/validacao-especificacoes-e-agents-global.md`
      (mais `AGENTS.md`, `docs/README.md`,
      `docs/specs/framework-desenvolvimento-agentico.md`,
      `docs/specs/workflow-definicao-escopo.md`,
      `docs/specs/workflow-agentico-simples.md`, `docs/specs/Seguranca.md`,
      `docs/specs/svgImage/FluxoDetalhado.svg`, templates, skills, prompts
      de agentes e guards em `tests/`)
- [x] Plano ou insumos originais recebidos consultados: sim (itens 1 a 8 do
      escopo e decisões humanas P1 a P5)
- [x] Checklist integrativo: 9 dimensões verificadas (BD e UI N/A; segurança,
      testes/pirâmide, docs/Diretrizes, specs, aderência ao plano/insumos,
      cobertura total do escopo, contradições/lacunas e Workflow <-> agentes)
- [x] Pirâmide de testes validada estaticamente (AST, sem rodar suítes):
      repositório `tests/` com 1226 testes (88,5% unit, 9,1% integration,
      2,4% agent_eval); escopo revisado com 428 testes (99,8% unit, 0,2%
      integration, 0,0% agent_eval); ambos dentro das faixas aceitas
      (`unit >= 70%`, `integration <= 25%`, `E2E <= 15%`)
- [x] Achados encontrados: 10 total (5 Bloqueantes, 4 Médias, 1 Baixa)
- [x] Skills carregadas: `code-review-and-quality`,
      `test-driven-development`, `documentation-and-adrs`, `tests-as-spec`,
      `security-and-hardening`
- [x] Suítes de teste e `testes-produto` não executados (restrição de `rev`)

### Evidências (rev) — 2ª Revisão

- [x] Artefato lido: `plan/validacao-especificacoes-e-agents-global.md`
      (conferência completa das seções 1 a 10 e dos 10 achados da 1ª revisão,
      confrontados com `AGENTS.md`, `docs/README.md`,
      `docs/specs/framework-desenvolvimento-agentico.md`,
      `docs/specs/svgImage/FluxoDetalhado.svg`,
      `docs/specs/svgImage/FluxoDesenvolvimento.svg`,
      `docs/specs/workflow-definicao-escopo.md`,
      `docs/specs/workflow-agentico-simples.md`, `docs/specs/Seguranca.md`,
      templates, `principios-documentacao.md`, skills, prompts em
      `harness-conf/agents/` e guards em `tests/`)
- [x] Plano ou insumos originais recebidos consultados: sim (itens 1 a 8 do
      escopo e decisões humanas P1 a P5)
- [x] Checklist integrativo: 9 dimensões verificadas (BD e UI N/A; segurança,
      testes/pirâmide, docs/Diretrizes, specs, aderência ao plano/insumos,
      cobertura total do escopo, contradições/lacunas e Workflow <-> agentes)
- [x] Verificações pontuais estáticas (sem rodar suítes): 0 linhas acima de 120
      colunas no plano; 14 usos quebrados de `[origem-sec]` em
      `docs/specs/Seguranca.md`; 287 linhas em `AGENTS.base.md`; 35 skills;
      apenas `documentation-and-adrs` entre as 3 skills editadas possui
      `UPSTREAM.md`
- [x] Pirâmide de testes revalidada estaticamente (AST, sem rodar suítes):
      repositório `tests/` com 1226 testes (88,5% unit, 9,1% integration,
      2,4% agent_eval; 0 sem marker); escopo revisado com 428 testes (99,8%
      unit, 0,2% integration, 0,0% agent_eval); ambos dentro das faixas aceitas
      (`unit >= 70%`, `integration <= 25%`, `E2E <= 15%`)
- [x] Achados encontrados: 4 total (0 Bloqueantes, 2 Médias, 2 Baixas)
- [x] Skills carregadas: `code-review-and-quality`,
      `test-driven-development`, `documentation-and-adrs`, `tests-as-spec`,
      `security-and-hardening`
- [x] Suítes de teste e `testes-produto` não executados (restrição de `rev`)

## 9.2. Evidências de Testes — Construção

### Evidências (curador-produto — Tasks 3 e 11)

- [x] `docs/README.md` (Task 3): `docs/specs/Seguranca.md` incluído no
      índice dos Documentos de Especificação, na tabela de Elementos de
      Especificação (linha `Threat Model e Requisitos de Segurança`,
      responsável `sec`) e nas Regras de Documentação (subseção própria
      `###### Threat Model e Requisitos de Segurança`) — P5/REV-01
- [x] `docs/README.md` (Task 3): Regras Gerais com a regra de validação
      humana de especificação (sempre apresentada ao humano; fonte única
      no Framework, referenciada sem duplicar texto) e disciplina de
      estilo P7 (um conceito por item, frases curtas, glossário fixo sem
      sinônimos, critério verificável e identificador estável, EARS
      apenas como referência opcional, sem formulários longos); RNF com
      medida quantitativa objetiva em frase curta; nenhuma menção a
      `humanizer-br` (P3)
- [x] Formato da linha de segurança conferido no arquivo real:
      `docs/specs/Seguranca.md` é Concordion-Markdown executável
      (verificações `[pass]`), registrado como
      "Concordion-Markdown — spec executável"
- [x] `AGENTS.md` (Task 11): regra de validação de especificação
      adicionada às Instruções por Agente de `eng-software` (parágrafo
      adicional), `dba` e `sec` (substituíram
      `SEM INSTRUÇÕES A PEDIDO DO HUMANO`), escrita como capacidade sem
      fases, alinhada ao escopo do template (Task 5) — P4
- [x] Guard preservado: frase "Sempre execute os testes automatizados
      relacionados às modificações feitas" com contagem exata 2 em
      `AGENTS.md` (subseções `eng-software` e `front` intactas);
      `analista`, `revisor-historia`, `qa` e `curador-produto`
      permanecem com `SEM INSTRUÇÕES A PEDIDO DO HUMANO`
- [x] Links adicionados verificados: `specs/Seguranca.md` (a partir de
      `docs/README.md`) resolve para `docs/specs/Seguranca.md`, arquivo
      existente; nenhum link novo em `AGENTS.md`; os 14 links quebrados
      de `docs/specs/Seguranca.md` não foram tocados (fora do escopo,
      pendência da Task 14)
- [x] Largura de linha conferida nos arquivos editados: nenhuma linha
      nova acima de 120 colunas (`docs/README.md` mantém 4 linhas
      longas pré-existentes de tabelas não editadas neste ciclo;
      `AGENTS.md` sem linha acima do limite)
- [x] Nenhum `git add` e nenhum commit executados: diffs de
      `docs/README.md` e `AGENTS.md` aguardam validação humana (regra
      do ciclo, item 7 do escopo; REV-08d: commit pertence ao
      `curador-produto` após a validação)
- [x] Suítes de teste e `testes-produto` não executados nesta fase
      (restrição da Construção; execução pertence à fase Testes)
- [x] Skills carregadas: `documentation-and-adrs` (obrigatória para
      criação/atualização de docs); `git-workflow-and-versioning`
      pendente para a etapa de commit, após validação humana
- [x] Commit executado após aprovação humana (2026-12-14, "sim" na
      validação dos cinco pontos do diff em conversa): apenas
      `docs/README.md` commitado pelo `curador-produto`, hash
      `fe3a5db879cb9f808bac817a9a07c3e8ae6dc6b0`, mensagem
      `docs(readme): valida especificações com o humano e inclui
      threat model`; sem push; demais arquivos do ciclo permanecem
      sem commit

### Evidências (eng-software — Tasks 1, 2, 4, 5, 6, 7, 8, 10, P7-segurança e 13)

- [x] Task 1 (Framework): nova sub-etapa 2.2 "Validação das
      especificações" no Planejamento (sempre apresentada ao humano;
      lista de artefatos; esboço copiado no Arquivo de Planejamento),
      antigos 2.2/2.3 renumerados para 2.3/2.4; novo passo 4.2
      "Alteração de especificação na construção" com validação humana
      antes de prosseguir e antes do commit (antigo gate renumerado
      para 4.3); premissa 7 de escalonamento inclui especificação
      produzida no ciclo com a lista de artefatos — P5
- [x] Task 2 (Framework + SVG): esboço no Planejamento e diagrama
      definitivo na Construção com formato definido pela Especificação
      do Produto do projeto, sem citar Mermaid/C4 no Framework nem no
      prompt do `eng-software` (P6; verificado por grep); mudança de
      alto nível que altere o diagrama acordado exige nova validação;
      `FluxoDetalhado.svg` atualizado nos blocos 2 e 4 e no `<desc>`,
      XML válido conferido com `xml.dom.minidom` — P2/P6
- [x] Task 4 (`doc-readme-template.md`): Regras Gerais com validação
      humana sempre e disciplina P7; RNF com medida quantitativa
      objetiva em frase curta; Threat Model com as 4 perguntas de
      Shostack e tabela STRIDE de colunas fixas
      `ID | STRIDE | Componente | Vetor | Impacto | Mitigação | Risco
      residual` + validação humana; seção Arquitetura (Diagrama
      Gerado) com ciclo esboço/definitivo e Mermaid/C4 mantido como
      padrão personalizável; tabela do índice sem duplicação de
      `Modelo de Dados`/`Threat Model`
- [x] Task 5 (template de Instruções por Agente): regra de validação
      em `eng-software` (parágrafo adicional), `dba` e `sec`
      (substituíram `SEM INSTRUÇÕES A PEDIDO DO HUMANO`); demais
      agentes preservados; redação sem os termos de
      `FORBIDDEN_CONCEPTS`
- [x] Task 6 (`planning-and-task-breakdown`): nova seção "O plano é
      artefato do agente" (humano não lê o plano; mostrar texto ou
      diagrama na conversa com referência ao arquivo para leitura
      opcional; apontador a `question-orchestration`) + item no
      checklist final
- [x] Task 7 (`spec-executavel`): nova seção "Disciplina de escrita e
      validação" antes do Checklist de qualidade (sem linha numerada
      nova após o checklist; sem "plano", "Task", "Anexo", "fase";
      sem `humanizer-br`) — P7/P3
- [x] Task 8 (`documentation-and-adrs`): seções "Esboço e diagrama
      definitivo" (ciclo P2, formato pela Especificação do Produto,
      regeneração do artefato gerado) e "Disciplina de escrita" (P7,
      sem `humanizer-br`) + item no checklist de Verificação
- [x] P7-segurança (`security-and-hardening/SKILL.md`): seção Threat
      Modeling com as 4 perguntas de Shostack, tabela STRIDE de
      colunas fixas e apresentação ao humano para validação
- [x] Task 10 (5 prompts): `devflow.md` ganhou passos 2.6/4.4 e linha
      de Governança "Humano valida especificação";
      `eng-software.md` ganhou passos 8/9 na capacidade 1 e parágrafo
      na Etapa 3 (formato P2 agnóstico de formato e de caminho);
      `dba.md` ganhou "**Validação do modelo**" cobrindo alteração
      surgida na construção com validação antes do commit; `sec.md`
      ganhou passo 6 e saída de validação na capacidade 1 e parágrafo
      na capacidade 3, sem formato P2; `rev.md` ganhou item de
      checklist "Validação humana de especificação" (alteração sem
      validação antes do commit é achado); nenhum caminho de doc do
      repo introduzido nos prompts
- [x] Task 13 (testes): guard novo
      `tests/agents/test_validacao_especificacao_prompts.py` (33
      testes unit) cobrindo os casos 1, 2, 7 e 8 da seção 7.4 e a
      disciplina P7 nos templates, skills e prompts (frases literais
      que mudam o veredito; asserts agnósticos de Mermaid/C4 no
      Framework e no `eng-software.md`; largura de 120 colunas nos
      arquivos editados de `harness-conf/`; numeração sem duplicidade
      no Framework). Teste de largura não cobre `docs/` (regra do repo
      aplica-se a agents/templates; Framework tem linhas longas
      pré-existentes fora do ciclo)
- [x] Execução: `.venv/bin/pytest -m unit -q` no arquivo novo (31
      passaram; 1 falha de largura por linhas pré-existentes do
      Framework, corrigida ao reescopar o teste) e regressão do escopo
      do caso 9 (`tests/agents tests/skills tests/test_agents_md.py
      tests/scaffold -m unit -q`): **470 passaram, 1 deselecionado**
      (teste `integration` de web-research, fora do escopo); 0 falhas
- [x] `AGENTS.md` do repo (caso 8) validado por guard sem edição
      própria: instruções de `eng-software`, `dba` e `sec` já
      presentes da Task 11 do `curador-produto`
- [x] Nenhum `git add` e nenhum commit executados; `docs/README.md`,
      `AGENTS.md` e `AGENTS.base.md` não tocados; agregador
      `testes-produto` não executado
- [x] Skills aplicadas (conceito, sem carga completa por restrição de
      contexto): test-driven-development (guard red-green), clean-code,
      code-simplification, tests-as-spec (testes existentes intactos),
      planning-and-task-breakdown, documentation-and-adrs,
      writing-for-agents, spec-executavel, code-review-and-quality;
      `git-workflow-and-versioning` permanece para o commit após
      validação humana

### Evidências (eng-software — correção pós-feedback humano, 2026-12-14)

- [x] Correção A (reversão no template): parágrafos de validação de
      especificações removidos de `eng-software`, `dba` e `sec` no
      template de Instruções por Agente; `dba`/`sec` voltaram a
      `SEM INSTRUÇÕES A PEDIDO DO HUMANO`; `eng-software` só com o
      parágrafo original de testes (frase intacta). Verificação:
      `git diff -- harness-conf/templates/
      diretrizes-regras-produto-agents-md-template.md` vazio
- [x] Correção A (testes): dois testes do caso 8 removidos do guard
      novo (`AGENTS.md` e template); nenhum teste negativo criado;
      guards dos 5 prompts, Framework, skills e demais artefatos
      preservados. `tests/scaffold/test_mapa_produto.py` e
      `tests/test_agents_md.py` não citavam as frases removidas
      (grep confirmando), nenhuma alteração neles
- [x] Correção B (lista aberta nos prompts): enumeração reescrita como
      "abrangendo qualquer artefato de especificação do produto,
      como ... entre outros" em `devflow.md` (passo 2.6 e Governança),
      `eng-software.md` (item 9 e parágrafo da Etapa 3), `sec.md`
      (item 6) e `rev.md` (checklist); `dba.md` sem lista, intocado;
      âncoras de teste atualizadas para as frases novas; ≤ 120
      colunas conferida nos 4 prompts editados e no guard
- [x] Arquivos aprovados intocados: Framework, SVG, `AGENTS.md`,
      `docs/README.md`, `AGENTS.base.md` e skills sem alteração nesta
      correção
- [x] Execução: `.venv/bin/pytest tests/agents/
      test_validacao_especificacao_prompts.py tests/agents/
      test_framework_anchors.py tests/agents/
      test_workflow_consistency.py tests/test_agents_md.py
      tests/scaffold/test_mapa_produto.py tests/skills/
      test_spec_executavel.py -m unit -q` → **99 passaram**, 0 falhas
      (o briefing citava `tests/scaffold/test_spec_executavel.py`,
       caminho inexistente; suíte real em `tests/skills/`).
       Agregador `testes-produto` não executado; nenhum commit, add,
       checkout, restore ou stash

### Evidências (eng-software — extensão P8 aos prompts `front`, `qa` e `curador-produto`, 2026-12-14)

- [x] Decisão humana de 2026-12-14 aplicada (P8, seção 5): regra
      genérica de validação de especificações por capacidade
      estendida a `front.md`, `qa.md` e `curador-produto.md`
- [x] `front.md`: item 11 na prototipagem (apresentar ao humano
      toda especificação produzida ou alterada, com identidade
      visual e especificação de componentes visuais como exemplos;
      conteúdo na conversa com referência ao arquivo; auto-revisão
      não substitui a validação), item de saída e regra de
      alteração na implementação (validação antes de prosseguir e
      antes do commit); aprovação de protótipo e identidade visual
      preservada
- [x] `qa.md`: item 8 no planejamento de testes (plano de testes,
      critérios de aceite e especificação de suítes como exemplos,
      mesmo formato), item de saída e regra de alteração na
      correção de lacunas da revisão de testabilidade
- [x] `curador-produto.md`: regra "sempre apresentada ao humano"
      na abertura de `## O que você faz` (Especificação do Produto,
      especificação de Testes de Validação de Produto e instruções
      por agente como exemplos) e item de validação no Contrato
      Operacional; aprovação por seção, aval de commit e controle
      da solicitação por quem o acionou preservados
- [x] Formato P2 do esboço mantido somente em `eng-software.md`;
      os três prompts novos sem "esboço" (assert negativo no
      guard); texto novo sem os termos de `FORBIDDEN_CONCEPTS`
- [x] Reflow de quebras de linha, sem mudança de conteúdo, em
      `devflow.md` (passo 2.6) e `eng-software.md` (parágrafo de
      alteração na construção); texto achatado preservado (guards
      de literal verdes)
- [x] Guard `tests/agents/test_validacao_especificacao_prompts.py`
      estendido: três testes novos, teste de caminhos ampliado aos
      8 prompts (token de template pré-existente do curador
      escopado, com comentário) e largura de 120 colunas cobrindo
      os três arquivos; RED confirmado antes dos prompts
      (4 falhas, incluindo a de caminho)
- [x] Execução: `.venv/bin/pytest tests/agents -m unit -q` →
      **344 passaram**, 0 falhas; agregador `testes-produto` e
      suíte completa não executados (restrição da Construção)
- [x] Nenhum `git add` e nenhum commit; Framework, SVG,
      `docs/README.md`, `AGENTS.md`, `AGENTS.base.md`, templates e
      skills intocados nesta extensão
- [x] Skills aplicadas: `writing-for-agents` (carregada, edição de
      prompts); test-driven-development, tests-as-spec, clean-code,
      code-simplification e git-workflow-and-versioning aplicadas
      como conceito, sem carga completa por restrição de contexto

### Evidências (eng-software — fechamento do lote da Construção, 2026-12-14)

- [x] Testes relacionados ao lote inteiro, pela `.venv` do checkout, antes dos commits:
      `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py
      -m unit -q` → **475 passaram, 1 deselecionado** (teste `integration` de web-research,
      fora do marcador), 0 falhas. Agregador `testes-produto` e suíte completa não
      executados (restrição da fase)
- [x] Commits por caminho explícito (nenhum `git add -A`/`git add .`), na ordem
      a→d, mantendo testes verdes em cada passo: (a) `41fd1fca` `docs(skills):
      adiciona disciplina de escrita, esboço de diagrama e threat model` (4 skills
      + `harness-conf/templates/doc-readme-template.md`); (b) `0cf98006` `feat(framework):
      valida especificações com o humano no planejamento e na construção`
      (`docs/specs/framework-desenvolvimento-agentico.md` +
      `docs/specs/svgImage/FluxoDetalhado.svg`); (c) `6c55bd6b` `feat(agentes):
      apresentam especificações ao humano para validação` (oito prompts +
      `tests/agents/test_validacao_especificacao_prompts.py`); (d) checkpoint deste plano,
      commit próprio imediatamente após este arquivo (hash registrado no retorno ao
      `devflow`; hash do commit não pode se autorreferenciar)
- [x] Todos os diffs do lote previamente aprovados pelo humano em 2026-12-14
      (Framework/SVG "ok, tá aprovado."; oito prompts "sim"; skills, template e
      teste "sim"); `docs/README.md` não tocado (commitado pelo `curador-produto`
      em `fe3a5db8`)
- [x] Nenhum stage de arquivo fora da lista do briefing; nenhum push; nenhum
      `--no-verify`; hooks nem config do git alterados; nenhum hook reprovou
- [x] Lote da Construção commitado; pendência: id da instância U9 na seção 4 a
      registrar pelo `devflow` (nenhum id de sessão exposto ao subagente)
- [x] Skills carregadas: `git-workflow-and-versioning`

## 10. Histórico de Alterações Relevantes

- **2026-12-12 (`devflow`, `zai-coding-plan/glm-5.4`):** Criação do Arquivo de Planejamento após verificação
  inicial do `curador-produto`, confirmação do escopo pelo humano e definição do mapa de modelos e esforço.
- **2026-12-12 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Plano técnico preenchido: fonte canônica e
  seções do `AGENTS.md` global mapeadas, tabela de migração base → skills com guards de teste, 10 tasks em
  4 fases, verificação de ADRs e regras de produto; perguntas P1-P4 registradas para mediação humana. Correção
  mecânica de largura de linha (120 colunas) aplicada às linhas pré-existentes deste arquivo.
- **2026-12-13 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Decisões P1-P4 do humano registradas na seção 5:
  base global intocado (Task 9 encerrada sem alteração), esboço Mermaid na conversa + cópia no plano, estilo por
  orientação textual sem `humanizer-br` em specs, instrução de validação também no `AGENTS.md` deste repo. Verificação
  explícita dos 14 prompts de agentes adicionada ao plano (análise por agente com
  justificativa); Tasks 10 (agentes) e 11 (AGENTS.md do repo) criadas; ex-Task 10 renumerada
  para Task 12; regras de produto, ordem, riscos e evidências atualizados. Correção mecânica
  de largura de linha (120 colunas) aplicada às linhas novas de registro de instâncias.
- **2026-12-13 (`sec`, `zai-coding-plan/glm-5.3-flash`):** Análise de segurança do plano técnico registrada na
  seção 7.3: nenhum achado bloqueante; 2 melhorias (SEC-A1 threat model ausente da tabela Elementos de Especificação;
  SEC-A2 ambiguidade "revisadas ou apresentadas") consolidadas na pergunta P5 para decisão humana; roteiro manual de
  segurança (6 itens) gravado para a fase Testes; governança, agnosticismo, segredos, sincronização Copilot/OpenCode e
  controles do base global verificados sem achado.
- **2026-12-13 (`qa`, `zai-coding-plan/glm-5.3-flash`):** Plano de testes preenchido na seção 7.4: cobertura
  existente mapeada por arquivo do escopo (guards e lacunas), pirâmide de testes verificada por contagem estática
  (conforme ADR-0005), 8 casos de teste unitários novos ou estendidos esperados na Task 12 (incl. guard novo para a
  skill `documentation-and-adrs`, hoje sem suíte dedicada), confirmação do agregador `testes-produto` para a fase
  TESTES e roteiro manual de validação humana de especificações, diffs de agentes e sincronização dos harnesses.
  Nenhuma suíte executada (restrição da fase PLANEJAMENTO).
- **2026-12-13 (`rev`, `zai-coding-plan/glm-5.4`):** 1ª Revisão do Plano concluída em instância independente
  (seções 8 e 9.1): 10 achados (5 Bloqueantes, 4 Médias, 1 Baixa), veredicto **Bloqueado**. Validada
  estaticamente a pirâmide de testes (repositório e escopo dentro das faixas aceitas; divergência numérica na
  seção 7.4 reportada em REV-09). Nenhuma correção aplicada e nenhuma suíte executada.
- **2026-12-13 (`qa`, `zai-coding-plan/glm-5.3-flash`, 2ª rodada):** Correção dos achados REV-01, REV-03,
  REV-04, REV-07 e REV-09 atribuídos ao `qa` (seção 7.4): asserts P5 no caso 1 (toda especificação sempre
  apresentada ao humano, sem "revisadas ou apresentadas"; `docs/specs/Seguranca.md` em `docs/README.md` no
  índice, tabela e Regras de Documentação) e pendência pós-P5 removida das evidências; casos 2, 5 e 7
  estendidos com o formato P2 do esboço e o estilo P3 (sem `humanizer-br`), incluindo `dba.md` na T10; item 9
  alinhado ao split T12/T13 com `-m unit` (evita `test_web_research.py` de integração) e `tests/scaffold`;
  travas reais registradas (checklist numerado de `spec-executavel`, `agents.count(...) == 2` no `AGENTS.md`
  do repo, `FORBIDDEN_CONCEPTS` no template); pirâmide corrigida com os números exatos (1226: 88,5%/9,1%/2,4%;
  escopo 428: 99,8%/0,2%/0,0%); roteiro manual atualizado (SVG, 5 prompts, intocados REV-08a/c e Task 14).
  Nenhuma suíte executada (restrição da fase PLANEJAMENTO).
- **2026-12-13 (`qa`, `zai-coding-plan/glm-5.3-flash`, 3ª rodada):** Correção dos achados REV2-01 e
  REV2-04c (item c) da 2ª Revisão do Plano (seção 7.4): formato P2 do esboço restrito a `eng-software.md` no
  caso 7 (`sec.md` instrui apenas validação como capacidade, sem o formato P2, pois diagrama definitivo é domínio
  de ADRs/C4 do `eng-software`) e asserts de prompt com redação agnóstica de caminho ("sem criar arquivo
  provisório de documentação", sem citar `docs/`); contagens corrigidas (`test_spec_executavel.py` 13 testes,
  `test_agents_md.py` 8 testes, regressão `-m unit` cobre 427 testes `unit` existentes mais os novos).
  Nenhuma suíte executada (restrição da fase PLANEJAMENTO).
- **2026-12-13 (`sec`, `zai-coding-plan/glm-5.3-flash`):** Correção dos achados REV-02 e REV-10 atribuídos ao `sec`
  na 1ª Revisão do Plano (seção 7.3): SEC-A1 reescrita com o fato exato (o template já declara `Modelo de Dados` e
  `Threat Model`, validados por `tests/scaffold/test_mapa_produto.py`; apenas `docs/README.md` não lista
  `docs/specs/Seguranca.md`) e decisão P5 refletida; item 6 do roteiro manual precisado (só `documentation-and-adrs`
  possui `UPSTREAM.md`).
- **2026-12-13 (`eng-software`, `zai-coding-plan/glm-5.3-flash`, 2ª rodada):** Correção dos achados REV-01 a
  REV-08 e REV-10 atribuídos ao `eng-software` (REV-09 é do `qa`): decisão P5 propagada ("sempre apresentada ao
  humano" nas seções 5/6 e Tasks 1, 3, 4, 10 e guards); `docs/specs/Seguranca.md` incluído na Task 3; template
  sem duplicação de `Modelo de Dados`/`Threat Model` (REV-02); estilo P3 e formato P2 completos nas Tasks 2, 8
  e 10 (REV-03); Task 12 dividida em Tasks 12-13 alinhadas aos 8 grupos da seção 7.4, com `-m unit` e
  `test_mapa_produto.py` nas verificações (REV-04); critério de premissa 8 da Task 1 corrigido e Task 14 criada
  para o item 8 do escopo (REV-05); `dba.md` incluído na Task 10 (REV-06); guards reais citados nas Tasks 4, 7,
  10 e 11 (REV-07); workflows, SVG e princípios de documentação avaliados e fechados com justificativa e autoria
  de `docs/README.md`/`AGENTS.md` definida para o `curador-produto` (REV-08); seção 5 unificada com data
  2026-12-13, checkpoint final corrigido para a revisão da construção e largura de linha conferida no arquivo
  inteiro (REV-10).
- **2026-12-13 (`rev`, `zai-coding-plan/glm-5.4`, 2ª revisão):** 2ª Revisão do Plano concluída em instância
  independente (seções 8 e 9.1): todos os bloqueantes da 1ª revisão resolvidos na frente principal; 4 achados
  encontrados (0 Bloqueantes, 2 Médias: REV2-01 sobre P2 em `sec.md` e caminho `docs/` em prompts, REV2-02 sobre
  desalinhamento da seção 7.3/9 com `dba.md`, Task 13 e P5; 2 Baixas: REV2-03 sobre `test_mapa_produto.py` na Task 5
  e REV2-04 editorial/numérico). Pirâmide revalidada estaticamente (conforme). Nenhuma correção aplicada e nenhuma
  suíte executada.
- **2026-12-13 (`sec`, `zai-coding-plan/glm-5.3-flash`, 2ª rodada):** Correção do achado REV2-02 (Média) atribuído ao
  `sec` (seções 7.3 e 9): `dba.md` incluído no item 1 do roteiro manual de segurança (5 prompts); referências do guard
  do Framework atualizadas de Task 12 para Task 13; P5 tratada como decidida, com data unificada 2026-12-13 em 7.3 e
  9; grep do item 2 escopado aos diffs novos (`git diff`), pois `AGENTS.md`, templates e `documentation-and-adrs/
  SKILL.md` já contêm legitimamente referências a caminhos.
- **2026-12-13 (`curador-produto`, `zai-coding-plan/glm-5.3-flash`):** Construção das Tasks 3 e 11 SEM commit
  (evidências na seção 9.2): `docs/README.md` ganhou `docs/specs/Seguranca.md` no índice, na tabela de Elementos de
  Especificação (linha `Threat Model e Requisitos de Segurança`, responsável `sec`) e na subseção própria de Threat
  Model nas Regras de Documentação; Regras Gerais com validação humana de especificação (fonte no Framework) e estilo
  P7 (sem `humanizer-br`, P3); RNF com medida quantitativa; `AGENTS.md` ganhou a regra de validação de especificações
  nas Instruções por Agente de `eng-software` (parágrafo adicional; frase de testes preservada, contagem 2), `dba` e
  `sec` (P4). Link `specs/Seguranca.md` verificado; largura de linha conferida; diffs aguardam validação humana antes
  do commit.
- **2026-12-14 (`curador-produto`, `zai-coding-plan/glm-5.3-flash`):** Correção na Construção (sem commit), por decisão
  humana durante a validação dos diffs: a regra genérica de validação de especificações sai das Instruções por Agente
  do `AGENTS.md` deste repo, que servem para estender o comportamento dos agentes; a regra genérica vive no corpo dos
  prompts em `harness-conf/agents/`. `AGENTS.md` restaurado ao estado anterior ao ciclo (`git diff -- AGENTS.md` vazio;
  frase de testes intacta, contagem 2). Decisão P4 revogada e critérios da Task 11 marcados como revertidos (seção 5);
  a parte da Task 5 que repetia a regra no template de projetos novos é revertida pelo `eng-software`. `docs/README.md`
  segue em validação com o humano, sem alteração nesta correção.
- **2026-12-13 (`eng-software`, `zai-coding-plan/glm-5.3-flash`, 3ª rodada):** Construção das Tasks 1, 2, 4, 5, 6,
   7, 8, 10, P7-segurança e 13 SEM commit (evidências na seção 9.2): Framework ganhou 2.2 de validação de
   especificações, 4.2 de alteração de especificação na construção e premissa 7 estendida (P5), com esboço no
   Planejamento e diagrama definitivo na Construção agnósticos de formato (P2/P6); `FluxoDetalhado.svg` sincronizado
   (XML válido); template de README com Shostack/STRIDE, RNF quantitativa e disciplina P7 mantendo Mermaid/C4 como
   padrão personalizável; template de Instruções por Agente com validação em `eng-software`/`dba`/`sec`; skills
   `planning-and-task-breakdown`, `spec-executavel`, `documentation-and-adrs` e `security-and-hardening` com as
   regras P2/P3/P7; 5 prompts (`devflow`, `eng-software`, `dba`, `sec`, `rev`) roteando validação humana de
   especificação com redação agnóstica de caminho e formato P2 restrito ao `eng-software`; guard novo
   `tests/agents/test_validacao_especificacao_prompts.py` (casos 1, 2, 7 e 8 + P7) e regressão `-m unit` do escopo
   verde (470 passaram, 1 deselecionado). `docs/README.md`, `AGENTS.md` e `AGENTS.base.md` intocados; diffs
   aguardam validação humana antes do commit.
- **2026-12-14 (`eng-software`, `zai-coding-plan/glm-5.3-flash`, 4ª rodada):** Correções locais após feedback humano na
   validação dos diffs, SEM commit (evidências na seção 9.2). Decisão humana: regra genérica de validação de
   especificações vive no corpo (prompt) dos agentes; as Instruções por Agente do `AGENTS.md` servem para estender
   comportamento com regras específicas do projeto, não para repetir regra genérica. Correção A: parágrafos de
   validação removidos do template de Instruções por Agente (`eng-software`, `dba`, `sec`; `dba`/`sec` voltaram a
   `SEM INSTRUÇÕES A PEDIDO DO HUMANO`) — critérios da Task 5 que repetiam a regra no template ficam REVERTIDOS
   (seção 5); `git diff` do template vazio, conferido; asserts do caso 8 (template e `AGENTS.md`) removidos do guard
   novo, sem teste negativo; guards dos 5 prompts, do Framework e dos demais artefatos preservados. Correção B
   (condição da aprovação do Framework/diagrama): enumeração de tipos de especificação reescrita como lista aberta
   ("abrangendo qualquer artefato de especificação do produto, como ... entre outros") em `devflow.md` (passo 2.6 e
   Governança), `eng-software.md` (item 9 e parágrafo da construção), `sec.md` (item 6) e `rev.md` (checklist);
   asserts do guard atualizados para as frases novas. Arquivos aprovados (Framework, SVG, `AGENTS.md`,
   `docs/README.md`, `AGENTS.base.md`, skills) intocados. Testes: 99 passaram nos 6 arquivos relacionados
   (`test_spec_executavel.py` executado em `tests/skills/`, caminho citado no briefing em `tests/scaffold/` não
   existe), 0 falhas; largura ≤ 120 colunas conferida nos arquivos editados.
- **2026-12-14 (`eng-software`, `zai-coding-plan/glm-5.3-flash`, 5ª rodada):** Extensão da regra genérica de validação
   pela decisão humana P8: instrução de capacidade em `front.md`, `qa.md` e
   `curador-produto.md` (instrução, item de saída e regra de alteração onde o agente atua
   na construção; formato P2 do esboço permanece só no `eng-software`); reflow sem
   mudança de conteúdo em `devflow.md` (passo 2.6) e `eng-software.md` (parágrafo da
   construção); guard `tests/agents/test_validacao_especificacao_prompts.py` estendido
   aos oito prompts (3 testes novos, caminhos e largura de 120 colunas). Seções 5, 7.4
    (caso 7), análise por agente e Task 10 atualizadas. `.venv/bin/pytest tests/agents
    -m unit -q`: 344 passaram, 0 falhas. Sem commit; diffs aguardam validação humana.
- **2026-12-14 (`devflow`, `zai-coding-plan/glm-5.4`):** Validação humana dos diffs da Construção,
  feita na conversa e registrada aqui: (a) Framework e `FluxoDetalhado.svg` APROVADOS ("ok, tá
  aprovado."), depois de dois ajustes a pedido do humano (lista de tipos de especificação aberta no
  Framework, na premissa 7 e no passo 2.2; coluna de agentes do quadro Planejamento do SVG
  restaurada); (b) `AGENTS.md` do repo sem alteração, conforme decisão humana; (c) `docs/README.md`
  APROVADO ("sim"), com as 26 linhas novas do `curador-produto`; (d) Bloco 3 (oito prompts, quatro
  skills, template de README e guard novo) em apresentação. Nenhum commit até o fechamento do Bloco 3.
- **2026-12-14 (`devflow`, `zai-coding-plan/glm-5.4`):** Bloco 3, parte 1: os oito prompts de agentes
  (`curador-produto`, `dba`, `devflow`, `eng-software`, `front`, `qa`, `rev`, `sec`) APROVADOS pelo
  humano ("sim"), apresentados na conversa. Bloco 3, parte 2: quatro skills
  (`planning-and-task-breakdown`, `documentation-and-adrs`, `spec-executavel`,
  `security-and-hardening`), `harness-conf/templates/doc-readme-template.md` e o guard
  `tests/agents/test_validacao_especificacao_prompts.py` (24 testes) APROVADOS pelo humano
  (  "sim"). Todos os diffs do ciclo estão validados; próximos passos: commits por papel
  (`curador-produto`: `docs/README.md`; `eng-software`: restante e checkpoint do plano).
- **2026-12-14 (`curador-produto`, `zai-coding-plan/glm-5.3-flash`):** Commit de `docs/README.md` (Task 3) após a
  aprovação humana registrada acima ("sim"): hash `fe3a5db879cb9f808bac817a9a07c3e8ae6dc6b0`, mensagem
  `docs(readme): valida especificações com o humano e inclui threat model`; stage exclusivo do arquivo aprovado
  (26 inserções), sem push. Demais arquivos do ciclo permanecem sem commit, sob guarda do `eng-software`. Hash
  registrado também na seção 9.2.
- **2026-12-14 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Fechamento do lote da Construção: commits
  por caminho explícito, sem `git add -A`, sem push e sem `--no-verify`. Ordem e hashes:
  (a) `41fd1fca` `docs(skills): adiciona disciplina de escrita, esboço de diagrama e threat model`
  (quatro skills + template de README); (b) `0cf98006` `feat(framework): valida especificações com o
  humano no planejamento e na construção` (Framework + SVG); (c) `6c55bd6b` `feat(agentes):
  apresentam especificações ao humano para validação` (oito prompts + guard novo). Antes dos commits:
  `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py -m unit -q`
  → **475 passaram, 1 deselecionado**, 0 falhas. Commit (d) do checkpoint deste plano:
  `chore(plano): checkpoint da construção do ciclo de validação de especificações`
  (hash registrado no retorno ao `devflow`; hash do commit não se autorreferencia).
  Placeholder do id da instância na entrada "Commits U9" mantido para o `devflow` registrar
  (nenhum id de sessão exposto ao subagente).

