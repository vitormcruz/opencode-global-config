Status: FINALIZAÇÃO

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
- Commits U9, `eng-software`, instância nova `ses_d8893b563ffeja4452XXswBRNG`, `glm-5.3-flash` /
  `low`. Motivo: tarefa independente (commit do lote da Construção e checkpoint do plano),
  abrange artefatos feitos por U6 e por U8, e os contextos delas são longos. Handoff: todos os
  diffs aprovados pelo humano em 2026-12-14; lote commitado em quatro commits, working tree limpo.
- Revisão Construção U10, `rev`, instância nova `ses_d888e761affeW6hvdaOtyg3qL1`, `glm-5.4` /
  `high`. Motivo: revisão em instância independente, sem reutilizar instância do executor e sem
  usar o histórico dele como contexto. Handoff: cinco commits do ciclo (`fe3a5db8`, `41fd1fca`,
  `0cf98006`, `6c55bd6b`, `20b56ebc`), com todos os diffs validados pelo humano. Retorno: não
  bloqueado, 0 Bloqueantes, 2 Médias (RC-01, RC-02) e 5 Baixas (RC-03 a RC-07); relatório na
  seção 8. Correções em mediação (P9 a P11 na seção 5; RC-01, RC-02, RC-05 e RC-07 roteados).
- Correção U11, `eng-software`, instância nova, `glm-5.3-flash` / `medium`. Motivo: unidade nova
  (correções da Revisão da Construção em Framework, prompts, skill de documentação, guard e
  testes), com escopo maior que os artefatos de U8 e sem contexto confiável em uma instância só
  (U6 longa, U9 só commits). Handoff de entrada: relatório do `rev` na seção 8; P9, P10 e P11
  decididas na seção 5; RC-01, RC-05, RC-07 (a, c), RC-02 (caixas das Tasks 12 e 13), divisão
  dos testes (P9) e trecho do esboço no Framework (P10 a). Ordem da leva: U11 primeiro, porque
  a divisão dos testes muda o estado que `sec` (7.3) e `qa` (7.4) descrevem nos roteiros.
  Id da instância: `ses_d84ca05d8ffe6x2QiPI1FlhOfF`. Handoff de saída: correções aplicadas no
  working tree, sem commit; guard dividido em 7 arquivos de teste mais o helper
  `tests/guards_md.py`; 476 testes `unit` passando; SVG sem alteração; trechos para validação
  humana na seção 9.3.
- Correção U2 (reuso, `medium`): mesma instância de U2 (`sec`). Motivo: correção local na
  mesma seção (7.3), com contexto confiável. Handoff: atualizar o roteiro manual de segurança
  ao estado real (RC-02).
- Correção U3 (reuso, `medium`): mesma instância de U3 (`qa`). Motivo: correção local na mesma
  seção (7.4), com contexto confiável. Handoff: atualizar o roteiro manual de testes e a 7.4 ao
  estado real (RC-02).
- Correção U7 (reuso, `medium`): mesma instância de U7 (`curador-produto`). Motivo: correção
  local nos mesmos artefatos (`docs/README.md` e Task 14), com contexto confiável. Handoff:
  incluir o esboço na regra de diagrama do `docs/README.md` (P10 b) e o ponto do threat model
  no prompt da Task 14 (P11).
- Commits U7 (reuso, `medium`): mesma instância de U7. Motivo: continuação da mesma unidade (o
  `docs/README.md` que U7 editou), contexto confiável; separação de papéis de committer.
  Handoff: humano aprovou o diff do `docs/README.md` em 2026-12-14 ("sim", ponto 6 da segunda
  parte da validação); commit só desse arquivo.
- Commits U12, `eng-software`, instância nova, `glm-5.3-flash` / `low`. Motivo: tarefa
  independente (commits do lote de correções e checkpoint do plano), com briefing mais barato
  que o contexto longo da U11 depois de uma rodada de muitas edições. Handoff de entrada:
  humano aprovou os diffs em 2026-12-14 ("ok" para os pontos 1 e 2; "sim" para os pontos 3 a
  6); commit de Framework, 7 prompts, skill de documentação e testes divididos, mais o
  checkpoint do plano, depois do commit do `docs/README.md` pelo U7.
  Id da instância: `ses_d84950e69ffe720Gt3GikCJ4Wd`. Handoff de saída: quatro commits (`7dad88fe`
  Framework, `a4ad37ef` agentes, `a46df4d6` skills, `73694d04` testes) e checkpoint `87656b81`;
  476 testes `unit` passando antes dos commits; working tree limpo; sem push.
- Revisão Construção U13, `rev`, instância nova, `glm-5.4` / `high`. Motivo: 2ª rodada da
  Revisão da Construção autorizada pelo humano em 2026-12-14 ("sim"), porque a 1ª rodada teve
  duas Médias (RC-01 e RC-02), já corrigidas; revisão em instância independente, sem
  reutilizar instância do executor e sem usar o histórico dele como contexto. Handoff de
  entrada: intervalo `20b56ebc..87656b81` (`f63e8e5b`, `7dad88fe`, `a4ad37ef`, `a46df4d6`,
  `73694d04`, `87656b81`), com todos os diffs validados pelo humano; relatório da 1ª rodada
  na seção 8 e correções nas seções 9.3 e 10.
  Id da instância: `ses_d83b76b38ffer3rKNuPi06ipLN`. Handoff de saída: 0 Bloqueantes, 0 Médias,
  4 Baixas (N1 a N4); RC-01, RC-02, RC-03, RC-04 e RC-06 resolvidos, RC-05 e RC-07 parciais;
  relatório na seção 8, evidências na 9.3 e histórico na seção 10.
- Correção Revisão Construção U14, `eng-software`, instância nova, `glm-5.3-flash` / `medium`.
  Motivo: unidade nova de correção (achados da 2ª rodada) e contexto longo acumulado na U11,
  cuja correção da RC-07a introduziu a regressão da N2; briefing autocontido com o estado
  persistido. Handoff de entrada: N1 (redação de quem apresenta no template e em três skills,
  mais literais dos guards), N2 (repor linhas em branco no Framework) e N4 (remover os nove
  itens de largura redundantes; decisão do `devflow` pela P9), com o relatório da 2ª rodada na
  seção 8. Sem commit até o humano validar os diffs de especificação.
  Id da instância: `ses_d83a0bf36ffeOllJo5v2cYHcmq`. Handoff de saída: N1, N2 e N4 aplicadas
  sem commit; 467 testes `unit` passaram no escopo (1 deselecionado); igualdade de conteúdo do
  Framework provada contra `HEAD`; lista "trecho anterior → trecho novo" na seção 9.3.
  Reutilizada em 2026-12-15 para o commit do lote: continuação da mesma unidade de trabalho
  (mesmos artefatos e objetivo), com contexto curto e confiável; esforço `low`. Handoff de
  entrada: validação humana dos cinco trechos ("ok", seção 10) e o estado novo desde a saída
  anterior (junção de duas linhas no passo 2.4 do Framework pelo `devflow`; registros do
  `devflow`, do `qa` e do `sec` no plano). Handoff de saída: cinco commits (`a63b64f6`
  Framework, `6c39e26e` skills, `cdea1881` template, `4c7ee40b` testes, `72dd75b8` checkpoint
  do plano); 467 testes `unit` passando antes dos commits; working tree limpo; sem push.
- Correção Revisão Construção U15, `qa`, instância nova, `glm-5.3-flash` / `medium`. Motivo:
  registros da seção 7.4 (itens ii, iii e v da N3), com os valores finais depois da U14;
  instância nova pela dúvida sobre a confiabilidade do contexto acumulado da U3.
  Id da instância: `ses_d838dded7ffePajpS0uD5yBSkP`. Handoff de saída: itens ii, iii e v da N3
  corrigidos na seção 7.4; pirâmide recontada (repositório 1253, escopo 455, 468 coletados).
- Correção Revisão Construção U16, `sec`, instância nova, `glm-5.3-flash` / `medium`. Motivo:
  registro da seção 7.3 (item iv da N3: `security-and-hardening` também possui `UPSTREAM.md`);
  instância nova pela dúvida sobre a confiabilidade do contexto acumulado da U2.
  Id da instância: `ses_d83874c1cffePthBNERvkIjz6p`. Handoff de saída: item iv da N3 corrigido
  na seção 7.3 (duas skills com `UPSTREAM.md`); observação fora do escopo registrada na seção
  5 (o `UPSTREAM.md` da skill de segurança também declara `description_lang: en`, com a
  description em PT-BR desde antes do ciclo); pergunta para a Finalização.
- Checkpoint U14 (reutilizada), `eng-software`, `glm-5.3-flash` / `low`, 2026-12-15: checkpoint do
  plano na entrada da fase Testes, depois da decisão humana de não fazer terceira rodada de
  revisão; instância reaproveitada por ser commit trivial da mesma unidade de trabalho.
- Testes U17, `qa`, reutiliza a instância da correção da N3 (`ses_d838dded7ffePajpS0uD5yBSkP`),
  `glm-5.3-flash` / `low`. Motivo: mesma unidade do plano de testes (seção 7.4), contexto curto
  e confiável, e a instância acabou de atualizar o roteiro manual. Handoff de entrada:
  `Status: TESTES`; intervalo do ciclo `14683dce..HEAD`; executar o agregador `testes-produto`
  (execução final sobre o conjunto acumulado do ciclo) e o roteiro manual da seção 7.4;
  evidências em `## 9.4. Evidências de Testes — TESTES`. Handoff de saída: agregador
  consolidado `pass` (`backend` sem findings; `seguranca` com 3 findings de melhoria do bandit,
  pré-existentes); suíte meta não executada por não haver mudança em `testes-produto/`;
  roteiro manual da 7.4 conforme nos 6 itens; evidências na seção 9.4.
- Testes U18, `sec`, reutiliza a instância da correção da N3 (`ses_d83874c1cffePthBNERvkIjz6p`),
  `glm-5.3-flash` / `medium`. Motivo: mesma unidade da análise de segurança (seção 7.3), com
  contexto curto; roteiro manual da seção 7.3; evidências na seção 9.4. Obs.: a retomada não
  ocorreu (o id passado ao harness saiu com um caractere a mais e o harness criou a instância
  `ses_d7fd24eceffettBzDbR4PVr6mC`); o briefing era autocontido, então o resultado da instância
  nova foi aceito. Handoff de saída: roteiro manual da 7.3 conforme nos 6 itens; os 3 findings
  do bandit confirmados fora do diff do ciclo e classificados "somente registrar"; evidências
  na seção 9.4.
- Testes U19, `curador-produto`, instância nova, `glm-5.3-flash` / `medium`. Motivo: validar a
  evidência do agregador é unidade nova, de revisão, e a U7 acumulou contexto longo (Tasks 3 e
  11, reversão, correções e commits). Handoff de entrada: seção 9.4 do plano e a especificação
  `docs/specs/testes/testes-validacao-produto.md`.
  Id da instância: `ses_d7fcd4a03ffegNHA3qKRfaaqk2`. Handoff de saída: evidência do agregador
  considerada válida (cobertura completa, consistência com a especificação de testes, roteiros
  manuais executados, suíte meta justificada, links de `docs/README.md` íntegros); lacunas já
  conhecidas registradas sem reprovação (orçamento de tempo; findings do bandit).
- Finalização U20, `curador-produto`, reutiliza a U19 (`ses_d7fcd4a03ffegNHA3qKRfaaqk2`),
  `glm-5.3-flash` / `medium`. Motivo: continuação do mesmo papel e da mesma unidade (revisão das
  especificações, links e artefatos obrigatórios), com contexto recente e confiável. Handoff de
  entrada: `Status: FINALIZAÇÃO`; lacunas já registradas na seção 5 (fora do escopo por decisão
  humana); Registro de Alterações previsto em `docs/README.md` (`docs/changes/`).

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

**P9. Onde ficam os testes novos (achado RC-03, Baixa) — DECIDIDA (2026-12-14).**
Achado da Revisão da Construção: os 35 itens de teste do ciclo estão em um arquivo só,
`tests/agents/test_validacao_especificacao_prompts.py`, que cobre Framework, `docs/README.md`,
prompts, template e quatro skills. O `devflow` levou ao humano a escolha entre aceitar a
concentração ou dividir por tipo de artefato. Resposta do humano: "Organização interna dos
testes é dos agentes." Efeito: a decisão é do agente e não volta ao humano. Decisão do
`devflow`: dividir por tipo de artefato, porque o repo pede que os testes espelhem a estrutura
do código. Em qualquer caso, alinhar as caixas das Tasks 12 e 13 e o docstring do módulo.

**P10. Regra do esboço incompleta (achado RC-04, Baixa) — DECIDIDA PELO AGENTE (2026-12-14).**
(a) "sem criar arquivo provisório de documentação" está nos prompts e não no passo 2.2 do
Framework, que é a fonte da regra. (b) O `docs/README.md` define o formato do diagrama definitivo
e não menciona o esboço. O `devflow` reclassificou a questão como detalhe de implementação da
decisão P2 (esboço curto na conversa, cópia no Arquivo de Planejamento, sem arquivo provisório;
formato definido na Especificação do Produto do projeto): não muda premissa, escopo,
comportamento nem risco. Decisão do `devflow`: incluir os dois trechos, uma linha cada. Os diffs
do Framework e do `docs/README.md` voltam ao humano para validação antes do commit, pela regra
do ciclo. O humano foi avisado da reclassificação na conversa.

**P11. Threat Model deste repositório (achado RC-06, Baixa) — DECIDIDA (2026-12-14).**
O `docs/README.md` descreve `docs/specs/Seguranca.md` como "threat model e requisitos de
segurança", mas o arquivo traz só os cenários executáveis SEC-01 a SEC-22, sem as quatro
perguntas de Shostack e sem a tabela STRIDE. Reescrita retroativa fora do escopo (decisão P7).
O `devflow` levou ao humano: acrescentar o ponto ao prompt da Task 14 ou só registrar.
Recomendação do `devflow`: acrescentar ao prompt da Task 14. Resposta do humano: "sim".
Efeito: o prompt da Task 14 leva, além dos 14 links quebrados, o ponto do threat model ausente
em `docs/specs/Seguranca.md`; a pendência também fica registrada.

Correções roteadas sem decisão humana, por serem defeito de implementação ou ajuste mecânico
dentro do escopo aprovado: RC-01 (ordem dos passos da Construção), RC-02 (roteiros da fase
Testes no plano), RC-05 (redação de prompts e gatilho da skill de documentação) e RC-07
(formato e registros). Aplicadas em 2026-12-14 (U11, U2, U3 e U7; evidências na seção 9.3).
Os diffs de Framework, `docs/README.md`, prompts e skill foram validados pelo humano em
2026-12-14 ("ok" nos pontos 1 e 2; "sim" nos pontos 3 a 6) e commitados em seguida
(`f63e8e5b`, `7dad88fe`, `a4ad37ef`, `a46df4d6`, `73694d04` e `87656b81`; seção 10).

**Observação fora do escopo (reportada pelo `eng-software` na U11, 2026-12-14).** O
`UPSTREAM.md` da skill `documentation-and-adrs` declara `description_lang: en`, mas a
description do `SKILL.md` já estava em PT-BR antes deste ciclo (conferido em `41fd1fca^`). A
divergência é anterior ao ciclo. Este ciclo manteve a língua do arquivo e acrescentou dois
gatilhos em PT-BR. Pendência para a Finalização, na revisão de artefatos do
`curador-produto`: o humano decide se o `UPSTREAM.md` passa a registrar PT-BR
(`description_lang` e `description_note`). Não bloqueia a correção atual.

**Observação fora do escopo (reportada pelo `sec` na correção N3, item iv, 2026-12-15).** O
`UPSTREAM.md` da skill `security-and-hardening` declara `description_lang: en` ("kept in
English"), mas a description do `SKILL.md` já está em PT-BR desde antes deste ciclo
(conferido em `14683dce`, início do ciclo; reescrita prévia da description em `f01cc343`,
2026-09-23). A divergência é análoga à da skill `documentation-and-adrs` (observação acima).
Este ciclo não alterou a description (o diff do `SKILL.md` toca só a seção de Threat
Modeling). Pendência para a Finalização, na revisão de artefatos do `curador-produto`: o
humano decide se o `UPSTREAM.md` passa a registrar PT-BR (`description_lang` e
`description_note`). Não bloqueia a correção atual.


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

> **Alinhada à Revisão da Construção (RC-02/RC-03, 2026-12-14):** os
> guards do ciclo foram implementados em um arquivo único
> (`tests/agents/test_validacao_especificacao_prompts.py`) e, pela
> decisão P9, divididos por tipo de artefato nos arquivos abaixo
> (conteúdo preservado, moradia nova; helpers em
> `tests/guards_md.py`). O template de Instruções por Agente ficou
> sem alteração (revogação da P4) e não recebe assert de conteúdo
> novo; a skill de segurança ganhou guard próprio.

**Description:** guards de conteúdo novo nas skills e no template de
README, alinhados aos casos 3 a 6 da seção 7.4 (`qa`): assert do item 4
do escopo em `tests/skills/test_planning_and_task_breakdown.py` (com
largura de 120 colunas); assert de estilo e validação humana em
`tests/skills/test_spec_executavel.py` (largura segue no teste
pré-existente do arquivo, sem duplicação); guard novo
`tests/skills/test_documentation_and_adrs.py` (esboço P2, diagrama
definitivo, validação, estilo P3 e gatilhos RC-05d na description);
guard novo `tests/skills/test_security_and_hardening.py`
(Shostack/STRIDE e validação); asserts do `doc-readme-template.md` e
de `docs/README.md` em `tests/scaffold/test_mapa_produto.py`. Todos os
testes novos com marker `unit` (ADR-0005).

**Acceptance criteria:**
- [x] Assert da skill de planejamento presente (três afirmações + apontador) e largura de 120 colunas
- [x] Assert de `spec-executavel` presente (estilo e validação humana)
- [x] `tests/skills/test_documentation_and_adrs.py` criado (unit)
- [x] `tests/skills/test_security_and_hardening.py` criado (unit)
- [x] Asserts de template presentes em `test_mapa_produto.py`
      (`Modelo de Dados`/`Threat Model` intactos) e assert do
      `docs/README.md` incluído; sem assert de conteúdo novo no
      template de Instruções por Agente (revertido, P4)

**Verification:**
- [x] `.venv/bin/pytest tests/skills/test_planning_and_task_breakdown.py \
      tests/skills/test_spec_executavel.py tests/skills/test_documentation_and_adrs.py \
      tests/skills/test_security_and_hardening.py \
      tests/scaffold/test_mapa_produto.py -m unit -q`

**Dependencies:** Tasks 4, 6, 7 e 8.

**Files likely touched:**
- `tests/skills/test_planning_and_task_breakdown.py`
- `tests/skills/test_spec_executavel.py`
- `tests/skills/test_documentation_and_adrs.py` (novo)
- `tests/skills/test_security_and_hardening.py` (novo)
- `tests/scaffold/test_mapa_produto.py`

**Estimated scope:** M

## Task 13: Guards de Framework, prompts e regressão (unidade 2 de 2)

> **Alinhada à Revisão da Construção (RC-02/RC-03, 2026-12-14):**
> oito prompts alterados (extensão P8), o assert do `AGENTS.md` do
> repo ficou sem efeito (revogação da P4; caso 8 removido do guard,
> como executado na Task 11) e os caminhos dos testes refletem a
> divisão P9.

**Description:** completar os guards do escopo (casos 1, 2 e 7 da
seção 7.4) e rodar a regressão pontual: guard de validação de
especificação e esboço/diagrama no Framework em
`tests/agents/test_validacao_especificacao_framework.py` (arquivo
irmão dedicado; RC-03/P9); asserts dos 8 prompts alterados
(`devflow`, `eng-software`, `dba`, `sec`, `rev`, `front`, `qa`,
`curador-produto`) em
`tests/agents/test_validacao_especificacao_prompts.py`, incluindo a
ordem validação-antes-de-commit na tabela da Construção do
`devflow.md` (RC-01); assert de instrução alinhada no `AGENTS.md` do
repo não se aplica (revertido pela revogação da P4; a frase de
testes permanece protegida por `test_workflow_consistency.py`);
regressão pontual do escopo com `-m unit` (evita disparar
`test_web_research.py::test_published_crwl_examples_execute`, marker
`integration`). Suítes por especialidade e `testes-produto` não
executam aqui; executam na fase Testes.

**Acceptance criteria:**
- [x] Guard novo de validação de especificação e esboço/diagrama no
      Framework (`test_validacao_especificacao_framework.py`, unit)
- [x] Asserts de prompts presentes (8 prompts alterados, incluindo
      RC-01 de ordem e RC-05b/c)
- [x] Assert do `AGENTS.md` do repo removido com a revogação da P4
      (caso 8; frase de testes segue com contagem 2 em
      `test_workflow_consistency.py`)
- [x] Regressão pontual verde no escopo alterado com `-m unit`
      (476 passaram, 1 deselecionado)
- [x] Todos os testes novos usam marker `unit` (ADR-0005)

**Verification:**
- [x] `.venv/bin/pytest tests/agents tests/skills tests/scaffold \
      tests/test_agents_md.py -m unit -q`

**Dependencies:** Tasks 1, 2, 10 e 12 (a Task 11 foi revertida pela
revogação da P4).

**Files likely touched:**
- `tests/agents/test_validacao_especificacao_framework.py` (novo na
  divisão P9)
- `tests/agents/test_validacao_especificacao_prompts.py`
- `tests/guards_md.py` (helpers compartilhados, novo na divisão)

**Estimated scope:** M

## Task 14: Entregável do item 8 do escopo (prompt para os 14 links de `Seguranca.md`)

**Description:** ao final do ciclo (Finalização), o `eng-software` entrega ao humano um
prompt pronto para ser usado em outra sessão para tratar `docs/specs/Seguranca.md` em
dois pontos (P11, "sim", 2026-12-14): (1) os 14 links quebrados, cujo rótulo
`[origem-sec]` (linhas 7-8) aponta para `../../plan/otimizacao-custo-contexto.md`,
arquivo removido, com atualização das referências para artefatos permanentes como
`docs/specs/regras-negocio.md` e as ADRs 0008 e 0013; (2) o threat model ausente, pois o
índice das Diretrizes (`docs/README.md`) anuncia "Threat Model e Requisitos de
Segurança" e o arquivo traz só os cenários executáveis, com o modelo novo definido no
template da Especificação do Produto e na skill `security-and-hardening` (quatro
perguntas de Shostack e tabela STRIDE de colunas fixas). Referência: pendência
registrada na seção 5. Fora do escopo de arquivos deste ciclo: nenhum arquivo produtivo
é alterado aqui.

**Acceptance criteria:**
- [ ] Prompt autocontido entregue ao humano na conversa na Finalização
- [ ] Prompt cobre os dois pontos: os 14 links quebrados e o threat model ausente (P11)
- [ ] Nenhum arquivo produtivo alterado por esta task

**Verification:**
- [ ] Conferência manual: prompt menciona as 14 referências, os destinos permanentes e a
      decisão do threat model entre criar a seção ou ajustar o índice

**Dependencies:** Tasks 1-13 (entrega na Finalização).

**Files likely touched:**
- nenhum (entregável na conversa)

**Estimated scope:** S

**Prompt pronto para copiar (P11):**

```markdown
Trate o arquivo docs/specs/Seguranca.md (specs executáveis de segurança
deste repositório) em dois pontos decididos com o humano.

1. Referências quebradas. As linhas 7-8 definem o rótulo [origem-sec]
   apontando para ../../plan/otimizacao-custo-contexto.md, arquivo de
   plano removido do repositório. Os 14 usos de [origem-sec] no
   arquivo ficam quebrados. Troque o rótulo por referências a
   artefatos permanentes: docs/specs/regras-negocio.md,
   docs/adr/0008-ai-memory-bootstrap-mcp.md e
   docs/adr/0013-ai-memory-rootless-sidecar.md (confira os nomes
   exatos no diretório docs/adr/). Avalie cada um dos 14 usos: a
   referência correta é a que contém o requisito de origem do
   cenário; um cenário pode citar mais de uma referência quando
   necessário, sem inventar origem. Nenhuma outra linha muda nesta
   correção.

2. Threat model ausente. O índice das Diretrizes (docs/README.md)
   anuncia o arquivo como "Threat Model e Requisitos de Segurança",
   mas o arquivo traz só os cenários executáveis. O modelo de
   referência deste produto está em
   harness-conf/templates/doc-readme-template.md e em
   harness-conf/skills/security-and-hardening/SKILL.md: quatro
   perguntas de Shostack como guia de análise e tabela STRIDE de
   colunas fixas (ID | STRIDE | Componente | Vetor | Impacto |
   Mitigação | Risco residual). Apresente ao humano as duas opções e
   decida com ele: (a) criar a seção de threat model no próprio
   docs/specs/Seguranca.md, no formato de referência; ou (b) ajustar
   a descrição do índice em docs/README.md para refletir o que o
   arquivo tem hoje. Implemente a opção escolhida.

Aviso: mudança em Diretrizes e Regras de Produto é validada pelo
humano antes de qualquer commit. Não use git add -A nem git add .;
faça o stage apenas dos arquivos cujo diff foi aprovado.
```


#### Ordem e checkpoints

1. Fase A (Tasks 1-5): fundação de especificação, fundação primeiro conforme grafo.
   A Task 3 tem edição e commit do `curador-produto` (Diretrizes; Premissa 1). A Task 11 foi
   revertida pela decisão do humano de 2026-12-14 (P4 revogada; registro na seção 5).
2. Checkpoint A: Framework, `FluxoDetalhado.svg` e templates prontos; apresentar as
   alterações de especificação ao humano e obter validação antes de commitar (regra do
   ciclo).
3. Fase B (Tasks 6-8): skills; podem paralelizar entre si após a Fase A.
4. Fase C (Tasks 10 e 11): prompts dos agentes, conforme as decisões P2, P3, P5 e P8; lista
   de agentes afetados já apresentada (análise por agente); diffs de agentes exigem aprovação
   humana antes de commit. A parte da Task 11 (`AGENTS.md` do repo, decisão P4) foi revertida
   pela decisão do humano de 2026-12-14.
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
carregada antes da avaliação. Ciclo documental e de governança, alinhado ao estado real na
correção RC-02 da 1ª Revisão da Construção (2026-12-14): Framework, oito prompts de agentes,
skills, template de README, `docs/README.md` e SVG; sem `AGENTS.md` do repo nem template de
diretrizes (P4 revogada); nenhum código produtivo, endpoint, integração ou permissão nova.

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
      `test_line_width`) e o guard novo de validação de especificação, dividido por tipo
      de artefato (P9: helpers em `tests/guards_md.py` e sete arquivos, entre eles
      `tests/agents/test_validacao_especificacao_prompts.py` e
      `tests/agents/test_validacao_especificacao_framework.py`), citados no verification
      das tasks pertinentes.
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
SEC-A1 e SEC-A2; as ações correspondentes foram executadas na Construção e verificadas
pela 1ª Revisão da Construção. A análise da Task 9 (P1) não gerou achado de perda de
controle.

#### Controles preservados e reforçados (sem achado)

- Regras invioláveis do `sec` (achado high/critical bloqueante, não commitar, trade-off
  de segurança ao humano) preservadas; a mudança prevista no prompt é aditiva, com as
  frases obrigatórias protegidas por `test_executores_instrucoes`.
- Validação humana antes de commit para especificação alterada na Construção fecha a
  janela de drift silencioso de especificação (inclui threat model; cobertura confirmada
  pela decisão P5, 2026-12-13).
- O guard da regra de validação, dividido por tipo de artefato (P9: helpers em
  `tests/guards_md.py`), inclui `tests/agents/test_validacao_especificacao_framework.py`
  para o Framework: o controle não pode regredir silenciosamente em ciclos futuros.

#### Roteiro manual de segurança (fase Testes, `sec`, esforço `medium`)

1. Ler os diffs dos 8 prompts com a regra de validação (`dba`, `curador-produto`,
   `devflow`, `eng-software`, `front`, `qa`, `rev`, `sec`; P8) e conferir: nenhum bloco
   `permission:` alterado; nenhuma regra inviolável removida; frases obrigatórias
   intactas.
2. Grep nos diffs novos (`git diff`, apenas conteúdo acrescentado por este ciclo; não no
   arquivo inteiro, pois `AGENTS.md`, templates e `documentation-and-adrs/SKILL.md` já
   contêm legitimamente referências a caminhos): nenhum caminho proibido
   (`docs/readme.md`, `plan/`, `docs/adr/`) e nenhuma menção nova a fases, etapas ou
   `devflow` fora de `devflow.md`.
3. Grep por segredos e URLs novas nos diffs (`password`, `secret`, `token`, `api_key`,
   `https://`): nenhuma credencial; URL externa nova só com revisão de segurança.
4. Conferir a presença da regra de validação humana de especificação no Framework, em
   `docs/README.md` e no corpo dos 8 prompts com a regra (P8; sem templates nem
   `AGENTS.md` do repo, P4 revogada): guards por artefato da P9 e grep manual.
5. Conferir largura de linha (120 colunas) nos arquivos alterados.
6. Skills editadas: `documentation-and-adrs` e `security-and-hardening` possuem `UPSTREAM.md`;
   `spec-executavel` e `planning-and-task-breakdown` não têm `UPSTREAM.md`: para elas, conferir
   apenas que o `SKILL.md` local não foi sobrescrito por sync. Nas duas com `UPSTREAM.md`,
   conferir a consistência do arquivo, o que ele declara e que o `SKILL.md` local não foi
   sobrescrito pelo sync (regra do repo: o sync nunca sobrescreve o `SKILL.md` local, que é
   adaptação manual).
   - `security-and-hardening`: o `UPSTREAM.md` declara sincronizados o corpo do `SKILL.md`
     (copiado só na criação inicial) e `references/security-checklist.md`, o `SKILL.md`
     adaptado como não sincronizado, `description_lang: en` e nenhum campo
     `sincronizacao: congelada`; conferir esses pontos e que a edição do ciclo (seção nova
     de Threat Modeling, com as quatro perguntas de Shostack e a tabela STRIDE de colunas
     fixas) está no `SKILL.md` local. O `UPSTREAM.md` declara a description em inglês
     (`description_lang: en`), mas ela já está em PT-BR desde antes do ciclo (mesma
     divergência da `documentation-and-adrs`, observação registrada na seção 5): reportar,
     sem corrigir.
   - `documentation-and-adrs`: conferir também a divergência registrada na seção 5 (o
     `UPSTREAM.md` declara `description_lang: en`, mas a description está em PT-BR desde
     antes do ciclo) e reportá-la, sem corrigir (decisão do humano na Finalização).

### 7.4. Plano de Testes (`qa`)

Análise original da fase PLANEJAMENTO (leitura de `tests/agents/`, `tests/skills/`,
`tests/test_agents_md.py`, `tests/scaffold/test_mapa_produto.py` e de
`docs/specs/testes/testes-validacao-produto.md`), atualizada na Revisão da Construção
(RC-02, 2026-12-14) ao estado real pós-construção: P4 revogada pelo humano (`AGENTS.md`
do repo e template de Instruções por Agente sem alteração), P8 (regra de validação no
corpo dos 8 prompts) e P9 (guard dividido por tipo de artefato). Contagens recontadas
em 2026-12-15 na correção N3 (AST e `pytest --collect-only`, sem executar suíte),
ajustadas à N4, que removeu dois guardes de largura redundantes; nenhuma suíte
executada nesta fase.

#### Guards do ciclo (estado pós-construção, divisão P9)

Todos os guards novos do ciclo são `unit`, com helpers compartilhados em
`tests/guards_md.py`; contagens de itens coletados por
`.venv/bin/pytest <arquivo> -m unit --collect-only -q`:

- **Framework (casos 1 e 2):** `tests/agents/test_validacao_especificacao_framework.py`
  (6 itens): sub-etapa de validação no Planejamento com apresentação sempre ao humano
  (P5, sem a ambiguidade "revisadas ou apresentadas"); alteração de especificação na
  Construção validada antes do commit (ordem corrigida pelo RC-01: validação do 4.2
  antes do commit); premissa de escalonamento cobrindo alteração de especificação;
  lista de especificações como exemplos abertos; esboço no Planejamento e diagrama
  definitivo na Construção (P2; RC-04a/P10 incluiu no passo 2.2 o literal "sem criar
  arquivo provisório de documentação"); numeração sem sub-passo duplicado.
- **`docs/README.md` e template de README (caso 6):** 3 itens do ciclo em
  `tests/scaffold/test_mapa_produto.py` (18 no total, 15 pré-existentes):
  `docs/specs/Seguranca.md` no índice com validação humana; Shostack/STRIDE e medida
  de RNF no template; ciclo esboço → diagrama definitivo com Mermaid como default. A
  largura de 120 colunas do template segue coberta por `test_line_width.py` (o item
  do ciclo foi removido na N4 por redundância). O template de Instruções por Agente
  ficou sem alteração (revogação da P4) e sem assert de conteúdo novo.
- **Prompts (caso 7):** `tests/agents/test_validacao_especificacao_prompts.py`
  (10 itens): os 8 prompts alterados (`dba`, `curador-produto`, `devflow`,
  `eng-software`, `front`, `qa`, `rev`, `sec`; extensão P8) com a regra de validação
  como capacidade no corpo do prompt; ordem validação-antes-de-commit na tabela
  4.3-4.5 do `devflow.md` (RC-01); formato P2 do esboço só em `eng-software.md`, com
  redação agnóstica de caminho ("sem criar arquivo provisório de documentação");
  `rev.md` com checagem passiva ("foi apresentada ao humano?"); verbo de entrega no
  retorno (RC-05c); nenhum caminho de doc do repo no texto novo. A largura de 120
  colunas dos prompts segue coberta por `test_line_width.py` (o item do ciclo foi
  removido na N4 por redundância).
- **Skills (casos 3, 4 e 5):** `tests/skills/test_planning_and_task_breakdown.py`
  (6 itens: 4 pré-existentes + 1 do ciclo + 1 largura),
  `tests/skills/test_spec_executavel.py` (14 itens: 13 pré-existentes + 1 do ciclo;
  largura segue no teste pré-existente do arquivo),
  `tests/skills/test_documentation_and_adrs.py` (3 itens: ciclo esboço/diagrama/estilo,
  gatilhos da description RC-05d, largura) e `tests/skills/test_security_and_hardening.py`
  (2 itens: Shostack/STRIDE e largura).
- **`AGENTS.md` do repo (ex-caso 8):** sem alteração pela revogação da P4; nenhum
  assert de conteúdo novo; a frase de testes permanece protegida por
  `test_workflow_consistency.py` (contagem 2).
- **Guards pré-existentes que seguem protegendo os artefatos:**
  `test_framework_anchors.py`, `test_workflow_consistency.py`,
  `test_agnosticismo_agentes.py`, `test_executores_instrucoes.py`,
  `test_line_width.py`, `test_agents_md.py` (8 testes) e as suítes por agente.
  O `tests/scaffold/test_mapa_produto.py`, que o plano previa criar, já existia e
  recebeu os itens do ciclo.

#### Pirâmide de testes (estado pós-construção, ADR-0005)

Contagem por AST (funções `test_*`, sem execução de suíte), conferida pelo `rev` na
Revisão da Construção e recontada nesta atualização em 2026-12-15, após a N4 remover
os dois guardes de largura redundantes com `tests/agents/test_line_width.py`:

| Escopo | Total | `unit` | `integration` | `agent_eval` (E2E) | Conformidade |
|---|---|---|---|---|---|
| Repositório (`tests/`) | 1253 | 1112 (88,7%) | 112 (8,9%) | 29 (2,3%) | Conforme |
| Escopo revisado (`agents`, `skills`, `scaffold`, `agents_md`) | 455 | 454 (99,8%) | 1 (0,2%) | 0 (0,0%) | Conforme |

- Método: AST conta funções; a coleta por `pytest --collect-only -q` conta itens
  parametrizados e dá 468 itens no escopo revisado (467 `unit` + 1 `integration`
  deselecionado), coerente com a última execução registrada (467 passaram, 1
  deselecionado).
- Faixas aceitas (`unit >= 70%`, `integration <= 25%`, `E2E <= 15%`): atendidas nos
  dois recortes. O único teste `integration` do escopo é
  `tests/skills/test_web_research.py::test_published_crwl_examples_execute` (fora do
  ciclo; a regressão usa `-m unit` para não dispará-lo).
- Testes novos deste ciclo são todos `unit` (27 itens no ciclo, 7 arquivos + helpers
  compartilhados): verificam regras documentais por leitura de arquivo, sem nova
  fronteira de integração. Nenhum teste `integration` ou `agent_eval` novo é
  necessário.

#### Casos do ciclo (implementados na Construção; moradia pela divisão P9)

Critérios de aceitação são automatizáveis como guards de presença com frases literais
que mudam o veredito (padrão dos guards existentes: o teste cita o texto do documento;
mexer no texto quebra o teste). Estrutura por caso: pré-condição (arquivo no estado
pós-construção), ação (leitura e extração da seção), resultado esperado (assert das
frases da regra). Formato Gherkin não se aplica: as regras documentais deste repo são
especificação documental, e o padrão consolidado de verificação é o guard pytest.

1. **Framework, validação de especificação (P5):** implementado em
   `tests/agents/test_validacao_especificacao_framework.py` (a previsão original era
   `test_workflow_consistency.py`; movido pela divisão P9): sub-etapa de validação no
   Planejamento com apresentação sempre ao humano (sem a ambiguidade "revisadas ou
   apresentadas"; RC-05c: o especialista entrega a apresentação pronta no retorno e o
   `devflow` a apresenta); passo de alteração de especificação na Construção com
   validação humana antes do commit; premissa de escalonamento citando alteração de
   especificação. Complemento `docs/README.md` (P5): `docs/specs/Seguranca.md` no
   índice, na tabela de Elementos de Especificação e nas Regras de Documentação,
   implementado em `tests/scaffold/test_mapa_produto.py`.
2. **Framework, esboço e diagrama (P2):** implementado no mesmo arquivo
   (`test_framework_sketch_in_planning_and_final_diagram_in_construction`): esboço no
   Planejamento entregue no retorno e copiado no Arquivo de Planejamento; diagrama
   definitivo na Construção; validação humana em mudança de alto nível que altere o
   diagrama acordado; coerência com a regeneração do artefato C4. RC-04a/P10 acrescentou
   no passo 2.2 o literal "sem criar arquivo provisório de documentação".
3. **Skill de planejamento:** implementado em `tests/skills/test_planning_and_task_
   breakdown.py`: as três afirmações (arquivo é do agente; humano não lê o plano;
   mostrar texto ou diagrama na conversa com referência para leitura opcional),
   apontador a `question-orchestration` sem duplicar o protocolo e teste de largura de
   120 colunas para a skill.
4. **Skill spec-executavel (P3):** implementado em `tests/skills/test_spec_executavel.py`:
   orientação de estilo (humanizado e sintético) e regra de validação humana como
   capacidade genérica, sem citar `humanizer-br`. A trava real do guard
   `test_canonical_checklist_has_ten_items` conta **toda linha numerada** após
   `"Checklist de qualidade"` até o fim do arquivo e exige exatamente 10 itens; o texto
   novo entra antes dessa seção ou em bullets, sem numeração nova (o teste falha se uma
   linha numerada for adicionada em qualquer ponto após a seção). Guard de conteúdo
   fora de escopo preservado ("plano", "Task", "Anexo" e "fase" proibidos no corpo).
5. **Skill documentation-and-adrs (P2 e P3):** implementado em
   `tests/skills/test_documentation_and_adrs.py`: ciclo esboço → diagrama definitivo com
   validação humana em mudança de alto nível, orientação de estilo humanizado e
   sintético (sem `humanizer-br`), gatilhos "esboço de diagrama" e "diagrama definitivo"
   na description (RC-05d) e largura de 120 colunas.
6. **Templates (template de README):** implementado em
   `tests/scaffold/test_mapa_produto.py` (3 itens do ciclo): Shostack/STRIDE e medida de
   RNF, ciclo esboço → diagrama definitivo com Mermaid como default e
   `docs/specs/Seguranca.md` em `docs/README.md` (a largura de 120 colunas do template
   segue coberta por `test_line_width.py` desde a N4). O template é consumido por
   projetos-alvo sem este Framework: redação autocontida e livre de
   `FORBIDDEN_CONCEPTS` de `test_agnosticismo_agentes.py`, exceto a exceção registrada
   ("Fluxos de autenticação e autorização por perfil"). O template de Instruções por
   Agente ficou sem alteração (revogação da P4): nenhum assert de conteúdo novo e o
   item de largura saiu do guard (RC-07c).
7. **Prompts (P8):** implementado em `tests/agents/test_validacao_especificacao_prompts.py`
   (10 itens) para os 8 prompts alterados (`dba`, `curador-produto`, `devflow`,
   `eng-software`, `front`, `qa`, `rev`, `sec`): regra de validação como capacidade;
   `devflow.md` roteia a validação no Planejamento e na Construção, com a ordem
   validação-antes-de-commit na tabela 4.3-4.5 (RC-01); `eng-software.md` com o formato
   P2 do esboço em redação agnóstica de caminho ("sem criar arquivo provisório de
   documentação"; REV2-01), formato ausente nos demais; `dba.md` cobre a alteração do
   modelo `DBML` com validação antes de commitar; `rev.md` com checagem passiva
   ("foi apresentada ao humano?"); verbo de entrega no retorno (RC-05c); `front.md`,
   `qa.md` e `curador-produto.md` com a regra no corpo, sem o formato P2 e sem caminho
   de doc do repo no texto novo (o token de template
   `testes-validacao-produto-template.md`, pré-existente e legítimo do curador, fica
   fora do assert de caminho); a largura de 120 colunas dos prompts segue coberta por
   `test_line_width.py` desde a N4. Os 6 prompts sem
   mudança (`analista`, `aws-analista`, `revisor-comunicacao`, `revisor-historia`,
   `smart-planner`, `smart-planner-v2`) permanecem intocados (conferência por diff).
8. **`AGENTS.md` do repo (revogação da P4):** caso removido; o arquivo e o template de
   Instruções por Agente ficam sem alteração e sem assert de conteúdo novo; a frase de
   testes de `#### eng-software` segue exigida com `agents.count(...) == 2` por
   `test_workflow_consistency.py`.
9. **Regressão pontual do escopo (REV-04):**
   `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py
   -m unit -q` verde sobre o conjunto acumulado (última execução: 467 passaram,
   1 deselecionado); volta a rodar na fase TESTES após todas as construções e revisões.
   O `-m unit` é obrigatório: sem ele, dispara
   `tests/skills/test_web_research.py::test_published_crwl_examples_execute`
   (marker `integration`), que requer ferramentas externas fora do escopo. Todos os
   testes novos do ciclo usam marker `unit` (conferência na revisão do diff).

Atenção de evolução (não altera teste): os textos novos devem evitar os termos que os
guards proíbem e respeitar as travas reais registradas nos casos 1, 2, 4 e 6. Resumo:
`test_spec_executavel.py` proíbe "plano", "Task", "Anexo" e "fase" no corpo da skill, e o
guard do checklist conta toda linha numerada após "Checklist de qualidade" (caso 4);
`test_agnosticismo_agentes.py` proíbe fases, etapas, Fluxo, devflow, workflow e os
caminhos `docs/readme.md`, `plan/` e `docs/adr/` em agentes e templates (no template de
README, todos os termos de `FORBIDDEN_CONCEPTS`, caso 6);
`test_executores_instrucoes.py` exige frases obrigatórias intactas; âncoras internas do
Framework exigem slug de título existente (`test_framework_anchors.py`). Os literais dos
asserts P5 (sempre apresentada ao humano) e P2 (esboço entregue no retorno, copiado no
Arquivo de Planejamento, sem criar arquivo provisório de documentação) são citados do
texto aprovado do Framework; nos prompts a redação é agnóstica de caminho e o verbo de
apresentação é "entregar no retorno a apresentação pronta", com o `devflow` apresentando
ao humano (RC-05c). Texto que admita revisão interna como válida ou artefato provisório
quebra o guard.

#### Agregador `testes-produto` na fase TESTES

- Confirmado: o agregador `testes-produto` chama as suítes `backend` (pytest `-m all`
  da `.venv` do SO, ruff, shellcheck, PSScriptAnalyzer, cobertura igual ou acima de 70%,
  specs executáveis backend via Concordion) e `seguranca` (gitleaks, pip-audit, bandit,
  specs executáveis segurança), consolidando `{ status, findings[] }` e falhando se
  qualquer suíte falhar.
- Executa na fase TESTES, depois de todas as construções e revisões, sobre o conjunto
  acumulado; não roda nesta fase (restrição da Revisão da Construção).
- Suíte meta `testes-produto/tests/` roda somente quando os scripts mudam; nenhum
  script de suíte muda neste ciclo.
- A suíte pytest completa cobre as alterações documentais e de guardrails;
  `testes-produto` cobre o ciclo conforme
  `docs/specs/testes/testes-validacao-produto.md`.

#### Roteiro de verificação manual (fase TESTES)

1. **Validação humana das especificações (item 7 do escopo):** os diffs de
   especificação do ciclo (Framework, `docs/README.md`, prompts, skills e template)
   são validados pelo humano antes do commit, com registro na seção 10 (lote
   commitado em 2026-12-14: `f63e8e5b`, `7dad88fe`, `a4ad37ef`, `a46df4d6`,
   `73694d04` e `87656b81`). Na execução da fase, conferir com `git status` e
   `git diff` que não há diff de especificação sem commit e sem validação; se
   houver, parar e devolver ao `devflow` para validação humana antes de seguir.
2. **Validação dos diffs de agentes (P8):** apresentar `git diff` dos 8 prompts
   alterados (`dba.md`, `curador-produto.md`, `devflow.md`, `eng-software.md`,
   `front.md`, `qa.md`, `rev.md`, `sec.md`) antes de commitar; o `AGENTS.md` do repo
   ficou sem alteração (revogação da P4) e não entra na validação.
3. **Conferência de intocados:** `git diff --name-only` não lista
   `harness-conf/AGENTS.base.md`, o `AGENTS.md` do repo, o template de Instruções por
   Agente (`harness-conf/templates/diretrizes-regras-produto-agents-md-template.md`),
   os 6 prompts intocados (`analista`, `aws-analista`, `revisor-comunicacao`,
   `revisor-historia`, `smart-planner`, `smart-planner-v2`), os workflows
   (`workflow-definicao-escopo.md` e `workflow-agentico-simples.md`, REV-08a fechado sem
   alteração) nem `harness-conf/references/principios-documentacao.md` (REV-08c).
4. **Sincronização dos harnesses (pós-testes):** rodar
   `./scripts/bootstrap_repo/configurar-repo.sh --yes` (WSL/Linux) e conferir que as
   quatro skills alteradas em `~/.config/opencode/skills/` (`documentation-and-adrs`,
   `planning-and-task-breakdown`, `security-and-hardening`, `spec-executavel`) refletem
   o conteúdo novo (symlinks) e que `~/.copilot/AGENTS.md` e as skills do Copilot
   materializam cópias idênticas. No Windows, conferir as cópias sincronizadas em
   `%USERPROFILE%\.config\opencode` e `%USERPROFILE%\.copilot`.
5. **Largura de linha (120 colunas):** conferência manual dos diffs em Markdown
   complementa os guards (`test_line_width.py` cobre agents, templates, references e
   base, incluindo os 8 prompts e o template de README; os dois guardes de largura
   que o ciclo criava para prompts e template foram removidos na N4 por redundância).
   Na divisão P9, a largura das skills segue nos guards por skill
   (`planning-and-task-breakdown`, `documentation-and-adrs`, `security-and-hardening`
   e `spec-executavel` pelo teste pré-existente do próprio arquivo).
6. **Entregável da Task 14 (Finalização):** conferir, pelos critérios da Task 14
   (seção 7.1), que o prompt entregue ao humano cobre os dois pontos da decisão P11:
   as 14 referências quebradas de `docs/specs/Seguranca.md` com os destinos
   permanentes corretos (specs e ADRs 0008/0013) e a ausência de threat model nesse
   arquivo (`docs/README.md` anuncia "Threat Model e Requisitos de Segurança"); e que
   nenhum arquivo produtivo foi alterado por essa task.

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

### Revisão da Construção, 1ª rodada

Revisão integrativa em instância independente sobre os cinco commits do ciclo
(`fe3a5db8`, `41fd1fca`, `0cf98006`, `6c55bd6b`, `20b56ebc`; o intervalo
`14683dce..HEAD` foi conferido e não contém outro commit). Confrontou o escopo (itens
1 a 8), as decisões humanas (P1 a P8, com a revogação da P4 e as decisões de
2026-12-14) e as seções 6, 7.3 e 7.4 deste plano com os arquivos do repositório.
Verificação estática: leitura, `git diff`, busca por padrão, contagem por AST e
validação XML. Nenhuma suíte foi executada e nenhum artefato foi corrigido.
Evidências e histórico dos executores serviram só de roteiro; cada achado foi
conferido no repositório.

#### Conferência por artefato (sem achado)

- **Commits:** cinco, um assunto por commit, stage por caminho explícito. `AGENTS.md`,
  `harness-conf/AGENTS.base.md`, o template de Instruções por Agente,
  `harness-conf/references/` e os `UPSTREAM.md` não aparecem no `git diff` do intervalo.
- **Framework:** premissa 7 (L376-385), passos 2.2 (L493-505), 2.4 (L511-513), 4.2
  (L551-558) e 4.3 (L560) presentes, com lista aberta ("entre outros") e sem Mermaid
  nem C4.
- **`devflow.md`:** passos 2.6 e 2.7 (L460-471), 4.4 (L512-521) e a linha "Humano
  valida especificação" na Governança (L624-630); conteúdo coerente com o Framework.
- **Oito prompts:** regra de capacidade sem fase, Fluxo, `devflow` nem caminho fixo nas
  linhas novas de `curador-produto`, `dba`, `eng-software`, `front`, `qa`, `rev` e
  `sec`; formato do esboço só em `eng-software.md` (L214-219). Os outros seis prompts
  estão intocados.
- **`FluxoDetalhado.svg`:** XML válido; quadros Planejamento e Construção e `<desc>`
  citam a validação de especificação; a ordem dos agentes no quadro iguala a do passo
  2.1. Nenhum teste existente cita texto removido do SVG.
- **`docs/README.md`:** `Seguranca.md` no índice (L15), na tabela de Elementos (L77) e
  em subseção própria (L142-152); validação humana e disciplina de estilo nas Regras
  Gerais (L98-108); RNF com medida quantitativa (L138); zero link quebrado.
- **Template de README:** redação autocontida (não cita o Framework); quatro perguntas
  de Shostack e tabela STRIDE de colunas fixas (L140-146); ciclo esboço e definitivo
  (L172-178); RNF quantitativa (L124); Mermaid e C4 como padrão personalizável (L180).
- **Skills:** `planning-and-task-breakdown` (L161-168), `spec-executavel` (L79-91; o
  checklist segue com 10 itens numerados e sem termo proibido),
  `documentation-and-adrs` (L97-117) e `security-and-hardening` (L132-155). Só
  `SKILL.md` foi editado; `references/security-checklist.md` está intocado; os dois
  `UPSTREAM.md` declaram o `SKILL.md` local como adaptação manual.
- **Guard novo:** 89 literais positivos conferidos estaticamente contra os arquivos,
  todos presentes; os 10 asserts negativos e o teste de caminhos foram simulados com o
  mesmo resultado. Nenhum teste existente foi alterado.
- **Segurança:** nenhuma credencial, URL nova ou comando nas linhas novas; bloco
  `permission:` intocado.
- **Formato:** zero linha nova acima de 120 colunas nos Markdown alterados; os oito
  prompts e os dois templates inteiros estão dentro do limite.
- **Sobras:** nenhuma enumeração fechada nova, nenhuma menção a `humanizer-br` nas
  especificações, no template e nas skills editadas, nenhum resíduo da P4 em produto
  ou em teste.

#### Achados (Revisão da Construção)

| # | ID | Achado (resumo) | Severidade |
|---|---|---|---|
| 1 | RC-01 | Ordem na Construção: validação de especificação vem depois do commit | Média |
| 2 | RC-02 | Roteiros da fase Testes desatualizados (P4 revogada, P8) | Média |
| 3 | RC-03 | Guards do ciclo concentrados em um arquivo de `tests/agents/` | Baixa |
| 4 | RC-04 | Esboço: regra incompleta no Framework e no `docs/README.md` | Baixa |
| 5 | RC-05 | Redação dos prompts e gatilho da skill de documentação | Baixa |
| 6 | RC-06 | `Seguranca.md` fora da estrutura nova de Threat Model | Baixa |
| 7 | RC-07 | Formatação e registros imprecisos | Baixa |

#### Detalhamento (`achado · ação · severidade · responsável`)

- **RC-01 · Contradição na ordem dos passos da Construção · Ação: reordenar ou
  reescrever os passos para que a validação preceda o commit na sequência ·
  Severidade: Média · Responsável: `eng-software`; o diff do Framework e do
  `devflow.md` volta ao humano.**
  Evidência: no Framework, o sub-passo 3 do 4.1 já cria o commit (L548-549) antes do
  4.2, que exige validação "antes de prosseguir e antes do commit" (L551-555). Em
  `devflow.md`, a linha 4.3 é "`eng-software` ... commita" (L511) e a 4.4, "Apresentar
  alteração de especificação e obter validação humana" (L512), vem depois; só o
  parágrafo do 4.4 corrige a ordem ("o `eng-software` só commita, depois da
  validação", L514-517). No Planejamento o passo análogo está bem ordenado (2.2 antes
  da transição em 2.4). A posição segue o plano ("novo passo antes do gate", Task 1),
  que carrega a mesma tensão. Risco: instância nova que seguir a tabela em ordem
  commita a alteração de especificação antes de validá-la.
- **RC-02 · Lacuna: roteiros da fase Testes desatualizados depois da revogação da P4
  e da P8 · Ação: atualizar as seções 7.3 e 7.4 e as caixas das Tasks 12 e 13 antes
  da fase Testes · Severidade: Média · Responsável: `sec` (7.3), `qa` (7.4) e
  `eng-software` (caixas das tasks).**
  Evidência: o item 1 do roteiro de segurança lista 5 prompts (L1005) e o item 4
  pede a regra em "templates" (L1014-1016); o item 2 do roteiro manual de testes cita
  "regra do repo e P4", 5 prompts e o `AGENTS.md` do repo (L1225-1227); o item 3 fala
  em "9 prompts sem mudança" (L1229-1230); a Task 13 exige "5 prompts alterados" e
  assert no `AGENTS.md` (L827-829). Estado real: 8 prompts alterados, 6 intocados,
  `AGENTS.md` e template de Instruções por Agente sem alteração. Sem correção, a
  revisão manual de segurança da fase Testes lê 5 dos 8 diffs.
- **RC-03 · Desvio: guards novos concentrados em um arquivo de `tests/agents/`, com
  nome de prompts · Ação: o humano decide entre aceitar a concentração ou dividir por
  tipo de artefato; nos dois casos, alinhar as caixas da Task 12 e o docstring do
  módulo · Severidade: Baixa · Responsável: `eng-software`.**
  Evidência: o único teste do ciclo é `tests/agents/test_validacao_especificacao_prompts.py`
  (23 funções `unit`, 35 itens com a parametrização), com guards de Framework,
  `docs/README.md`, prompts, template e quatro skills. O plano previa asserts em
  `tests/skills/test_planning_and_task_breakdown.py`,
  `tests/skills/test_spec_executavel.py`,
  `tests/skills/test_documentation_and_adrs.py` (novo) e
  `tests/scaffold/test_mapa_produto.py` (L806-811), mais o guard do Framework em
  `test_workflow_consistency.py` (L840). Os casos 1 a 7 da seção 7.4 estão cobertos.
  O docstring diz "casos 1, 2, 7 e 8" (L3-4 do teste), mas o arquivo cobre também os
  casos 3 a 6 e o caso 8 foi removido. Quem procurar em `tests/skills/` o guard de uma
  skill não o encontra. O humano aprovou o diff do guard (L2043-2045).
- **RC-04 · Lacuna na distribuição da regra do esboço · Ação: o humano decide se o
  Framework e o `docs/README.md` ganham os trechos que faltam · Severidade: Baixa ·
  Responsável: `eng-software` (Framework) e `curador-produto` (`docs/README.md`).**
  Evidência: (a) "sem arquivo provisório de documentação" está em `devflow.md`
  (L468-469), `eng-software.md` (L215-216), no template (L172-174) e em
  `documentation-and-adrs` (L99-101), mas não no passo 2.2 do Framework (L493-505),
  que é a fonte da regra; o caso 2 da seção 7.4 (L1114-1117) previa o literal no
  Framework, e o guard não o verifica lá. (b) O template ganhou o ciclo esboço e
  diagrama definitivo em "Arquitetura (Diagrama Gerado)" (L172-178); o
  `docs/README.md` só define o formato do diagrama definitivo e nada diz do esboço,
  embora seja a Especificação do Produto que define o formato neste projeto.
- **RC-05 · Inconsistência de redação à luz de `writing-for-agents` · Ação: avaliar
  ajustes locais nos itens abaixo · Severidade: Baixa · Responsável:
  `eng-software`.**
  Evidência: (a) `eng-software.md` abriga a regra de alteração dentro da "Etapa 3:
  Acomodação do código novo" (título em L270, regra em L278-283), embora valha para
  toda a construção, e mantém logo abaixo "Autonomia: ... sem consultar o humano"
  (L285-286) sem ressalva. (b) `front.md`, item 11 (L179-184), pede validação da
  "identidade visual", que os passos 1 a 10 já aprovaram (L176-178). (c) Varia o
  sujeito que apresenta ao humano: o especialista no 2.2 do Framework (L501) e nos
  prompts; o `devflow` no passo 2.6 (L463) e no 4.2 (L553-554). (d) A description de
  `documentation-and-adrs` (L3-13) não ganhou gatilho para o ramo novo de esboço e
  diagrama (nenhum termo como "diagrama" ou "esboço"), e a seção nova só é lida se a
  skill já tiver carregado.
- **RC-06 · Lacuna declarada: o Threat Model deste repositório não segue a estrutura
  nova · Ação: registrar como pendência e, se o humano quiser, incluir no prompt da
  Task 14 · Severidade: Baixa · Responsável: `curador-produto`.**
  Evidência: `docs/README.md` (L143-145) descreve `docs/specs/Seguranca.md` como
  "threat model e requisitos de segurança do pacote"; o arquivo traz só os cenários
  executáveis SEC-01 a SEC-22, sem as quatro perguntas de Shostack e sem a tabela
  STRIDE que o template (L140-146) e a skill de segurança (L132-150) passam a pedir.
  A reescrita retroativa está fora do escopo por decisão humana; o registro evita que
  a declaração do `docs/README.md` seja lida como descrição fiel do arquivo. Skill e
  template estão consistentes entre si.
- **RC-07 · Formatação e registros imprecisos · Ação: correções mecânicas, com
  registro no plano · Severidade: Baixa · Responsável: `eng-software` (arquivos) e
  `devflow` (registros do plano).**
  Evidência: (a) quebras curtas no passo 2.2 do Framework (L497-498 e L500-501) e
  linha em branco só depois dos passos novos (L506 e L559); `curador-produto.md` sem
  linha em branco antes do `### 1.` (L103-104) e com largura de quebra menor que a
  dos vizinhos (L97-103). (b) O histórico diz que o guard tem "24 testes" (L2043-2044)
  e as evidências oscilam entre 33, 31 e 34 (L1767, L1777, L1863-1864); a contagem por
  AST dá 23 funções `unit`. (c) `EDITED_MARKDOWN` lista o template de Instruções por
  Agente, que não foi editado (L557 do teste), e omite a skill de segurança editada
  (maior linha hoje: 113 colunas). (d) Tipos de commit divergem do histórico:
  `feat(framework)` contra `docs(framework)` em `6b2f5463`; template dentro de
  `docs(skills)`, quando o histórico usa `docs(templates)`; mensagens só com assunto.
  Registro apenas, sem reescrever histórico.

#### Validação da pirâmide de testes (instrução `rev` em `AGENTS.md`)

Contagem estática por AST em `tests/`, sem execução de suíte. Cada função `test_*`
entra com o marker próprio, o da classe ou o do módulo; 0 testes sem marker.

| Escopo | Total | `unit` | `integration` | `agent_eval` (E2E) | Conformidade |
|---|---|---|---|---|---|
| Repositório (`tests/`) | 1249 | 1108 (88,7%) | 112 (9,0%) | 29 (2,3%) | Conforme |
| Escopo revisado (`agents`, `skills`, `scaffold`, `agents_md`) | 451 | 450 (99,8%) | 1 (0,2%) | 0 (0,0%) | Conforme |

Faixas aceitas (`unit >= 70%`, `integration <= 25%`, `E2E <= 15%`): atendidas nos dois
recortes. Frente à contagem da revisão do plano, entram 23 testes, todos `unit` e
todos no guard novo, como a seção 7.4 previu. O único teste `integration` do escopo
continua sendo o de `test_web_research.py`, fora do ciclo.

Pendente por desenho: a Task 14 (prompt para os 14 links de `docs/specs/Seguranca.md`)
é entregável da Finalização e não faz parte desta revisão.

#### Veredicto (Revisão da Construção, 1ª rodada)

- [ ] Aprovado sem ressalvas
- [x] Não bloqueado: 0 Bloqueantes, 2 Médias (RC-01, RC-02) e 5 Baixas (RC-03 a RC-07)
- [ ] Bloqueado

Pela regra do Framework para a primeira revisão, achado médio sem bloqueante exige
decisão humana sobre a correção e sobre uma segunda rodada.

### Revisão da Construção, 2ª rodada

Instância independente (`rev`, `zai-coding-plan/glm-5.4`, esforço `high`, 2026-12-15, U13).
Escopo: delta das correções `20b56ebc..87656b81` (foco), com regressão sobre o ciclo completo
`14683dce..87656b81` nos pontos tocados pelas correções. Método: revisão estática (leitura,
`git diff`, busca por padrão, contagem por AST e `pytest --collect-only` no escopo); nenhuma
suíte executada; nenhum arquivo de produto alterado. O repo não está indexado no
codebase-memory (`list_projects` vazio), logo a descoberta usou grep/glob. As evidências dos
executores (seção 9.3) serviram só de roteiro; cada ponto foi conferido no repositório.

#### Conferência por achado da 1ª rodada

**RC-01 (Média): Resolvido.**
- Framework 4.1, sub-passo 3 (L549-551): criar o commit "depois das validações do passo 4.2,
  quando a construção produzir ou alterar especificação". Framework 4.2 (L553-560): validação
  antes de prosseguir e antes do commit; o especialista informa o `devflow`, que apresenta.
- `devflow.md`, tabela da Construção (L509-513): 4.3 "TDD próprio, integra e normaliza o
  lote"; 4.4 `devflow` "Apresentar alteração de especificação e obter validação humana"; 4.5
  `eng-software` "Commitar o lote, depois das validações do passo 4.4". Parágrafo do 4.4
  (L515-522) coerente. Na Construção do `devflow.md` não resta outra ocorrência de commit.
- Coerentes: Governança (`devflow.md` L625-631), `docs/README.md` L101-104 ("validada antes
  de commitar"), `rev.md` L172-178 (ausência de validação antes do commit é achado),
  `eng-software.md` L279-285 antes de "### 4. Revisar e commitar" (L339).
- Guards: `test_devflow_construction_table_orders_validation_before_commit` e literal novo no
  guard do Framework.
- SVG: argumento do executor conferido e aceito. O quadro Construção (L49-53) só lista
  "eng-software faz TDD, integra e commita" e a decisão humana ao lado, sem ordenar as duas
  coisas; o `<desc>` (L3) declara "validação humana antes do commit". Sem alteração necessária.
- Observação sem achado: na fase Testes (`devflow.md` L577-581; Framework 6.3, L615-616) o
  commit após correção não repete a regra; os prompts dos especialistas exigem validação antes
  do commit nas correções e a Governança cobre o ciclo inteiro. Trecho anterior ao delta.

**RC-02 (Média): Resolvido no essencial; resíduos de registro no achado N3.**
- Task 12 (L871-920) e Task 13 (L922-972): oito prompts, guard do Framework em arquivo próprio,
  helpers em `tests/guards_md.py`, template de Instruções por Agente sem assert, skill de
  segurança com guard próprio. Conferido contra os arquivos.
- Seção 7.3 (L1108-1205): oito prompts (L1112, L1187-1188); sem `AGENTS.md` do repo nem
  template de diretrizes (L1113-1114, L1198-1200); guard por artefato (L1130-1136, L1181-1183).
- Seção 7.4 (L1207-1437): guards por arquivo (L1224-1262); oito prompts e seis intocados
  (L1239-1240, L1351-1353); ex-caso 8 (L1254-1256, L1354-1357); coleta de 476 `unit` e 1
  `integration` (L1274-1277), conferida com `pytest --collect-only` no escopo (477 itens).
- Resíduos: itens ii a v do achado N3.

**RC-03 / P9 (Baixa): Resolvido.**
- Divisão: `tests/guards_md.py` (helpers; import no padrão de `platform_requirements.py` e
  `fake_winreg.py`), `tests/agents/test_validacao_especificacao_prompts.py` (11 funções, 18
  itens), `tests/agents/test_validacao_especificacao_framework.py` (6),
  `tests/skills/test_documentation_and_adrs.py` (3), `tests/skills/test_security_and_hardening.py`
  (2), `tests/skills/test_spec_executavel.py` (13 pré-existentes + 1),
  `tests/skills/test_planning_and_task_breakdown.py` (4 + 1 + 1 de largura) e
  `tests/scaffold/test_mapa_produto.py` (15 + 4).
- Comparação por AST entre o guard antigo (`20b56ebc`: 23 funções, 89 literais positivos, 10
  negativos) e a união nova: nenhum assert semântico do ciclo se perdeu. Os literais que
  mudaram decorrem da redação da RC-05 (b e c) ou ficaram mais fortes ("sem criar arquivo
  provisório de documentação" no passo 2.2; rótulo "Alteração de especificação" no
  `eng-software.md`). Os 10 asserts negativos antigos permanecem; 3 novos.
- Literais conferidos estaticamente contra os arquivos vigiados: todos existem. `ruff check`
  limpo nos oito arquivos de teste; sem basenames duplicados (`test_test_file_names.py`); 29
  funções novas, todas com marker `unit`; docstrings coerentes com o novo conteúdo.
- Falso positivo do `.index` do teste de ordem: as duas strings ocorrem uma única vez no
  `devflow.md` (L512 e L513), e a ordem também fica guardada pelos números das linhas da tabela.
- Redundância com guard pré-existente: achado N4.

**RC-04 / P10 (Baixa): Resolvido.**
- (a) Framework 2.2 (L502-505): "também copiado no Arquivo de Planejamento, sem criar arquivo
  provisório de documentação".
- (b) `docs/README.md` L172-175: bullet novo em "Arquitetura (Diagrama Gerado)"; commit
  `f63e8e5b` só com esse arquivo (+4 linhas).
- Coerência com o template (L172-176), com a skill `documentation-and-adrs` (L100-104) e com
  `devflow.md` L468-469: mesmo ciclo, formato do definitivo definido pela Especificação do
  Produto. Resíduo de redação no template: achado N1.

**RC-05 (Baixa): Parcial.**
- (a) Resolvido: `eng-software.md` L279-285 (bloco com rótulo próprio, "vale para toda a
  construção") e L287-289 (ressalva na Autonomia).
- (b) Resolvido: `front.md`, item 11 (L179) sem "identidade visual"; a lista permanece só no
  parágrafo de alteração durante a implementação (L245-249); assert negativo novo no guard.
- (c) Resolvido nos pontos listados na 1ª rodada: Framework 2.2 (L495-497) e 4.2 (L555-557);
  `devflow.md` L463 e L517; `eng-software.md` itens 8 e 9 (L214-225) e saída (L233-234);
  `dba.md` L187-190; `sec.md` L177-182; `front.md` L179 e L248; `qa.md` L155. `rev.md`
  (L172-178) e `curador-produto.md` (L97-102) em voz passiva. Residual no template e em três
  skills: achado N1.
- (d) Resolvido: description da skill (L13-14) com "esboço de diagrama" e "diagrama
  definitivo"; guard novo `test_description_triggers_cover_sketch_and_final_diagram`.
- Observação sem achado: a regra de correção do `sec.md` (L237-240) diz "antes de prosseguir"
  sem repetir "antes do commit", frase presente nos outros quatro prompts. Como o commit só
  ocorre depois de prosseguir, não há conflito.

**RC-06 / P11 (Baixa): Resolvido conforme a decisão.**
- Premissa conferida: `docs/specs/Seguranca.md` tem 13 cenários (SEC-01 a SEC-11, SEC-21 e
  SEC-22; não existem SEC-12 a SEC-20) e nenhuma menção a threat model, STRIDE ou Shostack;
  `docs/README.md` L142-146 anuncia "Threat Model e Requisitos de Segurança". A descrição do
  índice fica como está; a escolha entre criar a seção e ajustar o índice vai no prompt.
- Task 14 (L974-1041): descrição, critérios (L991, L995-996) e prompt (L1024-1036) cobrem os
  dois pontos; prompt autocontido, com linhas de até 80 colunas.
- Fatos do prompt conferidos: `[origem-sec]` definido nas linhas 7-8 para
  `../../plan/otimizacao-custo-contexto.md` (arquivo removido); 14 usos fora da definição
  (linha 5 e 13 cabeçalhos); `docs/adr/0008-ai-memory-bootstrap-mcp.md`,
  `docs/adr/0013-ai-memory-rootless-sidecar.md` e `docs/specs/regras-negocio.md` existem.
- Precisão de registro: "SEC-01 a SEC-22" (P11, L312) é o intervalo dos identificadores, não
  uma contagem de 22 cenários; o prompt não cita contagem. Roteiro da 7.4: item iii do N3.

**RC-07 (Baixa): Parcial.**
- (a) `curador-produto.md` resolvido: linha em branco antes do `### 1.` (L105) e largura de 67
  a 72 colunas, igual à predominante no arquivo. No Framework o reflow uniformizou as quebras
  do passo 2.2, mas a remoção das linhas em branco criou regressão: achado N2.
- (b) "36 itens do ciclo" confere (18 + 6 + 3 + 2 + 1 + 2 + 4). A tabela da pirâmide da seção
  7.4 ficou com contagem anterior à divisão: item v do N3.
- (c) Resolvido: a lista `EDITED_MARKDOWN` não existe mais; a largura usa `PROMPT_FILES` (os
  oito prompts editados) e `TEMPLATE_README`; o template de Instruções por Agente saiu; a skill
  de segurança ganhou teste de largura próprio.
- (d) Tipos de commit: apenas registrado, como pedido.

#### Conferência por artefato sem achado

- Commits do delta: um assunto por commit, stage por caminho, nenhum arquivo fora do escopo;
  working tree só com o plano.
- P1 e P4: `git diff 14683dce..87656b81` vazio para `harness-conf/AGENTS.base.md`, para o
  `AGENTS.md` do repo e para o template de Instruções por Agente.
- P3: nenhum `humanizer-br` nas linhas adicionadas do ciclo.
- P6: nenhuma ocorrência de Mermaid ou C4 no Framework, nos 14 prompts e nas quatro skills.
- P8: regra presente nos oito prompts; ausente em `analista`, `aws-analista`,
  `revisor-comunicacao`, `revisor-historia` e `smart-planner-v2`. As duas ocorrências de
  `smart-planner.md` (L157 e L314) tratam de outro assunto e são anteriores ao ciclo.
- Agnosticismo: nenhuma linha adicionada em prompt (fora de `devflow.md`) no ciclo contém
  `devflow`, etapa, fase, Fluxo ou workflow.
- Largura: nenhuma das 294 linhas adicionadas no ciclo em Markdown do produto passa de 120
  colunas; arquivos de teste do delta com até 86 colunas.
- Guards pré-existentes: `test_framework_anchors.py`, `test_workflow_consistency.py` e
  `test_executores_instrucoes.py` não assertam texto tocado pelo delta.
- Evidências da seção 9.3 conferidas: contagens por arquivo (6, 11, 3, 2, 14, 6 e 19 funções) e
  coleta de 477 itens no escopo.

#### Achados novos

**N1 · Inconsistência (resíduo da RC-05c): o sujeito que apresenta ao humano ainda varia fora
do Framework e dos prompts.**
- `harness-conf/templates/doc-readme-template.md` L172: "o especialista apresenta na conversa
  um esboço curto do diagrama". No Framework 2.2 (L495-497) e no `devflow.md` (L463 e L517) o
  especialista entrega no retorno e o `devflow` apresenta. O `docs/README.md` L172-173 já usa
  voz passiva ("é apresentado ao humano na conversa").
- `harness-conf/skills/documentation-and-adrs/SKILL.md` L100: "apresente na conversa um esboço
  curto do diagrama proposto", contra o item 8 do `eng-software.md` (L214-216: "entregar no
  retorno um esboço curto").
- `harness-conf/skills/security-and-hardening/SKILL.md` L153-154: "Always present the threat
  model and the derived security requirements to the human", contra o item 6 do `sec.md`
  (L177-182).
- `harness-conf/skills/planning-and-task-breakdown/SKILL.md` L164: "sempre prefira mostrar na
  conversa o texto, trecho ou diagrama"; no Fluxo, quem planeja é subagente.
- Guards que fixam essa redação: `tests/skills/test_documentation_and_adrs.py` L34,
  `tests/scaffold/test_mapa_produto.py` L404 e `tests/skills/test_planning_and_task_breakdown.py`
  L74.
- Ação: `eng-software` reescreve em voz passiva ou com ressalva (em fluxo orquestrado, entrega
  no retorno; quem apresenta é o agente que conversa com o humano), sem citar `devflow` no
  template (`FORBIDDEN_CONCEPTS` de `test_agnosticismo_agentes.py`), e atualiza os literais dos
  guards. As skills também valem em sessão direta com o humano, por isso a ressalva é
  preferível à troca de sujeito. Diffs de skill e de template voltam ao humano antes do commit.
- Severidade: Baixa. Responsável: `eng-software`; o aceite do texto é do humano.

**N2 · Inconsistência (regressão introduzida pela correção da RC-07a): o Framework perdeu a
linha em branco depois dos passos novos.**
- Sem linha em branco entre 2.2 e 2.3 (L507-508) e entre 4.2 e 4.3 (L560-561). Todos os outros
  pares de passos vizinhos se separam por linha em branco (L492, L511, L523, L533, L552 e L564),
  padrão que já existia antes do ciclo (`14683dce`: L487, L491, L502, L512 e L530).
- Em `20b56ebc` as linhas L506 e L559 seguiam esse padrão. A observação da 1ª rodada ("linha
  em branco só depois dos passos novos") não correspondia ao arquivo, e a correção removeu as
  duas linhas.
- Efeito em Markdown: sem a linha em branco, o passo seguinte vira continuação do mesmo
  parágrafo do passo novo.
- Cosmético: a largura de quebra do passo 2.2 (máximo 70 colunas) e do 4.2 (71) ficou abaixo
  dos vizinhos (85 a 100); a evidência do executor registra "na largura dos passos vizinhos".
- Ação: `eng-software` repõe as duas linhas em branco; a largura é opcional. O diff do
  Framework volta ao humano antes do commit.
- Severidade: Baixa. Responsável: `eng-software`.

**N3 · Lacuna (registro do plano desatualizado; desdobramento da RC-02).**
- (i) Seção 5, L323-324: os diffs "seguem sem commit, aguardando a validação do humano". Foram
  commitados depois de validados (`7dad88fe`, `a4ad37ef`, `a46df4d6` e `f63e8e5b`; seção 10).
  Responsável: `devflow`.
- (ii) Seção 7.4, roteiro manual, item 1 (L1400-1405): manda apresentar "diffs pendentes de
  validação no working tree"; o working tree só tem o plano. Responsável: `qa`.
- (iii) Seção 7.4, roteiro manual, item 6 (L1430-1433): a conferência do entregável da Task 14
  cita só os 14 links; depois da P11 a Task 14 leva também o threat model ausente (L1024-1036),
  e o critério da própria task (L995-996) já cobre os dois pontos. Responsável: `qa`.
- (iv) Seção 7.3, roteiro manual, item 6 (L1202-1205): "só `documentation-and-adrs` possui
  `UPSTREAM.md`". Falso: `security-and-hardening` também possui o arquivo e foi editada no
  ciclo; a skill não aparece no item. Responsável: `sec`.
- (v) Seção 7.4, tabela da pirâmide (L1271-1272): 1249 e 451 são contagens anteriores à divisão
  da P9, com a nota "conferida nesta atualização". Valores atuais na seção "Pirâmide de testes"
  deste relatório. Responsável: `qa`.
- (vi) "Ordem e checkpoints" (L1047 e L1052-1054): os itens 1 e 4 ainda tratam a Task 11 como
  ativa, embora tenha sido revertida (L848-858). Responsável: `devflow`.
- Severidade: Baixa (registro; não altera comportamento).

**N4 · Duplicação: nove itens de largura do ciclo repetem guard pré-existente.**
- `test_edited_prompts_respect_120_columns` (8 itens) e
  `test_edited_template_respects_120_columns` (1 item) conferem a mesma largura de 120 colunas
  que
  `tests/agents/test_line_width.py::test_agent_instruction_files_have_no_lines_over_120_columns`,
  que já cobre `harness-conf/agents/*.md` e `harness-conf/templates/*.md`.
- A redundância já vinha do guard antigo (13 itens de largura) e foi preservada na divisão; os
  nove itens entram na contagem "36 itens do ciclo". Nas skills, o teste de largura por arquivo
  segue o padrão do repo e não é redundante.
- Ação: `eng-software` remove os dois testes e ajusta os registros (27 itens do ciclo), ou o
  conjunto é aceito como está (P9: a organização dos testes é dos agentes).
- Severidade: Baixa (melhoria opcional). Responsável: `eng-software`.

#### Pirâmide de testes

Contagem por AST (funções `test_*`, marker efetivo entre função, classe e módulo; nenhum teste
sem marker), sem executar suíte:

| Recorte | Total | `unit` | `integration` | `agent_eval` | Faixas |
|---|---|---|---|---|---|
| Repositório (`tests/`, 105 arquivos) | 1255 | 1114 (88,8%) | 112 (8,9%) | 29 (2,3%) | Conforme |
| Escopo revisado (`agents`, `skills`, `scaffold`, `agents_md`) | 457 | 456 (99,8%) | 1 (0,2%) | 0 | Conforme |

- Faixas aceitas (`unit` >= 70%, `integration` <= 25%, E2E <= 15%): atendidas nos dois recortes.
  Nenhum achado.
- `pytest --collect-only` no escopo: 477 itens (476 `unit` e 1 `integration`, de
  `test_web_research.py`). No ciclo, 29 funções novas, todas `unit` (36 itens coletados, nove
  deles de largura redundante; ver N4).
- Diferença para a 1ª rodada (1249 e 451): a divisão da P9 trocou 23 funções por 29. A
  proporção por nível não muda de forma relevante.
- Pendência de desenho mantida: a Task 14 é entregável da Finalização e não tem teste.

#### Veredicto (Revisão da Construção, 2ª rodada)

- [ ] Aprovado sem ressalvas
- [x] Não bloqueado: 0 Bloqueantes, 0 Médias e 4 Baixas (N1 a N4)
- [ ] Bloqueado

Pela regra do Framework para a segunda revisão, somente Baixas permitem seguir em frente ou
perguntar ao humano quando o conjunto parecer relevante. Perguntas ao humano: nenhuma. N1 e N2
exigem diff de especificação validado pelo humano antes do commit (regra do ciclo); N3 e N4 são
registro e organização de testes.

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

## 9.3. Evidências de Testes — REVISÃO DA CONSTRUÇÃO

### Evidências (rev)

- [x] Artefato lido: os cinco commits de `14683dce..HEAD` (`docs/README.md`, Framework,
      `FluxoDetalhado.svg`, oito prompts, quatro skills, template de README e guard
      novo) e este plano (seções 1, 5, 6, 7.3, 7.4, 8, 9.2 e 10)
- [x] Plano ou insumos originais recebidos consultados: sim (itens 1 a 8 do escopo;
      decisões humanas P1 a P8, com a revogação da P4 e as decisões de 2026-12-14)
- [x] Checklist integrativo: 9 dimensões verificadas (BD e UI não aplicáveis; 7
      efetivas), mais os itens (e), (f) e (j) do briefing
- [x] Verificações pontuais estáticas: XML do SVG válido; 0 link quebrado em
      `docs/README.md`; 0 linha nova acima de 120 colunas; 0 ocorrência de Mermaid ou
      C4 no Framework e nos oito prompts; 0 menção a `humanizer-br` nas
      especificações, no template e nas skills editadas; 0 conceito ou caminho proibido
      nas linhas novas dos sete prompts e do template; 0 segredo, URL ou comando nas
      linhas novas; 0 teste citando frase removida; `spec-executavel` com 10 itens
      numerados após o checklist
- [x] Guard novo: 89 literais positivos conferidos contra os arquivos (todos
      presentes); 10 asserts negativos e o teste de caminhos simulados, sem violação
- [x] Pirâmide validada estaticamente (AST, sem rodar suítes): repositório com 1249
      testes (88,7% unit, 9,0% integration, 2,3% agent_eval); escopo revisado com 451
      testes (99,8%, 0,2%, 0,0%); ambos dentro das faixas aceitas
- [x] Achados encontrados: 7 total (0 Bloqueantes, 2 Médias, 5 Baixas)
- [x] Skills carregadas: `code-review-and-quality` e `tests-as-spec` (pela tool de
      skill); `writing-for-agents` (lida inteira no repositório; a tool de skill foi
      negada); `test-driven-development` (trecho da pirâmide);
      `documentation-and-adrs` e `security-and-hardening` (trechos novos e checklist
      de segurança, sem carga completa)
- [x] Suítes de teste e `testes-produto` não executados (restrição de `rev` e do
      briefing); nenhum arquivo do produto alterado

### Evidências (eng-software — commits U12, 2026-12-14)

- [x] `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py
      -m unit -q` → 476 passaram, 1 deselecionado, 0 falhas (antes dos commits)
- [x] `ruff check` nos oito arquivos de teste: limpo
- [x] Largura: nenhuma linha nova acima de 120 colunas nos Markdown alterados
- [x] Commits (stage exclusivo, sem push, sem `--no-verify`):
      `7dad88fe` `docs(framework): valida especificação antes do commit na construção`;
      `a4ad37ef` `docs(agentes): especialista entrega a apresentação pronta e o commit vem
      depois da validação`; `a46df4d6` `docs(skills): acrescenta gatilhos de diagrama na
      description da skill de documentação`; `73694d04` `test(agentes): divide o guard de
      validação de especificação por tipo de artefato`

### Evidências (eng-software — correções da Revisão da Construção, 2026-12-14)

- [x] Decisão recebida de quem o acionou: RC-01, RC-05a-d, RC-07a/c,
      RC-04a/P10, P9 e caixas das Tasks 12/13 roteados pelo `devflow`
      (seção 5); sem decisão nova exigida; SVG conferido e não
      alterado (o quadro Construção não impõe ordem entre commit e
      validação; o `<desc>` já declara "validação humana antes do
      commit")
- [x] RC-01, ordem na Construção. Framework: o sub-passo 3 do 4.1
      passa a terminar "...criar o commit conforme a skill
      `git-workflow-and-versioning`, depois das validações do passo
      4.2, quando a construção produzir ou alterar especificação."
      (antes: período logo após `git-workflow-and-versioning`);
      numeração de seções preservada. `devflow.md`: tabela reordenada
      em 4.3 `eng-software` "TDD próprio, integra e normaliza o
      lote" (antes: "TDD próprio, normaliza o lote e commita"), 4.4
      `devflow` "Apresentar alteração de especificação e obter
      validação humana" (mantida) e nova 4.5 `eng-software` "Commitar
      o lote, depois das validações do passo 4.4"; parágrafo do 4.4
      preservado
- [x] RC-05a, `eng-software.md`: regra de alteração de especificação
      saiu do corpo da "Etapa 3" e virou bloco próprio
      "**Alteração de especificação**", com a frase "Essa regra vale
      para toda a construção, não só para a acomodação do código
      novo."; autonomia ganhou a ressalva "sem consultar o humano,
      salvo a apresentação e a validação de especificação exigidas
      acima" (antes: "sem consultar o humano." sem ressalva)
- [x] RC-05b, `front.md` item 11: lista de exemplos de
      "identidade visual e especificação de componentes visuais"
      passou a "especificação de componentes visuais" (identidade
      visual já aprovada nos passos 1 a 10); a lista do parágrafo de
      alteração na implementação mantém identidade visual (desvio
      visual segue exigindo nova aprovação)
- [x] RC-05c, sujeito que apresenta (direção do `devflow`):
      Framework 2.2 agora traz "O especialista entrega a apresentação
      pronta (texto ou esboço) no retorno, e o `devflow` a apresenta
      ao humano na conversa" (antes: validação "pela conversa" e "o
      especialista apresenta na conversa um esboço curto"); nos
      prompts, o verbo de apresentação direta virou entrega no
      retorno, com o humano validando na conversa:
      `eng-software.md` (itens 8, 9, saída e parágrafo da
      construção), `dba.md` ("apresente ao humano ... mostre a
      alteração" → "entregue no retorno a apresentação pronta" e
      "entregue a apresentação pronta"), `sec.md` (item 6, saída e
      regra de correção), `front.md` (item 11, saída e regra de
      alteração), `qa.md` (item 8, saída e regra de correção);
      `rev.md` e `curador-produto.md` intocados na redação (checagem
      passiva "foi apresentada ao humano?" e passiva "é sempre
      apresentada" já consistentes); `devflow.md` intocado (já
      apresenta)
- [x] RC-04a/P10, Framework 2.2: "também copiado no Arquivo de
      Planejamento, sem criar arquivo provisório de documentação"
      (redação já usada em `eng-software.md`, `devflow.md`, template
      e skill de documentação)
- [x] RC-05d, description de `documentation-and-adrs`: gatilhos
      "esboço de diagrama" e "diagrama definitivo" acrescentados,
      sem citar Mermaid nem C4. Observação registrada: o
      `UPSTREAM.md` declara `description_lang: en`, mas a description
      do `SKILL.md` já estava em PT-BR antes deste ciclo (conferido
      em `41fd1fca^`); os gatilhos seguiram a língua do arquivo; a
      metadata divergente fica para decisão humana
- [x] RC-07a/c, formato: reflow do passo 2.2 do Framework (quebras
      na largura dos passos vizinhos) e do parágrafo de abertura do
      `curador-produto.md`; linhas em branco solteiras removidas
      depois dos passos 2.2 e 4.2 do Framework; linha em branco
      incluída antes do `### 1.` do `curador-produto.md`; a lista de
      largura do guard, que citava o template de Instruções por
      Agente (não editado) e omitia a skill de segurança, foi
      corrigida na divisão P9 (largura por tipo de artefato)
- [x] P9, divisão do guard por tipo de artefato: 35 itens originais
      preservados em 7 arquivos, com 2 asserts novos (ordem da tabela
      do `devflow.md` no RC-01; gatilhos da description no RC-05d);
      item de largura do template de Instruções por Agente saiu e o
      da skill de segurança entrou; largura da `spec-executavel`
      segue no teste pré-existente do próprio arquivo, sem
      duplicação; helpers compartilhados em `tests/guards_md.py`;
      docstrings precisas nos módulos novos e no guard de prompts
- [x] Contagem por arquivo (`.venv/bin/pytest <arquivo> -m unit
      --collect-only -q`): prompts 18 (8 agentes + ordem + caminhos +
      8 largura), Framework 6, doc-adrs 3 (ciclo + gatilhos +
      largura), security 2 (ciclo + largura), spec-executavel 14
      (13 pré-existentes + 1 do ciclo), planning 6 (4 pré-existentes
      + 1 do ciclo + 1 largura), mapa-produto 19 (15 pré-existentes +
      `docs/README.md` + 2 template + 1 largura); 36 itens do ciclo
      no total, cobrindo os 35 originais (largura das diretrizes
      trocada pela da security) mais os 2 asserts novos, com 1
      largura coberta pelo teste pré-existente
- [x] Execução: `.venv/bin/pytest tests/agents tests/skills
      tests/scaffold tests/test_agents_md.py -m unit -q` →
      **476 passaram, 1 deselecionado** (teste `integration` de
      web-research, fora do escopo), 0 falhas. Duas falhas
      intermediárias no guard de agnosticismo ("etapa" fora da
      exceção registrada para `eng-software.md`) corrigidas
      reescrevendo a frase nova ("não só para a acomodação do código
      novo"); nenhum teste preexistente de outras suítes alterado
- [x] Análise estática: `ruff check` nos 8 arquivos de teste
      tocados → All checks passed; `awk length > 120` nos 9 Markdown
      alterados → nenhuma linha nova acima de 120 colunas (linhas
      longas do Framework são pré-existentes, fora do trecho
      editado)
- [x] RC-02: caixas das Tasks 12 e 13 alinhadas ao estado real (8
      prompts; assert do `AGENTS.md` removido com a revogação da P4;
      caminhos pós-divisão). Seções 7.3 e 7.4 e campo `Status`
      intocados (correção fica para `sec` e `qa`)
- [x] Sem `git add`, commit, checkout, restore, stash ou push;
      tudo no working tree, aguardando validação humana dos diffs de
      Framework, prompts e skill
- [x] Skills carregadas: `writing-for-agents`,
      `code-review-and-quality`, `tests-as-spec` (pela tool de
      skill); TDD aplicado na extensão do guard (asserts novos antes
      da validação final); `git-workflow-and-versioning` permanece
      para o commit pós-validação

#### Lista para validação humana (trecho anterior → trecho novo)

- **Framework 2.2** (`docs/specs/framework-desenvolvimento-agentico.md`):
  "...sempre apresentada ao humano para validação, pela conversa,
  com referência ao arquivo..." → "...sempre apresentada ao humano
  para validação. O especialista entrega a apresentação pronta
  (texto ou esboço) no retorno, e o `devflow` a apresenta ao humano
  na conversa, com referência ao arquivo..."; "o especialista
  apresenta na conversa um esboço curto ... também copiado no
  Arquivo de Planejamento" → "o especialista entrega no retorno um
  esboço curto ... também copiado no Arquivo de Planejamento, sem
  criar arquivo provisório de documentação"; reflow e remoção da
  linha em branco antes do 2.3.
- **Framework 4.1/4.2**: sub-passo 3 "...criar o commit conforme a
  skill `git-workflow-and-versioning`." → "...criar o commit
  conforme a skill `git-workflow-and-versioning`, depois das
  validações do passo 4.2, quando a construção produzir ou alterar
  especificação."; remoção da linha em branco antes do 4.3. Passo
  4.2 intocado. SVG não alterado.
- **`devflow.md`**: linhas da tabela "| 4.3 | `eng-software` | TDD
  próprio, normaliza o lote e commita |" e "| 4.4 | `devflow` |
  Apresentar... |" → "| 4.3 | ...TDD próprio, integra e normaliza o
  lote |", "| 4.4 | `devflow` | Apresentar... |" e nova linha "| 4.5
  | `eng-software` | Commitar o lote, depois das validações do passo
  4.4 |".
- **`eng-software.md`**: item 8 "apresentar na conversa um esboço
  curto" → "entregar no retorno um esboço curto"; item 9
  "Apresentar ao humano, para validação, toda especificação... O
  texto ou diagrama vai na conversa..." → "Entregar no retorno a
  apresentação pronta de toda especificação... para o humano validar
  na conversa..."; saída "Especificações apresentadas na conversa
  para validação do humano." → "Apresentação pronta das
  especificações entregue no retorno, para validação do humano.";
  parágrafo da construção virou bloco "**Alteração de
  especificação**" com "informe quem o acionou, entregue a
  apresentação pronta..." e a frase de abrangência; autonomia com
  ressalva.
- **`dba.md`**: "**Validação do modelo**: apresente ao humano, para
  validação, o modelo de dados... mostre a alteração..." →
  "**Validação do modelo**: entregue no retorno a apresentação
  pronta do modelo de dados..., para o humano validar." e "informe
  quem o acionou, entregue a apresentação pronta...".
- **`sec.md`**: item 6 "Apresentar ao humano, para validação... O
  conteúdo vai na conversa..." → "Entregar no retorno a apresentação
  pronta... para o humano validar na conversa..."; saída e regra de
  correção com "entregue a apresentação pronta".
- **`front.md`**: item 11 sem "identidade visual" na lista, com
  "Entregar no retorno a apresentação pronta..."; saída e regra de
  alteração com "entregue a apresentação pronta".
- **`qa.md`**: item 8 "Apresentar ao humano, para validação..." →
  "Entregar no retorno a apresentação pronta... para o humano validar
  na conversa..."; saída e regra de correção com "entregue a
  apresentação pronta".
- **`curador-produto.md`**: só formato (reflow do parágrafo de
  abertura na largura dos vizinhos e linha em branco antes do
  `### 1.`); redação da regra intocada.
- **`documentation-and-adrs/SKILL.md`**: só description, gatilhos
  `"runbook", "system design doc".` → `"runbook", "system design
  doc", "esboço de diagrama", "diagrama definitivo".`; corpo da
  skill intocado.

### Evidências (sec — correção RC-02 da Revisão da Construção, 2026-12-14)

- [x] Decisão recebida de quem o acionou: RC-02 (Média) roteado pelo `devflow`;
      atualização da seção 7.3 ao estado real (P4 revogada; P8 regra no corpo dos
      8 prompts; P9 guard dividido por tipo de artefato)
- [x] Estado real conferido no repositório: os 7 arquivos de guard por artefato e os
      helpers em `tests/guards_md.py` existem; a regra de validação está no corpo dos
      8 prompts (`dba`, `curador-produto`, `devflow`, `eng-software`, `front`, `qa`,
      `rev`, `sec`) e ausente dos 6 prompts intocados (`analista`, `aws-analista`,
      `revisor-comunicacao`, `revisor-historia`, `smart-planner`, `smart-planner-v2`);
      `UPSTREAM.md` apenas em `documentation-and-adrs`; guards de agnosticismo,
      executores e largura seguem existindo
- [x] Correções aplicadas na 7.3: item 1 do roteiro com os 8 prompts (P8); item 4
      restrito a Framework, `docs/README.md` e corpo dos prompts (sem templates nem
      `AGENTS.md` do repo, P4 revogada); guard do Framework referenciado por artefato
      (`tests/agents/test_validacao_especificacao_framework.py`, P9) no lugar do guard
      concentrado da Task 13; intro e checklist de agnosticismo alinhados ao ciclo real
- [x] Nenhuma suíte executada (restrição da fase); nenhum arquivo do produto alterado

### Evidências (qa — correção RC-02 da Revisão da Construção, 2026-12-14)

- [x] Decisão recebida de quem o acionou: RC-02 (Média), parte da seção 7.4, roteado
      pelo `devflow`; `sec` (7.3) e `eng-software` (caixas das Tasks 12 e 13) já
      corrigidos; campo `Status` e demais seções intocados
- [x] Estado real conferido no repositório: P4 revogada (`AGENTS.md` do repo e template
      de Instruções por Agente sem alteração; `git diff -- AGENTS.md` vazio); P8 com a
      regra no corpo dos 8 prompts e 6 prompts intocados; P9 com o guard dividido em
      7 arquivos por tipo de artefato e helpers em `tests/guards_md.py` (o arquivo
      único antigo não existe mais); commits do ciclo lidos (`git log 14683dce..HEAD`)
      e correções RC no working tree, sem commit
- [x] Contagens por `pytest --collect-only` (sem executar suíte): por arquivo, prompts
      18, Framework 6, doc-adrs 3, security 2, spec-executavel 14, planning 6,
      mapa-produto 19; escopo revisado (`tests/agents tests/skills tests/scaffold
      tests/test_agents_md.py -m unit`): 477 itens (476 `unit` + 1 `integration`
      deselecionado); repositório por AST (fonte: `rev`, Revisão da Construção):
      1249 testes, 88,7% unit, 9,0% integration, 2,3% agent_eval
- [x] Correções aplicadas na 7.4: roteiro manual corrigido (item 2: 8 prompts, sem
      `AGENTS.md` nem "regra do repo e P4"; item 3: 6 prompts intocados, mais
      `AGENTS.md` e template de Instruções por Agente; item 4: quatro skills; item 1:
      diffs pendentes de validação no working tree); pirâmide atualizada ao estado
      pós-construção; casos do ciclo remapeados para a moradia da divisão P9 (ex-caso 8
      do `AGENTS.md` removido pela revogação da P4); cobertura e atenção de evolução
      atualizadas (RC-05c: verbo de entrega no retorno)
- [x] Nenhuma suíte executada (apenas `--collect-only`); nenhum arquivo do produto
      alterado
- [x] Skills carregadas: `tests-as-spec`, `test-driven-development`,
      `spec-executavel`, `planning-and-task-breakdown`

### Evidências (curador-produto — correção RC-04b/P10 no `docs/README.md` e P11 na Task 14, 2026-12-14)

- [x] Decisão recebida de quem o acionou: P10 (b), detalhe de implementação da P2
      ("incluir os trechos que faltam, uma linha cada"; o trecho do Framework já
      feito pelo `eng-software`, o do `docs/README.md` é meu) e P11 (resposta
      "sim": o prompt da Task 14 leva também o threat model ausente), roteadas
      pelo `devflow`
- [x] RC-04b, `docs/README.md`: um bullet novo no topo da subseção
      `###### Arquitetura (Diagrama Gerado)`, em uma linha lógica,
      referenciando o Framework sem duplicar texto; demais seções do arquivo
      intocadas (as 26 linhas aprovadas e commitadas em `fe3a5db8` preservadas);
      sem `git add` nem commit, diff volta ao humano para validação
- [x] P11, Task 14 do plano: description e critérios de aceite atualizados para os
      dois pontos e prompt completo redigido dentro da task, autocontido, escrito
      para um agente de outra sessão, sem número interno deste plano, cobrindo os
      14 links (`[origem-sec]` → `docs/specs/regras-negocio.md`, ADRs 0008 e 0013,
      nomes exatos conferidos no diretório `docs/adr/`), o threat model ausente
      (decisão com o humano entre criar a seção no arquivo ou ajustar o índice) e
      o aviso de validação humana antes de commit
- [x] Análise estática: nenhuma linha nova acima de 120 colunas em `docs/README.md`
      nem no plano (inclusive no prompt redigido); nenhuma suíte de especialidade
      executada (restrição da fase)
- [x] Skills carregadas: `documentation-and-adrs`
- [x] Commit executado após a validação humana do diff (parte 2, ponto 6, "sim",
      2026-12-14): apenas `docs/README.md` commitado, hash
      `f63e8e5bb2cff9a9bc33bab0cba918ac0d4799a0`, mensagem `docs(readme): registra
      o esboço do diagrama no planejamento`; sem push; demais arquivos do ciclo
      permanecem sem commit

#### Lista para validação humana (trecho anterior → trecho novo)

- **`docs/README.md`** (`###### Arquitetura (Diagrama Gerado)`): a subseção abria
  com "- Gerado pelo eng-software a partir dos ADRs + análise do código
  (codebase-memory)" → agora abre com o bullet novo "- No Planejamento, o esboço
  curto do diagrama usa o formato do definitivo deste projeto e é apresentado ao
  humano na conversa, copiado no Arquivo de Planejamento, sem criar arquivo
  provisório de documentação (fonte: Framework de Desenvolvimento Agêntico)",
  seguido do bullet anterior intocado; nenhum outro trecho do arquivo muda.

### Evidências (rev) — 2ª rodada da Revisão da Construção

Revisão estática (U13, 2026-12-15). Nenhuma suíte executada; nenhum arquivo de produto
alterado; sem `git add`, commit, stash, checkout ou restore.

- [x] Artefatos lidos: delta `20b56ebc..87656b81` e ciclo `14683dce..87656b81` (19 e 25
      arquivos). Leitura direta do Framework, `devflow.md`, oito prompts, quatro skills, dois
      templates, `docs/README.md`, `docs/specs/Seguranca.md`, `FluxoDetalhado.svg`, oito
      arquivos de teste do delta e `tests/agents/test_line_width.py`.
- [x] Plano ou insumos originais consultados: sim (seções 1, 4, 5, 6, 7.1 com Tasks 11 a 14,
      7.3, 7.4, 8 e 9.3).
- [x] Checklist integrativo: 8 dimensões verificadas. BD e código: não aplicável (sem banco no
      escopo). Segurança e implementação, cobertura e requisitos, documentação e Diretrizes,
      artefatos de spec e Especificação do Produto, aderência ao plano e cobertura do escopo:
      sem achado novo. UI e identidade visual: não aplicável.
- [x] Achados da 1ª rodada: 7 conferidos no repositório (5 resolvidos, 2 parciais).
- [x] Achados novos: 4 no total, 0 bloqueantes, 0 médias, 4 baixas.
- [x] Pirâmide validada: repositório com 1255 funções (88,8% `unit`, 8,9% `integration`, 2,3%
      `agent_eval`); escopo com 457 (99,8%, 0,2%, 0,0%); coleta no escopo de 477 itens.
- [x] Verificações pontuais: `ruff check` nos oito arquivos de teste (limpo); `pytest
      --collect-only` no escopo (477 itens coletados); contagem por AST (script próprio).
- [x] Conferências por comando: `git diff --stat` e `git diff -U0` nos dois intervalos;
      largura das 294 linhas Markdown adicionadas no ciclo; ocorrências de Mermaid, C4,
      `humanizer-br`, termos de agnosticismo e da regra de validação nos prompts.

### Evidências (eng-software — correções N1, N2 e N4 da 2ª rodada da Revisão da Construção, 2026-12-15)

Correções U14 (2026-12-15). Sem `git add`, commit, stash, checkout ou restore; os diffs de
Framework, skills e template aguardam validação do humano na conversa (regra do ciclo).

- [x] Testes totais: `.venv/bin/pytest tests/agents tests/skills tests/scaffold
      tests/test_agents_md.py -m unit -q` → **467 passaram, 1 deselecionado**, 0 falhas
      (476 na Construção menos os 9 itens removidos na N4)
- [x] N4 pré-checagem: `tests/agents/test_line_width.py` lido e executado antes da remoção;
      cobre `harness-conf/agents/*.md` e `harness-conf/templates/*.md` (mais `references/` e
      `AGENTS.base.md`) e passa em `-m unit`; os 8 prompts e o template de README do ciclo
      estão dentro da cobertura; `test_edited_prompts_respect_120_columns` (8 itens, em
      `test_validacao_especificacao_prompts.py`) e `test_edited_template_respects_120_columns`
      (1 item, em `tests/scaffold/test_mapa_produto.py`) removidos, com `read` sem uso saído
      do import do segundo arquivo; os testes de largura por skill ficam (padrão do repo)
- [x] Prova de igualdade N2: passos 2.2 e 4.2 do Framework comparados entre `HEAD`
      (`87656b81`) e o working tree com espaços em branco normalizados
      (`" ".join(texto.split())`): **2.2 IGUAL (899 caracteres normalizados)** e
      **4.2 IGUAL (486 caracteres normalizados)**; linhas em branco repostas antes de 2.3
      (agora L504) e de 4.3 (agora L556); reflow dos dois passos nas larguras dos vizinhos
      (linhas internas de 87 a 100 colunas); `FluxoDetalhado.svg` intocado
- [x] Testes novos: 0 criados nesta fase (correções alteram literais de guards existentes e
      removem dois testes de largura redundantes)
- [x] Análise estática: `ruff check` limpo nos cinco arquivos de teste alterados; nenhuma
      linha nova acima de 120 colunas nos cinco Markdown alterados (as linhas > 120 do
      Framework são pré-existentes e fora dos passos editados, conferido no `git diff`)
- [x] Regressão incremental: suíte do escopo verde após cada grupo de correção (N1, N2, N4)
- [x] Caixas das Tasks 12 e 13 (seção 7.1) conferidas por leitura: nenhuma cita contagem de
      itens do ciclo nem os nomes dos testes removidos; a única contagem nelas ("476 passaram,
      1 deselecionado", AC da Task 13) é registro da Construção e foi preservada, conforme a
      convenção do histórico de 2026-12-14 (registros valem para a rodada em que foram escritos)

Trecho anterior → trecho novo (uma entrada por passagem, para validação na conversa):

- `harness-conf/templates/doc-readme-template.md`: "No planejamento, o especialista apresenta
  na conversa um esboço curto do diagrama, no formato definido pela personalização deste
  README, e o copia no arquivo de planejamento" → "No planejamento, um esboço curto do
  diagrama, no formato definido pela personalização deste README, é apresentado ao humano na
  conversa e copiado no arquivo de planejamento" (voz passiva, sem agente nomeado)
- `harness-conf/skills/documentation-and-adrs/SKILL.md`: "No planejamento, apresente na
  conversa um esboço curto do diagrama proposto e copie o esboço no arquivo de planejamento" →
  "No planejamento, produza um esboço curto do diagrama proposto e copie o esboço no arquivo
  de planejamento", mais a ressalva "Em fluxo orquestrado, entregue o esboço pronto no
  retorno, e quem apresenta na conversa é o agente que conversa com o humano; em sessão
  direta, apresente-o na conversa"
- `harness-conf/skills/security-and-hardening/SKILL.md` (em inglês): "Always present the
  threat model and the derived security requirements to the human for validation" → "The
  threat model and the derived security requirements are always presented to the human for
  validation", mais a ressalva "In an orchestrated flow, deliver the finished material in your
  return, and the agent talking to the human presents it; in a direct session, present it in
  the conversation"
- `harness-conf/skills/planning-and-task-breakdown/SKILL.md`: "sempre prefira mostrar na
  conversa o texto, trecho ou diagrama que o humano precisa julgar" → "sempre prefira que o
  texto, trecho ou diagrama que o humano precisa julgar seja mostrado na conversa", mais a
  ressalva "Em fluxo orquestrado, entregue o material pronto no retorno, e quem apresenta na
  conversa é o agente que conversa com o humano; em sessão direta, apresente-o na conversa"
- `docs/specs/framework-desenvolvimento-agentico.md` passos 2.2 e 4.2: só quebra de linha nas
  larguras dos vizinhos e linha em branco antes de 2.3 e 4.3; conteúdo comprovado idêntico a
  `HEAD` (prova acima)
- `tests/scaffold/test_mapa_produto.py`: literal "apresenta na conversa um esboço curto do
  diagrama" → "esboço curto do diagrama, no formato definido pela personalização deste README,
  é apresentado ao humano na conversa"; `test_edited_template_respects_120_columns` removido
- `tests/skills/test_documentation_and_adrs.py`: literal do ciclo atualizado para a redação
  nova ("produza um esboço curto ... e copie o esboço no arquivo de planejamento") e ressalva
  acrescentada aos asserts
- `tests/skills/test_planning_and_task_breakdown.py`: literal atualizado ("sempre prefira que
  ... seja mostrado na conversa") e ressalva acrescentada aos asserts
- `tests/skills/test_security_and_hardening.py`: literal atualizado para a voz passiva e
  ressalva acrescentada aos asserts
- `tests/agents/test_validacao_especificacao_prompts.py`: `test_edited_prompts_respect_120_columns`
  removido; docstring do módulo passa a apontar `tests/agents/test_line_width.py` como guard
  de largura desses caminhos

### Evidências (qa — correção N3 na seção 7.4, 2026-12-15)

- [x] Ajuste de registro na seção 7.4 (achado N3, itens ii, iii e v da 2ª rodada); nenhuma
      suíte executada e nenhum arquivo de produto alterado
- [x] Item ii: roteiro manual 1 reescrito (validação do humano antes do commit, registros na
      seção 10; conferência com `git status` e `git diff` na execução; diff de especificação
      sem commit e sem validação → parar e devolver ao `devflow`)
- [x] Item iii: roteiro manual 6 cobre os dois pontos da P11 (14 links de
      `docs/specs/Seguranca.md` + threat model ausente) e remete aos critérios da Task 14
      (seção 7.1)
- [x] Item v: pirâmide recontada sem executar suíte; comandos: script temporário AST em
      `/tmp/opencode/contagem_piramide.py` (funções `test_*`; marker efetivo função >
      classe > módulo) e
      `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py
      --collect-only -q`
- [x] Contagens novas: repositório 1253 (1112 `unit` 88,7%, 112 `integration` 8,9%,
      29 `agent_eval` 2,3%); escopo 455 (454 `unit` 99,8%, 1 `integration` 0,2%);
      468 itens coletados no escopo (467 `unit` + 1 `integration` deselecionado), coerente
      com a última execução registrada (467 passaram, 1 deselecionado)
- [x] Contagens por arquivo do guard (`--collect-only -q`): framework 6, mapa_produto 18
      (antes 19), prompts 10 (antes 18), planning 6, spec_executavel 14, documentation 3,
      security 2 — 27 itens do ciclo (antes 36)
- [x] Conferência cruzada com o `rev` (pré-N4: repo 1255, escopo 457, 477 itens): menos as
      2 funções removidas na N4 (8 + 1 itens parametrizados) fecha com as contagens novas
      (repo 1253 = 1255 − 2; escopo 455 = 457 − 2; 468 = 477 − 9)
- [x] Menções ajustadas na 7.4: "36 itens" → 27; largura de prompts e template removida das
      listas do ciclo (cobertura por `test_line_width.py`); execução registrada 476 → 467

### Evidências (sec — correção N3, item iv, na seção 7.3, 2026-12-15)

- [x] Ajuste de registro na seção 7.3 (achado N3, item iv da 2ª rodada); nenhuma suíte
      executada e nenhum arquivo de produto alterado; sem `git add`, commit, stash, checkout
      ou restore; campo `Status` intocado.
- [x] Item iv: item 6 do roteiro manual reescrito com o estado real do repo, conferido por
      leitura direta: os dois `UPSTREAM.md` existem
      (`harness-conf/skills/documentation-and-adrs/UPSTREAM.md` e
      `harness-conf/skills/security-and-hardening/UPSTREAM.md`), e a afirmação anterior
      ("só `documentation-and-adrs` possui `UPSTREAM.md`") era falsa; `spec-executavel` e
      `planning-and-task-breakdown` seguem sem `UPSTREAM.md` (listagem de
      `harness-conf/skills/`).
- [x] `security-and-hardening/UPSTREAM.md` lido na íntegra: upstream `addyosmani/agent-skills`,
      commit `8c65303`, sincronizado em 2026-07-03; arquivos sincronizados: corpo do
      `SKILL.md` (copiado só na criação inicial) e `references/security-checklist.md`;
      `SKILL.md` adaptado declarado como não sincronizado; `description_lang: en` com note
      "kept in English"; nenhum campo `sincronizacao: congelada`.
- [x] Edição do ciclo conferida no working tree: seção `## Threat Modeling` no `SKILL.md` de
      `security-and-hardening` (L132), com as quatro perguntas de Shostack e a tabela STRIDE
      de colunas fixas; `git diff HEAD` confirma que o diff do ciclo toca só os bullets dessa
      seção (a partir da L150), sem alterar a description nem o frontmatter.
- [x] Divergência análoga confirmada e registrada na seção 5: a description da skill de
      segurança está em PT-BR no working tree e já estava em `14683dce` (início do ciclo;
      reescrita prévia em `f01cc343`, 2026-09-23), contra `description_lang: en` do
      `UPSTREAM.md`; decisão do humano fica para a Finalização, como na skill de
      documentação; o roteiro confere e reporta, sem corrigir.

### Evidências (eng-software — commits do lote N1/N2/N4, 2026-12-15)

Commits U14 depois da validação humana dos cinco trechos na conversa ("ok"), com stage por
caminho explícito, sem push e sem `--no-verify`:

- (a) `a63b64f6` `docs(framework): repõe a separação entre passos vizinhos` (só o Framework;
      inclui a correção mecânica de formatação do passo 2.4 feita pelo `devflow`, sem mudança
      de conteúdo)
- (b) `6c39e26e` `docs(skills): ressalva de fluxo orquestrado em quem apresenta ao humano`
      (três skills)
- (c) `cdea1881` `docs(templates): esboço do diagrama em voz passiva no template de README`
      (só o template de README)
- (d) `4c7ee40b` `test(agentes): remove itens de largura redundantes e atualiza guards da
      ressalva` (cinco arquivos de teste)
- [x] Verificação pré-commit: `.venv/bin/pytest tests/agents tests/skills tests/scaffold
      tests/test_agents_md.py -m unit -q` → **467 passaram, 1 deselecionado**, 0 falhas;
      `ruff check` limpo nos cinco arquivos de teste
- [x] Obs.: `index.lock` transitivo derrubou o `git add` seguinte após os commits (a), (b) e
      (c); sem processo git ativo, o lock sumiu sozinho e cada passo foi reexecutado com o
      mesmo stage e o mesmo assunto, sem `--amend`
- Checkpoint deste plano em commit próprio, após este registro

## 9.4. Evidências de Testes — TESTES

### Evidências (qa)

Execução final da fase TESTES (passo 6.1 do Fluxo) sobre o conjunto acumulado do ciclo
(`14683dce..e58b02be`), em 2026-12-15, instância U17 do `qa`
(`zai-coding-plan/glm-5.3-flash`). Suíte meta `testes-produto/tests/` não executada:
nenhum script de `testes-produto/` mudou no ciclo (`git diff --stat 14683dce..HEAD --
testes-produto/` sem saída); ela só roda quando os scripts mudam.

#### Agregador `testes-produto` (testes da aplicação)

- [x] Comando: `python3 testes-produto` no checkout (o nome `python` sem sufixo não
      existe no ambiente WSL; mesmo entrypoint previsto no `testes-produto/README.md`);
      saída capturada em `/tmp/opencode/testes-produto.log`; exit 0; duração: 342 s.
- [x] Consolidado: `status: pass`, com 3 findings, todos severidade `melhoria` (não
      bloqueante), tool `bandit`, em arquivos pré-existentes fora do diff do ciclo:
      `scripts/revisao-jev.py:181` (url open com esquema auditado),
      `src/opencode_config/cli/iniciar_diretrizes.py:155` e `:159` (subprocess).
- [x] Suíte `backend`: pass (nenhum finding). Componentes previstos executados dentro
      dela: pytest `-m all` da `.venv`, ruff, shellcheck, PSScriptAnalyzer, cobertura
      igual ou acima de 70% e specs executáveis backend via Concordion.
- [x] Suíte `seguranca`: pass (os 3 findings de melhoria do bandit; gitleaks e
      pip-audit sem findings). Specs executáveis segurança via Concordion.
- [x] Contagens: o contrato do agregador (`src/opencode_config/product_tests/interface.py`)
      emite apenas `{status, findings}`; contagens por ferramenta (ex.: resumo do pytest)
      não são expostas no relatório do agregador e por isso não constam aqui; o veredito
      por suíte deriva do consolidado (backend sem findings; seguranca só melhoria).
- [x] Orçamento de tempo: fora do escopo deste ciclo por decisão do humano (é apenas
      tempo de aviso na spec, não timeout); o output do agregador não exibiu orçamento;
      nada a tratar.

#### Roteiro manual da seção 7.4 (item a item, estado `e58b02be`)

- [x] Item 1 (validação humana das especificações): `git status` sem saída (working tree
      limpo); nenhum diff de especificação sem commit e sem validação; lote do ciclo
      validado pelo humano e commitado (`f63e8e5b`, `7dad88fe`, `a4ad37ef`, `a46df4d6`,
      `73694d04`, `87656b81`, `a63b64f6`, `6c39e26e`, `cdea1881`, `4c7ee40b`,
      `72dd75b8`, `e58b02be`; seção 10).
- [x] Item 2 (diffs de agentes, P8): working tree limpo; os 8 prompts alterados estão
      commitados (`a4ad37ef`, 1ª rodada; `6c39e26e`, N1); nenhum diff pendente.
- [x] Item 3 (intocados): `git diff --name-only 14683dce..HEAD` não lista
      `harness-conf/AGENTS.base.md`, o `AGENTS.md` do repo, o template de Instruções por
      Agente, os 6 prompts intocados, os dois workflows nem
      `harness-conf/references/principios-documentacao.md`; lista confinada a
      `docs/README.md`, Framework, SVG, 8 prompts, 4 skills, template de README, plano e
      arquivos de teste.
- [x] Item 4 (sincronização dos harnesses): `./scripts/bootstrap_repo/configurar-repo.sh
      --yes` com exit 0; as 4 skills do ciclo idênticas ao fonte em
      `~/.config/opencode/skills/<skill>/SKILL.md` e em
      `~/.copilot/referencias/skills/<skill>/SKILL.md` (destino Copilot de skills de
      domínio conforme o próprio log do bootstrap); `~/.copilot/AGENTS.md` idêntico a
      `harness-conf/AGENTS.base.md`.
- [x] Item 5 (largura de linha): nenhuma linha Markdown adicionada no ciclo passa de 120
      colunas (checagem por awk sobre `git diff 14683dce..HEAD -- '*.md'`); os guards de
      largura passaram dentro do agregador.
- [x] Item 6 (entregável da Task 14, pelos critérios da seção 7.1): critérios (linhas
      1049-1051) e prompt pronto (linhas 1066-1100) cobrem os dois pontos da P11 (14 usos
      de `[origem-sec]` com destinos permanentes `docs/specs/regras-negocio.md` e ADRs
      0008/0013; threat model ausente com decisão entre criar a seção ou ajustar o
      índice); nenhum arquivo produtivo alterado pela task (confirmado pelo diff do
      ciclo). A entrega do prompt ao humano é entregável da Finalização (Tasks 1-13);
      nesta fase ficou conferido o texto e os critérios.

#### Falhas e classificação para roteamento

- Nenhuma falha bloqueante; nenhum item do agregador ou do roteiro manual falhou.
- Para o `devflow` (melhoria, sem bloqueio): os 3 findings de melhoria do bandit são
  pré-existentes (fora do diff do ciclo) e seguem para `sec` como melhoria de segurança,
  a critério do roteamento.
- Sem pergunta ao humano nesta fase.

### Evidências (sec)

Roteiro manual da seção 7.3 executado item a item pelo `sec` (U18, passo 6.2 do Fluxo) no estado `e58b02be`,
working tree só com este plano modificado; nenhuma suíte automatizada executada (o agregador já rodou no passo
6.1 do `qa`); skill `security-and-hardening` carregada antes da avaliação.

- [x] Item 1 (diffs dos 8 prompts, P8): nenhum bloco `permission:` alterado (grep por `permission` no diff dos
      8 prompts sem match); 5 linhas removidas no total, todas com substituição aprovada no ciclo (tabelas
      2.6/2.7 e 4.3-4.5 do `devflow.md`, RC-01; linha de autonomia do `eng-software.md` com ressalva, RC-05a;
      itens 8 do `qa.md`, RC-05c); nenhuma regra inviolável removida (grep por bloqueante, não commitar, nunca
      e trade-off nas linhas removidas sem match); frases obrigatórias intactas
      (`test_executores_instrucoes` coberto pelo pytest `-m all` do agregador, suíte `backend` pass).
- [x] Item 2 (caminhos proibidos e agnosticismo, só linhas acrescentadas): nos 7 prompts fora de `devflow.md`,
      nenhum `docs/readme.md`, `plan/`, `docs/adr/`, `devflow`, fase, etapa ou Fluxo; `devflow.md` menciona o
      próprio `devflow` legitimamente; template de README e as três skills sem caminho proibido ("fluxo
      orquestrado" é a ressalva aprovada da N1, não conceito proibido); `documentation-and-adrs` com
      `docs/adr/` só na description, token pré-existente da linha tocada pelos gatilhos RC-05d; Framework e
      `docs/README.md` sem caminho proibido nas linhas novas (única batida, cabeçalho do diff).
- [x] Item 3 (segredos e URLs nos diffs novos): nenhum `password`, `secret`, `api_key` ou `https://`
      acrescentado em nenhum arquivo do ciclo; ocorrências de "token" são nomes de variável de teste
      (`tests/guards_md.py`) e o texto do próprio plano citando os padrões do grep; nenhuma credencial;
      nenhuma URL externa nova.
- [x] Item 4 (regra de validação humana): Framework 2.2 (L494, "sempre apresentada ao humano"; L502, transição
      só depois da validação) e 4.1/4.2 (L546-547, commit depois das validações do passo 4.2; L548-554,
      validação antes de prosseguir e antes do commit); `docs/README.md` com a regra nas Regras Gerais e na
      linha do `sec` (L146); regra presente no corpo dos 8 prompts (grep por "entregar no retorno a
      apresentação pronta"/"validação" com batida nos oito); os 7 arquivos de guard da P9 e os helpers
      `tests/guards_md.py` presentes no repo (existência conferida; execução já coberta pelo agregador do `qa`).
- [x] Item 5 (largura de linha, 120 colunas): nenhuma linha Markdown acrescentada no ciclo acima de 120
      colunas (awk sobre o diff do ciclo); a única linha acima de 120 acrescentada é o `<desc>` do
      `FluxoDetalhado.svg` (XML, fora da regra de MD e da cobertura de `test_line_width.py`; o SVG tinha 4
      linhas longas antes do ciclo e continua com 4).
- [x] Item 6 (skills editadas e `UPSTREAM.md`): `spec-executavel` e `planning-and-task-breakdown` sem
      `UPSTREAM.md`, com o conteúdo do ciclo no `SKILL.md` local ("Disciplina de escrita e validação" L79;
      "O plano é artefato do agente" L161), não sobrescrito por sync. `security-and-hardening`: `UPSTREAM.md`
      consistente com o roteiro (upstream `addyosmani/agent-skills`, commit `8c65303`, sync 2026-07-03; corpo
      do `SKILL.md` copiado só na criação inicial e `references/security-checklist.md` sincronizados;
      `SKILL.md` adaptado declarado fora do sync; `description_lang: en`; sem `sincronizacao: congelada`);
      edição do ciclo presente (`## Threat Modeling` L132, com as quatro perguntas de Shostack e a tabela
      STRIDE L146); description do `SKILL.md` em PT-BR contra `description_lang: en`: reportada, sem corrigir
      (já registrada na seção 5). `documentation-and-adrs`: mesmo padrão no `UPSTREAM.md`; seções do ciclo
      presentes (L98 e L113); divergência da description conferida e reportada, sem corrigir (registro da
      seção 5).

#### Avaliação dos 3 findings do bandit (do agregador do `qa`)

- Confirmação fora do ciclo: `git diff 14683dce..HEAD --stat` sem saída para os dois arquivos; último commit
  que os tocou é `bc165733` (2026-12-07, `feat(cli): classifica repositório e protege ambiente Git`), anterior
  ao início do ciclo. Achados pré-existentes, como descrito pelo `qa`.
- `scripts/revisao-jev.py:181` (bandit B310, url open com esquema auditado): o endpoint do revisor JEV vem de
  env/config do operador, não de entrada externa, e a chamada tem `timeout` fixo; o vetor real exigiria o
  próprio operador configurar esquema hostil (ex.: `file://`). Severidade baixa (melhoria).
  **Classificação: somente registrar.** Justificativa: pré-existente, fora do diff do ciclo, não bloqueante
  pela regra 2 do `sec`, risco mitigado por controle do próprio operador; correção de produto não pertence a
  este passo (roteiro da fase Testes não corrige produto) e viria como unidade de construção roteada pelo
  `devflow`.
- `src/opencode_config/cli/iniciar_diretrizes.py:155` e `:159` (bandit B603, subprocess.run): argumentos em
  lista com `shell=False`, comando fixo `git`, `cwd` fixo no projeto, ambiente saneado (variáveis removidas,
  `LC_ALL=C`), `timeout` e `check=True`; sem entrada externa nos argumentos. Severidade baixa (melhoria).
  **Classificação: somente registrar**, mesma justificativa do item anterior.
- Nenhum dos 3 é high/critical: 0 bloqueantes; 0 ações neste ciclo; registro fica disponível para roteamento
  futuro de manutenção de código, a critério do humano e do `devflow`.

Resultado: roteiro manual da 7.3 conforme nos 6 itens; 0 falhas; 0 bloqueantes; sem pergunta ao humano.

### Evidências (curador-produto)

Validação da evidência do agregador `testes-produto` (passo 6.3 do Fluxo) pelo `curador-produto`
(U19, `zai-coding-plan/glm-5.3-flash`), em 2026-12-15, sobre os blocos do `qa` e do `sec` desta
seção, a especificação `docs/specs/testes/testes-validacao-produto.md` e o estado `e58b02be`.
Validação de evidência apenas: o agregador não foi reexecutado (reexecução é do `devflow`) e
nenhum arquivo de produto foi alterado.

#### Validação item a item

- [x] Completude contra a especificação: a evidência cobre a execução final exigida pela spec
      (agregador sobre o conjunto acumulado do ciclo, depois de todas as construções e revisões),
      as duas especialidades definidas (`backend`: pytest `-m all` da `.venv`, ruff, shellcheck,
      PSScriptAnalyzer, cobertura e specs Concordion; `seguranca`: gitleaks, pip-audit, bandit e
      specs Concordion) e os artefatos previstos pela interface (`{status, findings}`): comando,
      exit 0, duração (342 s), status por suíte e findings. Contagens por ferramenta não são
      previstas na interface e a ausência está registrada na evidência.
- [x] Consistência: consolidado `pass` com 3 findings de melhoria do bandit é coerente com a
      regra da spec (`status` é `fail` se qualquer suíte falhar; na suíte de segurança só achado
      high/critical é bloqueante, demais severidades são melhoria). Não há contradição entre a
      evidência do `qa`, a do `sec` e a spec: o `sec` confirma os 3 findings fora do diff do
      ciclo (última alteração `bc165733`, 2026-12-07, anterior ao ciclo) e classifica os três
      como "somente registrar", sem ação neste ciclo.
- [x] Evidência dos roteiros manuais: os 6 itens do roteiro da 7.4 aparecem executados item a
      item pelo `qa`, com resultado explícito por item; os 6 itens do roteiro da 7.3 aparecem
      executados item a item pelo `sec`, com resultado explícito e avaliação individual dos 3
      findings do bandit. Nenhum item sem resultado.
- [x] Decisão sobre a suíte meta `testes-produto/tests/`: justificativa válida. Conferido com
      `git diff --stat 14683dce..HEAD -- testes-produto/` sem saída (nenhum script de
      `testes-produto/` mudou no ciclo); a própria spec determina que esses testes rodam somente
      quando os scripts mudam, nunca no ciclo normal.
- [x] Integridade de links: os 13 links de `docs/README.md` resolvem a partir do próprio arquivo
      (todos os destinos existem, inclusive os que apontam para diretório);
      `docs/specs/testes/testes-validacao-produto.md` não contém links. Os 14 links quebrados de
      `docs/specs/Seguranca.md` são conhecidos e fora do escopo (entrega da Task 14 em outra
      sessão); não contam como reprovação.

#### Observações e lacunas

- Orçamento de tempo ausente da especificação de testes: lacuna já conhecida, declarada fora do
  escopo pelo humano (na spec o orçamento é apenas tempo de aviso, não timeout). Não reprova a
  evidência; a evolução da spec fica para decisão humana em ciclo futuro.
- Os 3 findings de melhoria do bandit seguem registrados para roteamento futuro de manutenção de
  código, a critério do humano e do `devflow` (avaliação já feita pelo `sec`; nenhuma ação neste
  ciclo).

Veredicto: evidência VÁLIDA. Todas as suítes e etapas exigidas pela execução final estão
cobertas e consistentes com a especificação; 0 bloqueantes; sem pergunta ao humano.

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
- **2026-12-14 (`rev`, `zai-coding-plan/glm-5.4`):** Revisão da Construção, 1ª rodada, em
  instância independente (seções 8 e 9.3): veredicto **Não bloqueado**, 7 achados (0
  Bloqueantes, 2 Médias, 5 Baixas). Médias: RC-01, a ordem dos passos da Construção põe a
  validação de especificação depois do commit no Framework e no `devflow.md`; RC-02, os
  roteiros das seções 7.3 e 7.4 ainda citam 5 prompts, a P4 e o `AGENTS.md` do repo.
  Baixas: guards concentrados em um arquivo de `tests/agents/`; regra do esboço incompleta
  no Framework e no `docs/README.md`; redação dos prompts e gatilho da skill de
  documentação; `Seguranca.md` fora da estrutura nova de Threat Model; formatação e
   registros. Pirâmide validada estaticamente (1249 testes: 88,7%/9,0%/2,3%; escopo 451:
   99,8%/0,2%/0,0%; conforme). Nenhuma correção aplicada e nenhuma suíte executada.
- **2026-12-14 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Correções da 1ª Revisão da
   Construção executadas SEM commit (evidências e lista de trechos na seção 9.3). RC-01:
   validação antes do commit explícita no sub-passo 3 do 4.1 do Framework e na tabela
   4.3-4.5 da Construção do `devflow.md`. RC-05a: regra de alteração de especificação em
   bloco próprio no `eng-software.md`, com ressalva na frase de autonomia. RC-05b: item 11
   do `front.md` sem identidade visual. RC-05c: especialista entrega a apresentação pronta
   no retorno e o `devflow` apresenta ao humano (Framework 2.2 e seis pontos em
   `eng-software`, `dba`, `sec`, `front`, `qa`, com saídas). RC-04a/P10: sem arquivo
   provisório de documentação no passo 2.2 do Framework. RC-05d: gatilhos "esboço de
   diagrama" e "diagrama definitivo" na description de `documentation-and-adrs` (metadata
   `description_lang: en` divergente da description em PT-BR, pré-existente, registrada
   para decisão humana). RC-07a/c: reflow e linhas em branco no Framework e no
   `curador-produto.md`. P9: guard dividido por tipo de artefato em 7 arquivos (helpers em
   `tests/guards_md.py`; 35 itens preservados + 2 novos; largura da skill de segurança no
   lugar da do template de diretrizes). RC-02: caixas das Tasks 12 e 13 alinhadas ao
   estado real. SVG conferido e não alterado.    Testes: `-m unit` no escopo → 476 passaram,
   1 deselecionado, 0 falhas; `ruff` limpo; largura ≤ 120 nos Markdown alterados. Diffs de
   Framework, prompts e skill aguardam validação humana; seções 7.3/7.4 ficam para `sec`
   e `qa`.
- **2026-12-14 (`sec`, `zai-coding-plan/glm-5.3-flash`):** Correção RC-02 (Média) da 1ª Revisão da Construção na
  seção 7.3, alinhada ao estado real: item 1 do roteiro manual com os 8 prompts que recebem a regra de validação
  (P8); item 4 restrito a Framework, `docs/README.md` e corpo dos prompts, sem templates nem `AGENTS.md` do repo
  (P4 revogada); guard dividido por tipo de artefato (P9, helpers em `tests/guards_md.py`) no lugar do guard
  concentrado da Task 13; intro e fechamento dos achados atualizados; evidência do `sec` acrescentada à seção 9.3.
- **2026-12-14 (`qa`, `zai-coding-plan/glm-5.3-flash`):** Correção RC-02 (Média) da 1ª Revisão da Construção na
  seção 7.4, alinhada ao estado real: roteiro manual da fase Testes corrigido (item 2: 8 prompts alterados, sem
  `AGENTS.md` do repo nem "regra do repo e P4"; item 3: 6 prompts intocados, com `AGENTS.md` e template de
  Instruções por Agente incluídos nos intocados; item 4: quatro skills na sincronização dos harnesses; item 1:
  diffs pendentes de validação no working tree); pirâmide atualizada ao estado pós-construção (repositório 1249
  testes por AST: 88,7% unit, 9,0% integration, 2,3% agent_eval; escopo revisado 451; coleta no escopo: 476 itens
  `unit` + 1 `integration` deselecionado); casos do ciclo remapeados para a moradia da divisão P9
  (`test_validacao_especificacao_framework.py`, `test_validacao_especificacao_prompts.py`, skills e
  `test_mapa_produto.py`), com o ex-caso 8 do `AGENTS.md` removido pela revogação da P4 e regressão
  `tests/agents tests/skills tests/scaffold tests/test_agents_md.py -m unit`; atenção de evolução atualizada
  (RC-05c: verbo de entrega no retorno). Contagens conferidas por `pytest --collect-only` (sem executar suíte);
  evidência do `qa` acrescentada à seção 9.3; nenhum arquivo do produto alterado.
- **2026-12-14 (`curador-produto`, `zai-coding-plan/glm-5.3-flash`):** Correções da Revisão da Construção (sem
  commit): RC-04b/P10 adiciona ao `docs/README.md` o bullet do esboço do diagrama no Planejamento (formato do
  definitivo deste projeto, apresentado ao humano na conversa, copiado no Arquivo de Planejamento, sem arquivo
  provisório; fonte no Framework), na subseção Arquitetura (Diagrama Gerado); P11 amplia a Task 14 com o threat
  model ausente e grava o prompt completo pronto para copiar (14 links + threat model + aviso de validação
  humana antes de commit). Evidências e trechos na seção 9.3. Diff de `docs/README.md` aguarda validação humana
  antes do commit.
- **2026-12-14 (`devflow`, `glm-5.4`):** Registros da mediação da 1ª Revisão da Construção.
  P9: o humano respondeu "Organização interna dos testes é dos agentes."; o `devflow` decidiu dividir o guard por
  tipo de artefato. P10: reclassificada pelo `devflow` como detalhe de implementação da P2, com os dois trechos
  incluídos e validação pelo diff antes do commit; humano avisado. P11: humano respondeu "sim". Correção dos
  registros imprecisos (RC-07 b): depois da divisão, o guard do ciclo tem 36 itens `unit` do ciclo em 7 arquivos
  (prompts 18, Framework 6, documentation-and-adrs 3, security-and-hardening 2, spec-executavel 1,
  planning-and-task-breakdown 2, mapa do produto 4), mais os itens pré-existentes desses arquivos; os registros
  anteriores "24 testes" e as contagens 33, 31 e 34 nas evidências da Construção estavam imprecisos e valem como
  registro da rodada em que foram escritos. Convenção de commit (RC-07 d), sem reescrever o histórico: a partir do
  próximo commit, Framework com `docs(framework)` e template com `docs(templates)`, como no histórico anterior;
  `0cf98006` e `6c55bd6b` (`feat`) e `41fd1fca` (template dentro de `docs(skills)`) ficam como estão. Seção 6,
  linha "Diagramas (ADRs e C4)": a menção a Mermaid é redação anterior à P6; vale a P6 (formato definido na
  Especificação do Produto do projeto). Correção mecânica de formatação pelo `devflow`: `harness-conf/agents/qa.md`,
  item 3 da revisão de testabilidade, indentação de 5 para 4 espaços, igual às linhas vizinhas, sem mudança de
  conteúdo; `tests/agents/test_validacao_especificacao_prompts.py` com 18 passando depois da correção.
- **2026-12-14 (`devflow`, `glm-5.4`):** Validação humana dos diffs das correções da 1ª Revisão da Construção,
  apresentados em duas partes. Parte 1 ("ok"): ponto 1, ordem na Construção (Framework, sub-passo 3 do 4.1;
  `devflow.md`, tabela 4.3, 4.4 e 4.5); ponto 2, quem apresenta (Framework 2.2, com o trecho do esboço sem arquivo
  provisório; prompts `dba`, `sec`, `front`, `qa` e `eng-software`). Parte 2 ("sim"): ponto 3, `eng-software.md`
  (bloco próprio de alteração de especificação e ressalva de autonomia); ponto 4, `front.md` item 11 sem identidade
  visual; ponto 5, gatilhos na description de `documentation-and-adrs`; ponto 6, `docs/README.md` (esboço do
   diagrama no Planejamento). Com isso, todos os diffs de Framework, `docs/README.md`, prompts e skill do ciclo
   estão validados e podem ser commitados.
- **2026-12-14 (`devflow`, `glm-5.4`):** Commits das correções: `f63e8e5b` (`curador-produto`,
  `docs/README.md`), `7dad88fe`, `a4ad37ef`, `a46df4d6`, `73694d04` e `87656b81` (`eng-software` U12:
  Framework, sete prompts, skill de documentação, testes divididos e checkpoint do plano); sem push. O humano
  autorizou a 2ª rodada da Revisão da Construção ("sim") e foi avisado do custo de uma rodada a mais antes da
  fase de Testes.
- **2026-12-14 (`curador-produto`, `zai-coding-plan/glm-5.3-flash`):** Commit de `docs/README.md` (RC-04b/P10) após
  a validação humana do diff na conversa ("sim"): hash `f63e8e5bb2cff9a9bc33bab0cba918ac0d4799a0`, mensagem
  `docs(readme): registra o esboço do diagrama no planejamento`; stage exclusivo do arquivo (+4 linhas), sem push.
  Hash registrado também na seção 9.3. Plano segue sem commit; checkpoint do plano é do `eng-software`.

- **2026-12-14 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Commits do lote de correções
  da 1ª Revisão da Construção (U12), todos os diffs validados pelo humano em 2026-12-14; stage
  exclusivo por caminho, sem `git add -A`, sem push e sem `--no-verify`. Ordem e hashes:
  (a) `7dad88fe` `docs(framework): valida especificação antes do commit na construção` (Framework);
  (b) `a4ad37ef` `docs(agentes): especialista entrega a apresentação pronta e o commit vem depois
  da validação` (sete prompts: `curador-produto`, `dba`, `devflow`, `eng-software`, `front`,
  `qa`, `sec`); (c) `a46df4d6` `docs(skills): acrescenta gatilhos de diagrama na description da
  skill de documentação` (`documentation-and-adrs`); (d) `73694d04` `test(agentes): divide o
  guard de validação de especificação por tipo de artefato` (oito arquivos de teste). Antes dos
  commits: `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py
  -m unit -q` → **476 passaram, 1 deselecionado**, 0 falhas; `ruff check` limpo nos oito
  arquivos de teste; nenhuma linha nova acima de 120 colunas nos Markdown alterados. Obs.:
  um `index.lock` transitivo derrubou o primeiro commit do lote de testes; sem processo git
  ativo, refetch falhou e o commit foi reexecutado com o mesmo stage e o mesmo assunto.
  Commit seguinte do checkpoint deste plano: `chore(plano): checkpoint das correções da
  revisão da construção` (hash registrado no retorno ao `devflow`).
- **2026-12-15 (`rev`, `zai-coding-plan/glm-5.4`):** 2ª rodada da Revisão da Construção (U13), em
  instância independente e revisão estática sobre `20b56ebc..87656b81` e o ciclo
  `14683dce..87656b81`. Veredicto: Não bloqueado, 0 Bloqueantes, 0 Médias e 4 Baixas. Achados da
  1ª rodada: RC-01, RC-02, RC-03, RC-04 e RC-06 resolvidos; RC-05 e RC-07 parciais. Novos: N1
  resíduo do sujeito que apresenta (template L172 e três skills); N2 regressão de linha em
  branco no Framework (2.2 e 2.3; 4.2 e 4.3); N3 registros do plano desatualizados (seção 5,
  7.3, 7.4 e "Ordem e checkpoints"); N4 nove itens de largura redundantes com
  `test_line_width.py`. Correções pendentes com `eng-software` (N1, N2 e N4), `devflow` (N3,
  itens i e vi), `qa` (N3, itens ii, iii e v) e `sec` (N3, item iv). Diffs de Framework, skill
  e template voltam ao humano antes do commit. Relatório na seção 8 e evidências na 9.3;
  nenhuma pergunta ao humano; nenhum arquivo de produto alterado.
- **2026-12-15 (`devflow`, `zai-coding-plan/glm-5.4`, esforço `low`):** Roteamento dos achados
  da 2ª rodada, só Baixas: N1, N2 e N4 para o `eng-software` (U14, instância nova); N3, itens
  ii, iii e v para o `qa` (U15) e item iv para o `sec` (U16); itens i e vi da N3 corrigidos
  diretamente por serem registros do `devflow` (seção 5 e "Ordem e checkpoints", com a Task 11
  marcada como revertida). N4 decidida pelo `devflow` com base na P9 ("Organização interna dos
  testes é dos agentes."): remover os nove itens de largura redundantes com
  `test_line_width.py`. N1 e N2 são redação e formato dentro do escopo aprovado e não pedem
  decisão prévia; os diffs de Framework, skills e template voltam ao humano antes do commit
  (regra do ciclo). Id da U13 registrado na seção 4.
- **2026-12-15 (`devflow`, `zai-coding-plan/glm-5.4`, esforço `low`):** Correção mecânica de
  formatação no Framework, passo 2.4 (junção de duas linhas curtas na largura dos passos
  vizinhos), sem alteração de conteúdo: a sequência de tokens entre `HEAD` e o working tree é
  idêntica (também para o reflow dos passos 2.2 e 4.2 feito na U14); 40 testes `unit` dos guards
  do Framework passaram (`test_validacao_especificacao_framework.py`, `test_framework_anchors.py`
  e `test_workflow_consistency.py`). Entra na mesma validação humana do diff do Framework, antes
  do commit. Ids das instâncias U14, U15 e U16 registrados na seção 4.
- **2026-12-15 (`devflow`, `zai-coding-plan/glm-5.4`, esforço `low`):** O humano validou os
  cinco trechos de especificação do lote da 2ª rodada, resposta "ok": frase do esboço no
  template de README; ressalva de fluxo orquestrado nas skills de documentação, segurança e
  planejamento; Framework só com formatação. Commit do lote autorizado para o `eng-software`
  (U14, reutilizada). Pendente a pergunta ao humano sobre uma terceira rodada de revisão.
- **2026-12-15 (`devflow`, `zai-coding-plan/glm-5.4`, esforço `low`):** Lote da 2ª rodada
  commitado pelo `eng-software` (U14): `a63b64f6`, `6c39e26e`, `cdea1881`, `4c7ee40b` e
  `72dd75b8`; working tree limpo; sem push. O humano decidiu não fazer terceira rodada da
  Revisão da Construção (resposta "segue."), depois da recomendação do `devflow` de seguir para
  Testes (achados só Baixos, corrigidos, com os diffs de especificação validados). Etapa de
  revisão encerrada pela regra da segunda revisão em diante (somente Baixas). `Status`
  atualizado para `TESTES`.
- **2026-12-15 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Correções N1, N2 e N4 da 2ª rodada da
  Revisão da Construção (U14), sem commit. N1: resíduo do sujeito que apresenta corrigido em quatro documentos,
  com voz passiva no template (`doc-readme-template.md`, sem agente nomeado) e ressalva curta "fluxo orquestrado /
  sessão direta" nas três skills (`documentation-and-adrs`, `security-and-hardening` em inglês,
  `planning-and-task-breakdown`); quatro guards com literais atualizados e ressalva acrescentada
  (`test_documentation_and_adrs.py`, `test_planning_and_task_breakdown.py`, `test_security_and_hardening.py`,
  `test_mapa_produto.py`). N2: linhas em branco repostas antes dos passos 2.3 e 4.3 do Framework e reflow dos
  passos 2.2 e 4.2 nas larguras dos vizinhos; prova de igualdade com espaços normalizados contra `HEAD`
  (`87656b81`): 2.2 com 899 caracteres e 4.2 com 486, ambos idênticos. N4: dois testes de largura redundantes
  com `test_line_width.py` removidos (8 itens de prompts em `test_validacao_especificacao_prompts.py` e 1 item
  de template em `test_mapa_produto.py`, com import sem uso ajustado); itens do ciclo de 36 para 27. Verificação:
  `.venv/bin/pytest tests/agents tests/skills tests/scaffold tests/test_agents_md.py -m unit -q` → 467 passaram,
  1 deselecionado, 0 falhas; `ruff check` limpo nos cinco arquivos de teste; nenhuma linha nova acima de 120
  colunas nos Markdown alterados; `FluxoDetalhado.svg` intocado; caixas das Tasks 12 e 13 conferidas e sem
  contagem a ajustar (detalhe na evidência da 9.3). Evidências na seção 9.3; sem pergunta ao humano.
- **2026-12-15 (`qa`, `zai-coding-plan/glm-5.3-flash`):** Correção do achado N3 (itens ii,
  iii e v) da 2ª rodada da Revisão da Construção na seção 7.4, só registro. Item ii: roteiro
  manual 1 reescrito (os diffs de especificação do ciclo são validados pelo humano antes do
  commit, com registros na seção 10; na execução, conferir com `git status` e `git diff` que
  não há diff de especificação sem commit e sem validação; se houver, devolver ao `devflow`).
  Item iii: roteiro manual 6 cobre os dois pontos da P11 (14 links quebrados de
  `docs/specs/Seguranca.md` e threat model ausente do arquivo) com remissão aos critérios da
  Task 14 (seção 7.1). Item v: pirâmide recontada por AST e `pytest --collect-only` (sem
  executar suíte): repositório 1253 (1112 `unit` 88,7%, 112 `integration` 8,9%,
  29 `agent_eval` 2,3%), escopo 455 (454 `unit` 99,8%, 1 `integration` 0,2%) e 468 itens
  coletados no escopo (467 `unit` + 1 `integration`), coerente com a execução do `eng-software`
  (467 passaram, 1 deselecionado); contagens por arquivo do guard atualizadas (prompts 18 → 10
   e template 19 → 18; 27 itens do ciclo) e menções aos dois testes de largura removidos na N4
   ajustadas. Nenhuma suíte executada; sem pergunta ao humano. Evidências na seção 9.3.
- **2026-12-15 (`sec`, `zai-coding-plan/glm-5.3-flash`):** Correção do achado N3, item iv, da
  2ª rodada da Revisão da Construção na seção 7.3, só registro. Item 6 do roteiro manual
  reescrito ao estado real: `documentation-and-adrs` e `security-and-hardening` possuem
  `UPSTREAM.md`; para a skill de segurança, o roteiro confere o que o arquivo declara
  (corpo do `SKILL.md` sincronizado só na criação inicial, `references/security-checklist.md`
  sincronizado, `SKILL.md` adaptado fora do sync, `description_lang: en`, sem campo de
  congelação) e que o sync nunca sobrescreve o `SKILL.md` local (regra do repo); para a
  skill de documentação, a divergência `description_lang: en` contra description em PT-BR
  segue como conferir e reportar, sem corrigir (decisão humana na Finalização). Divergência
  análoga encontrada na skill de segurança e registrada na seção 5 para decisão do humano
  na Finalização (description em PT-BR desde antes do ciclo; conferido em `14683dce` e
  `f01cc343`). Nenhuma suíte executada; nenhum arquivo de produto alterado. Evidências na
  seção 9.3.
- **2026-12-15 (`eng-software`, `zai-coding-plan/glm-5.3-flash`):** Commits do lote de correções N1, N2 e N4 da
  2ª Revisão da Construção (U14), com os diffs de Framework, skills e template validados pelo humano na conversa
  ("ok"); stage exclusivo por caminho, sem `git add -A`, sem push e sem `--no-verify`. Ordem e hashes:
  (a) `a63b64f6` `docs(framework): repõe a separação entre passos vizinhos` (Framework, incluindo a correção
  mecânica do passo 2.4 do `devflow`); (b) `6c39e26e` `docs(skills): ressalva de fluxo orquestrado em quem
  apresenta ao humano` (três skills); (c) `cdea1881` `docs(templates): esboço do diagrama em voz passiva no
  template de README`; (d) `4c7ee40b` `test(agentes): remove itens de largura redundantes e atualiza guards da
  ressalva` (cinco arquivos de teste). Antes dos commits: suíte do escopo `-m unit` → 467 passaram,
  1 deselecionado, 0 falhas; `ruff check` limpo. Obs.: `index.lock` transitivo derrubou três `git add`
  intermediários; sem processo git ativo, o lock sumiu sozinho e cada passo foi reexecutado com o mesmo stage e
  o mesmo assunto, sem `--amend`. Commit seguinte do checkpoint deste plano.
- **2026-12-15 (`qa`, `zai-coding-plan/glm-5.3-flash`):** Execução final da fase TESTES (passo 6.1, U17)
  sobre o conjunto acumulado `14683dce..e58b02be`. Agregador `testes-produto` (`python3 testes-produto`,
  342 s, exit 0): consolidado `pass`; suíte `backend` sem findings e suíte `seguranca` com 3 findings de
  melhoria do bandit (não bloqueantes, pré-existentes e fora do diff do ciclo, para `sec` via `devflow`);
  o contrato do agregador emite só `{status, findings}`, sem contagens por ferramenta (registrado na 9.4).
  Suíte meta `testes-produto/tests/` não executada: nenhum script de `testes-produto/` mudou no ciclo. Roteiro
  manual da seção 7.4 conforme nos 6 itens: working tree limpo sem diff de especificação pendente; intocados
  preservados no diff do ciclo; bootstrap exit 0 com as 4 skills idênticas nos destinos OpenCode e Copilot
  (`referencias/skills`) e `~/.copilot/AGENTS.md` idêntico à base; nenhuma linha Markdown nova acima de 120
   colunas; critérios e prompt da Task 14 cobrem os dois pontos da P11, com entrega na Finalização. Sem falha
   bloqueante; sem pergunta ao humano. Evidências na nova seção 9.4.
- **2026-12-15 (`sec`, `zai-coding-plan/glm-5.3-flash`):** Execução do roteiro manual da seção 7.3 na fase
  Testes (passo 6.2, U18) sobre o estado `e58b02be`, sem suíte automatizada (agregador já executado pelo
  `qa`; passo é só o roteiro). Conforme nos 6 itens: `permission:` e regras invioláveis intactas nos 8 prompts
  (5 remoções, todas com substituição aprovada, RC-01 e RC-05); sem caminho proibido nem conceito proibido nas
  linhas acrescentadas (7 prompts fora de `devflow.md`, template, skills, Framework e `docs/README.md`); sem
  segredo ou URL nova; regra de validação humana presente no Framework (2.2, 4.1/4.2), no `docs/README.md` e
  nos 8 prompts, com os 7 guards da P9 e helpers presentes; nenhuma linha Markdown nova acima de 120 colunas
  (única linha longa nova é o `<desc>` do SVG, XML fora da regra); `UPSTREAM.md` das duas skills consistentes,
  edições do ciclo nos `SKILL.md` locais e divergências `description_lang: en` reportadas sem corrigir
  (seção 5). Os 3 findings de melhoria do bandit do agregador avaliados: fora do diff do ciclo (última
  alteração `bc165733`, 2026-12-07), severidade baixa (B310 urlopen com endpoint do operador e timeout; B603
  subprocess com lista, `shell=False`, ambiente saneado e timeout), os 3 classificados "somente registrar",
   0 ações neste ciclo. 0 bloqueantes; sem pergunta ao humano. Evidências na seção 9.4.
- **2026-12-15 (`curador-produto`, `zai-coding-plan/glm-5.3-flash`):** Validação da evidência do agregador
  `testes-produto` na fase Testes (passo 6.3, U19), sem reexecutar o agregador (reexecução é do `devflow`).
  Veredicto: evidência VÁLIDA. Completude contra a especificação confirmada (as duas especialidades, interface
  `{status, findings}`, comando, exit 0, duração e findings registrados); consolidado `pass` com 3 findings de
  melhoria do bandit coerente com a regra de bloqueância da spec (só high/critical bloqueia), sem contradição
  entre `qa`, `sec` e spec; roteiros manuais das seções 7.3 e 7.4 executados item a item com resultado explícito;
  suíte meta justificada (`git diff --stat` sem saída em `testes-produto/` no ciclo); 13 links de `docs/README.md`
  íntegros e a spec de testes sem links (os 14 quebrados de `Seguranca.md` são conhecidos e fora do escopo,
  Task 14). Lacuna já conhecida registrada sem reprovação: a spec não define orçamento de tempo (evolução da spec
  fica para decisão humana em ciclo futuro). Evidências na seção 9.4.
- **2026-12-15 (`devflow`, `zai-coding-plan/glm-5.4`, esforço `low`):** Fase Testes concluída
  sem falha: agregador `testes-produto` consolidado `pass` (U17), roteiro manual de segurança
  conforme (U18) e evidência validada pelo `curador-produto` (U19). Os 3 findings de melhoria
  do bandit ficam registrados para manutenção futura, sem ação neste ciclo. `Status` atualizado
  para `FINALIZAÇÃO`. Próximo passo: revisão de especificações, links e artefatos obrigatórios
  pelo `curador-produto` (U20), depois a pergunta "Autorizar finalização?" ao humano, com a
  entrega do prompt da Task 14.
