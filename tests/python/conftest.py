import copy
import json
from pathlib import Path

import pytest

PRESETS_PATH = Path(__file__).parents[2] / "src/sewp_compliance/static/presets.json"


@pytest.fixture
def presets() -> dict[str, dict]:
    """Preset scenarios keyed by name; each call returns fresh copies."""
    data = json.loads(PRESETS_PATH.read_text())
    return {p["name"]: copy.deepcopy(p["scenario"]) for p in data}
