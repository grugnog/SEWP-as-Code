# Fair opportunity tests

> Using Fair_opportunity

> Using Types

Threshold and exception tests for `EvaluateFairOpportunity`. Unless stated, each order is an unrestricted NASA order under the eCFR FAR baseline with no exception or brand-name attestation.

## Tiers and debriefing

Order of $15,000.

```catala
#[test]
declaration scope Test001:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test001:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000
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
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.MicroPurchase
  assertion not r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.FarMicroPurchase
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

Order of $15,000.01.

```catala
#[test]
declaration scope Test002:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test002:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000.01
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
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.MptToSat
  assertion not r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.FarFairConsiderationMptToSat
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

Order of $350,000.

```catala
#[test]
declaration scope Test003:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test003:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000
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
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.MptToSat
  assertion not r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.FarFairConsiderationMptToSat
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

Order of $350,000.01.

```catala
#[test]
declaration scope Test004:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test004:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000.01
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
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.SatToEnhanced
  assertion not r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.FarFairNoticeAboveSat
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

Order of $7,500,000.

```catala
#[test]
declaration scope Test005:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test005:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $7,500,000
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
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.SatToEnhanced
  assertion not r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.FarFairNoticeAboveSat
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

Order of $7,500,000.01.

```catala
#[test]
declaration scope Test006:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test006:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $7,500,000.01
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
  assertion r.fair_opportunity_tier with pattern Types.FairOpportunityTier.Enhanced
  assertion r.enhanced_debriefing_required
  assertion r.citations contains Types.PolicyCitationCode.FarEnhancedAndDebriefing
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

## Brand name

Brand-name order of $15,000.

```catala
#[test]
declaration scope Test007:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test007:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.NotRequired
  assertion not r.brand_name_justification_with_solicitation
  assertion not (r.citations contains Types.PolicyCitationCode.FarBrandNameJustification)
  assertion not (r.citations contains Types.PolicyCitationCode.FarBrandNamePosting)
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Brand-name order of $15,000.01.

```catala
#[test]
declaration scope Test008:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test008:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000.01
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FileRationale
  assertion not r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNameJustification
  assertion not (r.citations contains Types.PolicyCitationCode.FarBrandNamePosting)
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Brand-name order of $40,000.

```catala
#[test]
declaration scope Test009:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test009:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $40,000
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FileRationale
  assertion not r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNameJustification
  assertion not (r.citations contains Types.PolicyCitationCode.FarBrandNamePosting)
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Brand-name order of $40,000.01.

```catala
#[test]
declaration scope Test010:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test010:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $40,000.01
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FileRationale
  assertion r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNameJustification
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNamePosting
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Brand-name order of $350,000.

```catala
#[test]
declaration scope Test011:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test011:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FileRationale
  assertion r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNameJustification
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNamePosting
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
```

Brand-name order of $350,000.01.

```catala
#[test]
declaration scope Test012:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test012:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000.01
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FormalJustification
  assertion r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNameJustification
  assertion r.citations contains Types.PolicyCitationCode.FarBrandNamePosting
  assertion r.ja_approver with pattern Types.JaApprover.ContractingOfficer
```

Brand-name order above $40,000 whose disclosure would compromise security.

```catala
#[test]
declaration scope Test013:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test013:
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: true
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FileRationale
  assertion not r.brand_name_justification_with_solicitation
  assertion r.citations contains Types.PolicyCitationCode.FarPostingSecurityException
  assertion not (r.citations contains Types.PolicyCitationCode.FarBrandNamePosting)
```

Brand-name approval at $900,000.

```catala
#[test]
declaration scope Test014:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test014:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $900,000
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FormalJustification
  assertion r.ja_approver with pattern Types.JaApprover.ContractingOfficer
  assertion r.citations contains Types.PolicyCitationCode.FarJaApproval
  assertion r.ja_posting_deadline = 0 day
```

Brand-name approval at $900,000.01.

```catala
#[test]
declaration scope Test015:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test015:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $900,000.01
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FormalJustification
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.citations contains Types.PolicyCitationCode.FarJaApproval
  assertion r.ja_posting_deadline = 0 day
```

Brand-name approval at $20,000,000.

```catala
#[test]
declaration scope Test016:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test016:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $20,000,000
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FormalJustification
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.citations contains Types.PolicyCitationCode.FarJaApproval
  assertion r.ja_posting_deadline = 0 day
```

Brand-name approval at $20,000,000.01.

```catala
#[test]
declaration scope Test017:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test017:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $20,000,000.01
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
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.brand_name_justification with pattern Types.BrandNameJustification.FormalJustification
  assertion r.ja_approver with pattern Types.JaApprover.HeadOfProcuringActivity
  assertion r.citations contains Types.PolicyCitationCode.FarJaApproval
  assertion r.ja_posting_deadline = 0 day
```

## Exception documentation

Exception at the MPT needs no documentation.

```catala
#[test]
declaration scope Test018:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test018:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000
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
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.NotRequired
  assertion not (r.citations contains Types.PolicyCitationCode.FarExceptionDocumentation)
```

Exception just above the MPT needs a file rationale.

```catala
#[test]
declaration scope Test019:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test019:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000.01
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
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FileRationale
  assertion r.citations contains Types.PolicyCitationCode.FarExceptionDocumentation
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
```

Logical follow-on at the SAT needs the follow-on relationship.

```catala
#[test]
declaration scope Test020:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test020:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000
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
      -- fair_opportunity_exception: Types.FairOpportunityException.LogicalFollowOn
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FileRationaleWithFollowOnRelationship
  assertion r.citations contains Types.PolicyCitationCode.FarExceptionDocumentation
```

Exception above the SAT needs a formal J&A posted within 14 days.

```catala
#[test]
declaration scope Test021:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test021:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000.01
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
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FormalJa
  assertion r.ja_approver with pattern Types.JaApprover.ContractingOfficer
  assertion r.ja_posting_deadline = 14 day
  assertion r.citations contains Types.PolicyCitationCode.FarJustificationAboveSat
  assertion r.citations contains Types.PolicyCitationCode.FarJaApproval
  assertion r.citations contains Types.PolicyCitationCode.FarJaPosting
```

Urgency J&A is posted within 30 days.

```catala
#[test]
declaration scope Test022:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test022:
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.Urgency
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FormalJa
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.ja_posting_deadline = 30 day
```

J&A whose disclosure would compromise security is not posted.

```catala
#[test]
declaration scope Test023:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test023:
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: true
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FormalJa
  assertion r.ja_posting_deadline = 0 day
  assertion r.citations contains Types.PolicyCitationCode.FarPostingSecurityException
  assertion not (r.citations contains Types.PolicyCitationCode.FarJaPosting)
```

Set-aside orders are exempt from J&A, approval, and posting.

```catala
#[test]
declaration scope Test024:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test024:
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.ExemptSmallBusinessSetAside
  assertion r.ja_approver with pattern Types.JaApprover.NoApprovalRequired
  assertion r.ja_posting_deadline = 0 day
  assertion r.citations contains Types.PolicyCitationCode.FarSetAsideExemption
  assertion r.citations contains Types.PolicyCitationCode.Usc15_644rSetAsideOrders
```

Civilian J&A approval at $90,000,000.

```catala
#[test]
declaration scope Test025:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test025:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $90,000,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_approver with pattern Types.JaApprover.HeadOfProcuringActivity
```

Civilian J&A approval at $90,000,000.01.

```catala
#[test]
declaration scope Test026:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test026:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $90,000,000.01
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_approver with pattern Types.JaApprover.SeniorProcurementExecutive
```

Nasa J&A approval at $150,000,000.

```catala
#[test]
declaration scope Test027:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test027:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $150,000,000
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
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_approver with pattern Types.JaApprover.HeadOfProcuringActivity
```

DodOrUscg J&A approval at $150,000,000.01.

```catala
#[test]
declaration scope Test028:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test028:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $150,000,000.01
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.DodOrUscg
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
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_approver with pattern Types.JaApprover.SeniorProcurementExecutive
```

Nasa J&A approval at $90,000,000.01.

```catala
#[test]
declaration scope Test029:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test029:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $90,000,000.01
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
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_approver with pattern Types.JaApprover.HeadOfProcuringActivity
```

Statutory authority at the SAT is invalid.

```catala
#[test]
declaration scope Test030:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test030:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000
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
      -- fair_opportunity_exception: Types.FairOpportunityException.StatutoryAuthority
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.fo_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.FarFairOpportunityExceptions
```

Statutory authority just above the SAT is valid.

```catala
#[test]
declaration scope Test031:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test031:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000.01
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
      -- fair_opportunity_exception: Types.FairOpportunityException.StatutoryAuthority
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.fo_inputs_valid
  assertion not (r.citations contains Types.PolicyCitationCode.FarFairOpportunityExceptions)
```

The Part 6 exception is invalid for a civilian agency.

```catala
#[test]
declaration scope Test032:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test032:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.Part6ExceptionDodNasaUscg
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.fo_inputs_valid
```

The Part 6 exception is valid for DoD or the Coast Guard.

```catala
#[test]
declaration scope Test033:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test033:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.DodOrUscg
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
      -- fair_opportunity_exception: Types.FairOpportunityException.Part6ExceptionDodNasaUscg
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.fo_inputs_valid
```

The RFO baseline cites RFO 16.507-6(b) for an invalid exception.

```catala
#[test]
declaration scope Test034:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test034:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Civilian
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.Part6ExceptionDodNasaUscg
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.fo_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6bExceptions
  assertion not (r.citations contains Types.PolicyCitationCode.FarFairOpportunityExceptions)
```

## Protests

Civilian order of $10,000,000.

```catala
#[test]
declaration scope Test035:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test035:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $10,000,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.FarOrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc41_4106fProtests
```

Civilian order of $10,000,000.01.

```catala
#[test]
declaration scope Test036:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test036:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $10,000,000.01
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.FarOrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc41_4106fProtests
```

Nasa order of $25,000,000.01.

```catala
#[test]
declaration scope Test037:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test037:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $25,000,000.01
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
  assertion not r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.FarOrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc10_3406fProtests
```

Nasa order of $35,000,000.

```catala
#[test]
declaration scope Test038:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test038:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $35,000,000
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
  assertion not r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.FarOrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc10_3406fProtests
```

Nasa order of $35,000,000.01.

```catala
#[test]
declaration scope Test039:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test039:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $35,000,000.01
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
  assertion r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.FarOrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc10_3406fProtests
```

DodOrUscg order of $35,000,000.01.

```catala
#[test]
declaration scope Test040:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test040:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $35,000,000.01
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.DodOrUscg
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
  assertion r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.FarOrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc10_3406fProtests
```

NASA order at $25,000,000.01 under the RFO baseline.

```catala
#[test]
declaration scope Test041:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test041:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $25,000,000.01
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion not r.gao_protest_jurisdiction
  assertion r.citations contains Types.PolicyCitationCode.Rfo16508OrderProtests
  assertion r.citations contains Types.PolicyCitationCode.Usc10_3406fProtests
  assertion not (r.citations contains Types.PolicyCitationCode.FarOrderProtests)
```

A $1 order that increases scope, period, or maximum value.

```catala
#[test]
declaration scope Test042:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test042:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $1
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
      -- increases_scope_period_or_max_value: true
      -- disclosure_compromises_security: false
    }
  assertion r.gao_protest_jurisdiction
```

## RFO baseline citations

RFO order of $15,000.

```catala
#[test]
declaration scope Test043:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test043:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $15,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_1MicroPurchase
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
```

RFO order of $350,000.

```catala
#[test]
declaration scope Test044:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test044:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $350,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_3FairConsideration
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
```

RFO order of $7,500,000.

```catala
#[test]
declaration scope Test045:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test045:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $7,500,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_4FairNotice
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
```

RFO order of $7,500,000.01.

```catala
#[test]
declaration scope Test046:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test046:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $7,500,000.01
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.NoException
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_5Enhanced
  assertion r.citations contains Types.PolicyCitationCode.Far2_101Thresholds
```

RFO file rationale and brand name.

```catala
#[test]
declaration scope Test047:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test047:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $100,000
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.LogicalFollowOn
      -- brand_name_peculiar: true
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.FileRationaleWithFollowOnRelationship
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6d1ExceptionDocumentation
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_7bBrandNameJustification
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_7c1BrandNamePosting
  assertion not (r.citations contains Types.PolicyCitationCode.FarExceptionDocumentation)
```

RFO J&A.

```catala
#[test]
declaration scope Test048:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test048:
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.ja_approver with pattern Types.JaApprover.CompetitionAdvocate
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6d2Justification
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6eJaApproval
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6fJaPosting
```

RFO security exception.

```catala
#[test]
declaration scope Test049:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test049:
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: true
    }
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6f4SecurityException
```

RFO set-aside exemption.

```catala
#[test]
declaration scope Test050:
  output r scope Fair_opportunity.EvaluateFairOpportunity

scope Test050:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $4,500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.NasaRfoPart16Deviation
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
      -- value_added_services_amount: $100,000
      -- fair_opportunity_exception: Types.FairOpportunityException.OnlyOneSource
      -- brand_name_peculiar: false
      -- increases_scope_period_or_max_value: false
      -- disclosure_compromises_security: false
    }
  assertion r.exception_documentation with pattern Types.ExceptionDocumentation.ExemptSmallBusinessSetAside
  assertion r.citations contains Types.PolicyCitationCode.Rfo16507_6cSetAsideExemption
  assertion r.citations contains Types.PolicyCitationCode.Usc15_644rSetAsideOrders
```
