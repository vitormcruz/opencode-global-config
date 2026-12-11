"""Deteccao sem efeitos colaterais das dependencias do bootstrap."""

import os
import re
import shutil
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from opencode_config.lib.environment import EnvironmentKind, detect_environment
from opencode_config.lib.process import CommandResult, run_command

from .libgomp import (
    LIBGOMP_VERSION,
    runtime_is_valid,
    runtime_library_path,
)
from .registry import ALL_DEPENDENCY_REGISTRY, DependencySpec


class DependencyStatus(str, Enum):
    """Estados possiveis de uma dependencia detectada."""

    PRESENT = "present"
    MISSING = "missing"
    OUTDATED = "outdated"
    ERROR = "error"


@dataclass(frozen=True)
class DependencyDetection:
    """Resultado observavel da deteccao de uma dependencia."""

    spec: DependencySpec
    status: DependencyStatus
    version: str | None
    path: Path | None
    install_method: str
    error: str = ""
    environment: EnvironmentKind = EnvironmentKind.LINUX

    @property
    def name(self) -> str:
        return self.spec.name

    @property
    def required(self) -> bool:
        return self.spec.required

    @property
    def manual_command(self) -> str:
        """Retorna o comando copiavel para instalar esta dependencia."""

        return self.spec.manual_command_for(self.environment)


Runner = Callable[..., CommandResult]


def _environment_for(
    environment: EnvironmentKind | None,
) -> EnvironmentKind:
    return detect_environment() if environment is None else environment


def _path_value(environment: Mapping[str, str]) -> str | None:
    """Retorna PATH sem depender da capitalização usada pelo sistema."""

    return next(
        (
            value
            for name, value in environment.items()
            if name.casefold() == "path"
        ),
        None,
    )


def _command_environment(
    environment: Mapping[str, str] | None,
) -> tuple[Mapping[str, str] | None, str | None]:
    if environment is None:
        return None, _path_value(os.environ)

    merged = dict(os.environ)
    for name, value in environment.items():
        existing_name = next(
            (
                current_name
                for current_name in merged
                if current_name.casefold() == name.casefold()
            ),
            None,
        )
        merged[existing_name or name] = value
    return merged, _path_value(merged)


def _extract_version(output: str, pattern: str) -> str | None:
    match = re.search(pattern, output)
    if match is None:
        return None
    return match.groupdict().get("version", match.group(0))


def _version_parts(version: str | None) -> tuple[int, ...] | None:
    if not version:
        return None
    numbers = re.findall(r"\d+", version)
    return tuple(int(number) for number in numbers) or None


def _is_below_minimum(
    version: str | None,
    minimum: tuple[int, ...] | None,
) -> bool:
    if minimum is None:
        return False
    current = _version_parts(version)
    if current is None:
        return False
    width = max(len(current), len(minimum))
    return current + (0,) * (width - len(current)) < (
        minimum + (0,) * (width - len(minimum))
    )


def _missing_result(
    spec: DependencySpec,
    environment: EnvironmentKind,
    error: str = "",
) -> DependencyDetection:
    return DependencyDetection(
        spec=spec,
        status=DependencyStatus.MISSING,
        version=None,
        path=None,
        install_method=spec.install_method_for(environment),
        error=error,
        environment=environment,
    )


def _checkout_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _parse_project_script_entrypoints(content: str) -> tuple[str, ...]:
    """Extrai os nomes declarados na secao [project.scripts] do conteudo."""

    in_scripts = False
    entrypoints: list[str] = []

    for line in content.lstrip("\ufeff").splitlines():
        stripped = line.strip()
        if stripped.startswith("["):
            header = stripped.split("#", maxsplit=1)[0].strip()
            in_scripts = header == "[project.scripts]"
            continue
        if stripped.startswith("#"):
            continue
        if in_scripts and "=" in line:
            name = line.split("=", maxsplit=1)[0].strip().strip("\"'")
            if name:
                entrypoints.append(name)

    return tuple(entrypoints)


def _project_script_entrypoints(checkout_root: Path) -> tuple[str, ...] | None:
    pyproject = checkout_root / "pyproject.toml"
    try:
        content = pyproject.read_text(encoding="utf-8")
    except OSError:
        return None
    return _parse_project_script_entrypoints(content)


def _missing_project_script_entrypoints(
    entrypoints: Sequence[str],
    path: str | None,
) -> tuple[str, ...]:
    return tuple(
        name
        for name in entrypoints
        if shutil.which(name, path=path) is None
    )


def detect_dependency(
    spec: DependencySpec,
    environment: EnvironmentKind,
    *,
    env: Mapping[str, str] | None = None,
    runner: Runner | None = None,
) -> DependencyDetection:
    """Detecta uma dependencia sem instalar ou alterar o ambiente."""

    if spec.name == "libgomp-runtime":
        home = Path((env or {}).get("HOME") or Path.home())
        valid = runtime_is_valid(home)
        return DependencyDetection(
            spec=spec,
            status=DependencyStatus.PRESENT if valid else DependencyStatus.MISSING,
            version=LIBGOMP_VERSION if valid else None,
            path=runtime_library_path(home) if valid else None,
            install_method=spec.install_method_for(environment),
            error="" if valid else "runtime libgomp ausente ou invalida",
            environment=environment,
        )

    command_environment, path_environment = _command_environment(env)
    if spec.name == "opencode-config":
        checkout_root = _checkout_root()
        entrypoints = _project_script_entrypoints(checkout_root)
        if entrypoints is None:
            pyproject = checkout_root / "pyproject.toml"
            return DependencyDetection(
                spec=spec,
                status=DependencyStatus.ERROR,
                version=None,
                path=None,
                install_method=spec.install_method_for(environment),
                error=(
                    f"nao foi possivel ler {pyproject}; "
                    "confirme a instalacao editavel do pacote via pipx"
                ),
                environment=environment,
            )
        missing_entrypoints = _missing_project_script_entrypoints(
            entrypoints,
            path_environment,
        )
        if missing_entrypoints:
            missing = ", ".join(missing_entrypoints)
            return _missing_result(
                spec,
                environment,
                error=(
                    f"entrypoints do pacote ausentes no PATH: {missing}; "
                    "reexecute o Bootstrap para reinstalar o pacote via pipx"
                ),
            )

    executable: str | None = None
    for command in spec.commands_for(environment):
        executable = shutil.which(command, path=path_environment)
        if executable is not None:
            break

    if executable is None:
        return _missing_result(spec, environment)

    execute = run_command if runner is None else runner
    result = execute(
        [executable, *spec.version_args],
        env=command_environment,
    )
    if not result.succeeded:
        return DependencyDetection(
            spec=spec,
            status=DependencyStatus.ERROR,
            version=None,
            path=Path(executable),
            install_method=spec.install_method_for(environment),
            error=result.stderr or result.stdout or "comando falhou",
            environment=environment,
        )

    version = _extract_version(
        f"{result.stdout}\n{result.stderr}",
        spec.version_pattern,
    )
    status = (
        DependencyStatus.OUTDATED
        if _is_below_minimum(version, spec.minimum_version)
        else DependencyStatus.PRESENT
    )
    return DependencyDetection(
        spec=spec,
        status=status,
        version=version,
        path=Path(executable),
        install_method=spec.install_method_for(environment),
        environment=environment,
    )


def detect_dependencies(
    environment: EnvironmentKind | None = None,
    *,
    specs: Sequence[DependencySpec] = ALL_DEPENDENCY_REGISTRY,
    env: Mapping[str, str] | None = None,
    runner: Runner | None = None,
) -> tuple[DependencyDetection, ...]:
    """Percorre um registro declarativo e retorna o estado de cada entrada."""

    selected_environment = _environment_for(environment)
    return tuple(
        detect_dependency(
            spec,
            selected_environment,
            env=env,
            runner=runner,
        )
        for spec in specs
        if (
            spec.supported_environments is None
            or selected_environment in spec.supported_environments
        )
    )
