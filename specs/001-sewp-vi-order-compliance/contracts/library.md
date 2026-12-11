# Library Contract: `sewp_compliance`

Stateless, in-process API. No server, database, or OCaml toolchain needed at runtime.

```python
from sewp_compliance import evaluate

result: dict = evaluate(scenario: dict)
```

- **Input** `scenario`: `{"facts": {...}, "attestations": {...}}` with exactly the fields of
  `OrderFacts` and `CoAttestations` in [../data-model.md](../data-model.md).
  - money: decimal number or string in dollars (e.g., `"4500000.00"`)
  - date: `"YYYY-MM-DD"`
  - enums: variant name (e.g., `"NasaRfoPart16Deviation"`)
- **Output on success**: `{"ok": true, "determination": {...}}` where `determination` has every
  `ComplianceDetermination` field; posting durations are integer day counts; the quote-window
  default is an enum variant name; `citations` is a list of
  `{"code", "regime", "section", "label"}` produced from the static display map.
- **Output on rule conflict/gap**: `{"ok": false, "error": {"type": "RULE_CONFLICT" |
  "NO_RULE_APPLIES" | "ENGINE_ERROR", "detail": str}}`. Never a verdict.
- **Invalid shape** (unknown field, bad enum, negative money, bad date): raises `ValueError`
  with the offending field named.

Guarantees: deterministic (same input, same output); no I/O; no compliance logic outside the
compiled Catala engine.
