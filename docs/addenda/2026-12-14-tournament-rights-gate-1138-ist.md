

## 2026-12-14 11:38 IST / 06:08 UTC — rights-gated tournament queue state
- Latest rights-gated public tournament run #94 / `49220217028` was cancelled while pending behind the older pre-review run #73 / `49215970728`, which remains IN_PROGRESS. Run #73 predates the default-closed data-rights gate; its output is not accepted and must not be reused. No cancellation control is available through the connected GitHub actions, so the repository owner must cancel run #73 in GitHub Actions if immediate stop is required.
- Current-main three-barrier CI #407 / `49220216879` passed all three barriers, including the corrected default-closed source-rights unit test. Future collection remains disabled unless rights approval is explicitly set; no new data collection was initiated by the accepted main workflow.
- OIDC backfill workflow run #3 / `49217960974` failed its protected admin GET preflight with HTTP 401 from the old Render runtime; the actual backfill job was SKIPPED. No NSE ingestion POST or DB write occurred.
- Render service remains LIVE/healthy on old SHA `113276c27ce73c3c45fbf02882810235f654ef90`; GitHub main after PR #88 is `b527fa80b7e829b3f7a362a941701835dd85a76b`. Auto-deploy remains configured but no deployment event has appeared.
- Read-only database state unchanged: schema v3, 22 development_logbook rows, zero exchange bars/evidence, no manifest table. Maintain RESEARCH ONLY / NO TRADE.
