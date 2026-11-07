"""Provisionamento e rollback user-space do ai-memory."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import queue
import shutil
import socket
import subprocess  # nosec B404 - comandos Docker e wrapper fixados no código
import tempfile
import threading
import time
from typing import TextIO
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
import urllib.request

from opencode_config.bootstrap.installers import (
    InstallContext,
    InstallerError,
    download_file,
)
from opencode_config.lib.ai_memory import (
    AI_MEMORY_DATA_NAME,
    AI_MEMORY_MCP_URL,
    AiMemoryProvisionError,
    _legacy_mcp_url_marker,
    _mcp_url_marker,
    _read_ready_mcp_url,
    ai_memory_data_directory,
    ai_memory_ready_marker,
    filter_ai_memory_config,
)
from opencode_config.lib.environment import EnvironmentKind
from opencode_config.lib.paths import UserSpacePaths
from opencode_config.lib.process import CommandResult
from opencode_config.lib.sync import backup_copy, backup_move

AI_MEMORY_IMAGE_TAG = "akitaonrails/ai-memory:latest"
AI_MEMORY_IMAGE_MANIFEST_SHA256 = (
    "a626d115e0350afe934954c02c9064d30b708c58316763a9c6674ef5d0c8e3d9"
)
AI_MEMORY_IMAGE_LINUX_AMD64_SHA256 = (
    "5ce8700b2d0a5243370a544c805f86c32d19aaca2251ecae32d66c09d221ef6e"
)
AI_MEMORY_IMAGE = f"{AI_MEMORY_IMAGE_TAG}@sha256:{AI_MEMORY_IMAGE_LINUX_AMD64_SHA256}"
AI_MEMORY_PROXY_IMAGE_TAG = "alpine/socat:latest"
AI_MEMORY_PROXY_IMAGE_MANIFEST_SHA256 = (
    "466c8a0383e16463fabdb7df01008292fb78d07da60224a46cb5d3142ce122ed"
)
AI_MEMORY_PROXY_IMAGE_LINUX_AMD64_SHA256 = (
    "f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba"
)
AI_MEMORY_PROXY_IMAGE = (
    f"{AI_MEMORY_PROXY_IMAGE_TAG}@sha256:{AI_MEMORY_PROXY_IMAGE_LINUX_AMD64_SHA256}"
)
AI_MEMORY_NETWORK = "ai-memory-internal"
AI_MEMORY_PROXY_NAME = "ai-memory-proxy"
AI_MEMORY_PUBLISH_NETWORK = "ai-memory-publish"
AI_MEMORY_HOST = "127.0.0.1"
AI_MEMORY_PORT = 49374
AI_MEMORY_HOST_POLICY_LABEL = "opencode-config.ai-memory-host-policy"
AI_MEMORY_CONTAINER_START_SCRIPT = (
    "for candidate in $(hostname -i); do "
    'case "$candidate" in *.*) container_ip="$candidate"; break ;; esac; '
    "done; "
    '[ -n "$container_ip" ] || { printf "%s\\n" "IPv4 do container ausente" >&2; exit 1; }; '
    'export AI_MEMORY_ALLOWED_HOSTS="localhost,127.0.0.1,::1,host.docker.internal,$container_ip"; '
    'exec /usr/local/bin/ai-memory "$@"'
)
AI_MEMORY_NETWORK_MARKER = ".bootstrap-network-created"
AI_MEMORY_PUBLISH_NETWORK_MARKER = ".bootstrap-publish-network-created"
AI_MEMORY_WRAPPER_VERSION = "v2.4.1"
AI_MEMORY_WRAPPER_URL = (
    "https://github.com/akitaonrails/ai-memory/releases/download/"
    f"{AI_MEMORY_WRAPPER_VERSION}/ai-memory-wrapper"
)
AI_MEMORY_WRAPPER_SHA256 = (
    "49c965a0319dbe9c525d552a9a4c8b3464e5dd278e36d5dc7a03edee8b5502e6"
)
AI_MEMORY_WINDOWS_WRAPPERS = (
    (
        "ai-memory-wrapper.cmd",
        "6a91c44ffa2e85d3b5a6ce26a4ccff0286b91d08d276d2bb4d47c346b036ee8b",
    ),
    (
        "ai-memory-wrapper.ps1",
        "f4912fadae3f7aa0fa2f1612b40c8a915462330c217a6e7780cdd7be5ce5b068",
    ),
)
AI_MEMORY_COMMAND_TIMEOUT_SECONDS = 1800
# Docker pull emits layer progress. Two idle minutes allow registry pauses;
# the existing installer ceiling bounds the total without hiding progress.
AI_MEMORY_COMMAND_IDLE_TIMEOUT_SECONDS = 120
_ROOTLESS_SECURITY_OPTION = "name=rootless"
_SECURITY_OPTIONS_INVALID_MESSAGE = (
    "Docker não retornou SecurityOptions válidos em `docker info`. "
    "Sem eles o bootstrap não distingue Docker rootless do modo root; "
    "verifique a instalação do Docker em user-space e reexecute o "
    "bootstrap."
)
_ROOTLESS_CONTAINER_MISMATCH_MESSAGE = (
    "O container ai-memory existente não atende ao modo rootless: são "
    "exigidos ausência de publicação de portas, usuário 0, label "
    f"{AI_MEMORY_HOST_POLICY_LABEL}=sidecar, volume único /data, rede "
    f"{AI_MEMORY_NETWORK} internal e hardening (--cap-drop=ALL, "
    "no-new-privileges, --read-only). Preserve os dados em "
    "~/.local/share/ai-memory, execute o rollback do ai-memory e "
    "reexecute o bootstrap para recriar o container conforme."
)
AI_MEMORY_PROXY_LABEL = "opencode-config.ai-memory-proxy"
AI_MEMORY_PROXY_SOCAT_COMMAND = (
    "TCP-LISTEN:49374,fork,reuseaddr",
    "TCP:ai-memory:49374",
)
_PROXY_EXPECTED_ENTRYPOINT = ("socat",)
_ROOTLESS_PROXY_MISMATCH_MESSAGE = (
    "O container ai-memory-proxy existente não atende ao desenho rootless: "
    "são exigidos a imagem pinada, publicação única em "
    f"{AI_MEMORY_HOST}:{AI_MEMORY_PORT}, redes {AI_MEMORY_PUBLISH_NETWORK} e "
    f"{AI_MEMORY_NETWORK}, sem volumes, sem --privileged, sem --user, label "
    f"{AI_MEMORY_PROXY_LABEL}=managed, comando socat original e hardening "
    "(--cap-drop=ALL, no-new-privileges, --read-only). Preserve os dados em "
    "~/.local/share/ai-memory, execute o rollback do ai-memory e reexecute "
    "o bootstrap para recriar o proxy conforme."
)
_PROXY_NOT_RUNNING_MESSAGE = (
    "O container ai-memory-proxy não está em execução. Consulte "
    "`docker logs ai-memory-proxy` antes de reexecutar o bootstrap."
)
_ROOTLESS_PROXY_BINDING_MISMATCH_MESSAGE = (
    "O ai-memory-proxy não está publicando o MCP em "
    f"{AI_MEMORY_HOST}:{AI_MEMORY_PORT} conforme o desenho rootless "
    "(é exigido o binding único de loopback). Preserve os dados em "
    "~/.local/share/ai-memory, execute o rollback do ai-memory e "
    "reexecute o bootstrap para recriar o proxy conforme."
)
_PORT_IN_USE_MESSAGE = (
    f"A porta {AI_MEMORY_HOST}:{AI_MEMORY_PORT} já está ocupada. "
    "Identifique o processo e libere a porta antes de reexecutar."
)
_DOWNLOAD_IDLE_TIMEOUT_SECONDS = 30
_HTTP_PROBE_TIMEOUT_SECONDS = 1
_NANOSECONDS_PER_SECOND = 1_000_000_000
_MAX_WRAPPER_BYTES = 1024 * 1024

Runner = Callable[..., CommandResult]
Fetcher = Callable[[str, Path], None]
PortProbe = Callable[[str, int], bool]
EndpointProbe = Callable[[str], bool]


@dataclass(frozen=True)
class AiMemoryProvisionResult:
    """Estado final do provisionamento do ai-memory."""

    provisioned: bool
    changed: bool
    message: str
    failed: bool = False
    mcp_url: str | None = None
    previous_mcp_url: str | None = None


def provision_ai_memory(
    context: InstallContext,
    *,
    runner: Runner | None = None,
    fetcher: Fetcher | None = None,
    port_is_in_use: PortProbe | None = None,
    endpoint_is_reachable: EndpointProbe | None = None,
    output: TextIO | None = None,
) -> AiMemoryProvisionResult:
    """Provisiona wrapper, servidor, volume e hooks antes de habilitar MCP."""

    stream = output
    previous_mcp_url = _read_ready_mcp_url(context.paths)
    try:
        network_was_created = _marker_created_network(context.paths)
        _remove_ready_marker(context.paths)
        _backup_legacy_jsonc(context.paths.home)
    except OSError as error:
        return _deactivate_incomplete_setup(
            context,
            f"Não foi possível preparar a configuração: {error}",
            output=stream,
        )

    docker = _docker_executable(context)
    if docker is None:
        return _deactivate_incomplete_setup(
            context,
            _docker_installation_guidance(context.environment),
            output=stream,
            failed=False,
        )

    execute = run_streaming_command if runner is None else runner
    try:
        rootless = _require_docker_daemon(docker, context, execute, stream)
        data_directory = ai_memory_data_directory(context.paths)
        network_created_now = _ensure_container_network(
            docker,
            context,
            execute,
            stream,
        )
        if network_created_now:
            _write_network_marker(context.paths)
        network_is_owned = network_was_created or network_created_now
        if rootless and _ensure_publish_network(
            docker,
            context,
            execute,
            stream,
        ):
            _write_publish_network_marker(context.paths)
        container = _inspect_container(docker, context, execute, stream)
        probe = _port_is_in_use if port_is_in_use is None else port_is_in_use
        proxy: dict[str, object] | None = None
        if rootless:
            proxy = _inspect_proxy(docker, context, execute, stream)
            if container is None or proxy is None:
                _ensure_port_available(probe)
        elif container is None:
            _ensure_port_available(probe)
        if container is not None:
            _validate_existing_container(
                container,
                ai_memory_data_directory(context.paths),
                docker,
                context,
                execute,
                stream,
                rootless,
            )

        _secure_data_directory(data_directory, context.environment)
        _ensure_wrappers(context, fetcher)
        if container is None:
            _ensure_image(docker, AI_MEMORY_IMAGE, context, execute, stream)
            _run_server(docker, data_directory, context, execute, stream, rootless)
        else:
            state = container.get("State", {})
            if isinstance(state, dict) and not state.get("Running"):
                _require_success(
                    _execute(
                        [docker, "start", AI_MEMORY_DATA_NAME],
                        context,
                        execute,
                        stream,
                    ),
                    "Reinício do container ai-memory",
                )
        container = _verify_container_running(docker, context, execute, stream)
        _wait_for_container_health(docker, container, context, execute, stream)
        if rootless:
            if proxy is None:
                _ensure_image(
                    docker, AI_MEMORY_PROXY_IMAGE, context, execute, stream
                )
                _run_proxy(docker, context, execute, stream)
            else:
                _validate_existing_proxy(proxy)
            proxy = _verify_proxy_running(docker, context, execute, stream)
            mcp_url = _resolve_rootless_mcp_url(proxy)
        else:
            mcp_url = _resolve_mcp_url(container)
        probe_endpoint = (
            _endpoint_is_reachable
            if endpoint_is_reachable is None
            else endpoint_is_reachable
        )
        endpoint_is_reachable_now = probe_endpoint(mcp_url)
        if (
            not endpoint_is_reachable_now
            and not rootless
            and mcp_url == AI_MEMORY_MCP_URL
        ):
            bridge_url = _resolve_internal_bridge_mcp_url(container)
            if bridge_url != mcp_url:
                mcp_url = bridge_url
                endpoint_is_reachable_now = probe_endpoint(mcp_url)
        if not endpoint_is_reachable_now:
            raise AiMemoryProvisionError(
                f"O endpoint MCP {mcp_url} não está acessível pelo host. "
                "O bloco MCP permanecerá desabilitado."
            )
        if mcp_url != AI_MEMORY_MCP_URL:
            _write(
                stream,
                "A publicação loopback não está ativa; usando o endereço "
                f"{mcp_url} na bridge internal.",
            )
        plugin_hash_before = _sha256_file(_plugin_path(context.paths.home))
        _install_hooks(context, execute, stream, mcp_url)
        plugin_path = _plugin_path(context.paths.home)
        if not plugin_path.is_file():
            raise AiMemoryProvisionError(
                f"O instalador oficial não gerou o plugin esperado: {plugin_path}"
            )
        plugin_hash_after = _sha256_file(plugin_path)
        if plugin_hash_before and plugin_hash_before != plugin_hash_after:
            _write(
                stream,
                "AVISO: o hash de ai-memory.ts mudou após install-hooks; "
                f"anote o drift do gerador ({plugin_hash_before} -> "
                f"{plugin_hash_after}).",
            )

        _write_mcp_url_marker(context.paths, mcp_url)
        _write_ready_marker(context.paths, network_is_owned)
        message = "ai-memory provisionado; declaração MCP habilitada nos harnesses."
        _write(stream, message)
        return AiMemoryProvisionResult(
            True,
            True,
            message,
            mcp_url=mcp_url,
            previous_mcp_url=previous_mcp_url,
        )
    except (AiMemoryProvisionError, InstallerError, OSError, ValueError) as error:
        return _deactivate_incomplete_setup(
            context,
            str(error),
            output=stream,
            previous_mcp_url=previous_mcp_url,
        )


def disable_ai_memory(
    context: InstallContext,
    *,
    reason: str,
    output: TextIO | None = None,
) -> AiMemoryProvisionResult:
    """Remove qualquer estado ativo sem iniciar downloads ou containers."""

    return _deactivate_incomplete_setup(
        context,
        reason,
        output=output,
        failed=False,
    )


def rollback_ai_memory(
    context: InstallContext,
    *,
    runner: Runner | None = None,
    output: TextIO | None = None,
) -> AiMemoryProvisionResult:
    """Desativa os harnesses e remove o servidor sem apagar os dados."""

    execute = run_streaming_command if runner is None else runner
    errors: list[str] = []
    previous_mcp_url = _read_ready_mcp_url(context.paths)
    try:
        network_is_owned = _marker_created_network(context.paths)
        _remove_ready_marker(context.paths)
    except OSError as error:
        network_is_owned = False
        errors.append(f"Não foi possível remover o marcador: {error}")
    docker = _docker_executable(context)
    if docker is None:
        errors.append(
            "Docker ausente; instale/inicie o runtime e reexecute o rollback "
            "para parar e remover o container."
        )
    else:
        try:
            proxy = _inspect_proxy(docker, context, execute, output)
        except AiMemoryProvisionError as error:
            errors.append(str(error))
            proxy = None
        if proxy is not None:
            if proxy.get("State", {}).get("Running"):
                _run_cleanup_command(
                    [docker, "stop", AI_MEMORY_PROXY_NAME],
                    context,
                    execute,
                    errors,
                )
            _run_cleanup_command(
                [docker, "rm", AI_MEMORY_PROXY_NAME],
                context,
                execute,
                errors,
            )
        try:
            container = _inspect_container(docker, context, execute, output)
        except AiMemoryProvisionError as error:
            errors.append(str(error))
            container = None
        if container is not None:
            if container.get("State", {}).get("Running"):
                _run_cleanup_command(
                    [docker, "stop", AI_MEMORY_DATA_NAME],
                    context,
                    execute,
                    errors,
                )
            _run_cleanup_command(
                [docker, "rm", AI_MEMORY_DATA_NAME],
                context,
                execute,
                errors,
            )
        if _publish_network_marker(context.paths).is_file():
            existing_errors = len(errors)
            _run_cleanup_command(
                [docker, "network", "rm", AI_MEMORY_PUBLISH_NETWORK],
                context,
                execute,
                errors,
            )
            if len(errors) == existing_errors:
                try:
                    _remove_publish_network_marker(context.paths)
                except OSError as error:
                    errors.append(str(error))
        if network_is_owned:
            existing_errors = len(errors)
            _run_cleanup_command(
                [docker, "network", "rm", AI_MEMORY_NETWORK],
                context,
                execute,
                errors,
            )
            if len(errors) == existing_errors:
                try:
                    _remove_network_marker(context.paths)
                except OSError as error:
                    errors.append(str(error))

    cleanup_steps = (
        lambda: _remove_generated_plugin(context.paths.home),
        lambda: _remove_opencode_server(context.paths.home),
        lambda: _remove_copilot_server(context.paths.home, previous_mcp_url),
        lambda: _remove_wrapper_artifacts(context.paths),
        lambda: _restore_legacy_jsonc(context.paths.home),
    )
    for cleanup in cleanup_steps:
        try:
            cleanup()
        except (AiMemoryProvisionError, OSError) as error:
            errors.append(str(error))
    data_directory = ai_memory_data_directory(context.paths)
    if data_directory.is_dir():
        _write(output, f"Dados preservados em {data_directory}.")

    if errors:
        message = "Rollback parcial: " + " | ".join(errors)
        _write(output, message)
        return AiMemoryProvisionResult(
            False,
            True,
            message,
            failed=True,
            previous_mcp_url=previous_mcp_url,
        )

    message = "Rollback concluído; o volume de dados foi preservado."
    _write(output, message)
    return AiMemoryProvisionResult(
        False,
        True,
        message,
        previous_mcp_url=previous_mcp_url,
    )


def _docker_executable(context: InstallContext) -> str | None:
    return shutil.which("docker", path=context.current_environment.get("PATH"))


def _docker_installation_guidance(environment: EnvironmentKind) -> str:
    if environment is EnvironmentKind.WINDOWS:
        return (
            "Docker ausente no PATH do Windows. Sem `docker` no PATH do "
            "Windows, o bootstrap não provisiona o ai-memory e não usa o "
            "Docker do WSL. Para provisionar com o Docker do WSL, rode o "
            "bootstrap dentro do WSL; não use sudo."
        )
    if environment is EnvironmentKind.WSL:
        return (
            "Docker ausente. Instale e inicie o Docker Engine rootless "
            "(user-space) na distro WSL, depois reexecute o bootstrap; "
            "não use sudo."
        )
    return (
        "Docker ausente. Instale e inicie Docker rootless em user-space, "
        "depois reexecute o bootstrap; não use sudo."
    )


def _command_environment(
    context: InstallContext,
    data_directory: Path,
) -> dict[str, str]:
    return {
        **context.current_environment,
        "AI_MEMORY_DATA_DIR": str(data_directory),
        "AI_MEMORY_DOCKER": _docker_executable(context) or "docker",
        "AI_MEMORY_IMAGE": AI_MEMORY_IMAGE,
    }


def _write(stream: TextIO | None, message: str) -> None:
    if stream is None:
        return
    stream.write(f"{message}\n")
    stream.flush()


def _require_success(result: CommandResult, label: str) -> None:
    if result.timed_out:
        raise AiMemoryProvisionError(f"{label} excedeu o limite de execução.")
    if not result.succeeded:
        detail = result.stderr or result.stdout or "comando falhou sem detalhe"
        raise AiMemoryProvisionError(f"{label} falhou: {detail.strip()}")


def _execute(
    command: Sequence[str],
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
    additional_environment: Mapping[str, str] | None = None,
) -> CommandResult:
    _write(output, f"Executando: {' '.join(command)}")
    environment = _command_environment(
        context,
        ai_memory_data_directory(context.paths),
    )
    if additional_environment:
        environment.update(additional_environment)
    if runner is run_streaming_command:
        result = runner(
            command,
            env=environment,
            timeout=AI_MEMORY_COMMAND_TIMEOUT_SECONDS,
            output=output,
        )
    else:
        result = runner(
            command,
            env=environment,
            timeout=AI_MEMORY_COMMAND_TIMEOUT_SECONDS,
        )
    if runner is not run_streaming_command:
        for line in (result.stdout + result.stderr).splitlines():
            _write(output, line)
    return result


def _require_docker_daemon(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> bool:
    result = _execute(
        [docker, "info", "--format", "{{json .SecurityOptions}}"],
        context,
        runner,
        output,
    )
    _require_success(
        result,
        "Docker indisponível. Inicie o runtime em user-space e reexecute",
    )
    return _detect_rootless_mode(result.stdout)


def _detect_rootless_mode(security_options_output: str) -> bool:
    try:
        security_options = json.loads(security_options_output)
    except json.JSONDecodeError as error:
        raise AiMemoryProvisionError(_SECURITY_OPTIONS_INVALID_MESSAGE) from error
    if (
        not isinstance(security_options, list)
        or not security_options
        or any(not isinstance(option, str) for option in security_options)
    ):
        raise AiMemoryProvisionError(_SECURITY_OPTIONS_INVALID_MESSAGE)
    return _ROOTLESS_SECURITY_OPTION in security_options


def _ensure_container_network(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> bool:
    inspect_format = "{{.Internal}}|{{json .Containers}}"
    inspected = _execute(
        [docker, "network", "inspect", "--format", inspect_format, AI_MEMORY_NETWORK],
        context,
        runner,
        output,
    )
    if inspected.succeeded:
        internal_flag, container_json = _parse_network_inspection(inspected.stdout)
        if internal_flag.lower() != "true":
            raise AiMemoryProvisionError(
                f"A rede {AI_MEMORY_NETWORK} existe sem isolamento internal. "
                "Remova-a após verificar seus usuários e reexecute o bootstrap."
            )
        _require_exclusive_network_containers(
            container_json,
            protected_names=(AI_MEMORY_DATA_NAME, AI_MEMORY_PROXY_NAME),
        )
        return False

    created = _execute(
        [
            docker,
            "network",
            "create",
            "--driver",
            "bridge",
            "--internal",
            AI_MEMORY_NETWORK,
        ],
        context,
        runner,
        output,
    )
    _require_success(created, "Criação da rede Docker internal")
    return True


def _ensure_publish_network(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> bool:
    inspected = _execute(
        [
            docker,
            "network",
            "inspect",
            "--format",
            "{{.Internal}}|{{json .Containers}}",
            AI_MEMORY_PUBLISH_NETWORK,
        ],
        context,
        runner,
        output,
    )
    if inspected.succeeded:
        internal_flag, containers = _parse_network_inspection(
            inspected.stdout,
            network_name=AI_MEMORY_PUBLISH_NETWORK,
        )
        if internal_flag.lower() == "true":
            raise AiMemoryProvisionError(
                f"A rede {AI_MEMORY_PUBLISH_NETWORK} existe como internal; "
                "a publicação do proxy exige rede com gateway. Remova-a após "
                "verificar seus usuários e reexecute o bootstrap."
            )
        _require_exclusive_network_containers(
            containers,
            network_name=AI_MEMORY_PUBLISH_NETWORK,
            protected_names=(AI_MEMORY_PROXY_NAME,),
        )
        return False

    created = _execute(
        [
            docker,
            "network",
            "create",
            "--driver",
            "bridge",
            AI_MEMORY_PUBLISH_NETWORK,
        ],
        context,
        runner,
        output,
    )
    _require_success(created, "Criação da rede de publicação ai-memory")
    return True


def _parse_network_inspection(
    output: str,
    network_name: str = AI_MEMORY_NETWORK,
) -> tuple[str, object]:
    try:
        internal_flag, containers_json = output.strip().split("|", maxsplit=1)
        containers = json.loads(containers_json)
    except (ValueError, json.JSONDecodeError) as error:
        raise AiMemoryProvisionError(
            f"Inspeção da rede {network_name} retornou dados inválidos."
        ) from error
    return internal_flag, containers


def _require_exclusive_network_containers(
    containers: object,
    network_name: str = AI_MEMORY_NETWORK,
    protected_names: tuple[str, ...] = (AI_MEMORY_DATA_NAME,),
) -> None:
    if not isinstance(containers, dict):
        raise AiMemoryProvisionError(
            f"A rede {network_name} não retornou a lista de containers."
        )
    names: list[str] = []
    for container in containers.values():
        name = container.get("Name") if isinstance(container, dict) else None
        if not isinstance(name, str) or not name:
            raise AiMemoryProvisionError(
                f"A rede {network_name} contém um container não identificável."
            )
        names.append(name)
    other_containers = [name for name in names if name not in protected_names]
    if other_containers:
        raise AiMemoryProvisionError(
            f"A rede {network_name} está compartilhada com outro container: "
            f"{', '.join(other_containers)}. Remova-o da rede antes de reexecutar."
        )


def _inspect_named_container(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
    name: str,
) -> dict[str, object] | None:
    inspected = _execute(
        [docker, "inspect", "--format", "{{json .}}", name],
        context,
        runner,
        output,
    )
    if not inspected.succeeded:
        detail = f"{inspected.stderr} {inspected.stdout}".lower()
        if "not found" in detail or "no such" in detail:
            return None
        _require_success(inspected, f"Inspeção do container {name}")
    try:
        result = json.loads(inspected.stdout)
    except json.JSONDecodeError as error:
        raise AiMemoryProvisionError(
            f"Docker retornou dados inválidos ao inspecionar {name}."
        ) from error
    if not isinstance(result, dict):
        raise AiMemoryProvisionError(f"Docker retornou inspeção inválida de {name}.")
    return result


def _inspect_container(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> dict[str, object] | None:
    return _inspect_named_container(
        docker,
        context,
        runner,
        output,
        AI_MEMORY_DATA_NAME,
    )


def _inspect_proxy(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> dict[str, object] | None:
    return _inspect_named_container(
        docker,
        context,
        runner,
        output,
        AI_MEMORY_PROXY_NAME,
    )


def _ensure_port_available(probe: PortProbe) -> None:
    if probe(AI_MEMORY_HOST, AI_MEMORY_PORT):
        raise AiMemoryProvisionError(_PORT_IN_USE_MESSAGE)


def _proxy_matches_expected_policy(proxy: dict[str, object]) -> bool:
    configuration = proxy.get("Config", {})
    host_config = proxy.get("HostConfig", {})
    if not isinstance(configuration, dict) or not isinstance(host_config, dict):
        return False
    if configuration.get("Image") != AI_MEMORY_PROXY_IMAGE:
        return False
    bindings = host_config.get("PortBindings", {})
    if not isinstance(bindings, dict) or set(bindings) != {"49374/tcp"}:
        return False
    loopback_bindings = bindings.get("49374/tcp")
    if not isinstance(loopback_bindings, list) or len(loopback_bindings) != 1:
        return False
    binding = loopback_bindings[0]
    if (
        not isinstance(binding, dict)
        or binding.get("HostIp") != AI_MEMORY_HOST
        or binding.get("HostPort") != str(AI_MEMORY_PORT)
    ):
        return False
    if host_config.get("NetworkMode") != AI_MEMORY_PUBLISH_NETWORK:
        return False
    network_settings = proxy.get("NetworkSettings", {})
    networks = (
        network_settings.get("Networks", {})
        if isinstance(network_settings, dict)
        else {}
    )
    if not isinstance(networks, dict) or AI_MEMORY_NETWORK not in networks:
        return False
    if proxy.get("Mounts"):
        return False
    if host_config.get("Privileged"):
        return False
    user = configuration.get("User")
    if user not in (None, ""):
        return False
    labels = configuration.get("Labels")
    if (
        not isinstance(labels, dict)
        or labels.get(AI_MEMORY_PROXY_LABEL) != "managed"
    ):
        return False
    if configuration.get("Entrypoint") != list(_PROXY_EXPECTED_ENTRYPOINT):
        return False
    if configuration.get("Cmd") != list(AI_MEMORY_PROXY_SOCAT_COMMAND):
        return False
    security_opt = host_config.get("SecurityOpt")
    return (
        host_config.get("CapDrop") == ["ALL"]
        and isinstance(security_opt, list)
        and any(
            isinstance(item, str) and item.startswith("no-new-privileges")
            for item in security_opt
        )
        and host_config.get("ReadonlyRootfs") is True
    )


def _validate_existing_proxy(proxy: dict[str, object]) -> None:
    if not _proxy_matches_expected_policy(proxy):
        raise AiMemoryProvisionError(_ROOTLESS_PROXY_MISMATCH_MESSAGE)


def _run_proxy(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> None:
    command = [
        docker,
        "run",
        "--detach",
        "--name",
        AI_MEMORY_PROXY_NAME,
        "--restart",
        "unless-stopped",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--read-only",
        "--publish",
        f"{AI_MEMORY_HOST}:{AI_MEMORY_PORT}:{AI_MEMORY_PORT}",
        "--network",
        AI_MEMORY_PUBLISH_NETWORK,
        "--label",
        f"{AI_MEMORY_PROXY_LABEL}=managed",
        AI_MEMORY_PROXY_IMAGE,
        *AI_MEMORY_PROXY_SOCAT_COMMAND,
    ]
    _require_success(
        _execute(command, context, runner, output),
        "Inicialização do container ai-memory-proxy",
    )
    _require_success(
        _execute(
            [docker, "network", "connect", AI_MEMORY_NETWORK, AI_MEMORY_PROXY_NAME],
            context,
            runner,
            output,
        ),
        f"Conexão do {AI_MEMORY_PROXY_NAME} à rede internal {AI_MEMORY_NETWORK}",
    )


def _verify_proxy_running(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> dict[str, object]:
    proxy = _inspect_proxy(docker, context, runner, output)
    if proxy is None:
        raise AiMemoryProvisionError(_PROXY_NOT_RUNNING_MESSAGE)
    state = proxy.get("State", {})
    if not isinstance(state, dict) or not state.get("Running"):
        raise AiMemoryProvisionError(_PROXY_NOT_RUNNING_MESSAGE)
    return proxy


def _resolve_rootless_mcp_url(proxy: dict[str, object]) -> str:
    network_settings = proxy.get("NetworkSettings", {})
    if not isinstance(network_settings, dict):
        raise AiMemoryProvisionError(_ROOTLESS_PROXY_BINDING_MISMATCH_MESSAGE)
    published_ports = network_settings.get("Ports", {})
    bindings = (
        published_ports.get(f"{AI_MEMORY_PORT}/tcp")
        if isinstance(published_ports, dict)
        else None
    )
    if (
        not isinstance(bindings, list)
        or len(bindings) != 1
        or not isinstance(bindings[0], dict)
        or bindings[0].get("HostIp") != AI_MEMORY_HOST
        or bindings[0].get("HostPort") != str(AI_MEMORY_PORT)
    ):
        raise AiMemoryProvisionError(_ROOTLESS_PROXY_BINDING_MISMATCH_MESSAGE)
    return AI_MEMORY_MCP_URL


def _container_matches_rootless_policy(
    configuration: object,
    host_config: object,
    bindings: object,
    network_mode: object,
    has_data_mount: bool,
) -> bool:
    if not isinstance(configuration, dict) or not isinstance(host_config, dict):
        return False
    labels = configuration.get("Labels")
    security_opt = host_config.get("SecurityOpt")
    return (
        not bindings
        and network_mode == AI_MEMORY_NETWORK
        and has_data_mount
        and configuration.get("User") == "0"
        and isinstance(labels, dict)
        and labels.get(AI_MEMORY_HOST_POLICY_LABEL) == "sidecar"
        and host_config.get("CapDrop") == ["ALL"]
        and isinstance(security_opt, list)
        and any(
            isinstance(item, str) and item.startswith("no-new-privileges")
            for item in security_opt
        )
        and host_config.get("ReadonlyRootfs") is True
    )


def _validate_existing_container(
    container: dict[str, object],
    data_directory: Path,
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
    rootless: bool,
) -> None:
    configuration = container.get("Config", {})
    host_config = container.get("HostConfig", {})
    mounts = container.get("Mounts", [])
    if (
        not isinstance(configuration, dict)
        or configuration.get("Image") != AI_MEMORY_IMAGE
    ):
        raise AiMemoryProvisionError(
            f"O container ai-memory existente não usa a imagem autorizada "
            f"{AI_MEMORY_IMAGE}; preserve os dados e revise o container antes "
            "de reexecutar."
        )
    bindings = (
        host_config.get("PortBindings", {}) if isinstance(host_config, dict) else {}
    )
    published_ports = (
        bindings.get("49374/tcp", []) if isinstance(bindings, dict) else []
    )
    has_loopback_binding = any(
        isinstance(binding, dict)
        and binding.get("HostIp") == AI_MEMORY_HOST
        and binding.get("HostPort") == str(AI_MEMORY_PORT)
        for binding in published_ports
    ) and (
        isinstance(bindings, dict)
        and set(bindings) == {"49374/tcp"}
        and len(published_ports) == 1
    )
    has_data_mount = (
        any(
            isinstance(mount, dict)
            and mount.get("Type") == "bind"
            and Path(str(mount.get("Source", ""))).resolve() == data_directory.resolve()
            and mount.get("Destination") == "/data"
            for mount in mounts
        )
        if isinstance(mounts, list) and len(mounts) == 1
        else False
    )
    network_mode = (
        host_config.get("NetworkMode") if isinstance(host_config, dict) else None
    )

    if rootless:
        if not _container_matches_rootless_policy(
            configuration,
            host_config,
            bindings,
            network_mode,
            has_data_mount,
        ):
            raise AiMemoryProvisionError(_ROOTLESS_CONTAINER_MISMATCH_MESSAGE)
    else:
        if not (
            has_loopback_binding and has_data_mount and network_mode == AI_MEMORY_NETWORK
        ):
            raise AiMemoryProvisionError(
                "O container ai-memory existente não atende ao bind loopback, "
                "volume ou rede internal exigidos. Preserve os dados, faça backup "
                "do container e siga o caminho de upgrade documentado antes de reexecutar."
            )

        labels = configuration.get("Labels")
        if (
            not isinstance(labels, dict)
            or labels.get(AI_MEMORY_HOST_POLICY_LABEL) != "bridge-ip"
        ):
            raise AiMemoryProvisionError(
                "O container ai-memory existente não tem a política de Host da bridge. "
                "Preserve o volume; execute o rollback do ai-memory e reexecute o bootstrap "
                "para recriar o container com a allowlist restrita."
            )

    network = _execute(
        [docker, "network", "inspect", "--format", "{{.Internal}}", AI_MEMORY_NETWORK],
        context,
        runner,
        output,
    )
    _require_success(network, "Inspeção da rede internal ai-memory")
    if network.stdout.strip().lower() != "true":
        raise AiMemoryProvisionError(
            f"A rede existente {AI_MEMORY_NETWORK} não é internal; "
            "o MCP permanecerá desabilitado."
        )


def _ensure_image(
    docker: str,
    reference: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> None:
    inspected = _execute(
        [docker, "image", "inspect", reference],
        context,
        runner,
        output,
    )
    if inspected.succeeded:
        return
    _require_success(
        _execute([docker, "pull", reference], context, runner, output),
        f"Download da imagem {reference}",
    )


def _run_server(
    docker: str,
    data_directory: Path,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
    rootless: bool,
) -> None:
    host_policy_value = "sidecar" if rootless else "bridge-ip"
    command = [
        docker,
        "run",
        "--detach",
        "--name",
        AI_MEMORY_DATA_NAME,
        "--restart",
        "unless-stopped",
    ]
    if rootless:
        command += [
            "--user",
            "0",
            "--cap-drop",
            "ALL",
            "--security-opt",
            "no-new-privileges",
            "--read-only",
        ]
    else:
        command += [
            "--publish",
            f"{AI_MEMORY_HOST}:{AI_MEMORY_PORT}:{AI_MEMORY_PORT}",
        ]
    command += [
        "--network",
        AI_MEMORY_NETWORK,
        "--volume",
        f"{data_directory.resolve()}:/data",
        "--label",
        "opencode-config.ai-memory=managed",
        "--label",
        f"{AI_MEMORY_HOST_POLICY_LABEL}={host_policy_value}",
        "--entrypoint",
        "/bin/sh",
        AI_MEMORY_IMAGE,
        "-ec",
        AI_MEMORY_CONTAINER_START_SCRIPT,
        "ai-memory",
        "serve",
        "--transport",
        "http",
        "--bind",
        "0.0.0.0:49374",
        "--enable-web",
    ]
    _require_success(
        _execute(command, context, runner, output),
        "Inicialização do container ai-memory",
    )


def _secure_data_directory(
    data_directory: Path,
    environment: EnvironmentKind,
) -> None:
    if data_directory.is_symlink():
        raise AiMemoryProvisionError(
            f"O diretório de dados não pode ser symlink: {data_directory}"
        )
    data_directory.mkdir(parents=True, exist_ok=True, mode=0o700)
    if environment is not EnvironmentKind.WINDOWS:
        data_directory.chmod(0o700)


def _verify_container_running(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> dict[str, object]:
    container = _inspect_container(docker, context, runner, output)
    state = container.get("State", {}) if container is not None else {}
    if not isinstance(state, dict) or not state.get("Running"):
        raise AiMemoryProvisionError(
            "O container ai-memory encerrou durante a inicialização. "
            "Consulte `docker logs ai-memory` antes de reexecutar."
        )
    return container


def _wait_for_container_health(
    docker: str,
    container: dict[str, object],
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> None:
    interval, timeout, start_period, retries = _healthcheck_timing(container)
    state = container.get("State")
    if not isinstance(state, dict):
        raise AiMemoryProvisionError("Inspeção Docker sem State válido.")

    health_status = _container_health_status(state)
    if health_status == "healthy":
        return
    if health_status == "unhealthy":
        raise AiMemoryProvisionError(
            "O healthcheck do container ai-memory informou unhealthy. "
            "Consulte `docker logs ai-memory` antes de reexecutar."
        )

    deadline = (
        time.monotonic() + start_period + (retries + 1) * interval + retries * timeout
    )
    poll_interval = min(interval / 10, timeout)
    _write(output, "Aguardando o healthcheck do ai-memory antes do probe HTTP.")

    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise AiMemoryProvisionError(
                "O healthcheck do container ai-memory não ficou healthy dentro "
                "da janela definida pela imagem. Consulte `docker logs ai-memory`."
            )
        time.sleep(min(poll_interval, remaining))
        state = _read_container_state(docker, context, runner, output)
        if state.get("Running") is not True:
            raise AiMemoryProvisionError(
                "O container ai-memory encerrou enquanto aguardava o healthcheck."
            )

        health_status = _container_health_status(state)
        if health_status == "healthy":
            return
        if health_status == "unhealthy":
            raise AiMemoryProvisionError(
                "O healthcheck do container ai-memory informou unhealthy. "
                "Consulte `docker logs ai-memory` antes de reexecutar."
            )
        poll_interval = min(poll_interval * 2, interval)


def _healthcheck_timing(
    container: dict[str, object],
) -> tuple[float, float, float, int]:
    configuration = container.get("Config")
    healthcheck = (
        configuration.get("Healthcheck") if isinstance(configuration, dict) else None
    )
    if not isinstance(healthcheck, dict):
        raise AiMemoryProvisionError(
            "A imagem do container ai-memory não declara healthcheck."
        )

    interval = healthcheck.get("Interval")
    timeout = healthcheck.get("Timeout")
    start_period = healthcheck.get("StartPeriod")
    retries = healthcheck.get("Retries")
    if (
        type(interval) is not int
        or interval <= 0
        or type(timeout) is not int
        or timeout <= 0
        or type(start_period) is not int
        or start_period < 0
        or type(retries) is not int
        or retries <= 0
    ):
        raise AiMemoryProvisionError(
            "A imagem do container ai-memory declara healthcheck inválido."
        )

    return (
        interval / _NANOSECONDS_PER_SECOND,
        timeout / _NANOSECONDS_PER_SECOND,
        start_period / _NANOSECONDS_PER_SECOND,
        retries,
    )


def _read_container_state(
    docker: str,
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
) -> dict[str, object]:
    result = _execute(
        [docker, "inspect", "--format", "{{json .State}}", AI_MEMORY_DATA_NAME],
        context,
        runner,
        output,
    )
    _require_success(result, "Leitura do estado do healthcheck ai-memory")
    try:
        state = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        raise AiMemoryProvisionError(
            "O Docker retornou um State inválido para o healthcheck ai-memory."
        ) from error
    if not isinstance(state, dict):
        raise AiMemoryProvisionError(
            "O Docker retornou um State inválido para o healthcheck ai-memory."
        )
    return state


def _container_health_status(state: dict[str, object]) -> str:
    health = state.get("Health")
    status = health.get("Status") if isinstance(health, dict) else None
    if not isinstance(status, str) or status not in {
        "starting",
        "healthy",
        "unhealthy",
    }:
        raise AiMemoryProvisionError(
            "O Docker não retornou um status válido para o healthcheck ai-memory."
        )
    return status


def _resolve_mcp_url(container: dict[str, object]) -> str:
    network_settings = container.get("NetworkSettings", {})
    if not isinstance(network_settings, dict):
        raise AiMemoryProvisionError("Inspeção Docker sem NetworkSettings válido.")

    published_ports = network_settings.get("Ports", {})
    bindings = (
        published_ports.get(f"{AI_MEMORY_PORT}/tcp")
        if isinstance(published_ports, dict)
        else None
    )
    if bindings:
        if not isinstance(bindings, list) or len(bindings) != 1:
            raise AiMemoryProvisionError(
                "A porta MCP tem uma publicação Docker inesperada; "
                "mantenha somente o bind loopback."
            )
        binding = bindings[0]
        if not isinstance(binding, dict) or (
            binding.get("HostIp") != AI_MEMORY_HOST
            or binding.get("HostPort") != str(AI_MEMORY_PORT)
        ):
            raise AiMemoryProvisionError(
                "A porta MCP foi publicada fora do bind loopback; "
                "o bloco MCP permanecerá desabilitado."
            )
        return AI_MEMORY_MCP_URL

    return _resolve_internal_bridge_mcp_url(container)


def _resolve_internal_bridge_mcp_url(container: dict[str, object]) -> str:
    network_settings = container.get("NetworkSettings", {})
    if not isinstance(network_settings, dict):
        raise AiMemoryProvisionError("Inspeção Docker sem NetworkSettings válido.")
    networks = network_settings.get("Networks", {})
    internal_network = (
        networks.get(AI_MEMORY_NETWORK) if isinstance(networks, dict) else None
    )
    address_text = (
        internal_network.get("IPAddress")
        if isinstance(internal_network, dict)
        else None
    )
    try:
        address = ipaddress.ip_address(address_text)
    except (TypeError, ValueError) as error:
        raise AiMemoryProvisionError(
            "O container não tem endereço IPv4 válido na rede internal."
        ) from error
    if (
        not isinstance(address, ipaddress.IPv4Address)
        or not address.is_private
        or address.is_loopback
        or address.is_link_local
    ):
        raise AiMemoryProvisionError(
            "O endereço do container não pertence a uma bridge privada."
        )
    return f"http://{address.compressed}:{AI_MEMORY_PORT}/mcp"


def _endpoint_is_reachable(url: str) -> bool:
    endpoint = urlsplit(url)
    if endpoint.scheme != "http" or endpoint.hostname is None:
        return False
    try:
        port = endpoint.port
    except ValueError:
        return False
    if port != AI_MEMORY_PORT:
        return False
    try:
        request = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(  # nosec B310 - esquema já restrito a http e porta fixa antes da chamada.
            request,
            timeout=_HTTP_PROBE_TIMEOUT_SECONDS,
        ) as response:
            return 200 <= response.status < 400
    except HTTPError as error:
        # The MCP endpoint rejects GET after the Host middleware accepts it.
        return error.code == 405
    except (OSError, URLError, ValueError):
        return False


def _ensure_wrappers(context: InstallContext, fetcher: Fetcher | None) -> None:
    context.paths.bin_dir.mkdir(parents=True, exist_ok=True)
    if context.environment is EnvironmentKind.WINDOWS:
        assets = AI_MEMORY_WINDOWS_WRAPPERS
    else:
        assets = (("ai-memory", AI_MEMORY_WRAPPER_SHA256),)

    for asset, expected_hash in assets:
        destination = context.paths.bin_dir / asset
        if destination.is_file():
            actual_hash = _sha256_file(destination)
            if actual_hash != expected_hash:
                raise AiMemoryProvisionError(
                    f"O wrapper existente {destination} tem SHA-256 divergente "
                    f"(esperado {expected_hash}, encontrado {actual_hash}). "
                    f"Faça backup de {destination}, remova o arquivo e reexecute "
                    "o bootstrap para atualizar o wrapper."
                )
            continue

        url = _wrapper_url(asset, context.environment)
        with tempfile.NamedTemporaryFile(
            prefix="ai-memory-wrapper-",
            dir=context.paths.bin_dir,
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
        try:
            download_file(
                url,
                temporary_path,
                expected_sha256=expected_hash,
                fetcher=_fetch_wrapper if fetcher is None else fetcher,
            )
            if temporary_path.stat().st_size > _MAX_WRAPPER_BYTES:
                raise AiMemoryProvisionError(
                    f"O wrapper {asset} excede o limite de {_MAX_WRAPPER_BYTES} bytes."
                )
            if context.environment is not EnvironmentKind.WINDOWS:
                temporary_path.chmod(0o755)
            os.replace(temporary_path, destination)
        finally:
            temporary_path.unlink(missing_ok=True)


def _wrapper_url(asset: str, environment: EnvironmentKind) -> str:
    if environment is EnvironmentKind.WINDOWS:
        return (
            "https://github.com/akitaonrails/ai-memory/releases/latest/download/"
            f"{asset}"
        )
    return AI_MEMORY_WRAPPER_URL


def _fetch_wrapper(url: str, destination: Path) -> None:
    with urllib.request.urlopen(
        url,
        timeout=_DOWNLOAD_IDLE_TIMEOUT_SECONDS,
    ) as response:  # nosec B310
        with destination.open("wb") as downloaded:
            total_bytes = 0
            while block := response.read(64 * 1024):
                total_bytes += len(block)
                if total_bytes > _MAX_WRAPPER_BYTES:
                    raise AiMemoryProvisionError(
                        f"O wrapper excede o limite de {_MAX_WRAPPER_BYTES} bytes."
                    )
                downloaded.write(block)


def _install_hooks(
    context: InstallContext,
    runner: Runner,
    output: TextIO | None,
    mcp_url: str,
) -> None:
    if context.environment is EnvironmentKind.WINDOWS:
        powershell = shutil.which(
            "powershell.exe",
            path=context.current_environment.get("PATH"),
        )
        if powershell is None:
            raise AiMemoryProvisionError(
                "powershell.exe ausente no PATH; instale PowerShell no escopo "
                "do usuário e reexecute o bootstrap."
            )
        wrapper = context.paths.bin_dir / "ai-memory-wrapper.ps1"
        command = [
            powershell,
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(wrapper),
            "install-hooks",
            "--agent",
            "opencode",
            "--apply",
        ]
    else:
        command = [
            str(context.paths.bin_dir / "ai-memory"),
            "install-hooks",
            "--agent",
            "opencode",
            "--apply",
        ]
    _require_success(
        _execute(
            command,
            context,
            runner,
            output,
            additional_environment={
                "AI_MEMORY_SERVER_URL": mcp_url.removesuffix("/mcp")
            },
        ),
        "Instalação dos hooks oficiais ai-memory",
    )


def _plugin_path(home: Path) -> Path:
    return home / ".config" / "opencode" / "plugins" / "ai-memory.ts"


def _sha256_file(path: Path) -> str:
    if not path.is_file():
        return ""
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(64 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _backup_directory(home: Path) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    return home / ".config" / "opencode-backup" / timestamp


def _backup_legacy_jsonc(home: Path) -> None:
    path = home / ".config" / "opencode" / "opencode.jsonc"
    if path.exists() or path.is_symlink():
        backup_move(path, _backup_directory(home))


def _remove_ready_marker(paths: UserSpacePaths) -> None:
    ai_memory_ready_marker(paths).unlink(missing_ok=True)
    _mcp_url_marker(paths).unlink(missing_ok=True)
    _legacy_mcp_url_marker(paths).unlink(missing_ok=True)


def _marker_created_network(paths: UserSpacePaths) -> bool:
    if _network_marker(paths).is_file():
        return True
    marker = ai_memory_ready_marker(paths)
    if not marker.is_file():
        return False
    try:
        metadata = json.loads(marker.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False
    return isinstance(metadata, dict) and metadata.get("network_created") is True


def _network_marker(paths: UserSpacePaths) -> Path:
    return ai_memory_data_directory(paths) / AI_MEMORY_NETWORK_MARKER


def _write_network_marker(paths: UserSpacePaths) -> None:
    marker = _network_marker(paths)
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text("created\n", encoding="utf-8")


def _remove_network_marker(paths: UserSpacePaths) -> None:
    _network_marker(paths).unlink(missing_ok=True)


def _publish_network_marker(paths: UserSpacePaths) -> Path:
    return ai_memory_data_directory(paths) / AI_MEMORY_PUBLISH_NETWORK_MARKER


def _write_publish_network_marker(paths: UserSpacePaths) -> None:
    marker = _publish_network_marker(paths)
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text("created\n", encoding="utf-8")


def _remove_publish_network_marker(paths: UserSpacePaths) -> None:
    _publish_network_marker(paths).unlink(missing_ok=True)


def _write_ready_marker(
    paths: UserSpacePaths,
    network_created: bool,
) -> None:
    marker = ai_memory_ready_marker(paths)
    marker.parent.mkdir(parents=True, exist_ok=True)
    temporary = marker.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(
            {"complete": True, "network_created": network_created},
        )
        + "\n",
        encoding="utf-8",
    )
    os.replace(temporary, marker)


def _write_mcp_url_marker(paths: UserSpacePaths, mcp_url: str) -> None:
    marker = _mcp_url_marker(paths)
    marker.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if os.name != "nt":
        marker.parent.chmod(0o700)
    temporary = marker.with_suffix(".tmp")
    temporary.write_text(f"{mcp_url}\n", encoding="utf-8")
    os.replace(temporary, marker)


def _deactivate_incomplete_setup(
    context: InstallContext,
    reason: str,
    *,
    output: TextIO | None = None,
    failed: bool = True,
    previous_mcp_url: str | None = None,
) -> AiMemoryProvisionResult:
    previous_mcp_url = previous_mcp_url or _read_ready_mcp_url(context.paths)
    cleanup_errors: list[str] = []
    cleanup_steps = (
        lambda: _remove_ready_marker(context.paths),
        lambda: _backup_legacy_jsonc(context.paths.home),
        lambda: _remove_generated_plugin(context.paths.home),
        lambda: _remove_opencode_server(context.paths.home),
        lambda: _remove_copilot_server(context.paths.home, previous_mcp_url),
    )
    for cleanup in cleanup_steps:
        try:
            cleanup()
        except (AiMemoryProvisionError, OSError) as error:
            cleanup_errors.append(str(error))
    if cleanup_errors:
        reason = f"{reason} {' | '.join(cleanup_errors)}"
        failed = True
    message = (
        f"ai-memory não provisionado: {reason} "
        "O bloco MCP foi desabilitado nos harnesses."
    )
    _write(output, message)
    return AiMemoryProvisionResult(
        False,
        True,
        message,
        failed=failed,
        previous_mcp_url=previous_mcp_url,
    )


def _remove_generated_plugin(home: Path) -> None:
    plugin = _plugin_path(home)
    if plugin.exists() or plugin.is_symlink():
        backup_copy(plugin, _backup_directory(home))
        plugin.unlink()


def _remove_copilot_server(
    home: Path,
    previous_mcp_url: str | None = None,
) -> None:
    config_path = home / ".copilot" / "mcp-config.json"
    if not config_path.is_file():
        return
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise AiMemoryProvisionError(
            f"JSON inválido em {config_path}; o rollback preservou o arquivo."
        ) from error
    if not isinstance(config, dict):
        raise AiMemoryProvisionError(
            f"A raiz de {config_path} precisa ser um objeto JSON."
        )
    servers = config.get("mcpServers")
    if not isinstance(servers, dict):
        return
    server = servers.get("ai-memory")
    managed_servers = [
        {"type": "http", "url": managed_url}
        for managed_url in {AI_MEMORY_MCP_URL, previous_mcp_url}
        if managed_url is not None
    ]
    if server not in managed_servers:
        return
    del servers["ai-memory"]
    backup_copy(config_path, _backup_directory(home))
    config_path.write_text(
        json.dumps(config, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def _remove_opencode_server(home: Path) -> None:
    config_path = home / ".config" / "opencode" / "opencode.json"
    if not config_path.is_file():
        return
    content = config_path.read_text(encoding="utf-8")
    filtered = filter_ai_memory_config(content)
    if filtered == content and not config_path.is_symlink():
        return
    if config_path.is_symlink():
        backup_move(config_path, _backup_directory(home))
    else:
        backup_copy(config_path, _backup_directory(home))
    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(filtered, encoding="utf-8")


def _remove_wrapper_artifacts(paths: UserSpacePaths) -> None:
    if paths.home.is_dir():
        candidates = [
            paths.bin_dir / "ai-memory",
            *(paths.bin_dir / asset for asset, _hash in AI_MEMORY_WINDOWS_WRAPPERS),
        ]
        for wrapper in candidates:
            if wrapper.exists() or wrapper.is_symlink():
                backup_copy(wrapper, _backup_directory(paths.home))
                wrapper.unlink()


def _restore_legacy_jsonc(home: Path) -> None:
    target = home / ".config" / "opencode" / "opencode.jsonc"
    if target.exists() or target.is_symlink():
        return
    backups = sorted(
        (home / ".config" / "opencode-backup").glob("*/opencode.jsonc"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    if backups:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(backups[0], target)


def _run_cleanup_command(
    command: Sequence[str],
    context: InstallContext,
    runner: Runner,
    errors: list[str],
) -> None:
    try:
        result = runner(
            command,
            env=_command_environment(
                context,
                ai_memory_data_directory(context.paths),
            ),
            timeout=AI_MEMORY_COMMAND_TIMEOUT_SECONDS,
        )
    except (AiMemoryProvisionError, OSError) as error:
        errors.append(f"{' '.join(command)}: {error}")
        return
    if not result.succeeded:
        detail = result.stderr or result.stdout or "comando falhou"
        if "not found" not in detail.lower() and "no such" not in detail.lower():
            errors.append(f"{' '.join(command)}: {detail.strip()}")


def _port_is_in_use(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except OSError:
        return False


def run_streaming_command(
    command: Sequence[str],
    *,
    env: Mapping[str, str],
    timeout: float,
    output: TextIO | None = None,
) -> CommandResult:
    """Executa processo com saída incremental e limites de inatividade e total."""

    arguments = tuple(os.fspath(argument) for argument in command)
    process = subprocess.Popen(  # nosec B603 - comandos fixados no chamador
        arguments,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        env=dict(env),
    )
    if process.stdout is None:
        raise AiMemoryProvisionError("Não foi possível abrir a saída do processo.")

    chunks: queue.Queue[str | None] = queue.Queue()
    reader = threading.Thread(
        target=_read_process_output,
        args=(process.stdout, chunks),
        daemon=True,
    )
    reader.start()
    started = time.monotonic()
    last_output = started
    captured: list[str] = []
    reader_finished = False

    while process.poll() is None or not reader_finished:
        try:
            chunk = chunks.get(timeout=1)
        except queue.Empty:
            now = time.monotonic()
            if now - last_output > AI_MEMORY_COMMAND_IDLE_TIMEOUT_SECONDS:
                _terminate_streaming_process(process, reader)
                raise AiMemoryProvisionError(
                    f"{' '.join(arguments)} não produziu saída por "
                    f"{AI_MEMORY_COMMAND_IDLE_TIMEOUT_SECONDS} s."
                )
            if now - started > timeout:
                _terminate_streaming_process(process, reader)
                raise AiMemoryProvisionError(
                    f"{' '.join(arguments)} excedeu o limite total de {timeout:g} s."
                )
            continue
        if chunk is None:
            reader_finished = True
            continue
        captured.append(chunk)
        now = time.monotonic()
        if now - started > timeout:
            _terminate_streaming_process(process, reader)
            raise AiMemoryProvisionError(
                f"{' '.join(arguments)} excedeu o limite total de {timeout:g} s."
            )
        last_output = now
        _write(output, chunk.rstrip("\r\n"))

    reader.join()
    process.stdout.close()
    returncode = process.wait()
    text = "".join(captured)
    return CommandResult(
        args=arguments,
        returncode=returncode,
        stdout=text,
        stderr="",
    )


def _terminate_streaming_process(
    process: subprocess.Popen[str],
    reader: threading.Thread,
) -> None:
    if process.poll() is None:
        process.kill()
    process.wait()
    reader.join()
    if process.stdout is not None:
        process.stdout.close()


def _read_process_output(stream, chunks: queue.Queue[str | None]) -> None:
    buffer: list[str] = []
    while character := stream.read(1):
        buffer.append(character)
        if character in "\r\n" or len(buffer) >= 4096:
            chunks.put("".join(buffer))
            buffer.clear()
    if buffer:
        chunks.put("".join(buffer))
    chunks.put(None)
