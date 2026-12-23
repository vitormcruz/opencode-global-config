<!-- TEMPLATE: documentação do projeto-alvo que vira o README.md da pasta
     de documentação. Título, índice e a seção de Especificação do Produto
     que especifica a documentação em si. Ponto de partida das Diretrizes e
     Regras de Produto; copie e adapte seção por seção com o humano.
     Ao usar, substitua <nome do projeto> pelo nome do projeto-alvo. -->

# Documentação do <nome do projeto>

Aqui tem o índice para toda a documentação do projeto, use-o para chegar a cada uma individualmente.
Adicionalmente, a seção de especificação de produto define a documentação em si, para que os agentes de
codificação saibam o que se espera que seja documentado/testado neste projeto, e garantam que modificações no
código estejam sincronizadas com a sua especificação.

## Índice dos Documentos de Especificação

| Elemento | Documento |
|----------|-----------|
| [Regras de Negócio](specs/regras-negocio.md) | `docs/specs/regras-negocio.md` |
| [Critérios de Aceite + Requisitos](specs/) | `docs/specs/` |
| [RNFs Gerais](specs/rnf-gerais.md) | `docs/specs/rnf-gerais.md` |
| [Modelo de Dados](modelo.dbml) | `docs/modelo.dbml` |
| [Threat Model](threat-model.md) | `docs/threat-model.md` |
| [Testes de Validação de Produto](specs/testes/testes-validacao-produto.md) | `docs/specs/testes/` |
| [Identidade Visual](../plan/ui/) | `plan/ui/` |
| [ADR (Arquitetura)](adr/) | `docs/adr/` |
| [Arquitetura (Diagrama Gerado)](adr/diagrama-c4-l1.md) | `docs/adr/diagrama-c4-l1.md` a `diagrama-c4-l3.md` |
| [Registro de Alterações](changes/README.md) | `docs/changes/` |

## Especificação do Produto

Esta seção especifica como o escopo deve ser definido/elicitado, o que é usado como documentação de
especificação, quais testes os agentes devem realizar, seus formatos e onde essa documentação repousa
no repositório. Isso serve para:

  1. Dar perenidade as informações do projeto, facilitando a comunicação e o entendimento do que
     o produto trata e faz;
  2. Contextualizar e criar cercas par agentes de desenvolvimento que atuem neste produto.

### Definição de Escopo

O analista deve elicitar:
- Regras de Negócio
- Requisitos funcionais e não funcionais
- Critérios de aceitação por exemplos
- Organizar tudo por histórias de usuário
- Critérios de aceitação devem referenciar:
    - Requisitos funcionais, que, por sua vez, referenciam regras de negócio, ou;
    - Requisitos não funcionais.
- Nenhum requisito pode ficar sem critério, e vice-versa
- Toda Regra de Negócio deve ter pelo menos um Requisito Funcional associado
- Nem todo Requisito Funcional precisa necessariamente ter uma Regra de Negócio associada
- Regras de controle de acesso são transversais e devem ser elicitadas como
  uma matriz separada (`RN-ACL`), não como itens sequenciais da lista de
  regras de negócio
- Requisitos Não Funcionais associados a uma funcionalidade ficam no arquivo
  da história e são validados por critérios de aceite daquela história
- Requisitos Não Funcionais gerais (transversais, sem história específica) são:
    - Consolidados em `docs/specs/rnf-gerais.md`
    - Derivados em Critérios de Aceitação no mesmo arquivo, com uma seção para cada RNF
- O humano pode iniciar a implementação imediatamente após elicitar uma história — nesse caso
  a história fica apenas no arquivo de planejamento e pode ser descartada após o ciclo.
- O humano pode também elicitar múltiplas histórias antecipadamente para iniciar os trabalhos
  posteriormente, uma por vez — nesse caso o analista salva cada história em `docs/backlog/`
  (um arquivo Markdown por história).

### Elementos de Especificação

| Elemento | Formato/Ferramenta | Agente Responsável | Destino |
|----------|-------------------|-------------------|---------|
| Regras de Negócio | Lista Numerada + Matriz ACL | eng-software | docs/specs/regras-negocio.md |
| Critérios de Aceite + Requisitos | Concordion | eng-software | docs/specs/ |
| RNFs Gerais | Concordion | eng-software | docs/specs/rnf-gerais.md |
| Regras de Produto | Tabela | eng-software | armazenado no planejamento e descartado depois |
| Modelo de Dados | DBML | dba | docs/modelo.dbml |
| Threat Model | Concordion - Markdown | sec | docs/threat-model.md |
| Plano de Testes Manuais | Markdown | qa | nenhum |
| Identidade Visual | Protótipo HTML/SVG | front | plan/ui/ |
| ADR (Arquitetura) | Concordion - Markdown | eng-software | docs/adr/ |
| Arquitetura (Diagrama Gerado) | Mermaid | eng-software | docs/adr/diagrama-c4-l1.md a diagrama-c4-l3.md |
| Testes de Validação de Produto | Markdown | curador-produto | docs/specs/testes/testes-validacao-produto.md |
| Registro de Alterações | Markdown de até 50 linhas por ciclo + índice | curador-produto | docs/changes/ |

#### Regras de Documentação

##### Regras Gerais
- Toda especificação produzida ou alterada é sempre apresentada ao
  humano para validação antes de considerar o trabalho concluído;
  auto-revisão do agente não substitui essa validação
- Documentação complementa o código, não o repete
- Doc derivável do código não se armazena — gere sob demanda
- Doc desatualizada é pior que ausência de doc
- Preferir formatos versionáveis (Markdown, Mermaid, DBML)
- Preferir especificações executáveis a documentação passiva —
  Concordion-Markdown é o formato padrão para regras que podem ser validadas
  por código
- Disciplina de escrita: um conceito por item; frase curta; glossário
  fixo, sem sinônimos para o mesmo termo; todo critério verificável e
  com identificador estável
- EARS é referência opcional para regras condicionais complexas;
  não é obrigatório e não substitui o critério verificável
- Sem formulários longos: campos só quando a informação é necessária

###### Regras de Negócio
- Derivado das histórias de usuário
- Formato de lista numerada, cada uma com a regra descrita claramente
- Cada regra deve ter um identificador único (ex: RN-001) para ser referenciada pelos requisitos funcionais
- Nenhuma Regra de Negócio pode ficar sem Requisito Funcional associado
- Regras de controle de acesso (permissionamento) são separadas das regras sequenciais:
  - Agrupadas em `## Controle de Acesso por Perfil` com identificador único `RN-ACL`
  - Formato: matriz tabular Funcionalidade × Perfil, células ✅/❌
  - Uma única seção `RN-ACL` por arquivo — cobre todas as funcionalidades do módulo
  - Referenciada nos requisitos como `*(RN-ACL)*`, igual a qualquer outra RN

###### Critérios de Aceite + Requisitos
- Cada funcionalidade deve ter um arquivo Concordion separado
- Critérios de aceite devem estar organizados por funcionalidade com base em coesão
- Cada critério de aceite deve referenciar o requisito (funcional ou não funcional) ao qual pertence
- Requisitos funcionais devem referenciar a(s) regra(s) de negócio que os originam (ex: RN-001)
- Nenhum requisito funcional ou não funcional pode ficar sem critério de aceite

###### RNFs Gerais
- Arquivo sempre presente em `docs/specs/rnf-gerais.md`; fica vazio se não houver RNFs transversais
- Formato Concordion-Markdown; cada RNF com identificador (ex: `RNF-G-001`)
- Cada RNF declara sua medida quantitativa objetiva em frase curta
  (ex: "p95 de resposta abaixo de 300 ms sob 200 requisições por segundo")
- Critérios executáveis implementados em Concordion; estratégia de execução avaliada por RNF

###### Regras de Produto
- Formato tabular: Regra | Descrição | Exceções
- Escopo: decisões de produto que guiam a implementação (comportamentos
  padrão, limites, validações que o sistema deve impor)
- Descartadas junto com o arquivo de planejamento ao fim do ciclo

###### Modelo de Dados
- Schema versionado em DBML e validado contra o BD real (diff)
- Alterações de schema passam por `dba` antes de `eng-software`

###### Threat Model
- Um arquivo Concordion-Markdown por fluxo sensível (ex: autenticação, autorização por role, logout)
- Guia de análise por fluxo, com as quatro perguntas de Shostack:
  1. What are we building? (o que estamos construindo)
  2. What can go wrong? (o que pode dar errado)
  3. What are we going to do about it? (o que faremos a respeito)
  4. Did we do a good enough job? (o trabalho foi suficiente)
- Ameaças registradas em tabela de colunas fixas:
  `ID | STRIDE | Componente | Vetor | Impacto | Mitigação | Risco residual`
- Asserção executável valida que a mitigação está implementada (ex: endpoint protegido, CSRF habilitado)
- Atualizar a cada nova rota autenticada ou dado sensível
- O threat model e os requisitos de segurança derivados são sempre
  apresentados ao humano para validação

###### Plano de Testes Manuais
- Inclui: escopo, abordagem, critérios de entrada/saída, riscos
- Cobre obrigatoriamente:
  - Validação de todos os critérios de aceitação
  - Validação das regras de produto (comportamentos padrão, limites, validações)
  - Fluxos de autenticação e autorização por perfil
  - Testes exploratórios por área funcional
  - Monkey testing — interações aleatórias e imprevisíveis para detectar comportamentos inesperados

###### Identidade Visual
- Protótipo HTML/SVG aprovado pelo humano antes da implementação
- Paleta, tipografia e espaçamentos definidos no protótipo

###### ADR (Arquitetura)
- Um arquivo Concordion-Markdown por decisão arquitetural relevante
- Estrutura: Contexto | Decisão | Consequências | Alternativas consideradas | Asserção executável
- A asserção executável valida que a decisão está implementada (fitness function)
- ADRs nunca são deletados — apenas superseded (novo ADR referencia o anterior)

###### Arquitetura (Diagrama Gerado)
- No planejamento, um esboço curto do diagrama, no formato definido
  pela personalização deste README, é apresentado ao humano na
  conversa e copiado no arquivo de planejamento; nenhum arquivo
  provisório de documentação é criado para o esboço
- Na construção, o diagrama definitivo é gerado e o esboço é
  descartado; mudança de alto nível que altere o diagrama acordado
  é sempre apresentada ao humano para validação
- Gerado pelo eng-software a partir dos ADRs + análise do código (codebase-memory)
- Padrão personalizável deste template: modelo C4, níveis 1, 2 e 3:
  - L1 (diagrama-c4-l1.md): sistema e seus atores/sistemas externos
  - L2 (diagrama-c4-l2.md): containers internos do sistema
  - L3 (diagrama-c4-l3.md): componentes internos dos containers
- Gate de julgamento do L3: o diagrama não cobre todo o código; o
  eng-software inclui apenas as partes mais importantes ou complexas;
  componentes iguais e padronizados, repetidos, não entram. O critério
  de seleção é do eng-software na geração
- Formato: bloco Mermaid (C4Context para L1, C4Container para L2,
  C4Component para L3)
- Regenerar sempre que um ADR for adicionado ou superseded
- Não editar manualmente — é artefato gerado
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
- Padrão personalizável deste template: até 50 linhas físicas no arquivo, contadas por um teste
  automatizado do repositório, cada linha dentro do limite de 120 colunas. Se passar do teto, o registro
  tem excesso; corte o que não for mudança conceitual; conceito não se corta sem decisão do humano.
- Escrita sintética e direta: frases curtas, um conceito por parágrafo, linguagem de pessoa fora do ciclo, sem
  jargão de execução nem lista técnica. Quem ler só o registro entende o que mudou no produto e por quê.
- Cada ciclo tem um arquivo próprio e uma entrada no índice. `docs/changes/` é recomendação, não caminho
  obrigatório; outro destino deve ser registrado nas próprias Diretrizes e Regras de Produto. A entrada do
  índice traz a data, o título linkado ao arquivo e uma frase com a mudança conceitual.
- O registro não substitui as especificações nem o plano durante a execução. Não é um plano de execução, ADR
  ou especificação executável. Depois de escrito, não é editado; o ciclo seguinte cria outro.
- Na finalização autorizada, o `curador-produto`, sempre por solicitação de quem o acionou, transforma o
  plano em registro dentro desta regra, atualiza ou cria o índice, confere em ambos o tamanho e o
  conteúdo proibido antes de commitar e só então exclui o plano e os artefatos auxiliares.
