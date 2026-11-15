# Escopos em Aberto

Propostas registradas com decisão humana de abertura de escopo pendente.

## Roteiros de teste destrutivos classificados no plano de testes

- **Status**: proposta (aguardando decisão de abrir escopo próprio).
- **Registrado por**: decisão humana de vitor medina em 2026-11-07, ao encerrar a
  fase de testes do ciclo do ai-memory em Docker rootless com proxy sidecar
  (plan/2026-11-04-ai-memory-rootless-sidecar.md).
- **Problema**: roteiros manuais de teste rodam contra o serviço real da
  máquina. O roteiro de desmonte e recriação do provisionamento precisa derrubar
  o serviço por alguns minutos, mas nada no plano de testes sinalizava isso
  antes da execução: nem classificação de destrutivo, nem tempo estimado fora
  do ar, nem janela autorizada. Neste ciclo, isso gerou execução sem
  autorização explícita e downtime não planejado de cerca de 4 minutos.
- **Proposta**: o formato dos planos de teste passa a classificar cada roteiro
  manual desde a aprovação do plano: se derruba serviço (sim ou não), downtime
  estimado, dados preservados ou sacrificados, e janela autorizada na própria
  aprovação do plano. Roteiros destrutivos só rodam com janela previamente
  autorizada, sem dependência de confirmação em plena execução.
- **Opcional de fundo**: automatizar o caminho de desmonte e recriação em
  ambiente efêmero (container descartável), reduzindo os casos que exigem o
  serviço real de pé.
- **Escopo sugerido**: alteração de template e framework de documentação do
  repo, com testes próprios conforme as regras do repo.
