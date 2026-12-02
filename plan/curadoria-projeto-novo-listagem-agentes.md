Status: PLANEJAMENTO

# Plano — Curadoria em projeto novo e arquivos de apoio fora da lista de agentes

## Overview

Dois escopos em um ciclo, em um plano só.

1. Tirar da lista de agentes do OpenCode os arquivos de apoio que o harness expõe
   como se fossem agentes (templates de curadoria e referências do curador), sem
   quebrar a leitura deles pelos agentes.
2. Mudar o processo de curadoria que roda em um projeto novo: um script interno,
   executado pelo curador, cria os arquivos de diretrizes de produto a partir dos
   templates; o curador faz o commit inicial e só então personaliza o que foi
   criado, commitando a documentação da personalização (D7). Inclui reescrever a
   mensagem de curadoria, fazer Devflow e curador reconhecerem projeto vazio e
   remover o comando antigo `opencode-scaffold-mapa` (D8).

Ordem acordada: escopo 1 antes do escopo 2, porque o script do escopo 2 usa o
lugar final dos templates.

## Origem e escopo

- Origem: conversa com o humano em 2026-12-01. Sem artefato de origem.
- Ciclo único, um plano.

### Distinção de processos (decisão humana, confirmada em 2026-12-01)

1. Bootstrap deste repo na máquina: instala o harness, os agentes e as skills.
   Acontece uma vez por máquina. FORA do escopo.
2. Curadoria de um projeto novo: roda num repositório qualquer, numa máquina em
   que o item 1 já foi feito. Hoje o curador cria por entrevista os arquivos de
   diretrizes de produto e define onde fica a documentação. É esse o processo
   alterado. As definições desse processo (instruções do curador e do Devflow,
   framework, mensagem e o script novo) vivem neste repo, porque é aqui que o
   framework vive.

### Escopo 1: arquivos de apoio fora da lista de agentes do OpenCode

Hoje o harness lista como agentes seis arquivos que são só apoio:

- `harness-conf/agents/default-artifacts/diretrizes-regras-produto-agents-md-template.md`
- `harness-conf/agents/default-artifacts/doc-readme-template.md`
- `harness-conf/agents/default-artifacts/testes-validacao-produto-template.md`
- `harness-conf/agents/references/interface-testes-produto.md`
- `harness-conf/agents/references/mensagens-curadoria.md`
- `harness-conf/agents/references/principios-documentacao.md`

- Objetivo: saem da lista de agentes do OpenCode e continuam sendo lidos pelo
  curador e pelos demais agentes que os referenciam.
- Restrição humana: o problema só é observado no OpenCode ("só vejo acontecer no
  opencode").

### Escopo 2: curadoria parte de um repositório já inicializado

- Problema: a curadoria começa do zero, demora e fala de assuntos que o
  desenvolvedor não domina.
- Novo comportamento:
  1. Um script inicializa o repositório alvo com os templates de curadoria que
     já existem neste projeto e faz o commit inicial.
  2. Devflow chamado em projeto vazio, ou curador acionado direto em projeto
     vazio: ambos reconhecem a situação.
  3. Devflow repassa ao curador. O curador emite a mensagem de curadoria (que
     será reescrita) e executa o script.
  4. O curador recebe a informação de que o repositório acabou de ser
     inicializado e deve ler o que foi escrito nas diretrizes de produto para
     adaptá-lo ao projeto.
  5. Só depois do commit inicial o curador entrevista o humano para personalizar
     o que foi criado.
  6. Projeto brownfield: o curador identifica plataformas e forma de
     desenvolvimento pelo que já existe e sugere as alterações. Sem sinal
     suficiente, pergunta ao humano o que ele pretende fazer com o projeto.
  7. A personalização inclui as operações de lint, que dependem da plataforma e
     da forma de desenvolvimento ("linkers" na fala do humano = linters).
- Também entra: reescrever a mensagem de curadoria.
- Ajustes decididos depois do pedido original (D7 em 2026-12-01, D8 em
  2026-12-01), mantido o texto acima como registro: o script é interno, executado
  só pelos agentes; não faz o commit inicial, que passa a ser feito pelo
  curador; o comando antigo `opencode-scaffold-mapa` é removido neste ciclo.

### Fala do humano (fonte de verdade, transcrição literal)

> Quero lidar com dois escopos. O primeiro é remover da lista algumas referências
> de arquivos que estão aparecendo na listagem. Por exemplo, "default artifacts"
> e mensagem de curadoria estão aparecendo, não era para aparecer.
>
> A segunda questão é sobre o trabalho de curadoria em si. Hoje ela demora muito
> tempo e o curador fica falando sobre coisas que o desenvolvedor não conhece
> muito bem. Criar um script que inicializa o repositório com os templates de
> curadoria e aí só então o curador é chamado. É passado para ele a informação de
> que o projeto, o repositório, acabou de ser inicializado e que ele precisa ler
> tudo o que foi escrito nas diretrizes de produto e adaptar para o projeto. Se o
> projeto estiver vazio, o curador pode perguntar coisas básicas sobre como a
> aplicação deve ser implementada para que ele saiba como personalizar o que foi
> criado no script, como por exemplo os linkers que dependem da plataforma e
> forma de desenvolvimento.
>
> Eu também quero modificar a mensagem de curadoria. Então, resumidamente: quando
> o Devflow é chamado em um projeto que não tem nada, ou quando o curador é usado
> diretamente para fazer o trabalho de curadoria em um projeto vazio, ambos
> identificam isso. E no caso do Devflow, ele repassa para o curador, que vai
> simplesmente emitir a mensagem da curadoria que a gente vai mudar e executar o
> script para poder inicializar o repositório com os templates que já temos no
> projeto. Depois que já tiver tudo criado com um commit inicial, é que ele
> entrevista o humano para personalizar o que foi criado no repositório para a
> especificidade daquele repositório. Se ele conseguir identificar, porque é um
> projeto brownfield, que já tem coisa implementada, quais são as plataformas e já
> ir sugerindo as alterações, ele faz isso. Senão, ele pode perguntar ao humano o
> que o humano pretende fazer com aquele projeto para poder fazer a
> personalização.

### Correções do humano durante a confirmação (2026-12-01)

- "A listagem está correta, mas só vejo acontecer no opencode."
- Sobre "linkers": "Não, são ops linters."
- "Não é pra misturar a configuração deste repo. Este repo configura o harness em
  uma máquina nova e tem as configurações. O que eu estou falando é da
  inicialização de um repositório avulso qualquer no que tange ao framework de
  desenvolvimento, ou seja, a inicialização para definir as diretrizes de
  produto, que é o trabalho da curadoria."
- "Esse repositório tem a implementação de um multi-agent harness adaptado e de
  agentes que podem ser usados em vários projetos. Esses agentes seguem um
  framework de desenvolvimento que também está definido nesse repositório. Esse
  framework define a criação de diretrizes de produto que são usadas pelos
  agentes com o objetivo de desenvolver o código. Quando eu inicializo um
  repositório novo em uma máquina em que este repositório já foi configurado,
  ou seja, os agentes já foram criados nessa máquina, nesse novo repositório eu
  tenho que fazer um trabalho de curadoria para ele poder criar os arquivos de
  diretrizes de definição, para determinar onde fica a documentação. É esse
  processo que eu quero modificar."

## Verificação inicial das Diretrizes e Regras de Produto

- Fase: Inicialização (verificação das Diretrizes).
- Executor: `curador-produto`. Instância: `ses_dcc8d8b17ffeEUqfa5XhYgsVlu`.
- Modelo: inherit (sessão glm-5.4). Esforço: medium. Data: 2026-12-01.
- Modo: somente leitura. Repo não indexado no codebase-memory (descoberta por
  grep/glob).
- Veredito: `LACUNA`.

### Itens 1 a 4

- Especificação do Produto (`docs/README.md`): OK. 236 linhas, com Definição de
  Escopo, Elementos de Especificação e Regras de Documentação. Observação não
  bloqueante: `docs/experimentos/modelos-locais.md` não consta do Índice.
- Testes de Validação de Produto
  (`docs/specs/testes/testes-validacao-produto.md`): OK. Link válido; scripts
  citados existem (`testes-produto/backend`, `testes-produto/seguranca`,
  `testes-produto/tests/`, `testes-produto/__main__.py`).
- Instruções por Agente: OK. 10 agentes do workflow com subseção.
- Integridade dos links: OK. Os três links do Framework para
  `harness-conf/agents/default-artifacts/` resolvem hoje e apontam para o
  diretório que o escopo 1 quer tirar da listagem.

### Item 5: lacunas por escopo

Escopo 1 (cobertura parcial). Nenhuma Diretriz fixa onde arquivos de apoio
não-agente devem viver, nem veda `.md` sem frontmatter em
`harness-conf/agents/`. Pontos que fixam os caminhos atuais:

- `AGENTS.md:234` (único texto que fixa o local).
- `harness-conf/agents/curador-produto.md:104,121-125,178-181` (`default-artifacts/`,
  "mesmo diretório deste agente") e `:129,233,317` (`agents/references/...`).
- `docs/specs/framework-desenvolvimento-agentico.md:41,47,53`.
- `README.md:21-22,390-391`.
- `src/opencode_config/harnesses/copilot.py:810-822,835,1009-1013` (copia
  `agents/default-artifacts` e `agents/references` para `.copilot/agents/`).
- Testes que fixam os caminhos: `tests/agents/test_executores_instrucoes.py:94,97`;
  `tests/agents/test_curador_produto.py:138-170,199,246,283,443-468`;
  `tests/agents/test_agnosticismo_agentes.py:142`;
  `tests/scaffold/test_mapa_produto.py:390-653`; `tests/harnesses/test_copilot.py:585,652`.
- Não verificado: a regra de descoberta de agentes do OpenCode (varredura
  recursa de `.md` em `agents/`) não está no repo.

Escopo 2 (cobertura parcial). Já existe um scaffold, invisível às Diretrizes, que
não implementa o fluxo descrito:

- `docs/README.md`: sem elemento para os templates de `default-artifacts/`, para
  o script de inicialização e para a capacidade "inicializar projeto vazio".
  Nenhuma RN em `docs/specs/regras-negocio.md` cobre (RN-001 a RN-005 tratam só
  bootstrap, adapters e ai-memory); nenhum ADR (0001 a 0013) cita scaffold.
- `src/opencode_config/cli/scaffold_mapa.py` (entrypoint `opencode-scaffold-mapa`,
  `pyproject.toml:20`): existe, só é citado em
  `docs/changes/2026-10-26-ajuste-framework-novo.md:34`. Usa templates inline
  (linhas 11-185) que divergem de `harness-conf/agents/default-artifacts/*.md`
  (sem RNFs Gerais, sem Matriz ACL, sem Diagrama Gerado; o trecho gravado no
  `AGENTS.md` não inclui Instruções por Agente). Não faz commit inicial, não cria
  `testes-produto/`, não detecta brownfield, não repassa ao curador.
- `harness-conf/agents/curador-produto.md` §5 (linhas 228-245; mensagem na 233):
  só exibe a mensagem e retorna. Conflito a decidir: regra inviolável 1 (linha
  48, "Nunca commita") versus o commit inicial após o script;
  `devflow.md:227-229` diz que `eng-software` é o único committer.
- `harness-conf/agents/references/mensagens-curadoria.md:19-24`: a recomendação
  descreve o caminho atual (curador especifica, eng-software implementa, qa
  executa); sem menção ao script de inicialização.
- `harness-conf/agents/devflow.md:74-94` (Verificação inicial) e `:414-421`
  (passos 1.1 e 1.2); `docs/specs/framework-desenvolvimento-agentico.md:102-116`
  e `:403-420`: a única saída para lacuna é "transformar o escopo na definição
  das Diretrizes". Não existe o caminho "projeto vazio: curador emite a mensagem
  e executa o script, commit inicial, entrevista".
- `harness-conf/agents/default-artifacts/doc-readme-template.md:5-7`: único
  placeholder é `<nome do projeto>`; nenhum template define convenção para as
  operações de lint dependentes de plataforma e forma de desenvolvimento.
- `docs/specs/testes/testes-validacao-produto.md`: não referencia o scaffold. O
  script já cai em pytest, ruff e cobertura da suíte backend por viver em `src/`.

### Encaminhamento da lacuna

- A pergunta sobre transformar o ciclo em definição das Diretrizes foi considerada
  pelo humano como não aplicável: o processo em jogo é a curadoria do
  repositório alvo, não a definição das Diretrizes deste repo.
- Escopo mantido. Lacuna registrada em `## Perguntas`, para a finalização.

## Decisões tomadas

- D1 (humano): distinção de processos confirmada. Bootstrap deste repo fora do
  escopo; processo de curadoria do projeto novo dentro do escopo.
- D2 (humano): "linkers" = operações de lint (linters), dependentes de plataforma
  e forma de desenvolvimento.
- D3 (humano): escopo 1 restrito à lista de agentes do OpenCode.
- D4 (devflow, aceito sem objeção pelo humano): um ciclo, um plano; escopo 1
  antes do escopo 2.
- D5 (humano): mapa de modelos (ver seção própria).
- D6 (humano): testes com o mesmo modelo da execução; na finalização, curador
  com o modelo de revisão e eng-software com o modelo de execução.
- D7 (humano, 2026-12-01; responde P1 e amplia o escopo): o comando de
  inicialização NÃO commita. O `curador-produto` ganha permissão de commit, como
  o `eng-software`, porque edita documentação. No repositório alvo: o curador
  executa o comando e faz o commit inicial, e commita as alterações de
  documentação que fizer na personalização. Nas regras do workflow: a regra
  inviolável "Nunca commita" do curador sai; a regra de que só o `eng-software`
  commita passa a incluir o curador. Limite confirmado pelo humano: a permissão
  cobre o que o curador edita (documentação e especificação); não cobre código.
  Fala do humano: "Vamos adicionar mais uma questão ao escopo: dar ao curador
  permissão para fazer commit. Não quero que o script faça commit; quero que o
  curador faça. Acho que faz sentido que ele também tenha essa permissão, já que
  mexe ou pode mexer nesses arquivos de documentação."
- D8 (humano, 2026-12-01; responde P2 e amplia o escopo): script novo, interno,
  executado pelos agentes (o humano não o invoca; não é comando para o humano
  digitar). O comando antigo `opencode-scaffold-mapa` é REMOVIDO neste ciclo,
  com checagem de referências antes da exclusão (entrypoint, módulo, testes e
  citações), mantido o registro histórico em `docs/changes/`. Os pontos de
  entrada do humano continuam sendo só dois, Devflow e curador, e ambos
  reconhecem a ausência das diretrizes de produto e orientam a criação inicial.
  Fala do humano: "Não lembro desse antigo. Não queria um comando, porque eu
  esqueço dele. Ou uso o Devflow e digo o que quero fazer, ou uso o curador.
  Ambos têm que saber que, se não existe a diretriz de produto, eles precisam me
  orientar nessa criação inicial que estamos modificando agora. Mas, pelo que
  você está me falando, acho que esse comando antigo poderia ser removido, não?"
- D9 (humano, 2026-12-02; responde P3): NÃO registrar ADR-0014. O humano não
  vislumbra mudança de arquitetura neste ciclo: os templates já eram a fonte do
  conteúdo inicial das diretrizes, permissão de commit e script interno são
  disciplina, e a mudança de pasta é organização de diretório. A Task 11 (ADR com
  asserção executável) sai do plano com as referências a ela. O porquê das
  mudanças fica nas mensagens de commit e nas instruções.
  Fala do humano: "Não vislumbro nenhuma mudança de arquitetura. (...) Os
  templates já eram a única fonte do conteúdo inicial, das diretrizes. A
  permissão de commit não é arquitetura. Script de inicialização interna também
  não. É só disciplina normal." e, diante da recomendação ajustada, "Sim."
- Item novo do humano (2026-12-02; pedido de análise, não é decisão): verificar o
  impacto, também para o Copilot, da saída dos seis arquivos de apoio da pasta de
  agentes. Fala do humano: "Mas sobre os arquivos, tem que ver o impacto para o
  copilot também." Encaminhado ao `eng-software` na retomada do planejamento.

## Mapa de modelos

| Etapa | Modelo | Aplica-se a |
| --- | --- | --- |
| Planejamento | `zai-coding-plan/glm-5.4` | eng-software, front, dba, sec, qa na fase PLANEJAMENTO |
| Execução | `opencode-go/gpt-6-luna` | dba, front, eng-software na Construção; correção de achados; eng-software na Finalização |
| Testes | `opencode-go/gpt-6-luna` | qa, sec (roteiro manual), curador-produto (validar evidência) |
| Revisão | `opencode-go/qwen3.7-plus` | rev (plano e construção); curador-produto na Finalização |
| Devflow | `zai-coding-plan/glm-5.4` | roteamento na sessão (não é spawn) |

- Inicialização (verificação das Diretrizes) já executada com modelo inherit antes
  do mapa ser definido.

## Mapa de esforço por fase (AGENTS.md, Instruções por Agente, devflow)

| Fase | Agente | Esforço |
| --- | --- | --- |
| Inicialização | `devflow` | low |
| Inicialização | `curador-produto` (verificar diretrizes) | medium |
| Planejamento | `eng-software` | medium |
| Planejamento | `front` | medium |
| Planejamento | `dba` | medium |
| Planejamento | `sec` | high |
| Planejamento | `qa` | medium |
| Revisão do plano | `rev` | high |
| Construção | todos (`dba`, `front`, `eng-software`) | low |
| Revisão da construção | `rev` | high |
| Correção de achado (qualquer fase) | qualquer especialista | medium |
| Testes | `qa` | low |
| Testes | `sec` (roteiro manual) | medium |
| Testes | `curador-produto` (validar evidência) | medium |
| Finalização | `curador-produto` e `eng-software` | medium |

Desvio do mapa exige sugerir ao humano antes do spawn e registrar após aprovação.

## Restrições conhecidas (AGENTS.md do repo)

- Sincronização Workflow ↔ Agentes: ao criar ou modificar um agente, ler primeiro
  o Framework (`docs/specs/framework-desenvolvimento-agentico.md`) e o workflow
  de escopo (`docs/specs/workflow-definicao-escopo.md`); ao alterar o Framework,
  listar os agentes a atualizar. Consistência verificada por
  `tests/agents/test_workflow_consistency.py` (agentes fantasmas, skills
  inexistentes, permissions órfãs).
- Mudanças de conteúdo em agentes ou workflows exigem aprovação humana antes da
  aplicação. O plano deve tornar explícita, por arquivo, a mudança de conteúdo
  pretendida, para que a aprovação do plano cubra essa autorização.
- `harness-conf/agents/default-artifacts/` contém saídas deste repo para
  provisionar outros projetos; não define agentes, workflows ou elementos de
  especificação ativos deste produto.
- Testes: toda evolução funcional cria ou atualiza testes automatizados; pytest
  pela `.venv` do checkout (`.venv/bin/pytest -m all`); nenhum teste usa `skip`;
  estrutura de testes espelha o código; suíte meta em `testes-produto/tests/`
  roda quando os scripts mudam.
- Commits: `eng-software` é o único committer; Conventional Commits em PT-BR;
  mover ou renomear arquivo versionado sempre com `git mv`.
- Arquivos MD com linhas de até 120 colunas.
- Ao alterar skill, instrução de agente ou workflow, carregar `writing-for-agents`.

## Architecture Decisions

Plano do `eng-software` (2026-12-01, revisado em 2026-12-02 com D7, D8 e D9).
P1, P2 e P3 estão decididas; só P4 (aval no acionamento direto) e P5 (forma de
invocação do script interno) seguem em `## Perguntas`. Nomes de pasta e de
script podem ser ajustados na aprovação do plano.

- **AD-1: arquivos de apoio fora de `agents/`.** Os três templates e as três
  referências mudam, por `git mv`, para `harness-conf/curadoria/templates/` e
  `harness-conf/curadoria/references/`. Fundamento: o OpenCode carrega como
  agente todo `**/*.md` sob `agent/` ou `agents/` (glob `{agent,agents}/**/*.md`,
  segue symlink, inclui dotfiles), sem mecanismo de exclusão, e o ID sai do
  caminho (`default-artifacts/doc-readme-template`). Confirmado no código do
  OpenCode (`packages/opencode/src/config/agent.ts`) e na lista de agentes desta
  sessão. Só um diretório fora de `agents/` resolve. Layout igual nos dois
  harnesses, para o agente citar o caminho de um só jeito.
  - Alternativa "virar skill": rejeitada neste ciclo. Muda o mapa de permissões
    de skills, os testes de partição do Copilot e a natureza dos arquivos
    (recurso de leitura, não instrução); revisão maior que o pedido.
  - Alternativa "frontmatter `disabled: true` nos seis arquivos": rejeitada.
    Acopla o artefato a uma particularidade de harness, e o script de
    inicialização teria de remover o frontmatter das cópias.
  - Copilot CLI: também varre `~/.copilot/agents/` (aceita `.md` simples e desce
    em subpastas), mas os seis arquivos não têm frontmatter e são rejeitados
    com aviso, sem entrar na lista de agentes (confirmado por documentação e
    relatos de terceiros; verificação manual pendente). O destino fora de
    `agents/` resolve nos dois harnesses; detalhes em `## Impacto no Copilot`.
- **AD-2: adapter OpenCode ganha o destino `curadoria`.** Symlink no Linux/WSL e
  cópia sincronizada no Windows, como os demais diretórios. Fonte ausente vira
  aviso e não interrompe (mesmo tratamento do par do revisor), para as árvores
  sintéticas dos testes existentes seguirem verdes. No Windows, `sync_path` já
  espelha `agents/` e remove as subpastas antigas, com backup.
- **AD-3: adapter Copilot lê de `harness-conf/curadoria/`.** As duas funções de
  cópia (`_sync_default_artifacts` e `_sync_agent_references`, `copilot.py:802-845`)
  viram uma, com destino `~/.copilot/curadoria/`, fora da pasta que o Copilot CLI
  varre. A limpeza das pastas antigas `~/.copilot/agents/default-artifacts` e
  `~/.copilot/agents/references` é um passo próprio (`backup_copy` seguido de
  `remove_path`, em toda execução), porque `_prune_orphan_agents` só poda
  `*.agent.md` da raiz. Mesmo código no Linux/WSL e no Windows: o adapter Copilot
  não tem strategy por SO e não usa `sync_path` para agentes.
- **AD-4: caminho dos templates citado de forma explícita no agente.** Hoje o
  curador diz "mesmo diretório deste agente", e o harness não informa ao agente
  o próprio caminho. Não existe um caminho só válido nos dois harnesses: cada um
  materializa `curadoria/` no seu diretório de configuração. O texto novo lista
  os caminhos por harness e SO e manda ler o primeiro que existir, porque o
  conteúdo é o mesmo em todos (mesma fonte, `harness-conf/curadoria/`):
  `~/.config/opencode/curadoria/` (OpenCode, Linux/WSL),
  `%USERPROFILE%\.config\opencode\curadoria\` (OpenCode, Windows),
  `~/.copilot/curadoria/` (Copilot, Linux/WSL) e
  `%USERPROFILE%\.copilot\curadoria\` (Copilot, Windows). Padrão já usado pelo
  `AGENTS.base.md` para o script do Revisor de Comunicação.
- **AD-5: script novo `opencode-iniciar-diretrizes`** (módulo
  `src/opencode_config/cli/iniciar_diretrizes.py`), interno: executado só pelos
  agentes e sem lugar entre os pontos de entrada do humano, que continuam sendo
  Devflow e curador (D8). Mantém o entrypoint de console em
  `[project.scripts]`, porque o pacote é instalado em ambiente próprio e
  `python -m` não estaria ao alcance do agente (forma de invocação em P5). O
  comando antigo `opencode-scaffold-mapa` é removido neste ciclo (Task 12),
  depois da checagem de referências; o registro histórico em `docs/changes/`
  fica. Fundamento para não evoluir o antigo: os templates inline dele são
  travados por 25 testes, um deles proibindo "Concordion-Markdown", presente no
  template real; evoluí-lo seria refatorar essa spec no mesmo ciclo. O script
  novo tem outra forma: roda no diretório corrente, sem flags de caminho, e não
  commita.
- **AD-6: fonte única dos templates.** O script novo lê
  `harness-conf/curadoria/templates/` pela raiz do checkout
  (`Path(__file__).resolve().parents[3]`), padrão já usado por bootstrap,
  adapters e agregador; o bootstrap instala o pacote em modo editable pelo pipx.
  Nenhuma cópia de template dentro de `src/`.
- **AD-7: o commit inicial é feito pelo curador, não pelo script** (D7). O
  script só cria os arquivos e lista o que criou; o curador faz o stage só
  desses caminhos e o commit com a mensagem fixa (RP-06). Na personalização, o
  curador commita as alterações de documentação e especificação que fizer, em
  unidades lógicas. A permissão não cobre código: `eng-software` segue o
  committer de código, configuração e checkpoints do Arquivo de Planejamento.
  Consequências: a regra inviolável "Nunca commita" do curador vira uma regra de
  escopo; `devflow.md`, `eng-software.md` e o Framework repetem a regra do
  committer único e passam a incluir o curador; o frontmatter do curador não
  muda (`bash: allow` já cobre `git` e a skill `git-workflow-and-versioning` é
  global), só a descrição.
- **AD-8: "ausente" é distinto de "lacuna".** A verificação do curador separa
  artefato ausente (projeto sem Diretrizes) de artefato presente com lacuna.
  Ausente abre o caminho de inicialização; lacuna mantém a pergunta atual.
- **AD-9: o comando não cria `testes-produto/`.** Scripts de suíte continuam
  nascendo da entrevista; a regra "PROIBIDO criar script antes da entrevista"
  do curador fica intacta.
- **Lacuna das Diretrizes deste repo** (elementos para templates e script no
  `docs/README.md`; convenção de lint): segue para a Finalização, por decisão
  humana já registrada em `## Perguntas`.

## Regras de Produto

Regras do script de inicialização (AD-5), extraídas da fala do humano e da
verificação inicial. Campo sem decisão está marcado `(a definir)`.

- **RP-01 Invocação.** `opencode-iniciar-diretrizes`, sem argumentos, executado
  na raiz do repositório-alvo (diretório corrente), só por agentes (D8); o
  humano não digita esse comando.
- **RP-02 Arquivos criados.** `docs/README.md` a partir de
  `curadoria/templates/doc-readme-template.md`;
  `docs/specs/testes/testes-validacao-produto.md` a partir de
  `curadoria/templates/testes-validacao-produto-template.md`; a seção
  `## Diretrizes e Regras de Produto` anexada ao `AGENTS.md` a partir de
  `curadoria/templates/diretrizes-regras-produto-agents-md-template.md` (cria o
  `AGENTS.md` se estiver ausente).
- **RP-03 Substituições.** `<nome do projeto>` vira o nome do diretório do
  repositório. O comentário HTML inicial `<!-- TEMPLATE: ... -->` é removido das
  cópias.
- **RP-04 Recusa.** Saída 1 e nada alterado quando `docs/README.md` já existe,
  quando a especificação de testes já existe ou quando o `AGENTS.md` já tem a
  seção. A mensagem diz que o projeto já foi inicializado. Recusa também quando
  o `AGENTS.md` existente tem alteração não commitada (proposta de 2026-12-02:
  com o commit feito pelo curador, o stage do arquivo inteiro levaria a edição
  anterior; sujeita à aprovação do plano).
- **RP-05 Git.** `git init` só quando `.git` está ausente; usa a branch padrão
  do git do usuário e não altera configuração.
- **RP-06 Sem commit.** O script não faz stage nem commit e não altera o index.
  O commit inicial é do curador, logo depois da execução: stage só dos caminhos
  listados na saída do script; nunca `git add -A`, `--no-verify`, amend ou push.
  Mensagem fixa:
  `docs(diretrizes): inicializa Diretrizes e Regras de Produto a partir dos templates`.
- **RP-07 Saída.** PT-BR, com os caminhos criados ou alterados (um por linha, é
  dessa lista que o curador faz o stage) e o motivo da falha. Código de saída:
  0 sucesso, 1 recusa, 2 falha de ambiente (templates não encontrados; git
  ausente quando `.git` está ausente).
- **RP-08 Sem suíte.** Não cria `testes-produto/` nem script de suíte.
- **RP-09 Lint.** As operações de lint são registradas na especificação de
  Testes de Validação de Produto, em **Ferramentas** por especialidade, e
  definidas na personalização conforme a plataforma e a forma de
  desenvolvimento.
- **RP-10 Responsável pelo commit inicial:** o `curador-produto` (D7), com o
  escopo de RP-06.
- **RP-11 Aval do humano antes de executar o comando no acionamento direto:**
  `(a definir)`, ver `## Perguntas`.

## Task List

Plano do `eng-software`. Sem UI e sem modelagem de dados no escopo: `front` e
`dba` não são acionados. `qa` planeja os testes; `sec` deve olhar o script novo
(escrita em repositório, `git init`) e a permissão de commit do curador (stage e
commit no repositório-alvo, sem código). Duas fases: A (escopo 1) e B (escopo
2). Onze tasks: 1 a 10 e 12; o número 11 ficou vago com a saída do ADR (D9).
Toda task de código segue TDD. Toda task que toca agente, workflow ou mensagem é
mudança de conteúdo coberta pela aprovação deste plano.

### Mudanças de conteúdo em agentes, workflow e mensagem (aprovação)

Descrito em linguagem comum, por arquivo. A aprovação do plano autoriza a
aplicação; o texto literal é escrito na construção, com `writing-for-agents`, e
conferido na revisão.

- `harness-conf/agents/curador-produto.md`
  - Descrição (frontmatter): sai "Nunca commita alterações."; entra o gatilho
    "em projeto sem Diretrizes, inicializa o repositório a partir dos templates
    e só então personaliza por entrevista" e a permissão de commit limitada a
    documentação e especificação. Nenhuma chave nova no frontmatter.
  - Caminhos: passa a citar os templates e as referências em
    `curadoria/templates/` e `curadoria/references/`, nos caminhos por harness
    e SO de AD-4, lendo o primeiro que existir. O comportamento não muda.
  - Ausência de artefatos (hoje: exibe a mensagem e retorna): passa a exibir a
    mensagem, obter o aval do humano quando ainda não houver (pendente, P4),
    executar o script de inicialização, fazer o stage só dos caminhos listados
    na saída e o commit inicial com a mensagem fixa, ler os três arquivos
    criados e só então abrir a entrevista de personalização. Artefato presente
    com lacuna segue como hoje.
  - Personalização (novo): em vez de construir seção por seção do zero, parte
    do que o script escreveu. Em projeto com código, identifica plataforma e
    forma de desenvolvimento pelo que já existe (manifestos e configurações de
    linter) e propõe as alterações, incluindo as operações de lint; sem sinal
    suficiente, pergunta ao humano o que ele pretende fazer com o projeto. As
    perguntas básicas: plataforma e linguagem, forma de desenvolvimento,
    operações de lint, especialidades de teste que se aplicam, destino da
    documentação. Cada seção continua exigindo aprovação antes de editar. Cada
    seção aprovada e editada vira um commit de documentação.
  - Regra inviolável 1: "Nunca commita alterações; versionamento é
    responsabilidade do solicitante" vira "Commit só de documentação e
    especificação que você editou, com stage explícito dos caminhos editados;
    código nunca; sem `git add -A`, `--no-verify`, amend ou push".
  - Contrato Operacional: o item "Nunca commita" vira "Commit de documentação:
    você commita o que editou em documentação e especificação e reporta
    `[arquivos alterados + resumo ≤5 linhas + hashes]` ao solicitante".
  - Restrição de bash: além de `testes-produto/`, `scripts/` e instalação de
    dependências de testes-produto, libera o script de inicialização e os
    comandos `git` de stage e commit. Segue sem executar comandos arbitrários.
  - Skills: `git-workflow-and-versioning` entra na tabela de obrigatórias
    (carregar antes de commitar).
  - Redação: sem Devflow, Fluxo, fase, etapa nem workflow (só o nome da skill
    `git-workflow-and-versioning`), sem as frases de acionamento que o teste de
    agnosticismo veta ("acionado diretamente", "quando chamado" e similares) e
    sem caminho de spec do projeto (`docs/README.md`). O teste de agnosticismo
    passa a descartar o nome da skill também para este arquivo.
- `harness-conf/agents/references/mensagens-curadoria.md` (vira
  `curadoria/references/`): a mensagem de artefatos ausentes é reescrita. Passa
  a dizer que o projeto não tem as Diretrizes, qual é o próximo passo
  (inicializar o repositório a partir dos templates, com commit inicial, e
  personalizar numa entrevista curta) e o que a personalização vai perguntar;
  o pedido de aval para inicializar depende de P4 (pendente). Mantém: citar o
  curador, explicar os três artefatos, não citar caminho antigo de spec. Mesmas
  restrições de redação do curador (termos e frases vetadas pelo teste de
  agnosticismo).
- `harness-conf/agents/devflow.md`
  - Verificação inicial: o retorno do curador distingue "ausente" de "lacuna".
    Para ausente, a pergunta ao humano passa a ser se deseja inicializar as
    Diretrizes agora a partir dos templates e personalizar. Com o sim, o
    Devflow repassa ao curador com o aval registrado, e o curador executa o
    script, faz o commit inicial e abre a personalização. Para lacuna, mantém a
    pergunta atual.
  - Passos 1.1 e 1.2 da tabela de INICIALIZAÇÃO acompanham o texto acima.
  - Arquivo de Planejamento (frase do committer, linhas 225-232): sai "único
    committer"; a frase fica "O checkpoint do arquivo é delegado ao
    `eng-software`: o `devflow` roteia e não commita, por separação de papéis."
    e ganha a continuação "Committers do Fluxo: o `eng-software` commita código,
    configuração e os checkpoints do Arquivo de Planejamento; o
    `curador-produto` commita a documentação e a especificação que edita,
    inclusive o commit inicial das Diretrizes e Regras de Produto no
    repositório em que trabalha."
- `harness-conf/agents/eng-software.md` (repete a regra; não estava na lista do
  devflow)
  - Linha 64: "Você é o **único agente que commita**" vira "Você é o
    **Comitter único de código e checkpoints**".
  - Linha 104: "**Comitter único**: você é o único agente que commita." vira
    "**Comitter único**: você é o único agente que commita código, configuração
    e checkpoints do Arquivo de Planejamento; a documentação e a especificação
    editadas pelo `curador-produto` são commitadas por ele."
  - Linha 403: "commita alterações próprias e as reportadas por especialistas"
    ganha o parêntese "(documentação do curador não entra: ele mesmo commita)".
  - O rótulo "Comitter único" e a skill `git-workflow-and-versioning` ficam,
    para manter os testes que os fixam.
- `docs/specs/framework-desenvolvimento-agentico.md`
  - Os três links "Consultar template" passam a apontar para
    `curadoria/templates/`.
  - Contrato 1 (Diretrizes e Regras de Produto) e passos 1.1 e 1.2 ganham o
    caminho "artefatos ausentes: o curador inicializa pelo script a partir dos
    templates, faz o commit inicial e personaliza por entrevista".
  - Premissas, item 1 (linhas 288-297): sai "O `eng-software` é o único
    committer do Fluxo" e sai `curador-produto` da lista de especialistas que
    só editam; entra a regra dos dois committers, com a mesma redação de
    `devflow.md`. A frase sobre `git push` com confirmação explícita do humano
    fica.
- `AGENTS.md` (este repo): o caminho `harness-conf/agents/default-artifacts/`
  vira `harness-conf/curadoria/templates/`. A frase sobre artefatos gerados e
  a evolução por escopo próprio fica igual.
- `README.md`: a estrutura do repositório e os destinos do Copilot CLI passam a
  citar `curadoria/`; a seção de dependências cita o script novo como instalado
  pelo bootstrap e interno (executado pelos agentes).
- `curadoria/templates/testes-validacao-produto-template.md`: na seção
  Especialidades, uma frase diz que as operações de lint dependem da plataforma
  e da forma de desenvolvimento e são definidas na personalização, em
  **Ferramentas** por especialidade. Nada mais muda nos templates.

### Fase A — Escopo 1: arquivos de apoio fora da lista de agentes

#### Task 1: mover os seis arquivos e reapontar o curador (M)

**Descrição:** `git mv` de `agents/default-artifacts/*.md` para
`curadoria/templates/` e de `agents/references/*.md` para
`curadoria/references/`. O curador passa a citar os caminhos novos de forma
explícita (AD-4). Guarda nova: nenhum `.md` em subpasta de `harness-conf/agents/`.

**Critérios de aceitação:**
- [ ] Nenhum `.md` em subpasta de `harness-conf/agents/`; os seis arquivos
      existem em `harness-conf/curadoria/`.
- [ ] `curador-produto.md` cita `curadoria/templates/` e `curadoria/references/`
      com caminho por harness e SO; nenhuma ocorrência de `default-artifacts`
      ou `agents/references`.
- [ ] Teste novo guarda a ausência de `.md` em subpastas de `agents/` (red-green).
- [ ] Nenhum backtick de palavra com hífen que não seja agente nem skill (o
      teste de consistência trata como referência órfã).

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents -m unit`
- [ ] Análise estática: `.venv/bin/ruff check tests/agents`

**Dependências:** nenhuma.
**Arquivos prováveis:** os 6 movidos, `harness-conf/agents/curador-produto.md`,
`tests/agents/test_curador_produto.py`, `tests/agents/test_executores_instrucoes.py`,
`tests/agents/test_agnosticismo_agentes.py`, `tests/agents/test_workflow_consistency.py`.
**Tamanho:** M (1 arquivo de conteúdo, 1 de teste novo e 3 de troca de caminho).

#### Task 2: atualizar os documentos que fixam o caminho antigo (S)

**Descrição:** `AGENTS.md`, `README.md` e os três links do Framework apontam
para `curadoria/`. Os testes que leem os templates pelo caminho antigo são
reapontados, com o conteúdo das asserções intacto.

**Critérios de aceitação:**
- [ ] `grep -rn "agents/default-artifacts\|agents/references" AGENTS.md README.md docs/specs/ tests/` sem resultado.
- [ ] Os três links do Framework resolvem; âncoras internas do Framework intactas.
- [ ] As asserções de conteúdo dos testes reapontados não mudam, só o caminho.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/scaffold tests/test_agents_md.py tests/agents -m unit`
- [ ] Manual: abrir os três links "Consultar template" do Framework.

**Dependências:** Task 1.
**Arquivos prováveis:** `AGENTS.md`, `README.md`,
`docs/specs/framework-desenvolvimento-agentico.md`, `tests/scaffold/test_mapa_produto.py`.
**Tamanho:** S.

#### Task 3: adapter OpenCode materializa `curadoria/` (M)

**Descrição:** novo destino `("harness-conf/curadoria", "curadoria")` nas duas
strategies; linha no plano impresso; fonte ausente vira `AVISO` e segue.

**Critérios de aceitação:**
- [ ] Linux/WSL: `~/.config/opencode/curadoria` é symlink para `harness-conf/curadoria`.
- [ ] Windows: `curadoria/` é cópia sincronizada; subpastas antigas somem de `agents/`.
- [ ] Fonte ausente: `AVISO harness-conf/curadoria nao encontrado`, saída 0,
      nenhum destino criado.
- [ ] Plano impresso lista o destino.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/harnesses/test_opencode.py -m unit`
- [ ] Análise estática: `.venv/bin/ruff check src/opencode_config/harnesses/opencode.py`

**Dependências:** Task 1.
**Arquivos prováveis:** `src/opencode_config/harnesses/opencode.py`,
`tests/harnesses/test_opencode.py`.
**Tamanho:** M.

#### Task 4: adapter Copilot lê de `curadoria/` e limpa o legado (M)

**Descrição:** as duas funções de cópia (`_sync_default_artifacts` e
`_sync_agent_references`, `copilot.py:802-845`) viram uma, com fonte
`harness-conf/curadoria/` e destino `~/.copilot/curadoria/`, fora da pasta que o
Copilot CLI varre. A limpeza das pastas antigas em `~/.copilot/agents/` vira um
passo próprio (backup e remoção, em toda execução), porque `_prune_orphan_agents`
(`531-556`) só poda `*.agent.md` da raiz; ocupa o mesmo ponto da ordem em `run`.
`_print_plan` (`1008-1014`) troca as duas linhas pela cópia de `curadoria/` e
pela remoção dos destinos obsoletos. Mesmo código no Linux/WSL e no Windows.

**Critérios de aceitação:**
- [ ] `~/.copilot/curadoria/templates/*.md` e `~/.copilot/curadoria/references/*.md`
      existem após a sincronização.
- [ ] `~/.copilot/agents/default-artifacts` e `~/.copilot/agents/references`
      não existem após a sincronização; cópia em `~/.config/copilot-backup/<carimbo>/`;
      segunda execução sem erro.
- [ ] Nenhum `.md` em subpasta de `~/.copilot/agents/` ao fim da execução.
- [ ] Fonte ausente: `AVISO harness-conf/curadoria nao encontrado`, saída 0,
      nenhum destino criado.
- [ ] Plano impresso cita o destino novo e a remoção dos destinos obsoletos.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/harnesses/test_copilot.py -m unit`
- [ ] Análise estática: `.venv/bin/ruff check src/opencode_config/harnesses/copilot.py`
- [ ] Manual (checkpoint A): após o bootstrap, `ls ~/.copilot/agents` sem
      subpastas e `~/.copilot/curadoria/` presente.

**Dependências:** Task 1.
**Arquivos prováveis:** `src/opencode_config/harnesses/copilot.py`,
`tests/harnesses/test_copilot.py`.
**Tamanho:** M.

#### Checkpoint: Fase A (Tasks 1 a 4)
- [ ] `.venv/bin/pytest tests/agents tests/harnesses tests/scaffold tests/cli tests/test_agents_md.py -m unit`
      verde; `.venv/bin/ruff check src tests` limpo.
- [ ] Rodar `bash ./scripts/bootstrap_repo/configurar-repo.sh --yes` na máquina:
      `~/.config/opencode/agents/` sem subpastas e `~/.config/opencode/curadoria/`
      presente (sem o adapter, o curador não acha os templates).
- [ ] O mesmo bootstrap configura o Copilot CLI: `~/.copilot/agents/` sem
      subpastas, `~/.copilot/curadoria/` presente e backup das pastas antigas em
      `~/.config/copilot-backup/`.
- [ ] Humano: reiniciar o OpenCode e confirmar que os seis nomes saíram da
      lista de agentes.
- [ ] Humano: verificação manual no Copilot CLI (roteiro em `## Impacto no
      Copilot`, item a): `/agent` sem os identificadores antigos e sem aviso de
      frontmatter no início da sessão.
- [ ] Humano: revisar antes de iniciar a Fase B.

### Fase B — Escopo 2: curadoria parte de um repositório inicializado

#### Task 5: script interno `opencode-iniciar-diretrizes` (M)

**Descrição:** script novo, por TDD, implementando RP-01 a RP-09. Lê os
templates do checkout (AD-6), aplica as substituições, faz `git init` quando
`.git` está ausente e lista o que criou ou alterou; sem stage e sem commit
(AD-7). Entrypoint em `[project.scripts]` no lugar do antigo, removido na
Task 12 (uma mudança por commit no `pyproject.toml`).

**Critérios de aceitação:**
- [ ] Em diretório vazio: cria os três artefatos com o conteúdo do template
      (sem o comentário HTML, com o nome do projeto), `git init` com a branch
      padrão do git e nenhum commit; `git status --short` lista só os caminhos
      criados ou alterados, todos fora do index.
- [ ] Em repositório com código e arquivo sujo: cria os artefatos; o index fica
      intocado e o arquivo sujo não é tocado.
- [ ] Segunda execução: saída 1, mensagem de projeto já inicializado, nada
      alterado, nenhum commit.
- [ ] `AGENTS.md` existente sem a seção: recebe a seção; com a seção: recusa;
      com alteração não commitada: recusa (RP-04, proposta).
- [ ] Templates não encontrados, ou git ausente com `.git` ausente: saída 2,
      mensagem acionável.
- [ ] Saída lista os caminhos criados ou alterados, um por linha.
- [ ] Nenhum arquivo em `testes-produto/`.
- [ ] Entrypoint registrado em `[project.scripts]`.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/cli/test_iniciar_diretrizes.py -m unit`
      (todos falham antes do código).
- [ ] Análise estática: `.venv/bin/ruff check src/opencode_config/cli/iniciar_diretrizes.py tests/cli`
- [ ] Manual: ensaio em `/tmp/opencode/` (diretório vazio, repositório com
      código, repetição), conferindo `git status --short` e `git log`.

**Dependências:** Task 1, Task 12. D7 e D8 decididas; forma de invocação em P5
(não bloqueia).
**Arquivos prováveis:** `pyproject.toml`, `src/opencode_config/cli/iniciar_diretrizes.py`,
`tests/cli/test_iniciar_diretrizes.py`, `README.md`.
**Tamanho:** M.

#### Task 6: template de testes nomeia as operações de lint (S)

**Descrição:** uma frase na seção Especialidades do template de testes fixa
que as operações de lint dependem da plataforma e da forma de desenvolvimento
e entram em **Ferramentas** por especialidade (RP-09). Teste novo guarda a frase.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/scaffold/test_mapa_produto.py -m unit`

**Dependências:** Task 2.
**Arquivos prováveis:** `harness-conf/curadoria/templates/testes-validacao-produto-template.md`,
`tests/scaffold/test_mapa_produto.py`.
**Tamanho:** S.

#### Task 7: curador reconhece projeto sem Diretrizes, commita e personaliza (M)

**Descrição:** mudança de conteúdo em `curador-produto.md` descrita acima
(descrição, caminhos, ausência, personalização, regra 1, Contrato Operacional,
restrição de bash e skills). O nome do script entra na lista de termos de código
do teste de consistência, para não virar "skill inexistente". Testes novos para
cada comportamento; o teste `test_curador_produto_never_commits` é substituído.

**Critérios de aceitação:**
- [ ] Descrição cita a inicialização, a personalização e a permissão de commit
      de documentação; nenhuma ocorrência de "Nunca commita" no arquivo.
- [ ] Seção de ausência: mensagem, aval (pendente, P4), script, stage dos
      caminhos listados, commit inicial com a mensagem fixa, leitura do que foi
      escrito, entrevista de personalização.
- [ ] Personalização: detecção em projeto com código, pergunta ao humano sem
      sinal, perguntas básicas com plataforma, forma de desenvolvimento e lint;
      cada seção editada vira um commit de documentação.
- [ ] Regra 1 limita o commit a documentação e especificação, proíbe código,
      `git add -A`, `--no-verify`, amend e push; restrição de bash libera o
      script e o `git` de stage e commit.
- [ ] Caminhos citados por harness e SO (AD-4), lendo o primeiro que existir.
- [ ] O texto não nomeia o Devflow (usa "quem o acionou") e não usa os termos
      e frases vetados pelo teste de agnosticismo.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents -m unit`

**Dependências:** Task 5, Task 8. D7 decidida; P4 bloqueia só o trecho do aval.
**Arquivos prováveis:** `harness-conf/agents/curador-produto.md`,
`tests/agents/test_curador_produto.py`, `tests/agents/test_workflow_consistency.py`,
`tests/agents/test_boilerplate_consistency.py`, `tests/agents/test_agnosticismo_agentes.py`.
**Tamanho:** M.

#### Task 8: reescrever a mensagem de artefatos ausentes (S)

**Descrição:** a mensagem de `curadoria/references/mensagens-curadoria.md` é
reescrita como descrito acima. Testes da mensagem atualizados: os de caminho e
os das frases fixadas; os dois que não dependem de frase continuam.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_curador_produto.py -m unit`
- [ ] Manual: ler a mensagem como o humano a vê, fora do plano.

**Dependências:** Task 1. BLOQUEADA por decisão pendente: P4 (aval no
acionamento direto) define o pedido de aval dentro da mensagem.
**Arquivos prováveis:** `harness-conf/curadoria/references/mensagens-curadoria.md`,
`tests/agents/test_curador_produto.py`.
**Tamanho:** S.

#### Task 9: Devflow distingue ausente de lacuna; regra do committer inclui o curador (M)

**Descrição:** mudança de conteúdo em `devflow.md` (verificação inicial, passos
1.1 e 1.2 e a regra do committer) e em `eng-software.md` (escopo do committer
único), como descrito acima. Teste novo para o ramo "ausente" e para a regra dos
dois committers; as asserções atuais da verificação inicial continuam, porque a
pergunta atual vale para lacuna. `test_devflow.py:455` segue verde ("não
commita" permanece para o `devflow`).

**Critérios de aceitação:**
- [ ] Verificação inicial descreve os dois retornos e a pergunta de cada um;
      no ramo ausente, o curador executa o script e faz o commit inicial.
- [ ] Passos 1.1 e 1.2 acompanham.
- [ ] `devflow.md` mantém que o `devflow` não commita e que o checkpoint é do
      `eng-software`; sai "único committer"; entra a regra dos dois committers.
- [ ] `eng-software.md` mantém "Comitter único" e `git-workflow-and-versioning`,
      com o escopo de código, configuração e checkpoints.
- [ ] `devflow.md` continua sem citar `docs/README.md`.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents -m unit` (cobre `test_devflow.py`,
      `test_eng_software.py` e `test_boilerplate_consistency.py`).

**Dependências:** Task 7, Task 8. D7 decidida.
**Arquivos prováveis:** `harness-conf/agents/devflow.md`,
`harness-conf/agents/eng-software.md`, `tests/agents/test_devflow.py`.
**Tamanho:** M.

#### Task 10: Framework acompanha o fluxo de inicialização e a regra do committer (S)

**Descrição:** contrato 1 e passos 1.1 e 1.2 do Framework ganham o caminho de
artefatos ausentes (script, commit inicial feito pelo curador, personalização);
menção ao script e à fonte única dos templates. Premissas, item 1, troca "único
committer" pela regra dos dois committers, com a mesma redação de `devflow.md`.
Teste novo fixa os trechos; o teste de âncoras continua verde.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py tests/agents/test_framework_anchors.py -m unit`

**Dependências:** Task 9.
**Arquivos prováveis:** `docs/specs/framework-desenvolvimento-agentico.md`,
`tests/agents/test_devflow.py`.
**Tamanho:** S.

_(A Task 11, ADR-0014, saiu do plano por D9; o número fica vago para não
confundir com o registro das decisões.)_

#### Task 12: remover o comando antigo `opencode-scaffold-mapa` (M)

**Descrição:** D8. Checagem de referências antes da exclusão, `git rm` do módulo
e do teste que só existe para ele, saída do entrypoint e corte dos testes do
comando antigo no arquivo de testes dos templates. O registro histórico em
`docs/changes/` fica. Executar antes da Task 5, que ocupa a mesma tabela do
`pyproject.toml`.

**Checagem de referências (antes e depois da remoção):**
- [ ] `grep -rn "scaffold" pyproject.toml src/ tests/ docs/ README.md harness-conf/agents/ harness-conf/skills/`
      devolve, antes, só as ocorrências da lista abaixo e, depois, só o
      registro histórico.
- Ocorrências mapeadas em 2026-12-02 e tratamento:
  - `pyproject.toml:20` (`[project.scripts]`): remove a linha.
  - `src/opencode_config/cli/scaffold_mapa.py`: `git rm`.
  - `tests/cli/test_scaffold_mapa_curadoria.py` (4 testes, arquivo todo do
    comando antigo; não estava na lista do devflow): `git rm`.
  - `tests/scaffold/test_mapa_produto.py` (linhas 1-370): saem os imports de
    `scaffold_mapa`, `StringIO` e `re`, o helper `run_scaffold` e os 21 testes
    do comando (inclui `test_scaffold_entrypoint_is_registered`). Ficam as
    constantes `SPECIALTIES`, `SPECIALTY_SCRIPTS` e `WORKFLOW_AGENTS`
    (207-225), usadas por um teste de templates, e os 14 testes dos templates
    (371-657). O arquivo mantém o nome neste ciclo.
  - `docs/changes/2026-10-26-ajuste-framework-novo.md:34`: fica (histórico).
  - `src/opencode_config.egg-info/*` e `.venv/bin/opencode-scaffold-mapa`: não
    rastreados; saem na reinstalação do pacote.

**Critérios de aceitação:**
- [ ] Teste novo (red-green) em `tests/cli/test_entrypoints.py` guarda a saída:
      entrypoint ausente de `[project.scripts]` e módulo não importável.
- [ ] `tests/scaffold` coleciona os 14 testes dos templates; `tests/cli` não
      importa mais `scaffold_mapa`; `tests/test_package_setup.py` verde.
- [ ] Cobertura da suíte backend (`--cov-fail-under=70`, medida na fase TESTES):
      módulo e seus 25 testes saem juntos; efeito esperado neutro; nenhuma
      mudança de configuração de cobertura.
- [ ] `grep` final sem ocorrência fora de `docs/changes/`.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/cli tests/scaffold tests/test_package_setup.py -m unit`
- [ ] Análise estática: `.venv/bin/ruff check src tests`
- [ ] Manual: `python -m pip install -e .` na `.venv` depois da remoção;
      `.venv/bin/opencode-scaffold-mapa` ausente.

**Dependências:** nenhuma.
**Arquivos prováveis:** `pyproject.toml`, `src/opencode_config/cli/scaffold_mapa.py`,
`tests/cli/test_scaffold_mapa_curadoria.py`, `tests/scaffold/test_mapa_produto.py`,
`tests/cli/test_entrypoints.py` (novo).
**Tamanho:** M.

#### Checkpoint: Fase B (Tasks 5 a 10 e 12)
- [ ] `.venv/bin/pytest tests/agents tests/harnesses tests/cli tests/scaffold tests/docs -m unit`
      verde; `.venv/bin/ruff check src tests` limpo.
- [ ] Ensaio do script em `/tmp/opencode/`: projeto vazio, projeto com código,
      segunda execução recusada; nenhum commit feito pelo script.
- [ ] `grep -rn "scaffold" pyproject.toml src/ tests/ README.md` sem resultado.
- [ ] Pacote reinstalado na máquina (bootstrap ou `pip install -e .`): script
      de console antigo ausente.
- [ ] Humano valida o fluxo completo num projeto novo na fase TESTES: mensagem,
      script, commit inicial feito pelo curador, personalização com perguntas
      básicas e commits de documentação.

### Mudanças de testes existentes (refatoração de spec)

Registro exigido pela skill `tests-as-spec`: o que muda, por quê, qual spec é
afetada. Nenhum teste é removido sem substituto; teste de código removido sai
junto com ele e tem substituto na spec do script novo.

- `tests/agents/test_curador_produto.py` (linhas 138-171, 199, 246, 283,
  443-469): troca de caminho (`default-artifacts` vira `curadoria/templates`;
  `agents/references` vira `curadoria/references`). A asserção "proibido
  ignorar os default-artifacts" vira "proibido ignorar os templates" (spec
  afetada: o nome do diretório muda). Em
  `test_mensagens_curadoria_documents_separate_test_spec`, as frases fixadas
  ("referências para esses documentos", "índice das suítes") dão lugar às da
  mensagem nova (spec afetada: a mensagem muda por decisão humana).
- `tests/agents/test_executores_instrucoes.py` (94, 97): só caminho.
- `tests/agents/test_agnosticismo_agentes.py` (141-142): só caminho. Sem isso,
  os arquivos sairiam da checagem em silêncio, porque a função filtra por
  existência.
- `tests/scaffold/test_mapa_produto.py` (371-657): só caminho; as asserções de
  conteúdo dos templates ficam intactas. Fora disso, a saída do comando antigo
  leva os 21 testes dele e o helper (linhas 1-370; spec afetada: o comando
  sai por decisão humana D8; substituto: `tests/cli/test_iniciar_diretrizes.py`
  e o guarda de `tests/cli/test_entrypoints.py`).
- `tests/cli/test_scaffold_mapa_curadoria.py`: sai inteiro com o módulo (4
  testes; mesma spec e mesmo substituto do item anterior).
- `tests/harnesses/test_copilot.py` (585 e 643-661): a árvore sintética cria
  `harness-conf/agents/` sem a subpasta antiga (a asserção do teste não depende
  dela); `test_copilot_adapter_copies_default_artifacts_and_avoids_legacy_targets`
  muda de nome e passa a afirmar `.copilot/curadoria/templates/` e
  `.copilot/curadoria/references/` mais a remoção das pastas antigas (spec
  afetada: o destino muda por AD-3, decisão do plano). Testes novos: limpeza
  com backup (padrão de `test_copilot_adapter_prunes_orphan_managed_agents`),
  fonte ausente com aviso e nenhum `.md` em subpasta de `agents/`.
- `tests/agents/test_workflow_consistency.py`: `_NON_AGENT_NON_SKILL_TERMS`
  ganha o nome do script novo, porque o regex de backticks o trataria como
  skill inexistente. Nenhuma outra mudança: `_collect_agent_names` e
  `_read_agent_files` já leem só a raiz de `agents/`, então a mudança de
  diretório não afeta as guardas de agente fantasma, skill e permissão.
- `tests/agents/test_curador_produto.py:351-354`
  (`test_curador_produto_never_commits`): substituído por um teste que fixa a
  regra nova (commit só de documentação e especificação; sem "Nunca commita")
  (spec afetada: regra de commit do curador muda por decisão humana D7).
- `tests/agents/test_boilerplate_consistency.py:154`
  (`test_commit_enabled_agents_reference_git_workflow_skill`): a tupla
  `("eng-software",)` ganha `"curador-produto"` (D7).
- `tests/agents/test_agnosticismo_agentes.py` (`_guard_text`, 104-120): o nome
  da skill `git-workflow-and-versioning` passa a ser descartado também para
  `curador-produto.md` (D7; o comentário do teste já trata o nome como
  referência técnica legítima).
- `tests/agents/test_eng_software.py:29-32` e
  `tests/agents/test_boilerplate_consistency.py:266-272`: sem mudança (o
  rótulo "Comitter único" fica, com escopo).
- `tests/agents/test_devflow.py`: só acréscimo (teste do ramo ausente, da regra
  dos dois committers e do Framework); asserções atuais continuam.

## Impacto no Copilot

Pedido do humano (2026-12-02): "Mas sobre os arquivos, tem que ver o impacto para
o copilot também." Análise do `eng-software`, com pesquisa em 2026-12-02. D3
restringiu ao OpenCode o problema observado; esta seção diz o que muda para o
Copilot CLI com a saída dos seis arquivos da pasta de agentes. Cada afirmação
carrega uma situação: "confirmado no repo" (código ou arquivo local),
"confirmado por documentação" (fonte oficial ou relato de terceiros) ou
"pendente de verificação manual".

### a. O Copilot CLI carrega os seis arquivos como agentes hoje?

- Confirmado por documentação: cada agente custom é um Markdown com extensão
  `.agent.md` ou `.md`, em `~/.copilot/agents/` (usuário) ou `.github/agents/`
  (projeto); o identificador é o nome do arquivo sem extensão e, em subpasta,
  ganha o prefixo da pasta com `--` (exemplo da documentação:
  `agents/security/security-auditor.agent.md` tem identificador
  `security--security-auditor`). A descoberta aceita `.md` simples e desce em
  subpastas.
- Confirmado no repo: o adapter Copilot copia os seis arquivos para
  `~/.copilot/agents/default-artifacts/` e `~/.copilot/agents/references/`
  (`copilot.py:802-845`), sem sufixo `.agent.md`. Os seis não têm frontmatter
  YAML (os templates começam com `<!-- TEMPLATE:` e as referências com
  `# Título`). Nesta máquina (WSL) as duas pastas existem, com três `.md` cada,
  copiadas em 26/11; Copilot CLI 1.0.107.
- Confirmado por documentação e relatos de terceiros: o CLI exige frontmatter
  YAML com `description`; arquivo sem frontmatter é varrido, rejeitado com o
  aviso `custom agent markdown frontmatter is malformed: missing or malformed
  YAML frontmatter` no início da sessão, e não entra na lista (issues
  addyosmani/agent-skills#258 e github/copilot-cli#2187; não há exclusão
  suportada).
- Leitura: pela documentação o CLI também varre os seis arquivos, mas os
  rejeita por frontmatter ausente e não os lista como agentes. É coerente com a
  observação humana de D3 ("só vejo acontecer no opencode") e corrige a leitura
  provisória do devflow (identificadores do tipo
  `default-artifacts--doc-readme-template` na lista): eles só apareceriam se o
  arquivo tivesse frontmatter válido. Efeito provável hoje no Copilot: aviso de
  frontmatter a cada início de sessão, sem agentes fantasmas na lista.
- Pendente de verificação manual (humano, Copilot CLI nesta máquina, antes e
  depois do checkpoint A):
  1. Abrir o Copilot CLI em qualquer repositório e observar o início da sessão:
     aparece o aviso `custom agent markdown frontmatter is malformed`? Quantas
     vezes?
  2. Digitar `/agent` e procurar os identificadores `default-artifacts--*` e
     `references--*` (seis no total). Esperado antes e depois: ausentes.
  3. Opcional, para provar a rejeição:
     `copilot --agent default-artifacts--doc-readme-template --prompt "olá"`;
     esperado: agente não encontrado.
  Depois do checkpoint A: aviso ausente e identificadores ausentes.

### b. Adapter Copilot e testes (Task 4)

- Confirmado no repo: `_sync_default_artifacts` (`copilot.py:802-822`) e
  `_sync_agent_references` (`825-845`) copiam para dentro de
  `~/.copilot/agents/`; `_print_plan` (`1008-1014`) anuncia os dois destinos; a
  ordem em `run` é `_sync_agents`, `_sync_commands` e as duas cópias.
  `_prune_orphan_agents` (`531-556`) só poda `*.agent.md` da raiz: não remove as
  subpastas antigas. O adapter não tem strategy por SO e não usa `sync_path`
  para agentes; usa `backup_copy`, `remove_path` e `copy_path` em qualquer SO.
- Confirmado no repo: `tests/harnesses/test_copilot.py:585` cria a fonte
  `agents/default-artifacts` numa árvore sintética (a asserção do teste não
  depende dela); `643-661` fixa os destinos antigos. Ambos mudam com a Task 4.
- Task 4 confirmada, com três correções de detalhe: (1) a limpeza das pastas
  antigas é um passo próprio, com backup, em toda execução; (2) o destino
  `~/.copilot/curadoria/` fica fora da pasta varrida pelo CLI; (3) a frase
  anterior do plano "sync_path espelha no Windows" não vale para o Copilot e
  foi corrigida em AD-3 e nos riscos. A versão Copilot do curador já executa
  `git` e o script (`bash: allow` vira `execute`, `copilot.py:335-338`).

### c. Caminho citado nas instruções do curador (AD-4)

- Não existe um caminho só válido nos dois harnesses e nos dois sistemas: cada
  harness materializa `curadoria/` no próprio diretório de configuração.

| Harness | Sistema | Caminho |
|---|---|---|
| OpenCode | Linux/WSL | `~/.config/opencode/curadoria/` |
| OpenCode | Windows | `%USERPROFILE%\.config\opencode\curadoria\` |
| Copilot CLI | Linux/WSL | `~/.copilot/curadoria/` |
| Copilot CLI | Windows | `%USERPROFILE%\.copilot\curadoria\` |

- O conteúdo é o mesmo nos quatro (fonte única `harness-conf/curadoria/`,
  AD-6), depois do bootstrap. As instruções listam os caminhos por harness e SO
  e mandam ler o primeiro que existir, no padrão do `AGENTS.base.md` para o
  script do Revisor de Comunicação (`AGENTS.base.md:104-107`). Nenhum teste
  proíbe citar harness ou caminho em texto de agente; `smart-planner-v2.md` já
  cita caminhos por harness.
- Risco residual: se um harness ficar sem bootstrap depois de o repo mudar, o
  caminho dele serve conteúdo antigo. Mitigação: o checkpoint A exige o
  bootstrap, que configura todos os harnesses instalados.

### d. Máquinas já configuradas

- Linux/WSL: na primeira execução do adapter depois da mudança, as pastas
  `~/.copilot/agents/default-artifacts` e `~/.copilot/agents/references` vão
  para `~/.config/copilot-backup/<carimbo>/` e são removidas; a cópia nova vai
  para `~/.copilot/curadoria/`. No OpenCode, `agents/` é symlink para o repo,
  então o `git mv` da Task 1 já tira os arquivos da lista; nada a limpar.
- Windows: mesmo código e mesma ordem; a cópia vai para
  `%USERPROFILE%\.copilot\curadoria\` e as pastas antigas em
  `%USERPROFILE%\.copilot\agents\` vão para
  `%USERPROFILE%\.config\copilot-backup\<carimbo>\`. No OpenCode do Windows, a
  cópia de `agents/` é espelhada pelo adapter e as subpastas antigas saem com
  backup (Task 3). Não há verificação empírica do Windows nesta máquina (WSL).
- Relato de terceiros sem resolução (issue github/copilot-cli#452, 2026-02,
  CLI 0.0.406): no Windows, agentes não carregavam de
  `C:\Users\USERNAME\.copilot\agents\*.agent.md`. É anterior a este ciclo e fora
  do escopo; não muda o tratamento, porque o curador lê os templates pelo
  caminho de `curadoria/`, que não depende da descoberta de agentes.

### e. Conduta

O tratamento previsto para o Copilot (Task 4) se confirma; só detalhes foram
corrigidos, sem mudança de escopo ou comportamento. Nada precisou voltar ao
devflow por esta análise.

### Fontes

1. "Creating and using custom agents for GitHub Copilot CLI":
   https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli
2. "CLI configuration directory":
   https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference
3. "Using GitHub Copilot CLI":
   https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview
4. "Custom agents configuration":
   https://docs.github.com/en/copilot/reference/custom-agents-configuration
5. Issue github/copilot-cli#452 (descoberta por symlink; relato Windows):
   https://github.com/github/copilot-cli/issues/452
6. Issue github/copilot-cli#914 (symlink e `dirent.isFile()`):
   https://github.com/github/copilot-cli/issues/914
7. Issue addyosmani/agent-skills#258 (frontmatter ausente gera aviso e tira o
   arquivo da lista): https://github.com/addyosmani/agent-skills/issues/258
8. Issue github/copilot-cli#2187 (todo `.md` em `agents/` é carregado; sem
   exclusão suportada): https://github.com/github/copilot-cli/issues/2187

## Risks and Mitigations

- **OpenCode muda a regra de descoberta** (impacto alto). Mitigação: diretório
  fora de `agents/`; guarda nova proíbe `.md` em subpasta de `agents/`.
- **Curador não acha os templates após a mudança** (alto). Mitigação: caminho
  explícito por harness e SO no agente, lendo o primeiro que existir; bootstrap
  rodado no checkpoint A.
- **Máquina sem o adapter reexecutado** (médio). Sem `curadoria/` materializada,
  o curador falha ao ler. Mitigação: o checkpoint A exige o bootstrap, que
  configura todos os harnesses instalados.
- **Cópias antigas em `~/.copilot/agents/`** (baixo). Mitigação: passo próprio
  de limpeza com backup no adapter Copilot, em qualquer SO (a poda de órfãos
  só trata `*.agent.md` da raiz); teste novo fixa a remoção.
- **Comportamento do Copilot confirmado só por documentação** (médio). O aviso
  de frontmatter e a ausência dos seis na lista não foram observados nesta
  máquina, e o Windows tem relato sem resolução (issue #452). Mitigação: o
  destino fora de `agents/` resolve nos dois casos (listado ou rejeitado);
  verificação manual no checkpoint A.
- **Commit feito pelo curador engole arquivo alheio** (alto). O commit passa de
  um script para um agente. Mitigação: o script lista os caminhos criados e a
  regra manda fazer stage só deles; proibição de `git add -A`, `--no-verify`,
  amend e push; recusa quando `AGENTS.md` tem edição anterior não commitada
  (RP-04, proposta); teste guarda a redação; o `rev` confere o texto.
- **Permissão de commit do curador vaza para código** (médio). Mitigação: a
  regra limita o commit a documentação e especificação editados pelo curador;
  `eng-software` segue committer de código e checkpoints; texto igual em
  `devflow.md`, `eng-software.md` e Framework; teste guarda a redação.
- **Remoção do comando antigo quebra referência não mapeada** (baixo).
  Mitigação: checagem de referências antes e depois (Task 12); `ruff` e pytest
  verdes; `grep` final só com o registro histórico.
- **Queda de cobertura da suíte backend após a remoção** (baixo). Mitigação:
  módulo e seus 25 testes saem juntos; cobertura medida na fase TESTES contra o
  limiar de 70%; sem mudança de configuração.
- **Script de console antigo continua instalado na máquina** (baixo).
  `.venv/bin/opencode-scaffold-mapa` é gerado pela instalação. Mitigação:
  reinstalação do pacote no checkpoint B (bootstrap ou `pip install -e .`),
  com conferência manual.
- **Refatoração de spec em muitos testes** (médio). Mitigação: troca só de
  caminho, com asserções intactas; qualquer outra mudança volta ao plano.
- **Heurística de plataforma erra em projeto com código** (baixo). Mitigação: o
  agente propõe e o humano confirma; cada seção exige aprovação antes de editar.
- **Falso positivo de skill inexistente no nome do script** (baixo).
  Mitigação: o nome entra em `_NON_AGENT_NON_SKILL_TERMS`.
- **`git init` em diretório errado** (médio). Mitigação: sem flags de caminho,
  roda só no diretório corrente; a saída lista o que criou.
- **Template desatualizado num harness sem bootstrap** (baixo). Mitigação: item
  c de `## Impacto no Copilot`; checkpoint A com bootstrap em todos os
  harnesses.

## Registro de instâncias (mantido pelo `devflow`)

- 2026-12-01 | Inicialização | Verificação das Diretrizes | curador-produto
  - Instância: `ses_dcc8d8b17ffeEUqfa5XhYgsVlu`. Decisão: criada (primeira instância
    do ciclo).
  - Último handoff: verificação concluída (LACUNA).
- 2026-12-01 | PLANEJAMENTO | Plano de implementação dos dois escopos | eng-software
  - Instância: `ses_dcba17c67ffexjRQhQMphaOm9p`. Decisão: criar.
  - Motivo: nova unidade de trabalho; a instância da verificação é de outro papel.
  - Último handoff: plano persistido, P1 a P4 propostas, checkpoint `e82f37aa`.
  - 2026-12-02 | Retomada decidida: REUTILIZAR (task_id
    `planejamento-eng-software`). Unidade de trabalho: plano de implementação dos
    dois escopos (inalterada). Papel: planejador. Motivo: incorporar D7, D8 e D9
    e fazer a análise de impacto no Copilot pedida pelo humano; o contexto do
    plano segue confiável. P4 continua aberta e não é premissa desta retomada.
  - Próximo passo: devolver a esta instância a decisão de P4, quando decidida.
- 2026-12-01 | PLANEJAMENTO | Análise de requisitos de segurança do plano | sec
  - Instância: a criar. Decisão: criar. Motivo: papel diferente do planejador.
  - Último handoff: nenhum.
- 2026-12-01 | PLANEJAMENTO | Plano de testes do escopo | qa
  - Instância: a criar. Decisão: criar. Motivo: papel diferente do planejador.
  - Último handoff: nenhum.

## Registro de trabalho (mantido pelo `devflow` e pelos agentes que executam)

Formato: uma entrada por trabalho, em lista, com linhas de até 120 colunas. Os
agentes acrescentam sua entrada ao concluir; a instância consta no Registro de
instâncias quando o subagente não a enxerga.

- 2026-12-01 | Inicialização | curador-produto
  - Instância: `ses_dcc8d8b17ffeEUqfa5XhYgsVlu`. Modelo: inherit (glm-5.4).
    Esforço: medium.
  - Resultado: LACUNA; itens 1 a 4 OK; lacunas por escopo registradas na
    verificação inicial.
- 2026-12-01 | PLANEJAMENTO | eng-software
  - Instância: `ses_dcba17c67ffexjRQhQMphaOm9p`. Modelo: `zai-coding-plan/glm-5.4`.
    Esforço: medium.
  - Resultado: plano persistido; P1 a P4 propostas; checkpoint `e82f37aa`.
- 2026-12-02 | PLANEJAMENTO | devflow
  - Modelo: `zai-coding-plan/glm-5.4`. Esforço: low (roteamento).
  - Resultado: D7, D8 e D9 registradas; P4 aberta; pedido de análise de impacto
    no Copilot roteado ao `eng-software` na retomada da mesma instância.
- 2026-12-02 | PLANEJAMENTO | eng-software
  - Instância: `ses_dcba17c67ffexjRQhQMphaOm9p`. Modelo: `zai-coding-plan/glm-5.4`.
    Esforço: medium.
  - Resultado: D7, D8 e D9 incorporadas (AD-3, AD-4, AD-5 e AD-7 reescritas;
    AD-10 removida; Tasks 4, 5, 7, 9 e 10 reescritas; Task 11 removida; Task 12
    criada para a saída do comando antigo); `## Impacto no Copilot` registrada
    (Task 4 confirmada, sem mudança de escopo); riscos, mudanças de conteúdo e
    mudanças de teste atualizados; P5 acrescentada; P4 aberta e Task 8
    bloqueada; checkpoint desta retomada informado no retorno ao devflow.

## Perguntas

- Lacuna das Diretrizes deste repo (ver "Verificação inicial"): onde moram
  arquivos de apoio não-agente; templates como produto; script de inicialização;
  fluxo de projeto vazio. Encaminhada para a finalização, por decisão humana.
  Insumo para a Finalização: registrar em `docs/README.md` os elementos
  "Templates de Diretrizes" (`harness-conf/curadoria/templates/`) e "Comando de
  inicialização de Diretrizes" (`src/opencode_config/cli/iniciar_diretrizes.py`),
  mais a convenção de lint da RP-09.
- **P1 Commit inicial no repositório alvo. DECIDIDA em 2026-12-01 (ver D7):**
  o comando não commita; o `curador-produto` ganha permissão de commit (item
  novo do escopo) e faz o commit inicial depois de executar o comando, além de
  commitar as alterações de documentação da personalização. As opções (a), (b) e
  (c) abaixo ficam superadas; mantidas só como histórico da proposta.
  - (a) O comando faz o commit e o curador só o executa. A regra 1 e a restrição
    de bash ganham uma exceção que nomeia só o comando de inicialização, antes
    da entrevista. O `eng-software` segue único committer de todo o resto. Bate
    com a fala do humano ("o curador emite a mensagem e executa o script").
    Custo: uma exceção escrita em regra inviolável.
  - (b) O comando roda sem commit, pelo curador, e o `eng-software` commita.
    Nenhuma regra muda. Custo: um spawn a mais no caminho do Devflow e, no
    acionamento direto, o commit fica com o humano.
  - (c) O humano executa o comando, e a mensagem traz o comando a rodar.
    Nenhuma regra muda. Contraria a fala do humano, que delega a execução ao
    curador.
  - Recomendação original do planejador: (a). Tasks 5, 7 e 9 dependem desta
    decisão.
- **P2 Script novo ou evolução do `opencode-scaffold-mapa`. DECIDIDA em
  2026-12-01 (ver D8):** script novo, interno, executado pelos agentes; o
  comando antigo é removido neste ciclo, com checagem de referências antes da
  exclusão. As opções abaixo ficam como histórico da proposta.
  - (a) Comando novo `opencode-iniciar-diretrizes`, lendo os templates reais; o
    scaffold antigo fica como está (AD-5).
  - (b) Evoluir o scaffold: os cerca de 30 testes de conteúdo inline passam a
    ser spec dos templates reais (uma asserção proíbe "Concordion-Markdown",
    presente no template real); refatoração de spec grande no mesmo ciclo.
  - Recomendação original do planejador: (a), com a retirada do scaffold antigo
    em escopo próprio.
- **P3 Registrar ADR-0014? DECIDIDA em 2026-12-02 (ver D9):** não registrar; a
  Task 11 sai do plano, com as referências a ela. A proposta abaixo fica como
  histórico.
  - Proposta original: sim, um ADR cobrindo os arquivos de
  apoio fora de `agents/`, o comando novo, a fonte única dos templates e o
  commit feito pelo comando (AD-1, AD-5, AD-6, AD-7), com asserção executável.
  Sem ADR, a Task 11 sai do plano.
- **P4 Aval do humano antes de executar o comando no acionamento direto.** Pelo
  Devflow, a pergunta do Devflow já decide. No acionamento direto, o curador
  pede o aval uma vez antes de executar, ou executa sem pedir, como a fala
  "simplesmente emitir a mensagem e executar" sugere? Recomendação: pedir o
  aval uma vez, porque o comando cria arquivos e um commit no repositório do
  humano. A Task 8 depende desta decisão.
- **P5 Forma de invocação do script interno (acréscimo de 2026-12-02).** D8 fixa
  que o humano não digita o comando. Para o agente executar sem conhecer o
  ambiente onde o pacote foi instalado, o script mantém o entrypoint de console
  `opencode-iniciar-diretrizes` em `[project.scripts]`, documentado como
  interno, ou vira módulo só invocável por `python -m`, que exige achar o
  Python da instalação? Recomendação: manter o entrypoint, executado só pelos
  agentes e fora dos pontos de entrada do humano. A Task 5 segue com o
  entrypoint até a decisão; não bloqueia as demais.

## Evidências de Testes — PLANEJAMENTO

Nenhuma evidência nesta fase. Evidências de teste são produzidas na fase TESTES,
em `## Evidências de Testes — TESTES`.

## Histórico de alterações

- 2026-12-01: Criação do plano (devflow, sessão glm-5.4). Verificação inicial
  concluída; escopo, distinção de processos, estrutura do ciclo e mapa de
  modelos confirmados pelo humano.
- 2026-12-01: Plano de implementação preenchido (eng-software, glm-5.4): decisões
  de arquitetura, regras de produto, 11 tasks em duas fases (A: escopo 1; B:
  escopo 2), mudanças de teste registradas, riscos e quatro perguntas para
  decisão humana.
- 2026-12-02: D9 registrada (sem ADR; P3 decidida). Pedido humano de análise de
  impacto no Copilot. Retomada da instância do `eng-software` para incorporar
  D7, D8 e D9 e fazer a análise (devflow, sessão glm-5.4).
- 2026-12-02: Retomada do `eng-software` (glm-5.4): D7, D8 e D9 incorporadas;
  Task 11 (ADR-0014) removida e Task 12 (saída do comando antigo) criada;
  Task 4 detalhada; `## Impacto no Copilot` criada; riscos, mudanças de conteúdo
  e de testes atualizados; P5 acrescentada.
