# Phase 1 Data Model: SEWP VI Order Compliance Validator (Demo)

All types are declared in `src/catala/types.catala_en.md` (`> Module Types`). Catala names are
shown; JSON uses the same field names in `snake_case` and enum variant names verbatim (see
[contracts/openapi.yaml](contracts/openapi.yaml)). No string fields, no recursive types.

## Inputs (warrant boundary: two disjoint structures)

### `OrderFacts` - objective, verifiable

| Field | Type | Notes |
|---|---|---|
| `order_value` | money | >= $0 |
| `order_date` | date | |
| `placing_agency` | `AgencyCategory` | `Nasa`, `DodOrUscg`, `Civilian` |
| `regulatory_baseline` | `RegulatoryBaseline` | `EcfrFar16505`, `NasaRfoPart16Deviation` |
| `target_category` | `SewpCategory` | `CategoryA`, `CategoryB`, `CategoryC` |
| `set_aside` | `SetAside` | `Unrestricted`, `SmallBusiness`, `EightA`, `Sdvosb`, `HubZone`, `Wosb`, `Edwosb` |
| `naics` | `OrderNaics` | `Naics541519Fn18`, `Naics334111`, `Naics334112`, `Naics334118`, `Naics334210`, `Naics333316`, `OtherManufacturingNaics`, `OtherServiceNaics` |
| `technical_area` | `TechnicalArea` | `NoTechnicalArea`, `ItComputerSystems`, `ItStorageSystems`, `NetworkingAndCommunication`, `ImagingEquipment`, `ItPowerAndCabling`, `AudioVideoEquipment`, `SecurityAndSensor` |
| `product_subtype` | `ProductSubtype` | see subtype table below |
| `acquisition_mode` | `AcquisitionMode` | `Purchase`, `RentalOrLease` |
| `co_purchased_with_mainframe` | boolean | only meaningful for `MainframePeripheral` |
| `holder_cumulative_obligations` | money | >= $0 |
| `holder_max_order_limit` | money | >= $0 |

### `CoAttestations` - discretionary CO judgments

| Field | Type | Notes |
|---|---|---|
| `predominant_scope` | `RequirementScope` | `ProductSolution`, `EnterpriseWideService`, `MissionBasedService` |
| `value_added_services_amount` | money | >= $0; used only for NAICS 541519 fn 18 |
| `fair_opportunity_exception` | `FairOpportunityException` | `NoException`, `Urgency`, `OnlyOneSource`, `LogicalFollowOn`, `MinimumGuarantee`, `StatutoryAuthority` |
| `brand_name_peculiar` | boolean | item peculiar to one manufacturer |
| `increases_scope_period_or_max_value` | boolean | |

### Product subtypes and their technical areas

| `ProductSubtype` | Valid in | Waiver basis (Category A set-aside) |
|---|---|---|
| `GeneralAreaProduct` | any area | area default (see NMR rules) |
| `LaptopOrTablet` | `ItComputerSystems` | `Class334111` |
| `Mainframe` | `ItComputerSystems` | `Class334111` |
| `MainframePeripheral` | `ItComputerSystems` | `Class334111` if co-purchased, else `NoWaiverBasis` |
| `AdpIoStorageOrSupport` | `ItComputerSystems` | `Class334112` |
| `RouterBridgeGateway` | `NetworkingAndCommunication` | `Class334210` |
| `PrinterOrScanner` | `ImagingEquipment` | `Class334118` |
| `PhotoProjectionFilmEquipment` | `AudioVideoEquipment` | `Class333316` |
| `TvOrVideoCamera` | `AudioVideoEquipment` | `Individual541519Fn18` |

## Output: `ComplianceDetermination`

| Field | Type | Rule (spec FR) |
|---|---|---|
| `overall_compliant` | boolean | no block: `inputs_valid` and `within_ordering_period` and `category_eligible` and ITVAR not violated and `ceiling_ok` (FR-015) |
| `inputs_valid` | boolean | false if subtype not valid in area, Category A set-aside with `NoTechnicalArea`, or services > order value |
| `within_ordering_period` | boolean | `|2026-11-01| <= order_date <= |2036-10-31|` (FR-002) |
| `category_eligible` | boolean | FR-003 |
| `eligible_category` | `SewpCategory` | `CategoryA` for product scope; `CategoryB` for service scope targeting A, or targeting C while `Unrestricted`; otherwise the target (FR-003) |
| `quote_window_has_default` | boolean | false for Category A, true for B/C (FR-004) |
| `default_quote_window` | duration | `30 day` for B/C, `0 day` for A |
| `itvar_status` | `ItvarStatus` | `NotApplicable`, `WithinBand`, `BelowBandUseManufacturingNaics`, `AboveBandUseServiceNaics`, `ServicesExceedOrderValue` (FR-005) |
| `limitations_on_subcontracting` | boolean | set-aside and value > $350,000 (FR-006) |
| `nmr_status` | `NmrStatus` | `NotApplicable`, `IndividualWaiver`, `ClassWaiver`, `StandardNmrRequired`, `NaicsMismatchWarning` (FR-007) |
| `nmr_waiver_basis` | `WaiverBasis` | `NoWaiverBasis`, `Individual541519Fn18`, `Class334111`, `Class334112`, `Class334118`, `Class334210`, `Class333316` (names expected NAICS) |
| `fair_opportunity_tier` | `FairOpportunityTier` | `MicroPurchase`, `MptToSat`, `SatToEnhanced`, `Enhanced` (FR-008) |
| `brand_name_justification_with_solicitation` | boolean | brand-name attested and value > $40,000 (FR-009) |
| `exception_documentation` | `ExceptionDocumentation` | `NotRequired`, `ExemptSmallBusinessSetAside`, `FileRationale`, `FileRationaleWithFollowOnRelationship`, `FormalJa` (FR-010) |
| `ja_approver` | `JaApprover` | `NoApprovalRequired`, `ContractingOfficer`, `CompetitionAdvocate`, `HeadOfProcuringActivity`, `SeniorProcurementExecutive` (FR-011) |
| `ja_posting_deadline` | duration | `0 day` none; `14 day`; `30 day` for `Urgency` (FR-011) |
| `enhanced_debriefing_required` | boolean | value > $7,500,000 (FR-008) |
| `gao_protest_jurisdiction` | boolean | FR-012 |
| `ceiling_ok` | boolean | value <= holder limit and cumulative + value <= $20,000,000,000 (FR-013) |
| `citations` | list of `PolicyCitationCode` | concatenation of every module's citations (FR-014) |

## Decision rules (precedence)

Thresholds use strict "above" (`>`). MPT $15,000; brand-name $40,000; SAT $350,000; J&A CO cap
$900,000; enhanced $7,500,000; protest $10,000,000 civilian / $25,000,000 NASA-DoD-USCG; CA cap
$20,000,000; HPA cap $90,000,000 civilian / $150,000,000 NASA-DoD-USCG; ceiling $20,000,000,000.

### Category routing (`Category_routing`)

1. Base: eligible.
2. Exception: `ProductSolution` with target B or C, or service scope with target A -> not eligible.
3. Exception (service scope, target C, `Unrestricted`) -> not eligible, `eligible_category =
   CategoryB`.

### ITVAR (`Category_routing`)

1. Base: `NotApplicable`.
2. Exception: `naics = Naics541519Fn18` and `order_value > $0` -> by ratio `r`:
   `r < 0.15` Below, `r > 0.50` Above, else `WithinBand`.
3. Exception to 2: services > order value -> `ServicesExceedOrderValue`.

### NMR (`Nmr_waivers`)

1. Base: `NotApplicable` (unrestricted, or target B/C).
2. Exception (Category A and set-aside): derive `nmr_waiver_basis` from area default, overridden
   by subtype carve-outs, then `StorageRentalOrLease` (`ItStorageSystems` + `RentalOrLease`) ->
   `NoWaiverBasis`. Area defaults: `ItComputerSystems` -> `NoWaiverBasis`; all other areas ->
   `Individual541519Fn18`.
3. Status from basis: `NoWaiverBasis` -> `StandardNmrRequired`; basis NAICS = order NAICS ->
   `IndividualWaiver`/`ClassWaiver`; otherwise `NaicsMismatchWarning`.

### Fair opportunity (`Fair_opportunity`)

1. Tier by value thresholds; `enhanced_debriefing_required` above $7.5M.
2. Exception documentation: base `NotRequired`; exception attested -> by tier (MicroPurchase:
   `NotRequired`; MptToSat: `FileRationale`, or `FileRationaleWithFollowOnRelationship` for
   `LogicalFollowOn`; above SAT: `FormalJa`); exception to all: set-aside ->
   `ExemptSmallBusinessSetAside`.
3. Approver and posting only when `FormalJa`.
4. Protest: base by agency threshold; exception: `increases_scope_period_or_max_value` -> true.
5. Citations: each finding has a FAR variant (base) and an RFO variant (exception when
   `regulatory_baseline = NasaRfoPart16Deviation`).

## `PolicyCitationCode` (initial set)

| Group | Variants (regime) |
|---|---|
| SEWP VI policy | `SewpOrderingPeriod`, `SewpContractCeiling`, `SewpHolderMaxOrderLimit`, `SewpCategoryAProducts`, `SewpCategoryBServices`, `SewpCategoryCSmallBusinessOnly`, `SewpQuoteWindowCategoryA`, `SewpQuoteWindowCategoryBC`, `SewpNmrNotApplicable`, `SewpNmrTechnicalAreaMismatch`, `SewpNmrItComputerSystems`, `SewpNmrItStorageWaiver`, `SewpNmrStorageRentalLeaseExclusion`, `SewpNmrNetworkingWaiver`, `SewpNmrRouterCarveOut`, `SewpNmrImagingWaiver`, `SewpNmrPrinterCarveOut`, `SewpNmrPowerCablingWaiver`, `SewpNmrAudioVideoWaiver`, `SewpNmrPhotoProjectionCarveOut`, `SewpNmrSecuritySensorWaiver` |
| SBA 13 CFR 121 | `SbaItvarFootnote18`, `SbaNonmanufacturerRule` |
| FAR (non-Part 16) | `Far52219_14LimitationsOnSubcontracting` |
| eCFR FAR 16.505 | `FarMicroPurchase`, `FarFairConsiderationMptToSat`, `FarFairNoticeAboveSat`, `FarEnhancedAndDebriefing`, `FarBrandName`, `FarExceptionDocumentation`, `FarJustificationAboveSat`, `FarJaApproval`, `FarJaPosting`, `FarSetAsideExemption`, `FarOrderProtests` |
| NASA RFO PCD 25-53B | `Rfo16507_1MicroPurchase`, `Rfo16507_3FairConsideration`, `Rfo16507_4FairNotice`, `Rfo16507_5Enhanced`, `Rfo16507_7BrandName`, `Rfo16507_3ExceptionDocumentation`, `Rfo16507_6Justification`, `Rfo16507_6eJaApproval`, `Rfo16507_6fJaPosting`, `Rfo16507_6SetAsideExemption`, `Rfo16508OrderProtests` |

The display map in `src/sewp_compliance/citations.py` MUST contain exactly one entry per variant
(checked by a test that compares it with the generated enum).
