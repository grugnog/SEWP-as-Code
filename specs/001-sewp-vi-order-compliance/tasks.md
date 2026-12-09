---

description: "Task list for SEWP VI Order Compliance Validator (Demo)"
---

# Tasks: SEWP VI Order Compliance Validator (Demo)

**Input**: Design documents from `/specs/001-sewp-vi-order-compliance/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md

**Tests**: Included. SC-002 requires automated boundary tests and constitution Principle V
requires Catala `#[test]` assertion scopes for every rule. Write each story's Catala tests first
and confirm they fail (or do not compile) before implementing the module.

**Organization**: Tasks are grouped by user story so each story can be implemented and verified
independently.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: User story the task belongs to (US1-US4)
- Paths are relative to the repository root (single project, see plan.md)

## Conventions for every Catala module task

- Quote the governing policy text (SEWP VI, SBA 13 CFR and class waiver list, eCFR FAR, NASA PCD 25-53B / RFO Part 16,
  or U.S. Code) in Markdown immediately above each `catala` code block it justifies, copied from
  the canonical file in `sources/` (see `sources/README.md`) and naming that file and section
  (constitution v1.2.2 Principle I). Apply the conflict resolutions in research.md R11-R12 and
  label provisional or unverified findings per R13.
- Use the precedence lists in data-model.md "Decision rules" as labeled base definitions plus
  `exception` blocks; thresholds use strict `>`; posting durations are `day` only and quote-window defaults are
  enum values (research R7).
- Every output that represents a finding also appends at least one `PolicyCitationCode` to the
  module's `citations` output (FR-014).
- Each new module is added to `modules` (and its test file to `tests`) of the `[[target]]` in
  `clerk.toml`, and its outputs are wired into `Sewp_order` (sequential edits; not [P]).

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project skeleton and toolchain configuration

- [X] T001 Create directories `src/catala/`, `src/sewp_compliance/static/`, `tests/catala/`, `tests/python/`, `scripts/` and a root `.gitignore` ignoring `_build/`, `_target/`, `src/sewp_compliance/_engine/`, `.venv/`, `__pycache__/`
- [X] T002 [P] Add the Apache-2.0 license text in `LICENSE`
- [X] T003 [P] Create `pyproject.toml` for package `sewp_compliance` (src layout, `requires-python = ">=3.12"` per research R2, package data `static/*` and `_engine/**`, extras `demo = [fastapi, uvicorn]` and `dev = [pytest, httpx, fastapi, uvicorn]`, pytest `testpaths = ["tests/python"]`)
- [X] T004 Create `clerk.toml` with `[project]` (`include_dirs = ["src/catala", "tests/catala"]`, `build_dir = "_build"`, `target_dir = "_target"`) and one `[[target]]` (`name = "sewp_engine"`, `backends = ["ocaml", "python"]`, `modules = ["Types", "Sewp_order"]`, `tests = ["tests/catala/test_sewp_order.catala_en.md"]`), extended by later phases

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared types, top-level scope, packaging, and the logic-free adapter that every story uses

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Declare all public types in `src/catala/types.catala_en.md` (`> Module Types`, `catala-metadata` blocks with `##` doc comments): input enums and structures `OrderFacts` and `CoAttestations` with fields data-model.md `OrderFacts.order_value`, `OrderFacts.order_date`, `OrderFacts.placing_agency`, `OrderFacts.regulatory_baseline`, `OrderFacts.target_category`, `OrderFacts.set_aside`, `OrderFacts.naics`, `OrderFacts.technical_area`, `OrderFacts.product_subtype`, `OrderFacts.acquisition_mode`, `OrderFacts.co_purchased_with_mainframe`, `OrderFacts.holder_cumulative_obligations`, `OrderFacts.holder_max_order_limit`, `CoAttestations.predominant_scope`, `CoAttestations.value_added_services_amount`, `CoAttestations.fair_opportunity_exception`, `CoAttestations.brand_name_peculiar`, `CoAttestations.increases_scope_period_or_max_value`, `CoAttestations.disclosure_compromises_security`; output enums `QuoteWindowDefault`, `ItvarStatus`, `NmrStatus`, `WaiverBasis`, `FairOpportunityTier`, `BrandNameJustification`, `ExceptionDocumentation`, `JaApprover`; and every variant of `PolicyCitationCode` listed in data-model.md
- [X] T006 [P] Write failing assertion tests in `tests/catala/test_sewp_order.catala_en.md` for data-model.md `ComplianceDetermination.within_ordering_period` (2026-10-31 vs. 2026-11-01; 2036-10-31 vs. 2036-11-01) `ComplianceDetermination.contract_ceiling_ok` (`OrderFacts.holder_cumulative_obligations` + order exactly $20,000,000,000 vs. $0.01 above; blocks), and `ComplianceDetermination.exceeds_holder_max_order` (order equal to vs. $0.01 above `OrderFacts.holder_max_order_limit`; advisory that leaves `ComplianceDetermination.overall_compliant` true), each asserting the expected citation and `ComplianceDetermination.overall_compliant`
- [X] T007 Implement scope `EvaluateOrder` in `src/catala/sewp_order.catala_en.md` (`> Module Sewp_order`, `> Using Types`) with inputs `facts`/`attestations` and outputs data-model.md `ComplianceDetermination.within_ordering_period`, `ComplianceDetermination.contract_ceiling_ok`, `ComplianceDetermination.exceeds_holder_max_order` (citing `SewpOrderingPeriod`, `SewpContractCeiling`, `SewpHolderMaxOrderLimitAdvisory` beneath text quoted from `sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md` A.1.12 and A.1.10 and the program-page Contract Effective Dates per the data-model.md SEWP VI code sources; the advisory never enters `overall_compliant`, research R13), `ComplianceDetermination.inputs_valid` (initially `true`), `ComplianceDetermination.overall_compliant`, and `ComplianceDetermination.citations`; make T006 pass with `opam exec -- clerk test`
- [X] T008 Create `scripts/build_engine.sh` (bash, `set -euo pipefail`): run `opam exec -- clerk build`, locate the generated Python for target `sewp_engine` and the Catala Python stdlib modules it imports, copy them plus `catala_runtime.py` and `_build/libcatala/python/dates.py` (Catala #981, research R3) into `src/sewp_compliance/_engine/`; fail loudly if any file is missing; record the discovered paths in a comment
- [X] T009 [P] Create the static, branch-free display map in `src/sewp_compliance/citations.py`: one entry per `PolicyCitationCode` variant in data-model.md with `regime` (`SEWP_VI_POLICY`, `SBA`, `ECFR_FAR`, `NASA_RFO_PCD_25_53B`, `US_CODE`), `section` (using the section mapping in data-model.md, e.g. `Rfo16507_6cSetAsideExemption` = RFO 16.507-6(c)), and `label` (contracts/openapi.yaml `Citation`)
- [X] T010 Implement `src/sewp_compliance/adapter.py` per research R4/R8 and contracts/library.md: `to_engine_input(scenario)` builds generated input structs generically by field and enum variant name, rejecting unknown fields, unknown variants, malformed dates, and negative money for data-model.md `OrderFacts.order_value`, `OrderFacts.holder_cumulative_obligations`, `OrderFacts.holder_max_order_limit`, `CoAttestations.value_added_services_amount` with `ValueError`; `from_engine_output(result)` converts every output field generically (enums including `default_quote_window` to variant name, posting durations to day count, money to decimal string, citations via `citations.py`); map `Conflict` to `RULE_CONFLICT`, `NoValue` to `NO_RULE_APPLIES`, other `CatalaError` to `ENGINE_ERROR`
- [X] T011 Implement `evaluate(scenario) -> dict` in `src/sewp_compliance/__init__.py`: prepend `_engine/` to `sys.path`, import the generated `Sewp_order` module, call the `EvaluateOrder` scope function through `adapter.py`, and return the `{"ok": ...}` envelope from contracts/library.md
- [X] T012 Write `tests/python/test_engine.py`: (a) out-of-tree smoke test that copies the installed package to a temp dir and runs `evaluate` in a subprocess with a clean `PYTHONPATH`; (b) `citations.py` keys equal the generated `PolicyCitationCode` variants; (c) fail-closed: monkeypatch the scope function to raise `Conflict` and `NoValue` and assert the error envelope, never a verdict; (d) `ValueError` for an unknown field, an unknown enum variant, and negative money
- [X] T013 Run `./scripts/build_engine.sh` then `pytest`; fix until green

**Checkpoint**: `clerk test` and `pytest` pass; ordering-period, contract-ceiling, and holder-limit advisory checks work end to end

---

## Phase 3: User Story 1 - Check Category A NMR Waiver Status (Priority: P1) 🎯 MVP

**Goal**: Correct NMR status, waiver basis, and citation for every Category A technical area and carve-out (FR-007)

**Independent Test**: `opam exec -- clerk test` passes `test_nmr_waivers` and the US1 scenarios in `test_sewp_order`; spec US1 scenarios 1-6 hold via `evaluate()`

### Tests for User Story 1 ⚠️

- [X] T014 [P] [US1] Write failing assertion tests in `tests/catala/test_nmr_waivers.catala_en.md` covering data-model.md `ComplianceDetermination.nmr_status` and `ComplianceDetermination.nmr_waiver_basis`: each of the 7 `OrderFacts.technical_area` values with `GeneralAreaProduct`; every `OrderFacts.product_subtype` carve-out with matching vs. mismatching `OrderFacts.naics`; `ItStorageSystems` purchase vs. `RentalOrLease` (`OrderFacts.acquisition_mode`; rental is `NotApplicable` per 13 CFR 121.406(b)(4) in any area); `OtherServiceNaics` (`NotApplicable`); `SmallBusiness` set-aside at $15,000.00 vs. $15,000.01 and $350,000.00 vs. $350,000.01 and `EightA` at $100,000 (121.406(c), citing `SbaNmrSapExemption` only inside the exempt band); `AdpIoStorageOrSupport` under 334112 (`ClassWaiver`) vs. 334111 (`NaicsMismatchWarning`); `Scanner` in `ImagingEquipment` (`StandardNmrRequired` with `NoWaiverBasis`, citing `SewpNmrScannerExclusion`) vs. `ComputerPrinter` (`Class334118`); every individual-waiver case asserts `ProvisionalIndividualWaiver` and the `SewpNmrIndividualWaiverProvisional` citation; `MainframePeripheral` with `OrderFacts.co_purchased_with_mainframe` true vs. false; `TvOrVideoCamera` vs. `PhotoProjectionFilmEquipment`; `Unrestricted` Category A and Category B/C (`NotApplicable`); subtype outside its area and Category A set-aside with `NoTechnicalArea` (invalid); assert the expected citation in each case

### Implementation for User Story 1

- [X] T015 [US1] Implement scope `EvaluateNmr` in `src/catala/nmr_waivers.catala_en.md` (`> Module Nmr_waivers`) beneath quoted SEWP VI Category A NMR waiver text, 13 CFR 121.406(b)(3)-(4) and (c), and the SBA class waiver list descriptors (`sources/sba/`), following data-model.md "NMR" precedence and the subtype table quoting NASA's text from `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md` (SBA list governs over NASA's 334111/334112 and scanner listings, research R12; individual waivers are provisional, research R13); outputs `nmr_waiver_basis`, `nmr_status`, `nmr_inputs_valid`, `citations`
- [X] T016 [US1] Add `Nmr_waivers` and its test file to `clerk.toml`; wire `EvaluateNmr` into `EvaluateOrder` in `src/catala/sewp_order.catala_en.md` so data-model.md `ComplianceDetermination.nmr_status`, `ComplianceDetermination.nmr_waiver_basis`, and `ComplianceDetermination.inputs_valid` (now including `nmr_inputs_valid`) are exposed and citations are concatenated
- [X] T017 [US1] Add end-to-end assertions for spec US1 scenarios 1-6 to `tests/catala/test_sewp_order.catala_en.md`; make all tests pass with `opam exec -- clerk test`
- [X] T018 [US1] Review `opam exec -- clerk exceptions src/catala/nmr_waivers.catala_en.md --scope EvaluateNmr --variable nmr_waiver_basis` (and `nmr_status`); resolve any unintended sibling overlap with explicit labels; rebuild with `./scripts/build_engine.sh` and run `pytest`

**Checkpoint**: MVP - NMR determinations are correct, cited, and callable from Python

---

## Phase 4: User Story 2 - Check Category Eligibility, ITVAR Ratio, and Subcontracting Limits (Priority: P1)

**Goal**: Category eligibility with suggestion, quote window, ITVAR band check, and 52.219-14 trigger (FR-003 to FR-006)

**Independent Test**: `test_category_routing` and the US2 scenarios in `test_sewp_order` pass; spec US2 scenarios 1-5 hold via `evaluate()`

### Tests for User Story 2 ⚠️

- [X] T019 [P] [US2] Write failing assertion tests in `tests/catala/test_category_routing.catala_en.md` for data-model.md `ComplianceDetermination.category_eligible` and `ComplianceDetermination.eligible_category` (every `CoAttestations.predominant_scope` x `OrderFacts.target_category` pair; `Unrestricted` vs. set-aside in Category C), `ComplianceDetermination.default_quote_window` (`FiveBusinessDays` for A vs. `ThirtyDays` for B/C), `ComplianceDetermination.itvar_status` (`CoAttestations.value_added_services_amount` at 14.99%, 15%, 50%, 50.01% of `OrderFacts.order_value`; $0 order; services above order value; non-541519 NAICS), and `ComplianceDetermination.limitations_on_subcontracting` (`SmallBusiness` at $15,000.00 vs. $15,000.01 and $350,000.00 vs. $350,000.01, citing `Sba125_6f1LosSapExemption` only inside the exempt band; `EightA`, `Sdvosb`, `HubZone`, `Wosb`, `Edwosb` at $100,000; `Unrestricted` above SAT), each with its expected citation

### Implementation for User Story 2

- [X] T020 [US2] Implement scope `EvaluateCategoryRouting` in `src/catala/category_routing.catala_en.md` (`> Module Category_routing`) beneath quoted SEWP VI category text (Terms and Conditions A.1.2 and A.1.21) and quote-window text (program-page FAQ extract), 13 CFR 121.201 footnote 18, FAR 19.507(e)(1) and 52.219-14, and 13 CFR 125.6(a) and (f)(1), following data-model.md "Category routing" and "ITVAR" precedence; outputs the five fields above, `routing_inputs_valid`, and `citations`
- [X] T021 [US2] Add `Category_routing` and its test file to `clerk.toml`; wire into `EvaluateOrder` in `src/catala/sewp_order.catala_en.md` so `ComplianceDetermination.overall_compliant` also requires `category_eligible` and an `itvar_status` other than `BelowBandUseManufacturingNaics`/`AboveBandUseServiceNaics`, and `ComplianceDetermination.inputs_valid` includes `routing_inputs_valid`
- [X] T022 [US2] Add end-to-end assertions for spec US2 scenarios 1-5 to `tests/catala/test_sewp_order.catala_en.md`; run `opam exec -- clerk test`, `./scripts/build_engine.sh`, and `pytest`

**Checkpoint**: US1 and US2 both work independently

---

## Phase 5: User Story 3 - Check Fair Opportunity, J&A, Protest, and Ceiling Obligations (Priority: P2)

**Goal**: Fair-opportunity tier, brand-name, exception documentation, J&A approver and posting, debriefing, and protest findings with FAR or RFO citations (FR-008 to FR-012, FR-014); end-to-end checks of the FR-013 contract-ceiling block and holder-limit advisory implemented in T006/T007

**Independent Test**: `test_fair_opportunity` and the US3 scenarios in `test_sewp_order` pass; spec US3 scenarios 1-7 hold via `evaluate()`

### Tests for User Story 3 ⚠️

- [X] T023 [P] [US3] Write failing assertion tests in `tests/catala/test_fair_opportunity.catala_en.md` at and $0.01 above every threshold in data-model.md "Decision rules" ($15K, $40K, $350K, $900K, $7.5M, $10M civilian, $20M, $35M NASA/DoD-USCG, $90M civilian, $150M NASA/DoD-USCG) for `ComplianceDetermination.fair_opportunity_tier`, `ComplianceDetermination.brand_name_justification`, `ComplianceDetermination.brand_name_justification_with_solicitation`, `ComplianceDetermination.exception_documentation`, `ComplianceDetermination.ja_approver`, `ComplianceDetermination.ja_posting_deadline`, `ComplianceDetermination.enhanced_debriefing_required`, `ComplianceDetermination.gao_protest_jurisdiction`; plus each `CoAttestations.fair_opportunity_exception` (`LogicalFollowOn` rationale, `Urgency` 30-day posting, `StatutoryAuthority` at $350,000 invalid vs. $350,000.01 valid, `Part6ExceptionDodNasaUscg` invalid for `Civilian`), brand-name approver tiers above SAT, `CoAttestations.disclosure_compromises_security` (no J&A posting, no brand-name posting), set-aside exemption, a NASA order at $25,000,000.01 (no protest jurisdiction under either baseline), `CoAttestations.increases_scope_period_or_max_value` at $1, each `OrderFacts.placing_agency`, and both `OrderFacts.regulatory_baseline` values (identical outcomes, FAR vs. RFO citations); every case asserts its expected citations, and each FAR-baseline protest finding cites `FarOrderProtests` together with `Usc10_3406fProtests` or `Usc41_4106fProtests`

### Implementation for User Story 3

- [X] T024 [US3] Implement scope `EvaluateFairOpportunity` in `src/catala/fair_opportunity.catala_en.md` (`> Module Fair_opportunity`) beneath quoted eCFR FAR 16.505 ((a)(4)(i)-(iii), (a)(10), (b)(1)(i)-(iv), (b)(2)(i)(A)-(G), (b)(2)(ii)(A)-(D), (b)(6)), the corresponding RFO Part 16 model text incorporated by PCD 25-53B (16.507-1 to 16.507-7, including 16.507-6(b)-(f) and 16.507-7(b)-(c), and 16.508), and 10 U.S.C. 3406(f) / 41 U.S.C. 4106(f), following data-model.md "Fair opportunity" precedence and research R11 ($35M statutory protest threshold under both baselines); outputs `fo_inputs_valid` for the exception validity rules; thresholds declared once; FAR citations as base definitions and RFO citations as `exception` under `NasaRfoPart16Deviation` (research R6)
- [X] T025 [US3] Add `Fair_opportunity` and its test file to `clerk.toml`; wire its outputs and citations into `EvaluateOrder` in `src/catala/sewp_order.catala_en.md`, including `fo_inputs_valid` in `ComplianceDetermination.inputs_valid`
- [X] T026 [US3] Add end-to-end assertions for spec US3 scenarios 1-7 to `tests/catala/test_sewp_order.catala_en.md` (scenario 5: same outcomes, regime-specific citations; scenarios 6-7: contract-ceiling block vs. holder-limit advisory); run `opam exec -- clerk test`
- [X] T027 [US3] Review `clerk exceptions` for `ja_approver`, `exception_documentation`, and `gao_protest_jurisdiction` in `src/catala/fair_opportunity.catala_en.md`; resolve unintended overlaps; rebuild with `./scripts/build_engine.sh` and run `pytest`

**Checkpoint**: All rule domains implemented and tested

---

## Phase 6: User Story 4 - Demonstrate Traceability and the Warrant Boundary (Priority: P3)

**Goal**: Two-panel demo page with presets, thin HTTP wrapper, and HTML audit document (FR-016 to FR-018)

**Independent Test**: `pytest tests/python/test_api.py` passes; manual walkthrough of quickstart.md section 4; audit HTML shows quoted text above every rule

### Tests for User Story 4 ⚠️

- [X] T028 [P] [US4] Create the five presets from quickstart.md section 4 in `src/sewp_compliance/static/presets.json` (data only, shape per contracts/openapi.yaml `/presets.json`)
- [X] T029 [P] [US4] Write `tests/python/test_api.py` with FastAPI `TestClient`: each preset returns 200 with the expected fields from the quickstart.md table within 1 second (SC-003); toggling `OrderFacts.regulatory_baseline` changes only citations; 409 when the engine is monkeypatched to raise `Conflict`; 422 for an attestation field placed in `facts` and vice versa (warrant boundary, SC-005), an unknown enum, and negative money

### Implementation for User Story 4

- [X] T030 [US4] Implement `src/sewp_compliance/app.py`: FastAPI app serving `GET /` (`static/index.html`), `GET /presets.json`, and `POST /api/evaluate` with Pydantic models mirroring contracts/openapi.yaml (`extra="forbid"`) that delegate to `sewp_compliance.evaluate` and map the error envelope to 409; no compliance logic
- [X] T031 [US4] Build `src/sewp_compliance/static/index.html` (vanilla HTML/JS, no build step): preset picker, separate "Order Facts" and "CO Attestations" panels generated from field lists, submit to `/api/evaluate`, and a results panel rendering each field and its citation labels; no conditional compliance logic in JS (FR-018)
- [X] T032 [US4] Add `scripts/build_docs.sh` running `catala html` on the five modules into `_target/doc/` (clerk parses but does not build `[[doc]]` entries); build it and, for every `PolicyCitationCode` variant (SC-001), confirm the rule block that emits it is preceded by quoted policy text that matches its `sources/` file verbatim, adding or correcting quotes in `src/catala/*.catala_en.md`; enforce both checks in `tests/python/test_quotes.py`

**Checkpoint**: Full demo works end to end

---

## Phase 7: Polish & Cross-Cutting Concerns

- [X] T033 [P] Add `.github/workflows/ci.yml`: set up OCaml (`ocaml/setup-ocaml`), `opam install catala.1.3.2`, `clerk typecheck`, `clerk test`, `./scripts/build_engine.sh`, `./scripts/build_docs.sh`, set up Python 3.12, `pip install -e ".[dev]"`, `pytest`
- [X] T034 [P] Rewrite `README.md`: purpose, demo-scope and not-legal-advice disclaimer, layout (including `sources/` as the canonical policy collection), link to `specs/001-sewp-vi-order-compliance/quickstart.md`, the provisional and unverified findings (individual NMR waiver, ordering period per NASA program page, user-entered holder order limits, contract-level brand-name justification), and the open verifications from research.md
- [X] T035 Run every command in `specs/001-sewp-vi-order-compliance/quickstart.md` from a clean clone and correct any paths or commands that differ (e.g., clerk Python and HTML output locations)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: none
- **Foundational (Phase 2)**: after Setup; blocks all stories
- **US1, US2, US3 (Phases 3-5)**: each after Foundational; independent of each other except for
  sequential edits to the shared files `clerk.toml`, `src/catala/sewp_order.catala_en.md`, and
  `tests/catala/test_sewp_order.catala_en.md`
- **US4 (Phase 6)**: after Foundational; presets and API tests expect US1-US3 results, so run it
  last for the full demo (the page itself works with whatever modules exist)
- **Polish (Phase 7)**: after the desired stories

### Within Each Story

- Catala tests first (fail) → module → wire into `Sewp_order` → end-to-end assertions →
  `clerk exceptions` review → rebuild engine and `pytest`

### Parallel Opportunities

- T002, T003 in Setup
- T006 and T009 alongside T005/T007 work
- Story test files (T014, T019, T023) can be written in parallel with each other once T005 exists
- Modules T015, T020, T024 can be developed in parallel; their wiring tasks (T016, T021, T025)
  must be serialized
- T028 and T029 in US4; T033 and T034 in Polish

---

## Parallel Example: User Story 1

```bash
# While T015 (module) is in progress, another agent can write the tests:
Task: "Write failing assertion tests in tests/catala/test_nmr_waivers.catala_en.md (T014)"
# In parallel across stories after Phase 2:
Task: "Implement EvaluateNmr in src/catala/nmr_waivers.catala_en.md (T015)"
Task: "Implement EvaluateCategoryRouting in src/catala/category_routing.catala_en.md (T020)"
Task: "Implement EvaluateFairOpportunity in src/catala/fair_opportunity.catala_en.md (T024)"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Phase 1 Setup → Phase 2 Foundational
2. Phase 3 (US1): NMR matrix
3. **Stop and validate**: `clerk test`, `build_engine.sh`, `pytest`; call `evaluate()` on the
   storage purchase vs. lease scenario

### Incremental Delivery

1. Foundation → US1 (MVP) → US2 → US3 → US4 demo page → Polish
2. Each story adds outputs to `EvaluateOrder` without changing earlier outputs

---

## Notes

- [P] = different files, no dependency on incomplete tasks
- All compliance decisions live in `src/catala/`; Python and JS only convert and display
- Commit after each task or logical group; stop at any checkpoint to validate
