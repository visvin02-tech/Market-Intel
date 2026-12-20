# 2026-12-20 — Probability challenger research implementation

## Scope and controls

Implemented a research-only challenger layer and prospective shadow capture. This does not alter the deployed forecast API, official validation gate, live action output, broker integration, production service, secrets, database, or trading permissions. All candidate forecasts are shadow-only. Decisions remain NO_TRADE. Source remains TejHQ personal-use research only; exchange-level reuse rights unconfirmed. $0 spend.

## Changes

1. Added `probability_challengers.py` with:
   - unweighted logistic regression;
   - existing balanced logistic regression;
   - analytical prior-corrected balanced probabilities (explicitly conditional on the prior-shift assumption);
   - constrained HistGradientBoosting challenger;
   - Platt calibration helper that requires aligned chronological OOF forecast timestamps and rejects any calibration target not matured strictly before the evaluation origin.
2. Added `scripts/run_shadow_validation.py` integration to compute and append all four candidate probabilities on the same feature rows, alongside the original diagnostic probability. Candidate source-code hash now includes the challenger module. Original official engine gate and original forecast field remain unchanged.
3. Added `scripts/score_shadow_challengers.py` to pair candidate probabilities only with matured settlements, score Brier skill against 50% and training-prior benchmarks, resample whole forecast-origin dates, and apply a fixed 48-comparison Holm family. Missing maturity and low date counts remain unproven. Even statistically positive screening results cannot promote a model because a development-only power plan and fresh confirmatory holdout are still required.
4. Updated the prospective shadow workflow to run challenger tests and scoring, then persist only derived challenger scorecard and immutable shadow ledger data.

## Verification

- Local deterministic tests: 12 passed across challenger fitting/prior correction/calibration leakage checks and matured-only scorecard logic.
- The GitHub Actions prospective shadow workflow triggered on the current research branch at run 50624233714; status was PENDING at the time of this addendum. Its result must be checked before claiming CI success.
- No real matured candidate settlements are yet claimed. New candidate forecasts will begin accumulating only after the workflow successfully records them. The scorecard must remain NOT_PROVEN until enough outcomes mature and all acceptance requirements pass.
- This implementation has not yet demonstrated predictive superiority or improved realized forecast accuracy. It provides the controlled candidate models, immutable prospective capture, and independent scoring route needed to test for improvement without contaminating the holdout.

## Remaining proof gates

- Confirm the GitHub Actions run and inspect any job logs/failures.
- Confirm new candidate forecast events are appended with the current model/code hash and no raw bars in artifacts.
- Wait for matched matured outcomes; compute Brier/log-loss, calibration, AUC and paired date-block intervals against both baselines.
- Establish a predeclared development-only power plan before interpreting significance; retain the full 48-test correction.
- Promote only after a genuinely fresh forward confirmatory holdout passes. Do not deploy candidate models based on synthetic tests or development-only gains.

## Acceptance

Engineering primitives and local tests: PASS. GitHub CI: PENDING. Candidate historical superiority: NOT PROVEN. Prospective candidate outcomes: NOT MATURED. Production model change: NONE. Trading: NO_TRADE. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
