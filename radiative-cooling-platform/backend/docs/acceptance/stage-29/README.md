# Stage 29 Acceptance Report (`ADR 0029`)

- **Overall Verdict**: **PASS**
- **Physics Model Version**: `0.11.0`

## Gate Summary

| Gate | Scope | Verdict | Key Empirical Metric |
| :--- | :--- | :---: | :--- |
| `AF0` | PostgreSQL Stored Dataset/Model/Atlas Hash Invariance | PASS | `51` rows audited, `0` mismatches |
| `AF1` | 16-City `S28-A3` Atlas `SET*` Cooling & CSV/JSON Export across 8 Presets | PASS | `344.66 ms`, all 8 presets return trusted `SET*` |
| `AF2` | Cross-Year Southern Hemisphere DJF (`Sydney` Dec 2022–Feb 2023) Atlas vs Batch Parity | PASS | Skin `|Δ| = 0.01606 °C`, `SET*` `|Δ| = 0.02859 °C` |
| `AF3` | `21×21` (`441`-pt) 2D Contour Sweep + `peak_set_temperature_c` Max & Equal-City Weighting | PASS | `285.81 ms` solver (`403` valid, `38` masked) |
| `AF4` | Fixed-Scene `solar_altitude_deg` (`85°`) + `account_for_clothing_pumping` (`ISO 9920`) | PASS | Baseline `1.7884 °C` vs Dynamic `0.4000 °C` |
