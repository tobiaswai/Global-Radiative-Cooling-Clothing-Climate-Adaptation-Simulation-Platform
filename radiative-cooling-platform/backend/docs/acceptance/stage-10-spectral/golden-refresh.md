# Stage 10 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes: four registry constants added (second_radiation_constant,
atmospheric_window_lower/upper_um, emissivity_reference_temperature);
MODEL_VERSION 0.7.0 -> 0.8.0. Both fixture garments are gray, so the selective
path is not exercised.

Evidence: git history of `backend/tests/fixtures/dubai_2h/expected_results.json`
(before: commit `59ade2a`, model 0.7.0; after: commit `3df2d9f` "four registry constants added", model 0.8.0).

| metric | before (0.7.0) | after (0.8.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | 2.1232 | 0 (must be 0: PASSED) |
| final_core_temperature_improvement_c | 1.9117 | 1.9117 | 0 (must be 0: PASSED) |
| average_skin_temperature_improvement_c | 1.2876 | 1.2876 | 0 (must be 0: PASSED) |

model_parameter_set_sha256: cab48ac8... (4.0.0, `cab48ac8b5c9a6f55dce17d397ac11ca463ae306cf58e811a7c953b3384967a6`) -> `57abf89ceb81973447655930dd9f76a13587e72017f7e370f9a89a0ede779ec2` (5.0.0)
parameter_fingerprint: 10003d40... (`10003d40edfe81c9756d66634a00474e428e1ce9856deb5e9de7dbb25b329874`) -> `587fffddb97b65905b6d977eb31891b10a4c63931a546dad0fc71b0e0e5a8eaa`
