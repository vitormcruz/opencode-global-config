# Ajuste do repo ao framework novo (bundle master-nova)

Encerrado em 2026-10-26.

## Resumo

Integração da bundle `master-nova` (merge --no-ff, `1a2e861f`) e ajuste do
repositório ao framework novo em 11 tasks: âncoras internas do framework;
pasta de planos `plan/`; subseções de Instruções por Agente no `AGENTS.md`;
re-revisão por severidade no devflow; regra de testes pontuais na Construção
do framework, em contraste com a suíte completa na execução final; execução
final única com gate de 2 falhas; política de testes na spec local; remoção
do eco da política antiga em qa, eng-software, curador-produto e devflow;
elemento Registro de Alterações na Especificação do Produto (índice de
documentos sem Regras de Produto); registro na finalização; papel novo do
devflow (roteador com `bash` e pesquisa web).

## Participantes

- humano: decisões e aprovações (escopo, seções da spec, correção do índice,
  finalização)
- devflow: orquestração do ciclo
- eng-software: implementação e commits
- qa: plano e execução de testes
- rev: revisões do plano e da construção
- curador-produto: curadoria da spec e da evidência

## Especificações e artefatos tocados

`docs/README.md`, `docs/testes-por-especialidade.md`,
`docs/framework-desenvolvimento-agentico.md`, `AGENTS.md`,
`harness-conf/agents/` (devflow, qa, eng-software, curador-produto),
`harness-conf/agents/default-artifacts/doc-readme-template.md`,
`src/opencode_config/cli/scaffold_mapa.py`, `docs/changes/README.md`,
`tests/` (testes de conteúdo atualizados e
`tests/docs/test_registro_alteracoes.py` novo).

## Evidência final

Execução única do agregador `testes-produto`: `"status":"pass"`, 0 findings,
cobertura 86%. Duas revisões da construção (a 2ª aprovada sem ressalvas);
validação da evidência pelo curador-produto e revisão de finalização OK.
