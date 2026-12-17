# MarketIntel predictive data integration and rights gates

Status: research design, 17 December 2026. No production authorization is implied.

## 1. Data-source tiers

| Source | Candidate data | Permitted route / limitation | Integration status |
|---|---|---|---|
| TejHQ Indian markets dataset | Adjusted NSE equity bars, corporate actions, point-in-time liquidity universe | Dataset terms state personal research use; provider states it cannot grant NSE/BSE exchange rights. Keep private research only; no redistribution or commercial use. | Historical price-only research sample in progress |
| NSE Data for Research | Official historical equity/index/market files | Application/approval route for academic, non-commercial research. Do not scrape the NSE website or treat public visibility as blanket algorithmic-use permission. | Not connected; approval not obtained |
| NSE Data Sharing & Usage Policy | Historical, EOD, index, corporate and derived market data | Policy defines market data broadly; non-display automated decision support and derived data have separate restrictions and agreements. | Rights gate remains closed |
| Nifty Indices historical data | Broad and sector index histories | Official CSV endpoint exists; data rights for systematic model/algorithmic use must be verified separately before ingestion. | Not connected |
| RBI DBIE / RBIDATA | Rates, liquidity, credit, inflation, FX and macro series | Official reusable time series; every observation must be aligned to the actual release/availability timestamp and vintage. | Candidate macro source; no factor values yet |
| MCA XBRL filings | Company financial statements and related filings | Financial statements available for FY2014-15 onward; use actual filing/publication timestamp, not fiscal period-end, as available_at. | Candidate fundamental source; no filing data yet |

## 2. Source evidence

- NSE Data for Research describes approved research-project access and states use is restricted to academic and non-commercial research: https://www.nseindia.com/static/research/initiatives-data-for-research
- NSE Data Sharing & Usage Policy covers use, sharing, distribution, display and monitoring of market data. It restricts non-display uses and redistribution without agreement: https://www.nseindia.com/static/market-data/nse-data-policy
- NSE website terms prohibit systematic or automated collection/scraping from its website: https://www.nseindia.com/static/nse-terms-of-use
- Nifty Indices publishes historical index data in CSV format, including broad and sector indices: https://www.niftyindices.com/reports/historical-data
- RBI directs researchers to DBIE for reusable historical series and lists daily through annual data releases: https://www.rbi.org.in/Scripts/Statistics.aspx
- MCA XBRL financial statements are available for FY2014-15 onward: https://www.mca.gov.in/content/mca/global/en/xbrl/mca-xbrl-filings.html

## 3. Mandatory point-in-time factor contract

Every factor observation must carry:
- source_id, source_url, source_document_id
- instrument_id / sector_id and factor_name
- observation_period and frequency
- value and unit
- published_at and available_at (when it became public)
- retrieved_at and revision_id / vintage_id
- rights_scope and permitted_use

The join must be backward as-of on available_at. It must never use a later filing, revised macro observation, future event outcome or future index constituent. Missing or ambiguous timestamps mean the factor is excluded, not forward-filled.

## 4. Feature integration sequence

1. Price/volume technical features — current baseline.
2. Sample-derived leave-one-stock-out market breadth, equal-weight sample-market return, dispersion and relative strength — included in the research ablation only; explicitly not an official index or production integration.
3. Official benchmark/sector index features — only after rights/use validation.
4. Macro factors from RBI DBIE — release-time and vintage checks first.
5. Fundamentals from MCA XBRL and exchange/company filings — filing-time joins and restatement handling.
6. FII/DII, delivery, derivatives and corporate events — only with verifiable source timestamps and usage rights.

## 5. Current experiment integration\n\nThe current ablation runner compares technical-only features with technical plus a leave-one-stock-out market-context proxy derived from the same deterministic 20-stock sample. Each target stock is excluded from its own proxy to avoid mechanical self-inclusion. It also compares balanced and unweighted logistic models, with and without fold-local Platt calibration, against 50% / expanding-base-rate / momentum probability baselines. This remains a research branch and is not deployed.\n\n## 6. Acceptance and safety gates

- Preserve source revision, file hashes, schema version and retrieval time.
- Exclude unadjusted corporate-action windows or validate adjusted series independently.
- Keep development, exploratory historical and untouched prospective samples separate.
- Use date-clustered inference, a predeclared multiple-testing family and a development-only power plan.
- Do not promote a model based on accuracy alone; require proper Brier/log-loss, calibration, benchmark skill, stability, cost-aware portfolio simulation and prospective confirmation.
- No data-rights bypass, no raw data redistribution, no paid source, no live order execution.
- All results remain research-only and NO_TRADE until all gates pass.
