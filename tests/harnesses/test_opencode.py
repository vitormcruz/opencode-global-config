"""Testes do harness OpenCode: adapter de fluxo e strategies por SO."""

import inspect
from io import StringIO
import json
import os
from pathlib import Path

import pytest

from fake_winreg import FakeWinreg
from platform_requirements import requires_posix
from opencode_config.harnesses import ApplyOptions
from opencode_config.harnesses.opencode import (
    OpenCodeAdapter,
    OpenCodeEnvStrategy,
    OpenCodePosix,
    OpenCodeWindows,
)
from opencode_config.lib import windows_env


def make_repository(root: Path) -> Path:
    repository = root / "repo"
    harness = repository / "harness-conf"
    for directory in (
        "agents",
        "commands",
        "skills",
        "templates",
        "references",
    ):
        (harness / directory).mkdir(parents=True)
    scripts = repository / "scripts"
    scripts.mkdir()
    (scripts / "revisao-jev.py").write_text("script Jev\n", encoding="utf-8")
    (scripts / "revisao-jev-rubrica.json").write_text(
        '{"perguntas": []}\n',
        encoding="utf-8",
    )
    (scripts / "outro-script.py").write_text("nao sincronizar\n", encoding="utf-8")
    (harness / "opencode.json").write_text("{}", encoding="utf-8")
    (harness / "dcp.jsonc").write_text("{}", encoding="utf-8")
    (harness / "dcp-prompts").mkdir()
    (harness / "dcp-prompts" / "context-limit-nudge.md").write_text(
        "ping\n",
        encoding="utf-8",
    )
    (harness / "AGENTS.base.md").write_text(
        "# Regras Globais\n\nConteudo da base.\n",
        encoding="utf-8",
    )
    return repository


def apply_adapter(
    repository: Path,
    home: Path,
    *,
    quiet: bool = False,
    strategy: OpenCodeEnvStrategy | None = None,
    timestamp: str = "fixo",
) -> tuple[str, str]:
    output = StringIO()
    error = StringIO()
    adapter = OpenCodeAdapter(strategy or OpenCodePosix())
    adapter.apply(
        repository,
        ApplyOptions(
            home=home,
            assume_yes=True,
            quiet=quiet,
            timestamp=timestamp,
            output=output,
            error=error,
        ),
    )
    return output.getvalue(), error.getvalue()


def require_symlink_support(tmp_path: Path) -> None:
    target = tmp_path / "symlink-target"
    link = tmp_path / "symlink-probe"
    target.write_text("probe", encoding="utf-8")
    try:
        link.symlink_to(target)
    except OSError as problem:
        pytest.fail(
            "A estratégia OpenCode POSIX exige symlink; execute este teste "
            f"em Linux/WSL com symlink habilitado ({problem})."
        )
    link.unlink()


@pytest.mark.integration
@requires_posix
def test_opencode_creates_canonical_symlinks(tmp_path: Path) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()

    output, _ = apply_adapter(repository, home)

    config_dir = home / ".config" / "opencode"
    for name in ("agents", "commands", "skills", "opencode.json"):
        assert (config_dir / name).is_symlink()
        assert (config_dir / name).resolve() == (
            repository / "harness-conf" / name
        ).resolve()
    assert (config_dir / "scripts").is_symlink()
    assert (config_dir / "scripts").resolve() == (
        repository / "scripts"
    ).resolve()
    for name in ("revisao-jev.py", "revisao-jev-rubrica.json"):
        assert (config_dir / "scripts" / name).resolve() == (
            repository / "scripts" / name
        ).resolve()
    agents_md = config_dir / "AGENTS.md"
    assert agents_md.is_file()
    assert not agents_md.is_symlink()
    assert (
        agents_md.read_text(encoding="utf-8") == "# Regras Globais\n\n"
        "Conteudo da base.\n"
    )
    assert "Pronto." in output


@pytest.mark.integration
@requires_posix
def test_opencode_creates_templates_and_references_symlinks(
    tmp_path: Path,
) -> None:
    repository = make_repository(tmp_path)
    for folder in ("templates", "references"):
        (repository / "harness-conf" / folder / f"{folder}.md").write_text(
            folder,
            encoding="utf-8",
        )
    home = tmp_path / "home"
    home.mkdir()

    apply_adapter(repository, home)

    config_dir = home / ".config" / "opencode"
    for folder in ("templates", "references"):
        destination = config_dir / folder
        assert destination.is_symlink()
        assert destination.resolve() == (
            repository / "harness-conf" / folder
        ).resolve()


@pytest.mark.unit
def test_opencode_windows_copies_templates_and_references(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    for folder in ("templates", "references"):
        (repository / "harness-conf" / folder / f"{folder}.md").write_text(
            folder,
            encoding="utf-8",
        )
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    apply_adapter(repository, home, strategy=OpenCodeWindows())

    config_dir = home / ".config" / "opencode"
    for folder in ("templates", "references"):
        destination = config_dir / folder
        assert destination.is_dir()
        assert not destination.is_symlink()
        assert (destination / f"{folder}.md").read_text(encoding="utf-8") == folder


@pytest.mark.unit
@pytest.mark.parametrize("folder", ["templates", "references"])
def test_opencode_warns_and_skips_missing_new_sources(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
    folder: str,
) -> None:
    repository = make_repository(tmp_path)
    (repository / "harness-conf" / folder).rmdir()
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    output, _ = apply_adapter(repository, home, strategy=OpenCodeWindows())

    config_dir = home / ".config" / "opencode"
    assert not (config_dir / folder).exists()
    assert f"AVISO harness-conf/{folder} nao encontrado" in output


@pytest.mark.unit
def test_opencode_plan_reports_new_destinations_and_missing_source(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    (repository / "harness-conf" / "templates").rmdir()
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    output, _ = apply_adapter(repository, home, strategy=OpenCodeWindows())

    assert "AVISO harness-conf/templates nao encontrado" in output
    assert "CP    " + str(home / ".config" / "opencode" / "references") in output


@pytest.mark.unit
def test_opencode_windows_skips_source_removed_after_plan_check(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    source = repository / "harness-conf" / "templates"
    source_was_checked = False
    original_is_dir = Path.is_dir

    def disappear_after_plan(path: Path) -> bool:
        nonlocal source_was_checked
        if path == source:
            if source_was_checked:
                return False
            source_was_checked = True
        return original_is_dir(path)

    monkeypatch.setattr(Path, "is_dir", disappear_after_plan)
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    output, _ = apply_adapter(repository, home, strategy=OpenCodeWindows())

    assert "AVISO harness-conf/templates nao encontrado" in output
    assert not (home / ".config" / "opencode" / "templates").exists()


@pytest.mark.integration
@requires_posix
def test_opencode_posix_skips_source_removed_after_plan_check(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    repository = make_repository(tmp_path)
    source = repository / "harness-conf" / "templates"
    source_was_checked = False
    original_is_dir = Path.is_dir

    def disappear_after_plan(path: Path) -> bool:
        nonlocal source_was_checked
        if path == source:
            if source_was_checked:
                return False
            source_was_checked = True
        return original_is_dir(path)

    monkeypatch.setattr(Path, "is_dir", disappear_after_plan)
    home = tmp_path / "home"
    home.mkdir()

    output, _ = apply_adapter(repository, home)

    assert "AVISO harness-conf/templates nao encontrado" in output
    assert not (home / ".config" / "opencode" / "templates").is_symlink()


@pytest.mark.integration
@requires_posix
@pytest.mark.parametrize("folder", ["templates", "references"])
def test_opencode_backs_up_existing_new_destination_before_symlink(
    tmp_path: Path,
    folder: str,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    destination = home / ".config" / "opencode" / folder
    destination.mkdir(parents=True)
    (destination / "user.md").write_text("user data", encoding="utf-8")

    apply_adapter(repository, home, timestamp="backup-novo-destino")

    assert destination.is_symlink()
    backup = (
        home
        / ".config"
        / "opencode-backup"
        / "backup-novo-destino"
        / folder
        / "user.md"
    )
    assert backup.read_text(encoding="utf-8") == "user data"


@pytest.mark.unit
@pytest.mark.parametrize("folder", ["templates", "references"])
def test_opencode_windows_backs_up_existing_new_destination(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
    folder: str,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    destination = home / ".config" / "opencode" / folder
    destination.mkdir(parents=True)
    (destination / "user.md").write_text("user data", encoding="utf-8")
    intercept_broadcast(monkeypatch)

    apply_adapter(repository, home, strategy=OpenCodeWindows())

    backup = (
        home
        / ".config"
        / "opencode-backup"
        / "fixo"
        / folder
        / "user.md"
    )
    assert backup.read_text(encoding="utf-8") == "user data"


@pytest.mark.unit
def test_opencode_windows_removes_legacy_agent_subfolders_with_backup(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    old_agents = home / ".config" / "opencode" / "agents"
    for folder in ("default-artifacts", "references"):
        legacy = old_agents / folder
        legacy.mkdir(parents=True, exist_ok=True)
        (legacy / "old.md").write_text(folder, encoding="utf-8")
    intercept_broadcast(monkeypatch)

    apply_adapter(repository, home, strategy=OpenCodeWindows())

    for folder in ("default-artifacts", "references"):
        assert not (old_agents / folder).exists()
        backup = (
                home
                / ".config"
                / "opencode-backup"
                / "fixo"
                / "agents"
            / folder
            / "old.md"
        )
        assert backup.read_text(encoding="utf-8") == folder


@pytest.mark.integration
@requires_posix
def test_opencode_without_provisioned_ai_memory_filters_symlink_config(
    tmp_path: Path,
) -> None:
    require_symlink_support(tmp_path)
    repository = make_repository(tmp_path)
    canonical_config = repository / "harness-conf" / "opencode.json"
    canonical_config.write_text(
        json.dumps(
            {
                "mcp": {
                    "ai-memory": {
                        "type": "remote",
                        "url": "http://127.0.0.1:49374/mcp",
                    },
                    "local-tool": {"type": "remote", "url": "http://localhost"},
                }
            }
        ),
        encoding="utf-8",
    )
    home = tmp_path / "home"

    apply_adapter(repository, home)

    applied_config = home / ".config" / "opencode" / "opencode.json"
    applied = json.loads(applied_config.read_text(encoding="utf-8"))
    canonical = json.loads(canonical_config.read_text(encoding="utf-8"))
    assert not applied_config.is_symlink()
    assert "ai-memory" not in applied.get("mcp", {})
    assert applied["mcp"]["local-tool"] == canonical["mcp"]["local-tool"]
    assert "ai-memory" in canonical["mcp"]


@pytest.mark.integration
@requires_posix
def test_opencode_with_provisioned_ai_memory_keeps_canonical_config_link(
    tmp_path: Path,
) -> None:
    require_symlink_support(tmp_path)
    repository = make_repository(tmp_path)
    canonical_config = repository / "harness-conf" / "opencode.json"
    canonical_config.write_text(
        json.dumps(
            {
                "mcp": {
                    "ai-memory": {
                        "type": "remote",
                        "url": "http://127.0.0.1:49374/mcp",
                    }
                }
            }
        ),
        encoding="utf-8",
    )
    home = tmp_path / "home"
    ready_marker = home / ".local" / "share" / "ai-memory" / ".bootstrap-provisioned"
    ready_marker.parent.mkdir(parents=True)
    ready_marker.write_text("ready", encoding="utf-8")

    apply_adapter(repository, home)

    applied_config = home / ".config" / "opencode" / "opencode.json"
    assert applied_config.is_symlink()
    assert applied_config.resolve() == canonical_config.resolve()
    assert "ai-memory" in json.loads(applied_config.read_text(encoding="utf-8"))["mcp"]


@pytest.mark.integration
@requires_posix
def test_opencode_materializes_internal_bridge_url_without_editing_canonical_config(
    tmp_path: Path,
) -> None:
    require_symlink_support(tmp_path)
    repository = make_repository(tmp_path)
    canonical_config = repository / "harness-conf" / "opencode.json"
    canonical_url = "http://127.0.0.1:49374/mcp"
    bridge_url = "http://172.30.0.2:49374/mcp"
    canonical_config.write_text(
        json.dumps({"mcp": {"ai-memory": {"type": "remote", "url": canonical_url}}}),
        encoding="utf-8",
    )
    home = tmp_path / "home"
    adapter = OpenCodeAdapter(OpenCodePosix())

    adapter.apply(
        repository,
        ApplyOptions(
            home=home,
            assume_yes=True,
            ai_memory_enabled=True,
            ai_memory_url=bridge_url,
        ),
    )

    applied_config = home / ".config" / "opencode" / "opencode.json"
    assert not applied_config.is_symlink()
    assert json.loads(applied_config.read_text(encoding="utf-8"))["mcp"][
        "ai-memory"
    ]["url"] == bridge_url
    assert json.loads(canonical_config.read_text(encoding="utf-8"))["mcp"][
        "ai-memory"
    ]["url"] == canonical_url


@pytest.mark.unit
def test_canonical_opencode_ai_memory_mcp_has_no_credentials(
    repo_root: Path,
) -> None:
    config = json.loads(
        (repo_root / "harness-conf" / "opencode.json").read_text(encoding="utf-8")
    )

    server = config["mcp"]["ai-memory"]
    assert server["type"] == "remote"
    assert server["url"] == "http://127.0.0.1:49374/mcp"
    assert not {"headers", "environment", "token", "apiKey"} & server.keys()


@pytest.mark.integration
@requires_posix
def test_opencode_agents_md_preserves_managed_blocks(
    tmp_path: Path,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    config_dir = home / ".config" / "opencode"
    config_dir.mkdir(parents=True)
    managed_block = (
        "<!-- codebase-memory-mcp:start -->\n"
        "conteudo gerenciado pela ferramenta\n"
        "<!-- codebase-memory-mcp:end -->"
    )
    (config_dir / "AGENTS.md").write_text(
        "BASE ANTIGA\n\n" + managed_block + "\n",
        encoding="utf-8",
    )

    apply_adapter(repository, home)

    content = (config_dir / "AGENTS.md").read_text(encoding="utf-8")
    assert content.startswith("# Regras Globais\n\nConteudo da base.\n")
    assert "BASE ANTIGA" not in content
    assert managed_block in content
    backups = list((home / ".config" / "opencode-backup").iterdir())
    assert len(backups) == 1
    assert "BASE ANTIGA" in (backups[0] / "AGENTS.md").read_text(
        encoding="utf-8"
    )


@pytest.mark.integration
@requires_posix
def test_opencode_agents_md_is_idempotent(tmp_path: Path) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()

    apply_adapter(repository, home, timestamp="primeiro")
    apply_adapter(repository, home, timestamp="segundo")

    backup_root = home / ".config" / "opencode-backup"
    assert not backup_root.exists() or not any(backup_root.iterdir())


@pytest.mark.integration
@requires_posix
def test_opencode_backs_up_existing_destination(tmp_path: Path) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    config_dir = home / ".config" / "opencode"
    config_dir.mkdir(parents=True)
    existing = config_dir / "skills"
    existing.write_text("old configuration", encoding="utf-8")

    apply_adapter(repository, home)

    backups = list((home / ".config" / "opencode-backup").iterdir())
    assert len(backups) == 1
    assert (backups[0] / "skills").read_text(encoding="utf-8") == (
        "old configuration"
    )
    assert (config_dir / "skills").is_symlink()


@pytest.mark.integration
@requires_posix
def test_opencode_is_idempotent_without_spurious_backup(
    tmp_path: Path,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()

    apply_adapter(repository, home, timestamp="primeiro")
    apply_adapter(repository, home, timestamp="segundo")

    assert not (home / ".config" / "opencode-backup").exists()
    bashrc = (home / ".bashrc").read_text(encoding="utf-8")
    assert bashrc.count("OPENCODE_ENABLE_EXA=1") == 1
    assert bashrc.count('export PATH="$HOME/.local/bin:$PATH"') == 1
    assert "LIB_PATH" not in bashrc


@pytest.mark.integration
@requires_posix
def test_opencode_does_not_mutate_repository(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    fake_bin = tmp_path / "bin"
    fake_bin.mkdir()
    marker = repository / "mutation.txt"
    fake_skills_cli = fake_bin / "harness-skills"
    fake_skills_cli.write_text(
        "#!/usr/bin/env python3\n"
        "import os\n"
        "from pathlib import Path\n"
        "import sys\n"
        "if sys.argv[1] == 'list':\n"
        "    print('prompt-improver')\n"
        "elif sys.argv[1] == 'update':\n"
        "    Path(os.environ['MUTATION_MARKER']).write_text('mutated')\n",
        encoding="utf-8",
    )
    fake_skills_cli.chmod(0o755)

    monkeypatch.setenv(
        "PATH",
        f"{fake_bin}{os.pathsep}{os.environ.get('PATH', '')}",
    )
    monkeypatch.setenv("MUTATION_MARKER", str(marker))

    apply_adapter(repository, home)

    assert not marker.exists()


@pytest.mark.integration
@requires_posix
def test_opencode_removes_legacy_test_library_block(
    tmp_path: Path,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    legacy_name = "legacytest"
    (home / ".bashrc").write_text(
        f"# opencode-config: bibliotecas do {legacy_name.upper()}\n"
        f'export {legacy_name.upper()}_LIB_PATH="$HOME/.local/lib/{legacy_name}"\n',
        encoding="utf-8",
    )

    apply_adapter(repository, home)

    assert legacy_name.upper() not in (
        home / ".bashrc"
    ).read_text(encoding="utf-8")


@pytest.mark.integration
@requires_posix
def test_opencode_removes_legacy_local_binary_comment(
    tmp_path: Path,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    (home / ".bashrc").write_text(
        "# opencode-config: binarios locais (legacy-tool etc.)\n"
        'export PATH="$HOME/.local/bin:$PATH"\n',
        encoding="utf-8",
    )

    apply_adapter(repository, home)

    assert "legacy-tool" not in (
        home / ".bashrc"
    ).read_text(encoding="utf-8")


@pytest.mark.integration
@requires_posix
def test_opencode_accepts_quiet(tmp_path: Path) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()

    output, _ = apply_adapter(repository, home, quiet=True)

    assert output == ""


@pytest.mark.unit
def test_opencode_adapter_is_blind_to_operating_system() -> None:
    """Fluxo do adapter nao decide por ambiente nem escolhe strategy (D7)."""

    apply_source = inspect.getsource(OpenCodeAdapter.apply)
    assert "EnvironmentKind" not in apply_source
    assert "detect_environment" not in apply_source
    assert "WINDOWS" not in apply_source

    parameters = inspect.signature(OpenCodeAdapter.__init__).parameters
    assert "strategy" in parameters


@pytest.mark.unit
def test_opencode_installed_uses_path_lookup(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from opencode_config.lib.environment import EnvironmentKind

    adapter = OpenCodeAdapter(OpenCodePosix())
    monkeypatch.setattr(
        "opencode_config.harnesses.opencode.shutil.which",
        lambda command, **_kwargs: f"/usr/bin/{command}",
    )
    assert adapter.installed(EnvironmentKind.LINUX) is True

    monkeypatch.setattr(
        "opencode_config.harnesses.opencode.shutil.which",
        lambda _command, **_kwargs: None,
    )
    assert adapter.installed(EnvironmentKind.LINUX) is False


def intercept_broadcast(
    monkeypatch: pytest.MonkeyPatch,
) -> list[str]:
    """Desarma o broadcast real e registra as chamadas."""

    broadcasts: list[str] = []
    monkeypatch.setattr(
        windows_env,
        "broadcast_environment_change",
        lambda: broadcasts.append("WM_SETTINGCHANGE"),
    )
    return broadcasts


@pytest.mark.unit
def test_opencode_windows_materializes_copies(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    (repository / "harness-conf" / "agents" / "agente-exemplo.md").write_text(
        "agente", encoding="utf-8"
    )
    home = tmp_path / "home"
    home.mkdir()
    broadcasts = intercept_broadcast(monkeypatch)

    output, _ = apply_adapter(repository, home, strategy=OpenCodeWindows())

    config_dir = home / ".config" / "opencode"
    for name in ("agents", "commands", "skills"):
        destination = config_dir / name
        assert destination.is_dir()
        assert not destination.is_symlink()
    assert (config_dir / "agents" / "agente-exemplo.md").read_text(
        encoding="utf-8"
    ) == "agente"
    assert (config_dir / "opencode.json").is_file()
    assert not (config_dir / "opencode.json").is_symlink()
    scripts_dir = config_dir / "scripts"
    assert {path.name for path in scripts_dir.iterdir()} == {
        "revisao-jev.py",
        "revisao-jev-rubrica.json",
    }
    assert (config_dir / "AGENTS.md").is_file()
    assert not (home / ".bashrc").exists()
    assert fake_winreg.values["OPENCODE_ENABLE_EXA"] == "1"
    assert broadcasts == ["WM_SETTINGCHANGE"]
    assert "Pronto." in output


@pytest.mark.unit
def test_opencode_windows_copies_only_review_script_pair(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    apply_adapter(repository, home, strategy=OpenCodeWindows())

    scripts_dir = home / ".config" / "opencode" / "scripts"
    assert {path.name for path in scripts_dir.iterdir()} == {
        "revisao-jev.py",
        "revisao-jev-rubrica.json",
    }
    for name in ("revisao-jev.py", "revisao-jev-rubrica.json"):
        assert (scripts_dir / name).read_bytes() == (
            repository / "scripts" / name
        ).read_bytes()


@pytest.mark.unit
@pytest.mark.parametrize(
    "faltando",
    [
        ["revisao-jev.py"],
        ["revisao-jev-rubrica.json"],
        ["revisao-jev.py", "revisao-jev-rubrica.json"],
    ],
)
def test_opencode_windows_warns_when_review_script_pair_is_missing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
    faltando: list[str],
) -> None:
    repository = make_repository(tmp_path)
    for nome in faltando:
        (repository / "scripts" / nome).unlink()
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    output, _ = apply_adapter(repository, home, strategy=OpenCodeWindows())

    assert not (home / ".config" / "opencode" / "scripts").exists()
    assert "AVISO scripts/revisao-jev.py ou rubrica não encontrado" in output
    assert "Pronto." in output


@pytest.mark.unit
def test_opencode_materializes_approved_sections_in_global_agents_md(
    repo_root: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    source_base = repo_root / "harness-conf" / "AGENTS.base.md"
    base_content = source_base.read_text(encoding="utf-8")
    (repository / "harness-conf" / "AGENTS.base.md").write_text(
        base_content,
        encoding="utf-8",
    )
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    apply_adapter(repository, home, strategy=OpenCodeWindows())

    generated = (home / ".config" / "opencode" / "AGENTS.md").read_text(
        encoding="utf-8"
    )
    assert "## Compactação de contexto" in generated
    assert "rede de segurança" in generated
    assert "fronteira foi perdida" in generated
    assert "## Chamadas de ferramentas" in generated
    assert "dependência real" in generated


@pytest.mark.unit
def test_opencode_windows_copy_removes_stale_entries(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    config_dir = home / ".config" / "opencode"
    stale = config_dir / "skills" / "velha"
    stale.parent.mkdir(parents=True)
    stale.write_text("sobrou de sync anterior", encoding="utf-8")
    intercept_broadcast(monkeypatch)

    apply_adapter(repository, home, strategy=OpenCodeWindows())

    assert not stale.exists()
    assert (config_dir / "skills").is_dir()


@pytest.mark.unit
def test_opencode_windows_is_idempotent_without_backup(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    fake_winreg: FakeWinreg,
) -> None:
    repository = make_repository(tmp_path)
    home = tmp_path / "home"
    home.mkdir()
    intercept_broadcast(monkeypatch)

    apply_adapter(
        repository, home, strategy=OpenCodeWindows(), timestamp="primeiro"
    )
    apply_adapter(
        repository, home, strategy=OpenCodeWindows(), timestamp="segundo"
    )

    backup_root = home / ".config" / "opencode-backup"
    assert not backup_root.exists()
    assert fake_winreg.set_calls == [("OPENCODE_ENABLE_EXA", "1")]


@pytest.mark.unit
def test_opencode_windows_env_status_reports_missing_variable(
    fake_winreg: FakeWinreg,
    tmp_path: Path,
) -> None:
    lines = OpenCodeWindows().env_status(tmp_path, {})

    assert lines == [r"ENV   HKCU\Environment << OPENCODE_ENABLE_EXA=1"]


@pytest.mark.unit
def test_opencode_windows_env_status_reports_persisted_variable(
    fake_winreg: FakeWinreg,
    tmp_path: Path,
) -> None:
    fake_winreg.values["OPENCODE_ENABLE_EXA"] = "1"

    lines = OpenCodeWindows().env_status(tmp_path, {})

    assert lines == [r"OK    HKCU\Environment OPENCODE_ENABLE_EXA=1"]
