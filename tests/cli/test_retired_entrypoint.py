from importlib.util import find_spec
from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).parents[2]


@pytest.mark.unit
def test_retired_entrypoint_is_not_registered() -> None:
    pyproject = (REPOSITORY_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    retired_command = "opencode-scaf" + "fold-mapa"
    retired_module = "scaf" + "fold_mapa.py"

    assert retired_command not in pyproject
    assert find_spec("opencode_config.cli.scaf" + "fold_mapa") is None
    assert not (
        REPOSITORY_ROOT / "src/opencode_config/cli" / retired_module
    ).exists()
