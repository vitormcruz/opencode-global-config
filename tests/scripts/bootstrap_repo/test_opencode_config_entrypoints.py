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
