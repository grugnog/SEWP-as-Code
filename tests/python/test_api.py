import time

import pytest
from fastapi.testclient import TestClient

from sewp_compliance import load_engine
from sewp_compliance.app import app

client = TestClient(app)


def post(scenario):
    start = time.perf_counter()
    response = client.post("/api/evaluate", json=scenario)
    assert time.perf_counter() - start < 1.0  # SC-003
    return response


def ok(scenario) -> dict:
    response = post(scenario)
    assert response.status_code == 200, response.text
    return response.json()


def codes(result) -> list[str]:
    return [c["code"] for c in result["citations"]]


def test_index_and_presets_served():
    assert client.get("/").status_code == 200
    assert len(client.get("/presets.json").json()) == 5


def test_storage_purchase_vs_lease(presets):
    scenario = presets["Storage purchase vs. lease"]
    r = ok(scenario)
    assert r["overall_compliant"] is True
    assert r["nmr_status"] == "ProvisionalIndividualWaiver"
    assert r["itvar_status"] == "WithinBand"
    assert r["limitations_on_subcontracting"] is True
    assert "SewpNmrIndividualWaiverProvisional" in codes(r)

    scenario["facts"]["acquisition_mode"] = "RentalOrLease"
    r = ok(scenario)
    assert r["nmr_status"] == "NotApplicable"
    assert {"SbaNmrRentalIsService", "SewpNmrStorageRentalLeaseExclusion"} <= set(codes(r))


def test_unrestricted_category_c(presets):
    r = ok(presets["Unrestricted Category C"])
    assert r["overall_compliant"] is False
    assert r["category_eligible"] is False
    assert r["eligible_category"] == "CategoryB"
    assert r["default_quote_window"] == "ThirtyDays"


def test_brand_name_with_security_exception(presets):
    r = ok(presets["Brand name with security exception"])
    assert r["brand_name_justification"] == "FormalJustification"
    assert r["ja_approver"] == "ContractingOfficer"
    assert r["brand_name_justification_with_solicitation"] is False
    assert r["default_quote_window"] == "FiveBusinessDays"


def test_civilian_vs_nasa_15m(presets):
    scenario = presets["Civilian vs. NASA $15M"]
    civilian = ok(scenario)
    scenario["facts"]["placing_agency"] = "Nasa"
    nasa = ok(scenario)
    for r in (civilian, nasa):
        assert r["exception_documentation"] == "FormalJa"
        assert r["ja_approver"] == "CompetitionAdvocate"
        assert r["ja_posting_deadline"] == 14
        assert r["enhanced_debriefing_required"] is True
    assert civilian["gao_protest_jurisdiction"] is True
    assert "Usc41_4106fProtests" in codes(civilian)
    assert nasa["gao_protest_jurisdiction"] is False
    assert "Usc10_3406fProtests" in codes(nasa)


@pytest.mark.parametrize("name", ["Civilian vs. NASA $15M", "Brand name with security exception"])
def test_baseline_toggle_changes_only_citations(presets, name):
    scenario = presets[name]
    far = ok(scenario)
    scenario["facts"]["regulatory_baseline"] = "NasaRfoPart16Deviation"
    rfo = ok(scenario)
    assert {k: v for k, v in far.items() if k != "citations"} == {
        k: v for k, v in rfo.items() if k != "citations"
    }
    assert codes(far) != codes(rfo)
    assert any(c.startswith("Rfo") for c in codes(rfo))
    assert not any(c.startswith("Rfo") for c in codes(far))


def test_holder_limit_vs_contract_ceiling(presets):
    scenario = presets["Holder limit vs. contract ceiling"]
    r = ok(scenario)
    assert r["overall_compliant"] is True
    assert r["exceeds_holder_max_order"] is True
    assert "SewpHolderMaxOrderLimitAdvisory" in codes(r)

    scenario["facts"]["holder_cumulative_obligations"] = "19990000000.00"
    r = ok(scenario)
    assert r["overall_compliant"] is False
    assert r["contract_ceiling_ok"] is False
    assert "SewpContractCeiling" in codes(r)


def test_engine_conflict_returns_409(monkeypatch, presets):
    engine = load_engine()

    def boom(_):
        raise engine.runtime.Conflict(None)

    monkeypatch.setattr(engine.order, "evaluate_order", boom)
    response = post(presets["Storage purchase vs. lease"])
    assert response.status_code == 409
    assert response.json()["type"] == "RULE_CONFLICT"


def _move(scenario, field, src, dst):
    scenario[dst][field] = scenario[src].pop(field)
    return scenario


@pytest.mark.parametrize(
    "mutate",
    [
        lambda s: _move(s, "brand_name_peculiar", "attestations", "facts"),  # SC-005
        lambda s: _move(s, "order_value", "facts", "attestations"),  # SC-005
        lambda s: s["facts"].update(set_aside="NotAVariant"),
        lambda s: s["facts"].update(order_value="-5.00"),
        lambda s: s["attestations"].update(value_added_services_amount="1.005"),
    ],
    ids=["attestation-in-facts", "fact-in-attestations", "bad-enum", "negative-money", "fractional-cent"],
)
def test_invalid_requests_return_422(presets, mutate):
    scenario = presets["Storage purchase vs. lease"]
    mutate(scenario)
    assert post(scenario).status_code == 422
