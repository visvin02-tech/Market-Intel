# MarketIntel MODEL-PROOF surveillance — 21 December 2026, 22:45 IST

## Evidence and disposition

- TejHQ terms: https://tejhq.dev/data-terms, freshly surfaced by web search on 21 December 2026; page says last updated 26 November 2026. Personal use includes private research/backtesting/paper shadow. Provider states it holds no NSE/BSE exchange licence. Exchange reuse rights remain unconfirmed. Dataset is PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Live status: https://api.tejhq.dev/v1/status could not be retrieved in this run. Trading date and action feed therefore remain unverified. No inference of no corporate action; no trigger update.
- Shadow state: data/shadow/latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; source date 2026-12-18; 350 events = 120 forecasts + 220 gate audits + 10 settlements; latest recorded audit VALID; zero new events. Trigger file content initial-shadow-run-2026-12-16, blob SHA 7ec4fd2981cb4b8ebe0c358272a8da156a6cc970.
- Workflow definitions: main shadow workflow already has main push filter. Main historical tournament workflow also has main. Commit bd180ee5724f552e6865e4dfd2da89047d2cb798 on fix/model-proof-workflows-main-branch-2026-12-21 modifies only the historical workflow. No workflow run found for this commit; PR association/review state unverified. No merge.
- Render: forecast engine LIVE deploy dep-dce26ogn74is738pe56g, pinned SHA 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; free plan. Main service is also free plan. No deployment or secret inspection.
- CI evidence: framework PASS 50742362673; probability challenger PASS 50742362648; recovery PASS 50742362743; historical wrapper PASS 50742362682; production acceptance smoke FAIL 50742362630. Wrapper success is not proof that source-gated historical collection completed.
- Accuracy: historical AXISBANK 252-session diagnostic 10% (1/10), LOW_POWER_NOT_PROVEN; AUC 0.04; Brier 0.379142 vs base 0.278839; return MAE 0.348667 vs zero baseline 0.291201. This is adverse, single-symbol, unauthenticated-input diagnostic evidence, not pooled proof. Prospective challenger matured accuracy remains N/A until eligible settlements mature.

## Acceptance matrix

| Gate | State | Evidence / blocker |
|---|---|---|
| Framework and challenger tests | PASS | Runs 50742362673, 50742362648 |
| Recovery checks | PASS | Run 50742362743 |
| Shadow ledger structure | PASS (latest recorded audit) | latest_run.json: 350 events, zero errors |
| Fresh source date/action feed | BLOCKED | TejHQ status URL inaccessible through this run's fetch; no action feed confirmation |
| Historical strict holdout | BLOCKED | Existing source-rights gate and exchange rights uncertainty; wrapper PASS is not collection proof |
| Top-50 monthly scenario matrix | NOT TESTED | No verified full cohort evidence pack |
| Date-cluster bootstrap / Holm confirmatory family | NOT TESTED | No valid full-cohort holdout artifact |
| Portfolio economics | NOT TESTED | No full chronological portfolio simulation |
| Predictive superiority | NOT PROVEN | adverse low-power diagnostic; no confirmatory cohort evidence |
| 126/252 prospective maturity | NOT PROVEN | outcomes not yet mature |
| External human review | NOT PERFORMED | computational audit is not human certification |

All decisions remain NO_TRADE. No spend, restricted access, raw-data persistence, merge, deployment or execution.
