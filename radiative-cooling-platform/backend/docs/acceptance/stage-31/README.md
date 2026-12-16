# Stage 31 Acceptance Report (`ADR 0031`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **Persisted Default Dataset**: `S31-D8-16city-3yr-simplex-optics` (`d141df80-3b83-42f5-bc7c-ac23f336af02`, `36,864` rows, `64/64` valid `sobol_simplex` 8D garments/day)
* **Persisted Default Model**: `S31-M9-16city-3yr-simplex-MLP-ensemble` (`b5b562b2-fc73-4ca9-9deb-083eb3481c03`, `accepted = True`, `uses = ['prediction', 'ranking', 'aggregate']`)
* **Persisted Default Climate Atlas**: `S31-A4-16city-simplex-optics-atlas` (`30caae49-e87b-416b-b3fa-22218c1d2fad`, 16 global climate cities)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `AF0` | PostgreSQL Hash & Fingerprint Invariance | **PASS** | `15` datasets, `26` models, `13` atlases audited; `0` mismatches |
| `AF1` | Live `S31-D8` / `S31-M9` / `S31-A4` Rollout & NanoPE Accuracy | **PASS** | LOCO skin MAE `0.0358 °C`, LOSO `0.0407 °C`, LOYO `0.0412 °C` (`<= 0.05 °C`), LOCO `SET*` MAE `0.0819 °C`; all 8 presets × 16 cities trusted in `297.5 ms`; Dubai NanoPE `SET*` error `3.8261 °C` (`S28-M8`) -> `0.8015 °C` (`S31-M9`) |
| `AF2` | 8D Optical-Simplex Warm-Start & Multi-City `worst_case` Parity | **PASS** | `compatibility_issues = []`; `256/256` (`100%`) valid 8D warm-start candidates across Dubai + Guangzhou `worst_case` |
| `AF3` | Model Detail API, `report.md`, & CSV Domain Metadata | **PASS** | `sampling_strategy = "sobol_simplex"` and `material_domain_threshold = 1.954` verified in JSON, Markdown, and CSV |
| `AF4` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `192` OpenAPI schemas match root `api-contract.json` bit-for-bit |
