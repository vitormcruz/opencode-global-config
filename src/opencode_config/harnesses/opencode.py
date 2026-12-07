"""Harness OpenCode: adapter de fluxo e strategies de materializacao por SO.

O adapter cuida do plano, da confirmacao, do AGENTS.md global e do backup.
A strategy decide como materializar cada destino e como persistir env vars
do usuario; o adapter nunca consulta o sistema operacional.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from datetime import datetime
import json
import os
from pathlib import Path
import re
import shutil
import sys
from typing import Protocol, TextIO

from opencode_config.harnesses import ApplyOptions, HarnessError
from opencode_config.lib.ai_memory import (
    AI_MEMORY_MCP_URL,
    AiMemoryProvisionError,
    ai_memory_mcp_url,
    configure_ai_memory_mcp_url,
    filter_ai_memory_config,
    is_ai_memory_provisioned,
)
from opencode_config.lib.environment import EnvironmentKind
from opencode_config.lib.paths import HARNESS_CONF_DIR
from opencode_config.lib.sync import (
    backup_move,
    backup_copy,
    link_one,
    link_target,
    paths_equal,
    resolve_target,
    remove_path,
    sync_path,
)
from opencode_config.lib.versions import fnm_node_bin_dir
from opencode_config.lib.windows_env import get_user_env, set_user_env


class AdapterError(HarnessError):
    """Erro esperado durante a configuracao do harness OpenCode."""


_POSIX_DESTINATIONS: tuple[tuple[str, str], ...] = (
    (f"{HARNESS_CONF_DIR}/agents", "agents"),
    (f"{HARNESS_CONF_DIR}/commands", "commands"),
    (f"{HARNESS_CONF_DIR}/opencode.json", "opencode.json"),
    (f"{HARNESS_CONF_DIR}/dcp.jsonc", "dcp.jsonc"),
    (f"{HARNESS_CONF_DIR}/skills", "skills"),
    (f"{HARNESS_CONF_DIR}/templates", "templates"),
    (f"{HARNESS_CONF_DIR}/references", "references"),
    # Prompt editavel do ping informativo do DCP: o plugin so le overrides
    # do subdiretorio `overrides/` de `dcp-prompts/` (nunca da raiz).
    (
        f"{HARNESS_CONF_DIR}/dcp-prompts/context-limit-nudge.md",
        "dcp-prompts/overrides/context-limit-nudge.md",
    ),
    ("scripts", "scripts"),
)

# No Windows, so o par do revisor e copiado de scripts/: excecao pontual
# a fronteira da ADR-0004, que mantem a infra do repo fora do harness.
_WINDOWS_REVIEW_SCRIPT_DESTINATIONS = (
    ("scripts/revisao-jev.py", "scripts/revisao-jev.py"),
    (
        "scripts/revisao-jev-rubrica.json",
        "scripts/revisao-jev-rubrica.json",
    ),
)
_REVIEW_SCRIPT_SOURCES = frozenset(
    source for source, _destination in _WINDOWS_REVIEW_SCRIPT_DESTINATIONS
)
_OPTIONAL_DIRECTORY_SOURCES = frozenset(
    (
        f"{HARNESS_CONF_DIR}/templates",
        f"{HARNESS_CONF_DIR}/references",
    )
)
_WINDOWS_DESTINATIONS: tuple[tuple[str, str], ...] = (
    (f"{HARNESS_CONF_DIR}/agents", "agents"),
    (f"{HARNESS_CONF_DIR}/commands", "commands"),
    (f"{HARNESS_CONF_DIR}/opencode.json", "opencode.json"),
    (f"{HARNESS_CONF_DIR}/dcp.jsonc", "dcp.jsonc"),
    (f"{HARNESS_CONF_DIR}/skills", "skills"),
    (f"{HARNESS_CONF_DIR}/templates", "templates"),
    (f"{HARNESS_CONF_DIR}/references", "references"),
    *_WINDOWS_REVIEW_SCRIPT_DESTINATIONS,
    # Prompt editavel do ping informativo do DCP: o plugin so le overrides
    # do subdiretorio `overrides/` de `dcp-prompts/` (nunca da raiz).
    (
        f"{HARNESS_CONF_DIR}/dcp-prompts/context-limit-nudge.md",
        "dcp-prompts/overrides/context-limit-nudge.md",
    ),
)

_EXA_EXPORT = (
    r"^[ \t]*export[ \t]+OPENCODE_ENABLE_EXA=1([ \t]*|[ \t]*#.*)$"
)
_LOCAL_BIN = r"\$HOME/\.local/bin|\$\{HOME\}/\.local/bin"
_FNM_NODE = r"fnm/node-versions"


class OpenCodeEnvStrategy(Protocol):
    """Contrato de materializacao do OpenCode para um sistema operacional."""

    def config_dir(self, home: Path) -> Path: ...

    def destinations(self) -> tuple[tuple[str, str], ...]: ...

    def status_line(self, source: Path, destination: Path) -> str: ...

    def materialize(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
    ) -> None: ...

    def materialize_filtered_config(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
        content: str,
    ) -> None: ...

    def materialize_config_override(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
        content: str,
    ) -> None: ...

    def env_status(
        self,
        home: Path,
        environment: Mapping[str, str],
    ) -> list[str]: ...

    def setup_env(self, home: Path, environment: Mapping[str, str]) -> None: ...


def _read_text(path: Path) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8")


def _review_script_pair_available(repository: Path) -> bool:
    return all(
        (repository / source).is_file()
        for source in _REVIEW_SCRIPT_SOURCES
    )


_MARKED_BLOCK = re.compile(
    r"<!-- (?P<marker>[A-Za-z0-9_.-]+):start -->.*?<!-- (?P=marker):end -->",
    flags=re.DOTALL,
)


def _managed_blocks(content: str) -> list[str]:
    """Extrai blocos `<!-- ferramenta:start -->...<!-- ferramenta:end -->`."""

    return [match.group(0).strip() for match in _MARKED_BLOCK.finditer(content)]


def _desired_agents_content(repository: Path, existing: str) -> str | None:
    """Base global + blocos gerenciados por ferramentas externas.

    O destino e arquivo regular, nunca symlink: ferramentas como o
    codebase-memory-mcp escrevem no path atraves de symlinks e mutariam
    a base versionada do repositorio.
    """

    base = repository / HARNESS_CONF_DIR / "AGENTS.base.md"
    if not base.is_file():
        return None
    desired = base.read_text(encoding="utf-8").strip() + "\n"
    for block in _managed_blocks(existing):
        desired += f"\n{block}\n"
    return desired


def _confirm(
    assume_yes: bool,
    input_stream: TextIO,
    output: TextIO,
    error: TextIO,
) -> None:
    if assume_yes:
        return

    if not input_stream.isatty() or not output.isatty():
        error.write("Sem TTY para confirmacao; use --yes\n")
        raise AdapterError("confirmacao sem TTY")

    output.write("Aplicar estas alteracoes? [y/N] ")
    answer = input_stream.readline().strip().lower()
    if answer not in {"y", "yes"}:
        output.write("Cancelado.\n")
        raise AdapterError("operacao cancelada")


def _sync_agents_base(
    repository: Path,
    config_dir: Path,
    backup_dir: Path,
    output: Callable[[str], None],
) -> None:
    destination = config_dir / "AGENTS.md"
    existing = _read_text(destination)
    desired = _desired_agents_content(repository, existing)
    if desired is None:
        return
    if existing == desired:
        output(f"OK    {destination}")
        return
    if existing:
        backup_move(destination, backup_dir)
    destination.write_text(desired, encoding="utf-8")
    blocks = len(_managed_blocks(existing))
    output(f"CP    {destination} (base + {blocks} bloco(s) gerenciado(s))")


class OpenCodePosix:
    """Strategy POSIX: symlinks para o repo e env vars no .bashrc."""

    def config_dir(self, home: Path) -> Path:
        return home / ".config" / "opencode"

    def destinations(self) -> tuple[tuple[str, str], ...]:
        return _POSIX_DESTINATIONS

    def status_line(self, source: Path, destination: Path) -> str:
        source_resolved = resolve_target(source)
        current = link_target(destination)
        if current is not None and current == source_resolved:
            return f"OK    {destination}"
        if destination.exists() or destination.is_symlink():
            return (
                f"BK    {destination}\n"
                f"LN    {destination} -> {source_resolved}"
            )
        return f"LN    {destination} -> {source_resolved}"

    def materialize(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
    ) -> None:
        link_one(source, destination, backup_dir)

    def materialize_config_override(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
        content: str,
    ) -> None:
        del source
        if destination.is_file() and not destination.is_symlink():
            if destination.read_text(encoding="utf-8") == content:
                return
        backup_move(destination, backup_dir)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")

    def materialize_filtered_config(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
        content: str,
    ) -> None:
        self.materialize_config_override(source, destination, backup_dir, content)

    def env_status(
        self,
        home: Path,
        environment: Mapping[str, str],
    ) -> list[str]:
        bashrc = home / ".bashrc"
        lines: list[str] = []
        if _bashrc_has(bashrc, _EXA_EXPORT):
            lines.append(f"OK    {bashrc} OPENCODE_ENABLE_EXA=1")
        else:
            lines.append(f"ENV   {bashrc} << OPENCODE_ENABLE_EXA=1")

        if _bashrc_has(bashrc, _LOCAL_BIN):
            lines.append(f"OK    {bashrc} PATH includes ~/.local/bin")
        else:
            lines.append(
                f"ENV   {bashrc} << PATH=$HOME/.local/bin:$PATH"
            )

        if _bashrc_has(bashrc, _FNM_NODE):
            lines.append(f"OK    {bashrc} PATH includes fnm node")
        else:
            node_bin = fnm_node_bin_dir(home, environment)
            if node_bin is not None:
                lines.append(f"ENV   {bashrc} << PATH={node_bin}:$PATH")
        return lines

    def setup_env(self, home: Path, environment: Mapping[str, str]) -> None:
        _setup_bashrc(home, environment)


class OpenCodeWindows:
    """Strategy Windows: copia sincronizada e env vars em HKCU (ADR-0004)."""

    def config_dir(self, home: Path) -> Path:
        return home / ".config" / "opencode"

    def destinations(self) -> tuple[tuple[str, str], ...]:
        return _WINDOWS_DESTINATIONS

    def status_line(self, source: Path, destination: Path) -> str:
        if paths_equal(source, destination):
            return f"OK    {destination}"
        if destination.exists() or destination.is_symlink():
            return (
                f"BK    {destination}\n"
                f"CP    {destination} << {source}"
            )
        return f"CP    {destination} << {source}"

    def materialize(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
    ) -> None:
        sync_path(source, destination, backup_dir)

    def materialize_config_override(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
        content: str,
    ) -> None:
        del source
        if destination.is_file() and not destination.is_symlink():
            if destination.read_text(encoding="utf-8") == content:
                return
        if destination.exists() or destination.is_symlink():
            backup_copy(destination, backup_dir)
            remove_path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")

    def materialize_filtered_config(
        self,
        source: Path,
        destination: Path,
        backup_dir: Path,
        content: str,
    ) -> None:
        self.materialize_config_override(source, destination, backup_dir, content)

    def env_status(
        self,
        home: Path,
        environment: Mapping[str, str],
    ) -> list[str]:
        if get_user_env("OPENCODE_ENABLE_EXA") == "1":
            return [r"OK    HKCU\Environment OPENCODE_ENABLE_EXA=1"]
        return [r"ENV   HKCU\Environment << OPENCODE_ENABLE_EXA=1"]

    def setup_env(self, home: Path, environment: Mapping[str, str]) -> None:
        if get_user_env("OPENCODE_ENABLE_EXA") != "1":
            set_user_env("OPENCODE_ENABLE_EXA", "1")


def _append_block(path: Path, content: str) -> None:
    existing = _read_text(path)
    separator = "" if not existing or existing.endswith("\n\n") else "\n"
    updated = f"{existing}{separator}{content.rstrip()}\n"
    if updated != existing:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(updated, encoding="utf-8")


def _bashrc_has(path: Path, pattern: str) -> bool:
    return bool(re.search(pattern, _read_text(path), flags=re.MULTILINE))


def _remove_legacy_test_library_block(path: Path) -> None:
    existing = _read_text(path)
    updated = re.sub(
        r"^# opencode-config: bibliotecas do [A-Za-z0-9_-]+[ \t]*\n"
        r"^export [A-Z0-9_]+_LIB_PATH="
        r'"\$HOME/\.local/lib/[A-Za-z0-9_-]+"[ \t]*\n?',
        "",
        existing,
        flags=re.MULTILINE,
    )
    updated = re.sub(
        r"^# opencode-config: bin(?:arios|ários) locais \([^)\r\n]*\)[ \t]*\n?",
        "",
        updated,
        flags=re.MULTILINE,
    )
    if updated != existing:
        path.write_text(updated, encoding="utf-8")


def _setup_bashrc(home: Path, environment: Mapping[str, str]) -> None:
    bashrc = home / ".bashrc"
    _remove_legacy_test_library_block(bashrc)

    if not _bashrc_has(bashrc, _EXA_EXPORT):
        _append_block(
            bashrc,
            "# opencode-config: websearch (Exa AI)\n"
            "export OPENCODE_ENABLE_EXA=1",
        )

    if not _bashrc_has(bashrc, _LOCAL_BIN):
        _append_block(
            bashrc,
            "# opencode-config: binarios locais\n"
            'export PATH="$HOME/.local/bin:$PATH"',
        )

    if not _bashrc_has(bashrc, _FNM_NODE):
        node_bin = fnm_node_bin_dir(home, environment)
        if node_bin is not None:
            _append_block(
                bashrc,
                "# opencode-config: node (fnm) - path estatico para shells "
                "nao-interativos\n"
                f'export PATH="{node_bin}:$PATH"',
            )


class OpenCodeAdapter:
    """Aplica a configuracao global do OpenCode delegando a strategy."""

    def __init__(self, strategy: OpenCodeEnvStrategy) -> None:
        self.strategy = strategy

    @property
    def name(self) -> str:
        return "opencode"

    def installed(self, environment: EnvironmentKind) -> bool:
        return shutil.which("opencode") is not None

    def apply(self, repository: Path, options: ApplyOptions) -> None:
        strategy = self.strategy
        output, error = options.resolve_streams()
        write = (
            (lambda message: output.write(f"{message}\n"))
            if not options.quiet
            else (lambda _message: None)
        )

        home = options.home.expanduser().resolve()
        resolved_repository = repository.expanduser().resolve()
        config_dir = strategy.config_dir(home)
        backup_name = options.timestamp or datetime.now().strftime(
            "%Y%m%d-%H%M%S"
        )
        backup_dir = home / ".config" / "opencode-backup" / backup_name
        ai_memory_enabled = (
            is_ai_memory_provisioned(home)
            if options.ai_memory_enabled is None
            else options.ai_memory_enabled
        )
        ai_memory_url = options.ai_memory_url or ai_memory_mcp_url(home)

        _print_plan(
            resolved_repository,
            home,
            config_dir,
            backup_dir,
            strategy,
            ai_memory_enabled,
            ai_memory_url,
            write,
        )
        _confirm(options.assume_yes, sys.stdin, output, error)

        write("Aplicando...")
        config_dir.mkdir(parents=True, exist_ok=True)
        review_scripts_available = _review_script_pair_available(
            resolved_repository
        )
        if not review_scripts_available:
            write("AVISO scripts/revisao-jev.py ou rubrica não encontrado")
        for source, destination in strategy.destinations():
            source_path = resolved_repository / source
            destination_path = config_dir / destination
            if source in _OPTIONAL_DIRECTORY_SOURCES and not source_path.is_dir():
                write(f"AVISO {source} nao encontrado")
                continue
            if (
                source in _REVIEW_SCRIPT_SOURCES
                and not review_scripts_available
            ):
                continue
            # Destinos aninhados (ex.: dcp-prompts/overrides/) exigem o
            # diretorio pai antes da materializacao (copia Windows nao cria).
            destination_path.parent.mkdir(parents=True, exist_ok=True)
            if (
                destination == "opencode.json"
                and not ai_memory_enabled
                and _configuration_declares_ai_memory(source_path)
            ):
                strategy.materialize_filtered_config(
                    source_path,
                    destination_path,
                    backup_dir,
                    _configuration_without_ai_memory(source_path),
                )
            elif (
                destination == "opencode.json"
                and ai_memory_enabled
                and ai_memory_url != AI_MEMORY_MCP_URL
                and _configuration_declares_ai_memory(source_path)
            ):
                source_content = source_path.read_text(encoding="utf-8")
                strategy.materialize_config_override(
                    source_path,
                    destination_path,
                    backup_dir,
                    _configuration_with_ai_memory_url(
                        source_content,
                        ai_memory_url,
                    ),
                )
            else:
                strategy.materialize(
                    source_path,
                    destination_path,
                    backup_dir,
                )
        _sync_agents_base(
            resolved_repository,
            config_dir,
            backup_dir,
            write,
        )
        strategy.setup_env(home, os.environ)
        write("Pronto.")


def _print_plan(
    repository: Path,
    home: Path,
    config_dir: Path,
    backup_dir: Path,
    strategy: OpenCodeEnvStrategy,
    ai_memory_enabled: bool,
    ai_memory_url: str,
    output: Callable[[str], None],
) -> None:
    output(f"Repo:   {repository}")
    output(f"Destino: {config_dir}")
    output(f"Backup: {backup_dir}")
    output("Plano:")

    if not config_dir.is_dir():
        output(f"MKDIR {config_dir}")

    review_scripts_available = _review_script_pair_available(repository)
    if not review_scripts_available:
        output("AVISO scripts/revisao-jev.py ou rubrica não encontrado")
    for source, destination in strategy.destinations():
        source_path = repository / source
        if (
            source in _REVIEW_SCRIPT_SOURCES
            and not review_scripts_available
        ):
            continue
        if source in _OPTIONAL_DIRECTORY_SOURCES and not source_path.is_dir():
            output(f"AVISO {source} nao encontrado")
            continue
        has_managed_config = (
            destination == "opencode.json"
            and _configuration_declares_ai_memory(source_path)
        )
        if has_managed_config and not ai_memory_enabled:
            output(
                f"CP    {config_dir / destination} "
                "(configuração filtrada: MCP ai-memory não provisionado)"
            )
        elif has_managed_config and ai_memory_url != AI_MEMORY_MCP_URL:
            output(
                f"CP    {config_dir / destination} "
                "(configuração local: endpoint MCP da bridge internal)"
            )
        else:
            output(
                strategy.status_line(
                    source_path,
                    config_dir / destination,
                )
            )

    agents_md = config_dir / "AGENTS.md"
    existing = _read_text(agents_md)
    desired = _desired_agents_content(repository, existing)
    if desired is not None:
        if existing == desired:
            output(f"OK    {agents_md}")
        else:
            base = repository / HARNESS_CONF_DIR / "AGENTS.base.md"
            output(f"CP    {agents_md} << {base}")

    for line in strategy.env_status(home, os.environ):
        output(line)


def _configuration_without_ai_memory(source: Path) -> str:
    try:
        return filter_ai_memory_config(source.read_text(encoding="utf-8"))
    except AiMemoryProvisionError as error:
        raise AdapterError(str(error)) from error


def _configuration_with_ai_memory_url(content: str, mcp_url: str) -> str:
    try:
        return configure_ai_memory_mcp_url(content, mcp_url)
    except AiMemoryProvisionError as error:
        raise AdapterError(str(error)) from error


def _configuration_declares_ai_memory(source: Path) -> bool:
    try:
        configuration = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise AdapterError(
            f"Não foi possível ler a configuração canônica {source}: {error}"
        ) from error
    servers = configuration.get("mcp") if isinstance(configuration, dict) else None
    return isinstance(servers, dict) and "ai-memory" in servers
