# Stage 28 Acceptance Report (ADR 0028)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Empirical Evidence |
| --- | --- | --- | --- |
| `AF0` | PostgreSQL Hash & Fingerprint Invariance | `PASS` | `65` rows audited (`24` datasets, `27` models, `14` atlases), `0` mismatches |
| `AF1` | 16-City x 3-Year x 8-Variable MLP Surrogate & Climate Atlas | `PASS` | Model `a05ea9e7-6955-466f-b3b7-00e9e5ec1044` (`17856` rows): LOCO MAE `0.0369 C`, LOSO `0.0419 C`, LOYO `0.0402 C` (`<= 0.05 C`); Atlas `86d07bcd-62f7-4623-8998-fc1b25893b17` serves all 8 literature presets across 16 cities in `576.36 ms` |
| `AF2` | Weather Cache Superset Slicing, Cross-Year DJF & 366-Day Compare | `PASS` | 0 HTTP calls on sub-window slice, stale sub-window evicted on `force_refresh`, DJF `[(2023, 12), (2024, 1), (2024, 2)]`, `MAX_COMPARISON_DAYS = 366` |
| `AF3` | Multi-City Worst-Case `SET*` Optimization & Opt-In Physics | `PASS` | Worst-case `mean_set_cooling_c = -0.6871 C` across Guangzhou/Dubai/Lhasa; Dubai solstice noon `alt = 88.25 deg` (`f_p = 0.0883`); Lhasa UV-weighted `rho = 0.8163` vs sea-level `0.8261` |
| `AF4` | 1-Step Spectral `v1` Creation & 16-Run Comparison | `PASS` | `v1` persisted with `2` spectra in 1 step, `v2` copied `2` spectra, `16` simulations aligned with `DISC` & control core channels |
