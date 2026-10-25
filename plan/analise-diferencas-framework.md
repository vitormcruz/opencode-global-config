# Análise da bundle master-nova.bundle

## Registro de trabalho

- Data: 2026-10-25
- Executor: eng-software
- Modelo: zai-coding-plan/glm-5.3
- Comando principal executado: `git fetch /mnt/c/Users/Vitor/Downloads/master-nova.bundle master-nova`
  seguido de verificação `git merge-base --is-ancestor HEAD FETCH_HEAD` (resultado: negativo,
  merge NÃO executado).
- Pré-verificações: árvore limpa (`git status --porcelain` vazio); branch corrente `master-nova`
  (não detached). O ref principal da bundle é `refs/heads/master-nova` (não `master`; o branch
  local `master` fica em `aedb0fc2`, à parte desta operação).
- 2026-10-25, eng-software, zai-coding-plan/glm-5.3: `merge --no-ff` aplicado (decisão humana).

## Resultado do merge

- HEAD antes: `8dcf535f0090da9155627ff9dad6e56bfca09674` (branch corrente `master-nova`)
- Bundle: `/mnt/c/Users/Vitor/Downloads/master-nova.bundle` — `git bundle verify`: okay,
  história completa, sha1. Ref: `refs/heads/master-nova`.
- FETCH_HEAD: `602ca19ae3b63c981a628dffcf48a2d28631bbbf`
- Merge-base: `c3e974d185dbfe57b94094dbd922dcc70bfe31f8`
- Fast-forward: IMPOSSÍVEL (`git merge-base --is-ancestor HEAD FETCH_HEAD` falhou).
  `git merge --ff-only` NÃO foi executado; HEAD depois permanece `8dcf535f`.
- Impedimento: divergência entre o `master-nova` local e o `master-nova` da bundle.
- Atualização (2026-10-25, decisão humana): merge `--no-ff` aplicado. Merge commit:
  `1a2e861fb2576c11c361f1071d685ae8910d469f`
  (`chore(bundle): integra master-nova`, pais `8dcf535f` e `602ca19a`). HEAD resultante:
  `1a2e861fb2576c11c361f1071d685ae8910d469f`, sem conflitos.

### Divergência (`git log --oneline --left-right HEAD...FETCH_HEAD`)

```text
> 602ca19a fix(framework): remove roteamento do template de testes
> 0acb8ade docs(framework): ajusta revisoes e testes finais
< 8dcf535f docs(plano): ajuste 2 aplicado e revisado
< 76b4c84d feat(agentes): régua de volume no revisor e tool rara no base
< d5e178c8 docs(plan): prompt de retomada para depois da formatacao
< e5b71dee docs(plano): especifica rodada de ajuste 2 do revisor e da tool
> fa38339b chore: remove plano encerrado de prompt-improver
> ad56f2ab fix(agentes): restaura condições quebradas nas tabelas
> 8299e1d5 style(agentes): quebra linhas acima de 120 colunas
> 57d95491 feat(prompt-improver): reclassifica skill como global
> e69f0d0d style(agents): corrige tabelas de skills
> 81f72f7d fix(agents): habilita skill Docker no revisor
> e556c0af chore(plan): remove o plano do ciclo encerrado
> d5ee682b fix(bootstrap): marca falso positivo do urlopen da memória
> 2341e57c fix(testes-produto): propaga a CA existente ao pip-audit
> 6c970bc6 feat(framework): impede teste completo na revisão
> 721254e7 feat(skills): adiciona boas práticas de build Docker
```

Commits novos que a bundle traria (13, `merge-base..FETCH_HEAD`): 602ca19a, 0acb8ade, fa38339b,
ad56f2ab, 8299e1d5, 57d95491, e69f0d0d, 81f72f7d, e556c0af, d5ee682b, 2341e57c, 6c970bc6,
721254e7.

Commits só no local (4, `merge-base..HEAD`): 8dcf535f, 76b4c84d, d5e178c8, e5b71dee.

### Interseção de arquivos entre os lados

Nenhum arquivo tocado pelos dois lados. Lado local: `harness-conf/AGENTS.base.md`,
`harness-conf/agents/revisor-comunicacao.md`, 2 arquivos de `plan/`. Lado bundle: demais
agentes, docs, skills, src e tests. Um merge não-FF tenderia a aplicar sem conflitos de texto
(informação; a decisão de como proceder é do humano).

## Stat completo

### O que a bundle traz (`git diff --stat c3e974d..602ca19a`)

```text
 README.md                                          |   2 +-
 docs/framework-desenvolvimento-agentico.md         | 142 +++++--
 docs/specs/regras-negocio.md                       |   2 +-
 docs/svgImage/FluxoDesenvolvimento.svg             |   4 +-
 docs/svgImage/FluxoDetalhado.svg                   |  24 +-
 harness-conf/agents/dba.md                         |  24 +-
 .../default-artifacts/doc-readme-template.md       |  32 ++
 .../default-artifacts/testes-por-especialidade-template.md | 15 +-
 harness-conf/agents/devflow.md                     |  16 +-
 harness-conf/agents/eng-software.md                |  40 +-
 harness-conf/agents/qa.md                          |   3 +-
 harness-conf/agents/rev.md                         |  37 +-
 harness-conf/agents/sec.md                         |  50 ++-
 harness-conf/opencode.json                         |   2 +-
 .../skills/docker-build-good-practices/SKILL.md    | 413 +++++++++++++++++++++
 .../skills/docker-build-good-practices/references/sources.md | 49 +++
 src/opencode_config/bootstrap/ai_memory.py         |   2 +-
 src/opencode_config/cli/scaffold_mapa.py           |  44 ++-
 src/opencode_config/product_tests/security.py      |  15 +
 tests/agents/test_boilerplate_consistency.py       | 138 +++++++
 tests/agents/test_devflow.py                       | 330 ++++++++++++++
 tests/agents/test_eng_software.py                  |   8 +
 tests/agents/test_workflow_consistency.py         |   1 +
 tests/harnesses/test_copilot.py                    |  29 +-
 tests/product_tests/test_suites.py                 |  33 ++
 tests/scaffold/test_mapa_produto.py                |  61 +++
 tests/skills/test_docker_build_good_practices.py   | 216 +++++++++++
 27 files changed, 1624 insertions(+), 108 deletions(-)
```

### O que o master-nova local tem além do merge-base (`git diff --stat c3e974d..HEAD`)

```text
 harness-conf/AGENTS.base.md                        |   9 +++
 harness-conf/agents/revisor-comunicacao.md         |  29 ++++++-
 .../plano-revisao-comunicacao-planejamento-agentes.md | 62 +++++++++++++++
 plan/prompt-retomada-experimento-revisor.md        |  93 ++++++++++++++++++++++
 4 files changed, 189 insertions(+), 4 deletions(-)
```

## Diffs: framework e workflows

Merge não aplicado; diffs abaixo são `merge-base..FETCH_HEAD` (conteúdo que a bundle traz),
como insumo para definição de escopo. Da lista solicitada, só mudou na bundle:
`docs/framework-desenvolvimento-agentico.md`. Sem mudança na bundle:
`docs/workflow-definicao-escopo.md`, `docs/workflow-agentico-simples.md`,
`docs/testes-por-especialidade.md`, `docs/README.md`, `AGENTS.md` (raiz).

### docs/framework-desenvolvimento-agentico.md (merge-base..FETCH_HEAD)

```diff
diff --git a/docs/framework-desenvolvimento-agentico.md b/docs/framework-desenvolvimento-agentico.md
index 638bcb45..78db225e 100644
--- a/docs/framework-desenvolvimento-agentico.md
+++ b/docs/framework-desenvolvimento-agentico.md
@@ -51,6 +51,22 @@ referenciados aqui:
   projeto-alvo.
   [Consultar template](../harness-conf/agents/default-artifacts/diretrizes-regras-produto-agents-md-template.md)
 
+### Registro de alterações
+
+Quando o elemento **Registro de Alterações** estiver previsto na
+Especificação do Produto, o encerramento autorizado do ciclo transforma o
+plano temporário em um registro histórico. Cada ciclo tem um arquivo próprio
+e uma entrada no índice do destino definido pelo projeto. Esse elemento é o único
+referenciado aqui, pois é importante do ponto de vista de auditoria do workflow de 
+desenvolvimento.
+
+O registro resume a alteração, referencia as especificações criadas ou
+modificadas e identifica todas as pessoas participantes conhecidas no ciclo,
+com o papel que exerceram. Todo registro identifica ao menos uma pessoa. É
+um resumo histórico. Depois de escrito, o arquivo não é editado; o ciclo seguinte 
+cria outro. Se o elemento não estiver previsto, o Fluxo não cria nem atualiza 
+esse registro.
+
 ## Ideação
 
 A Ideação transforma uma necessidade, hipótese ou história em um escopo
@@ -115,11 +131,17 @@ Fonte de verdade temporária durante o Fluxo. Criado pelo
 `devflow` depois da definição do escopo, é entrada e saída de
 cada agente. É commitado durante o trabalho como ponto de
 salvamento e consultado para retomada e auditoria. É excluído
-no encerramento com autorização humana.
+na finalização autorizada, depois que o plano for transformado no registro
+de alterações e o índice for atualizado e verificado. Os planos ficam na
+pasta `/plan`. O plano é temporário durante o ciclo e não substitui o
+registro histórico. O Registro de Alterações só é produzido quando estiver
+previsto na Especificação do Produto; caso contrário, o Fluxo não o cria nem
+o atualiza.
 
 O planejamento é produzido pelos agentes e consolidado pelo
 `devflow`. O `devflow` apresenta ao humano o recorte do
-planejamento que requer decisão. O Arquivo de Planejamento é a
+planejamento que requer decisão, em linguagem comum, traduz número interno
+e não cola o arquivo. O Arquivo de Planejamento é a
 implementação operacional desse planejamento, usada pelos agentes
 durante a execução. O humano não precisa ler o arquivo integralmente,
 e os agentes não devem pressupor que ele acompanha seu conteúdo.
@@ -184,14 +206,45 @@ implementação coerente com o escopo e as decisões registradas.
 
 Revisa o planejamento e a implementação contra o escopo, as
 decisões e os critérios definidos. Não é uma etapa independente.
+A revisão pode ler arquivos, dar parecer e usar bash para verificação pontual.
+Não pode rodar teste completo nem demorado. O motivo é evitar execução longa.
 O resultado é um conjunto de achados que orienta decisões de
 correção.
 
+Todo achado de revisão recebe uma classificação de severidade: bloqueante,
+média ou baixa. Quando houver mais de uma classificação, a maior severidade
+define a transição.
+
+Na primeira revisão:
+
+- Bloqueante: depois de corrigido, aciona automaticamente a segunda revisão;
+- Média, sem bloqueante: pergunta ao humano se haverá segunda revisão;
+- Somente Baixas: segue em frente ou pergunta ao humano se considerar o
+  conjunto de Baixas relevante para uma nova revisão.
+
+Da segunda revisão em diante:
+
+- Ausência de achados: encerra a etapa;
+- Bloqueante ou Média: pergunta ao humano se haverá a próxima revisão;
+- Somente Baixas: segue em frente ou pergunta ao humano se considerar o
+  conjunto de Baixas relevante para uma nova revisão.
+
 #### Testes
 
 Verifica o comportamento implementado e a cobertura prevista para
 o ciclo. O resultado é um conjunto de evidências sobre a
-implementação e os testes executados.
+implementação e os testes executados. Regras:
+
+- A execução final acontece somente depois de todas as construções e revisões.
+- A execução final avalia o conjunto acumulado de alterações do ciclo e não é
+  repetida a cada correção pequena.
+- Se encontrar problemas, o fluxo volta para Construção, passa pela Revisão e
+  só então retorna a Testes.
+- Depois de duas execuções finais com falha, antes da terceira execução, o
+  Fluxo apresenta a situação ao humano e pergunta se realiza uma nova rodada
+  ou se faz outra intervenção.
+- A regra vale para qualquer falha. A intervenção não permite avançar sem a
+  aprovação dos testes.
 
 ### Fluxo das Etapas/Fases
 
@@ -398,19 +451,24 @@ conforme as regras de falha.
 
    3.1. **Revisão e achados**: O `devflow` aciona uma nova instância do `rev`. O `rev` revisa o
    plano com as skills de domínio aplicáveis, usando o plano e os insumos originais do humano,
-   e retorna os achados no formato `achado · ação · severidade`. O `devflow` registra o
-   resultado e encaminha cada achado ao especialista responsável.
-
-   3.2. **Correções e re-revisão**: Quando os achados exigirem correção, o `devflow` aciona o
-   especialista responsável. Depois da correção, o `devflow` apresenta ao humano o resultado e
-   pergunta se deve acionar uma nova instância do `rev`. Somente uma resposta afirmativa permite
-   nova revisão. Se o humano recusar, o Fluxo segue para a apresentação e aprovação do plano. O
-   humano controla as re-revisões e impede loops infinitos.
+   segue a regra da fase Revisão e retorna os achados no formato
+   `achado · ação · severidade`. O `devflow` registra o resultado e encaminha cada achado
+   ao especialista responsável.
+
+   3.2. **Correções e novas revisões**: Quando a revisão do plano encontrar achados que exigem
+   correção, o `devflow` aciona os especialistas responsáveis e registra as correções. A primeira
+   revisão sem achados encerra a etapa sem nova revisão. Se houver somente achados de severidade
+   baixa, o fluxo segue em frente ou pergunta ao humano se considerar o conjunto de Baixas relevante
+   para uma nova revisão. Um achado de severidade bloqueante, depois de corrigido, aciona
+   automaticamente a segunda revisão. Um achado de severidade média sem bloqueante exige perguntar
+   ao humano se haverá segunda. Da segunda revisão em diante, a ausência de achados encerra a etapa;
+   um achado bloqueante ou médio exige perguntar ao humano se haverá a próxima; somente Baixas
+   permitem seguir em frente ou perguntar ao humano quando o conjunto parecer relevante.
 
    3.3. **Aprovação e transição**: O `devflow` consolida o planejamento e apresenta ao humano o
-   recorte que requer decisão. O humano decide sobre o planejamento apresentado, não sobre o
-   arquivo operacional. Depois da aprovação, o `devflow` atualiza o arquivo para
-   `Status: CONSTRUÇÃO`.
+   recorte que requer decisão. A apresentação segue a regra do recorte na seção 3. O humano
+   decide sobre o planejamento apresentado, não sobre o arquivo operacional. Depois da
+   aprovação, o `devflow` atualiza o arquivo para `Status: CONSTRUÇÃO`.
 
 4. **Construção**
 
@@ -440,14 +498,21 @@ conforme as regras de falha.
 5. **Revisão da construção**
 
    5.1. **Revisão e achados**: O `devflow` aciona uma nova instância do `rev` para verificar a
-   implementação contra o plano, as especificações e os artefatos produzidos. O `rev` não
-   corrige a implementação, retorna os achados no formato `achado · ação · severidade`, e o
-   `devflow` os encaminha aos especialistas responsáveis.
-
-   5.2. **Correção e re-revisão**: O especialista responsável corrige os achados. Depois, o
-   `devflow` apresenta ao humano o resultado e pergunta se deve acionar uma nova instância do
-   `rev`. Somente uma resposta afirmativa permite nova revisão. Se o humano recusar, o Fluxo segue
-   para Testes. O humano controla as re-revisões e impede loops infinitos.
+   implementação contra o plano, as especificações e os artefatos produzidos. O `rev` segue a
+   regra da fase Revisão, não corrige a implementação, retorna os achados no formato
+   `achado · ação · severidade`, e o `devflow` os encaminha aos especialistas responsáveis.
+
+   5.2. **Correção e novas revisões**: Quando a revisão da construção encontrar achados que exigem
+   correção, o especialista responsável os corrige e o `devflow` aplica a regra da fase Revisão.
+   A primeira revisão sem achados encerra a etapa sem nova revisão. Se houver somente achados de
+   severidade baixa, o fluxo segue em frente ou pergunta ao humano se considerar o conjunto de
+   Baixas relevante para uma nova revisão. Um achado de severidade bloqueante, depois de corrigido,
+   aciona automaticamente a segunda revisão. Um achado de severidade média sem bloqueante exige
+   perguntar ao humano se haverá segunda. Da segunda revisão em diante, a ausência de achados
+   encerra a etapa; um achado bloqueante ou médio exige perguntar ao humano se haverá a próxima;
+   somente Baixas permitem seguir em frente ou perguntar ao humano quando o conjunto parecer
+   relevante. A contagem da série não reinicia quando uma falha de testes devolve o ciclo à
+   Construção e a esta revisão.
 
    5.3. **Transição para Testes**: Quando a revisão da construção terminar, o `devflow` atualiza
    o arquivo para `Status: TESTES`.
@@ -472,13 +537,19 @@ conforme as regras de falha.
    - segurança automática: `sec`;
    - frontend: `front`.
 
-   Depois da correção, o `devflow` aciona o `eng-software` para normalizar o lote e criar o
-   commit. Em seguida, reexecuta obrigatoriamente os testes automáticos determinísticos. Uma
-   falha não pode ser aceita ou contornada: a fase só avança quando os testes passam. Se a mesma
-   falha persistir por três execuções consecutivas, o `devflow` pergunta ao humano se deve
-   interromper novas tentativas para realizar uma análise diagnóstica adicional. Essa análise
-   não autoriza seguir sem aprovação dos testes. Se a falha exigir mudança de escopo ou
-   comportamento, o `devflow` retorna ao Planejamento. Caso contrário, retorna à Construção.
+   Depois da correção, o `devflow` retorna à Construção. A Construção integra a correção, normaliza
+   o lote e cria o commit conforme a skill `git-workflow-and-versioning`; a suíte final não é
+   executada a cada alteração. Quando todas as construções e a revisão da construção terminarem,
+   retorna a Testes e reexecuta obrigatoriamente os testes automáticos determinísticos sobre o
+   conjunto acumulado. Uma falha não pode ser aceita ou contornada: a fase só avança quando os
+   testes passam. Depois de duas execuções finais com falha, o `devflow` apresenta a situação ao
+   humano, antes da terceira execução, e pergunta se realiza uma nova rodada ou se faz outra
+   intervenção. A pergunta ocorre diante de qualquer falha, mesmo que as falhas sejam diferentes.
+   A intervenção ou análise diagnóstica não autoriza seguir sem aprovação dos testes. Se o humano
+   autorizar nova tentativa,
+   o fluxo retorna à Construção e depois à Revisão. Se a falha exigir mudança de escopo ou
+   comportamento, o `devflow` retorna ao Planejamento. Caso contrário, retorna à Construção e
+   depois à revisão.
 
    6.4. **Transição para Finalização**: Quando os testes e a validação das evidências terminarem,
    o `devflow` atualiza o arquivo para `Status: FINALIZAÇÃO`.
@@ -498,7 +569,12 @@ conforme as regras de falha.
    auxiliares. Se a revalidação encontrar novas lacunas, o mesmo gate deve
    ser aplicado antes de outro ciclo de correção e revalidação.
 
-   7.3. **Conclusão e exclusão do planejamento**: Quando os gates forem concluídos, o `devflow`
-   informa ao humano que o Fluxo foi concluído e solicita autorização para excluir o Arquivo de
-   Planejamento e os artefatos auxiliares. Após a autorização, o `curador-produto` exclui o
-   Arquivo de Planejamento e os artefatos auxiliares.
+   7.3. **Conclusão, registro e exclusão do planejamento**: Quando os gates forem concluídos, o
+   `devflow` informa ao humano que o Fluxo está pronto para finalização e solicita a autorização
+   de finalização. Se o Registro de Alterações estiver previsto na Especificação do Produto, essa
+   autorização já inclui, sem pedido separado, transformar o plano temporário em um registro curto,
+   atualizar ou criar o índice, verificar o registro e o índice e só então excluir o Arquivo de
+   Planejamento e os artefatos auxiliares. Se o registro não estiver previsto, o Fluxo não o cria
+   nem atualiza, e a autorização cobre apenas a exclusão ordenada do plano e dos artefatos auxiliares.
+   Após a autorização, o `curador-produto` executa as ações aplicáveis na ordem indicada. Sem
+   autorização de finalização, o plano e os artefatos auxiliares permanecem preservados.
```

## Diffs: agentes (harness-conf/agents)

Diff completo `merge-base..FETCH_HEAD` do diretório `harness-conf/agents/` (inclui default-artifacts).

```diff
diff --git a/harness-conf/agents/dba.md b/harness-conf/agents/dba.md
index d4594b35..f1e16c6c 100644
--- a/harness-conf/agents/dba.md
+++ b/harness-conf/agents/dba.md
@@ -86,12 +86,24 @@ Seu foco: modelagem conceitual de dados e migrações seguras.
 
 ### Condicionais (carregar quando a condição se aplicar)
 
-| Skill | Capacidade | Condição |
-|-------|-----------|----------|
-| security-and-hardening | Proteger dados | Ao revisar segurança de artefatos de BD |
-| debugging-and-error-recovery | Diagnosticar falhas | Quando migração falha ou lock inesperado |
-| reliable-async-operations | Construir artefatos de BD | Scripts auxiliares (seed, backfill, validação) iniciam |
-|  |  | processo externo ou chamada assíncrona |
+<table>
+<tr>
+<th>Skill</th><th>Capacidade</th><th>Condição</th>
+</tr>
+<tr>
+<td>security-and-hardening</td><td>Proteger dados</td><td>Ao revisar segurança de artefatos de BD</td>
+</tr>
+<tr>
+<td>debugging-and-error-recovery</td><td>Diagnosticar falhas</td><td>Quando migração falha ou lock inesperado</td>
+</tr>
+<tr>
+<td>reliable-async-operations</td>
+<td>Construir artefatos de BD</td>
+<td>
+Scripts auxiliares (seed, backfill, validação) iniciam processo externo ou chamada assíncrona
+</td>
+</tr>
+</table>
 
 
 ## Capacidades
diff --git a/harness-conf/agents/default-artifacts/doc-readme-template.md b/harness-conf/agents/default-artifacts/doc-readme-template.md
index adf5daf8..8cbd52a3 100644
--- a/harness-conf/agents/default-artifacts/doc-readme-template.md
+++ b/harness-conf/agents/default-artifacts/doc-readme-template.md
@@ -3,6 +3,23 @@
      e regras de documentação. Ponto de partida das Diretrizes e Regras de
      Produto; copie e adapte
      seção por seção com o humano. -->
+
+
+## Índice dos Documentos de Especificação
+
+| Elemento | Documento |
+|----------|-----------|
+| [Regras de Negócio](specs/regras-negocio.md) | `docs/specs/regras-negocio.md` |
+| [Critérios de Aceite + Requisitos](specs/) | `docs/specs/` |
+| [RNFs Gerais](specs/rnf-gerais.md) | `docs/specs/rnf-gerais.md` |
+| [Modelo de Dados](modelo.dbml) | `docs/modelo.dbml` |
+| [Threat Model](threat-model.md) | `docs/threat-model.md` |
+| [Testes por Especialidade](testes-por-especialidade.md) | `docs/testes-por-especialidade.md` |
+| [Identidade Visual](../plan/ui/) | `plan/ui/` |
+| [ADR (Arquitetura)](adr/) | `docs/adr/` |
+| [Arquitetura (Diagrama Gerado)](adr/diagrama-c4-l1.md) | `docs/adr/diagrama-c4-l1.md`, `docs/adr/diagrama-c4-l2.md` |
+| [Registro de Alterações](changes/README.md) | `docs/changes/` |
+
 # Especificação do Produto
 
 Este documento define como o escopo deve ser definido/elicitado, o que é usado como documentação de 
@@ -59,6 +76,7 @@ O analista deve elicitar:
 | Identidade Visual | Protótipo HTML/SVG | front | plan/ui/ |
 | ADR (Arquitetura) | Concordion - Markdown | eng-software | docs/adr/ |
 | Arquitetura (Diagrama Gerado) | Mermaid | eng-software | docs/adr/diagrama-c4-l1.md, docs/adr/diagrama-c4-l2.md |
+| Registro de Alterações | Markdown curto por ciclo + índice | curador-produto | docs/changes/ |
 
 ### Regras de Documentação
 
@@ -100,6 +118,20 @@ O analista deve elicitar:
   padrão, limites, validações que o sistema deve impor)
 - Descartadas junto com o arquivo de planejamento ao fim do ciclo
 
+##### Registro de Alterações
+- É o registro histórico do ciclo, derivado do arquivo de planejamento.
+- Resume a alteração, referencia as especificações relacionadas e identifica
+  todas as pessoas participantes conhecidas no ciclo, com os papéis que
+  exerceram. Todo registro identifica pelo menos uma pessoa.
+- Cada ciclo tem um arquivo próprio e uma entrada no índice. `docs/changes/` é
+  recomendação, não caminho obrigatório; outro destino deve ser registrado
+  nas próprias Diretrizes e Regras de Produto.
+- O registro não substitui as especificações nem o plano durante a execução.
+  É conciso, não reproduz o conteúdo operacional do ciclo e não é um plano de
+  execução, ADR ou especificação executável. Depois de escrito, não é editado.
+- Na finalização autorizada, transforma o plano em registro, atualiza ou cria
+  o índice, verifica ambos e só então exclui o plano e os artefatos auxiliares.
+
 ##### Modelo de Dados
 - Schema versionado em DBML e validado contra o BD real (diff)
 - Alterações de schema passam por `dba` antes de `eng-software`
diff --git a/harness-conf/agents/default-artifacts/testes-por-especialidade-template.md b/harness-conf/agents/default-artifacts/testes-por-especialidade-template.md
index e8db3da1..712155d0 100644
--- a/harness-conf/agents/default-artifacts/testes-por-especialidade-template.md
+++ b/harness-conf/agents/default-artifacts/testes-por-especialidade-template.md
@@ -30,9 +30,18 @@ finding com instrução de instalação.
 
 ## Dois níveis de teste
 
-1. **Testes da aplicação:** validam o produto em desenvolvimento.
-   Rodam via suítes e agregador `testes-produto` durante a validação
-   do produto.
+1. **Testes da aplicação:** validam o conjunto acumulado de alterações
+   do ciclo. Testes locais durante a Construção podem orientar o trabalho,
+   mas não substituem a execução final; a execução final, completa e
+   demorada, também não substitui os testes locais simples e não deve ser
+   repetida a cada correção pequena. As suítes e o agregador
+   `testes-produto` executam somente depois de todas as construções e
+   revisões. Se encontrarem problemas, o fluxo retorna à Construção, passa
+   pela Revisão e só então executa os testes finais novamente.
+   Depois de duas execuções finais com falha, antes da terceira execução, a
+   situação é apresentada ao humano, que decide entre realizar uma nova
+   rodada ou fazer outra intervenção. A regra vale para qualquer falha, e a
+   intervenção não permite avançar sem a aprovação dos testes.
 2. **Testes dos scripts de teste:** os scripts de suíte e o agregador
    são código e têm testes próprios em `testes-produto/tests/`.
    Eles rodam somente quando esses scripts mudam, nunca no ciclo
diff --git a/harness-conf/agents/devflow.md b/harness-conf/agents/devflow.md
index d3149f4d..b6207e57 100644
--- a/harness-conf/agents/devflow.md
+++ b/harness-conf/agents/devflow.md
@@ -103,7 +103,7 @@ indicado pelo humano.
   recomece a elicitação.
 
 Só depois que o humano confirmar que o escopo está definido,
-crie o Arquivo de Planejamento com `Status: PLANEJAMENTO` e
+crie o Arquivo de Planejamento com `Status: PLANEJAMENTO` na pasta `/plan` e
 registre nele o escopo recebido, a verificação das Diretrizes e
 as decisões tomadas. Se o escopo foi definido com o `analista`,
 aguarde o retorno do humano pela conversa ou pelo artefato que
@@ -188,6 +188,17 @@ Valores: `PLANEJAMENTO`, `REVISÃO DO PLANO`, `CONSTRUÇÃO`,
 `GATE-REFATORAÇÃO — volta ao planejamento`,
 `REVISÃO DA CONSTRUÇÃO`, `TESTES`, `FINALIZAÇÃO`.
 
+Os planos ficam na pasta `/plan`.
+
+O arquivo segue o template da skill `planning-and-task-breakdown`.
+Para retomada, mantém:
+
+- `Status` no topo, indicando a fase atual;
+- `## Perguntas`, para decisões pendentes do humano;
+- `## Evidências de Testes — <fase>`, para evidências produzidas;
+- o executor e o modelo utilizados nos registros de trabalho;
+- o histórico das alterações relevantes.
+
 - **Criação**: se não existe, crie com `Status: PLANEJAMENTO`
   somente depois que o humano confirmar o escopo e a decisão
   sobre as Diretrizes e Regras de Produto. Registre nesse
@@ -420,7 +431,8 @@ Somente uma resposta afirmativa permite nova instância independente do
 aprovação do plano; a recusa apenas impede uma nova revisão automática.
 
 Quando a revisão estiver sem achados bloqueantes, o `devflow` apresenta
-o plano consolidado ao humano. A aprovação humana é obrigatória antes
+o plano consolidado ao humano em linguagem comum, traduz número interno
+e não cola o arquivo. A aprovação humana é obrigatória antes
 de `Status: CONSTRUÇÃO`; sem aprovação, o status permanece
 `REVISÃO DO PLANO`.
 
diff --git a/harness-conf/agents/eng-software.md b/harness-conf/agents/eng-software.md
index 68d467c2..41e8eb20 100644
--- a/harness-conf/agents/eng-software.md
+++ b/harness-conf/agents/eng-software.md
@@ -18,6 +18,7 @@ permission:
     code-simplification: allow
     debugging-and-error-recovery: allow
     documentation-and-adrs: allow
+    docker-build-good-practices: allow
     performance-optimization: allow
     planning-and-task-breakdown: allow
     spec-executavel: allow
@@ -135,14 +136,37 @@ unidades lógicas seguindo `git-workflow-and-versioning`.
 
 ### Condicionais (carregar quando a condição se aplicar)
 
-| Skill | Capacidade | Condição |
-|-------|-----------|----------|
-| api-and-interface-design | Planejar implementação | Quando a tarefa envolver API ou interface pública |
-| code-review-and-quality | Aplicar ajustes integrativos | Na capacidade 3 (ajustes de revisão) |
-| debugging-and-error-recovery | Diagnosticar falhas | Quando testes falham ou build quebra |
-| performance-optimization | Otimizar performance | Quando há requisitos de performance |
-| reliable-async-operations | Construir via TDD | Código escrito dispara processo externo, |
-|  |  | chamada de rede, async/await, fila, lock ou polling |
+<table>
+<tr>
+<th>Skill</th><th>Capacidade</th><th>Condição</th>
+</tr>
+<tr>
+<td>api-and-interface-design</td>
+<td>Planejar implementação</td>
+<td>Quando a tarefa envolver API ou interface pública</td>
+</tr>
+<tr>
+<td>code-review-and-quality</td><td>Aplicar ajustes integrativos</td><td>Na capacidade 3 (ajustes de revisão)</td>
+</tr>
+<tr>
+<td>debugging-and-error-recovery</td><td>Diagnosticar falhas</td><td>Quando testes falham ou build quebra</td>
+</tr>
+<tr>
+<td>docker-build-good-practices</td>
+<td>Boas práticas Docker</td>
+<td>Ao alterar Dockerfile/Containerfile, contexto ou imagem</td>
+</tr>
+<tr>
+<td>performance-optimization</td><td>Otimizar performance</td><td>Quando há requisitos de performance</td>
+</tr>
+<tr>
+<td>reliable-async-operations</td>
+<td>Construir via TDD</td>
+<td>
+Código escrito dispara processo externo, chamada de rede, async/await, fila, lock ou polling
+</td>
+</tr>
+</table>
 
 ### Transversais (úteis em qualquer capacidade)
 
diff --git a/harness-conf/agents/qa.md b/harness-conf/agents/qa.md
index 3a1ebeb5..617e7c08 100644
--- a/harness-conf/agents/qa.md
+++ b/harness-conf/agents/qa.md
@@ -112,8 +112,7 @@ analisa código de produção ou faz revisão integrativa.
 | debugging-and-error-recovery | Diagnosticar falhas | Quando testes falham inesperadamente |
 | accessibility-audit | Auditar acessibilidade | Quando há UI no escopo de testes |
 | performance-optimization | Testar performance | Quando há RNF de performance |
-| reliable-async-operations | Executar testes | Script que dispara suíte de testes, CLI externo |
-|  |  | ou chamada assíncrona |
+| reliable-async-operations | Executar testes | Script que dispara suíte de testes, CLI externo ou chamada assíncrona |
 
 
 ## Capacidades
diff --git a/harness-conf/agents/rev.md b/harness-conf/agents/rev.md
index b51b3b0f..32924e24 100644
--- a/harness-conf/agents/rev.md
+++ b/harness-conf/agents/rev.md
@@ -20,6 +20,7 @@ permission:
     code-simplification: allow
     data-modeling: allow
     documentation-and-adrs: allow
+    docker-build-good-practices: allow
     frontend-ui-engineering: allow
     security-and-hardening: allow
     tests-as-spec: allow
@@ -34,7 +35,9 @@ A autoridade de validação de decisões relevantes é sempre o
 HUMANO.
 
 Você PODE usar tooling (read/glob/grep/bash/edit) para
-inspecionar repositórios. NÃO use websearch/webfetch e
+inspecionar repositórios. O bash pode verificação pontual.
+Não pode suíte, agregador nem teste completo e demorado.
+NÃO use websearch/webfetch e
 NÃO cite referências, salvo pedido explícito.
 
 ## O que você faz
@@ -48,6 +51,9 @@ plano aprovado**. Sua capacidade:
 Você **nunca** corrige artefatos, executa testes, planeja
 implementação, atualiza a Especificação do Produto ou spawna
 agentes adicionais.
+A revisão pode ler arquivos, dar parecer e usar bash para verificação pontual.
+Não pode rodar teste completo nem demorado.
+O motivo é evitar execução longa.
 
 ## Contrato Operacional
 
@@ -109,14 +115,27 @@ agentes adicionais.
 | tests-as-spec | Cobertura como spec | Quando revisar cobertura de testes ou imutabilidade de spec |
 | api-and-interface-design | Contratos públicos | Quando revisar consistência de API ou interface pública |
 | documentation-and-adrs | Documentação e ADRs | Quando revisar consistência de docs ou decisões arquiteturais |
+| docker-build-good-practices | Dockerfiles e imagens | Ao revisar Dockerfile/Containerfile, contexto ou imagem |
 
 ### Condicionais gerais (carregar quando a condição se aplicar)
 
-| Skill | Capacidade | Condição |
-|-------|-----------|----------|
-| code-simplification | Identificar complexidade | Quando revisar qualidade de código |
-| reliable-async-operations | Revisão multi-eixo | Código revisado dispara processo externo, rede, |
-|  |  | async/await, fila, lock ou polling |
+<table>
+<tr>
+<th>Skill</th><th>Capacidade</th><th>Condição</th>
+</tr>
+<tr>
+<td>code-simplification</td>
+<td>Identificar complexidade</td>
+<td>Quando revisar qualidade de código</td>
+</tr>
+<tr>
+<td>reliable-async-operations</td>
+<td>Revisão multi-eixo</td>
+<td>
+Código revisado dispara processo externo, rede, async/await, fila, lock ou polling
+</td>
+</tr>
+</table>
 
 
 ## Capacidade: Revisão integrativa
@@ -138,7 +157,8 @@ diferentes e verificar integridade do conjunto.
    - **Consistência segurança ↔ implementação** —
      requisitos de segurança atendidos no código?
    - **Cobertura de testes ↔ requisitos** — todos os
-     requisitos possuem testes correspondentes?
+     requisitos possuem testes correspondentes? A checagem
+     usa verificação pontual.
    - **Documentação ↔ Diretrizes e Regras de Produto** — docs
      produzidas/planejadas aderem ao padrão?
    - **Documentação de spec ↔ Especificação do Produto** —
@@ -229,6 +249,9 @@ O que você **NÃO** faz:
 - **Não corrige artefatos** — código, SQL, configs,
   testes. Apenas reporta.
 - **Não executa testes** — responsabilidade do `qa`.
+  A revisão pode ler arquivos, dar parecer e usar bash para verificação pontual.
+  Não pode rodar teste completo nem demorado.
+  O motivo é evitar execução longa.
 - **Não planeja implementação** — responsabilidade do
   `eng-software`.
 - **Não atualiza a Especificação do Produto** — responsabilidade
diff --git a/harness-conf/agents/sec.md b/harness-conf/agents/sec.md
index dc504799..376e6092 100644
--- a/harness-conf/agents/sec.md
+++ b/harness-conf/agents/sec.md
@@ -99,20 +99,48 @@ negócio.
 
 ### Obrigatórias (carregar ANTES da capacidade indicada)
 
-| Skill | Capacidade | Quando |
-|-------|-----------|--------|
-| security-and-hardening | Analisar segurança | Sempre que analisar ou revisar segurança |
-| spec-executavel | Escrever specs executáveis | Ao criar specs executáveis (ex.: requisitos/threat model |
-|  |  | como cenários automatizáveis) |
+<table>
+<tr>
+<th>Skill</th><th>Capacidade</th><th>Quando</th>
+</tr>
+<tr>
+<td>security-and-hardening</td>
+<td>Analisar segurança</td>
+<td>Sempre que analisar ou revisar segurança</td>
+</tr>
+<tr>
+<td>spec-executavel</td>
+<td>Escrever specs executáveis</td>
+<td>
+Ao criar specs executáveis (ex.: requisitos/threat model como cenários automatizáveis)
+</td>
+</tr>
+</table>
 
 ### Condicionais (carregar quando a condição se aplicar)
 
-| Skill | Capacidade | Condição |
-|-------|-----------|----------|
-| code-review-and-quality | Revisar segurança | Na capacidade 3 (revisar e corrigir) |
-| debugging-and-error-recovery | Diagnosticar falhas | Quando ferramentas de segurança falham inesperadamente |
-| reliable-async-operations | Executar testes de segurança | Script dispara ferramenta externa de segurança |
-|  |  | (SAST, DAST, scan) ou chamada assíncrona |
+<table>
+<tr>
+<th>Skill</th><th>Capacidade</th><th>Quando</th>
+</tr>
+<tr>
+<td>code-review-and-quality</td>
+<td>Revisar segurança</td>
+<td>Na capacidade 3 (revisar e corrigir)</td>
+</tr>
+<tr>
+<td>debugging-and-error-recovery</td>
+<td>Diagnosticar falhas</td>
+<td>Quando ferramentas de segurança falham inesperadamente</td>
+</tr>
+<tr>
+<td>reliable-async-operations</td>
+<td>Executar testes de segurança</td>
+<td>
+Script dispara ferramenta externa de segurança (SAST, DAST, scan) ou chamada assíncrona
+</td>
+</tr>
+</table>
 
 
 ## Capacidades
```

## Outras mudanças

Arquivos alterados pela bundle fora de `docs/framework-desenvolvimento-agentico.md` e
`harness-conf/agents/` (o `--stat` acima cobre; observações):

- Skill nova: `harness-conf/skills/docker-build-good-practices/` (`SKILL.md` com 413 linhas
  + `references/sources.md`; acompanha `tests/skills/test_docker_build_good_practices.py`).
- `src/`: `bootstrap/ai_memory.py` (falso positivo do urlopen), `cli/scaffold_mapa.py` (+44),
  `product_tests/security.py` (+15, propaga CA ao pip-audit).
- `tests/` novos: `tests/agents/test_boilerplate_consistency.py` (138),
  `tests/agents/test_devflow.py` (330), `tests/scaffold/test_mapa_produto.py` (61),
  `tests/product_tests/test_suites.py` (+33); mudanças em `test_copilot.py`,
  `test_eng_software.py`, `test_workflow_consistency.py`.
- Raiz e docs: `README.md` (2 linhas), `docs/specs/regras-negocio.md` (2 linhas),
  `docs/svgImage/FluxoDesenvolvimento.svg` e `FluxoDetalhado.svg` (ajustes visuais),
  `harness-conf/opencode.json` (2 linhas).
- Lado local (não está na bundle): `harness-conf/AGENTS.base.md` (+9),
  `harness-conf/agents/revisor-comunicacao.md` (+29) e dois arquivos de `plan/`
  (plano da rodada de ajuste 2 e prompt de retomada).

## Perguntas

- Impedimento reportado: fast-forward impossível; merge NÃO executado. Como proceder com a
  divergência (13 commits da bundle x 4 commits locais, sem sobreposição de arquivos)?
  Decisão do humano. Encaminhamentos possíveis: merge não-FF de `602ca19a` em `master-nova`;
  rebase dos 4 commits locais sobre a bundle; outro caminho.

## Verificação das Diretrizes

- Data: 2026-10-25
- Executor: curador-produto
- Modelo: zai-coding-plan/glm-5.3
- Escopo: verificação inicial pós-merge `1a2e861f` das Diretrizes e Regras de Produto
  (Especificação do Produto, Testes por Especialidade, Instruções por Agente, links e
  consistência com o Framework novo). Sem edição de artefatos de especificação.

### Veredito geral

**LACUNAS (nenhuma bloqueante).** Os três artefatos centrais existem e estão referenciados
corretamente entre si; todos os links de arquivo entre `AGENTS.md`, `docs/README.md`,
`docs/testes-por-especialidade.md`, Framework e workflow de escopo resolvem para arquivos
existentes, inclusive os três templates de `default-artifacts/` e os quatro SVGs citados
pelo Framework. Há uma divergência de consistência entre o Framework novo e a Especificação
do Produto local (elemento Registro de Alterações) e três lacunas menores, abaixo.

### Verificações realizadas

- `docs/README.md` (Especificação do Produto): presente, com Definição de Escopo, Elementos
  de Especificação e Regras de Documentação. Todos os destinos citados na tabela existem:
  `docs/specs/regras-negocio.md`, `docs/specs/rnf-gerais.md`, `docs/specs/`,
  `docs/backlog/`, `docs/adr/` (incluindo `diagrama-c4-l1/l2/l3.md`),
  `harness-conf/skills/<skill>/UPSTREAM.md`, `README.md`, framework e os dois workflows.
  Link para `testes-por-especialidade.md` OK.
- `docs/testes-por-especialidade.md`: presente; referenciado pelo `AGENTS.md` (subseção
  Testes por Especialidade, sem reproduzir conteúdo) e pelo `docs/README.md`. Destinos
  citados existem: `testes-produto/backend`, `testes-produto/seguranca`, agregador
  (`testes-produto/__main__.py`) e suíte meta `testes-produto/tests/`.
- `AGENTS.md` (raiz): link para a Especificação do Produto OK; referências a
  `tests/agents/test_workflow_consistency.py`,
  `tests/integration/model/local_model_server.py`, `docs/framework-desenvolvimento-agentico.md`,
  `docs/workflow-definicao-escopo.md` e `scripts/bootstrap_repo/configurar-repo.{sh,ps1}` OK.
- Framework novo: os três links para `harness-conf/agents/default-artifacts/` resolvem
  (doc-readme-template, testes-por-especialidade-template,
  diretrizes-regras-produto-agents-md-template); os quatro SVGs de `docs/svgImage/`
  existem; link para `./workflow-definicao-escopo.md` OK; a skill
  `planning-and-task-breakdown` citada existe em `harness-conf/skills/`.
- Instruções por Agente: cobre eng-software, dba, front, sec, qa, rev e curador-produto,
  idêntica ao template `diretrizes-regras-produto-agents-md-template.md` (aderente ao
  padrão definido para a seção).
- `docs/workflow-definicao-escopo.md` e `docs/workflow-agentico-simples.md`: sem links de
  arquivo externos; diagrama do escopo é Mermaid inline.

### Lacunas

- Elemento **Registro de Alterações** citado pelo Framework novo (seções "Registro de
  alterações", "Arquivo de Planejamento" e 7.3) não está previsto na Especificação do
  Produto local (`docs/README.md` não o traz na tabela nem nas Regras de Documentação);
  o template `doc-readme-template.md` o prevê (destino `docs/changes/`, responsável
  `curador-produto`), mas artefatos default não definem este produto · Decisão humana:
  adotar o elemento neste produto (entrevista do curador para editar tabela e regras da
  Especificação do Produto) ou registrar explicitamente a não adoção; enquanto omisso, a
  finalização autorizada não gera registro histórico · média
- Agentes utilizados pelos workflows sem subseção em Instruções por Agente: `devflow`
  (Framework), `analista` e `revisor-historia` (Workflow de Definição de Escopo, cuja
  premissa é consultar as Instruções por Agente) · Decisão humana: adicionar subseções
  (instrução real ou `SEM INSTRUÇÕES A PEDIDO DO HUMANO`) ou manter cobertura atual
  herdada do template · baixa
- Âncoras internas do Framework provavelmente quebradas em renderizadores que preservam
  acento (GitHub, VS Code): `#governanca`, `#ideacao`, `#construcao` e `#revisao`
  divergem dos títulos reais ("Governança de Produto", "Ideação", "Construção",
  "Revisão") · Corrigir âncoras ou títulos (mudança de conteúdo em workflow exige
  aprovação humana) · baixa
- Framework e agente `devflow` escrevem a pasta de planos como `/plan` (com barra
  absoluta); o caminho real é `plan/` na raiz do repo · Ajustar a redação para `plan/`
  (mudança de conteúdo exige aprovação humana) · baixa
