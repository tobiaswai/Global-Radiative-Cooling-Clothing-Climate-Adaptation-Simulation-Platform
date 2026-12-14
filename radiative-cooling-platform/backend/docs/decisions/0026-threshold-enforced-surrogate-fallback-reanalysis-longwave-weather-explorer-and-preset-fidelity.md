# ADR 0026: Threshold-Enforced Surrogate Sweep Fallback, Reanalysis Downwelling Longwave Sky Physics, Weather Pipeline Explorer, and Multi-Band Preset Fidelity

- **Status**: Accepted
- **Date**: 2026-12-14
- **Stage**: 26

## Context

A post-Stage-25 audit of the codebase against `sysetm_requirement.md` (§§1–6) identified five subtle functional and physical gaps:

1. **Mandatory Physics Fallback in Interactive Surrogate Sweeps (§4.5)**: While `predict_from_weather` supported `physics_fallback=True`, `/surrogate/sweep` explicitly passed `physics_fallback: false` across `42` points (`1` current design + `41` sweep points), and `PHYSICS_LIMIT_PER_REQUEST` was capped at `25`. Whenever a model failed per-day `prediction` acceptance (`accepted = False`) or a weather window / material point fell outside the training domain, the UI plotted untrusted `source = "none"` surrogate estimates rather than enforcing physics evaluation.
2. **Literature Preset Optical Fidelity on Home `/` & Closed-Loop URL Handoff (§2, §3, §4.2, §6)**: Selecting literature presets on `/` reset `solar_transmittance`, `infrared_transmittance`, and `infrared_emissivity_window` to `0`/`null`, stripping the defining infrared transparency of NanoPE (`tau_IR = 0.80`) and selective `8-13 um` window emission (`eps_W = 0.94`), omitting Planck `eps_N` conversion during inline Atlas queries, and dropping multi-band / two-zone parameters across query-string handoffs.
3. **Hourly Weather Explorer, Runtime Scheduled Refresh Control, & Weather Chart CSV Export (§4.1, §4.3)**: `/weather` lacked an interactive hourly time-series viewer/exporter and required editing `.env` to modify Celery Beat scheduled refresh settings; `/simulations/[jobId]` rendered `<WeatherChart>` without a dedicated CSV export of the hourly boundary series, and `/` lacked CSV/JSON export for the 4-Climate Physics Preview table.
4. **Reanalysis Downwelling Longwave Sky Boundary Option & High-Altitude Pressure Assist (§1, §4.1, §4.2)**: NASA POWER hourly `ALLSKY_SFC_LW_DWN` was stored on `WeatherPoint.longwave_down_w_m2` (ADR 0022) but could not be selected as a physical sky boundary condition in `EnvironmentAssumptions.sky_temperature_method`. On `/simulations/weather`, selecting high-elevation sites (`>= 1000 m`, e.g., Lhasa `3650 m`) did not prompt researchers when `account_for_elevation_pressure` was unchecked.
5. **Documentation Alignment**: `README.md` contained outdated descriptions of weather cache storage, clothing pumping, and the optimization algorithm, plus a reference to the removed `scripts/check-non-english-text.py` script.

## Decision

1. **Enforced Surrogate Sweep Physics Fallback (`PHYSICS_LIMIT_PER_REQUEST = 64`)**:
   - Raise `PHYSICS_LIMIT_PER_REQUEST` from `25` to `64` in `app/services/surrogate/inference.py` so a complete `42`-point interactive sweep fits inside a single fallback budget.
   - Update `/surrogate/sweep` to send `physics_fallback: true` and plot authoritative `Physics (fallback enforced)` values whenever `source === "physics"`, keeping `Surrogate` traces strictly for trusted in-domain predictions (`accepted && !stale && within_domain`).

2. **Multi-Band & Two-Zone Preset Fidelity on `/` and Canonical Handoffs**:
   - Preserve `solar_transmittance`, `infrared_transmittance`, `infrared_emissivity_window`, and `infrared_emissivity_ground_facing` when loading literature presets on `/`, clamp broadband reflectance/emissivity sliders to respect `rho + tau <= 1`, `eps + tau <= 1`, and Planck window conservation, compute `infrared_emissivity_outside_window` via `outsideWindowEmissivity` in `buildAtlasParameters`, and forward `tau_sol`, `tau_ir`, `eps_w`, and `eps_g` through `buildCustomMaterialQuery` / `applyMaterialOverridesFromParams`.
   - Add client-side UTF-8 BOM CSV and JSON exports for the 4-Climate Physics Preview on `/`.

3. **Optional Reanalysis Downwelling Longwave Sky Model (`reanalysis_longwave`) & Plateau Assist**:
   - Extend `SkyTemperatureMethod` with `"reanalysis_longwave"`, deriving effective sky temperature $T_{\text{sky}} = (L_{\downarrow} / \sigma)^{1/4} - 273.15$ from `WeatherPoint.longwave_down_w_m2` using `stefan_boltzmann_constant` from `MODEL_PARAMETERS` (zero new model parameters). Sources lacking downwelling longwave raise `WeatherMissingVariableError` (`longwave_down_w_m2`); selecting `reanalysis_longwave` in `EnvironmentAssumptionsFields` auto-selects `nasa_power`.
   - Display a 1-click ISA barometric pressure enable banner on `/simulations/weather` whenever the selected city elevation is `>= 1000 m` and `account_for_elevation_pressure` is `False`.

4. **Hourly Weather Pipeline Explorer, Runtime Schedule Persistence, & `weather_csv` Job Export**:
   - Add `GET /api/v1/weather/history/export?format=csv|json` and `<WeatherHistoryPanel>` on `/weather` for inspecting and downloading cleaned hourly meteorological series.
   - Add `PUT /api/v1/weather/refresh-config` backed by an atomic JSON override file (`data/sites/weather_refresh_config.json`) consumed dynamically by `build_refresh_config` and Celery Beat `weather.refresh_recent`, falling back to `settings.WEATHER_REFRESH_*` when absent.
   - Extend `GET /api/v1/simulations/jobs/{job_id}/export` with `format=weather_csv` (`export_weather_result_csv`) and expose `"Export Weather CSV"` on `/simulations/[jobId]` while keeping `export_result_csv` (`format=csv`) column-identical for backward compatibility.

## Consequences

- **Hash & Golden Invariance**: `MODEL_VERSION = "0.11.0"`, `MODEL_PARAMETER_SET_VERSION = "6.0.0"`, `EnvironmentAssumptions()` default dump (`sky_temperature_method = "brutsaert_cloud"`), `test_golden_dubai_2h.py`, and all 59 stored Surrogate/Atlas SHA-256 hashes remain byte-identical.
