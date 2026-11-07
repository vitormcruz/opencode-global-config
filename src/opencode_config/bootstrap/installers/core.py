"""Instaladores zero-admin e utilitarios de download do bootstrap."""

import hashlib
import io
import os
import re
import shutil
import stat
import sys
import sysconfig
import tarfile
import tempfile
import urllib.request
import zipfile
from collections.abc import Callable, Iterable, Mapping, MutableMapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from opencode_config.lib.config import marked_block_content, update_marked_block
from opencode_config.lib.environment import EnvironmentKind
from opencode_config.lib.paths import UserSpacePaths
from opencode_config.lib.process import CommandResult, run_command
from opencode_config.lib.versions import fnm_node_bin_dir
from opencode_config.lib.windows_env import broadcast_environment_change

from ..libgomp import (
    LIBGOMP_ARCHITECTURE,
    LIBGOMP_LIBRARY_NAME,
    LIBGOMP_PACKAGE_SHA256,
    LIBGOMP_PACKAGE_URL,
    LIBGOMP_VERSION,
    runtime_directory,
    runtime_is_valid,
    write_runtime_metadata,
)

FNM_VERSION = "1.38.1"
PANDOC_VERSION = "3.11"
PORTABLE_GIT_VERSION = "2.55.0.windows.5"
CODEBASE_MEMORY_VERSION = "0.10.8"
POWERSHELL_VERSION = "7.4.6"
GRADLE_VERSION = "8.10.2"
GITLEAKS_VERSION = "8.24.2"
SHELLCHECK_VERSION = "0.10.0"
JDK_VERSION_TAG = "jdk-21.0.6%2B7"
WINDOWS_CMD_PATH_LIMIT = 8191
# O litellm, dependência do crawl4ai, baixa tabelas do GitHub ao ser
# importado; estas variáveis o mantêm nas cópias empacotadas.
LITELLM_LOCAL_ONLY_ENVIRONMENT = {
    "LITELLM_LOCAL_MODEL_COST_MAP": "True",
    "LITELLM_LOCAL_ANTHROPIC_BETA_HEADERS": "True",
}

# SHA-256 fixados dos releases portaveis. Fontes dos valores:
# - Gradle: services.gradle.org/distributions/gradle-8.10.2-bin.zip.sha256
# - PowerShell: hashes.sha256 anexado ao release v7.4.6 (GitHub)
# - gitleaks: gitleaks_8.24.2_checksums.txt anexado ao release v8.24.2
# - JDK: arquivo .sha256.txt do release jdk-21.0.6+7 (temurin21-binaries)
# - ShellCheck: release v0.10.0 nao publica checksum; SHA-256 calculado do
#   asset oficial shellcheck-v0.10.0.zip (GitHub Releases, 2026-09-17)
GRADLE_SHA256 = "31c55713e40233a8303827ceb42ca48a47267a0ad4bab9177123121e71524c26"
POWERSHELL_SHA256_LINUX = (
    "6f6015203c47806c5cc444c19d8ed019695e610fbd948154264bf9ca8e157561"
)
POWERSHELL_SHA256_WINDOWS = (
    "ed49ce5adb2162cc4a835d740486be729ba904627cca71fcb6c2b95be11b993d"
)
GITLEAKS_SHA256_LINUX = (
    "fa0500f6b7e41d28791ebc680f5dd9899cd42b58629218a5f041efa899151a8e"
)
GITLEAKS_SHA256_WINDOWS = (
    "cc47fdc0364964e2d346fbbcbe4cc87f34d490b2647508fb05930d0ec2fbff07"
)
SHELLCHECK_SHA256_WINDOWS = (
    "eb6cd53a54ea97a56540e9d296ce7e2fa68715aa507ff23574646c1e12b2e143"
)
JDK_SHA256_LINUX = (
    "a2650fba422283fbed20d936ce5d2a52906a5414ec17b2f7676dddb87201dbae"
)
JDK_SHA256_WINDOWS = (
    "897c8eebb0f85a99ccecbd482ebae9a45d88c19d6077054f6529ebab49b6d259"
)
AWS_LINUX_INSTALL_URL = "https://awscli.amazonaws.com/v2/install.sh"
AWS_WINDOWS_INSTALL_URL = "https://awscli.amazonaws.com/v2/install.ps1"
INSTALL_COMMAND_TIMEOUT_SECONDS = 1800


class InstallerError(RuntimeError):
    """Erro acionavel durante uma instalacao user-space."""


@dataclass
class InstallContext:
    """Contexto explicito compartilhado pelos instaladores."""

    environment: EnvironmentKind
    paths: UserSpacePaths
    repo_root: Path | None = None
    profile_path: Path | None = None
    current_environment: MutableMapping[str, str] = field(
        default_factory=lambda: dict(os.environ)
    )
    persist_paths: bool = True


@dataclass(frozen=True)
class InstallResult:
    """Resultado de uma tentativa de instalacao."""

    name: str
    success: bool
    changed: bool
    message: str = ""
    error: str = ""


Runner = Callable[..., CommandResult]
Fetcher = Callable[[str, Path], None]
DependencyInstaller = Callable[[InstallContext], InstallResult]


def _path_separator(environment: EnvironmentKind) -> str:
    return ";" if environment is EnvironmentKind.WINDOWS else ":"


def _path_value(environ: Mapping[str, str]) -> str:
    """Retorna PATH sem depender da capitalização usada pelo sistema."""

    return next(
        (
            value
            for name, value in environ.items()
            if name.casefold() == "path"
        ),
        "",
    )


def _same_path(
    first: str,
    second: str,
    environment: EnvironmentKind,
) -> bool:
    if environment is EnvironmentKind.WINDOWS:
        return first.casefold() == second.casefold()
    return first == second


def _is_isolated_test_path(path: str) -> bool:
    normalized = path.replace("\\", "/").casefold()
    return "pytest-of-" in normalized and "/.isolated-home/" in normalized


def _windows_user_path_entries(
    current: object,
    target: str,
) -> tuple[list[str], bool]:
    target_is_isolated = _is_isolated_test_path(target)
    entries: list[str] = []
    seen: set[str] = set()

    if not target_is_isolated:
        entries.append(target)
        seen.add(target.casefold())

    for entry in str(current).split(";"):
        if not entry or _is_isolated_test_path(entry):
            continue
        normalized = entry.casefold()
        if normalized in seen:
            continue
        seen.add(normalized)
        entries.append(entry)

    return entries, not target_is_isolated


def _fit_windows_user_path(
    entries: list[str],
    *,
    preserve_first: bool,
) -> list[str]:
    if len(";".join(entries)) <= WINDOWS_CMD_PATH_LIMIT:
        return entries

    fitted = [
        entry
        for index, entry in enumerate(entries)
        if (preserve_first and index == 0)
        or os.path.isdir(os.path.expandvars(entry))
    ]
    if len(";".join(fitted)) > WINDOWS_CMD_PATH_LIMIT:
        raise InstallerError(
            "O PATH do usuário continua acima do limite de "
            f"{WINDOWS_CMD_PATH_LIMIT} caracteres do cmd.exe."
        )
    return fitted


def _persist_windows_user_path(target: str) -> None:
    """Persiste um caminho válido no PATH do usuário sem exigir elevação."""

    if os.name != "nt":
        return

    import winreg

    access = winreg.KEY_QUERY_VALUE | winreg.KEY_SET_VALUE
    with winreg.CreateKeyEx(
        winreg.HKEY_CURRENT_USER,
        "Environment",
        0,
        access,
    ) as key:
        try:
            current, value_type = winreg.QueryValueEx(key, "Path")
        except FileNotFoundError:
            current = ""
            value_type = winreg.REG_EXPAND_SZ

        entries, preserve_first = _windows_user_path_entries(current, target)
        entries = _fit_windows_user_path(
            entries,
            preserve_first=preserve_first,
        )
        persisted = ";".join(entries)
        if persisted == str(current):
            return

        winreg.SetValueEx(
            key,
            "Path",
            0,
            value_type,
            persisted,
        )

    broadcast_environment_change()


def ensure_env_var(
    name: str,
    value: str,
    *,
    environment_kind: EnvironmentKind,
    profile_path: Path | None = None,
    persist: bool = True,
) -> None:
    """Persiste uma variavel de ambiente do bootstrap para shells novos.

    Com profile_path, grava um bloco marcado ``bootstrap-env-<NOME>`` por
    variavel (idempotente, mesmo mecanismo do PATH) no formato do SO. No
    Windows, quando ``persist``
    esta ativo e o SO e Windows de fato, grava tambem em HKCU\\Environment
    com broadcast. Sem profile_path, nada e escrito.
    """

    content: str
    if environment_kind is EnvironmentKind.WINDOWS:
        content = f'$env:{name} = "{value}"'
        if persist and os.name == "nt":
            from opencode_config.lib.windows_env import set_user_env

            set_user_env(name, value)
    else:
        content = f'export {name}="{value}"'

    if profile_path is not None:
        update_marked_block(profile_path, f"bootstrap-env-{name}", content)


def ensure_path_entry(
    path: Path,
    *,
    environment_kind: EnvironmentKind,
    profile_path: Path | None = None,
    environ: MutableMapping[str, str] | None = None,
    persist: bool = True,
) -> None:
    """Adiciona um diretorio ao PATH atual e ao perfil, uma unica vez."""

    target = str(path)
    variables = os.environ if environ is None else environ
    separator = _path_separator(environment_kind)
    path_key = next(
        (
            name
            for name in variables
            if name.casefold() == "path"
        ),
        "PATH",
    )
    entries = [
        entry for entry in variables.get(path_key, "").split(separator) if entry
    ]
    if not any(
        _same_path(entry, target, environment_kind)
        for entry in entries
    ):
        variables[path_key] = separator.join([target, *entries])
    for name in list(variables):
        if name.casefold() == "path" and name != path_key:
            del variables[name]

    if persist and environment_kind is EnvironmentKind.WINDOWS:
        _persist_windows_user_path(target)

    if profile_path is None:
        return

    if environment_kind is EnvironmentKind.WINDOWS:
        content = f'$env:Path = "{target};$env:Path"'
    else:
        # O bloco e compartilhado por todas as ferramentas portateis:
        # sobrescrever com uma unica linha apagaria as entradas das
        # demais e as faria "sumir" do PATH no shell novo. O bloco
        # acumula, mantendo a ordem de insercao e sem duplicar.
        existing_entries = re.findall(
            r'^export PATH="([^"]+):\$PATH"$',
            marked_block_content(profile_path, "bootstrap-path"),
            flags=re.MULTILINE,
        )
        ordered_entries = [
            entry
            for entry in existing_entries
            if not _same_path(entry, target, environment_kind)
        ]
        ordered_entries.append(target)
        content = "\n".join(
            f'export PATH="{entry}:$PATH"' for entry in ordered_entries
        )
    update_marked_block(profile_path, "bootstrap-path", content)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _fetch_url(url: str, destination: Path) -> None:
    # nosec B310 - URL fixada no codigo dos instaladores (https); o conteudo
    # baixado ainda passa por checksum SHA-256 obrigatorio antes de ser usado.
    with urllib.request.urlopen(url) as response, destination.open("wb") as target:  # nosec B310
        shutil.copyfileobj(response, target)


def download_file(
    url: str,
    destination: Path,
    *,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> Path:
    """Baixa um arquivo localmente e verifica SHA-256 quando informado."""

    destination.parent.mkdir(parents=True, exist_ok=True)
    if url.startswith("file://"):
        shutil.copyfile(url[7:], destination)
    elif Path(url).is_file():
        shutil.copyfile(url, destination)
    else:
        (fetcher or _fetch_url)(url, destination)

    if expected_sha256 is not None:
        actual_sha256 = _sha256(destination)
        if actual_sha256.lower() != expected_sha256.lower():
            destination.unlink(missing_ok=True)
            raise InstallerError(
                "SHA256 divergente: "
                f"esperado {expected_sha256}, encontrado {actual_sha256}"
            )
    return destination


def _safe_extract_path(root: Path, member_name: str) -> Path:
    destination = (root / member_name).resolve()
    resolved_root = root.resolve()
    if destination != resolved_root and resolved_root not in destination.parents:
        raise InstallerError(f"Arquivo fora do destino de extracao: {member_name}")
    return destination


def _extract_archive(archive: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    if zipfile.is_zipfile(archive):
        with zipfile.ZipFile(archive) as source:
            for member in source.infolist():
                target = _safe_extract_path(destination, member.filename)
                if member.is_dir():
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                with source.open(member) as input_file, target.open("wb") as output:
                    shutil.copyfileobj(input_file, output)
        return

    if tarfile.is_tarfile(archive):
        with tarfile.open(archive) as source:
            for member in source.getmembers():
                target = _safe_extract_path(destination, member.name)
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                    continue
                if member.issym():
                    _extract_tar_symlink(destination, member, target)
                    continue
                if not member.isfile():
                    raise InstallerError(
                        f"Tipo de arquivo nao suportado no arquivo: {member.name}"
                    )
                target.parent.mkdir(parents=True, exist_ok=True)
                input_file = source.extractfile(member)
                if input_file is None:
                    raise InstallerError(f"Falha ao extrair: {member.name}")
                with input_file, target.open("wb") as output:
                    shutil.copyfileobj(input_file, output)
                # O JDK depende de todos os executaveis declarados no tar
                # (bin/*, lib/jspawnhelper); a copia com "wb" os grava com a
                # umask, entao repete exatamente os bits de execucao que o
                # proprio tar declara, sem inventar +x.
                executable_bits = member.mode & 0o111
                if executable_bits:
                    target.chmod(target.stat().st_mode | executable_bits)
        return

    raise InstallerError(f"Formato de arquivo nao suportado: {archive.name}")


def _extract_tar_symlink(
    destination: Path,
    member: tarfile.TarInfo,
    target: Path,
) -> None:
    """Cria um symlink do tarball apenas se o destino ficar dentro da extracao."""

    resolved_root = destination.resolve()
    link_target = (target.parent / member.linkname).resolve()
    if link_target != resolved_root and resolved_root not in link_target.parents:
        raise InstallerError(
            f"Symlink fora do destino de extracao: {member.name} -> "
            f"{member.linkname}"
        )
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.is_symlink() or target.exists():
        target.unlink()
    target.symlink_to(member.linkname)


def _read_deb_members(package: Path) -> dict[str, bytes]:
    """Read ar members from a Debian package using only the stdlib."""

    payload = package.read_bytes()
    if not payload.startswith(b"!<arch>\n"):
        raise InstallerError("pacote libgomp nao e um arquivo Debian valido")
    members: dict[str, bytes] = {}
    offset = 8
    while offset < len(payload):
        header = payload[offset : offset + 60]
        if len(header) != 60 or header[58:60] != b"`\n":
            raise InstallerError("cabecalho ar invalido no pacote libgomp")
        name = header[:16].decode("ascii").strip().rstrip("/")
        try:
            size = int(header[48:58].decode("ascii").strip())
        except ValueError as error:
            raise InstallerError("tamanho invalido no pacote libgomp") from error
        start = offset + 60
        end = start + size
        if end > len(payload):
            raise InstallerError("membro truncado no pacote libgomp")
        members[name] = payload[start:end]
        offset = end + (size % 2)
    return members


def _deb_control_fields(control_archive: bytes) -> dict[str, str]:
    with tarfile.open(fileobj=io.BytesIO(control_archive), mode="r:*") as archive:
        control = next(
            (
                member
                for member in archive.getmembers()
                if member.isfile() and member.name.rsplit("/", 1)[-1] == "control"
            ),
            None,
        )
        if control is None:
            raise InstallerError("controle ausente no pacote libgomp")
        source = archive.extractfile(control)
        if source is None:
            raise InstallerError("nao foi possivel ler o controle do libgomp")
        fields: dict[str, str] = {}
        for line in source.read().decode("utf-8").splitlines():
            if ":" in line:
                name, value = line.split(":", 1)
                fields[name.strip()] = value.strip()
        return fields


def _extract_libgomp_from_deb(package: Path, destination: Path) -> None:
    members = _read_deb_members(package)
    control_name = next(
        (name for name in members if name.startswith("control.tar")),
        None,
    )
    data_name = next((name for name in members if name.startswith("data.tar")), None)
    if control_name is None or data_name is None:
        raise InstallerError("controle ou dados ausentes no pacote libgomp")
    fields = _deb_control_fields(members[control_name])
    if (
        fields.get("Package") != "libgomp1"
        or fields.get("Version") != LIBGOMP_VERSION
        or fields.get("Architecture") != LIBGOMP_ARCHITECTURE
    ):
        raise InstallerError(
            "metadados inesperados no pacote libgomp: "
            f"{fields.get('Package')} {fields.get('Version')} "
            f"{fields.get('Architecture')}"
        )
    with tarfile.open(
        fileobj=io.BytesIO(members[data_name]),
        mode="r:*",
    ) as archive:
        source_member = next(
            (
                member
                for member in archive.getmembers()
                if member.isfile() and member.name.endswith(
                    f"/{LIBGOMP_LIBRARY_NAME}"
                )
            ),
            None,
        )
        if source_member is None:
            raise InstallerError(
                f"{LIBGOMP_LIBRARY_NAME} ausente no pacote libgomp"
            )
        source = archive.extractfile(source_member)
        if source is None:
            raise InstallerError("nao foi possivel extrair libgomp.so.1")
        destination.mkdir(parents=True, exist_ok=True)
        library = destination / LIBGOMP_LIBRARY_NAME
        with source, library.open("wb") as output:
            shutil.copyfileobj(source, output)
        _make_executable(library)
    (destination / "libgomp.so.1").symlink_to(LIBGOMP_LIBRARY_NAME)
    write_runtime_metadata(destination)


def install_libgomp_runtime(
    context: InstallContext,
    *,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    """Provision the fixed x86_64 libgomp copy without touching system paths."""

    if context.environment not in {EnvironmentKind.LINUX, EnvironmentKind.WSL}:
        return InstallResult(
            name="libgomp-runtime",
            success=True,
            changed=False,
            message="runtime libgomp nao se aplica ao Windows",
        )
    home = context.paths.home
    if runtime_is_valid(home):
        return InstallResult(
            name="libgomp-runtime",
            success=True,
            changed=False,
            message=f"runtime libgomp ja valida em {runtime_directory(home)}",
        )
    runtime_root = runtime_directory(home).parent
    runtime_root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix=".libgomp-install-",
        dir=runtime_root,
    ) as temporary:
        package = Path(temporary) / "libgomp.deb"
        extracted = Path(temporary) / "runtime"
        download_file(
            LIBGOMP_PACKAGE_URL,
            package,
            expected_sha256=LIBGOMP_PACKAGE_SHA256,
            fetcher=fetcher,
        )
        _extract_libgomp_from_deb(package, extracted)
        target = runtime_directory(home)
        if target.exists():
            shutil.rmtree(target)
        os.replace(extracted, target)
    if not runtime_is_valid(home):
        shutil.rmtree(target, ignore_errors=True)
        raise InstallerError(
            "runtime libgomp extraida, mas falhou a validacao ELF/SHA-256"
        )
    return InstallResult(
        name="libgomp-runtime",
        success=True,
        changed=True,
        message=f"runtime libgomp instalada em {target}",
    )


def _find_file(root: Path, names: Iterable[str]) -> Path:
    candidates = set(names)
    for path in root.rglob("*"):
        if path.is_file() and path.name in candidates:
            return path
    raise InstallerError(
        f"Nenhum dos arquivos esperados foi encontrado em {root}: "
        f"{', '.join(sorted(candidates))}"
    )


def _make_executable(path: Path) -> None:
    if os.name != "nt":
        path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP)


def jdk_installation_is_broken(java_home: Path) -> bool:
    """Detecta instalacao do JDK user-space sem execucao no jspawnhelper.

    Sem esse bit, todo fork de JVM falha (gradle spawnando workers,
    javac com forks); o binario ``java`` roda e mascara a quebra.
    Instalacao ausente ou layout sem ``lib/jspawnhelper`` nao e quebra.
    """

    if os.name == "nt":
        return False
    jspawn_helper = java_home / "lib" / "jspawnhelper"
    if not jspawn_helper.is_file():
        return False
    return not (jspawn_helper.stat().st_mode & 0o111)


def _execute(
    context: InstallContext,
    command: Iterable[str | os.PathLike[str]],
    *,
    runner: Runner | None = None,
    timeout: float | None = INSTALL_COMMAND_TIMEOUT_SECONDS,
    extra_env: Mapping[str, str] | None = None,
) -> CommandResult:
    args = [os.fspath(argument) for argument in command]
    execute = run_command if runner is None else runner
    if runner is None and context.environment is EnvironmentKind.WINDOWS:
        executable = shutil.which(
            args[0],
            path=_path_value(context.current_environment),
        )
        if executable is not None:
            args[0] = executable
    env = context.current_environment
    if extra_env:
        env = {**env, **extra_env}
    try:
        result = execute(
            args,
            env=env,
            timeout=timeout,
        )
    except FileNotFoundError as error:
        raise InstallerError(f"Comando nao encontrado: {args[0]}") from error
    if result.timed_out:
        raise InstallerError(
            f"{args[0]} excedeu timeout de {timeout:g}s"
        )
    if not result.succeeded:
        detail = result.stderr or result.stdout or "comando falhou"
        raise InstallerError(f"{args[0]} falhou: {detail.strip()}")
    return result


def _result(name: str, message: str = "") -> InstallResult:
    return InstallResult(name=name, success=True, changed=True, message=message)


def _python_user_scripts_path(
    environment: EnvironmentKind,
) -> Path | None:
    if environment is not EnvironmentKind.WINDOWS:
        return None

    try:
        scripts = sysconfig.get_path("scripts", scheme="nt_user")
    except (KeyError, TypeError, ValueError):
        return None
    return Path(scripts) if scripts else None


def _pipx_bin_path(context: InstallContext) -> Path:
    configured = context.current_environment.get("PIPX_BIN_DIR")
    return Path(configured) if configured else context.paths.pipx_bin


def _ensure_pipx_bin_path(context: InstallContext) -> Path:
    path = _pipx_bin_path(context)
    ensure_path_entry(
        path,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    return path


def _require_pipx_entrypoint(
    context: InstallContext,
    command_name: str,
    pipx_bin: Path,
) -> None:
    if shutil.which(
        command_name,
        path=_path_value(context.current_environment),
    ) is None:
        raise InstallerError(
            f"{command_name} nao foi exposto pelo pipx em {pipx_bin}"
        )


def install_pipx(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    """Instala pipx com o interpretador que executa o bootstrap."""

    context.paths.bin_dir.mkdir(parents=True, exist_ok=True)
    _execute(
        context,
        [sys.executable, "-m", "pip", "install", "--user", "pipx"],
        runner=runner,
    )
    user_scripts = _python_user_scripts_path(context.environment)
    if user_scripts is not None:
        ensure_path_entry(
            user_scripts,
            environment_kind=context.environment,
            profile_path=context.profile_path,
            environ=context.current_environment,
            persist=context.persist_paths,
        )
    _ensure_pipx_bin_path(context)
    ensure_path_entry(
        context.paths.bin_dir,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    if shutil.which(
        "pipx",
        path=_path_value(context.current_environment),
    ) is None:
        raise InstallerError(
            "pipx foi instalado, mas o executavel nao ficou disponivel "
            "no PATH do bootstrap"
        )
    return _result("pipx", "pipx instalado em user-space")


def _install_pipx_app(
    context: InstallContext,
    package: str,
    command_name: str,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    pipx_bin = _ensure_pipx_bin_path(context)
    _execute(
        context,
        ["pipx", "install", "--force", package],
        runner=runner,
    )
    _require_pipx_entrypoint(context, command_name, pipx_bin)
    return _result(command_name, f"{package} instalado via pipx")


def install_ruff(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    return _install_pipx_app(context, "ruff", "ruff", runner=runner)


def install_shellcheck(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
    runner: Runner | None = None,
) -> InstallResult:
    if context.environment is EnvironmentKind.WINDOWS:
        return _install_user_archive(
            context,
            name="shellcheck",
            url=url or (
                "https://github.com/koalaman/shellcheck/releases/download/"
                f"v{SHELLCHECK_VERSION}/shellcheck-v{SHELLCHECK_VERSION}.zip"
            ),
            executable_names={"shellcheck", "shellcheck.exe"},
            expected_sha256=(
                SHELLCHECK_SHA256_WINDOWS
                if expected_sha256 is None
                else expected_sha256
            ),
            fetcher=fetcher,
        )
    return _install_pipx_app(
        context,
        "shellcheck-py",
        "shellcheck",
        runner=runner,
    )


def install_pip_audit(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    return _install_pipx_app(context, "pip-audit", "pip-audit", runner=runner)


def install_bandit(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    return _install_pipx_app(context, "bandit", "bandit", runner=runner)


def _install_user_archive(
    context: InstallContext,
    *,
    name: str,
    url: str | None,
    executable_names: set[str],
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
    fallback_urls: Sequence[str] = (),
) -> InstallResult:
    """Instala um pacote portatil completo dentro do cache do usuario.

    Quando ``url`` nao resolve (rede bloqueada, artefato corrompido), tenta
    as ``fallback_urls`` em ordem. O checksum obrigatorio (``expected_sha256``)
    vale para todas as origens; nenhuma origem e aceita sem validar.
    """

    candidates: Sequence[str] = (
        (url, *fallback_urls) if url is not None else fallback_urls
    )
    with tempfile.TemporaryDirectory(prefix=f"opencode-{name}-") as temporary:
        temporary_root = Path(temporary)
        extracted = temporary_root / "extract"
        archive: Path | None = None
        errors: list[str] = []
        for candidate in candidates:
            attempt = temporary_root / (Path(candidate).name or "archive")
            try:
                download_file(
                    candidate,
                    attempt,
                    expected_sha256=expected_sha256,
                    fetcher=fetcher,
                )
            except (InstallerError, OSError) as error:
                errors.append(f"{candidate}: {error}")
                continue
            archive = attempt
            break
        if archive is None:
            detail = "; ".join(errors) if errors else "nenhuma origem informada"
            raise InstallerError(
                f"Falha ao obter {name} de todas as origens: {detail}"
            )
        _extract_archive(archive, extracted)
        executable = _find_file(extracted, executable_names)
        package_root = executable.parent.parent if executable.parent.name == "bin" else executable.parent
        destination = context.paths.data_dir / name
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(package_root, destination)

    installed_executable = _find_file(destination, executable_names)
    _make_executable(installed_executable)
    ensure_path_entry(
        installed_executable.parent,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    return _result(name, f"{name} instalado em {destination}")


def _portable_url(
    context: InstallContext,
    *,
    linux_template: str,
    windows_template: str,
) -> str:
    template = (
        windows_template
        if context.environment is EnvironmentKind.WINDOWS
        else linux_template
    )
    return template.format(
        powershell_version=POWERSHELL_VERSION,
        gradle_version=GRADLE_VERSION,
        gitleaks_version=GITLEAKS_VERSION,
    )


def install_pwsh(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    windows = context.environment is EnvironmentKind.WINDOWS
    archive_url = url or _portable_url(
        context,
        linux_template=(
            "https://github.com/PowerShell/PowerShell/releases/download/"
            "v{powershell_version}/powershell-{powershell_version}-linux-x64.tar.gz"
        ),
        windows_template=(
            "https://github.com/PowerShell/PowerShell/releases/download/"
            "v{powershell_version}/PowerShell-{powershell_version}-win-x64.zip"
        ),
    )
    return _install_user_archive(
        context,
        name="pwsh",
        url=archive_url,
        executable_names={"pwsh", "pwsh.exe"},
        expected_sha256=(
            expected_sha256
            if expected_sha256 is not None
            else (
                POWERSHELL_SHA256_WINDOWS
                if windows
                else POWERSHELL_SHA256_LINUX
            )
        ),
        fetcher=fetcher,
    )


def install_psscriptanalyzer(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    _execute(
        context,
        [
            "pwsh",
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            (
                "Install-Module PSScriptAnalyzer -Scope CurrentUser "
                "-Force -AllowClobber"
            ),
        ],
        runner=runner,
    )
    _execute(
        context,
        [
            "pwsh",
            "-NoProfile",
            "-NonInteractive",
            "-Command",
            "Import-Module PSScriptAnalyzer",
        ],
        runner=runner,
    )
    return _result("PSScriptAnalyzer", "PSScriptAnalyzer instalado no escopo do usuario")


def install_java(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    windows = context.environment is EnvironmentKind.WINDOWS
    if url is not None:
        primary, fallbacks = url, ()
    else:
        primary = (
            "https://api.adoptium.net/v3/binary/version/"
            f"{JDK_VERSION_TAG}/windows/x64/jdk/hotspot/normal/eclipse"
            if windows
            else "https://api.adoptium.net/v3/binary/version/"
            f"{JDK_VERSION_TAG}/linux/x64/jdk/hotspot/normal/eclipse"
        )
        # O espelho GitHub da Adoptium serve o MESMO artefato do primary e o
        # checksum fixado do repo vale para os dois; redes locais que bloqueiam
        # api.adoptium.net para urllib caem aqui (403/404 no redirect).
        artifact = (
            "OpenJDK21U-jdk_x64_windows_hotspot_21.0.6_7.zip"
            if windows
            else "OpenJDK21U-jdk_x64_linux_hotspot_21.0.6_7.tar.gz"
        )
        fallbacks = (
            "https://github.com/adoptium/temurin21-binaries/releases/download/"
            f"{JDK_VERSION_TAG}/{artifact}",
        )
    result = _install_user_archive(
        context,
        name="jdk",
        url=primary,
        executable_names={"java", "java.exe"},
        expected_sha256=(
            expected_sha256
            if expected_sha256 is not None
            else (JDK_SHA256_WINDOWS if windows else JDK_SHA256_LINUX)
        ),
        fetcher=fetcher,
        fallback_urls=fallbacks,
    )
    java_home = str(context.paths.data_dir / "jdk")
    context.current_environment["JAVA_HOME"] = java_home
    ensure_env_var(
        "JAVA_HOME",
        java_home,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        persist=context.persist_paths,
    )
    return result


def install_gradle(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    archive_url = url or (
        "https://services.gradle.org/distributions/"
        f"gradle-{GRADLE_VERSION}-bin.zip"
    )
    return _install_user_archive(
        context,
        name="gradle",
        url=archive_url,
        executable_names={"gradle", "gradle.bat"},
        expected_sha256=GRADLE_SHA256 if expected_sha256 is None else expected_sha256,
        fetcher=fetcher,
    )


def install_gitleaks(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    windows = context.environment is EnvironmentKind.WINDOWS
    archive_url = url or _portable_url(
        context,
        linux_template=(
            "https://github.com/gitleaks/gitleaks/releases/download/"
            "v{gitleaks_version}/gitleaks_{gitleaks_version}_linux_x64.tar.gz"
        ),
        windows_template=(
            "https://github.com/gitleaks/gitleaks/releases/download/"
            "v{gitleaks_version}/gitleaks_{gitleaks_version}_windows_x64.zip"
        ),
    )
    return _install_user_archive(
        context,
        name="gitleaks",
        url=archive_url,
        executable_names={"gitleaks", "gitleaks.exe"},
        expected_sha256=(
            expected_sha256
            if expected_sha256 is not None
            else (GITLEAKS_SHA256_WINDOWS if windows else GITLEAKS_SHA256_LINUX)
        ),
        fetcher=fetcher,
    )


def install_docling(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    return _install_pipx_app(context, "docling", "docling", runner=runner)


def install_crwl(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    pipx_bin = _ensure_pipx_bin_path(context)
    result = _install_pipx_app(context, "crawl4ai", "crwl", runner=runner)
    _require_pipx_entrypoint(context, "crawl4ai-setup", pipx_bin)
    setup = _execute(context, ["crawl4ai-setup"], runner=runner)
    setup_output = f"{setup.stdout}\n{setup.stderr}"
    if "failed to install browsers" in setup_output.casefold():
        raise InstallerError(
            "crawl4ai-setup declarou falha na instalacao dos browsers: "
            f"{setup_output.strip()}"
        )
    return InstallResult(
        name=result.name,
        success=True,
        changed=True,
        message="crawl4ai instalado e browser preparado",
    )


def ensure_crwl_environment(context: InstallContext) -> None:
    """Mantem o litellm do crawl4ai fora da internet (idempotente)."""

    for name, value in LITELLM_LOCAL_ONLY_ENVIRONMENT.items():
        context.current_environment[name] = value
        ensure_env_var(
            name,
            value,
            environment_kind=context.environment,
            profile_path=context.profile_path,
            persist=context.persist_paths,
        )


def install_npm_global(
    context: InstallContext,
    package: str,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    prefix = (
        context.paths.npm_bin
        if context.environment is EnvironmentKind.WINDOWS
        else context.paths.npm_bin.parent
    )
    prefix.mkdir(parents=True, exist_ok=True)
    _execute(
        context,
        [
            "npm",
            "install",
            "--global",
            "--prefix",
            str(prefix),
            package,
        ],
        runner=runner,
    )
    ensure_path_entry(
        context.paths.npm_bin,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    return _result(package, f"{package} instalado no prefix user-space")


def install_codebase_memory(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    result = install_npm_global(
        context,
        f"codebase-memory-mcp@{CODEBASE_MEMORY_VERSION}",
        runner=runner,
    )
    _execute(
        context,
        ["codebase-memory-mcp", "config", "set", "auto_index", "true"],
        runner=runner,
    )
    return InstallResult(
        name="codebase-memory-mcp",
        success=True,
        changed=True,
        message=f"{result.message}; auto-index habilitado",
    )


def install_opencode_config(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    """Instala os entry points deste repositorio via pipx."""

    if context.repo_root is None:
        raise InstallerError("Raiz do repositorio necessaria para instalar o pacote")

    pipx_bin = _ensure_pipx_bin_path(context)
    _execute(
        context,
        [
            "pipx",
            "install",
            "--force",
            "--editable",
            context.repo_root,
        ],
        runner=runner,
    )
    _require_pipx_entrypoint(context, "opencode-config-check", pipx_bin)
    return _result(
        "opencode-config",
        "entry points do repositorio instalados via pipx",
    )


def install_copilot(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    result = install_npm_global(
        context,
        "@github/copilot",
        runner=runner,
    )
    copilot_path = _path_value(context.current_environment)
    if shutil.which("copilot", path=copilot_path) is None:
        raise InstallerError(
            f"copilot nao foi exposto pelo npm em {context.paths.npm_bin}"
        )
    return InstallResult(
        name="copilot",
        success=True,
        changed=result.changed,
        message="Copilot CLI instalado no prefix user-space",
    )


def install_fnm(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    """Instala o binario fnm no diretorio binario user-space."""

    archive_url = url or (
        "https://github.com/Schniz/fnm/releases/download/"
        f"v{FNM_VERSION}/fnm-windows.zip"
        if context.environment is EnvironmentKind.WINDOWS
        else "https://github.com/Schniz/fnm/releases/download/"
        f"v{FNM_VERSION}/fnm-linux.zip"
    )
    with tempfile.TemporaryDirectory(prefix="opencode-fnm-") as temporary:
        archive = Path(temporary) / "fnm.zip"
        extracted = Path(temporary) / "extract"
        download_file(
            archive_url,
            archive,
            expected_sha256=expected_sha256,
            fetcher=fetcher,
        )
        _extract_archive(archive, extracted)
        source = _find_file(extracted, {"fnm", "fnm.exe"})
        context.paths.bin_dir.mkdir(parents=True, exist_ok=True)
        destination = context.paths.bin_dir / source.name
        shutil.copyfile(source, destination)
        _make_executable(destination)
    ensure_path_entry(
        context.paths.bin_dir,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    return _result("fnm", f"fnm instalado em {context.paths.bin_dir}")


def install_node(
    context: InstallContext,
    *,
    fnm_url: str | None = None,
    fnm_expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
    runner: Runner | None = None,
) -> InstallResult:
    if shutil.which(
        "fnm",
        path=_path_value(context.current_environment),
    ) is None:
        install_fnm(
            context,
            url=fnm_url,
            expected_sha256=fnm_expected_sha256,
            fetcher=fetcher,
        )
    _execute(context, ["fnm", "install", "22"], runner=runner)
    node_bin = fnm_node_bin_dir(
        context.paths.home,
        context.current_environment,
        major=22,
    )
    if node_bin is None:
        raise InstallerError("fnm nao expoe o diretorio bin do Node.js 22")
    ensure_path_entry(
        node_bin,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    return _result("node", "Node.js 22 instalado via fnm")


def _rename_install_result(
    result: InstallResult,
    name: str,
) -> InstallResult:
    return InstallResult(
        name=name,
        success=result.success,
        changed=result.changed,
        message=result.message,
        error=result.error,
    )


def _command_available(
    context: InstallContext,
    command: str,
) -> bool:
    return shutil.which(
        command,
        path=_path_value(context.current_environment),
    ) is not None


def install_npm(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    return _install_node_entrypoint(context, "npm", runner=runner)


def install_npx(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    return _install_node_entrypoint(context, "npx", runner=runner)


def _install_node_entrypoint(
    context: InstallContext,
    command: str,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    if _command_available(context, command):
        return _result(command, f"{command} ja disponivel")

    result = _rename_install_result(
        install_node(context, runner=runner),
        command,
    )
    if not result.success:
        return result
    if _command_available(context, command):
        return result
    return InstallResult(
        name=command,
        success=False,
        changed=result.changed,
        message=result.message,
        error=f"{command} nao ficou disponivel apos instalar Node.js",
    )


def _install_binary_archive(
    context: InstallContext,
    *,
    name: str,
    url: str,
    executable_names: set[str],
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    with tempfile.TemporaryDirectory(prefix=f"opencode-{name}-") as temporary:
        archive = Path(temporary) / Path(url).name
        extracted = Path(temporary) / "extract"
        download_file(
            url,
            archive,
            expected_sha256=expected_sha256,
            fetcher=fetcher,
        )
        _extract_archive(archive, extracted)
        source = _find_file(extracted, executable_names)
        context.paths.bin_dir.mkdir(parents=True, exist_ok=True)
        destination = context.paths.bin_dir / source.name
        shutil.copyfile(source, destination)
        _make_executable(destination)
    ensure_path_entry(
        context.paths.bin_dir,
        environment_kind=context.environment,
        profile_path=context.profile_path,
        environ=context.current_environment,
        persist=context.persist_paths,
    )
    return _result(name, f"{name} instalado em {context.paths.bin_dir}")


def install_pandoc(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    archive_url = url or (
        "https://github.com/jgm/pandoc/releases/download/"
        f"{PANDOC_VERSION}/pandoc-{PANDOC_VERSION}-windows-x86_64.zip"
        if context.environment is EnvironmentKind.WINDOWS
        else "https://github.com/jgm/pandoc/releases/download/"
        f"{PANDOC_VERSION}/pandoc-{PANDOC_VERSION}-linux-amd64.tar.gz"
    )
    return _install_binary_archive(
        context,
        name="pandoc",
        url=archive_url,
        executable_names={"pandoc", "pandoc.exe"},
        expected_sha256=expected_sha256,
        fetcher=fetcher,
    )


def install_git(
    context: InstallContext,
    *,
    url: str | None = None,
    expected_sha256: str | None = None,
    runner: Runner | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    if context.environment is not EnvironmentKind.WINDOWS:
        return InstallResult(
            name="git",
            success=True,
            changed=False,
            message="Git e pre-requisito do ambiente Linux",
        )

    archive_url = url or (
        "https://github.com/git-for-windows/git/releases/download/"
        f"v{PORTABLE_GIT_VERSION}/"
        f"PortableGit-{PORTABLE_GIT_VERSION.replace('.windows.', '.')}"
        "-64-bit.7z.exe"
    )
    with tempfile.TemporaryDirectory(prefix="opencode-git-") as temporary:
        archive = Path(temporary) / Path(archive_url).name
        download_file(
            archive_url,
            archive,
            expected_sha256=expected_sha256,
            fetcher=fetcher,
        )
        install_dir = context.paths.data_dir / "PortableGit"
        install_dir.mkdir(parents=True, exist_ok=True)
        if zipfile.is_zipfile(archive) or tarfile.is_tarfile(archive):
            _extract_archive(archive, install_dir)
        else:
            _execute(
                context,
                [archive, "-y", f"-o{install_dir}"],
                runner=runner,
            )
        ensure_path_entry(
            install_dir / "cmd",
            environment_kind=context.environment,
            profile_path=context.profile_path,
            environ=context.current_environment,
            persist=context.persist_paths,
        )
    return _result("git", f"PortableGit instalado em {install_dir}")


def install_playwright(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    install_npm_global(context, "@playwright/test", runner=runner)
    _execute(
        context,
        ["npx", "--yes", "playwright", "install", "chromium"],
        runner=runner,
    )
    return _result("playwright", "Playwright e Chromium instalados")


def _venv_python_path(context: InstallContext) -> Path:
    if context.repo_root is None:
        raise InstallerError("Raiz do repositorio necessaria para usar .venv")
    python_name = "Scripts/python.exe" if (
        context.environment is EnvironmentKind.WINDOWS
    ) else "bin/python"
    return context.repo_root / ".venv" / python_name


def _venv_runs(context: InstallContext, code: str) -> bool:
    if context.repo_root is None:
        return False
    python_path = _venv_python_path(context)
    if not python_path.is_file():
        return False
    environment = {
        name: value
        for name, value in context.current_environment.items()
        if name.casefold() not in {"pythonpath", "pythonhome"}
    }
    result = run_command(
        [python_path, "-c", code],
        cwd=context.repo_root,
        env=environment,
    )
    return result.succeeded


def is_pytest_environment_ready(context: InstallContext) -> bool:
    """Verifica se a virtualenv consegue importar o pacote do repositorio."""

    return _venv_runs(context, "import opencode_config; import pytest")


def is_pytest_cov_ready(context: InstallContext) -> bool:
    """Verifica se a virtualenv do repositorio importa o pytest-cov."""

    return _venv_runs(context, "import pytest_cov")

def install_pytest(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    if context.repo_root is None:
        raise InstallerError("Raiz do repositorio necessaria para criar .venv")
    if is_pytest_environment_ready(context):
        return InstallResult(
            name="pytest",
            success=True,
            changed=False,
            message=f".venv ja configurada em {context.repo_root / '.venv'}",
        )
    venv_path = context.repo_root / ".venv"
    python_path = _venv_python_path(context)
    _execute(
        context,
        [sys.executable, "-m", "venv", venv_path],
        runner=runner,
    )
    requirements = context.repo_root / "requirements-dev.txt"
    if requirements.is_file():
        _execute(
            context,
            [python_path, "-m", "pip", "install", "-r", requirements],
            runner=runner,
        )
    _execute(
        context,
        [
            python_path,
            "-m",
            "pip",
            "install",
            "--editable",
            context.repo_root,
        ],
        runner=runner,
    )
    return _result("pytest", f".venv criada em {venv_path}")


def install_pytest_cov(
    context: InstallContext,
    *,
    runner: Runner | None = None,
) -> InstallResult:
    """Garante pytest-cov dentro da mesma virtualenv usada pela suite."""

    install_pytest(context, runner=runner)
    python_path = _venv_python_path(context)
    _execute(
        context,
        [python_path, "-m", "pip", "install", "pytest-cov"],
        runner=runner,
    )
    return _result("pytest-cov", "pytest-cov instalado na .venv do repositorio")


def install_aws_cli(
    context: InstallContext,
    *,
    target_version: str | None = None,
    current_version: str | None = None,
    script_url: str | None = None,
    expected_sha256: str | None = None,
    runner: Runner | None = None,
    fetcher: Fetcher | None = None,
) -> InstallResult:
    """Executa o instalador oficial da AWS sempre em modo user-local."""

    if target_version is not None and current_version == target_version:
        return InstallResult(
            name="aws-cli",
            success=True,
            changed=False,
            message="AWS CLI ja esta na versao alvo",
        )

    linux = context.environment is not EnvironmentKind.WINDOWS
    if linux and shutil.which(
        "unzip",
        path=_path_value(context.current_environment),
    ) is None:
        raise InstallerError(
            "unzip e pre-requisito do instalador oficial da AWS CLI v2 "
            "(ele extrai o bundle interno). Instale com o gerenciador da "
            "sua distro, por exemplo: sudo apt install unzip"
        )
    source_url = script_url or (AWS_LINUX_INSTALL_URL if linux else AWS_WINDOWS_INSTALL_URL)
    suffix = ".sh" if linux else ".ps1"
    with tempfile.TemporaryDirectory(prefix="opencode-aws-") as temporary:
        script = Path(temporary) / f"install{suffix}"
        download_file(
            source_url,
            script,
            expected_sha256=expected_sha256,
            fetcher=fetcher,
        )
        if linux:
            # O install.sh oficial (v2) aceita apenas --version, -s/--system,
            # -q/--quiet e -h/--help. O local de instalacao user-local e
            # controlado pelas variaveis de ambiente XDG_DATA_HOME (raiz; o
            # binario fica em $XDG_DATA_HOME/aws-cli) e XDG_BIN_HOME (onde os
            # symlinks aws/aws_completer sao criados). --update e aplicado
            # automaticamente quando o instalador detecta uma versao anterior.
            command: list[str | os.PathLike[str]] = [
                "bash",
                script,
                "--quiet",
            ]
            if target_version is not None:
                command.extend(["--version", target_version])
            aws_env: dict[str, str] = {
                "XDG_DATA_HOME": os.fspath(context.paths.data_dir),
                "XDG_BIN_HOME": os.fspath(context.paths.bin_dir),
            }
            _execute(context, command, runner=runner, extra_env=aws_env)
        else:
            command = [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                script,
                "-Quiet",
            ]
            if target_version is not None:
                command.extend(["-Version", target_version])
            _execute(context, command, runner=runner)

    if linux:
        ensure_path_entry(
            context.paths.bin_dir,
            environment_kind=context.environment,
            profile_path=context.profile_path,
            environ=context.current_environment,
            persist=context.persist_paths,
        )
    return _result("aws-cli", "AWS CLI instalado em user-space")


def _manual_prerequisite(name: str) -> DependencyInstaller:
    def install(_context: InstallContext) -> InstallResult:
        return InstallResult(
            name=name,
            success=False,
            changed=False,
            error=f"{name} e pre-requisito; instale manualmente",
        )

    return install


INSTALLERS: Mapping[str, DependencyInstaller] = {
    "python": _manual_prerequisite("python"),
    "node": install_node,
    "npm": install_npm,
    "npx": install_npx,
    "pipx": install_pipx,
    "crwl": install_crwl,
    "docling": install_docling,
    "codebase-memory-mcp": install_codebase_memory,
    "opencode-config": install_opencode_config,
    "copilot": install_copilot,
    "pandoc": install_pandoc,
    "git": install_git,
    "playwright": install_playwright,
    "pytest": install_pytest,
    "pytest-cov": install_pytest_cov,
    "ruff": install_ruff,
    "shellcheck": install_shellcheck,
    "pwsh": install_pwsh,
    "PSScriptAnalyzer": install_psscriptanalyzer,
    "gitleaks": install_gitleaks,
    "pip-audit": install_pip_audit,
    "bandit": install_bandit,
    "java": install_java,
    "gradle": install_gradle,
    "aws-cli": install_aws_cli,
    "libgomp-runtime": install_libgomp_runtime,
}


def install_dependencies(
    names: Iterable[str],
    context: InstallContext,
    *,
    installers: Mapping[str, DependencyInstaller] = INSTALLERS,
) -> tuple[InstallResult, ...]:
    """Instala todos os selecionados, reportando falhas sem abortar o lote."""

    results: list[InstallResult] = []
    for name in names:
        installer = installers.get(name)
        if installer is None:
            results.append(
                InstallResult(
                    name=name,
                    success=False,
                    changed=False,
                    error=f"Instalador nao registrado: {name}",
                )
            )
            continue
        try:
            results.append(installer(context))
        except (InstallerError, OSError) as error:
            results.append(
                InstallResult(
                    name=name,
                    success=False,
                    changed=False,
                    error=str(error),
                )
            )
    return tuple(results)
