# MarketIntel model-proof surveillance — 2026-12-21 23:43 IST

## Verified state

- PR #155 CLOSED/MERGED; merge commit 731d98fdc8abfc8931c1b5adb33c666826143126. Original head 68a65bb20c65750968db17ce7167c6ce9492a539.
- PR #170 OPEN/DRAFT, head bd180ee5724f552e6865e4dfd2da89047d2cb798. It adds main to the branch filters in the historical tournament and prospective shadow workflows. Exact head files inspected; no PR review submissions or passing PR-specific validation found. Do not infer merge from an anomalous merge_commit_sha field.
- Forecast Render deployment LIVE at 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, deploy dep-dce26ogn74is738pe56g. Main Render app LIVE at 934af443d0e3ccb8f1d91471351f53c76b9bcfa5, deploy dep-dckcbg56e07s73fj0r9g.

## Production acceptance failure diagnosis

Workflow run 50831169065, job 156878474483, failed at release identity. The job received HTTP 200 from /api/health but expected 8cb3cd113dd94df99a8ac8cf12649f8c6135974d and received 934af443d0e3ccb8f1d91471351f53c76b9bcfa5. This is a release-SHA mismatch. Subsequent readiness, DB schema, and unauthenticated-route assertions did not execute. Do not repeat the unchanged job or deploy without explicit approval.

## Shadow state

latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; latest source date 2026-12-18; 120 forecasts, 220 gate audits, 10 settlements, 350 events; structural ledger audit VALID, zero errors; 10/10 symbols loaded; zero new events. Raw bars were not persisted. Trigger file unchanged (blob SHA 7ec4fd2981cb4b8ebe0c358272a8da156a6cc970).

TejHQ status endpoint https://api.tejhq.dev/v1/status was attempted but inaccessible. Freshness and action feed remain BLOCKED; no inference about absence of corporate actions.

## Rights and data alternatives

TejHQ terms https://tejhq.dev/data-terms, revision 2026-11-26, state personal-use only, no raw redistribution, and no exchange licence or written exchange clarification. Code MIT does not license the dataset. RBI DBIE handbook https://rbi.org.in/SCRIPTs/PublicationsView.aspx?id=24094 (April 2026) documents reusable time-series downloads, but per-series licence and point-in-time release timestamps have not been verified. No new market dataset was downloaded.

## Acceptance matrix

| Gate | Status | Evidence / blocker |
|---|---|---|
| PR #155 framework | PASS (merged) | Merge commit above |
| PR #170 workflow activation | BLOCKED | Draft, no PR-specific passing checks verified |
| Forecast deployment pin | PASS | Render live deploy at exact pinned SHA |
| Main app release acceptance | FAIL | Expected SHA differs from live release SHA |
| Shadow ledger integrity | PASS (structural only) | 350 events, zero audit errors |
| New-date shadow trigger | BLOCKED | TejHQ status inaccessible |
| Historical top-50 tournament | NOT TESTED / BLOCKED | No accepted full scorecard available |
| Monthly scenario matrix | NOT TESTED | No full cohort forward forecasts/scorecard |
| Predictive superiority | NOT PROVEN | No accepted historical and prospective evidence pack |
| External human review | NOT PERFORMED | No independent reviewer engaged |

All outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw data persisted, no paid access, no restricted data, no merge/deploy, no trade. Every decision remains NO_TRADE. $0 spend.
