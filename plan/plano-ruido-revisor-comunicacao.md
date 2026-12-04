# Plano: ruído do revisor de comunicação

## Visão geral

Investigação concluída em
`plan/plano-revisao-comunicacao-planejamento-agentes.md` (bloco
"Investigação do ruído do revisor Jev"): o revisor de comunicação nunca
aprova (48 chamadas, zero aprovações, quase sempre pela pergunta de
volume), o protocolo não limita a uma chamada por mensagem nem proíbe
narrar o processo, e a regra da confiança gera "confiança alta" em toda
recomendação. Este plano corrige as três causas em arquivos do repo
(rubrica, protocolo, regras globais e subagente de fallback), com
testes. A investigação e os números estão no plano anterior; este
arquivo registra apenas as decisões e as tasks da correção.

## Decisões de arquitetura

- D1 (aprovada pelo humano em m0065, 2026-12-04): remover a regra que
  pede nível de confiança em recomendações. Alcance: a linha
  "Ao recomendar ou julgar, expresse a força da confiança em uma frase;
  explicação longa não sustenta recomendação fraca" em
  `harness-conf/AGENTS.base.md`; a pergunta `confianca_explicita` da
  rubrica `scripts/revisao-jev-rubrica.json`; e a cobrança de "força
  real da confiança" em `harness-conf/agents/revisor-comunicacao.md`.
  Fora do alcance: "parar com confiança suficiente" nas skills de
  pesquisa web (critério de parada da pesquisa, é outra coisa) e
  "perda de confiança no contexto" no Framework (significa
  confiabilidade).

- D2 (aprovada pelo humano em m1070, 2026-12-04): a pergunta de volume
  (`volume_adequado`) da rubrica deixa de reprovar e passa a aviso. Ela
  continua sendo feita e registrada; o veredito passa a ignorá-la. As
  regras globais de concisão continuam valendo para o agente.
  **Reaberta em m1074:** o humano contrapôs um limiar em três faixas
  (piso reprova, meio avisa, 0,7 aprova) para todas as perguntas, mais
  limite de 3 chamadas do revisor por mensagem. A simulação no log
  (50 chamadas, 0 aprovações na regra atual) mostrou que nenhum piso
  entre 0,10 e 0,50 aprova alguma mensagem, porque em média só 2 de 7
  perguntas ficam em 0,7 ou mais. D2 fica suspensa até a definição da
  regra de volume.
- D3 (aprovada pelo humano em m1090, 2026-12-04): manter como estão as
  perguntas `sem_identificador_interno`, `arquivo_interno_declarado`,
  `sem_pressuposicao` e `uma_decisao_por_mensagem`.

## Lista de tasks

_Pendente: preencher após a resolução das decisões abertas._

## Riscos e mitigações

_Pendente._

## Questões abertas

- Q2: o protocolo deve limitar a uma chamada do revisor por mensagem,
  enviar após a correção sem revalidar e omitir o processo de revisão?
