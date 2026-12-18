# Stage 36 Empirical Acceptance Report (`ADR 0036`)

- **Generated at:** `2026-12-18T01:49:06.533686+00:00`
- **Overall Verdict:** **`PASS`**
- **Physics Engine Version:** `0.11.0` (zero DDL migrations, zero baseline trajectory changes)

## Gate Summary

| Gate | Requirement Scope | Status | Key Empirical Evidence |
| --- | --- | --- | --- |
| `FG0` | Hash, Asset & Trajectory Invariance | `PASS` | `18` datasets, `33` models, `20` atlases, `3269` checkpoints — `0` mismatches |
| `FG1` | Multi-Window Diurnal Global Batches (`G4`) | `PASS` | Group `43a356a1-733c-4d28-bd1e-41b23aa10054` (`08:00, 12:00, 16:00, 20:00`) across 4 climate archetypes; midday skin cooling > `20:00` in all 4 cities |
| `FG2` | Respiratory Water Loss & 3rd ODE Clothing Mass (`G5`) | `PASS` | Resp loss `32.05 -> 74.78 g`; $C_{\text{cl}}=1800$ damps sun-entry spike by `5.86 °C`, residual `0.00636% < 0.1%` |
| `FG3` | Erythemal UV Exposure & UPF Diagnostics (`G6`) | `PASS` | Lhasa (`3650 m`) clear-sky 80° UVI `14.819` vs sea-level `11.803` (`1.2555x`); TiO2 metafabric `UPF 50.0 (excellent)` vs mesh `UPF 12.5 (low)` |
| `FG4` | Weather Short-Gap Fill, Parquet & `600`-Cell Grid (`G7`) | `PASS` | `1–3 h` gap filled + audited, `4 h` rejected; Parquet round-trip matches CSV (`27` rows); `4` catalog partitions (`35040` rows); `5.0°` global land grid `526` cells `<= 600` |
| `FG5` | OpenAPI Contract Snapshot Parity | `PASS` | `102` paths, `216` schemas match `api-contract.json` bit-for-bit |

## `FG1` — 4-Window Diurnal Skin Cooling Profile (Jul–Aug 2023, °C)

| City | `08:00` | `12:00` | `16:00` | `20:00` | Window Mean | Spread | Best Hour | Mean Noon UV (SED) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| `guangzhou` | 0.727 | 0.435 | 0.498 | -0.206 | 0.364 | 0.933 | `08:00` | 15.26 |
| `dubai` | 0.269 | 0.110 | 0.070 | -0.513 | -0.016 | 0.782 | `08:00` | 18.90 |
| `lhasa` | 1.897 | 1.583 | 1.339 | 0.896 | 1.429 | 1.000 | `08:00` | 16.54 |
| `singapore` | 0.578 | 0.622 | 0.658 | 0.090 | 0.487 | 0.568 | `16:00` | 12.69 |
