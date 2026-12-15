"""Helpers compartilhados dos guards de conteúdo em Markdown.

Centraliza a leitura e a normalização usados pelos guards da
validação de especificação (divisão RC-03/P9): ler um arquivo do
repositório, achatar espaços para os literais e exigir a presença de
frases.
"""

from pathlib import Path


def flat(text: str) -> str:
    """Junta todo espaço em branco em um espaço único."""
    return " ".join(text.split())


def read(repo_root: Path, relative: str) -> str:
    """Lê um arquivo relativo à raiz do repositório."""
    return (repo_root / relative).read_text(encoding="utf-8")


def flat_read(repo_root: Path, relative: str) -> str:
    """Lê o arquivo e devolve o conteúdo achatado."""
    return flat(read(repo_root, relative))


def require(content: str, literals: tuple[str, ...], label: str) -> None:
    """Exige a presença de cada literal; a falta quebra o teste."""
    for literal in literals:
        assert literal in content, f"{label}: frase ausente: {literal!r}"
