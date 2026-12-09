"""Static display map for PolicyCitationCode variants.

One entry per variant of the Catala enumeration ``Types.PolicyCitationCode``. The map is data
only: it never decides whether a citation applies, it only describes it.
"""

SEWP = "SEWP_VI_POLICY"
SBA = "SBA"
FAR = "ECFR_FAR"
RFO = "NASA_RFO_PCD_25_53B"
USC = "US_CODE"

_TC = "SEWP VI Terms and Conditions"
_PP = "SEWP VI program page"

CITATIONS: dict[str, tuple[str, str, str]] = {
    # SEWP VI policy
    "SewpOrderingPeriod": (SEWP, f"{_PP}, Contract Effective Dates",
                           "Ordering period Nov 1, 2026 - Oct 31, 2036 (per NASA program page)"),
    "SewpContractCeiling": (SEWP, f"{_TC} A.1.12, GSFC 52.216-92(a)-(b)",
                            "Contract maximum ordering value of $20 billion"),
    "SewpHolderMaxOrderLimitAdvisory": (
        SEWP, f"{_TC} A.1.10, FAR 52.216-19(b)(2), (d)",
        "Order exceeds the holder's maximum order; holder may return it within 7 days"),
    "SewpCategoryAProducts": (SEWP, f"{_TC} A.1.2 Category A; A.1.21",
                              "Category A: IT/AV product solutions and product-based services"),
    "SewpCategoryBServices": (SEWP, f"{_TC} A.1.2 Category B",
                              "Category B: enterprise-wide service solutions"),
    "SewpCategoryCSmallBusinessOnly": (SEWP, f"{_TC} A.1.2 Category C, Group C1",
                                       "Category C: mission-based services, small business only"),
    "SewpQuoteWindowCategoryA": (SEWP, f"{_PP}, FAQ", "Category A default quote window: 5 business days"),
    "SewpQuoteWindowCategoryBC": (SEWP, f"{_PP}, FAQ", "Categories B and C default quote window: 30 days"),
    "SewpNmrNotApplicable": (SEWP, f"{_PP}, Non-Manufacturer Rule",
                             "NMR waivers apply to Category A set-aside product orders only"),
    "SewpNmrIndividualWaiverProvisional": (
        SEWP, f"{_PP}, Non-Manufacturer Rule",
        "Individual NMR waiver: provisional until SBA's signed determination is verified"),
    "SewpNmrTechnicalAreaMismatch": (SEWP, f"{_PP}, Non-Manufacturer Rule",
                                     "Product subtype or technical area is not valid for Category A"),
    "SewpNmrItComputerSystems": (SEWP, f"{_PP}, Non-Manufacturer Rule, IT Computer Systems",
                                 "IT Computer Systems: no individual waiver"),
    "SewpNmrItStorageWaiver": (SEWP, f"{_PP}, Non-Manufacturer Rule, IT Storage Systems",
                               "IT Storage Systems individual waiver"),
    "SewpNmrStorageRentalLeaseExclusion": (SEWP, f"{_PP}, Non-Manufacturer Rule, IT Storage Systems",
                                           "Storage rental or lease is excluded from the waiver"),
    "SewpNmrNetworkingWaiver": (SEWP, f"{_PP}, Non-Manufacturer Rule, Networking and Communication",
                                "Networking and Communication individual waiver"),
    "SewpNmrRouterCarveOut": (SEWP, f"{_PP}, Non-Manufacturer Rule, Networking and Communication",
                              "Routers, bridges, and gateways use the NAICS 334210 class waiver"),
    "SewpNmrImagingWaiver": (SEWP, f"{_PP}, Non-Manufacturer Rule, Imaging Equipment",
                             "Imaging Equipment individual waiver"),
    "SewpNmrPrinterCarveOut": (SEWP, f"{_PP}, Non-Manufacturer Rule, Imaging Equipment",
                               "Computer printers use the NAICS 334118 class waiver"),
    "SewpNmrScannerExclusion": (SEWP, f"{_PP}, Non-Manufacturer Rule, Imaging Equipment",
                                "Scanners are excluded from the imaging waiver"),
    "SewpNmrPowerCablingWaiver": (SEWP, f"{_PP}, Non-Manufacturer Rule, IT Power and Cabling",
                                  "IT Power and Cabling individual waiver"),
    "SewpNmrAudioVideoWaiver": (SEWP, f"{_PP}, Non-Manufacturer Rule, Audio Video Equipment",
                                "Audio Video Equipment individual waiver"),
    "SewpNmrPhotoProjectionCarveOut": (
        SEWP, f"{_PP}, Non-Manufacturer Rule, Audio Video Equipment",
        "Photographic and projection equipment use the NAICS 333316 class waiver"),
    "SewpNmrSecuritySensorWaiver": (SEWP, f"{_PP}, Non-Manufacturer Rule, Security and Sensor",
                                    "Security and Sensor individual waiver"),
    # SBA
    "SbaItvarFootnote18": (SBA, "13 CFR 121.201, footnote 18",
                           "ITVAR: value-added services must be 15%-50% of order value"),
    "SbaNonmanufacturerRule": (SBA, "13 CFR 121.406(a), (b)(5)-(6)", "Nonmanufacturer rule"),
    "SbaNmrServiceNaics": (SBA, "13 CFR 121.406(b)(3)", "NMR does not apply to a service NAICS"),
    "SbaNmrRentalIsService": (SBA, "13 CFR 121.406(b)(4)", "A rental or lease is a service"),
    "SbaNmrSapExemption": (SBA, "13 CFR 121.406(c)",
                           "NMR does not apply to small business set-asides above MPT and at or below SAT"),
    "SbaClassWaiverList": (SBA, "SBA NMR Class Waiver List (June 2022)", "SBA class waiver"),
    "Sba125_6LimitationsOnSubcontracting": (SBA, "13 CFR 125.6(a)", "Limitations on Subcontracting"),
    "Sba125_6f1LosSapExemption": (SBA, "13 CFR 125.6(f)(1)",
                                  "Limitations on Subcontracting exemption for small business set-asides at or below SAT"),
    # FAR (non-Part 16)
    "Far2_101Thresholds": (FAR, "FAR 2.101", "Micro-purchase and simplified acquisition thresholds"),
    "FarLimitationsOnSubcontracting": (FAR, "FAR 19.507(e)(1); 52.219-14",
                                       "Limitations on Subcontracting clause"),
    # U.S. Code
    "Usc10_3406fProtests": (USC, "10 U.S.C. 3406(f)",
                            "Order protests: DoD, NASA, Coast Guard over $35 million"),
    "Usc41_4106fProtests": (USC, "41 U.S.C. 4106(f)", "Order protests: civilian agencies over $10 million"),
    "Usc15_644rSetAsideOrders": (USC, "15 U.S.C. 644(r)", "Set-aside orders under multiple-award contracts"),
    # eCFR FAR 16.505
    "FarMicroPurchase": (FAR, "FAR 16.505(b)(1)(i)", "Orders at or below the micro-purchase threshold"),
    "FarFairConsiderationMptToSat": (FAR, "FAR 16.505(b)(1)(i)-(ii)",
                                     "Fair opportunity: fair consideration above MPT"),
    "FarFairNoticeAboveSat": (FAR, "FAR 16.505(b)(1)(iii)", "Fair notice above the SAT"),
    "FarEnhancedAndDebriefing": (FAR, "FAR 16.505(b)(1)(iv), (b)(6)",
                                 "Enhanced fair opportunity and debriefing above $7.5 million"),
    "FarFairOpportunityExceptions": (FAR, "FAR 16.505(b)(2)(i)", "Exceptions to fair opportunity"),
    "FarBrandNameJustification": (FAR, "FAR 16.505(a)(4)(i)-(ii)", "Brand-name justification"),
    "FarBrandNamePosting": (FAR, "FAR 16.505(a)(4)(iii)(A)",
                            "Post or provide the brand-name justification with the solicitation"),
    "FarExceptionDocumentation": (FAR, "FAR 16.505(b)(2)(ii)(A)", "Document the exception basis"),
    "FarJustificationAboveSat": (FAR, "FAR 16.505(b)(2)(ii)(B)", "Formal J&A above the SAT"),
    "FarJaApproval": (FAR, "FAR 16.505(b)(2)(ii)(C)", "J&A approval level"),
    "FarJaPosting": (FAR, "FAR 16.505(b)(2)(ii)(D)", "J&A posting"),
    "FarPostingSecurityException": (FAR, "FAR 16.505(a)(4)(iii)(C), (b)(2)(ii)(D)(5)(i)",
                                    "No posting when disclosure would compromise security"),
    "FarSetAsideExemption": (FAR, "FAR 16.505(b)(2)(i)(F), (b)(2)(ii), (b)(2)(ii)(D)(5)(ii)",
                             "Set-aside orders exempt from J&A, approval, and posting"),
    "FarOrderProtests": (FAR, "FAR 16.505(a)(10)", "Protests of orders"),
    # NASA RFO PCD 25-53B
    "Rfo16507_1MicroPurchase": (RFO, "RFO 16.507-1", "Orders at or below the micro-purchase threshold"),
    "Rfo16507_3FairConsideration": (RFO, "RFO 16.507-3", "Fair consideration above MPT"),
    "Rfo16507_4FairNotice": (RFO, "RFO 16.507-4", "Fair notice above the SAT"),
    "Rfo16507_5Enhanced": (RFO, "RFO 16.507-5", "Enhanced fair opportunity and debriefing above $7.5 million"),
    "Rfo16507_6bExceptions": (RFO, "RFO 16.507-6(b)", "Exceptions to fair opportunity"),
    "Rfo16507_6cSetAsideExemption": (RFO, "RFO 16.507-6(c)",
                                     "Set-aside orders exempt from J&A, approval, and posting"),
    "Rfo16507_6d1ExceptionDocumentation": (RFO, "RFO 16.507-6(d)(1)", "Document the exception basis"),
    "Rfo16507_6d2Justification": (RFO, "RFO 16.507-6(d)(2)", "Formal J&A above the SAT"),
    "Rfo16507_6eJaApproval": (RFO, "RFO 16.507-6(e)", "J&A approval level"),
    "Rfo16507_6fJaPosting": (RFO, "RFO 16.507-6(f)", "J&A posting"),
    "Rfo16507_6f4SecurityException": (RFO, "RFO 16.507-6(f)(4); 16.507-7(c)(3)",
                                      "No posting when disclosure would compromise security"),
    "Rfo16507_7bBrandNameJustification": (RFO, "RFO 16.507-7(a)-(b)", "Brand-name justification"),
    "Rfo16507_7c1BrandNamePosting": (RFO, "RFO 16.507-7(c)(1)",
                                     "Post or provide the brand-name justification with the solicitation"),
    "Rfo16508OrderProtests": (RFO, "RFO 16.508(a)", "Protests of orders"),
}


def describe(code: str) -> dict:
    regime, section, label = CITATIONS[code]
    return {"code": code, "regime": regime, "section": section, "label": label}
