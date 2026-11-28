# Stage 15 acceptance: anchored-residual surrogate (ADR 0014), screening and warm start (ADR 0015)

Physics unchanged: MODEL_VERSION 0.11.0, parameter set 6.0.0, golden fixture must pass unchanged.
Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Q0a | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | all green; `test_golden_dubai_2h` unchanged | |
| Q0b | `/surrogate` lists S14-M2 models | format 2 still loads; target "Absolute"; /predict without model_id never picks a stale model | |
| Q1 | Backfill D1 and D2 anchors | `anchored_chunks == completed_chunks`; cost = 2 simulations per sample day (record wall time); no chunk refused for weather change | |
| Q2 | Train S15-M3-anchored-{physics_informed, base} on D1 | conformal margins non-zero; record LOCO/LOSO MAE vs S14-M2 for all 4 targets | |
| Q3 (P2) | `evaluate_surrogate.py M3 D2` | at least one M3: in-domain MAE <= 1.5x threshold and coverage >= 0.70 for all 4 targets (Verdict PASSED). Gate for Q4/Q5 | |
| Q4 | Screenings S1-S4 | S1: top1_confirmed true, top-k Spearman >= 0.6, audit MAE <= 1.5x threshold for objective/constraint metrics, physics used <= 5 % of full-physics equivalent. S3 vs S1: record whether pessimistic ranking changes the recommendation. S4: record in-domain share and audit MAE on 2022 | |
| Q5 | W1 warm start, 5 seeds | median evaluation ratio <= 0.7; surrogate final <= LHS final + tolerance in every seed; `initialization.strategy == surrogate` in every surrogate run | |
| Q6 | Fallback drills: (a) optimization with a model whose context differs (e.g. duration 60) -> 422 SURROGATE_CONTEXT_MISMATCH; (b) screening with a rejected model -> 409; (c) bump MODEL_VERSION locally -> stale model: warm start falls back to LHS with a warning, screening -> 409 | as stated | |
| Q7 | UI: train anchored model, backfill button, sweep shows target mode and context simulations, new screening, detail plot and table, optimization "Adopt model context" + surrogate start | all reachable; recommended candidate is a physics result | |

If Q3 fails for both M3 models: read the per-city MAE table of the validation report.
A single climate (e.g. Lhasa or Nairobi highlands) usually dominates; either generate a
dedicated dataset for it or exclude it from the model's domain and record that in ADR 0014.
Do not lower thresholds without recording the reason in ADR 0011. Q4/Q5 are not run
without a passing Q3 (screening refuses rejected models by design).