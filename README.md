# MarketIntel — evidence-gated platform

Live API: https://marketintel-v12-o4qc.onrender.com
Dashboard: https://marketintel-v12-o4qc.onrender.com/dashboard
Interactive API docs: https://marketintel-v12-o4qc.onrender.com/docs
Readiness: /api/system/readiness

## Current implementation
- Three-barrier CI recovery and scheduled API health monitor.
- Authenticated direction ledger, evidence-gated IPO Apply-vs-Wait and consumer VOC APIs.
- Market-data adapter with freshness/provenance checks and contextual RSS support.
- Readiness API checks PostgreSQL reachability without exposing credentials.
- Built-in dashboard with readiness status and Decision Scenario Lab.
- Probability-weighted BEAR/BASE/BULL scenario engine comparing immediate Apply/Buy with Wait/Re-enter and Avoid.
- Calculates expected returns, probability of loss, worst-case scenario loss, allotment-adjusted expected rupee outcome, annualized expected return for longer horizons, and evidence-gated recommendation.
- Scenario probabilities must be supplied with a dated methodology and evidence references; the engine never fabricates probabilities or guarantees outcomes.
- Trade preflight enforces fail-closed gates; it does not place orders.

## IPO listing-gain probability validation (18 Dec 2026)
- The V1 pre-listing endpoint remains an evidence-gated underwriting scorecard, not a statistical probability model.
- Its response now labels the composite score as `UNDERWRITING_SCORE_NOT_PROBABILITY` and returns `listing_gain_probability: null` with `NOT_CALIBRATED` status until the statistical model passes validation.
- A chronological board-only baseline was tested on 1,515 public historical IPO outcomes (train through 2024; holdout 2025–6 Oct 2026). It failed both actionable open-gain (>5%) and positive-close targets; Brier scores did not beat a training-period global-prior baseline. Accuracy equals the holdout positive rate because every case was classified positive.
- No per-IPO listing probability is served. Probability inference remains NO-GO until point-in-time subscription, issue structure, valuation, RHP financial, governance, sector/peer and market-regime features are rights-cleared and the walk-forward + untouched holdout calibration gates pass.
- Reproducible harness: `research/ipo_probability_validation.py`; tests: `tests/test_ipo_probability_validation.py`; full evidence: `research/IPO_LISTING_PROBABILITY_MODEL_2026-12-18.md`.
- Expanded failure investigation and work scope: `research/IPO_PROBABILITY_FAILURE_INVESTIGATION_AND_SCOPE_2026-12-18.md`. The board-only baseline predicts every holdout IPO positive (0% specificity); see its false-positive counts and the confirmed NSE SME pre-open regime changes.
- No production route or Render deployment is changed by this research branch.

## Scenario Decision API
- GET /api/decision/health
- POST /api/decision/scenarios (Bearer token required)
- GET /api/system/readiness (shows implementation and remaining data/calibration gaps)

Request requires three cases (BEAR, BASE, BULL), probability weights totaling 100%, Apply/Buy and Wait/Re-enter return assumptions, evidence references for each scenario, dated source references, and a probability methodology. For short-term IPO decisions, an evidence-based allotment probability is mandatory. A recommendation is blocked to PROVISIONAL ANALYSIS — NO ACTION unless verification fields pass.

The endpoint computes from supplied analyst inputs. It does not independently validate every source URL, auto-ingest official exchange data, train a historical outcome model, provide guaranteed predictions, or place orders. GMP remains unofficial sentiment evidence and is not treated as a listing-price guarantee.

## Production configuration still required
1. Set Render DATABASE_URL to a same-region durable PostgreSQL connection. Do not expose its value in logs or chat. Render currently reports SQLite ephemeral if not configured. Current DB resource is a free trial in Singapore; app is in Oregon, the DB IP allowlist currently blocks external connections, and the trial expires. Select a production database plan, matching region and backup policy before relying on it.
2. Set MARKETINTEL_API_TOKEN on Render and set the matching GitHub Actions repository secret. The latest post-test monitor found the GitHub secret missing. Never paste token values into repository files.
3. Configure MARKET_DATA_JSON_URL and MARKET_DATA_PROVIDER_TOKEN from a licensed/authorized provider. Until configured and validated, trade preflight returns NO TRADE.
4. Connect a vetted research/evidence provider and automated official filing/source ingestion. A research API URL and token are configuration markers only; full intelligence is not considered connected until source verification and end-to-end evidence tests pass. Historical scenario-probability calibration from comparable IPOs/stocks is still a research/data task.
5. Keep broker execution disabled until broker credentials, order preview, idempotency, position/risk controls, human approval, and paper-trading validation are complete.

## API
- GET /api/system/readiness
- GET /dashboard
- POST /api/trade/preflight (authenticated; preflight only, never places orders)
- GET /api/market-data/status|snapshot|news
- POST /api/market-data/refresh (authenticated)
- POST /api/ipo/apply-vs-wait (authenticated)
- POST /api/decision/scenarios (authenticated)


## Exchange Evidence Ingestion & Historical Backtesting
- GET `/api/exchange-intelligence/health`; POST `/api/exchange-intelligence/ingest/run`, `/ingest/bars`, `/ingest/evidence`.
- POST `/api/exchange-intelligence/ingest/nse-history` backfills bounded historical NSE daily bhavcopy windows.
- GET `/api/backtest/health`; POST `/api/backtest/run`.
- NSE official daily full-bhavcopy ingestion is wired. BSE EOD and NSE/BSE filing feeds require authorized HTTPS JSON endpoints configured in Render (`MARKETINTEL_BSE_EOD_JSON_URL`, `MARKETINTEL_NSE_FILINGS_JSON_URL`, `MARKETINTEL_BSE_FILINGS_JSON_URL`). Provider hosts must be explicitly allowlisted with `MARKETINTEL_EXCHANGE_PROVIDER_HOSTS`.
- GitHub Actions schedule calls the protected ingestion endpoint at 21:30 IST on weekdays; configure repository secret `MARKETINTEL_API_TOKEN` and matching Render token.
- Backtesting uses stored EOD bars, next-session open execution, configurable round-trip costs/slippage, chronological out-of-sample split and optional benchmark. Survivorship-free validation requires point-in-time constituents, delisted securities and adjusted total-return prices; do not treat the baseline as a certified model.
- Use durable PostgreSQL in Render. SQLite on the Free service is ephemeral and not production-safe.
See `EXCHANGE_INGESTION_BACKTESTING.md` for schemas, source rules and limitations.


## IPO Business-Pull & QIB Intelligence
- GET `/api/ipo/demand-health`; POST `/api/ipo/demand-assessment` (Bearer token required).
- Separates end-customer demand, category growth, penetration headroom, retention, pricing power, distribution, defensibility, unit economics, cash conversion, profitability quality, valuation, issue structure and governance.
- QIB analysis distinguishes pre-open anchor allocation from live post-open non-anchor QIB demand. It records subscription multiple, absolute bid/allocation value, anchor concentration, investor count, price-band signal and lock-in data when supplied.
- Business demand is weighted more heavily than institutional signals. QIB subscription and anchor participation are confirmation inputs, not standalone reasons to apply. GMP is excluded from the business-pull score.
- Every factor score is an analyst-supported input with dated evidence. The API structurally validates HTTPS source URLs and timezone-aware timestamps; it does not independently prove source truth or fetch/interpret all evidence documents. Missing factors, primary/independent corroboration or critical gaps result in a provisional, fail-closed assessment.
- This is an analytical endpoint only; it does not apply to IPOs or place broker orders.


### Competitive ecosystem and customer-trust layer (V2)
- Captures competitor benchmarks with metric definitions, geography, as-of dates, source and ownership/control model.
- Separates partner/franchise storefronts, owned or managed hotel assets, OTA marketplace listings, homes, rooms/keys, app downloads and loyalty members. Comparisons are grouped by metric and flagged when control models differ; no automatic apples-to-oranges ranking.
- Adds ecosystem checks for active loyalty members, repeat bookings, direct-channel mix, app engagement, partner churn, property-level economics, PMS/CRM integration and service-control rights.
- Adds issuer complaint histories, complaints per 1,000 bookings/room nights, resolution rate, average complaint resolution time, refund turnaround and refunds as a share of revenue.
- Captures dated consumer testimony from consumer commissions, review platforms, app stores, Reddit and news interviews, tagged by failure mode (denied check-in, room mismatch, cleanliness, safety, extra charges, refund delay, support, maintenance, overbooking).
- Public reviews and individual cases are treated as qualitative warning signals, not representative population statistics. Complaint counts must be normalised by booking/room-night denominators wherever available; closure rates are not customer satisfaction.

## Forecast engine integration
- GET `/api/forecast-engine/health` proxies the isolated forecast service health.
- POST `/api/forecast-engine/technical` proxies technical feature forecasting.
- POST `/api/forecast-engine/scenarios` computes assumption-driven scenario outputs.
- POST `/api/forecast-engine/decision` is intentionally disabled: the prototype accepts caller-supplied verification flags and is not trusted as a production decision gate.
- The proxy uses `MARKETINTEL_FORECAST_ENGINE_URL` when configured, otherwise the existing forecast service URL. Upstream failures return explicit 502/503 responses; no fallback or fabricated forecast is produced.
- Model outputs are research-only. Trade decisions must still pass MarketIntel's independent evidence checks and `/api/trade/preflight`. No broker orders are placed.
- The forecast engine remains a separate Render service; its own deployment and live health must be verified independently before this integration is considered operational.


## MarketIntel V18 — Neural Intelligence Engine (additive integration)
- /neural serves the V18 Neural Intelligence workspace; /api/neural/health reports the mounted specialist layer.
- Neural Link foundation: dated event ledger, entity relationship graph, bounded scenario propagation, research-quality gate, auditable neural memory, instrument classification, ETF diagnostics and broker-comparison intake.
- Specialist domains: Macro, Fundamental, Technical, Sector, News, Risk, Scenario, Decision, ETF, Broker and Instrument.
- V18 schema uses the existing application's connect() adapter and follows the configured application database; it does not create a second database or bypass the V13 schema bootstrap.
- API routes: POST/GET /api/neural/events, POST /api/neural/edges, GET /api/neural/graph, POST /api/neural/scenarios/propagate, POST /api/neural/research/quality, POST /api/neural/instruments/classify, POST /api/neural/etf/diagnostic, POST /api/neural/brokers/compare, POST/GET /api/neural/memory, GET /api/neural/runs.
- All write routes require the existing MARKETINTEL_API_TOKEN. Evidence references must be HTTPS. Event/edge verification labels are supplied workflow states, not cryptographic proof.
- Scenario propagation is illustrative graph arithmetic, not a probability forecast. The quality gate measures submitted coverage and returns NO_TRADE when required evidence is missing. ETF and broker endpoints do not rank incomplete or non-comparable submissions.
- This is the V18 integration foundation, not a claim that all autonomous agents or live source connectors are operational. Automated market data ingestion, source authenticity/independence verification, trained historical calibration, streaming workers/Redis, and broker execution remain separate work; broker execution stays disabled.
- Run tests with pytest -q; V18 regression tests cover additive mounting, persistence through the existing adapter, evidence URL validation and fail-closed behaviour.
