"""SEWP VI order compliance validator (demo).

``evaluate(scenario)`` runs the Catala rules compiled to Python in ``_engine/``. Build the engine
first with ``./scripts/build_engine.sh``.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

from . import adapter

__all__ = ["evaluate", "load_engine"]

_ENGINE_DIR = Path(__file__).parent / "_engine"
_engine: SimpleNamespace | None = None


def load_engine() -> SimpleNamespace:
    """Import the generated engine once; ``catala_runtime`` imports ``dates`` at top level."""
    global _engine
    if _engine is None:
        if not (_ENGINE_DIR / "Sewp_order.py").exists():
            raise RuntimeError("Engine not built: run ./scripts/build_engine.sh")
        if str(_ENGINE_DIR) not in sys.path:
            sys.path.insert(0, str(_ENGINE_DIR))
        _engine = SimpleNamespace(
            runtime=importlib.import_module("catala_runtime"),
            types=importlib.import_module(f"{__name__}._engine.Types"),
            order=importlib.import_module(f"{__name__}._engine.Sewp_order"),
        )
    return _engine


def evaluate(scenario: dict) -> dict:
    """Evaluate one order; see specs/001-sewp-vi-order-compliance/contracts/library.md."""
    engine = load_engine()
    engine_input = adapter.to_engine_input(engine, scenario)
    try:
        result = engine.order.evaluate_order(engine_input)
    except engine.runtime.CatalaError as exc:
        detail = {"type": adapter.error_type(engine, exc), "detail": adapter.error_detail(exc)}
        return {"ok": False, "error": detail}
    return {"ok": True, "determination": adapter.from_engine_output(engine, result)}
