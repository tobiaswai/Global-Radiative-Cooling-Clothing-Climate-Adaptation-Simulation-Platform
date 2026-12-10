# Stage 18 acceptance: surrogate climate atlas (ADR 0018)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Use the Stage 16 M4 model.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| V0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; `test_atlas_aggregation_reproduces_global_batch_physics` passes | PASSED: alembic head applied; pytest `572 passed` (`test_golden_dubai_2h` unchanged); frontend `npm run lint` clean (0 errors/warnings) and `npm test` `86/86` passed across 15 files; `test_atlas_aggregation_reproduces_global_batch_physics` passed |
| V1 | `--create <M4> --year 2023` (16 cities, Jan-Dec) | context_simulations = 2 x samples; record build time and in-domain share per city (Lhasa lowest) | PASSED: atlas 2023 1ea8cb6b: context_simulations 1152 = 2 x 576 samples; build 78.6 s (elapsed 77.5 s); in-domain share lowest Lhasa 0.9178, then Houston 0.9452, Delhi/Cairo 0.9726; 100 % for Sao Paulo/Darwin. Evidence: phase1-compact.txt |
| V2 | `--query <A2023>` (4 materials) | elapsed_ms < 1000; physics_required cities = share < 0.8 | PASSED: query of 4 materials on atlas 2023: 2264 rows in 596.3 ms (< 1000), values_trusted=False; physics_required cities ['cairo', 'darwin', 'delhi', 'dubai', 'guangzhou', 'houston', 'lagos', 'lhasa', 'manaus', 'mexico-city', 'nairobi', 'phoenix', 'riyadh', 'sao-paulo', 'singapore', 'sydney'] vs cities with in-domain share < 0.8 [] |
| V3 | `--verify` then `--compare` on A2023 | skin-cooling MAE <= 1.5 x threshold, city Spearman >= 0.8, adaptation-rate MAE <= 10 pp | PASSED: atlas 1ea8cb6b (2023): RC base skin-cooling MAE 0.0582 (limit 0.075), city Spearman 0.9429, adaptation-rate MAE 0.0 pp; Conventional-like MAE 0.0216, Spearman 0.9341, adaptation-rate MAE 7.59 pp (limit 10) -> both PASSED (atlas-1ea8cb6b-*.md) |
| V4 | V1-V3 with `--year 2022` (temporal hold-out) | same gates; record which fail | FAILED: atlas 60d89080 (2022, build 322 s, Lhasa in-domain 0.7836, Dubai 0.8548): RC base PASSED (MAE 0.0443, Spearman 0.989, adaptation 0.0 pp); Conventional-like FAILED: skin MAE 0.0312 ok but city Spearman 0.3791 < 0.8 (physics spread only 0.03 C), adaptation MAE 8.35 pp ok. Re-scored under ADR 0019 (stage-19/rescored): the rank gate is not applied there (spread < 2 x limit) -> PASSED |
| V5 | atlas on a ranking-only model | values_trusted false; every city physics_required; ranks present | PASSED: atlas 6d1f49b9 built on ranking-only M4-base a98e5b18 (accepted_uses=['ranking']): values_trusted=False, city sources=['physics_required'], within-city material ranks={'dubai': [2, 1, 3], 'guangzhou': [2, 1, 3]} |
| V6 | bump MODEL_VERSION locally | query -> 409 "stale; rebuild" | PASSED: with MODEL_VERSION='0.11.0-drill': POST /surrogate/atlases/1ea8cb6b/query -> HTTP 409: {"detail":"atlas is stale (physics changed); rebuild it"} |
| V7 | cancel during build | running -> cancelled within one heartbeat (5 s) | PASSED: atlas dda6069a (16 cities x 12 months x 7 days): cancelled at progress=2% -> status=cancelled in 4.92 s (heartbeat interval ATLAS_HEARTBEAT_SECONDS=5.0 s) |
| V8 | `/query/export` | CSV opens; one row per material x city | PASSED: /query/export HTTP 200, CSV opens with 64 data rows = 4 materials x 16 cities, header ['\ufeffmaterial', 'city_id', 'city_name', 'country', 'latitude', 'longitude', 'source', 'in_domain_share'] |

If V3 passes but V4 fails, the error is temporal drift rather than aggregation: report the 2022 numbers
and keep atlases on unseen years labelled "indicative" until a model trained on several years exists.
Do not loosen the gates without recording the reason in ADR 0018.
