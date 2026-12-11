"""FastAPI demo surface. Validates request shape and delegates to ``sewp_compliance.evaluate``.

Request models are derived from the generated engine types, so field names and enum variants
always match the Catala declarations. No compliance logic lives here.
"""

from __future__ import annotations

import datetime as _dt
import decimal as _dec
import json
from pathlib import Path
from typing import Annotated, Literal

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, ConfigDict, Field, StrictBool, create_model

from . import evaluate, load_engine

_STATIC = Path(__file__).parent / "static"

Money = Annotated[_dec.Decimal, Field(ge=0, decimal_places=2, allow_inf_nan=False)]


def _model(name: str, struct_cls: type, rt) -> type[BaseModel]:
    fields = {}
    for field in struct_cls.fields:
        typ = struct_cls.__annotations__[field]
        if typ is rt.Money:
            ann = Money
        elif typ is rt.Date:
            ann = _dt.date
        elif typ is rt.Bool:
            ann = StrictBool
        else:
            ann = Literal[tuple(typ.Code.__members__)]
        fields[field] = (ann, ...)
    return create_model(name, __config__=ConfigDict(extra="forbid"), **fields)


_engine = load_engine()
OrderFacts = _model("OrderFacts", _engine.types.OrderFacts, _engine.runtime)
CoAttestations = _model("CoAttestations", _engine.types.CoAttestations, _engine.runtime)


class OrderScenario(BaseModel):
    model_config = ConfigDict(extra="forbid")
    facts: OrderFacts  # type: ignore[valid-type]
    attestations: CoAttestations  # type: ignore[valid-type]


app = FastAPI(title="SEWP VI Order Compliance Validator (Demo)", version="0.1.0")


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(_STATIC / "index.html")


@app.get("/presets.json")
def presets() -> list[dict]:
    return json.loads((_STATIC / "presets.json").read_text())


@app.post("/api/evaluate")
def api_evaluate(scenario: OrderScenario):
    try:
        result = evaluate(scenario.model_dump(mode="json"))
    except ValueError as exc:
        return JSONResponse(status_code=422, content={"detail": str(exc)})
    if not result["ok"]:
        return JSONResponse(status_code=409, content=result["error"])
    return result["determination"]
