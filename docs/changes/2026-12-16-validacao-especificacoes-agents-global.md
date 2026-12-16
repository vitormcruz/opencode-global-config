# Validação de especificações com o humano

Encerrado em 2026-12-16.

## Resumo

Ciclo de documentação, regras e prompts, sem mudança em código de produção.
O Framework (`docs/specs/framework-desenvolvimento-agentico.md`, passos 2.2
e 4.2) passa a exigir que toda especificação produzida ou alterada seja sempre
apresentada ao humano para validação, sem bastar a revisão interna do agente.
A regra vale pela capacidade do agente (produzir ou alterar especificação) e
entrou no corpo de oito prompts em `harness-conf/agents/`. No Planejamento, o
especialista entrega a apresentação pronta (texto ou esboço) e o `devflow` a
apresenta ao humano; o ciclo só transita depois da validação. Na Construção,
o especialista avisa o `devflow`, que apresenta a alteração ao humano antes
de prosseguir e antes do commit.

Diagramas: quando o item envolver diagrama, o especialista entrega um esboço
curto na conversa, também copiado no Arquivo de Planejamento, sem criar
arquivo provisório de documentação; o diagrama definitivo é gerado na
Construção; mudança de alto nível que altere o diagrama acordado exige nova
validação humana. Framework e prompts não fixam formato: o formato vem da
Especificação do Produto de cada projeto (Mermaid e C4 em `docs/README.md` e
no template).

Escrita das especificações: um conceito por item, frase curta, glossário fixo
sem sinônimos, critério verificável e identificador estável (EARS só como
referência opcional); RNF com medida quantitativa objetiva em frase curta.
Threat model: as quatro perguntas de Shostack como guia e a tabela STRIDE de
colunas fixas, no template da Especificação do Produto e na skill de
segurança; `docs/README.md` ganhou o elemento Threat Model e Requisitos de
Segurança (responsável `sec`). A skill de planejamento passa a declarar que o
arquivo de planejamento é artefato do agente, que o humano não lê o plano e
que o agente mostra o texto ou o diagrama na conversa. Os testes de conteúdo
que guardam essas regras foram divididos por tipo de artefato, com o helper
`tests/guards_md.py`.

O `AGENTS.md` global fica como estava. O `AGENTS.md` deste repositório e o
template de Instruções por Agente não foram alterados.

## Decisões do humano

Uma linha por decisão. A P9 foi delegada pelo humano; a P10 foi classificada pelo agente
como detalhe da P2, com o humano informado. As demais são do humano, tomadas entre
2026-12-13 e 2026-12-16.

- P1: o `AGENTS.md` global fica como está; nenhum bloco migra para skill.
- P2: o esboço do diagrama é um esboço curto mostrado na conversa e copiado no
  arquivo de planejamento, sem arquivo provisório em `docs/`; o diagrama
  definitivo é gerado na Construção; mudança de alto nível que altere o
  diagrama acordado pede validação humana. O formato fica na P6.
- P3: `humanizer-br` não é aplicado a especificações; o estilo humanizado e
  sintético entra por orientação textual nas regras de documentação e nas
  skills.
- P4: decidida e depois revogada. A regra de validação não entra nas
  Instruções por Agente do `AGENTS.md` do repositório nem no template de
  projetos novos; fica no Framework e no corpo dos agentes.
- P5: toda especificação produzida ou alterada é sempre apresentada ao humano,
  sem bastar revisão interna do agente; threat model e requisitos de
  segurança entram na tabela de Elementos de Especificação do `docs/README.md`.
- P6: Framework e prompts não fixam Mermaid nem C4; o formato do diagrama vem
  da Especificação do Produto de cada projeto.
- P7: disciplina de escrita (um conceito por item, frase curta, glossário
  fixo, critério verificável e identificador estável; EARS opcional); RNF com
  medida quantitativa objetiva em frase curta; threat model com as quatro
  perguntas de Shostack e a tabela STRIDE de colunas fixas; fora do escopo:
  lint automatizado de requisitos e reescrita retroativa de especificações.
- P8: a regra de validação vale pela capacidade do agente e foi estendida a
  `front`, `qa` e `curador-produto` (oito prompts no total).
- P9 (delegada ao agente): os testes de conteúdo são divididos por tipo de
  artefato.
- P10 (decisão do agente, detalhe da P2): "sem criar arquivo provisório de
  documentação" e o esboço entram no Framework e no `docs/README.md`.
- P11: a ausência de threat model em `docs/specs/Seguranca.md` entra no prompt
  entregue para corrigir esse arquivo em outra sessão.
- P12: a correção do idioma declarado nos 12 `UPSTREAM.md` das skills
  addyosmani fica para um ciclo à parte.

## Participantes

- humano (vitor medina): decisões e aprovações (escopo do ciclo, decisões P1 a
  P12, validação dos diffs de especificação antes de cada commit, autorização
  da finalização e do push)
- devflow: orquestração do ciclo e mediação das decisões (glm-5.4)
- eng-software: plano, construção, correções das revisões e commits
  (glm-5.3-flash)
- sec: análise de segurança e roteiro manual (glm-5.3-flash)
- qa: plano de testes e execução do agregador de testes (glm-5.3-flash)
- rev: revisões do plano e da construção (glm-5.4)
- curador-produto: verificação inicial das Diretrizes, edição de
  `docs/README.md`, validação da evidência e revisão de finalização (glm-5.4
  na verificação; glm-5.3-flash nas demais)
- revisor-comunicacao: revisão da mensagem de autorização enviada ao humano

## Especificações e artefatos tocados

`docs/README.md`, `docs/specs/framework-desenvolvimento-agentico.md`,
`docs/specs/svgImage/FluxoDetalhado.svg`, `harness-conf/templates/doc-readme-template.md`,
`harness-conf/agents/` (`curador-produto`, `dba`, `devflow`, `eng-software`,
`front`, `qa`, `rev`, `sec`), `harness-conf/skills/` (`documentation-and-adrs`,
`planning-and-task-breakdown`, `security-and-hardening`, `spec-executavel`) e
`tests/` (testes de conteúdo divididos por tipo de artefato: novos
`tests/agents/test_validacao_especificacao_framework.py`,
`tests/agents/test_validacao_especificacao_prompts.py`,
`tests/skills/test_documentation_and_adrs.py`,
`tests/skills/test_security_and_hardening.py` e `tests/guards_md.py`;
atualizados `tests/scaffold/test_mapa_produto.py`,
`tests/skills/test_planning_and_task_breakdown.py` e
`tests/skills/test_spec_executavel.py`). Commits de referência, do mais
antigo ao mais novo: construção `fe3a5db8`, `41fd1fca`, `0cf98006` e
`6c55bd6b`; correções da primeira revisão da construção `f63e8e5b`,
`7dad88fe`, `a4ad37ef`, `a46df4d6` e `73694d04`; correções da segunda
revisão `a63b64f6`, `6c39e26e`, `cdea1881` e `4c7ee40b`. Intervalo completo:
`14683dce..979f1b7e`, 18 commits, incluindo os checkpoints do arquivo de
planejamento (o último é `979f1b7e`).

## Pendências entregues fora do ciclo

- `docs/specs/Seguranca.md`: 14 links quebrados (o rótulo `[origem-sec]`
  aponta para o plano removido `plan/otimizacao-custo-contexto.md`) e sem
  threat model (faltam as quatro perguntas de Shostack e a tabela STRIDE). Um
  prompt pronto para corrigir os dois pontos em outra sessão foi entregue ao
  humano na conversa. Recuperação do texto: seção "Task 14" de
  `git show 979f1b7e:plan/validacao-especificacoes-e-agents-global.md`.
- Orçamento de tempo ausente da especificação de testes
  (`docs/specs/testes/testes-validacao-produto.md`); orçamento é apenas tempo
  de aviso, não timeout.
- Idioma declarado nos metadados das skills importadas (P12): 12 arquivos
  `UPSTREAM.md` declaram `description_lang: en` com a description em PT-BR
  (`accessibility-audit`, `api-and-interface-design`, `code-review-and-quality`,
  `code-simplification`, `debugging-and-error-recovery`,
  `frontend-ui-engineering`, `git-workflow-and-versioning`,
  `performance-optimization`, `spec-driven-development`,
  `test-driven-development`, `documentation-and-adrs` e
  `security-and-hardening`).
- Três findings de melhoria do bandit, anteriores ao ciclo (último commit que
  os tocou: `bc165733`) e classificados "somente registrar": B310 em
  `scripts/revisao-jev.py:181`; B603 em
  `src/opencode_config/cli/iniciar_diretrizes.py:155` e `:159`.

## Evidência final

Execução final do agregador `testes-produto`: `"status":"pass"`, exit 0,
342 s. Suíte `backend` sem findings; suíte `seguranca` com os três findings de
melhoria do bandit listados acima. Suíte meta de `testes-produto/tests/` não
executada, porque nenhum script de `testes-produto/` mudou no ciclo.
Regressão do escopo com `pytest -m unit`: 467 passed, 1 deselecionado.
Roteiros manuais de teste e de segurança executados item a item. Revisão do
plano em duas rodadas (a primeira bloqueou; a segunda saiu sem bloqueantes e
com 2 achados médios) e revisão da construção em duas rodadas (a primeira sem
bloqueantes, com 2 achados médios e 5 baixos; a segunda sem bloqueantes e sem
achados médios, com 4 baixos), com correções validadas pelo humano e sem
terceira rodada por decisão humana. Evidência validada pelo curador-produto;
revisão de finalização OK.
