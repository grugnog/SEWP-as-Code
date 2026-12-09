# Fair opportunity, justifications, posting, and protests

> Module Fair_opportunity

> Using Types

Fair opportunity obligations for an order under SEWP VI, a multiple-award contract. The CO
selects the regulatory baseline: eCFR FAR 16.505, or the NASA RFO Part 16 model text
incorporated by PCD 25-53B. Dollar thresholds and outcomes are defined once and are identical
under both baselines (research R6, R11); only the citations differ. Each citation is defined
with the FAR section as the base case and the RFO section as an exception when the baseline is
`NasaRfoPart16Deviation`.

```catala-metadata
declaration scope EvaluateFairOpportunity:
  input facts content Types.OrderFacts
  input attestations content Types.CoAttestations
  output fair_opportunity_tier content Types.FairOpportunityTier
  output enhanced_debriefing_required content boolean
  output exception_documentation content Types.ExceptionDocumentation
  output brand_name_justification content Types.BrandNameJustification
  output brand_name_justification_with_solicitation content boolean
  output ja_approver content Types.JaApprover
  output ja_posting_deadline content duration
  output gao_protest_jurisdiction content boolean
  output fo_inputs_valid content boolean
  output citations content list of Types.PolicyCitationCode
  internal rfo content boolean
  internal has_exception content boolean
  internal set_aside_order content boolean
  internal approval_required content boolean
  internal brand_name_security_exempt content boolean
  internal ja_security_exempt content boolean
  internal hpa_cap content money
  internal protest_threshold content money
  internal thresholds_citation content Types.PolicyCitationCode
  internal tier_citation content Types.PolicyCitationCode
  internal set_aside_citation content Types.PolicyCitationCode
  internal set_aside_statute_citation content Types.PolicyCitationCode
  internal documentation_citation content Types.PolicyCitationCode
  internal justification_citation content Types.PolicyCitationCode
  internal brand_name_justification_citation content Types.PolicyCitationCode
  internal brand_name_posting_citation content Types.PolicyCitationCode
  internal approval_citation content Types.PolicyCitationCode
  internal posting_citation content Types.PolicyCitationCode
  internal security_citation content Types.PolicyCitationCode
  internal exceptions_citation content Types.PolicyCitationCode
  internal protest_citation content Types.PolicyCitationCode
  internal protest_statute_citation content Types.PolicyCitationCode
```

## Regulatory baseline

```catala
scope EvaluateFairOpportunity:
  definition rfo equals
    facts.regulatory_baseline with pattern
      Types.RegulatoryBaseline.NasaRfoPart16Deviation
```

## Dollar thresholds

The MPT and SAT are declared in `Types` (FAR 2.101). The remaining thresholds are quoted in the
sections below where they are used and declared once here.

```catala-metadata
declaration brand_name_posting_threshold content money equals $40,000

declaration contracting_officer_approval_cap content money equals $900,000

declaration enhanced_threshold content money equals $7,500,000

declaration competition_advocate_approval_cap content money equals $20,000,000

declaration hpa_approval_cap_civilian content money equals $90,000,000

declaration hpa_approval_cap_dod_nasa_uscg content money equals $150,000,000

declaration protest_threshold_civilian content money equals $10,000,000

declaration protest_threshold_dod_nasa_uscg content money equals $35,000,000
```

## Fair opportunity tier

#### Source: FAR 2.101 (FAC 2025-06) — `sources/far/48-cfr-2.101-thresholds.xml`

Micro-purchase threshold means $15,000, except it means—

Simplified acquisition threshold means $350,000, except for—

#### Source: FAR 16.505(b)(1) — `sources/far/48-cfr-16.505.xml`

(b) Orders under multiple-award contracts—(1) Fair opportunity. (i) The contracting officer must provide each awardee a fair opportunity to be considered for each order exceeding the micro-purchase threshold issued under multiple delivery-order contracts or multiple task-order contracts, except—

(iii) Orders exceeding the simplified acquisition threshold. (A) Each order exceeding the simplified acquisition threshold shall be placed on a competitive basis in accordance with paragraph (b)(1)(iii)(B) of this section, unless supported by a written determination that one of the circumstances described at 16.505(b)(2)(i) applies to the order and the requirement is waived on the basis of a justification that is prepared in accordance with 16.505(b)(2)(ii)(B);

(iv) Orders exceeding $7.5 million. For task or delivery orders in excess of $7.5 million, the requirement to provide all awardees a fair opportunity to be considered for each order shall include, at a minimum—

(E) An opportunity for a postaward debriefing in accordance with paragraph (b)(6) of this section.

(6) Postaward notices and debriefing of awardees for orders exceeding $7.5 million. The contracting officer shall notify unsuccessful awardees when the total price of a task or delivery order exceeds $7.5 million.

#### Source: RFO 16.507-1, 16.507-3, 16.507-4, 16.507-5 — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

Each order valued at or below the micro-purchase threshold may be placed with any multiple-award contractor that can meet the agency’s needs. Although not required to solicit from a specific number of contractors, ordering activities should attempt to distribute orders among multiple-award contractors.

16.507-3 Orders valued above the micro purchase threshold but not above the SAT.

(a) The contracting officer must fairly consider all contractors offering the supplies or services. If information available to the contracting officer allows each contractor to be fairly considered, the contracting officer may place an order without further soliciting contractors, or by soliciting fewer than all contractors.

16.507-4 Orders valued above the SAT but not above $7.5 million.

16.507-5 Orders valued above $7.5 million.

(c) Postaward notices and debriefings. Provide postaward notifications and debriefings according to part 15. A summary of the debriefing must be included in the task or delivery order file.

#### Rule

```catala
scope EvaluateFairOpportunity:
  definition fair_opportunity_tier equals
    if facts.order_value <= Types.micro_purchase_threshold
    then Types.FairOpportunityTier.MicroPurchase
    else if facts.order_value <= Types.simplified_acquisition_threshold
    then Types.FairOpportunityTier.MptToSat
    else if facts.order_value <= enhanced_threshold
    then Types.FairOpportunityTier.SatToEnhanced
    else Types.FairOpportunityTier.Enhanced

  definition enhanced_debriefing_required equals
    facts.order_value > enhanced_threshold

  definition thresholds_citation equals Types.PolicyCitationCode.Far2_101Thresholds

  label far_tier
  definition tier_citation equals
    match fair_opportunity_tier with pattern
    -- MicroPurchase: Types.PolicyCitationCode.FarMicroPurchase
    -- MptToSat: Types.PolicyCitationCode.FarFairConsiderationMptToSat
    -- SatToEnhanced: Types.PolicyCitationCode.FarFairNoticeAboveSat
    -- Enhanced: Types.PolicyCitationCode.FarEnhancedAndDebriefing

  exception far_tier
  definition tier_citation under condition rfo consequence equals
    match fair_opportunity_tier with pattern
    -- MicroPurchase: Types.PolicyCitationCode.Rfo16507_1MicroPurchase
    -- MptToSat: Types.PolicyCitationCode.Rfo16507_3FairConsideration
    -- SatToEnhanced: Types.PolicyCitationCode.Rfo16507_4FairNotice
    -- Enhanced: Types.PolicyCitationCode.Rfo16507_5Enhanced
```

## Exceptions to fair opportunity

#### Source: FAR 16.505(b)(2)(i) — `sources/far/48-cfr-16.505.xml`

(2) Exceptions to the fair opportunity process. (i) The contracting officer shall give every awardee a fair opportunity to be considered for a delivery order or task order exceeding the micro-purchase threshold unless one of the following statutory exceptions applies:

(A) The agency need for the supplies or services is so urgent that providing a fair opportunity would result in unacceptable delays.

(B) Only one awardee is capable of providing the supplies or services required at the level of quality required because the supplies or services ordered are unique or highly specialized.

(C) The order must be issued on a sole-source basis in the interest of economy and efficiency because it is a logical follow-on to an order already issued under the contract, provided that all awardees were given a fair opportunity to be considered for the original order.

(D) It is necessary to place an order to satisfy a minimum guarantee.

(E) For orders exceeding the simplified acquisition threshold, a statute expressly authorizes or requires that the purchase be made from a specified source.

(G) For DoD, NASA, and the Coast Guard, the order satisfies one of the exceptions permitting the use of other than full and open competition listed in 6.302 (10 U.S.C. 3406(c)(5)). The public interest exception shall not be used unless Congress is notified in accordance with 10 U.S.C. 3204(a)(7).

#### Source: RFO 16.507-6(b) — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(b) Exceptions. The exceptions permitting an order or a BPA valued above the MPT to be placed on a sole source basis are:

(5) For orders exceeding the SAT, a statute expressly authorizes or requires that the purchase be made from a specified source.

(6) For DoD, NASA, and the Coast Guard, the order satisfies one of the exceptions permitting the use of other than full and open competition listed in part 6.103 (10 U.S.C. 3406(c)(5)). The public interest exception must not be used unless Congress is notified in accordance with 10 U.S.C. 3204(a)(7).

#### Rule

The statutory-authority exception is available only above the SAT, and the Part 6 exception only
to DoD, NASA, and the Coast Guard. Attesting either outside those limits is an input error.

```catala
scope EvaluateFairOpportunity:
  definition has_exception equals
    not (attestations.fair_opportunity_exception with pattern
           Types.FairOpportunityException.NoException)

  definition fo_inputs_valid equals
    not ((attestations.fair_opportunity_exception with pattern
            Types.FairOpportunityException.StatutoryAuthority)
         and facts.order_value <= Types.simplified_acquisition_threshold)
    and not ((attestations.fair_opportunity_exception with pattern
                Types.FairOpportunityException.Part6ExceptionDodNasaUscg)
             and (facts.placing_agency with pattern Types.AgencyCategory.Civilian))

  label far_exceptions
  definition exceptions_citation equals
    Types.PolicyCitationCode.FarFairOpportunityExceptions

  exception far_exceptions
  definition exceptions_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6bExceptions
```

## Small business set-aside orders

#### Source: FAR 16.505(b)(2)(i)(F) and (b)(2)(ii) — `sources/far/48-cfr-16.505.xml`

(F) In accordance with section 1331 of Public Law 111-240 (15 U.S.C. 644(r)), contracting officers may, at their discretion, set aside orders for any of the small business concerns identified in 19.000(a)(3). When setting aside orders for small business concerns, the specific small business program eligibility requirements identified in part 19 apply.

(ii) The justification for an exception to fair opportunity shall be in writing as specified in paragraph (b)(2)(ii)(A) or (B) of this section. No justification is needed for the exception described in paragraph (b)(2)(i)(F) of this section.

#### Source: RFO 16.507-6(c) — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(c) Small business considerations. Part 19 and Public Law 111-240 (15 U.S.C. 644(r)) provide authority for setting aside orders and placing orders under reserves, which are not subject to the justification, approval, and posting requirements in paragraphs (d)-(f).

#### Source: 15 U.S.C. 644(r)(2) — `sources/statutes/15-usc-644-r.html`

(2) notwithstanding the fair opportunity requirements under section 3406(c) of title 10 and section 4106(c) of title 41, set aside orders placed against multiple award contracts for small business concerns, including the subcategories of small business concerns identified in subsection (g)(2); and

#### Rule

A set-aside order is exempt from the justification, approval, and posting requirements for a
fair opportunity exception.

```catala
scope EvaluateFairOpportunity:
  definition set_aside_order equals
    not (facts.set_aside with pattern Types.SetAside.Unrestricted)

  label far_set_aside
  definition set_aside_citation equals
    Types.PolicyCitationCode.FarSetAsideExemption

  exception far_set_aside
  definition set_aside_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6cSetAsideExemption

  definition set_aside_statute_citation equals
    Types.PolicyCitationCode.Usc15_644rSetAsideOrders
```

## Documenting an exception

#### Source: FAR 16.505(b)(2)(ii)(A)-(B) — `sources/far/48-cfr-16.505.xml`

The contracting officer shall document the basis for using an exception to the fair opportunity process. If the contracting officer uses the logical follow-on exception, the rationale shall describe why the relationship between the initial order and the follow-on is logical (e.g., in terms of scope, period of performance, or value).

(B) Orders exceeding the simplified acquisition threshold. As a minimum, each justification shall include the following information and be approved in accordance with paragraph (b)(2)(ii)(C) of this section:

#### Source: RFO 16.507-6(d) — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(d) Justification. The justification for an exception to fair opportunity must be in writing as specified in paragraphs (d)(1)-(3).

(1) Orders valued above the micro-purchase threshold but not above the SAT. The contracting officer must document the basis for using an exception to the fair opportunity process. If the contracting officer uses the logical follow-on exception, the rationale must describe why the relationship between the initial order and the follow-on is logical (e.g., in terms of scope, period of performance, or value).

(2) Orders valued above the SAT. As a minimum, each justification must include the following information:

#### Rule

At or below the MPT an exception needs no documentation. Above the MPT and at or below the SAT
it needs a file rationale (describing the follow-on relationship for a logical follow-on); above
the SAT it needs a formal justification (J&A). Set-aside orders are exempt.

```catala
scope EvaluateFairOpportunity:
  label base_documentation
  definition exception_documentation equals
    Types.ExceptionDocumentation.NotRequired

  label documentation_by_tier
  exception base_documentation
  definition exception_documentation under condition has_exception consequence equals
    match fair_opportunity_tier with pattern
    -- MicroPurchase: Types.ExceptionDocumentation.NotRequired
    -- MptToSat:
      if attestations.fair_opportunity_exception with pattern
           Types.FairOpportunityException.LogicalFollowOn
      then Types.ExceptionDocumentation.FileRationaleWithFollowOnRelationship
      else Types.ExceptionDocumentation.FileRationale
    -- anything: Types.ExceptionDocumentation.FormalJa

  exception documentation_by_tier
  definition exception_documentation
  under condition has_exception and set_aside_order
  consequence equals Types.ExceptionDocumentation.ExemptSmallBusinessSetAside

  label far_documentation
  definition documentation_citation equals
    Types.PolicyCitationCode.FarExceptionDocumentation

  exception far_documentation
  definition documentation_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6d1ExceptionDocumentation

  label far_justification
  definition justification_citation equals
    Types.PolicyCitationCode.FarJustificationAboveSat

  exception far_justification
  definition justification_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6d2Justification
```

## Items peculiar to one manufacturer (brand name)

#### Source: FAR 16.505(a)(4) — `sources/far/48-cfr-16.505.xml`

(4) The following requirements apply when procuring items peculiar to one manufacturer:

(i) The contracting officer must justify restricting consideration to an item peculiar to one manufacturer (e.g., a particular brand-name, product, or a feature of a product that is peculiar to one manufacturer). A brand-name item, even if available on more than one contract, is an item peculiar to one manufacturer. Brand-name specifications shall not be used unless the particular brand-name, product, or feature is essential to the Government's requirements and market research indicates other companies' similar products, or products lacking the particular feature, do not meet, or cannot be modified to meet, the agency's needs.

(ii) Requirements for use of items peculiar to one manufacturer shall be justified and approved using the format(s) and requirements from paragraphs (b)(2)(ii)(A), (B), and (C) of this section, modified to show the brand-name justification. A justification is required unless a justification covering the requirements in the order was previously approved for the contract in accordance with 6.302-1(c) or unless the base contract is a single-award contract awarded under full and open competition. Justifications for the use of brand-name specifications must be completed and approved at the time the requirement for a brand-name is determined.

(iii)(A) For an order in excess of $40,000, the contracting officer shall—

(1) Post the justification and supporting documentation on the agency Web site used (if any) to solicit offers for orders under the contract; or

(2) Provide the justification and supporting documentation along with the solicitation to all contract awardees.

(C) The requirements in paragraph (a)(4)(iii)(A) of this section do not apply when disclosure would compromise the national security (e.g., would result in disclosure of classified information) or create other security risks.

#### Source: RFO 16.507-7 — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(a) The contracting officer must justify restricting consideration to an item peculiar to one manufacturer (e.g., a particular brand-name, product, or a feature of a product that is peculiar to one manufacturer). A brand-name item, even if available on more than one contract, is an item peculiar to one manufacturer. Brand-name specifications must not be used unless the particular brand-name, product, or feature is essential to the Government’s requirements and market research indicates other companies’ similar products, or products lacking the particular feature, do not meet, or cannot be modified to meet, the agency’s needs.

(b) Brand-name requirements must be justified and approved when the requirement is determined, using the format(s) and requirements from 16.507-6(d)-(e)), modified to show the brand-name justification, unless—

(1) A justification covering the requirements in the order was previously approved for the contract in accordance with 6.103-1(d); or

(2) The base contract is a single-award contract.

(1) For an order in excess of $40,000, the contracting officer must—

(i) Post the justification and supporting documentation on the agency website used (if any) to solicit offers for orders under the contract; or

(ii) Provide the justification and supporting documentation along with the solicitation to all contract awardees.

(3) The requirements in paragraph (c)(1) this subsection do not apply when disclosure would compromise the national security (e.g., would result in disclosure of classified information) or create other security risks.

#### Rule

Brand-name justifications use the fair opportunity exception formats: a file rationale above the
MPT and at or below the SAT, and a formal justification approved at the J&A level above the
SAT. The demo assumes no contract-level brand-name justification exists (unverified, research
R11). Above $40,000 the justification is posted or provided with the solicitation unless the CO
attests that disclosure would compromise security.

```catala
scope EvaluateFairOpportunity:
  label base_brand_name
  definition brand_name_justification equals
    Types.BrandNameJustification.NotRequired

  exception base_brand_name
  definition brand_name_justification
  under condition attestations.brand_name_peculiar consequence equals
    match fair_opportunity_tier with pattern
    -- MicroPurchase: Types.BrandNameJustification.NotRequired
    -- MptToSat: Types.BrandNameJustification.FileRationale
    -- anything: Types.BrandNameJustification.FormalJustification

  definition brand_name_security_exempt equals
    attestations.brand_name_peculiar
    and facts.order_value > brand_name_posting_threshold
    and attestations.disclosure_compromises_security

  definition brand_name_justification_with_solicitation equals
    attestations.brand_name_peculiar
    and facts.order_value > brand_name_posting_threshold
    and not attestations.disclosure_compromises_security

  label far_brand_name_justification
  definition brand_name_justification_citation equals
    Types.PolicyCitationCode.FarBrandNameJustification

  exception far_brand_name_justification
  definition brand_name_justification_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_7bBrandNameJustification

  label far_brand_name_posting
  definition brand_name_posting_citation equals
    Types.PolicyCitationCode.FarBrandNamePosting

  exception far_brand_name_posting
  definition brand_name_posting_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_7c1BrandNamePosting
```

## Approval of a justification

#### Source: FAR 16.505(b)(2)(ii)(C) — `sources/far/48-cfr-16.505.xml`

(C) Approval. (1) For proposed orders exceeding the simplified acquisition threshold, but not exceeding $900,000, the ordering activity contracting officer's certification that the justification is accurate and complete to the best of the ordering activity contracting officer's knowledge and belief will serve as approval, unless a higher approval level is established in accordance with agency procedures.

(2) For a proposed order exceeding $900,000, but not exceeding $20 million, the justification must be approved by the advocate for competition of the activity placing the order, or by an official named in paragraph (b)(2)(ii)(C)(3) or (4) of this section. This authority is not delegable.

(3) For a proposed order exceeding $20 million, but not exceeding $90 million (or, for DoD, NASA, and the Coast Guard, not exceeding $150 million), the justification must be approved by—

(i) The head of the procuring activity placing the order;

(4) For a proposed order exceeding $90 million (or, for DoD, NASA, and the Coast Guard, over $150 million), the justification must be approved by the senior procurement executive of the agency placing the order. This authority is not delegable, except in the case of the Under Secretary of Defense for Acquisition and Sustainment, acting as the senior procurement executive for the Department of Defense.

#### Source: RFO 16.507-6(e) — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(1) For proposed orders valued above the SAT, but not valued above $900,000, the ordering activity contracting officer’s certification that the justification is accurate and complete to the best of the ordering activity contracting officer’s knowledge and belief will serve as approval, unless a higher approval level is established in accordance with agency procedures.

(2) For a proposed order valued above $900,000, but not above $20 million, the justification must be approved by the advocate for competition of the activity placing the order, or by an official named in paragraph (e)(3) or (4). This authority is not delegable.

(3) For a proposed order valued above $20 million, but not above $90 million (or, for DoD, NASA, and the Coast Guard, not above $150 million, the justification must be approved by—

(4) For a proposed order valued above $90 million (or, for DoD, NASA, and the Coast Guard, above $150 million), the justification must be approved by the senior procurement executive of the agency placing the order. This authority is not delegable, except in the case of the Under Secretary of Defense for Acquisition and Sustainment, acting as the senior procurement executive for the Department of Defense.

#### Rule

The approver is set by order value whenever a formal J&A or a formal brand-name justification is
required. The head of the procuring activity cap is $90 million for civilian agencies and $150
million for DoD, NASA, and the Coast Guard.

```catala
scope EvaluateFairOpportunity:
  definition approval_required equals
    (exception_documentation with pattern Types.ExceptionDocumentation.FormalJa)
    or (brand_name_justification with pattern
          Types.BrandNameJustification.FormalJustification)

  definition hpa_cap equals
    match facts.placing_agency with pattern
    -- Civilian: hpa_approval_cap_civilian
    -- anything: hpa_approval_cap_dod_nasa_uscg

  label base_approver
  definition ja_approver equals Types.JaApprover.NoApprovalRequired

  exception base_approver
  definition ja_approver under condition approval_required consequence equals
    if facts.order_value <= contracting_officer_approval_cap
    then Types.JaApprover.ContractingOfficer
    else if facts.order_value <= competition_advocate_approval_cap
    then Types.JaApprover.CompetitionAdvocate
    else if facts.order_value <= hpa_cap
    then Types.JaApprover.HeadOfProcuringActivity
    else Types.JaApprover.SeniorProcurementExecutive

  label far_approval
  definition approval_citation equals Types.PolicyCitationCode.FarJaApproval

  exception far_approval
  definition approval_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6eJaApproval
```

## Posting a justification

#### Source: FAR 16.505(b)(2)(ii)(D) — `sources/far/48-cfr-16.505.xml`

(D) Posting. (1) Except as provided in paragraph (b)(2)(ii)(D)(5) of this section, within 14 days after placing an order exceeding the simplified acquisition threshold that does not provide for fair opportunity in accordance with 16.505(b), the contract officer shall—

(3) In the case of an order permitted under paragraph (b)(2)(i)(A) of this section, the justification shall be posted within 30 days after award of the order.

(5) The posting requirement of this section does not apply—

(i) When disclosure would compromise the national security (e.g., would result in disclosure of classified information) or create other security risks; or

(ii) To a small business set-aside under paragraph (b)(2)(i)(F) of this section.

#### Source: RFO 16.507-6(f) — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(1) Except as provided in paragraph (f)(4), within 14 days after placing an order or establishing a BPA valued above the SAT on a sole source basis according to paragraph (b), the contracting officer must—

(2) In the case of an order permitted under paragraph (b)(1), the justification must be posted within 30 days after award of the order.

(4) The posting requirement does not apply when disclosure would compromise the national security (e.g., would result in disclosure of classified information) or create other security risks.

#### Rule

Posting applies only to a formal J&A: within 14 days after award, or 30 days for urgency. A
deadline of `0 day` means no posting is required. Set-aside orders never reach `FormalJa`.

```catala
scope EvaluateFairOpportunity:
  definition ja_security_exempt equals
    (exception_documentation with pattern Types.ExceptionDocumentation.FormalJa)
    and attestations.disclosure_compromises_security

  label base_posting
  definition ja_posting_deadline equals 0 day

  exception base_posting
  definition ja_posting_deadline
  under condition
    (exception_documentation with pattern Types.ExceptionDocumentation.FormalJa)
    and not attestations.disclosure_compromises_security
  consequence equals
    if attestations.fair_opportunity_exception with pattern
         Types.FairOpportunityException.Urgency
    then 30 day
    else 14 day

  label far_posting
  definition posting_citation equals Types.PolicyCitationCode.FarJaPosting

  exception far_posting
  definition posting_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6fJaPosting

  label far_security
  definition security_citation equals
    Types.PolicyCitationCode.FarPostingSecurityException

  exception far_security
  definition security_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16507_6f4SecurityException
```

## Protests of orders

#### Source: FAR 16.505(a)(10)(i) — `sources/far/48-cfr-16.505.xml`

(10)(i) No protest under subpart 33.1 is authorized in connection with the issuance or proposed issuance of an order under a task-order contract or delivery-order contract, except—

(A) A protest on the grounds that the order increases the scope, period, or maximum value of the contract; or

(B)(1) For agencies other than DoD, NASA, and the Coast Guard, a protest of an order valued in excess of $10 million (41 U.S.C. 4106(f)); or

(2) For DoD, NASA, or the Coast Guard, a protest of an order valued in excess of $25 million (10 U.S.C. 3406(f)).

#### Source: RFO 16.508(a) — `sources/nasa-rfo/rfo-16.507-1-through-16.508.html`

(a) No protest under part 33 is authorized in connection with the issuance or proposed issuance of an order under a task-order contract or delivery-order contract, except—

(1) A protest on the grounds that the order increases the scope, period, or maximum value of the contract; or

(i) For agencies other than DoD, NASA, and the Coast Guard, a protest of an order valued in excess of $10 million (41 U.S.C. 4106(f)); or

(ii) For DoD, NASA, or the Coast Guard, a protest of an order valued in excess of $35 million (10 U.S.C. 3406(f)).

#### Source: 10 U.S.C. 3406(f) — `sources/statutes/10-usc-3406-f.html`

(f) Protests.—(1) A protest is not authorized in connection with the issuance or proposed issuance of a task or delivery order except for—

(A) a protest on the ground that the order increases the scope, period, or maximum value of the contract under which the order is issued; or

(B) a protest of an order valued in excess of $35,000,000.

#### Source: Pub. L. 118-159, section 885(f) — `sources/statutes/pl-118-159-section-885-f.xml`

SEC. 885. PROPOSAL FOR PAYMENT OF COSTS FOR CERTAIN GOVERNMENT ACCOUNTABILITY OFFICE BID PROTESTS.(f) Dollar Threshold for Task Order Protests.—Section 3406(f)(1)(B) of title 10, United States Code, is amended by striking “$25,000,000” and inserting “$35,000,000”.

#### Source: 41 U.S.C. 4106(f) — `sources/statutes/41-usc-4106-f.html`

(1) Protest not authorized.—A protest is not authorized in connection with the issuance or proposed issuance of a task or delivery order except for—

(A) a protest on the ground that the order increases the scope, period, or maximum value of the contract under which the order is issued; or

(B) a protest of an order valued in excess of $10,000,000.

#### Rule

The FAR text still prints $25 million for DoD, NASA, and the Coast Guard, but 10 U.S.C. 3406(f),
as amended by Pub. L. 118-159, sets $35 million; the statute governs under both baselines
(research R11). A protest that the order increases scope, period, or maximum value is
authorized at any value.

```catala
scope EvaluateFairOpportunity:
  definition protest_threshold equals
    match facts.placing_agency with pattern
    -- Civilian: protest_threshold_civilian
    -- anything: protest_threshold_dod_nasa_uscg

  label base_protest
  definition gao_protest_jurisdiction equals
    facts.order_value > protest_threshold

  exception base_protest
  definition gao_protest_jurisdiction
  under condition attestations.increases_scope_period_or_max_value
  consequence equals true

  label far_protest
  definition protest_citation equals Types.PolicyCitationCode.FarOrderProtests

  exception far_protest
  definition protest_citation under condition rfo consequence equals
    Types.PolicyCitationCode.Rfo16508OrderProtests

  definition protest_statute_citation equals
    match facts.placing_agency with pattern
    -- Civilian: Types.PolicyCitationCode.Usc41_4106fProtests
    -- anything: Types.PolicyCitationCode.Usc10_3406fProtests
```

## Citations

Every finding contributes the citation defined next to its quoted source above; protest findings
also cite the statute for the placing agency.

```catala
scope EvaluateFairOpportunity:
  definition citations equals
    [thresholds_citation; tier_citation]
    ++ (if fo_inputs_valid then [] else [exceptions_citation])
    ++ (match exception_documentation with pattern
        -- Types.ExceptionDocumentation.NotRequired: []
        -- ExemptSmallBusinessSetAside:
          [set_aside_citation; set_aside_statute_citation]
        -- Types.ExceptionDocumentation.FileRationale: [documentation_citation]
        -- FileRationaleWithFollowOnRelationship: [documentation_citation]
        -- FormalJa: [justification_citation])
    ++ (if brand_name_justification with pattern
             Types.BrandNameJustification.NotRequired
        then [] else [brand_name_justification_citation])
    ++ (if brand_name_justification_with_solicitation
        then [brand_name_posting_citation] else [])
    ++ (if approval_required then [approval_citation] else [])
    ++ (if ja_posting_deadline > 0 day then [posting_citation] else [])
    ++ (if brand_name_security_exempt or ja_security_exempt
        then [security_citation] else [])
    ++ [protest_citation; protest_statute_citation]
```
