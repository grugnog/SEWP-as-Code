# Category routing tests

> Using Category_routing

> Using Types

Tests for `EvaluateCategoryRouting`. Unless stated, each order is a $500,000 Category A 8(a) product order under 541519 footnote 18 with 20% value-added services.

## Category eligibility

ProductSolution targeting CategoryA (8(a) set-aside).

```catala
#[test]
declaration scope Test001:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test001:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryA
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
```

ProductSolution targeting CategoryB (8(a) set-aside).

```catala
#[test]
declaration scope Test002:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test002:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryB
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryA
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
```

ProductSolution targeting CategoryC (8(a) set-aside).

```catala
#[test]
declaration scope Test003:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test003:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryA
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
```

EnterpriseWideService targeting CategoryA (8(a) set-aside).

```catala
#[test]
declaration scope Test004:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test004:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.EnterpriseWideService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryB
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
```

EnterpriseWideService targeting CategoryB (8(a) set-aside).

```catala
#[test]
declaration scope Test005:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test005:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryB
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.EnterpriseWideService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryB
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
```

EnterpriseWideService targeting CategoryC (8(a) set-aside).

```catala
#[test]
declaration scope Test006:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test006:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.EnterpriseWideService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryC
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
```

MissionBasedService targeting CategoryA (8(a) set-aside).

```catala
#[test]
declaration scope Test007:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test007:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.MissionBasedService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryB
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
```

MissionBasedService targeting CategoryB (8(a) set-aside).

```catala
#[test]
declaration scope Test008:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test008:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryB
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.MissionBasedService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryB
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
```

MissionBasedService targeting CategoryC (8(a) set-aside).

```catala
#[test]
declaration scope Test009:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test009:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.MissionBasedService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryC
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
```

Unrestricted service order targeting Category C is routed to Category B.

```catala
#[test]
declaration scope Test010:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test010:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.Unrestricted
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.MissionBasedService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.category_eligible
  assertion r.eligible_category with pattern Types.SewpCategory.CategoryB
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryBServices
```

## Quote windows

CategoryA default quote window.

```catala
#[test]
declaration scope Test011:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test011:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.default_quote_window with pattern Types.QuoteWindowDefault.FiveBusinessDays
  assertion r.citations contains Types.PolicyCitationCode.SewpQuoteWindowCategoryA
```

CategoryB default quote window.

```catala
#[test]
declaration scope Test012:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test012:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryB
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.MissionBasedService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.default_quote_window with pattern Types.QuoteWindowDefault.ThirtyDays
  assertion r.citations contains Types.PolicyCitationCode.SewpQuoteWindowCategoryBC
```

CategoryC default quote window.

```catala
#[test]
declaration scope Test013:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test013:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.MissionBasedService
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.default_quote_window with pattern Types.QuoteWindowDefault.ThirtyDays
  assertion r.citations contains Types.PolicyCitationCode.SewpQuoteWindowCategoryBC
```

## ITVAR service share

Services of $14,990 on a $100,000 order.

```catala
#[test]
declaration scope Test014:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test014:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $14,990
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.BelowBandUseManufacturingNaics
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Services of $15,000 on a $100,000 order.

```catala
#[test]
declaration scope Test015:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test015:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $15,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.WithinBand
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Services of $50,000 on a $100,000 order.

```catala
#[test]
declaration scope Test016:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test016:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $50,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.WithinBand
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Services of $50,010 on a $100,000 order.

```catala
#[test]
declaration scope Test017:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test017:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $50,010
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.AboveBandUseServiceNaics
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

A $0 order has no ratio.

```catala
#[test]
declaration scope Test018:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test018:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $0
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $0
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.NotApplicable
  assertion r.routing_inputs_valid
```

Services above order value are invalid.

```catala
#[test]
declaration scope Test019:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test019:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000.01
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.ServicesExceedOrderValue
  assertion not r.routing_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Another NAICS is not subject to ITVAR.

```catala
#[test]
declaration scope Test020:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test020:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334111
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $0
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.itvar_status with pattern Types.ItvarStatus.NotApplicable
  assertion not (r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18)
```

## Limitations on Subcontracting

Small business set-aside at $15,000.

```catala
#[test]
declaration scope Test021:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test021:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.SmallBusiness
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $0
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.limitations_on_subcontracting
  assertion not (r.citations contains Types.PolicyCitationCode.Sba125_6f1LosSapExemption)
```

Small business set-aside at $15,000.01.

```catala
#[test]
declaration scope Test022:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test022:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000.01
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.SmallBusiness
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $0
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6f1LosSapExemption
```

Small business set-aside at $350,000.

```catala
#[test]
declaration scope Test023:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test023:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.SmallBusiness
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $0
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6f1LosSapExemption
```

Small business set-aside at $350,000.01.

```catala
#[test]
declaration scope Test024:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test024:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000.01
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.SmallBusiness
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $0
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion not (r.citations contains Types.PolicyCitationCode.Sba125_6f1LosSapExemption)
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting
```

EightA set-aside at $100,000.

```catala
#[test]
declaration scope Test025:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test025:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $20,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting
```

Sdvosb set-aside at $100,000.

```catala
#[test]
declaration scope Test026:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test026:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.Sdvosb
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $20,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting
```

HubZone set-aside at $100,000.

```catala
#[test]
declaration scope Test027:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test027:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.HubZone
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $20,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting
```

Wosb set-aside at $100,000.

```catala
#[test]
declaration scope Test028:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test028:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.Wosb
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $20,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting
```

Edwosb set-aside at $100,000.

```catala
#[test]
declaration scope Test029:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test029:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.Edwosb
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $20,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6LimitationsOnSubcontracting
```

Unrestricted above the SAT.

```catala
#[test]
declaration scope Test030:
  output r scope Category_routing.EvaluateCategoryRouting

scope Test030:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $1,000,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.Unrestricted
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.limitations_on_subcontracting
  assertion not (r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting)
```
