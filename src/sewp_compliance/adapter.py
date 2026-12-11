"""Mechanical translation between JSON-style dicts and the generated Catala engine.

No compliance logic lives here: inputs are converted field by field using the generated type
annotations, and outputs are converted back by value type. Shape errors raise ``ValueError``.
"""

from __future__ import annotations

import datetime as _dt
import decimal as _dec
from typing import Any

from . import citations as _citations

_RUNTIME_ERRORS = {"Conflict": "RULE_CONFLICT", "NoValue": "NO_RULE_APPLIES"}


def _field_types(struct_cls: type) -> dict[str, Any]:
    return {name: struct_cls.__annotations__[name] for name in struct_cls.fields}


def _to_money(rt, field: str, value: Any):
    if isinstance(value, bool) or not isinstance(value, (int, float, str, _dec.Decimal)):
        raise ValueError(f"{field}: expected a dollar amount, got {value!r}")
    try:
        amount = _dec.Decimal(str(value))
    except _dec.InvalidOperation:
        raise ValueError(f"{field}: invalid dollar amount {value!r}") from None
    if not amount.is_finite() or amount < 0:
        raise ValueError(f"{field}: must be a non-negative dollar amount, got {value!r}")
    if amount != amount.quantize(_dec.Decimal("0.01")):
        raise ValueError(f"{field}: at most two decimal places, got {value!r}")
    return rt.Money(int(amount * 100))


def _to_date(rt, field: str, value: Any):
    if not isinstance(value, str):
        raise ValueError(f"{field}: expected a YYYY-MM-DD date, got {value!r}")
    try:
        d = _dt.date.fromisoformat(value)
    except ValueError:
        raise ValueError(f"{field}: expected a YYYY-MM-DD date, got {value!r}") from None
    if len(value) != 10:
        raise ValueError(f"{field}: expected a YYYY-MM-DD date, got {value!r}")
    return rt.Date((d.year, d.month, d.day))


def _to_value(rt, field: str, typ: Any, value: Any):
    if typ is rt.Money:
        return _to_money(rt, field, value)
    if typ is rt.Date:
        return _to_date(rt, field, value)
    if typ is rt.Bool:
        if not isinstance(value, bool):
            raise ValueError(f"{field}: expected true or false, got {value!r}")
        return rt.Bool(value)
    if isinstance(typ, type) and issubclass(typ, rt.CatalaEnum):
        if not isinstance(value, str) or value not in typ.Code.__members__:
            allowed = ", ".join(typ.Code.__members__)
            raise ValueError(f"{field}: unknown {typ.name} variant {value!r}; expected one of {allowed}")
        return typ(typ.Code[value], rt.Unit())
    raise ValueError(f"{field}: unsupported engine type {typ!r}")


def _to_struct(rt, struct_cls: type, prefix: str, data: Any):
    if not isinstance(data, dict):
        raise ValueError(f"{prefix}: expected an object")
    types = _field_types(struct_cls)
    unknown = sorted(set(data) - set(types))
    if unknown:
        raise ValueError(f"{prefix}: unknown field(s) {', '.join(prefix + '.' + u for u in unknown)}")
    missing = sorted(set(types) - set(data))
    if missing:
        raise ValueError(f"{prefix}: missing field(s) {', '.join(prefix + '.' + m for m in missing)}")
    return struct_cls(**{
        name: _to_value(rt, f"{prefix}.{name}", typ, data[name]) for name, typ in types.items()
    })


def to_engine_input(engine, scenario: Any):
    """Build the generated ``EvaluateOrderIn`` struct from ``{"facts", "attestations"}``."""
    rt, types = engine.runtime, engine.types
    if not isinstance(scenario, dict):
        raise ValueError("scenario: expected an object with 'facts' and 'attestations'")
    unknown = sorted(set(scenario) - {"facts", "attestations"})
    if unknown:
        raise ValueError(f"scenario: unknown field(s) {', '.join(unknown)}")
    for key in ("facts", "attestations"):
        if key not in scenario:
            raise ValueError(f"scenario: missing field {key}")
    return engine.order.EvaluateOrderIn(
        facts_in=_to_struct(rt, types.OrderFacts, "facts", scenario["facts"]),
        attestations_in=_to_struct(rt, types.CoAttestations, "attestations", scenario["attestations"]),
    )


def _from_value(rt, value: Any) -> Any:
    if isinstance(value, rt.Bool):
        return bool(value)
    if isinstance(value, rt.Money):
        return str(_dec.Decimal(int(value)).scaleb(-2).quantize(_dec.Decimal("0.01")))
    if isinstance(value, rt.Duration):
        period = value.value
        if period.years or period.months:
            raise TypeError(f"duration not in days: {value}")
        return period.days
    if isinstance(value, rt.Date):
        return str(value.value)
    if isinstance(value, rt.CatalaEnum):
        if value.name == "PolicyCitationCode":
            return _citations.describe(value.code.name)
        return value.code.name
    if isinstance(value, rt.Array):
        return [_from_value(rt, v) for v in value]
    raise TypeError(f"unsupported engine value {value!r}")


def from_engine_output(engine, result) -> dict:
    """Convert the generated ``EvaluateOrder`` struct to a JSON-ready dict."""
    return {name: _from_value(engine.runtime, getattr(result, name)) for name in type(result).fields}


def error_type(engine, exc: BaseException) -> str:
    """Name the engine failure; any Catala error other than a conflict or gap is ENGINE_ERROR."""
    return _RUNTIME_ERRORS.get(type(exc).__name__, "ENGINE_ERROR")


def error_detail(exc: BaseException) -> str:
    """Plain-text message with Catala source positions (the runtime's str() adds ANSI codes)."""
    message = getattr(exc, "message", None) or str(exc)
    positions = ", ".join(str(p) for p in getattr(exc, "source_positions", []))
    note = getattr(exc, "note", None)
    return message + (f" at {positions}" if positions else "") + (f". {note}" if note else "")
