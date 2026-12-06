"""Valida as âncoras internas do Framework de Desenvolvimento Agêntico."""

import re
from pathlib import Path

import pytest


_INTERNAL_LINK_RE = re.compile(r"\[[^\]]+\]\(#([^)]+)\)")
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def _heading_anchor(title: str) -> str:
    """Converte um título Markdown no slug usado pelas âncoras do arquivo."""

    normalized = re.sub(r"[`*_]", "", title.strip()).lower()
    normalized = re.sub(r"[^\w\s-]", "", normalized, flags=re.UNICODE)
    return re.sub(r"\s+", "-", normalized).strip("-")


@pytest.mark.unit
def test_framework_internal_anchors_match_headings(repo_root: Path) -> None:
    """Toda âncora interna do Framework aponta para um título existente."""

    framework = (
        repo_root / "docs" / "specs" / "framework-desenvolvimento-agentico.md"
    ).read_text(encoding="utf-8")
    anchors = set(_INTERNAL_LINK_RE.findall(framework))
    heading_anchors = {
        _heading_anchor(title) for title in _HEADING_RE.findall(framework)
    }

    assert anchors
    assert anchors <= heading_anchors, sorted(anchors - heading_anchors)


@pytest.mark.unit
def test_framework_relative_links_resolve_to_existing_files(repo_root: Path) -> None:
    framework_path = (
        repo_root / "docs" / "specs" / "framework-desenvolvimento-agentico.md"
    )
    framework = framework_path.read_text(encoding="utf-8")
    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", framework)
    targets = [
        framework_path.parent / link.split("#", 1)[0]
        for link in links
        if not link.startswith("#")
    ]

    missing_targets = [
        target.relative_to(repo_root)
        for target in targets
        if not target.is_file()
    ]

    assert targets
    assert missing_targets == []
