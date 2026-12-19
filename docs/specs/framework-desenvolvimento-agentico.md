# Framework de Desenvolvimento Agêntico

## Objetivo

Criar uma organização em torno de especificações de negócio, testes e regras de validação que sirvam de memória do
produto, contexto e harness para que agentes consigam evoluir no desenvolvimento do produto de maneira controlada, com
insumo para que os humanos possam entender o sistema e orientar os agentes.

![Fluxo de Produto](./svgImage/FwcAgenticoBase.svg)
📍 **Navegar pelo diagrama:** [Governança de Produto](#governança-de-produto)
· [Ideação](#ideação) · [Desenvolvimento](#desenvolvimento)

## Governança de Produto

A Governança de Produto é a dimensão responsável por estabelecer, organizar e manter a memória viva do sistema. Seu papel é definir a estrutura das especificações de negócio, os contratos técnicos, as suítes de validação e as instruções operacionais que servem de contexto e *harness* para todo o ciclo de vida do software.

O **`curador-produto`** é o único agente responsável por conduzir entrevistas estruturadas com o humano para criar ou modificar as Diretrizes e Regras de Produto, mas ele pode ser intermediado por outros agentes. Ele também revisa e valida se as diretrizes foram seguidas em um fluxo de desenvolvimento.

As Diretrizes e Regras de Produto orientam o trabalho dos agentes e documentam as decisões de especificação para o humano.

### Diretrizes e Regras de Produto

As Diretrizes e Regras de Produto reúnem os documentos que orientam a organização, a especificação e a validação do produto.

![Estrutura das Diretrizes e Regras de Produto](./svgImage/DiretrizesRegrasProduto.svg)

O `AGENTS.md` mantém a seção central de diretrizes. Ela aponta para a **Especificação do Produto**, referencia o arquivo de **Testes de Validação de Produto** e contém, inline, as **Instruções por Agente**.

O `curador-produto` é responsável por criar, atualizar e validar esse conjunto. Os demais agentes consultam a seção de diretrizes do `AGENTS.md` e seguem as referências encontradas nela, sem depender de caminhos fixos em seus próprios prompts. Embora o framework tenha recomendações padrões para cada um deles, é possível adaptar do forma como ficar melhor para o projeto.

As Diretrizes e Regras de Produto são formadas pelos documentos abaixo.
Cada repositório mantém os links para as versões vigentes de suas
especificações. Os templates usados pelo `curador-produto` estão
referenciados aqui:

A fonte única dos templates fica em `harness-conf/templates/`.

- **Especificação do Produto:** descreve o escopo, os elementos de
  especificação, as regras de documentação e os links para os documentos
  que detalham cada parte do produto. Ele registra como o projeto guarda
  requisitos, critérios de aceitação, casos de uso, histórias e diagramas,
  preferencialmente como **Especificações Executáveis**.
  [Consultar template](../../harness-conf/templates/doc-readme-template.md)

- **Testes de Validação de Produto:** define as suítes de validação do produto,
  os testes de cada especialidade, os critérios de execução, os limites e
  o formato dos resultados. Define os testes necessários para considerar
  uma alteração concluída.
  [Consultar template](../../harness-conf/templates/testes-validacao-produto-template.md)

- **Seção de Diretrizes no `AGENTS.md`:** reúne o índice da Especificação
  do Produto, a referência ao arquivo de Testes de Validação de Produto e as
  Instruções por Agente. O template define como essa seção deve ficar no
  projeto-alvo.
  [Consultar template](../../harness-conf/templates/diretrizes-regras-produto-agents-md-template.md)

### Registro de alterações

Quando o elemento **Registro de Alterações** estiver previsto na
Especificação do Produto, o encerramento autorizado do ciclo transforma o
plano temporário em um registro histórico. Cada ciclo tem um arquivo próprio
e uma entrada no índice do destino definido pelo projeto. Esse elemento é o único
referenciado aqui, pois é importante do ponto de vista de auditoria do workflow de 
desenvolvimento.

O registro é um resumo conceitual e sintético da mudança: o que mudou no
produto, as especificações alteradas e as pessoas humanas participantes, com
o papel que exerceram. Todo registro identifica ao menos uma pessoa. Tamanho
máximo, seções fixas e o que fica de fora são definidos na Especificação do
Produto do projeto. É um resumo histórico: depois de escrito, o arquivo não
é editado; o ciclo seguinte cria outro. Se o elemento não estiver previsto,
o Fluxo não cria nem atualiza esse registro.

## Ideação

A Ideação transforma uma necessidade, hipótese ou história em um escopo
com requisitos e critérios de aceitação revisados antes do Desenvolvimento.
O fluxo é independente do Desenvolvimento e pode preparar uma história
para execução imediata ou para um ciclo futuro.

[Consultar o Fluxo de Definição de Escopo](./workflow-definicao-escopo.md)


## Desenvolvimento

![Ciclo de Desenvolvimento](./svgImage/FluxoDesenvolvimento.svg)

- [Contratos do Fluxo](#contratos-do-fluxo)
- [Etapas/Fases](#etapasfases)
  - [Planejamento](#planejamento)
  - [Construção](#construção)
  - [Revisão](#revisão)
  - [Testes](#testes)
- [Fluxo das Etapas/Fases](#fluxo-das-etapasfases)
  - [Agentes e responsabilidades](#agentes-e-responsabilidades)
  - [Premissas](#premissas)
  - [Fluxo Detalhado](#fluxo-detalhado)


### Contratos do Fluxo

O Fluxo se apoia em três contratos. Cada contrato tem
uma seção própria e deve permanecer verificável.

#### 1. Diretrizes e Regras de Produto

As [Diretrizes e Regras de Produto](#diretrizes-e-regras-de-produto)
são insumos para o Fluxo. Ao receber uma solicitação, antes da
confirmação definitiva do escopo, o `devflow` aciona o
`curador-produto` para verificar se elas estão adequadas ao ciclo.

Se os artefatos estiverem adequados, o Fluxo continua com o escopo original.
Se o `curador-produto` informar uma lacuna em artefato existente, o `devflow`
pergunta ao humano se o escopo do ciclo deve passar a ser a definição das
Diretrizes e Regras de Produto. Se o humano recusar, o escopo original permanece
e a lacuna é registrada no Arquivo de Planejamento.

Se o `curador-produto` informar que os artefatos estão ausentes, o `devflow`
pergunta ao humano se deseja inicializar as Diretrizes e Regras de Produto a
partir dos templates e personalizar. Se o humano recusar, o escopo original
permanece e a ausência é registrada no Arquivo de Planejamento. Se o humano
aceitar, o `devflow` repassa o aval ao `curador-produto`, que executa
`opencode-iniciar-diretrizes` e abre a personalização por entrevista.

Depois que o script criar os arquivos, o `curador-produto` pergunta ao humano
"Posso fazer o commit com os três arquivos criados?". O commit inicial só ocorre
quando a pasta do projeto é a raiz de um repositório git e o humano confirma.
Sem repositório ou em uma subpasta de outro repositório, o `curador-produto` não
commita e avisa que o commit fica para depois. O `devflow` não responde pelo
humano à pergunta de commit.

Se o humano aceitar a definição após uma lacuna, o `devflow` medeia o trabalho
com o `curador-produto`. O escopo resultante segue as mesmas fases, gates e
regras de acionamento dos demais escopos.

#### 2. Novo escopo

Na entrada do Fluxo, o `devflow` verifica primeiro as Diretrizes e
Regras de Produto. Depois, confirma se o novo escopo está definido.
Se o humano quiser fazer uma elicitação especializada, pode
recomendar o `analista`, seguindo o fluxo da [Ideação](#ideação).

Se o humano preferir continuar, o `devflow` ajuda a definir o
escopo por perguntas mediadas. O plano só nasce depois dessa
definição.

#### 3. Arquivo de Planejamento

Fonte de verdade temporária durante o Fluxo. Criado pelo
`devflow` depois da definição do escopo, é entrada e saída de
cada agente. É commitado durante o trabalho como ponto de
salvamento e consultado para retomada e auditoria. É excluído
na finalização autorizada, depois que o plano for transformado no registro
de alterações e o índice for atualizado e verificado. Os planos ficam na
pasta `plan/`. O plano é temporário durante o ciclo e não substitui o
registro histórico. O Registro de Alterações só é produzido quando estiver
previsto na Especificação do Produto; caso contrário, o Fluxo não o cria nem
o atualiza.

O planejamento é produzido pelos agentes e consolidado pelo
`devflow`. O `devflow` apresenta ao humano o recorte do
planejamento que requer decisão, em linguagem comum, traduz número interno
e não cola o arquivo. O Arquivo de Planejamento é a
implementação operacional desse planejamento, usada pelos agentes
durante a execução. O humano não precisa ler o arquivo integralmente,
e os agentes não devem pressupor que ele acompanha seu conteúdo.

##### Formato do arquivo

O arquivo de planejamento segue o template definido pela skill
`planning-and-task-breakdown`.

Para permitir a retomada do Fluxo, mantém:

- `Status` no topo, indicando a fase atual;
- `## Perguntas`, para decisões pendentes do humano;
- `## Evidências de Testes — <fase>`, para evidências produzidas;
- o executor e o modelo utilizados nos registros de trabalho;
- o histórico das alterações relevantes.

O `devflow` atualiza o `Status` quando o agente que conclui
uma fase retorna. Na construção, o arquivo registra etapas concluídas.
Na revisão, registra os resumos dos agentes. Alterações no plano
ocorrem na Revisão do Plano ou no gate de refatoração.

O arquivo é o handoff entre instâncias. Os agentes consultam o
arquivo para recuperar o contexto do Fluxo, em vez de depender
do histórico da conversa.

##### Status válidos

O campo `Status` representa o ponto atual do Fluxo e pode assumir:

- `PLANEJAMENTO`;
- `REVISÃO DO PLANO`;
- `CONSTRUÇÃO`;
- `GATE-REFATORAÇÃO — volta ao planejamento`;
- `REVISÃO DA CONSTRUÇÃO`;
- `TESTES`;
- `FINALIZAÇÃO`.

`INICIALIZAÇÃO` não recebe um `Status` próprio. Ela é uma rotina de
entrada do `devflow`.

### Etapas/Fases

As etapas descrevem o tipo de trabalho realizado, seu resultado e
suas entradas e saídas. A ordem, os gates e os retornos
ficam no [Fluxo das Etapas/Fases](#fluxo-das-etapasfases).

#### Planejamento

Define o escopo técnico, organiza as decisões e produz o
planejamento necessário para a execução. O resultado é um
planejamento consolidado, com critérios e insumos para orientar
as etapas seguintes.

#### Construção

Realiza as alterações previstas no planejamento e integra os
resultados produzidos durante a execução. O resultado é uma
implementação coerente com o escopo e as decisões registradas.

Durante a Construção e as correções, o executor aplica TDD e roda testes
pontuais relacionados às próprias modificações. Esses testes são incluídos
junto com o artefato alterado e verificam a regressão local.

A suíte completa não é executada durante a Construção nem a cada correção.
Ela roda somente na execução final da fase de Testes, depois de todas as
construções e revisões, sobre o conjunto acumulado de alterações do ciclo.

#### Revisão

Revisa o planejamento e a implementação contra o escopo, as
decisões e os critérios definidos. Não é uma etapa independente.
A revisão pode ler arquivos, dar parecer e usar bash para verificação pontual.
Não pode rodar teste completo nem demorado. O motivo é evitar execução longa.
O resultado é um conjunto de achados que orienta decisões de
correção.

Todo achado de revisão recebe uma classificação de severidade: bloqueante,
média ou baixa. Quando houver mais de uma classificação, a maior severidade
define a transição.

Na primeira revisão:

- Bloqueante: depois de corrigido, aciona automaticamente a segunda revisão;
- Média, sem bloqueante: pergunta ao humano se haverá segunda revisão;
- Somente Baixas: segue em frente ou pergunta ao humano se considerar o
  conjunto de Baixas relevante para uma nova revisão.

Da segunda revisão em diante:

- Ausência de achados: encerra a etapa;
- Bloqueante ou Média: pergunta ao humano se haverá a próxima revisão;
- Somente Baixas: segue em frente ou pergunta ao humano se considerar o
  conjunto de Baixas relevante para uma nova revisão.

#### Testes

Verifica o comportamento implementado e a cobertura prevista para
o ciclo. O resultado é um conjunto de evidências sobre a
implementação e os testes executados. Regras:

- A execução final acontece somente depois de todas as construções e revisões.
- A execução final avalia o conjunto acumulado de alterações do ciclo e não é
  repetida a cada correção pequena.
- Se encontrar problemas, o fluxo volta para Construção, passa pela Revisão e
  só então retorna a Testes.
- Depois de duas execuções finais com falha, antes da terceira execução, o
  Fluxo apresenta a situação ao humano e pergunta se realiza uma nova rodada
  ou se faz outra intervenção.
- A regra vale para qualquer falha. A intervenção não permite avançar sem a
  aprovação dos testes.

### Fluxo das Etapas/Fases

#### Agentes e responsabilidades

A tabela a seguir identifica os agentes, as fases em que participam no Fluxo de Desenvolvimento e a responsabilidade de cada um por
fase.

| Agente            | Planejamento             | Construção                | Revisão                        | Testes                 |
|-------------------|--------------------------|---------------------------|--------------------------------|------------------------|
| `devflow`         | Roteia e mantém status   | Roteia e mantém status    | Roteia a revisão               | Roteia e mantém status |
| `curador-produto` | Valida diretrizes        | —                          | Valida aderência às diretrizes| Valida evidências     |
| `eng-software`    | Planeja o código         | TDD e integração          | Corrige achados                | —                      |
| `front`           | Prototipa telas          | Implementa a UI           | Corrige achados visuais        | —                      |
| `dba`             | Modela dados             | Atualiza modelo e scripts | Corrige achados de dados       | —                      |
| `sec`             | Analisa requisitos       | Gera configurações        | Corrige achados de segurança   | Executa roteiro manual |
| `rev`             | —                        | —                         | Faz revisão independente       | —                      |
| `qa`              | Planeja testes           | —                         | —                              | Executa as suítes      |

A disposição dos agentes no processo de desenvolvimento foi otimizada para:

- **separação de contexto** por especialidade;
- **redução de consumo de tokens** via delegação focada;
- **qualidade** através de gates de revisão obrigatórios;
- **governança** com o humano no loop em pontos-chave;
- **higiene de contexto** — cada unidade de trabalho usa a instância
  adequada, com o arquivo de planejamento como handoff.


#### Premissas

1. **Committers e pontos de salvamento**
   - Committers do Fluxo: o `eng-software` commita código, configuração e os
     checkpoints do Arquivo de Planejamento; o `curador-produto` commita a
     documentação e a especificação que edita, inclusive o commit inicial das
     Diretrizes e Regras de Produto no repositório em que trabalha, quando a
     pasta do projeto é a raiz de um repositório git.
   - Especialistas (`dba`, `sec`, `qa`, `front`, `rev`) apenas editam arquivos e
     reportam `[arquivos alterados + resumo]` ao solicitante. O `eng-software`
     revisa o diff do especialista antes de commitar.
   - O `eng-software` carrega e segue a skill
     `git-workflow-and-versioning`: commits atômicos por unidade lógica,
     higiene pré-commit e mensagens Conventional Commit. O `eng-software` não
     inclui alterações alheias não reportadas.
   - As restrições do commit do `curador-produto` estão na regra 1 do agente.
     O Framework não duplica a allowlist de comandos.
   - O Fluxo nunca executa `git push` sem confirmação explícita do humano.

2. **Papel do `devflow`**
   - O `devflow` conhece o Fluxo e atua como roteador,
     delegando o trabalho aos subagentes.
   - Pode usar `bash` e pesquisa web quando a interação com o humano exigir.
   - **Nunca executa** tarefas de domínio por conta própria.

3. **Contrato de retorno**
   - Todo agente persiste o resultado no Arquivo de Planejamento e retorna um resumo de handoff autocontido, proporcional à tarefa. O resumo informa apenas o resultado, os arquivos ou artefatos alterados, decisões ou impactos, bloqueios ou perguntas pendentes e as skills usadas. Deve ter até cinco itens curtos e exceder esse limite apenas quando a omissão impedir a retomada do trabalho. Detalhes ficam no arquivo de planejamento.
   - A última linha informa `Skills: skill1, skill2` ou `Skills: nenhuma`.

4. **Instâncias**
   - Uma instância representa uma unidade de trabalho coerente,
     formada pelo mesmo objetivo, critérios de aceitação, artefatos
     lógicos, papel do agente e premissas do plano.
   - A mudança de fase, sozinha, não obriga a criar uma instância nova.
     O `devflow` reutiliza a instância quando o trabalho continua no
     mesmo objetivo e o contexto permanece relevante e confiável.
   - Uma nova instância é criada quando há mudança de escopo,
     comportamento, arquitetura ou premissa, tarefa independente ou
     paralela, troca de modelo ou capacidade, ou perda de confiança no
     contexto.
   - Toda revisão usa uma instância nova e não reutiliza a instância do
     executor. Correções após revisão podem reutilizar o executor
     quando continuam na mesma unidade de trabalho.
   - Falhas transitórias podem ser reexecutadas na mesma instância.
     Falhas com estado parcial, contraditório ou contaminado exigem
     outra instância.
   - Quando houver dúvida entre reutilizar e criar, o `devflow` cria
     uma instância nova. A decisão considera o custo total da tarefa,
     incluindo contexto acumulado, latência e retrabalho, não apenas
     os tokens da próxima chamada.
   - Antes de trocar ou criar uma instância, o estado e o último
     handoff são persistidos no Arquivo de Planejamento. Instâncias
     novas recebem briefing autocontido. Instâncias reutilizadas
     recebem apenas as mudanças e os trechos necessários.
   - O Fluxo nunca retoma uma sessão arbitrária ou sem referência
     no Arquivo de Planejamento. Se o harness não permitir reutilizar a
     instância registrada, o `devflow` cria outra com o estado
     persistido.

5. **Mediação de perguntas**
   - Perguntas dos agentes passam pelo `devflow`.
   - A mediação usa a skill `question-orchestration`, o Checklist
     estrutural, a Continuidade da mediação e o Prompt-improver
     para handoff.
   - O `devflow` pode usar a skill `humanizer-br` para melhorar
     a clareza das perguntas, respostas e resumos destinados ao
     humano. A skill não decide requisitos nem altera decisões.

6. **Falhas**
   - Falhas de agentes são registradas e encaminhadas ao `devflow`.
   - O `devflow` tenta reexecutar ou encaminhar o trabalho a outro
     agente quando isso não altera premissas nem planejamento.

7. **Escalonamento ao humano**
   - O `devflow` consulta o humano quando o problema pode
      alterar uma premissa, o escopo, o comportamento esperado,
      a arquitetura, o design de alto nível, o planejamento
      apresentado ou uma especificação produzida no ciclo.
   - Especificação, aqui, abrange qualquer artefato de
      especificação do produto, como critérios de aceite,
      requisitos, regras de negócio, RNFs, decisões de
      arquitetura, modelo de dados, threat model com seus
      requisitos de segurança e diagramas, entre outros.
   - Detalhes específicos de implementação, formatação dos
     arquivos de trabalho e registros usados apenas pelos agentes
     não são repassados ao humano quando puderem ser resolvidos
     dentro do planejamento existente.

8. **Agnosticismo dos agentes**
   - Os prompts dos agentes descrevem capacidades, nunca fases.
   - Apenas o `devflow` conhece o Fluxo. Essa regra torna os demais agnósticos: não o mencionam e não encaminham pergunta nem falha a ele. No Fluxo, o `devflow` sempre medeia. Fora do Fluxo, ou no uso parcial, o agente responde a quem o acionou e segue utilizável.

9. **Seleção de modelo**
   - Ao iniciar, o `devflow` sugere um modelo por etapa.
     O humano define se prefere um modelo único, modelos por
     fase ou outro arranjo. O mapa combinado fica registrado
     no arquivo.
   - Se o harness suportar seleção de modelo por chamada,
     o mapa é aplicado em cada spawn. Sem esse suporte, o
     Fluxo pausa antes de uma fase que exija outro modelo.

10. **Estado do Fluxo**
   - O estado vive no arquivo de planejamento e na memória de
     longo prazo.
   - O arquivo preserva o `Status`, as perguntas, as evidências,
     o histórico e os registros necessários para o handoff.

11. **Gestão de contexto**
   - Cada spawn recebe um briefing autocontido e apenas os trechos
     necessários do estado persistido.
   - O harness escolhe o mecanismo adequado para compactar,
     recuperar ou limitar o contexto em cada ambiente.
   - O Fluxo não depende de uma ferramenta específica de
     compactação. O agente lê trechos direcionados e não reinsere
     arquivos e logs completos no contexto.

#### Fluxo Detalhado

Em cada transição, o `devflow` lê o Arquivo de Planejamento,
identifica a fase pelo `Status`, aciona o agente adequado e recebe
um resumo curto. Os passos abaixo agrupam ações relacionadas, sem
alterar a ordem das chamadas, as decisões ou as transições de
`Status`. Se houver falha, re-spawna o agente ou consulta o humano
conforme as regras de falha.

![Fluxo Detalhado de Desenvolvimento Agêntico](./svgImage/FluxoDetalhado.svg)

1. **Inicialização**

   1.1. **Verificação inicial das Diretrizes e Regras de Produto**:
   Ao receber uma solicitação, o `devflow` primeiro aciona o
   `curador-produto` para verificar se a Especificação do Produto, os
   Testes de Validação de Produto e as Instruções por Agente estão adequados.
   Se houver um escopo apresentado, ele serve de contexto para a
   verificação. O `curador-produto` distingue artefatos ausentes de lacunas em
   artefatos existentes e retorna o resultado.

   1.2. **Ausência ou lacuna nas diretrizes**: Se os artefatos estiverem
   ausentes, o `devflow` pergunta ao humano: "Deseja inicializar as Diretrizes
   e Regras de Produto agora, a partir dos templates, e personalizar?". Se o
   humano recusar, o escopo original permanece e a ausência é registrada em
   `## Perguntas`. Se aceitar, o `devflow` repassa o aval ao `curador-produto`,
   que executa `opencode-iniciar-diretrizes` e abre a personalização por
   entrevista.

   Depois da criação dos arquivos, o `curador-produto` pergunta: "Posso fazer
   o commit com os três arquivos criados?". O commit inicial só ocorre quando
   a pasta do projeto é a raiz de um repositório git e o humano confirma. Sem
   repositório ou em uma subpasta de outro repositório, o `curador-produto` não
   commita e avisa que o commit fica para depois.

   Se os artefatos existirem, mas tiverem lacunas, o `devflow` pergunta ao
   humano se deseja transformar o escopo do ciclo na definição das Diretrizes
   e Regras de Produto. Se o humano recusar, o escopo original permanece e a
   lacuna é registrada em `## Perguntas`. Se aceitar, o escopo passa a ser a
   definição das Diretrizes e Regras de Produto, e o `devflow` medeia com o
   `curador-produto` o detalhamento do trabalho, das decisões e das aprovações.

   1.3. **Entrada e definição do escopo**: Depois da verificação e da
   decisão sobre as lacunas, o humano apresenta ou confirma o escopo.
   Se o escopo não estiver definido, o `devflow` informa que o
   `analista` pode ser mais adequado para conduzir a elicitação e
   pergunta ao humano se deseja utilizar esse Fluxo. Se o humano
   utilizar o `analista`, o `devflow` aguarda o retorno com o escopo
   definido na conversa ou em um artefato. Se preferir continuar com
   o `devflow`, ele conduz perguntas mediadas até o escopo estar
   definido. Se o escopo já estiver definido, o `devflow` confirma o
   entendimento com o humano.

   1.4. **Criação do Arquivo de Planejamento**: Depois que o escopo e
   a decisão sobre as diretrizes estiverem definidos, o `devflow`
   cria o Arquivo de Planejamento e registra o escopo, sua origem
   quando aplicável, o resultado da verificação e as decisões
   iniciais. O arquivo recebe `Status: PLANEJAMENTO`. O Fluxo não
   cria o arquivo antes da definição do escopo.

2. **Planejamento**

   2.1. **Consultas especializadas**: O `devflow` aciona os agentes
   responsáveis pelos itens do escopo e do plano, na seguinte ordem:

   1. `eng-software` para planejar a implementação;
   2. `front`, se houver interface de usuário, para prototipar as telas;
   3. `dba` para modelar os dados e registrar alterações de modelo, schema ou migrações;
   4. `sec` para analisar os requisitos de segurança e registrar ameaças e controles;
   5. `qa` para planejar os testes previstos no ciclo, conforme o plano e a especificação de
      Testes de Validação de Produto.

   Cada agente registra o resultado no Arquivo de Planejamento e retorna um resumo curto.

   2.2. **Validação das especificações**: Toda especificação produzida ou alterada nas consultas é
   sempre apresentada ao humano para validação. O especialista entrega a apresentação pronta (texto
   ou esboço) no retorno, e o `devflow` a apresenta ao humano na conversa, com referência ao arquivo
   para leitura opcional. Abrange qualquer artefato de especificação do produto, como critérios de
   aceite, requisitos, regras de negócio, RNFs, decisões de arquitetura, modelo de dados, threat
   model com seus requisitos de segurança e diagramas, entre outros. Quando o item envolver
   diagrama, o especialista entrega no retorno um esboço curto no formato definido pela
   Especificação do Produto do projeto, também copiado no Arquivo de Planejamento, sem criar arquivo
   provisório de documentação; o diagrama definitivo é gerado na Construção. O ciclo só transita
   depois da validação do humano sobre o conjunto apresentado.

   2.3. **Dúvidas e decisões**: Agentes com dúvidas salvam o progresso parcial e retornam ao
   `devflow` para mediação. Decisões não triviais são mediadas com o humano. Arquivos grandes
   podem exigir divisão de escopo e desvios de identidade visual exigem nova aprovação.

   2.4. **Transição para a revisão do plano**: Depois de consolidar os retornos e das
   validações humanas das especificações, o `devflow` atualiza o arquivo para
   `Status: REVISÃO DO PLANO`.

3. **Revisão do plano**

   3.1. **Revisão e achados**: O `devflow` aciona uma nova instância do `rev`. O `rev` revisa o
   plano com as skills de domínio aplicáveis, usando o plano e os insumos originais do humano,
   segue a regra da fase Revisão e retorna os achados no formato
   `achado · ação · severidade`. O `devflow` registra o resultado e encaminha cada achado
   ao especialista responsável.

   3.2. **Correções e novas revisões**: Quando a revisão do plano encontrar achados que exigem
   correção, o `devflow` aciona os especialistas responsáveis e registra as correções. A primeira
   revisão sem achados encerra a etapa sem nova revisão. Se houver somente achados de severidade
   baixa, o fluxo segue em frente ou pergunta ao humano se considerar o conjunto de Baixas relevante
   para uma nova revisão. Um achado de severidade bloqueante, depois de corrigido, aciona
   automaticamente a segunda revisão. Um achado de severidade média sem bloqueante exige perguntar
   ao humano se haverá segunda. Da segunda revisão em diante, a ausência de achados encerra a etapa;
   um achado bloqueante ou médio exige perguntar ao humano se haverá a próxima; somente Baixas
   permitem seguir em frente ou perguntar ao humano quando o conjunto parecer relevante.

   3.3. **Aprovação e transição**: O `devflow` consolida o planejamento e apresenta ao humano o
   recorte que requer decisão. A apresentação segue a regra do recorte na seção 3. O humano
   decide sobre o planejamento apresentado, não sobre o arquivo operacional. Depois da
   aprovação, o `devflow` atualiza o arquivo para `Status: CONSTRUÇÃO`.

4. **Construção**

   4.1. **Execução da construção**: O `devflow` aciona, na sequência
   técnica prevista no plano, os agentes responsáveis pelos itens da
   construção. Cada agente produz os artefatos atribuídos ao seu
   escopo, quando previstos no plano:

   1. `dba` para produzir ou atualizar o modelo de dados, as migrações e os demais artefatos de
      banco previstos no plano;
   2. `front`, se houver interface, para implementar as telas conforme o protótipo aprovado;
   3. `eng-software` para conduzir TDD, integrar os artefatos, normalizar o lote e criar o
      commit conforme a skill `git-workflow-and-versioning`, depois das validações do passo
      4.2, quando a construção produzir ou alterar especificação.

   4.2. **Alteração de especificação na construção**: Se a construção produzir ou alterar qualquer
   especificação, inclusive diagrama que represente design de alto nível, o especialista informa o
   `devflow`, que apresenta a alteração ao humano para validação antes de prosseguir e antes do
   commit. O diagrama definitivo previsto no planejamento é gerado nesta etapa conforme a
   Especificação do Produto do projeto. Mudança de alto nível que altere o diagrama acordado exige
   nova validação do humano.

   4.3. **Gate e transição**: Se a execução atingir o gate de refatoração ou exigir mudança
   significativa no plano, o `eng-software` informa o `devflow`, que apresenta ao humano o
   impacto da integração. O humano decide entre:

   1. manter o planejamento e ajustar apenas a implementação;
   2. aprovar um ajuste mínimo e registrá-lo no Arquivo de Planejamento;
   3. retornar ao Planejamento para revisar as premissas, o comportamento ou a arquitetura.

   O `devflow` não escolhe sozinho entre essas opções. A Construção só prossegue depois da
   decisão humana. Quando a construção for concluída, o `devflow` atualiza o arquivo para
   `Status: REVISÃO DA CONSTRUÇÃO`.

5. **Revisão da construção**

   5.1. **Revisão e achados**: O `devflow` aciona uma nova instância do `rev` para verificar a
   implementação contra o plano, as especificações e os artefatos produzidos. O `rev` segue a
   regra da fase Revisão, não corrige a implementação, retorna os achados no formato
   `achado · ação · severidade`, e o `devflow` os encaminha aos especialistas responsáveis.

   5.2. **Correção e novas revisões**: Quando a revisão da construção encontrar achados que exigem
   correção, o especialista responsável os corrige e o `devflow` aplica a regra da fase Revisão.
   A primeira revisão sem achados encerra a etapa sem nova revisão. Se houver somente achados de
   severidade baixa, o fluxo segue em frente ou pergunta ao humano se considerar o conjunto de
   Baixas relevante para uma nova revisão. Um achado de severidade bloqueante, depois de corrigido,
   aciona automaticamente a segunda revisão. Um achado de severidade média sem bloqueante exige
   perguntar ao humano se haverá segunda. Da segunda revisão em diante, a ausência de achados
   encerra a etapa; um achado bloqueante ou médio exige perguntar ao humano se haverá a próxima;
   somente Baixas permitem seguir em frente ou perguntar ao humano quando o conjunto parecer
   relevante. A contagem da série não reinicia quando uma falha de testes devolve o ciclo à
   Construção e a esta revisão.

   5.3. **Transição para Testes**: Quando a revisão da construção terminar, o `devflow` atualiza
   o arquivo para `Status: TESTES`.

6. **Testes**

   6.1. **Execução e evidência**: O `devflow` aciona o `qa` para executar `testes-produto` e os
   testes previstos no plano, conforme a especificação de Testes de Validação de Produto. O `qa` não
   analisa código e registra no Arquivo de Planejamento a evidência do agregador no formato JSON
   `{ status, findings[] }`.

   6.2. **Segurança e validação da evidência**: Depois da execução, o `devflow` aciona o `sec`
   para executar o roteiro manual de segurança e registrar o resultado. Em seguida, aciona o
   `curador-produto` para validar a evidência do agregador contra a especificação de Testes por
   Especialidade.

   6.3. **Falhas e retorno**: Se houver falha, o `devflow` encaminha a correção conforme a
   especialidade:

   - backend: `eng-software`;
   - dados: `dba`;
   - segurança automática: `sec`;
   - frontend: `front`.

   Depois da correção, o `devflow` retorna à Construção. A Construção integra a correção, normaliza
   o lote e cria o commit conforme a skill `git-workflow-and-versioning`; a suíte final não é
   executada a cada alteração. Quando todas as construções e a revisão da construção terminarem,
   retorna a Testes e reexecuta obrigatoriamente os testes automáticos determinísticos sobre o
   conjunto acumulado. Uma falha não pode ser aceita ou contornada: a fase só avança quando os
   testes passam. Depois de duas execuções finais com falha, o `devflow` apresenta a situação ao
   humano, antes da terceira execução, e pergunta se realiza uma nova rodada ou se faz outra
   intervenção. A pergunta ocorre diante de qualquer falha, mesmo que as falhas sejam diferentes.
   A intervenção ou análise diagnóstica não autoriza seguir sem aprovação dos testes. Se o humano
   autorizar nova tentativa,
   o fluxo retorna à Construção e depois à Revisão. Se a falha exigir mudança de escopo ou
   comportamento, o `devflow` retorna ao Planejamento. Caso contrário, retorna à Construção e
   depois à revisão.

   6.4. **Transição para Finalização**: Quando os testes e a validação das evidências terminarem,
   o `devflow` atualiza o arquivo para `Status: FINALIZAÇÃO`.

7. **Finalização**

   7.1. **Revisão final e lacunas**: O `devflow` aciona o `curador-produto` para revisar as
   especificações e verificar se os artefatos obrigatórios estão presentes. O `curador-produto`
   retorna as lacunas encontradas. Se houver lacunas, o `devflow` aciona o `eng-software` para
   criar ou atualizar os artefatos de especificação necessários.

   7.2. **Revalidação**: Depois de cada correção, antes de iniciar uma nova
   revalidação, o `devflow` pergunta ao humano se deseja continuar. Se a
   resposta for afirmativa, aciona o `curador-produto` para revalidar as
   especificações. Se a resposta for negativa, interrompe o Fluxo, registra
   as lacunas restantes e preserva o Arquivo de Planejamento e os artefatos
   auxiliares. Se a revalidação encontrar novas lacunas, o mesmo gate deve
   ser aplicado antes de outro ciclo de correção e revalidação.

   7.3. **Conclusão, registro e exclusão do planejamento**: Quando os gates forem concluídos, o
   `devflow` informa ao humano que o Fluxo está pronto para finalização e solicita a autorização
   de finalização. Se o Registro de Alterações estiver previsto na Especificação do Produto, essa
   autorização já inclui, sem pedido separado, transformar o plano temporário em um registro conforme a
   regra da Especificação do Produto (sintético, conceitual, dentro do teto), atualizar ou criar o índice,
   conferir tamanho e conteúdo proibido antes de commitar, verificar o registro e o índice e só então
   excluir o Arquivo de Planejamento e os artefatos auxiliares. Se o registro não estiver previsto, o
   Fluxo não o cria nem atualiza, e a autorização cobre apenas a exclusão ordenada do plano e dos
   artefatos auxiliares.
   Após a autorização, o `curador-produto` executa as ações aplicáveis na ordem indicada. Sem
   autorização de finalização, o plano e os artefatos auxiliares permanecem preservados.
