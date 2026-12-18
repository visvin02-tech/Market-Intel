# Research-only proposal — horizon-scaled validation folds

Date: 2026-12-18 15:49 IST

## Evidence

The deployed `forecast_validation.py` at commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` declares `test_size=80` and creates test origins with `range(start, end, horizon_bars)`. It rejects a fold when fewer than five test origins remain. Thus the default yields at most 4 origins for horizon 21 (80 / 21) and 2 for horizon 60 (80 / 60), producing the observed `FORECAST_VALIDATION_INPUT_REJECTED` abstentions. This is a real configuration/design defect, not evidence of model failure and not a reason to relax the five-origin minimum.

## Proposed isolated research patch

Keep the public request's `test_size` as a minimum number of bars, and calculate an effective per-fold bar span:

```python
effective_test_size = max(req.test_size, 5 * req.horizon_bars)
minimum = req.min_train_size + req.n_splits * effective_test_size + req.horizon_bars
if len(req.bars) < minimum:
    raise ValueError(
        f"Need at least {minimum} bars for {req.n_splits} folds "
        f"with {req.horizon_bars}-bar horizon and at least five test origins per fold."
    )
```

Use `effective_test_size` for each fold's end boundary; retain the existing non-overlapping origin step `horizon_bars`, the training purge `start - horizon_bars`, fold-local preprocessing, and the existing minimum `len(test) >= 5`. Return both requested and effective test sizes in the validation design metadata. If the caller supplies too few bars after this calculation, abstain with the explicit minimum-bars error; do not lower the test-origin requirement.

Expected spans at the current default: horizon 1 → 80 bars; 5 → 80; 21 → 105; 60 → 300. For four folds and minimum train size 300, the required bars become 621, 741, 1560 and 1500 respectively (plus any caller-configured minimums); this must be tested against actual request sizes before acceptance.

## Required tests before considering merge

1. At horizons 21 and 60, each fold has at least five non-overlapping OOS origins and no target overlap.
2. Purge remains at least horizon bars; no training label reaches a test origin.
3. Training-only transforms and feature cutoffs remain unchanged.
4. Exactly insufficient data returns a deterministic explicit abstention; one additional bar is not silently accepted if the final fold is incomplete.
5. Short horizons preserve current 80-bar behaviour.
6. Repeated runs on fixed inputs reproduce folds and metrics.
7. Live API output still never authorizes trading; all decisions remain NO_TRADE until independent source rights and all research gates pass.

## Status

PROPOSED_ONLY / NOT IMPLEMENTED / NOT DEPLOYED / NOT MERGED. The live Render service remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. This proposal changes no production service, secrets, data rights, or trading controls.
