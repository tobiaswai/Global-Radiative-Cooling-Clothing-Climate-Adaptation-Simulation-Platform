# ADR 0022: multi-source weather, custom sites, weather catalog and data-source robustness

## Context

Brief 4.1 names ERA5, NASA POWER and Open-Meteo as data sources, extensible cities and
scheduled or on-demand updates. Stages 1-21 used one source (ERA5 via Open-Meteo), a fixed
list of 20 cities and a passive cache. Brief section 6 states that conclusions depend on public
weather data, but that dependence was never measured. `environment-assumptions.md` lists
"measured downwelling longwave" as not represented, so the sky-temperature rules (ADR 0008)
had no external check.

## Decision

Data source
- `EnvironmentAssumptions.weather_source` in {`open_meteo_era5` (default), `nasa_power`}.
  It sits in the assumptions, so it reaches every request type, the surrogate context
  (ADR 0011), robustness overrides (ADR 0017) and warm-start or assisted compatibility (ADR 0015, 0021).
- The default value is omitted when the model is serialised. Context hashes, parameter
  fingerprints, checkpoint request hashes and the golden snapshot of ERA5 requests are
  therefore byte-identical to Stage 21. Acceptance Z0a recomputes every stored hash.
- `services/weather_sources/` defines the provider protocol (validate window, build cacheable
  parameters, download, parse, provenance). The Open-Meteo provider delegates to the Stage 21
  functions, so its request parameters, cache keys and payload hashes are unchanged.
  `weather_request_options(assumptions)` adds `source` only for a non-default source; default calls keep
  the Stage 21 signature.
- NASA POWER hourly point API (`time-standard=UTC`, community RE): T2M, RH2M, WS10M,
  ALLSKY_SFC_SW_DWN/DNI/DIFF, ALLSKY_SFC_LW_DWN and optionally CLOUD_AMT and TS.
  - Values are taken as the mean over the hour that starts at the key, then re-stamped at the
    period end. Like Open-Meteo, a point then means "mean over the preceding hour"
    (`PERIOD_STAMP_SHIFT`, verified by Z3).
  - Units come from the response header: W/m^2 and Wh/m^2 are used as given, MJ/hr is converted,
    and any other unit fails the request.
  - `fill_value` handling: a missing core variable drops the hour, so the shared gap check reports
    it; a missing optional variable becomes None and raises `WEATHER_MISSING_VARIABLE` if the
    assumptions need it.
  - Requests are limited to 2001-01-01 through today minus `NASA_POWER_LATENCY_DAYS` (default 7).
    429 and 5xx responses are retried with back-off.
- `WeatherPoint.longwave_down_w_m2` and `WeatherSourceMetadata.source_id / time_convention /
  substitutions` are recorded. The physics never reads the longwave value.

Sites
- `data/sites/custom_sites.json` is a file-backed registry. `get_city` checks built-in cities first,
  then custom sites; the call stays synchronous and needs no database session.
- Ids are immutable and must not collide with built-in ids. A site is never edited; archiving hides it
  from lists, and `get_city` still resolves it so stored jobs remain loadable.
- Writes take an O_EXCL lock file and replace the file atomically.
- Creation warns when the site shares a reanalysis cell with another site (within 0.05 deg) and
  when it lies above 2500 m (NASA POWER has no elevation downscaling).
- Atlases that default to "all cities" keep using the built-in list.

Catalog, prefetch, refresh
- Every cached payload gets a sidecar `<digest>.meta.json` (source, site, dates, variables,
  payload SHA-256, points, gaps). The sidecar is written by the process that holds the payload,
  so no migration or lock is needed. `scripts/backfill_weather_catalog.py` attributes older
  files where possible.
- `weather.prefetch` (Celery) warms the exact monthly cache keys used by batches, optimizations
  and datasets: same window, same optional variables for the chosen preset.
- `weather.refresh_recent` (beat, `WEATHER_REFRESH_*` settings, off by default) fetches the latest
  month whose window is older than the source latency.

Comparison and robustness
- `POST /weather/compare` (at most 62 days) reports, on common UTC hours:
  - bias, MAE, RMSE and Pearson r for T, RH, wind, GHI, DNI, DHI, cloud cover and soil temperature;
  - GHI cross-correlation at lags of -3..3 h;
  - for each source and each sky method, sigma T_sky^4 compared with POWER ALLSKY_SFC_LW_DWN.
- Robustness preset `nasa-power` overrides `weather_source` only.
- `compatibility_issues` names a source mismatch explicitly. An ERA5-trained surrogate is
  rejected for NASA POWER requests (422 `SURROGATE_CONTEXT_MISMATCH`), and vice versa.

## Consequences

- No physics change: `MODEL_VERSION 0.11.0`, parameter set `6.0.0` and the golden fixture are
  unchanged. No database migration.
- Results from NASA POWER are distinct contexts: separate cache entries, checkpoint hashes,
  surrogate datasets and models.
- `GET /weather/cities` returns built-in and active custom sites sorted by country and name.

## Limitations

- POWER has no 0-7 cm soil layer. TS (earth skin temperature) stands in for it under
  `ground_energy_balance`; it is warmer at midday, so ground temperatures and therefore MRT are
  biased high. This is recorded in `substitutions` and in `describe()`. Report `equal_to_air`
  alongside when comparing sources.
- MERRA-2 and CERES grids are coarser than ERA5 and are not downscaled for elevation. High
  sites such as Lhasa can differ by several K; Z4 records this without a gate.
- The re-stamp convention is an assumption until Z3 confirms it for the cities used.
- POWER downwelling longwave is itself a satellite and model product, not a ground measurement.
  Z5 is a consistency check of the sky rules, not a validation against observations.
- The site registry assumes API and workers share `data/`, as the weather cache already does.

## Measured findings (Stage 22 acceptance)

- Time alignment (`Z3`): across Guangzhou, Dubai, Lhasa and Singapore in 2023-01 and 2023-07
  (8 x 745 hours), the best GHI cross-correlation lag is `0 h` in all 8 cases (`r = 0.938-0.996`),
  confirming `PERIOD_STAMP_SHIFT = +1 h`.
- Cross-source differences (`Z4`): GHI agrees closely (`r >= 0.938`), lowland air temperature has
  RMSE `0.98-2.48 C`, and Lhasa (`3650 m`) exhibits a `-4.8` to `-5.7 C` cold bias in POWER due
  to the un-downscaled MERRA-2 plateau cell elevation.
- Sky longwave diagnostic (`Z5`): `brutsaert_cloud` lowers RMSE relative to clear-sky `swinbank`
  in Guangzhou and Singapore (`24.0-36.3` vs `33.9-50.6 W/m^2` on POWER inputs) while exhibiting
  a `+19` to `+36 W/m^2` warm-sky bias in deep tropical cloudiness because the linear cloud term
  treats clouds as emitting at near-surface `T_air`.
- End-to-end conclusion robustness (`Z6-Z8`): the POWER `TS` proxy lowers mean skin cooling by
  `0.15-0.35 C` under `ground_energy_balance`, yet 4-city rank order for excess degree-hours
  avoided is preserved (`Spearman = 1.000`, `Z7`) and the Guangzhou August inverse-design optimum
  (`rho = 0.980, eps = 0.500`) is unchanged (`0%` parameter spread, `0.0` cross-source regret, `Z8`).

