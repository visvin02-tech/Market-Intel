# MarketIntel Completion Programme Logbook

**Record date:** 2026-12-13 (Asia/Kolkata)  
**Repository:** https://github.com/visvin02-tech/Market-Intel  
**Branch:** `marketintel-completion-logbook-2026-12-13`  
**Status:** Active engineering record; not a production-readiness certificate.

## 1. Binding programme decisions

| Area | Decision | Implementation rule |
|---|---|---|
| Database | `same_region` | Prefer database and application in the same region, but only use a genuinely free option. Preserve source data and rollback path. |
| Market data | `existing` | Prefer already-authorised sources and public/open datasets. No new paid data feeds. |
| Spending | `approval_required` | No purchases, paid trials requiring payment details, paid upgrades, or paid service activation. |

**Global cost guard:** Free to inspect does not mean free to operate. Any provider with a paid tier must be kept to public documentation/review unless its free tier is explicit, no-card, and adequate for the test. Do not cross quotas or trigger paid usage.

## 2. Baseline audit — 2026-12-13

### Verified infrastructure
- Main Render service: `srv-dc7rcbvlk1mc73fk1j1g`, Oregon, Free plan, branch `main`, auto-deploy enabled, health path `/api/health`.
- Forecast service: `srv-dcai65p7lnhs73bkr7ng`, Singapore, Free plan, branch `marketintel-forecast-engine-deploy`, auto-deploy enabled.
- Both services currently allow `0.0.0.0/0`; this is a security-review item. No allowlist changes made.
- Main service direct environment key listing contains `MARKETINTEL_API_TOKEN` and `PYTHONUNBUFFERED`. Forecast service direct listing contains `PYTHONUNBUFFERED`. Linked environment groups are not represented in these lists; do not infer their absence.
- Existing Render PostgreSQL: `dpg-dc7rebl9el5s7390udi0-a`, PostgreSQL 16, Singapore, Free plan, status available, expiry 2027-01-01 06:14:06 UTC; no HA, pool, or read replicas.
- Read-only database inspection found zero tables in the public schema. This does not establish whether another schema is used, but application persistence is not demonstrated.
- Existing database and main app are in different regions. Forecast service and existing DB are currently co-located in Singapore; main app is in Oregon.
- Render main live deployment: `dep-dce26pl9fdbs73en8gm0`, SHA `fb276c4018d0255b4832cfcfb3952f47953a3927`.
- Forecast live deployment: `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- GitHub main HEAD recorded in repository handoff: `a0f36b7395036fb58e05bbf859404d93197651a0`.
- Historical intelligence implementation commit: `4857ec635d0357cb12da1de866cc3fcdb609fd87`. It contains `historical_intelligence.py`, route wiring, readiness changes and tests. CI runs #133 (three-barrier recovery) and #3 (production route smoke) passed on this commit. This SHA is five commits ahead of the deployed main SHA in the observed comparison. It is **not** yet proven to be the main branch's deployed code; inspect ancestry/PR state and verify the live release before claiming closure.
- Main branch code inspection shows historical router import and inclusion in the current main file, but the deployed service SHA is behind current main. The live HTTP endpoints could not be fetched through the available web inspection path in this audit. No fresh HTTP success is claimed.

### Current acceptance status
- Production integrity: **OPEN** — deployment drift, live HTTP/readiness verification, service auth/network review, and post-deploy smoke still required.
- Database: **OPEN** — existing DB is temporary, different-region, uninitialised in public schema; app connection via linked groups/runtime not confirmed.
- Market data: **OPEN** — public EOD sources are candidates; freshness, coverage, corporate-action treatment, source rights and ingestion reproducibility must be tested.
- Forecasting: **RESEARCH ONLY / NO TRADE** — CI success is not evidence of predictive edge.
- Intelligence modules: **CODE-PRESENT DOES NOT EQUAL ACCEPTED** — each module needs route, data, provenance, persistence and end-to-end tests.
- Audit trail: this repository logbook is version-controlled. Runtime DB audit persistence is not yet verified.

## 3. Free/open data-source exploration

### Candidate A — official NSE daily bhavcopy
- Official exchange-published EOD source is already referenced in `EXCHANGE_INGESTION_BACKTESTING.md`.
- Suitable as a primary source for daily OHLCV when the archive is accessible and the format is validated.
- Does not supply a complete, adjusted, point-in-time fundamental/event dataset by itself.
- Respect exchange terms; no scraping restrictions or access controls may be bypassed.

### Candidate B — TejHQ open pipeline and Hugging Face dataset
- Public repository: https://github.com/tejhq/tej-bazaar
- Public dataset: https://huggingface.co/datasets/tejhq/indian-markets
- Public project documentation describes NSE EOD coverage from 2010 and BSE from 2024-07-08, with raw prices, corporate actions, adjusted prices, symbol history and delivery data in Parquet.
- Repository code is described as MIT; exchange-originated data is not thereby relicensed under MIT. Review the dataset's own terms and provenance before operational use or redistribution.
- Use as an **independent candidate / cross-check**, not as a sole authoritative truth source. Verify hashes, timestamps, symbol identity, corporate actions, gaps and samples against official exchange records.
- No paid API tier is required for reviewing the public repository/dataset. Do not call paid API endpoints or purchase keys.

### Candidate C — other public historical datasets
- Public repository: https://github.com/aswinv90/indian-market-historical-data
- Its stated license restricts use to non-commercial research/personal use. Treat as a research-only candidate; do not integrate into a commercial/proprietary production workflow unless the licence is confirmed compatible.
- Do not use Yahoo/yfinance as the authoritative exchange feed; it is an unofficial source and redistribution/usage terms need separate review.

## 4. Free database and storage alternatives

| Option | Cost posture | Strength | Limitation / decision |
|---|---|---|---|
| Existing Render PostgreSQL | Free but expiring 2027-01-01 | Already provisioned; no new account needed | Singapore vs Oregon; empty public schema; expiry; not accepted as durable production DB. Keep read-only/temporary until safely retired. |
| Self-managed PostgreSQL on an already-owned always-on host | No hosted database bill; hardware/network still has operating cost | Full region/control choice; open-source PostgreSQL | Only viable if a stable host, power, network, backups and access controls already exist. Do not assume this exists. |
| Supabase Free | $0 stated; 500 MB; pauses after one week inactivity; no automatic backups on Free | Managed PostgreSQL, easy prototype | Suitable for staging/experiments only, not a production system-of-record without tested backup/restore and pause constraints. |
| Neon Free | Evaluate only if currently no-card and adequate in Oregon | PostgreSQL-compatible managed option | Verify current free-tier region, quotas, suspension, storage and retention before choosing; never assume paid production guarantees. |
| GitHub + Hugging Face public Parquet + DuckDB | Public/free access subject to platform limits and data terms | Excellent for immutable datasets, reproducible research and versioned artifacts | Not a transactional app database; public data must contain no secrets or private user records. |
| SQLite/DuckDB local | Open source, no hosted service cost | Offline research, unit tests, reproducible backtests | Not durable on ephemeral Render filesystem; do not claim production persistence. |

**Preferred zero-purchase architecture for now**
1. Keep PostgreSQL as the target relational design, but do not cut over to the expiring Render database.
2. Use DuckDB/Parquet for research datasets and reproducible historical experiments.
3. Store public dataset snapshots, manifests, checksums, schema versions and experiment outputs in a public or private repository with no secrets. Use Git LFS/artifact limits carefully; do not commit large raw datasets blindly.
4. Store source code, migrations, model cards, tests, configuration templates, release manifests and logbook in Git.
5. For runtime audit persistence, require a verified durable database. If no reliable free managed database or existing always-on host is available, label runtime persistence **NOT ACCEPTED** rather than silently falling back to ephemeral SQLite.
6. Evaluate free same-region PostgreSQL candidates with a benchmark and backup/restore test before any production cutover.

## 5. Engineering and validation protocol

### Production integrity
1. Reconcile `main` ancestry, the historical engine commit, PR merge status and Render deployment SHA.
2. Run CI, dependency/security checks and the production route smoke after the exact release is deployed.
3. Probe health, readiness, storage, market-data, exchange, backtest, forecast-proxy, risk and historical routes.
4. Verify unauthenticated writes are rejected, authenticated writes are gated, and secrets never appear in logs.
5. Review public network allowlists; narrow only after confirming legitimate caller paths and a rollback plan.
6. Confirm startup schema migration, restart persistence and audit-log durability.

### Data integration
1. Build a source registry with source class, official URL, license/terms, update cadence, coverage, timestamp convention, corporate-action policy, rate limits and fallback rank.
2. Ingest official NSE EOD first; cross-check sample days/symbols against independent public Parquet sources.
3. Record raw payload hash, retrieval time, source URL, parser version, schema version and row counts.
4. Add data-quality gates for duplicates, missing sessions, stale observations, split/dividend discontinuities, symbol changes, outliers and impossible OHLC relationships.
5. Treat BSE, fundamentals, filings, macro and IPO demand as separate source classes; no fabricated or inferred coverage.
6. Every feed failure or conflict must be visible and fail closed.

### Forecast and historical validation
- Information cutoff: **2026-11-11** for the specified historical evaluation.
- Preserve point-in-time availability timestamps; no future leakage from filings, revised macro values, constituents, corporate actions or symbol mappings.
- Require adjusted total-return prices and explicit treatment of dividends, splits, delistings, suspensions, survivorship and liquidity.
- Compare simple baselines (buy/hold, equal-weight, momentum, mean reversion) with regularised linear models, tree ensembles and any neural models; keep model families isolated and reproducible.
- Use expanding/rolling walk-forward folds, purging/embargo where labels overlap, nested model selection, and a final untouched holdout.
- Include brokerage, taxes/fees, spread, slippage, market impact, turnover, capacity and execution timing assumptions.
- Report CAGR, volatility, Sharpe/Sortino, max drawdown, hit rate, payoff, turnover, exposure, tail loss, calibration, confidence intervals and benchmark-relative metrics.
- Test regimes, sectors, liquidity buckets, long/short directions, and robustness to parameter perturbation.
- Record model version, code commit, dataset manifest hash, parameters, seed, folds, metrics and failure reasons.
- No strategy promotion unless it beats appropriate baselines after costs, survives holdout/stress tests and has reproducible evidence. Otherwise return **NO TRADE / RESEARCH ONLY**.

### Intelligence-module acceptance
For IPO, sector-to-company, pre-inflection, market sensing, neural intelligence, consumer VOC and risk modules:
- route mounted and reachable;
- input schema and validation tests;
- source evidence with timestamps and provenance;
- independent corroboration and contrary evidence;
- stale/missing/conflicting data tests;
- persistence and audit trail tests;
- deterministic replay and versioned output;
- UI reflects the same backend state;
- no unsupported conclusion or automatic order/application.
A module is accepted only when every applicable test is green and evidence is attached to the logbook.

## 6. Development and deployment record convention

Every work unit must append an entry here or in a linked dated addendum:
- timestamp (UTC and Asia/Kolkata);
- owner/agent;
- objective and acceptance criteria;
- repository branch, commit SHA and changed files;
- dependencies and license review;
- commands/workflows/tests run and exact run IDs;
- deployment ID, deployed SHA and smoke results (if deployed);
- dataset/source version and checksum (if applicable);
- DB migration version and backup/restore evidence (if applicable);
- outcome: PASS / PARTIAL / BLOCKED / FAIL;
- residual risk, rollback path and next action.

Never record API keys, database URLs, passwords, private customer data or other secrets. Record variable names and secret-presence status only.

## 7. Append-only activity log

### 2026-12-13 — Baseline and policy reset
- Confirmed user decisions: same-region DB preference; existing data sources first; no spend without approval.
- Expanded operating policy: open-source/free only; public review of paid products is permitted, but no paid access or purchase.
- Audited Render services, deployment SHAs, direct environment key names and existing PostgreSQL metadata.
- Queried existing PostgreSQL read-only: zero public-schema tables.
- Compared deployed main SHA with historical intelligence implementation SHA; CI runs #133 and #3 passed, but live deployment of the historical SHA remains unverified.
- Checked current app URLs via web inspection; endpoints were inaccessible through that inspection channel. No live HTTP pass claimed.
- Created this version-controlled programme logbook on a non-production branch. No production configuration, data, credentials or billing was changed.

## 8. Immediate work queue

| ID | Work | Acceptance evidence | Status |
|---|---|---|---|
| MI-P0-01 | Verify PR/branch ancestry and exact main release content | commit graph and PR state | OPEN |
| MI-P0-02 | Verify live routes and post-deploy smoke for exact SHA | route matrix and run ID | OPEN |
| MI-P0-03 | Security review for public service allowlists and forecast auth | auth matrix, safe rollback | OPEN |
| MI-DB-01 | Inventory all free Oregon PostgreSQL options and an already-owned host option | quota/region/retention comparison | OPEN |
| MI-DB-02 | Verify linked environment groups and runtime DB fingerprint | redacted diagnostics | OPEN |
| MI-DATA-01 | Build official NSE + open Parquet cross-check prototype | coverage, checksum, source lineage report | OPEN |
| MI-DATA-02 | Confirm data license/terms and adjusted-price semantics | documented source approval | OPEN |
| MI-VAL-01 | Run cutoff-safe historical dataset audit | point-in-time data quality report | OPEN |
| MI-VAL-02 | Run reproducible walk-forward/holdout benchmarks | model scorecards and cost assumptions | OPEN |
| MI-INT-01 | Execute module-by-module integration acceptance | endpoint/test/provenance matrix | OPEN |
| MI-OPS-01 | Confirm durable audit-log architecture and backup/restore | persistence and recovery evidence | OPEN |

**Release gate:** Until MI-P0, MI-DB, MI-DATA and MI-VAL critical acceptance checks pass, MarketIntel remains RESEARCH ONLY / NO TRADE.


## 9. Append-only surveillance update — 2026-12-13 05:46 UTC / 11:16 IST

This section supersedes earlier baseline statements where explicitly noted; earlier entries are retained as historical records and are not rewritten.

- **Binding policy correction:** the controlling spending decision is ZERO PURCHASES. The older table entry `approval_required` above is superseded. No purchase, paid activation, paid endpoint, paid upgrade, payment method, or paid overage is permitted. Database target remains `same_region`; market-data preference remains `existing`.
- **GitHub main:** current main HEAD `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. PR #52 is merged at this SHA. It establishes the canonical authenticated admin API over the existing `development_logbook`, schema migration v3, append-only guards, readiness diagnostics and production smoke checks. The legacy `programme_logbook` remains preserved and non-canonical.
- **CI:** three-barrier run `49073144889` succeeded; production route smoke `49073144919` succeeded; post-test health monitor `49073243681` succeeded, all on main SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. Production smoke job completed successfully.
- **Render:** main service remains Oregon Free, branch `main`, auto-deploy enabled, public allowlist `0.0.0.0/0`. Render logs at 05:45:51–05:46:01 UTC show service restart/startup and successful route checks: health, risk-plan, forecast proxy, storage, market-data status, exchange-intelligence, backtest, readiness and historical health returned HTTP 200; historical RELIANCE decision returned expected 422 `INSUFFICIENT_HISTORICAL_BARS`; unauthenticated historical POST returned 401; unauthenticated development-logbook GET and POST returned 401. The exact current Render deployment ID was not exposed by the inspected service metadata; do not infer it from prior deployment IDs.
- **Runtime PostgreSQL:** Neon project `curly-band-84276734`, main branch `br-young-star-arqyrg6y`, database `marketintel`, PostgreSQL 16.16; 11 user tables. `schema_migrations` max version 3. Read-only counts: canonical `development_logbook` 11 rows; legacy `programme_logbook` 4 rows. Canonical table columns include TIMESTAMPTZ `recorded_at` and JSONB `details`. No row contents or credentials were retrieved. This is consistent with same-region Oregon deployment context; provider/region diagnostics should continue to be checked on readiness.
- **Recovery snapshots:** Neon branch listing shows `backup-20261213-0535` and new `backup-20261213-v3` as READY, zero compute/active-time recorded for the latter at inspection. These are same-project Neon branches, not independent offsite encrypted exports. Backup/restore acceptance remains OPEN; preserve both branches.
- **PR #47 / data tournament:** remains OPEN at head `85bb1187417a7a18a1751f1f437197dc4bbfeec0`. Tournament run `49072389589` remains IN_PROGRESS. Dependency installation and compile steps succeeded; chronological collection/benchmark step is still running; auxiliary datasets, advanced models and artifact upload have not started/completed. No fresh scorecard artifact exists yet. Do not merge or promote a model.
- **Other open PRs observed:** #26 and #23 also appear open and require triage; #26 describes a credential-dependent provider refresh and cannot be accepted without authorised secret presence and a genuine permitted feed response. No secrets were inspected.
- **Forecast service:** still Singapore Free, stateless implementation, public allowlist unchanged. No integration or current market-data freshness acceptance inferred.
- **Data/model state:** market-data adapter remains not connected; historical stored bars for RELIANCE remain zero in the last accepted readiness baseline; macro series and full point-in-time adjusted data remain incomplete. Predictive edge is not established. Broker execution remains disabled.
- **Security:** both Render services still expose `0.0.0.0/0`; no change made because caller mapping and rollback evidence are required.
- **Outcome:** production route smoke and DB schema/count inventory PASS for the checks above; full platform acceptance PARTIAL/BLOCKED. No trading, broker order, IPO application, database migration/cutover, secret operation, paid action or destructive change performed.
- **Next actions:** (1) inspect readiness payload and confirm reported DB provider/region without revealing connection data; (2) monitor PR #47 run `49072389589` and review its artifact/data-quality report before merge; (3) design independent encrypted export/restore using $0 resources and test in a separate target; (4) continue open-PR #23/#26 triage; (5) retain RESEARCH ONLY / NO TRADE until data, validation and module gates pass.


## 10. Append-only surveillance update — 2026-12-13 05:54–05:55 UTC / 11:24–11:25 IST

- **Binding policy correction:** ZERO PURCHASES is the sole spending rule. The opening table's older `approval_required` value is stale historical wording and is superseded; it must not be interpreted as permission to spend. Database remains `same_region`; market-data preference remains `existing` authorised sources first.
- Latest commit search returned `3d5f37118bb4a76cd1aafe4b15ebf06cefc9dc82` (research parser test dependency change, 05:54:32 UTC). Push-triggered three-barrier recovery run #236 / `49073950535` is IN_PROGRESS on that commit. Its branch association has not been established here; do not assume it is a main application release.
- Repository-scoped open-PR search returned no results. This is not proof that every historical PR is merged/closed; full historical PR reconciliation remains open.
- **Material correction:** research tournament run #47 / `49072389589` is COMPLETED/CANCELLED. Dependency installation and compile succeeded; collection/benchmark was cancelled, auxiliary dataset/advanced-model step skipped, and no artifact was returned. Do not retry unchanged. Inspect cancellation cause and current research branch/head, make a targeted correction, then rerun with bounded non-cancelling concurrency.
- Render main service configuration confirms Oregon Free, branch `main`, health path `/api/health`, allowlist `0.0.0.0/0`. Application logs through 05:54:28 UTC show repeated `/api/health` HTTP 200. This is base-health evidence only; expanded production smoke remains the accepted route-level evidence.
- Render forecast service remains Singapore Free, branch `marketintel-forecast-engine-deploy`, no health-check path, allowlist `0.0.0.0/0`. No forecast integration or data-freshness acceptance inferred.
- Neon project `marketintel-free-oregon` (`curly-band-84276734`) metadata confirms `aws-us-west-2`, PostgreSQL 16, 1 GiB logical branch limit, 21,600-second history retention, and 0.25 CU min/max. Same-region Oregon placement is corroborated. No quota, compute or billing change was made.
- Independent encrypted export/restore remains unverified; Neon history is six hours. Both Render services retain broad public allowlists; no change made without caller mapping and rollback evidence. The separate expiring Render Singapore database remains untouched.
- No fresh tournament artifact/scorecard exists. Market bars/feed coverage, point-in-time adjusted prices, macro vintages and predictive edge remain unaccepted. Maintain RESEARCH ONLY / NO TRADE.
- Actions were read-only inspection of GitHub logbook/commits/workflow jobs, Render service configurations/logs and Neon project metadata. No secrets, DB contents, billing, credentials, mutations, deployments, trades or IPO applications were accessed/performed.
- Outcome: production base health PARTIAL PASS; same-region Neon metadata corroborated; tournament BLOCKED/CANCELLED; independent backup/restore OPEN; full platform readiness NOT ACCEPTED.
- Next action: inspect the research workflow cancellation trigger and current head; only rerun after a targeted fix. Design a genuinely $0 encrypted export/restore rehearsal without touching production data.


## 11. Completion programme execution — 2026-12-13 05:58–06:01 UTC / 11:28–11:31 IST

- **Main branch before this logbook append:** `5e33f586ddabc9944168e415d85c3261f8d5067d`. The main application deployment remains Render `dep-dcf31mq9lscs73fjcr10`, LIVE on app-code commit `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. Render service config confirms Oregon Free and public ingress allowlist `0.0.0.0/0`; this is expected for a publicly reachable dashboard/API unless a complete caller map supports a narrower allowlist. No allowlist change was made.
- **Production route evidence:** existing main smoke workflow `49073144919` passed following PR #52 merge. Render request logs in the inspected 05:50–05:56 UTC window show repeated `GET /api/health` HTTP 200. Direct external endpoint inspection through the available HTTP inspection channel was unavailable; do not infer current readiness payload from this. No new expanded route smoke was triggered in this run.
- **Investment decision implementation audit:** current `trade_workflow.py` returns NO TRADE even if its preliminary gates pass, because it explicitly appends missing research/execution implementation and has no independent research adapter. Current `decision_scenarios.py` can calculate BUY/WAIT/AVOID from analyst-supplied scenarios, but relies on caller-supplied probabilities, evidence references and an `evidence_verified` boolean; it does not independently retrieve or authenticate evidence. `marketintel_direction.py` likewise trusts a caller-provided `verified` flag. These are not yet an evidence-derived individual investment recommendation system.
- **Production data state:** read-only Neon SQL confirms `mi_exchange_bars=0` and `mi_exchange_evidence=0`; schema v3 and canonical logbook exist. This means no verified production price/evidence feed is available to the decision engine. The configured-price adapter requires an external HTTPS JSON provider URL; readiness previously reported it absent. Do not emit BUY/SELL from synthetic or manually asserted data.
- **PR #47 correction:** inspected head `dd8406743d875ea692f13e2acc6a8303484da6b0` and found an explicit Yahoo Finance hourly HAR-RV path contrary to source policy. Added a PR comment and pushed targeted fixes to `marketintel-free-only-tournament-rebased-2026-12-13`: HAR-RV now always returns `BLOCKED_NO_AUTHORISED_OPEN_INTRADAY_SOURCE` until a permitted source is verified; stale hourly CSV is never consumed; source-level tests reject Yahoo/yfinance references. Updated script commit `a64846ebe1b68b1b31521dd9382d8ecaceefe143`, test commit `05fceaf905607edfcbeac53f360ff23a704698c8`, final cleanup commit `9808ec6e914803e939b18c6a21a3991399c179d6`. Current PR #47 head is `9808ec6e914803e939b18c6a21a3991399c179d6`. PR remains OPEN and unmerged. Current-head CI run #53 / `49074295156` is PENDING; three-barrier run #245 / `49074295151` is IN_PROGRESS. No fresh tournament artifact is available. Do not merge.
- **PR #47 remaining defects/gaps:** the branch base SHA is `5858be2cfa1de12f96e5651d0c2a82ea05d91bac`, before current main's PR #52 logbook integration; reconcile with current main before merge. Existing research runner still has raw EOD close prices, limited fixed universe and incomplete point-in-time adjustments, no delisted-symbol/ISIN continuity proof, insufficient full-horizon 1–5+ year labels, and no accepted complete cost-inclusive model tournament. A fresh artifact, source-rights manifest, data-quality reconciliation and full model scorecards remain required.
- **Neon restore-clone drill:** created branch `restore-drill-20261213-1126` (`br-bitter-fire-arwvbl3a`) from backup branch `backup-20261213-v3` (`br-divine-shape-ar0nxmrn`, parent LSN `0/1B4D578`, parent timestamp 05:46:24 UTC). On the restored clone, read-only SQL confirmed schema version 3, 11 user tables, 9 canonical `development_logbook` rows (IDs 1–9), 4 legacy rows and the append-only `development_logbook_no_update` trigger. The source production branch currently has 11 canonical rows (IDs 1–11), 4 legacy rows and the same trigger; its latest row timestamp is 05:46:43 UTC, after the backup point. The clone therefore reproduced the earlier 9-row backup state. The temporary 0.25-CU compute endpoint was suspended immediately after the drill; the branch is preserved. **This is a successful same-project clone/restore rehearsal only, not an independent encrypted offsite export/restore.** No production rows were modified.
- **Backup limitation:** independent encrypted `pg_dump`, external storage, checksum comparison and restore into a separately controlled target remain BLOCKED. No free, already-connected offsite encrypted destination and encryption-key custody path was verified. Neon Object Storage is not available in the Oregon region under the installed provider capability guidance; R2 is not configured. Do not export sensitive DB contents into a public repository or invent encryption-key storage.
- **Security review:** Render main service and forecast service still have `0.0.0.0/0` ingress. Main app middleware requires a bearer token for all mutating HTTP methods and all `/api/admin/*` reads; unauthenticated logbook read/write were previously verified as 401. Public health/dashboard and public read routes remain internet-accessible. No allowlist restriction was made because the dashboard is public and legitimate caller IPs are not fully mapped. GitHub main branch is currently unprotected with required status checks disabled; this is a supply-chain risk to address with a rollback/maintainer access plan.
- **Tracking:** opened GitHub issue #55 for the evidence-derived decision engine, data-source registry and point-in-time ingestion, horizon-specific model acceptance, intelligence E2E acceptance, security review, PR #47 reconciliation and independent backup/restore. Link: https://github.com/visvin02-tech/Market-Intel/issues/55.
- **Outcome:** HAR-RV source-policy correction PARTIAL PASS (CI pending); database branch clone restore PASS at the recorded point-in-time; independent encrypted offsite backup BLOCKED; investment decision engine NOT ACCEPTED; production price/evidence ingestion BLOCKED; point-in-time macro/fundamentals and full intelligence E2E OPEN; public ingress review OPEN. Overall platform remains NOT_PRODUCTION_READY / RESEARCH ONLY / NO TRADE.
- **Next actions:** (1) inspect run #245 and #53 results; fix only targeted failures and wait for the fresh tournament artifact; (2) reconcile PR #47 with main and review rights/coverage/model output before merge; (3) obtain an already-authorised data source or an explicit user connection to a genuinely free source; (4) implement a source-verified decision engine rather than caller-asserted verification; (5) complete module E2E matrix; (6) agree an independent free encrypted backup destination and key custody path; (7) map public/private callers and implement hardening without breaking public dashboard access.


## 12. CI root-cause correction — 2026-12-13 06:00–06:02 UTC / 11:30–11:32 IST

- Inspected failed three-barrier recovery run #245 / `49074295151` and downloaded artifact `16659163365` (SHA-256 `5e62e4268c05c667a4676e67773d0c68a609dc6edceeecce4a6b2f95913f3dd9`). Compile, import and API-route checks passed. Pytest collection failed because `tests/test_public_data_tournament.py` imports `scripts/public_data_tournament.py`, which imports scikit-learn, but `requirements-test.txt` did not include scikit-learn. Exact error: `ModuleNotFoundError: No module named 'sklearn'`. This is a dependency-manifest defect, not a model or data-source failure.
- Targeted fix: added `scikit-learn>=1.4,<2` to `requirements-test.txt` on PR #47 branch, commit `4eef0411deec17e4d56d93619b5e01028205c235`; strengthened the HAR-RV blocked-state test in commit `d2e9b2706f0298270f9a424e52a42af9ea5acc8c`. No unchanged failing workflow was rerun. A fresh CI run for the corrected head is not yet visible.
- Tournament run #53 / `49074295156` remains PENDING with no jobs or artifacts at this inspection. It was created on the source-policy-corrected PR head `9808ec6e914803e939b18c6a21a3991399c179d6`; the subsequent requirements/test-only commits do not change the tournament script. Do not merge or claim a completed tournament.
- Added a PR #47 comment with the root cause, exact correction commits and outstanding acceptance requirements.
- **Outcome:** CI defect diagnosed and dependency fix committed; corrected CI acceptance PENDING. Full tournament PENDING. All platform-level data, model, decision-engine and security gaps remain open.


## 13. Corrected-head CI rerun — 2026-12-13 06:01–06:03 UTC / 11:31–11:33 IST

- PR #47 head advanced to `ef2567f5eff547a9969b2b280e0e3405054b139b` (commit message: `Keep scikit-learn out of parser-only test environment`). The current `scripts/public_data_tournament.py` no longer imports scikit-learn at module import; parser tests can run with the lightweight `requirements-test.txt`. The earlier diagnostic from run #245 remains valid for its tested commit, but its dependency fix was superseded by this import-boundary correction; current `requirements-test.txt` intentionally does not install scikit-learn. Full tournament workflow still installs scikit-learn for model execution.
- Corrected-head three-barrier CI run #250 / `49074498562`: Barrier 1 PASS; Barrier 2 IN_PROGRESS (dependency install); Barrier 3 not yet started/completed. Artifact `16659691082` is Barrier 1 only. Do not mark full CI accepted yet.
- Corrected-head public-data tournament run #54 / `49074498563`: PENDING, no jobs and no artifacts at this inspection. Run #53 is superseded by the newer head. No fresh dataset or scorecard artifact is available.
- PR #47 remains OPEN/unmerged. Current PR base SHA remains the pre-PR-52 commit `5858be2cfa1de12f96e5651d0c2a82ea05d91bac`; current main has PR #52 logbook/migration v3. Reconcile branch with main before merge.
- **Outcome:** source-policy fix committed; corrected CI partial PASS; tournament pending; model/data acceptance remains open. Production decision engine remains unaccepted and production market bars/evidence remain zero.


## 14. Official NSE backfill and tournament concurrency remediation — 2026-12-13 06:03–06:06 UTC / 11:33–11:36 IST

- PR #47 three-barrier run #250 / `49074498562`, head `ef2567f5eff547a9969b2b280e0e3405054b139b`, completed SUCCESS. Barriers 1–3 and final status passed. This is code/test-environment acceptance only. Tournament run #54 / `49074498563` was cancelled before jobs/artifacts; no fresh dataset or scorecard exists.
- Main `.github/workflows/public-data-tournament.yml` had `cancel-in-progress: true`; the non-cancelling change existed only in PR #47 and did not govern PR CI because the base-branch workflow is used. Opened PR #60 (`marketintel-tournament-concurrency-fix-20261213`, head `8fb05644c7adc36277c546483077feb87b5ddf2b`) to set non-cancelling concurrency and avoid workflow-only triggers. CI #49074824734: Barrier 1 PASS; Barrier 2/3 pending at this checkpoint.
- Old PR #53 (official NSE backfill) was CLOSED unmerged. Its run #46 / `49073779277` failed compile because that stale branch changed the tournament workflow but lacked `scripts/public_data_tournament.py`; no ingestion occurred. Rebuilt from current main as PR #58 (`marketintel-nse-eod-backfill-rebased-20261213`, head advanced to `5d2ace85adb06067f2c48b7f931c8f3d67dd298d`). It adds bounded official NSE EOD ingestion through the authenticated API, frozen 2026-11-11 cutoff, separate post-cutoff monitoring, missing-secret blocked manifest and tests. Preflight requires PostgreSQL before any write; post-ingest acceptance requires nonzero stored bars and PostgreSQL. CI #49074870669: Barrier 1 in progress at this checkpoint; PR remains open/unmerged.
- PR #58 uses only the GitHub Actions secret key name `MARKETINTEL_API_TOKEN`; value is not accessed or printed. Secret presence cannot be verified. If absent, the workflow safely skips and emits a blocked manifest; owner must configure the existing authorised token directly in GitHub Actions secrets, never in chat.
- Forecast service `srv-dcai65p7lnhs73bkr7ng` is Singapore Free with `0.0.0.0/0` ingress. Its `forecast_api.py` exposes technical/scenario POST endpoints without bearer-token validation; `/decision` is disabled (409). Main `forecast_integration.py` proxy sends no Authorization header upstream. The stateless service accepts caller-supplied unverified bars/scenarios; this is not an evidence source and presents resource-abuse risk. No secret or allowlist changes made; service-to-service auth requires user-managed secret provisioning.
- **Outcome:** PR #47 CI PASS, tournament not complete; PR #60 CI partial; PR #58 CI partial; production bars/evidence remain zero. Raw EOD bars will remain RESEARCH_ONLY until PIT/corporate-action adjustments and source provenance are accepted. Decision engine, PIT fundamentals/macro, module E2E, network security and independent encrypted offsite backup remain open.


## 15. Tournament reliability merge and full-window workflow — 2026-12-13 06:04–06:07 UTC / 11:34–11:37 IST

- PR #60 passed three-barrier CI run `49074824734` (all barriers and final status SUCCESS) and was squash-merged as `da3cc5109506587f9b904c62a9f762629ee52fd0`. Main tournament workflow now uses `cancel-in-progress: false`, only triggers on research-script changes, and will run on main pushes after scripts merge.
- PR #63 (`marketintel-tournament-window-correction-20261213`, head `670d0b61037ed0d2a2294dab7e07a318316e7281`) is OPEN and updates the base workflow to capture Python/dependency versions and run the frozen historical window 2020-01-01 through 2026-11-11. It is workflow-only and does not trigger the tournament. CI acceptance pending.
- PR #47 three-barrier CI #250 / `49074498562` remains SUCCESS. Tournament run #54 / `49074498563` was cancelled before jobs/artifacts while base main still had the cancelling concurrency configuration. After PR #60 merge, a fresh tournament must be triggered from a reconciled current-main branch. PR #47 itself remains based on pre-PR-52 main and is not merge-ready.
- PR #58 official NSE EOD backfill CI #260 / `49074870669`: Barrier 1 PASS, Barrier 2 PASS, Barrier 3 pending at this checkpoint. No production ingestion has run. The GitHub Actions secret presence remains unverified; the workflow skips without it.
- **Outcome:** concurrency fix merged; full 2020–2026 tournament workflow update pending; NSE backfill tests partial; no fresh tournament artifact; production bar/evidence count remains zero; no BUY/SELL research decision can be issued.


## 16. NSE backfill credential gate and current-main tournament launch — 2026-12-13 06:08–06:11 UTC / 11:38–11:41 IST

- PR #58 merged as `106e53acf362ecd70c301de7aa89b721c92cf8f8`; its three-barrier CI #260 / `49075001166` passed. The post-merge NSE backfill workflow #`49075047151` completed with artifact `16659342866` reporting `BLOCKED_MISSING_GITHUB_ACTIONS_SECRET`. No ingestion POST occurred; no data was written. Production Neon remains `mi_exchange_bars=0`, `mi_exchange_evidence=0`; schema v3; canonical development logbook count 12.
- **Secret handling:** no Render token was read, copied, exposed, rotated or requested in chat. The current workflow requires an existing GitHub Actions secret `MARKETINTEL_API_TOKEN`; its absence is confirmed by the blocked manifest. This cannot be fixed by guessing or copying secrets. A secretless GitHub OIDC authentication design or owner-managed service credential configuration is needed before production ingestion.
- PR #61 (branch `marketintel-nse-eod-backfill-v4-final-2026-12-13`, head `f4a14...`) contains a more complete schema-v4 dataset-class/adjustment manifest gate and readiness checks. It is held from merge/deploy because `main.py` startup invokes `exchange_intelligence._init`, which performs ALTER TABLE and applies migration v4 automatically; no independent encrypted backup/restore/rollback is complete. A review comment requested explicit migration separation, non-production validation and rollback.
- PR #63 passed three-barrier CI #270 / `49075001166` and merged as `a5e1373bd5642ca9a7d842bf691919470fc89890`; main tournament workflow now has full 2020-01-01–2026-11-11 cutoff and environment capture. PR #60's non-cancelling concurrency fix is also merged.
- PR #64 (`marketintel-free-only-tournament-current-main-20261213`, current head `a7146f70a4f133f824eaeacd4ff7f957ebf1225a`) rebases free-only research scripts/tests onto current main. Three-barrier run #`49075211671`: Barrier 1 PASS; Barrier 2 IN_PROGRESS; Barrier 3 pending. Full tournament workflow run #59 / `49075233458` is PENDING with no jobs yet; it is configured for 2020–2026 and non-cancelling concurrency. No fresh tournament artifact exists yet. PR #64 remains open/unmerged.
- **Outcome:** historical ingestion safely blocked by missing Actions auth; current-main 2020–2026 tournament launched but pending; predictive edge, adjusted total-return data, PIT macro/fundamentals, evidence-derived decision engine, intelligence E2E, forecast service auth, public network review and independent encrypted offsite backup remain unaccepted. Keep RESEARCH ONLY / NO TRADE.


## 17. PR #64 current-head validation — 2026-12-13 06:10–06:12 UTC / 11:40–11:42 IST

- PR #64 current head `a7146f70a4f133f824eaeacd4ff7f957ebf1225a` has a fresh three-barrier run #`49075233435`: Barrier 1 SUCCESS, Barrier 2 SUCCESS, Barrier 3 IN_PROGRESS. This is the acceptance run for the corrected HAR-RV documentation and current-main branch.
- The earlier run #`49075211671` is still in progress against superseded head `9ea4caddfcf8829f4622ccc7776e80c1b640a572`; do not use it as current-head acceptance.
- Full tournament run #59 / `49075233458` remains PENDING with no jobs/artifacts. It is using current head `a7146f70a4f133f824eaeacd4ff7f957ebf1225a` and base workflow window 2020-01-01–2026-11-11 with non-cancelling concurrency.
- **Outcome:** current-head CI partial PASS; tournament still pending; no fresh dataset/model scorecard artifact; no model promotion.

## 10. Same-region free PostgreSQL alternative — 2026-12-13

A free same-region database option has been found; no new paid resource is required.

- Existing Neon project: `marketintel-free-oregon`, project ID `curly-band-84276734`.
- Region: `aws-us-west-2` (Oregon), matching the main Render application region.
- Plan: `free_v3`; autoscaling min/max 0.25 CU; branch logical-size limit 1 GiB. No compute upgrade or purchase was made.
- Primary branch: `br-young-star-arqyrg6y`; database `marketintel`; schema version 3 at inspection.
- Primary database contained 15 append-only development logbook entries after this audit. Exchange bar and evidence row counts were both zero at inspection.
- A no-compute snapshot branch `marketintel-snapshot-pre-v4-2026-12-13` (`br-curly-sea-ar0gp8tm`) was created from the primary branch at parent LSN `0/1B86338`, timestamp `2026-12-13T06:18:06Z`, before the v4 migration.
- Free-plan branch protection is unavailable. No upgrade was attempted; the snapshot remains unprotected, so repository version control and the append-only database logbook remain important safeguards.
- Existing Render PostgreSQL `dpg-dc7rebl9el5s7390udi0-a` remains a separate Singapore Free instance, previously inspected with zero public-schema tables and expiry 2027-01-01. It has not been deleted or modified.
- This Neon project is the preferred same-region target. The production app's actual linked environment-group connection must still be confirmed by runtime readiness (`provider_region.region=oregon`) before any connection cutover is considered. No production connection string was changed.

**Decision:** use the existing free Oregon Neon project as the same-region PostgreSQL option; preserve the Singapore Render instance until runtime connection verification and backup/restore checks are complete. No paid platform, subscription, upgrade or purchase was used.

---

## Main-branch surveillance history preserved during branch reconciliation

## Hourly control-loop record — 2026-12-13 15:16 IST / 09:46 UTC

- Actor: ChatGPT MarketIntel Completion Programme surveillance.
- Repository inspected: `main` programme logbook blob SHA `afc340fbf39a31b55469eb7a2c3f471bc6756e51`. Master acceptance issue #55 remains OPEN; current open PR #68 is the final revalidation candidate, and PR #67 remains OPEN as a duplicate/superseded proposal. PR #68 body confirms schema v4, free NSE EOD ingestion, adjustment-manifest gates and local/open-source model research; it requires exact-head CI, completed tournament artifacts and post-merge production checks. No PR was merged or closed.
- Tournament run `49076326880` remains IN_PROGRESS. Job `collect-and-benchmark`: dependency installation, environment capture, compile, published-data collection and chronological benchmark completed successfully; auxiliary datasets/advanced models still IN_PROGRESS; scorecard/coverage artifact upload PENDING. Artifact API returned an empty list. No completed model artifact or predictive edge is accepted.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g` remains Oregon Free. Latest listed deployment `dep-dcf31mq9lscs73fjcr10` is LIVE at SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`; deployment started 05:44:59Z and finished 05:45:54Z. Render event history records successful deployment. Application logs show repeated `GET /api/health 200` through approximately 09:04:02Z and a graceful shutdown at 09:04:08Z; no failure event was observed in the returned event page. The request-log query for the health path returned no rows, so the app-log evidence is retained separately and is not called a fresh full smoke.
- Forecast service `srv-dcai65p7lnhs73bkr7ng` remains LIVE on deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, last deployed 2026-12-11 16:24:32Z. Render account currently lists only these two services, both `web_service`; no dedicated background_worker service exists. Scheduled surveillance and auto-deploy are distinct from an always-on worker.
- Direct API route probes through the available web retrieval route were inaccessible for /api/health, /api/system/readiness, /api/storage/health, /api/market-data/status, /api/exchange-intelligence/health, /api/backtest/health, /api/forecast-engine/health and /api/historical/health. No fresh route-level readiness payload or DB inventory is claimed. Last accepted production baseline remains smoke #18, schema v3, same-region Neon Oregon PostgreSQL and canonical append-only `development_logbook`; last recorded bars/evidence were zero. These are carried-forward observations, not freshly queried values.
- Both Render services' previously observed public ingress `0.0.0.0/0` and forecast authentication exposure remain security review items. No allowlist, credential, environment, database, billing or deployment change was made.
- Acceptance matrix: core deployment integrity PASS (historical production smoke #18 and current LIVE deployment); current PR #68 CI PASS (three-barrier run `49076326901`, forecast integration `49076326953`, per previous exact-head inspection); tournament/artifacts BLOCKED/IN PROGRESS; authenticated official NSE ingestion BLOCKED pending safe Actions auth; production market data NOT RE-VERIFIED this run (last recorded zero bars/evidence); schema v4 NOT DEPLOYED; point-in-time adjusted total-return data and model validation BLOCKED; intelligence E2E BLOCKED; forecast security review BLOCKED; independent encrypted backup/restore BLOCKED; full production route smoke NOT TESTED.
- Safe actions completed: inspected current issue/PR metadata, tournament jobs/artifacts, Render services/deployments/events/logs, and attempted read-only API route probes. No merge, deploy, secret access, DB mutation, migration, allowlist change, purchase, trade, broker order or IPO application.
- Next actions: (1) allow tournament run to finish, retrieve and review artifact manifests/scorecards; (2) reconcile and supersede PR #67 only after exact-head review of #68; (3) resolve Actions authentication with owner-managed secret presence or approved secretless OIDC without revealing credentials; (4) only after schema/backup safety gates, merge/deploy schema v4 and verify production readiness; (5) ingest official NSE EOD idempotently and reconcile source rights, coverage, cutoff and DB persistence; (6) finish PIT adjustment/model and module E2E gates; (7) complete forecast security and independent encrypted backup/restore.
- Outcome: PARTIAL. Core app remains live; full MarketIntel readiness remains NOT ACCEPTED. Maintain RESEARCH ONLY / NO TRADE and $0 spending.

## 2026-12-13 10:46 UTC / 16:16 IST — hourly control-loop recheck
- Actor: MarketIntel completion surveillance. Repository: visvin02-tech/Market-Intel; branch main. Current main HEAD aa574343cc7a584b1f8803e5103dacbe182b77ec (documentation/surveillance commit, 2026-12-13 09:47:14Z); deployed application-code SHA 18e44965cb195ba75f10bd3ecc11d63205eaa8dc on Render deploy dep-dcf31mq9lscs73fjcr10 (LIVE; started 05:44:59Z, finished 05:45:54Z). This is a docs-vs-app-code distinction, not unexplained code drift.
- Open PRs: #68 head d5c2b3648535576cc480c2bb92f3c843ce9b0f85 (schema v4/data gates, not mergeable); #67 head eb1012a59acd6b5a9a6f8065684d5abcb28d7aa6 (superseded duplicate, still open); #65, #64, #62, #59, #57, #26 and #23 also open. PR #59 head fc50acee6aaab6644b6b4e7f0c00c0b66c609058; PR #57 head 35dd8f28895a5613cac9e6d6d993188d394e4567. No PR merged or closed in this run.
- Exact-head PR #68 checks: three-barrier run 49076326901 completed success; all four jobs succeeded. Forecast integration run 49076326953 completed success. Tournament run 49076326880 remains in_progress: collection/chronological benchmark succeeded; advanced-model execution in progress; artifact upload not yet executed. Artifact listing empty. CI green is not model acceptance.
- Main Render service srv-dc7rcbvlk1mc73fk1j1g: Oregon Free, autoDeploy yes, one instance, public allowlist 0.0.0.0/0. Deployment dep-dcf31mq9lscs73fjcr10 remains LIVE at app SHA above. Recent app logs through 10:17:08Z show repeated /api/health HTTP 200 followed by graceful shutdown; no subsequent startup entry in returned page. This is not sufficient to call an outage, but fresh live health/readiness probe was inaccessible. Fresh full smoke NOT TESTED.
- Forecast service srv-dcai65p7lnhs73bkr7ng remains on LIVE deploy dep-dce26ogn74is738pe56g, SHA 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Recent logs through 06:01:00Z show /health HTTP 200 followed by graceful shutdown; no fresh startup/health observation. Authentication and public ingress remain open review items.
- API probes to main /api/health, /api/system/readiness, /api/market-data/status and forecast /health were inaccessible through the available public retrieval route. No fresh readiness payload, market-data count, DB row count or schema migration version is claimed. Last accepted baseline remains same-region Neon Oregon PostgreSQL, schema v3 and canonical append-only development_logbook; prior bars/evidence count was zero (carried forward, not freshly queried).
- Acceptance matrix: app deploy integrity PASS (LIVE deploy and prior production smoke #18; current full route smoke NOT TESTED); exact-head three-barrier CI PASS; forecast integration CI PASS; tournament/artifact BLOCKED/IN_PROGRESS; schema v4 NOT DEPLOYED; NSE authenticated ingestion BLOCKED pending readiness/schema gate and owner-managed Actions credential presence; data coverage/persistence NOT RE-VERIFIED; PIT adjusted total returns and predictive edge BLOCKED; intelligence E2E BLOCKED; forecast exposure/auth BLOCKED; independent encrypted backup/restore BLOCKED.
- Safe actions: read-only GitHub PR/commit/workflow/artifact checks; Render service/deploy/log inspection; attempted public health/readiness probes; appended this record and dated addendum. No secret values accessed, no migration/DB mutation, no merge/closure, no deploy, no allowlist change, no purchase/trade/broker order/IPO application. Free/open-source only; no new dependencies introduced.
- Next actions: (1) rerun read-only production health/readiness and inspect startup logs; (2) monitor tournament 49076326880 until advanced models and artifact upload complete, then inspect manifest and scorecard; (3) reconcile PR #67/#68 and close duplicate only after #68 acceptance; (4) resolve Actions auth owner-side without sharing secrets; (5) after schema v4 deployment and backup safety gate, run bounded idempotent NSE EOD ingestion; (6) verify raw/adjusted class separation and point-in-time/corporate-action controls; (7) complete security and independent restore tests.
- Outcome: PARTIAL. Main and forecast deployments remain listed LIVE; recent logs include successful health requests but fresh full smoke could not be obtained. Full MarketIntel readiness remains NOT ACCEPTED. Maintain RESEARCH ONLY / NO TRADE and $0 spending.

## 2026-12-13 11:46 UTC / 17:16 IST — hourly control-loop recheck

- Actor: MarketIntel completion surveillance. Repository: `visvin02-tech/Market-Intel`, default branch `main`; logbook read at blob SHA `f8c20b2720dd51d98cafca9101cd368cae8fa7d0`. Master acceptance issue [#55](https://github.com/visvin02-tech/Market-Intel/issues/55) remains OPEN. The issue still records the decision engine's analyst-supplied evidence boolean, absent configured production market-data provider, zero exchange bars/evidence, incomplete PIT data, no predictive-edge acceptance, incomplete intelligence E2E, public-network review and independent backup/restore as open gates. The current PR inventory could not be independently enumerated by the available issue-search endpoint in this run; prior #67/#68 state is not promoted to fresh verification.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: Oregon, Free, `autoDeploy=yes`, branch `main`, public allowlist `0.0.0.0/0`. Latest deployment `dep-dcf31mq9lscs73fjcr10` remains LIVE at application SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`, started 05:44:59Z and finished 05:45:54Z. Last returned app logs contain repeated `GET /api/health 200` through 11:39:36Z, then graceful shutdown at 11:39:37Z. No subsequent startup entry was returned. This is a monitoring warning requiring a fresh instance/startup check, not sufficient evidence by itself to declare an outage. The public route probe through web retrieval was inaccessible; no fresh health/readiness payload is claimed.
- Forecast Render service `srv-dcai65p7lnhs73bkr7ng`: Singapore, Free, `autoDeploy=yes`, branch `marketintel-forecast-engine-deploy`, deployment `dep-dce26ogn74is738pe56g` LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (2026-12-11 16:24:32Z). It remains cross-region and its auth/public-ingress review is unresolved. Render account service inventory contains only these two `web_service` services; no dedicated always-on background_worker is configured.
- Neon project `marketintel-free-oregon`, branch `br-young-star-arqyrg6y`, database `marketintel`: read-only table inventory returned 11 public tables, including canonical `development_logbook`, `mi_exchange_bars`, `mi_exchange_evidence`, `schema_migrations` and legacy `programme_logbook`. Read-only SQL at 11:46Z returned development_logbook=22 rows, mi_exchange_bars=0, mi_exchange_evidence=0, schema migration version=3. PostgreSQL remains the connected same-region Oregon DB per previously accepted identity; no mutation was made. Same-project backup branches do not satisfy independent encrypted offsite backup/restore.
- Workflow run `49076326901` (PR #68 head `d5c2b3648535576cc480c2bb92f3c843ce9b0f85`) three-barrier CI: all four jobs PASS. Forecast integration run `49076326953`: PASS. These validate code/test barriers only.
- Important tournament correction: run `49076326880` for head `d5c2b3648535576cc480c2bb92f3c843ce9b0f85` is now COMPLETED/CANCELLED. Published-data collection and chronological benchmark steps completed; auxiliary datasets/advanced-model step was CANCELLED. An artifact was nevertheless uploaded: `marketintel-public-data-tournament-2026-11-11`, 69,226,496 bytes, SHA-256 `fbd5e9520ff6366d1b88920a437608cec8ade648fdcb9ead4c7cf514989d2e41`, created 11:22:11Z, expires 2026-12-27. Because advanced-model execution was cancelled, this artifact is NOT an accepted complete tournament/scorecard and no predictive edge is promoted. Preserve the artifact and inspect its manifest/coverage and partial outputs before any new run; do not rerun unchanged workflow blindly.
- Acceptance matrix: main deployment record PASS (LIVE SHA/deploy); prior production smoke #18 PASS but no fresh full route smoke this run; CI three-barrier PASS; forecast integration CI PASS; Oregon PostgreSQL/table inventory/schema v3 PASS; canonical logbook row count 22 read-only verified; exchange bars/evidence BLOCKED at zero; advanced model tournament BLOCKED/CANCELLED; complete PIT-adjusted total-return data BLOCKED; evidence-derived decision engine BLOCKED; intelligence E2E BLOCKED; forecast auth/network review BLOCKED; independent encrypted backup/restore BLOCKED; current production health/readiness NOT TESTED (web route retrieval inaccessible and latest Render log stream ends in graceful shutdown).
- Safe actions: inspected GitHub issue/logbook, Render service configuration/deployments/logs, workflow jobs/artifact metadata, Neon table inventory and read-only counts. No secret values accessed; no DB writes/migrations/cutovers, merges, deployment triggers, network changes, billing changes, purchases, trades, broker orders or IPO applications.
- Next actions: (1) verify Render instance recovery/startup and obtain direct route smoke/readiness; treat sustained absence of startup/health as outage escalation; (2) inspect the uploaded tournament artifact manifest and partial scorecard, document why advanced-model step was cancelled, then fix the cause before a bounded rerun; (3) verify current PR heads/checks directly and reconcile stale duplicates; (4) owner-side confirm/add existing `MARKETINTEL_API_TOKEN` as GitHub Actions repository secret if required by ingestion workflow, without sharing its value; (5) keep NSE ingestion/data-quality/PIT model gates blocked until authenticated ingestion and independent reconciliation; (6) complete encrypted independent backup/restore and forecast/network security review.
- Outcome: PARTIAL. CI and database continuity are verified, but no production market observations or complete model artifact exist. Maintain RESEARCH ONLY / NO TRADE and $0 spending.


## Hourly control-loop record — 2026-12-13 17:54 IST / 12:24 UTC

- Actor: ChatGPT MarketIntel Completion Programme recovery.
- Repository: `visvin02-tech/Market-Intel`; working PR #68 branch `marketintel-v4-integrated-ci-2026-12-13`. Main SHA at merge base update: `71ccfb5e9ad0e22add0d786d131f653c43a493b3`; pre-merge PR head: `62c06fffd55caaee6544f4c185f1eff312c1dcbe`.
- Confirmed tournament cancellation cause: workflow run `49076326880`, job `150961096488`, started 06:22:47Z and ended 11:22:13Z with conclusion `cancelled`. GitHub job timeout was 299 minutes. The advanced step began 07:27:44Z and GitHub logged `The operation was canceled` at 11:22:02Z. Earlier steps (dependency install, environment capture, compilation, NSE EOD collection and chronological benchmark) completed. Artifact upload then succeeded. This is a workflow-timeout cancellation, not evidence of a source parser or DB failure.
- Root workload identified in `scripts/marketintel_advanced_research.py`: a multi-year weekday FO archive sweep with multiple sequential/retried requests per day, regulator/company archive collection, Chronos inference over multiple series/horizons/origins, and four NeuralForecast architectures trained repeatedly at 60 steps. The prior install also pulled PyTorch CUDA/NVIDIA packages on a CPU runner. The job combined all of these in one 299-minute job with no stage checkpoint.
- Remediation committed on PR #68: `7490aeffae2028b62bfa3e96b1d7268256457fb5` adds `--skip-auxiliary`, `--run-deep-models`, `--max-series` and bounded mode; `2db31d50c02711bd6784d41f7b4aae5d99546f76` corrects the bounded NBEATS/TCN configuration; `62c06fffd55caaee6544f4c185f1eff312c1dcbe` splits the workflow into a 180-minute CPU core stage and a separately-artifacted 150-minute optional deep-model stage. Core dependencies no longer install Chronos/NeuralForecast/PyTorch CUDA. Deep stage installs CPU-only PyTorch and restricts the experiment to one series, one chronological origin, NBEATS 20 steps plus Chronos, with separate artifact upload and `continue-on-error` so a deep-model issue cannot cancel or erase the core artifact. Broad FO/regulator/company archive collection is explicitly deferred to bounded separate jobs; it is not marked complete.
- The previous partial artifact remains preserved: `marketintel-public-data-tournament-2026-11-11`, artifact ID `16671806228`, 69,226,496 bytes, SHA-256 `fbd5e9520ff6366d1b88920a437608cec8ade648fdcb9ead4c7cf514989d2e41`, expires 2026-12-27. It is not a complete model tournament.
- Confirmed ingestion blocker from health-monitor run `49105804030`: main API health HTTP 200 at 11:48:49Z, but the GitHub Actions secret `MARKETINTEL_API_TOKEN` was empty/MISSING. No token value was accessed. The Render app reports its own token configured. Owner action: add the existing authorised Render token as the repository Actions secret with that exact key; do not send it in chat. Without this, the safe NSE ingestion workflow skips.
- Main Render service remains Oregon Free, auto-deploy on commit, last verified LIVE deployment `dep-dcf31mq9lscs73fjcr10` at application SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. Main app HTTP 200 was verified by run `49105804030`; subsequent logs showed graceful shutdown at 12:03:49Z and no later startup in the queried window. Service configuration says `not_suspended`; fresh route/readiness verification is still required. Forecast service remains Singapore Free with public `0.0.0.0/0` ingress; auth/exposure review remains open.
- Database baseline remains Neon Free Oregon, schema v3, canonical `development_logbook` 22 rows at the last read-only inventory, and zero `mi_exchange_bars` / `mi_exchange_evidence`. PR #68 schema v4 is not deployed. No DB mutation, migration, cutover, backup deletion, billing change, deployment trigger or trade was performed.
- PR #68 was 13 commits behind main; a comparison against common ancestor `b4cf11d96c213015d68ceb0f23928dde43261378` showed the only overlapping changed path was the logbook. A branch-side merge commit now preserves the full PR-branch append-only history, appends all three recent main-branch surveillance records, and carries all main-branch dated addenda without replacing the main branch. Exact merge SHA and post-merge CI status to be recorded after verification.
- Acceptance: tournament remediation CODED / CI NOT YET VERIFIED; ingestion BLOCKED_OWNER_ACTION; PIT-adjusted total-return data BLOCKED; predictive edge BLOCKED; intelligence E2E BLOCKED; independent encrypted backup/restore BLOCKED; forecast auth/network review BLOCKED; production readiness NOT ACCEPTED.
- Policy: $0 spend, open/free only, same-region PostgreSQL, no secrets in chat/logs, no broker orders/IPO applications/trading, fail closed as RESEARCH ONLY / NO TRADE.
