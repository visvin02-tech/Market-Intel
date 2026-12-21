# Model-proof surveillance addendum — 2026-12-16 run 2

**Recorded:** 2026-12-16 18:13 Asia/Kolkata  
**Repository:** `visvin02-tech/Market-Intel`  
**Research branch:** `research/model-proof-framework-2026-12-16`  
**Scope:** Read-only verification, artifact preservation and public-source rights review. No production mutation, merge, deployment, spend, broker action or data collection.

## 1. Exact-head CI evidence

Commit inspected: `77f1112850f981a7c9120e2041e892b30bd1b020`.

The following workflows completed successfully:

| Workflow | Run ID | Result | What it establishes |
|---|---:|---|---|
| Model-proof framework tests | 49770998245 | PASS | Isolated deterministic evaluator compile and tests |
| Forecast service smoke | 49770998116 | PASS | Public health/schema and fail-closed decision contract |
| Production acceptance smoke | 49770998015 | PASS | Read-only current deployment and fail-closed route contract |
| Three-barrier recovery | 49770998111 | PASS | Three independent CI barriers and final aggregation |
| IPO pre-listing route smoke | 49770998075 | PASS | IPO pre-listing route health contract |

These are software/route checks, not evidence of predictive skill or trading profitability.

## 2. Historical artifact preservation

Recovered GitHub Actions artifact ID `16646300009`, originating from workflow run `49012836046`, as `marketintel-historical-tournament-recovered.zip`.

- ZIP SHA-256: `d65f7099d3cdefb532da647ba371185c1d94a52924aa79bbaf3b6cd9114c5c2c`
- Archive contains 33 files.
- Uncompressed member bytes: 138,233,240.
- The SHA-256 matches the previously recorded artifact digest.
- The file is preserved in the current working runtime at `/mnt/data/marketintel-historical-tournament-recovered.zip`; this is not a durable independent backup.

The artifact includes the historical NSE equity/index extracts, model scorecards, coverage, failures, corporate-action and financial-result extracts. It remains quarantined from model acceptance until data-use rights are independently established.

## 3. Public-source rights review

Public web sources reviewed during this run:

- SEC EDGAR API documentation: https://www.sec.gov/search-filings/edgar-application-programming-interfaces (published 2024-06-06; APIs are public and do not require API keys; access must follow SEC fair-access requirements).
- SEC developer resources: https://www.sec.gov/about/developer-resources
- Singapore Government Open Data Licence: https://data.gov.sg/open-data-licence (royalty-free licence expressly permits commercial and non-commercial use subject to stated exclusions).
- FRED API terms: https://fred.stlouisfed.org/docs/api/terms_of_use.html (series may carry third-party restrictions; API availability alone does not grant commercial rights).
- Nasdaq Data Link terms effective 2026-11-01: https://assets.ctfassets.net/mx0rke14e5yt/1d9opC78Sc76FsxoFedmF9/003ce415c4b85f12b4e43dcc0e506043/Data_Link_Terms_and_Conditions_-_effective_11.1.26.pdf (access/use rights depend on a service order; not accepted as a free dataset route).

Assessment:
- SEC EDGAR is a promising free, public source for US issuer filings/XBRL fundamentals, but is not a substitute for a licensed historical equity-price panel. It can support a separate fundamentals/PIT ingestion proof only after filing-acceptance timestamps, amendments and XBRL contexts are handled correctly.
- data.gov.sg has a broad commercial-use open-data licence, but the general licence page does not identify a suitable equity-price dataset. No market-price collection was started.
- FRED must be series-by-series rights checked; third-party copyright notes are a blocker for unrestricted product use.
- Nasdaq Data Link is excluded unless a dataset-specific licence explicitly grants the intended use without payment or special order.
- No NSE access, scraping, restricted/chargeable archive access or credential request was attempted.

## 4. Updated acceptance matrix

| Gate | Status | Evidence / reason |
|---|---|---|
| Evaluator code and deterministic tests | PASS | Run 49770998245 |
| Public route/contract smoke | PASS | Runs 49770998116, 49770998015, 49770998075 |
| CI recovery barriers | PASS | Run 49770998111 |
| Historical artifact recovered and hash verified | PASS (preservation only) | Artifact 16646300009 and SHA above |
| Historical artifact rights for MarketIntel use | BLOCKED | NSE/data-source licence scope not established |
| Rights-cleared historical equity-price panel | BLOCKED | No suitable qualifying source established in this run |
| Point-in-time adjusted total-return universe | NOT TESTED | Requires eligible price/corporate-action data |
| Real-data model tournament | NOT PROVEN | Existing tournament has look-ahead and data-quality limitations |
| Statistical/economic edge | NOT PROVEN | No valid corrected holdout scorecard |
| Prospective shadow validation | NOT STARTED | Requires frozen model and future matured outcomes |
| Independent model acceptance | NOT PROVEN | Upstream evidence gates remain open |

## 5. Next concrete actions

1. Audit SEC filing ingestion as a separate fundamentals source: accession acceptance timestamp, form type, period end, amended filings, XBRL dimensions/units and restatement handling. Do not treat filing period-end as publication time.
2. Continue a rights-first search for a genuine equity-price dataset with an explicit licence permitting automated historical analysis and intended product use. Do not ingest until the licence is specific and adequate.
3. When eligible price data exists, implement point-in-time universe membership, delisting/symbol continuity and adjusted total returns before model evaluation.
4. Keep forecast scoring and economic portfolio simulation separate; preserve fail-closed status when any prerequisite is missing.

**Disposition:** Engineering contract checks pass. Predictive edge remains NOT PROVEN. Operational decision remains RESEARCH ONLY / NO TRADE.
