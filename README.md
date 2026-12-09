# SEWP-as-Code

A demo validator that checks a proposed NASA SEWP VI order against the policy that governs it:
category routing, SBA nonmanufacturer rule (NMR) waivers, the ITVAR size exception, limitations
on subcontracting, fair opportunity tiers and exceptions, brand-name and J&A approval and posting,
order protests, the ordering period, and the contract ceiling. Every result carries citations to
the regulation, statute, or SEWP VI document it comes from.

> **Demo only. Not legal advice.** Results are illustrative and must not be relied on for an
> actual acquisition decision. Some findings are provisional or rest on unverified assumptions
> (listed below).

## How it works

- **Rules** are written in [Catala](https://catala-lang.org/) as literate Markdown in
  `src/catala/`. Each rule block sits under the policy text it implements, quoted verbatim from
  the canonical files in `sources/`. FAR Part 16 and NASA's RFO Part 16 deviation (PCD 25-53B)
  are both encoded; switching the regulatory baseline changes only citations.
- **Engine**: Catala compiles the rules to a stdlib-only Python package that is vendored into
  `src/sewp_compliance/_engine/`.
- **Adapter**: `sewp_compliance.evaluate(scenario)` converts JSON to engine types and back. It
  contains no compliance logic. Rule conflicts or gaps return an explicit error, never a verdict.
- **Demo**: a FastAPI app serves one page with separate **Order Facts** (objective, verifiable)
  and **CO Attestations** (contracting officer judgments) panels, five presets, and the results
  with their citations.

## Layout

```text
sources/                 Canonical policy texts and extracts (index: sources/README.md)
src/catala/              Catala rule modules (Types, Nmr_waivers, Category_routing,
                         Fair_opportunity, Sewp_order)
tests/catala/            Catala assertion tests, including both sides of every threshold
src/sewp_compliance/     Python package: adapter, citation labels, FastAPI demo, static page
tests/python/            Engine, verbatim-quote, and API tests
scripts/                 build_engine.sh (compile and vendor), build_docs.sh (HTML audit docs)
specs/001-sewp-vi-order-compliance/   Spec Kit spec, plan, data model, contracts, tasks
.specify/memory/constitution.md       Project principles
```

## Quickstart

### Docker

The only requirement is Docker. The build compiles and tests the rules, then packages the demo:

```bash
docker build -t sewp-as-code .
docker run --rm -p 8000:8000 sewp-as-code     # open http://localhost:8000
```

The build stage uses Catala's prebuilt amd64 `.deb`. On Apple Silicon, Docker emulates that stage;
the final image runs natively.

### Local toolchain

Requires Catala 1.3.2 (`opam install catala.1.3.2`) and Python 3.12+.

```bash
opam exec -- clerk test                 # rule tests
./scripts/build_engine.sh               # compile and vendor the Python engine
python3 -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"
pytest
uvicorn sewp_compliance.app:app --port 8000   # open http://localhost:8000
```

The full guide, including the expected result for each preset, is in
[specs/001-sewp-vi-order-compliance/quickstart.md](specs/001-sewp-vi-order-compliance/quickstart.md).

## Provisional and unverified findings

- **Individual NMR waiver**: Category A results that rest on SBA's individual waiver use the
  status `ProvisionalIndividualWaiver`. SBA's signed determination is not available, so covered
  products and effective dates follow NASA's published summary.
- **Ordering period**: November 1, 2026 to October 31, 2036, per NASA's program page. The
  Terms and Conditions show the effective ordering date as `TBD`.
- **Holder maximum order limit**: entered by the user (NASA's Prime Contract Holder page lists
  holder-specific limits). Exceeding it is an advisory, not a block, because FAR 52.216-19(d)
  requires the holder to honor the order unless it returns it within seven days. The $20 billion
  per-contract ceiling is a separate, blocking check.
- **Contract-level brand-name justification**: the demo assumes none exists. A SAM.gov search
  found no public posting, but that does not rule one out.

## Open verifications

From [research.md](specs/001-sewp-vi-order-compliance/research.md#open-verifications-non-blocking-for-the-demo):

1. SBA's signed Category A individual NMR waiver determination and any waiver schedule.
2. The conformed SEWP VI awards: the effective ordering date and holder-specific maximum order
   amounts.
3. Confirmation from the conformed contracts or the SEWP Program Office on whether a
   contract-level brand-name justification exists.

## License

[Apache-2.0](LICENSE)
