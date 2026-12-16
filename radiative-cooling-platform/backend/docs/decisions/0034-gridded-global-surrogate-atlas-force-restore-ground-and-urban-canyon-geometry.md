# ADR 0034: Gridded Global/Regional Land Surrogate Climate Atlases, Deardorff Force-Restore Ground Thermal Inertia, and Oke Urban Street-Canyon Geometry

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 34

## Context

Following Stage 32 (`ADR 0032`, P1 closure) and Stage 33 (`ADR 0033`, P2-a closure), two final secondary (P2-b) requirement gaps from `sysetm_requirement.md` remained:

1. **Spatial Resolution Beyond Discrete Cities (`sysetm_requirement.md` §4.4, §5.2)**:
   - Surrogate Climate Atlases (`Stage 18`, `ADR 0018`) previously operated only on discrete preconfigured cities (`20` built-in cities plus manually registered custom sites). Generating continuous regional or global spatial maps required automatic land/ocean grid-cell generation, digital elevation model (DEM) lookup for altitude-dependent physics/features, and contiguous meteorological prefetching without schema migrations or ocean-cell waste.
2. **Ground Thermal Inertia & Urban Street-Canyon Microclimate Refinements (`sysetm_requirement.md` §3.1, §4.2)**:
   - `Stage 11` (`ADR 0008`) solved ground surface temperature $T_g$ via an instantaneous steady-state algebraic balance ($0 = R_n(T_g) - H(T_g) - K_{\text{soil}}(T_g - T_{\text{soil}})$), which peaks in phase with solar noon and drops immediately at sunset without afternoon pavement heat storage.
   - Open-ground `sky_view_factor` treated sky longwave obstruction, direct-beam solar shading, and wall-vs-floor surroundings radiation as uncoupled manual scalars rather than deriving them self-consistently from 2-D urban street-canyon aspect ratio $H/W$.

## Decisions

1. **Zero-DDL Gridded Land Surrogate Climate Atlases (`AtlasGridSpec` & Virtual `grid_*` Sites)**:
   - Added deterministic virtual site identifiers `grid_{ns}{lat}__{ew}{lon}_z{elev}` (`app/core/grid_sites.py`, regex `^grid_([ns])(\d{3})p(\d{2})_([ew])(\d{3})p(\d{2})_z(\d{1,4})$`) resolved dynamically by `get_city` (`app/core/cities.py`) without altering `CITIES` (`20` cities) or `list_cities()`. Virtual grid sites use whole-hour solar-longitude IANA timezones (`Etc/GMT` / `Etc/GMT{-offset:+d}` where `offset = round(lon / 15)`, verified against Open-Meteo Archive).
   - Added `AtlasGridSpec` (`min_latitude`, `max_latitude` in `[-60, 70]`, `min_longitude`, `max_longitude` in `[-180, 180]`, `resolution_deg` in `(2.5, 5.0, 10.0)`) and optional `grid: AtlasGridSpec | None = None` on `AtlasCreate` (omitted when `None` via `@model_serializer(mode="wrap")`) and `AtlasQueryResponse`.
   - `app/services/surrogate/grid.py` generates cell centers, filters ocean points offline via `global-land-mask` (`globe.is_land`, enforcing `1 <= len(points) <= MAX_GRID_POINTS = 400`), resolves DEM elevations in batches of `<= 100` coordinates from `https://api.open-meteo.com/v1/elevation` with retry and atomic local JSON caching (`data/cache/elevation/`), and populates `AtlasCreate.city_ids` with the resolved `grid_*` IDs.
   - `build_atlas_context` (`app/services/surrogate/atlas.py`) prefetches each `grid_*` cell's full contiguous seasonal date span once before monthly slicing so `weather_catalog` serves individual months from the local superset cache (`12×` fewer HTTP calls on annual grids). `POST /api/v1/surrogate/atlases/{id}/verify` rejects verification batches exceeding `GlobalBatchCreate`'s `100`-city ceiling unless an explicit `city_ids` subset is supplied.
   - Frontend `AtlasMap` (`frontend/src/components/atlas/atlas-map.tsx`) renders `grid_*` predictions as `resolution_deg × resolution_deg` GeoJSON polygon `fill` + `line` layers alongside discrete city circle markers.

2. **Deardorff (1978) Diurnal Force-Restore Ground Thermal Inertia (`ground_model = "force_restore"`)**:
   - Added `ground_model: Literal["steady", "force_restore"] = "steady"` on `EnvironmentAssumptions` (omitted from serialized JSON when `"steady"`).
   - When `ground_model == "force_restore"` and `mean_radiant_temperature_method == "ground_energy_balance"`, `padding_hours_for` requests a `24`-hour pre-exposure spin-up window (`1` hour otherwise), and `WeatherInterpolator.__post_init__` pre-integrates $T_g(t)$ on a `300 s` sub-hourly grid via Heun's RK2 scheme (`integrate_force_restore_ground_series` in `app/services/ground_surface.py`):
     $$C_{\text{slab}}\frac{dT_g}{dt} = (1 - \alpha_g)\text{GHI} + \varepsilon_g \sigma (T_{\text{sky}}^4 - T_g^4) - h_g(T_g - T_a) - K_{\text{soil}}(T_g - T_{\text{soil}}), \qquad C_{\text{slab}} = \frac{P_g}{\sqrt{2\omega_1}}$$
     with $\omega_1 = 2\pi / 86400\,\text{s}^{-1}$ and $P_g = 1500\,\text{J m}^{-2}\,\text{K}^{-1}\,\text{s}^{-1/2}$ (kept outside `model_parameters.py` so `MODEL_VERSION = "0.11.0"` and `parameter_fingerprint` remain invariant). Sharing the exact subsurface conductance term $K_{\text{soil}}(T_g - T_{\text{soil}})$ to the ERA5 `0–7 cm` topsoil layer guarantees zero steady-state bias relative to `ground_model="steady"` while damping midday peak amplitude and retaining stored heat into late afternoon/evening.

3. **Oke (1987) / Masson (2000) 2-D Urban Street-Canyon Geometry (`urban_canyon_aspect_ratio`)**:
   - Added `urban_canyon_aspect_ratio: float | None = Field(default=None, ge=0.2, le=3.0)` ($r = H/W$) on `EnvironmentAssumptions` (omitted when `None`) and added `"force-restore-ground"`, `"urban-canyon-hw1"`, and `"urban-canyon-hw2"` to `VARIANT_PRESETS` (`17` built-in robustness presets).
   - When $r = H/W$ is set, `derive_environment` (`app/services/environment_model.py`) applies three coupled physical transformations:
     1. **Sky View Factor Obstruction (Oke 1987)**: $\psi_{\text{canyon}}(r) = \sqrt{1 + r^2} - r$, scaling effective sky view factor to $\text{SVF}_{\text{eff}} = \text{SVF}_0 \cdot \psi_{\text{canyon}}(r)$.
     2. **Azimuthally Averaged Direct-Beam Wall Shading (Masson 2000 TEB)**: $f_{\text{shade}}(\beta, r) = \min\!\bigl(1, \frac{2}{\pi}\frac{r}{\max(10^{-3}, \tan\beta)}\bigr)$ using instantaneous site solar elevation $\beta$, attenuating `direct_normal_irradiance_w_m2` (or decomposing `GHI` via solar zenith when `DNI`/`DHI` are absent) while scaling diffuse sky irradiance by $\psi_{\text{canyon}}(r)$.
     3. **Fourth-Power Floor/Wall Longwave Surroundings Mixing**: Non-sky radiative view combines canyon floor temperature $T_{\text{floor}}$ (weight $\psi_{\text{canyon}}(r)$) and sunlit/shaded canyon wall temperature $T_{\text{wall}} \approx T_a + 0.25(T_{\text{floor}} - T_a)$ (weight $1 - \psi_{\text{canyon}}(r)$) via $T_{\text{surround}} = \bigl[\psi_{\text{canyon}} T_{\text{floor}}^4 + (1 - \psi_{\text{canyon}}) T_{\text{wall}}^4\bigr]^{1/4}$.

## Limitations

- `AtlasGridSpec` caps resolved land cells at `MAX_GRID_POINTS = 400` (`10°` global land grid = `127` cells; `5°` and `2.5°` grids target continental/regional bounding boxes) to bound Open-Meteo archive request volume within public-API rate limits.
- The 2-D street-canyon parameterization averages across all street azimuths (`Masson 2000`) and treats wall temperature via a diagnostic floor–air blend rather than solving separate multi-layer building wall conduction equations.
