# Stage 27 Acceptance Report (ADR 0027)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Quantitative Metric |
|---|---|---|---|
| `AE0` | Stored Surrogate & Atlas SHA-256 Invariance | `PASS` | `61` rows audited (`26` models), `0` mismatches |
| `AE1` | Persisted `accepted=True` Multi-City `mlp_ensemble` & L1 GBDT | `PASS` | MLP Ensemble `uses=['prediction', 'ranking', 'aggregate']`, LOCO skin MAE `0.0329 C`, LOSO `0.0363 C` (`<= 0.05 C`) |
| `AE2` | Millisecond 42-Point Trusted Sweep & Temporal Fallback | `PASS` | 42-pt sweep `11.21 ms` vs `3546.28 ms` physics (`316.3x`; `0` fallbacks in-domain, `42/42` on unvalidated year) |
| `AE3` | Hypobaric Surrogate Pressure Feature & Robustness Presets | `PASS` | Lhasa `64504.14 Pa` vs Dubai `101132.94 Pa`, `12` presets |
| `AE4` | `force_refresh` Cache Overwrite, Dynamic Beat & 1-Year Weather CSV | `PASS` | Cache `v1 -> v2`, Beat due `[True, False, True]`, `8760` hourly CSV rows |

## Formal Validation Reports

- [validation-report-S27-MLP-ensemble.md](./validation-report-S27-MLP-ensemble.md)
- [validation-report-S27-GBDT-L1.md](./validation-report-S27-GBDT-L1.md)
