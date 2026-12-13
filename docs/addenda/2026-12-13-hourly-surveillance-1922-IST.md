# Hourly Surveillance Addendum — 2026-12-13 19:22 IST

This addendum supplements `docs/COMPLETION_PROGRAMME_LOGBOOK.md` and does not replace prior entries.

## Current evidence

- GitHub PR #68 exact-head three-barrier CI run 49109531885: PASS.
- Forecast integration CI run 49109531883: PASS.
- Exact-head public-source tournament run 49109531889: IN_PROGRESS. Job 151087932895 has install, environment capture and Python compilation complete; chronological data collection/benchmark still running. Auxiliary manifest and artifact upload have not run.
- Main Render Oregon Free service remains on LIVE deploy `dep-dcf31mq9lscs73fjcr10`, application SHA `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`. Recent Render logs show repeated health requests returning HTTP 200 through 13:51:58 UTC. No full route smoke was performed in this run.
- Forecast Render Singapore Free service's latest available logs are stale: /health HTTP 200 through 05:46 UTC and orderly shutdown at 06:01 UTC. No fresh health assertion is made.
- Neon Oregon primary branch catalog confirms the expected tables. The last independently verified SQL state remains migration v3, 22 development_logbook rows and zero exchange bars/evidence; schema v4 has not been accepted or deployed.

## Root-cause classification and competitor lessons

1. **Compute/runtime/resource constraint:** the earlier monolithic tournament timed out because archive sweeps and multiple deep models were coupled into one oversized job. The current split core/deep design is being tested; exact-head artifact acceptance is pending. NautilusTrader's modular, event-driven and crash-only architecture is a reference pattern: https://nautechsystems.github.io/nautilus_docs/latest/concepts/architecture/
2. **Model interface/input-contract defect:** Chronos3 previously failed because frequency could not be inferred. Likely contributing factors include irregular timestamps, missing exchange sessions and absent frequency metadata. Do not assume generic calendar-day frequency or forward-fill exchange holidays. Proposed fix: validate a timezone-aware, unique, monotonic India trading-session index and provide an explicit supported frequency only when the calendar contract is satisfied. Tests must cover holidays, gaps, duplicates and irregular observations.
3. **Validation-methodology gap:** adopt a small Freqtrade-style lookahead perturbation test: https://www.freqtrade.io/en/latest/lookahead-analysis/ . Future rows after T must not alter features/signals/predictions at or before T; a deliberately leaky fixture must be detected.
4. **Lineage/reproducibility gap:** adopt a compact local manifest inspired by MLflow lineage/versioning: https://mlflow.org/docs/latest/model-registry/ . Bind code SHA, data hashes, provenance/rights, parser/schema versions, dependencies, seed, folds, parameters, warnings, metrics and artifact hashes. Do not deploy a registry service yet.
5. **Architecture boundary gap:** separate source adapters, normalization, QA, evaluation and audit/artifact publishing, informed by LEAN's modular datafeed/result/realtime boundaries: https://www.quantconnect.com/docs/v2/lean-engine/getting-started . DVC's stage DAG/cache/reproduction model is another reference, but do not add it as a dependency without measured need: https://doc.dvc.org/user-guide/pipelines/running-pipelines .

## Decision register

| Priority | Candidate adaptation | Measurable acceptance | Decision |
|---|---|---|---|
| Critical | Calendar-aware frequency contract for Chronos and all time-series models | Correct frequency on valid NSE session series; reject ambiguous/irregular series; holiday/gap/duplicate tests | ADAPT — not implemented |
| Critical | Future-data perturbation leakage test | No pre-T output changes when future rows are perturbed; leaky fixture fails | ADAPT — proposed |
| High | Immutable per-run lineage manifest | Deterministic replay matches counts and outputs within declared tolerance | ADAPT — local JSON first |
| High | Checkpointed partition collection with checksums | Interrupted run resumes without duplicate/missing dates; manifest proves coverage | RETAIN / VERIFY in active workflow |
| Medium | Event envelope and deterministic replay | Same ordered input events/config reproduce same decision and audit hash | DEFER until data pipeline stable |

All references are public documentation; no competitor service or paid endpoint was used. Verify source licenses before copying code. No production code, DB state, credentials, network policy or spending was changed.

## Remaining blockers

- Repository Actions secret `MARKETINTEL_API_TOKEN` was previously confirmed missing. Owner must configure the already-authorised Render token under that exact secret name; never share the value in chat.
- Schema v4, authenticated NSE ingestion, source reconciliation, PIT/total-return prices, full costs, untouched holdout and predictive-edge acceptance remain blocked.
- Forecast service auth/public ingress and independent encrypted backup/restore remain open.
- Continue RESEARCH ONLY / NO TRADE; $0 spend; same-region PostgreSQL.
