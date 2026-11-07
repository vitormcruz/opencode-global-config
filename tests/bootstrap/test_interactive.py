from collections.abc import MutableMapping
from io import StringIO
import os
from pathlib import Path

import pytest

from platform_requirements import requires_posix

from opencode_config.bootstrap.detect import (
    DependencyDetection,
    DependencySpec,
    DependencyStatus,
)
from opencode_config.bootstrap.interactive import (
    InteractiveError,
    run_bootstrap,
)
from opencode_config.bootstrap.installers import InstallContext, InstallResult
from opencode_config.lib.environment import EnvironmentKind
from opencode_config.lib.paths import resolve_user_space_paths


class TTYStream(StringIO):
    def isatty(self) -> bool:
        return True


def make_detection(
    name: str,
    *,
    required: bool,
    status: DependencyStatus = DependencyStatus.MISSING,
    path: Path | None = None,
) -> DependencyDetection:
    spec = DependencySpec(
        name=name,
        commands=(name,),
        install_methods={
            EnvironmentKind.LINUX: f"instalar {name}",
            EnvironmentKind.WSL: f"instalar {name}",
            EnvironmentKind.WINDOWS: f"instalar {name} no Windows",
        },
        required=required,
    )
    return DependencyDetection(
        spec=spec,
        status=status,
        version=None,
        path=path,
        install_method=f"instalar {name}",
    )


def make_context(
    tmp_path: Path,
    current_environment: MutableMapping[str, str] | None = None,
) -> InstallContext:
    if current_environment is None:
        current_environment = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith("LITELLM_LOCAL_")
        }
    return InstallContext(
        environment=EnvironmentKind.LINUX,
        paths=resolve_user_space_paths(
            EnvironmentKind.LINUX,
            home=tmp_path,
        ),
        repo_root=tmp_path,
        profile_path=tmp_path / ".profile",
        current_environment=current_environment,
    )


@requires_posix
@pytest.mark.unit
def test_bootstrap_reinstalls_broken_jdk_installation(tmp_path: Path) -> None:
    context = make_context(tmp_path)
    java_home = context.paths.data_dir / "jdk"
    (java_home / "bin").mkdir(parents=True)
    (java_home / "lib").mkdir()
    java_executable = java_home / "bin" / "java"
    java_executable.write_text("#!/bin/sh\n", encoding="utf-8")
    os.chmod(java_executable, 0o755)
    broken_jspawn_helper = java_home / "lib" / "jspawnhelper"
    broken_jspawn_helper.write_bytes(b"\x7fELF")
    os.chmod(broken_jspawn_helper, 0o644)
    detections = (
        make_detection(
            "java",
            required=True,
            status=DependencyStatus.PRESENT,
            path=java_executable,
        ),
    )
    selected: list[str] = []

    def installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        selected.extend(names)
        return tuple(
            InstallResult(name=name, success=True, changed=True)
            for name in names
        )

    run_bootstrap(
        context=context,
        detections=detections,
        assume_yes=True,
        input_stream=StringIO(),
        output=StringIO(),
        installer=installer,
    )

    assert "java" in selected


@pytest.mark.unit
def test_bootstrap_renders_table_and_selects_each_missing_dependency(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection("required-tool", required=True),
        make_detection("optional-tool", required=False),
    )
    input_stream = TTYStream("\nn\n")
    output = TTYStream()
    selected: list[str] = []

    def fake_installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        selected.extend(names)
        return tuple(
            InstallResult(name=name, success=True, changed=True)
            for name in names
        )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        input_stream=input_stream,
        output=output,
        installer=fake_installer,
    )

    rendered = output.getvalue()
    assert "nome" in rendered
    assert "required-tool" in rendered
    assert "missing" in rendered
    assert "instalar optional-tool" in rendered
    assert selected == ["required-tool"]
    assert result.selected == ("required-tool",)
    assert rendered.count("```") == 2


@pytest.mark.unit
def test_bootstrap_renders_detection_path_in_table(tmp_path: Path) -> None:
    output = StringIO()
    detection = make_detection(
        "aws-cli",
        required=True,
        status=DependencyStatus.PRESENT,
        path=Path("C:/Program Files/Amazon/AWSCLIV2/aws.exe"),
    )

    run_bootstrap(
        context=make_context(tmp_path),
        detections=(detection,),
        input_stream=StringIO(),
        output=output,
    )

    rendered = output.getvalue()
    assert "caminho" in rendered
    assert str(detection.path) in rendered


@pytest.mark.unit
def test_bootstrap_requires_yes_without_tty() -> None:
    detections = (make_detection("required-tool", required=True),)

    with pytest.raises(InteractiveError, match="--yes"):
        run_bootstrap(
            context=make_context(Path("/tmp")),
            detections=detections,
            input_stream=StringIO(),
            output=StringIO(),
        )


@pytest.mark.unit
def test_bootstrap_with_everything_present_does_not_require_tty(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection(
            "present-tool",
            required=True,
            status=DependencyStatus.PRESENT,
        ),
    )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert result.selected == ()
    assert result.install_results == ()


@pytest.mark.unit
def test_bootstrap_detects_using_the_context_environment(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path)
    observed: dict[str, object] = {}

    def detector(environment, *, env):
        observed["environment"] = environment
        observed["env"] = env
        return ()

    run_bootstrap(
        context=context,
        environment=EnvironmentKind.LINUX,
        detector=detector,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert observed["environment"] is EnvironmentKind.LINUX
    assert observed["env"] is context.current_environment


@pytest.mark.unit
def test_bootstrap_reinstalls_repo_in_venv_when_global_pytest_is_present(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection(
            "pytest",
            required=False,
            status=DependencyStatus.PRESENT,
        ),
    )
    selected: list[str] = []

    def fake_installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        selected.extend(names)
        return tuple(
            InstallResult(name=name, success=True, changed=True)
            for name in names
        )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        assume_yes=True,
        input_stream=StringIO(),
        output=StringIO(),
        installer=fake_installer,
    )

    assert result.selected == ("pytest",)
    assert selected == ["pytest"]


@pytest.mark.unit
def test_bootstrap_keeps_pytest_present_when_venv_is_ready(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    detections = (
        make_detection("pytest", required=False),
    )
    monkeypatch.setattr(
        "opencode_config.bootstrap.interactive.is_pytest_environment_ready",
        lambda _context: True,
    )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert result.selected == ()
    assert result.detections[0].status is DependencyStatus.PRESENT


@pytest.mark.unit
def test_bootstrap_yes_selects_all_missing_without_prompt(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection("required-tool", required=True),
        make_detection("optional-tool", required=False),
        make_detection(
            "present-tool",
            required=True,
            status=DependencyStatus.PRESENT,
        ),
    )
    selected: list[str] = []

    def fake_installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        selected.extend(names)
        return tuple(
            InstallResult(name=name, success=True, changed=True)
            for name in names
        )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        assume_yes=True,
        input_stream=StringIO(),
        output=StringIO(),
        installer=fake_installer,
    )

    assert selected == ["required-tool", "optional-tool"]
    assert result.selected == ("required-tool", "optional-tool")


@pytest.mark.unit
def test_check_only_does_not_install_and_emits_one_manual_block(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection("required-tool", required=True),
        make_detection("optional-tool", required=False),
    )
    output = StringIO()
    installer_called = False

    def fail_if_called(
        _names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        nonlocal installer_called
        installer_called = True
        raise AssertionError("check-only nao pode instalar")

    before = sorted(path.relative_to(tmp_path) for path in tmp_path.rglob("*"))
    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        check_only=True,
        input_stream=StringIO(),
        output=output,
        installer=fail_if_called,
    )
    after = sorted(path.relative_to(tmp_path) for path in tmp_path.rglob("*"))

    assert result.selected == ()
    assert result.install_results == ()
    assert not installer_called
    assert before == after
    assert output.getvalue().count("```") == 2


@pytest.mark.unit
def test_failed_installation_is_included_in_single_manual_block(
    tmp_path: Path,
) -> None:
    detections = (make_detection("required-tool", required=True),)

    def failing_installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        return tuple(
            InstallResult(
                name=name,
                success=False,
                changed=False,
                error="falha simulada",
            )
            for name in names
        )

    output = StringIO()
    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        assume_yes=True,
        input_stream=StringIO(),
        output=output,
        installer=failing_installer,
    )

    assert not result.install_results[0].success
    assert "instalar required-tool" in output.getvalue()
    assert "falha simulada" in output.getvalue()
    assert output.getvalue().count("```") == 2


@pytest.mark.unit
def test_manual_block_keeps_failure_details_outside_copyable_commands(
    tmp_path: Path,
) -> None:
    detections = (make_detection("required-tool", required=True),)

    def failing_installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        return tuple(
            InstallResult(
                name=name,
                success=False,
                changed=False,
                error="falha simulada",
            )
            for name in names
        )

    output = StringIO()
    run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        assume_yes=True,
        input_stream=StringIO(),
        output=output,
        installer=failing_installer,
    )

    manual = output.getvalue().split("```text\n", 1)[1]
    commands, details = manual.split("\n```\n", 1)
    assert "erro:" not in commands
    assert "falha simulada" in details


@pytest.mark.unit
def test_tls_installation_failure_guides_agent_to_converse_with_human(
    tmp_path: Path,
) -> None:
    detections = (make_detection("required-tool", required=True),)
    output = StringIO()

    def failing_installer(
        names,
        _context: InstallContext,
    ) -> tuple[InstallResult, ...]:
        return tuple(
            InstallResult(
                name=name,
                success=False,
                changed=False,
                error="self-signed certificate in certificate chain",
            )
            for name in names
        )

    run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        assume_yes=True,
        input_stream=StringIO(),
        output=output,
        installer=failing_installer,
    )

    rendered = output.getvalue()
    assert "orientacao para agente" in rendered
    assert "converse com o humano" in rendered
    assert "strict-ssl=false" in rendered
    assert "NODE_TLS_REJECT_UNAUTHORIZED=0" in rendered


@pytest.mark.unit
def test_bootstrap_guides_docling_model_provisioning_after_install(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection(
            "docling",
            required=True,
            status=DependencyStatus.PRESENT,
        ),
    )
    output = StringIO()

    run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        input_stream=StringIO(),
        output=output,
    )

    rendered = output.getvalue()
    assert "Orientacao Docling" in rendered
    assert "docling-tools models download" in rendered
    assert "nao baixa modelos automaticamente" in rendered


@pytest.mark.unit
def test_check_only_does_not_print_docling_model_provisioning_command(
    tmp_path: Path,
) -> None:
    detections = (
        make_detection(
            "docling",
            required=True,
            status=DependencyStatus.PRESENT,
        ),
    )
    output = StringIO()

    run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        check_only=True,
        input_stream=StringIO(),
        output=output,
    )

    assert "docling-tools models download" not in output.getvalue()


@pytest.mark.unit
def test_manual_block_uses_explicit_copyable_command(
    tmp_path: Path,
) -> None:
    spec = DependencySpec(
        name="example-tool",
        commands=("example-tool",),
        install_methods={
            EnvironmentKind.LINUX: "metodo descritivo user-space",
            EnvironmentKind.WSL: "metodo descritivo user-space",
            EnvironmentKind.WINDOWS: "metodo descritivo user-space",
        },
        manual_commands={
            EnvironmentKind.LINUX: "python -m pip install --user example-tool",
        },
    )
    detection = DependencyDetection(
        spec=spec,
        status=DependencyStatus.MISSING,
        version=None,
        path=None,
        install_method=spec.install_method_for(EnvironmentKind.LINUX),
        environment=EnvironmentKind.LINUX,
    )
    output = StringIO()

    run_bootstrap(
        context=make_context(tmp_path),
        detections=(detection,),
        check_only=True,
        input_stream=StringIO(),
        output=output,
    )

    rendered = output.getvalue()
    manual = rendered.split("Comandos manuais pendentes:\n", 1)[1]
    assert "python -m pip install --user example-tool" in manual
    assert "metodo descritivo user-space" not in manual


def _crwl_policy_written(profile: Path) -> bool:
    return profile.is_file() and (
        'export LITELLM_LOCAL_MODEL_COST_MAP="True"'
        in profile.read_text(encoding="utf-8")
    )


@pytest.mark.unit
def test_bootstrap_blocks_litellm_downloads_when_crwl_is_already_present(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path)
    detections = (
        make_detection("crwl", required=True, status=DependencyStatus.PRESENT),
    )

    run_bootstrap(
        context=context,
        detections=detections,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert _crwl_policy_written(context.profile_path)
    assert context.current_environment["LITELLM_LOCAL_MODEL_COST_MAP"] == "True"
    assert (
        context.current_environment["LITELLM_LOCAL_ANTHROPIC_BETA_HEADERS"]
        == "True"
    )


@pytest.mark.unit
def test_bootstrap_blocks_litellm_downloads_after_installing_crwl(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path)
    detections = (make_detection("crwl", required=True),)

    run_bootstrap(
        context=context,
        detections=detections,
        installer=lambda names, _context: tuple(
            InstallResult(name=name, success=True, changed=True, message="ok")
            for name in names
        ),
        assume_yes=True,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert _crwl_policy_written(context.profile_path)


@pytest.mark.unit
def test_bootstrap_check_only_does_not_write_litellm_policy(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path)
    detections = (
        make_detection("crwl", required=True, status=DependencyStatus.PRESENT),
    )

    run_bootstrap(
        context=context,
        detections=detections,
        check_only=True,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert not _crwl_policy_written(context.profile_path)
    assert "LITELLM_LOCAL_MODEL_COST_MAP" not in context.current_environment


@pytest.mark.unit
def test_bootstrap_without_crwl_does_not_write_litellm_policy(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path)
    detections = (
        make_detection("other", required=True, status=DependencyStatus.PRESENT),
    )

    run_bootstrap(
        context=context,
        detections=detections,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert not _crwl_policy_written(context.profile_path)


@pytest.mark.unit
def test_bootstrap_checks_pytest_cov_in_the_repo_venv_not_global_pytest(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    detections = (
        make_detection(
            "pytest-cov",
            required=False,
            status=DependencyStatus.ERROR,
        ),
    )
    monkeypatch.setattr(
        "opencode_config.bootstrap.interactive.is_pytest_cov_ready",
        lambda _context: True,
    )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert result.selected == ()
    assert result.detections[0].status is DependencyStatus.PRESENT


@pytest.mark.unit
def test_bootstrap_installs_pytest_cov_when_venv_cannot_import_it(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    detections = (
        make_detection(
            "pytest-cov",
            required=False,
            status=DependencyStatus.PRESENT,
        ),
    )
    monkeypatch.setattr(
        "opencode_config.bootstrap.interactive.is_pytest_cov_ready",
        lambda _context: False,
    )

    result = run_bootstrap(
        context=make_context(tmp_path),
        detections=detections,
        installer=lambda names, _context: (),
        assume_yes=True,
        input_stream=StringIO(),
        output=StringIO(),
    )

    assert result.selected == ("pytest-cov",)
