# Stage 14 acceptance

Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| P0a | `alembic upgrade head`; /surrogate lists S13-M1 | M1 "outdated – retrain", not accepted; /predict with its id -> 409 | |
| P0b | Set SURROGATE_CHUNK_TIMEOUT_SECONDS=60, start D3, kill -9 the surrogate worker mid-chunk, restart | within 60 s + reaper interval the chunk is queued again, attempt 2, dataset completes | |
| P1 | `run_stage14_experiments.py --surrogate <D1>`; save both /report.md | conformal_margins non-zero; table of LOCO/LOSO MAE base vs physics_informed | |
| P2 | `evaluate_surrogate.py <M2> <D2>` for both models | physics_informed: in-domain MAE <= 1.5x threshold and coverage >= 0.70 for all 4 targets; record out-of-domain share | |
| P3 | R0 detail page and export ZIP | per city avoided = control - RC; annual = sum of monthly; CSV columns present | |
| P4 | `--robustness`, compare R0..R4 | record mean delta and Spearman per metric for R1..R4 vs R0; "robust ranking" only where rho >= 0.8 | |
| P5 | Export one Stage 12 optimization | ZIP opens; README best design and warnings equal the detail page | |
| P6 | "Duplicate & edit" on R0, change only sky view factor, submit, compare with R3 | request differences list is empty (only name differs) | |

If P2 fails with physics_informed: try material_count 2048 or sample_days_per_month 7
for D1, or exclude the extreme city named by the largest per-city MAE. Do not lower
thresholds without recording the reason in ADR 0011. M7 (Stage 15) requires P2.