# ADR-0013: ai-memory em Docker rootless com proxy sidecar

- **Status:** Aceita
- **Data:** 2026-11-05
- **Escopo:** bootstrap do ai-memory, containers e redes Docker, rollback
- **Supersedes:** [ADR-0008](0008-ai-memory-bootstrap-mcp.md), que permanece
  como histórico; pins do ai-memory, marcador de prontidão e adapters
  condicionais herdados dela continuam válidos e descritos aqui.

## Contexto

O provisionamento do ai-memory ([ADR-0008](0008-ai-memory-bootstrap-mcp.md))
roda o servidor em uma rede Docker `internal` sem rota de saída e resolve o
endpoint MCP pela publicação de porta `127.0.0.1:49374` ou, sem publicação
efetiva, pelo IPv4 do container na bridge interna.

Em Docker rootless, a rede interna vive em namespace de rede próprio do
daemon sem privilégio e não existe rota do host até o IPv4 interno: o
fallback de bridge não funciona. Em ambientes com o daemon em rootless, o
provisionamento precisa de outro caminho de publicação sem abrir mão do
isolamento de egress do servidor.

Além disso, o hardening mínimo do container (usuário fixo, queda de
capacidades, sem escalada de privilégio, rootfs somente leitura) não era
exigido pela validação de estado existente, permitindo um container criado
manualmente fora do desenho gerenciado conviver com a integração ativa.

## Decisão

O bootstrap detecta o modo do daemon em uma única chamada
`docker info --format '{{json .SecurityOptions}}'`: modo rootless é a
presença de `name=rootless`. SecurityOptions ausente, nulo, não lista ou
ilegível é erro acionável; o modo nunca é adivinhado. Uma chamada só: a
contagem de comandos observada pelos testes de idempotência não muda.

**Modo root:** o fluxo permanece exatamente o atual (publicação direta
`127.0.0.1:49374` no servidor e fallback ao IPv4 da bridge interna).
Nenhuma flag nova, nenhum comando de proxy.

**Modo rootless** o provisionamento passa a ser:

1. Garantir as duas redes user-defined com ownership registrada em
   marcadores: `ai-memory-internal` (bridge `--internal`, sem egress,
   exclusiva, como hoje) e a nova `ai-memory-publish` (bridge com gateway,
   dedicada ao lado público do proxy, exclusividade verificada e marcador
   `.bootstrap-publish-network-created`). Rede preexistente que não foi
   criada pelo bootstrap não ganha marcador nem é adotada.
2. Garantir o servidor `ai-memory` com `--user 0`, sem `--publish`, label
   `opencode-config.ai-memory-host-policy=sidecar` e o hardening descrito
   adiante. Em rootless, o uid 0 do container mapeia para o uid real do
   usuário no host, o que resolve os locks do libgit2 no diretório de
   dados mantido com dono e permissão do usuário (0700).
3. Validar o healthcheck do servidor antes de prosseguir.
4. Garantir o proxy sidecar `ai-memory-proxy`: imagem `alpine/socat`
   pinada por digest (`alpine/socat:latest@sha256:f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba`,
   índice OCI
   `sha256:466c8a0383e16463fabdb7df01008292fb78d07da60224a46cb5d3142ce122ed`),
   criado na `ai-memory-publish` com publicação única
   `127.0.0.1:49374:49374`, comando de repasse TCP puro
   (`TCP-LISTEN:49374,fork,reuseaddr` → `TCP:ai-memory:49374`), label
   `opencode-config.ai-memory-proxy=managed`, `--restart unless-stopped`,
   sem volumes e sem `--privileged`; depois conectado à
   `ai-memory-internal` com `docker network connect`, onde alcança o
   servidor por DNS. O pin foi aprovado pelo humano (vitor medina) em
   2026-11-05, após revisão de segurança do digest e do Dockerfile
   upstream.
5. Resolver o endpoint MCP pela publicação efetiva do proxy (inspect):
   binding único de loopback em `49374` implica a URL canônica
   `http://127.0.0.1:49374/mcp`. Sem fallback de bridge em rootless. O
   probe HTTP ponta a ponta (host → proxy → servidor) valida o caminho
   antes de habilitar o MCP; probe falho desabilita o MCP com erro
   acionável.
6. Gravar hooks e marcadores como hoje; os adapters e o hook continuam
   recebendo a URL canônica sem `/mcp`.

**Hardening obrigatório nos dois containers** (servidor e proxy, só em
rootless): `--cap-drop ALL`, `--security-opt no-new-privileges` e
`--read-only`. O bind `/data` do servidor segue gravável sobre o rootfs
somente leitura; a execução real de 2026-11-05 confirmou a postura sem
necessidade de exceção de tmpfs. A postura de hardening foi decidida pelo
humano (vitor medina) em 2026-11-04. O proxy roda sem `--user`, com o
usuário padrão da imagem, postura aceita na revisão de segurança.

**Validação de estado existente:** servidor ou proxy preexistente que
divergir do desenho (imagem, usuário, labels, redes, publicação,
hardening, comando) não é adotado nem destruído: o bootstrap aborta com
erro acionável orientando rollback com preservação de dados e reexecução.
Porta `49374` ocupada no host aborta antes de criar containers.

**Rollback:** além dos passos atuais, remove o `ai-memory-proxy`
(inspeciona antes; ausência tolerada sem comandos extras) e a rede
`ai-memory-publish` somente quando o marcador de ownership existe; a ordem
é proxy antes do servidor; imagens não são removidas e os dados em
`~/.local/share/ai-memory` são preservados. Sem Docker, o rollback segue
orientando reexecução e preserva o estado.

## Consequências

- Em rootless o MCP fica sempre na URL canônica via proxy; hooks e adapters
  não mudam (já consumiam URL canônica ou a de bridge do modo root).
- O servidor não tem portas publicadas nem rota de saída; a única exposição
  ao host é o binding de loopback do sidecar, com imagem, comando e
  hardening validados a cada execução.
- Proxy existente conforme é reutilizado sem recriação nem pull; proxy
  divergente ou parado bloqueia o bootstrap com erro acionável.
- O rollback do modo root não muda de comportamento: nenhum comando de
  proxy, contagens de comandos preservadas.
- Upgrade do `alpine/socat` segue o processo do ai-memory: novo pin só com
  revalidação de segurança e decisão humana explícita.
- Bifurcação root/rootless limitada a flags por container e resolução de
  endpoint; os guardiões de teste do modo root continuam valendo.

## Alternativas consideradas

- **Sidecar também no modo root:** rejeitada. Mudaria comportamento aprovado
  e em produção sem necessidade; a bifurcação mínima atual é coberta por
  testes.
- **Nginx ou proxy HTTP completo:** rejeitada. A necessidade é repasse TCP
  puro; um proxy HTTP adiciona configuração e superfície.
- **Conectar o proxy à bridge default:** rejeitada. Sem exclusividade
  verificável e sem ownership registrada para o rollback.
- **Publicar a porta direto no servidor em rootless:** rejeitada. Exporia o
  servidor MCP diretamente ao host e manteria portas publicadas no container
  que deve ficar sem egress e sem exposição; a política de publicação fica
  concentrada no sidecar.
- **`--user` fixo não root no proxy (por exemplo 65534):** rejeitada. A
  imagem não é preparada para usuário sem privilégio; o usuário padrão com
  hardening foi aceito na revisão de segurança.
- **Aceitar o container criado manualmente sem hardening:** rejeitada. A
  validação rejeita o estado divergente e orienta a migração (rollback com
  preservação de dados + reexecução), executada com sucesso em 2026-11-05.

## Asserções executáveis

A fixture lê os valores das tabelas e os compara com o código e os testes
existentes. A spec `docs/specs/Seguranca.md` executa o requisito do proxy
sidecar.

### A13-01: sidecar e redes (origem: [Decisão](#decisão))

| Entrada | Resultado esperado |
|---|---|
| Opção de rede isolada | `--internal` |
| Nome da rede isolada | `ai-memory-internal` |
| Nome da rede de publicação | `ai-memory-publish` |
| Marcador da rede de publicação | `.bootstrap-publish-network-created` |
| Nome do proxy | `ai-memory-proxy` |
| Tag da imagem do proxy | `alpine/socat:latest` |
| Digest linux/amd64 do proxy | `f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba` |
| Digest do índice OCI do proxy | `466c8a0383e16463fabdb7df01008292fb78d07da60224a46cb5d3142ce122ed` |
| Comando socat | `TCP-LISTEN:49374,fork,reuseaddr TCP:ai-memory:49374` |
| Publicação do proxy | `127.0.0.1:49374:49374` |
| Usuário do servidor em rootless | `0` |
| Label de política do host | `opencode-config.ai-memory-host-policy` |
| Valor da política do servidor em rootless | `sidecar` |
| Label do proxy | `opencode-config.ai-memory-proxy` |
| Valor do label do proxy | `managed` |
| Detecção do modo rootless | `name=rootless` |
| Queda de capacidades | `--cap-drop ALL` |
| Opção de segurança | `--security-opt no-new-privileges` |
| Rootfs somente leitura | `--read-only` |
| Teste dos pins do proxy | `test_ai_memory_proxy_release_pins_match_reviewed_artifacts` |
| Teste de criação do proxy | `test_ai_memory_rootless_creates_proxy_with_loopback_publish_and_hardening` |
| Veredito | [pass](- "?=vereditoA1301") |

[Executar A13-01](- "verificarA1301()").

### A13-02: endpoint e rollback (origem: [Decisão](#decisão))

| Entrada | Resultado esperado |
|---|---|
| URL MCP canônica | `http://127.0.0.1:49374/mcp` |
| Resolução do endpoint em rootless | `_resolve_rootless_mcp_url` |
| Validação do proxy existente | `_proxy_matches_expected_policy` |
| Mensagem de divergência do servidor | `_ROOTLESS_CONTAINER_MISMATCH_MESSAGE` |
| Mensagem de divergência do proxy | `_ROOTLESS_PROXY_MISMATCH_MESSAGE` |
| Mensagem de conclusão do rollback | `Rollback concluído; o volume de dados foi preservado.` |
| Teste do servidor em rootless | `test_ai_memory_rootless_run_uses_user_zero_sidecar_label_and_hardening` |
| Teste do endpoint resolvido pelo proxy | `test_ai_memory_rootless_mcp_url_comes_from_proxy_publication` |
| Teste do rollback rootless | `test_ai_memory_rollback_removes_proxy_and_networks_in_rootless` |
| Veredito | [pass](- "?=vereditoA1302") |

[Executar A13-02](- "verificarA1302()").

[Executar as verificações deste ADR](- "executarVerificacoes()").

O veredito agregado é [pass](- "?=veredito").
