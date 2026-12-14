# ADR 0023: transient simulation comparison, ASTM G173-03 solar spectral weighting and closed-loop handoff

## Context

1. Brief sections 4.2 and 4.3 require multi-material and multi-city comparison of dynamic body/skin
   temperature trajectories, heat-stress exceedance indicators, and raw chart/table data exports.
   Stage 14 (ADR 0013) added side-by-side comparison for annual global batches, while transient
   `SimulationJob` runs could only be viewed one control-vs-RC pair at a time.
2. Material versions accept uploaded `solar_reflectance` and `solar_transmittance` spectra alongside
   `mir_emissivity` and `mir_transmittance`, yet Stage 10 only integrated infrared spectra against the
   305 K Planck curve. ADR 0006 and ADR 0007 explicitly deferred ASTM G173 solar spectral weighting.
3. Brief section 6 calls for a closed-loop workflow from spectral data or inverse-design optima to
   transient and global climate performance confirmation.

## Decision

Transient simulation comparison (`services/simulation_comparison.py`)
- `GET /api/v1/comparisons/simulations` compares 2-6 completed `SimulationJob` records against a chosen
  baseline job (`ids`, optional `baseline`, configurable `skin_threshold_c` default 35 C and
  `core_threshold_c` default 38 C).
- Scalar metrics combine paired cooling improvements (`average_skin_temperature_improvement_c`,
  `final_skin_temperature_improvement_c`, `final_core_temperature_improvement_c`), peak RC temperatures,
  and exact piecewise-linear excess degree-hours (`rc_skin_excess_degree_hours`,
  `skin_excess_degree_hours_avoided`, `rc_core_excess_degree_hours`, `core_excess_degree_hours_avoided`).
- Trajectories are aligned onto the sorted union of output minute knots across the compared jobs.
  Jobs with coarser output intervals are linearly interpolated within their simulated duration `[0, T]`
  and reported as `None` past `T`, with an explicit warning.
- `request_differences` flattens stored requests (`load_stored_request`) and reports every differing input.
  Warnings flag differing model versions, weather sources, output grids, durations, or control garments.
- `GET /api/v1/comparisons/simulations/export` exports raw aligned chart series (`kind=timeseries`),
  the metric/delta summary table (`kind=summary`), or the full JSON comparison payload (`kind=json`).
- `SimulationJobResponse` exposes `start_time_local`, `duration_minutes`, `control_material_name`,
  `rc_material_name`, and `weather_source` hydrated from `request_json` without a schema migration.

ASTM G173-03 solar spectral weighting (`services/solar_spectrum.py`)
- Tabulated ASTM G173-03 AM1.5 Global Tilt spectral irradiance (`0.28-2.50 um`, including UV, visible,
  NIR, and atmospheric H2O/O2 absorption bands) weights uploaded `solar_reflectance` and
  `solar_transmittance` spectra via union-grid trapezoidal integration.
- `GET /api/v1/materials/versions/{version_id}/spectra/{spectrum_type}/solar-summary` reports full-solar
  (`0.28-2.50 um`), UV (`0.28-0.40 um`), visible (`0.40-0.70 um`), and NIR (`0.70-2.50 um`) weighted
  averages and AM1.5G energy coverage shares. Existing `band-summary` stays IR-only for compatibility.
- `GET /api/v1/materials/versions/{version_id}/spectral-derivation` combines all uploaded solar and MIR
  spectra on a version, enforces coverage gates (`>= 0.90` solar AM1.5G energy coverage; `>= 0.95`
  8-13 um blackbody window coverage) and optical conservation (`rho + tau <= 1`, `eps + tau <= 1`),
  and returns derived physical parameters plus per-parameter `derived` provenance entries.

Closed-loop frontend handoff
- `/simulations/[jobId]` displays transient excess degree-hours and offers `Duplicate & edit`
  (`/simulations/weather?from=<jobId>`).
- `/optimizations/[optimizationId]` offers `Simulate best candidate`
  (`/simulations/weather?optimization=<optimizationId>`), converting virtual selective variables
  (`infrared_emissivity_outside_window`) into broadband `infrared_emissivity`.

## Consequences

- Physics unchanged: `MODEL_VERSION 0.11.0`, `MODEL_PARAMETER_SET_VERSION 6.0.0`, parameter fingerprint,
  surrogate context hashes, and the golden fixture are unchanged. No database migration.
- Solar spectral weighting prepares validated broadband `solar_reflectance` and `solar_transmittance`
  inputs for immutable material versions; the runtime heat-transfer solver continues to consume those
  scalar broadband properties.

## Limitations

- AM1.5 Global Tilt is a fixed standard terrestrial reference spectrum; site-specific air mass,
  high-altitude UV enhancement (e.g. Lhasa), and cloud-modified solar spectra are not dynamically
  re-weighted at each simulation hour.
- Comparing cooling improvements (`control - rc`) across jobs that used different control garments
  mixes candidate and baseline changes; the comparison service emits a warning when control garments differ.
