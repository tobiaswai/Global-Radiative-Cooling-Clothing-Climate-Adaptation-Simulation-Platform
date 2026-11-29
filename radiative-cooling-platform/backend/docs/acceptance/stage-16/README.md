# Stage 16 acceptance: domain-aware, use-specific surrogate acceptance (ADR 0016)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| T0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; M3 models show "prediction"/"rejected" per old status | |
| T1 | Re-run one Stage 15 W1 surrogate seed | `/optimizations/{id}` result has `initialization.strategy == surrogate`; UI panel filled | |
| T2 | `run_stage16_experiments.py --train <D1>`; save both report.md | LOCO in-domain share per group recorded; Lhasa share < others; accepted_uses recorded | |
| T3 | Compare all-row vs in-domain LOCO/LOSO MAE vs M3 | in-domain MAE of each target; record whether prediction is accepted (not required) | |
| T4 | `evaluate_surrogate.py <M4> <D2>` | in-domain share (box + context) >= 0.7; ranking median Spearman >= 0.8 for objective metrics | |
| T5 (= Q4) | `run_stage15_experiments.py --screen <M4>` with M4 accepted for ranking | S1: top1_confirmed, top-k Spearman >= 0.6, audit MAE <= 1.5x threshold, physics <= 5 % of full | |
| T6 (= Q5) | `run_stage15_experiments.py --warm-start <M4>`; `summarize_warm_start.py` | median eval ratio <= 0.7; strategy == surrogate in every surrogate run | |
| T7 | Drills: (a) sweep a city/date far from training -> context distance > radius, source physics; (b) ranking-only model: /predict source never "surrogate", screening allowed; (c) optional `--quantile-sweep`: record accepted_uses and in-domain shares for q = 0.9 / 0.95 / 0.99 | as stated | |

If T2 rejects ranking: read the ranking table. If the regret fails only for
peak_core_temperature_c (small within-day spread), record it; the ranking objective in
S1 is skin_excess_degree_hours. Do not raise regret_factor without recording why in ADR 0016.