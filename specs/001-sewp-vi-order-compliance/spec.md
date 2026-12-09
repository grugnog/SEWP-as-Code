# Feature Specification: SEWP VI Order Compliance Validator (Demo)

**Feature Branch**: `001-sewp-vi-order-compliance`

**Created**: 2026-12-09

**Status**: Draft

**Input**: User description: "Pre-RFQ and pre-award compliance validation for NASA SEWP VI task and
delivery orders that separates Contracting Officer judgment attestations from deterministic
acquisition rules, covering Category A/B/C eligibility and ITVAR guardrails, the Category A
Nonmanufacturer Rule (NMR) waiver matrix, and FAR Part 16 fair opportunity rules under both eCFR
FAR 16.505 and the NASA RFO Part 16 Class Deviation (PCD 25-53B). Demo scope: keep it minimal."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Check Category A NMR Waiver Status (Priority: P1)

A Contracting Officer (CO) or acquisition specialist preparing a small-business set-aside product
order under SEWP VI Category A enters the technical area, product subtype, order-level NAICS
code, and acquisition mode (purchase or rental/lease) and learns whether an Individual NMR
Waiver (provisional until SBA's signed determination is collected), an SBA Class NMR Waiver, or
standard NMR compliance applies, with the policy citation.

**Why this priority**: The seven-area Category A NMR matrix has NAICS- and subtype-specific
carve-outs that no ordering tool enforces; getting it wrong silently invalidates a small-business
award. It is the most distinctive value of the demo.

**Independent Test**: Evaluate Category A set-aside orders covering every technical area and
every carve-out and confirm the NMR status and citation for each.

**Acceptance Scenarios**:

1. **Given** a $500,000 Category A small-business set-aside purchase in *IT Storage Systems*
   under NAICS 541519 (footnote 18), **When** evaluated, **Then** the result is
   `PROVISIONAL_INDIVIDUAL_WAIVER` citing NASA's IT Storage Systems waiver summary.
2. **Given** the same order acquired by **rental or lease**, **When** evaluated, **Then** the
   result is `NOT_APPLICABLE` citing 13 CFR 121.406(b)(4) (a rental is a service) and the SEWP VI
   storage rental/lease exclusion.
3. **Given** a $500,000 Category A set-aside order for routers, bridges, or gateways in
   *Networking and Communication*, **When** evaluated with NAICS 334210, **Then** the result is
   `CLASS_WAIVER`; **When** evaluated with 541519 (footnote 18), **Then** the result is
   `NAICS_MISMATCH_WARNING` citing the router carve-out and the expected NAICS 334210.
4. **Given** an unrestricted Category A order, or any Category B or C order, **When** evaluated,
   **Then** the result is `NOT_APPLICABLE` with a citation explaining why NMR does not apply.
5. **Given** a Category A **small business** set-aside purchase valued above $15,000 and at or
   below $350,000, **When** evaluated, **Then** the result is `NOT_APPLICABLE` citing 13 CFR
   121.406(c); **Given** the same order as an **8(a)** set-aside, **Then** NMR applies and the
   waiver matrix is evaluated.
6. **Given** a $500,000 Category A set-aside order for scanners in *Imaging Equipment*, **When**
   evaluated with any NAICS, **Then** the result is `STANDARD_NMR_REQUIRED`: NASA excludes
   scanners from the individual waiver, and SBA's 334118 class waiver covers computer printers
   only.

---

### User Story 2 - Check Category Eligibility, ITVAR Ratio, and Subcontracting Limits (Priority: P1)

Before issuing an RFQ, a CO enters the target SEWP VI category, set-aside, NAICS, order value,
their attestation of predominant scope (product solution vs. service), and, when using NAICS
541519 footnote 18, their attested value of value-added services. The system confirms category
eligibility (suggesting an alternative when blocked), the default quote window, the ITVAR
service-share check, and whether Limitations on Subcontracting applies.

**Why this priority**: Categories B and C overlap in service scope but Category C is
small-business-only (Group C1), and the ITVAR 15%-50% service-share band is easy to violate unknowingly.
These are the first checks every order needs.

**Independent Test**: Evaluate combinations of category, scope, set-aside, and service-share
values on both sides of each boundary and confirm pass/block verdicts, suggestions, and
citations.

**Acceptance Scenarios**:

1. **Given** an **unrestricted** service order targeted at **Category C**, **When** evaluated,
   **Then** the order is blocked citing Category C's small-business-only restriction and
   **Category B** is suggested.
2. **Given** a product-solution scope targeted at Category B or C (or a service scope targeted at
   Category A), **When** evaluated, **Then** the order is blocked and the matching category is
   suggested.
3. **Given** a Category B or C order, **When** evaluated, **Then** the default quote window is 30
   days; **Given** a Category A order, **Then** it is 5 business days; both are adjustable by the
   CO for the requirement.
4. **Given** a Category A order under NAICS 541519 (footnote 18) whose attested value-added
   services are **10%** or **60%** of order value, **When** evaluated, **Then** an ITVAR violation
   is flagged citing 13 CFR 121.201 footnote 18 (directing to a manufacturing NAICS below 15% or
   the predominant service NAICS above 50%); at exactly **15%** and **50%** it passes.
5. **Given** a small business set-aside order above $350,000, **When** evaluated, **Then** the
   Limitations on Subcontracting obligation (FAR 19.507(e)(1), 52.219-14; 13 CFR 125.6) is
   reported; at exactly $350,000 it is not (13 CFR 125.6(f)(1)); **Given** an 8(a), SDVOSB,
   HUBZone, WOSB, or EDWOSB set-aside order of any value, **Then** it is reported.

---

### User Story 3 - Check Fair Opportunity, J&A, Protest, and Ceiling Obligations (Priority: P2)

A CO selects the regulatory baseline (eCFR FAR 16.505 or NASA RFO Part 16 deviation) and enters
order value, placing agency, and their attestations (fair-opportunity exception, brand-name
peculiarity, scope/period/max-value increase, whether disclosure would compromise security) plus
the contract holder's maximum order limit and cumulative obligations. The system returns the
fair opportunity tier and procedure, documentation and J&A approval level, posting deadline,
debriefing and GAO protest exposure, the contract ceiling check, and a holder order-limit
advisory, all with regime-accurate citations.

**Why this priority**: These obligations fall on the ordering CO, not the ordering tool, and
change with both dollar value and regulatory regime. They build on the order data from Stories 1
and 2.

**Independent Test**: Evaluate orders on both sides of every dollar threshold, with and without
exceptions and set-asides, for each agency type and both baselines, and confirm each obligation
and citation.

**Acceptance Scenarios**:

1. **Given** an order above $15,000 with a brand-name attestation, **When** evaluated, **Then** a
   brand-name justification is required (FAR 16.505(a)(4)(i)-(ii) or RFO 16.507-7(a)-(b)), as a
   file rationale at or below $350,000 and as a formal justification approved at the J&A level
   above $350,000; **When** the order is above $40,000, **Then** the justification must also be
   posted or provided with the solicitation (FAR 16.505(a)(4)(iii)(A) or RFO 16.507-7(c)(1)),
   unless the CO attests that disclosure would compromise security.
2. **Given** an order above $15,000 and at or below $350,000 invoking a fair-opportunity
   exception, **When** evaluated, **Then** no formal J&A is required but the exception basis must
   be documented in the file (including the scope/period/value relationship for a logical
   follow-on).
3. **Given** an unrestricted $4,500,000 order invoking an exception, **When** evaluated, **Then** a
   formal J&A approved by the agency Competition Advocate (non-delegable) and public posting
   within 14 days of award are required (30 days when the exception is urgency); **When** the CO
   attests that disclosure would compromise security, **Then** no posting is required; **Given**
   the same order as a small-business set-aside, **Then** it is exempt from J&A, approval, and
   posting (FAR 16.505(b)(2)(i)(F) or RFO 16.507-6(c)).
4. **Given** a $15,000,000 order, **When** placed by a civilian agency, **Then** GAO protest
   jurisdiction applies (above $10M); **When** placed by NASA, **Then** it does not (at or below
   $35M, 10 U.S.C. 3406(f)); both require enhanced fair opportunity and debriefing (above $7.5M); **When** the CO
   attests the order increases contract scope, period, or maximum value, **Then** GAO protest
   jurisdiction applies at any value.
5. **Given** any order, **When** the baseline is switched between eCFR FAR 16.505 and the NASA RFO
   deviation, **Then** citations switch to the selected regime (16.505 vs. 16.507-x / 16.508)
   and all dollar-based outcomes stay the same.
6. **Given** an order that would push the holder's cumulative obligations above $20 billion,
   **When** evaluated, **Then** the order is blocked citing the SEWP VI contract ceiling.
7. **Given** an order value above the holder's maximum order limit but within the contract
   ceiling, **When** evaluated, **Then** the result is not blocked; it reports an advisory that
   the order exceeds the holder's maximum order limit and that the holder may return it within
   seven days of issuance with written notice (FAR 52.216-19(d), Terms and Conditions A.1.10).

---

### User Story 4 - Demonstrate Traceability and the Warrant Boundary (Priority: P3)

A CO, policy reviewer, or auditor uses the demo page to enter or load a preset order and reads
the generated policy audit document to confirm that discretionary CO judgments are kept apart
from objective facts and that every rule sits directly beneath the policy text it implements.

**Why this priority**: It turns the rules engine into a convincing demo and builds trust, but it
depends on Stories 1-3 having rules to show.

**Independent Test**: Load each preset on the demo page and confirm the two separate input panels
and cited results; open the audit document and confirm every rule is preceded by quoted policy
text.

**Acceptance Scenarios**:

1. **Given** the demo page, **When** a user enters or loads an order, **Then** Order Facts and CO
   Attestations appear in separate, labeled panels and the result lists each finding with its
   human-readable citation.
2. **Given** the audit document, **When** a reviewer traces any citation in a result, **Then** the
   quoted SEWP VI, SBA, FAR, RFO, or U.S. Code text from `sources/` appears directly above the
   rule that produced it.

---

### Edge Cases

- **Ordering window**: Orders dated before 2026-11-01 or after 2036-10-31 are blocked as outside
  the SEWP VI ordering period.
- **Exact thresholds**: Every threshold uses "above" semantics as written in policy (e.g., $350,000
  exactly is at, not above, the SAT); tests cover both sides.
- **Protest threshold conflict**: FAR 16.505(a)(10) as of 2025-10-01 still prints $25M for
  DoD, NASA, and USCG, but 10 U.S.C. 3406(f) (as amended by Pub. L. 118-159) and RFO 16.508 use
  $35M; the statute governs under both baselines, and the FAR-baseline result cites both.
- **Rentals and service NAICS**: Rentals are services and service NAICS (other than 541519
  footnote 18) are outside the nonmanufacturer rule (13 CFR 121.406(b)(3)-(4)); NMR is
  `NOT_APPLICABLE`.
- **Mainframe peripherals**: In *IT Computer Systems*, mainframe peripherals get the class waiver
  only when co-purchased with a mainframe; standalone they require standard NMR compliance.
- **NASA summary vs. SBA list**: NASA's NMR page lists ADP input/output and storage devices
  under 334111 as well as 334112, and scanners under 334118; SBA's class waiver list covers
  them only under 334112 and lists only computer printers under 334118. The SBA list governs, so
  ADP devices under 334111 get `NAICS_MISMATCH_WARNING` and scanners get `STANDARD_NMR_REQUIRED`.
- **Holder limit vs. contract ceiling**: Exceeding a holder's maximum order limit is an advisory,
  not a block, because the holder must honor the order unless it returns it within seven days
  (FAR 52.216-19(d)); only exceeding the $20 billion per-contract ceiling (A.1.12) blocks.
- **Product-based services in Category A**: Site planning, installation, integration, and
  product engineering services that directly support in-scope IT products may be ordered under
  Category A (A.1.21); the CO attests such an order as `ProductSolution` scope.
- **Audio/video cameras**: Photographic, projection, film, photocopying, and microfilm equipment
  (including still cameras) fall under the 333316 class waiver, but TV and video cameras keep
  the 541519 footnote 18 individual waiver.
- **Invalid combinations**: A product subtype that does not belong to the chosen technical area,
  a Category A set-aside order with no technical area, attested services exceeding the order
  value, the statutory-authority exception at or below $350,000, or the Part 6 exception for a
  civilian agency, is reported as an invalid order (blocked, with explanation) rather than
  guessed at.
- **Zero-value order**: The ITVAR ratio is not evaluated (no division by zero).
- **Rule conflict or gap**: If two rules give conflicting answers, or no rule covers an input, the
  system returns an explicit error naming the problem and never a compliant verdict.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST accept an order as two disjoint input groups:
  - **Order Facts**: order value, order date, placing agency (NASA, DoD or USCG, civilian),
    regulatory baseline (eCFR FAR 16.505 or NASA RFO Part 16 deviation), target category (A, B,
    C), set-aside (unrestricted, small business, 8(a), SDVOSB, HUBZone, WOSB, EDWOSB), order-level
    NAICS, Category A technical area, product subtype, acquisition mode (purchase, rental/lease),
    mainframe co-purchase flag, holder cumulative obligations, and holder maximum order limit.
  - **CO Attestations**: predominant scope (product solution, enterprise-wide service,
    mission-based service), value-added services amount, fair-opportunity exception (none,
    urgency, only one source, logical follow-on, minimum guarantee, statutory authority above
    the SAT, Part 6 exception for DoD/NASA/USCG), brand-name peculiarity, whether the order
    increases contract scope, period, or maximum value, and whether public disclosure of a
    justification would compromise national security or create other security risks.
- **FR-002**: System MUST block orders dated outside 2026-11-01 through 2036-10-31.
- **FR-003**: System MUST validate category eligibility: product-solution scope (including
  product-based services under A.1.21) requires Category A; service scope requires Category B or
  C (product-only requirements are out of scope for both); Category C requires a small-business
  set-aside (Group C1). When
  blocked, it MUST suggest the eligible category.
- **FR-004**: System MUST report the default quote window: 5 business days for Category A and 30
  days for Categories B and C. The CO may adjust the window; the system reports only the default
  and takes no adjusted-window input.
- **FR-005**: For orders using NAICS 541519 footnote 18, System MUST compute value-added services
  divided by order value and report: within 15%-50% inclusive (valid), below 15% (use a
  manufacturing NAICS), or above 50% (use the predominant service NAICS); a ratio outside the band
  blocks the order.
- **FR-006**: System MUST report the Limitations on Subcontracting obligation (FAR 19.507(e)(1)
  and 52.219-14; 13 CFR 125.6) for small business set-aside orders above $350,000 and for 8(a),
  SDVOSB, HUBZone, WOSB, and EDWOSB set-aside orders of any value; small business set-asides
  above $15,000 and at or below $350,000 are exempt (13 CFR 125.6(f)(1)).
- **FR-007**: NMR applies only to Category A set-aside purchases under a manufacturing NAICS or
  541519 footnote 18, excluding small business set-asides above $15,000 and at or below $350,000
  (13 CFR 121.406(b)(3)-(4), (c)). When it applies, System MUST determine NMR status from the
  waiver basis of the technical area and subtype, then check the order's NAICS against it. Class
  waiver carve-outs follow the SBA class waiver list descriptors:

  | Technical area | Default basis | Carve-outs |
  |---|---|---|
  | IT Computer Systems | None (standard NMR) | Laptops/tablets, mainframes, co-purchased mainframe peripherals: class 334111; ADP I/O and storage devices, support equipment and supplies: class 334112 |
  | IT Storage Systems | Individual 541519 fn 18 | Rental/lease: NMR not applicable (rental is a service) |
  | Networking & Communication | Individual 541519 fn 18 | Routers, bridges, gateways: class 334210 |
  | Imaging Equipment | Individual 541519 fn 18 | Computer printers (inkjet, laser, plotter, multifunction, 3D): class 334118; scanners: none (standard NMR) |
  | IT Power & Cabling | Individual 541519 fn 18 | — |
  | Audio/Video Equipment | Individual 541519 fn 18 | Photo, projection, film, photocopying, microfilm equipment and non-TV/video cameras: class 333316 |
  | Security & Sensor Equipment | Individual 541519 fn 18 | — |

  Status MUST be `PROVISIONAL_INDIVIDUAL_WAIVER` or `CLASS_WAIVER` when the order NAICS matches
  the basis,
  `NAICS_MISMATCH_WARNING` (naming the expected NAICS) when it does not, `STANDARD_NMR_REQUIRED`
  when there is no waiver basis, and `NOT_APPLICABLE` (with the reason cited) when NMR does not
  apply. Individual waiver results MUST be labeled provisional until SBA's signed
  individual waiver determination confirms the covered products and effective dates.
- **FR-008**: System MUST determine the fair opportunity tier and procedure: at or below $15,000
  (micro-purchase, exempt); above $15,000 to $350,000 (fair consideration); above $350,000 to
  $7,500,000 (fair notice to all holders); above $7,500,000 (enhanced procedures and
  post-award debriefing).
- **FR-009**: When brand-name peculiarity is attested for an order above $15,000, System MUST
  report a brand-name justification (file rationale at or below $350,000; formal justification
  with the FR-011 approver above $350,000), and, above $40,000, that it must be posted or
  provided with the solicitation unless disclosure would compromise security.
- **FR-010**: System MUST report exception documentation: exempt from J&A, approval, and posting
  for any small-business set-aside order (15 U.S.C. 644(r)); otherwise, when a fair-opportunity
  exception is attested, none at or below $15,000, a written file rationale above $15,000 to
  $350,000 (with the scope/period/value relationship for logical follow-ons), and a formal J&A
  above $350,000.
- **FR-011**: For formal J&As, System MUST report the approver (CO up to $900,000; Competition
  Advocate, non-delegable, above $900,000 to $20,000,000; Head of Procuring Activity above
  $20,000,000 to $90,000,000 civilian or $150,000,000 NASA/DoD/USCG; Senior Procurement Executive,
  non-delegable, above those) and, for formal J&As for exceptions to fair opportunity, the
  posting deadline (14 days after award; 30 days for urgency; none when disclosure would
  compromise security).
- **FR-012**: System MUST report GAO protest jurisdiction when the CO attests a scope, period, or
  maximum-value increase, or the order exceeds $10,000,000 (civilian, 41 U.S.C. 4106(f)) or
  $35,000,000 (NASA, DoD, USCG, 10 U.S.C. 3406(f)) under either baseline.
- **FR-013**: System MUST block orders that bring the holder's cumulative obligations above the
  $20,000,000,000 per-contract ceiling. Separately, System MUST report a non-blocking advisory
  when the order value exceeds the holder's maximum order limit (FAR 52.216-19(b), Terms and
  Conditions A.1.10), noting the seven-day return procedure in 52.216-19(d). The single-item
  ($3 million) and 30-day serial-order limits are not evaluated (they need item-level and
  order-history inputs).
- **FR-014**: Every finding (block, obligation, status, or advisory) MUST carry at least one
  citation identifying the source (SEWP VI policy, SBA 13 CFR or class waiver list, eCFR FAR, NASA PCD 25-53B, or
  U.S. Code) and section; fair-opportunity citations MUST follow the selected baseline.
- **FR-015**: System MUST return an overall verdict that is compliant only if no block applies
  (ordering window, category, ITVAR, contract ceiling, invalid input), and MUST return an explicit
  error, not a verdict, on any rule conflict or uncovered input.
- **FR-016**: System MUST provide a demo page with separate Order Facts and CO Attestations panels
  and at least five presets (storage purchase vs. lease, unrestricted Category C, civilian vs.
  NASA $15M, holder limit vs. contract ceiling, brand name with security exception).
- **FR-017**: System MUST produce a human-readable audit document showing quoted policy text,
  taken from the canonical sources in `sources/`, directly above every encoded rule.
- **FR-018**: All decisions MUST come from the rules themselves; the demo page and any interface
  layer MUST only pass data through and display citation labels.

### Key Entities

- **Order Scenario**: One order to evaluate; contains Order Facts and CO Attestations.
- **Order Facts**: Objective, verifiable order and contract-holder attributes (FR-001).
- **CO Attestations**: Discretionary determinations by a warranted CO (FR-001).
- **Compliance Determination**: Overall verdict plus category, quote window, ITVAR, subcontracting,
  NMR, fair opportunity, J&A, posting, protest, contract ceiling, and holder order-limit
  findings, and the list of citations.
- **Policy Citation**: Identifier of the source regime and section behind a finding, with a
  human-readable label.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of findings in every result carry at least one citation, and 100% of citations
  can be located beneath matching quoted policy text in the audit document.
- **SC-002**: Every dollar, percentage, and date boundary listed in FR-002 to FR-013 is verified on
  both sides by automated tests, and all seven Category A technical areas and every carve-out
  have at least one test.
- **SC-003**: All five demo presets produce the expected results described in User Stories 1-3,
  and a user sees each result in under 1 second after submitting.
- **SC-004**: Zero test inputs produce a compliant verdict from a rule conflict or uncovered
  input; such inputs return an explicit error.
- **SC-005**: 100% of discretionary CO judgments appear only in the CO Attestations group and
  panel; none appear among Order Facts.

## Assumptions

- **Users**: Federal COs and acquisition staff familiar with SEWP VI and FAR Part 16; this demo has
  no login, roles, or saved data; each evaluation is independent.
- **Canonical sources**: All policy text comes from the dated collection indexed in
  `sources/README.md`: FAR and 13 CFR as of 2025-10-01 (FAC 2025-06 thresholds), the U.S. Code
  (2024 edition with later amendments noted), NASA PCD 25-53B signed 2026-07-10 with the FAR
  Council RFO Part 16 model text it incorporates by link, and the SBA NMR class waiver list
  (June 2022 edition).
- **SEWP VI program terms**: No in-force SEWP VI contract text exists for 2025-10-01 (awards were
  announced June 2026), and no complete conformed award has been collected. The NMR matrix and
  quote-window defaults and the ordering period are quoted from NASA's dated public extracts
  (`sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`); the ordering period is
  labeled "per NASA program page" because Terms and Conditions A.1.6 still shows the effective
  date as `TBD`. Category scopes, the $20B per-contract ceiling, and the FAR 52.216-19 order
  limitations are quoted from the common SEWP VI Terms and Conditions
  (`sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md`). Holder-specific maximum order amounts are
  user-entered Order Facts from NASA's Prime Contract Holder page and are not verified.
- **Individual NMR waiver is provisional**: SBA's signed Category A individual waiver
  determination is unavailable; individual waiver results rely on NASA's summary and are labeled
  provisional.
- **NMR matrix conflicts**: Where NASA's NMR page and SBA's class waiver list differ (NASA lists
  ADP input/output and storage devices under both 334111 and 334112, and scanners under 334118;
  SBA lists the ADP devices only under 334112 and only computer printers under 334118), the SBA
  list governs.
- **Brand-name justifications (unverified)**: The demo assumes no contract-level brand-name
  justification exists under SEWP VI, so order-level justification is always evaluated. A SAM.gov
  search found no public posting, which does not prove none exists; the assumption remains
  unverified until the conformed contracts are collected.
- **The user selects the regime**: Agency/baseline mismatch advisories are not generated.
- **Out of scope for this demo**: multiple-award BPAs and SEWP storefronts; DFARS-only thresholds;
  hybrid multi-subtype bundling; SBA size-standard checks; direct orders to 8(a), HUBZone,
  SDVOSB, or WOSB holders under FAR 19.504(c)(1)(ii); reserves; partial set-asides; SEWP PMO intake fields; SEWP V legacy
  orders; the 0.34% SEWP fee; the FAR 52.216-19 single-item and serial-order limits; QRT vendor routing and master-contract clauses (e.g., Section 889);
  free-text SOW/BOM parsing; live SEWP integration; large-scale randomized testing and
  conflict/gap reporting (deferred to a later iteration).
