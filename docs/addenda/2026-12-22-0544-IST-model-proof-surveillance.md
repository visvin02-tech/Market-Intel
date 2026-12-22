# MarketIntel MODEL-PROOF surveillance — 2026-12-22 05:44 IST

Scope: read-only GitHub/Render inspection, public-source review, and append-only evidence recording. No raw market data downloaded or retained; no merge, deployment, secret/config change, rights bypass, spend, or investment execution.

## Repository and pull requests

- Current main SHA: c7dd783d11bbced9afbefd8a51a909e8faf1226e (branch API; commit message appends the 2026-12-22 04:39 IST surveillance record).
- PR #155: CLOSED/MERGED. Head branch research/model-proof-framework-2026-12-16, head SHA 68a65bb20c65750968db17ce7167c6ce9492a539, merge commit 731d98fdc8abfc8931c1b5adb33c666826143126.
- PR #170: OPEN/DRAFT, mergeable=true, base main, head branch fix/model-proof-workflows-main-branch-2026-12-21, exact head 67012dc59d8abbbf64ce32714352b40afc6fcb54. PR updated 2026-12-21T19:18:13Z. No submitted review records and no PR comments returned. No merge.
- PR #170 base SHA is 3b296f47702371f8615d521cd77b2107b45da7b2, behind current main documentation commits; inspect/reconcile before any future merge.
- PR-head workflow runs returned for exact head (event=pull_request): 50878844542 IPO route smoke PASS; 50878844555 three-barrier recovery PASS; 50878844567 isolated forecast smoke PASS; 50878844639 live production acceptance FAIL. No historical tournament or shadow workflow run was returned for this exact head. These three passing checks do not prove predictive skill.
- Main workflow file blob SHAs: shadow c6b884c724d925b1f1fd7d61c485e54c66908e1c; historical 21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4. Both main files currently restrict push branches to research/model-proof-framework-2026-12-16. At PR #170 head, shadow file blob bd2bc6216f53a78dc805f7c386bfd68aca30bafe and historical file blob 5a4f0c0e8d9f5ce63f3024635a35001edb8ad49c include main. This is a source-level correction only; it is not active on main.

## Render deployment evidence

- Forecast engine service srv-dcai65p7lnhs73bkr7ng: live deploy dep-dce26ogn74is738pe56g, exact pinned commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636 (started 2026-12-11T16:22:58Z; completed 16:24:32Z).
- Main application service srv-dc7rcbvlk1mc73fk1j1g: live deploy dep-dckcbg56e07s73fj0r9g, commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5 (started 2026-12-21T06:22:56Z; completed 06:23:50Z).
- No deployment, service configuration, secrets, or environment values changed or read.

## Historical tournament

- Workflow run 50742362682; job 156580304891, core-eod-holdout.
- Bounded tests passed. Step "Check source-rights approval before any external collection" passed; "Collect official EOD and evaluate strict 2025-2026 holdout" was SKIPPED.
- Artifact 17412158476, name marketintel-core-eod-holdout-20261214, size 816 bytes, SHA-256 eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6. This is rights-gate/bounded-test evidence, not a historical scorecard.
- Exact existing gate remains MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false. Do not change it or bypass it. TejHQ exchange-level rights are unconfirmed; no external historical data was collected.
- Frozen top-50 tournament, untouched 2025-2026 holdout, monthly expanding-window scenarios, per-symbol/regime metrics, paired benchmark tests, date-cluster bootstrap/Holm inference and portfolio-level economics remain BLOCKED or NOT TESTED.

## Prospective shadow

- data/shadow/latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e: latest trading date 2026-12-18; completed_at_utc 2026-12-20T20:18:54.038604Z; 120 forecasts, 220 gate audits, 10 settlements, 350 events; new_events_appended=0; gate_audits_appended=0; raw_market_data_persisted=false; engine commit pinned correctly.
- data/shadow/independent_audit.json blob SHA 8344710f20407a649c412d50df4c778adeada987: PASS_LEDGER_INTEGRITY, zero errors, zero input reconstruction mismatches; ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f. This checks ledger structure only; predictive accuracy is NOT certified and external human review is NOT PERFORMED.
- data/shadow/challenger_scorecard.json blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263: zero matured candidate settlements, 48 predeclared comparisons, all NOT TESTED; candidate directional accuracy N/A (not 0%), maturity coverage 0%. No candidate superiority evidence.
- TejHQ status URL https://api.tejhq.dev/v1/status was freshly opened via web and returned an internal access error (turn361333view0). No current source trading_date/action feed verified; no trigger file update, no forecast, and no settlement attempted. Latest repository date remains 2026-12-18. Do not infer no corporate action.

## Production acceptance

- Run 50878844639; job 157044828140. Health/acceptance step failed. The latest recorded deployment mismatch remains expected app SHA 8cb3cd113dd94df99a8ac8cf12649f8c6135974d versus live app SHA 934af443d0e3ccb8f1d91471351f53c76b9bcfa5. No blind redeployment or unchanged retry.
- Later readiness/security assertions did not execute; production acceptance is FAIL, not a full security certification.

## Data-rights and source review

- TejHQ terms page https://tejhq.dev/data-terms opened successfully; page states updated 2026-11-26. Lines 12-18 say TejHQ holds no NSE/BSE/NSE Indices licence or written clarification, MIT covers code not data, personal research is free, and raw redistribution is prohibited. Lines 34-41 define personal use and keyless/API rate limits; lines 56-67 prohibit raw publication and state status endpoint is the freshness signal. Evidence: https://tejhq.dev/data-terms (web ref turn361333view1).
- TejHQ GitHub README says MIT applies to pipeline code, not exchange data, and exchange terms apply independently: https://github.com/tejhq/tej-bazaar (web ref turn888099search2).
- NSE policy search result says market-data use, handling and redistribution are governed by relevant agreements; do not interpret a publicly viewable source as unrestricted bulk reuse: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_Data_Sharing%26Usage_Policy.pdf (web refs turn361333search18, turn361333search19, turn361333search21).
- No paid/restricted sources or Aswin/Yahoo data used. RBI/OGD/FRED series not admitted without series-specific licence and release timestamp evidence.

## Acceptance classification

PASS: PR #155 merged; bounded PR-head engineering checks listed above; recorded shadow ledger structural integrity; deployed forecast-engine commit pin; documentation/logbook inspection.

FAIL: latest live production acceptance release-identity check.

BLOCKED: full historical tournament/strict holdout at existing false rights-approval gate; TejHQ status/action freshness; main-branch workflow activation pending PR #170 merge/reconciliation.

NOT TESTED: frozen top-50 per-symbol and pooled monthly scenarios (including Jan-Jun -> Jul); regime/event strata lacking verified labels/timestamps; complete per-horizon baseline pairing; confidence intervals, Holm-adjusted confirmatory inference; full portfolio economics.

NOT PROVEN: predictive superiority, full-cohort accuracy, and prospective long-horizon outcomes not yet matured.

NOT PERFORMED: external independent human review. Independent computational ledger audit is not human certification.

All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. Every decision NO_TRADE. No raw bars persisted, no authorization requested, no rights flag changed, no merge, deployment, broker order or investment execution.
