# MarketIntel MODEL-PROOF hourly audit — 2026-12-25 20:47 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Execution:** Research and shadow only; all decisions NO_TRADE. No spend, credentials, restricted data, merge, deployment or live execution.

## Repository and deployment evidence

- Main HEAD before this append: `66131b57a10dcac3e82abf5f55618acf8efe0e1b`; canonical logbook blob before append: `5c2e6baed6b64831f1a811ff599e51a6311e2a9d`.
- PR #155: CLOSED/MERGED, research head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. No further merge performed.
- PR #171: OPEN/DRAFT, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; not merged.
- Render service `marketintel-forecast-engine` is on the free plan, not suspended, and its latest live deploy is `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. This confirms the pinned engine remains deployed; no deployment was initiated.
- Latest source-refresh workflow `51805484226` completed SUCCESS but its “Refresh configured market/news adapters” step was SKIPPED. This is not a successful TejHQ source refresh. Latest post-test health monitor `51800965462` succeeded.
- Recovery workflow `51798431910` failed. Prior diagnosis remains: three recovery barriers passed while final aggregator received false outputs. No unchanged retry.
- Historical model-proof workflow remains defined on the research branch. No new accepted historical tournament result was produced in this run.

## Prospective ledger and independent audit

- Ledger Git blob: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Independent audit: `PASS_LEDGER_INTEGRITY`, 0 errors, 0 input reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; audit is computational integrity only, not predictive accuracy or external human review.
- Latest recorded source trading date remains 2026-12-18; latest_run blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`. TejHQ status endpoint could not be verified by direct retrieval. Public search confirms the service documentation and terms, but does not establish the current API trading_date. No new date was inferred and no trigger was written. Trigger blob SHA remains `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`, content `initial-shadow-run-2026-12-16`.
- The 10 matured one-session shadow diagnostic outcomes remain 60.0% (6/10), preliminary/low power, one target-date cluster. Official gates abstained for all 10; this remains non-accepted diagnostic accuracy.

## Additional candidate validation records discovered in immutable GATE_AUDIT events

The ledger contains supplemental candidate-validation metrics for AXISBANK, with declared source provenance `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`. They must not be represented as independently authenticated historical tournament results.

| Horizon | Candidate directional accuracy | Balanced accuracy | OOS n | Brier skill vs base rate | ROC-AUC | Status |
|---|---:|---:|---:|---:|---:|---|
| 1 session | 52.81% | 52.95% | 320 | -8.13% | 0.524 | FAIL / INCONCLUSIVE |
| 5 sessions | 62.50% | 64.24% | 64 | -0.34% | 0.640 | FAIL / INCONCLUSIVE |
| 21 sessions | 50.00% | 50.00% | 20 | -9.73% | 0.490 | LOW POWER / FAIL |
| 60 sessions | 60.00% | 65.93% | 20 | +3.55% | 0.802 | Research benchmark pass only; LOW POWER |
| 126 sessions | 50.00% | 56.25% | 20 | +5.21% | 0.708 | LOW POWER / FAIL overall |
| 252 sessions | 10.00% | 10.00% | 10 | -35.97% | 0.040 | LOW POWER / FAIL |

These figures are supplemental candidate records embedded in GATE_AUDIT events, not the same population as the ten matured prospective one-session shadow forecasts. They are not independently authenticated and are not a pooled top-50 evaluation. The 60-session record reports Brier 0.2272, base-rate Brier 0.2356, and ECE 0.2281: calibration remains poor despite its small positive Brier skill. The 126-session record has a small positive Brier skill but fails the full research benchmark set. The 252-session record is strongly negative on these diagnostics. The 1- and 5-session records fail to beat the expanding base-rate Brier baseline.

All candidate horizons have `trading_authorized=false`; the official deployed gate was ABSTAIN for 1/5/21/60 sessions, INPUT_REJECTED_OR_ABSTAINED for 21/60 in the recorded audit detail, and NOT_SUPPORTED_BY_DEPLOYED_ENGINE for 126/252. Do not conflate a candidate research benchmark label with official engine acceptance. These data require independent reconstruction from a rights-compliant, authenticated source before any stronger claim.

## Source screening and current public facts

- TejHQ terms page says updated 2026-11-26, personal-use research/backtesting/private dashboards permitted by TejHQ, raw redistribution prohibited, and TejHQ has no NSE/BSE/NSE Indices licence or written clarification from exchanges. Exchange rights remain independently unconfirmed. Source: https://tejhq.dev/data-terms
- TejHQ homepage now states the public Hugging Face parquet history runs through the end of the month before last, while keyless API surfaces include OHLCV, snapshots, corporate actions and status. Paid Retail/Quant services are not used. Source: https://tejhq.dev/
- A third-party public status listing reports TejHQ healthy at its last check on 25 Dec 05:38, but this is not the official API status response and does not establish the latest trading date. Source: https://glama.ai/mcp/connectors/dev.tejhq/indian-markets
- The official TejHQ status endpoint was attempted through web retrieval and was inaccessible. Therefore source freshness and action-feed completeness are BLOCKED, not assumed.
- OGD India GODL and RBI DBIE remain candidate public sources only; dataset-specific licence, release timestamps and appropriate equity/index coverage are not verified. No source has been admitted.

## Acceptance register

| Gate | Status | Exact evidence / next action |
|---|---|---|
| Render pinned engine SHA | PASS | Live deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3...` |
| Shadow ledger integrity | PASS | 350 events; independent audit SHA-256 above |
| One-session prospective diagnostic accuracy | PRELIMINARY / LOW POWER | 60.0% (6/10), one date cluster; pair baselines |
| Supplemental candidate metrics | NOT INDEPENDENTLY AUTHENTICATED | User-supplied provenance; rebuild independently |
| Historical tournament | NOT TESTED / NOT ACCEPTED | Rights gate unchanged; no bypass |
| Scenario matrix and monthly walk-forward | NOT TESTED / INCOMPLETE | Need eligible PIT source and labels |
| Opening-gap scoring | NOT TESTED | No verified pre-open frozen prediction + open/previous-close pair |
| TejHQ new trading date | BLOCKED | Official status response unavailable; no trigger |
| 21/60/126/252 prospective maturity | BLOCKED / NOT PROVEN | Await actual immutable settlements |
| External human review | NOT PERFORMED | Computational audit is not human certification |
| Production/trading | NO_TRADE | No deployment or execution |

## Next actions

1. Retry the official TejHQ status and action-feed check next hourly run; trigger only for a positively verified newer date, once.
2. Independently authenticate or reject the supplemental candidate metrics; never use their user-supplied provenance as acceptance evidence.
3. Preserve all new short-horizon matured forecasts and calculate paired naive baselines on identical origins.
4. Continue rights-compliant scenario and historical tests only if the source gate permits; retain NOT TESTED for unsupported cells.
5. Diagnose CI output propagation on the draft research fix without merging or deploying.
6. Publish actual evidence pack and acceptance matrix on 28 Dec; unmatured long horizons remain NOT PROVEN.

**Conclusion:** no newly matured prospective outcomes. The main new finding is the horizon-specific candidate metric profile: 1/5/21-session candidate records fail or are inconclusive, 60-session is a low-power research-only benchmark pass with poor calibration, 126-session fails overall, and 252-session performs very poorly. These are not independently authenticated and do not change the overall NOT PROVEN status.
