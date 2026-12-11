# Pre-Inflection Intelligence

MarketIntel module for evidence-gated identification of listed businesses with possible
2-8 quarter operating/earnings inflection before the market fully recognises it.

## API

- `GET /api/pre-inflection/health`
- `POST /api/pre-inflection/score`
- `POST /api/pre-inflection/score-batch`

POST endpoints inherit MarketIntel's global Bearer-token mutation protection.

## Input design

Submit one company or a batch of companies with:
- NSE/BSE symbol and issuer name.
- Evidence category, exact claim, source URL, publication/observation timestamps.
- Source independence group, primary-source flag, confidence and maturity status.
- Explicit FACT / INFERENCE / UNVERIFIED classification.
- Stock/sector relative returns and valuation context.
- Explicit governance, regulatory, debt and execution risk flags.

Evidence categories: financial inflection, capex execution, distribution expansion,
product pipeline, orders/customer wins, management intent, industry tailwind,
hiring/execution, governance quality and valuation asymmetry.

## Fail-closed behaviour

- Unverified claims, invalid/future timestamps and low-confidence evidence are rejected.
- At least two independent source groups and one primary source are required.
- A business-action milestone and financially confirmed inflection are both required
  before a company can progress beyond early-watch classification.
- Severe governance/regulatory/balance-sheet flags trigger REJECT_OR_ESCALATE.
- Missing price history incurs a price-maturity penalty and is explicitly disclosed.
- Scores prioritise research; they are not buy/sell recommendations.

## Current integration boundary

This release implements the scoring/API layer only. It does NOT yet:
- scan the full NSE/BSE universe;
- fetch exchange filings, annual reports, regulatory approvals, hiring signals or prices;
- maintain a verified source-independence registry;
- convert capacity/plant/order data into revenue and EPS forecasts;
- run point-in-time historical backtests or model calibration;
- place broker orders.

Until those adapters and historical tests exist, this module must be treated as an evidence
intake and ranking service, not an autonomous discovery engine. The API health response
reports data_ingestion=NOT_CONNECTED and historical_backtest=NOT_IMPLEMENTED.
