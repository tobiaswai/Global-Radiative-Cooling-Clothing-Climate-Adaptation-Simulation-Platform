# ADR 0024: Dynamic Thermal Comfort Trajectories, Literature Material Presets, Closed-Loop Workflows, and Near-Real-Time Weather Refresh

* **Status**: Accepted (Stage 24)
* **Date**: 2026-12-14
* **Context**: Stages 1–23 established the two-node human–clothing–environment transient solver (`MODEL_VERSION = "0.11.0"`, `MODEL_PARAMETER_SET_VERSION = "6.0.0"`), multi-source reanalysis weather (`open_meteo_era5`, `nasa_power`), global climate-adaptation mapping, inverse optimization, robustness analysis, ML surrogates, and multi-run transient simulation comparison. Auditing the platform against `sysetm_requirement.md` identified five remaining functional gaps:
  1. Time-varying thermal comfort (`SET*`, `TSENS`, `DISC`) and cumulative exceedance trajectories (`°C·h`) alongside skin and core temperatures (§4.2).
  2. Built-in peer-reviewed radiative-cooling and baseline clothing material presets with traceable literature citations (§3, §4.2, §5.2).
  3. Coordinated batch submission across multiple cities, seasons, or materials plus raw chart/table CSV and JSON exports on every analysis view (§4.2, §4.3).
  4. Seamless closed-loop transitions from ML parameter sweep, large-grid screening, inverse optimization, and robustness studies to 2-hour transient simulation and persistent Material Library entries (§4.5, §6).
  5. User-accessible on-demand weather cache refresh and an optional near-real-time (`0`-day latency) weather provider (§4.1).

## Decisions

### 1. Post-Processed Transient Thermal Comfort & Cumulative Exceedance (Model Hash Invariant)
* At each output step `t_k` of `two_node._integrate`, `app/services/thermal_comfort.py` computes five optional diagnostic fields on `TimeSeriesPoint`:
  * `set_temperature_c`: ASHRAE Standard 55 / Gagge et al. (1986) instantaneous Standard Effective Temperature (`SET*`), solving the standard-enclosure heat balance (`50 %` RH, calm air `0.10 m/s`, activity-adapted standard clothing insulation) at the solver's instantaneous skin temperature `T_sk(t_k)`, skin wettedness `w(t_k)`, and total skin heat loss `Q_sens(t_k) + E_sk(t_k)`.
  * `thermal_sensation` (`TSENS`) and `thermal_discomfort` (`DISC`): Gagge two-node physiological thermal sensation and discomfort indices (`[-5, +5]`) from dynamic mean body temperature and regulatory skin wettedness.
  * `cumulative_skin_excess_degree_hours` (`> 35.0 °C`) and `cumulative_core_excess_degree_hours` (`> 38.0 °C`): exact piecewise-linear running integrals matching `heat_stress.excess_degree_hours` at `t_final`.
* Because these quantities are pure post-processed diagnostics of the solved trajectory and add no entries to `MODEL_PARAMETERS`, `MODEL_VERSION` (`"0.11.0"`), `parameter_fingerprint`, `test_golden_dubai_2h.py`, and all stored surrogate/atlas hashes remain byte-identical.

### 2. Peer-Reviewed Literature Radiative-Cooling Preset Catalog
* `app/services/material_presets.py` defines eight physically validated baseline and radiative-cooling textile presets covering `ordinary`, `infrared_transparent`, `opaque_emitter`, and `hybrid` (selective MIR window and asymmetric two-zone) modes with `ParameterSource` references (ISO 9920, ASHRAE 55, Hsu et al. *Science* 2016, Mandal et al. *Science* 2018, Zeng et al. *Science* 2021, ADR 0007, ADR 0010).
* `GET /api/v1/materials/presets` exposes presets for instant form loading; `POST /api/v1/materials/seed-presets` idempotently seeds missing presets by `slug` into `materials` and `material_versions`.

### 3. Batch Transient Matrix Launcher & Universal Raw Data Exports
* `POST /api/v1/simulations/jobs/batch` validates and queues `2..6` `WeatherSimulationRequest` items atomically and returns their `SimulationJobResponse` rows plus `compare_ids` for direct overlay in `/simulations/compare`.
* `GET /api/v1/surrogate/screenings/{screening_id}/export` exports ranked/verified screening candidates as CSV or JSON, while `frontend/src/lib/client-export.ts` provides raw CSV and JSON downloads for `/simulations/new`, `/surrogate/sweep`, and `/weather/compare`.

### 4. Closed-Loop Handoff & Material Library Persistence
* `/simulations/weather` accepts `?surrogate_model=...`, `?screening=...`, and `?robustness=...` in addition to `?from=...` and `?optimization=...`, reconstructing the exact `WeatherSimulationRequest` from the stored model context or study specification.
* `<SaveCandidateButton>` persists any candidate parameter vector (automatically resolving virtual selective-window emissivities via Planck weighting) into `POST /api/v1/materials` with `source_type = "derived"` provenance.

### 5. Optional Near-Real-Time Weather Provider & On-Demand Refresh API
* `OpenMeteoForecastProvider` (`source_id = "open_meteo_forecast"`, `latency_days = 0`) fetches recent-past (up to 90 days back) and short-range forecast (up to 15 days ahead) hourly meteorology and radiation from `https://api.open-meteo.com/v1/forecast`, mapping `soil_temperature_0cm` to `soil_temperature_c` with an explicit substitution record and isolating cache keys via `"provider": "open_meteo_forecast"`.
* `DEFAULT_WEATHER_SOURCE` remains `"open_meteo_era5"` and continues to be omitted on serialization, preserving all existing hashes.
* `GET /api/v1/weather/refresh-config` and `POST /api/v1/weather/refresh` expose scheduled refresh configuration and execute immediate on-demand cache updates (`latest_complete_month` or `recent_7d`).
