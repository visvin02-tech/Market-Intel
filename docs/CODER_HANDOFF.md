# MarketIntel — Engineering Handoff & Current-State Runbook

**Snapshot date:** 2026-12-11 (Asia/Kolkata)  
**Purpose:** Transfer the project to an incoming engineer so they can understand what exists, what is deployed, how it is intended to work, what is not yet proven, and exactly what to do next.  
**Repository:** https://github.com/visvin02-tech/Market-Intel  
**Handoff branch:** `docs/coder-handoff-2026-12-11`  
**Important:** This is a state-and-evidence handoff, not a declaration that MarketIntel is production-ready for investment decisions.

---

## 1. Executive summary

MarketIntel is an evidence-gated India equities and IPO research platform. The current codebase combines a FastAPI application, a web dashboard, modular research/decision engines, exchange-data adapters, historical baseline backtesting, an isolated forecast service, and GitHub Actions automation.

The application is deployed on Render. A separate Render service runs the forecast engine from a different branch of this **same GitHub repository**. The forecast engine is not a separate GitHub repository.

**Current safety posture: RESEARCH ONLY / NO TRADE.** No broker execution or IPO application is implemented as an approved action. Several endpoints calculate conditional plans or analyst-input scenarios; they do not prove data authenticity, forecast skill, or profitability.

### Current source and deployment identifiers

| Item | Verified value |
|---|---|
| GitHub default branch | `main` |
| Current main HEAD | `a0f36b7395036fb58e05bbf859404d93197651a0` |
| Main HEAD timestamp | 2026-12-11 16:24:35 UTC |
| Main Render service | `srv-dc7rcbvlk1mc73fk1j1g` (`marketintel-v12-o4qc`) |
| Main live deployment | `dep-dce26pl9fdbs73en8gm0` |
| Main deployed SHA | `fb276c4018d0255b4832cfcfb3952f47953a3927` |
| Main vs deployed | Main is 2 commits ahead; those commits are workflow-only, with no application-code delta according to the reviewed commit history |
| Forecast Render service | `srv-dcai65p7lnhs73bkr7ng` (`marketintel-forecast-engine`) |
| Forecast deployment | `dep-dce26ogn74is738pe56g` |
| Forecast deployed SHA | `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` |
| Forecast deployment branch | `marketintel-forecast-engine-deploy` |
| Main app URL | https://marketintel-v12-o4qc.onrender.com |
| Dashboard | https://marketintel-v12-o4qc.onrender.com/dashboard |
| API docs | https://marketintel-v12-o4qc.onrender.com/docs |
| Readiness | https://marketintel-v12-o4qc.onrender.com/api/system/readiness |

The main branch's latest two commits are:
- `f4cb486ecb5f9d627fb3d85d0f04250e9aace693` — add post-deploy cross-service production route smoke.
- `a0f36b7395036fb58e05bbf859404d93197651a0` — bound production route smoke duration.

The production app remains deployed at `fb276c4018d0255b4832cfcfb3952f47953a3927`; verify deployment again before any release decision.

## 2. Repository map — where to start

The current main tree contains the following important files (inspect the actual source before changing behavior):

| Path | Responsibility |
|---|---|
| `main.py` | FastAPI application composition, middleware, route mounting, API surface |
| `dashboard.html`, `neural_dashboard.html` | Web dashboard and neural workspace UI |
| `readiness.py` | System readiness diagnostics |
| `market_data_sources.py` | Market-data adapters, provenance/freshness handling |
| `market_open_verification.py` | Market-open/live-price verification hierarchy |
| `exchange_intelligence.py` | Exchange evidence ingestion and normalized historical bars |
| `trade_workflow.py` | Trade preflight/workflow guardrails; no broker execution |
| `decision_scenarios.py` | Bear/base/bull scenario calculations from supplied assumptions |
| `ipo_feed.py` | IPO feed adapter |
| `ipo_decision.py` | IPO Apply/Wait/Avoid decision logic |
| `ipo_demand_intelligence.py` | Issuer business-pull, demand and QIB/anchor-vs-non-anchor analysis |
| `forecast_integration.py` | Proxy from MarketIntel to isolated forecast service |
| `forecast_validation.py` | Forecast evaluation metrics and conservative promotion/abstention gate |
| `risk_plan.py` | Conditional pullback/breakout/ATR invalidation and position-sizing plan |
| `neural_intelligence.py` | V18 neural-intelligence additive layer |
| `marketintel_direction.py` | Direction/evidence ledger functionality |
| `marketintel_market_sensing.py` | Market-sensing module |
| `pre_inflection_intelligence.py` | Evidence-gated pre-inflection scoring |
| `consumer_voc.py`, `consumer_review_runner.py` | Consumer VOC/review workflows |
| `storage_architecture.py` | PostgreSQL and optional R2 archive architecture/health |
| `scripts/migrate_render_to_neon.py` | Guarded Render PostgreSQL to Neon migration utility |
| `requirements.txt` | Python runtime dependencies |
| `render.yaml` | Render blueprint configuration (review against live Render settings; they can differ) |
| `tests/` | Unit, API, integration, evidence-gate, storage and readiness tests |
| `.github/workflows/` | CI, forecast integration, exchange ingestion, source refresh, smoke and monitor workflows |

### Existing project design documents

Read these before refactoring:
- `EXCHANGE_INGESTION_BACKTESTING.md`
- `ZERO_COST_STORAGE_ROLLOUT.md`
- `PRE_INFLECTION_INTELLIGENCE.md`
- `MARKETINTEL_MARKET_SENSING.md`
- `docs/marketintel-2026-12-11-release.md`

The README is the entry point, but its configuration notes must be reconciled with the live Render settings and current provider state.

## 3. Delivered feature inventory

### 3.1 Core research and decision support
- FastAPI app, dashboard, interactive API documentation and readiness surface.
- Evidence-labelled market direction and scenario analysis.
- Bear/base/bull scenario calculations, including expected return, loss probability and wait/re-enter comparisons. Probabilities and assumptions are supplied by an analyst with dated evidence; the engine must not fabricate them.
- Authenticated trade preflight; preflight is not order placement.
- Risk planner with 50/200-day reference zones, ATR-based invalidation, volume-confirmed breakout conditions, risk-budget sizing and maximum-position cap. Inputs are caller-supplied; it does not independently verify live quotes or source truth.
- Market-data adapter with source freshness/provenance checks and contextual news/RSS support.
- Market-open verification module for source hierarchy and cross-checking.

### 3.2 Exchange ingestion and backtesting
- NSE daily full-bhavcopy adapter and bounded historical backfill route.
- Normalized OHLCV and filing/evidence ingestion interfaces.
- Authenticated exchange-ingestion and backtest API routes.
- Baseline momentum backtest using prior-close signals and next-session-open execution, with configurable holding period, costs/slippage and chronological split.
- BSE EOD and NSE/BSE filings require authorized provider URLs, allowlisted hosts and relevant entitlements.
- Current EOD NSE adapter is not proof of a fully licensed, reconciled, real-time exchange feed.

### 3.3 IPO intelligence
- IPO feed and Apply-vs-Wait/Avoid logic.
- Issuer business-demand factors: end-customer demand, category growth, penetration, retention, pricing power, distribution, defensibility, unit economics, cash conversion, profitability, valuation, issue structure and governance.
- QIB logic distinguishes anchor allocation before opening from non-anchor live QIB demand after opening.
- GMP is contextual/unofficial only, not proof of listing return.
- Evidence URLs/timestamps and analyst-provided factor scores are structurally checked; source truth is not automatically proven by URL validation.

### 3.4 Pre-inflection, sector and neural modules
- Pre-inflection evidence scoring for potential 2–8 quarter operating/earnings inflections.
- Market sensing and sector-to-company analysis.
- V18 neural intelligence additive layer: dated event ledger, relationship graph, scenario propagation, research-quality gate, auditable memory and specialist domains. Confirm actual route mounting and persistence before treating all features as operational.
- Consumer VOC/review workflows.

### 3.5 Forecast engine
- Separate Render service, same repository, branch `marketintel-forecast-engine-deploy`.
- MarketIntel proxy routes to forecast service using `MARKETINTEL_FORECAST_ENGINE_URL` if set, otherwise its default service URL.
- Forecast service exposes health, technical/scenario, walk-forward validation, factor requirements and decision routes. Decision endpoint intentionally fails closed/disabled (HTTP 409 in the recorded live smoke).
- Forecast validation module includes chronological folds/metrics and research-only promotion gate. Passing synthetic/unit tests or HTTP health is not evidence of predictive edge.
- Forecast service CI runs #28 (`48823631936`) and #29 (`48824156307`) were reported passing unit/compile/import and deployed smoke checks; confirm latest runs live before relying on them.

## 4. Pull request and change history

The repository PR list was inspected. Merged PRs below are the recorded delivery history; closed-but-unmerged PRs are not shipped changes.

| PR | Recorded purpose | Result |
|---:|---|---|
| #1 | Production readiness: dashboard, DB diagnostics, trade preflight | Merged 2026-12-03 |
| #2 | Fix Starlette runtime readiness tests | Merged 2026-12-03 |
| #3 | Evidence-gated probability scenario decision engine | Merged 2026-12-04 |
| #4 | Readiness dashboard regression label | Merged 2026-12-04 |
| #5 | Harden IPO evidence verification and regression tests | Merged 2026-12-04 |
| #6 | Credential-free official exchange IPO feed | Merged 2026-12-04 |
| #7 | Market Sensing v2 | Merged 2026-12-09 |
| #8 | Evidence-gated Pre-Inflection Intelligence | Merged 2026-12-11 |
| #9 | Automated NSE/BSE evidence ingestion and historical backtesting | Merged 2026-12-11 |
| #10 | Duplicate IPO business-demand/competitor/customer-trust proposal | Closed, not merged |
| #11 | IPO business-demand, competitor ecosystem and customer-trust intelligence | Merged 2026-12-11 |
| #12 | Forecast engine runtime dependencies | Merged to forecast deployment branch 2026-12-11 |
| #13 | Integrate isolated forecast engine into MarketIntel API | Merged 2026-12-11 |
| #14 | Bootstrap database schema and expose readiness | Merged 2026-12-11 |
| #15 | Integrate MarketIntel V18 Neural Intelligence Engine | Merged 2026-12-11 |
| #16 | Neon + R2 storage rollout foundation | Merged 2026-12-11 |
| #17 | Storage archive verification NameError fix | Closed, not merged; superseded |
| #18 | Evidence-gated historical entry and risk planner / forecast validation | Merged to main 2026-12-11 |
| #19 | Gate technical forecasts on out-of-sample validation | Merged to `marketintel-forecast-engine-deploy` 2026-12-11 |
| #20 | Fix storage archive verification on current main | Merged to main 2026-12-11 |

Useful PR links:
- https://github.com/visvin02-tech/Market-Intel/pulls
- https://github.com/visvin02-tech/Market-Intel/pull/18
- https://github.com/visvin02-tech/Market-Intel/pull/19
- https://github.com/visvin02-tech/Market-Intel/pull/20

## 5. CI, scheduled workflows and automation

### GitHub Actions workflows in main
- `.github/workflows/ci.yml` — three-barrier recovery pipeline.
- `.github/workflows/forecast-integration-ci.yml` — forecast/risk/storage compile/import/test subset.
- `.github/workflows/exchange-ingestion.yml` — scheduled authenticated exchange ingestion.
- `.github/workflows/market-data-refresh.yml` — scheduled source refresh.
- `.github/workflows/production-smoke.yml` — post-deploy production route smoke.
- `.github/workflows/post-test-health-monitor.yml` — post-test API health monitoring.
- `.github/workflows/consumer-voc-review.yml` — consumer review/VOC workflow.

Recorded examples:
- MarketIntel source refresh run `48827974829`, run #156, completed success on 2026-12-11 16:42:33 UTC.
- Production route-smoke run `48824616964` was reported successful.
- Recovery workflow run `48824617014` was reported successful overall, but barriers 2 and 3 were skipped because barrier 1 passed. This is not evidence that all three barriers independently passed.
- Forecast engine CI runs #28 and #29 were reported successful. The forecast deployment smoke included expected fail-closed `/decision` response 409.

### ChatGPT scheduled automations (observed active at handoff)
1. **MarketIntel — Hourly Live Surveillance** — active, hourly; task ID `Automation_08e274cdf35c8191a7473050350e68c0`; next run recorded as 2026-12-11 23:44 IST.
2. **MarketIntel Evening — Market Close** — active, daily 21:30 IST; task ID `Automation_879dd460d8008191ad7a18746e5d7652`; next run 2026-12-12 21:30 IST.
3. **MarketIntel Morning — Market Brief** — active, daily 09:00 IST; task ID `6afe71469cbc8191b040896720cff48b`; next run 2026-12-12 09:00 IST.

These ChatGPT automations are not the same thing as GitHub Actions. Keep both schedules documented and independently monitored.

## 6. Render production topology

### Main API
- Service ID: `srv-dc7rcbvlk1mc73fk1j1g`
- Name: `marketintel-v12-o4qc`
- Region: Oregon
- Runtime: Python
- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Health path: `/api/health`
- Plan: Free
- Service URL: https://marketintel-v12-o4qc.onrender.com

### Forecast API
- Service ID: `srv-dcai65p7lnhs73bkr7ng`
- Name: `marketintel-forecast-engine`
- Region: Singapore
- Runtime: Python
- Build: `pip install -r requirements.txt`
- Start: `uvicorn forecast_api:app --host 0.0.0.0 --port $PORT`
- Plan: Free
- Service URL: https://marketintel-forecast-engine.onrender.com
- Deployment branch: `marketintel-forecast-engine-deploy`

Both Render service configurations reported an IP allowlist of `0.0.0.0/0` at the time inspected. This means the services are publicly reachable at the network layer; do not assume the forecast endpoints are authenticated. Perform an explicit endpoint-by-endpoint authentication/security review and restrict access where possible. Never put tokens into URLs or logs.

### Deployment history at handoff
Main current live deployment:
- `dep-dce26pl9fdbs73en8gm0`
- SHA `fb276c4018d0255b4832cfcfb3952f47953a3927`
- status `live`

Forecast current live deployment:
- `dep-dce26ogn74is738pe56g`
- SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`
- status `live`

Previous deployments are retained in Render history; inspect them before rollback or redeployment. Never blindly repeat a deployment or migration.

## 7. Database and archive status — critical unresolved area

### Known state
- A Render PostgreSQL 16 instance was identified: `dpg-dc7rebl9el5s7390udi0-a`.
- Region: Singapore; plan: Free; no HA and no connection pool; recorded expiry 2027-01-01.
- Main app is in Oregon. This is a region mismatch and increases latency/operational risk.
- A prior single-statement read-only SQL query succeeded through the Render connector; a public-schema query returned zero tables in that observation.
- A later connector attempt failed with a network/allowlist error mentioning source IP `216.24.60.108/32`; previously recorded allowlist entries were `216.24.60.109/32` and `216.24.60.110/32`. Recheck current connector IP and current allowlist before any change. Do not widen to `0.0.0.0/0`.
- Direct Render service-level environment key listing showed `MARKETINTEL_API_TOKEN` and `PYTHONUNBUFFERED` for main; forecast service showed `PYTHONUNBUFFERED`. Linked environment groups were not inspected. Therefore, the absence of `DATABASE_URL`, forecast URL, or R2/provider variables is **not established**.
- The code's storage rollout describes Neon PostgreSQL in Oregon as the intended durable system of record and Cloudflare R2 as optional archive. No Neon/R2 credentials, live archive upload, verified backup, or production cutover were established.
- `render.yaml` describes a free Oregon database, but live Render resources do not necessarily match the blueprint. Treat the live service dashboard as authoritative.

### Required safe sequence (do not skip)
1. Inspect linked Render environment groups and current service env **key names only**. Never display secret values.
2. Verify the current DB connector route and source IP; request owner authorization before adding a narrow allowlist entry.
3. Confirm the exact internal PostgreSQL connection string via Render's secure dashboard/approved secret mechanism. Never retrieve or paste it into chat or Git.
4. Confirm which database the app uses at runtime through a safe diagnostic (database type/host fingerprint masked, region, schema/table counts; never print credentials).
5. Take and verify a logical backup before schema or migration work.
6. Provision/confirm same-region durable PostgreSQL only after owner approval of provider, plan and cost. Current design docs propose Neon in AWS Oregon; no paid plan or billing action is authorized.
7. Apply schema migrations to a staging target, verify expected tables and row counts, then read/write/restart persistence and backup/restore.
8. Only after backup, data-preservation and rollback checks, request explicit approval for production cutover.
9. Configure R2 only after owner provisions bucket and least-privilege credentials; test upload, metadata, SHA-256, restore and lifecycle policy.
10. Keep source DB intact through rollback window.

## 8. Market-data feeds and historical dataset

### Implemented interfaces are not equivalent to live feed entitlement
- NSE EOD full bhavcopy adapter is present.
- BSE EOD and NSE/BSE filing JSON adapters require configured authorized/licensed provider endpoints.
- Host allowlisting is required through `MARKETINTEL_EXCHANGE_PROVIDER_HOSTS`.
- Relevant env keys documented in repository include `MARKETINTEL_BSE_EOD_JSON_URL`, `MARKETINTEL_NSE_FILINGS_JSON_URL`, `MARKETINTEL_BSE_FILINGS_JSON_URL`, and provider host allowlist.
- The exchange workflow uses GitHub secret `MARKETINTEL_API_TOKEN` and optional repository variable `MARKETINTEL_API_BASE`; it POSTs `/api/exchange-intelligence/ingest/run` and expects `"status":"SUCCESS"`.
- Earlier readiness notes reported the GitHub secret missing. Recheck secret presence by workflow behavior only; never reveal its value.
- No licensed/live market-data entitlement or reconciled live feed has been independently established.

### Five-year point-in-time dataset — not yet present/accepted
The project still needs a common reproducible dataset with:
- adjusted OHLCV and total-return treatment;
- historical point-in-time universe membership, including delisted securities;
- splits, dividends, rights and other corporate actions;
- filings/fundamentals timestamped by public availability;
- index/sector breadth;
- rates, FX, commodities and macro vintage timestamps;
- derivatives/flows only where legally available;
- event/news only as secondary features;
- data provenance, hashes, coverage, duplicate and correction policy.

Do not claim survivorship-free backtesting until these data exist and pass reconciliation.

## 9. Forecast validation contract — mandatory

For retrospective comparisons, freeze the information cutoff at **2026-11-11**. Exclude any item published after that date, including revised filings/macro values and corporate actions. Keep current monitoring in a separate timestamped dataset.

The full forecast engine must be audited, not just the MarketIntel proxy:
- branch `marketintel-forecast-engine-deploy`, forecast service deployment SHA above;
- model code and dependencies;
- feature construction and point-in-time pipeline;
- training dataset, artefact versions and scheduled retraining;
- prediction logs and durable writes;
- API health/readiness and deployed SHA.

Required candidate families, horizon-specific:
- zero/mean-return and random-walk baselines;
- momentum/mean-reversion;
- AR/ARIMA/ETS;
- regularized linear/logistic models;
- tree ensembles;
- EWMA/GARCH where data support them;
- sequence models only if data volume justifies them;
- ensembles only from out-of-fold predictions.

Required evaluation:
- expanding and rolling walk-forward; nested validation; purge and horizon-length embargo;
- all preprocessing, feature selection, tuning, calibration and regime identification fit inside each training fold;
- final untouched holdout; multiple seeds and regimes/subperiods;
- return MAE/RMSE/MASE and skill vs simple baselines; directional/balanced accuracy and ROC/PR where appropriate; Brier/log-loss, calibration/ECE and interval coverage;
- rank IC where cross-sectional;
- after-cost CAGR, Sharpe/Sortino, max drawdown, turnover, hit rate, profit factor and tail loss, with Indian taxes/charges, slippage, liquidity/impact and gap assumptions;
- dependence-aware bootstrap/CI, Diebold-Mariano or HAC comparison, multiple-testing correction, deflated Sharpe/backtest-overfit checks;
- ablations and stress tests for crisis, sideways/trending, rotation, event/gap, stale/conflicting data, outliers, corporate actions, illiquidity and execution delay;
- drift monitoring and abstention.

Every decision object must include horizon, scenario probabilities, expected-return distribution/interval, catalysts and contrary evidence, entry/invalidation/ATR stop, exit logic, sizing, portfolio/sector exposure, event risk, calibration and source freshness, plus TRADE/WAIT/NO TRADE.

Promotion is allowed only if a candidate beats relevant simple baselines on untouched OOS data, has robust positive net value after realistic costs, calibrated uncertainty, acceptable drawdown/tail risk, regime stability and independent reproducibility. Otherwise label RESEARCH_ONLY / NO_TRADE. Do not infer model superiority from code compilation, API 200, synthetic tests or one favourable period.

**Current acceptance: not passed.** Existing forecast CI validates code and smoke behavior, not the statistical promotion contract.

## 10. Milestone ledger and next actions

Target windows below are planning estimates from the programme, not commitments. Status is based on evidence available at handoff.

| Phase / owner | Status | Dependency | Next action | Acceptance test | Blocker |
|---|---|---|---|---|---|
| P0 Production integrity / Platform | Partial | Render access, runtime diagnostics | Verify main and forecast readiness, app versions, route inventory, linked env groups, DB actually used | Deployed SHA, all required routes, runtime DB fingerprint, no secret leakage | DB connectivity/config ambiguity; region mismatch |
| P1 Integration / Backend + QA | Partial | Green CI and review | Recheck PR #18/#20 merges, forecast branch PR #19, all workflows and security tests | Complete relevant suites and post-deploy route smoke; verify deployed SHA | Main app deploy trails workflow-only commits; auth/security review |
| P2 Durable infrastructure / DevOps | Blocked | Owner approval, DB access, backup | Confirm connection/allowlist, backup, same-region durable DB plan, migration rehearsal | Table/row checks, restart persistence, restore rehearsal, rollback plan | Free DB expiry 2027-01-01; region mismatch; credentials not verified; possible cost |
| P3 Official data / Data engineering | Blocked | Authorized feed and provider credentials | Validate NSE EOD, authorized BSE EOD and filings, freshness/provenance/rate limits | EOD + controlled live snapshot, duplicate/outage tests, independent reconciliation | Licensed entitlement/provider keys not verified |
| P4 Forecast and research / Quant | Blocked for promotion | Point-in-time data, audited engine | Build five-year dataset; run horizon-specific OOS trials; refresh Aurobindo/pharma peers and Milky Mist case study | Full scorecard and promotion protocol in §9 | Dataset and independent engine audit not complete |
| P5 Operational acceptance / QA-SRE | Partial | P0–P4 | Test auth, recovery, stale-feed, source conflict, backup/restore, load, alerts and runbooks | E2E signed go-live scorecard; every critical failure causes safe abstention | Database/feed/forecast dependencies |

For every task, keep a ledger record with: evidence link, owner/function, dependency, target window, status, last attempt timestamp, bounded retry count, next action, acceptance test and blocker. Do not mark a phase passed because a dependent phase's code exists.

## 11. Global framework benchmark work still required

Use only public source and public documentation. Compare patterns (not unsupported marketing claims) against:
- QuantConnect LEAN — event-driven engine, data normalization, deterministic backtest/live architecture.
- NautilusTrader — event-driven trading/backtesting parity, execution/risk architecture.
- MLflow — experiment tracking, artefact lineage, model registry and promotion controls.
- Other clearly documented open-source systems as relevant.

Record exact source URLs, license, reusable design pattern, MarketIntel gap, proposed implementation and a reproducible acceptance test. Do not inspect private systems or copy code without license review.

## 12. Security, credentials and operating rules

- Never commit secrets, tokens, DB URLs, API keys or broker credentials.
- Do not expose secret values in logs, chat, screenshots, test artefacts or issue comments. Names-only inventory is acceptable.
- Do not purchase/upgrade plans, alter billing, rotate credentials, change allowlists, migrate or cut over data without the appropriate owner approval.
- Use least privilege and narrow network allowlists. Both Render services were observed with public network allowlist `0.0.0.0/0`; assess and restrict.
- Do not bypass failing CI, merge unreviewed changes or blindly redeploy.
- Before a retry, classify failure as transient, deterministic, configuration or external dependency; capture logs; fix the cause; rerun the focused job, then full workflow and cross-service smoke.
- No trading, broker execution or IPO application by automation.
- Critical missing/stale/conflicting inputs must produce NO TRADE / NO ACTION, not an invented fallback.

## 13. First-day checklist for the incoming coder

1. Clone the repository and inspect `README.md`, this handoff, release notes and the five module/design documents in §2.
2. Check out `main`; record its SHA. Separately inspect `marketintel-forecast-engine-deploy` and compare it with the live forecast deployment.
3. Read `main.py` first, then trace router imports/mounts to each module in §3. Generate OpenAPI route inventory from the deployed and local app and diff them.
4. Inspect each GitHub Actions workflow and latest run/job conclusion. Treat skipped jobs as not tested.
5. Inspect both Render services and recent deploy history. Verify service SHA vs Git branch SHA; do not redeploy merely to remove workflow-only drift.
6. Verify authentication middleware for every POST route and forecast endpoint. Resolve the public allowlist concern.
7. Establish runtime DB identity and schema with safe diagnostics. Do not migrate or write production data before backup/approval.
8. Establish which feeds really work by running a bounded EOD snapshot and independent reconciliation. A configured URL is not feed acceptance.
9. Audit forecast service code and artifacts, then build the point-in-time dataset and evaluation pipeline. Keep forecast decisions research-only until the statistical gate passes.
10. Update this ledger with dated evidence and create focused PRs. Require CI, review, deployment verification and rollback plan for every release.

## 14. Evidence links

- Repository: https://github.com/visvin02-tech/Market-Intel
- Main branch: https://github.com/visvin02-tech/Market-Intel/tree/main
- PR history: https://github.com/visvin02-tech/Market-Intel/pulls
- Actions: https://github.com/visvin02-tech/Market-Intel/actions
- Render main dashboard: https://dashboard.render.com/web/srv-dc7rcbvlk1mc73fk1j1g
- Render forecast dashboard: https://dashboard.render.com/web/srv-dcai65p7lnhs73bkr7ng
- Main API health: https://marketintel-v12-o4qc.onrender.com/api/health
- Main readiness: https://marketintel-v12-o4qc.onrender.com/api/system/readiness
- Forecast API health: https://marketintel-forecast-engine.onrender.com/health

---

**Handoff conclusion:** MarketIntel has a substantial integrated research/decision-support codebase and live Render deployments. It is not yet certified as a reliable live investment-decision platform. The incoming engineer's first priority is to verify and secure the production data/persistence path, then validate licensed feeds and the full forecast engine with point-in-time historical data. Preserve fail-closed NO TRADE behavior until those acceptance gates are independently passed.


---

## 15. Surveillance update — 2026-12-11 23:16 IST

This section supersedes earlier assumptions where current evidence differs.

### Current repository / PR state
- Main remains at `a0f36b7395036fb58e05bbf859404d93197651a0`.
- Forecast deployment branch remains at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Documentation PR #21 is open and mergeable; it is not merged: https://github.com/visvin02-tech/Market-Intel/pull/21
- PR #21 head commit: `1d8e50a91ff014836f1b61c1a05cb358e6cba53f`.
- Its CI run #107 (`48829433466`) completed success. Job details show Barrier 1 passed; Barriers 2 and 3 were skipped by workflow conditions because Barrier 1 passed. The workflow's final status is green, but this does not mean three independent barriers passed.

### New critical exchange-ingestion failure
- Workflow: MarketIntel exchange evidence ingestion, run #1, ID `48834465205`.
- Created: 2026-12-11 17:16:53 UTC.
- Result: FAILURE.
- Job: `ingest`, job ID `150157334716`.
- Exact failing step: `Validate production configuration`.
- Log diagnosis: GitHub Actions repository secret `MARKETINTEL_API_TOKEN` is missing/empty. The ingestion POST was skipped; no feed ingestion was attempted.
- Classification: external configuration / credential prerequisite, not a transient HTTP or exchange-provider failure.
- Retry count: 0 retries (do not rerun unchanged; a secret must first be configured by an authorized repository owner).
- Required action: owner securely add the existing matching API token as GitHub Actions secret `MARKETINTEL_API_TOKEN`, ensuring it matches the Render service token. Do not paste the value into chat, code, logs or documentation. Then dispatch the workflow once and validate returned ingestion status and stored row freshness.
- Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/48834465205

### Current Render / DB verification
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: active, Oregon, Free, auto-deploy from main, publicly reachable network allowlist `0.0.0.0/0`; live deployment remains `dep-dce26pl9fdbs73en8gm0` at `fb276c4018d0255b4832cfcfb3952f47953a3927`.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`: active, Singapore, Free, auto-deploy from `marketintel-forecast-engine-deploy`, public network allowlist `0.0.0.0/0`; live deployment remains `dep-dce26ogn74is738pe56g` at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Direct Render service env key-name listings: main `MARKETINTEL_API_TOKEN`, `PYTHONUNBUFFERED`; forecast `PYTHONUNBUFFERED`. These listings exclude linked environment groups. Never infer linked-group absence from these results.
- PostgreSQL `dpg-dc7rebl9el5s7390udi0-a` is available, PostgreSQL 16, Singapore, Free, no HA, no pool, expires 2027-01-01 06:14:06 UTC.
- Current database allowlist returned by Render: `223.237.30.176/32`, `216.24.60.109/32`, `216.24.60.110/32`.
- Fresh read-only connector query at this surveillance cycle again failed. Render explicitly reports the connector source IP `216.24.60.108/32` is not on the allowlist. This supersedes the earlier assumption that connector SQL was currently reachable. No allowlist change was made. Safe owner action: authorize only the exact /32 if the connector must be used; never widen to all addresses. Alternatively use the secure Render dashboard / app-private route for DB inspection.
- Because SQL could not connect, current public table count and current schema state are unverified in this cycle. A previous observation returned zero public tables; do not treat that as a fresh query result.
- Main app is Oregon and this database is Singapore. Runtime `DATABASE_URL` linkage remains unverified; direct env listing alone is insufficient.

### Health and monitoring evidence
- Post-test monitor run #260, ID `48829522667`, completed success at 2026-12-11 16:51:13 UTC.
- Recent Render request logs during 17:02 UTC show repeated `GET /api/health` HTTP 200 for main app. This verifies that route only, not full readiness or DB persistence.
- Forecast engine CI runs #28 (`48823631936`) and #29 (`48824156307`) are successful at SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. These are code/smoke checks, not statistical model promotion.

### Updated priority ledger
| Priority | Owner/function | Status | Last attempt / retry | Next action | Acceptance test | Blocker |
|---|---|---|---|---|---|---|
| P0 main health/SHA | Platform | Partial | 2026-12-11 17:02 UTC logs; read-only | Verify live readiness and runtime DB identity | SHA + readiness + route checks + DB fingerprint | DB linkage unknown |
| P1 documentation handoff | Backend/docs | CI passed, PR open | Run #107; 0 retries | Review and merge PR #21 under normal repository review | PR merged, content visible on main | Awaiting review/merge |
| P1 exchange ingestion | Data engineering / repo owner | Blocked | Run #1 failed at secret validation; 0 retries | Owner configures matching GitHub Actions secret securely | Workflow POST succeeds; ingestion result and persisted fresh rows independently verified | Missing `MARKETINTEL_API_TOKEN` GitHub secret |
| P2 PostgreSQL | DevOps / DB owner | Blocked | Latest read-only query failed; no retry | Securely verify runtime URL and decide narrow connector allowlist or dashboard route | Connection, schema, migration, backup/restore, persistence | Connector IP `216.24.60.108/32` not allowed; region mismatch; free expiry |
| P3 licensed data | Data engineering / provider owner | Blocked | No authorized live reconciliation | Confirm entitlements and credentials; then run bounded snapshots | Timestamp/freshness/coverage/provenance/reconciliation/outage tests | Provider entitlement and keys not verified |
| P4 forecasting | Quant research | Research only | CI #29 success; no real-data scorecard | Build point-in-time dataset and horizon-specific OOS tests | Full statistical promotion protocol in §9 | No accepted five-year dataset / statistical evidence |
| P5 security/resilience | Security + SRE | Partial | Render config inspected | Review public service allowlists and endpoint authentication; run recovery and restore tests | Auth negative tests, fail-closed fault injection, restore and load evidence | Both web services expose `0.0.0.0/0`; full security review outstanding |

**Current decision:** RESEARCH ONLY / NO TRADE. Do not retry the exchange-ingestion workflow until the repository secret has been securely configured. Do not change database allowlists, credentials, plans, billing, storage or production data without owner approval.


## 16. Public open-source platform benchmark — research notes

Sources reviewed on 2026-12-11 (public documentation only; no proprietary systems or restricted datasets accessed):

| Framework | Public pattern to learn from | MarketIntel gap / proposed design | Testable acceptance |
|---|---|---|---|
| QuantConnect LEAN | Event/time-frontier based streaming model limits an algorithm to information available at simulated time; documents data normalization and live/backtest timing differences. | Make every bar, filing, macro release and corporate action carry both event time and first-publication/availability time. Replay only events available at each decision timestamp. Explicitly model adjustment mode and corporate-event indicator resets. | A point-in-time replay test proves no future event is visible; split/dividend fixtures produce identical intended normalization in research and production; delayed custom data is unavailable before its true publication time. |
| NautilusTrader | Shared core components across backtest/sandbox/live; explicit event processing order, deterministic trade IDs, data catalog, venue models, and separate reconciliation concerns. | Keep MarketIntel strategy/risk logic independent of transport; define normalized event contracts and deterministic replay IDs. Separate market-data ingest, signal generation, risk preflight and any future execution adapter. | Replaying the same immutable dataset/config produces identical signal/trade ledger hashes; duplicate events are idempotent; recovery reconciles persisted state against source events. |
| MLflow | Experiment tracking plus model registry with run-to-model lineage, immutable versions, aliases/tags and backend-store requirements. | Add model registry/experiment lineage: dataset hash and point-in-time cutoff, code SHA, dependency lock, feature schema, fold boundaries, seed/config, metric report, artefact hash, reviewer and promotion decision. PostgreSQL + durable object store are prerequisites for reliable lineage. | A model cannot be promoted without a complete lineage record; staging/candidate/champion aliases can be rolled back; restore test recovers registry metadata and artefacts. |

### Public references
- LEAN algorithm engine / streaming time frontier: https://www.quantconnect.com/docs/v2/writing-algorithms/key-concepts/algorithm-engine
- LEAN time semantics and look-ahead prevention: https://www.quantconnect.com/docs/v1/key-concepts/understanding-time
- LEAN historical data timing and provider precedence: https://www.quantconnect.com/docs/v2/writing-algorithms/historical-data/live-trading
- NautilusTrader architecture overview: https://nautilustrader.io/docs/latest/concepts/overview/
- NautilusTrader backtest execution sequencing and deterministic IDs: https://nautilustrader.io/docs/latest/concepts/backtesting/execution-flow/
- NautilusTrader backtest/live differences and reconciliation: https://nautilustrader.io/docs/latest/concepts/live/
- MLflow model registry lineage/versioning: https://mlflow.org/docs/latest/model-registry/
- MLflow experiment tracking and backend store integration: https://mlflow.org/docs/latest/tracking/

### Implementation recommendation (not yet implemented)
1. Add a canonical event envelope: `event_id`, `source_id`, `source_class`, `instrument_id`, `event_time`, `published_at`, `observed_at`, `ingested_at`, `revision_of`, `payload_hash`, `schema_version`.
2. Store raw immutable source payloads and normalized events separately; preserve revisions rather than overwriting history.
3. Build one deterministic event replay interface used by backtests, forecast feature generation and paper simulation.
4. Separate strategy evaluation from order/execution adapters. Keep broker execution disabled.
5. Introduce experiment/model registry lineage only after durable PostgreSQL and object storage are verified.
6. Add reconciliation and recovery tests for duplicate, late, revised, out-of-order and missing events.

These are architecture recommendations derived from public docs, not claims that MarketIntel already implements LEAN/NautilusTrader/MLflow functionality. Check each framework's current license before reusing any source code.
