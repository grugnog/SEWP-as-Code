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

- **Decision**: A single `PolicyCitationCode` enumeration (~60 variants) with regime-specific
  variants for fair-opportunity sections (e.g., `FarFairConsiderationMptToSat` vs.
  `Rfo16507_3FairConsideration`). Each module outputs `citations content list of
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
  `order_value > $0`. Posting windows are `day` durations (`14 day`, `30 day`, `0 day` for none).
  Quote-window defaults are the enumeration `QuoteWindowDefault` (`FiveBusinessDays`,
  `ThirtyDays`) because Catala has no business-day calendar. Ordering period uses literals `|2026-11-01|` and `|2036-10-31|`.
  All thresholds use strict `>` ("above") per policy text.
- **Rationale**: Avoids `money * money`, rounding, and day/month duration comparison errors noted
  in the constitution.
- **Alternatives considered**: Percent precomputed in Python (violates Principle I).

## R8. Failing closed on conflicts and gaps

- **Decision**: The adapter catches `catala_runtime.Conflict` and `NoValue` (and any other
  `CatalaError`) and returns an explicit error object (`RULE_CONFLICT`, `NO_RULE_APPLIES`,
  `ENGINE_ERROR`); the HTTP wrapper maps it to status 409. Invalid but well-typed inputs
  (subtype not in technical area; services above order value; Category A set-aside without a
  technical area; statutory-authority exception at or below SAT; Part 6 exception for a civilian
  agency) are handled by Catala rules as blocks with citations.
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

## R11. Canonical source baseline and conflicts

- **Decision**: Quote policy text only from the dated collection in `sources/` (index:
  `sources/README.md`): FAR and 13 CFR at 2025-10-01 (FAC 2025-06), the U.S. Code, PCD 25-53B
  (2026-07-10) plus the FAR Council RFO Part 16 model text it incorporates by link, and the SBA
  class waiver list (June 2022). SEWP VI program terms come from NASA's post-award program pages
  (no in-force 2025-10-01 contract text exists) until contract text is collected.
- **Protest threshold**: FAR 16.505(a)(10)(i)(B)(2) at 2025-10-01 still prints $25M for DoD,
  NASA, and USCG, but 10 U.S.C. 3406(f)(1)(B), as amended by Pub. L. 118-159 section 885
  (2024-12-23), says above $35M, matching RFO 16.508(a)(2)(ii). The statute governs; the threshold
  is $35M under both baselines, so dollar outcomes stay identical (US3-5). FAR-baseline results
  cite `FarOrderProtests` and `Usc10_3406fProtests`; civilian results cite
  `Usc41_4106fProtests` (above $10M).
- **Brand name**: Justification and approval come from FAR 16.505(a)(4)(i)-(ii) (formats of
  (b)(2)(ii)(A)-(C)) or RFO 16.507-7(b) (16.507-6(d)-(e)); posting above $40,000 is a separate
  duty under FAR 16.505(a)(4)(iii)(A) or RFO 16.507-7(c)(1), with security exceptions at
  (a)(4)(iii)(C) and 16.507-7(c)(3). SEWP VI is multi-award, so no contract-level brand-name
  justification is assumed.
- **Set-aside exemption and posting**: FAR 16.505(b)(2)(i)(F) and (b)(2)(ii) exempt 15 U.S.C.
  644(r) set-aside orders from justification; RFO 16.507-6(c) exempts set-aside or reserve
  orders from 16.507-6(d)-(f). Posting is FAR (b)(2)(ii)(D) and RFO 16.507-6(f)(1)-(2), with
  security exceptions at (D)(5)(i) and (f)(4).
- **Exception list**: FAR (b)(2)(i)(E) statutory authority applies only above SAT; (G) and RFO
  16.507-6(b)(6) add a Part 6 exception for DoD, NASA, and USCG only. Both are encoded as input
  validity rules.
- **Quote windows**: NASA's SEWP VI guidance sets a 5-business-day default for Category A and 30
  days for Categories B and C, both adjustable by the CO.
- **Alternatives considered**: Encoding the printed FAR $25M (contradicts the statute); dropping
  the FAR baseline (removes the demo's regime toggle).

## R12. SBA applicability of NMR and Limitations on Subcontracting

- **Decision**: NMR is not applicable for rentals (13 CFR 121.406(b)(4)), service NAICS other than
  541519 footnote 18 ((b)(3)), and small business set-asides above MPT and at or below SAT ((c)).
  Limitations on Subcontracting apply to small business set-asides above SAT and to 8(a), SDVOSB,
  HUBZone, WOSB, and EDWOSB set-asides at any value (13 CFR 125.6(a); FAR 19.507(e)(1),
  52.219-14). FAR 19.502-4 and 19.504 are context only: the set-aside is an input fact, and direct
  orders under 19.504(c)(1)(ii) are out of scope.
- **Class waiver carve-outs**: Follow SBA list descriptors: ADP input/output, storage, support
  equipment and supplies under 334112; laptops, tablets, and mainframe peripherals purchased with
  a mainframe under 334111; computer printers only under 334118 (scanners have no class waiver);
  bridges, gateways, and routers under 334210; photographic, projection, and film equipment under
  333316. NASA's NMR page also lists ADP input/output and storage under 334111; the SBA list
  governs (constitution Principle I precedence rule).
- **Rationale**: Encodes the SBA rule that NASA's page summarizes, so verdicts do not depend on an
  unverified agency summary.
- **Alternatives considered**: Following NASA's page for 334111/334112 (would accept a NAICS SBA
  has not waived).

## Open verifications (non-blocking for the demo)

1. SEWP VI contract clauses (ordering period, ceiling, holder maximum order, category scope, and
   quote windows) to replace NASA program-page summaries once collected.
2. NASA SEWP VI NMR page wording for scanners and the 334111/334112 split, to confirm that only
   SBA list descriptors are encoded (SEWP site not reachable from the planning environment).
3. Whether any SEWP VI contract-level brand-name justification exists; the demo assumes none.
