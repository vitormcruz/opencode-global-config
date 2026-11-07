"""Testes unitários do provisionamento user-space do ai-memory."""

from __future__ import annotations

from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import re
import stat
from urllib.error import HTTPError

import pytest

from platform_requirements import requires_posix
from opencode_config.bootstrap import ai_memory
from opencode_config.bootstrap.installers import InstallContext
from opencode_config.harnesses import HarnessDefinition
from opencode_config.lib import ai_memory as shared_ai_memory
from opencode_config.lib.environment import EnvironmentKind
from opencode_config.lib.process import CommandResult
from opencode_config.lib.paths import UserSpacePaths


def make_context(home: Path) -> InstallContext:
    return InstallContext(
        environment=EnvironmentKind.LINUX,
        paths=UserSpacePaths(
            home=home,
            config_dir=home / ".config",
            data_dir=home / ".local" / "share",
            bin_dir=home / ".local" / "bin",
            pipx_bin=home / ".local" / "bin",
            npm_bin=home / ".local" / "bin",
        ),
        current_environment={"PATH": "/usr/bin"},
    )


WINDOWS_TOOLS = {
    "powershell.exe": "C:/Windows/System32/WindowsPowerShell/v1.0/powershell.exe",
    "docker": "C:/Program Files/Docker/docker.exe",
}


class FakeAiMemoryRunner:
    def __init__(self, home: Path) -> None:
        self.home = home
        self.commands: list[tuple[str, ...]] = []
        self.image_available = False
        self.network_available = False
        self.network_container_names: list[str] = []
        self.publish_network_available = False
        self.publish_network_internal = "false"
        self.publish_network_container_names: list[str] = []
        self.network_inspect_stdout: str | None = None
        self.publish_network_inspect_stdout: str | None = None
        self.container_available = False
        self.container_running = False
        self.container_host_policy = False
        self.container_port_bindings: dict[str, object] = {
            "49374/tcp": [
                {
                    "HostIp": "127.0.0.1",
                    "HostPort": "49374",
                }
            ]
        }
        self.container_user: str | None = None
        self.container_cap_drop: list[str] | None = None
        self.container_security_opt: list[str] | None = None
        self.container_readonly_rootfs: bool | None = None
        self.container_labels: dict[str, str] | None = None
        self.proxy_image_available = False
        self.proxy_available = False
        self.proxy_running = False
        self.proxy_image = ai_memory.AI_MEMORY_PROXY_IMAGE
        self.proxy_network_mode = ai_memory.AI_MEMORY_PUBLISH_NETWORK
        self.proxy_port_bindings: dict[str, object] = {
            "49374/tcp": [
                {
                    "HostIp": "127.0.0.1",
                    "HostPort": "49374",
                }
            ]
        }
        self.proxy_user: str | None = None
        self.proxy_cap_drop: list[str] | None = None
        self.proxy_security_opt: list[str] | None = None
        self.proxy_readonly_rootfs: bool | None = None
        self.proxy_labels: dict[str, str] | None = None
        self.proxy_entrypoint: list[str] | None = None
        self.proxy_cmd: list[str] | None = None
        self.proxy_mounts: list[object] = []
        self.proxy_privileged = False
        self.proxy_internal_connected = False
        self.proxy_effective_ports: dict[str, object] | None = None
        self.health_statuses = ["healthy"]
        self.health_status: str | None = None
        self.container_starts = True
        self.container_image = ai_memory.AI_MEMORY_IMAGE
        self.published_loopback = False
        self.plugin_content = "generated plugin"
        self.pull_count = 0
        self.hook_environments: list[dict[str, str]] = []
        # SecurityOptions rootful por padrão; testes do modo rootless
        # substituem o valor.
        self.security_options_json = (
            '["name=apparmor", "name=cgroupns", "name=seccomp,profile=builtin"]'
        )

    def __call__(
        self,
        command: list[str],
        *,
        env: dict[str, str],
        timeout: float,
    ) -> CommandResult:
        del timeout
        arguments = tuple(command)
        self.commands.append(arguments)
        docker_arguments = arguments[1:]

        if docker_arguments[:1] == ("info",):
            if len(docker_arguments) > 2 and docker_arguments[1] == "--format":
                return self._result(arguments, 0, self.security_options_json)
            return self._result(arguments, 0)
        if docker_arguments[:2] == ("image", "inspect"):
            reference = docker_arguments[2] if len(docker_arguments) > 2 else ""
            available = (
                self.proxy_image_available if "socat" in reference else self.image_available
            )
            return self._result(arguments, 0 if available else 1)
        if docker_arguments[:2] == ("network", "inspect"):
            is_publish = (
                len(docker_arguments) > 4
                and docker_arguments[4] == "ai-memory-publish"
            )
            override = (
                self.publish_network_inspect_stdout
                if is_publish
                else self.network_inspect_stdout
            )
            combined_format = (
                len(docker_arguments) > 3
                and docker_arguments[3] == "{{.Internal}}|{{json .Containers}}"
            )
            if override is not None and combined_format:
                return self._result(arguments, 0, override)
            if is_publish:
                available = self.publish_network_available
                internal_flag = self.publish_network_internal
                container_names = self.publish_network_container_names
            else:
                available = self.network_available
                internal_flag = "true"
                container_names = self.network_container_names
            network_containers = {
                str(index): {"Name": name}
                for index, name in enumerate(container_names)
            }
            inspect = (
                f"{internal_flag}|{json.dumps(network_containers)}"
                if combined_format
                else internal_flag
            )
            return self._result(arguments, 0 if available else 1, inspect)
        if docker_arguments[:2] == ("network", "create"):
            if "ai-memory-publish" in docker_arguments:
                self.publish_network_available = True
            else:
                self.network_available = True
            return self._result(arguments, 0)
        if docker_arguments[:1] == ("pull",):
            reference = docker_arguments[1] if len(docker_arguments) > 1 else ""
            if "socat" in reference:
                self.proxy_image_available = True
            else:
                self.image_available = True
            self.pull_count += 1
            return self._result(arguments, 0)
        if docker_arguments[:2] == ("network", "connect"):
            if len(docker_arguments) > 3 and docker_arguments[3] == "ai-memory-proxy":
                self.proxy_internal_connected = True
                if "ai-memory-proxy" not in self.network_container_names:
                    self.network_container_names.append("ai-memory-proxy")
            return self._result(arguments, 0)
        if docker_arguments[:3] == (
            "inspect",
            "--format",
            "{{json .State}}",
        ):
            if self.health_statuses:
                self.health_status = self.health_statuses.pop(0)
            return self._result(
                arguments,
                0,
                json.dumps(
                    {
                        "Running": self.container_running,
                        "Health": {"Status": self.health_status},
                    }
                ),
            )
        if docker_arguments[:1] == ("inspect",):
            if (
                len(docker_arguments) > 3
                and docker_arguments[3] == ai_memory.AI_MEMORY_PROXY_NAME
            ):
                return self._inspect_proxy_container(arguments)
            return self._inspect_container(arguments)
        if docker_arguments[:1] == ("run",):
            if _run_flag_value(docker_arguments, "--name") == "ai-memory-proxy":
                return self._run_proxy_container(docker_arguments, arguments)
            self.container_available = True
            self.container_running = self.container_starts
            self.container_host_policy = True
            if "--publish" not in docker_arguments:
                self.container_port_bindings = {}
            user_flag = _run_flag_value(docker_arguments, "--user")
            if user_flag is not None:
                self.container_user = user_flag
            cap_drop_flag = _run_flag_value(docker_arguments, "--cap-drop")
            if cap_drop_flag is not None:
                self.container_cap_drop = [cap_drop_flag]
            security_opt_flag = _run_flag_value(docker_arguments, "--security-opt")
            if security_opt_flag is not None:
                self.container_security_opt = [security_opt_flag]
            if "--read-only" in docker_arguments:
                self.container_readonly_rootfs = True
            run_labels = _run_labels(docker_arguments)
            if run_labels:
                self.container_labels = run_labels
            if "ai-memory" not in self.network_container_names:
                self.network_container_names.append("ai-memory")
            return self._result(arguments, 0)
        if docker_arguments[:1] == ("start",):
            self.container_running = True
            return self._result(arguments, 0)
        if docker_arguments[:1] == ("stop",):
            target = docker_arguments[1] if len(docker_arguments) > 1 else ""
            if target == ai_memory.AI_MEMORY_PROXY_NAME:
                self.proxy_running = False
            else:
                self.container_running = False
            return self._result(arguments, 0)
        if docker_arguments[:1] == ("rm",):
            target = docker_arguments[1] if len(docker_arguments) > 1 else ""
            if target == ai_memory.AI_MEMORY_PROXY_NAME:
                self.proxy_available = False
                self.proxy_running = False
            else:
                self.container_available = False
                self.network_container_names = [
                    name
                    for name in self.network_container_names
                    if name != "ai-memory"
                ]
            return self._result(arguments, 0)
        if "install-hooks" in arguments:
            self.hook_environments.append(env)
            plugin = self.home / ".config" / "opencode" / "plugins" / "ai-memory.ts"
            plugin.parent.mkdir(parents=True, exist_ok=True)
            plugin.write_text(self.plugin_content, encoding="utf-8")
            return self._result(arguments, 0)
        return self._result(arguments, 0)

    @staticmethod
    def _result(
        arguments: tuple[str, ...],
        returncode: int,
        stdout: str = "",
    ) -> CommandResult:
        return CommandResult(
            args=arguments,
            returncode=returncode,
            stdout=stdout,
            stderr="",
        )

    def _run_proxy_container(
        self,
        docker_arguments: tuple[str, ...],
        arguments: tuple[str, ...],
    ) -> CommandResult:
        self.proxy_available = True
        self.proxy_running = self.container_starts
        publish = _run_flag_value(docker_arguments, "--publish")
        if publish is not None:
            host_ip, host_port, _container_port = publish.split(":")
            self.proxy_port_bindings = {
                "49374/tcp": [{"HostIp": host_ip, "HostPort": host_port}]
            }
        else:
            self.proxy_port_bindings = {}
        network_flag = _run_flag_value(docker_arguments, "--network")
        if network_flag is not None:
            self.proxy_network_mode = network_flag
        user_flag = _run_flag_value(docker_arguments, "--user")
        self.proxy_user = user_flag
        cap_drop_flag = _run_flag_value(docker_arguments, "--cap-drop")
        if cap_drop_flag is not None:
            self.proxy_cap_drop = [cap_drop_flag]
        security_opt_flag = _run_flag_value(docker_arguments, "--security-opt")
        if security_opt_flag is not None:
            self.proxy_security_opt = [security_opt_flag]
        self.proxy_readonly_rootfs = "--read-only" in docker_arguments
        self.proxy_privileged = "--privileged" in docker_arguments
        run_labels = _run_labels(docker_arguments)
        if run_labels:
            self.proxy_labels = run_labels
        if ai_memory.AI_MEMORY_PROXY_IMAGE in docker_arguments:
            image_index = docker_arguments.index(ai_memory.AI_MEMORY_PROXY_IMAGE)
            self.proxy_cmd = list(docker_arguments[image_index + 1 :])
        self.proxy_entrypoint = ["socat"]
        self.proxy_mounts = []
        return self._result(arguments, 0)

    def _inspect_proxy_container(
        self,
        arguments: tuple[str, ...],
    ) -> CommandResult:
        if not self.proxy_available:
            return self._result(arguments, 1, "container not found")
        networks = {
            ai_memory.AI_MEMORY_PUBLISH_NETWORK: {"IPAddress": "172.20.0.2"}
        }
        if self.proxy_internal_connected:
            networks[ai_memory.AI_MEMORY_NETWORK] = {"IPAddress": "172.30.0.3"}
        configuration: dict[str, object] = {
            "Image": self.proxy_image,
            "Labels": self.proxy_labels if self.proxy_labels is not None else {},
        }
        if self.proxy_user is not None:
            configuration["User"] = self.proxy_user
        if self.proxy_entrypoint is not None:
            configuration["Entrypoint"] = self.proxy_entrypoint
        if self.proxy_cmd is not None:
            configuration["Cmd"] = self.proxy_cmd
        host_config: dict[str, object] = {
            "NetworkMode": self.proxy_network_mode,
            "PortBindings": self.proxy_port_bindings,
            "Privileged": self.proxy_privileged,
        }
        if self.proxy_cap_drop is not None:
            host_config["CapDrop"] = self.proxy_cap_drop
        if self.proxy_security_opt is not None:
            host_config["SecurityOpt"] = self.proxy_security_opt
        if self.proxy_readonly_rootfs is not None:
            host_config["ReadonlyRootfs"] = self.proxy_readonly_rootfs
        proxy_ports = (
            self.proxy_port_bindings.get("49374/tcp")
            if isinstance(self.proxy_port_bindings, dict)
            else None
        )
        if self.proxy_effective_ports is not None:
            proxy_ports_value = self.proxy_effective_ports
        else:
            proxy_ports_value = {"49374/tcp": proxy_ports}
        inspected = {
            "Config": configuration,
            "State": {"Running": self.proxy_running},
            "HostConfig": host_config,
            "Mounts": self.proxy_mounts,
            "NetworkSettings": {
                "Networks": networks,
                "Ports": proxy_ports_value,
            },
        }
        return self._result(arguments, 0, json.dumps(inspected))

    def _inspect_container(self, arguments: tuple[str, ...]) -> CommandResult:
        if not self.container_available:
            return self._result(arguments, 1, "container not found")
        source = str(self.home / ".local" / "share" / "ai-memory")
        if self.container_labels is not None:
            labels = self.container_labels
        elif self.container_host_policy:
            labels = {"opencode-config.ai-memory-host-policy": "bridge-ip"}
        else:
            labels = {}
        configuration: dict[str, object] = {
            "Image": self.container_image,
            "Labels": labels,
            "Healthcheck": {
                "Interval": 30_000_000_000,
                "Timeout": 5_000_000_000,
                "StartPeriod": 5_000_000_000,
                "Retries": 3,
            },
        }
        if self.container_user is not None:
            configuration["User"] = self.container_user
        host_config: dict[str, object] = {
            "NetworkMode": ai_memory.AI_MEMORY_NETWORK,
            "PortBindings": self.container_port_bindings,
        }
        if self.container_cap_drop is not None:
            host_config["CapDrop"] = self.container_cap_drop
        if self.container_security_opt is not None:
            host_config["SecurityOpt"] = self.container_security_opt
        if self.container_readonly_rootfs is not None:
            host_config["ReadonlyRootfs"] = self.container_readonly_rootfs
        inspected = {
            "Config": configuration,
            "State": {
                "Running": self.container_running,
                "Health": {
                    "Status": self.health_statuses[0]
                    if self.health_statuses
                    else self.health_status or "healthy"
                },
            },
            "HostConfig": host_config,
            "Mounts": [
                {
                    "Type": "bind",
                    "Source": source,
                    "Destination": "/data",
                }
            ],
            "NetworkSettings": {
                "Ports": {
                    "49374/tcp": (
                        [{"HostIp": "127.0.0.1", "HostPort": "49374"}]
                        if self.published_loopback
                        else None
                    )
                },
                "Networks": {ai_memory.AI_MEMORY_NETWORK: {"IPAddress": "172.30.0.2"}},
            },
        }
        return self._result(arguments, 0, json.dumps(inspected))


def _run_flag_value(arguments: tuple[str, ...], flag: str) -> str | None:
    if flag not in arguments:
        return None
    index = arguments.index(flag)
    if index + 1 >= len(arguments):
        return None
    return arguments[index + 1]


def _run_labels(arguments: tuple[str, ...]) -> dict[str, str]:
    labels: dict[str, str] = {}
    for index, argument in enumerate(arguments):
        if argument != "--label" or index + 1 >= len(arguments):
            continue
        key, separator, value = arguments[index + 1].partition("=")
        if separator:
            labels[key] = value
    return labels


@pytest.fixture(autouse=True)
def prevent_real_docker_processes(monkeypatch: pytest.MonkeyPatch) -> None:
    def reject_process(*_args: object, **_kwargs: object) -> None:
        pytest.fail(
            "Teste unitário não pode executar Docker real; injete um runner fake."
        )

    def reject_mcp_get(request, *, timeout: float):
        del timeout
        if request.full_url.endswith("/mcp"):
            raise HTTPError(
                request.full_url,
                405,
                "Method Not Allowed",
                None,
                None,
            )
        pytest.fail("Teste unitário não pode executar requisições HTTP reais.")

    monkeypatch.setattr(ai_memory.subprocess, "Popen", reject_process)
    monkeypatch.setattr(
        ai_memory.urllib.request,
        "urlopen",
        reject_mcp_get,
    )


@pytest.mark.unit
def test_ai_memory_upstream_release_pins_match_reviewed_artifacts() -> None:
    assert ai_memory.AI_MEMORY_WRAPPER_VERSION == "v2.4.1"
    assert ai_memory.AI_MEMORY_WRAPPER_URL == (
        "https://github.com/akitaonrails/ai-memory/releases/download/"
        "v2.4.1/ai-memory-wrapper"
    )
    assert ai_memory.AI_MEMORY_WRAPPER_SHA256 == (
        "49c965a0319dbe9c525d552a9a4c8b3464e5dd278e36d5dc7a03edee8b5502e6"
    )
    assert ai_memory.AI_MEMORY_IMAGE_TAG == "akitaonrails/ai-memory:latest"
    assert ai_memory.AI_MEMORY_IMAGE_MANIFEST_SHA256 == (
        "a626d115e0350afe934954c02c9064d30b708c58316763a9c6674ef5d0c8e3d9"
    )
    assert ai_memory.AI_MEMORY_IMAGE_LINUX_AMD64_SHA256 == (
        "5ce8700b2d0a5243370a544c805f86c32d19aaca2251ecae32d66c09d221ef6e"
    )
    assert ai_memory.AI_MEMORY_IMAGE == (
        "akitaonrails/ai-memory:latest@sha256:"
        "5ce8700b2d0a5243370a544c805f86c32d19aaca2251ecae32d66c09d221ef6e"
    )


@pytest.mark.unit
def test_ai_memory_proxy_release_pins_match_reviewed_artifacts() -> None:
    assert ai_memory.AI_MEMORY_PROXY_IMAGE_TAG == "alpine/socat:latest"
    assert ai_memory.AI_MEMORY_PROXY_IMAGE_MANIFEST_SHA256 == (
        "466c8a0383e16463fabdb7df01008292fb78d07da60224a46cb5d3142ce122ed"
    )
    assert ai_memory.AI_MEMORY_PROXY_IMAGE_LINUX_AMD64_SHA256 == (
        "f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba"
    )
    assert ai_memory.AI_MEMORY_PROXY_IMAGE == (
        "alpine/socat:latest@sha256:"
        "f99efbac7d08cb97dc98c5b336fac195c58da9b2804eeec2d4a841365411eeba"
    )


@pytest.mark.unit
def test_ai_memory_without_docker_warns_and_cleans_active_hooks(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    data_directory = context.paths.data_dir / "ai-memory"
    marker = data_directory / shared_ai_memory.AI_MEMORY_READY_MARKER
    marker.parent.mkdir(parents=True)
    marker.write_text("ready", encoding="utf-8")
    plugin = tmp_path / "home" / ".config" / "opencode" / "plugins" / "ai-memory.ts"
    plugin.parent.mkdir(parents=True)
    plugin.write_text("generated hook", encoding="utf-8")
    legacy_jsonc = context.paths.home / ".config" / "opencode" / "opencode.jsonc"
    legacy_jsonc.parent.mkdir(parents=True, exist_ok=True)
    legacy_jsonc.write_text('{"mcp":{"ai-memory":{}}}', encoding="utf-8")
    active_config = context.paths.home / ".config" / "opencode" / "opencode.json"
    active_config.write_text(
        json.dumps(
            {
                "mcp": {
                    "ai-memory": {"type": "remote", "url": ai_memory.AI_MEMORY_MCP_URL},
                    "user-server": {"type": "remote", "url": "http://localhost"},
                }
            }
        ),
        encoding="utf-8",
    )
    copilot_config = context.paths.home / ".copilot" / "mcp-config.json"
    copilot_config.parent.mkdir(parents=True)
    copilot_config.write_text(
        json.dumps(
            {
                "mcpServers": {
                    "ai-memory": {
                        "type": "http",
                        "url": ai_memory.AI_MEMORY_MCP_URL,
                    },
                    "user-server": {"type": "http", "url": "http://localhost"},
                }
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(ai_memory.shutil, "which", lambda *_args, **_kwargs: None)
    output = StringIO()
    downloads: list[str] = []

    result = ai_memory.provision_ai_memory(
        context,
        fetcher=lambda url, _destination: downloads.append(url),
        output=output,
    )

    assert not result.provisioned
    assert not marker.exists()
    assert not plugin.exists()
    assert not legacy_jsonc.exists()
    disabled_config = json.loads(active_config.read_text(encoding="utf-8"))
    assert "ai-memory" not in disabled_config["mcp"]
    assert "user-server" in disabled_config["mcp"]
    backups = list(
        (context.paths.home / ".config" / "opencode-backup").rglob("opencode.jsonc")
    )
    assert backups
    assert json.loads(copilot_config.read_text(encoding="utf-8"))["mcpServers"] == {
        "user-server": {"type": "http", "url": "http://localhost"}
    }
    assert downloads == []
    assert "Docker" in output.getvalue()
    assert "rootless" in output.getvalue()
    assert "não use sudo" in output.getvalue()
    assert "ai-memory" in output.getvalue()


@pytest.mark.unit
def test_docker_guidance_for_windows_points_to_path_and_wsl_without_desktop() -> None:
    message = ai_memory._docker_installation_guidance(EnvironmentKind.WINDOWS)

    assert "PATH" in message
    assert "WSL" in message
    assert "não use sudo" in message
    assert "Docker Desktop" not in message
    assert "por enquanto" not in message
    assert "a partir do Windows" not in message


@pytest.mark.unit
def test_docker_guidance_for_wsl_asks_for_rootless_engine_without_desktop() -> None:
    message = ai_memory._docker_installation_guidance(EnvironmentKind.WSL)

    assert "WSL" in message
    assert "rootless" in message
    assert "não use sudo" in message
    assert "Docker Desktop" not in message


@pytest.mark.unit
def test_docker_guidance_for_linux_never_suggests_docker_desktop() -> None:
    """Caracterização: protege o Linux contra regressão para Docker Desktop."""
    message = ai_memory._docker_installation_guidance(EnvironmentKind.LINUX)

    assert "rootless" in message
    assert "não use sudo" in message
    assert "Docker Desktop" not in message


@pytest.mark.unit
@requires_posix
def test_ai_memory_provision_downloads_verified_wrapper_and_restricts_container(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    downloaded: list[str] = []

    def fetcher(url: str, destination: Path) -> None:
        downloaded.append(url)
        destination.write_bytes(wrapper_bytes)

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    assert downloaded == [ai_memory.AI_MEMORY_WRAPPER_URL]
    assert downloaded[0].startswith("https://github.com/akitaonrails/")
    assert (context.paths.bin_dir / "ai-memory").read_bytes() == wrapper_bytes
    assert (context.paths.data_dir / "ai-memory").is_dir()
    assert stat.S_IMODE((context.paths.data_dir / "ai-memory").stat().st_mode) == 0o700
    assert (
        context.paths.data_dir / "ai-memory" / shared_ai_memory.AI_MEMORY_READY_MARKER
    ).is_file()
    docker_run = next(command for command in runner.commands if command[1] == "run")
    assert "127.0.0.1:49374:49374" in docker_run
    assert ai_memory.AI_MEMORY_NETWORK in docker_run
    assert "--entrypoint" in docker_run
    assert "/bin/sh" in docker_run
    assert any("AI_MEMORY_ALLOWED_HOSTS" in argument for argument in docker_run)
    assert any("hostname -i" in argument for argument in docker_run)
    assert "opencode-config.ai-memory-host-policy=bridge-ip" in docker_run
    assert "--privileged" not in docker_run
    assert not any("insecure" in argument.lower() for argument in docker_run)
    assert any(
        command[1:3] == ("network", "create") and "--internal" in command
        for command in runner.commands
    )


@pytest.mark.unit
def test_ai_memory_waits_for_container_health_before_endpoint_probe(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.health_statuses = ["starting", "healthy"]
    wrapper_bytes = b"verified wrapper bytes"
    observed_health_statuses: list[str | None] = []
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    monkeypatch.setattr(ai_memory.time, "sleep", lambda _seconds: None)

    def endpoint_is_reachable(_url: str) -> bool:
        observed_health_statuses.append(runner.health_status)
        return runner.health_status == "healthy"

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        endpoint_is_reachable=endpoint_is_reachable,
        output=StringIO(),
    )

    assert result.provisioned
    assert observed_health_statuses == ["healthy"]


@pytest.mark.unit
@requires_posix
def test_ai_memory_uses_internal_bridge_url_when_docker_does_not_publish_loopback(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    expected_url = "http://172.30.0.2:49374/mcp"
    observed_urls: list[str] = []
    wrapper_bytes = b"verified wrapper"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        endpoint_is_reachable=lambda url: observed_urls.append(url) or True,
        output=StringIO(),
    )

    assert result.provisioned
    assert result.mcp_url == expected_url
    assert observed_urls == [expected_url]
    assert runner.hook_environments[0]["AI_MEMORY_SERVER_URL"] == (
        "http://172.30.0.2:49374"
    )
    marker = shared_ai_memory.ai_memory_ready_marker(context.paths)
    assert json.loads(marker.read_text(encoding="utf-8"))["complete"] is True
    url_marker = shared_ai_memory._mcp_url_marker(context.paths)
    assert url_marker.read_text(encoding="utf-8").strip() == expected_url
    assert stat.S_IMODE(url_marker.parent.stat().st_mode) == 0o700
    assert not (
        context.paths.data_dir / "ai-memory" / shared_ai_memory.AI_MEMORY_URL_MARKER
    ).exists()
    assert shared_ai_memory.ai_memory_mcp_url(context.paths.home) == expected_url


@pytest.mark.unit
def test_ai_memory_endpoint_probe_rejects_disallowed_host_response(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def reject_host(request, *, timeout: float):
        assert request.method == "GET"
        assert request.full_url == "http://172.30.0.2:49374/mcp"
        assert timeout > 0
        raise HTTPError(
            "http://172.30.0.2:49374/mcp",
            403,
            "forbidden host",
            None,
            None,
        )

    monkeypatch.setattr(ai_memory.urllib.request, "urlopen", reject_host)

    assert not ai_memory._endpoint_is_reachable("http://172.30.0.2:49374/mcp")


@pytest.mark.unit
def test_ai_memory_endpoint_probe_accepts_method_not_allowed_from_mcp_get(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def reject_method(_request, *, timeout: float):
        assert timeout > 0
        raise HTTPError(
            "http://172.30.0.2:49374/mcp",
            405,
            "Method Not Allowed",
            None,
            None,
        )

    monkeypatch.setattr(ai_memory.urllib.request, "urlopen", reject_method)

    assert ai_memory._endpoint_is_reachable("http://172.30.0.2:49374/mcp")


@pytest.mark.unit
def test_ai_memory_does_not_adopt_existing_container_without_bridge_host_policy(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    data_directory = context.paths.data_dir / "ai-memory"
    data_directory.mkdir(parents=True)
    user_data = data_directory / "memory.sqlite"
    user_data.write_bytes(b"pilot data")
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert runner.container_running
    assert user_data.read_bytes() == b"pilot data"
    assert not any("install-hooks" in command for command in runner.commands)
    assert "preserve o volume" in result.message.lower()


@pytest.mark.unit
def test_ai_memory_does_not_enable_mcp_when_internal_endpoint_is_unreachable(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    wrapper_bytes = b"verified wrapper"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        endpoint_is_reachable=lambda _url: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not shared_ai_memory.ai_memory_ready_marker(context.paths).exists()
    assert "não está acessível pelo host" in result.message


@pytest.mark.unit
def test_ai_memory_falls_back_to_bridge_when_reported_loopback_is_unreachable(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.published_loopback = True
    bridge_url = "http://172.30.0.2:49374/mcp"
    probed_urls: list[str] = []
    wrapper_bytes = b"verified wrapper"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        endpoint_is_reachable=lambda url: probed_urls.append(url) or url == bridge_url,
        output=StringIO(),
    )

    assert result.provisioned
    assert result.mcp_url == bridge_url
    assert probed_urls == [ai_memory.AI_MEMORY_MCP_URL, bridge_url]


@pytest.mark.unit
def test_ai_memory_windows_verifies_both_user_space_wrapper_assets(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    home = tmp_path / "home"
    bin_directory = home / "AppData" / "Local" / "opencode-config" / "bin"
    context = InstallContext(
        environment=EnvironmentKind.WINDOWS,
        paths=UserSpacePaths(
            home=home,
            config_dir=home / "AppData" / "Roaming",
            data_dir=home / "AppData" / "Local",
            bin_dir=bin_directory,
            pipx_bin=home / ".local" / "bin",
            npm_bin=home / "AppData" / "Roaming" / "npm",
        ),
        current_environment={"PATH": "C:/Windows/System32"},
    )
    runner = FakeAiMemoryRunner(home)
    asset_contents = {
        "ai-memory-wrapper.cmd": b"verified command wrapper",
        "ai-memory-wrapper.ps1": b"verified PowerShell wrapper",
    }
    expected_assets = tuple(
        (name, sha256(asset_contents[name]).hexdigest())
        for name, _expected in ai_memory.AI_MEMORY_WINDOWS_WRAPPERS
    )
    monkeypatch.setattr(ai_memory, "AI_MEMORY_WINDOWS_WRAPPERS", expected_assets)
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda name, **_kwargs: WINDOWS_TOOLS.get(name),
    )
    downloads: list[str] = []

    def fetcher(url: str, destination: Path) -> None:
        asset_name = url.rsplit("/", maxsplit=1)[-1]
        downloads.append(url)
        destination.write_bytes(asset_contents[asset_name])

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    assert len(downloads) == 2
    assert all(url.startswith("https://github.com/akitaonrails/") for url in downloads)
    for asset_name, contents in asset_contents.items():
        assert (bin_directory / asset_name).read_bytes() == contents
    expected_state_marker = (
        home / ".local" / "state" / "ai-memory" / shared_ai_memory.AI_MEMORY_URL_MARKER
    )
    assert shared_ai_memory._mcp_url_marker(context.paths) == expected_state_marker
    assert shared_ai_memory.ai_memory_mcp_url(home) == result.mcp_url
    assert any(
        "powershell.exe" in argument
        for command in runner.commands
        for argument in command
    )


@pytest.mark.unit
def test_ai_memory_second_run_does_not_download_or_pull_again(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    downloads: list[str] = []

    def fetcher(url: str, destination: Path) -> None:
        downloads.append(url)
        destination.write_bytes(wrapper_bytes)

    first = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    command_count = len(runner.commands)
    second = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert first.provisioned and second.provisioned
    assert downloads == [ai_memory.AI_MEMORY_WRAPPER_URL]
    assert runner.pull_count == 1
    assert len(runner.commands) == command_count + 6
    assert sum("install-hooks" in command for command in runner.commands) == 2


@pytest.mark.unit
def test_ai_memory_detects_rootless_mode_from_security_options(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = (
        '["name=rootless", "name=seccomp,profile=builtin"]'
    )

    rootless = ai_memory._require_docker_daemon(
        "/usr/bin/docker",
        context,
        runner,
        StringIO(),
    )

    assert rootless is True
    assert [command[1:] for command in runner.commands] == [
        ("info", "--format", "{{json .SecurityOptions}}")
    ]


@pytest.mark.unit
def test_ai_memory_treats_rootful_security_options_as_root_mode(
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)

    rootless = ai_memory._require_docker_daemon(
        "/usr/bin/docker",
        context,
        runner,
        StringIO(),
    )

    assert rootless is False
    assert [command[1:] for command in runner.commands] == [
        ("info", "--format", "{{json .SecurityOptions}}")
    ]


@pytest.mark.unit
@pytest.mark.parametrize(
    "security_options_json",
    ["", "null", "not-json", "42", "{}", "[]"],
)
def test_ai_memory_aborts_when_security_options_are_invalid(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    security_options_json: str,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = security_options_json
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert "SecurityOptions" in result.message
    assert not any(
        command[1:2] == ("pull",) or command[1:2] == ("run",)
        for command in runner.commands
    )
    assert not any(
        command[1:3] == ("network", "create") for command in runner.commands
    )


@pytest.mark.unit
def test_ai_memory_rootless_second_run_does_not_download_or_pull_again(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = (
        '["name=rootless", "name=seccomp,profile=builtin"]'
    )
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    downloads: list[str] = []

    def fetcher(url: str, destination: Path) -> None:
        downloads.append(url)
        destination.write_bytes(wrapper_bytes)

    first = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    command_count = len(runner.commands)
    second = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    second_run_commands = runner.commands[command_count:]

    assert first.provisioned and second.provisioned
    assert downloads == [ai_memory.AI_MEMORY_WRAPPER_URL]
    # Task 5: a primeira execução também puxa a imagem pinada do proxy.
    assert runner.pull_count == 2
    assert any(
        command[1:] == ("info", "--format", "{{json .SecurityOptions}}")
        for command in second_run_commands
    )
    assert not any(command[1:2] == ("pull",) for command in second_run_commands)
    assert not any(command[1:2] == ("run",) for command in second_run_commands)
    assert not any(
        command[1:3] == ("network", "create") for command in second_run_commands
    )


_ROOTLESS_SECURITY_OPTIONS_JSON = (
    '["name=rootless", "name=seccomp,profile=builtin"]'
)


@pytest.mark.unit
def test_ai_memory_rootless_creates_publish_network_with_marker(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    marker = (
        context.paths.data_dir
        / "ai-memory"
        / ai_memory.AI_MEMORY_PUBLISH_NETWORK_MARKER
    )

    def fetcher(_url: str, destination: Path) -> None:
        destination.write_bytes(wrapper_bytes)

    first = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    command_count = len(runner.commands)
    second = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    creates_after_first = [
        command
        for command in runner.commands[command_count:]
        if command[1:3] == ("network", "create")
    ]

    assert first.provisioned and second.provisioned
    create_commands = [
        command
        for command in runner.commands
        if command[1:3] == ("network", "create")
        and ai_memory.AI_MEMORY_PUBLISH_NETWORK in command
    ]
    assert len(create_commands) == 1
    assert "--internal" not in create_commands[0]
    assert marker.is_file()
    assert creates_after_first == []


@pytest.mark.unit
def test_ai_memory_publish_network_marker_requires_bootstrap_creation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    runner.publish_network_available = True
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    marker = (
        context.paths.data_dir
        / "ai-memory"
        / ai_memory.AI_MEMORY_PUBLISH_NETWORK_MARKER
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    assert not marker.is_file()


@pytest.mark.unit
def test_ai_memory_refuses_publish_network_with_internal_isolation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    runner.publish_network_available = True
    runner.publish_network_internal = "true"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert ai_memory.AI_MEMORY_PUBLISH_NETWORK in result.message
    assert "reexecute" in result.message.lower()
    assert not runner.container_available


@pytest.mark.unit
def test_ai_memory_refuses_publish_network_shared_with_another_container(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    runner.publish_network_available = True
    runner.publish_network_container_names = ["other-service"]
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert ai_memory.AI_MEMORY_PUBLISH_NETWORK in result.message
    assert "outro container" in result.message
    assert not runner.container_available


@pytest.mark.unit
def test_ai_memory_invalid_network_inspection_names_the_network(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    runner.image_available = True
    runner.publish_network_inspect_stdout = "publish-inspection-not-parseable"
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    def fetcher(_url: str, destination: Path) -> None:
        destination.write_bytes(wrapper_bytes)

    publish_failure = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    runner.publish_network_inspect_stdout = None
    runner.network_available = True
    runner.publish_network_available = True
    runner.network_inspect_stdout = "internal-inspection-not-parseable"
    internal_failure = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not publish_failure.provisioned
    assert ai_memory.AI_MEMORY_PUBLISH_NETWORK in publish_failure.message
    assert not internal_failure.provisioned
    assert ai_memory.AI_MEMORY_NETWORK in internal_failure.message


@pytest.mark.unit
def test_ai_memory_accepts_proxy_container_on_internal_network(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    runner.container_host_policy = True
    runner.network_container_names = ["ai-memory", "ai-memory-proxy"]
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        output=StringIO(),
    )

    assert result.provisioned
    assert not any(
        "compartilhada" in command_text
        for command_text in (" ".join(command) for command in runner.commands)
    )


def _configure_rootless_compliant_container(runner: FakeAiMemoryRunner) -> None:
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    runner.container_port_bindings = {}
    runner.container_user = "0"
    runner.container_labels = {
        "opencode-config.ai-memory": "managed",
        "opencode-config.ai-memory-host-policy": "sidecar",
    }
    runner.container_cap_drop = ["ALL"]
    runner.container_security_opt = ["no-new-privileges"]
    runner.container_readonly_rootfs = True


@pytest.mark.unit
def test_ai_memory_rootless_run_uses_user_zero_sidecar_label_and_hardening(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    ai_memory_runs = [
        command
        for command in runner.commands
        if command[1:2] == ("run",)
        and _run_flag_value(command, "--name") == ai_memory.AI_MEMORY_DATA_NAME
    ]
    assert len(ai_memory_runs) == 1
    docker_run = ai_memory_runs[0]
    assert "--publish" not in docker_run
    assert "--user" in docker_run
    assert docker_run[docker_run.index("--user") + 1] == "0"
    assert "--cap-drop" in docker_run
    assert docker_run[docker_run.index("--cap-drop") + 1] == "ALL"
    assert "--security-opt" in docker_run
    assert (
        docker_run[docker_run.index("--security-opt") + 1] == "no-new-privileges"
    )
    assert "--read-only" in docker_run
    assert f"{ai_memory.AI_MEMORY_HOST_POLICY_LABEL}=sidecar" in docker_run
    assert f"{ai_memory.AI_MEMORY_HOST_POLICY_LABEL}=bridge-ip" not in docker_run
    assert ai_memory.AI_MEMORY_NETWORK in docker_run


@pytest.mark.unit
def test_ai_memory_rootless_adopts_compliant_existing_container(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    _configure_rootless_compliant_container(runner)
    runner.container_running = False
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    assert any(
        command[1:3] == ("start", ai_memory.AI_MEMORY_DATA_NAME)
        for command in runner.commands
    )
    ai_memory_runs = [
        command
        for command in runner.commands
        if command[1:2] == ("run",)
        and _run_flag_value(command, "--name") == ai_memory.AI_MEMORY_DATA_NAME
    ]
    assert ai_memory_runs == []
    assert runner.container_available


@pytest.mark.unit
@pytest.mark.parametrize(
    "divergence",
    [
        {"container_user": "65534"},
        {"container_user": None},
        {"container_cap_drop": None},
        {"container_cap_drop": ["NET_BIND_SERVICE"]},
        {"container_security_opt": None},
        {"container_security_opt": ["seccomp=unconfined"]},
        {"container_readonly_rootfs": False},
        {"container_labels": {}},
    ],
)
def test_ai_memory_refuses_rootless_container_without_required_hardening(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    divergence: dict[str, object],
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    _configure_rootless_compliant_container(runner)
    for attribute, value in divergence.items():
        setattr(runner, attribute, value)
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert "rollback" in result.message.lower()
    assert "reexecute" in result.message.lower()
    assert runner.container_available
    assert not any(
        command[1:2] in (("stop",), ("rm",)) for command in runner.commands
    )


@pytest.mark.unit
def test_ai_memory_refuses_legacy_manual_container_in_rootless_mode(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    runner.container_host_policy = True
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert "rollback" in result.message.lower()
    assert "reexecute" in result.message.lower()
    assert runner.container_available
    assert not any(
        command[1:2] in (("stop",), ("rm",)) for command in runner.commands
    )


def _configure_rootless_compliant_proxy(runner: FakeAiMemoryRunner) -> None:
    _configure_rootless_compliant_container(runner)
    runner.publish_network_available = True
    runner.proxy_available = True
    runner.proxy_running = True
    runner.proxy_entrypoint = ["socat"]
    runner.proxy_cmd = list(ai_memory.AI_MEMORY_PROXY_SOCAT_COMMAND)
    runner.proxy_cap_drop = ["ALL"]
    runner.proxy_security_opt = ["no-new-privileges"]
    runner.proxy_readonly_rootfs = True
    runner.proxy_labels = {ai_memory.AI_MEMORY_PROXY_LABEL: "managed"}
    runner.proxy_internal_connected = True


def _proxy_run_commands(runner: FakeAiMemoryRunner) -> list[tuple[str, ...]]:
    return [
        command
        for command in runner.commands
        if command[1:2] == ("run",)
        and _run_flag_value(command, "--name") == ai_memory.AI_MEMORY_PROXY_NAME
    ]


@pytest.mark.unit
def test_ai_memory_rootless_creates_proxy_with_loopback_publish_and_hardening(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    proxy_runs = _proxy_run_commands(runner)
    assert len(proxy_runs) == 1
    proxy_run = proxy_runs[0]
    assert "--privileged" not in proxy_run
    assert "--volume" not in proxy_run
    assert "--user" not in proxy_run
    assert "--restart" in proxy_run
    assert proxy_run[proxy_run.index("--restart") + 1] == "unless-stopped"
    assert "--cap-drop" in proxy_run
    assert proxy_run[proxy_run.index("--cap-drop") + 1] == "ALL"
    assert "--security-opt" in proxy_run
    assert (
        proxy_run[proxy_run.index("--security-opt") + 1] == "no-new-privileges"
    )
    assert "--read-only" in proxy_run
    assert "--publish" in proxy_run
    assert (
        proxy_run[proxy_run.index("--publish") + 1] == "127.0.0.1:49374:49374"
    )
    assert "--network" in proxy_run
    assert (
        proxy_run[proxy_run.index("--network") + 1]
        == ai_memory.AI_MEMORY_PUBLISH_NETWORK
    )
    assert (
        f"{ai_memory.AI_MEMORY_PROXY_LABEL}=managed" in proxy_run
    )
    assert ai_memory.AI_MEMORY_PROXY_IMAGE in proxy_run
    assert ai_memory.AI_MEMORY_PROXY_SOCAT_COMMAND[0] in proxy_run
    assert ai_memory.AI_MEMORY_PROXY_SOCAT_COMMAND[1] in proxy_run
    connect_commands = [
        command
        for command in runner.commands
        if command[1:3] == ("network", "connect")
    ]
    assert [command[1:] for command in connect_commands] == [
        (
            "network",
            "connect",
            ai_memory.AI_MEMORY_NETWORK,
            ai_memory.AI_MEMORY_PROXY_NAME,
        )
    ]
    assert runner.commands.index(proxy_run) < runner.commands.index(
        connect_commands[0]
    )


@pytest.mark.unit
def test_ai_memory_rootless_reuses_compliant_proxy_without_recreation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    def fetcher(_url: str, destination: Path) -> None:
        destination.write_bytes(wrapper_bytes)

    first = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    pull_count_after_first = runner.pull_count
    command_count = len(runner.commands)
    second = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    second_run_commands = runner.commands[command_count:]

    assert first.provisioned and second.provisioned
    assert pull_count_after_first == 2
    assert runner.pull_count == pull_count_after_first
    assert not any(command[1:2] == ("run",) for command in second_run_commands)
    assert not any(command[1:2] == ("pull",) for command in second_run_commands)


@pytest.mark.unit
@pytest.mark.parametrize(
    "divergence",
    [
        {"proxy_image": "malicious/socat:latest"},
        {
            "proxy_port_bindings": {
                "49374/tcp": [{"HostIp": "0.0.0.0", "HostPort": "49374"}]
            }
        },
        {"proxy_port_bindings": {}},
        {"proxy_network_mode": ai_memory.AI_MEMORY_NETWORK},
        {"proxy_internal_connected": False},
        {
            "proxy_mounts": [
                {
                    "Type": "volume",
                    "Source": "extra",
                    "Destination": "/cache",
                }
            ]
        },
        {"proxy_privileged": True},
        {"proxy_user": "65534"},
        {"proxy_labels": {}},
        {"proxy_cmd": ["TCP-LISTEN:9999,fork,reuseaddr", "TCP:evil:49374"]},
        {"proxy_entrypoint": ["/bin/sh"]},
        {"proxy_cap_drop": None},
        {"proxy_security_opt": None},
        {"proxy_readonly_rootfs": False},
    ],
)
def test_ai_memory_refuses_rootless_proxy_diverging_from_expected_design(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    divergence: dict[str, object],
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    _configure_rootless_compliant_proxy(runner)
    for attribute, value in divergence.items():
        setattr(runner, attribute, value)
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        output=StringIO(),
    )

    assert not result.provisioned
    assert "rollback" in result.message.lower()
    assert "reexecute" in result.message.lower()
    assert runner.proxy_available
    assert not any(
        command[1:2] in (("stop",), ("rm",)) for command in runner.commands
    )


@pytest.mark.unit
def test_ai_memory_root_mode_never_touches_proxy(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    assert all(
        ai_memory.AI_MEMORY_PROXY_NAME not in " ".join(command)
        for command in runner.commands
    )
    assert _proxy_run_commands(runner) == []


@pytest.mark.unit
def test_ai_memory_rootless_pulls_proxy_by_pinned_digest(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    pull_commands = [
        command for command in runner.commands if command[1:2] == ("pull",)
    ]
    assert len(pull_commands) == 2
    assert all("@sha256:" in " ".join(command) for command in pull_commands)
    assert any(
        ai_memory.AI_MEMORY_PROXY_IMAGE in command for command in pull_commands
    )


@pytest.mark.unit
def test_ai_memory_rootless_occupied_port_aborts_before_proxy_creation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    _configure_rootless_compliant_container(runner)
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        port_is_in_use=lambda _host, _port: True,
        output=StringIO(),
    )

    assert not result.provisioned
    assert "já está ocupada" in result.message
    assert not _proxy_run_commands(runner)
    assert not any(command[1:2] == ("run",) for command in runner.commands)
    assert not runner.proxy_available


@pytest.mark.unit
def test_ai_memory_rootless_refuses_stopped_proxy_on_reuse(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    def fetcher(_url: str, destination: Path) -> None:
        destination.write_bytes(wrapper_bytes)

    first = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )
    assert first.provisioned
    runner.proxy_running = False
    command_count = len(runner.commands)

    second = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=fetcher,
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not second.provisioned
    assert "não está em execução" in second.message
    assert not any(
        command[1:2] in (("stop",), ("rm",))
        for command in runner.commands[command_count:]
    )


@pytest.mark.unit
def test_ai_memory_rootless_mcp_url_comes_from_proxy_publication(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert result.provisioned
    assert result.mcp_url == ai_memory.AI_MEMORY_MCP_URL
    assert runner.hook_environments[0]["AI_MEMORY_SERVER_URL"] == (
        ai_memory.AI_MEMORY_MCP_URL.removesuffix("/mcp")
    )
    assert shared_ai_memory._mcp_url_marker(context.paths).is_file()
    assert "bridge" not in result.message.lower()


@pytest.mark.unit
def test_ai_memory_rootless_unreachable_endpoint_disables_mcp_without_bridge_fallback(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    probed: list[str] = []

    def probe(url: str) -> bool:
        probed.append(url)
        return False

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        endpoint_is_reachable=probe,
        output=StringIO(),
    )

    assert not result.provisioned
    assert probed == [ai_memory.AI_MEMORY_MCP_URL]
    assert "não está acessível" in result.message
    assert not (
        context.paths.data_dir
        / "ai-memory"
        / shared_ai_memory.AI_MEMORY_READY_MARKER
    ).is_file()


@pytest.mark.unit
@pytest.mark.parametrize(
    "effective_ports",
    [
        {"49374/tcp": None},
        {"49374/tcp": [{"HostIp": "0.0.0.0", "HostPort": "49374"}]},
        {
            "49374/tcp": [
                {"HostIp": "127.0.0.1", "HostPort": "49374"},
                {"HostIp": "127.0.0.1", "HostPort": "49374"},
            ]
        },
    ],
)
def test_ai_memory_refuses_rootless_proxy_without_loopback_binding(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    effective_ports: dict[str, object],
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.security_options_json = _ROOTLESS_SECURITY_OPTIONS_JSON
    _configure_rootless_compliant_proxy(runner)
    runner.proxy_effective_ports = effective_ports
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        output=StringIO(),
    )

    assert not result.provisioned
    assert "rollback" in result.message.lower()
    assert "reexecute" in result.message.lower()
    assert runner.proxy_available
    assert not any(
        command[1:2] in (("stop",), ("rm",)) for command in runner.commands
    )


@pytest.mark.unit
def test_ai_memory_allowlist_and_tcp_forward_unchanged() -> None:
    expected_allowlist = (
        "export AI_MEMORY_ALLOWED_HOSTS="
        '"localhost,127.0.0.1,::1,host.docker.internal,$container_ip"'
    )
    assert expected_allowlist in ai_memory.AI_MEMORY_CONTAINER_START_SCRIPT
    listen, forward = ai_memory.AI_MEMORY_PROXY_SOCAT_COMMAND
    assert listen.startswith("TCP-LISTEN:49374")
    assert forward == "TCP:ai-memory:49374"


@pytest.mark.unit
def test_ai_memory_download_hash_mismatch_blocks_installation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    monkeypatch.setattr(
        ai_memory.shutil, "which", lambda *_args, **_kwargs: "/usr/bin/docker"
    )
    monkeypatch.setattr(ai_memory, "AI_MEMORY_WRAPPER_SHA256", "0" * 64)

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(b"untrusted"),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not (context.paths.bin_dir / "ai-memory").exists()
    assert not (
        context.paths.data_dir / "ai-memory" / shared_ai_memory.AI_MEMORY_READY_MARKER
    ).exists()
    assert "SHA256" in result.message


@pytest.mark.unit
def test_ai_memory_existing_wrapper_drift_requires_explicit_upgrade(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    existing_wrapper = context.paths.bin_dir / "ai-memory"
    existing_wrapper.parent.mkdir(parents=True)
    existing_wrapper.write_bytes(b"previous wrapper")
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(ai_memory, "AI_MEMORY_WRAPPER_SHA256", "0" * 64)
    downloads: list[str] = []

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda url, _destination: downloads.append(url),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert existing_wrapper.read_bytes() == b"previous wrapper"
    assert downloads == []
    assert "backup" in result.message.lower()
    assert "reexecute" in result.message.lower()


@pytest.mark.unit
def test_ai_memory_occupied_loopback_port_aborts_before_container_creation(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(b"wrapper"),
        port_is_in_use=lambda _host, _port: True,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not runner.container_available
    assert "49374" in result.message
    assert "ai-memory" in result.message


@pytest.mark.unit
def test_ai_memory_refuses_internal_network_shared_with_another_container(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.network_available = True
    runner.network_container_names = ["other-service"]
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    downloads: list[str] = []

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda url, _destination: downloads.append(url),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not runner.container_available
    assert downloads == []
    assert "outro container" in result.message


@pytest.mark.unit
def test_ai_memory_plugin_hash_drift_is_reported(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    plugin = context.paths.home / ".config" / "opencode" / "plugins" / "ai-memory.ts"
    plugin.parent.mkdir(parents=True)
    plugin.write_text("plugin before regeneration", encoding="utf-8")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.plugin_content = "plugin after regeneration"
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )
    output = StringIO()

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=output,
    )

    assert result.provisioned
    assert "AVISO" in output.getvalue()
    assert "ai-memory.ts" in output.getvalue()


@pytest.mark.unit
def test_ai_memory_does_not_enable_mcp_when_container_exits_on_start(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.container_starts = False
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        port_is_in_use=lambda _host, _port: False,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not shared_ai_memory.ai_memory_ready_marker(context.paths).exists()
    assert not any("install-hooks" in command for command in runner.commands)


@pytest.mark.unit
def test_ai_memory_rejects_container_with_an_untrusted_image(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    runner.container_image = "example/other:latest"
    wrapper_bytes = b"verified wrapper bytes"
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )
    monkeypatch.setattr(
        ai_memory,
        "AI_MEMORY_WRAPPER_SHA256",
        sha256(wrapper_bytes).hexdigest(),
    )

    result = ai_memory.provision_ai_memory(
        context,
        runner=runner,
        fetcher=lambda _url, destination: destination.write_bytes(wrapper_bytes),
        output=StringIO(),
    )

    assert not result.provisioned
    assert "image" in result.message.lower()
    assert not shared_ai_memory.ai_memory_ready_marker(context.paths).exists()
    assert not any("install-hooks" in command for command in runner.commands)


@pytest.mark.unit
def test_streaming_command_forwards_incremental_output(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakePipe:
        def __init__(self) -> None:
            self.characters = iter("pulling layer\n")
            self.closed = False

        def read(self, _size: int) -> str:
            return next(self.characters, "")

        def close(self) -> None:
            self.closed = True

    class FakeProcess:
        def __init__(self) -> None:
            self.stdout = FakePipe()

        def poll(self) -> int:
            return 0

        def wait(self) -> int:
            return 0

    process = FakeProcess()
    monkeypatch.setattr(
        ai_memory.subprocess,
        "Popen",
        lambda *_args, **_kwargs: process,
    )
    output = StringIO()

    result = ai_memory.run_streaming_command(
        ["docker", "pull", ai_memory.AI_MEMORY_IMAGE],
        env={},
        timeout=10,
        output=output,
    )

    assert result.succeeded
    assert result.stdout == "pulling layer\n"
    assert output.getvalue() == "pulling layer\n"
    assert process.stdout.closed


@pytest.mark.unit
def test_ai_memory_security_spec_and_adr_declare_executable_assertions(
    repo_root: Path,
) -> None:
    security_spec = (repo_root / "docs" / "specs" / "Seguranca.md").read_text(
        encoding="utf-8"
    )
    adr_paths = list((repo_root / "docs" / "adr").glob("0008-*.md"))

    assert len(adr_paths) == 1
    adr = adr_paths[0].read_text(encoding="utf-8")
    fixture = repo_root / "src" / "test" / "groovy" / "Adr0008Fixture.groovy"
    build = (repo_root / "build.gradle").read_text(encoding="utf-8")
    for requirement in [*(f"SEC-{number:02d}" for number in range(1, 12)), "SEC-21"]:
        assert requirement in security_spec
    assert '[Executar SEC-01](- "verificarSec01()")' in security_spec
    assert "Asserções executáveis" in adr
    assert "executarVerificacoes()" in adr
    assert fixture.is_file()
    assert "Adr0008Fixture" in build


@pytest.mark.unit
def test_ai_memory_rootless_sidecar_adr_declares_executable_assertions(
    repo_root: Path,
) -> None:
    adr_paths = list((repo_root / "docs" / "adr").glob("0013-*.md"))
    assert len(adr_paths) == 1
    adr = adr_paths[0].read_text(encoding="utf-8")
    assert "Asserções executáveis" in adr
    assert "executarVerificacoes()" in adr
    fixture = repo_root / "src" / "test" / "groovy" / "Adr0013Fixture.groovy"
    assert fixture.is_file()
    build = (repo_root / "build.gradle").read_text(encoding="utf-8")
    assert "Adr0013Fixture" in build
    adr0008_paths = list((repo_root / "docs" / "adr").glob("0008-*.md"))
    assert len(adr0008_paths) == 1
    adr0008 = adr0008_paths[0].read_text(encoding="utf-8")
    assert "- **Status:** Superseded por ADR-0013" in adr0008


@pytest.mark.unit
def test_ai_memory_rootless_sidecar_adr_is_self_contained(
    repo_root: Path,
) -> None:
    adr_paths = list((repo_root / "docs" / "adr").glob("0013-*.md"))
    assert len(adr_paths) == 1
    adr = adr_paths[0].read_text(encoding="utf-8")
    identificadores_internos = [
        r"\bAD-\d+",
        r"\bD[1-4]\b",
        r"\bTask\b",
        r"\bT\d+\.\d+\b",
        r"\bSEC-R\d+",
        r"\bREV-R\d+",
        r"\bP-SEC\d+\b",
        r"\bPA-\d+\b",
    ]
    for pattern in identificadores_internos:
        assert re.search(pattern, adr) is None, pattern


def _read_security_spec_table(repo_root: Path, requirement: str) -> dict[str, str]:
    spec = (repo_root / "docs" / "specs" / "Seguranca.md").read_text(encoding="utf-8")
    section = re.search(
        rf"^### {re.escape(requirement)}[^\n]*\n(?P<body>.*?)(?=^### |\Z)",
        spec,
        flags=re.MULTILINE | re.DOTALL,
    )
    assert section is not None, f"Seção ausente: {requirement}"

    linhas = [
        linha.strip()
        for linha in section.group("body").splitlines()
        if linha.strip().startswith("|")
    ]
    assert linhas, f"Tabela ausente: {requirement}"

    def celulas(linha: str) -> list[str]:
        return [valor.strip() for valor in linha.strip().strip("|").split("|")]

    colunas = celulas(linhas[0])
    assert colunas == ["Entrada", "Resultado esperado"]

    valores: dict[str, str] = {}
    for linha in linhas[1:]:
        campos = celulas(linha)
        if all(re.fullmatch(r":?-{3,}:?", campo) for campo in campos):
            continue
        assert len(campos) == len(colunas), f"Linha inválida em {requirement}: {linha}"
        entrada, esperado = campos
        link = re.fullmatch(
            r'\[([^\]]+)\]\(-\s+"(?:\?=|c:assert-equals=)[^"]+"\)',
            esperado,
        )
        codigo = re.fullmatch(r"`([^`]+)`", esperado)
        if link:
            esperado = link.group(1)
        elif codigo:
            esperado = codigo.group(1)
        elif entrada == "Veredito":
            pytest.fail(f"Assert-equals Concordion inválido em {requirement}: {linha}")
        assert entrada and esperado, f"Valor vazio em {requirement}: {linha}"
        assert entrada not in valores, f"Entrada duplicada em {requirement}: {entrada}"
        valores[entrada] = esperado
    return valores


@pytest.mark.unit
@requires_posix
def test_ai_memory_security_spec_tables_use_bootstrap_values(
    repo_root: Path,
    tmp_path: Path,
) -> None:
    security_spec = (repo_root / "docs" / "specs" / "Seguranca.md").read_text(
        encoding="utf-8"
    )
    requirements = [
        *(f"SEC-{number:02d}" for number in range(1, 12)),
        "SEC-21",
    ]
    tabelas = {
        requirement: _read_security_spec_table(repo_root, requirement)
        for requirement in requirements
    }
    for requirement, tabela in tabelas.items():
        numero = requirement[-2:]
        assert tabela.get("Veredito") == "pass"
        assert f'[Executar {requirement}](- "verificarSec{numero}()")' in security_spec
    assert (
        '[Executar todas as verificações](- "executarVerificacoes()")' in security_spec
    )
    assert (
        '[Verificar o veredito agregado](- "executarVerificacoesAiMemory()")'
        in security_spec
    )

    paths = make_context(tmp_path / "security-spec-home").paths
    volume = shared_ai_memory.ai_memory_data_directory(paths)
    marcador = shared_ai_memory._mcp_url_marker(paths)
    allowed_hosts = re.search(
        r'AI_MEMORY_ALLOWED_HOSTS="([^"]+)"',
        ai_memory.AI_MEMORY_CONTAINER_START_SCRIPT,
    )
    assert allowed_hosts is not None

    diretório_dados = volume / "spec-probe"
    ai_memory._secure_data_directory(diretório_dados, EnvironmentKind.LINUX)
    modo = f"{stat.S_IMODE(diretório_dados.stat().st_mode):04o}"

    valores_atuais = {
        ("SEC-01", "Versão da release"): ai_memory.AI_MEMORY_WRAPPER_VERSION,
        ("SEC-01", "URL de download"): ai_memory.AI_MEMORY_WRAPPER_URL,
        ("SEC-02", "SHA-256 do wrapper"): ai_memory.AI_MEMORY_WRAPPER_SHA256,
        ("SEC-02", "Digest do índice OCI"): ai_memory.AI_MEMORY_IMAGE_MANIFEST_SHA256,
        ("SEC-02", "Digest linux/amd64"): ai_memory.AI_MEMORY_IMAGE_LINUX_AMD64_SHA256,
        ("SEC-02", "Referência"): ai_memory.AI_MEMORY_IMAGE,
        ("SEC-03", "Host do bind loopback"): ai_memory.AI_MEMORY_HOST,
        ("SEC-03", "Porta MCP"): str(ai_memory.AI_MEMORY_PORT),
        (
            "SEC-03",
            "Bind Docker",
        ): f"{ai_memory.AI_MEMORY_HOST}:{ai_memory.AI_MEMORY_PORT}:"
        f"{ai_memory.AI_MEMORY_PORT}",
        ("SEC-03", "URL MCP no loopback"): ai_memory.AI_MEMORY_MCP_URL,
        ("SEC-03", "Hosts permitidos"): allowed_hosts.group(1),
        ("SEC-04", "Host ocupado"): ai_memory.AI_MEMORY_HOST,
        ("SEC-04", "Porta ocupada"): str(ai_memory.AI_MEMORY_PORT),
        (
            "SEC-07",
            "Diretório de dados",
        ): f"~/{volume.relative_to(paths.home).as_posix()}/",
        ("SEC-07", "Marcador MCP"): f"~/{marcador.relative_to(paths.home).as_posix()}",
        ("SEC-07", "Modo POSIX"): modo,
        ("SEC-11", "URL MCP canônica"): ai_memory.AI_MEMORY_MCP_URL,
        ("SEC-21", "Rede Docker"): ai_memory.AI_MEMORY_NETWORK,
    }
    for (requirement, entrada), valor_atual in valores_atuais.items():
        assert tabelas[requirement][entrada] == valor_atual

    fixture = repo_root / "src" / "test" / "groovy" / "SegurancaFixture.groovy"
    fixture_source = fixture.read_text(encoding="utf-8")
    valores_sem_cópia = [
        ("SEC-01", "Versão da release"),
        ("SEC-02", "SHA-256 do wrapper"),
        ("SEC-02", "Digest do índice OCI"),
        ("SEC-02", "Digest linux/amd64"),
        ("SEC-03", "Porta MCP"),
        ("SEC-03", "URL de bridge no teste"),
        ("SEC-07", "Marcador MCP"),
    ]
    for requirement, entrada in valores_sem_cópia:
        assert tabelas[requirement][entrada] not in fixture_source


@pytest.mark.unit
def test_ai_memory_security_spec_sec22_table_uses_proxy_values(
    repo_root: Path,
) -> None:
    security_spec = (repo_root / "docs" / "specs" / "Seguranca.md").read_text(
        encoding="utf-8"
    )
    tabela = _read_security_spec_table(repo_root, "SEC-22")
    assert tabela.get("Veredito") == "pass"
    assert '[Executar SEC-22](- "verificarSec22()")' in security_spec

    valores_atuais = {
        ("SEC-22", "Imagem do proxy"): ai_memory.AI_MEMORY_PROXY_IMAGE,
        ("SEC-22", "Publicação do proxy"): (
            f"{ai_memory.AI_MEMORY_HOST}:{ai_memory.AI_MEMORY_PORT}:"
            f"{ai_memory.AI_MEMORY_PORT}"
        ),
        ("SEC-22", "Rede de publicação"): ai_memory.AI_MEMORY_PUBLISH_NETWORK,
        ("SEC-22", "Rede interna"): ai_memory.AI_MEMORY_NETWORK,
        ("SEC-22", "Comando socat"): " ".join(ai_memory.AI_MEMORY_PROXY_SOCAT_COMMAND),
        ("SEC-22", "CapDrop do proxy"): "ALL",
        ("SEC-22", "SecurityOpt do proxy"): "no-new-privileges",
        ("SEC-22", "Isolamento do rootfs"): "--read-only",
    }
    for (_requirement, entrada), valor_atual in valores_atuais.items():
        assert tabela[entrada] == valor_atual, entrada

    fixture = repo_root / "src" / "test" / "groovy" / "SegurancaFixture.groovy"
    fixture_source = fixture.read_text(encoding="utf-8")
    assert "verificarSec22()" in fixture_source
    agregado = re.search(
        r"String executarVerificacoesAiMemory\(\) \{.*?\n    \}",
        fixture_source,
        re.DOTALL,
    )
    assert agregado is not None
    assert "verificarSec22()" in agregado.group(0)


@pytest.mark.unit
def test_ai_memory_rollback_removes_runtime_but_preserves_data(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.image_available = True
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    data_directory = context.paths.data_dir / "ai-memory"
    data_directory.mkdir(parents=True)
    (data_directory / "memory.sqlite").write_text("preserved", encoding="utf-8")
    marker = data_directory / shared_ai_memory.AI_MEMORY_READY_MARKER
    marker.write_text(
        json.dumps({"complete": True, "network_created": True}),
        encoding="utf-8",
    )
    wrapper = context.paths.bin_dir / "ai-memory"
    wrapper.parent.mkdir(parents=True)
    wrapper.write_text("wrapper", encoding="utf-8")
    plugin = context.paths.home / ".config" / "opencode" / "plugins" / "ai-memory.ts"
    plugin.parent.mkdir(parents=True)
    plugin.write_text("generated hook", encoding="utf-8")
    open_code_config = context.paths.home / ".config" / "opencode" / "opencode.json"
    open_code_config.write_text(
        json.dumps(
            {
                "mcp": {
                    "ai-memory": {"type": "remote", "url": ai_memory.AI_MEMORY_MCP_URL},
                    "user-server": {"type": "remote", "url": "http://localhost"},
                }
            }
        ),
        encoding="utf-8",
    )
    copilot_config = context.paths.home / ".copilot" / "mcp-config.json"
    copilot_config.parent.mkdir(parents=True)
    copilot_config.write_text(
        json.dumps(
            {
                "mcpServers": {
                    "ai-memory": {"type": "http", "url": ai_memory.AI_MEMORY_MCP_URL},
                    "user-server": {"type": "http", "url": "http://localhost"},
                }
            }
        ),
        encoding="utf-8",
    )
    legacy_backup = (
        context.paths.home
        / ".config"
        / "opencode-backup"
        / "20260927-000000"
        / "opencode.jsonc"
    )
    legacy_backup.parent.mkdir(parents=True)
    legacy_backup.write_text('{"user":true}', encoding="utf-8")
    monkeypatch.setattr(
        ai_memory.shutil, "which", lambda *_args, **_kwargs: "/usr/bin/docker"
    )

    result = ai_memory.rollback_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not result.failed
    assert not marker.exists()
    assert not runner.container_available
    assert not wrapper.exists()
    assert not plugin.exists()
    assert json.loads(open_code_config.read_text(encoding="utf-8"))["mcp"] == {
        "user-server": {"type": "remote", "url": "http://localhost"}
    }
    assert json.loads(copilot_config.read_text(encoding="utf-8"))["mcpServers"] == {
        "user-server": {"type": "http", "url": "http://localhost"}
    }
    restored_jsonc = context.paths.home / ".config" / "opencode" / "opencode.jsonc"
    assert restored_jsonc.read_text(encoding="utf-8") == '{"user":true}'
    assert (data_directory / "memory.sqlite").read_text(encoding="utf-8") == "preserved"
    assert sum(command[1:2] == ("stop",) for command in runner.commands) == 1
    assert sum(command[1:2] == ("rm",) for command in runner.commands) == 1
    assert sum(command[1:3] == ("network", "rm") for command in runner.commands) == 1


@pytest.mark.unit
def test_ai_memory_rollback_removes_the_recorded_internal_bridge_endpoint(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.network_available = True
    runner.container_available = True
    runner.container_running = True
    bridge_url = "http://172.30.0.2:49374/mcp"
    data_directory = context.paths.data_dir / "ai-memory"
    data_directory.mkdir(parents=True)
    marker = data_directory / shared_ai_memory.AI_MEMORY_READY_MARKER
    marker.write_text(
        json.dumps(
            {
                "complete": True,
                "network_created": True,
            }
        ),
        encoding="utf-8",
    )
    url_marker = data_directory / shared_ai_memory.AI_MEMORY_URL_MARKER
    url_marker.write_text(f"{bridge_url}\n", encoding="utf-8")
    copilot_config = context.paths.home / ".copilot" / "mcp-config.json"
    copilot_config.parent.mkdir(parents=True)
    copilot_config.write_text(
        json.dumps(
            {
                "mcpServers": {
                    "ai-memory": {"type": "http", "url": bridge_url},
                    "user-server": {"type": "http", "url": "http://localhost"},
                }
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker",
    )

    result = ai_memory.rollback_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert result.previous_mcp_url == bridge_url
    assert not url_marker.exists()
    assert json.loads(copilot_config.read_text(encoding="utf-8"))["mcpServers"] == {
        "user-server": {"type": "http", "url": "http://localhost"}
    }
    assert data_directory.is_dir()


@pytest.mark.unit
def test_ai_memory_rollback_removes_proxy_and_networks_in_rootless(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.image_available = True
    runner.network_available = True
    runner.publish_network_available = True
    runner.container_available = True
    runner.container_running = True
    runner.proxy_available = True
    runner.proxy_running = True
    data_directory = context.paths.data_dir / "ai-memory"
    data_directory.mkdir(parents=True)
    (data_directory / "memory.sqlite").write_text("preserved", encoding="utf-8")
    marker = data_directory / shared_ai_memory.AI_MEMORY_READY_MARKER
    marker.write_text(
        json.dumps({"complete": True, "network_created": True}),
        encoding="utf-8",
    )
    publish_marker = data_directory / ai_memory.AI_MEMORY_PUBLISH_NETWORK_MARKER
    publish_marker.write_text("created\n", encoding="utf-8")
    monkeypatch.setattr(
        ai_memory.shutil, "which", lambda *_args, **_kwargs: "/usr/bin/docker"
    )

    result = ai_memory.rollback_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert not result.failed
    stop_names = [command[2] for command in runner.commands if command[1:2] == ("stop",)]
    assert stop_names == [
        ai_memory.AI_MEMORY_PROXY_NAME,
        ai_memory.AI_MEMORY_DATA_NAME,
    ]
    rm_names = [command[2] for command in runner.commands if command[1:2] == ("rm",)]
    assert rm_names == [
        ai_memory.AI_MEMORY_PROXY_NAME,
        ai_memory.AI_MEMORY_DATA_NAME,
    ]
    network_rm_names = [
        command[3] for command in runner.commands if command[1:3] == ("network", "rm")
    ]
    assert set(network_rm_names) == {
        ai_memory.AI_MEMORY_PUBLISH_NETWORK,
        ai_memory.AI_MEMORY_NETWORK,
    }
    assert not runner.proxy_available
    assert not runner.container_available
    assert not publish_marker.exists()
    assert (data_directory / "memory.sqlite").read_text(encoding="utf-8") == "preserved"


@pytest.mark.unit
def test_ai_memory_rollback_without_docker_orientates_reexecution(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    context = make_context(tmp_path / "home")
    runner = FakeAiMemoryRunner(context.paths.home)
    runner.container_available = True
    runner.container_running = True
    monkeypatch.setattr(ai_memory.shutil, "which", lambda *_args, **_kwargs: None)

    result = ai_memory.rollback_ai_memory(
        context,
        runner=runner,
        output=StringIO(),
    )

    assert not result.provisioned
    assert result.failed
    assert "docker ausente" in result.message.lower()
    assert "reexecute" in result.message.lower()
    assert not [command for command in runner.commands if command[1:2] in (("stop",), ("rm",))]
    assert runner.container_available
    assert runner.container_running


@pytest.mark.parametrize("provisioned", [False, True])
@pytest.mark.unit
def test_bootstrap_passes_one_ai_memory_state_to_both_harnesses(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    provisioned: bool,
) -> None:
    from types import SimpleNamespace

    from opencode_config.bootstrap import main as bootstrap_main

    home = tmp_path / "home"
    context = make_context(home)
    repository = tmp_path / "repository"
    canonical_config = repository / "harness-conf" / "opencode.json"
    canonical_config.parent.mkdir(parents=True)
    canonical_config.write_text(
        json.dumps(
            {
                "mcp": {
                    "ai-memory": {
                        "type": "remote",
                        "url": ai_memory.AI_MEMORY_MCP_URL,
                    }
                }
            }
        ),
        encoding="utf-8",
    )
    applied: dict[str, bool | None] = {}

    class RecordingHarness:
        def __init__(self, name: str) -> None:
            self.name = name

        def installed(self, _environment: EnvironmentKind) -> bool:
            return True

        def apply(self, _repository: Path, options) -> None:
            applied[self.name] = options.ai_memory_enabled

    adapters = [RecordingHarness("opencode"), RecordingHarness("copilot")]
    definitions = [
        HarnessDefinition(
            name=adapter.name,
            create=lambda _environment, selected=adapter: selected,
            skip_variable=f"OPENCODE_SKIP_{adapter.name.upper()}_ADAPTER",
        )
        for adapter in adapters
    ]
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.delenv("OPENCODE_SKIP_DEPS", raising=False)
    monkeypatch.setattr(
        bootstrap_main,
        "detect_environment",
        lambda: EnvironmentKind.LINUX,
    )
    monkeypatch.setattr(
        bootstrap_main,
        "_context_for",
        lambda *_args, **_kwargs: context,
    )
    monkeypatch.setattr(bootstrap_main, "_default_repo_root", lambda: repository)
    monkeypatch.setattr(
        bootstrap_main,
        "selecionar_harnesses",
        lambda _selection: definitions,
    )
    monkeypatch.setattr(
        bootstrap_main,
        "run_bootstrap",
        lambda **_kwargs: SimpleNamespace(install_results=()),
    )
    monkeypatch.setattr(
        ai_memory.shutil,
        "which",
        lambda *_args, **_kwargs: "/usr/bin/docker" if provisioned else None,
    )
    if provisioned:
        monkeypatch.setattr(
            bootstrap_main,
            "provision_ai_memory",
            lambda *_args, **_kwargs: ai_memory.AiMemoryProvisionResult(
                True,
                True,
                "ready",
            ),
        )

    status = bootstrap_main.run(
        ["--yes", "--repo-root", str(repository)],
        output=StringIO(),
        error=StringIO(),
    )

    assert status == 0
    assert applied == {"opencode": provisioned, "copilot": provisioned}


@pytest.mark.unit
def test_bootstrap_passes_current_and_previous_mcp_urls_to_harnesses(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    from opencode_config.bootstrap import main as bootstrap_main

    current_url = "http://172.30.0.3:49374/mcp"
    previous_url = "http://172.30.0.2:49374/mcp"
    received: list[tuple[str | None, str | None]] = []

    class RecordingHarness:
        name = "opencode"

        def installed(self, _environment: EnvironmentKind) -> bool:
            return True

        def apply(self, _repository: Path, options) -> None:
            received.append((options.ai_memory_url, options.previous_ai_memory_url))

    adapter = RecordingHarness()
    definition = HarnessDefinition(
        name=adapter.name,
        create=lambda _environment: adapter,
        skip_variable="OPENCODE_SKIP_OPENCODE_ADAPTER",
    )
    monkeypatch.setattr(
        bootstrap_main,
        "selecionar_harnesses",
        lambda _selection: [definition],
    )

    result = bootstrap_main._apply_harnesses(
        EnvironmentKind.LINUX,
        tmp_path / "repo",
        None,
        assume_yes=True,
        quiet=True,
        output=StringIO(),
        error=StringIO(),
        ai_memory_enabled=True,
        ai_memory_url=current_url,
        previous_ai_memory_url=previous_url,
    )

    assert result == 0
    assert received == [(current_url, previous_url)]


@pytest.mark.unit
def test_bootstrap_rollback_flag_skips_dependency_install_and_updates_both_harnesses(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    from opencode_config.bootstrap import main as bootstrap_main

    home = tmp_path / "home"
    context = make_context(home)
    repository = tmp_path / "repository"
    applied: dict[str, bool | None] = {}
    rollback_contexts: list[InstallContext] = []

    class RecordingHarness:
        def __init__(self, name: str) -> None:
            self.name = name

        def installed(self, _environment: EnvironmentKind) -> bool:
            return True

        def apply(self, _repository: Path, options) -> None:
            applied[self.name] = options.ai_memory_enabled

    adapters = [RecordingHarness("opencode"), RecordingHarness("copilot")]
    definitions = [
        HarnessDefinition(
            name=adapter.name,
            create=lambda _environment, selected=adapter: selected,
            skip_variable=f"OPENCODE_SKIP_{adapter.name.upper()}_ADAPTER",
        )
        for adapter in adapters
    ]
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setattr(
        bootstrap_main,
        "detect_environment",
        lambda: EnvironmentKind.LINUX,
    )
    monkeypatch.setattr(
        bootstrap_main,
        "_context_for",
        lambda *_args, **_kwargs: context,
    )
    monkeypatch.setattr(bootstrap_main, "_default_repo_root", lambda: repository)
    monkeypatch.setattr(
        bootstrap_main,
        "selecionar_harnesses",
        lambda _selection: definitions,
    )
    monkeypatch.setattr(
        bootstrap_main,
        "run_bootstrap",
        lambda **_kwargs: pytest.fail("rollback não deve instalar dependências"),
    )
    monkeypatch.setattr(
        bootstrap_main,
        "rollback_ai_memory",
        lambda selected, **_kwargs: (
            rollback_contexts.append(selected)
            or ai_memory.AiMemoryProvisionResult(False, True, "rollback concluído")
        ),
    )

    status = bootstrap_main.run(
        ["--rollback-ai-memory"],
        output=StringIO(),
        error=StringIO(),
    )

    assert status == 0
    assert rollback_contexts == [context]
    assert applied == {"opencode": False, "copilot": False}
