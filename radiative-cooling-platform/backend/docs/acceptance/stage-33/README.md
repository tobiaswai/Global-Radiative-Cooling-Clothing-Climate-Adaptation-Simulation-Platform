# Stage 33 Acceptance Report (`ADR 0033`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **New Surrogate Assets Persisted**: `S33-M10-16city-3yr-calibrated` (`cd19009a-26d3-46b4-9dae-37c146d72a9d`) & `S33-A5-16city-calibrated-atlas` (`e0980060-1664-47ae-91dc-d789d4fd2056`) (`S31-M9` & `S31-A4` untouched and byte-identical)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `BG0` | PostgreSQL Hash & Trajectory Invariance | **PASS** | `15` datasets, `3237` checkpoints, `4` default schemas, `3` preset trajectories: `0` mismatches |
| `BG1` | Multi-Year Climatology Series (`3 cities × 3 yrs`) | **PASS** | Max error vs NumPy: mean `0.00e+00`, `std(ddof=1)` `0.00e+00`, OLS slope `3.99e-12` |
| `BG2` | Min-Max Robust Optimization (Guangzhou Sun vs AC) | **PASS** | Worst-case SET* discomfort: robust `6.8492` vs outdoor-only `6.8492` & indoor-only `32.5014 °C·h` |
| `BG3` | Aggregate Split-Conformal Interval Calibration | **PASS** | `5/5` targets calibrated on `S31-D8` (`calibrated_coverage >= 0.85`); `S31-M9`/`S31-A4` byte-identical |
| `BG4` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `204` OpenAPI schemas match root `api-contract.json` bit-for-bit |

## `BG3` Aggregate Interval Calibration Breakdown (`S33-M10` on `S31-D8`, `leave_one_city`)

| Target | Basis | Units | Nominal | Raw Coverage | Calibrated Coverage | Mean Width (`Raw -> Calibrated`) | Signed CQR Margin |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `mean_skin_cooling_c` | `eligible` | `1856` | `0.90` | `0.995` | `0.902` | `0.1797` -> `0.1008` | `-0.0397` |
| `mean_core_cooling_c` | `eligible` | `1856` | `0.90` | `0.991` | `0.907` | `0.0915` -> `0.0558` | `-0.0182` |
| `skin_excess_degree_hours` | `all` | `2688` | `0.90` | `1.000` | `0.896` | `0.2636` -> `0.1098` | `-0.0768` |
| `peak_core_temperature_c` | `all` | `2688` | `0.90` | `0.908` | `0.903` | `0.1826` -> `0.1791` | `-0.0018` |
| `mean_set_cooling_c` | `eligible` | `1856` | `0.90` | `0.988` | `0.919` | `0.4459` -> `0.2752` | `-0.0899` |
