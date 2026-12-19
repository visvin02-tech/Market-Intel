# MarketIntel model-proof surveillance — 19 December 2026, 19:43 IST

## Repository and CI
- PR #155 OPEN / UNMERGED; exact head `3d6eb96c085b258b08bb26f0a4a3728c324b0392`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Seven pull_request workflows on this head passed: 50491941673 (model-proof tests), 50491941677 (IPO V2), 50491941681 (IPO route), 50491941691 (forecast smoke), 50491941674 (production acceptance smoke), 50491941722 (three-barrier recovery), 50491941727 (historical tournament workflow).
- Tournament job 155796473464 passed bounded tests and rights check but skipped actual collection/holdout. Artifact 17310877828 is 816 bytes, SHA-256 `d396045c257c11c6915d067c839035bf242473f7ccc5d41627e1252b21ada724`; not a scorecard.

## Shadow and source
- latest_run remains 2026-12-16, 60 forecasts, 160 gate audits, 220 events, zero settlements; latest_run blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- Independent ledger audit PASS_LEDGER_INTEGRITY only; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`; predictive accuracy not certified; external review not performed.
- TejHQ status endpoint inaccessible. No new date/action confirmation, trigger, forecast or settlement. Trigger blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Hugging Face adjusted dataset page visible; 18 Dec 2026 13:18 update for adjusted NSE 2024 file (commit `55526cf`). Dataset lags by >1 month. TejHQ terms remain personal-use-only, no exchange licence and no raw redistribution: https://tejhq.dev/data-terms.

## Render
- Research endpoint live commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- Forecast engine live pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main app live commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`.

## Acceptance
- Engineering/route CI PASS; historical holdout BLOCKED by NSE-rights flag; predictive superiority NOT PROVEN; shadow freshness BLOCKED; portfolio economics and sector/index NOT TESTED; long-horizon prospective outcomes NOT MATURED; external human review NOT PERFORMED.
- No deployment, merge, secret/config changes, paid resource, raw-data retention or execution. $0; NO_TRADE. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
