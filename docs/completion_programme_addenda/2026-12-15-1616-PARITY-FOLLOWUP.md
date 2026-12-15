# Deployment parity follow-up — 2026-12-15 16:16 IST / 10:46 UTC

A fresh GitHub compare was completed after the hourly record append:

- Base (Render LIVE application SHA): `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- Head (last main HEAD independently recorded before this run): `860c4b0fb3c107670edbce7874594c64fa6cc365`.
- Result: main is **27 commits ahead, 0 behind**. Changed application files include `forecast_integration.py` (44 additions / 12 deletions) and new `forecast_rate_limit.py` (34 additions), in addition to workflows/tests/docs. This confirms material app-code drift, not merely documentation drift.
- Main three-barrier CI run `49491240278` passed. However, PR #134 is still OPEN and exists specifically because production-smoke triggers previously omitted these forecast application paths and the smoke contract needs to verify `release_commit == github.sha`. The older production smoke #23 only validated SHA `8cb3cd1...`, not the newer main application code.
- Decision: do not trigger an unverified deployment. Keep deployment parity BLOCKED until PR #134 is reconciled against current main, exact-head checks pass, and the live-smoke workflow is confirmed to run on the changed forecast paths. Then deploy/auto-deploy and require the release SHA check plus full route/auth/fail-closed smoke.
- No deployment, merge, environment/network/database change or secret access was performed.
