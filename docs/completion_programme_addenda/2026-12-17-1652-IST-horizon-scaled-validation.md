# Horizon-scaled validation research patch — 17 December 2026, 16:52 IST

## 2026-12-17 16:52 IST — horizon-scaled validation patch verification

- Separate research branch created from the exact deployed forecast-engine commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636: research/horizon-scaled-validation-2026-12-17. It is not merged or deployed.
- Research patch changes forecast_validation.py to set effective_test_size=max(requested_test_size, 5*horizon) and to raise the effective training start enough to retain 200 usable training rows after the horizon purge and 50-bar feature warm-up. It reports requested/effective fold sizes and computed minimum bars. It does not relax the five-test-origin requirement.
- Deterministic test workflow 50040922132 completed SUCCESS; all four tests passed. Tested code commit 18ed7686645fc24479e7b59908b23ad341e0a89a; a later docstring-only commit is 0d74205b7e3641d7938a77e7c3b098f5d343f1bf.
- Exact design arithmetic with current API defaults (300 minimum train index, four folds, requested test size 80): 1/5 sessions retain 80 bars per test fold; 21 sessions use 105 bars and require at least 741 input bars; 60 sessions use 300 bars, effective training start 310, and require at least 1,570 input bars. These are design calculations; full API integration/forecast-skill validation is NOT TESTED.
- Historical tournament run 50040612285 remains IN_PROGRESS on code head 770a739b1c80fc99fa34a94a987671ee9e80ca2e; dataset/model execution has not yet completed, independent audit and artifact publication remain pending. No result is claimed.
- All changes remain research-only. Production forecast engine remains pinned to 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; no merge/deploy, spend, secret changes, data-rights bypass or execution. NO_TRADE.

## Evidence
- Research branch: https://github.com/visvin02-tech/Market-Intel/tree/research/horizon-scaled-validation-2026-12-17
- CI run: https://github.com/visvin02-tech/Market-Intel/actions/runs/50040922132
- Source forecast engine base: https://github.com/visvin02-tech/Market-Intel/tree/5ec59e3fe2bdebb43c0f015242fbcf5c701e5636
- Historical tournament still running: https://github.com/visvin02-tech/Market-Intel/actions/runs/50040612285
