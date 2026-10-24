# Prompt de retomada — revisão de comunicação e experimento do revisor

Data do salvamento: 2026-10-24. Motivo: formatação da máquina.
Cole este prompt na primeira sessão do repo `opencode-global-config`
após a formatação.

## Contexto

Branch `master-nova`. Duas frentes de trabalho:

1. **Revisão das regras de comunicação e planejamento**: CONCLUÍDA.
   Rodadas 1-6 + rodada de ajuste 1 aplicadas, revisadas
   independentemente e sincronizadas na instalação oficial
   (commits-chave: `c4e90cd`, `0e07247`, `34d6b83`, `f9c61d6`,
   `198f05a`, `7cc8822`).
2. **Experimento do subagente revisor de pré-envio**: EM ANDAMENTO.
   Criados e revisados: agente `revisor-comunicacao` (commits
   `ba6c753` + `96f3793`) e os wrappers de teste A/B
   `smart-planner-rev-flash` e `smart-planner-rev-glm53` (commit
   `83f58d3`), ambos com principal `zai-coding-plan/glm-5.3`,
   diferindo só no modelo passado ao revisor no spawn.

**Fonte de verdade**: `plan/plano-revisao-comunicacao-planejamento-agentes.md`.
Tudo está registrado lá: decisões do humano, commits, especificações
pendentes e resultados de revisão. Leia a seção "Experimento do
revisor de comunicação" em diante.

## Estado no momento do salvamento

- Rodada de ajuste 2 ESPECIFICADA no plano (seção "Especificação da
  rodada de ajuste 2 (aprovada m0285)") mas NÃO APLICADA: o executor
  foi interrompido duas vezes por travamento da máquina; worktree
  estava limpa; nada foi editado.
- Ajuste 2 muda 2 arquivos com texto literal já especificado no
  plano: `harness-conf/agents/revisor-comunicacao.md` (seção "Regras
  completas" + item de Volume no checklist + exemplo mínimo) e
  `harness-conf/AGENTS.base.md` (subseção "Ferramenta de pergunta"
  após Concisão).
- Feedback parcial do teste (registrado no plano, m0283): a
  comunicação melhorou com as mudanças no AGENTS.md; o revisor foi
  acionado mas aprovou rascunho monolítico de um único tópico —
  motivação do ajuste 2.

## Próximos passos, na ordem

1. Aplicar a rodada de ajuste 2 conforme a especificação (executor
   `eng-software`, modelo `zai-coding-plan/glm-5.3-flash`; briefing
   com texto literal do plano, suíte, commit só com os 2 arquivos).
2. Revisão independente (subagente `rev`, modelo `opencode/glm-5.3`).
3. Sincronizar a instalação oficial: `bash
   ./scripts/bootstrap_repo/configurar-repo.sh --yes` (backup
   incremental de `~/.config/opencode/AGENTS.md` antes; o AGENTS.md
   global regenera com a subseção nova).
4. Push após os checkpoints (o humano autoriza push quando pede).
5. Continuar o teste A/B: o humano roda duas sessões com tema real
   (sugestão dada: comparação da carteira com índice da bolsa no repo
   investimentos), uma com cada wrapper, sem instrução de abertura.
   Pergunta pendente ao humano: qual wrapper foi usado nas sessões
   já realizadas (flash ou glm-5.3 no revisor).
6. Após as sessões: leitura dos transcripts (sqlite read-only em
   `~/.local/share/opencode/opencode.db`), contagem de violações,
   comparação com a sessão de investimentos (baseline) e decisão
   final do humano: manter (com qual modelo), ajustar ou descartar.
   Se descartar: remover revisor, wrappers e gatilho da skill. Se
   manter: padronizar formato do checklist (item Volume sem negrito,
   ver registro no plano) e fixar o modelo do revisor.

## Regras desta linha de trabalho

- Perguntas ao humano: uma por rodada em texto livre (tool de
  pergunta é rara); até 4 independentes autocontidas podem agrupar.
- Apresentações por partes; conferência final resumida antes de
  aprovação.
- Commits Conventional em PT-BR; nunca incluir alterações alheias da
  worktree (conferir `git status` antes de commitar).
- Suíte: `.venv/bin/pytest -m all`; baseline Linux/WSL: 1033 passed,
  1 skipped, 31 deselected; `test_spawn_dinamico_com_modelos
  _distintos_via_task` é flaky de rede (re-rodar isolado antes de
  concluir regressão).
- Modelos registrados: executor `zai-coding-plan/glm-5.3-flash`;
  revisor `opencode/glm-5.3`.

## Pós-formatação da máquina

1. Rodar o bootstrap do repo: `bash ./scripts/bootstrap_repo/
   configurar-repo.sh --yes` (recria links/config global; o AGENTS.md
   global regenera do `AGENTS.base.md` do repo).
2. Backups de instalação antigos viviam em `/tmp/opencode/` e se
   perdem na formatação: irrelevante, o repo é a fonte de verdade.
3. O ambiente de conferências isolado (`/tmp/opencode/
   conf-validacao/`) também se perde: os relatórios conclusivos
   estão transcritos no plano; se precisar recriar, o mecanismo está
   descrito nas seções de conferência do plano.
