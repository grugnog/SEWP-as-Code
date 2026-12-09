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
| `holder_max_order_limit` | money | >= $0; from NASA's Prime Contract Holder page; advisory only (FR-013) |

### `CoAttestations` - discretionary CO judgments

| Field | Type | Notes |
|---|---|---|
| `predominant_scope` | `RequirementScope` | `ProductSolution` (includes A.1.21 product-based services), `EnterpriseWideService`, `MissionBasedService` |
| `value_added_services_amount` | money | >= $0; used only for NAICS 541519 fn 18 |
| `fair_opportunity_exception` | `FairOpportunityException` | `NoException`, `Urgency`, `OnlyOneSource`, `LogicalFollowOn`, `MinimumGuarantee`, `StatutoryAuthority` (valid only above SAT), `Part6ExceptionDodNasaUscg` (valid only for `Nasa`/`DodOrUscg`) |
| `brand_name_peculiar` | boolean | item peculiar to one manufacturer |
| `increases_scope_period_or_max_value` | boolean | |
| `disclosure_compromises_security` | boolean | suppresses J&A and brand-name posting (FAR 16.505(a)(4)(iii)(C), (b)(2)(ii)(D)(5)(i); RFO 16.507-6(f)(4), 16.507-7(c)(3)) |

### Product subtypes and their technical areas

| `ProductSubtype` | Valid in | Waiver basis (Category A set-aside) |
|---|---|---|
| `GeneralAreaProduct` | any area | area default (see NMR rules) |
| `LaptopOrTablet` | `ItComputerSystems` | `Class334111` |
| `Mainframe` | `ItComputerSystems` | `Class334111` |
| `MainframePeripheral` | `ItComputerSystems` | `Class334111` if co-purchased, else `NoWaiverBasis` |
| `AdpIoStorageOrSupport` | `ItComputerSystems` | `Class334112` (SBA list descriptor; NASA also lists 334111) |
| `RouterBridgeGateway` | `NetworkingAndCommunication` | `Class334210` |
| `ComputerPrinter` | `ImagingEquipment` | `Class334118` (inkjet, laser, plotter, multifunction, 3D printers) |
| `Scanner` | `ImagingEquipment` | `NoWaiverBasis` (excluded from NASA's individual waiver summary; not on SBA's 334118 list) |
| `PhotoProjectionFilmEquipment` | `AudioVideoEquipment` | `Class333316` |
| `TvOrVideoCamera` | `AudioVideoEquipment` | `Individual541519Fn18` |

## Output: `ComplianceDetermination`

| Field | Type | Rule (spec FR) |
|---|---|---|
| `overall_compliant` | boolean | no block: `inputs_valid` and `within_ordering_period` and `category_eligible` and ITVAR not violated and `contract_ceiling_ok` (FR-015); `exceeds_holder_max_order` does not block |
| `inputs_valid` | boolean | false if subtype not valid in area, Category A set-aside with `NoTechnicalArea`, services > order value, `StatutoryAuthority` with value <= $350,000, or `Part6ExceptionDodNasaUscg` with `Civilian` |
| `within_ordering_period` | boolean | `|2026-11-01| <= order_date <= |2036-10-31|` (FR-002) |
| `category_eligible` | boolean | FR-003 |
| `eligible_category` | `SewpCategory` | `CategoryA` for product scope; `CategoryB` for service scope targeting A, or targeting C while `Unrestricted`; otherwise the target (FR-003) |
| `default_quote_window` | `QuoteWindowDefault` | `FiveBusinessDays` for A, `ThirtyDays` for B/C; CO-adjustable (FR-004) |
| `itvar_status` | `ItvarStatus` | `NotApplicable`, `WithinBand`, `BelowBandUseManufacturingNaics`, `AboveBandUseServiceNaics`, `ServicesExceedOrderValue` (FR-005) |
| `limitations_on_subcontracting` | boolean | (`SmallBusiness` and value > $350,000) or `EightA`/`Sdvosb`/`HubZone`/`Wosb`/`Edwosb` at any value; `SmallBusiness` with $15,000 < value <= $350,000 cites the 125.6(f)(1) exemption (FR-006) |
| `nmr_status` | `NmrStatus` | `NotApplicable`, `ProvisionalIndividualWaiver` (pending SBA's signed determination), `ClassWaiver`, `StandardNmrRequired`, `NaicsMismatchWarning` (FR-007) |
| `nmr_waiver_basis` | `WaiverBasis` | `NoWaiverBasis`, `Individual541519Fn18`, `Class334111`, `Class334112`, `Class334118`, `Class334210`, `Class333316` (names expected NAICS) |
| `fair_opportunity_tier` | `FairOpportunityTier` | `MicroPurchase`, `MptToSat`, `SatToEnhanced`, `Enhanced` (FR-008) |
| `brand_name_justification` | `BrandNameJustification` | `NotRequired` (not attested or value <= $15,000), `FileRationale` ($15,000 < value <= $350,000), `FormalJustification` (above $350,000) (FR-009) |
| `brand_name_justification_with_solicitation` | boolean | brand-name attested, value > $40,000, and not `disclosure_compromises_security` (FR-009) |
| `exception_documentation` | `ExceptionDocumentation` | `NotRequired`, `ExemptSmallBusinessSetAside`, `FileRationale`, `FileRationaleWithFollowOnRelationship`, `FormalJa` (FR-010) |
| `ja_approver` | `JaApprover` | `NoApprovalRequired`, `ContractingOfficer`, `CompetitionAdvocate`, `HeadOfProcuringActivity`, `SeniorProcurementExecutive`; by value when `FormalJa` or brand-name `FormalJustification` (FR-009, FR-011) |
| `ja_posting_deadline` | duration | only for `FormalJa`: `14 day`; `30 day` for `Urgency`; `0 day` otherwise or when `disclosure_compromises_security` (FR-011) |
| `enhanced_debriefing_required` | boolean | value > $7,500,000 (FR-008) |
| `gao_protest_jurisdiction` | boolean | FR-012 |
| `contract_ceiling_ok` | boolean | cumulative + value <= $20,000,000,000 (FR-013; blocks when false) |
| `exceeds_holder_max_order` | boolean | value > `holder_max_order_limit` (FR-013; advisory, never blocks) |
| `citations` | list of `PolicyCitationCode` | concatenation of every module's citations (FR-014) |

## Decision rules (precedence)

Thresholds use strict "above" (`>`). MPT $15,000; brand-name $40,000; SAT $350,000; J&A CO cap
$900,000; enhanced $7,500,000; protest $10,000,000 civilian (41 U.S.C. 4106(f)) / $35,000,000
NASA-DoD-USCG (10 U.S.C. 3406(f), under both baselines); CA cap $20,000,000; HPA cap $90,000,000
civilian / $150,000,000 NASA-DoD-USCG; ceiling $20,000,000,000.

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
   by subtype carve-outs. Area defaults: `ItComputerSystems` -> `NoWaiverBasis`; all other areas
   -> `Individual541519Fn18`. Carve-outs follow SBA class waiver list descriptors.
3. Exception to 2 -> `NotApplicable` (13 CFR 121.406): `RentalOrLease` in any area ((b)(4); in
   `ItStorageSystems` also cite the SEWP rental/lease exclusion); `naics = OtherServiceNaics`
   ((b)(3)); `SmallBusiness` set-aside with $15,000 < value <= $350,000 ((c)).
4. Status from basis: `NoWaiverBasis` -> `StandardNmrRequired`; basis NAICS = order NAICS ->
   `ProvisionalIndividualWaiver`/`ClassWaiver`; otherwise `NaicsMismatchWarning`.

### Fair opportunity (`Fair_opportunity`)

1. Tier by value thresholds; `enhanced_debriefing_required` above $7.5M.
2. Exception documentation: base `NotRequired`; exception attested -> by tier (MicroPurchase:
   `NotRequired`; MptToSat: `FileRationale`, or `FileRationaleWithFollowOnRelationship` for
   `LogicalFollowOn`; above SAT: `FormalJa`); exception to all: set-aside ->
   `ExemptSmallBusinessSetAside`.
3. Brand name: justification level by tier when attested (no contract-level justification is
   assumed; unverified, see research R11); posting above $40,000 unless security-exempt.
4. Approver when `FormalJa` or brand-name `FormalJustification`; posting only for `FormalJa`
   and not security-exempt.
5. Protest: base by agency threshold; exception: `increases_scope_period_or_max_value` -> true.
6. Citations: each finding has a FAR variant (base) and an RFO variant (exception when
   `regulatory_baseline = NasaRfoPart16Deviation`).

## `PolicyCitationCode` (initial set)

Every variant maps to a quoted passage in a file indexed by `sources/README.md`.

| Group | Variants (regime) |
|---|---|
| SEWP VI policy | `SewpOrderingPeriod`, `SewpContractCeiling`, `SewpHolderMaxOrderLimitAdvisory`, `SewpCategoryAProducts`, `SewpCategoryBServices`, `SewpCategoryCSmallBusinessOnly`, `SewpQuoteWindowCategoryA`, `SewpQuoteWindowCategoryBC`, `SewpNmrNotApplicable`, `SewpNmrIndividualWaiverProvisional`, `SewpNmrTechnicalAreaMismatch`, `SewpNmrItComputerSystems`, `SewpNmrItStorageWaiver`, `SewpNmrStorageRentalLeaseExclusion`, `SewpNmrNetworkingWaiver`, `SewpNmrRouterCarveOut`, `SewpNmrImagingWaiver`, `SewpNmrPrinterCarveOut`, `SewpNmrScannerExclusion`, `SewpNmrPowerCablingWaiver`, `SewpNmrAudioVideoWaiver`, `SewpNmrPhotoProjectionCarveOut`, `SewpNmrSecuritySensorWaiver` |
| SBA (13 CFR; class waiver list) | `SbaItvarFootnote18`, `SbaNonmanufacturerRule`, `SbaNmrServiceNaics`, `SbaNmrRentalIsService`, `SbaNmrSapExemption`, `SbaClassWaiverList`, `Sba125_6LimitationsOnSubcontracting`, `Sba125_6f1LosSapExemption` |
| FAR (non-Part 16) | `Far2_101Thresholds`, `FarLimitationsOnSubcontracting` (19.507(e)(1); 52.219-14) |
| U.S. Code | `Usc10_3406fProtests`, `Usc41_4106fProtests`, `Usc15_644rSetAsideOrders` |
| eCFR FAR 16.505 | `FarMicroPurchase`, `FarFairConsiderationMptToSat`, `FarFairNoticeAboveSat`, `FarEnhancedAndDebriefing`, `FarBrandNameJustification`, `FarBrandNamePosting`, `FarExceptionDocumentation`, `FarJustificationAboveSat`, `FarJaApproval`, `FarJaPosting`, `FarPostingSecurityException`, `FarSetAsideExemption`, `FarFairOpportunityExceptions`, `FarOrderProtests` |
| NASA RFO PCD 25-53B | `Rfo16507_1MicroPurchase`, `Rfo16507_3FairConsideration`, `Rfo16507_4FairNotice`, `Rfo16507_5Enhanced`, `Rfo16507_7bBrandNameJustification`, `Rfo16507_7c1BrandNamePosting`, `Rfo16507_6d1ExceptionDocumentation`, `Rfo16507_6d2Justification`, `Rfo16507_6eJaApproval`, `Rfo16507_6fJaPosting`, `Rfo16507_6f4SecurityException`, `Rfo16507_6cSetAsideExemption`, `Rfo16507_6bExceptions`, `Rfo16508OrderProtests` |

SEWP VI code sources (Terms and Conditions = `sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md`;
program page = `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`):
`SewpOrderingPeriod` = program page, Contract Effective Dates (label "per NASA program page");
`SewpContractCeiling` = A.1.12, GSFC 52.216-92(a)-(b); `SewpHolderMaxOrderLimitAdvisory` =
A.1.10, FAR 52.216-19(b)(2) and (d), with the program page's Contract Ceiling & Order Limits;
`SewpCategoryAProducts` = A.1.2 Category A and A.1.21; `SewpCategoryBServices` = A.1.2
Category B; `SewpCategoryCSmallBusinessOnly` = A.1.2 Category C, Group C1; quote-window and
`SewpNmr*` codes = program page.

Section mapping for renamed or split codes: `SbaNmrSapExemption` = 13 CFR 121.406(c);
`Sba125_6f1LosSapExemption` = 13 CFR 125.6(f)(1); `FarSetAsideExemption` = 16.505(b)(2)(i)(F),
(b)(2)(ii), (b)(2)(ii)(D)(5)(ii); `FarBrandNameJustification` = 16.505(a)(4)(i)-(ii);
`FarBrandNamePosting` = 16.505(a)(4)(iii)(A); `FarPostingSecurityException` =
16.505(a)(4)(iii)(C), (b)(2)(ii)(D)(5)(i); `Rfo16507_6f4SecurityException` = RFO 16.507-6(f)(4),
16.507-7(c)(3); `FarFairOpportunityExceptions` = 16.505(b)(2)(i) and
`Rfo16507_6bExceptions` = RFO 16.507-6(b) (cited when the selected exception is not available for
the order, making inputs invalid); `FarOrderProtests` = 16.505(a)(10), always paired with the applicable U.S. Code
protest code.

The display map in `src/sewp_compliance/citations.py` MUST contain exactly one entry per variant
(checked by a test that compares it with the generated enum).
