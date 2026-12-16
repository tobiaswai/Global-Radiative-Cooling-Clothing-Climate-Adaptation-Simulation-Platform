# ADR 0031: Live Persisted `sobol_simplex` 16-City Surrogate & Climate Atlas Rollout, Optical-Simplex Warm-Start / `worst_case` Parity, and Model Domain Reporting

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 31

## Context

After Stage 30 (`ADR 0030`) introduced optical-simplex reparameterized Sobol sampling (`sobol_simplex`) and joint material-space kNN domain gating (`material_domain`), four operational and micro-polish items remained:

1. **Live Persisted PostgreSQL Assets**: The top-of-list completed dataset/model/atlas in PostgreSQL (`S28-D7` -> `S28-M8` -> `S28-A3`) had been generated prior to Stage 30 with hypercube rejection (`31/128` valid garments/day = `17,856` rows, `0` NanoPE $\tau_{\text{IR}} \ge 0.70$ samples, and no `material_domain` in the bundle).
2. **Warm-Start Optical Simplex & Multi-City `worst_case` Parity**: `warm_start.py::build_warm_start` still drew candidates in the uncoupled hypercube (rejecting ~75% of 8D draws) and pooled `weight_days` across cities without equal-city-weight `"mean"` or `"worst_case"` aggregation; `compatibility_issues` and `/optimizations/new` also blocked `city_aggregation == "worst_case"` from surrogate warm-start and trust-region surrogate-assisted search.
3. **Model Domain & Sampling Reporting**: `SurrogateModelDetail`, `report.md` (`report.py`), `export_model_validation_csv` (`model_export.py`), and `/surrogate/models/[modelId]` did not display the dataset's `sampling_strategy` or the calibrated `material_domain_threshold` (`Material simplex radius`).
4. **Home `/` Workbench Atlas Card Polish**: The Home `/` Climate Atlas card suppressed `atlasMaterial.message` when `atlasMaterial.valid === true` (hiding sparse-simplex `physics_required` advisories) and omitted `Annual SET* Cooling` from the top-10 city preview table.

## Decisions

1. **Live Non-Destructive Rollout of `S31-D8`, `S31-M9`, and `S31-A4`**:
   - Generated and persisted `S31-D8-16city-3yr-simplex-optics` across all 16 climate cities (incl. Lhasa `3650 m` hypobarics) × 3 years (`2019, 2021, 2023`) × 12 months × 8 optical/thermal/evaporative variables using `sampling_strategy = "sobol_simplex"` and `material_count = 64` (`64/64` valid garments/day, `0` rejected, `36,864` physics-labeled rows).
   - Trained and persisted `S31-M9-16city-3yr-simplex-surrogate` (`accepted = True`, `accepted_uses = ['prediction', 'ranking', 'aggregate']` across `leave_one_city`, `leave_one_season`, and `leave_one_year` under `mean_skin_cooling_c` MAE `<= 0.05 °C`, modelling `SET*` and carrying `bundle["material_domain"]`), plus 16-city 2023 Climate Atlas `S31-A4-16city-simplex-optics-atlas`. Historical `S28-*` rows remain untouched.
2. **Optical-Simplex Warm-Start & Multi-City `worst_case` Enablement**:
   - Extracted `scale_optical_simplex_unit` in `sampling.py` and wired it into `warm_start.py::build_warm_start` whenever transmittance variables are optimized (`100%` valid 8D warm-start candidates).
   - Added per-city `Accumulator` + `aggregate_city_triples(..., mode=request.city_aggregation)` to `build_warm_start` and removed the `worst_case` block from `compatibility_issues` and `/optimizations/new`.
3. **Model Domain Reporting & Home Workbench Polish**:
   - Exposed `sampling_strategy` on `SurrogateModelDetail`, rendered `Dataset sampling` and `Material simplex radius` on `/surrogate/models/[modelId]`, `report.md`, and `domain_metadata` CSV rows, and added sparse-simplex advisories plus `Annual SET* Cooling` to the Home `/` Climate Atlas preview card.

## Consequences

* **Positive**: Every live default surrogate endpoint (`/`, `/surrogate/sweep`, `/surrogate/screenings`, `/surrogate/atlases`) now runs on a `36,864`-row `sobol_simplex` model covering all 8 literature archetypes (including IR-transparent NanoPE $\tau_{\text{IR}} = 0.80$) with joint weather + material-simplex domain protection and zero DDL migrations.
