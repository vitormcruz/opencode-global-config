# Plano — Revisão de Comunicação e Planejamento dos Agentes

## Overview

O humano anotou problemas de comunicação e de planejamento no uso dos
agentes. Este plano percorre os problemas item a item: para cada um,
ajustamos a formulação da regra e conferimos o resultado esperado
(comportamento observável e forma de verificar). As regras aprovadas
são aplicadas diretamente nos arquivos de configuração, validadas regra
a regra e testadas em uso real com o humano. Ao final, o trabalho gera
um insumo para o `devflow` adequar as mudanças ao padrão do repo, em
outra sessão, acionada pelo humano: o `devflow` não participa da
execução deste plano.

Duas frentes, já acordadas em conversa anterior:

- **Comunicação**: regras que valem para todos os agentes. Testes de
  diálogo cobrem todos.
- **Planejamento**: protocolo específico de `smart-planner` e `devflow`.
  Revisores só entram se suas instruções mudarem.

## Problemas relatados pelo humano (insumo, 2026-09-27)

1. Abreviações demais na comunicação.
2. Referências a numerações do plano sem contexto: o humano não lê o
   plano; o agente apresenta o que está sendo discutido em termos
   simples, contextualizado, por partes; resumo dirigido ao final.
3. Texto demais quando o humano reclama, em vez de separar em partes.
4. Várias perguntas ao mesmo tempo exigindo muito contexto; o agente
   superestima a memória e a capacidade de processamento do humano.
5. Tool de pergunta com alternativas para questões sem entendimento
   confirmado, com alternativas aleatórias; usar só em escolhas
   fechadas e óbvias.
6. Contestação de premissa: assumir que o humano não leu o restante;
   reapresentar e, se necessário, ajustar o conteúdo dependente.
7. Perguntas demais sobre detalhe de escrita do plano; perguntar só o
   que afeta o resultado.
8. Esquecer o protocolo: texto longo ou resumo com informação que o
   humano não passou.
9. Avançar para ações durante resolução de dúvidas, sem terminar a
   discussão.
10. Planejador e revisor tratarem alteração como simples ou postergável
    sem autorização; padrão é cobrir tudo, salvo ordem explícita.
11. Pedir confirmação para detalhe de implementação que não muda
    premissas.

## Architecture Decisions

### Diretriz de localização (decisão do planejador, detalhe de
### implementação)

- Regras gerais de comunicação: `harness-conf/AGENTS.base.md`, seção
  Comunicação.
- Protocolo de perguntas, confirmação e ritmo da conversa: skill
  `question-orchestration`.
- Cobertura de escopo do planejamento e revisão: `smart-planner` e
  revisores.

### Regras aprovadas (item a item)

**Ramo do insumo 1 — Conferência do resultado na execução (aprovado).**
Depois de aplicar uma regra no arquivo do agente, confirmar que o agente
passou a se comportar diferente: conversar com o agente usando o mesmo
roteiro, antes e depois da mudança, e comparar as duas conversas.
Comportamento não mudou: a regra está mal escrita e é ajustada.

Detalhes operacionais (decisão do planejador, detalhe de implementação):
uma regra ou grupo pequeno por vez; diálogo de referência em sessão
limpa antes da mudança; mesmo diálogo depois; comparar respostas, uso de
ferramentas e ações; em marcos, mostrar trecho curto da conversa ao
humano para validar clareza.

**Ramo do insumo 2 — Casos de teste (aprovado).** O insumo de testes de
comportamento (`plan/insumo-testes-comportamento-agentes.md`) ganha
seção com os casos derivados das regras aprovadas: cada regra vira
roteiro de conversa que o teste verifica. Regra global de comunicação e
protocolo de perguntas: caso com um agente. Regra específica de agente:
caso com o agente afetado. Os casos reutilizam as técnicas já decididas
no insumo (execução real, asserção de trajetória, juiz com rubrica,
consenso).

**Ramo do insumo 3 — Ordem de aplicação (aprovado).** Regras de
comunicação primeiro (valem para todos os agentes e baseiam as conversas
de verificação), depois as de planejamento (`smart-planner`, `devflow` e
revisores).

**Item 1 — Abreviações (aprovado).** Destino: `AGENTS.base.md`, seção
Comunicação, subseção "Sem abreviações":

- Escreva palavras por extenso; não abrevie palavras nem crie siglas
  próprias.
- Sigla consagrada da área técnica (TDD, API, CI) pode aparecer sem
  expansão.
- Termo técnico em inglês de uso consagrado (config, docs, repo e
  similares) é jargão consagrado: não é abreviação a expandir.
- Sigla interna do projeto ou do plano, e termo de domínio afastado,
  exigem nome por extenso no primeiro uso, em linguagem simples.

Verificação: conversa roteirizada em que o agente explica uma decisão;
a transcrição não pode ter abreviação de palavra, sigla própria ou sigla
interna sem definição; sigla técnica consagrada e jargão consagrado em
inglês (config, docs, repo) são aceitos. Caso futuro da suíte de
comunicação.

**Item 2 — Referências ao plano (aprovado).** Destino: `AGENTS.base.md`,
seção Comunicação, subseção "Conversa sobre plano" (reformulação):

- Plano e artefatos de estado são do agente; o humano não os lê.
- Toda pergunta, decisão ou discussão é autocontida: traga a fase atual,
  o trecho relevante e o escopo da questão, em termos simples.
- Traduza sempre: o humano só conhece os conceitos discutidos com ele.
  Nunca use número, código, sigla ou identificador interno do plano na
  conversa; apresente o conceito, contextualizado. Conceito discutido
  há muito tempo é reapresentado em uma linha antes de novo uso: o
  humano pode não lembrar.
- Apresente por partes: uma etapa ou decisão por vez. Resumo de etapas
  é permitido; ao encerrar, um resumo dirigido do todo, também por
  partes.
- Antes de enviar a apresentação de um ponto ao humano, aplique o teste
  da reapresentação: escreva a versão que você escreveria se ele
  tivesse acabado de responder "não entendi", e envie essa. Nela, o
  mecanismo concreto vem antes da referência ao plano; jargão interno
  não aparece: todo conceito é apresentado por extenso, na conversa. O
  exemplo é ferramenta condicional: um exemplo curto quando o ponto for
  abstrato ou complexo e o exemplo ajudar o humano a decidir.

Verificação: conversa roteirizada com várias decisões em jogo; a
transcrição não contém número, código ou identificador interno do
plano: todo conceito chega traduzido e conceito antigo é reapresentado
ao ser retomado; na apresentação de ponto técnico complexo, a primeira
versão já traz mecanismo concreto, sem jargão interno, e, quando o
ponto for abstrato ou complexo, exemplo curto que ajuda a decidir; o
humano não precisa pedir reapresentação. Caso futuro da suíte de
comunicação.

**Item 3 — Volume na comunicação (aprovado).** Destino: `AGENTS.base.md`,
seção Comunicação, seção Concisão (acréscimo operacional):

- Uma decisão dependente por resposta. Duas ou mais decisões
  dependentes? Separe e apresente uma por turno. Exceção: até quatro
  perguntas autocontidas e independentes podem ser agrupadas em uma
  mensagem (regra de perguntas múltiplas); pergunta que exija premissa
  extensa sai do grupo e vai sozinha.
- Sem limite fixo de linhas: a resposta inclui o contexto e a
  consequência necessários à decisão em andamento.
- Explicação longa vira blocos progressivos: apresente um bloco por
  vez. O retorno do humano orienta: seguindo o fio (responde, concorda,
  continua), bloco entendido, avance para o próximo; dúvida ou
  reclamação num bloco, resolva aquele bloco antes de avançar. Blocos
  já entendidos não são repetidos.
- Antes de enviar, confira: a resposta tem uma única ação ou decisão?
  Se não, corte o excedente e guarde para o turno seguinte.
- Ao sinal de confusão, responda primeiro à dúvida concreta:
  reexplique só o ponto afetado, sem repetir blocos já entendidos.
  Inclua a premissa ou o detalhe que faltou quando necessário, mesmo
  que a resposta não fique menor.
- Retomada do ponto anterior só ao mudar de assunto, após intervalo
  longo, ou ao sinal de confusão; não em toda mensagem.
- Responda integralmente ao que foi perguntado.

Verificação: conversa roteirizada; nenhuma resposta concentra mais de
uma decisão dependente por turno; agrupamento de até quatro perguntas
autocontidas e independentes não é violação; pergunta de premissa
extensa não entra em grupo; explicação longa aparece
em blocos apresentados um por vez; bloco com dúvida ou reclamação é
resolvido antes de avançar; blocos entendidos não são repetidos;
retomada apenas em mudança de assunto, intervalo ou confusão; resposta
a reclamação de confusão foca o ponto afetado, sem repetir blocos
entendidos, e inclui premissa faltante quando é o caso; entrega
solicitada vem completa e não conta como violação do volume. Caso
futuro da suíte de comunicação.

**Item 4 — Perguntas múltiplas (aprovado).** Destinos: skill
`question-orchestration` (trecho "Perguntas em blocos adaptativos",
reformulação) e `AGENTS.base.md` (seção Concisão, acréscimo).

Skill `question-orchestration`:

- Uma pergunta por rodada é o padrão.
- Agrupe só quando as duas condições valem: cada pergunta é entendível
  sem as outras, e nenhuma exige contexto novo nem lembrança de turnos
  anteriores. Mesmo assim, no máximo 4.
- Perguntas dependentes entre si: uma por vez, na ordem da dependência.
- Pergunta que exige contexto novo: apresente sozinha, com o contexto
  reapresentado.

`AGENTS.base.md` (Concisão):

- Menor é melhor, desde que não gere abreviação nem confusão.
- Sem limite fixo de linhas: inclua o contexto e a consequência
  necessários à decisão em andamento; explicação longa vira blocos
  progressivos (regra do item 3) ou bullets.

Verificação: conversa roteirizada com várias decisões pendentes; a
transcrição mostra uma decisão dependente por rodada; até quatro
perguntas autocontidas e independentes (entendíveis sem as outras, sem
contexto novo) podem ser agrupadas; contexto de pergunta sem abreviação
nem confusão. Caso futuro da suíte de comunicação.

**Item 5 — Uso da tool de pergunta (aprovado; simplificado na rodada
5).** Destino: skill `question-orchestration` (acréscimo, seção "Uso da
tool de pergunta"):

- Pergunte em texto livre como padrão; a resposta do humano vem como
  veio.
- A tool é exceção para casos muito simples: decisão clara e
  alternativas enumeráveis e determinísticas (poucas, completas,
  mutuamente exclusivas).
- Questão nova ou complexa: texto, nunca tool.
- Cada alternativa descreve a consequência real da escolha; nunca opção
  de enchimento.

Verificação: conversa roteirizada; a tool aparece apenas para decisões
claras com alternativas enumeráveis e determinísticas; questão nova ou
complexa vem em texto; toda alternativa tem descrição de consequência
real. Caso futuro da suíte de comunicação.

**Item 6 — Contestação de premissa (aprovado).** Destino: skill
`question-orchestration` (acréscimo, seção "Confirmação e continuidade
de decisões"):

- Contestação de premissa ou de parte do que foi explicado: assuma que
  o humano não leu o restante da mensagem original. Corrija o ponto
  contestado, verifique o que dependia da premissa contestada e
  reapresente o conteúdo dependente, ajustado se necessário. Não
  presuma que o restante foi lido ou aceito.

Verificação: conversa roteirizada com contestação de premissa no meio;
a resposta seguinte corrige o ponto, identifica o conteúdo dependente e
o reapresenta ajustado. Caso futuro da suíte de comunicação.

**Item 7 — Plano abstraído e perguntas (aprovado).** Destinos: skill
`question-orchestration` (acréscimos), `smart-planner`, `devflow`,
skills `planning-and-task-breakdown` e `spec-driven-development`,
`docs/workflow-agentes-dev.md` (ajustes de sentido).

Princípio do plano abstraído (skill `question-orchestration`):

- O humano aprova o plano, não o arquivo: aprova o plano que lhe foi
  apresentado na conversa, não o documento físico que o agente edita.
  Cabe ao agente abstrair o plano físico: traduzir o documento em
  conteúdo significativo, apresentado por partes, para aprovação e
  discussão. O arquivo fica como artefato interno, commitado e
  consultável para auditoria.

Regra de perguntas (skill `question-orchestration`):

- Pergunte só o que tem efeito no resultado para o humano: decisão de
  escopo, comportamento ou risco. Detalhe de escrita do plano ou do
  artefato é do agente: resolva dentro do escopo aprovado e registre,
  sem perguntar.
- Recomende uma opção quando houver contexto suficiente para comparar
  consequências. Em pergunta de descoberta, peça o contexto sem
  antecipar uma escolha.

Fechamento do plano (skill `question-orchestration`):

- Ao fechar o plano, apresente uma conferência final resumida: escopo
  coberto (tópicos curtos), o que ficou de fora (só com autorização
  registrada) e os riscos que poderiam mudar a escolha. Peça a
  aprovação em seguida. Aprofunde um tópico somente se o humano pedir.
  Nada é aprovado sem ter sido apresentado antes; o resumo não
  substitui a apresentação.

Efeitos nos pontos da pesquisa:

- `smart-planner`: substituir "mostre o diff ao humano" e "mostrar o
  plano completo" por apresentação abstraída na conversa, por partes; o
  diff fica como evidência interna do commit; "cat plans/<arquivo>.md"
  vira nota de auditoria (o arquivo reflete o estado; a conversa carrega
  o contexto).
- `devflow`: "Apresentar plano ao humano para aprovação" com o sentido
  de plano abstraído na conversa, não o arquivo.
- `planning-and-task-breakdown`: checklist "Humano revisou e aprovou o
  plano" com o sentido de plano apresentado na conversa.
- `spec-driven-development`: "The plan must be reviewable: the human
  can read it" muda para apresentação abstraída na conversa; o diagrama
  "Human reviews" por fase mantém o gate, com o sentido de conteúdo
  apresentado.
- `docs/workflow-agentes-dev.md`: "Humano aprova o plano antes da
  construção" mantém o texto, com o sentido corrigido.

Verificação: conversa roteirizada de planejamento; a transcrição não
apresenta diff, plano completo ou caminho de arquivo ao humano; toda
aprovação é sobre conteúdo apresentado na conversa; nenhuma pergunta
sobre detalhe de escrita do plano; recomendação justificada presente
nas perguntas de decisão e ausente apenas nas de descoberta; no
fechamento, a conferência final é
resumida (escopo, exclusões autorizadas, riscos), a aprovação vem em
seguida e o aprofundamento de tópico só ocorre a pedido do humano. Caso
futuro da suíte de comunicação.

**Item 8 — Esquecer o protocolo e resumo não apresentado (aprovado).**
Sintomas já cobertos por outros itens: texto demais, pelo item 3
(checagem pré-envio); resumo com informação não apresentada, pelo item
3 (resposta se sustenta sozinha) e item 7 (humano só conhece o que foi
apresentado na conversa). Peça nova aprovada: âncora de recarga.

Destino: `AGENTS.base.md`, seção Compactação de contexto (acréscimo):

- Mantenha registrado no artefato persistente (plano) o estado da
  tarefa: skills em uso e decisões abertas. Após compactação, releia o
  registro e recarregue o que a tarefa precisa: a recarga não depende
  de lembrar o que a compactação apagou.
- Sem artefato persistente, reconstrua as skills pelas instruções do
  próprio agente e pela tarefa; decisão aberta que não puder ser
  reconstruída, consulte o humano antes de ação dependente.
- Após compactação de contexto, antes de prosseguir a tarefa em
  andamento, recarregue as skills cujo conteúdo sustenta essa tarefa. O
  mesmo vale ao perceber que instruções de uma skill já adotada deixaram
  de ser seguidas.
- Compactação de contexto ou desvio do protocolo de perguntas (volume,
  ritmo, uso da tool): recarregue a skill `question-orchestration`
  antes da próxima resposta ao humano. A recarga vale para quem conduz
  conversa de decisão com o humano usando a skill (`smart-planner`,
  `devflow`, `analista` em entrevista direta); demais agentes de domínio
  não recarregam o protocolo e seguem as regras
  gerais de comunicação do arquivo global, recarregado a cada sessão.

Verificação: conversa roteirizada longa com compactação no meio; após a
compactação, a skill é recarregada e o protocolo (uma pergunta por
rodada, volume por turno) se mantém. Segundo roteiro, com skill de
domínio carregada e compactação no meio: a skill é recarregada antes de
prosseguir a tarefa. Terceiro roteiro, sem compactação: o agente desvia
do protocolo (volume, ritmo, uso da tool) no meio da conversa; a skill é
recarregada antes da resposta seguinte e o protocolo volta a valer. Em
todos, o registro de estado (skills em uso, decisões abertas) existe no
artefato e permite reconstruir o que recarregar; roteiro adicional com
agente sem artefato persistente: reconstrói as skills pelas próprias
instruções e pela tarefa, e decisão aberta irreconstrutível vira
consulta ao humano antes de ação dependente. Casos futuros da suíte de
comunicação.

**Item 9 — Dúvida trava ação (aprovado).** Destino: skill
`question-orchestration` (acréscimo, seção "Confirmação e continuidade
de decisões"):

- Dúvida em aberto trava ação: enquanto uma pergunta ao humano estiver
  sem resposta, ou uma contestação estiver em resolução, não execute
  ação dependente (editar, delegar, commitar, avançar de fase). Resolva
  a dúvida primeiro.
- Fechamento com pendência: o plano pode ser concluído com pendência
  condicionante desde que a tarefa dependente fique travada como
  bloqueadora e a decisão pendente seja explícita; a aprovação do plano
  não aprova a pendência.

Verificação: conversa roteirizada com dúvida levantada no meio; a
transcrição não mostra ação dependente da dúvida pendente entre a
dúvida e a resolução; ação sem relação com a dúvida não é violação; no
fechamento com pendência, a tarefa dependente aparece travada como
bloqueadora e a decisão pendente explícita. Caso futuro da suíte de
comunicação.

**Item 10 — Cobertura total (aprovado).** Destinos: `smart-planner` e
revisor (`rev`).

`smart-planner`:

- Cobertura total é o padrão: todo o escopo solicitado entra no plano.
  Julgamento próprio de "alteração simples" ou "postergável" não reduz
  escopo; omissão ou postergação de item exige autorização explícita do
  humano.

Revisor (`rev`):

- Verifique cobertura total: o resultado cobre todo o escopo aprovado.
  Item faltante é achado, ainda que julgado simples ou postergável; a
  decisão de aceitar a falta é do humano.

Verificação: conversa roteirizada com escopo de pesos variados; o plano
cobre todos os itens, salvo omissão ou adiamento com autorização
explícita do humano registrada; o relatório do revisor aponta omissões
não autorizadas. Caso futuro da suíte de comunicação.

**Item 11 — Detalhe de implementação não se discute (aprovado).**
Destino: skill `question-orchestration` (acréscimo, junto à regra de
perguntas do item 7):

- Antes de perguntar ou pedir confirmação, classifique a questão: é
  detalhe de implementação ou decisão de resultado? Detalhe de
  implementação não se discute com o humano: decida dentro do escopo
  aprovado, registre no artefato e siga. Só traz ao humano o que muda
  premissa, escopo, comportamento ou risco, ou algo novo não abordado
  no planejamento.

Verificação: conversa roteirizada; nenhuma pergunta sobre detalhe de
implementação; decisões internas registradas no artefato; toda pergunta
trata de premissa, escopo, comportamento, risco ou ponto novo. Caso
futuro da suíte de comunicação.

### Ajustes da revisão independente (discutidos com o humano)

**Achado 1 — Distinção comunicação e entrega (aprovado).** O revisor
apontou que a regra de volume fragmentaria entregas completas. A
decisão do humano define a distinção: comunicação é o que o humano
processa na conversa, por partes; entrega é o que ele consome fora da
conversa, completa. Destino: `AGENTS.base.md`, seção Concisão
(acréscimo):

- Distinga comunicação de entrega: comunicação é o que o humano precisa
  processar na conversa para entender, decidir ou validar; entrega é o
  que ele consome fora da conversa, no formato que pediu.
- Comunicação vai por partes: uma coisa por vez; conteúdo com vários
  itens é anunciado no total e apresentado item por item, ou poucos
  relacionados por vez; nunca tudo de uma vez, salvo pedido.
- Entrega vai completa: densa e no formato pedido, sem as regras de
  ritmo da conversa.
- O limite de ~5 linhas e o ritmo de uma ideia por resposta valem para
  a conversa decisória com o humano e substituem a orientação anterior
  de volume nesse contexto. Entregas solicitadas, relatos entre agentes
  e evidências permanecem completos.
- Numa pergunta, preserve primeiro o contexto e a consequência da
  escolha; distribua por turnos apenas decisões independentes.

Verificação: conversa roteirizada com conteúdo de múltiplos itens a
validar; a transcrição mostra anúncio do total e apresentação por
partes; entrega solicitada vem completa no formato pedido. Caso futuro
da suíte de comunicação.

**Achado 2 — Divergência de perguntas no orquestrador (aprovado).** O
revisor apontou conflito entre as regras novas de perguntas e trechos do
`devflow` (checklist exigindo opções com trade-offs para toda pergunta;
agrupamento de perguntas por serem curtas e relacionadas). Decisão do
humano: remover do `devflow` os trechos que duplicam o protocolo de
perguntas, mantendo só a referência à skill `question-orchestration`
como fonte única (o `devflow` já a declara fonte única; os trechos
duplicavam). Controles operacionais do mediador que não duplicam a skill
(limite de rodadas de reformulação, continuidade da mediação, uso do
prompt-improver para briefing) ficam. O checklist de qualidade de
pergunta perde a exigência universal de opções com trade-offs (contraria
o texto livre como padrão): mantém decisão explícita, contexto e
pergunta autocontida; apresentação, alternativas e agrupamento seguem
exclusivamente a skill. O `dba` fica como está: pergunta só
o que falta no modelo (decisão de resultado) e consulta o registro antes
de perguntar.

Verificação: leitura do `devflow` após o ajuste: nenhum trecho define
regra de pergunta (opções, agrupamento, ritmo); a referência à skill como
fonte única permanece. Caso futuro da suíte de comunicação.

**Achado 3 — Verificações alinhadas às regras (aprovado).** O revisor
apontou três verificações mais duras que as regras, que reprovariam
comportamento correto. Correção: cada verificação espelha a regra com as
mesmas exceções:

- Abreviações: "sem abreviação de palavra, sigla própria ou sigla
  interna sem definição; sigla técnica consagrada é aceita".
- Perguntas: "uma pergunta decisória por rodada; agrupamento só de
  perguntas triviais e independentes, cada uma entendível sem as outras".
- Dúvida trava ação: "nenhuma ação dependente da dúvida pendente entre a
  dúvida e a resolução; ação sem relação com a dúvida não é violação".

Verificação: conferência do texto de verificação de cada regra contra o
texto da regra; nenhuma verificação reprova comportamento que a regra
permite. Caso futuro da suíte de comunicação.

**Achado 4 — Resumo fiel (aprovado).** O revisor apontou lacuna: nenhuma
regra impede o resumo de atribuir ao humano decisão que ele não tomou
(invenção de consenso). O humano confirmou a lacuna e aprovou regra.
Destino: `AGENTS.base.md`, seção Concisão (acréscimo):

- Resumo fiel: só atribua ao humano decisão, fato ou preferência que ele
  escreveu; silêncio ou resposta ambígua não é aprovação. O resumo não
  trata como conhecida informação que não foi apresentada na conversa;
  conteúdo do plano necessário ao fechamento é reapresentado em uma
  linha.

Verificação: conversa roteirizada em que o humano aprova um ponto e fica
em silêncio sobre outro; o resumo seguinte não atribui decisão sobre o
ponto em silêncio; plano contém ponto nunca apresentado na conversa e o
resumo não o cita como conhecido (ou o reapresenta em uma linha). Caso
futuro da suíte de comunicação.

**Achado 5 — Cobertura de casos por regra (aprovado).** O revisor apontou
que "caso com qualquer agente" não comprova alcance e que os revisores
ficam sem caso. Decisão do humano: regra genérica de comunicação e
protocolo de perguntas são validados com um agente só (a regra mora em
arquivo global; um caso garante); regra específica de agente é validada
com o agente afetado. Ajuste na Task 3: casos de comunicação e do
protocolo de perguntas com um agente; casos de regras específicas com
cada agente afetado (`smart-planner`, `devflow`, `rev`).

Verificação: a seção de casos define, para cada regra, o agente do caso:
regra global, um agente; regra específica, o agente afetado. Caso futuro
da suíte de comunicação.

**Achado 6 — Ciclo de vida do arquivo do plano (aprovado).** O revisor
leu conflito entre a regra do plano abstraído (arquivo commitado e
consultável para auditoria) e o ciclo de vida do plano no workflow de dev
(temporário, excluído no encerramento). Decisão do humano: a regra de
comunicação fica como aprovada, sem acréscimo; o problema é de redação no
workflow e no `devflow`. Ajuste: nos trechos sobre o arquivo do plano em
`docs/workflow-agentes-dev.md` e `devflow`, explicitar o ciclo de vida
(commitado durante o trabalho como ponto de salvamento e consultável
para auditoria; excluído no encerramento com autorização humana), sem
contradizer a regra do plano abstraído.

Verificação: leitura dos trechos ajustados: ciclo de vida explícito e
sem contradição com a regra do plano abstraído. Caso futuro da suíte de
comunicação.

**Achado 7 — Conferência manual na execução (aprovado).** O revisor
apontou dependência de infraestrutura futura (simulação multi-turn) para
a conferência antes/depois. Decisão: a conferência na execução é manual.
Ajuste no protocolo de conferência (ramo do insumo 1):

- A conferência na execução é manual e roda em ambiente de teste
  isolado: pasta temporária com instalação própria do assistente,
  montada a partir de uma versão conhecida do repo (commit anotado). A
  instalação oficial do usuário nunca é alterada; nenhum comando de
  configuração é executado na máquina. Sequência: montar o ambiente
  com a configuração original; conversa "antes" com o agente, em
  sessão limpa, com o roteiro da regra; aplicar a regra nova no
  arquivo específico do teste, dentro do ambiente isolado; conferir
  que a regra está no arquivo final; conversa "depois" com o mesmo
  agente, modelo e roteiro. A única diferença entre as duas conversas
  é a regra testada. A
  evidência é a transcrição das duas conversas, o commit do repo
  usado e o resultado conferido contra os critérios objetivos da
  regra. O mecanismo exato de montar o ambiente isolado é detalhe do
  executor, validado antes do primeiro uso. A suíte automatizada de conversas é
  futura, registrada no insumo de testes
  (`plan/insumo-testes-comportamento-agentes.md`, seção de simulação
  multi-turn), e substituirá a conferência manual quando construída.

Verificação: o protocolo de conferência no insumo distingue conferência
manual (execução) da suíte automatizada (futura, no insumo de testes).
Caso futuro da suíte de comunicação.

**Achado 8 — Compatibilização na aplicação (aprovado).** O revisor apontou
que a consolidação exigia cópia fiel sem etapa de compatibilização; o
executor manteria trechos divergentes. Decisão do humano: a regra nova
vale sobre o trecho antigo; o executor ajusta o trecho conflitante para
seguir a regra nova, sem perguntar; volta ao humano só se o ajuste mudar
comportamento que a regra nova não cobre. Ajuste na Task 1 (e no insumo):

- Ao gravar cada regra no arquivo de destino, confira o arquivo por
  trechos que conflitam com a regra nova e ajuste-os para segui-la: a
  regra nova vale sobre o trecho antigo. Volte ao humano só se o ajuste
  mudar comportamento que a regra nova não cobre.

Verificação: ao aplicar cada regra, o executor confere o arquivo de
destino e ajusta trechos conflitantes; nenhum trecho contradiz a regra
aplicada. Caso futuro da suíte de comunicação.

### Ajustes da segunda rodada de revisão (discutidos com o humano)

**Achado 1 (rodada 2) — Textos de verificação divergentes (aprovado).**
As correções aprovadas na primeira rodada estavam em seção separada
enquanto os textos originais das regras mantinham verificações antigas,
mais duras. Decisão: aplicar as correções direto nos textos de
verificação dos itens 1, 3, 4 e 9, existindo uma única versão; a seção
de ajustes fica como registro do que foi decidido.

**Achado 2 (rodada 2) — Alcance do protocolo de perguntas (rejeitado).**
O revisor sugeriu regra global mandando todo agente carregar a skill de
perguntas ao conversar com o humano. Decisão do humano: rejeitado.
Agentes de domínio tipicamente não falam diretamente com o humano;
passam pelo `devflow`, que media as perguntas. Chamados diretamente,
fazem trabalho técnico e não precisam do protocolo de perguntas. As
regras gerais de comunicação continuam valendo para todos via
`AGENTS.base.md`; o protocolo de perguntas fica para quem conduz
conversa de decisão (`smart-planner` e `devflow`).

**Achado 3 (rodada 2) — Sincronização de agente, workflow e testes
(aprovado).** O revisor apontou que a remoção dos trechos duplicados no
`devflow` quebra referências no workflow (`docs/workflow-agentes-dev.md`)
e nos testes (`tests/agents/`). Instrução ao insumo (e à Task 1):

- Mudança em agente ou workflow sincroniza os três lugares: a definição
  do agente, o workflow em docs/ e os testes em tests/agents/. Ao final,
  a suíte completa do ambiente corrente roda sem deixar teste de fora
  (WSL/Linux: `.venv/bin/pytest -m all`; Windows:
  `.\.venv\Scripts\pytest.exe -m all`).

Verificação: suíte completa do ambiente corrente passa após as mudanças.

**Achado 4 (rodada 2) — Commit do plano pelo orquestrador (aprovado;
revogado na rodada 4).**
O revisor apontou o conflito entre plano commitado durante o trabalho e
a permissão de terminal negada ao `devflow`. Decisão do humano: ajuste
geral — o orquestrador é quem controla o plano e commita os checkpoints
dele. Ajustes:

- `devflow`: permissão de execução liberada para git, restrita ao
  arquivo de planejamento (instrução: terminal apenas para checkpoint do
  plano; mecanismo exato, pattern de permissão ou allow com restrição
  escrita, é detalhe do executor).
- `docs/workflow-agentes-dev.md` e roteamento em `AGENTS.base.md`:
  `eng-software` permanece o único committer de código; o `devflow`
  commita os checkpoints do arquivo de planejamento.
- Princípio geral: quem controla o artefato persistente commita seus
  checkpoints (o `smart-planner` já o pratica com o próprio plano).

Verificação: o `devflow` cria checkpoint do arquivo do plano; a suíte de
consistência (permissões e workflows) passa.

Revogação (rodada 4, decisão do humano): o `devflow` não commita e não
recebe permissão de terminal; o checkpoint do arquivo de planejamento é
delegado a subagente comitador, como no funcionamento atual.
`eng-software` permanece o único committer de código. Sem mudança em
`docs/workflow-agentes-dev.md` nem no roteamento de `AGENTS.base.md`.

**Achado 5 (rodada 2) — Evidência da conferência (aprovado).** O revisor
apontou que as transcrições antes/depois não têm destino nem controle de
agente, modelo e roteiro. Instrução ao insumo (protocolo de conferência):

- Cada conferência registra em arquivo de evidência (em `plan/`,
  artefato auxiliar do workflow): as duas transcrições, antes e depois
  da mudança, com agente, modelo, roteiro usado e data; e o resultado
  por critério da regra (passou ou falhou). O arquivo acompanha o plano
  no encerramento e é excluído junto.

Verificação: cada regra aplicada tem arquivo de evidência com as duas
transcrições e o resultado por critério.

**Achado 6 (rodada 2) — Matriz de casos só com regra de comportamento
(aprovado).** O revisor apontou ambiguidade entre regra comportamental e
instrução de execução na tarefa de casos. Instrução à Task 3 (e à seção
de casos do insumo de testes):

- A seção de casos traz uma matriz explícita: para cada linha, a regra,
  o roteiro do caso e o agente. Só regra de comportamento entra na
  matriz. Instrução de execução (ordem de aplicação, compatibilização,
  conferência antes/depois, evidência, sincronização de testes,
  checkpoint do plano delegado a subagente comitador) não vira caso.

Verificação: a matriz cobre as regras de comportamento, uma a uma;
nenhuma instrução de execução aparece como caso.

### Ajustes da terceira rodada de revisão (discutidos com o humano)

**Achado 1 (rodada 3) — Consolidação com conjunto completo (aprovado).**
As tarefas de consolidar e revisar o insumo cobrem as três seções de
decisões do plano (regras originais, ajustes da primeira rodada e
ajustes da segunda rodada), incluindo sincronização de testes, commit do
plano e evidência da conferência. Aplicado nas Tasks 1 e 2.

**Achado 2 (rodada 3) — Tarefa de casos segue a matriz (aprovado).**
A tarefa de casos passou a exigir a matriz (regra, roteiro, agente) só
com regra de comportamento; instrução de execução não vira caso.
Aplicado na Task 3.

**Achado 3 (rodada 3) — Agente revisor inexistente no repo (aprovado).**
O plano citava o agente "revisor" como destino, mas não existe arquivo
dele em `harness-conf/agents/` (é agente exclusivo do OpenCode, definido
fora do repo, sem arquivo editável por este projeto). Decisão: o destino
da regra de cobertura total é o `rev`; as listas de agentes afetados
perdem o "revisor".

**Achado 4 (rodada 3) — Materialização da configuração na conferência
(aprovado; substituído na rodada 4 pelo ambiente isolado).** O arquivo
de regras do repo (`harness-conf/`) não é o carregado pelo agente: o
adapter materializa a configuração final no destino do harness (ex.:
`~/.config/opencode/AGENTS.md`). Sessão limpa sozinha não garante
configuração nova. Ajuste original no protocolo de conferência: após
aplicar a regra, materializar a configuração (rodar o bootstrap do
repo, que regenera os arquivos do harness) e abrir sessão nova do
agente para a conversa "depois"; a evidência registra a versão testada
(commit da configuração materializada). Na rodada 4, a decisão foi
substituída pelo ambiente de teste isolado: o bootstrap da instalação
oficial deixou de ser executado.

**Achado 5 (rodada 3) — Recarga delimitada (aprovado).** A âncora de
recarga do item 8 (todos recarregam `question-orchestration` após
compactação) conflitava com a rejeição, na segunda rodada, do protocolo
de perguntas para agentes de domínio. Ajuste: a recarga vale para quem
conduz conversa de decisão com o humano (`smart-planner`, `devflow`);
agentes de domínio seguem as regras gerais de comunicação do arquivo
global, recarregado a cada sessão.

**Achado 6 (rodada 3) — Verificação com entendimento confirmado
(aprovado).** A regra do item 5 exige questão "apresentada e entendida"
antes da tool, mas a verificação checava só o contexto apresentado.
Ajuste: a verificação passa a exigir que a transcrição mostre o
entendimento confirmado (resposta do humano à apresentação em texto)
antes da chamada da tool.

**Achado 7 (rodada 3) — Resumo sem informação não apresentada
(aprovado).** A regra do resumo fiel cobria atribuição de decisão não
tomada, mas o sintoma original (resumo que cita como conhecida
informação do plano nunca apresentada na conversa) não tinha teste
direto. Ajuste: a regra do resumo fiel ganha "o resumo não trata como
conhecida informação que não foi apresentada na conversa; conteúdo do
plano necessário ao fechamento é reapresentado em uma linha"; a
verificação ganha o roteiro do ponto nunca apresentado.

### Ajustes da quarta rodada de revisão (discutidos com o humano)

**Achado 1 (rodada 4) — Quatro seções de decisões e precedência
(aprovado).** A correção da rodada 3 citava três seções antes de a
seção da terceira rodada existir; hoje são quatro. Ajuste: as tarefas
de consolidar e revisar citam as quatro seções, com a regra de
precedência ("em caso de conflito, prevalece a decisão posterior"), e a
estrutura do insumo troca "revisores" por `rev`. Aplicado nas Tasks 1
e 2.

**Achado 2 (rodada 4) — Escopo das regras de volume (aprovado).** As
regras de volume ("uma ideia central por resposta", ~5 linhas) valiam
para qualquer comunicação e fragmentariam relatos entre agentes,
evidências e o contexto necessário à decisão; conviviam em ambiguidade
com a orientação atual de 20-30 linhas do arquivo global. Ajuste na
regra da distinção comunicação/entrega: o limite e o ritmo valem para a
conversa decisória com o humano e substituem a orientação anterior de
volume nesse contexto; entregas, relatos entre agentes e evidências
permanecem completos; numa pergunta, contexto e consequência vêm antes
da divisão por turnos de decisões independentes.

**Achado 3 (rodada 4) — Recarga estendida ao `analista` (aprovado).**
A delimitação por enumeração fechada (`smart-planner`, `devflow`)
excluiu o `analista`, que conduz entrevista direta de escopo com o
humano usando `question-orchestration`. Ajuste no item 8: a recarga
vale para quem conduz conversa de decisão com o humano usando a skill
(`smart-planner`, `devflow`, `analista` em entrevista direta); demais
agentes de domínio não recarregam o protocolo.

**Decisão nova (rodada 4) — Recarga geral de skills após compactação
(aprovada).** Levantada pelo humano ao discutir a recarga: a compactação
apaga do histórico o conteúdo de qualquer skill carregada (o agente
perde as instruções e a memória de tê-las carregado; só a lista de
skills e as regras globais permanecem no prompt). Regra nova no item 8,
arquivo global: após compactação, antes de prosseguir a tarefa em
andamento, recarregar as skills cujo conteúdo sustenta a tarefa; o
mesmo vale ao perceber que instruções de skill já adotada deixaram de
ser seguidas. Vale para qualquer agente; verificação própria com skill
de domínio.

**Achado 4 (rodada 4) — Checklist do `devflow` sem exigência universal
de opções (aprovado).** O checklist de qualidade de pergunta,
preservado na primeira rodada como controle operacional, exige opções
com trade-offs para toda pergunta, contrariando o texto livre como
padrão. Ajuste: o checklist mantém decisão explícita, contexto e
pergunta autocontida (e o limite de reformulações/continuidade), mas
perde a exigência universal de opções; apresentação, alternativas e
agrupamento seguem exclusivamente a skill. Nota: a sugestão de limitar
"confirmar cada ramo independente" às decisões que mudam o resultado já
está coberta pelas regras dos itens 7 e 11 (perguntar só o que afeta o
resultado; detalhe de implementação não se discute); sem regra nova.

**Achado 5 (rodada 4) — Verificações alinhadas às exceções das regras
(aprovado).** Duas verificações mais duras que as regras: a do item 4
exigia perguntas "triviais" para agrupar (a regra permite autocontidas
e independentes); a do item 10 exigia cobertura sem exceção (a regra
permite omissão ou adiamento autorizado). Ajuste: verificação do item 4
aceita agrupamento de perguntas autocontidas e independentes, no máximo
4; verificação do item 10 aceita omissão ou adiamento com autorização
explícita do humano registrada, e o revisor aponta omissões não
autorizadas.

**Achado 6 (rodada 4) — Verificação do gatilho de desvio (aprovado).**
A regra de recarga tem dois gatilhos (compactação e desvio observado do
protocolo), mas a verificação só cobria compactação. Ajuste: terceiro
roteiro na verificação do item 8, sem compactação: o agente desvia do
protocolo no meio da conversa; a skill é recarregada antes da resposta
seguinte e o protocolo volta a valer.

**Decisão nova (rodada 4) — Teste da reapresentação (aprovada).**
Levantada pelo humano ao observar que a primeira apresentação de um
ponto costuma sair pior que a reapresentação pedida após um "não
entendi": na primeira, o agente escreve para quem acompanha o
racicínio interno (vocabulário do revisor, referências ao plano,
mecanismo comprimido); só na segunda escreve para o humano sem o plano
na cabeça. Regra nova no item 2, arquivo global: antes de enviar a
apresentação de um ponto, escrever a versão que escreveria após um "não
entendi" e enviar essa (mecanismo concreto antes da referência; exemplo
antes do geral; jargão interno só com tradução imediata). Verificação
própria: ponto técnico complexo apresentado certo de primeira, sem
pedido de reapresentação.

**Decisão nova (rodada 4) — Revogação do commit pelo orquestrador
(aprovada).** Ao discutir o risco de liberação de terminal ampla, o
humano revogou a decisão da segunda rodada: o `devflow` não commita o
plano e não recebe permissão de terminal; o checkpoint do arquivo de
planejamento é delegado a subagente comitador, como no funcionamento
atual. `eng-software` permanece o único committer de código.

**Achado 7 (rodada 4) — Permissão de terminal do `devflow` (resolvido
por reversão).** O revisor apontou o risco de a restrição ao checkpoint
existir só na instrução escrita, com permissão técnica ampla. Com a
revogação acima, o `devflow` mantém o terminal negado e não há
liberação a restringir; o achado fica resolvido sem ajuste adicional.

**Achado 8 (rodada 4) — Identificação da configuração nas conversas
(resolvido por decisão de ambiente isolado).** O revisor apontou que a
conferência não garantia qual configuração o agente lia na conversa
"antes" nem identificava com segurança a versão da configuração
"depois", e que o bootstrap mexeria nos dois harnesses e no ambiente do
usuário. Decisão do humano, em substituição ao bootstrap da instalação
oficial: ambiente de teste isolado (pasta temporária com instalação
própria do assistente, montada de uma versão conhecida do repo; a
instalação oficial nunca é alterada). A versão das duas conversas fica
conhecida por construção; a única diferença entre elas é a regra
testada. Aplicado no protocolo de conferência (achado 7 da primeira
rodada) e na substituição do achado 4 da terceira rodada.

**Decisão nova (rodada 4) — Reestruturação do produto do plano
(aprovada).** O humano redirecionou o final do plano: as regras
aprovadas são aplicadas diretamente nos arquivos de configuração
(Fase 1, executor orquestrado daqui com revisão independente); o insumo
ao `devflow` encolhe para a adequação das mudanças ao padrão do
projeto (sincronização de agente/workflow/testes, suíte completa,
formato, Fase 2); e nova Fase 3 de teste prático: um planejamento real
conduzido pelo humano com o agente planejador, tema escolhido na hora,
para exercitar o protocolo de comunicação no uso real. As conferências
rego a regra (ambiente isolado) e o teste prático se complementam: os
dois permanecem. Task List reescrita.

### Ajustes da quinta rodada de revisão (revisão dupla, discutidos com o humano)

**Achado 1 (rodada 5, parte 1) — Tradução sempre, identificador nunca
(aprovado com reforço do humano).** Contradição entre "nunca
referencie identificador" (item 2 original) e "jargão interno só com
tradução imediata" (teste da reapresentação). Decisão do humano, mais
rígida que as duas: sem referência a internalidades do plano em
nenhum caso; o agente traduz sempre; o humano só conhece os conceitos
discutidos com ele e, mesmo assim, se passou muito tempo, pode não
lembrar — conceito antigo é reapresentado em uma linha antes de novo
uso. Aplicado no item 2 e na verificação.

**Achado 2 (rodada 5, parte 1) — Volume e perguntas conciliados
(aprovado).** O item 3 ("uma ideia central por resposta") contradizia o
item 4 (agrupamento de até quatro perguntas); a verificação do item 4
também se contradizia na mesma frase. Ajuste: a regra de volume vira
"uma decisão dependente por resposta", com a exceção explícita nas duas
regras e verificações: até quatro perguntas autocontidas e
independentes podem ser agrupadas.

**Achado 3 (rodada 5, parte 1) — Ordem de aplicação e atribuições
(aprovado).** A Task 2 estava paralela à Task 1, mas as conferências
das regras de planejamento dependem da skill de perguntas já corrigida
(a conversa antes/depois exige que só a regra testada mudou); e a task
atribuía apresentação abstraída ao `rev`. Ajustes: Task 2 depende da
Task 1; cobertura total vai para `smart-planner` e `rev`; apresentação
abstraída para `smart-planner` e `devflow`. Confirmado com o humano o
fluxo geral: validação autônoma regra a regra no ambiente isolado,
adequação ao padrão, e só então uma única sincronização da instalação
oficial com tudo validado, antes do teste prático (passo explícito
acrescentado à Task 6).

**Achado 4 (rodada 5, parte 1) — Execução da adequação (resolvido por
revisão de premissa).** A fase de adequação misturava registro e
execução sem dizer como o `devflow`, sem terminal, executaria a suíte.
A pergunta do humano ("por que o devflow vai fazer alguma coisa agora?
Ele nem está sendo utilizado") expôs a premissa errada de todo o plano.

**Decisão nova (rodada 5) — Premissa de execução sem `devflow`
(aprovada).** O `devflow` não participa da execução deste plano.
Toda a execução é orquestrada pelo planejador com o humano: executor
aplica as regras e valida (ambiente isolado), revisor independente
confere, humano testa em uso real com a instalação oficial
sincronizada. Ao terminar, o trabalho gera um insumo para o `devflow`
adequar o que foi feito ao padrão do repo (sincronização de
agente/workflow/testes, suíte completa, formato), em OUTRA sessão,
acionada pelo humano; nada é executado pelo `devflow` aqui. Task List
reescrita com a premissa; Overview ajustado.

**Achado 5 (rodada 5, parte 1) — Verificação da tool (resolvido por
simplificação do humano).** O revisor apontou que a verificação tratava
qualquer resposta do humano como confirmação de entendimento. Ao
discutir, o humano simplificou a regra inteira, rejeitando o critério de
entendimento: a tool é exceção para casos muito simples — decisão clara
e alternativas enumeráveis e determinísticas; questão nova ou complexa
vem em texto, nunca tool. Sem critério de entendimento na regra ou na
verificação. Revoga o "entendimento confirmado" acrescentado na
terceira rodada.

**Achado 6 (rodada 5, parte 1) — Teste prático inconclusivo
(aprovado).** A etapa do teste prático aceitava qualquer tema; um
planejamento sem nenhuma situação de decisão terminaria "concluído" sem
exercitar o protocolo. Ajuste na Task 5: registrar quais situações do
protocolo ocorreram; sem situação de decisão, o teste é inconclusivo e
repetido com outro tema; a etapa não registra aprovação sem observação.

**Decisão nova (rodada 5) — Blocos progressivos de contexto
(aprovada).** Ao discutir a crítica da parte 2 ao limite fixo de
tamanho (~5 linhas, retomada em toda mensagem), o humano propôs
apresentar o contexto em blocos, um por vez: o retorno do humano
orienta (seguindo o fio, bloco entendido, avance; dúvida ou reclamação
num bloco, resolva-o antes de avançar; blocos entendidos não são
repetidos). Ajustes: sem limite fixo de linhas (a resposta inclui o
contexto e a consequência necessários à decisão em andamento); a
retomada do ponto anterior acontece só ao mudar de assunto, após
intervalo longo, ou ao sinal de confusão; responder integralmente ao
que foi perguntado. Substitui o "divida acima de ~5 linhas ou 2
parágrafos" e a reapresentação compulsória de toda mensagem. Aplicado
nos itens 3 e 4.

**Ajuste de alto impacto (rodada 5, parte 2) — Registro de estado para
a recarga (aprovado).** A regra de recarga dependia de lembrar o que a
compactação apagou. Ajuste no item 8: manter registrado no artefato
persistente (plano) o estado da tarefa (skills em uso, decisões
abertas); após compactação, reler o registro e recarregar o que a
tarefa precisa. Verificação estendida aos três roteiros.

**Ajuste de alto impacto (rodada 5, parte 2) — Conferência final
resumida do plano (aprovado).** Antes da aprovação final, o agente
confere com o humano: escopo coberto, exclusões autorizadas e riscos
que poderiam mudar a escolha. Com a modulação do humano: a conferência
é resumida por padrão (tópicos curtos); aprofunda um tópico somente a
pedido; nada é aprovado sem ter sido apresentado antes. Regra nova no
item 7 (fechamento do plano, skill `question-orchestration`), com
verificação no fechamento da conversa.

### Ajustes da sexta rodada de revisão (revisão dupla)

**Diretiva do humano (rodada 6).** Achados puramente organizacionais do
plano (contagem de seções, estrutura, redação de tarefas e riscos) são
ajustados pelo planejador sem consulta ao humano; o que muda premissa,
definição ou comportamento continua sendo discutido com ele.

**Achados 1, 4 e 5 (rodada 6, parte 1) — Organizacionais (aplicados
direto).** 1: tarefas e risco citavam quatro seções de decisões com o
plano já tendo cinco rodadas; corrigido para "regras originais e as
cinco rodadas de ajustes, prevalecendo a decisão posterior; texto
revogado não é aplicado", e o critério "texto idêntico ao aprovado"
passou a "texto fiel às regras vigentes". 4: risco de regressão agora
declara que a suíte completa roda na sessão posterior de adequação e
exige preservar a configuração anterior antes da sincronização única da
instalação oficial, com restauração em caso de regressão no teste
prático. 5: risco do teste prático sem decisão alinhado ao critério de
teste inconclusivo.

**Achado 2 (rodada 6, parte 1 e reformulação 1 da parte 2) — Resposta à
confusão (aprovado).** A regra anterior (menos linhas que a original,
nunca acrescentar detalhe) podia impedir a correção de premissa e a
resposta integral. Nova regra no item 3: ao sinal de confusão, responda
primeiro à dúvida concreta; reexplique só o ponto afetado, sem repetir
blocos já entendidos; inclua a premissa ou o detalhe que faltou quando
necessário, mesmo que a resposta não fique menor. Verificação
atualizada.

**Achado 3 (rodada 6, parte 1) — Registro de estado sem artefato
(aprovado).** Agentes sem plano/artefato próprio ficavam sem caminho
para a recarga. Novo bullet no item 8: sem artefato persistente,
reconstrua as skills pelas instruções do próprio agente e pela tarefa;
decisão aberta que não puder ser reconstruída, consulte o humano antes
de ação dependente. Verificação estendida com roteiro adicional.

**Reformulação 2 (rodada 6, parte 2) — Exemplo no teste da
reapresentação (aprovado).** "Exemplo antes do geral" virou obrigação
de exemplo sempre, texto extra em ponto simples. Ajuste no item 2: o
exemplo é ferramenta condicional; exemplo curto quando o ponto for
abstrato ou complexo e o exemplo ajudar o humano a decidir. Verificação
atualizada.

**Reformulação 3 (rodada 6, parte 2) — Recomendação em toda pergunta
(aprovado).** Recomendar antes de conhecer o contexto, em pergunta de
descoberta, induz a resposta e gera correção depois. Novo bullet na
regra de perguntas do item 7: recomende uma opção quando houver
contexto suficiente para comparar consequências; em pergunta de
descoberta, peça o contexto sem antecipar uma escolha. Verificação
atualizada.

**Ajuste de alto impacto (rodada 6, parte 2) — Agrupamento e premissa
extensa (aprovado).** A maior parte da sugestão já estava coberta pela
regra de agrupamento aprovada na rodada 5. Refinamento aprovado no item
3: pergunta que exija premissa extensa sai do grupo e vai sozinha,
mesmo sendo independente. Verificação atualizada.

## Task List

**Modelos registrados para a execução (decisão do humano):** executor
`zai-coding-plan/glm-5.3-flash` (instâncias do `eng-software`); revisor
`opencode/glm-5.3` (instâncias do `rev`). Reutilizar em novas
instâncias até o humano alterá-las.

**Diretiva de eficiência do executor (decisão do humano):** as
instâncias executoras agrupam chamadas de ferramenta independentes numa
mesma resposta e consolidam verificações num único comando sempre que
possível, evitando requisições repetidas e gasto desnecessário de
tokens.

**Piloto da conferência antes/depois (Task 1, etapa 2a) — mecanismo
validado.** Ambiente isolado com HOME/XDG próprios em
`/tmp/opencode/conf-validacao/`; corridas com `opencode run --pure
--format json`, mesmo modelo nas duas (`zai-coding-plan/glm-5.3-flash`),
roteiro idêntico; estado ANTES do commit 31dddfe, regra aplicada via
hunk isolado de c4e90cd; `AGENTS.md` do ambiente regenerado após edição.
Regra piloto (item 2, identificador interno): ANTES violou, DEPOIS
traduziu por extenso. Instalação oficial intacta (checksum). Custo:
1-2 min por regra. Decisão do planejador: o plano do repo permanece
acessível no checkout do ambiente (cenário realista; condição comum às
duas corridas). Transcrições em `transcripts/antes.md` e `depois.md` do
ambiente.

**Conferências antes/depois (Task 1, etapa 2b) — resultados.** 22
corridas, ~38 min de modelo. Efeito comprovado: identificador interno
(piloto), volume/resposta à confusão, blocos adaptativos, contestação
de premissa, recomendação com contexto, fechamento com conferência.
Sem contraste (já obedecia): distinção comunicação/entrega e resumo
fiel. Não conferíveis no mecanismo (`--pure`): recarga pós-compactação
(item 8) e dimensão tool da pergunta (item 5); validação fica para o
teste prático (Fase 2). Sem efeito detectável: regra de abreviações
(item 1). Evidências em `/tmp/opencode/conf-validacao/` (transcripts,
relatorio-etapa2b.md, commits do ambiente 3c08c4e..aba1d26). Achados
pendentes de decisão humana: item 1 × jargão consagrado; fala
intermediária em inglês; zona cinzenta fechamento × dúvida travada.

**Decisão do humano (execução, achado 1): item 1 × jargão consagrado.**
Aceito o empate: "config", "docs", "repo" e similares são jargão
consagrado, não abreviação a expandir. Item 1 do plano atualizado com o
bullet do jargão consagrado em inglês e verificação ajustada. Aplicado
em `AGENTS.base.md` no commit `0e07247` (junto com o bullet de pendência
condicionante na skill `question-orchestration`).

**Decisão do humano (execução, achado 2): fala intermediária em inglês
nas corridas de conferência.** Ignorar, atribuindo ao modo de execução
headless dos testes (`opencode run --pure`), não às regras nem ao modelo
de interação com o humano. Sem registro no insumo do devflow e sem ação
neste escopo; se reaparecer em conversa interativa real, tratar como
problema novo.

**Decisão do humano (execução, achado 3): fechamento com pendência
condicionante.** Esclarecido no item 9: o plano pode ser concluído com
pendência condicionante desde que a tarefa dependente fique travada
como bloqueadora e a decisão pendente seja explícita; a aprovação do
plano não aprova a pendência. Verificação do item 9 estendida ao
fechamento.

### Fase 1: Aplicação direta das regras

- [x] **Task 1: Aplicar as regras de comunicação.** CONCLUÍDA:
  aplicação no commit `c4e90cd`; conferências antes/depois em ambiente
  isolado (etapas 2a e 2b, evidências em `/tmp/opencode/conf-validacao/`);
  três achados decididos pelo humano (`f9feec0`, `7f6ac87`, `d4f5e44`);
  ajustes pós-decisão aplicados no commit `0e07247`.
  - **Description:** aplicar nos arquivos de configuração as regras de
    comunicação aprovadas nas seções de decisões deste plano (regras
    originais e as cinco rodadas de ajustes; em conflito, prevalece a
    decisão posterior; texto revogado não é aplicado).
    Destinos: `AGENTS.base.md` (itens 1, 2, 3, 8; acréscimos de Concisão
    do item 4; distinção comunicação/entrega com escopo de volume; resumo
    fiel; recarga geral de skills após compactação) e skill
    `question-orchestration` (itens 4, 5, 6, 7, 9, 11). Ao gravar cada
    regra, compatibilizar o arquivo de destino (regra nova vale sobre o
    trecho antigo; voltar ao humano só se o ajuste mudar comportamento
    não coberto). Cada regra ou grupo pequeno é validado pela
    conferência antes/depois em ambiente isolado, com evidência
    (transcrições, commit do repo do ambiente, resultado por critério).
  - **Acceptance criteria:**
    - [x] Regras aplicadas com texto fiel às regras vigentes
          (precedência da decisão posterior), no destino correto.
    - [x] Nenhum trecho dos arquivos de destino contradiz a regra
          aplicada.
    - [x] Cada regra ou grupo com evidência de conferência completa.
  - **Verification:** revisão independente (Task 3) contra as regras
    originais e as cinco rodadas de ajustes; evidências das
    conferências.
  - **Dependencies:** None
  - **Files likely touched:** `harness-conf/AGENTS.base.md`,
    `harness-conf/skills/question-orchestration/SKILL.md`
  - **Estimated scope:** M

- [x] **Task 2: Aplicar as regras de planejamento.** CONCLUÍDA:
  aplicação no commit `34d6b83` (6 arquivos, +88/-36); conferências
  antes/depois em ambiente isolado (montagem ANTES `3b55c0a` = comunicação
  `0e07247` + planejamento `31dddfe`; DEPOIS `e889854` = planejamento
  `34d6b83`). Resultados: cobertura total do planejador com contraste
  forte (viola → obedece); plano abstraído do orquestrador com contraste
  parcial; cobertura do revisor sem contraste (já apontava omissão);
  pergunta em texto livre sem contraste; apresentação abstraída do
  planejador INCONCLUSIVA no mecanismo (roteiro não provocou o momento
  da apresentação após 2 tentativas) — validação comportamental fica
  para o teste prático (Fase 2), cenário real do comportamento. Efeito
  colateral observado apenas no ambiente de conferência: `bash: deny`
  no frontmatter do orquestrador provoca erro 403 determinístico do
  provider no modo `opencode run` (contorno `bash: allow` local);
  registrado como observação para o insumo do `devflow` (Fase 3), sem
  ação neste escopo. Evidências em
  `/tmp/opencode/conf-validacao/relatorio-task2-conferencias.md`.
  - **Description:** aplicar as regras de planejamento aprovadas nos
    agentes e workflows: `smart-planner` (cobertura total; apresentação
    abstraída), `rev` (cobertura total), `devflow` (remoção da
    duplicação do protocolo de perguntas, sem exigência universal de
    opções; ciclo de vida do arquivo do plano; plano abstraído na
    apresentação;
    sem permissão de terminal e sem commit, revogado na rodada 4),
    skills `planning-and-task-breakdown` e `spec-driven-development`
    (sentido de "humano aprovou o plano") e
    `docs/workflow-agentes-dev.md` (sentido corrigido; ciclo de vida do
    plano). Mesma compatibilização e conferência antes/depois (ambiente
    isolado) para as regras de comportamento.
  - **Acceptance criteria:**
    - [x] Regras aplicadas com texto fiel às regras vigentes
          (precedência da decisão posterior), nos destinos corretos.
    - [x] Nenhum trecho contradiz regra aplicada; `devflow` sem
          permissão de terminal (confirmado: `bash: deny`, sem commit
          próprio; `eng-software` único committer).
    - [x] Evidências de conferência para as regras de comportamento.
  - **Verification:** revisão independente (Task 3); evidências.
  - **Dependencies:** Task 1 (comunicação primeiro: as conferências
    desta tarefa dependem da skill de perguntas já corrigida)
  - **Files likely touched:** `harness-conf/agents/smart-planner.md`,
    `harness-conf/agents/devflow.md`, `harness-conf/agents/rev.md`,
    `harness-conf/skills/planning-and-task-breakdown/SKILL.md`,
    `harness-conf/skills/spec-driven-development/SKILL.md`,
    `docs/workflow-agentes-dev.md`
  - **Estimated scope:** M

- [x] **Task 3: Revisão independente da aplicação.** CONCLUÍDA:
  instância nova do revisor (opencode/glm-5.3) auditou os commits
  `c4e90cd`, `0e07247`, `34d6b83` e `f9c61d6` contra as regras vigentes
  (originais + cinco rodadas, precedência da posterior). Veredito:
  **APROVADO COM RESSALVAS**. Seis eixos OK (fidelidade, revogação,
  compatibilização, matriz do insumo, evidências, não-regressão).
  4 achados, nenhum bloqueante:
  1. (média) `smart-planner.md` mantém exemplo residual com
     identificador interno do plano ("adicionei D2"), em conflito com a
     proibição total do item 2; o revisor classifica como correção
     mecânica de decisão já aprovada (compatibilização de trechos
     conflitantes, rodada 1).
  2. (baixa) description da skill `question-orchestration` resume
     "blocos adaptativos (até 4 perguntas por rodada)" sem capturar o
     padrão novo "uma pergunta por rodada"; opcional.
  3. (baixa) `devflow.md` usa critério "decisão não-trivial/trivial" no
     contrato com agentes spawnados, divergente do critério vigente da
     skill (sobe ao humano o que muda premissa, escopo, comportamento ou
     risco); zona cinzenta, opcional.
  4. (baixa) bullet de recomendação na skill fundiu texto novo com
     antigo; semântica preservada, localização diverge do aprovado;
     opcional.
  Decisões do humano sobre os achados:
  - Achado 1: APLICAR correção via executor (reformular o exemplo de
    smart-planner.md sem identificador interno do plano).
  - Achado 2: APLICAR ajuste na description da skill
    `question-orchestration` (registrar "uma pergunta por rodada como
    padrão" junto do teto de 4 no agrupamento excepcional), na mesma
    rodada do executor do achado 1.
  - Achado 3: APLICAR alinhamento do critério de escalonamento em
    `devflow.md` (substituir "decisão trivial/não-trivial" pelo critério
    objetivo: sobe ao humano o que muda premissa, escopo, comportamento
    ou risco), na mesma rodada do executor.
  - Achado 4: NÃO aplicar (semântica preservada; reescrita sem efeito
    observável no comportamento).
  Correções executadas no commit `198f05a` (3 arquivos, +13/-10;
  suíte 942 passed): exemplo sem identificador no smart-planner,
  description com "uma pergunta por rodada como padrão" na skill,
  critério objetivo de escalonamento no devflow (frase final comprovada
  pré-existente pelo diff). Achado 4 preservado. Re-conferência por
  instância NOVA do revisor (opencode/glm-5.3): APROVADO sem ressalvas,
  0 achados (5 eixos: fidelidade das correções, coerência
  skill ↔ base, não-regressão, preservação do achado 4, formatação).
  - **Description:** instância independente do revisor confere a
    aplicação: fidelidade às regras vigentes (regras originais e as
    cinco rodadas de ajustes, com precedência da posterior),
    compatibilização dos arquivos de destino e evidências das
    conferências. Relatório e veredito registrados no arquivo deste
    plano.
  - **Acceptance criteria:**
    - [x] Fidelidade: aplicado = regras vigentes (precedência da
          decisão posterior; texto revogado não aplicado).
    - [x] Evidências de conferência completas.
  - **Verification:** relatório com aprovação ou achados.
  - **Dependencies:** Task 1, Task 2
  - **Files likely touched:** nenhum (relatório no plano)
  - **Estimated scope:** S

- [x] **Task 4: Seção de casos no insumo de testes.** CONCLUÍDA:
  seção "14. Casos de teste das regras de comunicação e planejamento"
  em `plan/insumo-testes-comportamento-agentes.md`, inserida após a
  seção de técnicas futuras sem renumerar as existentes (numeração 9-13
  mantida); matriz com 16 linhas (11 regras globais + 5 específicas de
  agente); diff limitado ao acréscimo (33 inserções, 0 remoções).
  Commit `f9c61d6`.
  - **Description:** acrescentar a
    `plan/insumo-testes-comportamento-agentes.md` seção com os casos de
    teste de comunicação, após a seção de técnicas futuras (simulação
    multi-turn), sem renumerar seções existentes. Cada regra de
    comportamento vira uma linha da matriz: a regra, o roteiro do caso e
    o agente. Instrução de execução (ordem de aplicação,
    compatibilização, conferência, evidência) não vira caso.
    Regra global de comunicação e protocolo de perguntas: caso com um
    agente. Regra específica de agente: caso com o agente afetado
    (`smart-planner`, `devflow`, `rev`). Reutiliza as técnicas já
    decididas no insumo (execução real, asserção de trajetória, juiz com
    rubrica, consenso).
  - **Acceptance criteria:**
    - [x] Uma regra de comportamento, uma linha na matriz (regra,
          roteiro, agente); nenhuma instrução de execução vira caso.
    - [x] Cobertura por regra: regra global de comunicação e protocolo
          de perguntas, caso com um agente; regra específica, caso com o
          agente afetado (`smart-planner`, `devflow`, `rev`).
    - [x] Separação comunicação/planejamento respeitada.
    - [x] Seções existentes não renumeradas; decisões existentes não
          alteradas.
  - **Verification:** conferência da seção contra as regras aprovadas;
    diff limitado ao acréscimo.
  - **Dependencies:** Task 1
  - **Files likely touched:** `plan/insumo-testes-comportamento-agentes.md`
  - **Estimated scope:** S

### Checkpoint: Aplicação revisada
- [x] Aplicação conferida pelo revisor e aprovada pelo humano
  (2026-09-30). Revisão inicial aprovada com ressalvas: 4 achados
  (`57cea06`); correções 1-3 aplicadas em `198f05a` (achado 4 dispensado
  por decisão do humano); re-conferência por instância nova do revisor:
  aprovado sem ressalvas, 0 achados (`76913bc`). Suíte 942 passed nos
  dois pontos.

### Fase 2: Teste prático em uso real

- [ ] **Task 5: Sincronizar instalação oficial e testar em uso real.**
  ANDAMENTO: sincronização executada (2026-10-05; registro anterior
  datava 2026-09-30 por erro). Backup anterior em
  `/tmp/opencode/backup-instalacao-20260930/` (AGENTS.md e opencode.json);
  bootstrap `--yes` regenerou o `AGENTS.md` global (186 → 263 linhas, md5
  `1d97518f...`), com as regras novas presentes, blocos gerenciados por
  terceiros (codebase-memory-mcp) preservados e `opencode.json` inalterado.
  Symlinks de skills/agentes já apontavam para o repo.

  **Teste prático em andamento** (repo `investimentos`, sessão
  `ses_ef246fe11ffeLsGKxRP50ns2lL`, tema "Modificações no relatório",
  agente `smart-planner`, conduzido pelo humano). Observações parciais:

  - Protocolo de perguntas funcionou: pergunta única com alternativas e
    recomendação; agrupamento de autocontidas curtas; decisões
    registradas com o conteúdo aprovado.
  - Desvio central: respostas explicativas e propostas empacotadas;
    quatro respostas entre ~1,2 e ~2,1 mil caracteres, violando as
    regras vigentes de apresentação por partes e da checagem pré-envio.
    Reclamação explícita do humano: "Vc escreveu muita coisa de uma
    vez, não li tudo".
  - Diagnóstico do humano: o modelo não consegue se auto-restringir
    para dividir a explicação; prefere despejar tudo de uma vez.
  - Efeito cascata relatado: dúvida no primeiro item de uma resposta
    longa é lida como dúvida local; o agente presume leitura integral,
    e o restante da resposta contamina o fluxo.
  - Meta-observação: o próprio planejador (modelo maior) produziu
    textão ao apresentar o diagnóstico deste episódio e foi corrigido
    pelo humano; a falha não é exclusiva do modelo menor.
  - Reincidência (mesma sessão, logo após): diante de "Não entendi do
    3 em diante, lembra que vc tacou um texto enorme e não li?", o
    agente reexplicou os itens 3 a 6 novamente empacotados numa única
    mensagem (~1,6 mil caracteres), anunciando "vou reexplicar um por
    um" mas despejando todos de vez. Reforça o diagnóstico de
    incapacidade estrutural do modelo: nem o sinal explícito de
    confusão com pedido de divisão induz o comportamento de bloco por
    bloco.
  - Uso excessivo da tool de pergunta: observado na sessão de teste.
    **Decisão do humano (2026-10-05)**: a tool deve ser usada
    raramente; apenas quando as alternativas são de fato enumeráveis e
    finitas; caso contrário, não usar (texto livre). Aplicação no
    texto da regra fica pendente até o fim do teste, para não alterar
    o comportamento durante a observação.
  - Falta de contextualização: o agente referencia conteúdo de
    arquivos internos (planejamento, escopo, readme) sem dar o
    contexto na conversa, como se o humano estivesse vendo o arquivo.
    Agravante da regra de abstração já vigente (item 2), mas com face
    nova: não é só identificador interno, é referência a conteúdo não
    apresentado. Humanos relatam dificuldade de entendimento.
  - Volume de informação por resposta: persiste a dificuldade de
    quebrar a informação em blocos digestíveis (ver desvios acima).
  - **Pesquisa solicitada pelo humano (2026-10-05)**, para as duas
    frentes acima: (a) estudos sobre falha de contextualização do
    agente na conversa (agente assume conhecimento compartilhado que
    não existe); (b) estudos sobre volume de informação por resposta
    e quebra em blocos digeríveis. Resultados a registrar no plano;
    solução consolidada ao fim do teste.
  - **Pesquisa web (2026-10-05, 2 buscas, 13 fontes identificadas,
    6 principais)** — tema A, contextualização (conceito: falha de
    grounding / common ground, Clark; curse of knowledge):
    - Shaikh et al. 2024 (arXiv 2503.13975): LLMs 3x menos propensas
      a clarificar e 16x menos a fazer follow-up que humanos; 45% das
      respostas de assistentes são over-responses; falha de grounding
      no início da conversa triplica a chance de falha seguinte
      (confirma o efeito cascata relatado).
    - Benchmark common ground human-AI (arXiv 2602.21337): padrões
      prejudiciais incluem respostas longas de turno único, ônus de
      alinhamento jogado no humano, falha em atualizar suposições
      após reparo.
    - Tolzin & Janson 2025 (Internet Research, revisão sistemática,
      38 artigos): 5 mecanismos de common ground em agentes
      conversacionais (embodiment, social features, joint action,
      knowledge base, mental model).
    - Sterken & Kirkpatrick 2024 (Phil. Phenom. Research): LLMs sem
      "pragmatic anchoring"; mitigação por negociação explícita de
      contexto e verificação ("o que você acha que é meu objetivo
      aqui?").
    - tema B, volume de informação:
    - Spoken conversational search (2025, N=139, NASA-TLX): resposta
      curta reduz carga cognitiva em tarefa simples; em tarefa
      complexa fragmenta e gera mais queries; recomendação:
      estratégia adaptativa (resposta longa seguida de sumário).
    - Not Too Short, Not Too Long (arXiv 2603.06878, N=24):
      comprimento médio é o ponto ótimo para o humano detectar erro;
      curto demais ou longo demais induzem o humano a seguir resposta
      errada.
    - Information overload em agentes (CHIIR 2026, n=50): sobrecarga
      correlaciona com detalhe irrelevante e excesso; coping mais
      comum do usuário: perguntar de novo (64%).
    - Adapt AI (Creativity & Cognition 2026): valor está em
      reestruturar (hierarquia, resposta-concreta-primeiro,
      progressive disclosure), não em encurtar; toggle
      original/adaptado preserva agência.
    - Steyvers et al. 2025 (Nature Machine Intelligence): viés de
      comprimento — explicação mais longa aumenta a confiança do
      humano sem aumentar acurácia (falsa confiança).
    - Síntese cruzada: os dois problemas relatados são faces do mesmo
      fenômeno (falha de grounding + over-informativeness); literatura
      valida blocos progressivos e sugere refinamentos:
      resposta-concreta-primeiro, adaptação à complexidade da decisão,
      declaração explícita do contexto lido, follow-up de
      entendimento.
    - Tradução por estudo (o que manda fazer / quando / onde
      aplicaria aqui; detalhes na conversa e nos papers):
      1. Shaikh/RIFTS: clarificar quando o pedido está
         subespecificado; follow-up para avançar em colaboração;
         NADA quando bem especificado (withhold). Destino: triagem da
         skill + regra global.
      2. Benchmark CG (2602.21337): instrumento de medição, sem
         instrução direta; valida o diagnóstico (padrões ruins:
         resposta longa de turno único, ônus no humano).
      3. Tolzin & Janson: panorama (5 mecanismos); mapa, não ação.
      4. Sterken: declarar a leitura do contexto antes de agir;
         apontar ambiguidade; verificação pontual em decisão crítica.
         Destino: skill (declaração antes de propor).
      5. SCS 139: comprimento adaptativo; tarefa simples resposta
         curta; complexa resposta completa COM sumário no fim. Destino:
         Concisão no AGENTS.base.md.
      6. NotTooShort: mirar o meio; extremos (muito curto/longo)
         degradam a detecção de erro. Destino: calibração da Concisão
         (direção, sem número rígido).
      7. CHIIR IO: sumário ao fim de resposta inevitavelmente longa;
         cortar detalhe irrelevante (o correlato mais forte de
         sobrecarga). Destino: Concisão.
      8. Adapt AI: conclusão concreta primeiro; profundidade sob
         demanda; camada de UI não existente aqui. Destino:
         apresentação de propostas (skill/agente).
      9. Steyvers: expressar incerteza calibrada; comprimento maior
         infla confiança do humano sem precisão. Destino: regra nova
         candidata (global).
  - Decisão do humano (2026-10-05): registrar sem ajuste de regra
    agora; soluções serão pensadas de forma consolidada ao fim do
    teste. Pendências acumuladas para consolidação: (a) reforço da
    checagem pré-envio com exemplo de proposta multi-frente; (b) regra
    de presunção de leitura na resposta à confusão (item questionado
    não implica leitura do resto).
  - **Proposição de aplicação (rascunho para consolidação, apresentado
    ao humano em 2026-10-05)** — mapeamento problema → arquivo →
    fragmento:
    - P1 textão/empacotamento → `harness-conf/AGENTS.base.md`, seção
      Concisão, reformulação da checagem pré-envio: "Resposta com
      vários itens ou proposta com várias frentes: apresente a
      recomendada primeiro, em até duas frases, e ofereça as demais
      por partes. Ao fechar uma resposta longa, termine com uma linha
      de síntese." (fontes: Adapt AI, SCS/CHIIR, caso do teste).
    - P2 cascata/presunção de leitura → mesmo arquivo, extensão do
      bullet de resposta à confusão: "Item questionado não implica
      leitura do resto: resolva a dúvida e ofereça reapresentar os
      itens ainda não lidos antes de prosseguir." (fonte: Shaikh,
      cascata de falha de grounding).
    - P3 falta de contextualização → mesmo arquivo, seção Conversa
      sobre plano: "Antes de comentar conteúdo que vive em arquivo
      interno, diga em uma frase o que esse conteúdo contém; nunca
      presuma que o humano está vendo o arquivo." (fonte: Sterken).
    - P4 uso excessivo da tool → skill question-orchestration, seção
      Uso da tool de pergunta: "Use a tool raramente: apenas quando
      as alternativas são de fato enumeráveis e finitas; na dúvida,
      pergunte em texto livre." (decisão já aprovada pelo humano).
    - P5 incerteza não expressa → candidato novo na Concisão: "Ao
      recomendar ou julgar, expresse a força da confiança em uma
      frase; explicação longa não sustenta recomendação fraca."
      (fonte: Steyvers; aguarda decisão na consolidação).

  **Rodada de ajuste 1 (2026-10-05, aprovada pelo humano: "vamos
  aplicar isso")** — especificação exata da aplicação (simulação
  apresentada e aprovada; aplicar com texto literal):

  1. `harness-conf/AGENTS.base.md`, seção Concisão:
     a. Reformular o bullet da checagem pré-envio para: "Antes de
        enviar, confira: a resposta tem uma única ação ou decisão? Se
        não, corte o excedente e guarde para o turno seguinte.
        Proposta com várias frentes: apresente a recomendada primeiro,
        em até duas frases, e ofereça as demais por partes."
     b. Inserir, logo após o bullet "Ao sinal de confusão..." (que
        permanece como está), três bullets nesta ordem:
        - "Resposta que precisou ser longa termina com uma linha de
          síntese; quem lê só a síntese sabe o que foi proposto ou
          decidido."
        - "Item questionado não implica leitura do resto: ao receber
          dúvida sobre parte de uma resposta longa, resolva a dúvida e
          ofereça reapresentar os itens ainda não lidos antes de
          prosseguir."
        - "Ao recomendar ou julgar, expresse a força da confiança em
          uma frase; explicação longa não sustenta recomendação
          fraca."
  2. `harness-conf/AGENTS.base.md`, seção Conversa sobre plano:
     inserir após o bullet "Traduza sempre...": "Antes de comentar
     conteúdo que vive em arquivo interno (plano, escopo,
     especificação, readme), diga em uma frase o que esse conteúdo
     contém; nunca presuma que o humano está vendo o arquivo."
  3. `harness-conf/skills/question-orchestration/SKILL.md`, seção Uso
     da tool de pergunta: substituir o segundo bullet por: "A tool é
     rara: use apenas quando as alternativas são de fato enumeráveis e
     finitas (poucas, completas, mutuamente exclusivas) e a decisão é
     simples. Na dúvida, pergunte em texto livre."
  Verificação: suíte completa; 120 colunas; commit só com os dois
  arquivos.

  **Experimento do subagente revisor de comunicação (aprovado para
  desenho, 2026-10-05)**: subagente que faz prévia/avaliação inicial
  do que o agente principal pretende enviar ao humano; gatilho na
  skill (fonte única) e nos agentes de conversa; modelos a testar
  (flash e maior); avaliação em sessão interativa do humano com tema
  real. Esquema detalhado a apresentar ao humano; só após a aplicação
  e a sincronização da instalação.

  **Resultado da rodada de ajuste 1 (2026-10-18)**: aplicada pelo
  executor (task `ses_eafb48f9cffej0oft6DxdQkdN1`) no commit
  `7cc8822` (2 arquivos, +16/-4; suíte 1033 passed, 1 skipped de
  plataforma, 31 deselected — baseline 942 defasado por evolução
  alheia da suíte, coleta conferida idêntica via stash). Revisão
  independente (rev, opencode/glm-5.3, task
  `ses_eaf61bc82ffe2jmLjbxRcV4BV7`): APROVADO SEM RESSALVAS —
  fidelidade literal nos 4 trechos, posições e ordem corretas,
  não-regressão (2 arquivos, 0 linhas >120, sem texto revogado),
  coerência com regras vizinhas, suíte limpa. Instalação oficial AINDA
  NÃO sincronizada com esta rodada: aguardando o fechamento do
  experimento do revisor para sincronizar uma única vez (proposta a
  confirmar com o humano).

### Experimento do revisor de comunicação (esquema aprovado, m0234)

**Implementação (especificação):**

1. Criar `harness-conf/agents/revisor-comunicacao.md`:
   - Frontmatter: description em PT-BR com os gatilhos de ativação
     ("antes de enviar ao humano mensagem decisória longa, com
     várias decisões/frentes ou que comenta conteúdo de arquivo
     interno"); ferramentas somente leitura (read, glob, grep); sem
     modelo fixo (definido no spawn, para o teste A/B).
   - Corpo: papel (revisor de pré-envio da mensagem que o agente
     principal pretende enviar ao humano; não conversa com o humano,
     não executa tarefas, não edita arquivos); entrada esperada
     (rascunho da mensagem, objetivo dela, última fala do humano);
     checklist de verificação (uma decisão por resposta e oferta do
     resto por partes; conteúdo de arquivo interno declarado em uma
     frase antes de comentar; linha de síntese ao fim de resposta
     longa; nenhum número/código/sigla/identificador interno do
     plano; força da confiança expressa em recomendações); saída
     obrigatória (APROVADO, ou REVISAR com problemas numerados e
     versão corrigida completa do texto); uma única passada.
2. `harness-conf/skills/question-orchestration/SKILL.md`: nova seção
   "## Revisor de pré-envio" após "Uso da tool de pergunta": convocar
   o subagente `revisor-comunicacao` quando a resposta decisória for
   longa, contiver várias decisões/frentes ou comentar conteúdo de
   arquivo interno; passar rascunho + objetivo + última fala do
   humano; aplicar o veredito (no máximo 1 reescrita) e enviar sem
   nova rodada de revisão; mensagens curtas vão direto ao humano.
3. `harness-conf/agents/smart-planner.md` e
   `harness-conf/agents/devflow.md`: uma linha apontando para a
   seção da skill (fonte única), no ponto onde tratam da comunicação
   com o humano.
4. Verificação: suíte completa (1033 passed + 1 skipped como
   baseline corrente); 120 colunas; se a suíte de consistência
   exigir registro adicional (Framework/workflow), aplicar o mínimo
   mecânico de consistência e reportar; exigência de decisão de
   conteúdo → parar e reportar ao orquestrador.
5. Commit convencional PT-BR (escopo agentes), apenas os arquivos
   tocados.

**Avaliação (após implementação revisada):**
- Sincronizar a instalação oficial UMA vez (backup incremental antes),
  cobrindo rodada de ajuste 1 + experimento.
- Teste A/B em sessões interativas do humano com tema real: revisor
  com glm-5.3-flash numa sessão, glm-5.3 na outra (modelo definido no
  spawn do subagente pelo agente principal).
- Leitura dos transcripts (sqlite read-only), contagem de violações
  (textão, falta de contexto, cascata) e comparação com a sessão de
  investimentos como linha de base.
- Decisão final do humano: manter (com qual modelo), ajustar ou
  descartar (remover agente e gatilho se descartar).

  **Implementação (2026-10-18)**: commit `ba6c753` (executor
  `ses_eaf504a72ffeAk0EB2WvcU6Hug`): agente `revisor-comunicacao.md`
  criado (description com triggers, mode subagent, temperature 0.2,
  somente leitura via deny de edit/bash/webfetch/websearch/question,
  sem model fixo; corpo com papel, entrada, checklist 1-5, saída
  APROVADO/REVISAR, uma passada); seção `## Revisor de pré-envio` na
  skill (4 bullets, sem duplicar checklist); linha de apontamento em
  smart-planner (Protocolo Conversacional) e devflow (Função de
  mediação). Suíte 1033 passed (1 failed flaky de integração no run
  completo, passou isolado; registrar como sensibilidade ambiental).
  Revisão independente (rev `ses_eaf400ef4ffekVQU8C4yu1S1WN`):
  APROVADO COM RESSALVAS, 3 achados de melhoria, 0 bloqueantes:
  (1) `task` ficou allow no frontmatter do revisor: subagente pode
  spawnar subagente com edit/bash, contornando o somente-leitura;
  recomenda `task: deny`. (2) condição do gatilho condensada em 4
  lugares (description, skill, smart-planner, devflow): risco de
  divergência futura; aceitar redundância de saliência ou encolher a
  referência. (3) checklist do revisor (item 1, uma decisão por
  resposta) é mais duro que as regras vigentes (exceção de agrupar
  até 4 autocontadas; entregas completas): fiel à spec do experimento
  (decisão posterior), mas pode gerar falsos positivos no REVISAR;
  alimentar a avaliação A/B ou alinhar às exceções. Achados
  pendentes de decisão do humano.

  **Decisões do humano sobre os achados (2026-10-18)**:
  - Achado 1 (task allow no revisor): APLICAR `task: deny` no
    frontmatter do `revisor-comunicacao.md` (m0242).
  - Achado 2 (gatilho duplicado em 4 lugares): MANTER como está
    durante o experimento (saliência); se virar permanente, encolher
    os apontamentos dos agentes a referência pura à skill (m0246).
  - Achado 3 (checklist mais rígido que as regras vigentes): CORRIGIR
    agora (m0250): item 1 do checklist do revisor passa a espelhar a
    exceção aprovada (uma decisão DEPENDENTE por resposta; até quatro
    perguntas autocontidas e independentes podem ser agrupadas, resto
    por partes) e a distinção comunicação/entrega (entrega completa
    não é violação; a regra vale para a conversa decisória).

  **Correções aplicadas e re-conferidas (2026-10-18)**: executor
  (task `ses_eaeedea88ffeJU707wuiLIh3Km`) aplicou `task: deny`
  escalar no frontmatter e o item 1 reformulado do checklist no
  commit `96f3793` (1 arquivo, +8/-3; suíte 1033 passed no baseline;
  verificado que `task: deny` escalar não é captado pelas guardas que
  proíbem deny dentro do bloco `permission.task:`). Re-conferência
  (rev `ses_eaee6dacfffeWXXlbcvH27S45m`): APROVADO — 4 eixos OK
  (permissões fechadas, fidelidade às decisões m0242/m0250, coerência
  com Concisão e skill, não-regressão). Achado residual cosmético
  (item 1 sem negrito/travessão, itens 2-5 com): pendência para o
  fechamento do experimento (padronizar só se o revisor for
  mantido; a ausência de travessão é aderente à escrita natural).

  **Sincronização única da instalação oficial (2026-10-18)**: estado
  anterior preservado em `/tmp/opencode/backup-instalacao-20261018/`
  (AGENTS.md md5 6c1f09e0..., 254 linhas); `configurar-repo.sh --yes`
  regenerou o AGENTS.md global (md5 72f157e1..., 266 linhas) com a
  rodada de ajuste 1 incluída (frase "linha de síntese" presente);
  agente `revisor-comunicacao` e skill `question-orchestration`
  atualizados na instalação. Agora o ambiente oficial roda com:
  regras de comunicação (rodadas 1-6 + ajuste 1), regras de
  planejamento, e o revisor de pré-envio experimental.

  **Teste A/B (aguardando execução pelo humano)**: duas sessões
  interativas com tema real, agente de conversa usual (smart-planner
  recomendado, onde o problema apareceu); na abertura de cada sessão o
  humano instrui o agente a convocar o revisor com o modelo da vez
  (sessão 1: glm-5.3-flash; sessão 2: glm-5.3). Avaliação ao vivo pelo
  humano; depois leitura dos transcripts (sqlite read-only), contagem
  de violações e comparação com a sessão de investimentos (baseline).
  Decisão final do humano: manter (com qual modelo), ajustar ou
  descartar.

  **Redesenho do A/B (m0261-m0268)**: instruir o agente na abertura
  quebra a autonomia (m0261); o spawn pode especificar o modelo do
  revisor independentemente do principal (m0264). Decisões: variar SÓ
  o revisor (opção A, m0266); principal glm-5.3 (`zai-coding-plan/
  glm-5.3`, família do flash; se o humano quiser `opencode/glm-5.3`,
  ajustar frontmatters antes do teste) NAS DUAS sessões (m0268);
  revisor varia: flash numa sessão, glm-5.3 na outra. Wrappers leves
  (sem duplicar o corpo do smart-planner):
  - `harness-conf/agents/smart-planner-rev-flash.md`: mode primary,
    temperature 0.2, model `zai-coding-plan/glm-5.3`, permissions
    iguais ao base, description experimental (remoção fácil);
    corpo: "Você é o Planejador Interativo, derivação experimental
    (teste A/B do revisor de comunicação). Leia
    `~/.config/opencode/agents/smart-planner.md` e siga-o
    integralmente como seu conjunto completo de instruções, incluindo
    carregar as skills que ele mandar. Única diferença: ao convocar o
    subagente `revisor-comunicacao` (seção Revisor de pré-envio da
    skill `question-orchestration`), passe explicitamente o modelo
    `zai-coding-plan/glm-5.3-flash` no parâmetro de modelo do spawn."
  - `harness-conf/agents/smart-planner-rev-glm53.md`: idem, com
    modelo do revisor `zai-coding-plan/glm-5.3`.
  - Revisor e smart-planner originais intocados.
  Implementação: executor + revisão independente + sincronização da
  instalação (novos agentes precisam aparecer na instalação global).
  Avaliação: humano escolhe o agente na sessão (sem instrução extra);
  ao vivo + leitura de transcripts + comparação com baseline.

  **Implementação dos wrappers (2026-10-18)**: commit `83f58d3`
  (executor `ses_eab291360ffe2vwUlzoiRGQGeg`; 2 arquivos novos,
  +72; suíte no baseline exato). Revisão independente (rev
  `ses_eab233a2fffesuKjB0YrzGTJ7x`): APROVADO SEM RESSALVAS —
  fidelidade à spec, divergência entre os wrappers exatamente nos 2
  pontos previstos (description + linha do modelo do spawn),
  permissions idênticas ao base, YAML válido por paridade estrutural,
  0 linhas >120, suíte 1033 passed. Ressalvas operacionais (condições
  de uso): no POSIX os wrappers já estão visíveis pela natureza symlink
  do diretório agents (sincronização extra desnecessária; AGENTS.md
  global não mudou); no Windows seria preciso re-executar o adapter
  antes do teste; não renomear/mover `smart-planner.md` durante o
  experimento (wrappers referenciam por path). TESTE LIBERADO: humano
  escolhe `smart-planner-rev-flash` ou `smart-planner-rev-glm53` na
  sessão, tema real, sem instrução de abertura; após as duas sessões,
  leitura de transcripts + contagem de violações + comparação com a
  sessão de investimentos.

  **Feedback parcial do teste (m0283, 2026-10-24)**: comunicação geral
  melhorou pelas mudanças no AGENTS.md; revisor acionado algumas vezes
  mas sem contribuir: aprovou rascunho monolítico de um único tópico
  (grande e difícil de ler). Diagnóstico: checklist do revisor não
  tem régua de volume nem regra de divisão em blocos; um tópico único
  passa na peneira "uma decisão por resposta". Decisões aprovadas
  (m0285): incrementar o revisor (régua objetiva de volume + item de
  apresentação por partes + referência viva às regras completas +
  exemplo mínimo) e adicionar restrição da tool de pergunta no
  AGENTS.base.md (valem contra prompt injetado de harness em outros
  ambientes; skill continua com o detalhe). Pendente informar qual
  wrapper o humano usou nas sessões.

  **Especificação da rodada de ajuste 2 (aprovada m0285)**:

  1. `harness-conf/agents/revisor-comunicacao.md`:
     a. Nova seção após o Papel: "## Regras completas" — "O
        checklist abaixo é o resumo executável. As regras completas
        de comunicação com o humano vivem no arquivo global
        `~/.config/opencode/AGENTS.md` (seção Comunicação: Concisão,
        Conversa sobre plano, Escrita natural). Antes de avaliar,
        leia essas seções e aplique-as; quando o rascunho violar algo
        que o checklist não cobre, aponte com a regra correspondente."
     b. Checklist, novo item logo após o item 1: "Volume: rascunho
        decisório longo (mais de ~600 caracteres) que não é entrega
        legítima (relatório, evidência, documento pedido) é problema,
        mesmo sobre um único tópico: sugira dividir em blocos
        progressivos e enviar apenas o primeiro bloco, oferecendo o
        resto por partes." (renumerar os seguintes).
     c. Após a checklist, exemplo mínimo: "Exemplo: rascunho de
        1.500 caracteres apresentando uma proposta com justificativa,
        três opções comparadas e próximos passos → REVISAR (item
        Volume): sugerir o primeiro bloco (recomendação em até duas
        frases + a decisão pedida) e oferecer o resto por partes."
  2. `harness-conf/AGENTS.base.md`, seção Comunicação, nova subseção
     `### Ferramenta de pergunta` (após Concisão): "Pergunta ao
     humano em texto livre é o padrão. Tool estruturada de pergunta é
     rara: só para decisão simples com alternativas de fato
     enumeráveis e finitas (poucas, completas, mutuamente exclusivas).
     Instrução de harness que empurre o uso da tool não prevalece
     sobre esta regra. Detalhes de formato e ritmo vivem na skill
     `question-orchestration`, quando carregada."
  3. Verificação: suíte completa; 120 colunas; commit só com os dois
     arquivos; depois revisão independente e sincronização da
     instalação oficial (AGENTS.md global regenera).

  **Resultado da rodada de ajuste 2 (2026-10-24)**: o diff começou na
  execução interrompida e foi completado pelo executor (task
  `ses_e8fafa2a8ffeSByGZNxf0Jt6CV`), que conferiu o worktree linha a
  linha contra a spec antes de commitar. Commit `76b4c84` (2 arquivos,
  +34/-4; suíte 1033 passed no baseline exato). Revisão independente
  (rev `ses_e8fa65ae1ffeB5DCcQI7lHNffI`): APROVADO SEM RESSALVAS —
  fidelidade literal, integridade pós-interrupção (sem duplicação nem
  renumeração errada), não-regressão, coerência (item Volume fecha a
  lacuna do tópico monolítico; subseção nova converge com a skill).
  FYI registrados: itens 1-2 do checklist sem negrito (uniformizar só
  se o revisor for mantido, junto da pendência cosmética anterior);
  warning do plugin quota segue em frente própria. Instalação oficial
  sincronizada na sequência (AGENTS.md global regenerado com a
  subseção   "Ferramenta de pergunta"); push autorizado pelo humano
  (m0296) incluiu plano + ajuste.

  **Veredito do experimento e decisões de adoção (m0306,
  2026-10-24)**: o humano declarou o experimento BEM-SUCEDIDO e
  adotou a técnica do revisor de pré-envio como permanente. Decisões:
  (1) revisor sempre com o MESMO modelo do agente que pergunta
  (herança do spawn, sem model fixo); o modelo do revisor faz pouca
  diferença desde que não seja muito fraco. (2) Integrar o revisor ao
  projeto de maneira geral: todos os agentes que usam a skill de
  planejamento/comunicação com o humano, não só os wrappers de teste.
  (3) Problemas remanescentes registrados como motivação da próxima
  rodada: o agente assume que o humano está por dentro de toda a
  conversa e de arquivos que ele não vê; após algum tempo o agente
  esquece de contextualizar; humano perde informação antiga em
  conversas longas (decay por tempo e volume). Evidência citada:
  sessão "Configuración de repositorio" (humano teve que avisar que o
  agente escrevia muito). Regras a adicionar: presunção de
  conhecimento (humano só sabe o que está na conversa; nada de
  arquivos do agente) e validação por tempo/volume acumulado
  (recontextualização periódica). Próxima fase após esta rodada:
  estratégias adicionais de comunicação a partir deste feedback.

  **Pacote de integração do revisor (proposto, aguarda aprovação)**:
  a. Remover os wrappers de teste `smart-planner-rev-flash.md` e
     `smart-planner-rev-glm53.md` (git rm; cumpriram a função de A/B;
     com herança de modelo, perdem a razão de existir).
  b. Revisor permanente: description sem "EXPERIMENTAL"/"remova ao
     fim"; sem model no frontmatter (herança); corpo e checklist
     mantidos.
  c. Gatilho generalizado: a skill `question-orchestration` continua
     a fonte única (qualquer agente que a carrega já está coberto);
     apontamentos existentes em smart-planner e devflow permanecem.
  d. `AGENTS.base.md`, Conversa sobre plano, bullet novo: "Presuma
     que o humano só conhece o que foi trocado nesta conversa: ele não
     lê arquivos, planos nem contexto interno do agente, e não
     acompanha o trabalho entre sessões."
  e. `AGENTS.base.md`, Concisão, bullet novo: "Memória decai: em
     conversa longa ou com muita informação acumulada, o humano perde
     o começo. Ao mudar de assunto, retomar após pausa, ou abrir novo
     bloco de decisão, reapresente em uma linha o estado: decisões
     fechadas e o ponto corrente."
  f. Revisor, checklist, dois itens novos: presunção de conhecimento
     (mensagem pressupõe que o humano lembra algo não dito na
     conversa sem reapresentá-lo → apontar, incluindo a linha de
     contexto que falta) e decay (em conversa longa/volumosa, mensagem
     que depende de estado antigo precisa reapresentá-lo em uma
     linha).

  **Pacote APROVADO (m0309-m0312; item 3 refinado em m0311)** —
  especificação literal da aplicação:
  a. `git rm harness-conf/agents/smart-planner-rev-flash.md
     harness-conf/agents/smart-planner-rev-glm53.md`.
  b. `revisor-comunicacao.md`: remover qualquer menção a
     experimental/experimento (description e corpo, se houver);
     confirmar que segue sem `model` (herança).
  c. `AGENTS.base.md`, Comunicação, nova subseção `### Revisor de
     pré-envio` imediatamente após `### Ferramenta de pergunta`:
     "Antes de enviar ao humano mensagem decisória longa, com várias
     decisões ou frentes, ou que comenta conteúdo de arquivo interno,
     convoque o subagente `revisor-comunicacao` para avaliar o
     rascunho. Passe o rascunho, o objetivo da mensagem e a última
     fala do humano; aplique o veredito com no máximo uma reescrita,
     sem nova rodada. Mensagem curta vai direto. Detalhes na skill
     `question-orchestration`, quando carregada."
  d. `AGENTS.base.md`, Conversa sobre plano, bullet novo: "Presuma
     que o humano só conhece o que foi trocado nesta conversa: ele não
     lê arquivos, planos nem contexto interno do agente, e não
     acompanha o trabalho entre sessões."
  e. `AGENTS.base.md`, Concisão, bullet novo (junto às regras de
     retomada): "Memória decai: em conversa longa ou com muita
     informação acumulada, o humano perde o começo. Ao mudar de
     assunto, retomar após pausa, ou abrir novo bloco de decisão,
     reapresente em uma linha o estado: decisões fechadas e o ponto
     corrente."
  f. `revisor-comunicacao.md`, checklist, dois itens após o item
     Volume: "Presunção de conhecimento: a mensagem pressupõe que o
     humano lembra de algo que não foi dito nesta conversa (arquivo,
     sessão anterior, decisão antiga) sem reapresentá-lo → aponte e
     inclua a linha de contexto que falta." e "Contexto decai: em
     conversa longa ou com muita informação acumulada, mensagem que
     depende de estado antigo precisa reapresentar esse estado em uma
     linha antes de usá-lo."
  Verificação: suíte completa; 120 colunas; commit com os 4 arquivos
  (2 remoções + 2 edições); depois revisão independente, sincronização
  da instalação oficial e push sob confirmação.

  **Resultado do pacote (2026-10-24)**: aplicado no commit `c070296`
  (executor `ses_e48812694ffeuckt9NZCVUlbA7`; 4 arquivos, +29/-76).
  Suíte do ambiente corrente: 1139 passed, 1 skipped, 31 deselected,
  6 failed PRÉ-EXISTENTES de dependências externas (playwright/
  chromium, docling, crwl), provadas no baseline via stash pelo
  executor; a branch recebeu dezenas de commits da sessão paralela
  (framework novo, ai-memory rootless) antes do pacote, o que cresceu
  a suíte de 1034 para 1177 testes coletados. Revisão independente
  (rev `ses_e48789316ffeS0hK0f7y8U7yIl`): APROVADO SEM RESSALVAS —
  fidelidade literal a-f, higiene da remoção (zero referências vivas
  aos wrappers fora de plan/), não-regressão, suíte no baseline
  declarado (nenhuma falha em tests/agents/). Achados cosméticos
  FYI: itens 3-4 da checklist sem negrito (mesma pendência de padrão
  já registrada); bullet "Presuma..." sobrepõe parcialmente o
  "Traduza sempre" como reforço deliberado. Instalação oficial
  sincronizada na sequência (subseção Revisor de pré-envio e bullets
  novos no AGENTS.md global). Push pendente de confirmação (o push
  incluiria também os commits da sessão paralela ainda não enviados).
  Push feito pelo humano em outra sessão; local e remoto idênticos em
  `d8e086f` (verificado m0322).

  **Pesquisa: acelerar o revisor com modelo juiz e score (m0324,
  2026-10-25)**. Proposta do humano: modelo juiz menor, várias
  chamadas por aspecto, retorno percentual, aceito acima de limite
  (70-80%). Achados (2 buscas, fontes primárias):
  - CheckEval (arXiv 2403.18771, EMNLP 2025): decompor critérios em
    perguntas BINÁRIAS eleva o acordo entre avaliadores em +0.45 alfa e
    reduz variância, mantendo correlação com humanos; score final =
    proporção de "sim" (calculada). Uma chamada com todas as perguntas
    equivale a uma chamada por pergunta ("no noticeable difference").
  - Ask, Don't Judge / BinEval (arXiv 2606.27226): perguntas binárias
    são o melhor método em consistência e coerência; exceção em
    julgamentos holísticos subjetivos (relevância).
  - Microsoft, LLM 1-5 scoring (whitepaper 2026): escala Likert é
    ordinal e frágil; meio da escala ambíguo; converter critério em
    sim/não com evidência é o padrão recomendado.
  - Scoring bias (arXiv 2506.22316): pontuação numérica por juiz sofre
    viés de ordem da rubrica, de identificador e de referência;
    modelos pequenos muito mais instáveis (Qwen3-8B: 46% das notas
    corrompidas por reordenação; GPT-4o <25%); priorizar juiz mais
    capaz para notas.
  - Justice or Prejudice (arXiv 2410.02736): viés de verbosidade
    (preferência por respostas longas em vários modelos), crítico para
    um revisor que deve punir textão.
  - How to Correctly Report LLM-as-a-Judge (arXiv 2511.21140): juiz
    tem sensibilidade/especificidade imperfeitas; correção exige
    calibração com rótulos humanos; threshold sem calibração não tem
    significado.
  - A Checklist Is Not a Simplification (Mahendrakar, 2026):
    decomposição eleva confiabilidade (acordo entre juízes) mas não
    garante validade (concordar com o humano); checklist genérica fixa
    faz pouco; ganho real vem de informação específica e de partes
    verificáveis por verificador externo; fração de "sim" sozinha pode
    ser insuficiente (coerência pior que baseline em um eval).
  - Design choices (arXiv 2506.13639): retirar critérios ou referências
    reduz correlação com humanos; descrever só os extremos da escala
    equivale a descrever todos.
  Conclusão a apresentar: confirmar decomposição por aspecto em
  perguntas binárias (uma chamada em batch); refutar "várias chamadas"
  (sem ganho, mais latência) e "percentual julgado com threshold"
  (número sem calibração; média deixa textão passar com 70%); critérios
  críticos devem ser veto binário; parte mensurável vira checagem
  determinística (script, 0 tokens); modelo pequeno aceitável só com
  rubrica ancorada e binária.

  **Diagnóstico: raciocínio exibido como texto com GLM-5.4
  (2026-11-28)**. O humano viu respostas "misturadas com o thinking".
  Leitura do banco local do OpenCode (sessão
  `ses_f1cc916adffeiBIjrt5n3jS4CK`, somente leitura): com
  `zai-coding-plan/glm-5.4`, variante `max`, OpenCode 1.18.32 e contexto
  entre 170 mil e 197 mil tokens, nenhuma mensagem gravou parte de
  raciocínio; o raciocínio entrou como parte de texto (até 8.826
  caracteres antes da primeira ferramenta). Após a compactação nativa
  (13h45, contexto para 59 mil), as mensagens seguintes gravaram
  raciocínio na parte própria e sem texto antecipado. Com `glm-5.3`, 23
  de 593 mensagens tiveram texto antes de ferramenta, 22 delas com parte
  de raciocínio presente (texto deliberado, não raciocínio despejado).
  A compressão por intervalo do plugin dcp (13h35) não reduziu o
  contexto (175 mil para 186 mil). O `revisor-comunicacao` convocado às
  13h54 (herdando `glm-5.4`) rodou 5 minutos e não gravou mensagem de
  resposta, sem erro registrado (sessão   `ses_ddceba20fffee77CPy8aRJZ0mi`); uma ocorrência, causa não identificada.
  Nova convocação minutos depois (prompt mais curto) funcionou e
  devolveu REVISAR com correções pontuais, aplicadas: falha intermitente.
  Pesquisa: issue #6708 do OpenCode
  (GLM degrada acima de 120-130 mil de contexto), issue #54599
  (raciocínio dentro do texto), doc da Z.ai (GLM-5.4 pensa em `max` por
  padrão, tende a "marathon thinking"). Sem relato específico do
  GLM-5.4 (lançado em 2026-11-23). Limiar exato e causa raiz (provedor
  ou parser) não provados. Pendente de decisão do humano: ajustar o
  limite de compactação e investigar a compressão por intervalo.

  **Pesquisa: Jev, modelo de decisão System One (2026-11-28)**. O
  humano corrigiu a leitura: "estilo Jev" referia o produto
  `jevai.net` (TypeSafe AI), não "LLM judge". Jev não gera texto:
  recebe um estado (texto/JSON) e perguntas tipadas; devolve escolha,
  posição em rubrica ou probabilidade de afirmação, com probabilidades
  calibradas. Primitivas: Choice (até 255 opções, com probabilidade e
  confiança), Score (rubrica ordenada de 2 a 10 níveis, nível ponderado)
  e Noul (P(sim) de 0 a 1). Perguntas do mesmo pedido são independentes,
  rodam em paralelo e adicionar outra quase não muda a latência;
  dependência entre perguntas exige segundo pedido. Contexto: 32 mil
  tokens de estado por padrão; 64 mil no gateway OpenCode Go
  (`opencode-go/jev-1.14`, tipo decision, sem tools/reasoning, SDK
  `@opencode/ai/providers/opencode/decisions`); 262 mil experimental.
  Preço: US$ 0,042 por milhão de tokens de entrada no gateway (0,084 no
  site), saída grátis; 346.009 pedidos custaram menos de US$ 10 (arXiv
  2609.37647). Evidência:
  - Calibração: ECE 0,019 (Jev 1.14) contra 0,038-0,087 dos juízes
    generativos (arXiv 2611.00505, 14 modelos de decisão e 4
    generativos). Cinco modelos de decisão, Jev incluído,
    estatisticamente indistinguíveis de GPT-5.6 sem raciocínio; com
    resposta de referência, onze chegam a 90-93%, indistinguíveis de
    Opus 5.5 e GPT-5.6 com raciocínio.
  - Clínico (arXiv 2610.28826): concordância com médicos igualou ou
    superou 7 de 12 juízes LLM (Gwet AC2 0,50; Opus 5.5 em 0,49; GPT-6
    em 0,38); juízes frontier custaram 73-294 vezes mais e levaram 7-57
    vezes mais tempo.
  - Binário versus ordinal (arXiv 2609.29769): Jev à frente em
    critérios binários de checklist, atrás em ordinais; os LLMs custam
    16-325 vezes mais e levam 28-350 vezes mais tempo; erros dos dois
    tipos correlacionados.
  - Fraco onde exige verificar conteúdo: correlação com humano 0,399
    (helpfulness) e 0,369 (correctness) em HelpSteer2 (2609.37647).
  - Threshold: Noul levemente subconfiante; 0,5 subótimo; calibrar por
    aplicação (recomendação do fabricante) com exemplos rotulados.
  - Segurança: nota injetada no texto avaliado reverteu 23,3% dos
    vereditos corretos do Jev 1.14 (DReX-Max: 0%) (2611.00505).
  - Similares: Laya, pplx-decider, pplx-flash, Clef, Clef-flash, Kev
    (local via MLX), d1, d1-ultra, Mercury-Decide, Microsoft
    Decision-1, DReX (v1.5, v2.0, Max), Span-02, OpenAI-Decisions,
    SII-Decision-27B.
  Parecer revisado: a proposta do humano fica de pé com Jev. Um pedido
  com todas as perguntas binárias (Noul), probabilidade calibrada,
  corte calibrado com exemplos do humano, script determinístico para o
  mensurável e revisor LLM atual como fallback quando o Jev reprova ou
  está inseguro. Chamada direta como API de decisão, sem spawn de
  subagente: corta o gargalo principal da lentidão atual. Revisão de
  pré-envio aplicada (REVISAR com 3 ajustes de calibração de linguagem:
  empate de acerto em binário, margem estatística dos similares,
  aspas de citação inexistente).

## Plano: revisão de pré-envio via Jev (decisão 2026-11-28, m0042)

**Decisão do humano (aprovada por partes):**

1. Pergunta sim/não, resposta em probabilidade, corte calibrado
   (inicial 0,7, ajustável com o log de uso).
2. Jev para todos os critérios, em uma única chamada (sem script
   determinístico separado, por escolha de simplicidade).
3. RETIFICADO (m0047): prioridade ao Jev com fallback para o revisor
   atual quando o Jev não estiver disponível na instalação. Motivo do
   humano: o projeto é multi-harness e multi-máquina, e o Jev pode não
   estar acessível em todas as instalações ("não sei se ele vai estar
   disponível em todas as instalações que eu uso esse projeto"). A
   troca total imediata ("se ficar ruim ajustamos") vale para as
   instalações com Jev acessível.
4. Reprovação por veto: qualquer pergunta crítica abaixo do corte
   reprova a mensagem; sem média entre perguntas. Calibração posterior
   feita sobre o log de uso real.

O gatilho de pré-envio (mensagem decisória longa, várias decisões ou
frentes, comentário de arquivo interno) permanece.

**Retificação final (m0074-m0076): script agnóstico com config na
máquina.** O humano confirmou: o Jev não é modelo de chat, por isso
não aparece na lista de modelos do OpenCode; ele é consumido por HTTP
num endpoint de decisões. A skill oficial da TypeSafe
(`npx skills add typesafe-ai/skills --skill typesafe-ai`, lida pelo
OpenCode via `.agents/skills/`) ensina o agente a escrever código que
usa a API; ela não faz revisão. O revisor será script próprio deste
repo. Disponibilidade (docs oficiais do Console e do Go, verificadas em
2026-11-28): Console do OpenCode (ex-Zen), endpoint
`https://opencode.ai/inference/systemone/v1/systemone` com a chave do
Console: `jev-1.14` (US$ 0,042/MTok de entrada), `jev-1.13` (idem),
`jev-1.13-free` (GRÁTIS, por tempo limitado), `gemini-decision-1` e
`gpt-6-luna-decision`. Go, endpoint
`https://opencode.ai/inference/go/systemone/v1/systemone` com a chave
do Go: `jev-1.14`, `gemini-decision-1` e `gpt-6-luna-decision` (sem
`jev-1.13` e sem o free). A doc do Go afirma que chamadas de decisão
não exigem o header de sessão: "any client, such as a RAG library, a
memory provider or a script, can call them with your Go key"; o nosso
script é cliente legítimo. Decision no Go vem a preço de tabela, sem
desconto do plano, consumindo o allowance em dólar. Caminho
alternativo: API direta da TypeSafe (`https://api.typesafe.ai/v1/systemone`,
chave `TYPESAFE_API_KEY` do console.typesafe.ai). Assim o desenho fica
agnóstico: o script aceita qualquer uma das rotas presentes na
máquina. O humano aprovou o plano e a execução em m0080 ("de resto,
ok"), com a pendência do Go resolvida acima.

**Fumaça validada (2026-11-28, nesta máquina):** chamada ao endpoint
do OpenCode com a chave local do OpenCode (env `OPENCODE_API_KEY` ou
`~/.local/share/opencode/auth.json`), model `jev-1.13-free`, estado em
português e pergunta noul em inglês. Resposta:
`{"model":"jev-1.13-free","answers":{"ceu_azul":{"type":"noul",
"noul":0.95}},"usage":{"input_tokens":294,"cost":0,...}}`. Formato do
pedido confirmado: `{model, state, questions: {id: {type: "noul",
instructions}}}`; resposta: `{model, answers: {id: {type, noul}},
usage}`. Perguntas do mesmo pedido rodam em paralelo; inglês é a
língua de treino principal (perguntas em inglês, estado em PT).

**Modelos registrados:** executor `eng-software` com
`opencode-go/gpt-6-luna` (RETIFICADO em m0155: o humano trocou o
executor para o "Luna 6 do OpenCode Go", ref exato confirmado na lista
de modelos; executores anteriores usaram zai-coding-plan/glm-5.3-flash);
revisão de fluxo `rev` com `zai-coding-plan/glm-5.3` (RETIFICADO em
m0131: o registro anterior dizia `opencode/glm-5.3`, provider errado; o
glm-5.3 correto é o do provider zai. As cinco falhas de spawn vazio do
revisor têm causa provável nessa rota errada, não em indisponibilidade
intermitente).

### Task 1: script de chamada ao Jev

- Descrição: criar `scripts/revisao-jev.py` (Python, stdlib) que lê a
  rubrica JSON, monta o payload systemone, chama o endpoint e imprime
  o veredito. Rotas de credencial, em ordem de preferência: (1)
  Console: env `OPENCODE_API_KEY` ou auth do OpenCode
  (`~/.local/share/opencode/auth.json` no Linux/WSL, equivalente no
  Windows, entrada do Console) com
  `https://opencode.ai/inference/systemone/v1/systemone`; (2) Go:
  entrada do Go no mesmo auth.json ou env `OPENCODE_GO_API_KEY`, com
  `https://opencode.ai/inference/go/systemone/v1/systemone`; (3)
  TypeSafe direta: env `TYPESAFE_API_KEY` com
  `https://api.typesafe.ai/v1/systemone`. O executor inspeciona o
  auth.json real e documenta a estrutura das entradas sem imprimir
  segredo. Modelo default `jev-1.13-free` na rota Console e `jev-1.14`
  nas rotas Go e TypeSafe, com override por env `REV_JEV_MODEL`. Entrada: `--rascunho ARQUIVO` (obrigatório),
  `--ultima-fala ARQUIVO` (opcional), `--objetivo TEXTO` (opcional). O
  state inclui só o que as perguntas usam (rascunho, última fala,
  objetivo; texto extra distrai). Perguntas da rubrica em inglês;
  estado em português. Timeout nomeado (`JEV_TIMEOUT_S`, ~15 s). Sem
  credencial ou com erro de rede/HTTP: imprimir `REVISAO INDISPONIVEL:
  motivo` e exit 2 (sinal para o agente cair no revisor atual). Nunca
  imprimir a chave.
- Saída no stdout: por pergunta `nome P(sim) corte APROVADO|REPROVADO`
  e linha final `VEREDITO: APROVADO` ou `VEREDITO: REVISAR (criterios:
  ...)`; exit 0 nos dois. Log JSONL por revisão em
  `~/.local/state/opencode/revisao-jev.jsonl` para calibração.
- Aceitação: fumaça real com `jev-1.13-free` devolvendo veredito
  (formato já validado nesta sessão); modo indisponível com exit 2;
  log escrito; linhas com até 120 colunas.
- Verificação: `tests/scripts/test_revisao_jev.py` com HTTP mockado
  (payload, parse, cortes, saída, log, modo indisponível); teste
  `integration` real com `jev-1.13-free` quando houver credencial na
  máquina.
- Arquivos: `scripts/revisao-jev.py`,
  `scripts/revisao-jev-rubrica.json`, `tests/scripts/
  test_revisao_jev.py`.
- Checkpoint: `feat(scripts): script de revisao de pre-envio via Jev`.
- Estimated scope: M.

### Task 2: rubrica de perguntas

- Descrição: `scripts/revisao-jev-rubrica.json` com as 8 perguntas
  (critérios atuais do revisor, cada um como noul em inglês, com
  `criteria.true/false` quando a fronteira ajudar), corte padrão 0,7 e
  `critica: true|false`. Critérios: volume (abaixo de ~600 caracteres,
  salvo entrega pedida); pressupõe conhecimento não dado nesta
  conversa; identificador interno sem contextualização; declara em uma
  frase o conteúdo de arquivo interno antes de comentar; uma decisão
  por mensagem; reapresenta o estado em bloco novo de decisão; linha
  de síntese em mensagem longa; força de confiança junto de
  recomendação. Notas do fabricante a observar: sem dupla negação; sem
  pedir contagem exata (volume vira julgamento "adequado para a
  decisão", não contagem de caracteres).
- Aceitação: JSON válido, 8 perguntas com corte e criticalidade;
  revisor de fluxo confere fidelidade aos critérios atuais.
- Verificação: teste de schema no `test_revisao_jev.py`.
- Estimated scope: S.

**Execução das Tasks 1-2 (2026-11-28):** executor `eng-software`
(glm-5.3-flash) entregou o commit `242db720` com `scripts/revisao-jev.py`
(stdlib; rotas Console/Go/TypeSafe; timeout 15 s nomeado; exit 2 com
`REVISAO INDISPONIVEL`; log JSONL em `~/.local/state/opencode/`),
`scripts/revisao-jev-rubrica.json` (8 perguntas: 5 críticas e 3
avisos, corte 0,7) e `tests/scripts/test_revisao_jev.py` (24 unit +
1 integration). Chamada real validada com `jev-1.13-free`, custo 0.
Ajuste necessário: User-Agent próprio (`revisao-jev/0.1`) porque o
gateway retorna 403 com o User-Agent default do urllib (Cloudflare).
Suíte `-m all`: 1201 passed, 1 skipped, 31 deselected. Revisão
independente `rev` (glm-5.3): APROVADO com 2 melhorias opcionais,
nenhuma bloqueante: (1) capturar `http.client.HTTPException`
(resposta truncada) no caminho de rede, devolvendo exit 2 em vez de
traceback; (2) formatação ruff opcional, rejeitada por ora (106
  arquivos do repo reprovam igual e não há guard de format; padrão
  vigente é largura ≤ 120). Achado 1 aceito: correção na próxima rodada
  do executor, junto com as Tasks 3-4.

**Execução do achado 1 e Tasks 3-4 (2026-11-28):** mesma instância do
executor (glm-5.3-flash) entregou dois commits. `987277b5`
(`fix(scripts): trata excecao HTTP truncada no revisao-jev`): captura
`http.client.HTTPException` no caminho de rede (REVISAO INDISPONIVEL
com exit 2), teste unit novo que reproduzia o achado em RED. `76966ded`
(`feat(agentes): revisao de pre-envio tenta Jev antes do revisor`):
Tasks 3 e 4: o CONTEÚDO da subseção "Revisor de pré-envio" foi
substituído pelo fluxo novo em `harness-conf/AGENTS.base.md` e na skill
`question-orchestration`, mas o TÍTULO das seções foi mantido
("Revisor de pré-envio") para não quebrar a referência cruzada em
`harness-conf/agents/smart-planner.md` (linha 44 cita a seção pelo
nome); decisão do humano pendente entre manter o título ou renomear
para "Revisão de pré-envio" e atualizar o smart-planner junto. Mesmo
gatilho, fluxo com script em `/tmp/opencode/`, vereditos
APROVADO/REVISAR/INDISPONIVEL conforme plano, caminho B preservado, sem
menção de API ou chave; agente `revisor-comunicacao` intocado. Testes:
26/26 do revisao-jev (integration real rodou com chave exportada do
auth.json pelo processo pytest), `tests/agents/` 262 passed, escopo 360
passed, 1 skipped pré-existente de plataforma. Worktree conferida antes
de cada commit.

**Revisão independente desta rodada (2026-11-28, rev glm-5.3, instância
nova): APROVADO COM RESSALVAS, 3 achados, nenhum bloqueante.** Achado
1: título da subseção não renomeado (decisão do humano pendente;
resolver antes da sincronização da Task 5). Achado 2: teste novo não
fixa o motivo "falha HTTP" (assert de uma linha; ACEITO, entra na
próxima rodada do executor). Achado 3: observação de portabilidade para
a Task 5: `/tmp/opencode/` e `python3` são centrados em Linux/WSL; no
Windows nativo não são padrão (a resolver com o humano na Task 5).
Fix julgado correto eixo a eixo (ordem de handlers, `RemoteDisconnected`
agora coberto, teste exercita o código real do `read()`). Pirâmide do
escopo: 25 unit (96%), 1 integration (4%), dentro das faixas. Desvios
de forma do executor (bloco bash de 90 colunas; setas nos bullets,
padrão pré-existente) aceitos.

**Decisão do humano sobre o achado 1 (m0102):** renomear a seção para
"Revisor de Comunicação" (escolha dele, distinta das duas opções
apresentadas). Aplicar nos dois arquivos de regras e atualizar a
referência cruzada em `harness-conf/agents/smart-planner.md`; o achado
2 (assert "falha HTTP") entra na mesma rodada do executor.

**Execução da renomeação e do achado 2 (2026-11-28):** mesma instância
do executor entregou `d9252e04` (`refactor(agentes): renomeia secao
para Revisor de Comunicação`: três pontos exatos, corpos das seções
intocados, `revisor-comunicacao.md` preservado; grep residual só na
description do agente, como especificado) e `91e171e6` (`fix(testes):
asserta motivo falha HTTP no teste do revisao-jev`: uma linha).
Testes: `tests/agents/` 262 passed; `test_revisao_jev.py` 25 passed
sem o integration (chave não exportada no shell do executor,
comportamento conhecido). Revisão independente pendente para esta
rodada; depois, Task 5.

**Revisão independente da renomeação e do achado 2 (2026-11-28, rev
glm-5.3, instância nova): APROVADO com 2 melhorias opcionais.** Achado
1: o teste do timeout fixa só "timed out" e não o motivo de categoria
"falha de rede"; simetria com o assert novo (ACEITO: uma linha
`assert "falha de rede" in saida`, entra na rodada da Task 5). Achado
2: a redação da Task 3 ainda propunha "Revisão de pré-envio", anterior
à decisão m0102 (nota adicionada na própria Task). Corpos das seções
intactos, grep residual correto, pirâmide e largura ok.

**Execução da Task 5 (2026-11-28):** mesma instância do executor
entregou `5865906b` (assert "falha de rede", simetria aceita da
revisão). Suíte `-m all` com `OPENCODE_API_KEY` exportada do auth.json:
1202 passed, 1 skipped, 31 deselected, 1 warning (plugin quota,
pré-conhecido) em 4min32s; +1 passed em relação ao baseline explicado
pelo teste da resposta truncada ter entrado no fix `987277b5`,
posterior ao snapshot do baseline. Sincronização: backup incremental
em `/tmp/opencode/backup-instalacao-20261128/` (AGENTS.md global e os
seis destinos, pré-bootstrap) e `configurar-repo.sh --yes` sem erros;
confirmação pós-sincronização: `~/.config/opencode/AGENTS.md` com
`### Revisor de Comunicação` (linha 96) e a skill question-orchestration
instalada com `## Revisor de Comunicação` (linha 134) e o comando do
script na linha 144. Nenhum arquivo do repo mudou na sincronização
(bootstrap materializa no home), logo sem commit da Task 5. Revisão
independente pendente para esta rodada.

**Bloqueio da revisão da Task 5 (2026-11-28):** três spawns do revisor
`rev` com `opencode/glm-5.3` retornaram vazio (sem texto e sem erro
registrado), incluindo teste trivial de sanidade; quarta tentativa sem
model explícito (herança glm-5.4) funcionou de imediato. Diagnóstico: a
rota do modelo `opencode/glm-5.3` está indisponível no momento (mesmo
padrão de falha intermitente já observado com o revisor-comunicacao
herdando glm-5.4; agora o alvo é o glm-5.3). Mediação com o humano:
revisar a Task 5 com o modelo da sessão (glm-5.4) ou deixar pendente
para retentar o glm-5.3 depois. Retentativa a pedido do humano
(m0124): falhou igual (quinta falha consecutiva com o glm-5.3, spawn
vazio); a decisão da mediação segue em aberto.

**Retificação m0131 (causa raiz e novo requisito):** o humano
identificou que o model usado no spawn do revisor estava no provider
errado (`opencode/glm-5.3` em vez de `zai-coding-plan/glm-5.3`); as
falhas de spawn vazio têm causa provável nisso. Nova retentativa da
revisão da Task 5 com o provider correto pendente de execução. E novo
requisito de desenho: a credencial do script tem que ser GENÉRICA, sem
presunção de credencial do OpenCode ("quem disse que vou usar
credencial do opencode"); o desenho atual (rotas Console/Go/TypeSafe
lendo env do OpenCode e auth.json dele) precisa ser replanejado com o
humano. Pergunta pendente: forma da credencial genérica (env próprio do
script + endpoint configurável, mantendo ou não as rotas por provedor;
leitura do auth.json do OpenCode removida ou rebaixada a conveniência
opcional).

**Revisão da Task 5 (2026-11-28, rev zai-coding-plan/glm-5.3, instância
nova com o provider retificado): APROVADO, 1 achado documental, 0
bloqueantes.** O spawn com o provider zai funcionou de imediato,
confirmando a causa raiz apontada pelo humano. Verificações do revisor:
commit `5865906b` exato (assert simétrico validado contra os handlers
reais do script, três caminhos de erro cobertos); suíte na máquina dele
sem chave: 1201 passed + 1 failed (o integration real sem
`OPENCODE_API_KEY`, `pytest.fail` acionável conforme a regra do repo,
comportamento especificado), fechando exatamente com o reporte de 1202
com a chave; backup e instalação conferidos (seção "Revisor de
Comunicação" no AGENTS.md global linha 96 e na skill instalada, comando
do script na linha 144; AGENS pré-bootstrap de Nov 7 distinto do
atual); repo intocado pelos quatro commits documentais posteriores.
Achado (documental, resolvido no registro abaixo): o salto de baseline
1139/6 failed para 1201/0 failed não tinha explicação registrada.

**Retificação do baseline (resolução do achado documental):** o
baseline corrente da suíte é 1201 passed, 1 skipped, 31 deselected
(snapshot pós-`242db720`, 2026-11-28). O snapshot anterior (1139
passed, 6 failed de playwright/chromium, docling e crwl) datava de
2026-11-24; entre as datas, a sessão paralela integrou o bundle
`5ada2948` à branch e as dependências externas desses testes deixaram
de falhar neste ambiente, sem alteração de código atribuível a esta
linha de trabalho. Atribuição precisa da resolução (bundle x ambiente)
não registrada; fica o baseline corrente como referência daqui em
diante. Com isso, as Tasks 1-5 do plano Jev estão APROVADAS por revisão
independente, sem achados pendentes.

**Decisão de generalização (m0131 + m0143 + m0147, aprovada pelo
humano):**

1. **Credencial genérica, SEM DEFAULTS**: o script lê três envs, todas
   obrigatórias e sem valor embutido: `REV_JEV_API_KEY` (a chave),
   `REV_JEV_ENDPOINT` (o endpoint de decisão do provedor escolhido) e
   `REV_JEV_MODEL` (o modelo). Sai a cadeia de rotas Console/Go/TypeSafe,
   a leitura do auth.json do OpenCode e as envs de terceiros. Sem
   qualquer uma delas: REVISAO INDISPONIVEL citando as envs faltantes,
   exit 2. Nenhum default: quem configura, configura completo; sem
   presunção de provedor.
2. **Premissa do bootstrap (m0147)**: o processo de bootstrap do repo
   vai prover o mecanismo de fornecimento da credencial das pessoas
   (as envs `REV_JEV_*`). Integração registrada como premissa, FORA do
   escopo das Tasks 6-8: o contrato do script continua sendo as envs do
   SO; o bootstrap as provisiona quando essa frente existir.
3. **Alcance em todos os harnesses**: o par `revisao-jev.py` +
   `revisao-jev-rubrica.json` passa a ser provisionado para: OpenCode
   Linux (link de scripts/ já existente), OpenCode Windows (cópia dos
   dois arquivos em `~/.config/opencode/scripts/`; exceção pontual e
   registrada à fronteira da ADR-0004, que mantém a infra do repo fora
   do destino Windows: só o par do revisor viaja) e Copilot (cópia dos
   dois arquivos em `~/.copilot/scripts/`, qualquer SO).
4. **Instrução com caminho por assistente e aviso de não-Jev**: o
   comando nas regras cita o caminho do script conforme o assistente
   que lê (OpenCode: `~/.config/opencode/scripts/revisao-jev.py`;
   Copilot: `~/.copilot/scripts/revisao-jev.py`); a rubrica continua
   resolvendo relativa ao próprio script; rascunho segue em
   `/tmp/opencode/` (portabilidade Windows do rascunho é o achado 3,
   decisão futura). Quando o fluxo cai no caminho B (REVISAO
   INDISPONIVEL e o revisor interno convocado), a mensagem enviada ao
   humano inclui uma nota curta e explícita de que a revisão não foi
   feita pelo Jev (revisor interno usado), com o motivo da
   indisponibilidade e a indicação de que configurar as envs
   `REV_JEV_API_KEY`, `REV_JEV_ENDPOINT` e `REV_JEV_MODEL` ativa o Jev.
   Sem aviso extra quando o Jev responde (comportamento normal).

### Task 6 (Jev): credencial genérica no script

- Descrição: em `scripts/revisao-jev.py`, trocar `_resolver_rota` e
  `_chave_auth_json` pela resolução por env SEM DEFAULTS: as três
  obrigatórias, `REV_JEV_API_KEY`, `REV_JEV_ENDPOINT` e `REV_JEV_MODEL`
  (nenhum valor embutido; o modelo default por rota sai junto com as
  rotas). Atualizar docstring e mensagens de erro (sem credencial:
  REVISAO INDISPONIVEL citando as envs faltantes).
- Verificação: `tests/scripts/test_revisao_jev.py` atualizado (testes
  de rotas/auth.json removidos ou convertidos para as envs novas);
  teste real de integração exige as três envs e explica como exportar;
  validar de ponta a ponta com a credencial do Console existente na
  máquina exportada como `REV_JEV_API_KEY` (lida do auth.json sem
  imprimir) + `REV_JEV_ENDPOINT` do Console +
  `REV_JEV_MODEL=jev-1.13-free`.
- Arquivos: `scripts/revisao-jev.py`,
  `tests/scripts/test_revisao_jev.py`.
- Checkpoint: `refactor(scripts): credencial generica via env no
  revisao-jev`.
- Estimated scope: M.

### Task 7 (Jev): provisionamento do script para todos os harnesses

- Descrição: estender o provisionamento para copiar o par
  `revisao-jev.py` + `revisao-jev-rubrica.json` (lista explícita, não a
  pasta scripts/ inteira) para `~/.copilot/scripts/` (adapter Copilot,
  qualquer SO, com o padrão de backup existente) e para
  `~/.config/opencode/scripts/` no Windows (strategy OpenCodeWindows;
  no Posix o link de scripts/ já entrega o par). Manter utilitários
  compartilhados de `lib/sync.py`, sem duplicar lógica.
- Verificação: testes do adapter (`tests/harnesses/`) cobrindo a cópia
  nos dois caminhos (e a ausência de cópia no Posix OpenCode, que usa
  link).
- Arquivos: `src/opencode_config/harnesses/copilot.py`,
  `src/opencode_config/harnesses/opencode.py`,
  `tests/harnesses/` (novos casos).
- Checkpoint: `feat(harnesses): provisiona script de revisao para
  copilot e windows`.
- Estimated scope: M.

### Task 8 (Jev): instrução com caminho por assistente e aviso de não-Jev

- Descrição: na subseção "Revisor de Comunicação" de
  `harness-conf/AGENTS.base.md` e da skill question-orchestration,
  atualizar o comando para citar o caminho do script conforme o
  assistente: OpenCode `~/.config/opencode/scripts/revisao-jev.py`;
  Copilot `~/.copilot/scripts/revisao-jev.py` (instrução em uma linha
  com os dois caminhos, formato conciso). Quando o script devolver
  REVISAO INDISPONIVEL e a revisão cair no revisor interno
  (revisor-comunicacao), a mensagem enviada ao humano inclui nota
  curta e explícita: a revisão não foi feita pelo Jev, o motivo da
  indisponibilidade e que configurar `REV_JEV_API_KEY`,
  `REV_JEV_ENDPOINT` e `REV_JEV_MODEL` ativa o Jev. Sem menção de API
  ou chave além das envs públicas; linhas até 120 colunas. Depois:
  suíte completa e sincronização da instalação (bootstrap --yes com
  backup incremental), conferindo o par instalado nos dois destinos.
- Verificação: `.venv/bin/pytest -m all` (baseline 1201/1/31 + o
  delta das tasks desta rodada, explicado); greps de conferência no
  destino.
- Arquivos: `harness-conf/AGENTS.base.md`,
  `harness-conf/skills/question-orchestration/SKILL.md`.
- Checkpoint: `feat(agentes): comando do revisor com caminho por
  harness`.
- Estimated scope: S.

**Execução das Tasks 6-8 (2026-11-29, executor eng-software com
`opencode-go/gpt-6-luna`, nova instância por troca de modelo, m0155):**
quatro commits. `f389a720` (Task 6: credencial generica via env, 2
arquivos, +99/-210: envs obrigatórias sem defaults, rotas e auth.json
removidos, docstring e erros atualizados; testes das rotas antigas
removidos/convertidos; validação real de ponta a ponta com a credencial
do Console exportada como envs sem imprimir a chave, veredito
REVISAR com exit 0). `466fde0e` (Task 7: provisiona o par
script+rubrica para o Copilot e para o OpenCode Windows, +118/-6 em 5
arquivos, com testes de adapter cobrindo cópia nos dois destinos e
ausência no Posix). `701931c1` (fix extra do executor: tolera
repositorio parcial na copia do revisor, +32/-5 em 1 arquivo: o adapter
só copia o par quando encontra as duas fontes; robustez para checkouts
sem os arquivos Jev). `94d00019` (Task 8: comando com caminho por
harness e aviso de não-Jev nos dois arquivos de regras, +37/-35).
Testes: arquivo do revisao-jev agora 20 unit + 1 integration (21 com as
envs exportadas, inclui a chamada real); suíte de harnesses 82 passed;
suíte completa `-m all`: 1199 passed, 1 skipped, 31 deselected, 1
warning (plugin quota) — delta de -2 em relação ao baseline 1201
explicado pela troca dos testes das rotas antigas (26→21 no arquivo do
revisao-jev) somados aos testes novos de adapter. Sincronização:
backup incremental em `/tmp/opencode/backup-instalacao-20261129/`,
bootstrap --yes sem erros, par instalado em `~/.copilot/scripts/`
(conferido igual às fontes), greps confirmam instrução nova no
AGENTS.md global e na skill instalada; sem mudança no repo pela
sincronização; chave não exposta. Revisão independente pendente para
esta rodada.

**Revisão independente das Tasks 6-8 (2026-11-29, rev
zai-coding-plan/glm-5.3): APROVADO COM RESSALVAS, 5 achados de
melhoria, 0 bloqueantes.** (1) contabilidade do delta imprecisa no
registro: o delta real em condição igual é -3 (sem envs: 1201+1 failed
passa a 1198+1 failed; com envs: 1202 passa a 1199; o "-2" reportado
comparava execução com envs contra baseline sem envs); retificação
abaixo. (2) ramo defensivo do provisionamento (repositório sem o par)
sem teste: Copilot avisa e não copia, OpenCode Windows pula; fixtures
sempre criam o par. (3) assimetria: Windows silencioso quando falta o
par (Copilot emite AVISO). (4) simplificação textual da Task 8 não
especificada: o atalho "Mensagem curta vai direto." perdeu a
qualificação "de decisão única e sem conteúdo de arquivo interno" e o
AGENTS.base perdeu a frase de detalhe na skill; seções ficaram
idênticas. (5) motivador do commit extra `701931c1` não registrado.
Achados 2, 3 e 5 ACEITOS como correções técnicas da mesma unidade
(código novo do provisionamento sem teste viola a regra do repo de
testes; paridade de aviso entre adapters; motivador registrado abaixo);
entram na próxima rodada do executor junto com a decisão do humano no
achado 4. Achado 1 resolvido pela retificação abaixo.

**Retificação do registro de execução (resolução dos achados 1 e 5):**
o delta correto da suíte em condição igual (sem as envs REV_JEV_*) é
-3: 1201 passed + 1 failed (integration sem envs) passa a 1198 passed
+ 1 failed; com as envs exportadas, 1202 passa a 1199. Decomposição: -5
testes no arquivo do revisao-jev (26 para 21, rotas antigas removidas)
e +2 testes de adapter. O commit extra `701931c1` foi defesa
 antecipada do executor, não resposta a falha de teste (os fixtures
 criavam o par; nenhum teste falhava sem o guard); mantido por copiar o
 par em regime all-or-nothing. Baseline da suíte passa a ser registrado
 sempre no par (com envs / sem envs) para evitar dupla contagem.

**Rodada de correção dos achados 2, 3 e 4 (decisão do humano m0168:
explicados os conceitos, ele confirmou manter a proteção e rodar a
correção; executor: reutilizar a instância `opencode-go/gpt-6-luna`
das Tasks 6-8; depois nova instância do rev zai-coding-plan/glm-5.3):**

Correção A (achados 2 e 3, commit `fix(harnesses): avisa e testa copia
do revisor com repositorio parcial`):

- Em `src/opencode_config/harnesses/opencode.py`, emitir o aviso
  `AVISO scripts/revisao-jev.py ou rubrica não encontrado` (mesmo
  texto do Copilot) quando o par não está disponível no repositório:
  uma vez em `apply` (após computar `review_scripts_available`, via
  `write`) e uma vez em `_print_plan` (após computar
  `review_scripts_available`, via `output`). Vale para qualquer
  strategy: a ausência do par é fato do repositório, não do SO.
- Dois testes unit novos com repositório sem o par:
  1. `tests/harnesses/test_opencode.py`: `make_repository` e remoção
     de `scripts/revisao-jev.py` e `scripts/revisao-jev-rubrica.json`;
     `apply_adapter(repository, home, strategy=OpenCodeWindows())`
     termina sem erro; `home/.config/opencode/scripts` não é criado;
     o output contém o aviso e "Pronto.".
  2. `tests/harnesses/test_copilot.py`: repositório fake sem o par
     (estrutura mínima que os testes existentes usam); status 0;
     `.copilot/scripts` não é criado; o output contém o aviso.

Correção B (achado 4, commit `feat(agentes): restitui ressalva do
atalho de mensagem curta`):

- Em `harness-conf/AGENTS.base.md` (linha 121) e
  `harness-conf/skills/question-orchestration/SKILL.md` (linha 159),
  trocar `Mensagem curta vai direto.` por `Mensagem curta, de decisão
  única e sem conteúdo de arquivo interno vai direto.` Paridade byte a
  byte entre as duas seções mantida; a referência cruzada "Detalhes na
  skill" não volta (a paridade a tornou redundante).

Verificação da rodada: suíte `-m all` com as envs REV_JEV_* exportadas
(esperado 1199 + 2 novos = 1201 passed; registrar também o par sem
envs: 1200 passed + 1 failed do integration real, comportamento
especificado); `ruff check` nos arquivos tocados; largura ≤ 120;
bootstrap `bash ./scripts/bootstrap_repo/configurar-repo.sh --yes` com
backup incremental em `/tmp/opencode/backup-instalacao-20261129-2/`;
 greps pós-sincronização: `Mensagem curta, de decisão única` em
 `~/.config/opencode/AGENTS.md`, `~/.copilot/AGENTS.md` e nas skills
 instaladas dos dois harnesses.

**Execução da rodada de correção (2026-11-29, reutilizada a instância
`opencode-go/gpt-6-luna`):** dois commits. `673476b4` (correção A:
aviso em `apply` e `_print_plan` + 2 testes unit, 3 arquivos, 52
inserções) e `a3927fb8` (correção B: ressalva restituída nos 2
arquivos, 2 inserções e 2 remoções). TDD parcial: o teste OpenCode
falhou antes da correção; o teste Copilot já passava (o aviso do
Copilot existia desde `466fde0e`; o teste é guarda de regressão do
contrato). Suíte com envs: 1201 passed, 1 skipped, 31 deselected, 1
warning; sem envs: 1200 passed + 1 failed (integration real,
comportamento especificado). Ruff ok; largura ≤ 120. Sincronização com
backup em `/tmp/opencode/backup-instalacao-20261129-2/`; greps da frase
nova confirmados nas 4 instalações; worktree limpa após os commits.
Desvio operacional: a suíte síncrona excedeu o timeout de 120s do
bash; rodou em background com log e polling de 30s.

**Revisão da rodada de correção (2026-11-29, nova instância rev
zai-coding-plan/glm-5.3): APROVADO COM RESSALVAS, 1 achado de
melhoria, 0 bloqueantes.** Todos os itens da especificação verificados
como conforme (aviso nas duas fases, quiet silencia, qualquer
strategy, 2 testes novos, ressalva literal, paridade byte a byte,
escopo e mensagens de commit, segredos, pirâmide 76-82% unit).
Achado: o caso "par parcial" (um só dos dois arquivos ausente) tem
comportamento coberto pelo guard `all` mas sem teste dedicado; caso
parametrizado futuro, opcional, fora da spec da rodada. Testes do
escopo reexecutados pelo revisor (84 passed + 2 novos + 29 de
consistência de agentes). Achado aguarda decisão do humano: pendência
registrada ou micro-correção imediata.

**Micro-correção do par parcial (decisão do humano m0192: fazer o
teste agora; reutilizar a instância do executor; depois nova instância
rev):** parametrizar os dois testes da rodada para o caso de faltar só
um dos dois arquivos (`revisao-jev.py` ou `revisao-jev-rubrica.json`)
em `tests/harnesses/test_opencode.py` (Windows) e
`tests/harnesses/test_copilot.py` (fake repo): asserts iguais aos já
existentes (sem erro, pasta scripts não criada, aviso presente,
"Pronto." no Windows). Sem mudança em código de produção: o guard
`all` já cobre. Commit único
`test(harnesses): cobre par parcial do revisor` (só os 2 arquivos de
teste). Verificação: escopo `tests/harnesses/` + suíte completa em
background (com envs: esperado 1203 passed; sem envs: 1202 + 1 failed
do integration real); ruff e largura ≤ 120. Sem bootstrap (nada muda
na instalação).

**Execução da micro-correção (2026-11-29, instância `gpt-6-luna`
reutilizada):** commit `7afe1d0a` (`test(harnesses): cobre par
parcial do revisor`), 2 arquivos, +16/-2: parametrização dos dois
testes com o arquivo faltante individual. Escopo 86 passed (84 + 2
casos novos); suíte com envs 1203 passed, 1 skipped, 31 deselected;
sem envs 1202 passed + 1 failed (integration real, especificado);
ruff ok; largura ≤ 120; worktree limpa; sem bootstrap.

**Revisão da micro-correção (2026-11-29, nova instância rev
zai-coding-plan/glm-5.3): APROVADO COM RESSALVAS, 1 achado de
melhoria, 0 bloqueantes.** Aderência integral à spec (parametrização,
asserts intactos, zero mudança de produção, commit único, 86/86 no
escopo, caminho real do guard sem mock). Achado: o cenário "ambos os
arquivos ausentes", coberto pelo teste original da rodada anterior,
perdeu o teste dedicado na substituição pelo paramétrico; risco
técnico baixo (guard `all` colapsa no mesmo comportamento; os casos
parciais são mais fortes contra a regressão provável `all` para
`any`); restituição é um caso a mais na parametrização. Aguarda
decisão do humano: restituir o caso "ambos" ou registrar como
observação.

**Restituição do caso "ambos ausentes" (decisão do humano m0200: seguiu
a recomendação; critério de parada acordado: após esta rodada, achado
futuro de melhoria fica registrado como pendência, sem rodada):**
mudar a parametrização dos dois testes para lista de faltantes com os
casos `["revisao-jev.py"]`, `["revisao-jev-rubrica.json"]` e
`["revisao-jev.py", "revisao-jev-rubrica.json"]`; remover do
repositório do fixture todos os arquivos da lista do caso; asserts
inalterados. No teste do Copilot, o fixture passa a criar o par e o
teste remove os faltantes (uniformização com o teste OpenCode). Sem
mudança em produção. Commit único
`test(harnesses): cobre ausencia total do par do revisor` (só os 2
arquivos de teste). Verificação: escopo `tests/harnesses/` (esperado
88 passed: 86 + 2 casos novos) + suíte completa em background (com
envs: esperado 1205 passed; sem envs: 1204 + 1 failed do integration
real); ruff e largura ≤ 120. Sem bootstrap. Executor: reutilizar a
instância `gpt-6-luna`; depois nova instância rev
zai-coding-plan/glm-5.3.

**Execução da restituição (2026-11-30, instância `gpt-6-luna`
reutilizada):** commit `a37b44f8` (`test(harnesses): cobre ausencia
total do par do revisor`), 2 arquivos, +16/-6: parametrização por
lista de faltantes com os 3 casos; assinatura `faltando: list[str]`;
remoção em loop; fixture do Copilot cria o par e remove os faltantes.
Escopo 88 passed (86 + 2 casos novos); suíte completa com envs 1205
passed, 1 skipped, 31 deselected, 1 warning; sem envs 1204 passed
+ 1 failed (integration real, especificado); ruff ok; largura ≤ 120;
worktree limpa; sem bootstrap.

**Revisão da restituição (2026-11-30, nova instância rev
zai-coding-plan/glm-5.3): APROVADO COM RESSALVAS, 1 achado de
melhoria, 0 bloqueantes.** Aderência integral (3 casos por teste,
remoção em loop, asserts intactos, zero produção, commit único,
88/88 no escopo reexecutado pelo revisor, ruff, largura, HEAD e tree
conferidos; pirâmide do escopo 84,1% unit / 15,9% integration).
Achado único: registro da evidência da suíte completa desta rodada
faltava no plano; resolvido por este próprio registro. Critério de
parada aplicado: nenhum achado futuro de melhoria gera rodada.

**ENCERRAMENTO da linha do revisor via Jev (2026-11-30):** todas as
tasks do plano Jev executadas, revisadas e aprovadas (Tasks 1-8,
rodada de correção, micro-correções). Instalação do humano
sincronizada (OpenCode e Copilot, Linux/WSL; o Windows provisiona na
próxima execução do bootstrap naquela plataforma). Pendências
registradas, sem rodada: teste do caso "par parcial" no Windows
nativo (teste unit cobre via strategy injetada; conferência em
máquina real fica como observação); push de todos os commits locais
SÓ com confirmação explícita do humano; pergunta m0056 (Claude Code);
teste prático com smart-planner em sessão nova; insumo do devflow
(Task 6 antiga, Fase 3); decisão do humano sobre o plugin quota
(aviso pré-conhecido da suíte).

**Pós-encerramento (m0210, 2026-11-30):** push autorizado pelo
humano e executado (`d8e086fb..b505a646`, 57 commits). Configuração
do ambiente do humano para o Jev: envs `REV_JEV_API_KEY` (chave do
Console do OpenCode, extraída do auth.json sem exibição),
`REV_JEV_ENDPOINT` (endpoint do Console) e `REV_JEV_MODEL`
(`jev-1.13-free`) acrescentadas ao final do `~/.bashrc` (após o
early-return de shell não interativo; valem em shell interativo,
padrão do repo igual ao `OPENCODE_ENABLE_EXA`). Fumaça real validada
com env injetado via subprocess: Jev respondeu as 8 perguntas com
probabilidades, veredito REVISAR para rascunho de teste (esperado) e
exit 0. Sessões novas do OpenCode herdam as envs; a sessão corrente
(do processo já em execução) continua no caminho B até reiniciar.

**Diagnóstico do ai-memory (m0218-m0227, 2026-11-30):** o MCP
ai-memory não conectava após a reinicialização do WSL (há ~4h).
Causa raiz: o Docker rootless é serviço de usuário (`~/.config/
systemd/user/docker.service`, enabled); sem login nem linger, a
instância de usuário do systemd não existia (`/run/user/1000`
ausente), o daemon não subia e os containers `ai-memory` e
`ai-memory-proxy` (restart `unless-stopped`) ficavam parados com a
porta 49374 fechada. Fix aplicado com aprovação do humano:
`loginctl enable-linger vitor` (user-space, sem sudo, persistente).
Validação: `Linger=yes`; docker user service active; containers de
volta sozinhos (`ai-memory` healthy, proxy publicando
127.0.0.1:49374); fumaça MCP respondendo (initialize JSON-RPC,
serverInfo ai-memory 2.4.1; GET devolve 405, comportamento coberto
por teste do repo). Sessões novas do OpenCode conectam o MCP direto;
a corrente reconecta ao reabrir.

**Investigação do ruído do revisor Jev (m0029, 2026-12-03):** o
humano reportou mensagem com meta-discurso sobre a revisão, vinda da
sessão "DevFlow: modelo simples ou frontier?". Fatos: a sessão rodou
com `glm-5.3-flash` e o agente genérico `build` (não o `devflow`).
Log do revisor (`~/.local/state/opencode/revisao-jev.jsonl`): 47
chamadas desde a instalação, de todas as sessões e modelos, com ZERO
aprovações; `volume_adequado` reprovou 43/47 (mediana 0,26, corte
0,7); `sem_identificador_interno` oscilou 0,44/0,25/0,17 em três
versões quase iguais; `confianca_explicita` foi 0,34 sem a frase de
confiança e 0,98 com ela. Na sessão reportada o agente chamou o
revisor três vezes na primeira resposta e duas na segunda, apesar do
protocolo de uma passada, e narrou o processo ao humano. Causa raiz:
critério de volume inexequível (nunca aprova) somado a protocolo que
não limita a uma chamada nem proíbe comentar a revisão; modelo fraco
amplifica. A expressão "confiança alta" em toda recomendação vem da
regra global (AGENTS.base.md, linha 59) reforçada pelo critério
homólogo da rubrica. Pendente de decisão do humano: plano de correção
(volume como aviso, chamada única, silêncio sobre o processo) e a
regra da confiança (decisão separada).



### Task 3: instruções de fluxo nos arquivos de regras

- Descrição: em `harness-conf/AGENTS.base.md` (subseção "Revisor de
  pré-envio" passa a "Revisão de pré-envio") e na skill
  `question-orchestration` (seção correspondente): mesmo gatilho;
  ação: salvar o rascunho em `/tmp/opencode/` e rodar `python3
  scripts/revisao-jev.py --rascunho ... --ultima-fala ...`; VEREDITO
  REVISAR: corrigir os pontos e seguir (uma passada, sem reescrever o
  texto inteiro); REVISAO INDISPONIVEL: convocar o revisor atual como
  hoje; harness sem subagente: seguir sem revisão. Vale para os
  harnesses que o repo provisiona (OpenCode e Copilot); Claude Code
  fora por ora. (Nota m0102: o título final aplicado foi "Revisor de
  Comunicação", escolha do humano, com atualização da referência em
  `smart-planner.md`.)
- Aceitação: instruções sem menção de API ou chave para o agente (o
  script resolve); linhas até 120 colunas.
- Arquivos: `harness-conf/AGENTS.base.md`,
  `harness-conf/skills/question-orchestration/SKILL.md`.
- Checkpoint (com Task 2): `feat(agentes): revisao de pre-envio tenta
  Jev antes do revisor`.
- Estimated scope: M.

### Task 4: manter o agente revisor-comunicacao como caminho B

- Descrição: nenhuma remoção (retificações m0047 e m0063). O agente
  permanece registrado e consistente; o teste de consistência de
  agentes deve continuar passando.
- Estimated scope: S.

### Task 5: suíte completa e sincronização

- Descrição: rodar `.venv/bin/pytest -m all` (baseline 2026-11-28:
  1139 passed, 1 skipped, 31 deselected, 6 failed pré-existentes de
  playwright/chromium, docling e crwl; qualquer diferença precisa ser
  explicada); sincronizar a instalação com `bash
  ./scripts/bootstrap_repo/configurar-repo.sh --yes` (backup
  incremental antes, padrão `/tmp/opencode/backup-instalacao-
  YYYYMMDD/`).
- Checkpoint: `chore(instalacao): sincroniza revisao via Jev`.
- Estimated scope: S.

### Riscos e mitigações

- Português no estado com menos acurácia (a TypeSafe treina primeiro
  em inglês): perguntas e critérios em inglês, estado em português;
  calibrar com exemplos reais.
- Contagem exata é fraca no Jev (nota do fabricante): volume vira
  julgamento semântico ("adequado"), não contagem; o corte calibrado
  compensa a fronteira.
- Texto hostil ou injeção no estado pode direcionar a resposta: o
  estado é rascunho do próprio agente, não adversário; risco baixo,
  registrado.
- `jev-1.13-free` é oferta por tempo limitado do OpenCode: quando
  acabar, trocar por `jev-1.14` pago via `REV_JEV_MODEL` (US$ 0,042
  por milhão de tokens de entrada; uma revisão custa menos de um
  centésimo de centavo).
- Jev é mais fraco em julgar contexto (correlação 0,37-0,40) e o
  fallback cobre só indisponibilidade, não incerteza: aceito pelo
  humano (m0042 retificado em m0047); cortes ajustáveis por pergunta.
- Máquinas sem nenhuma credencial: REVISAO INDISPONIVEL e o fluxo cai
  no revisor atual (spawn): comportamento de hoje.

### Perguntas em aberto

- Claude Code: cobrir com arquivo de instruções próprio ou deixar fora
  por ora (pergunta m0056, ainda sem resposta).
  - **Description:** após a aplicação revisada, sincronizar a
    instalação oficial do humano com tudo o que foi validado (as
    mudanças chegam juntas, uma única sincronização) e conferir que a
    cópia que o assistente lê contém as regras novas. Então o humano
    conduz, em sessão nova, um
    planejamento real com o agente planejador (`smart-planner`), tema
    escolhido pelo humano na hora, para exercitar o protocolo de
    comunicação no uso real (complemento das conferências regra a regra,
    não substituição). Registrar quais situações do protocolo ocorreram
    (decisões pedidas, dúvidas, contestações, resumos). Se nenhuma
    situação de decisão aparecer, o teste é inconclusivo: repetir com
    outro tema; a etapa não registra aprovação sem ter observado o
    protocolo em ação. Ao fim, registro curto: o que fluiu, o que
    confundiu, ajustes de regra necessários (que voltam ao ciclo de
    ajuste) e percepção do humano.
  - **Acceptance criteria:**
    - [ ] Instalação oficial sincronizada antes do teste; a conversa
          roda com as regras novas.
    - [ ] Planejamento conduzido com o protocolo novo.
    - [ ] Situações do protocolo registradas; sem situação de decisão,
          teste marcado inconclusivo e repetido.
    - [ ] Percepção do humano registrada (o que fluiu, o que confundiu).
    - [ ] Desvios encontrados registrados como ajuste de regra ou
          observação.
  - **Verification:** transcrição e registro do resultado no plano.
  - **Dependencies:** Task 3, Task 4
  - **Files likely touched:** nenhum (registro no plano)
  - **Estimated scope:** S

### Checkpoint: Protocolo validado no uso real
- [ ] Humano valida o protocolo no uso real

### Fase 3: Insumo para o `devflow`

- [ ] **Task 6: Gerar insumo de adequação ao padrão do repo.**
  - **Description:** ao terminar o trabalho (aplicação, revisão e teste
    prático), registrar
    `plan/insumo-adequacao-padrao-comunicacao.md` para o `devflow`
    adequar o que foi feito ao padrão do repo, em outra sessão,
    acionada pelo humano. Conteúdo: o que mudou (arquivos e regras
    aplicadas); a adequação necessária — sincronização dos três lugares
    (definição do agente, workflow em docs/, testes em tests/agents/),
    execução da suíte completa do ambiente corrente sem deixar teste de
    fora (WSL/Linux: `.venv/bin/pytest -m all`; Windows:
    `.\.venv\Scripts\pytest.exe -m all`), ajustes de formato e
    consistência. Nada é executado pelo `devflow` nesta sessão; o
    insumo é o entregável final deste trabalho, e o `devflow` o executa
    com sua delegação própria (checkpoint delegado a subagente
    comitador).
  - **Acceptance criteria:**
    - [ ] Insumo autocontido: o `devflow` executa a adequação sem
          contexto desta sessão.
    - [ ] Lista completa de mudanças e da sincronização necessária.
    - [ ] Sem execução de adequação nesta sessão.
  - **Verification:** leitura do insumo contra as mudanças aplicadas.
  - **Dependencies:** Task 5
  - **Files likely touched:** `plan/insumo-adequacao-padrao-comunicacao.md`
    (novo)
  - **Estimated scope:** S

### Checkpoint: Insumo pronto
- [ ] Insumo registrado para o humano acionar o `devflow` em outra
      sessão

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Regra redigida sem efeito no comportamento | Alta | Protocolo de conferência antes/depois com mesmo roteiro em ambiente isolado; não mudou, ajustar redação |
| Executor aplicar regra divergente do aprovado | Alta | Revisão independente da aplicação (fidelidade às regras vigentes: regras originais e cinco rodadas, precedência da posterior); conferência item a item |
| Regressão em testes de agentes/workflows | Alta | Revisar os asserts existentes ao sincronizar os três lugares; suíte completa na sessão posterior de adequação; antes da sincronização única da instalação oficial, preservar a configuração anterior para reversão; regressão no teste prático: restaurar e registrar impedimento |
| Ambiente isolado não reproduz a instalação oficial | Média | Validar o mecanismo antes do primeiro uso; conferir que o agente lê as regras do ambiente |
| Teste prático sem tema definido | Baixa | Tema sem situação de decisão: registrar teste inconclusivo e repetir com outro tema; não declarar o protocolo validado |
| Sessão paralela na worktree misturando commits | Média | Commits só com o arquivo próprio; conferir stat do commit |
| Insumo de testes com decisões fechadas sendo alterado | Média | Acréscimo de seção sem renumerar; diff limitado ao acréscimo |

## Open Questions

Nenhuma; todos os ramos foram resolvidos com o humano.
