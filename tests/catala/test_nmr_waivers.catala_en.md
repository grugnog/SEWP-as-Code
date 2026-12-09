# NMR waiver tests

> Using Nmr_waivers

> Using Types

Boundary and carve-out tests for `EvaluateNmr`. Unless stated, each order is a $500,000 Category A 8(a) set-aside purchase.

## Technical area defaults

General ItComputerSystems product under 541519 footnote 18.

```catala
#[test]
declaration scope Test001:
  output r scope Nmr_waivers.EvaluateNmr

scope Test001:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.StandardNmrRequired
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.NoWaiverBasis
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrItComputerSystems
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SbaNonmanufacturerRule
```

General ItStorageSystems product under 541519 footnote 18.

```catala
#[test]
declaration scope Test002:
  output r scope Nmr_waivers.EvaluateNmr

scope Test002:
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
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrItStorageWaiver
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

General NetworkingAndCommunication product under 541519 footnote 18.

```catala
#[test]
declaration scope Test003:
  output r scope Nmr_waivers.EvaluateNmr

scope Test003:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.NetworkingAndCommunication
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrNetworkingWaiver
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

General ImagingEquipment product under 541519 footnote 18.

```catala
#[test]
declaration scope Test004:
  output r scope Nmr_waivers.EvaluateNmr

scope Test004:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrImagingWaiver
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

General ItPowerAndCabling product under 541519 footnote 18.

```catala
#[test]
declaration scope Test005:
  output r scope Nmr_waivers.EvaluateNmr

scope Test005:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItPowerAndCabling
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrPowerCablingWaiver
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

General AudioVideoEquipment product under 541519 footnote 18.

```catala
#[test]
declaration scope Test006:
  output r scope Nmr_waivers.EvaluateNmr

scope Test006:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.AudioVideoEquipment
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrAudioVideoWaiver
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

General SecurityAndSensor product under 541519 footnote 18.

```catala
#[test]
declaration scope Test007:
  output r scope Nmr_waivers.EvaluateNmr

scope Test007:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.SecurityAndSensor
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrSecuritySensorWaiver
  assertion r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

A Category A set-aside with no technical area is invalid.

```catala
#[test]
declaration scope Test008:
  output r scope Nmr_waivers.EvaluateNmr

scope Test008:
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
  assertion not r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrTechnicalAreaMismatch
  assertion r.citations contains Types.PolicyCitationCode.SewpCategoryAProducts
```

## Subtype carve-outs: matching vs. mismatching NAICS

LaptopOrTablet under Naics334111 is a class waiver.

```catala
#[test]
declaration scope Test009:
  output r scope Nmr_waivers.EvaluateNmr

scope Test009:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334111
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.LaptopOrTablet
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334111
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
```

LaptopOrTablet under 541519 footnote 18 is a NAICS mismatch.

```catala
#[test]
declaration scope Test010:
  output r scope Nmr_waivers.EvaluateNmr

scope Test010:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.LaptopOrTablet
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334111
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
```

Mainframe under Naics334111 is a class waiver.

```catala
#[test]
declaration scope Test011:
  output r scope Nmr_waivers.EvaluateNmr

scope Test011:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334111
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.Mainframe
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334111
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
```

Mainframe under 541519 footnote 18 is a NAICS mismatch.

```catala
#[test]
declaration scope Test012:
  output r scope Nmr_waivers.EvaluateNmr

scope Test012:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.Mainframe
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334111
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
```

AdpIoStorageOrSupport under Naics334112 is a class waiver.

```catala
#[test]
declaration scope Test013:
  output r scope Nmr_waivers.EvaluateNmr

scope Test013:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334112
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.AdpIoStorageOrSupport
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334112
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
```

AdpIoStorageOrSupport under 541519 footnote 18 is a NAICS mismatch.

```catala
#[test]
declaration scope Test014:
  output r scope Nmr_waivers.EvaluateNmr

scope Test014:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.AdpIoStorageOrSupport
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334112
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
```

RouterBridgeGateway under Naics334210 is a class waiver.

```catala
#[test]
declaration scope Test015:
  output r scope Nmr_waivers.EvaluateNmr

scope Test015:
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
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334210
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrRouterCarveOut
```

RouterBridgeGateway under 541519 footnote 18 is a NAICS mismatch.

```catala
#[test]
declaration scope Test016:
  output r scope Nmr_waivers.EvaluateNmr

scope Test016:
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
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334210
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrRouterCarveOut
```

ComputerPrinter under Naics334118 is a class waiver.

```catala
#[test]
declaration scope Test017:
  output r scope Nmr_waivers.EvaluateNmr

scope Test017:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334118
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.ComputerPrinter
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334118
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrPrinterCarveOut
```

ComputerPrinter under 541519 footnote 18 is a NAICS mismatch.

```catala
#[test]
declaration scope Test018:
  output r scope Nmr_waivers.EvaluateNmr

scope Test018:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.ComputerPrinter
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334118
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrPrinterCarveOut
```

PhotoProjectionFilmEquipment under Naics333316 is a class waiver.

```catala
#[test]
declaration scope Test019:
  output r scope Nmr_waivers.EvaluateNmr

scope Test019:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics333316
      -- technical_area: Types.TechnicalArea.AudioVideoEquipment
      -- product_subtype: Types.ProductSubtype.PhotoProjectionFilmEquipment
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class333316
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrPhotoProjectionCarveOut
```

PhotoProjectionFilmEquipment under 541519 footnote 18 is a NAICS mismatch.

```catala
#[test]
declaration scope Test020:
  output r scope Nmr_waivers.EvaluateNmr

scope Test020:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.AudioVideoEquipment
      -- product_subtype: Types.ProductSubtype.PhotoProjectionFilmEquipment
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class333316
  assertion r.citations contains Types.PolicyCitationCode.SbaClassWaiverList
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrPhotoProjectionCarveOut
```

ADP I/O, storage, or support under 334111 is a mismatch: the SBA list puts it under 334112.

```catala
#[test]
declaration scope Test021:
  output r scope Nmr_waivers.EvaluateNmr

scope Test021:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334111
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.AdpIoStorageOrSupport
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NaicsMismatchWarning
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334112
```

Mainframe peripheral bought with a mainframe takes the 334111 class waiver.

```catala
#[test]
declaration scope Test022:
  output r scope Nmr_waivers.EvaluateNmr

scope Test022:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334111
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.MainframePeripheral
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: true
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ClassWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Class334111
```

Mainframe peripheral bought alone has no waiver.

```catala
#[test]
declaration scope Test023:
  output r scope Nmr_waivers.EvaluateNmr

scope Test023:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334111
      -- technical_area: Types.TechnicalArea.ItComputerSystems
      -- product_subtype: Types.ProductSubtype.MainframePeripheral
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.StandardNmrRequired
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.NoWaiverBasis
  assertion r.citations contains Types.PolicyCitationCode.SbaNonmanufacturerRule
```

Scanners are excluded from NASA's imaging waiver and not on the 334118 list.

```catala
#[test]
declaration scope Test024:
  output r scope Nmr_waivers.EvaluateNmr

scope Test024:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334118
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.Scanner
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.StandardNmrRequired
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.NoWaiverBasis
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrScannerExclusion
```

Scanners under 541519 footnote 18 also need the standard NMR.

```catala
#[test]
declaration scope Test025:
  output r scope Nmr_waivers.EvaluateNmr

scope Test025:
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
  assertion r.nmr_status with pattern Types.NmrStatus.StandardNmrRequired
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrScannerExclusion
```

TV and video cameras stay under NASA's individual audio-visual waiver.

```catala
#[test]
declaration scope Test026:
  output r scope Nmr_waivers.EvaluateNmr

scope Test026:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.AudioVideoEquipment
      -- product_subtype: Types.ProductSubtype.TvOrVideoCamera
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrPhotoProjectionCarveOut
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrAudioVideoWaiver
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional
```

A subtype outside its technical area is invalid.

```catala
#[test]
declaration scope Test027:
  output r scope Nmr_waivers.EvaluateNmr

scope Test027:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics334210
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.RouterBridgeGateway
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion not r.nmr_inputs_valid
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrTechnicalAreaMismatch
```

## Exemptions

Storage purchase uses the individual waiver.

```catala
#[test]
declaration scope Test028:
  output r scope Nmr_waivers.EvaluateNmr

scope Test028:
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
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrItStorageWaiver
```

Storage rental is a service: NMR does not apply.

```catala
#[test]
declaration scope Test029:
  output r scope Nmr_waivers.EvaluateNmr

scope Test029:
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
      -- acquisition_mode: Types.AcquisitionMode.RentalOrLease
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.nmr_waiver_basis with pattern Types.WaiverBasis.NoWaiverBasis
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrRentalIsService
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrStorageRentalLeaseExclusion
```

Rental in another area is also a service.

```catala
#[test]
declaration scope Test030:
  output r scope Nmr_waivers.EvaluateNmr

scope Test030:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.ImagingEquipment
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.RentalOrLease
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrRentalIsService
  assertion not (r.citations contains Types.PolicyCitationCode.SewpNmrStorageRentalLeaseExclusion)
```

Service NAICS: NMR does not apply.

```catala
#[test]
declaration scope Test031:
  output r scope Nmr_waivers.EvaluateNmr

scope Test031:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryA
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.OtherServiceNaics
      -- technical_area: Types.TechnicalArea.ItStorageSystems
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrServiceNaics
```

Small business set-aside at $15,000.

```catala
#[test]
declaration scope Test032:
  output r scope Nmr_waivers.EvaluateNmr

scope Test032:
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
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion not (r.citations contains Types.PolicyCitationCode.SbaNmrSapExemption)
```

Small business set-aside at $15,000.01.

```catala
#[test]
declaration scope Test033:
  output r scope Nmr_waivers.EvaluateNmr

scope Test033:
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrSapExemption
```

Small business set-aside at $350,000.

```catala
#[test]
declaration scope Test034:
  output r scope Nmr_waivers.EvaluateNmr

scope Test034:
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNmrSapExemption
```

Small business set-aside at $350,000.01.

```catala
#[test]
declaration scope Test035:
  output r scope Nmr_waivers.EvaluateNmr

scope Test035:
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
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion not (r.citations contains Types.PolicyCitationCode.SbaNmrSapExemption)
```

8(a) set-aside at $100,000: the SAP exemption is for small business set-asides only.

```catala
#[test]
declaration scope Test036:
  output r scope Nmr_waivers.EvaluateNmr

scope Test036:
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
  assertion r.nmr_status with pattern Types.NmrStatus.ProvisionalIndividualWaiver
  assertion not (r.citations contains Types.PolicyCitationCode.SbaNmrSapExemption)
```

Unrestricted Category A: NMR does not apply.

```catala
#[test]
declaration scope Test037:
  output r scope Nmr_waivers.EvaluateNmr

scope Test037:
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrNotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SbaNonmanufacturerRule
```

CategoryB: NMR does not apply.

```catala
#[test]
declaration scope Test038:
  output r scope Nmr_waivers.EvaluateNmr

scope Test038:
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
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrNotApplicable
  assertion r.nmr_inputs_valid
```

CategoryC: NMR does not apply.

```catala
#[test]
declaration scope Test039:
  output r scope Nmr_waivers.EvaluateNmr

scope Test039:
  definition r.facts equals Types.OrderFacts {
      -- order_value: $500,000
      -- order_date: |2027-01-15|
      -- placing_agency: Types.AgencyCategory.Nasa
      -- regulatory_baseline: Types.RegulatoryBaseline.EcfrFar16505
      -- target_category: Types.SewpCategory.CategoryC
      -- set_aside: Types.SetAside.EightA
      -- naics: Types.OrderNaics.Naics541519Fn18
      -- technical_area: Types.TechnicalArea.NoTechnicalArea
      -- product_subtype: Types.ProductSubtype.GeneralAreaProduct
      -- acquisition_mode: Types.AcquisitionMode.Purchase
      -- co_purchased_with_mainframe: false
      -- holder_cumulative_obligations: $0
      -- holder_max_order_limit: $11,000,000
    }
  assertion r.nmr_status with pattern Types.NmrStatus.NotApplicable
  assertion r.citations contains Types.PolicyCitationCode.SewpNmrNotApplicable
  assertion r.nmr_inputs_valid
```
