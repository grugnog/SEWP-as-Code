# Category A nonmanufacturer rule (NMR) waivers

> Module Nmr_waivers

> Using Types

Determines whether the nonmanufacturer rule applies to a SEWP VI Category A order and, if so,
which waiver basis covers it. The SBA class waiver list governs where NASA's program-page summary
differs from it (research R12). Results resting on NASA's summary of SBA's individual waiver
are provisional until SBA's signed determination is collected (research R13).

```catala-metadata
declaration scope EvaluateNmr:
  input facts content Types.OrderFacts
  output nmr_waiver_basis content Types.WaiverBasis
  output nmr_status content Types.NmrStatus
  output nmr_inputs_valid content boolean
  output citations content list of Types.PolicyCitationCode
  internal nmr_applies content boolean
  internal area_basis content Types.WaiverBasis
  internal subtype_basis content Types.WaiverBasis
  internal basis_matches_naics content boolean
  internal subtype_in_area content boolean
  internal service_naics_exempt content boolean
  internal rental_exempt content boolean
  internal sap_exempt content boolean
  internal area_citation content list of Types.PolicyCitationCode
  internal subtype_citation content list of Types.PolicyCitationCode
  internal status_citation content list of Types.PolicyCitationCode
  internal not_applicable_citation content list of Types.PolicyCitationCode
  internal validity_citation content list of Types.PolicyCitationCode
```

## When the nonmanufacturer rule applies

#### Source: 13 CFR 121.406(a) — `sources/sba/13-cfr-121.406.xml`

(a) General. In order to qualify as a small business concern for a small business set-aside, service-disabled veteran-owned small business set-aside or sole source contract, HUBZone set-aside or sole source contract, WOSB or EDWOSB set-aside or sole source contract, 8(a) set-aside or sole source contract, partial set-aside, or set aside of an order against a multiple award contract to provide manufactured products or other supply items, an offeror must either:

#### Source: SEWP VI program page, Non-Manufacturer Rule — `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`

SEWP VI operates under specific non-manufacturer (NMR) waivers that cover most, but not all, products in Category A. Below is the list of Category A Scope technical areas that have an affiliated waiver:

#### Rule

The rule is evaluated only for set-aside orders in Category A; unrestricted orders and
Category B and C (service) orders are not subject to it.

```catala
scope EvaluateNmr:
  label base_applies
  definition nmr_applies equals
    (facts.target_category with pattern Types.SewpCategory.CategoryA)
    and not (facts.set_aside with pattern Types.SetAside.Unrestricted)
```

#### Source: 13 CFR 121.406(b)(3) — `sources/sba/13-cfr-121.406.xml`

(3) The nonmanufacturer rule applies only to procurements that have been assigned a manufacturing or supply NAICS code, or the Information Technology Value Added Resellers (ITVAR) exception to NAICS code 541519. The nonmanufacturer rule does not apply to contracts that have been assigned a service (except for the ITVAR exception to NAICS code 541519), construction, or specialty trade construction NAICS code.

```catala
scope EvaluateNmr:
  definition service_naics_exempt equals
    facts.naics with pattern Types.OrderNaics.OtherServiceNaics
```

#### Source: 13 CFR 121.406(b)(4) — `sources/sba/13-cfr-121.406.xml`

The rental of an item(s) is a service and should be treated as such in the application of the nonmanufacturer rule and the limitation on subcontracting.

#### Source: SEWP VI program page, IT Storage Systems — `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18 except for renting/leasing storage systems.

```catala
scope EvaluateNmr:
  definition rental_exempt equals
    facts.acquisition_mode with pattern Types.AcquisitionMode.RentalOrLease
```

#### Source: 13 CFR 121.406(c) — `sources/sba/13-cfr-121.406.xml`

(c) The limitations on subcontracting (performance of work) requirements, the ostensible subcontracting rule, and the nonmanufacturer rule do not apply to small business set-aside acquisitions with an estimated value between the micro-purchase threshold and the simplified acquisition threshold (as both terms are defined in the FAR at 48 CFR 2.101).

#### Rule

"Between" is read as above the MPT and at or below the SAT, matching 13 CFR 125.6(f)(1). The
exemption covers only the small business set-aside, not 8(a), SDVOSB, HUBZone, WOSB, or EDWOSB.

```catala
scope EvaluateNmr:
  definition sap_exempt equals
    (facts.set_aside with pattern Types.SetAside.SmallBusiness)
    and facts.order_value > Types.micro_purchase_threshold
    and facts.order_value <= Types.simplified_acquisition_threshold

  exception base_applies
  definition nmr_applies
  under condition service_naics_exempt or rental_exempt or sap_exempt
  consequence equals false

  definition not_applicable_citation equals
    (if not (facts.target_category with pattern Types.SewpCategory.CategoryA)
        or (facts.set_aside with pattern Types.SetAside.Unrestricted)
     then [Types.PolicyCitationCode.SewpNmrNotApplicable;
           Types.PolicyCitationCode.SbaNonmanufacturerRule]
     else [])
    ++ (if service_naics_exempt
        then [Types.PolicyCitationCode.SbaNmrServiceNaics] else [])
    ++ (if rental_exempt
        then [Types.PolicyCitationCode.SbaNmrRentalIsService]
             ++ (if facts.technical_area with pattern Types.TechnicalArea.ItStorageSystems
                 then [Types.PolicyCitationCode.SewpNmrStorageRentalLeaseExclusion]
                 else [])
        else [])
    ++ (if sap_exempt then [Types.PolicyCitationCode.SbaNmrSapExemption] else [])
```

## Waiver basis by technical area

#### Source: SEWP VI program page, Non-Manufacturer Rule — `sources/nasa-sewp/sewp-vi-nasa-public-extracts-2026-12-09.md`

IT Computer Systems/Computer Facilities:

Technology within this Technical Area have an NMR class waiver utilizing NAICS 334111 for commercial off-the-shelf laptops and tablets; mainframe computers and peripherals when the peripheral equipment is purchased with a mainframe computer, Automated Data Processing (ADP) Input/Output and Storage Devices, and ASP storage supplies and ASP storage equipment and NAICS 334112 for Automated Data Processing (ADP) Input/Output and Storage Devices, Support Equipment and Supplies.

IT Storage Systems:

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18 except for renting/leasing storage systems.

Networking and Communication Equipment:

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18 except for data communications equipment, such as routers, bridges, and gateways, which are covered by an NMR Class Waiver utilizing NAICS 334210.

Imaging Equipment and Supporting Technology:

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18 except for inkjet printers, laser printers, plotter printers, multi-function printers, scanners and 3D printers since an NMR Class Waiver exists utilizing NAICS 334118.

IT Power and Cabling Equipment:

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18.

Audio/Video Equipment:

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18 except for photographic and photocopying equipment such as cameras (except television and video), projectors, film developing equipment, photocopying equipment, and microfilm equipment since an NMR Class Waiver exists utilizing NAICS 333316.

Security and Sensor Equipment:

An individual NMR Waiver applies to offerings under this Technical Area utilizing NAICS 541519- footnote 18.

#### Rule

The area default applies to `GeneralAreaProduct`. IT Computer Systems has no area-wide waiver:
only the subtypes covered by an SBA class waiver have a basis. Individual-waiver results are
provisional (research R13).

```catala
scope EvaluateNmr:
  definition area_basis equals
    match facts.technical_area with pattern
    -- NoTechnicalArea: Types.WaiverBasis.NoWaiverBasis
    -- ItComputerSystems: Types.WaiverBasis.NoWaiverBasis
    -- anything: Types.WaiverBasis.Individual541519Fn18

  definition area_citation equals
    match facts.technical_area with pattern
    -- NoTechnicalArea: []
    -- ItComputerSystems: [Types.PolicyCitationCode.SewpNmrItComputerSystems]
    -- ItStorageSystems: [Types.PolicyCitationCode.SewpNmrItStorageWaiver]
    -- NetworkingAndCommunication: [Types.PolicyCitationCode.SewpNmrNetworkingWaiver]
    -- ImagingEquipment: [Types.PolicyCitationCode.SewpNmrImagingWaiver]
    -- ItPowerAndCabling: [Types.PolicyCitationCode.SewpNmrPowerCablingWaiver]
    -- AudioVideoEquipment: [Types.PolicyCitationCode.SewpNmrAudioVideoWaiver]
    -- SecurityAndSensor: [Types.PolicyCitationCode.SewpNmrSecuritySensorWaiver]
```

## Subtype carve-outs (SBA class waivers)

#### Source: SBA NMR Class Waiver List, June 2022 — `sources/sba/nmr-class-waiver-list-2022-06.md`

334111 | Mainframe Computers and Peripherals Manufacturing. THIS WAIVER COVERS ONLY PERPHIRAL EQUIPMENT WHEN PURCHASING A MAINFRAME COMPUTER

334111 | Commercially available off-the-shelf laptop and tablet computers.

334112 | Automated Data Processing (ADP) Input/Output and Storage Devices

334112 | ADP Support Equipment

334112 | ADP Supplies

334118 | Printers, Computer, Manufacturing

334210 | Data Communications Equipment (e.g., Bridges, Gateways, Routers) Manufacturing

333316 | Photographic and Photocopying Equipment Manufacturing. Note: Such as Cameras (Except Television and Video), Projectors, Film Developing Equipment, Photocopying Equipment, And Microfilm Equipment.

#### Rule

Where NASA's summary and SBA's list differ, the SBA list governs (research R12): ADP
input/output, storage, and support items take 334112; scanners are not on the 334118 list and
NASA's summary excludes them from the individual waiver, so they have no waiver basis (fail
closed). Television and video cameras are excluded from the 333316 waiver and fall back to the
individual waiver.

```catala
scope EvaluateNmr:
  definition subtype_basis equals
    match facts.product_subtype with pattern
    -- GeneralAreaProduct: area_basis
    -- LaptopOrTablet: Types.WaiverBasis.Class334111
    -- Mainframe: Types.WaiverBasis.Class334111
    -- MainframePeripheral:
      if facts.co_purchased_with_mainframe
      then Types.WaiverBasis.Class334111
      else Types.WaiverBasis.NoWaiverBasis
    -- AdpIoStorageOrSupport: Types.WaiverBasis.Class334112
    -- RouterBridgeGateway: Types.WaiverBasis.Class334210
    -- ComputerPrinter: Types.WaiverBasis.Class334118
    -- Scanner: Types.WaiverBasis.NoWaiverBasis
    -- PhotoProjectionFilmEquipment: Types.WaiverBasis.Class333316
    -- TvOrVideoCamera: Types.WaiverBasis.Individual541519Fn18

  definition subtype_citation equals
    match facts.product_subtype with pattern
    -- GeneralAreaProduct: []
    -- LaptopOrTablet: [Types.PolicyCitationCode.SbaClassWaiverList]
    -- Mainframe: [Types.PolicyCitationCode.SbaClassWaiverList]
    -- MainframePeripheral: [Types.PolicyCitationCode.SbaClassWaiverList]
    -- AdpIoStorageOrSupport: [Types.PolicyCitationCode.SbaClassWaiverList]
    -- RouterBridgeGateway:
      [Types.PolicyCitationCode.SewpNmrRouterCarveOut;
       Types.PolicyCitationCode.SbaClassWaiverList]
    -- ComputerPrinter:
      [Types.PolicyCitationCode.SewpNmrPrinterCarveOut;
       Types.PolicyCitationCode.SbaClassWaiverList]
    -- Scanner: [Types.PolicyCitationCode.SewpNmrScannerExclusion]
    -- PhotoProjectionFilmEquipment:
      [Types.PolicyCitationCode.SewpNmrPhotoProjectionCarveOut;
       Types.PolicyCitationCode.SbaClassWaiverList]
    -- TvOrVideoCamera: [Types.PolicyCitationCode.SewpNmrPhotoProjectionCarveOut]

  label base_basis
  definition nmr_waiver_basis equals Types.WaiverBasis.NoWaiverBasis

  exception base_basis
  definition nmr_waiver_basis
  under condition nmr_applies
  consequence equals subtype_basis
```

## Status from the waiver basis

#### Source: 13 CFR 121.406(b)(5)-(6) — `sources/sba/13-cfr-121.406.xml`

(5) The Administrator or designee may waive the requirement set forth in paragraph (b)(1)(iv) of this section under the following two circumstances:

(6) The two waiver possibilities identified in paragraph (b)(5) of this section are called “individual” and “class” waivers respectively, and the procedures for requesting and granting them are contained in § 121.1204.

#### Source: 13 CFR 121.201, footnote 18 — `sources/sba/13-cfr-121.201-footnote-18.xml`

In addition, the offeror must comply with the manufacturing performance requirements, or comply with the non-manufacturer rule by supplying the products of small business concerns, unless SBA has issued a class or contract specific waiver of the non-manufacturer rule.

#### Rule

Each waiver basis names the NAICS code it requires. A basis whose NAICS differs from the order's
NAICS is reported as a mismatch rather than accepted.

```catala
scope EvaluateNmr:
  definition basis_matches_naics equals
    match nmr_waiver_basis with pattern
    -- NoWaiverBasis: false
    -- Individual541519Fn18: facts.naics with pattern Types.OrderNaics.Naics541519Fn18
    -- Class334111: facts.naics with pattern Types.OrderNaics.Naics334111
    -- Class334112: facts.naics with pattern Types.OrderNaics.Naics334112
    -- Class334118: facts.naics with pattern Types.OrderNaics.Naics334118
    -- Class334210: facts.naics with pattern Types.OrderNaics.Naics334210
    -- Class333316: facts.naics with pattern Types.OrderNaics.Naics333316

  label base_status
  definition nmr_status equals Types.NmrStatus.NotApplicable

  label applicable_status
  exception base_status
  definition nmr_status
  under condition nmr_applies
  consequence equals
    if nmr_waiver_basis with pattern Types.WaiverBasis.NoWaiverBasis
    then Types.NmrStatus.StandardNmrRequired
    else if not basis_matches_naics
    then Types.NmrStatus.NaicsMismatchWarning
    else if nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
    then Types.NmrStatus.ProvisionalIndividualWaiver
    else Types.NmrStatus.ClassWaiver

  definition status_citation equals
    match nmr_status with pattern
    -- Types.NmrStatus.NotApplicable: []
    -- Types.NmrStatus.StandardNmrRequired: [Types.PolicyCitationCode.SbaNonmanufacturerRule]
    -- Types.NmrStatus.ProvisionalIndividualWaiver:
      [Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional]
    -- Types.NmrStatus.ClassWaiver: []
    -- Types.NmrStatus.NaicsMismatchWarning:
      if nmr_waiver_basis with pattern Types.WaiverBasis.Individual541519Fn18
      then [Types.PolicyCitationCode.SewpNmrIndividualWaiverProvisional]
      else []
```

## Input validity

#### Source: SEWP VI Terms and Conditions A.1.2, Category A — `sources/nasa-sewp/sewp-vi-terms-and-conditions-excerpts-2026-12-09.md`

Category A- ITC/AV Solutions (Information Technology, Communication and Audio Visual) – NAICS 541519e (footnote 18)- IT Value Added Reseller

#### Rule

The waiver matrix is defined per technical area, so a Category A set-aside order must name one,
and each carve-out subtype belongs to exactly one area. Invalid combinations block the order.

```catala
scope EvaluateNmr:
  definition subtype_in_area equals
    match facts.product_subtype with pattern
    -- GeneralAreaProduct: true
    -- LaptopOrTablet:
      facts.technical_area with pattern Types.TechnicalArea.ItComputerSystems
    -- Mainframe:
      facts.technical_area with pattern Types.TechnicalArea.ItComputerSystems
    -- MainframePeripheral:
      facts.technical_area with pattern Types.TechnicalArea.ItComputerSystems
    -- AdpIoStorageOrSupport:
      facts.technical_area with pattern Types.TechnicalArea.ItComputerSystems
    -- RouterBridgeGateway:
      facts.technical_area with pattern Types.TechnicalArea.NetworkingAndCommunication
    -- ComputerPrinter:
      facts.technical_area with pattern Types.TechnicalArea.ImagingEquipment
    -- Scanner:
      facts.technical_area with pattern Types.TechnicalArea.ImagingEquipment
    -- PhotoProjectionFilmEquipment:
      facts.technical_area with pattern Types.TechnicalArea.AudioVideoEquipment
    -- TvOrVideoCamera:
      facts.technical_area with pattern Types.TechnicalArea.AudioVideoEquipment

  definition nmr_inputs_valid equals
    subtype_in_area
    and not (
      (facts.target_category with pattern Types.SewpCategory.CategoryA)
      and not (facts.set_aside with pattern Types.SetAside.Unrestricted)
      and (facts.technical_area with pattern Types.TechnicalArea.NoTechnicalArea))

  definition validity_citation equals
    if nmr_inputs_valid then []
    else [Types.PolicyCitationCode.SewpNmrTechnicalAreaMismatch;
          Types.PolicyCitationCode.SewpCategoryAProducts]
```

## Citations

```catala
scope EvaluateNmr:
  definition citations equals
    validity_citation
    ++ (if nmr_applies
        then area_citation ++ subtype_citation ++ status_citation
        else not_applicable_citation)
```
