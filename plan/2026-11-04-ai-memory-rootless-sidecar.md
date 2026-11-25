# Implementation Plan: ai-memory em Docker rootless com proxy sidecar

Status: FINALIZAÇÃO — testes aprovados (4ª execução final: pass, zero findings) e evidência validada pelo curador

## Escopo

Adaptar o provisionamento do serviço ai-memory no bootstrap deste repo para
funcionar em Docker rootless usando um proxy sidecar: um segundo container
conectado à rede isolada do ai-memory e a uma rede com publicação, que publica
a porta no localhost do host e repassa as conexões ao ai-memory. O isolamento
de rede do ai-memory (rede internal, sem saída para internet) deve ser
preservado. Evolução funcional: exige testes automatizados (regra do repo).

Origem: conversa com o humano em 2026-11-04. O humano aprovou explicitamente o
caminho "manter rootless e adaptar o repo com proxy sidecar".

Fora de escopo: migrar para Docker com root; mudar outros componentes do
bootstrap que não o provisionamento do ai-memory.

## Verificação das Diretrizes e Regras de Produto

Executada em 2026-11-04 pelo curador-produto (instância ses_e57a04e9cffearP0OCp29dyx3s,
modelo inherit). Veredito: ADEQUADO. Especificação do Produto (docs/README.md),
Testes por Especialidade (docs/testes-por-especialidade.md) e Instruções por
Agente íntegras; links válidos.

Nota do curador: docs/adr/0008-ai-memory-bootstrap-mcp.md cobre o desenho atual
do ai-memory e deve ser citada ou supersededa neste ciclo quando a decisão de
rede mudar.

## Decisões tomadas (humano)

- D1: Manter Docker rootless na máquina (WSL Ubuntu 24.04, docker 29.9.3,
  driver gvisor-tap-vsock). Não migrar para Docker com root.
- D2: Isolamento de rede do ai-memory é requisito: rede internal, sem saída
  para internet, garantia nativa do Docker, sem firewall manual. O humano
  rejeitou explicitamente a alternativa de rede normal por perder essa
  garantia.
- D3: Proxy sidecar como porta de entrada: segundo container conectado à rede
  isolada e a uma rede com publicação; publica a porta no localhost e repassa
  ao ai-memory. Recomendação oficial dos mantenedores (moby/moby Discussion
  #53256).
- D4: Evolução de código no repo com testes automatizados.

## Contexto técnico essencial (achados empíricos e pesquisa)

- Docker não publica portas de container conectado somente a rede --internal:
  o publicação é feita pela rede do gateway padrão, que rede internal não tem.
  Comportamento esperado e antigo (moby/moby Discussion #53256;
  docker/compose#6534 de 2019), não regressão do Docker 29.
- Em Docker com root no Linux, o host alcança container em rede internal
  direto pelo IP (política bridge-ip do repo, fallback do desenho atual).
- Em Docker rootless com gvisor-tap-vsock (WSL), o host não tem rota para a
  bridge interna: política bridge-ip não tem caminho.
- Segurança relevante: portas publicadas em 127.0.0.1 restritas ao host desde
  o Docker 28 (correção moby#45610). O ai-memory não exige autenticação por
  padrão; publicar só no loopback é a postura atual.
- Barreira adicional do rootless: mapeamento de uid. Processo do container
  rodando com user interno não mapeado falha em locks e no owner check do
  libgit2 (wiki). Mitigação manual aplicada na máquina: container recriado com
  --user 0 (root interno = uid real do usuário; owner check passa; diretório
  de dados volta a 0700 do usuário). O design novo deve tratar isso.

## Estado atual do ambiente (desvios manuais a normalizar)

- Container ai-memory rodando healthy com --user 0 (recriado manualmente;
  comando do bootstrap + --user 0), digest pinado
  5ce8700b2d0a5243370a544c805f86c32d19aaca2251ecae32d66c09d221ef6e.
- Porta 49374 não publicada (rede internal): MCP ai-memory desabilitado no
  opencode.json pelo bootstrap (filtragem).
- Dados em ~/.local/share/ai-memory com dono e permissões 0700 restaurados;
  dois arquivos órfãos de uid reatribuídos ao usuário.
- Docker rootless no WSL; DOCKER em ~/bin (adicionado ao ~/.bashrc).

## Architecture Decisions

Decisões de design da fase PLANEJAMENTO (2026-11-04, eng-software). Todas
respeitam D1-D4 e preservam o comportamento atual no Docker com root.

- **AD-1: Detecção do modo rootless via `docker info`.** O provisionamento
  unifica a checagem de daemon e a detecção de modo em uma única chamada
  `docker info --format '{{json .SecurityOptions}}'`; modo rootless é
  detectado pela presença de `name=rootless`. SecurityOptions ausente,
  `null`, não-lista ou saída inválida é erro acionável (nunca adivinha o
  modo). Nenhuma chamada extra por execução: a contagem de comandos
  observada pelos testes de idempotência não muda.
- **AD-2: Sidecar e `--user 0` somente em rootless.** No Docker com root o
  fluxo permanece exatamente o atual (publicação direta `127.0.0.1:49374`
  com fallback bridge-ip). Uniformizar (sidecar também no root) mudaria
  comportamento aprovado e ficou registrado como alternativa rejeitada na
  ADR nova; exigiria decisão humana prévia.
- **AD-3: Imagem do proxy: `alpine/socat` pinada por digest.** Repasse TCP
  puro (`TCP-LISTEN:49374,fork,reuseaddr TCP:ai-memory:49374`), sem
  inspeção de HTTP, superfície mínima. Segue o padrão do repo: tag +
  digest linux/amd64 + digest do índice OCI fixados no código, teste de
  pins análogo ao do ai-memory. Nginx foi rejeitado: proxy HTTP completo
  é superfície e configuração maiores para uma necessidade de repasse
  TCP. O digest exato é insumo da construção: revisão de segurança
  (agente `sec`) e aprovação humana do pin, como ocorreu com o ai-memory
  em 2026-09-27 (Task 2 contém o gate).
- **AD-4: Segunda rede user-defined não internal, dedicada ao proxy.** Nova
  rede `ai-memory-publish` (bridge, com gateway) para o lado público do
  proxy; exclusividade verificada (somente `ai-memory-proxy`) e ownership
  marcada em `.bootstrap-publish-network-created`, replicando o padrão da
  rede internal. O proxy é criado com `--network ai-memory-publish` +
  `--publish 127.0.0.1:49374:49374` (gateway presente desde o run, a
  publicação ativa imediatamente) e depois conectado à `ai-memory-internal`
  (`docker network connect`), onde alcança o ai-memory por DNS. Conectar o
  proxy à bridge default `docker0` foi rejeitado: sem exclusividade
  verificável e sem ownership para o rollback.
- **AD-5: Lifecycle gerenciado dos dois containers.** O proxy
  (`ai-memory-proxy`) recebe `--restart unless-stopped`, label
  `opencode-config.ai-memory-proxy=managed`, sem volumes, sem
  `--privileged` e o hardening obrigatório do AD-12. Provisionamento
  rootless: (1) redes ensure; (2) validar ai-memory existente ou criar
  com `--user 0`, sem `--publish`, label de política `sidecar` e
  hardening do AD-12; (3) healthcheck do ai-memory; (4) validar proxy
  existente (imagem pinada, publicação só loopback, redes `publish` +
  `internal`, sem mounts, sem privileged, `Entrypoint`/`Cmd` conforme
  SEC-R2, hardening do AD-12) ou criar + conectar; (5) verificar
  Running; (6) resolver endpoint pela publicação do PROXY; (7) probe
  HTTP; (8) hooks e marcadores, como hoje. Container existente
  divergente (ai-memory ou proxy) não é adotado nem destruído: erro
  acionável orientando rollback + reexecução (postura atual preservada).
- **AD-6: `--user 0` no ai-memory somente em rootless.** Em rootless, uid 0
  do container mapeia para o uid real do usuário no host: resolve locks e
  owner check do libgit2 e mantém o diretório de dados com dono/permissão
  do usuário (0700). No root, nada muda (sem `--user`). Aplica-se junto
  com o hardening do AD-12.
- **AD-7: Endpoint em rootless volta a ser a URL canônica.** A resolução
  inspeciona a publicação efetiva do proxy (`127.0.0.1:49374`) e devolve
  `http://127.0.0.1:49374/mcp`. Sem fallback bridge-ip em rootless (não
  existe rota host→bridge); probe falho desabilita o MCP com erro
  acionável. Adapters e hooks não mudam: consumiam a URL canônica ou a de
  bridge do modo root, que continua intacta.
- **AD-8: Validação do estado existente normaliza o desvio manual.** O
  container manual atual (label `bridge-ip`, `--publish` solicitado,
  `--user 0`) não passa na validação rootless nova (exige label `sidecar`,
  sem PortBindings, `Config.User == "0"`): caminho de migração documentado
  é `--rollback-ai-memory` (preserva dados) + reexecução do bootstrap,
  que recria ai-memory, proxy e redes no desenho novo.
- **AD-9: Rollback remove o estado novo.** Passos adicionais: remover
  `ai-memory-proxy` (inspect antes; tolerante à ausência, para não alterar
  a contagem de comandos do modo root) e a rede `ai-memory-publish`
  (somente com marker de ownership). Imagens não são removidas (como hoje).
  Dados preservados.
- **AD-10: ADR-0013 supersede a ADR-0008.** ADR nova
  (`docs/adr/0013-ai-memory-rootless-sidecar.md`) concentra a decisão
  vigente: reafirma pins/marcador/adapters herdados da 0008, registra a
  bifurcação root/rootless, sidecar, `--user 0`, redes, rollback e as
  alternativas rejeitadas; asserções executáveis obrigatórias
  (`Adr0013Fixture.groovy` + registro no `build.gradle`). A ADR-0008
  recebe Status "Superseded por ADR-0013" mantendo texto e asserções (as
  checagens A8-01..03 continuam verdadeiras: pins, marcador e adapters
  permanecem no código). Spec de segurança ganha SEC-22 (proxy sidecar)
  com tabela e fixture. Diagramas C4 regenerados (regra da Especificação
  do Produto ao superseder ADR).
- **AD-11: Testes estendem sem alterar asserções existentes.** O modo root
  permanece o default do `FakeAiMemoryRunner` (não rootless), então as
  funções de teste existentes continuam válidas sem edição; a fixture é
  estendida de forma aditiva para responder `docker info --format
  '{{json .SecurityOptions}}'` com SecurityOptions rootful por padrão,
  simular rootless, segunda rede e proxy. Novos testes cobrem o modo
  rootless; teste novo (não edição) cobre SEC-22 e a fixture da ADR-0013.
- **AD-12: Hardening rootless obrigatório (P-SEC1, decidida pelo humano em
  2026-11-04).** Os DOIS containers do desenho rootless (ai-memory e
  proxy) são criados com `--cap-drop=ALL`, `--security-opt
  no-new-privileges` e `--read-only`. Volumes montados graváveis seguem
  graváveis (o bind `/data` do ai-memory mantém escrita). Exceção mínima
  (ex.: `--tmpfs` para diretório de trabalho do socat) somente se o
  runtime reclamar, validada no Checkpoint Core e registrada no plano.
  A validação de container existente passa a exigir `CapDrop == ["ALL"]`,
  `SecurityOpt` contendo `no-new-privileges` e `ReadonlyRootfs == true`.
  O `--user 65534:65534` do proxy ficou a critério técnico do executor
  dentro do desenho aprovado, com a escolha registrada em Registros de
  trabalho. Escolha registrada (Construção, 2026-11-04, REV-R8): o proxy
  é criado sem `--user` (padrão da imagem, postura aceita na SEC-R1) e a
  validação do proxy existente exige `Config.User` ausente ou vazio.
  No modo root nenhuma flag é aplicada (guardiões intactos);
  restrições são por container e contornáveis com `--cap-add` pontual em
  MCPs futuros, conforme contexto da decisão.

## Task List

Decomposição conforme a skill planning-and-task-breakdown. Verificação por
task: `.venv/bin/pytest -m all` (suíte completa do ambiente corrente,
obrigatória no fim de cada task) mais o alvo específico para iteração.
Conventional Commits em PT-BR; commits atômicos por task.

### Phase 1: Foundation

- [x] **Task 1: Detecção do modo rootless do Docker**
    - **Description:** Unificar `_require_docker_daemon` com a detecção de
      modo: `docker info --format '{{json .SecurityOptions}}'` retorna
      SecurityOptions; rootless quando contém `name=rootless`.
      SecurityOptions ausente, `null`, não-lista ou saída inválida/vazia
      levanta `AiMemoryProvisionError` acionável.
    - **Acceptance criteria:**
        - [x] SecurityOptions com `name=rootless` → modo rootless.
        - [x] SecurityOptions sem `rootless` → modo root (fluxo atual).
        - [x] SecurityOptions ausente, `null`, não-lista, saída inválida
              ou vazia aborta com mensagem acionável, sem provisionar
              nada.
        - [x] Nenhuma chamada Docker adicional por execução (mesma contagem
              de comandos na segunda execução; teste de idempotência
              existente continua verde sem edição).
    - **Verification:** `.venv/bin/pytest tests/bootstrap/test_ai_memory_provision.py`
      (novos + existentes) e suíte completa.
    - **Dependencies:** None
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py` (fixture estendida).
    - **Estimated scope:** S

- [x] **Task 2: Pins da imagem do proxy sidecar (gate humano)**
    - **Description:** Constantes `AI_MEMORY_PROXY_IMAGE_TAG`,
      `AI_MEMORY_PROXY_IMAGE_LINUX_AMD64_SHA256`,
      `AI_MEMORY_PROXY_IMAGE_MANIFEST_SHA256` e `AI_MEMORY_PROXY_IMAGE`
      no padrão do ai-memory, com teste de pins análogo a
      `test_ai_memory_upstream_release_pins_match_reviewed_artifacts`.
      Obtenção do digest corrente de `alpine/socat` (linux/amd64 + índice
      OCI), revisão de segurança do conteúdo da imagem pelo agente `sec` e
      aprovação humana do pin antes de concluir a task.
    - **Acceptance criteria:**
        - [x] Digests fixados no código e testados por teste de pins novo.
        - [x] Relatório do `sec` sobre a imagem arquivado no plano.
        - [x] Pin aprovado pelo humano (registrado em Registros de trabalho).
    - *Progresso (2026-11-05): gate aprovado pelo humano (SEC-R1 APTA,
      7/7 critérios; RV-1..RV-3 baixos); pin liberado; constantes e
      teste de pins em código (84d8d907). Task concluída.*
    - **Verification:** alvo `-k "proxy.*pins or pins.*proxy"`; suíte
      completa.
    - **Dependencies:** None (insumo externo: digest + revisão + aprovação)
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py`.
    - **Estimated scope:** S

### Checkpoint: Foundation
- [ ] Suíte completa verde (`-m all`).
- [ ] Pin do proxy aprovado pelo humano antes de avançar (Task 5 usa a
      imagem).

### Phase 2: Provisionamento rootless

- [x] **Task 3: Rede de publicação do proxy**
    - **Description:** `_ensure_publish_network`: criar `ai-memory-publish`
      (bridge, sem `--internal`) se ausente; se existente, validar
      `Internal == false` e exclusividade (somente `ai-memory-proxy`;
      mesmo padrão de `_require_exclusive_network_containers`). Marker
      `.bootstrap-publish-network-created` no diretório de dados para
      ownership. Permitir `ai-memory-proxy` também na lista de nomes
      aceitos na rede internal (o sidecar passa a residir lá). Rollback
      remove a rede quando o marker existe.
    - **Acceptance criteria:**
        - [x] Criação idempotente; segunda execução não recria.
        - [x] Rede existente sem isolamento `false` → erro acionável.
        - [x] Rede compartilhada com outro container → erro acionável
              (padrão do teste da internal preservado).
        - [x] Marker gravado somente quando o bootstrap criou a rede.
    - *Progresso (2026-11-05): rollback da publish (T3.5) implementado
      na Task 7, conforme dependência declarada (Tasks 3 e 5).*
    - **Verification:** alvo `-k ai_memory`; suíte completa.
    - **Dependencies:** Task 1
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py`.
    - **Estimated scope:** M

- [x] **Task 4: Container ai-memory em rootless (`--user 0`, sem publish)**
    - **Description:** Em rootless, o `docker run` do ai-memory inclui
      `--user 0`, omite `--publish`, usa label de política
      `opencode-config.ai-memory-host-policy=sidecar` e aplica o
      hardening do AD-12 (`--cap-drop=ALL`, `--security-opt
      no-new-privileges`, `--read-only`; o bind `/data` segue gravável).
      Validação de container existente rootless: imagem pinada, sem
      PortBindings, mount único `/data`, rede internal, `Config.User ==
      "0"`, label `sidecar` e hardening do AD-12 (`CapDrop == ["ALL"]`,
      `SecurityOpt` com `no-new-privileges`, `ReadonlyRootfs == true`).
      Modo root inalterado (com publish e label `bridge-ip`, sem flags).
    - **Acceptance criteria:**
        - [x] Run rootless contém `--user 0`, não contém `--publish`,
              aplica label `sidecar` e as três flags de hardening do
              AD-12.
        - [x] Container existente conforme esperado (incluindo hardening)
              é adotado (start se parado), sem recriação.
        - [x] Container existente sem o hardening do AD-12 é rejeitado
              com erro acionável orientando rollback + reexecução; sem
              destruir o container.
        - [x] Container manual atual (label `bridge-ip` + publish
              solicitado) é rejeitado com orientação de rollback +
              reexecução; dados preservados.
        - [x] Run em root permanece byte a byte o atual (teste existente
              de restrição do container continua verde sem edição).
    - **Verification:** alvo `-k ai_memory`; suíte completa.
    - **Dependencies:** Task 1
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py`.
    - **Estimated scope:** M

- [x] **Task 5: Container proxy sidecar**
    - **Description:** `_ensure_proxy` (somente rootless): validar proxy
      existente (imagem pinada, PortBindings exatamente
      `127.0.0.1:49374:49374`, NetworkMode `ai-memory-publish`,
      conectado também à `ai-memory-internal`, sem Mounts, sem
      Privileged, sem `--user` (`Config.User` ausente ou vazio;
      decisão REV-R8), label managed, `Entrypoint`/`Cmd` conforme
      SEC-R2 e hardening do AD-12) ou criar: `docker run --detach --name
      ai-memory-proxy --restart unless-stopped --cap-drop=ALL
      --security-opt no-new-privileges --read-only --publish
      127.0.0.1:49374:49374 --network ai-memory-publish --label
      opencode-config.ai-memory-proxy=managed AI_MEMORY_PROXY_IMAGE
      TCP-LISTEN:49374,fork,reuseaddr TCP:ai-memory:49374` seguido de
      `docker network connect ai-memory-internal ai-memory-proxy`.
      `_ensure_image` reutilizado para o pull. Em rootless, o probe de
      porta ocupada roda antes de criar QUALQUER container, inclusive o
      proxy (cenário ai-memory conforme + proxy ausente + porta ocupada
      aborta antes do `docker run`, com a mensagem acionável atual).
      Verificar Running após criar.
    - **Acceptance criteria:**
        - [x] Proxy criado com publicação apenas em loopback, nas duas
              redes (ordem: publish primeiro, connect depois) e com as
              três flags de hardening do AD-12.
        - [x] Proxy ausente é criado; proxy conforme (incluindo
              hardening e `Entrypoint`/`Cmd`) é reutilizado sem recriar
              (idempotente, sem pull adicional).
        - [x] Proxy divergente (imagem, publish fora do loopback, rede
              errada, mount, privileged, comando alterado, hardening
              ausente) → erro acionável orientando rollback; container
              não é destruído.
        - [x] Em rootless, porta `127.0.0.1:49374` ocupada com proxy
              ausente aborta antes do `docker run` do proxy.
        - [x] Nada disto executa em modo root.
    - **Verification:** alvo `-k ai_memory`; suíte completa.
    - **Dependencies:** Tasks 1, 2, 3
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py`.
    - **Estimated scope:** M

- [x] **Task 6: Endpoint MCP via proxy**
    - **Description:** Em rootless, resolver a URL MCP pela publicação
      efetiva do proxy (inspect do `ai-memory-proxy`: binding único
      `127.0.0.1:49374` → `AI_MEMORY_MCP_URL`; binding ausente ou
      divergente → erro). Probe HTTP existente valida o caminho completo
      host→proxy→ai-memory antes de habilitar MCP. Sem fallback bridge-ip
      em rootless. Modo root mantém resolução e fallback atuais.
    - **Acceptance criteria:**
        - [x] Rootless com proxy publicado → `mcp_url == AI_MEMORY_MCP_URL`;
              hooks recebem `AI_MEMORY_SERVER_URL` sem `/mcp`.
        - [x] Probe inacessível em rootless → MCP desabilitado, marcador
              ausente, mensagem acionável (padrão do teste existente).
        - [x] Allowlist `AI_MEMORY_ALLOWED_HOSTS` inalterada cobre o
              cenário (Host header preservado pelo repasse TCP).
        - [x] Modo root: fallback bridge-ip continua funcionando (testes
              existentes verdes sem edição).
    - **Verification:** alvo `-k ai_memory`; suíte completa.
    - **Dependencies:** Task 5
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py`.
    - **Estimated scope:** M

- [x] **Task 7: Rollback do proxy e das redes**
    - **Description:** Estender `rollback_ai_memory`: inspect
      `ai-memory-proxy`; se existir, stop + rm; remover
      `ai-memory-publish` somente quando o marker de ownership existir
      (tolerante à ausência, preservando a contagem de comandos do modo
      root observada pelos testes atuais). Ordem: proxy antes do
      ai-memory. Demais passos e preservação de dados inalterados.
    - **Acceptance criteria:**
        - [x] Rollback rootless remove proxy e as duas redes (quando
              owned) e preserva o volume.
        - [x] Rollback root (sem proxy, sem marker publish) não altera as
              contagens verificadas pelos testes atuais (stop == 1,
              rm == 1, network rm == 1); o inspect do proxy ausente é
              tolerado sem stop/rm adicionais (teste existente verde sem
              edição).
        - [x] Docker ausente: mensagem orienta reexecução, como hoje.
    - **Verification:** alvo `-k ai_memory`; suíte completa.
    - **Dependencies:** Tasks 3, 5
    - **Files likely touched:** `src/opencode_config/bootstrap/ai_memory.py`,
      `tests/bootstrap/test_ai_memory_provision.py`.
    - **Estimated scope:** S

### Checkpoint: Core
- [x] Suíte completa verde; ruff sem violações.
- [x] Bootstrap executado na máquina (WSL rootless): migração real do
      estado manual (rollback + bootstrap) validada com o humano antes
      das tasks de documentação. *(VALIDADA pelo humano em 2026-11-05;
      evidências em "## Perguntas (adicionais da Construção)", gate do
      Checkpoint Core.)*
- [x] Hardening do AD-12 confirmado nos DOIS containers em máquina real
      (inspect: CapDrop ALL, no-new-privileges, ReadonlyRootfs; `/data`
      gravável). NÃO foi necessária exceção tmpfs para `--read-only`.

### Phase 3: Documentação e especificação

- [x] **Task 8: ADR-0013 supersed a ADR-0008**
    - **Description:** Criar `docs/adr/0013-ai-memory-rootless-sidecar.md`
      (Contexto | Decisão | Consequências | Alternativas consideradas |
      Asserções executáveis) consolidando AD-1..AD-12, referenciando a
      ADR-0008. Criar `src/test/groovy/Adr0013Fixture.groovy` com
      asserções A13-01 (sidecar e redes: run do proxy, publicação só
      loopback, `--user 0`, redes exclusivas, hardening do AD-12),
      A13-02 (resolução do endpoint e rollback) no padrão da
      Adr0008Fixture; registrar na lista `seguranca` do `build.gradle`
      (par da Adr0008Fixture, conforme PA-1/REV-R2). ADR-0008: Status
      "Superseded por ADR-0013" com nota. Teste pytest novo valida
      presença da ADR-0013, fixture e registro (sem editar o teste que
      cobre a 0008).
    - **Acceptance criteria:**
        - [x] ADR-0013 com asserções executáveis; fixture registrada na
              lista `seguranca` e veredito pass. *(Execução Concordion
              da fixture é da fase Testes, como previsto; estrutura e
              ligação spec↔fixture guardadas por pytest.)*
        - [x] ADR-0008 marcada superseded; asserções A8-01..03 continuam
              pass (pins/marcador/adapters permanecem válidos).
        - [x] Artefato autocontido: nenhum identificador interno do plano
              (D1..D4, AD-x, tasks) aparece na ADR. *(Guardado por
              teste; a identificação humana na ADR usa o nome do git:
              vitor medina.)*
    - **Verification:** alvo `-k "adr"`; suíte Concordion da
      especialidade segurança (lista `seguranca`, fase de testes do
      ciclo); suíte completa.
    - **Dependencies:** Tasks 1-7
    - **Files likely touched:** `docs/adr/0013-*.md` (novo),
      `docs/adr/0008-*.md` (status), `src/test/groovy/Adr0013Fixture.groovy`
      (novo), `build.gradle`,
      `tests/bootstrap/test_ai_memory_provision.py` (teste novo).
    - **Estimated scope:** M

- [x] **Task 9: SEC-22 na spec de segurança**
    - **Description:** Nova seção em `docs/specs/Seguranca.md`: SEC-22
      (proxy sidecar rootless) com tabela de valores vindos do código
      (imagem pinada, publicação `127.0.0.1:49374`, redes exclusivas,
      sem volumes/privileged, `--user 0`, hardening do AD-12
      (`--cap-drop=ALL`, `no-new-privileges`, `--read-only`), comando
      socat fixo, sem egress do ai-memory) e método `verificarSec22` na
      `SegurancaFixture.groovy`, incluindo o veredito agregado. Teste
      pytest novo valida a tabela com valores do código (padrão de
      `test_ai_memory_security_spec_tables_use_bootstrap_values`),
      sem editar os testes existentes.
    - **Acceptance criteria:**
        - [x] Tabela SEC-22 presente com veredito pass e valores casados
              com as constantes do código.
        - [x] Veredito agregado da spec inclui SEC-22.
        - [x] Testes pytest de spec existentes permanecem verdes sem
              edição; teste novo cobre SEC-22.
    - **Verification:** alvo `-k "security_spec"`; suíte Concordion
      (suítes de especialidade, na fase de testes); suíte completa.
    - **Dependencies:** Task 8
    - **Files likely touched:** `docs/specs/Seguranca.md`,
      `src/test/groovy/SegurancaFixture.groovy`,
      `tests/bootstrap/test_ai_memory_provision.py` (teste novo).
    - **Estimated scope:** S

- [x] **Task 10: Regenerar diagramas C4**
    - **Description:** Regenerar `docs/adr/diagrama-c4-l1.md`, `l2`, `l3`
      a partir dos ADRs (regra da Especificação do Produto ao superseder
      ADR): incluir o proxy sidecar e as duas redes no L2/L3 conforme o
      gate de julgamento do L3. Artefato gerado, sem edição manual.
    - **Acceptance criteria:**
        - [x] Blocos Mermaid válidos e atualizados com o desenho vigente.
        - [x] L3 aplica o gate de seleção (não lista todo o código).
    - **Verification:** inspeção do diff + testes estruturais existentes
      de docs; suíte completa.
    - **Dependencies:** Task 8
    - **Files likely touched:** `docs/adr/diagrama-c4-l1.md`,
      `docs/adr/diagrama-c4-l2.md`, `docs/adr/diagrama-c4-l3.md`.
    - **Estimated scope:** S

- [x] **Task 11: Revisão da seção de dependências do README**
    - **Description:** Verificar se a seção de dependências do `README.md`
      precisa mencionar a imagem do proxy (pull automático pelo bootstrap;
      nenhuma ação user-space nova esperada). Ajustar somente se houver
      conteúdo de instalação afetado.
    - **Acceptance criteria:**
        - [x] Seção de dependências fiel ao comportamento novo (ou
              confirmação registrada de que nada muda).
    - **Verification:** leitura da seção; suíte completa se houver edição.
    - **Dependencies:** Task 5
    - **Files likely touched:** `README.md` (se aplicável).
    - **Estimated scope:** XS

### Checkpoint: Docs
- [ ] Suíte completa verde; specs Concordion pass nas suítes de
      especialidade (fase de testes do ciclo).
- [ ] Revisão do plano/construção concluída antes dos testes finais.

## Regras de Produto

| Regra | Descrição | Exceções |
|---|---|---|
| Porta MCP | 49374, publicada somente em `127.0.0.1` (direta no root; via proxy no rootless) | Nenhuma |
| Imagem ai-memory | Pin por digest linux/amd64 `5ce8700b...` aprovado em 2026-09-27 | Upgrade exige decisão humana |
| Imagem proxy | `alpine/socat` pinada por digest linux/amd64 + índice OCI; fixar na Task 2 | Idem |
| Rede isolada | `ai-memory-internal`, bridge `--internal`; containers: `ai-memory` e `ai-memory-proxy` | Nenhuma |
| Rede de publicação | `ai-memory-publish`, bridge sem `--internal`, exclusiva do proxy, com marker | Nenhuma |
| Usuário do container | ai-memory com `--user 0` em rootless; proxy sem `--user` (ver AD-12) | Root: sem `--user` |
| Modo de operação | Sidecar e `--user 0` apenas em rootless; root mantém o fluxo atual | Nenhuma |
| Isolamento de egress | ai-memory sem rota de saída (rede internal); sem firewall manual | Nenhuma |
| Segurança do proxy | Sem volumes, sem `--privileged`, publicação só loopback, repasse TCP | Nenhuma |
| Hardening rootless | `--cap-drop=ALL`, `no-new-privileges`, `--read-only` (P-SEC1) | Tmpfs mínima (AD-12) |
| Dados | `~/.local/share/ai-memory` 0700 no POSIX; rollback preserva o volume | Nenhuma |
| Endpoint MCP | `http://127.0.0.1:49374/mcp`; bridge-ip só no root sem publicação | Nenhuma |

## Risks and Mitigations

- **Digest de `alpine/socat` muda upstream ou imagem vulnerável** (supply
  chain): pin por digest, revisão do `sec` e aprovação humana na Task 2;
  upgrade exige decisão explícita.
- **`docker network connect` à rede internal falha após o run do proxy**
  (publicação sem funcional): verificação de Running, resolução da URL
  pelo inspect do proxy e probe HTTP end-to-end; falha desabilita o MCP
  com erro acionável.
- **Proxy órfão ou divergente bloqueia o bootstrap** (usuário sem MCP):
  validação rejeita orientando rollback + reexecução; o proxy é efêmero e
  o rollback o recria.
- **Container manual atual rejeitado pela validação nova** (fricção na
  primeira execução): migração documentada (rollback + bootstrap, dados
  preservados); validação na máquina real no Checkpoint Core.
- **Bifurcação root/rootless duplica código e testes** (manutenção maior):
  runner de teste default root; uniformizar ficou como alternativa
  rejeitada na ADR (exigiria decisão humana).
- **Permissões dos dados divergem sem `--user 0`** (locks/libgit2 falham,
  já observado): `--user 0` obrigatório em rootless e validado em
  container existente (`Config.User == "0"`).
- **Rede `ai-memory-publish` preexistente de mesmo nome** (bootstrap
  aborta): erro acionável instruindo verificação e remoção, padrão atual
  da rede internal.

## Plano de Testes (qa)

Elaborado em 2026-11-04 pelo qa (fase PLANEJAMENTO,
zai-coding-plan/glm-5.3). Fontes: Task List e AD-1..AD-12 deste plano, Regras
de Produto, `docs/testes-por-especialidade.md`, Requisitos de Segurança
(sec, SEC-R1..R10) e suíte existente em
`tests/bootstrap/test_ai_memory_provision.py` (fixture `FakeAiMemoryRunner`).
Princípio norteador (AD-11, tests-as-spec): novos testes entram por adição;
nenhum teste existente é editado; a fixture fake só ganha capacidades.

### Premissas de ambiente

- P-A: suíte local e final no WSL Ubuntu 24.04, executável pytest da `.venv`
  do checkout (`.venv/bin/pytest`); nunca Python global.
- P-B: testes automatizados do provisionamento são unit com runner fake; a
  fixture autouse `prevent_real_docker_processes` proíbe Docker real. Docker
  rootless local (29.9.3) é premissa apenas dos roteiros manuais M1..M5.
- P-C: asserções Concordion exigem JDK e Gradle em user-space (suítes de
  especialidade backend e segurança); pip-audit exige rede (retry interno de
  três tentativas; esgotado = bloqueante).
- P-D: ferramenta ausente em suíte de especialidade vira finding bloqueante
  com instrução de instalação; teste novo não usa `skip`.
- P-E: modo root real do Docker não existe nesta máquina (rootless apenas);
  o comportamento do modo root é garantido por unit tests com fake runner
  (guardiões), não por validação manual real.

### Cenários automatizados por task

Arquivo alvo único: `tests/bootstrap/test_ai_memory_provision.py`, marker
`unit`, mesma fixture estendida de forma aditiva (simulação de rootless,
segunda rede e proxy). "Guardião" = teste atual que deve permanecer verde sem
edição, protegendo a spec do modo root.

**Task 1 — detecção do modo rootless**

- T1.1 (novo): SecurityOptions com `name=rootless` → modo rootless assumido;
  provisionamento segue o desenho sidecar (run do ai-memory sem `--publish`).
- T1.2 (novo): SecurityOptions sem `rootless` → modo root; run com
  `--publish 127.0.0.1:49374:49374` e label `bridge-ip` (fluxo atual).
- T1.3 (novo): SecurityOptions ausente, `null`, não-lista ou saída
  vazia/JSON inválido do `docker info` → `AiMemoryProvisionError`
  acionável; nenhum comando de provisionamento emitido (sem `network
  create`, sem `run`).
- T1.4 (novo + guardião): idempotência — teste atual
  `test_ai_memory_second_run_does_not_download_or_pull_again` verde sem
  edição em root (contagem `+6` preservada); novo análogo em rootless com
  contagem de comandos estável entre execuções.

**Task 2 — pins da imagem do proxy**

- T2.1 (novo): constantes `AI_MEMORY_PROXY_IMAGE_TAG`,
  `AI_MEMORY_PROXY_IMAGE_LINUX_AMD64_SHA256`,
  `AI_MEMORY_PROXY_IMAGE_MANIFEST_SHA256` e `AI_MEMORY_PROXY_IMAGE` casam
  com os digests revisados, análogo a
  `test_ai_memory_upstream_release_pins_match_reviewed_artifacts`.
- Gate documental (não automatizável): revisão da imagem arquivada neste
  plano conforme os critérios mínimos da SEC-R1 (Requisitos de Segurança)
  e aprovação humana do pin em Registros de trabalho (Task 2).

**Task 3 — rede de publicação**

- T3.1 (novo): `ai-memory-publish` ausente é criada (bridge, sem
  `--internal`) com marker `.bootstrap-publish-network-created`; segunda
  execução não emite novo `network create`.
- T3.2 (novo): rede preexistente com `Internal != false` → erro acionável
  antes de provisionar.
- T3.3 (novo): rede compartilhada com outro container → erro acionável
  (padrão do teste da rede internal preservado).
- T3.4 (novo): marker gravado somente quando o bootstrap criou a rede.
- T3.5 (novo): rollback remove `ai-memory-publish` somente com marker.
- T3.6 (novo): rede internal aceita `ai-memory` e `ai-memory-proxy` na
  lista de containers exclusivos (o sidecar passa a residir lá).

**Task 4 — container ai-memory em rootless**

- T4.1 (novo): run rootless contém `--user 0`, não contém `--publish`,
  aplica label `opencode-config.ai-memory-host-policy=sidecar` e as três
  flags de hardening do AD-12 (`--cap-drop=ALL`, `--security-opt
  no-new-privileges`, `--read-only`).
- T4.2 (novo): container existente conforme (imagem pinada, sem
  PortBindings, `Config.User == "0"`, label `sidecar`, rede internal, mount
  único `/data`, `CapDrop == ["ALL"]`, `SecurityOpt` com
  `no-new-privileges`, `ReadonlyRootfs == true`) é adotado; start se
  parado; sem recriação.
- T4.3 (novo): container existente rootless com `Config.User != "0"` ou
  sem o hardening do AD-12 → erro acionável (validação de AD-6/AD-12),
  sem destruir o container.
- T4.4 (novo): container manual atual (label `bridge-ip` com publish
  solicitado) rejeitado com orientação de rollback + reexecução; volume
  preservado (dados intocados).
- T4.5 (guardião): run em root permanece igual —
  `test_ai_memory_provision_downloads_verified_wrapper_and_restricts_container`
  verde sem edição.

**Task 5 — container proxy sidecar**

- T5.1 (novo): proxy ausente é criado com `--publish
  127.0.0.1:49374:49374`, `--network ai-memory-publish`, `--restart
  unless-stopped`, label `managed`, imagem pinada, hardening do AD-12
  (`--cap-drop=ALL`, `--security-opt no-new-privileges`, `--read-only`) e
  comando socat `TCP-LISTEN:49374,fork,reuseaddr TCP:ai-memory:49374`;
  `docker network connect ai-memory-internal ai-memory-proxy` ocorre após o
  run (ordem verificada); sem `--privileged`, sem volumes.
- T5.2 (novo): proxy conforme é reutilizado: sem novo run, sem pull
  adicional (`pull_count` estável), Running verificado; "conforme"
  inclui `Entrypoint`/`Cmd` idênticos ao repasse esperado (SEC-R2), o
  hardening do AD-12 (`CapDrop`, `SecurityOpt`, `ReadonlyRootfs`) e
  `Config.User` ausente ou vazio (proxy sem `--user`, REV-R8).
- T5.3 (novo): proxy divergente (imagem não pinada, publish fora do
  loopback, rede errada, mount, privileged, `--user` aplicado, comando
  alterado com `Entrypoint`/`Cmd` diferente do repasse esperado —
  SEC-R2 — ou hardening ausente) → erro acionável orientando rollback;
  sem stop/rm do container.
- T5.4 (novo): modo root não emite nenhum comando de proxy (nenhum
  argumento `ai-memory-proxy` em `runner.commands`).
- T5.5 (novo): pull do proxy passa por `_ensure_image` com a referência
  pinada (nenhuma referência de tag flutuante).
- T5.6 (novo): rootless com ai-memory conforme, proxy ausente e porta
  `127.0.0.1:49374` ocupada → aborto acionável ANTES do `docker run` do
  proxy (REV-R7); nenhum container criado.

**Task 6 — endpoint MCP via proxy**

- T6.1 (novo): rootless com proxy publicado → `mcp_url ==
  AI_MEMORY_MCP_URL` (`http://127.0.0.1:49374/mcp`); hooks recebem
  `AI_MEMORY_SERVER_URL` sem `/mcp`; marker de URL gravado.
- T6.2 (novo): probe inacessível em rootless → MCP desabilitado, ready
  marker ausente, mensagem acionável; nenhuma URL de bridge sondada (sem
  fallback bridge-ip em rootless).
- T6.3 (novo): binding ausente ou divergente no inspect do proxy → erro
  acionável.
- T6.4 (novo): allowlist `AI_MEMORY_ALLOWED_HOSTS` inalterada (valor casado
  com a constante do script de start; repasse TCP preserva o Host header);
  também casada na tabela SEC-22 (T9.1).
- T6.5 (guardião): modo root mantém resolução e fallback bridge-ip —
  `test_ai_memory_uses_internal_bridge_url_when_docker_does_not_publish_loopback`
  e
  `test_ai_memory_falls_back_to_bridge_when_reported_loopback_is_unreachable`
  verdes sem edição.

**Task 7 — rollback do proxy e das redes**

- T7.1 (novo): rollback rootless remove proxy (stop + rm antes do
  ai-memory), redes publish (com marker) e internal; volume preservado.
- T7.2 (guardião): rollback root não altera as contagens verificadas
  pelos testes atuais —
  `test_ai_memory_rollback_removes_runtime_but_preserves_data` verde sem
  edição (contagens stop == 1, rm == 1, network rm == 1); o inspect do
  proxy ausente é tolerado sem comandos adicionais (REV-R3).
- T7.3 (novo): Docker ausente no rollback → mensagem orienta
  reexecução, como hoje; teste de caracterização novo, incondicional
  (não existe cobertura atual — REV-R6).

**Task 8 — ADR-0013**

- T8.1 (novo, pytest): `docs/adr/0013-*.md` existe com seção "Asserções
  executáveis"; `Adr0013Fixture.groovy` existe e registrada no
  `build.gradle`; ADR-0008 com status superseded.
- T8.2 (novo, pytest): artefato autocontido — nenhum identificador interno
  do plano (D1..D4, AD-x, "Task ") na ADR-0013.
- T8.3 (Concordion): A13-01 e A13-02 `pass` na suíte segurança (lista
  `seguranca` do `build.gradle`, par da Adr0008Fixture — REV-R2).
- T8.4 (guardião): teste atual da ADR-0008/spec de segurança
  (`test_ai_memory_security_spec_and_adr_declare_executable_assertions`)
  verde sem edição (glob `0008-*.md` continua único).

**Task 9 — SEC-22**

- T9.1 (novo, pytest): seção SEC-22 em `docs/specs/Seguranca.md` com tabela
  de valores casados com constantes do código (imagem pinada do proxy, bind
  `127.0.0.1:49374`, redes exclusivas, sem volumes/privileged, `--user 0`,
  hardening do AD-12, comando socat fixo, sem egress do ai-memory),
  veredito `pass`, link `[Executar SEC-22]`, método `verificarSec22` na
  `SegurancaFixture.groovy` e veredito agregado incluindo SEC-22.
- T9.2 (guardião):
  `test_ai_memory_security_spec_tables_use_bootstrap_values` verde sem
  edição (as listas atuais SEC-01..SEC-11 + SEC-21 permanecem intocadas;
  SEC-22 é coberto só pelo teste novo).
- T9.3 (Concordion): SEC-22 `pass` na suíte segurança.

**Task 10 — diagramas C4**: sem teste automatizado novo; verificação por
inspeção do diff (M6) + suíte completa (testes estruturais existentes de
docs, ex. índice de `diagrama-c4-l1.md` em `tests/scaffold/test_mapa_produto.py`).

**Task 11 — README**: sem teste novo; verificação por leitura (M8); suíte
completa se houver edição.

Resumo quantitativo: 30 testes unit novos em pytest (T7.3 incondicional e
T5.6 novo incluídos — REV-R6/R7), 3 asserções Concordion novas (A13-01,
A13-02, SEC-22), 7 guardiões existentes que devem permanecer verdes sem
edição e 8 roteiros manuais (abaixo).

### Distribuição nas suítes de especialidade

- backend (`testes-produto/backend`): suíte pytest `-m all` do ambiente
  corrente (inclui os 30 unit novos), ruff, shellcheck, PSScriptAnalyzer,
  cobertura total ≥ 70% e Concordion backend (BackendFixture + fixtures ADR
  da lista backend). Premissa P-C.
- segurança (`testes-produto/seguranca`): gitleaks, pip-audit (nenhuma
  dependência Python nova prevista neste ciclo), bandit e Concordion
  segurança (SegurancaFixture com SEC-22, Adr0008Fixture A8-01..03 e
  Adr0013Fixture A13-01..02, registrada na lista `seguranca` — REV-R2).
- Agregador `testes-produto`: **sem mudança neste ciclo**. A spec
  `docs/testes-por-especialidade.md` não muda e nenhum script de
  `testes-produto/` é alterado: testes pytest novos entram via `-m all` e
  fixtures novas via Gradle `-PproductSpecialty` (registro no
  `build.gradle`), caminhos que as suítes já executam. Consequência: a
  suíte meta (`testes-produto/tests/`) não roda neste ciclo (ela só roda
  quando os scripts mudam).

### Testes manuais (fase Testes, além das suítes automáticas)

Roteiros na máquina real (WSL rootless). Pré-condição: Construção e Revisão
concluídas; gate humano do pin (Task 2) aprovado.

- M1 Migração real do estado manual: `--rollback-ai-memory` + reexecução do
  bootstrap. Esperado: ai-memory recriado com `--user 0`, label `sidecar`,
  sem publish e com hardening do AD-12 (CapDrop ALL,
  no-new-privileges, ReadonlyRootfs; `/data` gravável); `ai-memory-proxy`
  running com publish `127.0.0.1:49374:49374` nas redes
  `ai-memory-publish` + `ai-memory-internal`, também com hardening do
  AD-12; redes exclusivas; dados de `~/.local/share/ai-memory`
  preservados com dono/permissão 0700 do usuário.
- M2 End-to-end do MCP: probe HTTP `GET http://127.0.0.1:49374/mcp`
  (resposta 405 aceita como vivo, padrão do probe atual); MCP habilitado no
  `opencode.json` com a URL canônica; wrapper `ai-memory` funcional.
- M3 Verificações de segurança em máquina real: pertencem ao roteiro
  manual de segurança do agente `sec` (Requisitos de Segurança, seção
  "Roteiro manual de segurança", itens 2 e 3: egress ausente, listener
  só no loopback, container na bridge default sem acesso, listener
  residual pós-rollback). O qa não as duplica; a verificação automática
  de segurança entra via suíte `testes-produto/seguranca`.
- M4 Idempotência real: segunda execução do bootstrap não recria containers
  nem redes (`docker ps` / `docker network ls` estáveis; sem pull).
- M5 Rollback real rootless (funcional): remove proxy e redes owned,
  preserva dados, não deixa serviço publicado (a checagem formal de
  listener residual é do roteiro do `sec`); reexecutar o bootstrap em
  seguida para deixar o ambiente provisionado (estado final funcional).
- M6 Inspeção dos diagramas C4 (Task 10): blocos Mermaid renderizam; L2/L3
  com proxy e duas redes; L3 respeita o gate de seleção.
- M7 Checklist documental: revisão da imagem `alpine/socat` arquivada
  neste plano conforme critérios SEC-R1 e aprovação humana do pin
  registrada (gate Task 2).
- M8 README (Task 11): seção de dependências fiel ao comportamento novo (ou
  registro de que nada muda).

### Critérios de aceite da execução final (conjunto acumulado do ciclo)

- CA-1 Suíte local completa verde no ambiente corrente:
  `.venv/bin/pytest -m all` sem falhas; apenas skips de plataforma
  declarados (`requires_posix`/`requires_windows`); nenhum `skip` novo.
- CA-2 Os 30 unit novos presentes e verdes; os 7 guardiões verdes sem
  edição (diff das FUNÇÕES DE TESTE existentes vazio; a extensão da
  `FakeAiMemoryRunner` é aditiva — ela passa a responder `docker info
  --format '{{json .SecurityOptions}}'` com SecurityOptions rootful por
  padrão e a simular rootless/proxy — AD-11/tests-as-spec, REV-R4).
- CA-3 Suíte backend sem violações de ruff, shellcheck e PSScriptAnalyzer;
  cobertura total ≥ 70%.
- CA-4 Concordion backend `pass` (BackendFixture + fixtures ADR da lista
  backend; a Adr0013Fixture NÃO pertence a esta lista — REV-R2).
- CA-5 Suíte segurança: gitleaks sem segredos; pip-audit e bandit sem
  achados high/critical; Concordion segurança `pass` com SEC-22 `pass`,
  veredito agregado `pass`, Adr0008Fixture A8-01..03 `pass` e
  Adr0013Fixture A13-01..02 `pass` (lista `seguranca` — REV-R2).
- CA-6 Agregador `testes-produto`: exit 0, `status: pass`, nenhum finding
  bloqueante; scripts das suítes e da spec de especialidade sem mudança no
  ciclo.
- CA-7 Roteiros manuais M1..M6 executados com resultado conforme esperado;
  M7 e M8 completos; evidências registradas em
  `## Evidências de Testes — Testes` deste plano.
- CA-8 Estado final da máquina: provisionado e funcional (MCP ai-memory
  ativo via proxy; dados preservados).

### Pontos de atenção para a Construção

(Sem mudança de premissa, escopo, comportamento ou risco deste plano.)

- PA-1 (RESOLVIDO em 2026-11-04, REV-R2): especialidade da
  `Adr0013Fixture` definida como `seguranca` no `build.gradle`
  (`specialtyFixtures`), par da `Adr0008Fixture`, conforme a Especificação
  do Produto (spec executável na suíte da sua especialidade). Task 8,
  T8.3, CA-4, CA-5 e "Distribuição nas suítes" alinhados.
- PA-2 Modo root real: sem Docker com root nesta máquina (premissa P-E); a
  garantia do modo root fica nos guardiões unit com fake runner. Validação
  manual real em máquina com Docker root fica fora deste ciclo.
- PA-3 (atualizado, P-SEC1 DECIDIDA — REV-R1): o hardening rootless é
  requisito obrigatório, não condicional. As três flags (`--cap-drop=ALL`,
  `--security-opt no-new-privileges`, `--read-only`) estão consolidadas no
  AD-12 e incorporadas às Tasks 4/5, aos cenários T4.1..T4.3/T5.1..T5.3,
  à tabela SEC-22, ao roteiro M1 e ao Checkpoint Core (exceção tmpfs
  mínima somente se o runtime reclamar, com registro). Guardiões do modo
  root não são afetados (flags somente em rootless).

## Open Questions

- Digests de `alpine/socat` (linux/amd64 e índice OCI): a obter, revisar
  (`sec`) e aprovar (humano) na Task 2. Gate bloqueante da Phase 2; não
  bloqueia o planejamento.
- Uniformizar sidecar também no modo root (remover a bifurcação e o
  fallback bridge-ip): fora deste ciclo por restrição explícita (mudaria
  comportamento aprovado no root); registrado como alternativa rejeitada
  na ADR-0013. Reabrir exige decisão humana.

## Perguntas (adicionais da Construção)

- **NOTA de escopo para validação humana (eng-software, 2026-11-07):**
  além dos DOIS desalinhos aprovados (vitor medina), a validação local
  descobriu um TERCEIRO desalinho da mesma família na
  SegurancaFixture: SEC-06 exigia a substring
  `docker, "pull", AI_MEMORY_IMAGE`, que deixou de existir quando o
  pull foi parametrizado em `_ensure_image` na Task 5 (ponto de uso
  passa a ser `docker, "pull", reference`, com a chamada mantendo a
  constante AI_MEMORY_IMAGE). Sem a correção, a 3ª execução falharia
  de novo no agregador. Foi corrigida pelo MESMO princípio aprovado
  (referência no ponto de uso; o valor da spec continua garantido pela
  tabela SEC-06 e pela constante AI_MEMORY_IMAGE do código), no commit
  ed8ba5a6. Reverter é uma edição de uma linha, se o humano discordar.
  **DECIDIDA pelo humano (vitor medina) em 2026-11-07: correção
  MANTIDA; 3ª execução final liberada.**

- **PERGUNTA (eng-software, 2026-11-05) — 12 testes de spec dependem da
  porta 49374 livre no host, o que deixa de valer pós-adoção. — DECIDIDA
  pelo humano (vitor medina) em 2026-11-05: OPÇÃO 1 aprovada.** Edição
  dos 12 testes com `port_is_in_use=lambda *_args, **_kwargs: False`
  injetado; testes de porta ocupada mantêm probes próprios. Fundamento
  registrado: a suíte testa o provisionador (código deste repo) com o
  ai-memory simulado; a checagem de porta nesses 12 era vazamento de
  isolamento (probe real contra a instalação produtiva da máquina).
  Aplicada em 2026-11-06. Os testes
  `test_ai_memory_rootless_creates_publish_network_with_marker`,
  `..._publish_network_marker_requires_bootstrap_creation`,
  `..._rootless_adopts_compliant_existing_container`,
  `..._refuses_rootless_container_without_required_hardening` (8 casos
  parametrizados) e `..._refuses_legacy_manual_container_in_rootless_mode`
  chamam `provision_ai_memory` sem injetar `port_is_in_use`; o default
  faz probe REAL de socket em `127.0.0.1:49374`. Com o produto em pé na
  própria máquina (estado normal pós-migração: ai-memory healthy +
  ai-memory-proxy publicando a porta), o probe aborta com "porta já está
  ocupada" antes do comportamento que cada teste valida, e os 12 falham.
  Antes da migração a porta estava livre no host e os testes passavam.
  É conflito de isolamento de teste, não regressão de código (nenhuma
  mudança produtivo nesta fase os afeta; confirmado por execução com o
  sidecar de pé). Opções:
  1. (recomendada) Injetar `port_is_in_use=lambda *_args, **_kwargs:
     False` nesses 12 testes; testes que validam porta ocupada
     (`..._occupied_port_aborts_before_proxy_creation`,
     `..._occupied_loopback_port_aborts_before_container_creation`)
     mantêm seus probes próprios. É edição de 12 testes de spec com
     comportamento preservado (tests-as-spec regra 5: exige aprovação
     humana).
  2. Parar o sidecar antes de rodar a suíte (runbook de execução):
     sem edição de teste, mas a suíte deixa de passar no estado real de
     operação e a execução final da fase Testes dependeria desse passo.
  3. Mudar o fluxo produtivo (probe só quando for criar containers):
     contradiz o probe antecipado aprovado (REV-R7); não recomendada.
  A suíte completa das tasks seguintes (e a execução final) fica
  distorcida até a decisão. Progresso da Task 8 commitado antes.

- **Instrução adicional do humano (2026-11-05, decisão na conversa,
  repassada pelo orquestrador): identificação do humano nos artefatos.**
  Onde um registro em artefato de produção desta fase (ADR nova, entrada
  de segurança e afins) citar decisão ou aprovação humana, identificar
  o humano pelo nome do git deste checkout (`git config user.name`).
  Sem nome configurado, manter "humano" e registrar a ausência da
  identificação; nunca inventar identificação. Nome configurado neste
  checkout: `vitor medina`.

- **GATE do Checkpoint Core (eng-software, 2026-11-05) — VALIDADO pelo
  humano em 2026-11-05: migração aceita; Tasks 8-11 liberadas.**
  Verificação independente do devflow confirmou par de containers de pé
  (ai-memory healthy + proxy), endpoint respondendo (HTTP 405 no GET,
  esperado) e bloco MCP declarado no opencode.json. A migração foi
  executada na máquina (WSL Ubuntu 24.04, Docker rootless 29.9.3) em
  2026-11-05 e terminou saudável. Evidências:
  - Rollback: container manual (`--user 0` do diagnóstico) parado e
    removido; redes `ai-memory-internal` removida; segunda execução
    idempotente (inspect do proxy e do container ausentes, tolerados
    sem comandos adicionais, REV-R3); "Dados preservados em
    /home/vitor/.local/share/ai-memory"; db intacto (memory.sqlite +
    shm + wal).
  - Bootstrap reexecutado (`configurar-repo.sh --yes`): MCP ai-memory
    declarado no opencode.json e no copilot mcp-config.json; dados
    preservados.
  - Hardening AD-12 nos DOIS containers (inspect real):
    - `ai-memory`: User=0, CapDrop=["ALL"],
      SecurityOpt=["no-new-privileges"], ReadonlyRootfs=true,
      NetworkMode=ai-memory-internal sem bindings, labels managed +
      host-policy sidecar.
    - `ai-memory-proxy`: imagem
      `alpine/socat@sha256:f99efbac...eeba` (pin do gate), User vazio
      (padrão da imagem, REV-R8), CapDrop=["ALL"],
      SecurityOpt=["no-new-privileges"], ReadonlyRootfs=true, binding
      único 127.0.0.1:49374, Cmd socat esperado.
  - `/data` gravável com rootfs read-only (bind RW): teste executado
    dentro do container (touch/rm) OK; NÃO foi necessária exceção tmpfs.
  - Repasse host→proxy→ai-memory: GET http://127.0.0.1:49374/mcp →
    HTTP 405 (resposta do servidor MCP; caminho completo funcional).
  - Markers: `.bootstrap-publish-network-created` e
    `.bootstrap-provisioned` em ~/.local/share/ai-memory;
    `.bootstrap-mcp-url` em ~/.local/state/ai-memory com
    `http://127.0.0.1:49374/mcp`.
  - Containers `Up` e `ai-memory` healthy após ~1 minuto da criação.

- **GATE da Task 2 (eng-software, 2026-11-04) — APROVADO pelo humano em
  2026-11-05: gate destravado.** Digests correntes de
  `alpine/socat:latest` obtidos da API oficial do Docker Hub em
  2026-11-04 (nenhum pull, nenhum uso; manifest linux/amd64 revalidado
  por digest):
  - Índice OCI:
    `sha256:466c8a0383e16463fabdb7df01008292fb78d07da60224a46cb5d3142ce122ed`
  - Manifest linux/amd64:
    `sha256:f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba`
  - Origem: Docker Hub `alpine/socat`, build da organização
    `alpine-docker` (repositório GitHub
    `alpine-docker/multi-arch-libs`, pasta `socat`), imagem criada em
    2026-10-31, duas camadas (minirootfs alpine 3.24.3 x86_64 com
    3.853.109 bytes + camada do pacote socat com 549.270 bytes), config
    com `Entrypoint ["socat"]`, sem `Cmd`, sem `User` (root interno),
    sem `ExposedPorts`, sem `Healthcheck`, sem labels.
  - Dockerfile upstream conferido na data (`FROM alpine:latest`;
    `RUN apk --upgrade --no-cache add socat`;
    `ENTRYPOINT ["socat"]`), coerente com o history da imagem.
  - Revisão exigida do `sec` antes da aprovação (roteiro SEC-R1):
    (1) pull do digest linux/amd64 para inspeção local;
    (2) versões de alpine (3.24.3) e socat dentro da imagem pinada
    (`docker run --rm <pin> socat -h` ou equivalente) e checagem de
    CVEs dessas versões na data;
    (3) inventário de camadas (`docker history`);
    (4) ausência de binários SUID/SGID no filesystem da imagem;
    (5) root interno confirmado e aceito (proxy sem volumes);
    (6) ausência de `EXPOSE`/`HEALTHCHECK` (já confirmada na config
    pela coleta, reconfirmar no pull);
    (7) constatação registrada de que a tag `latest` é reconstruída
    semanalmente (o pin por digest neutraliza a flutuação).
  - Fluxo pós-gate: relatório do `sec` arquivado neste plano → humano
    aprova o pin (registro em Registros de trabalho) → constantes
    `AI_MEMORY_PROXY_IMAGE_*` entram no código com o teste de pins
    (T2.1) e a Task 2 fecha. Nada do proxy entra no código antes disso.
  - **Update (sec, 2026-11-05):** revisão SEC-R1 executada e arquivada
    em "## Requisitos de Segurança (sec)" (subseção "Revisão SEC-R1").
    Veredito: APTA; pin recomendado linux/amd64 `f99efbac...` + índice
    OCI `466c8a03...`, ambos validados localmente (pull + manifest
    inspect). Gate permanece aberto até a aprovação humana do pin.
  - **Update (eng-software, 2026-11-05):** gate APROVADO pelo humano na
    data; pin liberado (linux/amd64 `f99efbac...` como referência de
    uso + índice OCI `466c8a03...` como proveniência, digests completos
    na subseção "Revisão SEC-R1"). Constantes `AI_MEMORY_PROXY_IMAGE_*`
    e teste de pins (T2.1) entram no código, fechando a Task 2.

## Requisitos de Segurança (sec)

Análise do desenho na fase PLANEJAMENTO (2026-11-04, agente `sec`,
zai-coding-plan/glm-5.3, skill `security-and-hardening`). Formato:
achado · ação · severidade (Baixa/Média/Bloqueante). Nenhum achado
high/critical novo além do gate já previsto na Task 2.

### Achados

- **SEC-R1 — Supply chain da imagem `alpine/socat` (gate da Task 2).**
  Imagem comunitária (organização `alpine-docker`, não docker-library),
  construída semanalmente por CI a partir de `alpine` latest: a tag
  `latest` é reconstruída por mudanças do socat E da base. Dockerfile
  upstream: `FROM alpine; RUN apk --no-cache add socat; ENTRYPOINT
  ["socat"]` — sem `USER` (processo roda como root interno) e sem
  `HEALTHCHECK`. O pin duplo por digest (AD-3) neutraliza a flutuação;
  a revisão obrigatória precisa de critérios mínimos definidos.
  - Ação: na Task 2, arquivar no plano a revisão com: Dockerfile de
    build verificado (repositório `alpine-docker/multi-arch-libs`,
    pasta `socat`), versões de alpine e socat da imagem pinada,
    inventário de camadas (`docker history`), confirmação de ausência
    de binários SUID/SGID, root interno confirmado e aceito (proxy sem
    volumes), ausência de `EXPOSE`/`HEALTHCHECK` e checagem de CVEs das
    versões na data. Upgrade exige decisão humana, como no ai-memory.
  - Severidade: **Bloqueante** (sem revisão arquivada + aprovação
    humana, a imagem não entra no código; é o gate já previsto).

- **SEC-R2 — Validação do proxy existente não confere o comando.**
  AD-5/Task 5 validam imagem pinada, publicação, redes, mounts,
  privileged e label, mas não comparam `Config.Entrypoint`/`Config.Cmd`
  com o repasse esperado (`TCP-LISTEN:49374,fork,reuseaddr
  TCP:ai-memory:49374`): um container com a mesma imagem e comando
  alterado (outro destino, `EXEC` de shell, captura de payload) seria
  adotado silenciosamente.
  - Ação: estender a validação do proxy em rootless para exigir
    `Entrypoint`/`Cmd` idênticos aos do desenho; teste novo cobre a
    rejeição de proxy divergente.
  - Severidade: **Média**.

- **SEC-R3 — Egress da rede `ai-memory-publish` é risco residual.**
  A rede de publicação precisa de gateway (publicação não funciona em
  rede `--internal`), logo o proxy tem rota de saída. O socat do
  desenho não inicia conexões externas (só DNS do Docker e conexão ao
  ai-memory); o abuso exige compromisso prévio do processo (repasse TCP
  puro, sem parsing de protocolo).
  - Ação: registrar na ADR-0013 e na tabela SEC-22 o egress da publish
    como risco residual topológico; mitigação existente: imagem pinada
    + comando fixo + validação SEC-R2; hardening aprovado na P-SEC1
    (AD-12) reduz o dano de um processo comprometido (sem capabilities,
    sem escalonamento, filesystem imutável). [Atualizado na propagação
    da P-SEC1 decidida.]
  - Severidade: **Baixa**.

- **SEC-R4 — Publicação restrita ao loopback confirmada.** O desenho
  publica `127.0.0.1:49374` somente no proxy e proíbe publicação no
  ai-memory (Task 4: sem PortBindings; Task 6: binding único loopback).
  Docker 28+ restringe binds loopback ao host (moby#45610); em rootless
  o listener nasce no netns do usuário e só processos do mesmo usuário
  acessam.
  - Ação: manter as exigências como estão; o roteiro manual confere o
    listener na máquina real; valores entram na tabela SEC-22.
  - Severidade: **Baixa** (confirmação do desenho).

- **SEC-R5 — Acesso por outros containers locais é topológico.**
  Container conectado à `ai-memory-internal` alcança o serviço direto;
  conectado à `ai-memory-publish` alcança via proxy; ambos sem
  autenticação. Docker isola bridges distintas entre si por padrão
  (default bridge não alcança redes user-defined); a exposição depende
  de alguém conectar terceiro a essas redes.
  - Ação: manter a exclusividade verificada nas duas redes a cada
    execução (internal: `ai-memory` + `ai-memory-proxy`; publish:
    somente `ai-memory-proxy`); SEC-22 documenta que a proteção contra
    containers locais é topológica, não criptográfica.
  - Severidade: **Baixa**.

- **SEC-R6 — ALLOWED_HOSTS segue suficiente e não é autenticação.**
  O repasse TCP preserva o Host header (cliente no host envia
  `127.0.0.1:49374`; a allowlist contém `127.0.0.1`). No desenho novo o
  ai-memory fica só na internal: `hostname -i` devolve um único IP, que
  entra na allowlist do start script. A allowlist continua sendo
  validação de Host header, forjável por quem já está na rede.
  - Ação: manter a allowlist inalterada (Task 6 correto); não incluir o
    nome `ai-memory` na allowlist; documentar em SEC-22 que o controle
    real é a topologia de rede.
  - Severidade: **Baixa**.

- **SEC-R7 — Ausência de autenticação: postura mantida.** O ai-memory
  não exige autenticação; no novo desenho o consumidor continua sendo
  apenas o mesmo usuário do host (loopback + netns rootless + redes
  exclusivas). O sidecar não amplia a superfície além do modo root
  atual; autenticação exigiria mudança upstream (fora de escopo).
  - Ação: manter a postura aceita da ADR-0008; a ADR-0013 registra o
    risco aceito e o gatilho de reabertura (serviço compartilhado ou
    multiusuário).
  - Severidade: **Baixa** (aceitação registrada).

- **SEC-R8 — `--user 0` no ai-memory rootless é trade-off consciente.**
  Em rootless, arquivos do host do usuário aparecem como root dentro do
  namespace do daemon: uid 0 interno é a única forma de o processo ser
  dono dos dados do bind mount sem root no host. Alternativas:
  chown para uid do range subuid é inviável em user-space (usuário sem
  CAP_CHOWN); named volume mudaria o layout de dados aprovado e a
  story de backup/rollback. Dentro do namespace o processo tem caps de
  root confinadas ao container; sem egress, sem código não pinado e
  com dados 0700.
  - Ação: manter AD-6 com validação `Config.User == "0"` (previsto na
    Task 4); a ADR-0013 documenta o trade-off e as alternativas
    rejeitadas; hardening da P-SEC1 aplicado conforme AD-12.
    [Atualizado na propagação da P-SEC1 decidida.]
  - Severidade: **Média** (trade-off a documentar; sem correção
    obrigatória).

- **SEC-R9 — Normalização do estado manual e rollback seguros.** A
  migração (rollback + reexecução, AD-8/AD-9) preserva dados e remove o
  proxy antes do serviço. O container manual atual não tem publicação
  efetiva (rede internal em rootless não publica): não há janela de
  exposição na migração. O rollback novo remove a publish somente com
  marker de ownership.
  - Ação: incluir no Checkpoint Core a verificação pós-migração (ver
    roteiro manual abaixo): listener só em `127.0.0.1:49374`, proxy sem
    mounts/privileged e com comando conforme, egress do ai-memory
    ausente, dados 0700 do usuário, exclusividade das redes e ausência
    de listener residual pós-rollback.
  - Severidade: **Baixa**.

- **SEC-R10 — Divisão da suíte de segurança neste ciclo.** Ganham
  verificação automática nova: teste de pins do proxy (Task 2), testes
  do provisionamento rootless incluíndo SEC-R2 (Tasks 3-7), tabela
  SEC-22 na spec Concordion casada com as constantes do código (Task 9)
  e fixtures A13-01/02 (Task 8). gitleaks/pip-audit/bandit não cobrem
  imagem Docker e seguem sem mudança. Roteiro manual fica com a revisão
  da imagem (SEC-R1) e as verificações de máquina real (SEC-R9).
  - Ação: tabela SEC-22 mínima: imagem do proxy com os dois digests,
    publicação exclusivamente `127.0.0.1:49374`, redes exclusivas, sem
    volumes/privileged, `--user 0` rootless no ai-memory, comando socat
    fixo, hardening do AD-12 (`--cap-drop=ALL`, `no-new-privileges`,
    `--read-only` nos dois containers), egress do ai-memory ausente.
  - Severidade: **Baixa** (registro da divisão; tasks já previstas).

### Revisão SEC-R1 — imagem `alpine/socat` (CONSTRUÇÃO, 2026-11-05)

Executada pelo `sec` (zai-coding-plan/glm-5.3, skill
`security-and-hardening`) sobre os digests coletados pelo eng-software.
Inspeção local por pull; a imagem nunca rodou como serviço (container de
inspeção criado sem start e removido; temporários apagados).

**Veredito: APTA** ao uso como proxy do ciclo, condicionada à aprovação
humana do pin (gate da Task 2). Nenhum achado bloqueante ou médio.

Resultado por critério do roteiro:

1. Pull e validação de digests: pulls bem-sucedidos pelas duas
   referências; `docker manifest inspect` do índice OCI
   `466c8a03...` confirma linux/amd64 = `f99efbac...` (entre 6
   plataformas); manifest linux/amd64 com config `4d7c2416...` e
   2 camadas (3.853.109 + 549.270 bytes), iguais ao material do gate.
   Criada em 2026-10-31T03:05:01Z.
2. Versões e CVEs (checagem manual; ver RV-2): alpine-release
   3.24.3-r0; socat 1.8.1.3-r0; busybox 1.37.0-r31; musl 1.2.6-r3;
   libssl3/libcrypto3 3.5.9-r0; zlib 1.3.2-r1;
   ca-certificates-bundle 20261020-r0; apk-tools 3.0.8-r0. socat
   1.8.1.3 não é afetado por CVE-2026-56123 (SOCKS5 heap overflow, fix
   em 1.8.1.2) nem por CVE-2024-54661 (fix em 1.8.0.2). Base 3.24.3 é o
   point release de segurança de 2026-10-21 (fixes musl
   CVE-2026-107891, OpenSSL 3.5.9-r0 do advisory 2026-09-29, zlib
   CVE-2026-85091, ca-certificates eMudhra); o build de 2026-10-31 com
   `apk --upgrade` instalou exatamente essas versões corrigidas. Sem
   PHP na imagem (o RCE crítico do point release não se aplica).
3. Camadas: `docker history` com 4 passos (ADD minirootfs 3.24.3
   x86_64; CMD sh da base; RUN apk --upgrade --no-cache add socat;
   ENTRYPOINT ["socat"]), coerente com o Dockerfile upstream conferido
   no gate.
4. SUID/SGID: ausentes (varredura de permissões no filesystem exportado
   via docker create sem start + docker export; 584 arquivos).
5. Root interno: `Config.User` vazio confirmado no pull. Aceito: o
   desenho aprovado (AD-12; resolução do REV-R8) roda o proxy sem
   `--user` com cap-drop/no-new-privileges e o ai-memory rootless com
   `--user 0` (mapeado ao uid real do usuário).
6. `EXPOSE`/`HEALTHCHECK`: ausentes (reconfirmados no pull:
   `ExposedPorts`, `Healthcheck`, `Labels` e `Cmd` nulos; `Env` só o
   `PATH` padrão).
7. Tag `latest` flutuante: constatado (build semanal por CI, imagem
   "updated 5 days ago"); o pin duplo por digest neutraliza.

Achados da revisão (achado · ação · severidade):

- **RV-1 — Applets busybox de rede no filesystem (`nc`, `wget`,
  `traceroute`, `nslookup`).** Uso indevido exige compromisso prévio do
  processo e escape do comando fixo; superfície residual já tratada por
  SEC-R2 (validação de Entrypoint/Cmd), SEC-R3 (egress residual) e
  AD-12 (cap-drop/no-new-privileges).
  - Ação: nenhuma ação nova. Severidade: **Baixa**.
- **RV-2 — Sem scanner de vulnerabilidade local (trivy/grype/skopeo
  ausentes na máquina).** CVE check feito por fontes oficiais na data
  (socat CHANGES + security advisory 10 + NVD; post de release do
  Alpine 3.24.3; Tenable para musl). A suíte automática de segurança do
  repo (gitleaks/pip-audit/bandit) não cobre imagens Docker.
  - Ação: registrar a limitação; em upgrades futuros do pin, usar
    scanner se disponível, mantendo a checagem manual como fallback.
    Severidade: **Baixa**.
- **RV-3 — Estado do cache local após a inspeção.** A imagem permanece
  no Docker local referenciada pelos dois digests (sem tag); container
  de inspeção removido; temporários de /tmp apagados.
  - Ação: nenhuma (o bootstrap usará o mesmo digest). Severidade:
    **Baixa** (registro de estado).

**Pin recomendado** (padrão do repo, análogo ao ai-memory):

- Referência de uso (`AI_MEMORY_PROXY_IMAGE`):
  `alpine/socat:latest@sha256:f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba`
  (manifest linux/amd64).
- Constante de índice OCI (proveniência):
  `sha256:466c8a0383e16463fabdb7df01008292fb78d07da60224a46cb5d3142ce122ed`.

Ambos validados localmente em 2026-11-05; a relação
índice→linux/amd64 verificada por manifest inspect.

### Roteiro manual de segurança (execução futura; não desta fase)

1. Task 2 (Construção): revisão da imagem pinada pelos critérios da
   SEC-R1, arquivamento no plano e aprovação humana do pin.
2. Checkpoint Core (máquina real, pós-migração): listener apenas em
   `127.0.0.1:49374` (sem outros bindings); inspect dos DOIS containers
   sem mounts indevidos, sem privileged, `CapDrop == ["ALL"]`,
   `SecurityOpt` com `no-new-privileges`, `ReadonlyRootfs == true`
   (hardening do AD-12), `Entrypoint`/`Cmd` do proxy conforme;
   tentativa de conexão externa dentro do ai-memory falha (egress
   ausente); dados 0700 com dono do usuário; exclusividade das
   duas redes.
3. Fase de testes: container na bridge default não alcança o serviço;
   rollback não deixa listener residual e preserva os dados.

### Impacto nas tasks

[Atualizado na propagação da P-SEC1 decidida — REV-R1.]

- Task 2: critérios mínimos da revisão definidos (SEC-R1); gate
  inalterado.
- Task 5: validar `Entrypoint`/`Cmd` do proxy (SEC-R2); aplicar as três
  flags de hardening aprovadas (P-SEC1/AD-12) no run e na validação do
  proxy e do ai-memory.
- Task 8 (ADR-0013): documentar trade-off `--user 0` e alternativas
  (SEC-R8), egress da publish (SEC-R3), autenticação ausente como risco
  aceito (SEC-R7) e o hardening rootless obrigatório (AD-12).
- Task 9 (SEC-22): valores mínimos da tabela (SEC-R10, SEC-R2,
  SEC-R4..R6), incluindo o hardening do AD-12.
- Checkpoint Core: itens de verificação pós-migração (SEC-R9) e
  confirmação do hardening em máquina real, com exceção tmpfs mínima
  somente se o runtime reclamar (P-SEC1).

## Mapa de modelos por fase (acordado com o humano em 2026-11-04)

- Planejamento (todas as instâncias da fase): glm-5.3 (zai-coding-plan/glm-5.3)
- Execução (Construção): glm-5.3 flash (zai-coding-plan/glm-5.3-flash)
- Testes: glm-5.3 flash (zai-coding-plan/glm-5.3-flash)
- Revisão (Revisão do Plano e Revisão da Construção): glm-5.3 (zai-coding-plan/glm-5.3)

## Perguntas

- **P-SEC1 (sec, 2026-11-04) — DECIDIDA pelo humano em 2026-11-04: aplicar.**
  Aplicar as três restrições de hardening aos DOIS containers do desenho
  rootless (proxy e ai-memory): `--cap-drop=ALL`, `--security-opt
  no-new-privileges` e `--read-only` (volumes montados graváveis seguem
  graváveis; abrir exceção mínima, ex.: tmpfs, se o runtime reclamar no
  Checkpoint Core). Opcional `--user 65534:65534` do proxy fica a critério
  técnico do executor dentro do desenho aprovado. Contexto da decisão: o
  humano pediu detalhamento de capabilities e avaliou impacto em MCPs
  futuros; restrições são por container, contornáveis com `--cap-add`
  pontual.

## Revisão do Plano (rev)

Revisão integrativa da fase REVISÃO DO PLANO (2026-11-04, agente `rev`,
zai-coding-plan/glm-5.3, skill `code-review-and-quality`). Fontes: este
plano; insumos originais do humano (D1-D4 e P-SEC1 decidida);
`docs/README.md`; `docs/testes-por-especialidade.md`;
`docs/adr/0008-ai-memory-bootstrap-mcp.md`; `AGENTS.md`;
`src/opencode_config/bootstrap/ai_memory.py`;
`tests/bootstrap/test_ai_memory_provision.py`; `build.gradle`;
`src/test/groovy/SegurancaFixture.groovy`;
`tests/product_tests/test_concordion_spec_infra.py`.

### Achados

Formato: achado · ação · severidade (Baixa/Média/Bloqueante).

- **REV-R1 — Desvio de decisão humana: P-SEC1 decidida não propagada.**
  A decisão "aplicar `--cap-drop=ALL`, `--security-opt no-new-privileges`
  e `--read-only` nos DOIS containers rootless" está registrada apenas na
  seção Perguntas. Tasks 4 e 5 (description e acceptance criteria), AD-5,
  AD-6, Regras de Produto, cenários T4.1..T4.4 e T5.1..T5.3, tabela mínima
  da SEC-22 (SEC-R10), roteiro M1 e Checkpoint Core seguem no estado
  pré-decisão; PA-3 ("pergunta pendente", "se for aprovado"), o "Impacto
  nas tasks" do sec ("se P-SEC1 for aprovada") e SEC-R3/SEC-R8
  ("dependente de decisão") contradizem a decisão tomada. Executando as
  tasks ao pé da letra, a Construção entrega os dois containers sem as
  restrições aprovadas pelo humano.
  - Ação: atualizar o plano antes da Construção (eng-software): incorporar
    as três flags aos comandos `docker run` rootless e às validações de
    container existente (CapDrop/SecurityOpt/ReadonlyRootfs) do ai-memory e
    do proxy; estender T4.x/T5.x, Regras de Produto (linha de hardening
    rootless), tabela SEC-22, M1 e Checkpoint Core; reescrever PA-3 e
    Impacto como requisito obrigatório em rootless (guardiões do modo root
    intactos, flags somente em rootless).
  - Severidade: **Bloqueante**.

- **REV-R2 — Especialidade da `Adr0013Fixture` indecisa no plano.**
  A Verification da Task 8 diz "suíte backend", mas a `Adr0008Fixture` roda
  hoje na lista `seguranca` do `build.gradle` (confirmado) e a
  Especificação do Produto exige spec executável na suíte da sua
  especialidade; T8.3 e PA-1 remetem à escolha e a CA-4 ("Concordion
  backend pass, incluindo a Adr0013Fixture") fica não verificável se o
  registro for em `seguranca`, como o próprio PA-1 recomenda.
  - Ação: definir a especialidade no plano (recomendado: `seguranca`, par
    da 0008, conforme PA-1) e alinhar Task 8, T8.3, CA-4 e "Distribuição
    nas suítes"; dúvida de domínio vai ao humano.
  - Severidade: **Média**.

- **REV-R3 — Contradição textual no rollback do modo root.**
  T7.2 e CA-2 dizem que o rollback root "emite exatamente os comandos
  atuais", mas AD-9 acrescenta inspect do `ai-memory-proxy` (tolerante à
  ausência) que passa a ser emitido também no root; o guardião real conta
  apenas stop == 1, rm == 1 e network rm == 1 (confirmado no teste) e
  permanece verde.
  - Ação: reformular T7.2/CA-2 para "não altera as contagens verificadas
    pelos testes atuais" (ajuste textual no plano).
  - Severidade: **Baixa**.

- **REV-R4 — Ambiguidade do CA-2 sobre a extensão da fixture.**
  CA-2 exige "diff dos testes existentes vazio" e, no mesmo parágrafo,
  "extensão da `FakeAiMemoryRunner` apenas aditiva"; a fixture vive no
  mesmo arquivo e hoje só responde `docker info` sem `--format` (stdout
  vazio). Sem extensão da fixture para o formato novo, T1.3 (saída vazia
  aborta) derruba todos os provisionamentos fake após a Task 1.
  - Ação: esclarecer no CA-2/AD-11 que funções de teste existentes ficam
    sem edição e que a fixture é estendida para responder `docker info
    --format '{{json .SecurityOptions}}'` com SecurityOptions rootful por
    padrão (extensão aditiva, não edição de teste).
  - Severidade: **Baixa**.

- **REV-R5 — Zona cinzenta no parse do `docker info`.**
  T1.1/T1.3 não definem o tratamento de `docker info --format` retornando
  `null` ou valor não-lista: JSON válido que não é vazio nem inválido,
  contra o princípio do AD-1 ("nunca adivinha o modo").
  - Ação: definir na Task 1 que SecurityOptions ausente, `null` ou
    não-lista também aborta com erro acionável.
  - Severidade: **Baixa**.

- **REV-R6 — T7.3 condicional com condição já resolvida.**
  T7.3 é condicional ("apenas se não houver cobertura atual"), mas não
  existe teste atual de rollback com Docker ausente (apenas dois testes de
  rollback, ambos com runner); o teste novo é necessário e o resumo
  quantitativo (28 unit; 31 cenários) fica subestimado (29/32).
  - Ação: tornar T7.3 incondicional e corrigir as contagens no resumo do
    qa e nas Evidências.
  - Severidade: **Baixa**.

- **REV-R7 — Probe de porta não cobre a criação do proxy.**
  Task 5: "probe de porta ocupada acontece antes de criar qualquer
  container (semântica atual preservada)" é ambíguo. No código, o probe
  roda somente quando o container ai-memory não existe; no desenho novo o
  publicador da porta é o proxy. Cenário "ai-memory conforme + proxy
  ausente + porta 49374 ocupada" não passa pelo probe e falha apenas no
  `docker run` do proxy, com erro menos acionável.
  - Ação: especificar na Task 5 que em rootless o probe também roda antes
    de criar o proxy.
  - Severidade: **Baixa**.

### Itens verificados sem achado

- Fidelidade a D1-D4 e ao fora de escopo: modo root intocado (AD-2, T4.5,
  T5.4, T6.5, T7.2 como guardiões); nenhum outro componente do bootstrap
  alterado.
- Guardiões citados existem (8/8 em `tests/bootstrap/test_ai_memory_
  provision.py`); contagem `+6` do teste de idempotência e contagens de
  rollback (stop/rm/network rm) confirmadas no código.
- ADR-0013 é a próxima numeração (última existente: 0012); supersede segue
  a regra da Especificação do Produto (ADRs nunca deletados); regeneração
  dos diagramas C4 prevista (regra) na Task 10; `tests/scaffold/
  test_mapa_produto.py` referencia `adr/diagrama-c4-l1.md`.
- `tests/product_tests/test_concordion_spec_infra.py` descobre ADRs
  dinamicamente: o registro da `Adr0013Fixture` no `build.gradle` (Task 8)
  é obrigatório para o guardião existente, sem edição de teste; a fixture
  nova precisa de `executarVerificacoes()`/`getVeredito` (padrão da Task 8).
- `SegurancaFixture.groovy` confirma o padrão `verificarSecNN` + agregado
  (`executarVerificacoesAiMemory` com Sec01..Sec11 e Sec21): viável para a
  SEC-22; a lista fixa do teste de tabelas (SEC-01..11 + SEC-21) não é
  afetada pela adição de SEC-22.
- Riscos técnicos do desenho endereçados na seção Risks (digest/gate,
  connect pós-run, proxy órfão, migração do estado manual, bifurcação
  root/rootless, `--user 0`, rede preexistente) e coerentes com o código
  atual (markers de ownership, ordem `_require_docker_daemon` → rede →
  validação → run, validação de container existente).
- Regras do repo: `.venv/bin/pytest -m all` por task (markers ADR-0005);
  sem `skip` (P-D); testes novos espelham `tests/bootstrap/`; Conventional
  Commits PT-BR; README de dependências (Task 11); Concordion nas suítes
  de especialidade; agregador `testes-produto` sem mudança justificada
  (nenhum script da suíte muda; suíte meta não roda).

### Veredicto (primeira rodada)

[ ] Aprovado sem ressalvas
[ ] Aprovado com melhorias opcionais
[x] Bloqueado — resolver REV-R1 (propagação da P-SEC1 decidida) antes de
    prosseguir para a Construção; REV-R2 recomendado na mesma atualização.

### Correções aplicadas (eng-software, 2026-11-04)

- [x] REV-R1 — CORRIGIDO: P-SEC1 propagada como requisito obrigatório no
      novo AD-12 e remissões em AD-5/AD-6; Tasks 4/5 (comandos e
      validações com as três flags e `Entrypoint`/`Cmd`); T4.1..T4.3,
      T5.1..T5.3 e T5.6; Regras de Produto (linha "Hardening rootless");
      tabela mínima da SEC-22 (SEC-R10) e Task 9/T9.1; Task 8 (A13-01
      inclui hardening); roteiro M1; Checkpoint Core (confirmação em
      máquina real e exceção tmpfs mínima registrável); PA-3 e "Impacto
      nas tasks" reescritos como obrigatórios; condicionais de SEC-R3 e
      SEC-R8 atualizadas com nota; roteiro manual do sec item 2 passou a
      conferir CapDrop/SecurityOpt/ReadonlyRootfs nos dois containers.
- [x] REV-R2 — CORRIGIDO: `Adr0013Fixture` definida na lista `seguranca`
      do `build.gradle` (par da Adr0008Fixture, recomendação do qa);
      Task 8 (description/AC/Verification), T8.3, CA-4 (backend sem a
      fixture), CA-5 (segurança com A13-01..02) e "Distribuição nas
      suítes" alinhados; PA-1 marcado resolvido.
- [x] REV-R3 — CORRIGIDO: Task 7 (AC) e T7.2 reformulados para "não
      altera as contagens verificadas pelos testes atuais (stop == 1,
      rm == 1, network rm == 1); inspect do proxy ausente é tolerado".
- [x] REV-R4 — CORRIGIDO: AD-11 e CA-2 esclarecem que o diff vazio vale
      para as funções de teste existentes e que a `FakeAiMemoryRunner`
      é estendida aditivamente para responder `docker info --format`
      com SecurityOptions rootful por padrão.
- [x] REV-R5 — CORRIGIDO: AD-1, Task 1 (description/AC) e T1.3 definem
      que SecurityOptions ausente, `null`, não-lista ou saída
      inválida/vazia aborta com erro acionável.
- [x] REV-R6 — CORRIGIDO: T7.3 tornado incondicional; resumo
      quantitativo e Evidências (qa) atualizados (30 unit, 33 cenários).
- [x] REV-R7 — CORRIGIDO: Task 5 (description/AC) e novo T5.6 especificam
      o probe de porta antes do `docker run` do proxy em rootless
      (cenário ai-memory conforme + proxy ausente + porta ocupada).

### Segunda rodada (rev, 2026-11-04)

Mesma metodologia e fontes da primeira rodada; plano relido por completo
após as correções; código, `build.gradle` e suítes reconfirmados sem
mudança desde a primeira rodada. Verificação ponto a ponto:

- [x] REV-R1 — correção efetiva (não apenas marcação): AD-12 novo
      consolida as três flags nos dois containers rootless, a validação
      de existente (`CapDrop == ["ALL"]`, `SecurityOpt` com
      `no-new-privileges`, `ReadonlyRootfs == true`) e a exceção tmpfs
      com registro; AD-5/AD-6 remetem ao AD-12; Tasks 4/5 trazem as
      flags nos comandos, validações e critérios; T4.1..T4.3 e
      T5.1..T5.3 assinalam hardening; T5.6 cobre o probe; linha
      "Hardening rootless" nas Regras de Produto; SEC-22 (Task 9/T9.1/
      SEC-R10) inclui hardening; M1 e Checkpoint Core verificam em
      máquina real; PA-3 e "Impacto nas tasks" obrigatórios; SEC-R3 e
      SEC-R8 com nota de atualização; roteiro manual do sec (item 2)
      inspeciona os DOIS containers. Nenhum condicional de P-SEC1 restou
      no corpo do plano.
- [x] REV-R2 — efetiva: `seguranca` definida na Task 8
      (description/AC/Verification), T8.3, CA-4 (backend explicitamente
      sem a fixture), CA-5 (A13-01..02 na segurança), PA-1 resolvido e
      "Distribuição nas suítes" coerentes entre si.
- [x] REV-R3 — efetiva: Task 7 (AC) e T7.2 reformulados para "não altera
      as contagens verificadas pelos testes atuais" com inspect do proxy
      tolerado sem stop/rm adicionais.
- [x] REV-R4 — efetiva: CA-2 restringe o diff vazio às funções de teste
      e AD-11 define a extensão aditiva da fixture (formato novo com
      SecurityOptions rootful por padrão).
- [x] REV-R5 — efetiva: AD-1, Task 1 (description/AC) e T1.3 cobrem
      SecurityOptions ausente, `null`, não-lista, inválido e vazio.
- [x] REV-R6 — efetiva: T7.3 incondicional; contagens recontadas e
      consistentes (30 unit = 4+1+6+4+6+4+2+2+1; +3 Concordion = 33;
      7 guardiões; 8 roteiros manuais) no resumo e nas Evidências (qa).
- [x] REV-R7 — efetiva: Task 5 (description/AC) e T5.6 especificam o
      probe antes do `docker run` do proxy em rootless.

Achado desta rodada:

- **REV-R8 — Opcionalidade do `--user` do proxy não refletida na Regra
  de Produto nem na validação.** A linha "Usuário do container" manda
  "proxy sem `--user`" sem exceção correspondente, mas o AD-12 e a
  P-SEC1 decidida autorizam `--user 65534:65534` "a critério técnico do
  executor, com a escolha registrada em Registros de trabalho": executor
  que aplicar a opção viola formalmente a tabela. A validação de proxy
  existente (Task 5/T5.2) tampouco define o `Config.User` esperado, de
  modo que a escolha do executor não é verificada em container já
  criado.
  - Ação: eng-software alinha a linha "Usuário do container" (exceção
    registrando a opcionalidade do AD-12) e define na Task 5 se a
    validação exige `Config.User` (fixo ou aceitando as duas opções);
    escolha efetiva registrada em Registros de trabalho na Construção.
  - Severidade: **Baixa**.

### Veredicto (segunda rodada)

[ ] Aprovado sem ressalvas
[x] Aprovado com melhorias opcionais — REV-R1..R7 efetivamente
    corrigidos; REV-R8 (Baixa) pode ser ajustado no início da
    Construção, sem bloquear o avanço.

### Correção REV-R8 aplicada (eng-software, Construção, 2026-11-04)

- [x] REV-R8 — resolvido: escolha técnica registrada (proxy criado sem
      `--user`, padrão da imagem, postura aceita na SEC-R1; validação
      do proxy existente exige `Config.User` ausente ou vazio).
      Alinhados AD-12, linha "Usuário do container" das Regras de
      Produto, Task 5 (descrição) e cenários T5.2/T5.3. Registro em
      Registros de trabalho.

## Revisão da Construção (rev)

Revisão integrativa da fase REVISÃO DA CONSTRUÇÃO (2026-11-06, agente
`rev`, zai-coding-plan/glm-5.3, skill `code-review-and-quality`).
Fontes: este plano (completo, 1990 linhas); commits da construção
a66b3b52..24ea5ae5 e diffs correspondentes;
`src/opencode_config/bootstrap/ai_memory.py` (1858 linhas);
`tests/bootstrap/test_ai_memory_provision.py` (3022 linhas);
`docs/adr/0013-ai-memory-rootless-sidecar.md`;
`docs/adr/0008-ai-memory-bootstrap-mcp.md`; `docs/specs/Seguranca.md`;
`src/test/groovy/Adr0013Fixture.groovy`;
`src/test/groovy/SegurancaFixture.groovy`; `build.gradle`; diagramas C4
L1-L3; `README.md`; `tests/product_tests/test_concordion_spec_infra.py`;
containers reais via `docker inspect` (somente leitura).

### Achados

Formato: achado · ação · severidade (Baixa/Média/Bloqueante).

- **REVC-1 — Duplicação editorial na Task 2 do plano.** O bloco
  "Acceptance criteria" da Task 2 aparece duas vezes: o primeiro
  marcado `[x]` e, após o Progresso que declara a task concluída, um
  segundo com as três caixas desmarcadas `[ ]`. A leitura do estado da
  task fica ambígua (simula pendência em aberto).
  - Ação: eng-software remove o bloco residual desmarcado.
  - Severidade: **Baixa**.

- **REVC-2 — Mensagem de erro cita rede errada na inspeção da publish.**
  `_parse_network_inspection` reporta sempre `ai-memory-internal` ao
  falhar o parse do `docker network inspect`, inclusive quando chamada
  por `_ensure_publish_network` (rede `ai-memory-publish`): diagnóstico
  enganoso em falha real de inspeção da rede de publicação.
  - Ação: eng-software parametriza o nome da rede na mensagem (impacto
    somente textual; sem efeito comportamental).
  - Severidade: **Baixa**.

- **REVC-3 — Tabela SEC-22 abaixo do conteúdo mínimo definido.** A
  SEC-R10 e a Task 9 definiram como mínimo da tabela: `--user 0`
  rootless do servidor, hardening "nos dois containers" e a imagem "com
  os dois digests". A tabela entregue cobre hardening e publicação
  apenas do proxy, e traz só o digest linux/amd64 composto na imagem; o
  `--user 0` e o digest do índice OCI ficaram cobertos somente pela
  A13-01, que roda na mesma lista `seguranca` da suíte Concordion. A
  proteção de spec existe; a rastreabilidade SEC-22 ↔ requisito ficou
  parcial.
  - Ação: curador-produto decide com eng-software: acrescentar à tabela
    SEC-22 (`--user 0` do servidor, digest do índice OCI, hardening do
    servidor) ou registrar na spec que esses valores são cobertos pela
    A13-01.
  - Severidade: **Baixa**.

- **REVC-4 — Frase do diagrama L1 imprecisa para o modo root.** O L1
  diz "URL MCP sempre pelo loopback"; no modo root sem publicação
  efetiva a URL vem do IPv4 da bridge (fallback), como o próprio L3 e o
  README descrevem corretamente.
  - Ação: eng-software ajusta a frase do L1 (ex.: "URL MCP pelo
    loopback; fallback de bridge apenas no modo root").
  - Severidade: **Baixa**.

### Itens verificados sem achado

- Aderência AD-1..AD-12 e D1-D4: detecção rootless por SecurityOptions
  em chamada única com aborto em ausente/`null`/não-lista/vazia/
  inválida; modo root preservado (run sem flags novas, com `--publish`
  e label `bridge-ip`; fallback bridge intacto e guardado por
  `not rootless`); pins do proxy no código idênticos ao gate aprovado
  (`f99efbac...`/`466c8a03...`); publish network bridge sem
  `--internal`, exclusiva do proxy, com marker de ownership; lifecycle
  na ordem do AD-5 com validação completa de existentes (não adota e
  não destrói; erro acionável orienta rollback + reexecução);
  `--user 0` somente no servidor rootless; endpoint rootless resolvido
  pela publicação efetiva do proxy sem fallback de bridge; rollback
  proxy → servidor, publish removida só com marker, contagens do modo
  root intactas (guardiões verdes).
- P-SEC1/AD-12 nos DOIS containers: run com `--cap-drop ALL`,
  `--security-opt no-new-privileges`, `--read-only`; validação de
  existente exige `CapDrop == ["ALL"]`, `SecurityOpt` com
  `no-new-privileges` e `ReadonlyRootfs == true`. Confirmado em máquina
  real por `docker inspect` desta revisão (ambos os containers; `/data`
  gravável; sem exceção tmpfs), redes exclusivas (internal =
  {ai-memory, ai-memory-proxy}; publish = {ai-memory-proxy}) e binding
  único `127.0.0.1:49374` apenas no proxy.
- SEC-R1..R10 atendidos: R1 gate arquivado + aprovação humana + pins em
  código com teste próprio; R2 `Entrypoint`/`Cmd` validados na adoção
  do proxy (código e T5.3); R3/R7/R8 documentados na ADR-0013 (egress
  residual da publish, autenticação ausente como risco aceito com
  gatilho, trade-off `--user 0` com alternativas rejeitadas); R4/R5
  confirmados em código e em máquina real; R6 allowlist inalterada
  (guardião T6.4); R9 migração real validada no Checkpoint Core pelo
  humano; R10 suíte dividida conforme previsto (ver REVC-3).
- Testes: 88/88 verdes com o produto em pé (`.venv/bin/pytest` no
  arquivo, executado por esta revisão em 2026-11-06); 33 funções de
  teste novas (30 previstas; cobertura acima do mínimo); nenhuma
  função de teste antiga alterada (comparação AST a66b3b52^ ↔ HEAD; a
  edição dos 12 testes afetou somente testes novos do ciclo e
  corresponde exatamente à Opção 1 aprovada: 6 chamadas em 5 funções,
  commit af5a1472; testes de porta ocupada mantêm probes próprios);
  fixture `FakeAiMemoryRunner` estendida de forma aditiva com defaults
  preservando o comportamento root; ruff sem violações nos dois
  arquivos.
- Documentação: ADR-0013 autocontida (busca textual sem D1..D4, AD-x,
  "Task", REV-R, SEC-R, P-SEC1), com asserções A13-01/A13-02 casadas
  com o código; ADR-0008 marcada superseded com nota preservando
  texto e asserções; `Adr0013Fixture` registrada na lista `seguranca`
  do `build.gradle` (par da Adr0008Fixture, conforme PA-1/REV-R2);
  parametrização de infra Concordion estendida aditivamente (casos
  0006/0008 sem edição); SEC-22 na spec com `verificarSec22` lendo
  todos os valores da tabela e veredito agregado incluindo a nova
  verificação; diagramas C4 L1-L3 regenerados com o desenho vigente (L3
  preserva o gate de seleção); README fiel (pull automático do proxy
  sem ação user-space nova; rollback atualizado); largura de linhas
  ≤120 colunas em todos os artefatos editados.
- Identificação humana nos artefatos de produção: "vitor medina" na
  ADR-0013 (aprovações de pin e de hardening), conforme instrução
  registrada em "Perguntas (adicionais da Construção)".

### Correções dos achados (eng-software, 2026-11-06)

- [x] REVC-1 — CORRIGIDO: bloco "Acceptance criteria" residual
      desmarcado da Task 2 removido do plano; o AC marcado e o
      Progresso da task permanecem únicos (ajuste textual, sem commit
      próprio).
- [x] REVC-2 — CORRIGIDO: `_parse_network_inspection` recebe
      `network_name` como parâmetro (default `ai-memory-network`);
      `_ensure_publish_network` passa `ai-memory-publish` e
      `_ensure_container_network` mantém `ai-memory-internal`. Teste
      novo força inspeção inválida nas DUAS redes e valida a rede
      citada na mensagem (RED confirmou o bug na publish; GREEN 89/89
      no arquivo; suíte completa 1133 passed, 7 failed de ambiente,
      nenhuma nova). Commit ee6f7333.
- [x] REVC-4 — CORRIGIDO: frase do diagrama C4 L1 ajustada para
      "Provisiona ai-memory e proxy; URL pelo loopback; fallback bridge
      só no root" (commit 9cf3bec9).
- [x] REVC-3 — CORRIGIDO (curador-produto, 2026-11-06): tabela SEC-22 em
      `docs/specs/Seguranca.md` ampliada ao mínimo da SEC-R10 com cinco
      entradas novas: "Digest do índice OCI do proxy" (hex completo
      `466c8a...`, igual à constante `AI_MEMORY_PROXY_IMAGE_MANIFEST_SHA256`),
      "Usuário do servidor em rootless" (`0`), "CapDrop do servidor" (`ALL`),
      "SecurityOpt do servidor" (`no-new-privileges`) e "Isolamento do rootfs
      do servidor" (`--read-only`); parágrafo da seção registra que servidor
      e pin também são verificados pela ADR-0013 (A13-01). Valores idênticos
      aos da tabela A13-01 e ao código (`_run_server` rootless); fixture
      Groovy e teste pytest da SEC-22 sem edição (chaves exigidas
      preservadas; leitura dinâmica da tabela tolera as entradas novas).
      Concordion (gradle) e pytest não executados nesta correção (bash
      restrito ao papel do curador): execução fica com o eng-software no
      commit e na fase de Testes.
      VALIDAÇÃO (eng-software, 2026-11-06): pytest `-k "security_spec or
      sec22"` 3/3; alvo bootstrap + concordion_infra 122 passed com a
      única falha de ambiente do baseline; suíte completa 1133 passed,
      7 failed de ambiente (nenhuma nova); diff revisado (só a spec;
      valores casam com as constantes e o `_run_server` rootless).
      gradle ausente no ambiente (só Java 21): execução Concordion da
      lista `seguranca` permanece para a fase de Testes. Commit
      0e576fd0.

### Veredicto (Revisão da Construção)

[ ] Aprovado sem ressalvas
[x] Aprovado com ressalvas — 4 achados Baixa (REVC-1..REVC-4), nenhum
    médio nem bloqueante; a construção é fiel ao plano aprovado
    (AD-1..AD-12, P-SEC1, Regras de Produto, critérios de aceite das
    11 tasks). REVC-1, REVC-2 e REVC-4 são ajustes do eng-software;
    REVC-3 é decisão de conteúdo de spec (curador-produto). Nenhum
    achado impede a fase de Testes.

### Segunda rodada (rev, 2026-11-07) — correções das falhas de ambiente

Escopo: diffs `0e576fd0..HEAD` (fixes e7e1a504 e 38cd2713 + docs do
plano). As duas causas de ambiente da execução final de testes voltaram à
correção; esta rodada revisa exatamente os dois fixes.

- **Verificação pontual REVC-R8 (pendente): CONFIRMADA.** O ajuste textual
  acordado para o início da Construção está aplicado (commit 29f71f5c): o
  AD-12 preserva a opcionalidade do `--user 65534:65534` ("a critério
  técnico do executor, com a escolha registrada em Registros de
  trabalho"), registra a escolha REV-R8 (proxy criado sem `--user`) e a
  T5.2 define o `Config.User` esperado ("ausente ou vazio"). Sem
  contradição com a P-SEC1; validação em máquina real (M3) confirmou
  `Config.User` vazio.
- Fix e7e1a504 (jspawnhelper): fiel à causa raiz. 4 testes novos cobrem
  extração replicando os bits de execução declarados pelo tar, reparo
  idempotente de instalação existente, detector e bootstrap reinstalando;
  RED registrado antes do código (3 failed + 1 ImportError). A extração
  não inventa `+x` (aplica apenas `member.mode & 0o111` quando o tar
  declara); branch zipfile e symlinks inalterados; o detector ignora
  Windows e layout sem jspawnhelper; a marcação de ERROR só altera
  detecção java PRESENT.
- Fix 38cd2713 (bootstrap-path acumulativo): fiel à causa raiz. Teste novo
  cobre 3 ferramentas no mesmo profile sem perda de entrada e o guardião
  de idempotência preexistente segue verde; PATH do processo e Windows
  inalterados; `marked_block_content` lê bloco multilinha e vazio
  corretamente; bloco antigo de linha única migra automaticamente (o
  regex casa o formato antigo); `update_marked_block` substitui bloco
  multilinha com o pattern MULTILINE|DOTALL já existente.
- Evidências reais conferidas e re-verificadas em máquina por esta
  revisão: `~/.local/share/jdk/lib/jspawnhelper` em 0755; bloco
  `bootstrap-path` do `~/.bashrc` com as cinco entradas; `bash -ic`
  resolve pwsh 7.4.6, gitleaks 8.24.2, java 21.0.6 e Gradle 8.10.2; alvo
  dos testes novos re-executado (18 passed).
- Sem regressão: suíte completa registrada 1138 passed + 7 failed do
  baseline de ambiente (nenhuma nova), no último fix.

### Achados (segunda rodada)

- **REVC-5 — Descrição "sem reordenar" imprecisa no caso de re-execução.**
  `ensure_path_entry` filtra a entrada existente e a re-anexa no fim:
  quando a ferramenta re-executada está no meio do bloco, ela é movida
  para o fim (ganhando precedência no PATH do shell, já que a última
  linha prevalece). Comportamento estável e funcional a partir da segunda
  execução, mas a frase "acrescenta a nova apenas quando ausente, sem
  reordenar" (commit, plano e comentário do código) não descreve esse
  caso, e não há teste dedicado a ele.
  - Ação: eng-software ajusta o texto na próxima edição desses arquivos;
    teste dedicado é opcional.
  - Severidade: **Baixa**.

- **REVC-6 — Campo Status do cabeçalho do plano defasado.** O Status
  menciona apenas a correção do jspawnhelper; a segunda correção
  (bootstrap-path acumulativo) também está concluída, validada e
  revisada, e o campo segue no gerúndio de correção em andamento.
  - Ação: devflow/eng-software atualiza o Status ao devolver o ciclo à
    fase de Testes (reexecução do agregador e do Concordion pelo qa).
  - Severidade: **Baixa**.

- **REVC-7 — Linhas acima de 120 colunas em evidência colada.** O commit
  0d262d51 colou três mensagens de ferramenta (findings do agregador) no
  plano com 342 a 1519 colunas, violando a regra de geração de arquivos
  MD do repo (limite de 120 colunas por linha).
  - Ação: eng-software requebra as três linhas (conteúdo colado vira
    bloco indentado multilinha), preservando o texto do finding.
  - Severidade: **Baixa**.

### Veredicto (Revisão da Construção — segunda rodada)

[ ] Aprovado sem ressalvas
[x] Aprovado com melhorias opcionais — 3 achados Baixa (REVC-5, REVC-6,
    REVC-7), nenhum médio nem bloqueante; os dois fixes são fiéis às
    causas raiz, com TDD, sem efeitos colaterais identificados, e as
    evidências reais conferem (re-verificadas nesta revisão). A etapa de
    correção pode ser encerrada; ciclo retorna à fase de Testes.

### Terceira rodada (rev, 2026-11-14) — resolução do baseline de ambiente

Escopo: diffs `8a917def..HEAD` (código em 6d241548 e a6c27852; docs do
plano em 77310f54) e a decisão humana de analisar para resolver (não
aceitar o baseline como exceção). Revisor em instância nova, sem histórico
além do persistido neste plano.

- Fidelidade causa raiz → correção nas três famílias: CONFIRMADA.
  (1) chromium: a injeção ataca exatamente as libs apontadas pelo `ldd`
  (libnspr4/nss3/asound2), é idempotente e vira no-op sem o diretório
  provisionado; (2) doc_extract: o diagnóstico padronizado com "artefato"
  passa a cobrir o caminho de falha do docling 2.147 (PDF sem texto),
  preservando o log cru como diagnóstico; (3) crawl4ai: reparo de
  ambiente (playwright install chromium do próprio venv) ataca a revisão
  1248 ausente, sem mudança de código.
- Amenização de teste: NENHUMA. O diff `8a917def..HEAD` em tests/ é
  apenas aditivo (arquivo novo `test_browser_runtime.py`, +30 em
  `test_doc_extract.py`, +8 em `conftest.py`); nenhuma asserção editada,
  nenhum skip/xfail novo; o único skip é o de plataforma pré-existente
  (`requires_windows`).
- TDD demonstrado em execução por esta revisão: no pai 8a917def, os
  testes de browser_runtime não colecionam (ModuleNotFoundError
  reproduzido em execução) e o teste novo de doc_extract falha na
  asserção ("artefato" ausente do stderr, reproduzido executando o
  `doc_extract.py` do pai com docling fake exit 2). RED → GREEN fechado
  nos dois commits de código.
- Efeitos colaterais: sem achado bloqueante. A injeção do conftest é
  condicionada à existência de `~/.local/share/chromium-deps` e escopada
  ao processo pytest; o guardião do servidor de modelo
  (`test_launch_command_uses_elf_library_path_without_ld_library_path`)
  verifica a string do comando, não o ambiente herdido — design
  ADR-0002/0003 preservado (nada muta a máquina, nada varia por
  distribuição). O stderr do doc_extract muda de forma aditiva; a skill
  doc-extract não referencia a mensagem e `docs/
  testes-por-especialidade.md` + `testes-produto/` intocados (diff
  vazio). Extração de .deb é idempotente (`dpkg-deb -x`) e o caminho
  está registrado no plano.
- Suíte re-executada por esta revisão: `.venv/bin/pytest -m all` via
  `bash -ic` → **1152 passed, 0 failed, 1 skipped** (requires_windows,
  pré-existente), 31 deselected (agent_eval), 171s. Aritmética fecha:
  1139 + 6 reparadas + 7 novas = 1152. Guardiões bootstrap +
  concordion_infra: 251 passed. Ruff limpo nos seis arquivos tocados.

### Achados (terceira rodada)

- **REVC-8 — Premissa de ambiente `chromium-deps` sem registro na
  documentação de dependências.** O 6d241548 cria premissa nova (libs do
  chromium extraídas em `~/.local/share/chromium-deps`) consumida por
  código de produção (`svgtoimage`) e pelos testes de integração; o
  procedimento (`apt download libnspr4 libnss3 libasound2t64` +
  `dpkg-deb -x` em user-space) está registrado apenas neste plano
  (artefato interno de estado). A regra do repo manda manter a seção de
  dependências do README atualizada quando mudam requisitos de
  instalação (precedente: provisionamento do docling e fluxo de
  certificado TLS vivem no README); sem isso, máquina nova reproduz o
  baseline sem caminho de reparo versionado.
  - Ação: eng-software registra o fluxo de provisionamento user-space do
    chromium-deps na seção de dependências do README (curador-produto
    confirma o local de documentação, se entender que é outro).
    **CORRIGIDO (eng-software, 2026-11-14, b1097f56):** linha na tabela
    de dependências ("Bibliotecas do Chromium") + parágrafo e bloco de
    comando user-space (apt download + dpkg-deb -x para
    ~/.local/share/chromium-deps), no padrão da seção.
  - Severidade: **Média**.
- **REVC-9 — Docstring de `browser_runtime.py` descreve fluxo que o
  bootstrap não executa.** O docstring afirma "O bootstrap e o reparo
  user-space extraem as bibliotecas de sistema do chromium"; o bootstrap
  não provisiona chromium-deps (registry.py executa apenas `npx --yes
  playwright install chromium`; busca sem outra ocorrência). A frase
  mascara o REVC-8.
  - Ação: eng-software corrige o docstring na mesma edição do REVC-8.
    **CORRIGIDO (eng-software, 2026-11-14, b1097f56):** docstring passa
    a dizer que o bootstrap não provisiona o diretório e remete ao
    procedimento manual do README.
  - Severidade: **Baixa**.
- **REVC-10 — Contagem de testes imprecisa no plano.** A seção do
  eng-software registra "5 testes unitários novos" para browser_runtime;
  o arquivo `tests/lib/test_browser_runtime.py` tem 6 funções de teste.
  - Ação: eng-software ajusta a contagem na próxima edição do plano.
    **CORRIGIDO (eng-software, 2026-11-14):** contagem corrigida para
    6 com a enumeração dos testes na seção de evidências.
  - Severidade: **Baixa**.
- **REVC-11 — RED dos commits não registrado na seção do
  eng-software.** As rodadas anteriores registravam "RED confirmado"
  explicitamente; a seção atual declara TDD sem o registro do estado
  RED. Esta revisão demonstrou o RED executavelmente (acima), suprindo a
  rastreabilidade.
  - Ação: opcional — eng-software anexa a nota de RED à seção; a
    demonstração desta revisão já cobre a evidência.
    **CORRIGIDO (eng-software, 2026-11-14):** nota de RED anexada à
    seção de evidências do baseline (testes novos rodados antes do
    código; captura na sessão), referenciando a demonstração
    executável desta revisão.
  - Severidade: **Baixa**.
- **REVC-12 — Roteiro manual da ADR-0002 ganha falsos positivos.** O
  roteiro verifica `git grep -nE "sudo|apt-get|LD_LIBRARY_PATH" --
  tests/` esperando vazio; o 6d241548 introduz ocorrências legítimas
  (conftest.py e test_browser_runtime.py; injeção escopada a processo,
  distinta do runtime do servidor de modelo). Quem executar o roteiro
  manual no futuro encontra matches onde a ADR espera vazio.
  - Ação: opcional — nota de escopo na ADR-0002 (ou no README) ou
    aceitar o ruído com esta rodada como referência.
    **CORRIGIDO (curador-produto, 2026-11-14):** roteiro da ADR-0002
    ganhou critério de classificação dos resultados do `git grep`
    (legítimo: termo dentro de asserção/docstring que policia a proibição
    e herança de ambiente escopada ao processo pytest via
    `with_browser_library_path`; violação: `sudo`/`apt-get` executivos ou
    `LD_LIBRARY_PATH` na linha de comando do servidor de modelo). Nota
    autocontida, sem identificadores do plano; as 15 ocorrências atuais
    em `tests/` enquadram-se nas classes legítimas (verificado por
    leitura). Validação de suíte e commit ficam com o eng-software.
    **VALIDADO E COMMITADO (eng-software, 2026-11-14):** verificação
    independente contra o código — guardião
    `test_launch_command_uses_elf_library_path_without_ld_library_path`
    existe (tests/integration/model/test_local_model_server.py:588, com
    `assert "LD_LIBRARY_PATH" not in command`); o conftest injeta via
    `with_browser_library_path` com no-op sem o diretório (coberto pelos
    6 testes de tests/lib/test_browser_runtime.py); o comando do roteiro
    foi executado e as 15 ocorrências em `tests/` são todas das classes
    legítimas descritas (asserções/docstrings que policiam a proibição e
    a injeção escopada), sem nenhuma que execute sudo/apt-get ou insira
    LD_LIBRARY_PATH na linha de comando do servidor. Roteiro segue
    executável (comando do grep inalterado). Commit: commit docs da
    ADR-0002 desta rodada.
  - Severidade: **Baixa**.

### Veredicto (Revisão da Construção — terceira rodada)

[ ] Aprovado sem ressalvas
[x] Aprovado com ressalvas — 5 achados (REVC-8 Média; REVC-9..12 Baixa),
    nenhum bloqueante; os três reparos são fiéis às causas raiz, o TDD
    dos dois commits de código foi demonstrado em execução (RED →
    GREEN), não houve amenização de teste e a suíte completa re-executada
    por esta revisão confirma 1152 passed / 0 failed com apenas o skip de
    plataforma declarado. O ciclo pode voltar ao qa para a 4ª execução
    final; REVC-8 é pendência de documentação que não invalida os fixes.

## Evidências de Testes — PLANEJAMENTO

### Evidências (sec) — análise e correção
- [x] Requisitos analisados: 10 achados (SEC-R1..R10); 1 bloqueante
      (gate da Task 2), 2 médios (SEC-R2, SEC-R8), 7 baixos
- [ ] Correções aplicadas: 0 (fase de planejamento; sem código)

### Evidências (qa)
- [x] Plano de testes: 33 cenários automatizados novos planejados (30 unit
      pytest + 3 asserções Concordion; T7.3 incondicional e T5.6 novo
      incluídos — REV-R6/R7), 7 guardiões existentes e roteiros
      manuais M1..M8 (M3 delegado ao roteiro do sec), na seção
      "Plano de Testes (qa)" deste plano
- [ ] Testes executados: 0 nesta fase (planejamento não executa suítes)
- [ ] Cobertura: não medida nesta fase; delta verificado na execução final
- [ ] Cenários não cobertos: modo root real do Docker (máquina só tem
      rootless; garantido por guardiões unit — premissa P-E / PA-2)

## Evidências de Testes — REVISÃO DO PLANO

### Evidências (rev)
- [x] Artefato lido: `plan/2026-11-04-ai-memory-rootless-sidecar.md`
      (completo, 975 linhas na leitura)
- [x] Plano ou insumos originais recebidos consultados: sim (D1-D4 e
      P-SEC1 decidida do briefing; `docs/README.md`;
      `docs/testes-por-especialidade.md`; ADR-0008; `AGENTS.md`;
      `src/opencode_config/bootstrap/ai_memory.py`)
- [x] Checklist integrativo: 10 dimensões verificadas (consistência interna
      ADs × tasks × sec × qa; fidelidade D1-D4 e fora de escopo; cobertura
      de testes por evolução funcional; docs × Especificação do Produto;
      aderência ao código real; riscos técnicos; regras do repo; critérios
      de aceite verificáveis; contradições/lacunas; escopo total)
- [x] Achados encontrados: 7 total, 1 bloqueante, 1 médio, 5 baixos
- [x] Verificações pontuais: guardiões e contagens em
      `tests/bootstrap/test_ai_memory_provision.py` (`+6`, stop/rm/network
      rm); `specialtyFixtures` do `build.gradle` (Adr0008Fixture em
      `seguranca`); parâmetro dinâmico de ADRs em
      `tests/product_tests/test_concordion_spec_infra.py`; agregado da
      `SegurancaFixture.groovy`; numeração de ADRs (última: 0012);
      inexistência de teste de rollback sem Docker (T7.3); menção das
      flags de hardening restrita à seção Perguntas

### Evidências (rev — segunda rodada)
- [x] Artefato relido por completo:
      `plan/2026-11-04-ai-memory-rootless-sidecar.md` (1272 linhas,
      pós-correções)
- [x] Insumos originais reconsultados: sim (D1-D4 e P-SEC1 decidida;
      fontes da primeira rodada)
- [x] Checklist integrativo reaplicado: 10 dimensões, com foco na
      verificação das correções REV-R1..R7 e em inconsistências novas
      (contagens, dependências, condicionais remanescentes)
- [x] Achados desta rodada: 1 (Baixa) — REV-R8; R1..R7 verificados
      efetivos
- [x] Verificações pontuais: contagem 30 unit/33 cenários conferida
      cenário a cenário; ausência de condicionais de P-SEC1 no corpo do
      plano (busca textual); `build.gradle` ainda sem `Adr0013Fixture`
      (registro é tarefa da Construção, Task 8); largura de linhas (1
      violação em registro do devflow ajustada mecanicamente)

## Evidências de Testes — CONSTRUÇÃO

### Evidências (eng-software) — Task 1 (2026-11-04, glm-5.3-flash)
- [x] Testes novos: 4 funções (9 casos, com parametrize) criados; todos
      falharam antes do código (RED: 9 failed, 31 passed no alvo)
- [x] Testes totais: alvo `tests/bootstrap/test_ai_memory_provision.py`
      com 40 executados, 40 passaram (GREEN)
- [x] Análise estática: `.venv/bin/ruff check` nos dois arquivos → All
      checks passed
- [x] Regressão incremental: sim (alvo após cada passo; suíte completa
      ao fim da task)
- [x] Suíte completa: `.venv/bin/pytest -m all` → 1074 passed, 1 skipped
      (plataforma declarada), 14 failed; as 14 falhas são pré-existentes
      e de ambiente (npm, copilot CLI, binário codebase-memory,
      playwright, docling, rede), idênticas no baseline confirmado via
      `git stash` (mesmo conjunto sem as mudanças da task); nenhuma em
      `tests/bootstrap/`
- [x] Decisão recebida de quem o acionou: handoff aprovado com
      REV-R1..R8; seguir as tasks na ordem das fases com TDD
- [x] Commits: baseline do plano 29f71f5c; Task 1 a66b3b52

### Evidências (eng-software) — Task 2 (2026-11-05, glm-5.3-flash)
- [x] Gate: revisão SEC-R1 APTA (7/7 critérios; RV-1..RV-3 baixos) +
      aprovação humana em 2026-11-05; pin liberado (amd64
      `f99efbac...`, índice OCI `466c8a03...`)
- [x] Testes novos: 1 (teste de pins do proxy) criado; falhou antes do
      código (AttributeError, RED)
- [x] Testes totais: alvo `-k "proxy and pins"` 1/1; arquivo
      `tests/bootstrap/test_ai_memory_provision.py` 41/41
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: `.venv/bin/pytest -m all` com PATH completo via
      `fnm env` → 1082 passed, 1 skipped (plataforma), 7 failed =
      subconjunto estrito das 14 falhas de ambiente do baseline
      (nenhuma falha nova; copilot_cli, codebase-memory e plugins
      passam com node no PATH)
- [x] Nota mecânica: `-k` do pytest não aceita glob (`proxy.*pins`);
      alvo do plano executado como `-k "proxy and pins"`
- [x] Decisão recebida de quem o acionou: gate aprovado pelo humano em
      2026-11-05; pin liberado
- [x] Commit: 84d8d907

### Evidências (eng-software) — Task 3 (2026-11-05, glm-5.3-flash)
- [x] Testes novos: 5 (T3.1, T3.2, T3.3, T3.4, T3.6) criados; todos
      falharam antes do código (RED limpo: 5 failed, 41 passed; T3.5
      rollback fica para a Task 7)
- [x] Testes totais: alvo `tests/bootstrap/test_ai_memory_provision.py`
      46 executados, 46 passaram (GREEN)
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: `.venv/bin/pytest -m all` com PATH via `fnm env` →
      1087 passed, 1 skipped (plataforma), 7 failed = mesmas falhas de
      ambiente do baseline (nenhuma nova)
- [x] Fixture estendida de forma aditiva: estado por rede
      (publish_network_available/internal/container_names) e handlers de
      inspect/create por nome de rede
- [x] Regressão incremental: sim
- [x] Commit: c057bd95

### Evidências (eng-software) — Task 4 (2026-11-05, glm-5.3-flash)
- [x] Testes novos: 4 funções (11 casos) criados: T4.1 run rootless
      (--user 0, sem --publish, label sidecar, hardening AD-12), T4.2
      adoção de container conforme parado (start, sem recriação), T4.3
      rejeição parametrizada de 8 divergências (user ausente/errado,
      CapDrop ausente/parcial, SecurityOpt ausente/sem
      no-new-privileges, ReadonlyRootfs false, label sidecar ausente),
      T4.4 rejeição do container manual legacy; todos falharam antes do
      código (RED limpo: 11 failed, 46 passed)
- [x] Testes totais: alvo `tests/bootstrap/test_ai_memory_provision.py`
      57 executados, 57 passaram (GREEN); guardião T4.5
      (`downloads_verified_wrapper_and_restricts_container`) verde sem
      edição
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: `.venv/bin/pytest -m all` com PATH via `fnm env` →
      1098 passed, 1 skipped (plataforma), 7 failed = mesmas falhas de
      ambiente do baseline (nenhuma nova)
- [x] Fixture estendida de forma aditiva: o handler de `run` reflete as
      flags do comando no estado do container (publish, user, CapDrop,
      SecurityOpt, read-only, labels), como o Docker real; novos campos
      com defaults preservam o comportamento root dos testes existentes
- [x] Regressão incremental: sim
- [x] Commit: 0d941995

### Evidências (eng-software) — Task 5 (2026-11-05, glm-5.3-flash)
- [x] Testes novos: 6 funções do plano (20 casos) + 1 de verificação
      Running: T5.1 criação (loopback, duas redes na ordem run→connect,
      hardening, sem volume/privileged/user), T5.2 reutilização
      idempotente (pull estável 2, sem run/pull na segunda execução),
      T5.3 rejeição parametrizada de 14 divergências (imagem, publish
      fora do loopback/ausente, rede errada, sem internal, mount,
      privileged, user, label, Cmd, Entrypoint, CapDrop, SecurityOpt,
      ReadonlyRootfs; SEC-R2), T5.4 root sem comandos de proxy
      (guardião, já verde no RED por ser propriedade negativa),
      T5.5 pulls pelo digest pinado (nenhuma tag flutuante), T5.6 porta
      ocupada aborta antes do run do proxy (REV-R7), T5.7 proxy parado
      na reutilização aborta acionavelmente; RED: 19 failed, 1 passed
      (T5.4 guardião)
- [x] Testes totais: alvo `tests/bootstrap/test_ai_memory_provision.py`
      77 executados, 77 passaram (GREEN)
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: `.venv/bin/pytest -m all` com PATH via `fnm env` →
      1118 passed, 1 skipped (plataforma), 7 failed = mesmas falhas de
      ambiente do baseline (nenhuma nova)
- [x] Mudança de spec propagada (tests-as-spec, regra 4): T1.4
      (`rootless_second_run...`) pull_count 1 → 2, pois a Task 5
      aprovada introduz o pull do proxy por `_ensure_image`; a intenção
      do teste (segunda execução sem pull novo) permanece intacta.
      T4.1/T4.2 (testes da própria Construção) passam a filtrar o run
      do ai-memory, pois o fluxo passa a emitir também o run do proxy.
- [x] Fixture estendida de forma aditiva: estado próprio do proxy
      (imagem, bindings, user, hardening, labels, Entrypoint/Cmd,
      mounts, privileged, rede internal), handlers de image inspect/pull
      por referência, run por `--name`, `network connect` e inspect
      completo por nome
- [x] Regressão incremental: sim
- [x] Commit: aa7c5f7e

### Evidências (eng-software) — Task 6 (2026-11-05, glm-5.3-flash)
- [x] Testes novos: 4 funções (6 casos): T6.1 mcp_url canônica via
      publicação do proxy + hooks com AI_MEMORY_SERVER_URL sem /mcp +
      marker de URL gravado + sem menção a bridge, T6.2 probe inacessível
      em rootless desabilita MCP sondando SOMENTE a URL canônica (sem
      fallback bridge), T6.3 rejeição parametrizada de binding ausente/
      divergente/múltiplo no inspect do proxy (erro com rollback +
      reexecução, sem destruir), T6.4 guardião estático da allowlist do
      script e do repasse TCP puro (já verde no RED); RED: 5 failed,
      1 passed (T6.4 guardião)
- [x] Testes totais: alvo `tests/bootstrap/test_ai_memory_provision.py`
      83 executados, 83 passaram (GREEN); guardiões T6.5 do modo root
      (`uses_internal_bridge_url`, `falls_back_to_bridge`) verdes sem
      edição
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: `.venv/bin/pytest -m all` com PATH via `fnm env` →
      1124 passed, 1 skipped (plataforma), 7 failed = mesmas falhas de
      ambiente do baseline (nenhuma nova)
- [x] `_verify_proxy_running` passa a devolver o inspect do proxy para
      a resolução da URL; fixture ganha `proxy_effective_ports`
      (publicação efetiva desacoplada do PortBindings)
- [x] Regressão incremental: sim
- [x] Commit: 3b4761a6

### Evidências (sec) — revisão SEC-R1 (2026-11-05)
- [x] Roteiro manual (SEC-R1): 7 itens, 7 atendidos (CVE check manual
      por fontes oficiais; scanner local ausente — limitação RV-2)
- [x] Achados: 3 (RV-1..RV-3), 0 bloqueantes, 0 médios
- [x] Veredito: APTA; aguarda aprovação humana do pin (gate Task 2)

### Evidências (eng-software) — Task 7 (2026-11-05, glm-5.3-flash)
- [x] Testes novos: 2. T7.1 rollback rootless remove proxy (stop + rm
      antes do ai-memory) e as duas redes (publish só com marker de
      ownership; internal owned), volume preservado, contagens stop == 2,
      rm == 2, network rm == 2, ordem fixada por asserção; falhou antes
      do código (RED: ['ai-memory'] sem o proxy). T7.3 caracterização
      REV-R6 (Docker ausente orienta reexecução, sem stop/rm, estado do
      container preservado); passou de imediato, pois caracteriza
      comportamento produtivo já existente (o plano pedia cobertura,
      não código novo)
- [x] Testes totais: alvo `-k rollback` 5/5; arquivo
      `tests/bootstrap/test_ai_memory_provision.py` 85 executados,
      85 passaram (GREEN); guardiões T7.2 (`removes_runtime_but_
      preserves_data`, `removes_the_recorded_internal_bridge_endpoint`)
      verdes sem edição
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: `.venv/bin/pytest -m all` com PATH via `fnm env` →
      1126 passed, 1 skipped (plataforma), 7 failed = mesmas falhas de
      ambiente do baseline (nenhuma nova)
- [x] Fixture estendida de forma aditiva: handlers de stop/rm passam a
      distinguir o alvo pelo nome (proxy vs. ai-memory)
- [x] Pendência T3.5 (rollback da publish) cumprida nesta task
- [x] Regressão incremental: sim
- [x] Commit: 93c0b710

### Evidências (eng-software) — correção dos 12 testes (2026-11-06)
- [x] Decisão humana (Opção 1, vitor medina, 2026-11-05) aplicada:
      `port_is_in_use=lambda _host, _port: False` (padrão do arquivo)
      injetado nas 6 chamadas de `provision_ai_memory` dos 5 testes
      listados (12 casos com parametrize); testes de porta ocupada
      mantêm probes próprios
- [x] Alvo com o produto em pé: 12 passed, 0 failed (antes: 12 failed)
- [x] Suíte completa: 1131 passed, 1 skipped, 7 failed = baseline de
      ambiente (nenhuma nova)
- [x] Mudança de spec editada com aprovação humana (tests-as-spec,
      regra 5); registro em "## Perguntas (adicionais da Construção)"
- [x] Commits: af5a1472 (teste), 14456525 (docs)

### Evidências (eng-software) — Task 9 (2026-11-06, glm-5.3-flash)
- [x] Testes novos: 1 (`test_ai_memory_security_spec_sec22_table_
      uses_proxy_values`): tabela SEC-22 com veredito pass, link
      [Executar SEC-22], 8 entradas casadas com constantes/literais do
      código (imagem pinada composta, publicação loopback, duas redes,
      comando socat, CapDrop, SecurityOpt, read-only) e
      `verificarSec22()` presente no agregado
      `executarVerificacoesAiMemory` da fixture; RED confirmado
      (1 failed), GREEN 1/1
- [x] Testes totais: `-k security_spec` 3/3 (existentes verdes sem
      edição); arquivo 88 executados, 88 passaram
- [x] Análise estática: ruff → All checks passed
- [x] Suíte completa: 1132 passed, 1 skipped, 7 failed = baseline
      (nenhuma nova)
- [x] Fixture Groovy: `verificarSec22` lê TODOS os valores da tabela
      (spec-executavel: fixture não codifica valor à parte), valida
      pin por partes (@sha256, TAG, f-string de composição) + teste de
      pins do provision, publicação por recomposição host:porta:porta +
      política de binding, hardening, trechos de sem-volume/privileged
      da política e egress pelo README (padrão SEC-21)
- [x] Regressão incremental: sim
- [x] Commit: 50046ec0 (execução Concordion `seguranca` é da fase
      de Testes)

### Evidências (eng-software) — Task 10 (2026-11-06, glm-5.3-flash)
- [x] Diagramas C4 L1/L2/L3 regenerados (regra da Especificação do
      Produto ao superseder ADR): par ai-memory + proxy socat nas redes
      publish e internal, URL MCP pela publicação do proxy, fallback
      bridge restrito ao root; L1 menciona ADRs 0001–0013 com nota de
      supersession; gate de seleção do L3 preservado (nenhum componente
      repetido/padronizado adicionado)
- [x] Mudança documental sem impacto comportamental (skill TDD: skip
      para docs estáticos); testes estruturais existentes de docs:
      `tests/scaffold/test_mapa_produto.py` 34/34
- [x] Inspeção do diff: só os 3 diagramas; linhas ≤120 (3 corrigidas)
- [x] Suíte completa: 1132 passed, 7 failed = baseline (nenhuma nova;
      rodada antes do encurtamento mecânico de 4 linhas de docs, sem
      mudança de conteúdo testável)
- [x] Commit: f23ada7e

### Evidências (eng-software) — Task 11 (2026-11-06, glm-5.3-flash)
- [x] README atualizado na seção ai-memory: proxy socat com imagem
      pinada puxada automaticamente em rootless (sem ação user-space
      nova), container sem publicação direta nas redes exclusivas,
      fallback bridge restrito ao root; rollback remove proxy e as duas
      redes; tabela de dependências sem mudança de pré-requisitos
      (confirmação registrada)
- [x] Frases guardadas pelas fixtures de segurança preservadas (volume,
      marcadores, "dado sensível", comando de rollback, "sem rota de
      saída padrão")
- [x] Linha pré-existente da tabela com 201 colunas reescrita para ≤120
      (correção mecânica, conteúdo mantido; registro nesta evidência)
- [x] Suíte completa: 1132 passed, 1 skipped, 7 failed = baseline
      (nenhuma nova); arquivo de provision 88/88
- [x] Commit: 629cfd81

### Evidências (eng-software) — Task 8 (2026-11-05, glm-5.3-flash)
- [x] Testes novos: 2. T8.1 presença da ADR-0013, seção Asserções
      executáveis, Adr0013Fixture registrada no `build.gradle` e ADR-0008
      com Status "Superseded por ADR-0013"; T8.2 autocontenção (regex
      proíbe identificadores internos do plano na ADR); ambos falharam
      antes dos artefatos (RED limpo)
- [x] Artefatos: `docs/adr/0013-ai-memory-rootless-sidecar.md` (autocontida,
      identificação humana pelo git user.name: vitor medina);
      `src/test/groovy/Adr0013Fixture.groovy` (lê valores da spec, sem
      duplicar literais); `build.gradle` com Adr0013Fixture na lista
      `seguranca`; ADR-0008 superseded com nota de supersession
- [x] Extensão de spec registrada (tests-as-spec, regra 4): entrada
      ("0013", "Adr0013Fixture", ("A13-01", "A13-02")) adicionada à
      parametrização de `test_mcp_adrs_execute_spec_tables_through_
      their_fixtures`; casos existentes (0006, 0008) sem edição
- [x] Guardiões: `test_ai_memory_security_spec_and_adr_declare_executable_
      assertions` (glob 0008 único) verde sem edição; testes de infra
      parametrizados por ADR numerada passam a cobrir 0013
- [x] Testes totais: guardiões novos verdes; alvo combinado
      bootstrap + concordion_infra: 108 passed, 13 failed (12 =
      interferência de ambiente documentada, ver pergunta; 1 = gradle
      ausente, baseline)
- [x] Análise estática: ruff nos arquivos da task → All checks passed
      (F841 pré-existente em tests/agents/test_smart_planner.py,
      arquivo fora do diff, não tratado nesta task)
- [x] Suíte completa: adiada ao fechamento da pendência registrada em
      "## Perguntas" (as 12 falhas de probe de porta distorcem o
      veredito da suíte)
- [x] Commit: 2ef2f0f5

## Evidências de Testes — REVISÃO DA CONSTRUÇÃO

### Evidências (rev)
- [x] Artefato lido: `plan/2026-11-04-ai-memory-rootless-sidecar.md`
      (completo, 1990 linhas) + diffs dos commits da construção
      (a66b3b52..24ea5ae5)
- [x] Plano ou insumos originais recebidos consultados: sim (D1-D4,
      P-SEC1 decidida, AD-1..AD-12, SEC-R1..R10, plano de testes do
      qa, decisão humana dos 12 testes)
- [x] Checklist integrativo: 10 dimensões verificadas (consistência
      código ↔ plano; P-SEC1 nos dois containers em código e máquina
      real; segurança SEC-R1..R10; cobertura de testes ↔ requisitos;
      guardiões sem edição; docs ↔ Especificação do Produto e
      Especificação de spec; ADR/supersession/SEC-22/C4/README;
      aderência ao plano; cobertura total do escopo; contradições e
      lacunas)
- [x] Achados encontrados: 4 total, 0 bloqueantes, 0 médios
      (REVC-1..REVC-4, todos Baixa)
- [x] Verificações pontuais executadas: `.venv/bin/pytest
      tests/bootstrap/test_ai_memory_provision.py` (88 passed com o
      produto em pé); `.venv/bin/ruff check` nos dois arquivos (All
      checks passed); comparação AST das funções de teste
      a66b3b52^ ↔ HEAD (nenhuma função antiga alterada); `git show
      af5a1472` (edição dos 12 = Opção 1 aprovada, 6 inserções em 5
      funções); `docker inspect` dos dois containers e das duas redes
      (hardening, binding único loopback, exclusividade); busca textual
      de autocontenção da ADR-0013; largura de linhas dos artefatos
      editados

### Evidências (rev — segunda rodada, 2026-11-07)
- [x] Artefato lido: `plan/2026-11-04-ai-memory-rootless-sidecar.md`
      (Escopo, AD-12, Task 5, Revisão da Construção, Evidências,
      Registros de trabalho, Histórico) + diffs `git show e7e1a504
      38cd2713` e `git log 0e576fd0..HEAD`
- [x] Plano ou insumos originais recebidos consultados: sim (P-SEC1/AD-12,
      T5.2, verificação pontual REVC-R8 acordada)
- [x] Checklist integrativo: 8 dimensões verificadas (fidelidade TDD dos
      dois fixes; efeitos colaterais do parser de bloco multilinha e da
      extração de tar; cobertura de testes ↔ causa raiz; evidências
      reais ↔ máquina; sem regressão ↔ baseline; REVC-R8 ↔
      AD-12/P-SEC1; documentação do plano ↔ código)
- [x] Achados encontrados: 3 total, 0 bloqueantes, 0 médios (REVC-5,
      REVC-6, REVC-7, todos Baixa)
- [x] Verificações pontuais executadas: `stat` do jspawnhelper e do
      bin/java (0755); bloco `bootstrap-path` do `~/.bashrc` (5
      entradas); `bash -ic` resolvendo pwsh 7.4.6, gitleaks 8.24.2,
      java 21.0.6 e Gradle 8.10.2; `.venv/bin/pytest` alvo dos fixes
      (14 + 4 passed); `git log -S` do texto da REV-R8 no AD-12
      (commit 29f71f5c); `awk` de largura de linhas (3 linhas > 120
      colunas vindas do commit 0d262d51)

### Evidências (rev — terceira rodada, 2026-11-14)
- [x] Artefato lido: `plan/2026-11-04-ai-memory-rootless-sidecar.md`
      (Revisão da Construção, Evidências TESTES, Registros, Histórico)
      + `git show 6d241548 a6c27852 77310f54` + diff `8a917def..HEAD`
- [x] Plano ou insumos originais recebidos consultados: sim (decisão
      humana de resolver o baseline; baseline registrado desde a Task 1;
      `AGENTS.md` rev = SEM INSTRUÇÕES; spec
      `docs/testes-por-especialidade.md` intocada no diff)
- [x] Checklist integrativo: 8 dimensões verificadas (fidelidade causa
      raiz ↔ correção nas 3 famílias; amenização de teste; TDD RED →
      GREEN; efeitos colaterais conftest/_node_environment/stderr
      doc_extract/.deb user-space; premissas de ambiente ↔ registro;
      suíte ↔ registro do eng-software; docs/spec ↔ regra do repo;
      contradições/lacunas)
- [x] Achados encontrados: 5 total, 0 bloqueantes, 1 médio (REVC-8;
      REVC-9..12 Baixa)
- [x] Verificações pontuais executadas: `.venv/bin/pytest -m all` via
      `bash -ic` (1152 passed, 0 failed, 1 skipped requires_windows, 31
      deselected, 171s); guardiões `tests/bootstrap` +
      `tests/product_tests/test_concordion_spec_infra.py` (251 passed,
      7,5s); ruff nos seis arquivos tocados (All checks passed); RED
      reproduzido no pai 8a917def (browser_runtime:
      ModuleNotFoundError em execução; doc_extract: stderr do fluxo de
      falha sem "artefato" com docling fake exit 2); busca por
      LD_LIBRARY_PATH/chromium-deps nos consumidores e guardiões
      (test_local_model_server.py:603 verifica string do comando; skill
      doc-extract sem referência à mensagem); diff
      `8a917def..HEAD -- docs/ testes-produto/ README.md` vazio

## Evidências de Testes — TESTES

Executor: qa, 2026-11-07, modelo zai-coding-plan/glm-5.3-flash. Avaliação do
conjunto acumulado do ciclo em HEAD 79722c6b (31 commits desde o baseline
29f71f5c). Ambiente: WSL Ubuntu 24.04, Docker rootless 29.9.3, produto de pé
durante toda a fase (ai-memory healthy + ai-memory-proxy, StartedAt
2026-11-06T23:12:42Z, sem restart). PATH/JAVA_HOME/fnm exportados conforme
briefing do devflow. Esta fase não corrige falhas: achados registrados para
roteamento do devflow.

### Evidências (qa) — agregador testes-produto

- Comando: `.venv/bin/python testes-produto`, conforme a spec
  `docs/testes-por-especialidade.md`. Saída JSON completa (saída única,
  quebra de linha apenas para caber no artefato):

```json
{
  "status": "fail",
  "findings": [
    {
      "severity": "bloqueante",
      "tool": "pytest",
      "message": "end.py 77 4 95% 19, 61, 285-287 src/opencode_config/product_tests/concordion.py 83 11 87% 44, 59-60, 108, 116, 137, 156, 179, 195-196, 204 src/opencode_config/product_tests/interface.py 71 9 87% 29, 31, 52, 81, 92-93, 96, 103, 114 src/opencode_config/product_tests/process.py 72 6 92% 108-111, 119, 161 src/opencode_config/product_tests/runner.py 32 1 97% 18 src/opencode_config/product_tests/security.py 134 21 84% 25, 29-30, 45, 55, 62, 66, 69, 103, 108, 131, 159, 171, 188, 208, 211-212, 225, 243, 297-299 testes-produto/__main__.py 10 10 0% 3-18 ------------------------------------------------------------------------------------ TOTAL 4677 642 86% Required test coverage of 70% reached. Total coverage: 86.27% =========================== short test summary info ============================ FAILED tests/cli/test_browser_test.py::test_browser_test_runs_real_playwright_script FAILED tests/cli/test_doc_extract.py::test_doc_extract_with_empty_pdf_returns_failure FAILED tests/cli/test_svgtoimage.py::test_svgtoimage_generates_png_with_correct_dimensions FAILED tests/cli/test_svgtoimage.py::test_svgtoimage_returns_markdown_path - ... FAILED tests/cli/test_svgtoimage.py::test_svgtoimage_output_is_valid_json - j... FAILED tests/product_tests/test_concordion_spec_infra.py::test_render_adr_specs_task_derives_every_numbered_adr_spec FAILED tests/skills/test_web_research.py::test_published_crwl_examples_execute = 7 failed, 1133 passed, 1 skipped, 31 deselected, 1 warning in 161.12s (0:02:41) ="
    },
    {
      "severity": "bloqueante",
      "tool": "PSScriptAnalyzer",
      "message": "pwsh ausente; instale PowerShell Core em user-space"
    },
    {
      "severity": "bloqueante",
      "tool": "gradle",
      "message": "FAILURE: Build failed with an exception. * What went wrong: A problem occurred starting process 'Gradle build daemon' * Try: > Run with --stacktrace option to get the stack trace. > Run with --info or --debug option to get more log output. > Run with --scan to get full insights. > Get more help at https://help.gradle.org."
    },
    {
      "severity": "bloqueante",
      "tool": "gitleaks",
      "message": "ferramenta ausente; instale em user-space"
    },
    {
      "severity": "bloqueante",
      "tool": "gradle",
      "message": "FAILURE: Build failed with an exception. * What went wrong: A problem occurred starting process 'Gradle build daemon' * Try: > Run with --stacktrace option to get the stack trace. > Run with --info or --debug option to get more log output. > Run with --scan to get full insights. > Get more help at https://help.gradle.org."
    }
  ]
}
```

- Resultado: exit 1, `status: "fail"`, 5 findings bloqueantes:
  1. pytest: `7 failed, 1133 passed, 1 skipped, 31 deselected, 1 warning in
     161.12s`; cobertura TOTAL 86% (86.27%, ≥ 70%).
  2. PSScriptAnalyzer: `pwsh ausente; instale PowerShell Core em
     user-space`.
  3. gradle backend: Concordion backend com
     `A problem occurred starting process 'Gradle build daemon'`.
  4. gitleaks: `ferramenta ausente; instale em user-space`.
  5. gradle seguranca: Concordion segurança com a mesma falha do daemon.
- FAILED de pytest (os 7, nomes completos):
  `tests/cli/test_browser_test.py::test_browser_test_runs_real_playwright_script`,
  `tests/cli/test_doc_extract.py::test_doc_extract_with_empty_pdf_returns_failure`,
  `tests/cli/test_svgtoimage.py::test_svgtoimage_generates_png_with_correct_dimensions`,
  `tests/cli/test_svgtoimage.py::test_svgtoimage_returns_markdown_path`,
  `tests/cli/test_svgtoimage.py::test_svgtoimage_output_is_valid_json`,
  `tests/product_tests/test_concordion_spec_infra.py::test_render_adr_specs_task_derives_every_numbered_adr_spec`,
  `tests/skills/test_web_research.py::test_published_crwl_examples_execute`.
- Diagnóstico por finding (hipóteses de causa registradas; qa não corrige):
  - pytest (finding 1): as 7 falhas são as mesmas do baseline de ambiente
    do ciclo (playwright/Chromium em browser_test e svgtoimage, docling em
    doc_extract, rede externa em web_research, gradle em concordion_infra).
    Contagem coerente com o Histórico (1131 → 1132 → 1133 passed conforme
    testes novos entraram; 7 failed estável desde a Task 2). Falha de teste
    NOVA do ciclo: nenhuma. Confirmado por execução isolada de
    `test_render_adr_specs_task_derives_every_numbered_adr_spec`
    (`.venv/bin/pytest <teste> -q`: 1 failed in 4.03s): o erro reproduz
    exatamente o finding de gradle (abaixo), não é regressão do ciclo.
  - gradle (findings 3 e 5): gradle 8.10.2 presente em user-space
    (`~/.local/share/gradle/bin/gradle`) com Temurin 21.0.6
    (`gradle --version` ok). O launcher roda, mas o fork do daemon falha:
    `gradle help --no-daemon --stacktrace` → `Could not start
    '/home/vitor/.local/share/jdk/bin/java' ... error=13, Permission
    denied` (diretório de daemon `~/.gradle/daemon/8.10.2` sem nenhum log
    escrito). Causa raiz registrada: no JDK instalado pelo bootstrap, só
    `bin/java` tem bit de execução (`java` = `-rwxr-xr--`; os outros 28
    binários de `bin/`, inclusive `javac`, e `lib/jspawnhelper` =
    `-rw-r--r--`; `javac -version` direto falha com Permission denied).
    Todo fork partindo de um processo Java exige `lib/jspawnhelper`
    executável: sem isso, nenhum `ProcessBuilder` de um JVM funciona, o que
    derruba o daemon do gradle e o próprio `renderAdrSpecs` do teste
    concordion_infra. Origem no código do produto: `install_java`
    (`src/opencode_config/bootstrap/installers/core.py`) chama
    `_install_user_archive` com `executable_names={"java", "java.exe"}`, e
    `_make_executable` aplica `S_IXUSR | S_IXGRP` só a esses nomes; no
    Linux o JDK precisa de `bin/*` e `lib/jspawnhelper` executáveis.
    Correção é do eng-software (código do instalador) e exige reinstalar o
    JDK user-space (ou equivalente) para destravar os dois findings de
    gradle e a falha de concordion_infra.
  - PSScriptAnalyzer e gitleaks (findings 2 e 4): confirmado `command -v`
    sem resultado para `pwsh` e para `gitleaks`. Ferramentas ausentes
    desta máquina; instalação user-space é ação do humano, com instrução
    já emitida pelos próprios findings (premissa P-D da especificação).
- Suíte meta (`testes-produto/tests/`): não aplicável neste ciclo, pois
  nenhum script de suíte mudou (ver CA-6).

### Evidências (qa) — roteiros manuais M1..M8 (inspeção somente leitura)

- M1 Migração real do estado manual: APROVADO. `docker inspect` ai-memory:
  `User=0`, CapDrop `[ALL]`, SecurityOpt `no-new-privileges`,
  `ReadonlyRootfs=true`, rede `ai-memory-internal`, sem PortBindings,
  labels `ai-memory:managed` + `host-policy:sidecar`, mount único bind
  `/data` RW. Proxy: imagem pinada
  `alpine/socat@sha256:f99efbac...amd64`, User vazio, CapDrop ALL,
  no-new-privileges, ReadonlyRootfs, restart `unless-stopped`, publish
  `127.0.0.1:49374->49374/tcp`, Entrypoint `[socat]`, Cmd repasse
  `TCP-LISTEN:49374,fork,reuseaddr TCP:ai-memory:49374`, sem mounts,
  label `ai-memory:managed`. Redes: `ai-memory-internal` Internal=true com
  exatamente `{ai-memory, ai-memory-proxy}`; `ai-memory-publish`
  Internal=false com exatamente `{ai-memory-proxy}`. Dados em
  `~/.local/share/ai-memory` com dono vitor e modo 0700. Ambos os
  containers running (ai-memory healthy), StartedAt idêntico, sem restart
  durante a fase.
- M2 End-to-end do MCP: APROVADO. `GET http://127.0.0.1:49374/mcp` → HTTP
  405 (padrão de vivo). `~/.config/opencode/opencode.json` declara
  `mcp.ai-memory` `{type: remote, url: http://127.0.0.1:49374/mcp,
  enabled: true}` (URL canônica). Wrapper `ai-memory --version` = 3.3.3;
  `ai-memory status` funcional via proxy (server 2.4.1, 434 páginas,
  db ok; warning de versão maior é informativo).
- M3 Verificações de segurança em máquina real: APROVADO pelo sec
  (2026-11-07; evidências em "Evidências (sec) — M3"). Todas as
  verificações executáveis nesta fase passaram; listener residual
  pós-rollback e teste ativo da bridge default ficam acoplados ao M5
  (decisão devflow), conforme detalhado na subseção do sec.
- M4 Idempotência real: APROVADO. Estado antes/depois capturado
  (`/tmp/opencode/m4/antes.txt`; diff vazio): mesmos IDs de container
  (ai-memory 3d957a0bdc02, proxy ee2f3c99c685), mesmos Created
  (2026-11-05T23:50:13Z e :25Z) e StartedAt, mesmas redes, mesmos digests
  (ai-memory 5ce8700b...amd64 + índice db5103a...; socat f99efbac...amd64
  + índice 466c8a03...). Bootstrap
  `./scripts/bootstrap_repo/configurar-repo.sh --yes` com exit 0
  (log `/tmp/opencode/m4/bootstrap-run.log`): sem recriação, sem restart,
  sem pull; log mostra só inspects e validações.
- M5 Rollback real rootless (funcional): APROVADO pelo sec (2026-11-07,
  janela destrutiva autorizada pelo humano; evidências em
  "Evidências (sec) — M5"). Rollback removeu proxy antes do servidor,
  as redes owned e o listener (verificação acoplada: nenhum residual),
  preservou os dados (458/854 páginas e 737 sessões iguais ao
  baseline); re-provisionamento exit 0, par de pé com hardening AD-12
  intacto e bridge default bloqueada no teste ativo. Downtime ≈ 3min47s.
- M6 Inspeção dos diagramas C4: APROVADO. `docs/diagrams/`: l1, l2 e l3
  com exatamente um fence Mermaid cada; L1 cita o proxy sidecar e a frase
  da correção REVC-4 ("URL pelo loopback; fallback bridge só no root");
  L2 cita proxy socat e as redes publish e internal; L3 cita proxy socat,
  as duas redes e preserva o gate de seleção.
- M7 Checklist documental: APROVADO. Plano contém a seção "Revisão SEC-R1"
  arquivada (análise da imagem, veredito APTA) e a aprovação humana do pin
  registrada ("APROVADO pelo humano em 2026-11-05"; linha de Registros de
  trabalho "Gate da Task 2 aprovado").
- M8 README (Task 11): APROVADO. Seção "ai-memory" do README fiel ao
  desenho: pull automático do proxy pinado sem ação user-space nova; rede
  internal sem rota de saída; publish só `127.0.0.1:49374`; fallback
  bridge só no modo root; rollback preserva o volume; marcador
  `.bootstrap-mcp-url` em `~/.local/state/ai-memory`.

### Evidências (sec) — M3: Verificações de segurança em máquina real (2026-11-07, glm-5.3)

Roteiro do sec (itens 2 e 3 da seção "Roteiro manual de segurança"),
executado por inspeção somente leitura: nenhum container criado,
removido ou reiniciado; `docker exec` usado apenas para as provas de
egress dentro do próprio ai-memory.

Resultado por verificação:

- Listener no host: APROVADO. `ss -tlnp` mostra somente
  `127.0.0.1:49374` (rootlesskit, pid 357); nenhum bind em `0.0.0.0`
  ou `[::]`. Probe `GET /mcp` do host → HTTP 405 (vivo, padrão).
- Proxy (`docker inspect ai-memory-proxy`): APROVADO.
  - Imagem pinada exata:
    `alpine/socat:latest@sha256:f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba`
    (SEC-R1).
  - SEC-R2 em máquina real: `Entrypoint ["socat"]`,
    `Cmd ["TCP-LISTEN:49374,fork,reuseaddr","TCP:ai-memory:49374"]` —
    repasse exato do desenho.
  - AD-12/P-SEC1: `Privileged=false`, `CapAdd=null`,
    `CapDrop=["ALL"]`, `SecurityOpt=["no-new-privileges"]`,
    `ReadonlyRootfs=true`, `Tmpfs=null`, `Mounts=[]`.
  - Usuário: `Config.User` vazio (resolução do REV-R8).
  - Publicação: somente `127.0.0.1:49374:49374` (solicitada e efetiva).
  - Redes: `ai-memory-publish` (NetworkMode) + `ai-memory-internal`;
    `RestartPolicy=unless-stopped`; Running.
- Servidor (`docker inspect ai-memory`): APROVADO.
  - Imagem pinada exata
    `akitaonrails/ai-memory:latest@sha256:5ce8700b2d0a5243370a544c805f86c32d19aaca2251ecae32d66c09d221ef6e`
    (ADR-0008).
  - `User="0"` (rootless), `PortBindings={}` (sem publicação),
    `NetworkMode=ai-memory-internal`, Networks só internal.
  - AD-12/P-SEC1: `CapDrop=["ALL"]`, `no-new-privileges`,
    `ReadonlyRootfs=true` com bind único `/data` (rw) do diretório do
    usuário.
  - Labels `managed`/`sidecar`; Running; Health=healthy.
- Redes: APROVADO. `ai-memory-internal` com `Internal=true` e
  exatamente `{ai-memory, ai-memory-proxy}`; `ai-memory-publish` com
  `Internal=false` e exatamente `{ai-memory-proxy}`; markers de
  ownership presentes.
- Egress do ai-memory ausente: APROVADO. `/proc/net/route` dentro do
  container mostra somente a subnet da bridge (172.18.0.0/16), sem
  rota default; DNS externo bloqueado (`getent hosts example.com`
  falha); DNS interno da rede funciona (`ai-memory` → 172.18.0.2).
- Dados: APROVADO. `~/.local/share/ai-memory` modo 0700, dono
  vitor(1000).
- Bridge default sem acesso ao serviço: PARCIAL (topológico). A bridge
  default está vazia (nenhum container) e o isolamento inter-bridge é
  garantia nativa do Docker; o teste ativo (subir container de teste)
  exige criar container, proibido nesta fase. Fica acoplado ao M5.
- Listener residual pós-rollback: PENDENTE, acoplado ao M5 (rollback é
  destrutivo, decisão do devflow); verificação pertence a este roteiro
  e será executada na janela do M5.

Achados: nenhum novo (0 bloqueantes, 0 médios, 0 baixos).

Observação informativa (M3-OBS, sem ação): markers de ownership
`.bootstrap-network-created`/`.bootstrap-publish-network-created` com
modo 0644; o diretório pai é 0700 do usuário e o conteúdo ("created")
não é sensível.

Veredito M3: APROVADO, com as duas pendências acopladas ao M5
devidamente registradas.

### Evidências (sec) — M5: rollback real rootless + verificações acopladas (2026-11-07, glm-5.3)

Janela destrutiva autorizada pelo humano em 2026-11-07 (roteiro
encaminhado pelo devflow ao sec). Logs completos:
`/tmp/opencode/m5-rollback.log` e `/tmp/opencode/m5-bootstrap.log`.

Sequência e janela (timestamps UTC):

- 17:46:36 baseline: servidor 2.4.1 de pé via proxy; 458 páginas
  (854 versões), 737 sessões, 35.458 observações.
- 17:47:08→17:47:13 rollback (`.venv/bin/opencode-bootstrap
  --rollback-ai-memory`) exit 0; o log mostra proxy inspecionado antes
  do servidor (ee2f3c99 → 3d957a0b), redes owned removidas com markers
  respeitados, "Rollback concluído; o volume de dados foi preservado."
  e `opencode.json` filtrado (MCP desprovisionado).
- 17:47:25 JANELA: `ss -tlnp | grep 49374` vazio e conexão a
  127.0.0.1:49374 recusada → **verificação acoplada (b) listener
  residual: AUSENTE**; `docker ps -a` vazio; redes só bridge/host/none;
  dados 0700 vitor(1000) intactos (db, hook-spool, logs).
- 17:47:41→17:51:02 re-provisionamento
  (`./scripts/bootstrap_repo/configurar-repo.sh --yes`) exit 0;
  servidor novo `a1ed1c38` healthy às 17:50:54; proxy novo `4ec360c6`
  às 17:50:59 (run com `--cap-drop ALL --security-opt no-new-privileges
  --read-only`, publish `127.0.0.1:49374:49374`, imagem pinada
  f99efbac, connect à internal); hooks reinstalados; MCP reabilitado.
  Downtime total ≈ 3min47s (acima da estimativa de 1-2 min; inclui a
  sincronização completa dos harnesses pelo bootstrap).
- 17:51:26 estado final: par de pé (healthy); listener só em
  127.0.0.1:49374 (rootlesskit); probe `GET /mcp` → HTTP 405; redes
  exclusivas (internal true: {ai-memory, ai-memory-proxy}; publish
  false: {ai-memory-proxy}); hardening AD-12 intacto nos dois
  (CapDrop ALL, no-new-privileges, ReadonlyRootfs, Privileged false;
  servidor `User=0`); `ai-memory status`: 458 páginas (854), 737
  sessões, 35.462 observações — páginas/sessões idênticas ao baseline
  (observações +4 pelo uso da sessão; nenhuma perda).
- **Verificação acoplada (a) teste ativo da bridge default: BLOQUEADO
  conforme esperado.** Container efêmero `--rm --network bridge`
  (imagem socat já local): `wget` para `http://172.17.0.1:49374`
  (gateway da default) → GATEWAY_EXIT=1, "Connection refused"
  (listener somente no loopback do netns do usuário); `wget` para
  `http://172.18.0.2:49374` (servidor na internal) → INTERNAL_EXIT=1
  (isolamento inter-bridge). Primeira tentativa com `${PIPESTATUS}`
  falhou por sintaxe bash em busybox ash; refeita com `$?` (POSIX),
  sem impacto no veredito.

Achados: nenhum (0 bloqueantes, 0 médios, 0 baixos).

Veredito M5: APROVADO. Estado final: par `ai-memory` +
`ai-memory-proxy` de pé, dados preservados, postura de segurança
intacta. Com M3 e M5 concluídos, todos os itens do roteiro manual de
segurança do sec (itens 1 a 3) estão executados e aprovados.

### Verificação dos cenários automatizados do ciclo

- Alvo bootstrap com o produto em pé: `.venv/bin/pytest
  tests/bootstrap/test_ai_memory_provision.py`: 61 funções de teste, 89
  casos, todos passed em 1.29s (33 cenários novos T1.1..T9.3 + casos
  antigas; coerente com a Revisão da Construção).
- Guardiões e scripts de suíte sem edição no ciclo:
  `git diff --stat 29f71f5c..HEAD -- testes-produto/
  docs/testes-por-especialidade.md` vazio; a não-edição de funções de
  teste antigas foi certificada pelo rev (comparação AST) na Revisão da
  Construção.
- Concordion das listas backend e seguranca (A13-01, A13-02, SEC-22 e
  fixtures): NÃO EXECUTADOS nesta máquina; bloqueados pelo finding de
  gradle (daemon não inicia; causa raiz no instalador do JDK). Destravam
  após a correção do `install_java` e reinstalação user-space do JDK.

### Veredito por critério de aceite

- CA-1 Suíte local completa verde: NAO ATENDIDO. 7 failed, todos do
  baseline de ambiente (nenhuma falha nova do ciclo); 1133 passed; 1
  skipped declarado.
- CA-2 30 unit novos + 7 guardiões: ATENDIDO. Alvo bootstrap com 89 passed
  incluindo os 33 cenários novos; guardiões verdes sem edição.
- CA-3 backend sem violações; cobertura ≥ 70%: PARCIAL. Ruff e shellcheck
  sem finding; cobertura 86.27% ≥ 70%; PSScriptAnalyzer bloqueado por
  pwsh ausente.
- CA-4 Concordion backend pass: BLOQUEADO. Daemon do gradle não inicia
  (JDK sem `+x` no `jspawnhelper`; causa raiz no `install_java`).
- CA-5 segurança pass (gitleaks, pip-audit, bandit, Concordion):
  BLOQUEADO. Gitleaks ausente; Concordion segurança parado no mesmo
  gradle; pip-audit e bandit sem finding.
- CA-6 agregador exit 0; scripts de suíte sem mudança: NAO ATENDIDO no
  agregador (exit 1 com 5 findings); a parte "scripts sem mudança" está
  atendida (diff vazio).
- CA-7 Roteiros manuais M1..M8: PARCIAL. M1, M2, M4, M6, M7 e M8
  aprovados; M3 pendente (sec, instância própria); M5 pendente (conflito
  operacional registrado).
- CA-8 Estado final provisionado e funcional: ATENDIDO. Produto de pé
  durante toda a fase; MCP ativo via proxy; dados preservados (0700).

### Checklist de evidências (qa)

- [x] Plano de testes: 33 cenários novos + 3 asserções Concordion + 7
      guardiões + 8 roteiros manuais (planejados em 2026-11-04).
- [x] Testes executados: agregador (exit 1); pytest final 1133 passed,
      7 failed de baseline, 1 skipped declarado; alvo bootstrap isolado
      89 passed; M1, M2, M4, M6, M7, M8 aprovados.
- [x] Cobertura: 86.27% (≥ 70%), estável com o baseline.
- [ ] Cenários não cobertos nesta máquina: Concordion backend e seguranca
      (gradle bloqueado); PSScriptAnalyzer (pwsh ausente); gitleaks
      (ausente); M3 (sec); M5 (conflito operacional); modo root real
      (PA-2, fora do ciclo).

### Evidências (eng-software) — correção do jspawnhelper (2026-11-07, glm-5.3-flash)

- [x] Causa raiz confirmada em código: `_extract_archive` gravava os
      arquivos de tar com `open("wb")` (umask), ignorando os bits de
      execução declarados; `_install_user_archive` compensava só em
      `bin/java` (`_make_executable`), deixando `lib/jspawnhelper` em
      0644 e quebrando todo fork de JVM.
- [x] Testes novos (TDD, RED→GREEN): extração replica exatamente os
      bits de execução declarados pelo tar (0755→x; 0644→sem x);
      `install_java` repara instalação existente quebrada na
      reexecução; `jdk_installation_is_broken` detecta jspawnhelper sem
      exec (0644 quebrado, 0755 ok, ausente e sem instalação não são
      quebra); `run_bootstrap` marca java PRESENT como ERROR e
      reinstala quando a instalação user-space está quebrada. RED: 3
      failed + 1 ImportError confirmados antes do código.
- [x] Testes totais: arquivos tocados 48/48; suíte de bootstrap
      216 passed; suíte completa `.venv/bin/pytest -m all` 1137 passed,
      7 failed de ambiente (baseline), nenhuma nova; ruff limpo.
- [x] Verificação real (máquina, WSL): bootstrap detectou a quebra
      ("Instalação do JDK quebrada: lib/jspawnhelper sem bit de
      execução"), reinstalou o JDK; `~/.local/share/jdk/lib/
      jspawnhelper` passou de `rw-r--r--` para `-rwxr-xr-x` (0755);
      prova de fork via jshell/ProcessBuilder imprimiu `fork-ok`;
      `jshell 21.0.6` carrega.
- [x] Commit: e7e1a504

### Evidências (eng-software) — bloco bootstrap-path acumulativo (2026-11-07, glm-5.3-flash)

- [x] Causa raiz confirmada (bug pré-existente, fora do escopo sidecar,
      bloqueia o agregador): `ensure_path_entry` persistia o caminho no
      profile via `update_marked_block` com UMA linha `export PATH`;
      cada instalação portátil (pwsh, gitleaks, java, gradle) sobrescrevia
      o bloco inteiro e só a última ferramenta do run sobrevivia.
      Windows não é afetado (persistência via registro do usuário,
      que acumula).
- [x] Fenômeno explicado: este bug é a causa do sumiço recorrente de
      binários portáteis já observado no ciclo — shell novo não
      resolvia as ferramentas apagadas, o detector as via ausentes e
      o bootstrap reinstalava do zero (download completo), repetindo o
      ciclo. Foi a origem das ausências de pwsh e gitleaks nos
      findings do qa no agregador. Evidência real do estado quebrado:
      bloco do `~/.bashrc` continha só `gradle/bin`; `bash` novo não
      resolvia pwsh nem gitleaks.
- [x] Correção (TDD, RED→GREEN): o bloco `bootstrap-path` acumula —
      preserva as entradas existentes na ordem de inserção, acrescenta
      a nova apenas quando ausente (mesma regra de comparação do PATH
      do processo), idempotente, sem reordenar; PATH do processo
      inalterado; Windows inalterado. Nova `marked_block_content` em
      `lib/config.py` lê o bloco sem os marcadores. Teste novo cobre
      três ferramentas no mesmo profile (acúmulo + idempotência +
      estabilidade).
- [x] Testes: alvo 2/2 (novo + guardião de idempotência existente);
      installers + shared_lib 57/57; bootstrap + lib 261 passed;
      suíte completa `.venv/bin/pytest -m all` 1138 passed, 7 failed
      de ambiente (baseline), nenhuma nova; ruff limpo.
- [x] Verificação real: bootstrap reexecutado; bloco do `~/.bashrc`
      passou a listar as cinco entradas (fnm node, ~/.local/bin, pwsh,
      gitleaks, gradle/bin); shell novo resolve pwsh (PowerShell
      7.4.6), gitleaks (8.24.2), java e gradle. Observação: `bash -lc`
      não lê o bloco porque o `.bashrc` do Ubuntu retorna cedo em
      shells não interativos (guard clause em `$-`); a verificação
      fiel do shell do usuário usa `bash -ic`, que lê o bloco
      completo.
- [x] Commits: 38cd2713 (código), docs do plano (commit próprio)

### Evidências (eng-software) — correção das fixtures Concordion da lista seguranca (2026-11-07, glm-5.3-flash)

- [x] Decisão humana (vitor medina, aprovada em conversa e repassada
      pelo orquestrador): nos PONTOS DE USO a fixture exige a
      REFERÊNCIA à constante (mantendo as constanteContem que validam o
      valor da spec) e as checagens de PROSA contra o README usam
      comparação com espaços colapsados; checagens contra CÓDIGO seguem
      exatas.
- [x] Adr0013Fixture (501c9174): A13-01 exigia o literal
      `"ai-memory-proxy"` em `_run_proxy` e no teste de criação, e
      A13-02 exigia a URL MCP literal no bootstrap; o código usa
      AI_MEMORY_PROXY_NAME e AI_MEMORY_MCP_URL. Pontos de uso agora
      exigem as referências; socat e detecção rootless alinhados ao
      mesmo princípio (constanteContem das partes + uso de
      AI_MEMORY_PROXY_SOCAT_COMMAND e _ROOTLESS_SECURITY_OPTION).
- [x] SegurancaFixture (ed8ba5a6): novo `contémNormalizado` (colapsa
      `\s+` dos dois lados, semântica de texto renderizado) aplicado às
      checagens de prosa contra o README da SEC-21 e SEC-22 (a frase
      "sem rota de saída padrão" quebra por word-wrap de 120 colunas);
      checagens contra código seguem exatas.
- [x] TERCEIRO desalinho da mesma família, descoberto na validação
      local desta correção e corrigido no MESMO princípio aprovado:
      SEC-06 exigia a substring `docker, "pull", AI_MEMORY_IMAGE`, que
      deixou de existir quando o pull foi parametrizado em
      `_ensure_image` (Task 5); agora exige `docker, "pull", reference`
      no ponto de uso e a chamada `_ensure_image(docker,
      AI_MEMORY_IMAGE` com a constante. Sem essa correção a 3ª
      execução falharia no agregador. Registrada em "## Perguntas
      (adicionais da Construção)" para validação humana.
- [x] Validação local (RED→GREEN): gradle `test
      -PproductSpecialty=seguranca` antes das correções reproduziu a
      reprovação (Adr0013Fixture FAILED + SegurancaFixture FAILED,
      Adr0006/0008 passam); depois das correções, `gradle clean test`
      BUILD SUCCESSFUL: Seguranca 15 sucessos/0 falhas (inclui SEC-22 e
      agregados), Adr0013 3/0 (A13-01, A13-02, veredito), Adr0006 2/0,
      Adr0008 4/0. Meta suíte `pytest testes-produto/tests` 5 passed.
      Instrumentação temporária (println) confirmou
      getVereditoSec22=pass na execução Concordion real; removida antes
      do commit.
- [x] Commits: 501c9174 (Adr0013Fixture), ed8ba5a6 (SegurancaFixture)

### Segunda execução final do agregador (qa, 2026-11-07, glm-5.3-flash)

Executor: qa, 2026-11-07, modelo zai-coding-plan/glm-5.3-flash. HEAD
c3b34640 (fixes e7e1a504 jspawnhelper e 38cd2713 bootstrap-path aplicados
e revisados; segunda rodada da Revisão da Construção aprovada).

- Ambiente verificado antes da execução (PATH montado com `bash -ic`,
  conforme nota do eng-software): pwsh 7.4.6, gitleaks 8.24.2,
  gradle 8.10.2, java/javac 21.0.6, `lib/jspawnhelper` e `bin/javac` com
  `+x` (reinstalação real de 2026-11-07 09:29), node v22.23.4 via fnm,
  Docker 29.9.3. Produto de pé (ai-memory healthy + ai-memory-proxy,
  Up 14h), sem intervenção.
- Comando: `.venv/bin/python testes-produto` via shell interativo
  (stdout JSON em `/tmp/opencode/agregador-final2.stdout.json`; stderr em
  `/tmp/opencode/agregador-final2.stderr.log`).
- Resultado: exit 1, `status: "fail"`, 3 findings bloqueantes:
  1. pytest: 6 failed, 1139 passed, 1 skipped, 31 deselected; cobertura
     TOTAL 86% (86.32%, ≥ 70%). Log completo fiel em
     `/tmp/opencode/pytest-final2.log` (o JSON do agregador trunca a
     mensagem; suíte re-executada isoladamente para captura integral).
  2. concordion: `Adr0013Fixture` ConcordionAssertionError.
  3. concordion: `SegurancaFixture` ConcordionAssertionError.
- FAILED de pytest (os 6): browser_test, doc_extract, svgtoimage x3 e
  web_research, exatamente os do baseline de ambiente. A 7ª da primeira
  execução (`test_render_adr_specs_task_derives_every_numbered_adr_spec`)
  destravou e PASSA (gradle/JDK reparados). Falha de teste nova do ciclo:
  nenhuma.
- Concordion backend: executou pela primeira vez no ciclo e PASSOU
  (nenhum finding da lista backend no agregador).
- Detalhamento das falhas Concordion da lista `seguranca` (causas
  registradas para roteamento; qa não corrige; fonte: HTMLs de saída em
  `/tmp/concordion/` e `build/reports/tests/test/classes/`):
  - `Adr0013Fixture`: `vereditoA1301`, `vereditoA1302` e `veredito`
    avaliaram `fail` (Successes: 0, Failures: 3). Condições falsas
    isoladas por replicação fiel da lógica da fixture em Python
    (`/tmp/opencode/diag_adr0013.py`):
    - A13-01a: `_run_proxy` não contém o literal `"ai-memory-proxy"`
      (o código usa a constante `AI_MEMORY_PROXY_NAME = "ai-memory-proxy"`,
      `ai_memory.py` linha 65; o run usa `--name AI_MEMORY_PROXY_NAME`).
    - A13-01b: o teste
      `test_ai_memory_rootless_creates_proxy_with_loopback_publish_and_hardening`
      não contém o literal `ai-memory-proxy` (usa a constante).
    - A13-02: o bootstrap não contém o literal
      `http://127.0.0.1:49374/mcp` (usa `AI_MEMORY_MCP_URL`, importada de
      `src/opencode_config/lib/ai_memory.py` e usada nas linhas
      285/296/938/1332/1681).
  - `SegurancaFixture`: veredito SEC-22 `fail`; veredito agregado e
    veredito da spec `fail` por consequência (SEC-01..SEC-11 e SEC-21
    passam: 10 sucessos). Condição falsa única: `contém('README.md',
    'sem rota de saída padrão')`; o README (linhas 113-114) tem
    "sem rota de saída\npadrão" (quebra de linha) e a checagem exige
    substring contígua.
  - Padrão comum: as fixtures exigem literais/formato exato sobre valores
    que o código mantém como constantes equivalentes; o comportamento em
    si está validado (alvo bootstrap 89 casos verde e suíte completa com
    só falhas de baseline). Não é falha funcional detectada: é divergência
    entre o formato esperado pelas fixtures Concordion e o estilo do
    código/docs. Correção (fixture, tabela da spec ou README) é decisão
    de conteúdo de spec: roteamento do devflow (eng-software e/ou
    curador-produto).
- Comparação com a primeira execução final:
  - findings 5 → 3; pwsh e gitleaks destravados (PSScriptAnalyzer e
    gitleaks sem finding na 2ª execução).
  - daemon do gradle destravado: Concordion backend e seguranca executam;
    backend passa; seguranca revela as falhas de conteúdo acima (primeira
    execução real do Concordion seguranca no ciclo).
  - pytest 7 → 6 failed (nenhuma nova do ciclo; 1133 → 1139 passed pelos
    testes novos dos fixes); cobertura 86.27% → 86.32%.
- Veredito por critério de aceite (2ª execução, substitui a leitura
  anterior):
  - CA-1 Suíte local verde: NAO ATENDIDO. 6 failed, todas do baseline de
    ambiente; nenhuma falha nova do ciclo; 1139 passed; 1 skipped
    declarado.
  - CA-2 30 unit novos + 7 guardiões: ATENDIDO. Alvo bootstrap verde
    dentro da suíte completa (1139 passed, inclui os 89 casos do alvo).
  - CA-3 backend sem violações; cobertura ≥ 70%: ATENDIDO. Ruff,
    shellcheck e PSScriptAnalyzer sem finding; cobertura 86.32%.
  - CA-4 Concordion backend pass: ATENDIDO. Executou sem finding.
  - CA-5 segurança pass: NAO ATENDIDO. Gitleaks, pip-audit e bandit sem
    finding; Concordion seguranca falhou (Adr0013Fixture A13-01/A13-02 e
    SegurancaFixture SEC-22, causas acima).
  - CA-6 agregador exit 0; scripts sem mudança: NAO ATENDIDO no agregador
    (exit 1 com 3 findings); a parte "scripts sem mudança" segue
    atendida (`git diff` vazio nos scripts de suíte).
  - CA-7 Roteiros manuais M1..M8: PARCIAL. M1, M2, M4, M6, M7 e M8
    aprovados (1ª execução); M3 APROVADO pelo sec em 2026-11-07;
    M5 PENDENTE DE DECISÃO HUMANA: roteiro destrutivo (rollback remove
    containers/redes e re-provisiona), conflita com a restrição operacional
    de manter o produto de pé; não executado, decisão em aberto com o
    devflow/humano.
  - CA-8 Estado final provisionado e funcional: ATENDIDO. Produto de pé
    durante toda a fase; MCP ativo via proxy; dados preservados (0700).
- Regra das execuções finais: esta segunda execução FALHOU (agregador
  exit 1). Uma terceira execução exige decisão humana prévia; cabe ao
  devflow apresentar a situação ao humano (corrigir as divergências de
  fixture/spec e re-executar, ou outra intervenção).

### Terceira execução final do agregador (qa, 2026-11-14, glm-5.3-flash)

Autorização: humano (vitor medina) aprovou corrigir os desalinhos das
fixtures e liberou a 3ª execução (registrado em "## Perguntas").
Correções do eng-software: Adr0013Fixture passa a exigir referências às
constantes nos pontos de uso (501c9174); SegurancaFixture com
`contémNormalizado` para a prosa do README (SEC-21/SEC-22) e alinhamento
do pull da SEC-06, extensão pelo mesmo princípio MANTIDA por decisão
humana (ed8ba5a6). HEAD na execução: 8a917def.

- Ambiente verificado antes: pwsh 7.4.6, gitleaks 8.24.2, gradle 8.10.2
  com JAVA_HOME ~/.local/share/jdk (Temurin 21.0.6, `lib/jspawnhelper`
  com `+x`), node v22.23.4 via fnm, PATH montado com `bash -ic`.
  Produto de pé (ai-memory healthy + ai-memory-proxy), sem intervenção.
- Comando: `.venv/bin/python testes-produto` via shell interativo
  (stdout JSON em `/tmp/opencode/agregador-final3.stdout.json`; stderr
  em `/tmp/opencode/agregador-final3.stderr.log`). Suítes executadas:
  backend e seguranca (stderr do agregador confirma ambas).
- Resultado: exit 1, `status: "fail"`, exatamente 1 finding bloqueante:
  pytest com `6 failed, 1139 passed, 1 skipped, 31 deselected` e
  cobertura TOTAL 86% (86.32%, ≥ 70%). Os 6 FAILED são exatamente os do
  baseline de ambiente registrado no ciclo (browser_test/playwright,
  doc_extract/docling, svgtoimage x3/playwright,
  web_research/rede externa). Falha FORA do baseline: nenhuma.
  Nenhum outro tool tem finding nesta execução.
- Concordion verificado em máquina (reports de 2026-11-14 15:47):
  - Lista seguranca, todos `success` com Failures: 0: Adr0006Fixture
    2/0, Adr0008Fixture 4/0, Adr0013Fixture 3/0 (A13-01, A13-02 e
    veredito agregado agora `pass`), SegurancaFixture 15/0 (SEC-22 e
    vereditos agregado/spec `pass`).
  - Lista backend: nenhum finding no agregador; spec Backend.html
    regenerada durante a execução (2026-11-14 15:47:02).
- PSScriptAnalyzer, gitleaks, pip-audit e bandit: sem finding.
- Scripts de suíte sem mudança no ciclo: `git diff --stat
  29f71f5c..HEAD -- testes-produto/ docs/testes-por-especialidade.md`
  vazio (re-verificado em 8a917def).
- Comparação com a 2ª execução: findings 3 → 1; as duas falhas de
  Concordion seguranca desapareceram com as correções das fixtures
  (501c9174, ed8ba5a6); pytest idêntico (6 failed do baseline, 1139
  passed, cobertura 86.32%).
- Veredito por critério de aceite (3ª execução, consolida o ciclo):
  - CA-1 Suíte local completa verde: NAO ATENDIDO NA LETRA. 6 failed,
    todas pré-existentes ao ciclo (baseline de ambiente registrado desde
    a Task 1 e idêntico nas três execuções); nenhuma falha nova do ciclo;
    1139 passed; 1 skipped declarado; cobertura 86.32%.
  - CA-2 30 unit novos + 7 guardiões: ATENDIDO. Alvo bootstrap verde
    dentro da suíte completa (1139 passed).
  - CA-3 backend sem violações; cobertura ≥ 70%: ATENDIDO. Ruff,
    shellcheck e PSScriptAnalyzer sem finding; cobertura 86.32%.
  - CA-4 Concordion backend pass: ATENDIDO. Sem finding no agregador.
  - CA-5 segurança pass: ATENDIDO. Gitleaks, pip-audit e bandit sem
    finding; Concordion seguranca 4 fixtures `success`, 24 asserções,
    0 falhas (A13-01/A13-02 e SEC-22 incluídas).
  - CA-6 agregador exit 0; scripts sem mudança: NAO ATENDIDO NA LETRA.
    Agregador exit 1 com 1 finding bloqueante (pytest com o baseline de
    ambiente, não o ciclo); a parte "scripts sem mudança" está atendida
    (diff vazio).
  - CA-7 Roteiros manuais M1..M8: ATENDIDO. M1, M2, M4, M6, M7 e M8
    aprovados (1ª execução); M3 APROVADO pelo sec (2026-11-07); M5
    APROVADO pelo sec (2026-11-07, janela destrutiva autorizada pelo
    humano, rollback + re-provisionamento com dados preservados e
    serviço de pé).
  - CA-8 Estado final provisionado e funcional: ATENDIDO. Produto de pé
    e saudável; MCP ativo via proxy; dados preservados (0700).
- Veredito final consolidado (para validação do curador-produto):
  agregador tecnicamente `fail` com um único finding, cujo conteúdo é
  exclusivamente o baseline de ambiente pré-existente ao ciclo
  (playwright/docling/rede externa, sem relação com o ai-memory).
  Conjunto acumulado do ciclo sem falha nova: pytest 1139 passed com os
  33 cenários novos e guardiões verdes; Concordion backend e seguranca
  100% após as correções autorizadas; cobertura 86.32% ≥ 70%;
  PSScriptAnalyzer, gitleaks, pip-audit e bandit limpos; M1..M8 todos
  executados com resultado conforme esperado (M1/M2/M4/M6/M7/M8 pelo
  qa, M3 e M5 pelo sec com janela autorizada pelo humano). Nenhuma
  pendência de roteiro. Decisão de fechamento do ciclo (aceitar o
  baseline de ambiente como exceção do CA-1/CA-6 ou exigir ambiente
  verde) pertence ao curador-produto/humano.

### Evidências (eng-software) — resolução do baseline de ambiente (2026-11-14, glm-5.3-flash)

Causa raiz fina por teste (lacuna apontada pelo curador), validada por
execução isolada com captura de erro real (nenhuma presumida):

- **browser_test + svgtoimage x3 (família playwright):** o chromium
  headless shell user-space (`~/.cache/ms-playwright/chromium_
  headless_shell-1254`) não carrega por ausência de bibliotecas de
  sistema: `ldd` apontava libnspr4.so, libnss3.so, libnssutil3.so e
  libasound.so.2 "not found" (exit 127 no spawn). O svgtoimage e o
  browser_test morriam no launch e devolviam stdout vazio (JSONDecode
  em "char 0") ou ok=false com o erro no campo errors. Não era PATH:
  todos os binários resolvem em ~/.local/bin.
- **doc_extract:** duas camadas. (1) Modelos HF: o CLI executa o
  docling em modo offline (HF_HUB_OFFLINE=1, OFFLINE_ENVIRONMENT do
  cli/doc_extract.py) e o cache local não tinha o snapshot que o
  docling 2.147 pede — LocalEntryNotFoundError no stderr antes de
  qualquer conversão. (2) Semântica da versão: com os modelos no cache,
  o docling 2.147 para PDF sem texto sai com ERRO ("Markdown export
  produced empty output") em vez de terminar sem artefato; o CLI
  repassava o log cru do docling sem a mensagem padronizada com
  "artefato" que a spec executável do teste exige.
- **web_research:** o playwright do venv pipx do crawl4ai esperava
  revisão de browser própria ("Looks like Playwright was just
  installed or updated") — o chromium da revisão 1248 não estava
  instalado.

Correções em código (defeitos do repo, TDD):

- `feat(cli)` (6d241548): nova lib
  `src/opencode_config/lib/browser_runtime.py` com o diretório padrão
  de bibliotecas user-space (`~/.local/share/chromium-deps/usr/lib/
  x86_64-linux-gnu`) e injeção idempotente de LD_LIBRARY_PATH;
  `_node_environment` aplica no ambiente do node (cobre browser_test e
  svgtoimage) e o conftest aplica no processo pytest (subprocessos
  crawl4ai herdam). Sem o diretório provisionado, ambiente inalterado
  (6 testes unitários novos: diretório ausente, subcaminho provisionado,
  define LD_LIBRARY_PATH, preserva entradas existentes, idempotência e
  diretório inexistente mantém o ambiente).
- `fix(doc-extract)` (a6c27852): quando o docling falha sem gerar
  artefato, o CLI anexa a mensagem padronizada ("Docling terminou sem
  gerar artefato nao vazio no diretorio de saida") ao stderr do
  resultado, preservando o log cru do docling como diagnóstico; teste
  novo com docling fake falhando cobre o caminho. O teste de integração
  existente (spec) fica verde sem edição.

Reparos de ambiente user-space (sem sudo, procedimento registrado):

- Bibliotecas do chromium: `apt download libnspr4 libnss3 libasound2t64`
  em diretório temporário e `dpkg-deb -x <deb> ~/.local/share/
  chromium-deps/`; `ldd` do chromium passa a 0 "not found" com
  LD_LIBRARY_PATH apontando para o diretório.
- Modelos do docling: `docling-tools models download` (cache
  ~/.cache/docling/models) E um `docling convert` com rede (sem
  HF_HUB_OFFLINE) para popular o snapshot em ~/.cache/huggingface/hub,
  consultado pelo modo offline do CLI. CUDA sem kernel para a GPU
  local (aviso do docling) é tolerado: a conversão cai para CPU.
- Browser do crawl4ai: `~/.local/share/pipx/venvs/crawl4ai/bin/python
  -m playwright install chromium` (revisão 1248 do próprio venv).

Evidências de validação:

- Os 6 testes verdes isolados e os 5 arquivos alvo completos
  (45 passed) SEM LD_LIBRARY_PATH externo no shell (prova da injeção
  pelo código em shell não interativo).
- Suíte completa `.venv/bin/pytest -m all`: **1152 passed, 0 failed**,
  1 skipped declarado de plataforma, 31 deselected — ambiente 100%
  verde, alvo do humano alcançado. Ruff limpo nos arquivos tocados.
- Agregador NÃO executado: a 4ª execução final (ou reexecução do
  pytest pelo qa) é da fase de Testes.
- RED (nota REVC-11): os testes novos rodaram antes do código — o
  teste de doc_extract com docling fake falhando reprovou na asserção
  "artefato" no stderr e 1 dos 6 testes de browser_runtime
  (`without_provision_keeps_environ`) reprovou antes do ajuste de
  validação do diretório; estado capturado na sessão (tail do pytest
  com os 2 FAILED). A 3ª rodada do rev complementou a rastreabilidade
  com a demonstração executável do RED dos dois commits.
- Commits: 6d241548 (injeção LD_LIBRARY_PATH), a6c27852 (doc-extract),
  docs do plano (commit próprio). Diretório `backlog/` não rastreado
  nesta sessão (alheio ao escopo); commitado em rodada posterior por
  decisão humana do devflow (pendência de ponto de salvamento).

### Validação da evidência do agregador (curador-produto, 2026-11-14)

Passo 6.3 da fase TESTES do Framework. Validação objetiva da evidência
em "Evidências de Testes — TESTES" (três execuções; consolidação na 3ª,
HEAD 8a917def) contra a spec `docs/testes-por-especialidade.md` e o
`AGENTS.md` (subseção Testes por Especialidade com link válido para a
Especificação do Produto e Instruções por Agente presentes).

#### Validação de Testes — Testes

| Item | Esperado | Evidência | Status |
|------|----------|-----------|--------|
| agregador (3 execuções) | testes-produto com comandos e saídas essenciais | 1ª (79722c6b): JSON integral, 5 findings, diagnóstico por finding; 2ª (c3b34640): 3 findings com stdout/stderr arquivados e replicação das causas; 3ª (8a917def): 1 finding, reports Concordion datados | OK |
| Veredito consolidado | status, findings e cobertura | exit 1 / `status: fail`; 1 finding bloqueante (pytest, baseline); cobertura 86,32% ≥ 70%; CA-1..CA-8 atualizados na 3ª execução | OK |
| Concordion seguranca | inclui A13-01/A13-02 e SEC-22 | Adr0013Fixture 3/0 (A13-01, A13-02, veredito agregado `pass`); SegurancaFixture 15/0 (SEC-22 e agregados `pass`) | OK |
| Cobertura da spec | toda ferramenta executada ou justificada | backend (pytest, ruff, shellcheck, PSScriptAnalyzer, cobertura, Concordion) e segurança (gitleaks, pip-audit, bandit, Concordion) completas; suíte meta fora com justificativa registrada (scripts sem mudança; diff vazio re-verificado) | OK |
| Especialidade das fixtures | Adr0013Fixture em `seguranca` | `build.gradle`: lista `seguranca` = SegurancaFixture, Adr0006Fixture, Adr0008Fixture, Adr0013Fixture; lista `backend` sem a Adr0013Fixture | OK |
| Regra das execuções | 3ª execução com decisão humana prévia | Registrada em "## Perguntas" e no Histórico (correção SEC-06 mantida; 3ª liberada por vitor medina) | OK |

##### Falhas

- Nenhuma falha de EVIDÊNCIA. O finding bloqueante de pytest (baseline)
  permanece: validação de evidência não converte falha determinística
  em OK (spec `docs/testes-por-especialidade.md`).

##### Lacunas

- Nenhuma bloqueante. Melhorias opcionais: colar o JSON integral da 3ª
  execução no plano (hoje em `/tmp/opencode/agregador-final3.stdout.json`);
  registrar causa raiz fina por teste do baseline (versão de
  Chromium/playwright, modelos docling, egress de rede) com caminho de
  reparo user-space de cada um.

##### Veredicto

[x] Todos OK — validação da evidência APROVADA. O status técnico do
agregador permanece `fail` (exit 1, 1 finding bloqueante); a decisão de
fechamento do ciclo (exceção documentada do baseline vs ambiente verde)
é do humano, via devflow.

#### Parecer técnico sobre o baseline de ambiente (6 falhas pytest)

1. A evidência SUSTENTA a afirmação de que nenhuma falha é do conjunto
   acumulado do ciclo: os 6 FAILED estão nomeados e residem em
   `tests/cli` e `tests/skills` (áreas intocadas pelo ciclo); nenhuma
   função de teste antiga foi editada (comparação AST certificada pela
   Revisão da Construção); os 89 casos do alvo bootstrap passam; a
   contagem de passed só cresce por testes novos (1133 → 1137 → 1138 →
   1139, cada salto ligado a um fix com TDD); e o baseline pré-ciclo foi
   confirmado por `git stash` na Task 1 (14 falhas de ambiente,
   superconjunto das atuais).
2. Caracterização e reproduzibilidade: causa registrada por dependência
   externa (playwright/Chromium em browser_test e svgtoimage; docling em
   doc_extract; rede externa em web_research); falhas idênticas nas três
   execuções finais; a evolução 7 → 6 está explicada e verificada (a
   7ª, concordion_infra, era sintoma do JDK sem `+x`, bug pré-existente
   ao ciclo, corrigido com TDD em e7e1a504). O baseline é reproduzível
   no ambiente corrente.
3. Ressalvas para a decisão humana: (i) causa raiz fina por teste e o
   reparo user-space de cada premissa externa não estão registrados no
   plano (só a causa por ferramenta); (ii) o baseline não é estático
   desde pré-ciclo: 14 → 7 (PATH via fnm) → 6 (JDK), sendo as duas
   quedas correções de bugs reais do repo pré-existentes ao ciclo, feitas
   na fase TESTES — o histórico completo está documentado; (iii) pela
   regra da especificação de testes, falha determinística permanece
   bloqueante: o agregador segue tecnicamente `fail` e nenhum Parecer
   converte esse finding em `pass`.
4. Conclusão do parecer: a evidência é suficiente para decidir; aceitar
   o baseline como exceção documentada do CA-1/CA-6 ou exigir ambiente
   verde é decisão do humano, mediada pelo devflow.

### Quarta execução final do agregador (qa, 2026-11-15, glm-5.3-flash)

Contexto: baseline de ambiente RESOLVIDO pelo eng-software (2026-11-14:
LD_LIBRARY_PATH do Chromium user-space no conftest 6d241548, diagnóstico
de artefato ausente no doc_extract a6c27852, demais premissas externas
reparadas; ver seção de evidências do eng desta data). Terceira rodada da
Revisão da Construção encerrada com os 5 achados corrigidos (REVC-8..12).
O humano (vitor medina) autorizou seguir direto para a nova execução
final, sem rodada extra de revisão. HEAD na execução: 2f0fbe8c.

- Ambiente verificado antes: pwsh e gitleaks resolvem no PATH, gradle
  8.10.2 com JAVA_HOME ~/.local/share/jdk (Temurin 21.0.6,
  `lib/jspawnhelper` com `+x`), node v22.23.4 via fnm, PATH montado com
  `bash -ic`. Produto de pé (ai-memory healthy + ai-memory-proxy, Up 10
  horas), sem intervenção na execução.
- Comando: `.venv/bin/python testes-produto` via shell interativo (stdout
  JSON em `/tmp/opencode/agregador-final4.stdout.json`; stderr em
  `/tmp/opencode/agregador-final4.stderr.log`). Suítes backend e
  seguranca executadas (stderr do agregador confirma ambas).
- Resultado: exit 0, `status: "pass"`, ZERO findings. Primeira passagem
  verde do agregador no ciclo (evolução: 1ª execução 5 findings; 2ª: 3;
  3ª: 1; 4ª: 0). Saída JSON integral:

```json
{
  "status": "pass",
  "findings": []
}
```

- Referência pytest com os mesmos flags da suíte backend (`-m all
  --cov=src --cov=scripts --cov=testes-produto --cov-fail-under=70`,
  log `/tmp/opencode/pytest-cov-final4.log`): `1152 passed, 1 skipped,
  31 deselected, 1 warning in 174.60s`; cobertura TOTAL 4733
  instruções, 641 faltantes, 86.46% ("Required test coverage of 70%
  reached. Total coverage: 86.46%"). Baseline de ambiente ZERADO: 0
  failed (as 6 falhas da 3ª execução resolvidas pelo eng-software); o
  único skipped é o de plataforma declarado (requires_windows); nenhum
  skip novo. Referência simples também verde (`pytest -m all`,
  `/tmp/opencode/pytest-final4.log`): 1152 passed, 1 skipped, 0 failed
  em 170.50s.
- Concordion verificado em máquina (reports de 2026-11-15 00:49/00:50):
  - Lista seguranca, todos `success` com Failures: 0 (stdout Gradle nos
    reports JUnit): Adr0006Fixture 2/0, Adr0008Fixture 4/0,
    Adr0013Fixture 3/0 (A13-01, A13-02 e veredito agregado `pass`),
    SegurancaFixture 15/0 (SEC-22 e agregados `pass`); idêntico à 3ª
    execução.
  - Lista backend: exit 0 (invocação direta
    `.venv/bin/python testes-produto/backend` reproduz
    `{"status":"pass","findings":[]}`); reports Backend +
    Adr0001..0012 regenerados na execução (00:49), nenhuma marcação de
    falha em nenhum report.
- PSScriptAnalyzer, gitleaks, pip-audit e bandit: executados pelo
  agregador sem finding (contrato da interface: toda violação vira
  finding bloqueante; `findings: []` nesta execução).
- Scripts de suíte sem mudança no ciclo: `git diff --stat
  29f71f5c..HEAD -- testes-produto/ docs/testes-por-especialidade.md`
  vazio (re-verificado em 2f0fbe8c). Suíte meta (`testes-produto/tests/`)
  não aplicável, mesmo padrão das execuções anteriores (só roda quando
  os scripts mudam).
- Comparação com a 3ª execução: findings 1 → 0; o finding pytest
  (exclusivamente baseline de ambiente) desapareceu com a resolução do
  baseline pelo eng-software; Concordion seguranca idêntico (24
  asserções, 0 falhas); cobertura 86.32% → 86.46% (testes novos do
  conjunto acumulado).
- Veredito por critério de aceite (4ª execução, consolida o ciclo):
  - CA-1 Suíte local completa verde: ATENDIDO. 0 failed (baseline
    zerado); 1152 passed; apenas o 1 skipped de plataforma declarado
    (requires_windows); nenhum skip novo; cobertura 86.46%.
  - CA-2 30 unit novos + 7 guardiões: ATENDIDO. Alvo bootstrap verde
    dentro da suíte completa (1152 passed); guardiões sem edição
    (certificado pela Revisão da Construção e pelos diffs do ciclo).
  - CA-3 backend sem violações; cobertura ≥ 70%: ATENDIDO. Ruff,
    shellcheck e PSScriptAnalyzer sem finding; cobertura 86.46%.
  - CA-4 Concordion backend pass: ATENDIDO. Suíte backend exit 0 sem
    finding; specs regeneradas sem marcação de falha.
  - CA-5 segurança pass: ATENDIDO. Gitleaks sem segredos; pip-audit e
    bandit sem achados; Concordion seguranca 4 fixtures `success`, 24
    asserções, 0 falhas (A13-01/A13-02 e SEC-22 incluídas).
  - CA-6 agregador exit 0; scripts sem mudança: ATENDIDO. Agregador
    exit 0, `status: "pass"`, zero findings; diff dos scripts vazio.
  - CA-7 Roteiros manuais M1..M8: ATENDIDO. M1, M2, M4, M6, M7 e M8
    aprovados pelo qa (1ª execução); M3 APROVADO pelo sec (2026-11-07);
    M5 APROVADO pelo sec (2026-11-07, janela destrutiva autorizada pelo
    humano, rollback + re-provisionamento com dados preservados).
  - CA-8 Estado final provisionado e funcional: ATENDIDO. Produto de pé
    e saudável durante toda a execução; MCP ativo via proxy; dados
    preservados (0700).
- Veredito final consolidado (para validação do curador-produto):
  agregador `pass` pela primeira vez no ciclo (exit 0, zero findings) e
  CA-1..CA-8 todos ATENDIDOS. Conjunto acumulado do ciclo aprovado nesta
  4ª execução final: pytest 1152 passed com os 33 cenários novos e
  guardiões verdes; Concordion backend e seguranca 100%; cobertura
  86.46% ≥ 70%; PSScriptAnalyzer, gitleaks, pip-audit e bandit limpos;
  M1..M8 todos executados com resultado conforme esperado. Nenhuma
  pendência aberta do plano de testes. Evidência pronta para validação
  do curador-produto (passo 6.3 do Framework).

### Validação da evidência da 4ª execução (curador-produto, 2026-11-15)

Passo final da fase TESTES. Validação objetiva da subseção "Quarta
execução final do agregador" (HEAD 2f0fbe8c) contra a spec
`docs/testes-por-especialidade.md` e o `AGENTS.md`.

#### Validação de Testes — Testes

| Item | Esperado | Evidência | Status |
|------|----------|-----------|--------|
| agregador (4ª execução) | exit 0, `status: pass`, zero findings, comando e saídas | Comando + stdout/stderr em `/tmp/opencode/agregador-final4.*`; JSON integral `{"status":"pass","findings":[]}` colado; referência pytest com os flags da suíte backend (log próprio) | OK |
| Evolução 5 → 3 → 1 → 0 | cada execução com causa e resolução | 1ª (79722c6b, 5): pwsh/gitleaks ausentes (bootstrap-path, 38cd2713) + daemon gradle (jspawnhelper, e7e1a504) + pytest 7 de baseline; 2ª (c3b34640, 3): fixtures A13/SEC-22 (501c9174, ed8ba5a6, decisão humana); 3ª (8a917def, 1): baseline 6 (resolvido em 6d241548/a6c27852 + reparos, revisado na 3ª rodada); 4ª (2f0fbe8c, 0) | OK |
| Veredito consolidado | status, findings e cobertura | `pass`, zero findings, cobertura 86,46% ≥ 70%; CA-1..CA-8 todos ATENDIDOS com evidência específica por critério | OK |
| Concordion seguranca | A13-01/A13-02 e SEC-22 incluídas | Adr0013Fixture 3/0 (A13-01, A13-02, veredito `pass`); SegurancaFixture 15/0 (SEC-22 e agregados); reports de 2026-11-15 00:49/00:50; idêntico à 3ª execução | OK |
| Cobertura da spec | toda ferramenta executada ou justificada | backend (pytest 1152/0/1 skip declarado, ruff, shellcheck, PSScriptAnalyzer, cobertura, Concordion exit 0) e segurança (gitleaks, pip-audit, bandit, Concordion) completas; suíte meta fora com justificativa (scripts sem mudança; diff vazio re-verificado em 2f0fbe8c) | OK |
| Especialidade das fixtures | Adr0013Fixture em `seguranca` | `build.gradle` validado nas rodadas anteriores (lista `seguranca` com Adr0013Fixture; `backend` sem ela); reports da execução confirmam a composição | OK |
| Regra das execuções | execução extra com decisão humana prévia | Autorização do humano (vitor medina) registrada no contexto da subseção | OK |

##### Falhas

- Nenhuma.

##### Lacunas

- Nenhuma. A melhoria apontada na validação da 3ª execução foi atendida
  (JSON integral da execução colado na subseção). Nota menor, sem ação:
  a frase "reports Backend + Adr0001..0012 regenerados" descreve os
  arquivos regenerados na execução, não a composição da lista `backend`,
  que segue validada pelo `build.gradle`.

##### Veredicto

[x] Todos OK — EVIDÊNCIA APROVADA. Agregador `pass` com zero findings e
CA-1..CA-8 atendidos; a fase TESTES está completa para os fins deste
ciclo.

### Revisão de encerramento (curador-produto, 2026-11-15)

Revisão pré-autorização do Fluxo de Finalização, antes da decisão humana
(vitor medina). Especificações, links e artefatos obrigatórios do ciclo;
sem execução de suíte, sem edição de artefato, sem commit.

#### Checklist

- [x] Índice da Especificação do Produto (`docs/README.md`): ADR-0013
      presente em `docs/adr/` (elemento ADR; o índice lista elementos,
      não ADRs individuais, e segue íntegro); ADR-0008 com Status
      "Superseded por ADR-0013" e nota de supersession com link válido;
      nenhum artefato do ciclo fora do índice (ADR nova, SEC-22,
      diagramas e README mapeiam em elementos existentes).
- [x] Links e integridade: `AGENTS.md` → `docs/README.md` e
      `docs/testes-por-especialidade.md` válidos; os 12 destinos do
      índice (incluindo `changes/` com a entrada 2026-10-26 e os
      diagramas C4) resolvem; ADR-0008 ↔ ADR-0013 com links cruzados
      válidos; SEC-22 → ADR-0013 (link da correção REVC-3) resolve;
      diagramas C4 L1/L2/L3 existentes e referenciados no índice (L1 com
      ADRs 0001–0013, nota de supersession e a frase corrigida do
      REVC-4); nenhum link quebrado.
- [x] ADR-0013 autocontida: nenhum identificador interno do plano (busca
      por tokens do plano sem ocorrência real; humanos identificados por
      nome, conforme instrução registrada no ciclo).
- [x] SEC-22 completa: mínimo do SEC-R10 pós-REVC-3; SegurancaFixture
      15/0 na 4ª execução final.
- [x] README: dependências com "Bibliotecas do Chromium" (tabela +
      bloco user-space); rollback e desenho rootless documentados e
      coerentes com a ADR-0013 e o código (roteiros M4/M5/M8 aprovados
      na fase TESTES).
- [x] Registro de Alterações: previsto na Especificação do Produto
      (elemento "Markdown curto por ciclo + índice", responsável
      curador-produto, destino `docs/changes/`). Formato adotado pelo
      repo: um arquivo por ciclo (Resumo; Participantes com papéis;
      Especificações e artefatos tocados; Evidência final) + entrada no
      índice `docs/changes/README.md`, ordem cronológica decrescente.
- [x] Plano consistente para virar registro: fases, evidências,
      registros e histórico completos até a validação da 4ª execução.
- [ ] Pendência residual: `backlog/escoposEmAberto.md` (commitado,
      1259a18d) referencia o caminho deste plano (linha 10); quando a
      finalização autorizada excluir o plano, a referência apontará para
      arquivo inexistente. Ação de 1 linha: apontar a referência para o
      registro do ciclo em `docs/changes/` (ou removê-la) — rotear pelo
      devflow antes da exclusão.

#### O que a finalização incluirá (após autorização humana, por
solicitação de quem acionou)

1. Transformar o plano em registro curto em `docs/changes/`, no formato
   do repo: Resumo do ciclo; Participantes (vitor medina como humano,
   com decisões — gate do pin, hardening P-SEC1, Opção 1 dos 12 testes,
   decisão de resolver o baseline, liberação das re-execuções e
   autorização da finalização — e papéis devflow, eng-software, qa, sec,
   rev, curador-produto); Especificações e artefatos tocados (ADR-0013;
   ADR-0008 superseded; `docs/specs/Seguranca.md` SEC-22; diagramas C4
   L1/L2/L3; README; fixtures Adr0013/Seguranca; `build.gradle`;
   `backlog/escoposEmAberto.md`); Evidência final (4ª execução: `pass`,
   zero findings, cobertura 86,46%, CA-1..CA-8 atendidos).
2. Entrada nova no topo do índice `docs/changes/README.md` com resumo de
   1-2 linhas.
3. Verificação do registro e do índice.
4. Só então excluir o plano e os artefatos auxiliares (autorização
   humana registrada; pendência do backlog resolvida ou roteada antes).

#### Veredito

OK — com 1 lacuna menor (referência do `backlog/escoposEmAberto.md` ao
plano que a finalização excluirá) para o devflow rotear; nenhum bloqueio
à autorização de finalização.

### Finalização — passo 1 concluído (curador-produto, 2026-11-15)

Autorização humana recebida (vitor medina). Sequência acordada: (1) este
passo — registro e índice criados e verificados; (2) commit do estado
final pelo eng-software (registro, índice, backlog ajustado, plano
final); (3) exclusão do plano e auxiliares pelo curador-produto;
(4) commit da exclusão pelo eng-software.

- [x] Registro do ciclo criado:
      `docs/changes/2026-11-15-ai-memory-rootless-sidecar.md`, no formato
      do repo (Resumo; Participantes com vitor medina como humano e os
      papéis com modelos; Especificações e artefatos tocados com commits
      de referência; Evidência final da 4ª execução). Autocontido: sem
      AD-x, sem números de task, sem códigos de achado.
- [x] Índice atualizado: `docs/changes/README.md` com a entrada nova no
      topo (ordem cronológica decrescente), link e resumo de 4 linhas.
- [x] Verificação de ambos: formato alinhado à entrada existente
      (2026-10-26); link do índice resolve para o arquivo criado;
      registro sem links externos quebráveis (caminhos em código inline);
      título, data e resumo coerentes entre índice e registro; largura
      de linhas ≤ 120.
- Nota: data de encerramento usada 2026-11-15 (última data da linha do
  tempo do plano); o briefing da finalização citava 2026-11-07,
  inconsistente com a sequência (autorização posterior à revisão de
  encerramento de 2026-11-15) — devflow ajusta no commit se necessário.
- Pendências dos passos seguintes: commit (eng-software), ajuste da
  referência do `backlog/escoposEmAberto.md` ao plano (lacuna da revisão
  de encerramento), exclusão do plano e auxiliares (curador-produto,
  após verificação), commit da exclusão (eng-software).

### Finalização — passo 2 concluído (eng-software, 2026-11-15)

Worktree verificado antes de commitar (exatamente o esperado: plano
modificado, registro novo em docs/changes/, índice atualizado e backlog
ajustado; nenhum arquivo inesperado). Diffs revisados (sem segredos;
linhas ≤ 120). Commits criados, separando artefatos permanentes do
plano:

- docs(changes) 327606a2: registro do ciclo
  (docs/changes/2026-11-15-ai-memory-rootless-sidecar.md) + entrada no
  topo do índice docs/changes/README.md.
- docs(backlog) ff27cc30: referência do backlog/escoposEmAberto.md
  passa a apontar para docs/changes/ (o plano será excluído no passo 3).
- docs(plan): estado final deste plano (último ponto de salvamento
  antes da exclusão do passo 3), com o registro deste passo 2 incluído.

Nada excluído nesta etapa; o passo 3 (exclusão do plano e auxiliares)
é do curador-produto, seguido do commit de exclusão.

## Registros de trabalho

| Data | Fase | Executor | Modelo | Ação |
|------|------|----------|--------|------|
| 2026-11-04 | Inicialização | curador-produto | inherit | Diretrizes: ADEQUADO (ses_e57a04e9cffearP0OCp29dyx3s) |
| 2026-11-04 | Inicialização | devflow | zai-coding-plan/glm-5.3 | Escopo confirmado pelo humano; criação deste plano |
| 2026-11-04 | Revisão do Plano | devflow | zai-coding-plan/glm-5.3 | Roteou REV-R1..R7 ao eng-software |
| 2026-11-04 | PLANEJAMENTO | eng-software | zai-coding-plan/glm-5.3 | AD-1..AD-11, tasks, riscos e open questions |
| 2026-11-04 | PLANEJAMENTO | qa | zai-coding-plan/glm-5.3 | Plano de testes: 31 novos + 8 manuais; PA-1..PA-3 |
| 2026-11-04 | PLANEJAMENTO | sec | zai-coding-plan/glm-5.3 | Segurança SEC-R1..R10; roteiro manual; P-SEC1 pendente |
| 2026-11-04 | REVISÃO DO PLANO | rev | zai-coding-plan/glm-5.3 | Revisão: 7 achados (REV-R1..R7); veredicto bloqueado |
| 2026-11-04 | REVISÃO DO PLANO | eng-software | zai-coding-plan/glm-5.3 | Correções REV-R1..R7 (ver seção do rev) |
| 2026-11-04 | REVISÃO DO PLANO | devflow | zai-coding-plan/glm-5.3 | 2ª revisão: rev (ses_e573f1c16ffeWjILDd0ZtP7ebV) |
| 2026-11-04 | REVISÃO DO PLANO | rev | zai-coding-plan/glm-5.3 | 2ª rodada: R1..R7 corrigidos; REV-R8 (baixo) |
| 2026-11-04 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Unidade iniciada; REV-R8 resolvido |
| 2026-11-04 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 1 concluída (a66b3b52) |
| 2026-11-04 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 2 parada no gate do pin |
| 2026-11-05 | CONSTRUÇÃO | sec | zai-coding-plan/glm-5.3 | Revisão SEC-R1: APTA (RV-1..RV-3 baixos); aguarda humano |
| 2026-11-05 | CONSTRUÇÃO | humano | n/a | Gate da Task 2 aprovado: pin do `alpine/socat` liberado |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 2 concluída (84d8d907) |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 3 concluída (c057bd95) |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 4 concluída (0d941995) |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 5 concluída (aa7c5f7e) |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 6 concluída (3b4761a6) |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 7 concluída (93c0b710); T3.5 cumprida |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Migração real executada; gate pendente |
| 2026-11-05 | CONSTRUÇÃO | humano | n/a | Opção 1 da pergunta dos 12 testes aprovada (probe isolado) |
| 2026-11-05 | CONSTRUÇÃO | humano | n/a | Checkpoint validado; Tasks 8-11 liberadas; nome nos artefatos |
| 2026-11-05 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 8 concluída; pergunta dos 12 testes |
| 2026-11-06 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Correção dos 12 testes aplicada (af5a1472) |
| 2026-11-06 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 9 concluída (50046ec0) |
| 2026-11-06 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 10 concluída (f23ada7e) |
| 2026-11-06 | CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | Task 11 concluída; Construção completa |
| 2026-11-06 | REVISÃO DA CONSTRUÇÃO | rev | zai-coding-plan/glm-5.3 | 4 achados baixos (REVC-1..4) |
| 2026-11-06 | REVISÃO DA CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | REVC-1, 2 e 4 corrigidos |
| 2026-11-06 | REVISÃO DA CONSTRUÇÃO | curador-produto | zai-coding-plan/glm-5.3 | REVC-3 corrigido (tabela SEC-22) |
| 2026-11-06 | REVISÃO DA CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | REVC-3 validado; commit 0e576fd0 |
| 2026-11-07 | TESTES | qa | zai-coding-plan/glm-5.3-flash | Agregador fail; 6 roteiros OK; M3/M5 pendentes |
| 2026-11-07 | TESTES | qa | zai-coding-plan/glm-5.3-flash | 2ª execução: agregador fail (3 bloqueantes); M5 pendente |
| 2026-11-14 | TESTES | qa | zai-coding-plan/glm-5.3-flash | 3ª execução: 1 finding (pytest baseline); CA-5 atendido |
| 2026-11-07 | TESTES | eng-software | zai-coding-plan/glm-5.3-flash | jspawnhelper corrigido; reparo real validado |
| 2026-11-07 | TESTES | eng-software | zai-coding-plan/glm-5.3-flash | bootstrap-path acumulativo; reparo validado |
| 2026-11-07 | TESTES | eng-software | zai-coding-plan/glm-5.3-flash | Fixtures seguranca; Concordion verde local |
| 2026-11-07 | TESTES | sec | zai-coding-plan/glm-5.3 | M3 executado: APROVADO; 2 itens acoplados ao M5 |
| 2026-11-07 | TESTES | sec | zai-coding-plan/glm-5.3 | M5 executado (janela humana): APROVADO; (a) e (b) aprovadas |
| 2026-11-07 | REVISÃO DA CONSTRUÇÃO | rev | zai-coding-plan/glm-5.3 | 2ª rodada: REVC-5/6/7 Baixa; REVC-R8 confirmada |
| 2026-11-14 | TESTES | curador-produto | zai-coding-plan/glm-5.3 | Evidência do agregador: APROVADA; parecer baseline emitido |
| 2026-11-14 | TESTES | eng-software | zai-coding-plan/glm-5.3-flash | Baseline resolvido; suíte 0 failed |
| 2026-11-14 | TESTES | eng-software | zai-coding-plan/glm-5.3-flash | REVC-8..11 corrigidos; backlog salvo |
| 2026-11-14 | REVISÃO DA CONSTRUÇÃO | rev | zai-coding-plan/glm-5.3 | 3ª rodada: REVC-8..12 (1 média); 1152/0 |
| 2026-11-14 | REVISÃO DA CONSTRUÇÃO | curador-produto | zai-coding-plan/glm-5.3 | REVC-12 corrigido (roteiro ADR-0002) |
| 2026-11-14 | REVISÃO DA CONSTRUÇÃO | eng-software | zai-coding-plan/glm-5.3-flash | REVC-12 validado e commitado; rodada 3 fechada |
| 2026-11-15 | TESTES | qa | zai-coding-plan/glm-5.3-flash | 4ª execução final: agregador PASS; CA-1..CA-8 atendidos |
| 2026-11-15 | TESTES | curador-produto | zai-coding-plan/glm-5.3 | Evidência 4ª execução: APROVADA; fase TESTES concluída |
| 2026-11-15 | FINALIZAÇÃO | curador-produto | zai-coding-plan/glm-5.3 | Revisão de encerramento: OK (1 lacuna menor no backlog) |
| 2026-11-15 | FINALIZAÇÃO | curador-produto | zai-coding-plan/glm-5.3 | Passo 1: registro do ciclo + índice criados e verificados |

## Histórico

- 2026-11-04: plano criado com escopo, verificação das diretrizes, decisões
  D1 a D4 e contexto técnico.
- 2026-11-04: fase PLANEJAMENTO concluída pelo eng-software. Decisões-chave:
  sidecar `alpine/socat` pinado por digest com gate humano (Task 2); sidecar
  e `--user 0` somente em rootless (root inalterado); rede dedicada
  `ai-memory-publish` não internal; endpoint volta à URL canônica; rollback
  remove proxy e redes; ADR-0013 supersede a 0008; testes estendem por
  adição sem editar asserções existentes.
- 2026-11-04: análise de segurança do sec: 10 achados (SEC-R1..R10) com
  impacto nas tasks 2, 5, 8, 9 e Checkpoint Core; roteiro manual gravado;
  P-SEC1 (hardening aditivo dos containers rootless) pendente de decisão
  humana.
- 2026-11-04: plano de testes (qa) persistido na seção "Plano de Testes
  (qa)". Novos testes concentrados em
  `tests/bootstrap/test_ai_memory_provision.py` (unit, fake rootless)
  mais fixtures Concordion A13-01/A13-02 e SEC-22; nenhum teste existente
  editado (AD-11); suítes de especialidade e agregador `testes-produto`
  sem mudança neste ciclo; roteiro manual de segurança delegado ao sec
  (M3); pontos de atenção PA-1 (especialidade da Adr0013Fixture), PA-2
  (modo root real) e PA-3 (dependência de P-SEC1).
- 2026-11-04: revisão do plano (rev): 7 achados (REV-R1..R7). Bloqueante
  REV-R1: P-SEC1 decidida pelo humano (três restrições de hardening nos
  dois containers rootless) não propagada para tasks 4/5, ADs, Regras de
  Produto, cenários T4/T5, SEC-22, M1 e Checkpoint Core; PA-3 e Impacto
  seguem condicionais. Média REV-R2: especialidade da Adr0013Fixture
  indecisa entre Task 8 (backend) e PA-1/CA-4 (seguranca). Veredicto:
  bloqueado até a atualização do plano.
- 2026-11-04: devflow routeou os achados REV-R1..R7 ao eng-software,
  reutilizando a sessão de planejamento
  (ses_e579b8dc4ffeWWXu7bG8wQLiF3) para propagar a P-SEC1 decidida e
  corrigir os demais achados; segunda revisão automática do rev agendada
  após o bloqueante corrigido.
- 2026-11-04: correções REV-R1..R7 aplicadas pelo eng-software (seção
  "Correções aplicadas" da revisão). Destaques: novo AD-12 consolida o
  hardening rootless obrigatório (P-SEC1) com exceção tmpfs mínima
  registrável no Checkpoint Core; Adr0013Fixture fixada na lista
  `seguranca`; T7.3 incondicional e T5.6 novo (contagens: 30 unit, 33
  cenários). Plano pronto para a segunda revisão automática do rev.
- 2026-11-04: segunda rodada da revisão do plano (rev): REV-R1..R7
  verificados como efetivamente corrigidos (P-SEC1 propagada como AD-12
  obrigatório em tasks/ADs/Regras de Produto/cenários/SEC-22/M1/
  Checkpoint Core; Adr0013Fixture fixada em `seguranca`; T7.3
  incondicional e T5.6 novo, contagens 30 unit/33 cenários confirmadas).
  Um achado remanescente (REV-R8, Baixa): a Regra de Produto "proxy sem
  `--user`" contradiz a opcionalidade `65534:65534` do AD-12/P-SEC1 e a
  validação do proxy não define `Config.User` esperado. Veredicto:
  aprovado com melhorias opcionais. Ajuste mecânico: registro do devflow
  compactado para respeitar o limite de 120 colunas.
- 2026-11-04: Construção iniciada (eng-software, zai-coding-plan/
  glm-5.3-flash, instância nova por troca de modelo). REV-R8 resolvido
  no plano: proxy sem `--user`, validação exige `Config.User` ausente ou
  vazio (AD-12, Regras de Produto e Task 5 alinhados; plano commitado em
  29f71f5c). Task 1 concluída e commitada (a66b3b52): detecção do modo
  rootless via `docker info --format` com SecurityOptions, fixture
  estendida de forma aditiva; suíte completa com 14 falhas pré-existentes
  de ambiente confirmadas idênticas no baseline (sem relação com o
  ciclo).
- 2026-11-04: Task 2 parada no GATE HUMANO conforme instrução do
  devflow: digests de `alpine/socat` obtidos da API do Docker Hub (índice
  OCI 466c8a03..., linux/amd64 f99efbac..., imagem de 2026-10-31, base
  alpine 3.24.3, sem User/EXPOSE/HEALTHCHECK) com material da revisão
  SEC-R1 arquivado em "## Perguntas". Constantes e teste de pins não
  entram no código antes da revisão do `sec` e da aprovação humana do
  pin. Tasks 3 a 11 aguardam o destravamento do gate.
- 2026-11-05: revisão SEC-R1 do `sec` arquivada no plano (imagem APTA,
  7/7 critérios; achados RV-1..RV-3, todos baixos; pin validado
  localmente por pull e manifest inspect). Construção retomada
  (eng-software, glm-5.3-flash): gate APROVADO pelo humano em
  2026-11-05, pin do `alpine/socat` liberado; constantes e teste de
  pins entram no código e Tasks 3 a 11 seguem na ordem das fases.
- 2026-11-05: Task 2 concluída e commitada (84d8d907): constantes
  `AI_MEMORY_PROXY_IMAGE_*` com o pin aprovado e teste de pins novo;
  suíte completa com PATH via `fnm env` mostra 7 falhas de ambiente,
  subconjunto estrito do baseline de 14 (nenhuma falha nova).
  Checkpoint da Foundation: suíte verde no critério do baseline e pin
  aprovado; Phase 2 liberada.
- 2026-11-05: Task 3 concluída e commitada (c057bd95): rede
  `ai-memory-publish` garantida só em rootless com validação de
  isolamento, exclusividade do sidecar e marker de ownership; rede
  internal aceita `ai-memory-proxy`; fixture com estado por rede.
- 2026-11-05: revisão de segurança da imagem (sec, SEC-R1): veredito
  APTA. Digests validados localmente (índice OCI 466c8a03... aponta o
  linux/amd64 f99efbac...); pacotes = base alpine 3.24.3 corrigida
  (point release de segurança 2026-10-21) + socat 1.8.1.3-r0 (não
  afetado por CVE-2026-56123); zero SUID/SGID; sem EXPOSE/HEALTHCHECK;
  root interno aceito pelo desenho aprovado (AD-12). Pin recomendado:
  linux/amd64 `f99efbac...` como referência de uso + índice
   `466c8a03...` como constante de proveniência. Limitação registrada:
   sem scanner local (RV-2). Gate segue aberto até a aprovação humana.
- 2026-11-05: Task 4 concluída e commitada (0d941995): container
   ai-memory em rootless com `--user 0`, sem publish, label `sidecar` e
   hardening AD-12; validação rootless de container existente exige a
   política completa e rejeita divergência com rollback + reexecução sem
   destruir o container; modo root preservado byte a byte; fixture do
   fake agora reflete as flags do `run` no inspect, como o Docker real.
- 2026-11-05: Task 5 concluída e commitada (aa7c5f7e): proxy sidecar
   `ai-memory-proxy` gerenciado só em rootless, com validação completa
   do existente (SEC-R2 inclui Entrypoint/Cmd do repasse socat) ou
   criação + connect na ordem run→connect; pull do proxy pelo digest
   pinado; probe de porta antecipado em rootless (REV-R7); modo root sem
   nenhum comando de proxy. Alteração de spec registrada: T1.4
   pull_count 1→2 (pull do proxy aprovado nesta task).
- 2026-11-05: Task 6 concluída e commitada (3b4761a6): em rootless a
   URL MCP vem da publicação efetiva do proxy (binding único loopback →
   URL canônica; divergente/ausente/múltiplo → erro com rollback +
   reexecução); fallback bridge-ip restrito ao root; probe em rootless
   só consulta a URL canônica; allowlist e repasse TCP guardados por
   teste estático. Phase 2 (Provisionamento rootless) avança para a
   Task 7 (rollback).
- 2026-11-05: Task 7 concluída e commitada (93c0b710): rollback remove
   proxy antes do ai-memory, publish network só com marker de ownership
   e internal owned, volume preservado; contagens do modo root intactas
   (guardião T7.2 sem edição); cobertura nova para Docker ausente
   (caracterização REV-R6); pendência T3.5 cumprida. Phase 2 concluída;
   segue Checkpoint Core (execução real na máquina com migração
   validada pelo humano).
- 2026-11-05: migração real executada na máquina (rollback + bootstrap):
   container manual removido com dados preservados; provisionamento
   rootless completo (dois containers com hardening AD-12 confirmado por
   inspect, /data gravável sem exceção tmpfs, repasse proxy HTTP 405,
   URL canônica em marker). Checkpoint Core aguarda VALIDAÇÃO HUMANA
   antes das tasks de documentação (gate registrado em "## Perguntas").
- 2026-11-06: decisão humana aplicada (Opção 1, aprovada por vitor
   medina em 2026-11-05): 12 testes de spec com probe de porta isolado
   (af5a1472); testes de porta ocupada mantêm probes próprios. Alvo com
   o produto em pé: 12 passed. Suíte completa: 1131 passed, 7 failed de
   ambiente (baseline), nenhuma nova. Tasks 9-11 destravadas.
- 2026-11-06: Tasks 9-11 concluídas e a Construção chegou ao fim.
   Task 9 (50046ec0): SEC-22 na spec de segurança com fixture lendo
   todos os valores da tabela e veredito agregado incluído. Task 10
   (f23ada7e): diagramas C4 L1-L3 regenerados com o par ai-memory +
   proxy socat e as redes exclusivas. Task 11 (629cfd81): README fiel
   ao desenho rootless (pull automático do proxy, sem ação user-space
   nova; rollback remove proxy e duas redes). Suíte completa final:
   1132 passed, 7 failed de ambiente (baseline), nenhuma nova.
   Pendências para a fase de Testes (não são desta fase): suítes
   Concordion por especialidade (listas `seguranca` com A13-01/A13-02 e
   SEC-22), agregador testes-produto e revisão do ciclo.
- 2026-11-05: Checkpoint Core VALIDADO pelo humano (vitor medina);
   verificação independente do devflow confirmou containers de pé,
   endpoint HTTP 405 e bloco MCP declarado. Tasks 8-11 liberadas.
   Instrução adicional: registros de decisão/aprovação humana em
   artefatos de produção identificam o humano pelo git user.name do
   checkout (vitor medina); sem nome, "humano" com registro da ausência.
- 2026-11-05: Task 8 concluída e commitada (2ef2f0f5): ADR-0013 criada
    (autocontida, asserções A13-01/A13-02, fixture lê valores da spec),
    Adr0013Fixture registrada na lista seguranca, ADR-0008 marcada
    superseded com nota, guardiões pytest novos e parametrização de infra
    Concordion estendida. Suíte completa adiada por conflito entre o
    probe real de porta e o produto em pé na máquina (12 testes);
    decisão pedida ao humano em "## Perguntas". Tasks 9-11 aguardam a
    decisão antes de prosseguir.
- 2026-11-06: revisão da construção (rev): construção fiel ao plano
    aprovado (AD-1..AD-12, P-SEC1 confirmada nos dois containers em
    código e em máquina real, SEC-R1..R10, guardiões sem edição,
    edição dos 12 testes restrita à decisão humana, documentação
    autocontida e coerente). 4 achados Baixa: REVC-1 duplicata do bloco
    de critérios da Task 2 no plano; REVC-2 mensagem de erro cita rede
    errada no parse do inspect da publish; REVC-3 tabela SEC-22 abaixo
    do mínimo da SEC-R10 (`--user 0` e digest do índice OCI cobertos
    só na A13-01); REVC-4 frase do L1 imprecisa sobre o fallback do
    modo root. Veredicto: aprovado com ressalvas; nenhum achado impede
    a fase de Testes.
- 2026-11-06: REVC-1, REVC-2 e REVC-4 corrigidos pelo eng-software.
   REVC-1 (plano): duplicata do AC da Task 2 removida. REVC-2 (código,
   ee6f7333): nome da rede parametrizado na mensagem de inspeção
   inválida, com teste novo que valida as duas redes (RED comprovou o
   bug na publish; suíte completa 1133 passed, 7 failed de ambiente,
   nenhuma nova). REVC-4 (docs, 9cf3bec9): L1 ajustado para
   "URL pelo loopback; fallback bridge só no root". REVC-3 segue com o
   curador-produto (tabela SEC-22 intocada por esta correção).
- 2026-11-06: REVC-3 corrigido pelo curador-produto: tabela SEC-22 da spec
   de segurança ampliada ao mínimo da SEC-R10 (digest do índice OCI do
   proxy, `--user 0` e hardening do servidor rootless), com valores
   idênticos aos da A13-01 e do código e remissão na seção à ADR-0013;
   fixture Groovy e teste pytest da SEC-22 sem edição (chaves exigidas
   preservadas; entradas novas toleradas pela leitura dinâmica da
   tabela). Execução Concordion e pytest fica com o eng-software no
   commit e na fase de Testes. Correções REVC-1..REVC-4 concluídas.
- 2026-11-06: validação do REVC-3 pelo eng-software e commit da edição
   (0e576fd0): pytest de security_spec/sec22 verde, guardiões
   bootstrap + concordion_infra sem falhas novas, suíte completa 1133
   passed com as 7 falhas de ambiente do baseline; gradle ausente no
   ambiente, Concordion da lista `seguranca` permanece para a fase de
   Testes. Revisão da Construção encerrada com os 4 achados corrigidos.
- 2026-11-07: execução final da fase TESTES (qa, glm-5.3-flash, HEAD
   79722c6b). Agregador `testes-produto`: fail com 5 findings bloqueantes
   (pytest com as 7 falhas do baseline de ambiente, nenhuma nova do ciclo;
   pwsh ausente; gitleaks ausente; Concordion backend e seguranca parados
   no daemon do gradle). Causa raiz nova registrada: o `install_java` do
   bootstrap aplica bit de execução só a `bin/java`, deixando
   `lib/jspawnhelper` e os demais binários do JDK sem `+x`, o que impede
   todo fork partindo de um JVM (daemon do gradle, `renderAdrSpecs`) e o
   próprio `javac`; correção é do eng-software com reinstalação user-space
   do JDK. Roteiros manuais: M1, M2, M4, M6, M7 e M8 aprovados; M3 pendente
   (roteiro do sec, instância própria na sequência); M5 pendente (rollback
   destrutivo conflita com a restrição de manter o produto de pé; decisão
   devolvida ao devflow). Critérios: CA-2 e CA-8 atendidos; CA-3 e CA-7
   parciais; CA-1 e CA-6 não atendidos; CA-4 e CA-5 bloqueados por
   ambiente. Estado final da máquina provisionado e funcional (CA-8);
   nenhuma falha corrigida pela fase de Testes.
- 2026-11-07: correção do jspawnhelper (causa raiz da falha do agregador
   na fase TESTES), pelo eng-software (e7e1a504): extração de tar
   replica os bits de execução declarados pelo próprio tar; detecção
   java valida a instalação user-space e marca quebra quando
   lib/jspawnhelper está sem exec, levando o bootstrap a reinstalar
   (reparo idempotente). Testes TDD novos (4), suíte completa 1137
   passed com as 7 falhas de ambiente do baseline. Verificado na
   máquina: bootstrap detectou, reinstalou, jspawnhelper 0755 e fork
   de JVM via ProcessBuilder/jshell com sucesso (fork-ok). Agregador
   e Concordion voltam à execução do qa.
- 2026-11-07: M3 (verificações de segurança em máquina real) executado
   pelo sec: veredicto APROVADO, nenhum achado novo. Containers e redes
   conformes ao desenho: pins exatos (socat f99efbac..., ai-memory
   5ce8700b...), Entrypoint/Cmd do proxy idênticos ao repasse previsto
   (SEC-R2 confirmada em máquina real), hardening AD-12 completo nos
   dois containers (CapDrop ALL, no-new-privileges, read-only, /data
   gravável no servidor), publish somente 127.0.0.1:49374, egress do
   servidor ausente (sem rota default; DNS externo bloqueado), dados
   0700 do usuário, redes exclusivas com markers. Duas verificações
   acopladas ao M5: teste ativo da bridge default (exige criar
   container) e listener residual pós-rollback (exige rollback).
- 2026-11-07: segunda correção de falha de ambiente da execução final,
   pelo eng-software (38cd2713): o bloco marcado bootstrap-path do
   profile sobrescrevia as entradas a cada ferramenta portátil (só a
   última sobrevivia), explicando o fenômeno do sumiço recorrente de
   binários (pwsh e gitleaks ausentes no agregador, reinstalações do
   zero). O bloco agora acumula entradas (ordem de inserção, sem
   duplicar), com novo leitor marked_block_content. TDD (RED→GREEN),
   suíte completa 1138 passed com as 7 falhas de ambiente do baseline.
   Reparo real: bootstrap reexecutado, bloco lista as cinco entradas e
   shell novo resolve pwsh, gitleaks, java e gradle.
- 2026-11-07: segunda rodada da Revisão da Construção (rev): os dois fixes
   de falha de ambiente (e7e1a504 jspawnhelper; 38cd2713 bloco
   bootstrap-path acumulativo) são fiéis às causas raiz, com TDD e sem
   efeitos colaterais; verificação pontual REVC-R8 confirmada (ajuste
   aplicado no commit 29f71f5c, sem contradição com a P-SEC1; T5.2 define
   o `Config.User` esperado); evidências reais re-verificadas em máquina
   (jspawnhelper 0755, bloco com cinco entradas, `bash -ic` resolvendo as
   ferramentas). 3 achados Baixa: REVC-5 (descrição "sem reordenar"
   imprecisa no caso de re-execução de entrada intermediária), REVC-6
   (campo Status do plano defasado) e REVC-7 (três linhas acima de 120
    colunas coladas pelo commit 0d262d51). Aprovado com melhorias
    opcionais; ciclo retorna à fase de Testes.
- 2026-11-07: segunda execução final da fase TESTES (qa, glm-5.3-flash,
    HEAD c3b34640), com o ambiente reparado. Agregador: fail com 3
    findings bloqueantes (evoluiu de 5). PSScriptAnalyzer e gitleaks
    destravados (pwsh e gitleaks presentes); gradle daemon destravado:
    Concordion backend executou pela primeira vez no ciclo e PASSOU;
    pytest evoluiu para 6 failed (todas do baseline de ambiente; a falha
    de concordion_infra destravou com o JDK reparado), 1139 passed,
    cobertura 86.32%. NOVO BLOQUEIO revelado pelo Concordion seguranca
    (primeira execução real): Adr0013Fixture reprova A13-01 e A13-02 e
    SegurancaFixture reprova SEC-22 (vereditos agregados falham por
    consequência; SEC-01..SEC-11 e SEC-21 passam). Causas registradas
    pelo qa (replicação fiel das condições das fixtures): a Adr0013Fixture
    exige literais que o código mantém como constantes equivalentes
    (`"ai-memory-proxy"` vs `AI_MEMORY_PROXY_NAME`; URL canônica literal
    vs `AI_MEMORY_MCP_URL` importada) e a SegurancaFixture exige no README
    a substring contígua "sem rota de saída padrão", que está quebrada de
    linha (README linhas 113-114). Comportamento validado pelos 89 casos
    pytest do alvo: não é falha funcional detectada; correção de fixture/
    spec/README é decisão de conteúdo de spec para o devflow rotear.
    Veredicto atualizado: CA-2, CA-3, CA-4 e CA-8 atendidos; CA-1 e CA-6
    não atendidos (baseline de ambiente e exit 1 do agregador); CA-5 não
    atendido (Concordion seguranca); CA-7 parcial com M5 PENDENTE DE
    DECISÃO HUMANA (rollback destrutivo, conflito operacional registrado).
     Segunda execução final FALHOU: terceira execução exige decisão humana
     prévia (regra do ciclo). Nada corrigido pela fase de Testes.
- 2026-11-07: M5 (rollback real rootless) executado pelo sec na janela
   destrutiva autorizada pelo humano: APROVADO, sem achados. Rollback
   removeu proxy antes do servidor, as redes owned e o listener
   (verificação acoplada do sec: nenhum residual na 49374), preservou
   os dados (458/854 páginas e 737 sessões iguais ao baseline);
   re-provisionamento exit 0 com par de pé, hardening AD-12 intacto,
   publish só em 127.0.0.1:49374, probe HTTP 405; teste ativo da
   bridge default bloqueado nos dois alvos (gateway e IP da internal).
   Downtime ≈ 3min47s. Update de veredito: CA-7 passa a ATENDIDO
   (M1..M8 todos executados com resultado conforme esperado; demais
   itens do veredito da segunda execução inalterados, decisão sobre as
   correções de fixture A13/SEC-22 segue com o devflow/humano).
- 2026-11-07: correção das fixtures Concordion da lista seguranca,
   desalinhos da 2ª execução final, conforme aprovado pelo humano
   (vitor medina): Adr0013Fixture (501c9174) passa a exigir referência
   às constantes nos pontos de uso (AI_MEMORY_PROXY_NAME,
   AI_MEMORY_MCP_URL, socat e detecção rootless), mantendo as
   constanteContem; SegurancaFixture (ed8ba5a6) ganha contémNormalizado
   para prosa do README (SEC-21/SEC-22, word-wrap de 120 colunas) e o
   alinhamento do pull de SEC-06 (terceiro desalinho da mesma família,
   descoberto na validação local; nota de escopo em "## Perguntas").
    Validação local: gradle seguranca reproduziu a reprovação antes e
    BUILD SUCCESSFUL depois (Seguranca 15/0, Adr0013 3/0, Adr0006 2/0,
    Adr0008 4/0 com clean); meta suíte testes-produto/tests 5 passed.
    Agregador não executado: 3ª execução final é do qa.
- 2026-11-07: devflow registrou, por decisão humana (vitor medina), a
    melhoria de template de planos de teste (roteiros destrutivos
    classificados desde a aprovação do plano, com downtime estimado e
    janela autorizada) como proposta pós-ciclo em
    `backlog/escoposEmAberto.md` (arquivo novo). Commit do backlog e
    deste registro fica para o próximo ponto de salvamento do
    eng-software (único committer). Aprovação da extensão SEC-06 e a
    liberação da 3ª execução final seguem pendentes de decisão humana.
- 2026-11-07: devflow registrou decisão humana (vitor medina): correção
    da SEC-06 MANTIDA (extensão pelo mesmo princípio aprovado) e 3ª
    execução final do agregador LIBERADA. devflow acionou o qa (mesma
    instância) para a execução.
- 2026-11-07: 3ª execução final (qa): exit 1 com 1 finding — somente as
    6 falhas pytest do baseline de ambiente (browser_test, doc_extract,
    svgtoimage x3, web_research), nenhuma do ciclo; 1139 passed, 1
    skipped, cobertura 86,32%; Concordion backend e seguranca verdes;
    PSScriptAnalyzer, gitleaks, pip-audit e bandit limpos. Curador
    validou a evidência: APROVADA, com parecer técnico de que o
    baseline é reproduzível, pré-existente e sem falha do conjunto
    acumulado; ressalvas: causa raiz fina por teste não registrada e
    agregador tecnicamente fail.
- 2026-11-07: decisão humana (vitor medina): NÃO aceitar o baseline
    como exceção; ANALISAR PARA RESOLVER as 6 falhas de ambiente. Status
    voltou a CONSTRUÇÃO; após o fix, valerá Revisão da Construção
    (série não reinicia) e nova execução final pelo qa.
- 2026-11-07: baseline resolvido pelo eng-software em 3 famílias de
    causa (chromium-deps user-space + injeção pelo repo com TDD;
    docling modelos offline + stderr artefato no CLI com TDD; browser do
    venv crawl4ai). Suíte 1152 passed, 0 failed, 1 skip declarado.
    3ª rodada da Revisão da Construção (rev ses_e2300bea7ffeS1ozq5es8B1rAR):
    aprovada com ressalvas, REVC-8..12 corrigidos (README, docstring,
    contagens, RED, roteiro ADR-0002) e commitados; decisão humana:
    seguir direto sem rodada extra. 4ª execução final (qa): PASS,
    exit 0, zero findings, cobertura 86,46%, CA-1..CA-8 atendidos.
    Curador validou a evidência: APROVADA. Status: FINALIZAÇÃO.
- 2026-11-07: revisão de encerramento do curador: OK, especificações
    íntegras e links resolvidos; lacuna menor (backlog referenciava o
    caminho do plano, que a finalização exclui) ajustada pelo devflow
    (referência agora aponta para docs/changes/). Commit do ajuste e
    dos artefatos da finalização: eng-software, após autorização.
- 2026-11-14: terceira execução final da fase TESTES (qa, glm-5.3-flash,
    HEAD 8a917def), com as correções das fixtures aprovadas pelo humano.
    Agregador: exit 1 com exatamente 1 finding bloqueante, cujo conteúdo
    é exclusivamente o pytest com as 6 falhas do baseline de ambiente
    pré-existentes ao ciclo (1139 passed, 1 skipped declarado, cobertura
    86.32%). Nenhuma falha fora do baseline. Concordion seguranca
    corrigido e verde em máquina: Adr0006 2/0, Adr0008 4/0, Adr0013 3/0
    (A13-01/A13-02 e veredito agregado `pass`) e Seguranca 15/0 (SEC-22 e
    vereditos `pass`); Concordion backend sem finding. PSScriptAnalyzer,
    gitleaks, pip-audit e bandit limpos; scripts de suíte sem mudança no
    ciclo (diff vazio re-verificado). Veredicto consolidado: CA-2, CA-3,
    CA-4, CA-5, CA-7 e CA-8 atendidos (CA-7 fechado com o M5 já aprovado
    pelo sec em janela autorizada pelo humano); CA-1 e CA-6 não atendidos
    na letra (apenas pelo baseline de ambiente, idêntico nas três
    execuções). Estado final da máquina provisionado e funcional. Decisão
    de fechamento (aceitar baseline como exceção ou exigir ambiente
    verde) segue para o curador-produto/humano. Nada corrigido pela fase
    de Testes.
- 2026-11-14: validação da evidência do agregador pelo curador-produto
    (passo 6.3): APROVADA. Três execuções documentadas com comandos,
    saídas, diagnósticos e comparativos; veredito consolidado cobre
    status (`fail`), findings (1 bloqueante = pytest com o baseline de
    ambiente), cobertura (86,32%) e CA-1..CA-8 atualizados; Concordion
    seguranca com A13-01/A13-02 e SEC-22 verdes; Adr0013Fixture na
    especialidade `seguranca` do `build.gradle` (consistente com a
    spec); suíte meta justificadamente fora (scripts sem mudança, diff
    vazio). Parecer técnico sobre o baseline: a evidência sustenta que
    nenhuma das 6 falhas é do conjunto acumulado do ciclo (testes
    nomeados em áreas intocadas, baseline pré-ciclo confirmado por
    stash, passed só cresce por testes novos, guardiões verdes) e o
    baseline é reproduzível (idêntico nas três execuções; evolução
    14→7→6 explicada e documentada); ressalvas: causa raiz fina por
    teste e reparo user-space não registrados; o agregador permanece
    tecnicamente `fail` (falha determinística não vira OK). Aceitar o
    baseline como exceção do CA-1/CA-6 ou exigir ambiente verde é
    decisão do humano via devflow. Sem edição de artefatos de
    produção; nada commitado pelo curador.
- 2026-11-14: resolução do baseline de ambiente, decisão do humano
   (vitor medina: NÃO aceitar baseline como exceção; ANALISAR PARA
   RESOLVER). Causas raiz finas registradas na seção TESTES: (1)
   bibliotecas de sistema ausentes para o chromium user-space
   (browser_test e svgtoimage x3), reparadas com extração de .deb em
   ~/.local/share/chromium-deps e injeção de LD_LIBRARY_PATH pelo
   código (6d241548, TDD); (2) docling 2.147: modelos HF ausentes no
   modo offline do CLI (reparo com docling-tools + warm-up com rede) e
   semântica nova de falha para PDF sem texto, com diagnóstico
   padronizado agora anexado pelo CLI (a6c27852, TDD); (3) revisão de
   browser própria do venv do crawl4ai (reparo com playwright install
   do venv). Suíte completa: 1152 passed, 0 failed, 1 skipped de
   plataforma — ambiente 100% verde. Agregador volta ao qa.
- 2026-11-14: terceira rodada da Revisão da Construção (rev, instância
   nova glm-5.3) sobre a resolução do baseline: fidelidade causa raiz →
   correção confirmada nas três famílias; nenhuma amenização de teste
   (diff apenas aditivo; único skip é o de plataforma pré-existente);
   TDD demonstrado em execução no pai 8a917def (ModuleNotFoundError em
   browser_runtime; stderr sem "artefato" no doc_extract com docling
   fake); efeitos colaterais verificados (injeção condicionada e
   escopada ao processo pytest; guardião do servidor de modelo intacto;
   stderr do doc_extract aditivo; spec e testes-produto intocados);
   suíte re-executada: 1152 passed, 0 failed, 1 skipped, 31 deselected
   (171s) + guardiões bootstrap/concordion_infra 251 passed + ruff
   limpo. Achados: REVC-8 (Média: premissa chromium-deps sem registro
   no README de dependências), REVC-9..12 (Baixa: docstring imprecisa,
   contagem de testes, RED não registrado na seção, falsos positivos
   no roteiro manual da ADR-0002). Veredicto: aprovado com ressalvas;
   ciclo pode voltar ao qa para a 4ª execução final. Nada corrigido
   pelo rev; nada commitado.
- 2026-11-14: correções da 3ª rodada de revisão atribuídas ao
   eng-software: REVC-8 (procedimento user-space do chromium-deps
   registrado na seção de dependências do README, b1097f56), REVC-9
   (docstring de browser_runtime alinhada ao fluxo real: o bootstrap
   não provisiona o diretório, b1097f56), REVC-10 (contagem 5→6 testes
   unitários com enumeração) e REVC-11 (nota de RED anexada à seção de
   evidências, referenciando a demonstração executável da revisão).
    REVC-12 é do curador-produto (não tocado). Commit do
    backlog/escoposEmAberto.md com conteúdo intocado (1259a18d),
    pendência de salvamento encerrada por decisão humana do devflow.
    Mudanças de doc/docstring/contagem: suíte completa não re-executada;
    nenhum teste alterado.
- 2026-11-14: REVC-12 corrigido pelo curador-produto: o roteiro manual da
    ADR-0002 passou a classificar os resultados do `git grep -nE
    "sudo|apt-get|LD_LIBRARY_PATH" -- tests/`, que não retorna vazio por
    construção. Legítimas: (a) ocorrência do termo dentro de
    asserção/docstring que POLICIA a proibição (guardião
    test_launch_command_uses_elf_library_path_without_ld_library_path;
    guardiões de bootstrap que vedam sudo/instaladores, inclusive a
    mensagem "não use sudo") e (b) herança de ambiente escopada ao
    processo pytest (conftest via with_browser_library_path com o
    diretório user-space do chromium, no-op sem o diretório, coberta por
    tests/lib/test_browser_runtime.py). Violação: sudo/apt-get como
    comando efetivo ou LD_LIBRARY_PATH na linha de comando do servidor
    de modelo. Nota autocontida gravada na própria ADR-0002 (sem
    identificadores do plano); as 15 ocorrências atuais em tests/
    enquadram-se nas classes legítimas (verificadas por leitura, sem
    execução de suíte). ADR-0002 e plano editados; validação de suíte e
    commit ficam com o eng-software na sequência.
- 2026-11-14: REVC-12 validado e commitado pelo eng-software: a
   classificação do roteiro da ADR-0002 corresponde ao código real
   (guardião do servidor de modelo, injeção escopada do conftest com
   no-op sem o diretório e cobertura por test_browser_runtime); o
   comando do roteiro executado localmente mostrou 15 ocorrências, todas
   das classes legítimas. Com isso a 3ª rodada da Revisão da Construção
   fecha com REVC-8..12 resolvidos e commitados. Agregador volta ao qa.
- 2026-11-15: 4ª execução final da fase TESTES (qa, glm-5.3-flash, HEAD
   2f0fbe8c; autorização do humano vitor medina para seguir direto após a
   3ª rodada de revisão). Agregador `testes-produto`: PASS pela primeira
   vez no ciclo, exit 0, zero findings (evolução 5 → 3 → 1 → 0). Suíte
   pytest 1152 passed, 0 failed (baseline de ambiente zerado pelo
   eng-software), 1 skipped de plataforma declarado; cobertura 86.46% ≥
   70%. Concordion backend exit 0 e seguranca verde (Adr0006 2/0,
   Adr0008 4/0, Adr0013 3/0, Seguranca 15/0); PSScriptAnalyzer, gitleaks,
    pip-audit e bandit sem finding; scripts de suíte sem mudança no ciclo
    (diff vazio re-verificado). Todos os CA-1..CA-8 ATENDIDOS; conjunto
    acumulado do ciclo aprovado nesta execução; evidência pronta para
    validação do curador-produto (passo 6.3 do Framework).
- 2026-11-15: validação da evidência da 4ª execução final pelo
    curador-produto (passo 6.3): EVIDÊNCIA APROVADA. Quatro execuções
    rastreáveis (5 → 3 → 1 → 0, cada uma com causa e resolução
    registradas: bootstrap-path, jspawnhelper, fixtures A13/SEC-22 por
    decisão humana, resolução do baseline pytest revisada na 3ª rodada);
    veredito consolidado cobre status (`pass`), findings (zero) e
    cobertura (86,46% ≥ 70%); CA-1..CA-8 todos atendidos e coerentes;
    Concordion seguranca com A13-01/A13-02 e SEC-22 verdes (Adr0013 3/0,
    Seguranca 15/0); especialidade das fixtures consistente com o
    `build.gradle` e a spec; suíte meta justificadamente fora; melhoria
    da validação anterior atendida (JSON integral colado). Nenhuma
    falha, nenhuma lacuna. Fase TESTES concluída para os fins do ciclo;
    nada commitado pelo curador.
- 2026-11-15: revisão de encerramento do curador-produto (pré-autorização
    do Fluxo de Finalização): OK com 1 lacuna menor. Índice da
    Especificação íntegro (ADR-0013 em `docs/adr/`; ADR-0008 superseded
    com nota e link; nenhum elemento fora); links verificados entre
    AGENTS.md, docs/README.md, testes-por-especialidade, ADR-0008↔0013,
    SEC-22→ADR-0013 e diagramas C4 (nenhum quebrado); ADR-0013
    autocontida; SEC-22 no mínimo SEC-R10; README com chromium-deps e
    rollback coerentes (M4/M5/M8); Registro de Alterações previsto na
    Especificação e formato do repo confirmado (arquivo por ciclo +
    índice decrescente); plano consistente para virar registro. Lacuna:
    `backlog/escoposEmAberto.md` referencia o caminho do plano que a
    finalização excluirá — ajuste de 1 linha, rotear pelo devflow. A
    finalização (por solicitação, após autorização humana) incluirá:
    registro curto do ciclo em docs/changes/ (resumo, participantes com
    vitor medina como humano, artefatos tocados, evidência final),
    entrada no topo do índice, verificação de ambos e só então exclusão
    do plano e auxiliares. Nada commitado pelo curador.
- 2026-11-15: finalização autorizada pelo humano (vitor medina); passo 1
    executado pelo curador-produto: registro do ciclo criado em
    `docs/changes/2026-11-15-ai-memory-rootless-sidecar.md` (formato do
    repo: Resumo, Participantes com papéis e modelos, Especificações e
    artefatos tocados com commits de referência, Evidência final da 4ª
    execução; autocontido, sem vocabulário interno do plano) e índice
    `docs/changes/README.md` atualizado com a entrada no topo. Ambos
    verificados: formato alinhado à entrada existente, link do índice
    resolvendo, título/data/resumo coerentes. Próximos passos acordados:
    commit do estado final (eng-software), ajuste da referência do
    backlog ao plano, exclusão do plano e auxiliares (curador-produto,
    após verificação) e commit da exclusão. Nada commitado pelo curador
    neste passo.
