from pathlib import Path

import pytest


SKILL_PATH = "harness-conf/skills/docker-build-good-practices/SKILL.md"
SOURCES_PATH = (
    "harness-conf/skills/docker-build-good-practices/references/sources.md"
)


@pytest.fixture
def skill_content(repo_root: Path) -> str:
    return (repo_root / SKILL_PATH).read_text(encoding="utf-8")


@pytest.fixture
def sources_content(repo_root: Path) -> str:
    return (repo_root / SOURCES_PATH).read_text(encoding="utf-8")


@pytest.mark.unit
def test_skill_exists(repo_root: Path) -> None:
    assert (repo_root / SKILL_PATH).is_file()
    assert (repo_root / SOURCES_PATH).is_file()


@pytest.mark.unit
def test_frontmatter_has_name_description_and_triggers(skill_content: str) -> None:
    frontmatter = skill_content.split("---", 2)[1]

    assert "name: docker-build-good-practices" in frontmatter
    assert "description:" in frontmatter
    for trigger in (
        "Dockerfile",
        "docker build",
        "Containerfile",
        "imagem Docker",
        "boas práticas Docker",
        "sem SDK na imagem",
        "multi-stage",
        "containerizar",
    ):
        assert trigger in frontmatter


@pytest.mark.unit
def test_description_contains_activation_scope_not_execution_rules(
    skill_content: str,
) -> None:
    frontmatter = skill_content.split("---", 2)[1]
    description = frontmatter.split("description:", 1)[1]

    assert "Use ao criar, revisar ou alterar Dockerfiles" in description
    assert "contextos Docker" in description
    assert "Exige que" not in description
    assert "não pode" not in description
    assert "antes de `docker build`" not in description


@pytest.mark.unit
def test_skill_requires_external_application_build(skill_content: str) -> None:
    assert "antes de `docker build`" in skill_content
    assert "Multi-stage não abre exceção" in skill_content
    assert "restauração de dependências" in skill_content
    assert "não deve adicionar comandos de build ao Dockerfile" in skill_content
    assert "instalar SDKs, compiladores ou ferramentas de construção" in skill_content


@pytest.mark.unit
def test_skill_allows_instructions_by_semantic_use(skill_content: str) -> None:
    assert "`RUN` é permitido" in skill_content
    assert "`ADD` é permitido" in skill_content
    assert "`COPY --from` é permitido" in skill_content
    assert "`RUN` é proibido para" in skill_content
    assert "não pode copiar o resultado de um estágio" in skill_content
    assert "Uma imagem de" in skill_content
    assert "artefatos deve" in skill_content
    assert "versionada e verificável" in skill_content
    assert "imagem pública de ferramenta" in skill_content
    assert "prefira `COPY`" in skill_content


@pytest.mark.unit
def test_skill_requires_runtime_only_final_image(skill_content: str) -> None:
    for requirement in (
        "nenhum SDK, compilador ou sistema de build",
        "nenhuma dependência de desenvolvimento",
        "nenhum cache de gerenciador de pacotes",
        "nenhum código-fonte que não seja necessário em runtime",
        "usuário não-root",
        "processo principal funcionando",
        "health check funcionando quando houver uma verificação de saúde confiável",
    ):
        assert requirement in skill_content

    assert "gcr.io/distroless/static-debian13:nonroot" in skill_content
    assert "ENTRYPOINT [\"/app/app\"]" in skill_content
    assert "Aplicação ASP.NET Core" in skill_content
    assert "Worker ou console .NET" in skill_content
    assert "Publicação .NET self-contained" in skill_content


@pytest.mark.unit
def test_skill_documents_context_validation_and_failures(
    skill_content: str,
) -> None:
    for section in (
        "## Contrato do contexto",
        "## Seleção da imagem final",
        "## Critérios para a imagem publicada",
        "## Validação",
        "## Tratamento de falhas",
    ):
        assert section in skill_content

    assert "docker build --check docker-context" in skill_content
    assert "docker image inspect" in skill_content
    assert "docker history --no-trunc" in skill_content
    assert "docker create" in skill_content
    assert "docker export" in skill_content


@pytest.mark.unit
def test_skill_does_not_assign_image_security_scanning(skill_content: str) -> None:
    for scanner_reference in (
        "Docker Scout",
        "Trivy",
        "Grype",
        "scan de vulnerabilidades",
        "scanner aprovado",
    ):
        assert scanner_reference not in skill_content


@pytest.mark.unit
def test_skill_keeps_the_rejected_in_docker_build_example(
    skill_content: str,
) -> None:
    assert "## Fluxo rejeitado" in skill_content
    assert "RUN go build" in skill_content
    assert "deve mover o `go build` para o host ou CI" in skill_content


@pytest.mark.unit
def test_skill_is_allowed_only_to_eng_software_and_rev(repo_root: Path) -> None:
    agents_dir = repo_root / "harness-conf" / "agents"
    allowed_agents = {"eng-software", "rev"}

    for agent_path in agents_dir.glob("*.md"):
        content = agent_path.read_text(encoding="utf-8")
        has_permission = "docker-build-good-practices: allow" in content
        assert has_permission == (agent_path.stem in allowed_agents), (
            f"escopo inesperado em {agent_path.name}"
        )


@pytest.mark.unit
def test_skill_compiles_docker_best_practices(skill_content: str) -> None:
    for practice in (
        "## Boas práticas compiladas",
        "### Contexto e `.dockerignore`",
        "### Imagem base e cadeia de fornecimento",
        "### Camadas, cache e pacotes",
        "### Execução do container",
        "### Segredos e parâmetros",
        "### Build, teste e CI",
        "docker build --pull",
        "`--no-cache`",
        "`--pull`",
        "ENTRYPOINT` e `CMD` na forma JSON",
        "usuário não-root",
        "SBOM e proveniência",
    ):
        assert practice in skill_content


@pytest.mark.unit
def test_sources_include_official_docker_and_distroless_references(
    sources_content: str,
) -> None:
    for source in (
        "https://docs.docker.com/build/building/best-practices/",
        "https://docs.docker.com/reference/dockerfile/",
        "https://docs.docker.com/build/building/multi-stage/",
        "https://docs.docker.com/build/checks/",
        "https://docs.docker.com/reference/build-checks/",
        "https://docs.docker.com/build/concepts/context/",
        "https://github.com/GoogleContainerTools/distroless",
        "https://github.com/docker/skills/tree/main/skills/docker-build-strategies",
    ):
        assert source in sources_content

    assert "https://docs.docker.com/build/building/secrets/" not in sources_content
    assert "proibição de credenciais" in sources_content
    assert "montagens secretas" in sources_content


@pytest.mark.unit
def test_skill_defines_static_review_mode(skill_content: str) -> None:
    assert "## Fluxo obrigatório de construção" in skill_content
    assert "## Uso pelo revisor" in skill_content
    assert "checklist estático" in skill_content
    assert "não executa o build da aplicação, testes" in skill_content
    assert "`docker build`, `docker run`" in skill_content


@pytest.mark.unit
def test_skill_lines_respect_width_limit(skill_content: str) -> None:
    long_lines = [
        (index + 1, line)
        for index, line in enumerate(skill_content.splitlines())
        if len(line) > 120
    ]

    assert not long_lines, f"linhas acima de 120 colunas: {long_lines}"
