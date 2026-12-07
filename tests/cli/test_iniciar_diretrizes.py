import ast
import hashlib
from pathlib import Path
import re
import shutil
import subprocess

import pytest

from opencode_config.cli import iniciar_diretrizes
from platform_requirements import requires_posix


TEMPLATE_NAMES = (
    "doc-readme-template.md",
    "testes-validacao-produto-template.md",
    "diretrizes-regras-produto-agents-md-template.md",
)
DESTINATION_PATHS = (
    Path("docs/README.md"),
    Path("docs/specs/testes/testes-validacao-produto.md"),
    Path("AGENTS.md"),
)


def run_initializer(monkeypatch, tmp_path: Path, arguments: tuple[str, ...] = ()):
    monkeypatch.chdir(tmp_path)
    output = iniciar_diretrizes.main(list(arguments))
    return output


def assert_artifacts_absent(project_root: Path) -> None:
    assert not any((project_root / path).exists() for path in DESTINATION_PATHS)


def template_body(template_path: Path) -> str:
    content = template_path.read_text(encoding="utf-8")
    return content[content.index("-->") + 3 :].lstrip("\r\n")


def run_git(*arguments: str, cwd: Path, env=None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *arguments],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )


def create_git_repository(path: Path, files: dict[str, str] | None = None) -> None:
    if shutil.which("git") is None:
        pytest.fail("Os testes de integração exigem git no PATH.")
    path.mkdir(parents=True, exist_ok=True)
    run_git("init", cwd=path)
    run_git("config", "user.email", "pytest@example.invalid", cwd=path)
    run_git("config", "user.name", "Pytest", cwd=path)
    for relative_path, content in (files or {"tracked.txt": "tracked\n"}).items():
        file_path = path / relative_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")
        run_git("add", relative_path, cwd=path)
    run_git("commit", "-m", "test fixture", cwd=path)


def set_project(monkeypatch, project_root: Path) -> None:
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: project_root)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(project_root)


@pytest.mark.unit
def test_creates_three_artifacts_from_repository_templates(monkeypatch, tmp_path):
    run_initializer(monkeypatch, tmp_path)

    contents = [path.read_text(encoding="utf-8") for path in DESTINATION_PATHS]
    source_directory = iniciar_diretrizes._template_directory()
    expected_contents = [
        template_body(source_directory / TEMPLATE_NAMES[0]).replace(
            "<nome do projeto>", tmp_path.name
        ),
        template_body(source_directory / TEMPLATE_NAMES[1]),
        template_body(source_directory / TEMPLATE_NAMES[2]),
    ]
    assert contents == expected_contents
    assert all("<!-- TEMPLATE:" not in content for content in contents)
    assert f"# Documentação do {tmp_path.name}" in contents[0]
    assert "<nome do projeto>" not in contents[0]
    assert "# Testes de Validação de Produto" in contents[1]
    assert "## Diretrizes e Regras de Produto" in contents[2]


@pytest.mark.unit
def test_creates_no_test_suite_or_gitignore(monkeypatch, tmp_path):
    run_initializer(monkeypatch, tmp_path)

    assert not (tmp_path / "testes-produto").exists()
    assert not (tmp_path / ".gitignore").exists()


@pytest.mark.unit
@pytest.mark.parametrize("arguments", (("--doc", "x"), ("path",), ("--help",)))
def test_rejects_arguments_without_creating_files(monkeypatch, tmp_path, arguments):
    status = run_initializer(monkeypatch, tmp_path, arguments)

    assert status == 1
    assert_artifacts_absent(tmp_path)


@pytest.mark.unit
def test_accepts_project_name_of_80_allowed_characters(monkeypatch, tmp_path):
    allowed_name = "Áa09 -_.()" * 8
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: allowed_name)
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0


@pytest.mark.unit
@pytest.mark.parametrize(
    "project_name",
    ("a" * 81, "`", "a\nb", "#", "$(id)", "<!--", "'", '"', "$"),
)
def test_rejects_unsafe_project_name_without_writing(
    monkeypatch, tmp_path, project_name, capsys
):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: project_name)
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 2
    assert_artifacts_absent(tmp_path)
    error = capsys.readouterr().err
    assert "Renomeie a pasta" in error
    assert "inválido" in error


@pytest.mark.unit
def test_rejects_empty_project_name(monkeypatch, tmp_path):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: Path("/"))
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "")

    assert iniciar_diretrizes.main([]) == 2
    assert_artifacts_absent(tmp_path)


@pytest.mark.unit
@pytest.mark.parametrize("project_name", ("x\x1by", "x\ny"))
def test_escapes_refused_project_name_in_message(monkeypatch, tmp_path, project_name, capsys):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: project_name)
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 2
    output = capsys.readouterr().err
    assert project_name not in output
    assert "\\x1b" in output or "\\n" in output


@pytest.mark.unit
@pytest.mark.parametrize(
    ("content", "reason"),
    ((b"invalid", "marcador"), (b"<!-- TEMPLATE: x -->\xff", "UTF-8"),
     (b"<!-- TEMPLATE: x -->\x00", "NUL"),
     (b"<!-- TEMPLATE: x -->" + b"a" * 65537, "64 KiB")),
)
def test_refuses_invalid_template_without_writing(
    monkeypatch, tmp_path, content, reason, capsys
):
    templates = tmp_path / "templates"
    templates.mkdir()
    for template_name in TEMPLATE_NAMES:
        (templates / template_name).write_bytes(content)
    monkeypatch.setattr(iniciar_diretrizes, "_template_directory", lambda: templates)
    monkeypatch.chdir(tmp_path)
    destination = tmp_path / "project"
    destination.mkdir()
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: destination)

    assert iniciar_diretrizes.main([]) == 2
    assert not (destination / "docs").exists()
    assert reason in capsys.readouterr().err


@pytest.mark.unit
def test_accepts_template_of_exactly_64_kib(monkeypatch, tmp_path):
    templates = tmp_path / "templates"
    templates.mkdir()
    content = b"<!-- TEMPLATE: x -->" + b"a" * (65536 - len(b"<!-- TEMPLATE: x -->"))
    for template_name in TEMPLATE_NAMES:
        (templates / template_name).write_bytes(content)
    monkeypatch.setattr(iniciar_diretrizes, "_template_directory", lambda: templates)
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0


@pytest.mark.unit
@pytest.mark.parametrize("missing_template", TEMPLATE_NAMES)
def test_reports_missing_template(monkeypatch, tmp_path, missing_template, capsys):
    templates = tmp_path / "templates"
    templates.mkdir()
    for template_name in TEMPLATE_NAMES:
        if template_name != missing_template:
            (templates / template_name).write_text("<!-- TEMPLATE: valid -->x")
    monkeypatch.setattr(iniciar_diretrizes, "_template_directory", lambda: templates)
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 2
    assert missing_template in capsys.readouterr().err
    assert not (tmp_path / "docs").exists()


@pytest.mark.unit
def test_prints_hash_for_each_template(monkeypatch, tmp_path, capsys):
    template_directory = iniciar_diretrizes._template_directory()
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0
    lines = capsys.readouterr().out.splitlines()
    template_lines = [line for line in lines if line.startswith("TEMPLATE ")]
    assert len(template_lines) == 3
    for line, name in zip(template_lines, TEMPLATE_NAMES, strict=True):
        content = (template_directory / name).read_bytes()
        expected_hash = hashlib.sha256(content).hexdigest()[:12]
        assert re.fullmatch(rf"TEMPLATE {expected_hash} {re.escape(name)}", line)


@pytest.mark.unit
def test_repository_templates_are_validated(monkeypatch, tmp_path):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0


@pytest.mark.unit
def test_destination_resolves_within_project(monkeypatch, tmp_path):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0
    for relative_path in DESTINATION_PATHS:
        assert (tmp_path / relative_path).resolve().is_relative_to(tmp_path.resolve())


@pytest.mark.unit
def test_appends_section_to_existing_agents_file(monkeypatch, tmp_path):
    agents_file = tmp_path / "AGENTS.md"
    agents_file.write_text("# Existing\n\nKeep this.\n", encoding="utf-8")
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0
    content = agents_file.read_text(encoding="utf-8")
    assert content.startswith("# Existing\n\nKeep this.")
    assert "## Diretrizes e Regras de Produto" in content


@pytest.mark.unit
def test_refuses_existing_guidelines_section(monkeypatch, tmp_path):
    (tmp_path / "AGENTS.md").write_text(
        "## Diretrizes e Regras de Produto\n", encoding="utf-8"
    )
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 1


@pytest.mark.unit
@pytest.mark.parametrize(
    "existing_content",
    ("## Diretrizes e Regras de Produto do projeto\n", "```md\n## Diretrizes e Regras de Produto\n```\n"),
)
def test_recognizes_only_exact_heading_outside_code_fence(
    monkeypatch, tmp_path, existing_content
):
    agents_file = tmp_path / "AGENTS.md"
    agents_file.write_text(existing_content, encoding="utf-8")
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0
    assert agents_file.read_text(encoding="utf-8").count(
        "## Diretrizes e Regras de Produto"
    ) == 2


@pytest.mark.unit
@pytest.mark.parametrize(
    "existing_path",
    (Path("docs"), Path("docs/specs"), Path("docs/README.md"), Path("AGENTS.md")),
)
def test_refuses_regular_file_or_directory_at_destination_component(
    monkeypatch, tmp_path, existing_path, capsys
):
    conflict = tmp_path / existing_path
    conflict.parent.mkdir(parents=True, exist_ok=True)
    if existing_path in (Path("AGENTS.md"), Path("docs/README.md")):
        conflict.mkdir()
    else:
        conflict.write_text("conflict", encoding="utf-8")
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 1
    assert str(existing_path) in capsys.readouterr().err


@pytest.mark.unit
@pytest.mark.parametrize("existing_artifact", DESTINATION_PATHS)
def test_refuses_if_any_artifact_already_exists(
    monkeypatch, tmp_path, existing_artifact, capsys
):
    destination = tmp_path / existing_artifact
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        "## Diretrizes e Regras de Produto\n"
        if existing_artifact == Path("AGENTS.md")
        else "existing\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 1
    assert existing_artifact.as_posix() in capsys.readouterr().err


@pytest.mark.unit
def test_new_files_use_exclusive_open_mode():
    module_path = Path(iniciar_diretrizes.__file__)
    syntax_tree = ast.parse(module_path.read_text(encoding="utf-8"))
    calls = [node for node in ast.walk(syntax_tree) if isinstance(node, ast.Call)]
    file_opens = [
        node for node in calls
        if isinstance(node.func, ast.Attribute) and node.func.attr == "open"
    ]
    path_opens = [
        node for node in file_opens
        if isinstance(node.func.value, ast.Name) and node.func.value.id != "os"
    ]
    os_opens = [
        node for node in file_opens
        if isinstance(node.func.value, ast.Name) and node.func.value.id == "os"
    ]

    assert path_opens
    assert all(
        call.args
        and isinstance(call.args[0], ast.Constant)
        and call.args[0].value == "x"
        for call in path_opens
    )
    for call in os_opens:
        flags = ast.unparse(call.args[1])
        if "O_CREAT" in flags:
            assert "O_EXCL" in flags


@pytest.mark.unit
def test_template_source_is_not_copied_under_source_tree(repo_root):
    assert not (repo_root / "src/opencode_config/templates").exists()


@pytest.mark.unit
def test_output_contains_one_relative_path_per_created_file(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0
    path_lines = [line for line in capsys.readouterr().out.splitlines() if line.startswith("CAMINHO ")]
    assert len(path_lines) == 3
    assert {line.removeprefix("CAMINHO ") for line in path_lines} == {
        path.as_posix() for path in DESTINATION_PATHS
    }


@pytest.mark.unit
def test_messages_remain_portuguese_under_c_locale(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 0
    output = capsys.readouterr().out
    assert "CAMINHO docs/README.md" in output
    assert "CAMINHO docs/specs/testes/testes-validacao-produto.md" in output
    assert "CAMINHO AGENTS.md" in output


@pytest.mark.unit
def test_refusal_does_not_print_path_lines(monkeypatch, tmp_path, capsys):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs/README.md").write_text("existing\n", encoding="utf-8")
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 1
    output = capsys.readouterr()
    assert not any(line.startswith("CAMINHO") for line in output.out.splitlines())
    assert not any(line.startswith("CAMINHO") for line in output.err.splitlines())


@pytest.mark.unit
def test_second_run_reports_every_existing_artifact(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)
    assert iniciar_diretrizes.main([]) == 0

    assert iniciar_diretrizes.main([]) == 1
    error = capsys.readouterr().err
    assert all(path.as_posix() in error for path in DESTINATION_PATHS)


@pytest.mark.unit
def test_module_never_mutates_git_state():
    source = Path(iniciar_diretrizes.__file__).read_text(encoding="utf-8")
    syntax_tree = ast.parse(source)
    forbidden_commands = {"init", "add", "commit"}
    for node in ast.walk(syntax_tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        if node.func.attr != "run" or not node.args or not isinstance(node.args[0], ast.List):
            continue
        command = node.args[0].elts
        if len(command) > 1 and isinstance(command[0], ast.Constant):
            if command[0].value == "git" and isinstance(command[1], ast.Constant):
                assert command[1].value not in forbidden_commands


@pytest.mark.unit
def test_section_detection_ignores_fenced_code():
    source = "```md\n## Diretrizes e Regras de Produto\n```"

    assert not iniciar_diretrizes._contains_guidelines_section(source)


@pytest.mark.integration
@requires_posix
@pytest.mark.parametrize(
    ("relative_link", "dangling"),
    (
        (Path("docs"), False),
        (Path("docs/specs"), False),
        (Path("docs/specs/testes"), False),
        (Path("AGENTS.md"), False),
        (Path("AGENTS.md"), True),
    ),
)
def test_refuses_symlink_destination_components(
    monkeypatch, tmp_path, relative_link, dangling, capsys
):
    project_root = tmp_path / "project"
    outside_root = tmp_path / "outside"
    project_root.mkdir()
    outside_root.mkdir()
    link_path = project_root / relative_link
    link_path.parent.mkdir(parents=True, exist_ok=True)
    outside_target = outside_root / "target"
    if not dangling:
        if relative_link.name == "AGENTS.md":
            outside_target.write_text("# Outside\n", encoding="utf-8")
        else:
            outside_target.mkdir()
    link_path.symlink_to(outside_target, target_is_directory=not dangling)
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: project_root)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(project_root)

    assert iniciar_diretrizes.main([]) == 1
    assert relative_link.as_posix() in capsys.readouterr().err
    assert list(outside_root.iterdir()) == ([] if dangling else [outside_target])


@pytest.mark.unit
def test_refuses_symlink_reported_by_path_api(monkeypatch, tmp_path, capsys):
    original_is_symlink = Path.is_symlink

    def report_docs_as_symlink(path: Path) -> bool:
        if path == tmp_path / "docs":
            return True
        return original_is_symlink(path)

    monkeypatch.setattr(Path, "is_symlink", report_docs_as_symlink)
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: tmp_path)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(tmp_path)

    assert iniciar_diretrizes.main([]) == 1
    assert "docs" in capsys.readouterr().err
    assert_artifacts_absent(tmp_path)


@pytest.mark.integration
def test_does_not_change_git_index_or_existing_dirty_file(monkeypatch, tmp_path):
    if shutil.which("git") is None:
        pytest.fail("O teste exige git no PATH para criar um repositório temporário.")
    project_root = tmp_path / "project"
    project_root.mkdir()
    subprocess.run(["git", "init", str(project_root)], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(project_root), "config", "user.email", "test@example.invalid"],
        check=True,
    )
    subprocess.run(
        ["git", "-C", str(project_root), "config", "user.name", "Pytest"],
        check=True,
    )
    tracked_file = project_root / "tracked.txt"
    tracked_file.write_text("committed\n", encoding="utf-8")
    subprocess.run(
        ["git", "-C", str(project_root), "add", "tracked.txt"], check=True
    )
    subprocess.run(
        ["git", "-C", str(project_root), "commit", "-m", "initial"], check=True,
        capture_output=True,
    )
    tracked_file.write_text("dirty\n", encoding="utf-8")
    index_before = subprocess.run(
        ["git", "-C", str(project_root), "diff", "--cached", "--name-only"],
        check=True,
        capture_output=True,
    ).stdout
    monkeypatch.setattr(iniciar_diretrizes, "_project_directory", lambda: project_root)
    monkeypatch.setattr(iniciar_diretrizes, "_project_name", lambda: "sample")
    monkeypatch.chdir(project_root)

    assert iniciar_diretrizes.main([]) == 0
    index_after = subprocess.run(
        ["git", "-C", str(project_root), "diff", "--cached", "--name-only"],
        check=True,
        capture_output=True,
    ).stdout
    assert index_after == index_before
    assert tracked_file.read_text(encoding="utf-8") == "dirty\n"


@pytest.mark.integration
def test_classifies_project_directory_at_repository_root(monkeypatch, tmp_path, capsys):
    project_root = tmp_path / "project"
    create_git_repository(project_root)
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 0
    assert "REPOSITORIO raiz" in capsys.readouterr().out


@pytest.mark.integration
def test_classifies_project_without_repository_and_creates_artifacts(
    monkeypatch, tmp_path, capsys
):
    project_root = tmp_path / "project"
    project_root.mkdir()
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 0
    assert "REPOSITORIO ausente" in capsys.readouterr().out
    assert (project_root / "docs/README.md").is_file()
    assert (project_root / DESTINATION_PATHS[1]).is_file()
    assert (project_root / "AGENTS.md").is_file()


@pytest.mark.integration
def test_classifies_project_inside_another_repository(monkeypatch, tmp_path, capsys):
    repository_root = tmp_path / "repository"
    project_root = repository_root / "nested" / "project"
    create_git_repository(repository_root)
    project_root.mkdir(parents=True)
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 0
    assert "REPOSITORIO subpasta" in capsys.readouterr().out


@pytest.mark.integration
def test_classifies_worktree_git_file_as_repository_root(monkeypatch, tmp_path, capsys):
    repository_root = tmp_path / "repository"
    worktree_path = tmp_path / "worktree"
    create_git_repository(repository_root)
    run_git("worktree", "add", "--detach", str(worktree_path), cwd=repository_root)
    assert (worktree_path / ".git").is_file()
    set_project(monkeypatch, worktree_path)

    assert iniciar_diretrizes.main([]) == 0
    assert "REPOSITORIO raiz" in capsys.readouterr().out


@pytest.mark.integration
def test_classifies_missing_git_executable_and_creates_artifacts(
    monkeypatch, tmp_path, capsys
):
    project_root = tmp_path / "project"
    project_root.mkdir()
    monkeypatch.setenv("PATH", "")
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 0
    assert "REPOSITORIO git-ausente" in capsys.readouterr().out
    assert (project_root / "docs/README.md").is_file()


@pytest.mark.unit
@pytest.mark.parametrize(
    "environment_name",
    (
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY",
        "GIT_COMMON_DIR",
        "GIT_CEILING_DIRECTORIES",
    ),
)
def test_refuses_git_environment_override_without_running_git(
    monkeypatch, tmp_path, environment_name, capsys
):
    project_root = tmp_path / "project"
    project_root.mkdir()
    set_project(monkeypatch, project_root)
    monkeypatch.setenv(environment_name, str(tmp_path / "other-repository"))
    monkeypatch.setattr(
        iniciar_diretrizes.subprocess,
        "run",
        lambda *args, **kwargs: pytest.fail("Git não deve ser executado."),
    )

    assert iniciar_diretrizes.main([]) == 2
    assert environment_name in capsys.readouterr().err
    assert_artifacts_absent(project_root)


@pytest.mark.integration
def test_git_directory_override_does_not_consult_another_repository(
    monkeypatch, tmp_path, capsys
):
    outside_repository = tmp_path / "outside"
    project_root = tmp_path / "project"
    create_git_repository(outside_repository)
    project_root.mkdir()
    set_project(monkeypatch, project_root)
    monkeypatch.setenv("GIT_DIR", str(outside_repository / ".git"))
    monkeypatch.setattr(
        iniciar_diretrizes.subprocess,
        "run",
        lambda *args, **kwargs: pytest.fail("O repositório indicado não deve ser consultado."),
    )
    outside_head = (outside_repository / ".git/HEAD").read_bytes()

    assert iniciar_diretrizes.main([]) == 2
    assert "GIT_DIR" in capsys.readouterr().err
    assert_artifacts_absent(project_root)
    assert (outside_repository / ".git/HEAD").read_bytes() == outside_head


@pytest.mark.unit
def test_git_commands_are_limited_to_read_only_queries(monkeypatch, tmp_path):
    project_root = tmp_path / "project"
    project_root.mkdir()
    set_project(monkeypatch, project_root)
    calls = []

    def fake_run(command, **options):
        calls.append((command, options))
        stdout = str(project_root) if command[1:] == ["rev-parse", "--show-toplevel"] else ""
        return subprocess.CompletedProcess(command, 0, stdout, "")

    monkeypatch.setattr(iniciar_diretrizes.subprocess, "run", fake_run)

    assert iniciar_diretrizes.main([]) == 0
    assert [command for command, _ in calls] == [
        ["git", "rev-parse", "--show-toplevel"],
        ["git", "--no-optional-locks", "status", "--porcelain", "--", "AGENTS.md"],
    ]
    for _, options in calls:
        assert options["shell"] is False
        assert options["check"] is True
        assert options["timeout"] > 0
        assert not any(name.startswith("GIT_") for name in options["env"])


@pytest.mark.integration
def test_other_git_rev_parse_failures_are_reported_but_do_not_block_creation(
    monkeypatch, tmp_path, capsys
):
    project_root = tmp_path / "project"
    fake_git_directory = tmp_path / "bin"
    project_root.mkdir()
    fake_git_directory.mkdir()
    fake_git = fake_git_directory / "git"
    fake_git.write_text(
        "#!/bin/sh\nprintf '%s\\n' 'fatal: simulated metadata failure' >&2\nexit 128\n",
        encoding="utf-8",
    )
    fake_git.chmod(0o755)
    monkeypatch.setenv("PATH", str(fake_git_directory))
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 0
    output = capsys.readouterr().out.splitlines()
    assert output[:2] == [
        "REPOSITORIO ausente",
        "fatal: simulated metadata failure",
    ]
    assert (project_root / "docs/README.md").is_file()


@pytest.mark.integration
@pytest.mark.parametrize("staged_only", (False, True))
def test_refuses_dirty_agents_file_at_repository_root(
    monkeypatch, tmp_path, staged_only, capsys
):
    project_root = tmp_path / "project"
    create_git_repository(project_root, {"AGENTS.md": "# Previous\n"})
    agents_file = project_root / "AGENTS.md"
    agents_file.write_text("# Changed\n", encoding="utf-8")
    if staged_only:
        run_git("add", "AGENTS.md", cwd=project_root)
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 1
    assert "AGENTS.md" in capsys.readouterr().err
    assert not (project_root / "docs").exists()


@pytest.mark.integration
def test_refuses_dirty_agents_file_tracked_by_parent_repository(
    monkeypatch, tmp_path, capsys
):
    repository_root = tmp_path / "repository"
    project_root = repository_root / "nested" / "project"
    create_git_repository(repository_root, {"nested/project/AGENTS.md": "# Previous\n"})
    agents_file = project_root / "AGENTS.md"
    agents_file.write_text("# Changed\n", encoding="utf-8")
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 1
    output = capsys.readouterr()
    assert "REPOSITORIO subpasta" in output.out
    assert "AGENTS.md" in output.err
    assert not (project_root / "docs").exists()


@pytest.mark.integration
def test_preserves_unrelated_staged_file_in_repository_index(monkeypatch, tmp_path):
    project_root = tmp_path / "project"
    create_git_repository(project_root)
    staged_file = project_root / "prepared.txt"
    staged_file.write_text("prepared\n", encoding="utf-8")
    run_git("add", "prepared.txt", cwd=project_root)
    staged_before = run_git("diff", "--cached", "--name-only", cwd=project_root).stdout
    set_project(monkeypatch, project_root)

    assert iniciar_diretrizes.main([]) == 0
    staged_after = run_git("diff", "--cached", "--name-only", cwd=project_root).stdout
    assert staged_after == staged_before


@pytest.mark.unit
def test_subprocess_calls_follow_the_git_command_safety_contract():
    syntax_tree = ast.parse(
        Path(iniciar_diretrizes.__file__).read_text(encoding="utf-8")
    )
    run_calls = [
        node for node in ast.walk(syntax_tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "run"
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "subprocess"
    ]

    assert len(run_calls) == 1
    call = run_calls[0]
    assert isinstance(call.args[0], ast.List)
    keywords = {keyword.arg: keyword.value for keyword in call.keywords}
    assert keywords["shell"].value is False
    assert keywords["check"].value is True
    assert isinstance(keywords["timeout"], ast.Name)
