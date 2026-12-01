# Stage 18 acceptance: surrogate climate atlas (ADR 0018)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Use the Stage 16 M4 model.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| V0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; `test_atlas_aggregation_reproduces_global_batch_physics` passes | |
| V1 | `--create <M4> --year 2023` (16 cities, Jan-Dec) | context_simulations = 2 x samples; record build time and in-domain share per city (Lhasa lowest) | |
| V2 | `--query <A2023>` (4 materials) | elapsed_ms < 1000; physics_required cities = share < 0.8 | |
| V3 | `--verify` then `--compare` on A2023 | skin-cooling MAE <= 1.5 x threshold, city Spearman >= 0.8, adaptation-rate MAE <= 10 pp | |
| V4 | V1-V3 with `--year 2022` (temporal hold-out) | same gates; record which fail | |
| V5 | atlas on a ranking-only model | values_trusted false; every city physics_required; ranks present | |
| V6 | bump MODEL_VERSION locally | query -> 409 "stale; rebuild" | |
| V7 | cancel during build | running -> cancelled within one heartbeat (5 s) | |
| V8 | `/query/export` | CSV opens; one row per material x city | |

If V3 passes but V4 fails, the error is temporal drift rather than aggregation: report the 2022 numbers
and keep atlases on unseen years labelled "indicative" until a model trained on several years exists.
Do not loosen the gates without recording the reason in ADR 0018.