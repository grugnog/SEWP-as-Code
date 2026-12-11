import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

import sewp_compliance
from sewp_compliance import evaluate, load_engine
from sewp_compliance.citations import CITATIONS


def test_out_of_tree_import(tmp_path, presets):
    """The vendored engine runs without the Catala build tree or the repo on the path."""
    pkg = Path(sewp_compliance.__file__).parent
    shutil.copytree(pkg, tmp_path / "sewp_compliance", ignore=shutil.ignore_patterns("__pycache__"))
    scenario = presets["Storage purchase vs. lease"]
    code = textwrap.dedent(f"""
        import sewp_compliance
        assert sewp_compliance.__file__.startswith({str(tmp_path)!r}), sewp_compliance.__file__
        r = sewp_compliance.evaluate({scenario!r})
        assert r["ok"] and r["determination"]["overall_compliant"], r
    """)
    proc = subprocess.run(
        [sys.executable, "-S", "-E", "-c", code], cwd=tmp_path, capture_output=True, text=True,
        env={"PATH": "/usr/bin:/bin"},
    )
    assert proc.returncode == 0, proc.stderr


def test_citation_map_matches_engine_enum():
    variants = set(load_engine().types.PolicyCitationCode.Code.__members__)
    assert set(CITATIONS) == variants


@pytest.mark.parametrize(
    ("exc_name", "error_type"), [("Conflict", "RULE_CONFLICT"), ("NoValue", "NO_RULE_APPLIES")]
)
def test_engine_errors_fail_closed(monkeypatch, presets, exc_name, error_type):
    engine = load_engine()
    exc_cls = getattr(engine.runtime, exc_name)

    def boom(_):
        raise exc_cls(None)

    monkeypatch.setattr(engine.order, "evaluate_order", boom)
    result = evaluate(presets["Storage purchase vs. lease"])
    assert result["ok"] is False
    assert result["error"]["type"] == error_type
    assert "determination" not in result
    assert result["error"]["detail"].startswith(exc_cls.message)


@pytest.mark.parametrize(
    ("group", "field", "value"),
    [
        ("facts", "unknown_field", "x"),
        ("facts", "set_aside", "NotAVariant"),
        ("facts", "order_value", "-1.00"),
        ("facts", "order_value", "1.001"),
        ("facts", "order_date", "2027-13-01"),
        ("attestations", "brand_name_peculiar", "yes"),
    ],
)
def test_invalid_shape_raises_value_error(presets, group, field, value):
    scenario = presets["Storage purchase vs. lease"]
    scenario[group][field] = value
    with pytest.raises(ValueError, match=field):
        evaluate(scenario)


def test_missing_field_raises_value_error(presets):
    scenario = presets["Storage purchase vs. lease"]
    del scenario["facts"]["naics"]
    with pytest.raises(ValueError, match="naics"):
        evaluate(scenario)
