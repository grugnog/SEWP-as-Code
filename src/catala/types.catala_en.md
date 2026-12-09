# Shared types and thresholds

> Module Types

Declarations shared by every SEWP VI rule module. Inputs are split into two disjoint structures
at the warrant boundary: `OrderFacts` holds objective, verifiable facts; `CoAttestations` holds
the discretionary judgments that belong to the Contracting Officer (CO). The engine never infers
an attestation from facts.

Every paragraph under a `Source:` heading in these files is quoted verbatim from the named file
in `sources/` (whitespace normalized). Text under any other heading is commentary.

## Input enumerations

```catala-metadata
## Agency placing the order; selects the protest threshold and the HPA approval cap.
declaration enumeration AgencyCategory:
  -- Nasa
  -- DodOrUscg
  -- Civilian

## Regulatory baseline for fair opportunity citations.
declaration enumeration RegulatoryBaseline:
  -- EcfrFar16505
  -- NasaRfoPart16Deviation

declaration enumeration SewpCategory:
  -- CategoryA
  -- CategoryB
  -- CategoryC

declaration enumeration SetAside:
  -- Unrestricted
  -- SmallBusiness
  -- EightA
  -- Sdvosb
  -- HubZone
  -- Wosb
  -- Edwosb

## Order-level NAICS code; `Naics541519Fn18` is the ITVAR exception.
declaration enumeration OrderNaics:
  -- Naics541519Fn18
  -- Naics334111
  -- Naics334112
  -- Naics334118
  -- Naics334210
  -- Naics333316
  -- OtherManufacturingNaics
  -- OtherServiceNaics

## SEWP VI Category A technical areas.
declaration enumeration TechnicalArea:
  -- NoTechnicalArea
  -- ItComputerSystems
  -- ItStorageSystems
  -- NetworkingAndCommunication
  -- ImagingEquipment
  -- ItPowerAndCabling
  -- AudioVideoEquipment
  -- SecurityAndSensor

## Product subtypes that carry NMR carve-outs; `GeneralAreaProduct` takes the area default.
declaration enumeration ProductSubtype:
  -- GeneralAreaProduct
  -- LaptopOrTablet
  -- Mainframe
  -- MainframePeripheral
  -- AdpIoStorageOrSupport
  -- RouterBridgeGateway
  -- ComputerPrinter
  -- Scanner
  -- PhotoProjectionFilmEquipment
  -- TvOrVideoCamera

declaration enumeration AcquisitionMode:
  -- Purchase
  -- RentalOrLease

## CO attestation of the predominant scope of the requirement.
declaration enumeration RequirementScope:
  -- ProductSolution
  -- EnterpriseWideService
  -- MissionBasedService

## CO attestation of the fair opportunity exception relied on, if any.
declaration enumeration FairOpportunityException:
  -- NoException
  -- Urgency
  -- OnlyOneSource
  -- LogicalFollowOn
  -- MinimumGuarantee
  -- StatutoryAuthority
  -- Part6ExceptionDodNasaUscg
```

## Input structures (warrant boundary)

```catala-metadata
## Objective, verifiable order facts.
declaration structure OrderFacts:
  data order_value content money
  data order_date content date
  data placing_agency content AgencyCategory
  data regulatory_baseline content RegulatoryBaseline
  data target_category content SewpCategory
  data set_aside content SetAside
  data naics content OrderNaics
  data technical_area content TechnicalArea
  data product_subtype content ProductSubtype
  data acquisition_mode content AcquisitionMode
  data co_purchased_with_mainframe content boolean
  data holder_cumulative_obligations content money
  ## From NASA's Prime Contract Holder page; advisory only.
  data holder_max_order_limit content money

## Discretionary Contracting Officer judgments.
declaration structure CoAttestations:
  data predominant_scope content RequirementScope
  data value_added_services_amount content money
  data fair_opportunity_exception content FairOpportunityException
  data brand_name_peculiar content boolean
  data increases_scope_period_or_max_value content boolean
  data disclosure_compromises_security content boolean
```

## Output enumerations

```catala-metadata
declaration enumeration QuoteWindowDefault:
  -- FiveBusinessDays
  -- ThirtyDays

declaration enumeration ItvarStatus:
  -- NotApplicable
  -- WithinBand
  -- BelowBandUseManufacturingNaics
  -- AboveBandUseServiceNaics
  -- ServicesExceedOrderValue

declaration enumeration NmrStatus:
  -- NotApplicable
  -- ProvisionalIndividualWaiver
  -- ClassWaiver
  -- StandardNmrRequired
  -- NaicsMismatchWarning

## Waiver basis; each variant names the NAICS code it expects.
declaration enumeration WaiverBasis:
  -- NoWaiverBasis
  -- Individual541519Fn18
  -- Class334111
  -- Class334112
  -- Class334118
  -- Class334210
  -- Class333316

declaration enumeration FairOpportunityTier:
  -- MicroPurchase
  -- MptToSat
  -- SatToEnhanced
  -- Enhanced

declaration enumeration BrandNameJustification:
  -- NotRequired
  -- FileRationale
  -- FormalJustification

declaration enumeration ExceptionDocumentation:
  -- NotRequired
  -- ExemptSmallBusinessSetAside
  -- FileRationale
  -- FileRationaleWithFollowOnRelationship
  -- FormalJa

declaration enumeration JaApprover:
  -- NoApprovalRequired
  -- ContractingOfficer
  -- CompetitionAdvocate
  -- HeadOfProcuringActivity
  -- SeniorProcurementExecutive
```

## Policy citation codes

Catala has no string type, so every citation is a variant of this enumeration. The Python
display map in `src/sewp_compliance/citations.py` holds exactly one entry per variant.

```catala-metadata
declaration enumeration PolicyCitationCode:
  -- SewpOrderingPeriod
  -- SewpContractCeiling
  -- SewpHolderMaxOrderLimitAdvisory
  -- SewpCategoryAProducts
  -- SewpCategoryBServices
  -- SewpCategoryCSmallBusinessOnly
  -- SewpQuoteWindowCategoryA
  -- SewpQuoteWindowCategoryBC
  -- SewpNmrNotApplicable
  -- SewpNmrIndividualWaiverProvisional
  -- SewpNmrTechnicalAreaMismatch
  -- SewpNmrItComputerSystems
  -- SewpNmrItStorageWaiver
  -- SewpNmrStorageRentalLeaseExclusion
  -- SewpNmrNetworkingWaiver
  -- SewpNmrRouterCarveOut
  -- SewpNmrImagingWaiver
  -- SewpNmrPrinterCarveOut
  -- SewpNmrScannerExclusion
  -- SewpNmrPowerCablingWaiver
  -- SewpNmrAudioVideoWaiver
  -- SewpNmrPhotoProjectionCarveOut
  -- SewpNmrSecuritySensorWaiver
  -- SbaItvarFootnote18
  -- SbaNonmanufacturerRule
  -- SbaNmrServiceNaics
  -- SbaNmrRentalIsService
  -- SbaNmrSapExemption
  -- SbaClassWaiverList
  -- Sba125_6LimitationsOnSubcontracting
  -- Sba125_6f1LosSapExemption
  -- Far2_101Thresholds
  -- FarLimitationsOnSubcontracting
  -- Usc10_3406fProtests
  -- Usc41_4106fProtests
  -- Usc15_644rSetAsideOrders
  -- FarMicroPurchase
  -- FarFairConsiderationMptToSat
  -- FarFairNoticeAboveSat
  -- FarEnhancedAndDebriefing
  -- FarBrandNameJustification
  -- FarBrandNamePosting
  -- FarExceptionDocumentation
  -- FarJustificationAboveSat
  -- FarJaApproval
  -- FarJaPosting
  -- FarPostingSecurityException
  -- FarSetAsideExemption
  -- FarFairOpportunityExceptions
  -- FarOrderProtests
  -- Rfo16507_1MicroPurchase
  -- Rfo16507_3FairConsideration
  -- Rfo16507_4FairNotice
  -- Rfo16507_5Enhanced
  -- Rfo16507_7bBrandNameJustification
  -- Rfo16507_7c1BrandNamePosting
  -- Rfo16507_6d1ExceptionDocumentation
  -- Rfo16507_6d2Justification
  -- Rfo16507_6eJaApproval
  -- Rfo16507_6fJaPosting
  -- Rfo16507_6f4SecurityException
  -- Rfo16507_6cSetAsideExemption
  -- Rfo16507_6bExceptions
  -- Rfo16508OrderProtests
```

## Shared thresholds

The micro-purchase threshold (MPT) and simplified acquisition threshold (SAT) are used by the
fair opportunity, NMR, and Limitations on Subcontracting rules, so they are declared once here.
Other thresholds are declared once in the module that quotes them.

#### Source: FAR 2.101 (FAC 2025-06) — `sources/far/48-cfr-2.101-thresholds.xml`

Micro-purchase threshold means $15,000, except it means—

Simplified acquisition threshold means $350,000, except for—

#### Rule

The demo models the general thresholds only; the listed special-purpose exceptions (construction,
contingency operations, and similar) are out of scope.

```catala-metadata
declaration micro_purchase_threshold content money equals $15,000

declaration simplified_acquisition_threshold content money equals $350,000
```
