# MarketIntel MODEL-PROOF surveillance — 2026-12-23 02:47 IST

## Scope and safety
Scheduled read-only surveillance. $0 spend; no paid/chargeable data, credentials, NSE authorization, rights-gate changes, raw market-data persistence, production deployment, merge, database mutation, broker order, IPO application or investment execution. All decisions remain NO_TRADE. TejHQ-derived results are PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and workflow evidence
- PR #155: CLOSED/MERGED; merge commit previously recorded as 731d98fdc8abfc8931c1b5adb33c666826143126.
- Current open PRs relevant to this programme: #168 (non-draft), #169 (non-draft), #170 (draft), #171 (draft). No PR was merged in this run.
- Main workflow YAML blobs inspected. Both `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` still list only `research/model-proof-framework-2026-12-16` under push.branches; `main` is absent. PR #170 proposes the correction but remains draft/open.
- New main recovery run #1066, workflow run ID 51145421723, completed failure. Jobs 1, 2 and 3 all completed SUCCESS. Final job 157953642467 failed in its “Consolidate outcome” step. Downloaded log explicitly shows b1=false, b2=false, b3=false and exits 1. This confirms the aggregator is still receiving false outputs despite successful barrier jobs. This is a repeat of the already diagnosed result-propagation defect; no unchanged rerun was initiated.
- Earlier run 51031260937 also had three successful barrier jobs and failed final consolidation. The two runs show the defect remains on main; PR #168 proposes switching from raw step outcome to final conclusion, but has not been merged.
- PR #171 remains a draft for the stale production-SHA test. No exact-head merge or deployment action taken.

## Shadow ledger and scorecard
- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Recorded source trading date: 2026-12-18; completed_at_utc: 2026-12-20T20:18:54.038604+00:00.
- Ledger: 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT; latest recorded run appended 0 events and 0 gate audits. Raw market data persisted=false; trading_authorized=false.
- Candidate scorecard reports 48 predeclared comparisons, 0 matured candidate forecasts and 0 eligible outcomes; maturity coverage 0%. Directional accuracy and confidence intervals are null / NOT TESTED_NO_MATURED_FORECASTS. Candidate probability abstentions and forecasts are diagnostic records, not matured settlements.
- One 252-session candidate gate audit in the ledger reports 10 OOS forecasts, directional accuracy 10% (1/10), balanced accuracy 10%, Brier 0.379142 versus baseline Brier 0.278839 (Brier skill -0.3597), ROC-AUC 0.04, and return-regression R² -0.4179 / skill vs zero -0.3881. It is LOW_POWER_NOT_PROVEN, provenance marked USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED, and official deployed engine gate says NOT_SUPPORTED_BY_DEPLOYED_ENGINE. This is a failed preliminary diagnostic, not prospective performance and not an accepted historical tournament result.
- No fresh independent ledger recomputation was run in this turn. The previously recorded structural audit is not represented as a new audit.

## Deployment
- Render forecast engine latest LIVE deploy remains `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render main app latest LIVE deploy remains `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research endpoint latest LIVE deploy remains `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values were read.

## Source and rights
- TejHQ data terms page was rechecked; latest displayed revision is 2026-11-26. It states personal-use limits, no raw-data redistribution, and no exchange licence granted by TejHQ. Exchange-level rights remain independently unconfirmed. The free dataset trails latest close to the end of the month before last; bulk latest-close endpoint is paid tier and excluded.
- Direct `https://api.tejhq.dev/v1/status` lookup was retried and remains inaccessible in this run. The main latest_run still records 2026-12-18. No later source trading date or action-feed completeness is inferred; no trigger or settlement was changed.

## Acceptance matrix
- PASS: PR #155 merged; deployed forecast engine identity verified; current Render deploy identities inspected; workflow branch filters inspected; latest_run and scorecard inspected.
- FAIL: recovery workflow final aggregation (run 51145421723; barriers 1–3 successful, final consolidation failed).
- BLOCKED: main-branch automatic activation of shadow/historical workflows pending approved PR #170; source freshness/action status pending direct status endpoint availability; historical tournament collection remains constrained by existing rights gate.
- NOT TESTED: fresh independent recomputation this run; strict month-by-month scenario matrix; frozen top-50 per-symbol/regime coverage; untouched confirmatory holdout; date-cluster bootstrap and Holm inference; full cost-aware portfolio simulation; verified sector/index/news-event strata.
- NOT PROVEN: predictive superiority; prospective candidate accuracy (0 matured/120); 126/252-session prospective maturity.
- NOT PERFORMED: external independent human review. Computational audit scripts do not constitute external human certification.

## Next actions
1. Review exact-head checks and diffs for PR #168 and #171; do not merge without explicit approval.
2. Resolve PR #170's main branch filters and test workflow dispatch on an approved research-safe path before relying on main pushes.
3. Keep source trigger unchanged until a newer TejHQ trading_date is directly verifiable and action completeness can be established.
4. Continue historical validation only under existing rights gate; do not bypass it. If blocked, build only rights-cleared alternatives and mark unsupported tests NOT TESTED.
5. Retain all accuracy percentages with numerator/denominator, abstentions, coverage, sample-power labels and paired baselines. Do not promote the 252-session diagnostic.
