# Production smoke cancellation root-cause follow-up — 2026-12-15 22:16 IST

## Finding
- Re-inspected current-main and PR #138 production smoke workflow. Both use the same repository-wide concurrency key `marketintel-live-production-smoke` and `cancel-in-progress: false`.
- GitHub Actions documentation states that the default concurrency queue keeps only one pending run in a group; when another run queues, the earlier pending run is cancelled/replaced even when `cancel-in-progress: false`. Source: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency (reviewed 2026-12-15).
- This is a plausible mechanism for the earlier production smoke cancellation, but no cancellation actor/reason was exposed by the cancelled run. Do not label it a proven root cause. The forecast smoke is a separate workflow and its own concurrency group still needs inspection if its cancellations recur.

## Reversible implementation
- Created fresh branch `fix/production-smoke-release-sync-queue-2026-12-15` from current main `8ce79c6d1922a09044340c3d7433329e2fe48a31`.
- Opened [PR #141](https://github.com/visvin02-tech/Market-Intel/pull/141), head `21724f7d27d21b1620c630e3a462a928b7a158f5`, 4 commits ahead / 0 behind. It transplants the event-aware release-SHA gate and forecast proxy path filters from stale PR #138, and sets `queue: max` with `cancel-in-progress: false`.
- Added a regression assertion that the workflow retains the multi-pending queue policy. The test file was fetched again and verified to use a valid simple SHA expression matcher.
- Exact-head workflow run inventory immediately after PR creation returned no runs yet. CI and live acceptance remain PENDING/NOT TESTED; no merge or deploy.
- PR #138 remains open as a superseded duplicate until PR #141 passes all required checks. Do not merge both.

## Acceptance and safety
- Current compare: PR #141 head `21724f7d27d21b1620c630e3a462a928b7a158f5` is 4 ahead / 0 behind base `8ce79c6d1922a09044340c3d7433329e2fe48a31`; status ahead, not diverged.
- Scope is workflow/test only. No production runtime, DB, credentials, source rights, network policy, billing, or trading changed.
- Next: wait for exact-head three-barrier CI and production smoke; require successful current-main release SHA and full route/auth/fail-closed evidence before merge. Keep $0 and NO TRADE.
