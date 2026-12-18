# Stage 35 Acceptance Report (`ADR 0035`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **New Global & Context Surrogate Assets Persisted**:
  * Dataset `S35-D9-44site-3yr-global` (`d4ecef21-1e68-4a44-bd48-72153be14612`, `101376` rows across `44` sites)
  * Global Model `0ef282e6-9593-435a-973a-b5b5fe541a05` (`10` targets, accepted uses `['prediction', 'ranking', 'aggregate']`)
  * Global `10.0°` Land-Grid Atlas `S35-A7-global-10deg-M11` (`8fe0c8da-5bdf-4b46-992c-47561d5fe363`, `120/127` trusted cells vs `70/127` on `S33-M10`)
  * Context Models `S35-M12-commute-0800` (`95bd63b2-4c2c-4497-a5f0-ba5f8a8def25`, uses `['prediction', 'ranking', 'aggregate']`) & `S35-M13-canyon-hw1` (`aa06f20a-6c98-4640-8d9e-1f2200c9c65b`, uses `['prediction', 'ranking', 'aggregate']`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `EG0` | PostgreSQL Hash & Asset Invariance | **PASS** | `18` datasets, `3237` checkpoints, `20` atlases, `4` default schemas, `3` trajectories, S31/S33/S34 checksums: `0` mismatches |
| `EG1` | 44-Site Multi-Target Global Surrogate (`M11`) | **PASS** | `10` targets accepted for `['prediction', 'ranking', 'aggregate']`; LOCO (`11` grouped folds) skin MAE `0.0263 °C`, heat-load MAE `0.3098 W/m²` |
| `EG2` | Global `10°` Land Atlas & Stage-32 Layers | **PASS** | Trusted land-cell coverage `55.12% -> 94.49%` (`+39.37%` over `S33-M10`); Stage-32 heat-load, net comfort & overcooling layers active (`2340.9 ms`) |
| `EG3` | Stratified 20-Cell Hold-Out Physics Verification | **PASS** | Trusted hold-out cells `19/20` across `4` textile archetypes (`56` skin / `76` heat-load evaluations): pooled skin MAE `0.036722 °C` (`<= 0.075`; Zeng 2021 `0.000336 °C`, NanoPE `0.032771 °C`, White Cotton `0.035821 °C`, Selective MIR 0.4% corner `0.077961 °C`), rate MAE `1.1467 pp` (`<= 10.0`), heat-load MAE `0.6615 W/m²` (`<= 3.0`) |
| `EG4` | Context Models, Compatibility & Scenario Override | **PASS** | `M12` (`['prediction', 'ranking', 'aggregate']`) & `M13` (`['prediction', 'ranking', 'aggregate']`) accepted; default resolver picks canonical `M11`; `/compatible` isolates `M12` for 08:00 commute; override max diff `0.00e+00` |
| `EG5` | Multi-Variant Surrogate Warm-Start | **PASS** | Strategy `surrogate` across Guangzhou Aug `open` (`M11`) + `canyon-hw1` (`M13`); worst-case comfort benefit `12.182324 °C·h` |
| `EG6` | OpenAPI Contract Parity (`api-contract.json`) | **PASS** | `207` OpenAPI schemas match root `api-contract.json` bit-for-bit |
