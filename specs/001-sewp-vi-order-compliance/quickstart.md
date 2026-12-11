# Quickstart: Build, Verify, and Demo

Validation guide for feature `001-sewp-vi-order-compliance`. Field and rule details live in
[data-model.md](data-model.md); interfaces in [contracts/](contracts/).

## Prerequisites

To run only the demo, Docker is enough: `docker build -t sewp-as-code .` then
`docker run --rm -p 8000:8000 sewp-as-code`. The image build runs `clerk test` and vendors the
engine; continue at step 4.

To work on the rules or run every check:

- opam with OCaml >= 4.14, then `opam install catala.1.3.2` (provides `catala` and `clerk`)
- Python 3.12+ (required by the generated Catala Python runtime)
- For the audit documents only: `pandoc` and `pygmentize` (Python `pygments`)

Without opam, the scripts accept another Catala command, for example a container (see
[research.md](research.md) R1):

```bash
CLERK="docker run --rm -v $PWD:/work <catala-image> clerk" ./scripts/build_engine.sh
CATALA="docker run --rm -v $PWD:/work <catala-image> catala" ./scripts/build_docs.sh
```

## 1. Verify the rules (Catala)

```bash
opam exec -- clerk typecheck
opam exec -- clerk test            # runs every #[test] assertion scope in tests/catala/
```

Expected: typecheck succeeds; all tests pass, including both sides of every threshold.

Review exception precedence on key outputs (human review, Principle V):

```bash
opam exec -- clerk exceptions src/catala/nmr_waivers.catala_en.md --scope EvaluateNmr --variable nmr_status
opam exec -- clerk exceptions src/catala/fair_opportunity.catala_en.md --scope EvaluateFairOpportunity --variable ja_approver
```

## 2. Build and test the Python engine

```bash
./scripts/build_engine.sh          # clerk build + vendor stdlib modules, runtime, dates.py (Catala #981)
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest
```

Expected: all tests pass, including the out-of-tree import smoke test (package copied to a temp
directory and imported without the Catala build tree or site-packages), the verbatim-quote check
against `sources/`, and the five presets below.

## 3. Generate the audit document

```bash
./scripts/build_docs.sh            # catala html per module; needs pandoc and pygmentize
```

Expected: `_target/doc/<module>.html` for each of the five modules, with quoted policy text above
every rule block, quoted from the canonical files in `sources/` (FR-017, SC-001).
`tests/python/test_quotes.py` checks the quotes are verbatim.

## 4. Run the demo

```bash
uvicorn sewp_compliance.app:app --port 8000
```

Open `http://localhost:8000`, load each preset, and confirm:

| Preset | Key inputs | Expected |
|---|---|---|
| Storage purchase vs. lease | Cat A, SmallBusiness, ItStorageSystems, Naics541519Fn18, $500,000, services $150,000 | Purchase: `ProvisionalIndividualWaiver` (pending SBA's signed determination), ITVAR `WithinBand`, Limitations on Subcontracting. Switch to RentalOrLease: `NotApplicable` citing 13 CFR 121.406(b)(4) and the storage rental/lease exclusion. |
| Unrestricted Category C | Cat C, Unrestricted, MissionBasedService, $4,000,000 | Not compliant; `category_eligible` false; `eligible_category` CategoryB; 30-day quote window. |
| Brand name with security exception | Cat A, Unrestricted, Naics334111, $500,000, brand-name peculiar, disclosure compromises security | `brand_name_justification` `FormalJustification` approved by `ContractingOfficer`; not posted with the solicitation; 5-business-day quote window. |
| Civilian vs. NASA $15M | Cat B, $15,000,000, OnlyOneSource | Both: `FormalJa`, `CompetitionAdvocate`, 14-day posting, enhanced debriefing. Civilian: protest jurisdiction true (above $10M); NASA: false (at or below $35M, 10 U.S.C. 3406(f)). Switching baseline swaps FAR 16.505 citations for RFO 16.507-x / 16.508 ones; outcomes unchanged. |
| Holder limit vs. contract ceiling | Cat B, $12,000,000 order, holder max order limit $11,000,000 (FAR 52.216-19(b)(2) combined-item limit), cumulative $1,000,000,000 | Compliant; `exceeds_holder_max_order` true (advisory). Raise cumulative to $19,990,000,000: not compliant; `contract_ceiling_ok` false citing the $20B per-contract ceiling. |

API check without the UI:

```bash
curl -s localhost:8000/presets.json | python3 -c "import sys,json;print(json.dumps(json.load(sys.stdin)[0]['scenario']))" \
  | curl -s -X POST localhost:8000/api/evaluate -H 'content-type: application/json' -d @- | python3 -m json.tool
```
