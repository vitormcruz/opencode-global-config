# Documentação do Harness Conf

Aqui tem o índice para toda a documentação do Harness Conf, use-o para chegar a cada uma individualmente.
Adicionalmente, a seção de especificação de produto define a documentação em si, para que os agentes de 
codificação saibam o que se espera que seja documentado/testado neste projeto, e garantam que modificações no 
código estejam sincronizadas com a sua especificação.

## Índice dos Documentos de Especificação

| Elemento | Documento |
|----------|-----------|
| [Regras de Negócio](specs/regras-negocio.md) | `docs/specs/regras-negocio.md` |
| [Critérios de Aceite + Requisitos](specs/) | `docs/specs/` |
| [RNFs Gerais](specs/rnf-gerais.md) | `docs/specs/rnf-gerais.md` |
| [Segurança (Threat Model e Requisitos)](specs/Seguranca.md) | `docs/specs/Seguranca.md` |
| [ADR (Arquitetura)](adr/) | `docs/adr/` |
| [Arquitetura (Diagrama Gerado)](adr/diagrama-c4-l1.md) | `docs/adr/diagrama-c4-l1.md` a `diagrama-c4-l3.md` |
| [UPSTREAM.md (skills externas)](../harness-conf/skills/) | `harness-conf/skills/<skill>/UPSTREAM.md` |
| [README — Dependências](../README.md) | `README.md` |
| [Workflows de Agentes de IA](specs/framework-desenvolvimento-agentico.md) | `docs/specs/framework-desenvolvimento-agentico.md` |
| [Workflow de Definição de Escopo](specs/workflow-definicao-escopo.md) | `docs/specs/workflow-definicao-escopo.md` |
| [Workflow Agêntico Simples](specs/workflow-agentico-simples.md) | `docs/specs/workflow-agentico-simples.md` |
| [Testes de Validação de Produto](specs/testes/testes-validacao-produto.md) | `docs/specs/testes/testes-validacao-produto.md` |
| [Registro de Alterações](changes/README.md) | `docs/changes/` |


## Especificação do Produto

Esta seção especifica como o escopo deve ser definido/elicitado, o que é usado como documentação de 
especificação, quais testes os agentes devem realizar, seus formatos e onde essa documentação repousa 
no repositório. Isso serve para:

  1. Dar perenidade as informações do projeto, facilitando a comunicação e o entendimento do que 
     o produto trata e faz;
  2. Contextualizar e criar cercas par agentes de desenvolvimento que atuem neste produto.


### Definição de Escopo

O analista deve elicitar, para cada história de usuário:
- Regras de Negócio (comportamentos e restrições que o pacote de
  configuração deve impor)
- Requisitos funcionais e não funcionais
- Critérios de aceitação por exemplos
- Organizar tudo por histórias de usuário
- Critérios de aceitação devem referenciar:
    - Requisitos funcionais, que, por sua vez, referenciam regras de
      negócio, ou;
    - Requisitos não funcionais.
- Nenhum requisito pode ficar sem critério, e vice-versa
- Toda Regra de Negócio deve ter pelo menos um Requisito Funcional
  associado
- Nem todo Requisito Funcional precisa necessariamente ter uma Regra de
  Negócio associada
- Requisitos Não Funcionais associados a uma história ficam no arquivo
  da história e são validados por critérios de aceite daquela história
- Requisitos Não Funcionais gerais (transversais, sem história
  específica) são:
    - Consolidados em `docs/specs/rnf-gerais.md`
    - Derivados em Critérios de Aceitação no mesmo arquivo, com uma
      seção para cada RNF
- O humano pode iniciar a implementação imediatamente após elicitar uma
  história — nesse caso a história fica apenas no arquivo de planejamento
  e pode ser descartada após o ciclo.
- O humano pode também elicitar múltiplas histórias antecipadamente para
  iniciar os trabalhos posteriormente, uma por vez — nesse caso o
  analista salva cada história em `docs/backlog/` (um arquivo Markdown
  por história).


### Elementos de Especificação

| Elemento | Formato/Ferramenta | Agente Responsável | Destino |
|----------|-------------------|-------------------|---------|
| Regras de Negócio | Lista Numerada | eng-software | docs/specs/regras-negocio.md |
| Critérios de Aceite + Requisitos | Concordion-Markdown — spec executável (Concordion/Groovy) | eng-software | docs/specs/ |
| RNFs Gerais | Concordion-Markdown — spec executável (Concordion/Groovy) | eng-software | docs/specs/rnf-gerais.md |
| Threat Model e Requisitos de Segurança | Concordion-Markdown — spec executável | sec | docs/specs/Seguranca.md |
| Regras de Produto | Tabela | eng-software | armazenado no planejamento e descartado depois |
| ADR (Arquitetura) | Concordion-Markdown (asserção executável obrigatória) | eng-software | docs/adr/ |
| Arquitetura (Diagrama Gerado) | Mermaid — C4 L1/L2/L3 gerado dos ADRs | eng-software | docs/adr/diagrama-c4-l1.md, docs/adr/diagrama-c4-l2.md, docs/adr/diagrama-c4-l3.md |
| UPSTREAM.md (skills externas) | Markdown padronizado | eng-software | harness-conf/skills/<skill>/UPSTREAM.md |
| README — Dependências | Markdown (seção do README) | eng-software | README.md |
| Workflows de Agentes de IA | Markdown | eng-software | docs/specs/framework-desenvolvimento-agentico.md |
| Workflow de Definição de Escopo | Markdown | eng-software | docs/specs/workflow-definicao-escopo.md |
| Workflow Agêntico Simples | Markdown | eng-software | docs/specs/workflow-agentico-simples.md |
| Testes de Validação de Produto | Markdown | curador-produto | docs/specs/testes/testes-validacao-produto.md |
| Registro de Alterações | Markdown de até 50 linhas por ciclo + índice | curador-produto | docs/changes/ |

#### Regras de Documentação

##### Regras Gerais
- Documentação complementa o código, não o repete
- Doc derivável do código não se armazena — gere sob demanda
- Doc desatualizada é pior que ausência de doc
- Preferir formatos versionáveis (Markdown)
- Preferir especificações executáveis a documentação passiva
- Toda especificação produzida ou alterada é sempre apresentada ao
  humano para validação antes de avançar; inclui threat model,
  requisitos de segurança e especificações executáveis. A fonte da
  regra é o Framework de Desenvolvimento Agêntico; este documento
  referencia, não duplica. Alteração de especificação surgida durante
  a construção é mostrada ou perguntada ao humano e validada antes
  de commitar
- Especificações com síntese e clareza: um conceito por item, frases
  curtas, glossário fixo sem sinônimos, critério verificável e
  identificador estável; EARS apenas como referência opcional para
  regras condicionais complexas; sem formulários longos

###### Regras de Negócio
- Derivado das histórias de usuário
- Formato de lista numerada, cada uma com a regra descrita claramente
- Cada regra deve ter um identificador único (ex: RN-001) para ser
  referenciada pelos requisitos funcionais
- Nenhuma Regra de Negócio pode ficar sem Requisito Funcional associado

###### Critérios de Aceite + Requisitos
- Cada funcionalidade deve ter arquivo de spec separado
- Critérios de aceite organizados por funcionalidade com base em coesão
- Cada critério de aceite deve referenciar o requisito (funcional ou não
  funcional) ao qual pertence
- Requisitos funcionais devem referenciar a(s) regra(s) de negócio que
  os originam (ex: RN-001)
- Nenhum requisito funcional ou não funcional pode ficar sem critério
  de aceite
- Todo exemplo da spec referencia a origem (requisito/regra) que o
  motivou
- Specs executadas pelo Concordion (fixtures Groovy); o texto é a spec —
  editar o texto muda o veredito do teste (link texto↔teste)
- Especificação executável É UM TESTE: toda spec executável pertence
  à suíte da sua especialidade e roda dentro dela (ex.: spec de
  segurança roda na suíte `testes-produto/seguranca`)

###### RNFs Gerais
- Arquivo sempre presente em `docs/specs/rnf-gerais.md`; fica vazio se
  não houver RNFs transversais
- Cada RNF com identificador (ex: `RNF-G-001`)
- Cada RNF com medida quantitativa objetiva em frase curta (sem
  formulário de campos)
- Critérios executáveis; estratégia de execução avaliada por RNF

###### Threat Model e Requisitos de Segurança
- Especificação de segurança em `docs/specs/Seguranca.md`: threat
  model e requisitos de segurança do pacote, com verificações
  executáveis por tabela Concordion
- O `sec` produz e altera; toda versão é sempre apresentada ao humano
  para validação (regra geral acima, fonte no Framework)
- Requisitos de segurança com critério verificável e identificador
  estável, na disciplina de estilo das Regras Gerais
- Specs de segurança executáveis pertencem à suíte da especialidade
  correspondente (regra de Critérios de Aceite + Requisitos)

###### Regras de Produto
- Formato tabular: Regra | Descrição | Exceções
- Escopo: decisões que guiam a implementação (comportamentos padrão,
  limites, validações que o pacote deve impor)
- Descartadas junto com o arquivo de planejamento ao fim do ciclo

###### ADR (Arquitetura)
- Um arquivo Concordion-Markdown por decisão relevante em `docs/adr/`,
  numeração sequencial (padrão já existente no repo)
- Estrutura: Contexto | Decisão | Consequências | Alternativas
  consideradas | Asserção executável
- A asserção executável (fitness function) é OBRIGATÓRIA em todo ADR
  novo: valida que a decisão está implementada
- Os ADRs legados (`docs/adr/0001`–`0006`) foram retrofitados com fixtures
  Concordion e a seção "Asserções executáveis"
- ADRs nunca são deletados — apenas superseded (novo ADR referencia o
  anterior)

###### Arquitetura (Diagrama Gerado)
- No Planejamento, o esboço curto do diagrama usa o formato do
  definitivo deste projeto e é apresentado ao humano na conversa,
  copiado no Arquivo de Planejamento, sem criar arquivo provisório
  de documentação (fonte: Framework de Desenvolvimento Agêntico)
- Gerado pelo eng-software a partir dos ADRs + análise do código
  (codebase-memory)
- Segue o modelo C4, níveis 1, 2 e 3:
  - L1 (diagrama-c4-l1.md): sistema e seus atores/sistemas externos
  - L2 (diagrama-c4-l2.md): containers internos (scripts, pacote
    Python, harness-conf, destinos sincronizados)
  - L3 (diagrama-c4-l3.md): componentes internos dos containers
- Gate de julgamento do L3: o diagrama não cobre todo o código; o
  eng-software inclui apenas as partes mais importantes ou
  complexas; componentes iguais e padronizados, repetidos, não
  entram. O critério de seleção é do eng-software na geração
- Formato: bloco Mermaid (C4Context para L1, C4Container para L2,
  C4Component para L3)
- Regenerar sempre que um ADR for adicionado ou superseded
- Não editar manualmente — é artefato gerado

###### UPSTREAM.md (skills externas)
- Regra canônica na seção "Upstream de Skills Externas" do `AGENTS.md`;
  este documento referencia, não duplica
- Presente em toda skill baseada em repositório externo

###### README — Dependências
- Regra canônica na seção "README" do `AGENTS.md`; este documento
  referencia, não duplica
- Atualizada sempre que bootstrap, scripts, skills ou requisitos de
  instalação mudarem

###### Workflows de Agentes de IA
- O Framework de Desenvolvimento Agêntico é a fonte de verdade do fluxo agêntico
  e documenta os papéis dos agentes, a sequência de trabalho,
  os handoffs, os gates e os contratos entre fases.
- Apenas o `devflow` conhece o Fluxo; os demais agentes são agnósticos.
- São especificações documentais, não especificações executáveis. Não usam
  Concordion e não pertencem às suítes `testes-produto`.
- O `eng-software` mantém o Framework deste produto. Antes de criar ou
  revisar o Framework, carrega `writing-for-agents`.
- Toda alteração em `harness-conf/agents/` deve ser refletida no Framework
  relacionado.
- Toda alteração no Framework deve ser refletida nos agentes relacionados.
- A consistência entre agentes e o Framework deve ser verificada pelos
  testes estruturais do repositório.

###### Workflow de Definição de Escopo
- É um workflow independente de elicitação em que o `analista` conversa
  diretamente com o humano.
- É uma especificação documental, não executável: não usa Concordion e não
  pertence às suítes `testes-produto`.
- O `eng-software` mantém este workflow; antes de criá-lo ou revisá-lo,
  carrega `writing-for-agents`.
- Alterações nos agentes ligados ao workflow devem ser refletidas nele e
  vice-versa; a consistência é verificada pelos testes estruturais do
  repositório.

###### Workflow Agêntico Simples
- É um ciclo genérico de planejar, executar e revisar uma mudança aprovada;
  é uma versão simplificada de outro framework agêntico.
- Não substitui o Framework de Desenvolvimento Agêntico.
- É uma especificação documental, não executável: não usa Concordion e não
  pertence às suítes `testes-produto`.
- O `eng-software` mantém este workflow; antes de criá-lo ou revisá-lo,
  carrega `writing-for-agents`.

###### Testes de Validação de Produto
- Os testes de validação de produto validam o produto inteiro: são a
  verificação de qualidade completa executada na finalização do ciclo de
  desenvolvimento e em processos de CI/CD, sobre o conjunto acumulado de
  alterações — não ferramenta de trabalho individual por agente.
- É a especificação própria das suítes de validação do produto: define
  as suítes, os critérios de execução, as ferramentas, os limites e o
  formato de saída do agregador `testes-produto`.
- É uma especificação documental, não executável: não usa Concordion e
  não pertence às suítes `testes-produto`.
- Este README e o `AGENTS.md` apenas referenciam o arquivo e não
  reproduzem seus critérios, ferramentas ou scripts.
- O `curador-produto` mantém esta especificação; a evolução das suítes
  acontece por entrevista aprovada pelo humano.
###### Registro de Alterações
- É o registro histórico do ciclo, derivado do arquivo de planejamento.
- Conta o que mudou no produto em nível conceitual: a decisão ou regra nova, o motivo dela e as especificações
  que mudaram junto, linkadas no texto. Detalhe operacional fica no plano e não entra no registro: agentes e
  modelos usados, hashes de commit, evidências de teste, histórico de tarefas e caminhos de código.
- Todo registro identifica pelo menos uma pessoa. Pessoa é ser humano que participou das decisões do ciclo;
  agentes e modelos não são pessoas do registro.
- Estrutura fixa, nesta ordem:
  - Título curto, com o nome conceitual da mudança;
  - Linha "Encerrado em AAAA-MM-DD.";
  - `## Resumo`: parágrafos curtos, com links para as especificações alteradas;
  - `## Pessoas`: uma linha por pessoa, com o papel que exerceu;
  - Linha final apontando o arquivo de planejamento no histórico do git.
- Até 50 linhas físicas no arquivo, contadas por um teste automatizado do repositório, cada linha dentro
  do limite de 120 colunas do repositório. Se passar do teto, o registro tem excesso; corte o que não
  for mudança conceitual; conceito não se corta sem decisão do humano.
- Escrita sintética e direta: frases curtas, um conceito por parágrafo, linguagem de pessoa fora do ciclo, sem
  jargão de execução nem lista técnica. Quem ler só o registro entende o que mudou no produto e por quê.
- Cada ciclo tem um arquivo próprio e uma entrada no índice. O destino deste produto é `docs/changes/`,
  registrado nesta Especificação do Produto. A entrada do índice traz a data, o título linkado ao arquivo e
  uma frase com a mudança conceitual.
- O registro não substitui as especificações nem o plano durante a execução. Não é um plano de execução, ADR
  ou especificação executável. Depois de escrito, não é editado; o ciclo seguinte cria outro.
- Na finalização autorizada, o `curador-produto`, sempre por solicitação de quem o acionou, transforma o
  plano em registro dentro desta regra, atualiza ou cria o índice, confere em ambos o tamanho e o
  conteúdo proibido antes de commitar e só então exclui o plano e os artefatos auxiliares.

