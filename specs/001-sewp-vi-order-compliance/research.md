# Phase 0 Research: SEWP VI Order Compliance Validator (Demo)

All Technical Context unknowns are resolved below. Toolchain facts were checked against the
upstream Catala repository (`CatalaLang/catala`, release 1.3.2, 2026-11-16) and issue #981.

## R1. Rules language and toolchain

- **Decision**: Catala 1.3.2 installed via `opam install catala` (OCaml >= 4.14), driven by
  `clerk` (`typecheck`, `test`, `build`, `exceptions`, `ci`).
- **Rationale**: Default logic and literate sources satisfy Principles I and III directly; `clerk`
  runs assertion tests in the OCaml interpreter and builds the Python backend from one
  `clerk.toml`. No prebuilt release binaries are published, so opam is the supported route.
- **Alternatives considered**: Python-only rules (violates Principle I); upstream Docker image
  (documented as CI-only for compiler development; adds an external registry dependency).

## R2. Python version and runtime dependencies

- **Decision**: Python 3.12+. The packaged engine depends only on the Python standard library.
- **Rationale**: The generated runtime (`catala_runtime.py`) imports `typing.override` and
  `enum.StrEnum`/`nonmember`, which require Python 3.12; its only other imports are stdlib
  modules plus the sibling `dates.py`. The draft's "Python 3.11+" would fail at import.
- **Alternatives considered**: PyPI `catala-runtime` - rejected; PyPI holds only 0.9.0, far
  behind the 1.3.2 compiler, so the runtime must come from the same build as the generated code.

## R3. Packaging the generated engine (Catala issue #981)

- **Decision**: `scripts/build_engine.sh` runs `clerk build` for the Python target and copies the
  generated modules, the Catala Python stdlib modules they import (`Stdlib_en`, `Date_en`, ...),
  `catala_runtime.py`, and `_build/libcatala/python/dates.py` into
  `src/sewp_compliance/_engine/` (git-ignored). The package `__init__` puts `_engine` on
  `sys.path` before importing, because `catala_runtime.py` does a top-level `import dates`.
- **Rationale**: Issue #981 (open) confirms `dates.py` is missing from `_target`. Vendoring keeps
  the engine importable out of tree (Principle VI, constitution packaging rule). Exact output paths
  are confirmed on the first build and recorded in the script.
- **Alternatives considered**: Committing generated code (convenient for running the demo without
  OCaml, but risks drift from Catala sources; revisit after the demo); shelling out to
  `clerk run` per request (needs the OCaml toolchain at runtime; `--input` is unsupported with
  `--backend`).

## R4. Calling the engine from Python

- **Decision**: `adapter.py` maps a validated JSON dict to generated input structs: enums via
  `<Enum>(<Enum>.Code.<Variant>)`, money via `Money(Decimal(...))` (units) or `Money(int_cents)`,
  dates via `Date((y, m, d))`, booleans via `Bool(...)`. Outputs are mapped back by reading struct
  fields, enum `.code.name`, money as decimal strings, and durations as day counts.
- **Rationale**: Generated structs subclass `CatalaStruct` and expose no struct-level `from_json`,
  so direct construction is required. The mapping is mechanical (no decisions), keeping the
  adapter logic-free (Principles I, IV).
- **Alternatives considered**: Generating the adapter from `clerk json-schema` - deferred; useful
  later, unnecessary for ~25 fields.

## R5. Citations without strings

- **Decision**: A single `PolicyCitationCode` enumeration (~40 variants) with regime-specific
  variants for fair-opportunity sections (e.g., `FarFairOpportunityMptToSat` vs.
  `RfoFairOpportunityMptToSat`). Each module outputs `citations content list of
  PolicyCitationCode`; the top-level scope concatenates them. `citations.py` holds a static dict
  from variant name to `{regime, section, label}`.
- **Rationale**: Catala has no built-in text type (text exists only through external modules,
  which Principle VI forbids). Regime switching happens inside Catala via exceptions on the
  citation definitions, so the adapter never decides which citation applies.
- **Alternatives considered**: External text module (dual OCaml/Python implementation);
  `--trace` scraping (forbidden by Principle IV).

## R6. Modeling the FAR vs. RFO regime toggle

- **Decision**: One `Fair_opportunity` module whose literate file quotes eCFR FAR 16.505 and the
  corresponding PCD 25-53B text in adjacent sections. Thresholds and outcomes are defined once;
  only citation definitions carry an `exception` under
  `regulatory_baseline = NasaRfoPart16Deviation`.
- **Rationale**: Dollar outcomes are statutory and identical across regimes (spec US3-5), so only
  citations differ. One file keeps the demo small; `> Include:` splitting is unnecessary.
- **Alternatives considered**: Separate FAR and RFO modules (duplicates thresholds, violates
  Principle III); `> Include:` across three files (more structure than the demo needs).

## R7. Arithmetic and dates

- **Decision**: ITVAR ratio = `value_added_services_amount / order_value` (exact decimal),
  compared with `0.15` and `0.50` inclusive; evaluated only when NAICS is 541519 fn 18 and
  `order_value > $0`. Quote and posting windows are `day` durations (`30 day`, `14 day`,
  `30 day`, `0 day` for none). Ordering period uses literals `|2026-11-01|` and `|2036-10-31|`.
  All thresholds use strict `>` ("above") per policy text.
- **Rationale**: Avoids `money * money`, rounding, and day/month duration comparison errors noted
  in the constitution.
- **Alternatives considered**: Percent precomputed in Python (violates Principle I).

## R8. Failing closed on conflicts and gaps

- **Decision**: The adapter catches `catala_runtime.Conflict` and `NoValue` (and any other
  `CatalaError`) and returns an explicit error object (`RULE_CONFLICT`, `NO_RULE_APPLIES`,
  `ENGINE_ERROR`); the HTTP wrapper maps it to status 409. Invalid but well-typed inputs
  (subtype not in technical area; services above order value; Category A set-aside without a
  technical area) are handled by Catala rules as blocks with citations.
- **Rationale**: Satisfies Principle V and FR-015 with no extra machinery. `clerk exceptions` on
  `nmr_status`, `category_eligible`, `ja_approver`, and `gao_protest_jurisdiction` covers static
  precedence review.
- **Alternatives considered**: 5,000-case Hypothesis fuzzing and a Conflict/Gap report - deferred
  per the spec's demo scope; easy to add later on top of the same adapter.

## R9. Demo surface

- **Decision**: FastAPI app with `GET /` (static page), `GET /presets.json` (static data), and
  `POST /api/evaluate`; a single vanilla HTML/JS page with two input panels and a results list.
  Audit document via a `clerk.toml` `[[doc]]` entry with `kind = "html"`.
- **Rationale**: Smallest surface meeting FR-016 to FR-018; no frontend build step.
- **Alternatives considered**: Separate citation/presets endpoints (unnecessary; static files
  suffice); a frontend framework (build tooling with no demo benefit).

## R10. CI

- **Decision**: One GitHub Actions workflow: set up OCaml + opam, `opam install catala`,
  `clerk typecheck`, `clerk test`, `scripts/build_engine.sh`, then `pytest` on Python 3.12.
- **Rationale**: Enforces the constitution merge gate with minimal configuration. `clerk
  exceptions` remains a review step (its output is for humans).

## Open verifications (non-blocking for the demo)

1. Exact item lists of the SEWP VI Category A NMR waiver page, especially the 334111 vs. 334112
   split in IT Computer Systems (SEWP site not reachable from the planning environment).
2. Verbatim NASA PCD 25-53B text for RFO 16.507-6(f) posting (14-day / 30-day urgency and any
   (f)(4) carve-outs) and the RFO paragraph carrying the 15 U.S.C. 644(r) set-aside exemption.
