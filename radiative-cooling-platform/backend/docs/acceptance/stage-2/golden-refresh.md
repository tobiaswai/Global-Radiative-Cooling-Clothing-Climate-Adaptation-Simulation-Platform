# Stage 2 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Cause: evaporation limited by explicit Re,cl. Previous factor 1/(1 + 0.45·clo·h_c)
was equivalent to Re,cl ≈ 27.3·clo m²·Pa/W; new default derivation R_cl/(LR·i_cl)
with i_cl = 0.45 gives Re,cl ≈ 20.9·clo m²·Pa/W (control 0.5 clo: 13.6 → 10.4;
RC 0.4 clo: 10.9 → 8.4). Expect slightly lower skin temperatures for both garments.

Evidence (git history of `backend/tests/fixtures/dubai_2h/expected_results.json`):
- before: commit `949adfa` (model_version 0.4.0)
- after: commit `ac8c483` "PR-2 Environmental Simulation Module" (model_version 0.5.0, parameter set 2.0.0)

| metric | before | after | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 1.3193 | 0.7846 | -0.5347 |
| final_core_temperature_improvement_c | 0.6571 | 0.1362 | -0.5209 |
| average_skin_temperature_improvement_c | 0.9531 | 0.43 | -0.5231 |

model_parameter_set_sha256 (2.0.0): `ebc0c64245c3d751ef4bc00bdb0f3bd4b2b8ed696842009f770e5ec4e6603e71`

Caveat: commit `ac8c483` bundles the whole PR-2 change (environment module, parameter registry,
evaporation limit). The delta above is the sum of all of them, not the evaporation change alone,
and is directionally consistent with "lower skin temperatures for both garments". These values are
the same ones Stage 3 records as its "before (2.0.0)" state.
