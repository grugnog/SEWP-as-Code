# End-to-end order tests

> Using Sewp_order

> Using Types

Contract-limit tests and the spec acceptance scenarios for `EvaluateOrder`. Unless stated, each order is a compliant $500,000 Category A 8(a) storage purchase under 541519 footnote 18 with 20% value-added services.

## Ordering period

Order dated 2026-10-31.

```catala
#[test]
declaration scope Test001:
  output r scope Sewp_order.EvaluateOrder

scope Test001:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2026-10-31|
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
  assertion not r.within_ordering_period
  assertion not r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpOrderingPeriod
```

Order dated 2026-11-01.

```catala
#[test]
declaration scope Test002:
  output r scope Sewp_order.EvaluateOrder

scope Test002:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2026-11-01|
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
  assertion r.within_ordering_period
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpOrderingPeriod
```

Order dated 2036-10-31.

```catala
#[test]
declaration scope Test003:
  output r scope Sewp_order.EvaluateOrder

scope Test003:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2036-10-31|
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
  assertion r.within_ordering_period
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpOrderingPeriod
```

Order dated 2036-11-01.

```catala
#[test]
declaration scope Test004:
  output r scope Sewp_order.EvaluateOrder

scope Test004:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2036-11-01|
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
  assertion not r.within_ordering_period
  assertion not r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpOrderingPeriod
```

## Contract ceiling and holder maximum order

Cumulative obligations plus the order exactly reach $20 billion.

```catala
#[test]
declaration scope Test005:
  output r scope Sewp_order.EvaluateOrder

scope Test005:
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
      -- holder_cumulative_obligations: $19,999,500,000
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
  assertion r.contract_ceiling_ok
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpContractCeiling
```

One cent above the ceiling blocks (US3 scenario 6).

```catala
#[test]
declaration scope Test006:
  output r scope Sewp_order.EvaluateOrder

scope Test006:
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
      -- holder_cumulative_obligations: $19,999,500,000.01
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
  assertion not r.contract_ceiling_ok
  assertion not r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpContractCeiling
```

Order equal to the holder limit.

```catala
#[test]
declaration scope Test007:
  output r scope Sewp_order.EvaluateOrder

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
      -- holder_max_order_limit: $500,000
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.exceeds_holder_max_order
  assertion r.overall_compliant
  assertion not (r.citations contains Types.PolicyCitationCode.SewpHolderMaxOrderLimitAdvisory)
```

Order one cent above the holder limit is an advisory only (US3 scenario 7).

```catala
#[test]
declaration scope Test008:
  output r scope Sewp_order.EvaluateOrder

scope Test008:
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
      -- holder_max_order_limit: $499,999.99
    }
  definition r.attestations equals Types.CoAttestations {
      -- predominant_scope: Types.RequirementScope.ProductSolution
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exceeds_holder_max_order
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpHolderMaxOrderLimitAdvisory
```

## US1: NMR waivers

Scenario 1: small business storage purchase.

```catala
#[test]
declaration scope Test009:
  output r scope Sewp_order.EvaluateOrder

scope Test009:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrItStorageWaiver
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
  assertion r.overall_compliant
```

Scenario 2: storage rental.

```catala
#[test]
declaration scope Test010:
  output r scope Sewp_order.EvaluateOrder

scope Test010:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.SmallBusiness
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.RentalOrLease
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrRentalIsService
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrStorageRentalLeaseExclusion
```

Scenario 3: routers under 334210.

```catala
#[test]
declaration scope Test011:
  output r scope Sewp_order.EvaluateOrder

scope Test011:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334210
      -- technical_area: Types.TechnicalArea.NetworkingAndCommunication
      -- product_subtype: Types.ProductSubtype.RouterBridgeGateway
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
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334210
```

Scenario 3: routers under 541519 footnote 18.

```catala
#[test]
declaration scope Test012:
  output r scope Sewp_order.EvaluateOrder

scope Test012:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.NetworkingAndCommunication
      -- product_subtype: Types.ProductSubtype.RouterBridgeGateway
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
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334210
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrRouterCarveOut
  assertion r.overall_compliant
```

Scenario 4: unrestricted Category A.

```catala
#[test]
declaration scope Test013:
  output r scope Sewp_order.EvaluateOrder

scope Test013:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrNotApplicable
```

Scenario 4: Category B.

```catala
#[test]
declaration scope Test014:
  output r scope Sewp_order.EvaluateOrder

scope Test014:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryB
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.OtherServiceNaics
      -- technical_area: Types.TechnicalArea.NoTechnicalArea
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrNotApplicable
  assertion r.overall_compliant
```

Scenario 5: small business set-aside at $200,000.

```catala
#[test]
declaration scope Test015:
  output r scope Sewp_order.EvaluateOrder

scope Test015:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $200,000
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
      -- value_added_services_amount: $40,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrSapExemption
```

Scenario 5: 8(a) set-aside at $200,000.

```catala
#[test]
declaration scope Test016:
  output r scope Sewp_order.EvaluateOrder

scope Test016:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $200,000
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
      -- value_added_services_amount: $40,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
```

Scenario 6: scanners.

```catala
#[test]
declaration scope Test017:
  output r scope Sewp_order.EvaluateOrder

scope Test017:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.Scanner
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
  assertion r.nmr_status with pattern Types.NmrStatus.StandardNmrRequired
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrScannerExclusion
```

Invalid NMR inputs block.

```catala
#[test]
declaration scope Test018:
  output r scope Sewp_order.EvaluateOrder

scope Test018:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.NoTechnicalArea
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
  assertion not r.inputs_valid
  assertion not r.overall_compliant
```

## US2: category, ITVAR, and Limitations on Subcontracting

Scenario 1: unrestricted service order targeting Category C.

```catala
#[test]
declaration scope Test019:
  output r scope Sewp_order.EvaluateOrder

scope Test019:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.Unrestricted
      -- naics: Types.OrderNaics.OtherServiceNaics
      -- technical_area: Types.TechnicalArea.NoTechnicalArea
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
  assertion not r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryCSmallBusinessOnly
```

Scenario 2: product solution targeting Category B.

```catala
#[test]
declaration scope Test020:
  output r scope Sewp_order.EvaluateOrder

scope Test020:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryB
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.NoTechnicalArea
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
  assertion not r.overall_compliant
```

Scenario 3: Category C quote window.

```catala
#[test]
declaration scope Test021:
  output r scope Sewp_order.EvaluateOrder

scope Test021:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.OtherServiceNaics
      -- technical_area: Types.TechnicalArea.NoTechnicalArea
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
  assertion r.overall_compliant
```

Scenario 3: Category A quote window.

```catala
#[test]
declaration scope Test022:
  output r scope Sewp_order.EvaluateOrder

scope Test022:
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
```

Scenario 4: 10% value-added services.

```catala
#[test]
declaration scope Test023:
  output r scope Sewp_order.EvaluateOrder

scope Test023:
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
      -- value_added_services_amount: $10,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Scenario 4: 15% value-added services.

```catala
#[test]
declaration scope Test024:
  output r scope Sewp_order.EvaluateOrder

scope Test024:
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
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Scenario 4: 50% value-added services.

```catala
#[test]
declaration scope Test025:
  output r scope Sewp_order.EvaluateOrder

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
      -- value_added_services_amount: $50,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Scenario 4: 60% value-added services.

```catala
#[test]
declaration scope Test026:
  output r scope Sewp_order.EvaluateOrder

scope Test026:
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
      -- value_added_services_amount: $60,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.SbaItvarFootnote18
```

Services above order value block as invalid input.

```catala
#[test]
declaration scope Test027:
  output r scope Sewp_order.EvaluateOrder

scope Test027:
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
  assertion not r.inputs_valid
  assertion not r.overall_compliant
```

Scenario 5: small business set-aside above $350,000.

```catala
#[test]
declaration scope Test028:
  output r scope Sewp_order.EvaluateOrder

scope Test028:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.FarLimitationsOnSubcontracting
```

Scenario 5: small business set-aside at $350,000.

```catala
#[test]
declaration scope Test029:
  output r scope Sewp_order.EvaluateOrder

scope Test029:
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
      -- value_added_services_amount: $70,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.limitations_on_subcontracting
  assertion r.citations contains Types.PolicyCitationCode.Sba125_6f1LosSapExemption
```

Scenario 5: HUBZone set-aside at $20,000.

```catala
#[test]
declaration scope Test030:
  output r scope Sewp_order.EvaluateOrder

scope Test030:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $20,000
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
      -- value_added_services_amount: $4,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.limitations_on_subcontracting
```

## US3: fair opportunity

Scenario 1: brand-name order at $100,000.

```catala
#[test]
declaration scope Test031:
  output r scope Sewp_order.EvaluateOrder

scope Test031:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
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
      -- value_added_services_amount: $20,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FileRationale
  assertion r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNameJustification
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNamePosting
```

Scenario 2: logical follow-on at $200,000.

```catala
#[test]
declaration scope Test032:
  output r scope Sewp_order.EvaluateOrder

scope Test032:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $200,000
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
      -- value_added_services_amount: $40,000
      -- fair_opportunity_exception: Types.FairOpportunityException.LogicalFollowOn
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FileRationaleWithFollowOnRelationship
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Scenario 3: unrestricted $4.5M exception.

```catala
#[test]
declaration scope Test033:
  output r scope Sewp_order.EvaluateOrder

scope Test033:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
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
      -- value_added_services_amount: $900,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FormalJa
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.ja_posting_deadline = 14 day
  assertion r.overall_compliant
```

Scenario 3: urgency.

```catala
#[test]
declaration scope Test034:
  output r scope Sewp_order.EvaluateOrder

scope Test034:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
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
      -- value_added_services_amount: $900,000
      -- fair_opportunity_exception: Types.FairOpportunityException.Urgency
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_posting_deadline = 30 day
```

Scenario 3: security.

```catala
#[test]
declaration scope Test035:
  output r scope Sewp_order.EvaluateOrder

scope Test035:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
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
      -- value_added_services_amount: $900,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: true
    }
  assertion r.ja_posting_deadline = 0 day
```

Scenario 3: set-aside.

```catala
#[test]
declaration scope Test036:
  output r scope Sewp_order.EvaluateOrder

scope Test036:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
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
      -- value_added_services_amount: $900,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.ExemptSmallBusinessSetAside
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Scenario 4: civilian $15M order.

```catala
#[test]
declaration scope Test037:
  output r scope Sewp_order.EvaluateOrder

scope Test037:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Civilian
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
      -- value_added_services_amount: $3,000,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.gao_protest_jurisdiction
  assertion r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.Usc41_4106fProtests
```

Scenario 4: NASA $15M order.

```catala
#[test]
declaration scope Test038:
  output r scope Sewp_order.EvaluateOrder

scope Test038:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000,000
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
      -- value_added_services_amount: $3,000,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.gao_protest_jurisdiction
  assertion r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.Usc10_3406fProtests
```

Scenario 4: increases scope.

```catala
#[test]
declaration scope Test039:
  output r scope Sewp_order.EvaluateOrder

scope Test039:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000,000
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
      -- value_added_services_amount: $3,000,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: true
      -- disclosure_compromises_security: false
    }
  assertion r.gao_protest_jurisdiction
```

Scenario 5: FAR baseline.

```catala
#[test]
declaration scope Test040:
  output r scope Sewp_order.EvaluateOrder

scope Test040:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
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
      -- value_added_services_amount: $900,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FormalJa
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.ja_posting_deadline = 14 day
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.SatToEnhanced
  assertion not r.gao_protest_jurisdiction
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.FarJaApproval
  assertion not (r.citations contains Types.PolicyCitationCode.Rfo16507_6eJaApproval)
```

Scenario 5: RFO baseline gives the same outcomes.

```catala
#[test]
declaration scope Test041:
  output r scope Sewp_order.EvaluateOrder

scope Test041:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.NasaRfoPart16Deviation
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
      -- value_added_services_amount: $900,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FormalJa
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.ja_posting_deadline = 14 day
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.SatToEnhanced
  assertion not r.gao_protest_jurisdiction
  assertion r.overall_compliant
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6eJaApproval
  assertion not (r.citations contains Types.PolicyCitationCode.FarJaApproval)
```

Invalid fair opportunity inputs block.

```catala
#[test]
declaration scope Test042:
  output r scope Sewp_order.EvaluateOrder

scope Test042:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $300,000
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
      -- value_added_services_amount: $60,000
      -- fair_opportunity_exception: Types.FairOpportunityException.StatutoryAuthority
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.inputs_valid
  assertion not r.overall_compliant
```
