# Fontes da skill `docker-build-good-practices`

Pesquisa validada em 2026-10-20.

| Fonte | Uso na skill |
| --- | --- |
| [Docker build best practices][docker-best-practices] | Bases, `.dockerignore`, cache, pinagem e CI. |
| [Dockerfile reference][dockerfile-reference] | Semântica das instruções do Dockerfile. |
| [Multi-stage builds][multi-stage] | Separação entre estágios. A skill não permite build no Docker. |
| [Docker build checks][build-checks] | `docker build --check` e `# check=error=true`. |
| [Docker build checks reference][build-checks-reference] | Regras de lint e validação. |
| [Docker build context][build-context] | Contexto dedicado e `.dockerignore`. |
| [Google Distroless][distroless] | Runtime sem shell nem gerenciador de pacotes. |
| [`docker-build-strategies`][docker-build-strategies] | Comparação com a skill oficial que aceita build no Docker. |
| [Agent Skills specification][agent-skills] | Formato de diretórios com `SKILL.md`. |

[docker-best-practices]: https://docs.docker.com/build/building/best-practices/
[dockerfile-reference]: https://docs.docker.com/reference/dockerfile/
[multi-stage]: https://docs.docker.com/build/building/multi-stage/
[build-checks]: https://docs.docker.com/build/checks/
[build-checks-reference]: https://docs.docker.com/reference/build-checks/
[build-context]: https://docs.docker.com/build/concepts/context/
[distroless]: https://github.com/GoogleContainerTools/distroless
[docker-build-strategies]: https://github.com/docker/skills/tree/main/skills/docker-build-strategies
[agent-skills]: https://agentskills.io/specification

## Decisão local

O Docker recomenda multi-stage para deixar SDKs e compiladores fora da imagem
final. Esta skill aceita a separação de estágios como prática de organização,
mas impõe uma regra adicional: compilação, restauração de dependências,
testes, empacotamento e geração de código acontecem antes do `docker build`.

Por isso, `RUN`, `ADD` e `COPY --from` não são proibidos pelo nome. O agente
avalia o efeito de cada instrução e bloqueia qualquer uso que construa a
aplicação ou transfira ferramentas de desenvolvimento para a imagem publicada.

Embora a referência do Docker aceite `ADD` com origem remota em alguns casos,
esta skill adota uma regra local mais restritiva: `ADD` só extrai arquivos
locais controlados. Para arquivos locais comuns, `COPY` continua sendo a opção
preferida.

## Decisões locais complementares

As exigências de labels com origem e versão, tags associadas ao commit e ao
artefato, SBOM e proveniência são decisões locais de rastreabilidade. A
proibição de credenciais, inclusive montagens secretas, durante `docker build`
deriva da regra local de build externo. Essas decisões complementam as práticas
de build sem alterar a regra de build externo.
