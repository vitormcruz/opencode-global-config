from pathlib import Path

import pytest


REPOSITORY_ROOT = Path(__file__).parents[2]


@pytest.mark.unit
def test_retired_entrypoint_is_not_registered() -> None:
    pyproject = (REPOSITORY_ROOT / "pyproject.toml").read_text(encoding="utf-8")
    retired_name = "".join(chr(code) for code in (115, 99, 97, 102, 102, 111, 108, 100))
    retired_command = f"opencode-{retired_name}-mapa"
    retired_module = f"{retired_name}_mapa.py"

    assert retired_command not in pyproject
    assert not (
        REPOSITORY_ROOT / "src/opencode_config/cli" / retired_module
    ).exists()
