---
name: docker-build-good-practices
description: >
  Use ao criar, revisar ou alterar Dockerfiles, contextos Docker e imagens de
  runtime. Triggers: "Dockerfile", "docker build", "Containerfile",
  "imagem Docker", "boas práticas Docker", "sem SDK na imagem",
  "imagem de runtime", "multi-stage", "containerizar".
---

# Boas práticas para builds Docker

## Regra principal

Esta skill exige que o build da aplicação ocorra antes de `docker build`.
O build deve ocorrer no host ou no CI, fora de qualquer container usado pelo
fluxo. O Dockerfile pode montar a imagem e preparar o runtime, mas não pode:

- compilar ou transpilar a aplicação;
- restaurar dependências do projeto;
- executar testes ou testes de integração;
- gerar código, assets ou bundles;
- empacotar a aplicação;
- executar migrações ou tarefas de desenvolvimento;
- instalar SDKs, compiladores ou ferramentas de construção.

Multi-stage não abre exceção. Um estágio chamado `build`, `builder`, `test` ou
`dev` que execute essas tarefas viola esta política, mesmo que a imagem final
copie apenas um artefato.

O agente deve separar duas decisões:

1. **Como preparar o artefato:** host ou CI, antes de `docker build`.
2. **Como montar e executar a imagem:** Dockerfile e imagem de runtime.

Se o artefato não estiver pronto, o agente deve reportar um bloqueio. O agente
não deve adicionar comandos de build ao Dockerfile para contornar a ausência.

## Fluxo obrigatório de construção

Este fluxo se aplica à construção da imagem. Quando o agente estiver apenas
revisando um Dockerfile, siga a seção `Uso pelo revisor` e não execute este
fluxo.

1. Leia o projeto e identifique o comando de build, o artefato de saída, as
   dependências de produção e a arquitetura de destino.
2. Execute compilação, testes, restauração de dependências, geração de assets e
   empacotamento no host ou no CI, fora de qualquer container.
3. Gere um contexto Docker limpo com o Dockerfile e somente os arquivos
   necessários para a execução.
4. Escolha uma base de runtime compatível com a aplicação e com a arquitetura.
5. Escreva o Dockerfile para montar a imagem sem executar o build da aplicação.
6. Execute `docker build --check` antes do build completo, quando disponível.
7. Construa a imagem, inspecione o resultado e execute um smoke test.

O fluxo só termina quando o agente consegue apontar o artefato externo, o
contexto usado, a base da imagem, o resultado do build, o smoke test e a
inspeção da imagem. Se algum item não puder ser verificado, o agente deve
registrar o bloqueio.

O fluxo de build externo precisa deixar claros o comando executado, o artefato
produzido e o diretório entregue ao Docker. O agente não deve afirmar que um
artefato está pronto sem localizar o arquivo ou o diretório correspondente.

## Uso pelo revisor

Ao revisar um Dockerfile, o agente deve usar esta skill como checklist estático.
Leia o Dockerfile, o contexto disponível e as evidências já produzidas pelo
build. Identifique violações, lacunas e contradições nas regras de runtime,
contexto, instruções e origem dos artefatos.

O revisor não executa o build da aplicação, testes, `docker build`, `docker run`
ou smoke test. Se a evidência necessária não existir, registre a ausência como
achado ou bloqueio. Não execute a construção para produzir a evidência faltante.

## Boas práticas compiladas

### Contexto e `.dockerignore`

- Use o menor contexto possível. Prefira uma pasta gerada para a imagem a
  enviar a raiz do repositório.
- Mantenha um `.dockerignore` revisado para excluir `.git`, caches, testes,
  documentação, arquivos de IDE, segredos e artefatos de outras arquiteturas.
- Prefira caminhos explícitos em `COPY`. Evite `COPY . .` quando o contexto
  contiver arquivos que não chegam ao runtime.
- Não use o contexto Docker como armazenamento de credenciais ou como etapa
  implícita de empacotamento.

### Imagem base e cadeia de fornecimento

- Escolha uma base confiável, mantida e compatível com o runtime da aplicação.
- Prefira uma base mínima que contenha somente o sistema e as bibliotecas
  necessárias para executar a aplicação.
- Não use uma base de SDK ou desenvolvimento no estágio publicado.
- Fixe a versão da base por tag revisada e, quando o projeto exigir
  reprodutibilidade, por digest.
- Atualize a base em mudança controlada. Use `docker build --pull` ou a
  automação aprovada pelo projeto para buscar atualizações.
- Registre a versão ou o digest da base usado em cada imagem publicada.

### Camadas, cache e pacotes

- Coloque instruções estáveis antes das cópias que mudam com frequência.
- Não copie caches de compiladores ou gerenciadores de pacotes para o runtime.
- Não instale pacotes desnecessários apenas porque estão disponíveis na base.
- Quando `RUN` precisar instalar uma biblioteca de sistema de runtime, combine
  atualização e instalação na mesma camada, fixe versões quando possível e
  remova caches nessa mesma camada.
- Ordene listas longas de pacotes para facilitar revisão e evitar duplicidade.
- Use `--no-cache` somente quando a validação exigir reconstrução sem cache.
  O parâmetro não atualiza a imagem base; combine-o com `--pull` quando essa
  atualização também for necessária.

### Execução do container

- Mantenha o container focado em uma responsabilidade de execução. Separe
  serviços diferentes em imagens diferentes quando o projeto permitir.
- Prefira um processo principal claro e um container substituível sem
  configuração manual persistente.
- Use `ENTRYPOINT` e `CMD` na forma JSON para preservar sinais do sistema.
- Execute como usuário não-root quando a aplicação e a base permitirem.
- Remova shells, editores, clientes de rede e ferramentas de debug que não
  sejam necessárias para a execução.
- Use `HEALTHCHECK` ou um teste externo quando existir uma verificação de saúde
  confiável.
- Adicione `LABEL` com versão, origem e metadados úteis para operação e
  rastreabilidade.

### Segredos e parâmetros

- Nunca coloque segredos em `ARG`, `ENV`, labels, arquivos copiados ou
  comandos registrados em camadas.
- Prepare artefatos que exigem credenciais fora de `docker build`.
- Não injete credenciais em `docker build`, incluindo `ARG`, `ENV`, labels,
  arquivos, comandos ou montagens secretas.
- Não use valores padrão que transformem um token ausente em uma credencial
  pública ou em um build aparentemente bem-sucedido.

### Build, teste e CI

- Execute o build da aplicação e os testes no host ou no CI antes de montar a
  imagem.
- Execute o build da imagem e o smoke test no CI para cada alteração relevante.
- Use `docker build --check` para detectar problemas no Dockerfile antes do
  build completo.
- Considere `# check=error=true` quando o projeto quiser transformar avisos de
  lint do Dockerfile em falhas.
- Publique tags rastreáveis e associe a imagem ao commit e ao artefato que a
  originou.
- Gere ou valide SBOM e proveniência quando o pipeline do projeto oferecer
  suporte.

## Contrato do contexto

Prefira um contexto dedicado:

```text
docker-context/
  Dockerfile
  .dockerignore
  runtime/
    app
    dist/
    lib/
    config/
```

O contexto pode conter:

- binários compilados;
- `dist/`, wheels, JARs ou publicação equivalente;
- dependências de produção já preparadas;
- bibliotecas nativas necessárias à execução;
- certificados e arquivos de configuração não sensíveis;
- metadados necessários para identificar a versão.

O contexto não deve conter:

- código-fonte usado somente na compilação;
- SDKs, compiladores, headers e ferramentas de debug;
- testes, documentação, caches ou arquivos de IDE;
- `.git`, `.env`, tokens, chaves ou credenciais;
- dependências de desenvolvimento;
- artefatos de outra arquitetura ou de outro modo de execução.

Use `.dockerignore` como barreira adicional. O arquivo não substitui um
contexto dedicado e não justifica `COPY . .` sobre a raiz do repositório.

## Instruções do Dockerfile

As instruções são avaliadas pelo efeito que produzem, não por uma denylist
literal.

### `RUN`

`RUN` é permitido para montagem e configuração do runtime, por exemplo:

- criar diretórios necessários;
- ajustar permissões;
- configurar links ou arquivos de runtime;
- instalar somente uma biblioteca de sistema necessária à execução, quando a
  base de runtime adequada não estiver disponível;
- remover caches criados durante essa configuração.

`RUN` é proibido para:

- `go build`, `cargo build`, `mvn package`, `gradle build`,
  `dotnet publish` ou equivalentes;
- `npm run build`, `npm install` ou restauração de dependências do projeto;
- `pip install` de dependências da aplicação;
- geração de código, assets, bundles ou documentação;
- testes, lint, migrações e tarefas de desenvolvimento;
- instalação de SDK, compilador, headers ou sistema de build.

Se uma biblioteca de runtime puder ser fornecida pela base correta, prefira a
base correta a uma instalação ad hoc no estágio final. Quando a instalação de
uma biblioteca de sistema for necessária, fixe a versão, evite pacotes
desnecessários e remova caches na mesma camada.

### `ADD`

`ADD` é permitido quando o comportamento específico é necessário, como a
extração controlada de um arquivo local. Para copiar arquivos locais comuns,
prefira `COPY`.

Não use `ADD` para:

- buscar dependências ou código remoto;
- baixar arquivos sem verificação de integridade;
- copiar segredos;
- substituir o build externo.

### `COPY --from`

`COPY --from` é permitido quando o conteúdo copiado já contém somente
artefatos de runtime preparados antes do `docker build` atual. Uma imagem de
artefatos deve ser versionada e verificável. A origem também pode ser um
estágio que apenas recebe arquivos prontos do contexto dedicado.

`COPY --from` não pode copiar o resultado de um estágio que:

- compile a aplicação;
- restaure dependências do projeto;
- execute testes;
- instale SDKs ou compiladores;
- gere ou empacote arquivos da aplicação.

Uma imagem pública de ferramenta só pode ser usada como origem quando fornecer
exclusivamente conteúdo necessário ao runtime. Um estágio auxiliar que instala
uma biblioteca de runtime só pode transferir essa biblioteca e seus arquivos
necessários, sem caches ou ferramentas de construção.

O caminho preferido é copiar de um contexto dedicado. Use uma imagem de
artefatos somente quando o pipeline documentar sua produção, versão e
integridade.

### Outras instruções

- `FROM`: use uma base confiável e adequada ao runtime. Não use uma imagem
  de SDK ou desenvolvimento como base do estágio publicado.
- `ARG`: use para parâmetros de build sem segredo. Não use para ocultar
  comandos, tokens ou a inclusão de ferramentas de desenvolvimento.
- `ENV`: use para configuração não sensível de runtime. Injete segredos na
  execução, nunca no Dockerfile.
- `WORKDIR`: use um diretório explícito e estável.
- `USER`: prefira um usuário não-root já existente na base ou criado antes do
  empacotamento, sem instalar ferramentas de desenvolvimento.
- `ENTRYPOINT` e `CMD`: prefira a forma JSON para preservar sinais do sistema.
- `HEALTHCHECK`: use quando a aplicação fornecer uma verificação confiável.
- `LABEL`: registre versão, origem e metadados úteis para a operação.
- `VOLUME` e `EXPOSE`: use somente quando fizerem parte do contrato da
  aplicação.

## Seleção da imagem final

Escolha a imagem pelo que a aplicação precisa para executar:

| Artefato | Base de runtime preferida | Base que não deve ser publicada |
| --- | --- | --- |
| Binário Go ou Rust estático | `scratch` ou Distroless estática | SDK, Cargo ou toolchain |
| Aplicação Node.js empacotada | Node Distroless | Node com npm e dependências de build |
| Aplicação Python empacotada | Python Distroless | imagem com pip, headers e toolchain |
| JAR ou aplicação JVM | JRE ou Java Distroless | JDK, Maven ou Gradle |
| Aplicação ASP.NET Core | `aspnet` | imagem `sdk` |
| Worker ou console .NET | `runtime` | imagem `sdk` |
| Publicação .NET self-contained | `runtime-deps` | imagem `sdk` |

Verifique a presença de bibliotecas nativas, certificados CA, usuário,
arquitetura e entrypoint. Imagens Distroless não têm shell; o smoke test não
deve depender de `sh`, `bash`, `ls` ou de um gerenciador de pacotes.

Fixe a base por tag revisada e, quando a política do projeto exigir
reprodutibilidade, por digest. Atualize a base por mudança controlada, com
reconstrução da imagem e smoke test.

## Critérios para a imagem publicada

O agente só deve considerar a imagem pronta quando confirmar:

- nenhum SDK, compilador ou sistema de build;
- nenhum runner de testes ou ferramenta de debug sem justificativa;
- nenhuma dependência de desenvolvimento;
- nenhum cache de gerenciador de pacotes;
- nenhum código-fonte que não seja necessário em runtime;
- somente bibliotecas nativas exigidas pela aplicação;
- configuração sem segredos;
- processo principal funcionando;
- health check funcionando quando houver uma verificação de saúde confiável;
- usuário não-root quando a aplicação permitir;
- arquitetura compatível com o artefato;
- base e artefatos identificáveis por versão.

A ausência de uma ferramenta de build não prova que a imagem esteja correta.
O agente também deve verificar se o artefato, as bibliotecas de runtime e os
arquivos de configuração necessários realmente foram copiados.

## Validação

Use os build checks do Docker quando a versão disponível oferecer suporte:

```dockerfile
# syntax=docker/dockerfile:1
# check=error=true
```

Comandos recomendados:

```bash
docker build --check docker-context
docker build -t app:ci docker-context
docker image inspect app:ci
docker history --no-trunc app:ci
docker run --rm app:ci
```

O comando `docker run --rm app:ci` serve para imagens de CLI ou batch. Para um
serviço, inicie o container com a configuração do projeto e verifique seu
endpoint de saúde ou outro contrato de execução.

`docker history` ajuda a encontrar comandos e camadas inesperadas, mas não
substitui a inspeção do conteúdo da imagem. Revise as instruções efetivas de
cada estágio e classifique cada `RUN`, `ADD` e `COPY --from` pela origem e pelo
conteúdo transferido. Quando aplicável, liste o filesystem com `docker create`
e `docker export` ou ferramenta equivalente.

Se a imagem não tiver shell, valide pelo processo principal, por um endpoint
de saúde, por um teste externo ou pela análise do filesystem. Não troque a
base de produção por uma imagem de debug apenas para executar um comando
manual.

## Exemplos

### Fluxo aceito

O CI executa a compilação antes do build:

```text
go test ./...
CGO_ENABLED=0 go build -o docker-context/runtime/app ./cmd/app
docker build -t app:ci docker-context
```

O Dockerfile somente monta e executa:

```dockerfile
FROM gcr.io/distroless/static-debian13:nonroot
WORKDIR /app
COPY runtime/app /app/app
USER nonroot
ENTRYPOINT ["/app/app"]
```

### Fluxo rejeitado

Este fluxo usa multi-stage, mas ainda compila dentro de `docker build`:

```dockerfile
FROM golang:1.26 AS build
WORKDIR /src
COPY . .
RUN go build -o /out/app ./cmd/app

FROM gcr.io/distroless/static-debian13:nonroot
COPY --from=build /out/app /app
ENTRYPOINT ["/app"]
```

O agente deve mover o `go build` para o host ou CI e substituir o contexto por
um diretório que contenha o artefato pronto.

## Tratamento de falhas

Reporte um bloqueio quando:

- o projeto só puder ser construído com comandos dentro do Dockerfile;
- o artefato externo não existir;
- o pipeline não informar a arquitetura ou o modo de execução;
- o estágio publicado usar uma base de SDK ou desenvolvimento;
- a imagem final contiver compilador, SDK, sistema de build ou dependência de
  desenvolvimento;
- faltarem bibliotecas nativas, certificados ou arquivos de configuração;
- o Dockerfile tentar copiar um segredo;
- o smoke test não iniciar o processo principal.

Não reclassifique uma falha como resolvida apenas incluindo ferramentas de
construção na imagem final. Pergunte ao humano somente quando a decisão exigir
escolha entre artefatos, bases ou modos de execução.

## Fontes consultadas

As fontes e a interpretação aplicada nesta skill estão em
`references/sources.md`. A documentação oficial do Docker aceita build dentro
de multi-stage; esta skill mantém as boas práticas de imagem e impõe a regra
local de build externo.
