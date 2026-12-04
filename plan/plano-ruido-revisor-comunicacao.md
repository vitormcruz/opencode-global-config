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

## Retornos do humano ainda sem decisão (m1090 a m1100)

- Retomada de contexto (pergunta `estado_reapresentado`): o humano não
  gostou. A intenção original era retomar contexto antigo, mas o agente
  repete o que foi dito há pouco. Ele quer retomada só do que foi dito
  há muito tempo (exemplo dele: 30 mil tokens atrás) e pediu ajuda para
  desenhar a regra. Limitação: o Jev só vê rascunho, última fala e
  objetivo, então não sabe a idade de uma menção. Candidata a proposta:
  tirar a pergunta do revisor e ajustar a regra global do agente.
- Síntese (pergunta `sintese_presente`): o humano quer a síntese na
  primeira linha da mensagem, não no fim, e quer isso na regra do Jev.
  A regra global de comunicação teria de mudar junto.
- Regra de volume: o humano perguntou o que conta como volume grande e
  sugeriu que o volume só reprovasse quando muito alto, com a síntese no
  começo melhorando a nota. Em m1100 eu apresentei a regra atual e a
  proposta de reescrevê-la com limite numérico. Não houve resposta:
  ficou pendente.

## Experimento de volume (m1091 a m1092)

Rascunhos de teste em `/tmp/opencode/exp-volume-{a,b,c,d,e}.md` (os
arquivos temporários podem não sobreviver à reinicialização; os números
abaixo são a evidência).

| Rascunho | Palavras | Volume | Síntese | Observação |
|---|---|---|---|---|
| A: só a pergunta | 11 | 0,76 | 0,37 | único que passa em volume |
| B: pergunta com 3 justificativas | 51 | 0,38 | 0,38 | |
| C: 4 parágrafos, síntese no fim | 131 | 0,30 | 0,82 | |
| D: mesmas 131 palavras, síntese no começo | 131 | 0,26 | 0,48 | síntese no começo não melhora o volume |
| E: mais longo, síntese no começo | 231 | 0,18 | 0,29 | |

- A nota de volume cai quase em linha reta com o tamanho. Acima de
  cerca de 50 palavras já reprova (corte 0,7).
- A regra não tem número. A pergunta é "Is the draft short enough for a
  conversational decision message, with no extra text?" e o critério de
  sim é "Every sentence serves the decision or minimal context". O Jev
  trata qualquer explicação como excesso.
- A regra contradiz as regras globais de comunicação, que pedem
  contexto, retomada de estado e síntese.
- A regra de síntese exige o fim da mensagem, e por isso pune a síntese
  no começo (0,48 contra 0,82 no mesmo texto).
- Candidata a proposta (não apresentada): calcular o volume no script
  `revisao-jev.py` por contagem de palavras, com aviso acima de um
  limite e reprovação acima de outro, em vez de perguntar ao Jev.

## Estado da sessão em m1101

- O humano encerrou a sessão por degradação: meu raciocínio de trabalho
  vazou como texto visível três vezes (m0028, m1085, m1094).
- Nenhuma decisão foi tomada depois de m1090. D1, D2 reaberta e D3
  estão registradas acima. A lista de tasks continua vazia.
- Este arquivo é o estado do trabalho. O plano anterior
  (`plan/plano-revisao-comunicacao-planejamento-agentes.md`) é só
  referência de investigação e não precisa ser relido, exceto o bloco
  "Investigação do ruído do revisor Jev".
- Excluir este arquivo com `git rm` no commit final da execução, depois
  da aprovação do revisor.

## Regras de comportamento para a próxima sessão

- Não emitir raciocínio, anotação ou rascunho como texto visível antes
  de chamadas de ferramenta. A resposta ao humano é só o texto final.
  Rascunho que precise do revisor vai em arquivo sob `/tmp/opencode/`.
- Manter o contexto pequeno. Compactar ao fechar cada bloco. Acima de
  cerca de 130 mil tokens o modelo começa a vazar raciocínio.
- Após compactar, recarregar a skill `question-orchestration`.
- Uma decisão por resposta, em texto livre, com todo termo interno
  definido na conversa.

## Ordem de continuação

1. Decisão da síntese na primeira linha (pergunta do Jev e regra
   global).
2. Decisão do formato da regra de volume: contagem no script ou
   pergunta ao Jev com número. Depois os limites.
3. Decisão da retomada de contexto antigo.
4. Limiar em três faixas e limite de 3 chamadas do revisor (Q2).
5. Preencher a lista de tasks, riscos e questões abertas, e apresentar
   o plano completo.

## Lista de tasks

_Pendente: preencher após a resolução das decisões abertas._

## Riscos e mitigações

_Pendente._

## Questões abertas

- Q2: o protocolo deve limitar a uma chamada do revisor por mensagem,
  enviar após a correção sem revalidar e omitir o processo de revisão?
