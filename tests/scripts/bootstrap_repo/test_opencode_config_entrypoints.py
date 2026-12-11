"""Guarda os entrypoints declarados pelo pacote instalado via pipx."""

from __future__ import annotations

from io import StringIO
from pathlib import Path

import pytest

import opencode_config.bootstrap.detect as detector
from opencode_config.bootstrap.detect import (
    DependencyStatus,
    detect_dependencies,
)
from opencode_config.bootstrap.interactive import run_bootstrap
from opencode_config.bootstrap.registry import DEPENDENCY_REGISTRY
from opencode_config.lib.environment import EnvironmentKind
from opencode_config.lib.process import CommandResult
from platform_requirements import requires_windows


@pytest.mark.unit
@pytest.mark.parametrize(
    "environment",
    [EnvironmentKind.LINUX, EnvironmentKind.WSL, EnvironmentKind.WINDOWS],
)
def test_missing_declared_entrypoint_marks_package_as_missing(
    tmp_path: Path,
    environment: EnvironmentKind,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    package_spec = next(
        spec for spec in DEPENDENCY_REGISTRY if spec.name == "opencode-config"
    )
    entrypoint = "opencode-iniciar-diretrizes"
    monkeypatch.setattr(
        detector.shutil,
        "which",
        lambda command, path=None: (
            None if command == entrypoint else f"{tmp_path}/{command}"
        ),
    )

    detection = detect_dependencies(
        environment,
        specs=(package_spec,),
        env={"PATH": str(tmp_path)},
    )[0]

    assert detection.status is DependencyStatus.MISSING
    assert "opencode-iniciar-diretrizes" in detection.error

    output = StringIO()
    result = run_bootstrap(
        detections=(detection,),
        check_only=True,
        output=output,
    )

    assert result.manual == ("opencode-config",)
    assert "reexecute o Bootstrap para reinstalar o pacote via pipx" in output.getvalue()


@pytest.mark.unit
def test_all_declared_entrypoints_are_found_from_checkout_pyproject() -> None:
    checkout = Path(__file__).resolve().parents[3]

    names = detector._project_script_entrypoints(checkout)

    assert "opencode-iniciar-diretrizes" in names
    assert "opencode-config-check" in names


@pytest.mark.unit
@pytest.mark.parametrize(
    ("content", "expected"),
    [
        pytest.param('[project.scripts]\na = "x:y"', ("a",), id="chave-nua"),
        pytest.param(
            "[project.scripts]\n'a' = \"x:y\"",
            ("a",),
            id="chave-entre-aspas-simples",
        ),
        pytest.param(
            '[project.scripts]\n# nota\na = "x:y"',
            ("a",),
            id="comentario-de-linha-inteira-sem-igual",
        ),
        pytest.param(
            '[project.scripts]\n# b = "z:w"\na = "x:y"',
            ("a",),
            id="comentario-com-igual-dentro-da-secao",
        ),
        pytest.param(
            '[project.scripts]\na = "x:y"  # nota',
            ("a",),
            id="comentario-no-fim-da-linha",
        ),
        pytest.param(
            '[project.scripts]  # scripts\na = "x:y"',
            ("a",),
            id="cabecalho-com-comentario-no-fim",
        ),
        pytest.param(
            '[project.scripts]\r\na = "x:y"\r\n',
            ("a",),
            id="quebra-de-linha-crlf",
        ),
        pytest.param(
            "\ufeff[project.scripts]\na = \"x:y\"",
            ("a",),
            id="bom-no-inicio",
        ),
        pytest.param(
            '[project.metadata]\na = "1"\n[project.scripts]\nb = "x:y"',
            ("b",),
            id="subsecao-antes-da-secao",
        ),
        pytest.param("[project.scripts]\n", (), id="secao-vazia"),
        pytest.param('[other]\na = "1"', (), id="secao-ausente"),
    ],
)
def test_parse_project_script_entrypoints_accepts_section_forms(
    content: str,
    expected: tuple[str, ...],
) -> None:
    assert detector._parse_project_script_entrypoints(content) == expected


@pytest.mark.unit
def test_parse_project_script_entrypoints_reads_all_declared_entrypoints(
    tmp_path: Path,
) -> None:
    checkout = Path(__file__).resolve().parents[3]
    content = (checkout / "pyproject.toml").read_text(encoding="utf-8")

    names = detector._parse_project_script_entrypoints(content)

    assert names
    assert "opencode-config-check" in names
    assert "opencode-iniciar-diretrizes" in names


@pytest.mark.unit
def test_unreadable_pyproject_reports_actionable_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    package_spec = next(
        spec for spec in DEPENDENCY_REGISTRY if spec.name == "opencode-config"
    )
    monkeypatch.setattr(detector, "_checkout_root", lambda: tmp_path)

    detection = detect_dependencies(
        EnvironmentKind.LINUX,
        specs=(package_spec,),
        env={"PATH": str(tmp_path)},
    )[0]

    assert detection.status is DependencyStatus.ERROR
    assert str(tmp_path / "pyproject.toml") in detection.error


@pytest.mark.unit
@requires_windows
def test_detector_finds_declared_entrypoints_as_windows_executables(
    tmp_path: Path,
) -> None:
    package_spec = next(
        spec for spec in DEPENDENCY_REGISTRY if spec.name == "opencode-config"
    )
    checkout = Path(__file__).resolve().parents[3]
    entrypoints = detector._project_script_entrypoints(checkout)
    assert entrypoints
    for name in entrypoints:
        (tmp_path / f"{name}.exe").write_bytes(b"")

    detection = detect_dependencies(
        EnvironmentKind.WINDOWS,
        specs=(package_spec,),
        env={"PATH": str(tmp_path)},
        runner=lambda command, **_: CommandResult(
            args=tuple(command),
            returncode=0,
            stdout="opencode-config 0.1.0\n",
            stderr="",
        ),
    )[0]

    assert detection.status is DependencyStatus.PRESENT
    assert detection.error == ""
