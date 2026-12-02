Status: PLANEJAMENTO

# Plano — Curadoria em projeto novo e arquivos de apoio fora da lista de agentes

## Overview

Dois escopos em um ciclo, em um plano só.

1. Tirar da lista de agentes do OpenCode os arquivos de apoio que o harness expõe
   como se fossem agentes (templates de curadoria e referências do curador), sem
   quebrar a leitura deles pelos agentes.
2. Mudar o processo de curadoria que roda em um projeto novo: um script cria os
   arquivos de diretrizes de produto a partir dos templates e faz o commit
   inicial; só depois o curador é chamado para personalizar o que foi criado.
   Inclui reescrever a mensagem de curadoria e fazer Devflow e curador
   reconhecerem projeto vazio.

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

Plano do `eng-software` (2026-12-01). Decisão marcada "pendente" tem proposta em
`## Perguntas` e só vale depois da decisão do humano. Nomes de pasta e de
comando podem ser ajustados na aprovação do plano.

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
    Acopla o artefato a uma particularidade de harness, e o comando de
    inicialização teria de remover o frontmatter das cópias.
- **AD-2: adapter OpenCode ganha o destino `curadoria`.** Symlink no Linux/WSL e
  cópia sincronizada no Windows, como os demais diretórios. Fonte ausente vira
  aviso e não interrompe (mesmo tratamento do par do revisor), para as árvores
  sintéticas dos testes existentes seguirem verdes. No Windows, `sync_path` já
  espelha `agents/` e remove as subpastas antigas, com backup.
- **AD-3: adapter Copilot lê de `harness-conf/curadoria/`.** As duas funções de
  cópia viram uma, com destino `~/.copilot/curadoria/`. As pastas antigas
  `~/.copilot/agents/default-artifacts` e `~/.copilot/agents/references` vão
  para backup e são removidas na primeira execução (limpeza de legado).
- **AD-4: caminho dos templates citado de forma explícita no agente.** Hoje o
  curador diz "mesmo diretório deste agente", e o harness não informa ao agente
  o próprio caminho. O texto novo cita os caminhos por harness e SO
  (`~/.config/opencode/curadoria/`,
  `%USERPROFILE%\.config\opencode\curadoria\`, `~/.copilot/curadoria/`), no
  padrão que o `AGENTS.base.md` já usa para o script do Revisor de Comunicação.
- **AD-5: comando novo `opencode-iniciar-diretrizes`** (módulo
  `src/opencode_config/cli/iniciar_diretrizes.py`), sem mexer no
  `opencode-scaffold-mapa` (recomendação; pendente em `## Perguntas`).
  Fundamento: os templates inline do scaffold antigo são travados por cerca de
  30 testes de conteúdo, um deles proibindo "Concordion-Markdown", presente no
  template real; evoluí-lo seria refatorar essa spec no mesmo ciclo. O comando
  novo tem outra forma: roda no diretório corrente, sem flags de caminho, e faz
  o commit inicial.
- **AD-6: fonte única dos templates.** O comando novo lê
  `harness-conf/curadoria/templates/` pela raiz do checkout
  (`Path(__file__).resolve().parents[3]`), padrão já usado por bootstrap,
  adapters e agregador; o bootstrap instala o pacote em modo editable pelo pipx.
  Nenhuma cópia de template dentro de `src/`.
- **AD-7: o próprio comando faz o commit inicial**, e o curador só o executa
  (recomendação; pendente em `## Perguntas`). O commit inclui só os caminhos
  criados pelo comando.
- **AD-8: "ausente" é distinto de "lacuna".** A verificação do curador separa
  artefato ausente (projeto sem Diretrizes) de artefato presente com lacuna.
  Ausente abre o caminho de inicialização; lacuna mantém a pergunta atual.
- **AD-9: o comando não cria `testes-produto/`.** Scripts de suíte continuam
  nascendo da entrevista; a regra "PROIBIDO criar script antes da entrevista"
  do curador fica intacta.
- **AD-10: ADR-0014 sugerido**, cobrindo AD-1, AD-5, AD-6 e AD-7, com asserção
  executável guardada por teste (pendente em `## Perguntas`).
- **Lacuna das Diretrizes deste repo** (elementos para templates e comando no
  `docs/README.md`; convenção de lint): segue para a Finalização, por decisão
  humana já registrada em `## Perguntas`.

## Regras de Produto

Regras do comando de inicialização (AD-5), extraídas da fala do humano e da
verificação inicial. Campo sem decisão está marcado `(a definir)`.

- **RP-01 Invocação.** `opencode-iniciar-diretrizes`, sem argumentos, executado
  na raiz do repositório-alvo (diretório corrente).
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
  seção. A mensagem diz que o projeto já foi inicializado.
- **RP-05 Git.** `git init` só quando `.git` está ausente; usa a branch padrão
  do git do usuário e não altera configuração.
- **RP-06 Commit.** Stage só dos caminhos criados ou alterados pelo comando;
  nunca `git add -A`, `--no-verify` ou amend. Mensagem fixa:
  `docs(diretrizes): inicializa Diretrizes e Regras de Produto a partir dos templates`.
- **RP-07 Saída.** PT-BR, com os arquivos criados e o hash do commit ou o
  motivo da falha. Código de saída: 0 sucesso, 1 recusa, 2 falha de ambiente
  (git ausente, templates não encontrados, commit recusado).
- **RP-08 Sem suíte.** Não cria `testes-produto/` nem script de suíte.
- **RP-09 Lint.** As operações de lint são registradas na especificação de
  Testes de Validação de Produto, em **Ferramentas** por especialidade, e
  definidas na personalização conforme a plataforma e a forma de
  desenvolvimento.
- **RP-10 Responsável pelo commit inicial:** `(a definir)`, ver `## Perguntas`.
- **RP-11 Aval do humano antes de executar o comando no acionamento direto:**
  `(a definir)`, ver `## Perguntas`.

## Task List

Plano do `eng-software`. Sem UI e sem modelagem de dados no escopo: `front` e
`dba` não são acionados. `qa` planeja os testes; `sec` deve olhar o comando novo
(escrita em repositório e chamada de `git`). Duas fases: A (escopo 1) e B
(escopo 2). Toda task de código segue TDD. Toda task que toca agente, workflow
ou mensagem é mudança de conteúdo coberta pela aprovação deste plano.

### Mudanças de conteúdo em agentes, workflow e mensagem (aprovação)

Descrito em linguagem comum, por arquivo. A aprovação do plano autoriza a
aplicação; o texto literal é escrito na construção, com `writing-for-agents`, e
conferido na revisão.

- `harness-conf/agents/curador-produto.md`
  - Caminhos: passa a citar os templates e as referências em
    `curadoria/templates/` e `curadoria/references/`, com o caminho explícito
    por harness e SO. O comportamento não muda.
  - Descrição (frontmatter): ganha o gatilho "em projeto sem Diretrizes,
    inicializa o repositório a partir dos templates e só então personaliza por
    entrevista".
  - Ausência de artefatos (hoje: exibe a mensagem e retorna): passa a exibir a
    mensagem, obter o aval do humano quando ainda não houver, executar o
    comando de inicialização, ler os três arquivos criados e só então abrir a
    entrevista de personalização. Artefato presente com lacuna segue como hoje.
  - Personalização (novo): em vez de construir seção por seção do zero, parte
    do que o comando escreveu. Em projeto com código, identifica plataforma e
    forma de desenvolvimento pelo que já existe (manifestos e configurações de
    linter) e propõe as alterações, incluindo as operações de lint; sem sinal
    suficiente, pergunta ao humano o que ele pretende fazer com o projeto. As
    perguntas básicas: plataforma e linguagem, forma de desenvolvimento,
    operações de lint, especialidades de teste que se aplicam, destino da
    documentação. Cada seção continua exigindo aprovação antes de editar.
  - Regra inviolável 1 e restrição de bash: recebem a exceção estreita do
    commit inicial feito pelo comando de inicialização (pendente, P1).
- `harness-conf/agents/references/mensagens-curadoria.md` (vira
  `curadoria/references/`): a mensagem de artefatos ausentes é reescrita. Passa
  a dizer que o projeto não tem as Diretrizes, qual é o próximo passo
  (inicializar o repositório a partir dos templates, com commit inicial, e
  personalizar numa entrevista curta), o que a personalização vai perguntar, e
  pede o aval para inicializar. Mantém: citar o curador, explicar os três
  artefatos, não citar caminho antigo de spec.
- `harness-conf/agents/devflow.md`
  - Verificação inicial: o retorno do curador distingue "ausente" de "lacuna".
    Para ausente, a pergunta ao humano passa a ser se deseja inicializar as
    Diretrizes agora a partir dos templates e personalizar. Com o sim, o
    Devflow repassa ao curador com o aval registrado, e o curador executa o
    comando e abre a personalização. Para lacuna, mantém a pergunta atual.
  - Passos 1.1 e 1.2 da tabela de INICIALIZAÇÃO acompanham o texto acima.
  - Frase sobre o commit do Arquivo de Planejamento: cita a exceção do commit
    inicial do comando de inicialização (pendente, P1).
- `docs/specs/framework-desenvolvimento-agentico.md`
  - Os três links "Consultar template" passam a apontar para
    `curadoria/templates/`.
  - Contrato 1 (Diretrizes e Regras de Produto) e passos 1.1 e 1.2 ganham o
    caminho "artefatos ausentes: inicializar pelo comando a partir dos
    templates, commit inicial, personalizar por entrevista".
- `AGENTS.md` (este repo): o caminho `harness-conf/agents/default-artifacts/`
  vira `harness-conf/curadoria/templates/`. A frase sobre artefatos gerados e
  a evolução por escopo próprio fica igual.
- `README.md`: a estrutura do repositório e os destinos do Copilot CLI passam a
  citar `curadoria/`; a seção de dependências cita o comando novo como
  instalado pelo bootstrap.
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

**Descrição:** as duas funções de cópia viram uma, com fonte
`harness-conf/curadoria/` e destino `~/.copilot/curadoria/`; as pastas antigas
em `~/.copilot/agents/` vão para backup e são removidas; plano impresso
atualizado.

**Critérios de aceitação:**
- [ ] `~/.copilot/curadoria/templates/*.md` e `~/.copilot/curadoria/references/*.md`
      existem após a sincronização.
- [ ] `~/.copilot/agents/default-artifacts` e `~/.copilot/agents/references`
      não existem após a sincronização; cópia no diretório de backup.
- [ ] Fonte ausente: `AVISO`, saída 0.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/harnesses/test_copilot.py -m unit`
- [ ] Análise estática: `.venv/bin/ruff check src/opencode_config/harnesses/copilot.py`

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
- [ ] Humano: reiniciar o OpenCode e confirmar que os seis nomes saíram da
      lista de agentes.
- [ ] Humano: revisar antes de iniciar a Fase B.

### Fase B — Escopo 2: curadoria parte de um repositório inicializado

#### Task 5: comando `opencode-iniciar-diretrizes` (M)

**Descrição:** comando novo, por TDD, implementando RP-01 a RP-09. Lê os
templates do checkout (AD-6), aplica as substituições, faz o stage só dos
caminhos criados e o commit inicial (AD-7).

**Critérios de aceitação:**
- [ ] Em diretório vazio: cria os três artefatos com o conteúdo do template
      (sem o comentário HTML, com o nome do projeto), `git init` e um commit
      com a mensagem fixa.
- [ ] Em repositório com código e arquivo sujo: cria os artefatos; o arquivo
      sujo fica fora do commit.
- [ ] Segunda execução: saída 1, mensagem de projeto já inicializado, nada
      alterado, nenhum commit.
- [ ] `AGENTS.md` existente sem a seção: recebe a seção; com a seção: recusa.
- [ ] Git ausente ou templates não encontrados: saída 2, mensagem acionável.
- [ ] Nenhum arquivo em `testes-produto/`.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/cli/test_iniciar_diretrizes.py -m unit`
      (todos falham antes do código).
- [ ] Análise estática: `.venv/bin/ruff check src/opencode_config/cli/iniciar_diretrizes.py tests/cli`
- [ ] Manual: ensaio em `/tmp/opencode/` (diretório vazio, repositório com
      código, repetição), conferindo `git log --stat`.

**Dependências:** Task 1; P2 (comando novo) e P1 (commit pelo comando).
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

#### Task 7: curador reconhece projeto sem Diretrizes e personaliza (M)

**Descrição:** mudança de conteúdo em `curador-produto.md` descrita acima
(descrição, ausência, personalização, exceção da regra 1 e do bash). O nome do
comando entra na lista de termos de código do teste de consistência, para não
virar "skill inexistente". Testes novos para cada comportamento.

**Critérios de aceitação:**
- [ ] Descrição cita a inicialização e a personalização.
- [ ] Seção de ausência: mensagem, aval, comando, leitura do que foi escrito,
      entrevista de personalização.
- [ ] Personalização: detecção em projeto com código, pergunta ao humano sem
      sinal, perguntas básicas com plataforma, forma de desenvolvimento e lint.
- [ ] Regra 1 mantém "Nunca commita" e nomeia a exceção só para o comando de
      inicialização; restrição de bash libera só esse comando.
- [ ] O texto não nomeia o Devflow (usa "quem o acionou").

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents -m unit`

**Dependências:** Task 5, Task 8; P1.
**Arquivos prováveis:** `harness-conf/agents/curador-produto.md`,
`tests/agents/test_curador_produto.py`, `tests/agents/test_workflow_consistency.py`.
**Tamanho:** M.

#### Task 8: reescrever a mensagem de artefatos ausentes (S)

**Descrição:** a mensagem de `curadoria/references/mensagens-curadoria.md` é
reescrita como descrito acima. Testes da mensagem atualizados: os de caminho e
os das frases fixadas; os dois que não dependem de frase continuam.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_curador_produto.py -m unit`
- [ ] Manual: ler a mensagem como o humano a vê, fora do plano.

**Dependências:** Task 1; P4 (aval no acionamento direto).
**Arquivos prováveis:** `harness-conf/curadoria/references/mensagens-curadoria.md`,
`tests/agents/test_curador_produto.py`.
**Tamanho:** S.

#### Task 9: Devflow distingue ausente de lacuna (S)

**Descrição:** mudança de conteúdo em `devflow.md` descrita acima. Teste novo
para o ramo "ausente"; as asserções atuais da verificação inicial continuam,
porque a pergunta atual vale para lacuna.

**Critérios de aceitação:**
- [ ] Verificação inicial descreve os dois retornos e a pergunta de cada um.
- [ ] Passos 1.1 e 1.2 acompanham; a frase do committer cita a exceção (P1).
- [ ] `devflow.md` continua sem citar `docs/README.md`.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py -m unit`

**Dependências:** Task 7, Task 8; P1.
**Arquivos prováveis:** `harness-conf/agents/devflow.md`, `tests/agents/test_devflow.py`.
**Tamanho:** S.

#### Task 10: Framework acompanha o fluxo de inicialização (S)

**Descrição:** contrato 1 e passos 1.1 e 1.2 do Framework ganham o caminho de
artefatos ausentes; menção ao comando e à fonte única dos templates. Teste
novo fixa o trecho; o teste de âncoras continua verde.

**Verificação:**
- [ ] Testes: `.venv/bin/pytest tests/agents/test_devflow.py tests/agents/test_framework_anchors.py -m unit`

**Dependências:** Task 9.
**Arquivos prováveis:** `docs/specs/framework-desenvolvimento-agentico.md`,
`tests/agents/test_devflow.py`.
**Tamanho:** S.

#### Task 11: ADR-0014 (S, condicionada a P3)

**Descrição:** ADR com asserção executável guardada por teste, cobrindo AD-1,
AD-5, AD-6 e AD-7. Carregar `documentation-and-adrs` e `spec-executavel` antes
de escrever; seguir o formato do ADR-0012 (fixture, diretivas `execute` e
`assertEquals`).

**Verificação:**
- [ ] Testes: o teste guarda cita o ADR e passa; `.venv/bin/pytest tests/agents -m unit`.

**Dependências:** Tasks 1 a 9; P3.
**Arquivos prováveis:** `docs/adr/0014-apoio-curadoria-fora-de-agents-e-inicializacao.md`,
`tests/agents/test_curador_produto.py`.
**Tamanho:** S.

#### Checkpoint: Fase B (Tasks 5 a 11)
- [ ] `.venv/bin/pytest tests/agents tests/harnesses tests/cli tests/scaffold tests/docs -m unit`
      verde; `.venv/bin/ruff check src tests` limpo.
- [ ] Ensaio do comando em `/tmp/opencode/`: projeto vazio, projeto com código,
      segunda execução recusada.
- [ ] Humano valida o fluxo completo num projeto novo na fase TESTES: mensagem,
      comando, commit inicial, personalização com perguntas básicas.

### Mudanças de testes existentes (refatoração de spec)

Registro exigido pela skill `tests-as-spec`: o que muda, por quê, qual spec é
afetada. Nenhum teste é removido sem substituto.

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
- `tests/scaffold/test_mapa_produto.py` (390-653): só caminho; as asserções de
  conteúdo dos templates ficam intactas.
- `tests/harnesses/test_copilot.py` (585, 652-658): fixture cria
  `curadoria/templates`; asserções apontam para `~/.copilot/curadoria/`.
- `tests/agents/test_workflow_consistency.py`: `_NON_AGENT_NON_SKILL_TERMS`
  ganha o nome do comando novo, porque o regex de backticks o trataria como
  skill inexistente. Nenhuma outra mudança: `_collect_agent_names` e
  `_read_agent_files` já leem só a raiz de `agents/`, então a mudança de
  diretório não afeta as guardas de agente fantasma, skill e permissão.
- `tests/agents/test_devflow.py`: só acréscimo (teste do ramo ausente e do
  Framework); asserções atuais continuam.

## Risks and Mitigations

- **OpenCode muda a regra de descoberta** (impacto alto). Mitigação: diretório
  fora de `agents/`; guarda nova proíbe `.md` em subpasta de `agents/`.
- **Curador não acha os templates após a mudança** (alto). Mitigação: caminho
  explícito por harness e SO no agente; bootstrap rodado no checkpoint A.
- **Máquina sem o adapter reexecutado** (médio). Sem `curadoria/` materializada,
  o curador falha ao ler. Mitigação: o checkpoint A exige o bootstrap.
- **Cópias antigas em `~/.copilot/agents/`** (baixo). Mitigação: limpeza com
  backup no adapter Copilot; `sync_path` espelha no Windows.
- **Commit engole arquivo alheio no repositório-alvo** (alto). Mitigação: stage
  só dos caminhos criados; recusa quando artefato existe; sem `-A`, `--no-verify`
  ou amend.
- **Exceção à regra "Nunca commita" enfraquece a regra** (médio). Mitigação: a
  exceção nomeia só o comando de inicialização; teste guarda a redação.
- **Refatoração de spec em muitos testes** (médio). Mitigação: troca só de
  caminho, com asserções intactas; qualquer outra mudança volta ao plano.
- **Heurística de plataforma erra em projeto com código** (baixo). Mitigação: o
  agente propõe e o humano confirma; cada seção exige aprovação antes de editar.
- **Falso positivo de skill inexistente no nome do comando** (baixo).
  Mitigação: o nome entra em `_NON_AGENT_NON_SKILL_TERMS`.
- **Templates inline do scaffold antigo seguem divergentes** (baixo). Dívida
  conhecida; retirada do `opencode-scaffold-mapa` em escopo próprio.
- **`git init` em diretório errado** (médio). Mitigação: sem flags de caminho,
  roda só no diretório corrente; a saída lista o que criou.

## Registro de instâncias

| Data | Fase | Unidade de trabalho | Papel | Instância | Decisão | Motivo | Último handoff |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 | Inicialização | Verificação das Diretrizes | curador-produto | `ses_dcc8d8b17ffeEUqfa5XhYgsVlu` | criada | primeira instância do ciclo | verificação concluída (LACUNA) |
| 2026-12-01 | PLANEJAMENTO | Plano de implementação dos dois escopos | eng-software | a criar | criar | nova unidade de trabalho; instância da verificação é de outro papel | nenhum |

## Registro de trabalho

| Data | Fase | Agente | Instância | Modelo | Esforço | Resultado |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 | Inicialização | curador-produto | `ses_dcc8d8b17ffeEUqfa5XhYgsVlu` | inherit (glm-5.4) | medium | LACUNA; itens 1-4 OK; lacunas por escopo registradas acima |
| 2026-12-01 | PLANEJAMENTO | eng-software | - | `zai-coding-plan/glm-5.4` | medium | plano persistido; P1 a P4 propostos |

Instância da linha de PLANEJAMENTO: não disponível ao subagente; consta em
`## Registro de instâncias`, mantido pelo `devflow`.

## Perguntas

- Lacuna das Diretrizes deste repo (ver "Verificação inicial"): onde moram
  arquivos de apoio não-agente; templates como produto; script de inicialização;
  fluxo de projeto vazio. Encaminhada para a finalização, por decisão humana.
  Insumo para a Finalização: registrar em `docs/README.md` os elementos
  "Templates de Diretrizes" (`harness-conf/curadoria/templates/`) e "Comando de
  inicialização de Diretrizes" (`src/opencode_config/cli/iniciar_diretrizes.py`),
  mais a convenção de lint da RP-09.
- **P1 Commit inicial no repositório alvo.** `curador-produto` tem regra
  inviolável "Nunca commita"; o workflow deste repo dá ao `eng-software` a
  condição de único committer. Quem faz o commit inicial depois do comando?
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
  - Recomendação: (a). Tasks 5, 7 e 9 dependem desta decisão.
- **P2 Script novo ou evolução do `opencode-scaffold-mapa`.**
  - (a) Comando novo `opencode-iniciar-diretrizes`, lendo os templates reais; o
    scaffold antigo fica como está (AD-5).
  - (b) Evoluir o scaffold: os cerca de 30 testes de conteúdo inline passam a
    ser spec dos templates reais (uma asserção proíbe "Concordion-Markdown",
    presente no template real); refatoração de spec grande no mesmo ciclo.
  - Recomendação: (a), com a retirada do scaffold antigo em escopo próprio.
- **P3 Registrar ADR-0014?** Recomendação: sim, um ADR cobrindo os arquivos de
  apoio fora de `agents/`, o comando novo, a fonte única dos templates e o
  commit feito pelo comando (AD-1, AD-5, AD-6, AD-7), com asserção executável.
  Sem ADR, a Task 11 sai do plano.
- **P4 Aval do humano antes de executar o comando no acionamento direto.** Pelo
  Devflow, a pergunta do Devflow já decide. No acionamento direto, o curador
  pede o aval uma vez antes de executar, ou executa sem pedir, como a fala
  "simplesmente emitir a mensagem e executar" sugere? Recomendação: pedir o
  aval uma vez, porque o comando cria arquivos e um commit no repositório do
  humano. A Task 8 depende desta decisão.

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
