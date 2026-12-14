# Stage 25 Acceptance Report (ADR 0025)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Quantitative Metric |
|---|---|---|---|
| `AC0` | Stored Surrogate & Atlas SHA-256 Invariance | `PASS` | `59` rows audited, `0` mismatches |
| `AC1` | `gradient_boosting` vs `mlp_ensemble` + CSV Export | `PASS` | GBDT MAE `0.0306 C`, MLP Ensemble MAE `0.0314 C` (R2 `0.9885`, coverage `0.961`), `10` CSV rows |
| `AC2` | Lhasa 3650 m ISA Hypobaric Thermoregulation | `PASS` | `P = 64504.14 Pa`, `E_max` `350.4 -> 500.7 W/m^2`, energy residual `0.00111%` |
| `AC3` | Dataset Builder Cost API & Closed-Loop Preview | `PASS` | `24` chunks (`18576` sims), Lhasa mean skin cooling `+1.796 C` in `33.43 ms` |
