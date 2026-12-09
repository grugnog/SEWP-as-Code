# SEWP VI order compliance determination

> Module Sewp_order

> Using Types

> Using Nmr_waivers

> Using Category_routing

> Using Fair_opportunity

The entry point. `EvaluateOrder` checks the contract-level limits (ordering period, contract
ceiling, holder maximum order), runs the NMR, category routing, and fair opportunity scopes, and
combines their findings into one determination with every citation.

```catala-metadata
declaration scope EvaluateOrder:
  input facts content Types.OrderFacts
  input attestations content Types.CoAttestations
  nmr scope Nmr_waivers.EvaluateNmr
  routing scope Category_routing.EvaluateCategoryRouting
  fo scope Fair_opportunity.EvaluateFairOpportunity
  output overall_compliant content boolean
  output inputs_valid content boolean
  output within_ordering_period content boolean
  output category_eligible content boolean
  output eligible_category content Types.SewpCategory
  output default_quote_window content Types.QuoteWindowDefault
  output itvar_status content Types.ItvarStatus
  output limitations_on_subcontracting content boolean
  output nmr_status content Types.NmrStatus
  output nmr_waiver_basis content Types.WaiverBasis
  output fair_opportunity_tier content Types.FairOpportunityTier
  output brand_name_justification content Types.BrandNameJustification
  output brand_name_justification_with_solicitation content boolean
  output exception_documentation content Types.ExceptionDocumentation
  output ja_approver content Types.JaApprover
  output ja_posting_deadline content duration
  output enhanced_debriefing_required content boolean
  output gao_protest_jurisdiction content boolean
  output contract_ceiling_ok content boolean
  output exceeds_holder_max_order content boolean
  output citations content list of Types.PolicyCitationCode
  internal order_limit_citations content list of Types.PolicyCitationCode
```

## Ordering period

#### Source: SEWP VI Contracting Information, Contract Effective Dates — `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`

All SEWP VI Contracts have an effective ordering period of November 1, 2026 through October 31, 2036.

#### Rule

The period is taken from NASA's program page; the conformed contracts were not available to
confirm it (research R13).

```catala
scope EvaluateOrder:
  definition within_ordering_period equals
    facts.order_date >= |2026-11-01| and facts.order_date <= |2036-10-31|
```

## Contract ceiling

#### Source: SEWP VI Terms and Conditions A.1.12 — `sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md`

The maximum ordering value shall not exceed $20,000,000,000.

(b) All orders placed under this contract will be applied to the minimum and maximum specified above.

#### Rule

An order that would take the holder's cumulative obligations above the contract maximum blocks.

```catala-metadata
declaration contract_maximum content money equals $20,000,000,000
```

```catala
scope EvaluateOrder:
  definition contract_ceiling_ok equals
    facts.holder_cumulative_obligations + facts.order_value <= contract_maximum
```

## Holder maximum order

#### Source: SEWP VI Terms and Conditions A.1.10 — `sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md`

(b) Maximum order. The Contractor is not obligated to honor -

(d) Notwithstanding paragraphs (b) and (c) above, the Contractor shall honor any order exceeding the maximum order limitations in paragraph (b), unless that order (or orders) is returned to the ordering office within seven (7) days after issuance, with written notice stating the Contractor's intent not to ship the item (or items) called for and the reasons. Upon receiving this notice, the Government may acquire the supplies or services from another source.

#### Source: SEWP VI Contracting Information, Contract Ceiling & Order Limits — `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`

The Prime Contract Holder page shows the maximum order each Contract Holder can accept.

#### Rule

The CO enters the holder's limit from the Prime Contract Holder page. Exceeding it is an
advisory only: the contractor must honor the order unless it returns it within seven days, so
it never blocks (research R13).

```catala
scope EvaluateOrder:
  definition exceeds_holder_max_order equals
    facts.order_value > facts.holder_max_order_limit

  definition order_limit_citations equals
    [Types.PolicyCitationCode.SewpOrderingPeriod;
     Types.PolicyCitationCode.SewpContractCeiling]
    ++ (if exceeds_holder_max_order
        then [Types.PolicyCitationCode.SewpHolderMaxOrderLimitAdvisory]
        else [])
```

## Module findings

```catala
scope EvaluateOrder:
  definition nmr.facts equals facts
  definition routing.facts equals facts
  definition routing.attestations equals attestations
  definition fo.facts equals facts
  definition fo.attestations equals attestations

  definition nmr_status equals nmr.nmr_status
  definition nmr_waiver_basis equals nmr.nmr_waiver_basis

  definition category_eligible equals routing.category_eligible
  definition eligible_category equals routing.eligible_category
  definition default_quote_window equals routing.default_quote_window
  definition itvar_status equals routing.itvar_status
  definition limitations_on_subcontracting equals
    routing.limitations_on_subcontracting

  definition fair_opportunity_tier equals fo.fair_opportunity_tier
  definition brand_name_justification equals fo.brand_name_justification
  definition brand_name_justification_with_solicitation equals
    fo.brand_name_justification_with_solicitation
  definition exception_documentation equals fo.exception_documentation
  definition ja_approver equals fo.ja_approver
  definition ja_posting_deadline equals fo.ja_posting_deadline
  definition enhanced_debriefing_required equals fo.enhanced_debriefing_required
  definition gao_protest_jurisdiction equals fo.gao_protest_jurisdiction
```

## Overall determination

An order is compliant only when its inputs are valid, it falls in the ordering period, it targets
an eligible category, its ITVAR service share is within the band, and it fits under the
contract ceiling. NMR, fair opportunity, and holder-limit findings are obligations or advisories
reported to the CO; they do not block.

```catala
scope EvaluateOrder:
  definition inputs_valid equals
    nmr.nmr_inputs_valid and routing.routing_inputs_valid and fo.fo_inputs_valid

  definition overall_compliant equals
    inputs_valid
    and within_ordering_period
    and category_eligible
    and not (itvar_status with pattern Types.ItvarStatus.BelowBandUseManufacturingNaics)
    and not (itvar_status with pattern Types.ItvarStatus.AboveBandUseServiceNaics)
    and contract_ceiling_ok

  definition citations equals
    order_limit_citations ++ routing.citations ++ nmr.citations ++ fo.citations
```
