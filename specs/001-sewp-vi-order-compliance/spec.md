# Feature Specification: SEWP VI Pre-Order & Pre-Award Policy Compliance Validator

**Feature Branch**: `001-sewp-vi-order-compliance`  
**Created**: 2026-12-08  
**Status**: Approved  
**Input**: Pre-QRT and pre-award compliance validation for NASA SEWP VI task and delivery orders, separating Contracting Officer judgment attestations from deterministic acquisition rules across Category eligibility, Category A Nonmanufacturer Rule (NMR) waivers, and FAR Part 16 fair opportunity exceptions and order limits under both eCFR FAR 16.505(b) and NASA's Revolutionary FAR Overhaul (RFO) Part 16 Class Deviation.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Validate Category A Nonmanufacturer Rule (NMR) Waiver Eligibility (Priority: P1)

An acquisition specialist or Contracting Officer (CO) preparing a small-business set-aside product order under SEWP VI Category A enters the technical area, order-level NAICS code, product subtype, bundling context, and acquisition mode (purchase vs. rental/lease) to determine whether an Individual NMR Waiver, SBA Class NMR Waiver, or standard NMR compliance applies.

**Why this priority**: SEWP VI's 7-area Category A NMR matrix contains nested NAICS rules and leasing/product carve-outs not enforced by quote-routing tools, creating high risk of silent small-business compliance errors.

**Independent Test**: Validate Category A orders across all 7 technical areas—covering base waivers, excluded subtypes, rental/lease carve-outs, mainframe peripheral bundling, and non-set-aside gates—verifying exact NMR status and citations.

**Acceptance Scenarios**:

1. **Given** a Category A small-business set-aside order for *IT Storage Systems* under NAICS `541519` (fn 18) via **purchase**, **When** validated, **Then** the system returns `INDIVIDUAL_WAIVER` citing the SEWP VI IT Storage waiver rule.
2. **Given** the same *IT Storage Systems* order under `541519` (fn 18) acquired via **rental/lease**, **When** validated, **Then** the system revokes the waiver, returns `STANDARD_NMR_REQUIRED`, and cites the storage leasing exception.
3. **Given** a Category A small-business set-aside order under *Networking and Communication Equipment* for routers, bridges, or gateways, **When** validated with NAICS `334210`, **Then** it returns `CLASS_WAIVER`; **When** validated with `541519` (fn 18), **Then** it returns `NAICS_MISMATCH_WARNING` citing the router exclusion and `334210` Class Waiver rule.
4. **Given** an unrestricted Category A order or any Category B/C service order, **When** validated, **Then** it returns `NOT_APPLICABLE` with a gating citation.

---

### User Story 2 - Validate Category Routing & Set-Aside Guardrails (Priority: P1)

Before submitting an RFQ in SEWP QRT, a buyer or CO enters their CO scope classification attestation (Product/Solution, Enterprise-Wide Service, or Mission-Based Service), target SEWP VI Category (A, B, or C), order-level NAICS, and set-aside type to verify eligibility, default quote timelines, and IT Value Added Reseller (ITVAR) preconditions.

**Why this priority**: Categories B and C share service scope, but Category C is restricted exclusively to small businesses, and NAICS `541519` (fn 18) carries strict ITVAR preconditions.

**Independent Test**: Submit valid and invalid scope, Category (A/B/C), NAICS, and set-aside combinations (Unrestricted, SB, 8(a), SDVOSB, HUBZone, WOSB/EDWOSB) and verify pass/block verdicts, alternate category suggestions, and citations.

**Acceptance Scenarios**:

1. **Given** an **Unrestricted** service order targeted at **Category C**, **When** validated, **Then** the system blocks Category C eligibility, cites Category C's small-business-only restriction, and identifies **Category B** as valid.
2. **Given** a valid Category A order vs. a Category B or C order, **When** validated, **Then** the system outputs the cited default quote window (5 business days for Cat A; 30 days for Cat B/C).
3. **Given** a Category A order using NAICS `541519` (fn 18) without a CO attestation that value-added services represent 15%–50% of order value, **When** validated, **Then** the system flags an unmet ITVAR precondition with citation.

---

### User Story 3 - Validate Fair Opportunity Thresholds, J&A Tiers, RFO Toggle & Order Limits (Priority: P2)

A CO preparing a restricted-source solicitation or pre-award Delivery Order selects the regulatory baseline (`ECFR_FAR_16_505` or `NASA_RFO_PART_16_DEVIATION`) and enters order value, agency type, CO exception attestation, and Contract Holder ceiling figures to receive procedural obligations, J&A signature tiers, posting deadlines, protest flags, and ceiling checks.

**Why this priority**: QRT distributes RFQs, but the issuing agency CO remains legally responsible for FAR Part 16 procedures, J&A approvals, brand-name RFQ attachments, regime-accurate citations, and contract ceiling compliance.

**Independent Test**: Evaluate orders across every 2026 FAR dollar threshold ($15K, $40K, $350K, $900K, $7.5M, $10M, $20M, $25M, $90M, $150M), ceiling limits ($20B and holder Max Order Limit), agency types, and both `RegulatoryBaseline` values.

**Acceptance Scenarios**:

1. **Given** an order over $40,000 with a CO **Brand-Name** attestation, **When** validated pre-RFQ, **Then** the system requires attaching the brand-name justification *with the solicitation* inside QRT.
2. **Given** an order invoking a non-competitive statutory exception at $4,500,000, **When** validated, **Then** the system requires **Competition Advocate** J&A approval (over $900K to $20M) and post-award posting within 14 days (or 30 days if urgency is attested).
3. **Given** a $15,000,000 order placed by a **Civilian Agency** vs. **NASA**, **When** validated, **Then** the system flags **GAO Protest Jurisdiction Applies** for Civilian (over $10M) and **Exempt from Routine GAO Protest** for NASA (at or below $25M), while requiring over-$7.5M enhanced competition rules for both.
4. **Given** any scenario when toggling `ECFR_FAR_16_505` vs. `NASA_RFO_PART_16_DEVIATION`, **When** re-evaluated, **Then** section citations and any RFO-streamlined non-statutory procedures update to match the selected baseline while statutory thresholds remain intact.
5. **Given** an award where `order_value` exceeds `holder.max_order_limit` OR `holder.cumulative_obligations + order_value` exceeds `$20,000,000,000`, **When** validated, **Then** the system blocks compliance citing SEWP VI ceiling rules.

---

### User Story 4 - Audit Literate Policy Traceability & CO Warrant Boundary (Priority: P2)

A CO, policy reviewer, or auditor inspects the evaluation UI and the generated side-by-side policy audit document to confirm that discretionary CO judgments are separated from objective facts and every executable rule sits directly beneath verbatim regulatory prose.

**Why this priority**: Institutional trust requires strict warrant boundaries and human-verifiable 1:1 traceability between published policy and executable logic.

**Independent Test**: Inspect the UI/schema and static audit export to verify zero overlap between `OrderFacts` and `COAttestations` and 100% presence of verbatim source text above every encoded rule.

**Acceptance Scenarios**:

1. **Given** the schema and interactive UI, **When** viewing or entering an order, **Then** **Objective Order Facts** and **CO Judgment Attestations** occupy distinct data structures and UI panels.
2. **Given** the side-by-side audit export and any evaluation result, **When** tracing a verdict or warning, **Then** verbatim SEWP VI, eCFR FAR, or NASA RFO prose appears directly beside its rule logic with zero wrapper overrides.

---

### Edge Cases

* **Hybrid Multi-Subtype Category A Orders**: Orders bundling items across waiver categories (e.g., `541519-fn18` switches + excluded `334210` routers) evaluate against the CO's attested predominant NAICS while emitting a hybrid-bundling NMR warning when secondary excluded subtypes are flagged.
* **Standalone vs. Co-Purchased Mainframe Peripherals**: Under *IT Computer Systems* (`334111`), mainframe peripherals receive Class Waiver status *only* when `co_purchased_with_mainframe` is true.
* **Audio/Video Camera Sub-Exception**: Under *Audio/Video Equipment*, cameras/photo gear lose the `541519-fn18` Individual Waiver (falling under an SBA Class Waiver), *except* TV and video cameras, which resolve cleanly without conflict.
* **Agency vs. Regulatory Baseline Mismatch**: Pairing `NASA` with `ECFR_FAR_16_505` or a non-RFO `Civilian Agency` with `NASA_RFO_PART_16_DEVIATION` evaluates the chosen regime while emitting a cited mismatch advisory from the core rule engine.
* **SEWP VI Ordering Window**: Orders dated before Nov 1, 2026 or after Oct 31, 2036 are blocked as outside SEWP VI's 10-year ordering period.
* **Unranked Overlaps or Rule Gaps**: Any input triggering unprioritized conflicting exceptions or lacking a default rule fails closed with an explicit `PolicyConflictFinding`.

## Requirements *(mandatory)*

### Functional Requirements

* **FR-001**: System MUST partition inputs into disjoint structures:
  * **Objective Order Facts**: order value, order date, placing agency (`NASA`, `DOD_OR_USCG`, `CIVILIAN`), `RegulatoryBaseline` (`ECFR_FAR_16_505` or `NASA_RFO_PART_16_DEVIATION`), target Category (`A`, `B`, `C`), socioeconomic set-aside, order-level NAICS, Category A technical area, product subtype, acquisition mode (`PURCHASE` vs. `RENTAL_OR_LEASE`), `co_purchased_with_mainframe` flag, `has_secondary_excluded_subtypes` flag, holder cumulative obligations, and holder maximum order limit.
  * **CO Judgment Attestations**: predominant scope (`ITC_AV_PRODUCT_SOLUTION`, `ENTERPRISE_WIDE_SERVICE`, `MISSION_BASED_SERVICE`), predominant single-NAICS attestation, statutory fair-opportunity exception (`NONE`, `URGENCY`, `ONLY_ONE_SOURCE`, `LOGICAL_FOLLOW_ON`, `MINIMUM_GUARANTEE`, `STATUTORY_AUTHORITY`), brand-name peculiarity attestation, and ITVAR 15%–50% service-value attestation.
* **FR-002**: System MUST enforce SEWP VI's ordering window (Nov 1, 2026–Oct 31, 2036), blocking out-of-range dates with citation.
* **FR-003**: System MUST validate Category A (Products/Solutions), Category B (Enterprise-Wide Services, unrestricted or set-aside), and Category C (Mission-Based Services, small-business only) compatibility, plus ITVAR attestation preconditions whenever NAICS `541519` (fn 18) is used.
* **FR-004**: System MUST return cited default quote response windows (5 business days for Cat A; 30 days for Cat B/C).
* **FR-005**: System MUST evaluate Category A small-business set-aside orders across all **7 SEWP VI NMR Technical Areas** and carve-outs:
  1. *IT Computer Systems / Facilities*: `334111` Class Waiver (COTS laptops/tablets, mainframes + co-purchased peripherals, ADP I/O & storage, ASP).
  2. *IT Storage Systems*: `541519-fn18` Individual Waiver, **except** storage rental/leasing.
  3. *Networking & Communication*: `541519-fn18` Individual Waiver, **except** routers, bridges, and gateways (`334210` Class Waiver).
  4. *Imaging Equipment*: `541519-fn18` Individual Waiver, **except** inkjet, laser, plotter, multi-function, 3D printers, and scanners (`334118` Class Waiver).
  5. *IT Power & Cabling*: `541519-fn18` Individual Waiver.
  6. *Audio/Video Equipment*: `541519-fn18` Individual Waiver, **except** photo/photocopying gear, projectors, film/microfilm gear, and non-TV/non-video cameras (Class Waiver).
  7. *Security & Sensor Equipment*: `541519-fn18` Individual Waiver.
* **FR-006**: System MUST emit NMR status (`INDIVIDUAL_WAIVER`, `CLASS_WAIVER`, `STANDARD_NMR_REQUIRED`, `NAICS_MISMATCH_WARNING`, or `NOT_APPLICABLE`) with first-class `PolicyCitation` records.
* **FR-007**: System MUST evaluate fair opportunity procedures, J&A authorities, posting timers, agency/regime mismatch advisories, and GAO protest exposure under `ECFR_FAR_16_505` or `NASA_RFO_PART_16_DEVIATION`, emitting regime-accurate citations across:
  * Thresholds: Micro-purchase (at or below $15K), Brand-Name RFQ attachment (over $40K), SAT ($350K), Enhanced Competition & Debriefing (over $7.5M), and GAO Protest (over $10M Civilian; over $25M NASA/DoD/USCG).
  * J&A Authorities: CO (at or below $900K), Competition Advocate (over $900K to $20M), Head of Procuring Activity (over $20M to $90M Civilian / $150M NASA/DoD/USCG), and Senior Procurement Executive (above $90M / $150M).
  * Post-award J&A posting: within 14 days after award over SAT (30 days for urgency).
* **FR-008**: System MUST block awards exceeding the holder's Maximum Order Limit or SEWP VI's $20,000,000,000 contract ceiling.
* **FR-009**: System MUST generate a static side-by-side policy-to-logic audit artifact directly from rule sources showing verbatim SEWP VI, eCFR FAR, and NASA RFO prose above every encoded rule.
* **FR-010**: System MUST produce a Conflict/Gap report capturing any unranked overlapping rule exceptions or uncovered input gaps.
* **FR-011**: System MUST expose the engine as a stateless Apache 2.0 library, an HTTP API, and an interactive demo UI with edge-case presets.
* **FR-012**: API and UI layers MUST act strictly as pass-through adapters containing zero hardcoded compliance rules, thresholds, warnings, or citation tables.

### Key Entities

* **OrderScenario**: Disjoint container of `OrderFacts` and `COAttestations`.
* **RegulatoryBaseline**: Enum selecting `ECFR_FAR_16_505` or `NASA_RFO_PART_16_DEVIATION`.
* **ContractHolderLimitProfile**: Awardee Category, small-business flags, cumulative obligations against $20B, and Maximum Order Limit.
* **ComplianceDetermination**: Stateless result with overall status, Category verdict, quote window, NMR verdict, Fair Opportunity / J&A obligations, ceiling check, advisories, and `PolicyCitation` list.
* **PolicyCitation**: First-class rule output containing source regime (`SEWP_VI_POLICY`, `ECFR_FAR`, `NASA_RFO_DEVIATION`), section identifier, and rule summary.
* **PolicyConflictFinding**: Diagnostic record of any payload triggering an unprioritized overlap or missing-default gap.

## Success Criteria *(mandatory)*

### Measurable Outcomes

* **SC-001**: **100% Literate & Citation Traceability** — Every verdict, block, exclusion, obligation, and warning emits at least one regime-accurate `PolicyCitation`, and 100% of compliance logic appears beneath verbatim policy prose in the audit export with zero wrapper overrides.
* **SC-002**: **100% Rule & Boundary Test Coverage** — Automated tests cover all 7 Category A NMR areas and carve-outs, all Category A/B/C set-aside permutations, and every 2026 FAR/RFO dollar and ceiling boundary.
* **SC-003**: **Zero Silent Conflicts or Gaps** — Property-based testing across 5,000+ synthetic `OrderScenario` payloads (across both FAR baselines) produces zero unhandled missing-value errors or undocumented conflicts; any real statutory ambiguity is logged in the Conflict/Gap Report.
* **SC-004**: **Sub-Second Stateless Latency** — Single-order evaluation completes in under 50ms in-process and under 500ms end-to-end in the interactive UI.
* **SC-005**: **100% Warrant Boundary Integrity** — 100% of discretionary legal standards reside exclusively in `COAttestations` and remain visually separated from `OrderFacts`.

## Assumptions & Out of Scope

* **Excluded (Handled Upstream/Master-Level)**: QRT vendor-pool email distribution and master-contract Section 889 representations (`52.204-24`/`25`/`26`) are excluded as redundant.
* **Out of Scope**: Unstructured SOW/BOM NLP parsing, live NASA SEWP database integration, post-award invoicing, and PMO fee calculation.
