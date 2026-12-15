# Current-main and PR #141 comparison correction — 2026-12-15 22:16 IST

- After the append-only logbook/addenda commits, current main HEAD is `ac64e562edb6f5f035262c9964ae72d92379621e`.
- Fresh GitHub compare of Render LIVE app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` to current main: **47 ahead / 0 behind**. Diff includes `forecast_integration.py` and `forecast_rate_limit.py` runtime changes plus workflow/test/documentation changes. This remains material release drift.
- Fresh compare of PR #141 head `21724f7d27d21b1620c630e3a462a928b7a158f5` to current main: **4 ahead / 4 behind, DIVERGED**, merge base `8ce79c6d1922a09044340c3d7433329e2fe48a31`. The behind commits are append-only documentation/logbook updates. Do not rebase until its active exact-head workflows finish; then rebase and rerun all required checks.
- At 16:50 UTC, PR #141 three-barrier run 49594472223, production smoke 49594472360 and forecast smoke 49594472279 remained IN_PROGRESS; IPO smoke 49594472290 was SUCCESS. No final acceptance claim.
