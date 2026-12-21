# 2026-12-21 18:42 IST — hourly model-proof surveillance

## Evidence reviewed
- TejHQ terms page, updated 2026-11-26: https://tejhq.dev/data-terms. Personal private research is permitted under TejHQ's terms; TejHQ expressly states it has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. All work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw bars retained or redistributed.
- TejHQ status endpoint lookup attempted at https://api.tejhq.dev/v1/status; web retrieval returned inaccessible/internal error. No new trading date can be established from this attempt. No trigger update and no shadow workflow dispatch.
- latest_run.json blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest trading date 2026-12-18; forecast engine pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; 350 ledger events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; structural ledger audit VALID, 0 errors; no raw data persisted. Ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`. No outcomes newly settled.
- Render service `srv-dcai65p7lnhs73bkr7ng`: live deployment `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No deployment or environment/secret access.
- PR #155 branch remains `research/model-proof-framework-2026-12-16`; exact head evidenced by tournament run `50700084749`: `d5a00cbc4194475347a426379dc379ea24987309`. Model-proof tests run `50700084953` PASS. Candidate challenger tests run `50700084836` PASS. Recovery checks run `50700084771` PASS.
- Historical tournament run `50700084749`, job `156446701860`: bounded tests PASS; rights-approval gate step 7 passed but official EOD/strict 2025–2026 holdout collection step 8 SKIPPED. Artifact `17395951885`, 816 bytes, SHA-256 `b892ac7bd98906f9d9283136a6954673f80d62d0338f7bdaeb48173b402dc7da`; it is gate/environment evidence only, not historical model results. No rerun: root cause is deliberately closed source-rights authorization gate.
- Production acceptance smoke run `50700085062`, job `156446703836`: failed at read-only deployment/route verification. No rerun; previous logs document upstream 502/health unavailability. Deployed commit remains unchanged.
- Independent ledger audit: latest_run reports VALID with 350 events and 0 errors. This is structural integrity only, not accuracy certification.

## Accuracy and acceptance
- Prospective candidate challenger: 0 matured eligible forecasts in the latest scorecard snapshot; directional accuracy is N/A (0/0), coverage 0, abstentions/missing outcomes remain visible. No percentage can honestly be claimed as proven.
- Historical tournament: official holdout not collected, so accuracy is NOT TESTED; no accuracy percentage is available.
- Existing small-sample diagnostic gate-audit metrics are not cohort-level acceptance evidence. Earlier 60-session diagnostics had a handful of research benchmark passes but only 20 OOS origins per symbol and unauthenticated caller-supplied inputs; 126/252 diagnostics are LOW_POWER_NOT_PROVEN and several failed benchmarks. Do not promote these to accuracy claims.
- Scenario matrix by symbol × horizon × month × regime, January–June→July strict forward test, pooled/per-symbol metrics, date-cluster bootstrap, Holm correction, full paired baseline suite and portfolio economics remain NOT TESTED / NOT PROVEN.
- External human review NOT PERFORMED. Independent computational audit is not human certification.

## Source screening and decisions
- TejHQ Hugging Face dataset card confirms historical NSE data and corporate-action caveats, but does not resolve exchange rights; see https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md.
- TejHQ docs distinguish free keyless OHLCV/actions/status from adjusted data and other endpoints requiring a free key or paid tier. No credentials requested; no paid endpoint used. https://tejhq.dev/docs
- SEBI circular on public disclosure data usage does not by itself establish the exchange-level rights for this particular packaged dataset; https://nsearchives.nseindia.com/web/sites/default/files/inline-files/SEBI_Circular_25022022_1.pdf.
- No new source with verified full point-in-time adjusted history, delisted-symbol continuity, publication timestamps and clearly reusable licence was accepted in this run.

## Status
- PASS: exact deployed SHA confirmed; deterministic framework/challenger/recovery tests PASS; shadow ledger structural integrity VALID; data-rights gate preserved.
- BLOCKED: TejHQ live status retrieval; historical source-rights approval and official holdout collection; production smoke endpoint health.
- NOT TESTED: scenario matrix, official historical accuracy, full portfolio economics, sector/index tests.
- NOT PROVEN: predictive superiority and calibrated prospective accuracy; medium/long-horizon outcomes.
- NOT PERFORMED: external human review.
- $0 spend; no merge, deploy, restricted data, authorization request, broker order or trade. Every decision NO_TRADE.

Next action: retry the keyless status endpoint next hourly run; if a genuinely newer trading_date is confirmed, update trigger.txt once using its current blob SHA. Continue exact-head workflow/ledger review. Keep long horizons blocked until outcomes mature.
