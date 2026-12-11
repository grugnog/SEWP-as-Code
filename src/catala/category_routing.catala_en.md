# Category routing, quote windows, ITVAR, and Limitations on Subcontracting

> Module Category_routing

> Using Types

Checks that the CO's attested predominant scope fits the target SEWP VI category (suggesting
the matching category when it does not), reports the default quote window, applies the ITVAR
service-share band for NAICS 541519 footnote 18, and reports whether the Limitations on
Subcontracting clause applies.

```catala-metadata
declaration scope EvaluateCategoryRouting:
  input facts content Types.OrderFacts
  input attestations content Types.CoAttestations
  output category_eligible content boolean
  output eligible_category content Types.SewpCategory
  output default_quote_window content Types.QuoteWindowDefault
  output itvar_status content Types.ItvarStatus
  output limitations_on_subcontracting content boolean
  output routing_inputs_valid content boolean
  output citations content list of Types.PolicyCitationCode
  internal product_scope content boolean
  internal los_sap_exempt content boolean
  internal service_ratio content decimal
  internal category_citation content list of Types.PolicyCitationCode
  internal quote_window_citation content list of Types.PolicyCitationCode
  internal itvar_citation content list of Types.PolicyCitationCode
  internal los_citation content list of Types.PolicyCitationCode
```

## Category eligibility

#### Source: SEWP VI Terms and Conditions A.1.2 and A.1.21 — `sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md`

Category A- ITC/AV Solutions (Information Technology, Communication and Audio Visual) – NAICS 541519e (footnote 18)- IT Value Added Reseller

Agencies may utilize Category A SEWP contracts to purchase product-based services. These services include site planning, installation, integration, and product engineering services using the Service CLINs on the contract provided that the services directly support the site planning, installation, and implementation of in-scope IT solutions. The products may either be purchased separately from SEWP or by another means or at the same time as the services.

Category B- Enterprise-wide ITC/AV Service Solutions – NAICS 541512

The Category B scope provides Federal agencies with customized Enterprise-Wide Strategic Solutions. Enterprise-wide is defined as a large-scale requirement involving multiple departments, locations, customers, and/or field offices for a given agency.

Product only requirements are not in scope for this category.

Category C- ITC/AV Mission-Based (Information Technology Communication (ITC) and Audio Visual (AV)) Services – NAICS 541512

Group C1- Small Business Set Aside

Group C2- RESERVED

Note that while the general service areas of Category C services in some cases overlap with Category B, Category C is intended to be utilized for mission level implementations.

#### Rule

A product solution (including A.1.21 product-based services) belongs in Category A; services
belong in Category B or C. Category C has only the small business group C1, so an unrestricted
service order is routed to Category B.

```catala
scope EvaluateCategoryRouting:
  definition product_scope equals
    attestations.predominant_scope with pattern Types.RequirementScope.ProductSolution

  label base_eligible
  definition category_eligible equals true

  exception base_eligible
  definition category_eligible
  under condition
    (product_scope
     and not (facts.target_category with pattern Types.SewpCategory.CategoryA))
    or (not product_scope
        and (facts.target_category with pattern Types.SewpCategory.CategoryA))
    or (not product_scope
        and (facts.target_category with pattern Types.SewpCategory.CategoryC)
        and (facts.set_aside with pattern Types.SetAside.Unrestricted))
  consequence equals false

  definition eligible_category equals
    if product_scope then Types.SewpCategory.CategoryA
    else if (facts.target_category with pattern Types.SewpCategory.CategoryA)
         or ((facts.target_category with pattern Types.SewpCategory.CategoryC)
             and (facts.set_aside with pattern Types.SetAside.Unrestricted))
    then Types.SewpCategory.CategoryB
    else facts.target_category

  definition category_citation equals
    (match facts.target_category with pattern
     -- CategoryA: [Types.PolicyCitationCode.SewpCategoryAProducts]
     -- CategoryB: [Types.PolicyCitationCode.SewpCategoryBServices]
     -- CategoryC: [Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly])
    ++ (if category_eligible then []
        else match eligible_category with pattern
          -- CategoryA: [Types.PolicyCitationCode.SewpCategoryAProducts]
          -- CategoryB: [Types.PolicyCitationCode.SewpCategoryBServices]
          -- CategoryC: [Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly])
```

## Default quote window

#### Source: SEWP VI FAQ, quote response time — `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`

The default time for a quote response in Category A is five business days. While you can reduce the time to two or even one day, this is not recommended, as it typically does not allow enough time for many responses. The actual time selected should be based on the size and complexity of the request. Categories B & C have a default of 30 days, but that can be shortened or lengthened based on requirements.

#### Rule

Only the default is reported; the CO may adjust it for the requirement.

```catala
scope EvaluateCategoryRouting:
  definition default_quote_window equals
    match facts.target_category with pattern
    -- CategoryA: Types.QuoteWindowDefault.FiveBusinessDays
    -- anything: Types.QuoteWindowDefault.ThirtyDays

  definition quote_window_citation equals
    match facts.target_category with pattern
    -- CategoryA: [Types.PolicyCitationCode.SewpQuoteWindowCategoryA]
    -- anything: [Types.PolicyCitationCode.SewpQuoteWindowCategoryBC]
```

## ITVAR service-share band

#### Source: 13 CFR 121.201, footnote 18 — `sources/sba/13-cfr-121.201-footnote-18.xml`

18. NAICS code 541519—An Information Technology Value Added Reseller (ITVAR) provides a total solution to information technology acquisitions by providing multi-vendor hardware and software along with significant value added services.

For purposes of Government procurement, an information technology procurement classified under this exception and 150-employee size standard must consist of at least 15% and not more than 50% of value added services, as measured by the total contract price.

If the contract consists of less than 15% of value added services, then it must be classified under a NAICS manufacturing industry. If the contract consists of more than 50% of value added services, then it must be classified under the NAICS industry that best describes the predominate service of the procurement.

#### Rule

The share is the CO-attested value-added services amount divided by the order value, with both
bounds inclusive. Services above the order value are an input error.

```catala
scope EvaluateCategoryRouting:
  definition service_ratio equals
    if facts.order_value > $0
    then attestations.value_added_services_amount / facts.order_value
    else 0.0

  label base_itvar
  definition itvar_status equals Types.ItvarStatus.NotApplicable

  label itvar_band
  exception base_itvar
  definition itvar_status
  under condition
    (facts.naics with pattern Types.OrderNaics.Naics541519Fn18)
    and facts.order_value > $0
  consequence equals
    if service_ratio < 0.15
    then Types.ItvarStatus.BelowBandUseManufacturingNaics
    else if service_ratio > 0.50
    then Types.ItvarStatus.AboveBandUseServiceNaics
    else Types.ItvarStatus.WithinBand

  exception itvar_band
  definition itvar_status
  under condition
    attestations.value_added_services_amount > facts.order_value
  consequence equals Types.ItvarStatus.ServicesExceedOrderValue

  definition routing_inputs_valid equals
    attestations.value_added_services_amount <= facts.order_value

  definition itvar_citation equals
    if (itvar_status with pattern Types.ItvarStatus.NotApplicable)
       and routing_inputs_valid
    then []
    else [Types.PolicyCitationCode.SbaItvarFootnote18]
```

## Limitations on Subcontracting

#### Source: FAR 19.507(e)(1) — `sources/far/48-cfr-19.507.xml`

(e) The contracting officer shall insert the clause at 52.219-14, Limitations on Subcontracting, in solicitations and contracts—

(1) For supplies, services, and construction, if any portion of the requirement is to be set aside for small business and the contract amount is expected to exceed the simplified acquisition threshold, and in any solicitations and contracts that are set aside or awarded on a sole-source basis in accordance with subparts 19.8, 19.13, 19.14, or 19.15, regardless of dollar value.

#### Source: FAR 52.219-14(c)(4) — `sources/far/48-cfr-52.219-14.xml`

(4) Orders expected to exceed the simplified acquisition threshold and that are—

(i) Set aside for small business concerns under multiple-award contracts, as described in 8.405-5 and 16.505(b)(2)(i)(F); or

#### Source: 13 CFR 125.6(a) — `sources/sba/13-cfr-125.6.xml`

(a) General. In order to be awarded a full or partial small business set-aside contract with a value greater than the simplified acquisition threshold (as defined in the FAR at 48 CFR 2.101), an 8(a) contract, an SDVOSB contract, a VOSB contract, a HUBZone contract, or a WOSB or EDWOSB contract pursuant to part 127 of this chapter, a small business concern must agree that:

#### Source: 13 CFR 125.6(f)(1) — `sources/sba/13-cfr-125.6.xml`

(f) Inapplicability of limitations on subcontracting. The limitations on subcontracting do not apply to:

(1) Small business set-aside contracts with a value that is greater than the micro-purchase threshold but less than or equal to the simplified acquisition threshold (as both terms are defined in the FAR at 48 CFR 2.101); or

#### Rule

Small business set-asides trigger the clause above the SAT; 8(a), SDVOSB, HUBZone, WOSB, and
EDWOSB set-asides trigger it at any value. The 125.6(f)(1) exemption is cited for small business
set-asides above the MPT and at or below the SAT.

```catala
scope EvaluateCategoryRouting:
  definition los_sap_exempt equals
    (facts.set_aside with pattern Types.SetAside.SmallBusiness)
    and facts.order_value > Types.micro_purchase_threshold
    and facts.order_value <= Types.simplified_acquisition_threshold

  definition limitations_on_subcontracting equals
    match facts.set_aside with pattern
    -- Unrestricted: false
    -- SmallBusiness: facts.order_value > Types.simplified_acquisition_threshold
    -- anything: true

  definition los_citation equals
    (if limitations_on_subcontracting
     then [Types.PolicyCitationCode.FarLimitationsOnSubcontracting;
           Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting]
     else [])
    ++ (if los_sap_exempt
        then [Types.PolicyCitationCode.Sba125_6f1LosSapExemption]
        else [])
```

## Citations

```catala
scope EvaluateCategoryRouting:
  definition citations equals
    category_citation ++ quote_window_citation ++ itvar_citation ++ los_citation
```
