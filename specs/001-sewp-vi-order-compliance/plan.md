# Implementation Plan: SEWP VI Order Compliance Validator (Demo)

**Branch**: `001-sewp-vi-order-compliance` | **Date**: 2026-12-09 (revised for canonical sources) | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-sewp-vi-order-compliance/spec.md`

## Summary

Encode SEWP VI order-compliance rules (category eligibility and ITVAR, the seven-area Category A
NMR waiver matrix, and FAR 16.505 / RFO Part 16 fair-opportunity, J&A, protest, and ceiling
rules) as literate Catala modules beneath policy text quoted from the canonical, dated source
collection in `sources/` (FAR and 13 CFR at 2025-10-01, U.S. Code, PCD 25-53B with the RFO Part
16 model text, SBA class waiver list, SEWP VI Terms and Conditions excerpts and NASA program-page extracts). Compile them with `clerk` to a
stateless, stdlib-only Python engine, wrap it in a logic-free adapter, and demo it through a
two-panel web page (Order Facts | CO Attestations) served by a thin FastAPI app. Regime switching
(FAR vs. RFO) changes only citations, via Catala exceptions; source conflicts are resolved per
constitution v1.2.2 (statute over stale FAR text: $35M NASA/DoD/USCG protest threshold; SBA class
waiver list over NASA's summary) and recorded in research R11-R13. Findings resting on uncollected
sources are labeled: individual NMR waivers are provisional, the ordering period is cited per NASA program page (A.1.6 effective date `TBD`), the holder
maximum order limit is a non-blocking advisory (FAR 52.216-19(d)) distinct from the $20B contract ceiling, and the no-contract-level
brand-name justification assumption is unverified. Verification: Catala assertion tests
at every boundary, `clerk exceptions` review, and a small pytest suite (out-of-tree import,
presets, API, fail-closed errors).

## Technical Context

**Language/Version**: Catala 1.3.2 (OCaml >= 4.14 via opam) compiled to Python 3.12+

**Primary Dependencies**: `catala` + `clerk` (build/test); generated engine uses only the Python
stdlib; demo wrapper: FastAPI + Uvicorn; tests: pytest + httpx (FastAPI TestClient)

**Storage**: N/A (stateless; presets and citation labels are static files)

**Testing**: `clerk typecheck`, `clerk test` (`#[test]` assertion scopes), `clerk exceptions`
(review), `pytest`

**Target Platform**: Linux/macOS developer machine or container; GitHub Actions CI

**Project Type**: Single project: rules library (Catala) + Python package with thin web demo

**Performance Goals**: Result visible < 1 s after submit (SC-003); in-process evaluation is
expected to be milliseconds

**Constraints**: Quotes only from `sources/` files; no strings/recursion in Catala; `day`-only
posting durations and enum quote-window defaults (no business-day calendar); exact `money / money`
ratios; no Catala external modules; no compliance logic in Python/JS; vendor runtime + `dates.py`
(Catala #981); Apache-2.0

**Scale/Scope**: 5 Catala modules, ~60 citation codes, 4 Catala test files, 5 demo presets,
1 HTML page, 3 HTTP routes (page, static presets, evaluate)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Pre-Phase 0 | Post-Phase 1 | Evidence |
|---|---|---|---|
| I. Literate traceability | PASS | PASS | All rules in `src/catala/*.catala_en.md` under policy quoted from `sources/` files; conflicts resolved and recorded (R11 statute over FAR text, R12 SBA list over NASA summary); provisional and unverified findings labeled (R13); `adapter.py` only converts types (R4); audit doc via `catala html` in `scripts/build_docs.sh` (R9); `test_quotes.py` checks every quote is verbatim from its `sources/` file. |
| II. Warrant boundary | PASS | PASS | Disjoint `OrderFacts` / `CoAttestations` in data-model and OpenAPI (`additionalProperties: false`), including the disclosure-security attestation; two UI panels (FR-016). |
| III. Default logic & modularity | PASS | PASS | Labeled exceptions per data-model precedence lists; thresholds declared once; RFO only overrides citations (R6); 5 modules. |
| IV. Typed citations, logic-free adapters | PASS | PASS | `PolicyCitationCode` enum emitted by each module (R5); static branch-free `citations.py`; completeness test vs. generated enum. |
| V. Verified, fail-closed | PASS | PASS | Boundary `#[test]` scopes per module; `clerk exceptions` on key outputs; `Conflict`/`NoValue` mapped to explicit errors / HTTP 409 (R8). |
| VI. Demo-first simplicity & open | PASS | PASS | Stdlib-only engine (R2); FastAPI + one static page (R9); no DB; no external modules; Apache-2.0 `LICENSE`. |

No violations; Complexity Tracking is empty. Open verifications (non-blocking) are listed at the
end of [research.md](research.md).

## Project Structure

### Documentation (this feature)

```text
specs/001-sewp-vi-order-compliance/
├── plan.md              # This file
├── research.md          # Phase 0 decisions
├── data-model.md        # Phase 1 types, outputs, precedence rules, citation codes
├── quickstart.md        # Phase 1 build/verify/demo guide
├── contracts/
│   ├── library.md       # In-process Python API
│   └── openapi.yaml     # Demo HTTP API
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 (/speckit-tasks)
```

### Source Code (repository root)

```text
sources/                            # canonical policy texts (read-only; index in README.md)
clerk.toml                          # project, [[target]] (modules, tests, ocaml+python)
pyproject.toml                      # sewp_compliance package (py>=3.12), extras: demo, dev
LICENSE                             # Apache-2.0
scripts/
├── build_engine.sh                 # clerk build + vendor generated code, stdlib modules, runtime, dates.py
└── build_docs.sh                   # catala html audit documents into _target/doc/

src/
├── catala/
│   ├── types.catala_en.md              # Module Types: enums, OrderFacts, CoAttestations, PolicyCitationCode
│   ├── category_routing.catala_en.md   # Module Category_routing: categories, quote window, ITVAR, limitations on subcontracting
│   ├── nmr_waivers.catala_en.md        # Module Nmr_waivers: SBA applicability, 7 technical areas + carve-outs
│   ├── fair_opportunity.catala_en.md   # Module Fair_opportunity: tiers, brand name, J&A, posting, protest (FAR + RFO)
│   └── sewp_order.catala_en.md         # Module Sewp_order: ordering period, contract ceiling, holder-limit advisory, input validity, overall, citations
└── sewp_compliance/
    ├── __init__.py                 # evaluate(); puts _engine on sys.path
    ├── _engine/                    # build output (git-ignored)
    ├── adapter.py                  # dict <-> Catala runtime values; error mapping
    ├── citations.py                # static PolicyCitationCode -> {regime, section, label}
    ├── app.py                      # FastAPI: GET /, GET /presets.json, POST /api/evaluate
    └── static/
        ├── index.html              # two-panel demo page (vanilla JS)
        └── presets.json            # 5 demo presets

tests/
├── catala/
│   ├── test_category_routing.catala_en.md
│   ├── test_nmr_waivers.catala_en.md
│   ├── test_fair_opportunity.catala_en.md
│   └── test_sewp_order.catala_en.md
└── python/
    ├── conftest.py                 # preset fixtures
    ├── test_engine.py              # out-of-tree import, citation map completeness, fail-closed, input rejection
    ├── test_quotes.py              # quoted policy text verbatim in sources/; every citation emitted under a quote
    └── test_api.py                 # HTTP contract (200/409/422)

.github/workflows/ci.yml            # opam + clerk typecheck/test + build_engine + build_docs + pytest
```

**Structure Decision**: Single project. `sources/` (canonical policy texts, indexed by
`sources/README.md`) is read-only input for quoting. Catala sources (`src/catala/`) are the only home of rules;
`src/sewp_compliance/` is transport and presentation only. Catala tests sit in `tests/catala/`
(listed as `tests` in the clerk target); Python tests in `tests/python/`. Compared with the draft,
the separate FAR/RFO include files, JSON-schema export, separate citations and presets API endpoints (presets are a static file), Hypothesis
fuzzing, and conflict/gap report were dropped to keep the demo minimal.

## Complexity Tracking

No Constitution Check violations require justification.
