<!--
Sync Impact Report
- Version: N/A → 1.0.0
- Added Principles: I. Literate 1:1 Policy-to-Code Traceability; II. Explicit CO Warrant Boundary; III. Default-Logic Exception Discipline & Regime Modularity; IV. First-Class Deterministic Citations; V. Exhaustive Conflict & Gap Verification; VI. Zero-Lock-In Open Government Architecture
- Added Sections: Regulatory & Technical Constraints; Development Workflow & Quality Gates; Governance
- Templates Alignment: ✅ specs/001-sewp-vi-order-compliance/spec.md | ⚠ plan-template.md & tasks-template.md (enforce Principles I–VI during /speckit-plan and /speckit-tasks)
-->

# SEWP VI Policy Compliance Engine Constitution

## Core Principles

### I. Literate 1:1 Policy-to-Code Traceability (NON-NEGOTIABLE)
Every encoded acquisition rule MUST reside in a literate Catala source file (`.catala_en`) directly beneath the verbatim prose of the authoritative NASA SEWP VI Policy, eCFR FAR Part 16, or NASA Revolutionary FAR Overhaul (RFO) Class Deviation text it implements. Compliance logic, thresholds, warnings, and citation mappings MUST NEVER be authored, patched, or overridden in downstream Python wrappers (`FastAPI`, `Pydantic`, or UI code). If logic is not compiled from `.catala_en` and visible in the `catala html` side-by-side audit export, it MUST NOT influence a verdict.

*Rationale*: Contracting Officers and auditors require proof that executable checks match published acquisition policy line-for-line without hidden developer heuristics.

### II. Explicit Contracting Officer Warrant Boundary (NON-NEGOTIABLE)
The system MUST enforce a strict structural boundary between **Objective Order Facts** (dollar value, dates, agency category, regulatory baseline, NAICS, technical area, product subtype, purchase vs. lease mode, bundling flags, contract ceilings) and **Contracting Officer (CO) Judgment Attestations** (predominant Product vs. Service scope, multi-item NAICS predominance, factual validity of statutory fair-opportunity exceptions, brand-name peculiarity, ITVAR 15%–50% value-added service ratio). Discretionary legal standards MUST enter Catala exclusively as typed attestation inputs and remain visually segregated in all schemas, APIs, and UIs.

*Rationale*: Software cannot hold a CO warrant. Separating discretionary human judgment from deterministic statutory consequences prevents black-box overreach.

### III. Default-Logic Exception Discipline & Regulatory Regime Modularity
Rules MUST use Catala's prioritized default logic (`definition ... under condition ... consequence equals` with explicit `exception` blocks) mirroring statutory general rules and carve-outs rather than flattened `if/elif/else` trees. Multi-regime support (`ECFR_FAR_16_505` vs. `NASA_RFO_PART_16_DEVIATION`) MUST encode shared statutory rules once and model RFO section renumbering or procedural deltas as scoped `exception` overrides. Domain modules MUST be cleanly split via `clerk.toml` rather than placed in a single monolith.

*Rationale*: Default logic preserves legal isomorphism, isolates regulatory deviations to clean diffs, and keeps literate HTML exports readable.

### IV. First-Class Deterministic Citations
Every verdict, rejection, gating exclusion, waiver status, J&A tier, procedural obligation, and advisory notice MUST emit structured `PolicyCitation` outputs modeled directly as first-class Catala types inside the rule scopes that trigger them. Wrappers MUST NOT scrape `--trace` logs or maintain external Python citation tables.

*Rationale*: Statutory citations are a primary legal output and must switch deterministically with compiled Catala logic when inputs or regulatory regimes change.

### V. Exhaustive Conflict & Gap Verification
Because Catala raises unprioritized overlapping exceptions (`ConflictError`) and missing defaults (`NoValueProvided`) at evaluation time, every module MUST pass three gates before merge:
1. Static exception-tree review (`catala exceptions`) confirming intentional precedence on sibling exceptions.
2. Deterministic scenario tests covering 100% of base rules, carve-outs (all 7 Category A NMR areas), and FAR/RFO dollar thresholds.
3. Combinatorial fuzzing (`pytest` + `hypothesis`) across at least 5,000 synthetic payloads spanning both FAR baselines, cataloging any genuine policy ambiguity in the Conflict/Gap Report.

*Rationale*: Silent precedence errors or uncovered gaps cause unlawful sole-source awards, invalid small-business set-asides, or bid protests.

### VI. Zero-Lock-In Open Government Architecture
All Catala sources, compiled Python modules, schemas, and API wrappers MUST remain free of proprietary runtime dependencies or database lock-in under the Apache 2.0 license. The compiled engine (`catala python`) MUST run as a pure, stateless Python library invocable directly in-process or via a thin REST wrapper.

*Rationale*: Federal acquisition portals need drop-in, auditable compliance packages hostable anywhere upstream of NASA SEWP QRT.

## Regulatory & Technical Constraints

- **Policy Snapshot**: Rules anchor to NASA SEWP VI Contracting Info & Policy (Nov 1, 2026–Oct 31, 2036), late-2026 FAR thresholds ($15K MPT, $40K brand-name posting, $350K SAT, $7.5M enhanced competition, $10M/$25M protest caps, $900K/$20M/$90M/$150M J&A tiers), and NASA's RFO Part 16 Class Deviation.
- **QRT Boundary**: Validate pre-QRT eligibility/attachments and pre-award order files only; do not duplicate QRT vendor-pool RFQ routing or master-contract Section 889 representations.
- **Toolchain & Performance**: Orchestrate builds with `clerk` (`clerk build`, `clerk test`), `catala html`, and `catala json_schema`, targeting Python 3.11+, `FastAPI`, and `pytest` + `hypothesis`. Single-order evaluation MUST complete in less than 50ms in-process and less than 500ms via local HTTP.

## Development Workflow & Quality Gates

1. **Text-First Authoring**: Paste verbatim SEWP VI, FAR, or RFO headings and prose into `.catala_en` before encoding rules beneath them.
2. **Plan Constitution Check**: Every `/speckit-plan` artifact MUST verify Principles I–VI, confirming pass-through wrappers and disjoint `OrderFacts` / `COAttestations` schemas.
3. **Pre-Merge Gate**: Changes merge only when `clerk typecheck`, `clerk test`, `catala exceptions` review, `catala python` + `pytest`/`hypothesis` suites, and `catala html` generation all succeed cleanly.

## Governance

This Constitution governs all specs, plans, tasks, and code in this repository.

- **Amendments**: Require a PR updating this file, its Sync Impact Report comment, and any affected `specs/` or `.specify/templates/` files.
- **Versioning**: Semantic Versioning (`MAJOR` for principle removals/weakening; `MINOR` for new principles, regimes, or gates; `PATCH` for clarifications or inflation-threshold snapshot updates).
- **Enforcement**: Violations of Principles I or II are merge-blocking defects during `/speckit-plan`, `/speckit-analyze`, and code review.

**Version**: 1.0.0 | **Ratified**: 2026-12-08 | **Last Amended**: 2026-12-08
