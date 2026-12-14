# Stage 26 Acceptance Report (ADR 0026)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Quantitative Metric |
|---|---|---|---|
| `AD0` | Stored Surrogate & Atlas SHA-256 Invariance | `PASS` | `59` rows audited, `0` mismatches |
| `AD1` | Multi-Band Preset Optical Fidelity (NanoPE & Selective MIR) | `PASS` | NanoPE `tau_IR = 0.80` cooling gain `+1.017 C` vs truncated opaque; Selective delta `0.063 C` |
| `AD2` | Enforced 42-Point Surrogate Sweep Physics Fallback | `PASS` | `42/42` points physics-evaluated (`limit = 64`) in `829.57 ms` |
| `AD3` | Reanalysis Downwelling Longwave Sky Model (`reanalysis_longwave`) | `PASS` | `T_sky` Brutsaert `34.58 C` vs CERES `20.22 C`, residual `0.01149%` |
| `AD4` | Hourly Weather CSV Export, Simulation `weather_csv` & Schedule Config | `PASS` | `5` hourly CSV rows, `5` job weather rows, Beat interval `43200 s` |
