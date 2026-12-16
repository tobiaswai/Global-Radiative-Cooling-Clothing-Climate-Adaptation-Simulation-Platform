# Stage 32 Acceptance Report (`ADR 0032`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **Built-In Climate Cities**: `20` (added `beijing`, `london`, `melbourne`, `madrid`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `AG0` | PostgreSQL Hash & Checkpoint Invariance | **PASS** | `15` datasets, `26` models, `13` atlases, `3237` checkpoints audited; `0` mismatches |
| `AG1` | Constant-Activity Bit-Identical Parity | **PASS** | `3` preset trajectories & `4` default request schemas match pre-change SHA-256 bit-for-bit |
| `AG2` | Piecewise `commute_120` Schedule (Dubai Jul) | **PASS** | Energy residual `0.0124%` (`< 0.1%`); indoor transit skin drop `1.9073 °C` |
| `AG3` | All-Season Two-Sided Comfort & Winter Overcooling | **PASS** | London overcooling `4436.57 °C·h` (`212 d`); Dubai net benefit `+2006.32 °C·h` |
| `AG4` | Heat-Load Reduction, Sweat Loss, & Constrained DE | **PASS** | Dubai 2h heat-load reduction `+53.68 W/m²`, sweat `1611.3 -> 1397.8 g`; DE verdict `infeasible` (peak dehydration `1.7004%`) |
| `AG5` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `196` OpenAPI schemas match root `api-contract.json` bit-for-bit |
