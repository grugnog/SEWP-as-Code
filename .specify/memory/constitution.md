<!--
Sync Impact Report
- Version change: 1.2.1 → 1.2.2 (PATCH: policy snapshot now cites the SEWP VI Terms and
  Conditions excerpts for categories, contract ceiling, and FAR 52.216-19 order limits)
- Prior amendment (1.2.0 → 1.2.1, PATCH): terminology clarifications from /speckit-analyze
- Modified principles:
  - I. Literate Policy-to-Code Traceability: the SBA regime is named as 13 CFR 121 and 125 plus
    the SBA NMR class waiver list (the list is not 13 CFR text).
  - III. Default-Logic Exceptions & Regime Modularity: baselines named by their data-model enum
    variants (`EcfrFar16505`, `NasaRfoPart16Deviation`); no change in meaning.
- Prior amendment (1.1.0 → 1.2.0, MINOR): provisional/unverified labeling rule in Principle I;
  policy snapshot updated for the dated 2026-12-09 NASA extracts.
- Modified sections: none
- Added sections: none
- Removed sections: none
- Templates: plan/spec/tasks templates resolve this file at runtime; no template edits needed.
- Dependent artifacts reconciled: specs/001-sewp-vi-order-compliance/{spec,research,data-model,
  plan,quickstart,tasks}.md, contracts/openapi.yaml, contracts/library.md, checklists/requirements.md.
- Deferred TODOs: none
-->
# SEWP-as-Code Constitution

## Core Principles

### I. Literate Policy-to-Code Traceability (NON-NEGOTIABLE)

Every encoded acquisition rule (eligibility check, threshold, waiver, obligation, or advisory)
MUST live in a literate Catala source file (`*.catala_en.md`) directly beneath the quoted policy
text it implements (NASA SEWP VI policy, SBA (13 CFR 121 and 125, and the SBA NMR class waiver
list), eCFR FAR, NASA RFO Part 16
Class Deviation PCD 25-53B, or the U.S. Code). Quoted text MUST be taken from the canonical,
dated source collection indexed in `sources/README.md`, and each quote MUST name its source
file or official link. Where sources conflict, a statute prevails over regulatory text that has
not yet been conformed to it, and SBA's class waiver list prevails over agency summaries of it;
each such resolution MUST be recorded in the feature's `research.md`. A rule without a
canonical source MUST NOT be encoded until one is added. A finding that rests only on an agency
summary of a governing instrument that has not been collected (or on an assumption the sources
cannot verify) MUST be labeled provisional or unverified in its output or assumptions, and the
missing source MUST be listed in `sources/README.md` and `research.md`. Compliance logic MUST NOT be authored,
patched, or overridden in Python, HTTP, or UI code. A rule that is not compiled from Catala
source MUST NOT influence a verdict.

*Rationale*: Contracting Officers and auditors must be able to read the policy and the executable
rule side by side and confirm they match, with no hidden wrapper heuristics.

### II. Contracting Officer Warrant Boundary (NON-NEGOTIABLE)

Inputs MUST be split into two disjoint structures in every schema, API, and UI:

- **Order Facts**: objective, verifiable attributes (value, date, agency, regulatory baseline,
  category, set-aside, NAICS, technical area, product subtype, acquisition mode, holder limits).
- **CO Attestations**: discretionary determinations only a warranted Contracting Officer can make
  (predominant scope, value-added services amount, fair-opportunity exception, brand-name
  peculiarity, scope/period/max-value increase, whether disclosure would compromise
  security).

The engine MUST treat attestations as given inputs and MUST NOT infer or second-guess them. The
UI MUST present the two structures in visually separate panels.

*Rationale*: Software cannot hold a CO warrant. Separating judgment from deterministic rules
keeps every automated consequence legally defensible.

### III. Default-Logic Exceptions & Regime Modularity

Rules MUST use Catala default logic (general definition plus labeled `exception` blocks) that
mirrors the statutory general-rule/carve-out structure, not flattened if/else trees. Shared
statutory thresholds MUST be declared once; regime differences between the eCFR FAR 16.505
(`EcfrFar16505`) and NASA RFO Part 16 deviation (`NasaRfoPart16Deviation`) baselines MUST be expressed as scoped exceptions (typically citation
overrides), never as duplicated rule sets. Rule domains MUST be separate Catala modules.

*Rationale*: Default logic preserves legal isomorphism and keeps regulatory deltas small and
reviewable.

### IV. Typed Citations & Logic-Free Adapters

Because Catala has no string type, every verdict, block, obligation, and advisory MUST emit one or
more `PolicyCitationCode` enumeration values from the Catala scope that triggered it. Python
adapters MAY hold a static, branch-free map from citation code to display label; adapters MUST NOT
decide which citations apply and MUST NOT scrape `--trace` output.

*Rationale*: Citation selection is policy logic and therefore belongs in Catala (Principle I).

### V. Verified, Fail-Closed Determinism

Every rule MUST be covered by Catala `#[test]` assertion scopes, including both sides of each
dollar, percentage, and date boundary it encodes. Sibling exceptions on key decision outputs
MUST be reviewed with `clerk exceptions`. Any runtime Catala conflict or missing-value error MUST
surface as an explicit error result, never as a silent default or a compliant verdict.

*Rationale*: Silent precedence errors produce unlawful awards; boundary tests catch off-by-one
threshold mistakes cheaply.

### VI. Demo-First Simplicity & Open Architecture

Build the smallest thing that demonstrates the rules end to end; add capability only when a
spec requirement needs it (YAGNI). The engine MUST be a stateless Python library compiled from
Catala, usable in-process without a server, with at most a thin HTTP wrapper and single static
page for the demo. No databases, no proprietary dependencies, no Catala external modules; all
code is Apache-2.0 licensed.

*Rationale*: A small, open, embeddable core is easy to audit, reuse in agency portals, and
iterate on after the demo.

## Regulatory & Technical Constraints

- **Policy snapshot** (as indexed in `sources/README.md`): FAR and 13 CFR as of 2025-10-01
  ($15K MPT, $40K brand-name posting, $350K SAT, $7.5M enhanced fair opportunity,
  $900K / $20M / $90M-$150M J&A tiers; ITVAR band 15%-50%); order protests above $10M civilian
  (41 U.S.C. 4106(f)) and above $35M DoD-NASA-USCG (10 U.S.C. 3406(f) as amended by
  Pub. L. 118-159, which supersedes the $25M still printed in FAR 16.505(a)(10)); NASA PCD
  25-53B (2026-07-10) with the FAR Council RFO Part 16 model text it incorporates; NASA SEWP VI
  program terms: category scopes (A.1.2, A.1.21), the $20B per-contract ceiling (A.1.12), and
  FAR 52.216-19 order limitations (A.1.10) from the dated SEWP VI Terms and Conditions excerpts
  (2026-05-21 PDF); the ordering period 2026-11-01 to 2036-10-31 (contract A.1.6 still shows
  `TBD`), default quote windows of 5 business days for Category A and 30 days for B/C, and the
  Category A NMR matrix from NASA's dated public extracts (2026-12-09).
  Individual NMR waiver results are provisional until SBA's signed determination is collected;
  exceeding a holder's maximum order is advisory (the holder may return the order within seven
  days under FAR 52.216-19(d)) and kept distinct from the contract ceiling. Threshold changes are PATCH amendments to code and this snapshot.
- **System boundary**: Validate pre-RFQ and pre-award order compliance only. Do not replicate
  SEWP QRT vendor routing, master-contract clauses (e.g., Section 889), or PMO intake.
- **Catala usage**:
  - Model discrete domains and citations as non-recursive enumerations; no string fields.
  - Express posting windows in `day` durations only; represent business-day quote-window
    defaults as enumeration values (no holiday calendar); compare ordering-period bounds
    against explicit date literals.
  - Compute percentages as exact `money / money` decimals, guarding division by zero.
  - `--input` JSON is unsupported with `--backend`; Python adapters MUST construct generated
    Python scope inputs directly.
- **Packaging**: The packaged Python engine MUST import cleanly outside the Catala build tree.
  Until Catala issue #981 is resolved, the build MUST vendor the Catala Python runtime, including
  `dates.py`, alongside the generated modules.
- **Stack**: Catala/`clerk` (OCaml interpreter + Python backend), Python 3.12+, `pytest`;
  FastAPI only as the thin demo wrapper.

## Development Workflow & Quality Gates

1. **Text first**: Quote the governing policy text in the `.catala_en.md` file before writing the
   code block beneath it.
2. **Plan gate**: Every `/speckit-plan` MUST include a Constitution Check against Principles
   I-VI and record any justified deviation in Complexity Tracking.
3. **Merge gate**: A change merges only when `clerk typecheck`, `clerk test` (Catala assertion
   tests), `clerk exceptions` review of changed decision outputs, and `pytest` (packaged import
   smoke test plus adapter tests) all pass.

## Governance

This constitution governs all specifications, plans, tasks, and code in this repository and
supersedes conflicting practices.

- **Amendments**: Made by pull request updating `.specify/memory/constitution.md`, with a
  temporary Sync Impact Report for review and reconciliation of affected `specs/` artifacts.
- **Versioning**: Semantic versioning. MAJOR for removing or weakening a principle; MINOR for a
  new principle, materially expanded guidance, a new regulatory regime, or a new mandatory gate;
  PATCH for clarifications and threshold snapshot updates.
- **Compliance review**: Reviewers and `/speckit-analyze` MUST check Principles I and II on every
  change; unjustified violations of either are merge-blocking.

**Version**: 1.2.2 | **Ratified**: 2026-12-09 | **Last Amended**: 2026-12-09
