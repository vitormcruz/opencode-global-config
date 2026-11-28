# Prompt de retomada — revisão de comunicação e experimento do revisor

Data do salvamento: 2026-11-28. Motivo: trocar de sessão ou formatar a
máquina. Cole este prompt na primeira sessão do repo
`opencode-global-config`.

## Formato das respostas e diagnóstico do raciocínio em texto

- Fale com o humano só na resposta final, curta e por partes; não
  despeje análise antes de chamar ferramentas.
- Diagnóstico de 2026-11-28: com GLM-5.4 e contexto acima de ~170 mil
  tokens, o raciocínio do modelo chega como texto visível (evidência e
  fontes no plano). Compactar com o comando nativo quando o contexto
  passar de 100 mil resolve; a compressão por intervalo do plugin não
  derrubou o contexto.

## Contexto

Branch `master-nova`. Duas frentes:

1. **Revisão das regras de comunicação e planejamento**: CONCLUÍDA.
   Rodadas 1-6, ajuste 1 e ajuste 2 aplicados, revisados e
   sincronizados na instalação oficial. Commits-chave: `c4e90cd`,
   `0e07247`, `34d6b83`, `f9c61d6`, `198f05a`, `7cc8822`, `76b4c84`.
2. **Revisor de pré-envio de comunicação**: ADOTADO como permanente
   (pacote de integração no commit `c070296`, revisado sem ressalvas,
   instalação sincronizada). Estado atual:
   - `harness-conf/agents/revisor-comunicacao.md`: sem modelo fixo
     (herda o modelo de quem convoca); somente leitura; checklist com
     régua de volume, presunção de conhecimento e contexto que decai.
   - Gatilho no `AGENTS.base.md` (subseção "Revisor de pré-envio", vale
     para todo agente que conversa com o humano) e detalhe na skill
     `question-orchestration`.
   - Wrappers de teste A/B removidos.
   - Regras novas no `AGENTS.base.md`: presunção de conhecimento,
     memória que decai, ferramenta de pergunta rara.

**Fonte de verdade**: `plan/plano-revisao-comunicacao-planejamento-agentes.md`.
Leia da seção "Experimento do revisor de comunicação" em diante.

## Pendência em aberto: acelerar o revisor

Pesquisa registrada no plano (seção "Pesquisa: acelerar o revisor com
modelo juiz e score"). O humano propôs modelo juiz menor, várias
chamadas por aspecto e percentual com corte em 70-80%. Conclusão da
pesquisa apresentada a ele: decompor por critério em perguntas binárias
está certo; várias chamadas não aceleram (uma chamada com tudo
equivale, CheckEval); percentual com corte não serve (textão passa com
70%; nota de modelo pequeno é instável). Proposta feita, aguardando
decisão do humano: revisor em duas camadas (script determinístico para
o mensurável: tamanho, número de perguntas, identificador interno;
uma chamada com perguntas sim/não para o subjetivo; qualquer "não" em
critério crítico reprova). Ele pediu o detalhe uma parte por vez.

Outras pendências: próximas estratégias de comunicação a partir do
feedback do humano (sessão "Configuración de repositorio" como
evidência, transcript em `~/.local/share/opencode/opencode.db`);
padronizar negrito da checklist do revisor (cosmético).

## Git

- Local 1 commit à frente do remoto no momento do salvamento (commit
  da pesquisa); conferir `git log origin/master-nova..HEAD`.
- Push só com confirmação explícita do humano; a branch é compartilhada
  com uma sessão paralela (conferir `git status` antes de commitar).

## Regras desta linha de trabalho

- Perguntas ao humano: uma por rodada em texto livre; até 4
  independentes autocontidas podem agrupar.
- Apresentações por partes; conferência final resumida antes de
  aprovação.
- Commits Conventional em PT-BR.
- Suíte: `.venv/bin/pytest -m all`. Ambiente em 2026-10-24: 1139
  passed, 1 skipped, 31 deselected, 6 failed pré-existentes de
  dependências externas (playwright/chromium, docling, crwl); se as
  falhas mudarem, provar com stash antes de atribuir regressão.
- Modelos registrados: executor `zai-coding-plan/glm-5.3-flash`;
  revisor `opencode/glm-5.3`.

## Pós-formatação da máquina

1. Rodar o bootstrap: `bash ./scripts/bootstrap_repo/configurar-repo.sh
   --yes` (recria links e o AGENTS.md global a partir do repo).
2. Backups antigos em `/tmp/opencode/` e o ambiente de conferências se
   perdem: irrelevante, o repo é a fonte de verdade.
