"""Cria os artefatos iniciais de Diretrizes e Regras de Produto."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import re
import sys
from typing import NamedTuple, TextIO


TEMPLATE_NAMES = (
    "doc-readme-template.md",
    "testes-validacao-produto-template.md",
    "diretrizes-regras-produto-agents-md-template.md",
)
GUIDELINES_HEADING = "## Diretrizes e Regras de Produto"
MAX_TEMPLATE_SIZE = 64 * 1024
TEMPLATE_MARKER = "<!-- TEMPLATE:"
USAGE = "Uso: opencode-iniciar-diretrizes (sem argumentos)"
DESTINATION_PATHS = (
    Path("docs/README.md"),
    Path("docs/specs/testes/testes-validacao-produto.md"),
    Path("AGENTS.md"),
)


class TemplateContent(NamedTuple):
    body: str
    digest: str


def _project_directory() -> Path:
    return Path.cwd()


def _project_name() -> str:
    return _project_directory().name


def _template_directory() -> Path:
    repository_root = Path(__file__).resolve().parents[3]
    return repository_root / "harness-conf" / "templates"


def _contains_guidelines_section(content: str) -> bool:
    inside_fence = False
    for line in content.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            inside_fence = not inside_fence
        elif not inside_fence and line == GUIDELINES_HEADING:
            return True
    return False


def _validate_project_name(name: str, error: TextIO) -> bool:
    if 1 <= len(name) <= 80 and all(
        character.isalpha() or character in "0123456789-_(). " for character in name
    ):
        return True

    print(
        f"Nome de pasta inválido: {ascii(name)}. Renomeie a pasta do projeto.",
        file=error,
    )
    return False


def _read_templates(
    template_directory: Path, error: TextIO
) -> dict[str, TemplateContent] | None:
    templates: dict[str, TemplateContent] = {}
    for name in TEMPLATE_NAMES:
        template_path = template_directory / name
        try:
            raw_content = template_path.read_bytes()
        except OSError as exception:
            print(f"Template {name} indisponível: {exception}", file=error)
            return None

        if len(raw_content) > MAX_TEMPLATE_SIZE:
            print(f"Template {name} excede 64 KiB.", file=error)
            return None
        if b"\x00" in raw_content:
            print(f"Template {name} contém byte NUL.", file=error)
            return None
        try:
            content = raw_content.decode("utf-8")
        except UnicodeDecodeError:
            print(f"Template {name} não está codificado em UTF-8.", file=error)
            return None
        if not content.startswith(TEMPLATE_MARKER):
            print(f"Template {name} não contém o marcador esperado.", file=error)
            return None

        comment_end = content.find("-->")
        if comment_end == -1:
            print(f"Template {name} contém marcador HTML incompleto.", file=error)
            return None
        templates[name] = TemplateContent(
            body=content[comment_end + 3 :].lstrip("\r\n"),
            digest=_short_sha256(raw_content),
        )
    return templates


def _short_sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()[:12]


def _destination_error(project_root: Path) -> str | None:
    components = (
        Path("docs"),
        Path("docs/specs"),
        Path("docs/specs/testes"),
        Path("docs/README.md"),
        Path("docs/specs/testes/testes-validacao-produto.md"),
        Path("AGENTS.md"),
    )
    for relative_path in components:
        destination = project_root / relative_path
        if destination.is_symlink():
            return f"O destino {relative_path.as_posix()} é um link simbólico."
        if destination.exists() and not destination.resolve().is_relative_to(project_root):
            return f"O destino {relative_path.as_posix()} aponta para fora do projeto."

    for relative_path in (Path("docs"), Path("docs/specs"), Path("docs/specs/testes")):
        destination = project_root / relative_path
        if destination.exists() and not destination.is_dir():
            return f"O componente {relative_path.as_posix()} não é uma pasta."
    for relative_path in (
        Path("docs/README.md"),
        Path("docs/specs/testes/testes-validacao-produto.md"),
    ):
        destination = project_root / relative_path
        if destination.is_dir():
            return f"O componente {relative_path.as_posix()} é uma pasta."

    agents_path = project_root / "AGENTS.md"
    if agents_path.is_dir():
        return "O componente AGENTS.md é uma pasta."
    existing_artifacts = [
        relative_path
        for relative_path in (
            Path("docs/README.md"),
            Path("docs/specs/testes/testes-validacao-produto.md"),
        )
        if (project_root / relative_path).exists()
    ]
    if agents_path.exists():
        try:
            agents_content = agents_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exception:
            return f"Não foi possível ler AGENTS.md: {exception}"
        if _contains_guidelines_section(agents_content):
            existing_artifacts.append(Path("AGENTS.md"))
    if existing_artifacts:
        return "Artefato já existente: " + ", ".join(
            path.as_posix() for path in existing_artifacts
        )
    return None


def _write_new_file(path: Path, content: str) -> None:
    with path.open("x", encoding="utf-8", newline="") as destination:
        destination.write(content)


def _append_agents_section(path: Path, section: str) -> None:
    if not path.exists():
        _write_new_file(path, section)
        return

    flags = os.O_WRONLY | os.O_APPEND | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(path, flags)
    with os.fdopen(descriptor, "a", encoding="utf-8", newline="") as destination:
        existing_content = path.read_text(encoding="utf-8")
        separator = "\n" if existing_content.endswith("\n") else "\n\n"
        destination.write(separator + section)


def _prepare_artifacts(
    templates: dict[str, TemplateContent], project_name: str
) -> dict[Path, str]:
    readme = templates[TEMPLATE_NAMES[0]].body.replace(
        "<nome do projeto>", project_name
    )
    test_spec = templates[TEMPLATE_NAMES[1]].body
    agents_section = templates[TEMPLATE_NAMES[2]].body
    return {
        Path("docs/README.md"): readme,
        Path("docs/specs/testes/testes-validacao-produto.md"): test_spec,
        Path("AGENTS.md"): agents_section,
    }


def run(
    arguments: list[str], output: TextIO | None = None, error: TextIO | None = None
) -> int:
    output = sys.stdout if output is None else output
    error = sys.stderr if error is None else error
    if arguments:
        print(USAGE, file=error)
        return 1

    project_root = _project_directory().resolve()
    project_name = _project_name()
    if not _validate_project_name(project_name, error):
        return 2

    templates = _read_templates(_template_directory(), error)
    if templates is None:
        return 2
    destination_problem = _destination_error(project_root)
    if destination_problem:
        print(destination_problem, file=error)
        return 1

    artifacts = _prepare_artifacts(templates, project_name)
    try:
        (project_root / "docs/specs/testes").mkdir(parents=True, exist_ok=True)
        for relative_path in DESTINATION_PATHS:
            if relative_path == Path("AGENTS.md"):
                _append_agents_section(project_root / relative_path, artifacts[relative_path])
            else:
                _write_new_file(project_root / relative_path, artifacts[relative_path])
    except OSError as exception:
        print(f"Não foi possível criar os artefatos: {exception}", file=error)
        return 2

    for name in TEMPLATE_NAMES:
        print(f"TEMPLATE {templates[name].digest} {name}", file=output)
    for relative_path in DESTINATION_PATHS:
        print(f"CAMINHO {relative_path.as_posix()}", file=output)
    return 0


def main(argv: list[str] | None = None) -> int:
    return run(sys.argv[1:] if argv is None else argv)
