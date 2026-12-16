# Stage 30 Acceptance Report (`ADR 0030`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `AF0` | Hash & Canonical Serialization Invariance | **PASS** | `context_sha256` invariant across `sobol` vs `sobol_simplex`; `hash_mismatches = 0` across `14` DB datasets / `25` models |
| `AF1` | 8D Optical-Simplex Sampling & Material Domain Gate | **PASS** | `128` draws: `sobol` `30/128` valid (`0` NanoPE), `sobol_simplex` `128/128` valid (`0` rejected, `25` opaque, `18` NanoPE); NanoPE `SET*` error `6.1533 °C -> 3.0521 °C` + `material_distance` physics fallback verified |
| `AF2` | 8-Variable Optimization & Cross-Year Multi-City Screening | **PASS** | `MAX_OPTIMIZATION_VARIABLES = 8`; cross-year `((2023, 12), (2024, 1), (2024, 2))`; multi-city screening `mean` & `worst_case` exact physics parity |
| `AF3` | Climate Atlas `SET*` Batch Verification Parity | **PASS** | `annual_mean_set_cooling_c` MAE `0.0267 °C`, coverage `100%`, Spearman `1.00` |
| `AF4` | OpenAPI Contract Snapshot Sync (`api-contract.json`) | **PASS** | `192` live OpenAPI schemas match root `api-contract.json` bit-for-bit |
