# Stage 13 golden refresh (Dubai 2023-07-15 12:00, 2 h, legacy_stage1)

Causes: MODEL_PARAMETER_SET_VERSION 5.0.0 -> 6.0.0 (label fix, no constant changed in
Stage 13); MODEL_VERSION 0.10.0 -> 0.11.0 (ADR 0012). The fixture person does not walk.

Evidence: git history of `backend/tests/fixtures/dubai_2h/expected_results.json`
(before: commit `657d067`, model 0.10.0; after: commit `64a6ca4` "stage-13-surrogate", model 0.11.0).

| metric | before | after | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | 2.1232 | 0 (must be 0: PASSED) |
| final_core_temperature_improvement_c | 1.9117 | 1.9117 | 0 (must be 0: PASSED) |
| average_skin_temperature_improvement_c | 1.2876 | 1.2876 | 0 (must be 0: PASSED) |

parameter_fingerprint: 80d30c26... (`80d30c26549f43a45fa553e843ea2b1a73788bf23819c0b72b8fb9d3d6103e7b`) -> `11af93da5f589d89b6bb51fe23d7ecdae3caf3c8bba0c262b92089ade126795b`
model_parameter_set_sha256 unchanged: `4e08b169ffe11abb73de5a6b130c0cca4a5880cd848c2f6f9f3e42c189ab524c` (set version label 5.0.0 -> 6.0.0)
