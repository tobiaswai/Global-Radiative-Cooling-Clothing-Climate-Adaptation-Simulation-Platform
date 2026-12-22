# Docs – Other (decisions + root docs)

來源：`backend/docs/`

## Directory Structure
```text
backend/docs/decisions/0001-body-surface-area.md
backend/docs/decisions/0002-gagge-controllers.md
backend/docs/decisions/0003-clothing-surface-balance.md
backend/docs/decisions/0004-material-library-provenance.md
backend/docs/decisions/0005-solar-on-clothing-surface.md
backend/docs/decisions/0006-shortwave-geometry-and-posture.md
backend/docs/decisions/0007-two-band-longwave-and-requirement-search.md
backend/docs/decisions/0008-physical-radiant-environment.md
backend/docs/decisions/0009-physical-environment-default.md
backend/docs/decisions/0010-two-zone-garment-longwave.md
backend/docs/decisions/0011-physics-trained-surrogate.md
backend/docs/decisions/0012-walking-relative-air-speed.md
backend/docs/decisions/0013-heat-stress-outcomes-and-comparison.md
backend/docs/decisions/0014-anchored-residual-surrogate.md
backend/docs/decisions/0015-surrogate-screening-and-warm-start.md
backend/docs/decisions/0016-domain-aware-use-specific-acceptance.md
backend/docs/decisions/0017-assumption-robustness-studies.md
backend/docs/decisions/0018-surrogate-climate-atlas.md
backend/docs/decisions/0019-multi-year-surrogate-and-temporal-validity.md
backend/docs/decisions/0020-regime-aware-surrogate-and-aggregate-acceptance.md
backend/docs/decisions/0021-surrogate-assisted-search.md
backend/docs/decisions/0022-multi-source-weather.md
backend/docs/decisions/0023-transient-simulation-comparison-and-solar-spectral-weighting.md
backend/docs/decisions/0024-dynamic-thermal-comfort-literature-presets-and-closed-loop-workflows.md
backend/docs/decisions/0025-web-dataset-builder-closed-loop-home-mlp-ensemble-and-altitude-pressure.md
backend/docs/decisions/0026-threshold-enforced-surrogate-fallback-reanalysis-longwave-weather-explorer-and-preset-fidelity.md
backend/docs/decisions/0027-trusted-prediction-surrogate-live-weather-refresh-and-global-closed-loop.md
backend/docs/decisions/0028-full-optics-multiyear-surrogate-cache-slicing-multicity-optimization-and-dynamic-physics.md
backend/docs/decisions/0029-system-requirement-closure-set-atlas-2d-sweep-and-calibration.md
backend/docs/decisions/0030-optical-simplex-sampling-material-domain-and-precision-closure.md
backend/docs/decisions/0031-live-simplex-surrogate-atlas-warm-start-and-ui-polish.md
backend/docs/decisions/0032-two-sided-comfort-activity-schedules-and-heat-load-metrics.md
backend/docs/decisions/0033-multiyear-climatology-series-minmax-robust-optimization-and-calibrated-aggregate-intervals.md
backend/docs/decisions/0034-gridded-global-surrogate-atlas-force-restore-ground-and-urban-canyon-geometry.md
backend/docs/decisions/0035-global-koppen-surrogate-stage32-atlas-layers-and-context-models.md
backend/docs/decisions/0036-diurnal-batches-clothing-thermal-mass-uv-and-parquet-pipeline.md
backend/docs/decisions/0037-final-report-fullstack-docker-optional-auth-and-ops-hygiene.md
backend/docs/decisions/0038-apples-to-apples-surrogate-acceleration-and-end-to-end-benchmarks.md
backend/docs/environment-assumptions.md
backend/docs/model-parameters.md
```

---

## Source Code

### File: `backend/docs/decisions/0001-body-surface-area.md`
```markdown
# ADR 0001: body_surface_area_m2 is currently informational — RESOLVED (Stage 3)

Finding (Stage 2): heat capacities were fixed per m^2 (245 + 35 kJ/(m^2 K)), so
`PersonInput.body_surface_area_m2` had no effect and the lumped value was
about 2x the Gagge two-node value for 70 kg / 1.8 m^2.

Resolution (Stage 3, PR-1): `PersonInput.body_mass_kg` (default 70) added.
C_core = m c_p (1 - alpha) / A_D, C_skin = m c_p alpha / A_D with
c_p = 3490 J/(kg K) and alpha = 0.1 (Gagge 1986). Default person gives
135.7 kJ/(m^2 K), matching the reference model. alpha is kept constant
(Gagge varies it with skin blood flow) so node capacities are state-independent
and the energy diagnostics stay exact. `test_body_surface_area_participates`
xfail removed; both fields are now covered by test_parameter_participation.
```

### File: `backend/docs/decisions/0002-gagge-controllers.md`
```markdown
# ADR 0002: adopt the Gagge (1986) thermoregulatory controllers

Context: the prototype used separate linear gains for sweating and skin blood
flow (170/200 g/(h m^2 K), 75/20 kg/(h m^2 K)) marked `assumed`. A transient
comparison with the reference cannot separate controller differences from
clothing/radiation differences while these remain arbitrary.

Decision: use the controllers of Gagge, Fobelets & Berglund (1986) as
implemented in the ASHRAE 55 SET reference procedure:
- m_rsw = 170 * WSIG_body * exp(WSIG_sk / 10.7), <= 500 g/(h m^2)
- SKBF  = (6.3 + 120 * WSIG_cr) / (1 + 0.5 * CSIG_sk), clamped [0.5, 90]
- w     = min(0.06 + 0.94 E_rsw / E_max, w_max), w_max = 0.59 v^-0.08 (clothed)
- M_shiv = 19.4 * CSIG_sk * CSIG_cr
All constants are `literature`. The platform's contribution is the clothing
optical/radiative model, not thermoregulation.

Known difference kept: when w is capped, the reference sets
E_skin = (0.06 + w_max) E_max; the prototype uses E_skin = w_max E_max.
```

### File: `backend/docs/decisions/0003-clothing-surface-balance.md`
```markdown
# ADR 0003: explicit clothing surface temperature; solar stays on the skin node

Decision: solve (T_sk - T_cl)/R_cl = f_cl [h_c (T_cl - T_a) + eps sigma (T_cl^4 - T_env^4)]
each evaluation (Newton, monotone). f_cl = material value or 1 + 0.15 clo, and
also enters Re,a = 1/(LR f_cl h_c). The `assumed` linearised h_r is removed.
T_cl is exported (`clothing_surface_temperature_c`) because it governs the net
sky radiation of a radiative-cooling garment.

Kept simplification: absorbed solar is still deposited on the skin via
`absorbed_solar_to_body_fraction` and does not enter the surface balance.
Moving it to the surface would remove a MaterialInput field and a DB column
and requires spectral data; scheduled for Stage 4. Recorded in
`assumptions_applied` of every result.

Effective radiation area (added after the first Stage 3 benchmark run): the
surface balance and both longwave terms are scaled by A_r/A_D = 0.73
(Fanger 1970, standing). Without it the prototype exchanged ~37 % more
longwave radiation than the reference, which appeared as a +0.30 K core bias
after 60 min in the default benchmark scenario (T_mrt = 45 C > T_cl).
```

### File: `backend/docs/decisions/0004-material-library-provenance.md`
```markdown
# ADR 0004: material library references are resolved server-side and verified

Context: `MaterialInput.material_version_id` existed since Stage 2 but had no
effect; any client could claim a version while sending different numbers.

Decision (Stage 4, PR-4):
- Resolution happens once at the API boundary (`services/material_resolution`).
  Omitted physical fields are hydrated from the immutable version; supplied
  fields must match (rel/abs 1e-9) or the request fails with
  `MATERIAL_PARAMETER_CONFLICT`. Provenance fields are hydrated when omitted.
- The resolved request is what is persisted; workers never touch the library.
- `simulation_jobs` / `global_batch_jobs` record the version ids (FK, SET NULL)
  so a material version can list the simulations that used it.
- Every stored version must be a valid `MaterialInput`: write bounds and DB
  CHECK constraints now mirror the input schema.

Not changed: physics, `MODEL_PARAMETER_SET_VERSION` (3.0.0), golden fixture.
```

### File: `backend/docs/decisions/0005-solar-on-clothing-surface.md`
```markdown
# ADR 0005: absorbed solar enters the clothing surface balance

Context: since Stage 0 the solar radiation absorbed by the textile was
deposited on the skin node scaled by `absorbed_solar_to_body_fraction` (0.35,
`assumed`). ADR 0003 deferred moving it to the surface to Stage 4; Stage 4
did not do it.

Decision (Stage 5):
- The surface balance gains a source term:
  (T_sk - T_cl)/R_cl + S_abs = f_cl [h_c (T_cl - T_a) + (A_r/A_D) eps sigma (T_cl^4 - T_env^4)],
  S_abs = alpha_sol * I_body per unit A_D. The residual stays strictly
  decreasing and concave, so the Newton solver is unchanged.
- Solar transmitted through the textile (tau_sol * I_body) is deposited on
  the skin node (skin shortwave reflectance neglected; first-order).
- `TimeSeriesPoint.absorbed_solar_w_m2` now means "solar entering the
  clothing-body system" (= S_abs + S_trans). The skin storage equation keeps
  its form, so the energy diagnostics are unchanged.
- `absorbed_solar_to_body_fraction` is DEPRECATED: kept in MaterialInput,
  MaterialVersionCreate and the DB column so stored requests and versions
  keep loading; removed from MATERIAL_PHYSICAL_FIELD_ORDER, the field
  manifest, the participation test and library-conflict verification.
  Provenance keys naming it are still accepted.

Consequence: the share of absorbed solar that reaches the skin is now an
outcome (higher with low wind and dark textiles, lower with high wind), not a
fixed 35 %. Removes one `assumed` model input.
```

### File: `backend/docs/decisions/0006-shortwave-geometry-and-posture.md`
```markdown
# ADR 0006: beam/diffuse split for body-incident shortwave; posture

Context: ERA5 supplies GHI, DNI, DHI. Stages 0-4 used GHI only and applied
the projected area factor f_p (a beam quantity) to it, which is geometrically
inconsistent. A_r/A_D was fixed at the standing value.

Decision (Stage 5):
- I_body = f_p * DNI + 0.5 f_eff F_sky DHI + 0.5 f_eff rho_g GHI
  (ASHRAE 55-2020 Appendix C geometry; measured DHI instead of 0.2 I_dir;
  sky view factor limits the sky-diffuse term; f_bes = 1).
- Fallback without DNI/DHI: I_body = f_p * GHI (legacy). Recorded in
  `assumptions_applied`. `EnvironmentInput` rejects a partial split.
- `EnvironmentAssumptions.ground_albedo` (0.2, assumed) feeds the reflected term.
- `PersonInput.position` in {standing, sitting} selects
  `effective_radiation_area_ratio_{standing,sitting}` (0.73 / 0.70) for both
  longwave exchange and the diffuse shortwave terms. The Gagge reference and
  library receive the same posture.

Not done (Stage 6): f_p as a function of solar altitude and posture
(ASHRAE 55 Table C-1; requires solar position from lat/lon/time, which the
weather series already carries); f_bes < 1 for partial shade; spectral
weighting of rho_sol / eps_IR from uploaded spectra.

MODEL_PARAMETER_SET_VERSION 3.0.0 -> 4.0.0; MODEL_VERSION 0.5.0 -> 0.6.0.
```

### File: `backend/docs/decisions/0007-two-band-longwave-and-requirement-search.md`
```markdown
# ADR 0007: two-band longwave exchange; feasibility-first requirement search

## Context
Stage 9 acceptance runs (docs/acceptance/stage-optimization):
1. Dubai July: the optimum sat at eps = 0.5 (lower bound); with eps in
   [0.05, 0.99], eps = 0.05 lowered peak core by ~0.1 K. A single broadband
   eps cannot represent a selective emitter, and the default
   T_mrt = T_air + min(15, 0.012 GHI) makes the non-sky hemisphere hotter
   than the clothing surface.
2. Guangzhou August: skin_exceedance_fraction stayed 0.93-0.97 over the
   whole design space; the time-fraction metric has no gradient there.
3. Lhasa: 41 % of map cells tied at 0; the reported "best" was the baseline.
4. A 39.5 C objective with tol = 1e-3 converged after one generation.

## Decision
Physics
- MaterialInput.infrared_emissivity is the broadband value Planck-weighted at
  emissivity_reference_temperature (305 K). Optional infrared_emissivity_window
  is eps_W in 8-13 um; eps_N follows from
  F_W eps_W + (1 - F_W) eps_N = eps.
- Selective path: emission and absorption are split into window and
  out-of-window bands. Outside the window the sky is opaque at T_air; inside
  it eps_sky,W is chosen so the broadband sky radiance equals sigma T_sky^4 of
  the configured sky method. Surroundings (1 - F_sky) are blackbodies at T_mrt.
- Gray materials keep the Stage 6 code path: trajectories unchanged.
- Skin emission through tau_IR stays gray (first order).
Search
- New metrics skin/core_excess_degree_hours (exact integral of
  max(0, T - threshold)).
- Constraints normalised by per-metric scales; feasible points always rank
  above infeasible ones; objective normalised against the baseline; DE uses
  tol = 0, atol = convergence_tolerance.
- material_demand objective and tie-breaker; per-variable demand_direction.
- Requirement readings are least-demanding feasible values (no monotonicity
  assumption); backend emits warnings and a sensitivity table.

## Consequences
- MODEL_PARAMETER_SET_VERSION 4.0.0 -> 5.0.0 (four constants);
  MODEL_VERSION 0.7.0 -> 0.8.0. Fingerprint changes; gray trajectories do not.
- Stage 9 checkpoints become non-resumable (model_version differs).
- Results that favour low eps or low eps_N under air_plus_solar_linear must be
  repeated with equal_to_air before being reported (experiment G).

## Not done
Solar spectral weighting (needs ASTM G173), angle-dependent f_p,
sky emissivity from cloud cover, multi-objective search.
```

### File: `backend/docs/decisions/0008-physical-radiant-environment.md`
```markdown
# ADR 0008: physical sky and ground temperatures

## Context
Since Stage 5 the body-incident shortwave (beam, sky diffuse, ground reflected)
is computed explicitly. The legacy rule T_mrt = T_air + min(15 K, 0.012 GHI)
still raises the longwave temperature of the non-sky view with GHI, so the
sun is counted twice and the surroundings act as a hot longwave source.
Stage 10 experiment G was designed to expose the consequence: optimizers
favour low (out-of-window) emissivity in Dubai.

## Decision
New, opt-in methods using ERA5 variables available from Open-Meteo:
- sky_temperature_method = brutsaert_cloud:
  eps = c + (1 - c) 1.24 (e_a[hPa]/T_a[K])^(1/7), T_sky = eps^(1/4) T_a,
  c = ERA5 total cloud cover. Consistent with ADR 0007: overcast -> T_sky = T_air.
- mean_radiant_temperature_method = ground_energy_balance: the non-sky view is
  the ground surface at the root of
  (1 - rho_g) GHI + eps_g sigma T_sky^4 = eps_g sigma T_g^4 + h_g (T_g - T_a) + K (T_g - T_soil),
  h_g = 2.8 + 3.0 v (Watmuff 1977), T_soil = ERA5 0-7 cm layer.
- Extra Open-Meteo variables are requested only when these methods are active;
  default requests, caches and payload hashes are byte-identical.
- Time series record the sky and surroundings temperatures used.

## Consequences
- MODEL_PARAMETER_SET_VERSION 6.0.0 (4 constants), MODEL_VERSION 0.9.0.
  Default trajectories unchanged; fingerprints and checkpoint request hashes change.
- Defaults are NOT switched. Switching is a Stage 12 decision gated by experiment K.

## Limitations
- Steady ground balance: no thermal inertia beyond the 0-7 cm layer, so the
  afternoon peak is reached too early and the evening ground is too cool.
- K (surface-soil conductance) is assumed; experiment K4 quantifies its effect.
- Horizontal open ground only; walls, shading and urban canyons are not modelled.
- Using ERA5 total cloud cover as the Crawford-Duchon cloud fraction is an approximation.

## Amendment (Stage 22)

With `weather_source = nasa_power` the cloud fraction is POWER CLOUD_AMT and T_soil is POWER TS
(earth skin temperature, a proxy recorded in the weather source substitutions). The sky rules are
compared with POWER downwelling longwave by `POST /weather/compare` (ADR 0022); physics unchanged.

```

### File: `backend/docs/decisions/0009-physical-environment-default.md`
```markdown
# ADR 0009: physical radiant environment becomes the default

## Context
Stage 11 (ADR 0008) added opt-in physical sky and ground temperatures and gated a
default switch on experiment K. K1 passed in all three cities; K4 showed the
material conclusions do not depend on the unmeasured surface-soil conductance;
K5 showed annual skin improvement changes by ~0.03 C in Dubai and Guangzhou.
The legacy rule counts the sun twice (ADR 0008) and has no remaining advantage.

## Decision
- EnvironmentAssumptions() defaults to ground_energy_balance + brutsaert_cloud.
- Named presets: open_ground_physical (= default) and legacy_stage1.
- Stored request_json without environment_assumptions (pre-Stage 2) is loaded
  with legacy_stage1 through services.stored_requests; payloads with explicit
  assumptions (Stage 2+) keep them.
- Golden fixture pinned to legacy_stage1; its temperatures must not change.

## Consequences
- Default requests fetch cloud_cover and soil_temperature_0_to_7cm: new cache
  entries and payload hashes for default runs; samples with missing values are
  skipped as WEATHER_MISSING_VARIABLE.
- Tests on synthetic weather must pin legacy_stage1 or provide the variables.
- API clients that omit environment_assumptions get different results.

## Amendment (Stage 17)
U2 shows that the window emissivity optimum flips with the soil conductance (K = 5 vs 40). Its
full-range effect is about twice the robustness "flat" threshold, so the conclusion of K4 is restricted
to ρ and ε_N. ε_W recommendations under the physical environment must be reported with the soil sweep.
```

### File: `backend/docs/decisions/0010-two-zone-garment-longwave.md`
```markdown
# ADR 0010: sky-facing and ground-facing garment zones

## Context
Under the physical environment the ground can be 10-20 K warmer than the air
(K1), and optimisers choose low emissivity (K2-K4) even though high emissivity
is what radiates to the sky. A uniform garment must compromise (K3: eps_W 0.5).

## Decision
- Optional MaterialInput.infrared_emissivity_ground_facing (gray). None -> the
  Stage 11 code path, bit-identical.
- Zone areas F and 1 - F (F = sky view factor); sky views F + s(1 - F) and
  F(1 - s), s = zone_view_separation in [0, 1], default 0.5 (assumed).
  The area-weighted sky view equals F for every s.
- Sky-facing zone: existing gray or selective optics. Ground-facing zone: gray.
- One clothing surface temperature shared by both zones; skin emission
  transmitted through the textile sees the body-average field.
- Optimisation variable infrared_emissivity_ground_facing (demand: decreasing).

## Consequences
- MODEL_VERSION 0.10.0; parameter registry unchanged (6.0.0).
- s = 0 makes the two zones indistinguishable (area-weighted emissivity only).

## Limitations
- Shared surface temperature: in reality the ground-facing zone can be warmer
  than the sky-facing one; the benefit of a low eps_g is therefore uncertain
  in both directions and should be read as a first-order estimate.
- Zone areas tied to F is an idealisation of an open site and a standing person.
- s is not measured; results are reported as a sweep (experiment L2).
- The ground-facing zone has the same solar optics as the rest of the garment.
```

### File: `backend/docs/decisions/0011-physics-trained-surrogate.md`
```markdown
# ADR 0011: physics-trained surrogate models

## Context
Brief section 4.5: global multi-city x multi-material evaluation is too slow for
interactive sweeps (~0.05-0.1 s per 2 h simulation). The physics engine stays the
source of truth; a surrogate only accelerates exploration.

## Decision
Dataset
- Unit: (city, sample day, exposure window, material). Weather days come from the
  same weighted sampling as optimization (3 days/month default); materials are a
  scrambled Sobol sample (power of two) over declared decision-variable ranges,
  shared across all weather samples (crossed design). Impossible garments are dropped.
- Fixed per dataset ("context", hashed as context_sha256): start hour, duration,
  output interval, thresholds, person, control garment, fixed fields of the base
  garment, environment assumptions, variable ranges. A model is only valid in its context.
- Features: exposure-window means/maxima of the *derived* environment (air T, RH,
  vapour pressure, body-height wind, GHI, DNI, DHI, modelled T_sky and T_surround)
  plus the material variables. No city id or latitude: the model must generalise
  through weather, which leave-one-city validation tests.
- Labels: the nine EvaluationMetrics of the candidate vs the control (compute_metrics).
- Generation is chunked by (city, month), written as Parquet with SHA-256, and
  stamped with MODEL_VERSION and parameter_fingerprint.

Model
- scikit-learn HistGradientBoostingRegressor per target: squared-error point model
  plus quantile models (default 0.1 / 0.9), widened by split-conformal calibration
  (CQR) on ~25 % held-out training cities; lower <= point <= upper enforced.
- Validation: grouped k-fold by (city, day), leave-one-city, leave-one-season
  (hemisphere-adjusted). Acceptance requires, for leave-one-city and leave-one-season,
  MAE <= per-target threshold and interval coverage >= 0.75 (nominal 0.80).
- Artifacts: joblib bundle with checksum, feature ranges, context and provenance.

Inference
- Surrogate output is used ("source = surrogate") only if the model is accepted,
  not stale (same MODEL_VERSION and parameter_fingerprint) and every feature lies
  inside the training range. Otherwise the request falls back to physics
  (bounded per request) or reports "none".

## Consequences
- Any physics change invalidates datasets and models automatically (stale flag).
- Reported conclusions and final material recommendations use physics results.

## Limitations
- Domain check is a per-feature box, not a density estimate; joint extrapolation
  inside the box is possible and is quantified only by the validation splits.
- Conformal calibration assumes held-out cities are exchangeable with new cities;
  coverage for cities far outside the training climate is not guaranteed.
- Chunk tasks rely on Celery redelivery (acks_late), not leases; a chunk running longer
  than the broker visibility timeout can be computed twice (results are identical).
- joblib artifacts are pickles: only load artifacts produced by this server.

## Amendment (Stage 14)
- Bug fix: Stage 13 refitted the deployed estimators without calibration groups, so
  every bundle had a conformal margin of 0 while CV reports were calibrated. Fixed;
  bundle format 2; format-1 models are marked not accepted by migration c3f5a8d1e924.
- Feature sets: `base` (Stage 13) and `physics_informed` (default), which adds incident
  and absorbed solar proxies and sky / ground longwave exchange proxies computed from
  window means and per-material quantities. The domain box still covers weather
  features and variable bounds only.
- Temporal hold-out is judged on in-domain rows (out-of-domain rows go to physics);
  the out-of-domain share per feature is reported.
- Stuck chunks (running > SURROGATE_CHUNK_TIMEOUT_SECONDS) are re-queued up to
  SURROGATE_CHUNK_MAX_ATTEMPTS; stuck training runs are failed by surrogate.reap_stuck.

## Amendment (Stage 15)
- Anchored-residual targets (ADR 0014) are the recommended mode; absolute models remain
  supported. Bundle format 3; formats 2 and 3 are loadable.
- Automatic model selection (`/predict` without `model_id`) excludes models of another
  MODEL_VERSION.
- Surrogate uses beyond sweeps (screening, DE warm start) are specified in ADR 0015.

## Amendment (Stage 16)
Acceptance is judged on in-domain rows of each fold and split into prediction and
ranking uses (ADR 0016). The domain check adds a joint context-distance test (bundle format 4).

## Amendment (Stage 18)
Global quick-look queries use a precomputed atlas context (ADR 0018); its city values are trusted only
under the prediction acceptance of ADR 0016 and are verified against global batches by physics.

## Amendment (Stage 19)
Datasets may span several weather years; leave-one-year is an acceptance split when at least two years
are present (ADR 0019). Single-year models are valid for other years only as unvalidated extrapolations.

## Amendment (Stage 21)

The third Brief 4.5 use is implemented: surrogate-assisted DE with physics infill and physics polish
(ADR 0021). Reported optima remain physics results.

## Amendment (Stage 22)

The context includes `environment_assumptions.weather_source` (ADR 0022). The default source is not
serialised, so existing context hashes are unchanged; models trained on one source are rejected for
requests on the other.

```

### File: `backend/docs/decisions/0012-walking-relative-air-speed.md`
```markdown
# ADR 0012: walking speed enters the relative air speed

## Context
The project brief asks for street-walking scenarios (e.g. two hours in Dubai).
Until Stage 12 only `met` described activity; the body saw the ambient wind only,
although walking at 1.1 m/s in still air roughly triples h_c relative to 3.1 W/(m^2 K).

## Decision
- `PersonInput.walking_speed_m_s` (default 0, <= 2.5 m/s).
- Relative air speed v_rel = sqrt(v_wind^2 + v_walk^2): the RMS relative speed for a
  walking direction uniformly distributed against the wind. It replaces the wind in
  h_c, Re,a (through h_c) and w_max. The ground balance keeps the ambient wind.
- Activity presets (standing, slow/moderate/brisk walk) set met and walking speed
  together; values from ISO 8996:2004 Annex B (to be verified against the standard).
- Zero walking returns the wind speed exactly, so existing results are bit-identical.

## Consequences
- MODEL_VERSION 0.11.0; parameter registry unchanged (6.0.0 after the Stage 13 version fix).
- Checkpoints of earlier versions are not resumable (model_version differs).
- Must precede the surrogate dataset (ADR 0011).

## Limitations
- Clothing pumping (reduced insulation and evaporative resistance when walking),
  body-segment swing and solar-geometry changes with heading are not modelled.
- A fixed heading against the wind would give |v_wind - v_walk|; the RMS form is a
  direction-averaged approximation.
```

### File: `backend/docs/decisions/0013-heat-stress-outcomes-and-comparison.md`
```markdown
# ADR 0013: heat-stress outcomes in global batches; batch comparison

## Context
The adaptation rate is the share of exposure-eligible days on which mean skin cooling
exceeds a threshold. It says nothing about how much heat stress remains with or without
the garment, and Stage 12 showed that conclusions depend on environment assumptions
that are not measured. Readers need (a) a dose-like outcome and (b) a way to see how
city-level results move when one assumption changes.

## Decision
- Per sample, for control and RC garments: skin and core excess degree-hours above
  `skin_threshold_c` / `core_threshold_c` (exact piecewise-linear integral, same as the
  optimization metrics) and peak core temperature.
- Month: weight-day sums; city: totals, avoided = control - RC, reduction percent and
  weighted days with peak core above the threshold.
- All sampled days count, not only exposure-eligible ones: heat stress is an outcome.
- Thresholds are request fields (defaults 35 C / 38 C) and part of the checkpoint request hash.
- Comparison of 2-6 batches: common completed cities, deltas against a baseline,
  Spearman rank agreement of cities per metric, and the list of request fields that differ.
- "Duplicate & edit" clones a stored request so a single assumption can be varied.

## Consequences
- Physics unchanged; MODEL_VERSION unchanged; golden fixture unchanged.
- Checkpoints written before Stage 14 are not resumable (request hash differs) and
  results stored before Stage 14 have no heat_stress block.

## Limitations
- Thresholds are not clinical or occupational limits.
- Degree-hours refer to one configured daily exposure, not to a real person's year.
- Representative-day weights spread one sample over up to ~10 days; daily resolution
  is needed for event-level statements.
- Spearman with fewer than ~8 common cities is noisy; it is shown, not used for decisions.
```

### File: `backend/docs/decisions/0014-anchored-residual-surrogate.md`
```markdown
# ADR 0014: anchored-residual surrogate targets

## Context
Stage 14 P2 failed on the 2022 hold-out: `mean_skin_cooling_c` in-domain MAE 0.087
(limit 0.075) for both feature sets; physics-informed features made coverage of
`skin_excess_degree_hours` and MAE of `peak_core_temperature_c` worse. The error is
in the absolute level of each sample day: window means of the weather cannot describe
the 2 h transient, the initial state and the timing within the window. Adding
material x weather interaction features does not address that.

## Decision
- For every weather sample day the physics engine simulates the base garment (every
  decision variable at its base value) in addition to the control. Its nine metrics
  are the day's "anchor" (`anchor_<metric>`), stored per chunk in
  `anchors-<city>-<month>.parquet` (SHA-256 in the chunk row).
- `target_mode = anchored_residual`: models learn y(material) - y(anchor) with the
  anchors as extra features; predictions add the anchor back. Validation and
  acceptance are always reported on the absolute metric.
- The domain box includes the anchors. Inference computes control and anchor once per
  (model, weather window) and caches them (LRU, 64 entries).
- Existing datasets are backfilled (`POST /surrogate/datasets/{id}/backfill-anchors`);
  backfill refuses chunks whose weather payload hash changed since generation.
- Bundle format 3 (adds `target_mode`); format 2 bundles remain loadable.
- `target_mode = absolute` keeps the Stage 13/14 behaviour.

## Consequences
- Physics, MODEL_VERSION and the golden fixture are unchanged.
- Dataset cost: + 1 simulation per sample day (< 0.2 % for 512 materials).
- Each anchored prediction for a new weather window costs 2 physics simulations
  (~0.1-0.2 s) before the surrogate answers; repeated sweeps of the same window are cached.

## Limitations
- The surrogate is no longer physics-free at inference time; this is intended (brief 4.5:
  the surrogate does not replace physics).
- The residual still has to generalise across materials far from the base garment; large
  material distances keep their error.
- The anchor fixes the base garment of the model context; models are not transferable to
  a different base garment.
```

### File: `backend/docs/decisions/0015-surrogate-screening-and-warm-start.md`
```markdown
# ADR 0015: surrogate screening with physics verification; surrogate warm start

## Context
Brief 4.5 names two uses beyond interactive sweeps: coarse ranking of large material
spaces with physics refinement of the candidates, and a low-cost evaluator in the
optimizer with physics near the optimum. Both must keep physics as the source of
reported results.

## Decision
Screening (`surrogate_screenings`, `POST /surrogate/screenings`)
- Requires an accepted, current model; cities, months, year, Sobol material count
  (power of two) and narrower variable ranges are chosen per screening.
- Days outside the training box are excluded from ranking and verification
  (`SURROGATE_OUT_OF_DOMAIN`). Aggregation: weighted mean over days, max for peaks
  (same rule as `compute_metrics`).
- Ranking is feasibility-first with normalised violations; `pessimistic` uses the
  unfavourable bound of each interval, `point` the point prediction.
- Physics verifies the top-k, a seeded random audit set (to measure error outside the
  top-k) and the base garment. The recommendation is physics rank 1 among verified
  candidates. Reported: top-k Spearman, top-1 confirmation, audit MAE and coverage,
  and physics simulations used vs the full-physics equivalent.

Warm start (`OptimizationCreate.initialization = surrogate`)
- The model context must equal the optimization request (person, garments, window,
  thresholds, environment, variable ranges inside the model's, metrics are targets);
  otherwise 422 `SURROGATE_CONTEXT_MISMATCH`.
- `surrogate_candidate_count` Sobol points are ranked with the same scalarisation as DE;
  the best `surrogate_init_fraction` of the population is taken from them, the rest is
  Latin hypercube. Model variables the optimization does not vary take the value of the
  actual candidate garment.
- DE evaluates every member with physics; the result records the initialization and the
  physics value of the surrogate's predicted best. Any failure falls back to Latin
  hypercube with a warning.

## Consequences
- No physics change. Optimization results stay physics results; only search efficiency
  changes. Screening recommendations are physics results of verified candidates.

## Limitations
- Aggregated intervals are weighted means of per-day intervals, not calibrated intervals
  of the aggregate.
- A material that the surrogate ranks far below the top-k is never verified; the audit
  set bounds, but does not eliminate, that risk.
- Warm start helps only when the surrogate's optimum region overlaps the physics optimum;
  Q5 measures it.
- The surrogate is not used inside the DE loop (no surrogate-only generations); this would
  be the next step if Q5 shows the warm start is reliable.

## Amendment (Stage 21)

The surrogate is now also usable inside the search (`search_mode = surrogate_assisted`,
ADR 0021). Warm start is unchanged and cannot be combined with the assisted search.
```

### File: `backend/docs/decisions/0016-domain-aware-use-specific-acceptance.md`
```markdown
# ADR 0016: domain-aware cross-validation and use-specific surrogate acceptance

## Context
Stage 15 M3 models passed the 2022 temporal hold-out (Q3) but were REJECTED by
leave-one-city: mean_skin_cooling_c MAE 0.103-0.107 (limit 0.05), dominated by Lhasa
(0.80-0.82; other cities 0.04-0.09). Rejected models cannot be used for screening or
warm start, so Q4/Q5 were blocked. Two flaws:
1. Acceptance counted rows that production would never serve: in production, rows
   outside the training domain go to physics (ADR 0011); cross-validation ignored that.
2. One criterion (absolute MAE) was applied to two different uses. Screening and warm
   start only need the within-day order of materials, and their results are always
   physics-verified (ADR 0015).
The per-feature box also misses joint extrapolation (ADR 0011 limitation).

## Decision
- Context domain: nearest-neighbour distance in a robustly scaled space (median/IQR) of
  day-level context (weather features; anchors for anchored models). Radius = q-quantile
  (default 0.95) of training days' distance to the nearest day of another city. Used with
  the box in /predict, screening and warm start. Stored in bundle format 4.
- Cross-validation: for leave-one-city and leave-one-season, each fold marks test rows
  inside the fold's own training domain. Reports all-row and in-domain metrics, the
  in-domain share overall and per held-out group, and within-day ranking metrics.
- Uses, each with its own checks per acceptance split and target:
  - prediction (trusted interactive values): in-domain MAE <= unchanged threshold,
    coverage >= 0.75, in-domain share >= 0.5.
  - ranking (screening, warm start): in-domain mean top-1 regret <= regret_factor x MAE
    threshold (default 1.0), median within-day Spearman >= 0.8, coverage >= 0.75,
    in-domain share >= 0.5.
- `accepted` == accepted for prediction (backward compatible). New `accepted_uses`.
  Screening and warm start require ranking (prediction implies ranking). /predict trusts
  only prediction. Models trained before Stage 16 are backfilled as ["prediction"] or [].
- Thresholds of ADR 0011 are not lowered. `acceptance_basis = "all"` reproduces the
  Stage 15 rule.

## Consequences
- No physics change; MODEL_VERSION and the golden fixture unchanged.
- An accepted model can serve fewer weather windows than before (joint check); those
  windows go to physics, which is reported as context_distance.
- Extreme climates absent from training (e.g. Lhasa when held out) are excluded rather
  than accepted with large error; the per-group in-domain share makes this visible.

## Limitations
- The radius is relative to training-city spacing; with few cities it is coarse.
- In-domain acceptance shifts the burden to physics fallback; a model can pass while
  serving only part of the space. The share gate bounds this; the share is reported.
- Ranking metrics are per sample day; aggregated multi-day ranking (screening) is
  verified by physics, not by these metrics.
- Top-1 regret uses the training material distribution, not the screening one.

## Amendment (Stage 19)
`leave_one_year` joins `leave_one_city` and `leave_one_season` as an acceptance split with the same
in-domain basis, thresholds and use-specific checks (ADR 0019).
```

### File: `backend/docs/decisions/0017-assumption-robustness-studies.md`
```markdown
# ADR 0017: robustness of inverse-design conclusions to modelling assumptions

## Context
Brief 4.2 and 4.4 require that optimisation conclusions are checked against the
environment model. Stage 10-12 showed they can flip: under the legacy MRT proxy a
low infrared emissivity is favoured (ADR 0008), under the physical environment the
effect of ε depends on the ground temperature (S11-F3 "worsens"). Stage 14 compares
global batches, but optimizations under different assumptions were only compared by
hand from optimization-summary.md.

## Decision
- A robustness study = one OptimizationCreate (base) + 2-8 variants. A variant only
  overrides EnvironmentAssumptions fields and/or PersonInput fields; everything else is
  shared. Each variant is an ordinary optimization job (lease, cancel, reaper unchanged),
  linked by robustness_study_id / variant_key.
- Initialization must be Latin hypercube: a surrogate is valid only in its own context
  (ADR 0015) and the variants change that context.
- `search_mode` must be `physics` (ADR 0021); assisted search is not valid across variants.
- Aggregation when all children are terminal (robustness.advance, beat safety net):
  * verdict agreement;
  * best parameters per variant; stable if spread <= tolerance x search range (default 0.1);
  * effect direction: sign of the sensitivity of the map metric to each variable at each
    variant's optimum (|effect| < 1 % of the metric scale = flat); "mixed" means the
    material recommendation for that variable reverses with the assumptions;
  * requirement envelope: most demanding of the per-variant least-demanding feasible readings;
  * cross-evaluation (physics): every variant's optimum and the baseline garment are simulated
    under every variant. Regret = (objective - best feasible objective under the variant) /
    metric scale. Robust design: feasible in every variant with minimal worst-case regret
    (ties -> lower material demand); otherwise minimal worst-case violation.
- The diagonal of the cross-evaluation must reproduce each child's optimum (determinism check).

## Consequences
- No physics change; MODEL_VERSION, parameter set and golden fixture unchanged.
- Cost = sum of the child optimizations + K (K + 1) x samples cross-evaluation simulations.

## Limitations
- Variants are a designed set, not a probability distribution; "robust" means robust
  across the listed variants only.
- Robust design candidates are limited to the K optima and the baseline; a better
  compromise design may exist between them (min-max optimisation is not run).
- Requirement maps are anchored at each variant's own optimum, so the envelope mixes
  maps with different fixed parameters (reported as a warning).
- City, months and garments are not varied; climate robustness is covered by global batches.

## Amendment (Stage 22)

Preset `nasa-power` overrides `weather_source` only, so a study measures whether a material
conclusion depends on the public reanalysis (ADR 0022).

```

### File: `backend/docs/decisions/0018-surrogate-climate-atlas.md`
```markdown
# ADR 0018: surrogate climate atlas

## Context
Brief 4.5 promises near-real-time prediction of a garment's performance across global climates.
/predict serves one city and day; screening returns a recommended material, not a map; global
batches are pure physics (minutes to hours). Anchored models (ADR 0014) need two physics runs per
weather day before answering, which makes naive global queries slow. Those runs depend only on the
model context and the weather day, never on the queried material.

## Decision
- An atlas = one surrogate model + cities + contiguous months of one year + sampling and exposure
  rules. Building it runs, per sample day, the control garment, the anchor (anchored models), the
  weather features, the domain check (box + context distance, ADR 0016), the exposure statistics
  (identical to global batches) and the control skin excess degree-hours. Stored as Parquet + SHA-256.
- A query (1-8 materials) is surrogate-only: rows = in-domain days x materials. Aggregation is the
  global-batch rule: weight-day mean of mean skin cooling over exposure-eligible days, adaptation rate
  = eligible weight with cooling >= minimum / eligible weight, skin DH avoided = sum over all days of
  weight x (control - RC). Out-of-domain days are excluded; the DH sum is scaled to all days and
  flagged "extrapolated".
- City source: "surrogate" only if the model is accepted for prediction, not stale, and the in-domain
  weight share >= minimum_in_domain_share (default 0.8); otherwise "physics_required". Models accepted
  only for ranking may build atlases; their values are indicative and only within-city ranks of
  materials are meaningful.
- Verification: one click creates a global batch with exactly the atlas context. Comparison per
  city; acceptance: annual mean skin cooling MAE <= 1.5 x the model's MAE threshold and city Spearman
  >= 0.8 (>= 3 cities), adaptation-rate MAE <= 10 percentage points. DH avoided is reported, not gated.

## Consequences
- No physics change; MODEL_VERSION, parameter set and golden fixture unchanged.
- Build cost = (1 or 2) x sample days physics simulations; query cost is pure inference.
- An atlas is bound to its model and MODEL_VERSION; a stale atlas refuses queries (409).

## Limitations
- Aggregated intervals are weighted means of per-day intervals, not calibrated intervals.
- Representative-day sampling (3 days/month) as in global batches; no event-level statements.
- Cities with low in-domain share (e.g. Lhasa) are reported as physics_required, not predicted.
- Equality with global batches holds for the same year, months, sampling and exposure rules only.

## Amendment (Stage 19)
- Atlas values require a training-year match or a leave-one-year validated extrapolation.
- The city Spearman gate applies only when physics spread across compared cities is at least 2 times
  the MAE limit; otherwise Spearman is reported and marked not gated.
```

### File: `backend/docs/decisions/0019-multi-year-surrogate-and-temporal-validity.md`
```markdown
# ADR 0019: multi-year surrogate training and temporal validity

## Context

Stage 18 used models trained on a single weather year. This could not test temporal transfer, and its city-Spearman gate could judge ranking noise when true city values differed by less than the tolerated error.

## Decision

- Surrogate datasets may contain 1-6 weather years. `year` mirrors the latest year and chunks are keyed by `(city, year, month)`.
- `leave_one_year` is an acceptance split for datasets with multiple training years.
- Temporal status is `in_training`, `validated_extrapolation`, or `unvalidated_extrapolation`.
- Atlas values are untrusted for unvalidated temporal extrapolation. Prediction, screening, and warm start retain physics fallback or verification and add warnings.
- Atlas verification applies the city Spearman gate only when the physics city spread is at least 2 times the skin-cooling MAE limit.

## Consequences

No physics model or golden fixture changes. Old single-year datasets and chunk files remain loadable.

```

### File: `backend/docs/decisions/0020-regime-aware-surrogate-and-aggregate-acceptance.md`
```markdown
# ADR 0020: anchor state features; aggregate acceptance; error attribution

## Context

Temporal hold-outs can fail per-day aggregate metrics while within-day ranking remains
excellent. Climate atlas values are city-year aggregates and require separate aggregate
acceptance rather than per-day acceptance alone.

## Decision (backend)

- Anchored residual targets use one physics anchor per sample day and may include the
  regime-informed physiology state features.
- Aggregate validation compares out-of-fold predictions aggregated to city, year and
  material units, with cooling-target eligibility rules consistent with the metric code.
- Error breakdown is retained by weather and anchor-regime bins.
- Bundle format 5 is used for the regime-aware/aggregate workflow.

## Results

Measured LOCO, LOSO, LOYO, aggregate MAE and accepted uses are recorded in the Stage 20
acceptance reports. `<fill>` values are not accepted until populated by an actual run.

## Frontend (Stage 20)

- The training form offers `regime_informed` only with anchored residual targets and exposes the four `aggregate_*` options. Defaults mirror the backend and are checked by `test_frontend_mirrors.py`.
- Dataset chunk panels show `anchor_format` and poll after `backfill-anchors?include_state=true` until format 2 is complete.
- Model badges show `aggregate`, `prediction`, and `ranking`; uses implied by prediction are outlined.
- The model detail page renders acceptance by use, per-day versus aggregate error, aggregate tables, and regime error breakdowns.
- Atlas creation prefills the model's aggregate exposure rules and warns when the selected atlas rules differ.
- Atlas query values are presented as trusted under aggregate use plus temporal validity.

```

### File: `backend/docs/decisions/0021-surrogate-assisted-search.md`
```markdown
# ADR 0021: surrogate-assisted inverse design (trust-region model management)

## Context

Brief 4.5 names three surrogate uses. Sweeps, coarse screening and atlases exist, but
the low-cost evaluator inside an inverse-design DE loop was deferred. A physics DE
spends most evaluations on points that are never reported.

## Decision

- `OptimizationCreate.search_mode = surrogate_assisted` is opt-in; `physics` remains the default.
- The model must be accepted for ranking and compatible with the optimization context.
- Surrogate rounds run in unit coordinates around the physics incumbent. Infill points are
  physics-evaluated; residual correction is a Gaussian-kernel local bias model.
- Assisted search stops on the physics budget, trust-region convergence, stalls, unreliable
  monitored error or no new candidate. A short physics DE polish follows.
- Baseline, corners, most demanding design, requirement map and sensitivity remain physics.
- Robustness studies keep physics search because variants change the surrogate context.

## Consequences

- No physics change; `MODEL_VERSION`, parameter set and golden fixture are unchanged.
- `OptimizationResult.search` records the strategy, rounds, physics budgets and warnings.
- Fallback to plain physics DE is explicit and does not silently substitute surrogate results.

## Limitations

- The fixed surrogate can miss local regions outside the trust region.
- Out-of-domain sample days are excluded from surrogate scoring; physics correction and infill
  still use every prepared sample.

## Amendment (Stage 22)

Stage 21 Y4 (Lhasa July, material_demand, skin DH <= 0) FAILED with the default assisted settings
(median evaluation ratio 0.419, objective delta up to +0.62) and PASSED with the balanced settings
(max_rounds 4, infill_per_round 4, physics_budget 48, initial_radius 1.0, surrogate_population_multiplier 15,
surrogate_generations 60, stall_rounds 2, polish_generations 10, ranking point: ratio 0.313, delta <= 0.035).
The defaults are not changed; material_demand objectives should use the balanced settings. A weather-source
mismatch between model and request is reported as its own compatibility issue (ADR 0022).

```

### File: `backend/docs/decisions/0022-multi-source-weather.md`
```markdown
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


```

### File: `backend/docs/decisions/0023-transient-simulation-comparison-and-solar-spectral-weighting.md`
```markdown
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

```

### File: `backend/docs/decisions/0024-dynamic-thermal-comfort-literature-presets-and-closed-loop-workflows.md`
```markdown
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

```

### File: `backend/docs/decisions/0025-web-dataset-builder-closed-loop-home-mlp-ensemble-and-altitude-pressure.md`
```markdown
# ADR 0025: Web Surrogate Dataset Builder, Closed-Loop Home Workbench, MLP Ensemble Surrogate, and High-Altitude Barometric Correction

- **Status**: Accepted
- **Date**: 2026-12-14
- **Stage**: 25

## Context

A line-by-line audit of `sysetm_requirement.md` after Stage 24 identified four remaining capabilities needed for 100% requirement closure:

1. **Browser-Driven Surrogate Dataset Generation (§4.5, §5.6)**: While `POST /api/v1/surrogate/datasets/estimate` and `POST /api/v1/surrogate/datasets` existed on the backend, researchers still needed a CLI script to create training datasets instead of configuring Sobol material spaces, cities, and weather years in the Web UI.
2. **Guided Material-to-Global-Climate Closed-Loop Home Workbench & Canonical Cases (§2, §4.1, §4.2, §4.4, §6)**: Navigating to `/` redirected immediately to `/simulations/new` rather than providing a single-screen closed-loop demonstration from textile optical/thermal sliders to multi-climate cooling predictions and one-click canonical case studies (Dubai 2-hour street walk, Guangzhou August inverse design, Four Typical Climates matrix, Lhasa plateau solar exposure).
3. **Selectable Surrogate Regressor Family with Ensemble Uncertainty (§4.5)**: The surrogate training pipeline supported `HistGradientBoostingRegressor` with quantile + split-conformal intervals, whereas §4.5 specifies tabular regression via gradient boosting *or small neural networks* with quantile *or ensemble* uncertainty.
4. **High-Altitude Barometric Pressure Physics & Final Two Raw Exports (§1, §4.1, §4.3)**: High-altitude plateau cities such as Lhasa (`3650 m`, ~`64.5 kPa`) experience ~36% lower air density than sea level, altering convective heat transfer and evaporative mass diffusion. In addition, `/benchmarks/gagge` and `/surrogate/models/[modelId]` needed structured CSV/JSON table exports alongside existing simulation, batch, screening, and atlas exports.

## Decision

1. **Web Surrogate Dataset Builder (`/surrogate/datasets/new`)**:
   - Add `estimateSurrogateDataset` and `createSurrogateDataset` to the frontend API client and build `/surrogate/datasets/new` with multi-city chips, multi-year selection (`1–6` years), month toggles, Sobol power-of-two material counts (`16–4096`), decision variable range editors, literature garment pickers, and debounced thermal simulation cost estimation.

2. **Home `/` Guided Closed-Loop Demo Workbench & Canonical Case Studies**:
   - Replace the `/` redirect with an interactive workbench that combines literature preset loading and parameter sliders (`solar_reflectance`, `infrared_emissivity`, `clothing_insulation_clo`, optional `evaporative_resistance_m2pa_w`) with:
     - Instant 4-climate physics evaluation (`POST /api/v1/simulations/run` across representative noon boundary conditions for Guangzhou, Singapore, Dubai, and Lhasa `3650 m`), working with zero external dependencies on fresh deployments;
     - Millisecond Global Climate Atlas querying (`POST /api/v1/surrogate/atlases/{id}/query`) whenever a completed Atlas is present;
     - Direct closed-loop handoff to Material Library persistence, `/simulations/weather`, 4-climate batch matrix comparison, and `/optimizations/new`.
   - Support `?case=...` query-parameter prefilling on `/simulations/weather` and `/optimizations/new`.

3. **Small Neural Network Ensemble Surrogate (`mlp_ensemble`) & Model Validation Export**:
   - Extend `SurrogateTrainingCreate`, `ValidationReport`, and `SurrogateModelResponse` with `regressor_type: Literal["gradient_boosting", "mlp_ensemble"] = "gradient_boosting"`.
   - Implement `MlpEnsembleEstimator` in `app/services/surrogate/training.py` using `StandardScaler` on features and targets, a seeded bootstrap ensemble of `MLPRegressor` networks (default `5` networks of hidden layers `(64, 32)`), Gaussian ensemble spread `mean ± z * std`, and split-conformal calibration (`conformal_margin`) on held-out calibration groups.
   - Keep `CURRENT_BUNDLE_FORMAT = 5` because `MlpEnsembleEstimator` satisfies the exact `.predict(features) -> (point, lower, upper)` and `.margin` protocol consumed by `predictor.py`.
   - Add `GET /api/v1/surrogate/models/{model_id}/export?format=csv|json`.

4. **Optional High-Altitude Barometric Pressure Correction & Gagge Benchmark Export**:
   - Add `account_for_elevation_pressure: bool = False` to `EnvironmentAssumptions`, omitted during serialization when `False` so every default ERA5 request hash, parameter fingerprint, and stored Surrogate/Atlas context hash stays byte-identical.
   - Add optional `atmospheric_pressure_pa: float | None = None` (`30000..110000 Pa`) to `EnvironmentInput`.
   - When enabled in weather-driven runs, derive barometric pressure from `city.elevation_m` using the ISA troposphere relation $P(z) = 101325 (1 - 2.25577 \times 10^{-5} z)^{5.25588}$, scale convective heat transfer by $(P / P_0)^{0.55}$, scale the psychrometric Lewis relation by $\text{LR}(P) = \text{LR}_0 (P_0 / P)$, and scale intrinsic porous clothing evaporative resistance by $(P / P_0)$ following Nishi & Gagge (1977).
   - Add client-side UTF-8 BOM CSV and JSON export actions to `/benchmarks/gagge`.

## Consequences

- **Zero Breaking Changes**: `MODEL_VERSION = "0.11.0"`, `MODEL_PARAMETER_SET_VERSION = "6.0.0"`, `test_golden_dubai_2h.py`, and all 59 stored Surrogate/Atlas SHA-256 hashes remain completely invariant when `account_for_elevation_pressure` is `False` (default) and `regressor_type` is `"gradient_boosting"` (default).
- **Complete `sysetm_requirement.md` Coverage**: Every functional, physical, machine-learning, export, and closed-loop demonstration requirement in `sysetm_requirement.md` §§1–6 is now operable end-to-end from the Web UI.

```

### File: `backend/docs/decisions/0026-threshold-enforced-surrogate-fallback-reanalysis-longwave-weather-explorer-and-preset-fidelity.md`
```markdown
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

```

### File: `backend/docs/decisions/0027-trusted-prediction-surrogate-live-weather-refresh-and-global-closed-loop.md`
```markdown
# ADR 0027: Persisted Prediction-Accepted Multi-City Surrogates, Hypobaric & Temporal Surrogate Alignment, Live Weather Cache Refresh, and Universal Global Closed-Loop Handoffs

- **Status**: Accepted
- **Date**: 2026-12-15
- **Stage**: 27

## Context

Following Stage 26, a full code-level and PostgreSQL empirical audit against `sysetm_requirement.md` (§§1–6) identified nine remaining functional, closed-loop, and empirical validation gaps across three categories:

1. **Machine-Learning Surrogate Pipeline & Empirical Acceptance (§4.5, §5.5, §6)**:
   - **A1 — Zero Persisted `accepted = True` (`prediction`) Surrogates in PostgreSQL**: Across all 24 previously stored `SurrogateModel` rows, `0/24` passed the strict per-day `prediction` acceptance gate (`mean_skin_cooling_c` MAE `<= 0.05 °C`, `mean_core_cooling_c` MAE `<= 0.03 °C`, `skin_excess_degree_hours` MAE `<= 0.10 °C·h`, conformal interval coverage `>= 0.75` on `leave_one_city` and `leave_one_season`), and `0/24` empirically persisted a real multi-city `mlp_ensemble` validation report. Consequently, every interactive `/surrogate/sweep` fell back to 42 live numerical ODE evaluations (~`3–8 s`) rather than achieving millisecond trusted surrogate sweeps. In addition, `HistGradientBoostingRegressor` minimized L2 squared error while acceptance gates evaluate L1 MAE, and `inference.py` trusted single-year models even when queried on `unvalidated_extrapolation` years.
   - **A2 — Missing Hypobaric Barometric Pressure Feature in High-Altitude Surrogate Contexts (§1, §4.2, §4.5)**: Stage 25 added `EnvironmentAssumptions.account_for_elevation_pressure` to the physics solver (scaling convection by $(P/P_0)^{0.55}$ and evaporative Lewis ratio by $P_0/P$, e.g., Lhasa `3650 m` at `64.5 kPa`), but `WEATHER_FEATURES` in `app/services/surrogate/features.py` did not expose mean barometric pressure to multi-city surrogates trained under hypobaric assumptions.
   - **A3 — Missing Target Subset & Estimator Hyperparameter Controls on `/surrogate` (§4.5)**: The `/surrogate` training UI did not expose target subset selection (`4 Default Targets` vs `3 Climate Atlas Targets`) or GBDT/MLP hyperparameters (`point_loss`, `max_leaf_nodes`, `min_samples_leaf`, `max_iter`, `learning_rate`, `lower_quantile`, `upper_quantile`, `mlp_hidden_layers`, `mlp_ensemble_size`).

2. **Meteorological Data Pipeline & Scheduled Refresh Fidelity (§4.1, §4.3)**:
   - **B4 — Cached Payload Immutability Blocking Near-Real-Time Updates**: `request_cached_payload` unconditionally returned existing JSON cache files without a `force_refresh` overwrite path, preventing `POST /api/v1/weather/refresh` (`recent_7d`) from updating today's evolving `open_meteo_forecast` NWP series once cached earlier in the day.
   - **B5 — Static Celery Beat Schedule Interval & Archive-Only Periodic Task**: `celery_app.conf.beat_schedule` froze `settings.WEATHER_REFRESH_INTERVAL_SECONDS` at worker startup (ignoring runtime `PUT /api/v1/weather/refresh-config` interval overrides until restart), and `refresh_recent_weather` only warmed `latest_complete_month` rather than refreshing `recent_7d` for zero-latency forecast sources.
   - **B6 — 7-Day (`10,080`-Minute) Cap on `/weather/history` & Export**: `/api/v1/weather/history` and `/api/v1/weather/history/export` capped `duration_minutes` at `10080`, preventing researchers from exporting multi-month or annual (`8,760`-hour) standardized hourly meteorological series directly from `/weather`.

3. **Global Closed-Loop Handoffs, Home Atlas Optical Guard, & Robustness Coverage (§2, §4.2, §4.4, §6)**:
   - **C7 — Silent Home `/` Climate Atlas Optical Mismatch**: Stored Climate Atlases (e.g., `S22-A1`, 2-variable broadband `(solar_reflectance, infrared_emissivity)` at fixed `0.45 clo`) silently displayed broadband opaque-fabric predictions even when the user loaded IR-transparent NanoPE (`tau_IR = 0.80`), selective `8-13 um` emitters, asymmetric two-zone garments, or custom `clo` / $R_{\text{e,cl}}$ values unmodeled by the Atlas.
   - **C8 — Incomplete Closed-Loop Handoff into `/global-analysis`**: Candidate materials from Home `/`, `/optimizations/[id]`, `/surrogate/sweep`, `/surrogate/screenings/[id]`, and `/robustness/[id]` linked to 2-hour `/simulations/weather` runs, but lacked 1-click closed-loop handoff into `/global-analysis` multi-city climate-adaptation batches (and `/global-analysis` lacked the `>= 1000 m` ISA plateau pressure assist banner).
   - **C9 — Missing Stage 25–26 Physics Variants & Custom Overrides in `/robustness/new`**: `VARIANT_PRESETS` lacked presets for `reanalysis_longwave` (`ceres-longwave`) and `account_for_elevation_pressure` (`elevation-pressure`), and `/robustness/new` did not allow constructing custom `EnvironmentAssumptions` variants in the browser.

## Decision

1. **L1 Point-Loss GBDT, Optimized Multi-City `mlp_ensemble`, Persisted `accepted = True` Surrogate, & Temporal Extrapolation Fallback**:
   - Extend `SurrogateTrainingCreate` with `point_loss: Literal["squared_error", "absolute_error"] = "squared_error"` (defaulting to `"squared_error"` for backward compatibility) and `ATLAS_CORE_TARGETS = ("mean_skin_cooling_c", "mean_core_cooling_c", "skin_excess_degree_hours")`.
   - Optimize `MlpEnsembleEstimator` training for larger datasets (`solver == "adam"`) with bounded mini-batches (`batch_size <= 1024`) and validation early stopping (`early_stopping=True`, `n_iter_no_change=15`), and record `training_years` inside saved model bundles (`CURRENT_BUNDLE_FORMAT = 5` backward-compatible).
   - Compute `temporal_status` prior to `predict_from_weather` in `app/services/surrogate/inference.py` and define `trusted_model = accepted and not stale and (temporal_status_value != "unvalidated_extrapolation")`, enforcing automatic numerical physics fallback whenever a single-year surrogate is queried on an unvalidated weather year (`physics_fallback=True`).
   - Persist empirical multi-city models in PostgreSQL and `backend/data/surrogate/models/` without relaxing `DEFAULT_MAE_THRESHOLDS["mean_skin_cooling_c"] = 0.05` (`0.05 °C`) or modifying `MODEL_VERSION = "0.11.0"`:
     - `S27-M7-selective-MLP-ensemble` (`mlp_ensemble`, `5 x MLP [64, 32]`, `0.05–0.95` conformal interval, `regime_informed`, `anchored_residual` on 8-city × 4-season dataset `0e2dd735-23e8-4f90-82eb-b2aa778280c5`), achieving `accepted = True` across `['prediction', 'ranking', 'aggregate']` and serving as the default auto-resolved model for `resolve_model(session, None)`.
     - `S27-M7-D1-GBDT-L1` (`gradient_boosting` with `point_loss="absolute_error"` on 16-city dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`).

2. **Hash-Invariant Conditional Hypobaric Surrogate Feature (`atmospheric_pressure_mean_pa`)**:
   - Add `PRESSURE_FEATURE = "atmospheric_pressure_mean_pa"` and `weather_feature_names(assumptions)` in `app/services/surrogate/features.py`.
   - Append `atmospheric_pressure_mean_pa` to surrogate dataset generation, context tables, feature matrices, and domain feature ranges **if and only if** `assumptions.account_for_elevation_pressure is True`. When `account_for_elevation_pressure` is `False` (default), `weather_feature_names` equals the 15-column `WEATHER_FEATURES` tuple, preserving 100% SHA-256 hash and bundle compatibility across all 59 pre-existing Surrogate and Climate Atlas rows.

3. **Live `force_refresh` Weather Cache Overwrite, Dynamic Beat Cadence, & Annual (`8,760`-Hour) History Export**:
   - Add keyword-only `force_refresh: bool = False` through `request_cached_payload`, `request_open_meteo`, `get_historical_weather_range`, and `get_historical_weather` (re-downloading and atomically overwriting cached JSON + `.meta.json` sidecar payloads when `True`), and add `force_overwrite: bool = True` to `WeatherRefreshCreate` (`POST /api/v1/weather/refresh`).
   - Poll Celery Beat `weather.refresh_recent` at `min(settings.WEATHER_REFRESH_INTERVAL_SECONDS, WEATHER_BEAT_POLL_SECONDS)` (`<= 300 s`) and track `last_scheduled_refresh_at` in `weather_refresh_state.json` via `execute_scheduled_refresh`, dynamically honoring runtime `PUT /api/v1/weather/refresh-config` interval changes without worker restarts and refreshing `recent_7d` (`force_refresh=True`) for zero-latency sources (`latency_days == 0`) alongside `latest_complete_month` for historical archives.
   - Raise `/api/v1/weather/history` and `/api/v1/weather/history/export` `duration_minutes` upper bound to `MAX_WEATHER_HISTORY_MINUTES = 527040` (`366` days), adding `24 Hours` / `7 Days` / `30 Days` / `365 Days` explorer presets with a 200-row DOM preview cap and full CSV/JSON download on `/weather`.

4. **Home `/` Climate Atlas Optical Mismatch Guard, Universal `/global-analysis` Closed-Loop Handoffs, & Robustness Extensions**:
   - Fetch the active Atlas's full `SurrogateAtlasDetailResponse` (`model_context`) on `/` and detect `unmodeledAtlasDifferences` whenever the selected preset or slider design uses optical/thermal parameters unmodeled by the Atlas (`tau_IR`, `tau_sol`, selective `8-13 um` window emissivity, two-zone `eps_ground`, `clo`, or $R_{\text{e,cl}}$), displaying an explicit scientific mismatch guard banner rather than silently presenting broadband opaque Atlas values as NanoPE or selective-emitter predictions.
   - Support closed-loop material handoffs into `/global-analysis` from `/` (`?material_mode=custom&...`), `/optimizations/[id]` (`?optimization=...`), `/surrogate/sweep` (`?material_mode=custom&...`), `/surrogate/screenings/[id]` (`?screening=...`), and `/robustness/[id]` (`?robustness=...`), plus an interactive `>= 1000 m` high-altitude ISA pressure assist banner on `/global-analysis`.
   - Add `"ceres-longwave"` (`weather_source="nasa_power"`, `sky_temperature_method="reanalysis_longwave"`) and `"elevation-pressure"` (`account_for_elevation_pressure=True`) to `VARIANT_PRESETS` (`12` total presets) and add a Custom Environment Assumption Variant builder on `/robustness/new`.

## Empirical Verification (`docs/acceptance/stage-27/metrics.json`)

- **`AE0` (Hash Invariance Audit)**: All `61` stored rows in PostgreSQL (`23` Surrogate Datasets, `26` Surrogate Models, `12` Climate Atlases) passed `MODEL_VERSION == "0.11.0"`, `parameter_fingerprint`, `context_sha256`, and `SUPPORTED_BUNDLE_FORMATS` verification with `0` mismatches (`test_golden_dubai_2h.py` invariant).
- **`AE1` (Persisted `accepted = True` Multi-City `mlp_ensemble` & L1 GBDT)**:
  - `S27-M7-selective-MLP-ensemble` (`69b397b1-9c70-4349-9cc3-722e3061060e`, `5 x MLP [64, 32]`, `0.05–0.95` conformal interval on `0e2dd735-23e8-4f90-82eb-b2aa778280c5`) passed all three acceptance tiers (`accepted = True`, `uses = ['prediction', 'ranking', 'aggregate']`) under the unmodified `0.05 °C` skin-cooling MAE threshold (`leave_one_city` skin MAE `0.0329 °C`, core MAE `0.0130 °C`, excess-degree-hours MAE `0.0493 °C·h`; `leave_one_season` skin MAE `0.0363 °C`, core MAE `0.0134 °C`, excess-degree-hours MAE `0.0585 °C·h`).
  - `S27-M7-D1-GBDT-L1` (`96f8aebd-6a50-47d2-b7b1-8c83011279c8`, `point_loss = "absolute_error"` on 16-city 4-variable dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`) persisted with `uses = ['ranking', 'aggregate']` (`leave_one_city` skin MAE `0.0661 °C`).
- **`AE2` (Millisecond Trusted Sweep & Temporal Extrapolation Fallback)**: `resolve_model(session, None)` auto-selected `S27-M7-selective-MLP-ensemble` (`accepted = True`); a 42-point in-domain interactive sweep executed in `11.21 ms` vs `3,546.28 ms` for 42 numerical physics evaluations (`316.3x` speedup, `0` physics fallback runs in-domain), while querying an `unvalidated_extrapolation` year (`2025` vs `[2023]`) automatically enforced `42/42` numerical physics fallback evaluations.
- **`AE3` (Conditional Hypobaric Surrogate Feature & Robustness Presets)**: Verified `atmospheric_pressure_mean_pa = 64504.14 Pa` for Lhasa (`3650 m`) vs `101132.94 Pa` for Dubai (`12 m`) when `account_for_elevation_pressure = True`, omission when `False`, and `12` built-in robustness presets (`ceres-longwave`, `elevation-pressure`).
- **`AE4` (Live `force_refresh` Cache Overwrite, Dynamic Beat Cadence, & Annual CSV Export)**: Verified `force_refresh=True` payload overwrite (`v1 -> v2`), runtime Beat schedule cadence transitions (`[true, false, true]`) without restart, and `8,760`-row (`365`-day) standardized hourly weather CSV export.

## Consequences

- Every core functional, physical, weather-pipeline, ML validation, raw-export, and closed-loop design requirement in `sysetm_requirement.md` (§§1–6) is now satisfied both in code and empirically in PostgreSQL without altering `MODEL_VERSION = "0.11.0"`, `MODEL_PARAMETER_SET_VERSION = "6.0.0"`, `DEFAULT_MAE_THRESHOLDS`, or any pre-existing SHA-256 hash.

```

### File: `backend/docs/decisions/0028-full-optics-multiyear-surrogate-cache-slicing-multicity-optimization-and-dynamic-physics.md`
```markdown
# ADR 0028: Full-Architecture Multi-Year 16-City Surrogate & Atlas, Weather Cache Superset Slicing, Multi-City SET* Inverse Optimization, and Dynamic High-Order Physics

- **Status**: Accepted (Stage 28)
- **Date**: 2026-12-15
- **Supersedes / Extends**: ADR 0011, ADR 0016, ADR 0018, ADR 0019, ADR 0022, ADR 0024, ADR 0025, ADR 0026, ADR 0027

## Context

Following Stage 27 (`ADR 0027`), an end-to-end requirement audit against `sysetm_requirement.md` identified five final scientific, empirical, and workflow closure targets:

1. **Empirical Full-Architecture Multi-Year 16-City Surrogate & Climate Atlas**:
   The only previously accepted surrogate model (`S27-M7-selective-MLP-ensemble`) covered 8 cities (excluding Lhasa `3650 m`), a single year (`[2023]`), and 3 optical variables (`solar_reflectance`, `infrared_emissivity_window`, `infrared_emissivity_outside_window`), causing IR-transparent (`nanope-ir-transparent`, `tau_IR = 0.80`), asymmetric two-zone (`eps_ground = 0.18`), and custom `clo` / `Re,cl` presets to hit domain or architecture warnings on Home `/` and forcing temporal extrapolation fallback on non-2023 years.
2. **Weather Cache Superset Slicing, Cross-Year Southern Hemisphere Seasons, & Full-Year Reanalysis Comparison**:
   Sub-window weather queries (`2 h` or single-day windows) previously missed existing covering monthly cache files because cache filenames hashed `(start_date, end_date)` directly. In addition, `GlobalBatchCreate` required `start_month <= end_month` (preventing contiguous Southern Hemisphere `Dec–Feb` summer batches), and `WeatherComparisonCreate` capped reanalysis agreement checks at `62` days.
3. **Multi-City Joint Inverse Optimization & `SET*` Comfort Objectives**:
   Differential Evolution inverse design previously accepted only a single `city_id` and 9 skin/core thermal metrics, preventing multi-climate trade-off optimization (e.g., hot-humid Guangzhou + hot-arid Dubai + plateau Lhasa) and direct optimization or constraint enforcement on transient Standard Effective Temperature (`SET*`).
4. **Opt-In High-Order Dynamic Physics & Plateau UV Spectral Weighting**:
   Projected solar area `f_p` and clothing thermal/evaporative resistances `I_cl`, `R_{e,cl}` were static constants during exposure, and ASTM G173-03 AM1.5G spectral derivation did not offer high-altitude Rayleigh UV enhancement (`3650 m`).
5. **1-Step Spectral Material `v1` Creation, 16-Simulation Comparison, & Home Dynamic Trajectory Workbench**:
   Creating a spectrally derived material previously required saving a placeholder `v1` before uploading CSV spectra to create `v2`; `/simulations/compare` capped comparisons at `6` jobs (below the 16-city matrix size); and Home `/` lacked interactive advanced optical sliders and 2-hour transient trajectory plots.

## Decisions

### 1. Strict Hash & Golden-Case Invariance for Opt-In Extensions
- `MODEL_VERSION = "0.11.0"` and `MODEL_PARAMETER_SET_VERSION = "6.0.0"` remain unchanged.
- `EnvironmentAssumptions` adds `account_for_solar_altitude: bool = False` and `account_for_clothing_pumping: bool = False`; both are omitted by `_omit_default_optional_assumptions` when `False`.
- `OptimizationCreate` omits `city_ids` and `city_aggregation` when targeting a single city, and `AtlasCreate` omits `include_custom_sites` when `False`.
- `ANCHOR_COLUMNS` preserves the 9 classic columns for backward compatibility with all pre-Stage-28 Parquet datasets, while `ANCHOR_FRAME_COLUMNS` writes all 12 metric anchors (including `SET*`) on new datasets and `anchor_columns_for(feature_set, targets)` conditionally includes `SET*` anchors only when requested in `targets`.
- Result: **zero** hash, fingerprint, or `context_sha256` drift across all previously persisted PostgreSQL rows and 100% golden-case reproducibility.

### 2. Persisted 16-City × 3-Year × 8-Variable MLP Ensemble & Global Climate Atlas
- Persisted `S28-D7-16city-3yr-full-optics` across all **16 built-in cities** (including Lhasa `3650 m` with `account_for_elevation_pressure = True`), **3 weather years** (`[2019, 2021, 2023]`), **12 months** (`1..12`), and **8 decision variables** (`solar_reflectance`, `solar_transmittance`, `infrared_emissivity_window`, `infrared_emissivity_outside_window`, `infrared_transmittance`, `infrared_emissivity_ground_facing`, `clothing_insulation_clo`, `evaporative_resistance_m2pa_w`).
- Trained and persisted `S28-M8-16city-3yr-full-MLP-ensemble` (`MlpEnsembleEstimator`, `[96, 48]`, 5-member bootstrap ReLU ensemble, `regime_informed` + `anchored_residual`), passing `accepted = True` (`['prediction', 'ranking', 'aggregate']`) across `leave_one_city`, `leave_one_season`, and `leave_one_year` under the unmodified `0.05 °C` skin-cooling MAE threshold, plus `mean_set_cooling_c`.
- Built and persisted 16-city annual Climate Atlas `S28-A3-16city-full-optics-atlas`, unblocking trusted millisecond queries across all 8 built-in literature presets without optical truncation warnings.

### 3. Weather Cache Superset Slicing, Cross-Year Seasons, & 366-Day Source Comparison
- `weather_catalog.py` records site coordinates and exposes `find_covering_cached_payloads` and `evict_overlapping_subwindow_caches`.
- `get_historical_weather_range` slices sub-windows directly from covering cached monthly/7-day payloads (`from_cache = True`, 0 network calls) when exact keys miss, and evicts overlapping sub-window caches on `force_refresh = True`.
- `GlobalBatchCreate` and `ordered_year_months` support `start_month > end_month` cross-year spans (`year` -> `year + 1`), and `MAX_COMPARISON_DAYS` is raised to `366`.

### 4. Multi-City Joint Inverse Design (`mean` / `worst_case`) & `SET*` Comfort Metrics
- Added `mean_set_temperature_c`, `peak_set_temperature_c`, and `mean_set_cooling_c` to `MetricName`, `ObjectiveName`, `EvaluationMetrics`, `METRIC_SCALES`, and `DEFAULT_MAE_THRESHOLDS`.
- Added `city_ids` (up to 8 cities) and `city_aggregation: Literal["mean", "worst_case"]` to `OptimizationCreate`, computing per-city `EvaluationMetrics` (`per_city_metrics` on `CandidateEvaluation`) and minimax/maximin worst-case guarantees across climates.

### 5. Opt-In Dynamic Solar Altitude, Clothing Pumping, Plateau UV, & UX Closures
- `solar_position.py`: Spencer (1971) solar altitude angle and ASHRAE 55-2020 Table C-1 posture-dependent `f_p(\beta)`.
- `clothing.py`: ISO 9920:2007 dynamic walking and wind pumping reductions for `I_cl` and `R_{e,cl}`.
- `solar_spectrum.py`: Rayleigh air-mass atmospheric UV enhancement for elevated sites (`elevation_m`, e.g., Lhasa `3650 m`).
- `POST /api/v1/materials/derive-spectra` + `MaterialCreate.initial_spectra` + `MaterialVersionCreate.copy_spectra_from_version_id` for 1-step spectral `v1` creation; `MAX_COMPARED_SIMULATIONS = 16` with `rc_thermal_discomfort` & `control_core_temperature_c`; and Home `/` collapsible Advanced Optical Architecture sliders + 4-Climate 2-Hour Plotly Dynamic Trajectory Chart.

```

### File: `backend/docs/decisions/0029-system-requirement-closure-set-atlas-2d-sweep-and-calibration.md`
```markdown
# ADR 0029: System Requirement Full Closure — Cross-Year Seasonal UX & Atlases, `SET*` Global/Atlas Comfort Analytics, 2D Contour Surrogate Sweeps, Multi-City Equal-Weight Surrogate Alignment, High-Order Dynamic Scene Controls & Experimental CSV Calibration Overlay

- **Status**: Accepted
- **Date**: 2026-12-16
- **Stage**: 29

## Context

Following Stage 28 (`ADR 0028`), an end-to-end requirement audit against `sysetm_requirement.md` identified six remaining engineering and scientific refinements needed to achieve complete closure across every workflow (with bilingual UI explicitly excluded by stakeholder decision in favor of a unified academic English interface):

1. **Cross-Year Seasonal Timeline & Navigation Polish**:
   - Stage 28 enabled cross-year Southern Hemisphere seasonal global batches (`start_month > end_month`, e.g., `Dec–Feb` summer), but `frontend/src/lib/checkpoint-cells.ts` still evaluated `month < startMonth || month > endMonth` (marking all 12 months `"outside"` when `startMonth = 12, endMonth = 2`) and `global-analysis/[batchId]` computed `endMonth - startMonth + 1` (`-9` months).
   - `NavBar.tsx` pointed its brand logo to `/simulations/weather` rather than `/` (leaving the Home Fast Closed-Loop Workbench unreachable from the top header), and `navigation.ts` still referenced `"2-6"` instead of `"2-16"` curves.
2. **Surrogate Peak `SET*` Aggregation & Multi-City Equal-Weight Surrogate Alignment**:
   - `surrogate/screening.py::MAX_AGGREGATED` included `peak_skin_temperature_c` and `peak_core_temperature_c` but omitted `peak_set_temperature_c`, causing `Accumulator` to take a day-weighted mean rather than the maximum across sample days.
   - `optimization/surrogate_assist.py::SurrogateMetricModel` pooled sample-day weights across cities in multi-city mode rather than computing per-city weighted means first and combining equally across cities (`mean` or `worst_case`), diverging slightly from `optimization/metrics.py::aggregate_city_metrics` whenever one city had skipped sample days.
   - Frontend closed-loop handoffs from multi-city inverse-design / robustness runs collapsed to `[city_id]` instead of pre-populating multi-city batch simulation mode (`batch_cities`) and preserving cross-year month spans (`inferContiguousMonthSpan`).
3. **`SET*` Comfort Analytics in Global Batches & Climate Atlases + Cross-Year Atlases & JSON Export**:
   - Although transient two-node simulations (`TimeSeriesPoint.set_temperature_c`) and `S28-M8` (`mean_set_cooling_c`) already modeled ASHRAE 55 two-node Standard Effective Temperature (`SET*`), global batch adaptation summaries (`DailyAdaptationResult`, `MonthlyAdaptationResult`, `CityClimateAdaptationSummary`, GeoJSON/CSV/ZIP exports, and `batch_comparison.py`) and Climate Atlas queries (`AtlasCityPrediction`, `AtlasMaterialSummary`) did not yet expose `SET*` reduction (`°C`).
   - `AtlasCreate` still forbade `start_month > end_month` and only offered CSV export (`/query/export`).
4. **Literature Presets / Material Library Quick-Load & 2D Contour / Heatmap Parameter Sweep**:
   - `/surrogate/atlases/[atlasId]` and `/surrogate/sweep` lacked 1-click loading from the 8 built-in Literature Presets and saved Material Library versions, and `/surrogate/sweep` only offered 1D (`41`-point) line sweeps rather than 2D iso-contour / heatmap sweeps across arbitrary `(X, Y)` optical/thermal parameter pairs.
5. **High-Order Dynamic Scene Controls**:
   - `EnvironmentInputFields` (`/simulations/new` and `/benchmarks/gagge`) and the Home `/` 4-Climate ODE Preview did not yet expose `solar_altitude_deg` (`f_p(γ)`) or `account_for_clothing_pumping` (`ISO 9920`).
6. **Optional External Experimental / Thermal-Manikin CSV Calibration (`sysetm_requirement.md` §6)**:
   - Section 6 notes that while delivery does not depend on proprietary experimental measurements, future measured data may serve as calibration input. Providing a purely optional client-side time-series CSV overlay and bias/MAE/RMSE calibration panel fulfills this extension path without introducing any external data dependency.

## Decisions

1. **Zero-DDL Persistence & Strict Hash Invariance**:
   - `MODEL_VERSION` (`"0.11.0"`), `MODEL_PARAMETER_SET_VERSION` (`"6.0.0"`), `GlobalBatchCreate`, and `SurrogateDatasetCreate` canonical JSON hashes remain untouched.
   - City-level `annual_average_set_improvement_c` and `set_improvement_p50_c / p90_c / p95_c` are persisted inside `GlobalCityResult.analytics_json` (`JSONB`) and deserialized as optional fields (`None` on pre-Stage-29 rows and checkpoints), requiring **zero PostgreSQL DDL migrations** and preserving 100% of stored datasets, models (`S28-M8`), atlases (`S28-A3`), and checkpoints.
2. **Surrogate Peak & Multi-City Isomorphism**:
   - `MAX_AGGREGATED` now includes `"peak_set_temperature_c"`.
   - `SurrogateMetricModel` aggregates per city first and combines across cities via `aggregate_city_triples(..., mode=request.city_aggregation)` (`mean` equal-city-weight average with `max` for peaks, or `worst_case` `min`/`max`), matching `aggregate_city_metrics` identically.
3. **Cross-Year (`start_month > end_month`) Climate Atlases & `SET*` Atlas Queries**:
   - `AtlasCreate` permits `start_month > end_month` (requiring `year < 2100`), exposing `ordered_year_months` (`[(year, start..12), (year+1, 1..end)]`) and `spanned_years`, passed through `SampleWindowSpec.year_months` so cross-year Atlases and their physics verification batches share identical calendar dates and day weights (including leap-year Februaries).
   - `span_temporal_status` enforces conservative `ADR 0019 / 0020` temporal governance across all years spanned by a cross-year Atlas.
   - `query_atlas` computes `annual_mean_set_cooling_c` whenever the underlying surrogate model predicts `mean_set_cooling_c` (immediately active on `S28-A3` / `S28-M8` without rebuilding!), and `POST /api/v1/surrogate/atlases/{id}/query/export?format=csv|json` supports both CSV and structured JSON export.
4. **2D Contour / Heatmap Parameter Sweep with Domain-Gated Resolution**:
   - `/surrogate/sweep` supports both `1D Curve (41 pts)` and `2D Contour / Heatmap` (`21 × 21 = 441` points `<= 500` for millisecond trusted surrogate evaluation, automatically stepping down to `7 × 7 = 49` points `<= 64 = PHYSICS_LIMIT_PER_REQUEST` when authoritative ODE physics fallback is required), masking physically impossible optical cells (`ρ_sol + τ_sol > 1` or `ε_ir + τ_ir > 1`) as `null`.
5. **High-Order Scene Controls & Optional Experimental CSV Calibration Overlay**:
   - `EnvironmentInputFields` exposes optional `solar_altitude_deg` (`0–90°`) and `account_for_clothing_pumping`, and the Home 4-Climate Preview offers opt-in dynamic solar-altitude and clothing-pumping toggles (defaulting to `false` to preserve baseline Atlas parity).
   - `ExperimentalOverlayPanel` (`lib/experimental-overlay.ts`) is embedded as a collapsible optional tool on `/simulations/[jobId]`, `/simulations/new`, and `/benchmarks/gagge`, computing interpolated `MAE`, `RMSE`, `Mean Bias (Sim − Exp)`, `Bias-Corrected RMSE`, and `Pearson r` with constant-offset trajectory preview and CSV report export.

## Consequences

- Every functional, physical, inverse-design, surrogate, global-atlas, and future-calibration clause in `sysetm_requirement.md` is closed end-to-end while keeping all 65+ persisted PostgreSQL surrogate artifacts hash-valid and current.

```

### File: `backend/docs/decisions/0030-optical-simplex-sampling-material-domain-and-precision-closure.md`
```markdown
# ADR 0030: Optical-Simplex Sobol Sampling, Material-Space Domain Gating, 8-Variable & Cross-Year Multi-City Parity, Multi-Metric Global Map, and Paired-$\Delta T$ Calibration

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 30

## Context

Following Stage 29 (`ADR 0029`), all primary functional chapters in `sysetm_requirement.md` (§1–§6) were operational. A post-Stage-29 numerical and cross-module audit identified five remaining precision and consistency seams:

1. **8D Optical-Simplex Sampling Starvation & Material-Space Domain Blindness (§4.5)**:
   - Standard hypercube scrambled Sobol sampling (`sampling_strategy = "sobol"`) draws uniformly in $[L, U]^d$ and discards garments violating $\rho_{\text{sol}} + \tau_{\text{sol}} \le 1$ or $\max(\varepsilon_w, \varepsilon_{\text{out}}, \varepsilon_g) + \tau_{\text{IR}} \le 1$.
   - In 8D (`ε_w, ε_out, ε_g ∈ [0.10, 0.98]`, `τ_IR ∈ [0.0, 0.85]`), the acceptance volume for IR-transparent **NanoPE** ($\tau_{\text{IR}} \ge 0.70$, requiring all three band/zone emissivities $\le 0.30$) is $< 1\%$, starving the corner on $N = 128$–$512$ Sobol draws while wasting $> 45\%$ of draws to rejection.
   - `domain.py::ContextDomain` checked kNN distance only over weather/anchor context features while checking material parameters solely via 1D marginal bounds (`box_mask`), marking starved 8D simplex corners as `within_domain = True` instead of triggering authoritative two-node ODE fallback.
2. **8-Variable Inverse Design, Multi-City Screening Aggregation, & Cross-Year Seasonal Windows (§4.4 & §4.5)**:
   - `OptimizationCreate.variables` capped decision variables at `6` even though 8D surrogate datasets and models support all `8` optical/thermal/evaporative parameters simultaneously.
   - `ScreeningCreate` pooled `weight_days` flatly across cities instead of supporting equal-city-weight `"mean"` and `"worst_case"` multi-city aggregation (with per-city candidate breakdowns), and neither `OptimizationCreate` nor `ScreeningCreate` supported contiguous cross-year Austral windows (`Dec -> Feb`).
3. **Global Batch Adaptation Map Multi-Metric Visualization & Atlas `SET*` Physics Verification (§4.3 & §4.5)**:
   - `GlobalAdaptationMap` hardcoded circle size and color exclusively to `climate_adaptation_rate_percent`, and `atlas.py::compare_with_batch` omitted `annual_mean_set_cooling_c` vs `annual_average_set_improvement_c` in Atlas-to-Global-Batch verification tables.
4. **Paired Cooling-Difference ($\Delta T = T_{\text{control}} - T_{\text{rc}}$) & Multi-Run Comparison Calibration (§6)**:
   - `ExperimentalOverlayPanel` supported single-garment absolute trajectories (`T_sk, T_cr, SET*`) on single runs/benchmarks, lacking direct paired cooling-depression calibration ($\Delta T_{\text{exp}}(t)$ vs $\Delta T_{\text{sim}}(t)$) and mounting on `/simulations/compare`.
5. **Contract, Metric Dictionary, README, & Cross-Platform Build Sync (§5.6)**:
   - `docs/metrics.md`, `README.md`, `api-contract.json`, and `frontend/package.json` (`next build --webpack` for Windows PostCSS stability) required synchronization through Stage 30.

## Decisions

1. **Opt-In Optical-Simplex Reparameterized Sobol Sampling (`sampling_strategy = "sobol_simplex"`)**:
   - Added `sampling_strategy: Literal["sobol", "sobol_simplex"] = "sobol"` to `SurrogateDatasetCreate` (excluded from `CONTEXT_FIELDS` so `context_sha256` of every existing dataset and trained model remains invariant) and optional `sampling_strategy` override on `ScreeningCreate`.
   - `"sobol_simplex"` maps scrambled Sobol unit draws onto the coupled shortwave ($\rho_{\text{sol}} + \tau_{\text{sol}} \le 1$) and longwave ($\max_k \varepsilon_k + \tau_{\text{IR}} \le 1$) optical simplexes via deterministic boundary-enriched piecewise-linear conditioning (`OPAQUE_IR_BOUNDARY_ATOM = 0.20`, `OPAQUE_SOLAR_BOUNDARY_ATOM = 0.15`), yielding `0%` rejection waste, ~20% exact opaque-textile coverage ($\tau_{\text{IR}} = 0$), and dense high-$\tau_{\text{IR}}$ NanoPE coverage ($\tau_{\text{IR}} \in [0.70, 0.85]$).
2. **Joint Material-Space Nearest-Neighbor Domain Gate (`fit_material_domain` & `MATERIAL_DISTANCE`)**:
   - Added `fit_material_domain` (`domain.py`) calibrated from leave-one-out `k=2` nearest-neighbor spacing (`quantile = 0.95`, `margin = 1.15`) across distinct training materials (`material_index`), persisted in `bundle["material_domain"]` (returning `None` on pre-Stage-30 bundles for seamless backward compatibility).
   - Queries exceeding `material_domain.threshold` append `"material_distance"` to `out_of_domain_features`, triggering automatic two-node physics ODE fallback in `predict_from_weather` and marking Atlas city predictions as `source = "physics_required"`.
3. **8-Variable Optimization, Multi-City (`mean` / `worst_case`) Screening, & Contiguous `cross_year` Windows**:
   - Raised `MAX_OPTIMIZATION_VARIABLES` from `6` to `8` across `OptimizationCreate` and `/optimizations/new`.
   - Added `resolve_season_year_months` and opt-in `cross_year: bool = False` (omitted when `False` in `OptimizationCreate` serialization) to `OptimizationCreate` and `ScreeningCreate`, evaluating late-year months in `year` and early-year months in `year + 1` with `span_temporal_status` governance.
   - Upgraded `run_screening` and `export_screening_csv` to aggregate per-city `Accumulator` triples via `aggregate_city_triples(..., mode=request.city_aggregation)` (`"mean"` or `"worst_case"`) and expose `per_city_surrogate` & `per_city_physics` on `ScreeningCandidate`.
4. **5-Metric Global Adaptation Map & Atlas `SET*` Verification Row**:
   - Upgraded `GlobalAdaptationMap` with real-time MapLibre paint switching across `Adaptation Rate (%)`, `Mean Skin Cooling (°C)`, `Mean SET* Reduction (°C)`, `Skin °C·h Avoided`, and `Effective Cooling Hours (h)`, dynamic legends, and enriched city popups.
   - Extended `atlas.py::compare_with_batch` to evaluate `annual_mean_set_cooling_c` against `annual_average_set_improvement_c` whenever `SET*` is modelled.
5. **Paired Cooling-Difference ($\Delta T$) Calibration & Repository Sync**:
   - Added `buildPairedCoolingSeries` and `mode: "paired_delta"` CSV parsing (direct `delta_*` / `*_cooling_c` columns or automatic `control_* − rc_*` differencing) across `/simulations/[jobId]`, `/simulations/new`, `/simulations/compare`, and `/benchmarks/gagge`.
   - Updated `frontend/package.json` (`"build": "next build --webpack"`), `docs/metrics.md`, `README.md`, and `api-contract.json`.

## Consequences

* **Positive**: Eliminates 8D optical-simplex sampling waste and silent NanoPE corner extrapolation; unifies 8-variable, multi-city (`mean` / `worst_case`), and cross-year semantics across optimization, screening, global batches, and atlases; requires zero Alembic DDL migrations and breaks zero existing SHA-256 hashes or stored artifacts.
* **Trade-offs**: Legacy pre-Stage-30 pickle bundles do not contain `bundle["material_domain"]` unless retrained, preserving deterministic reproduction of historical runs while protecting all Stage 30+ models.

```

### File: `backend/docs/decisions/0031-live-simplex-surrogate-atlas-warm-start-and-ui-polish.md`
```markdown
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

```

### File: `backend/docs/decisions/0032-two-sided-comfort-activity-schedules-and-heat-load-metrics.md`
```markdown
# ADR 0032: All-Season Two-Sided SET* Comfort & Overcooling Penalty, Piecewise Activity Schedules, and Heat-Load / Sweat / Dehydration Metrics

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 32

## Context

An audit of the Stage 31 platform against `sysetm_requirement.md` identified three P1 refinements where core modules existed in full, yet specific physical/functional aspects remained single-sided or constant:

1. **All-Season Two-Sided Comfort & Cool-Season Overcooling (`sysetm_requirement.md` §1, §4.2)**:
   - Prior metrics scored cooling improvements monotonically ("cooler is always better") and `GlobalBatchCreate` defaulted to hot-sunny exposure filtering (`T_air >= 30 °C`, `GHI >= 300 W/m²`), while the 16 built-in cities were exclusively tropical, arid, or subtropical-highland.
   - In cool seasons, overcast weather, or temperate cities, high-emissivity / IR-transparent radiative-cooling textiles can push `SET*` below the comfort zone (overcooling).
2. **Piecewise Activity & Micro-Environment Schedules (`sysetm_requirement.md` §4.2, §4.3)**:
   - `PersonInput` held a single constant `(met, walking_speed_m_s, position)` for the entire duration, preventing multi-phase real-world exposures such as commuting (`sun walk -> shaded wait -> indoor transit -> sun walk -> indoor office`) or occupational work-rest cycles.
3. **Environmental Heat-Load, Sweat-Loss, and Dehydration Metrics (`sysetm_requirement.md` §4.2, §4.4, §5.4)**:
   - Optimization objectives and constraints covered temperatures and `SET*` / threshold degree-hours, without explicit `W/m²` environmental heat-load reduction ("散熱效能 / 熱負荷") or cumulative sweat-loss / body-mass dehydration safety constraints.

## Decisions

1. **Zero-DDL Persistence, Omit-When-Default Serialization, & Bit-Identical Constant Path**:
   - `MODEL_VERSION` (`"0.11.0"`) and `model_parameters` remain untouched.
   - `PersonInput.activity_schedule` (omitted when `None`) and `comfort_band_lower_set_c = 22.2` / `comfort_band_upper_set_c = 25.6` on `GlobalBatchCreate`, `OptimizationCreate`, and `SurrogateDatasetCreate` (omitted when equal to defaults) keep every default canonical JSON payload and SHA-256 (`context_sha256`, `request_sha256`, `parameter_fingerprint`) byte-identical to Stage 31.
   - When `activity_schedule` is `None`, `two_node._integrate` executes the single-`solve_ivp` code path unchanged, producing bit-identical temperature and comfort trajectories.
2. **Two-Sided `SET*` Discomfort & Overcooling Metrics + Temperate Cities**:
   - Relative to the configurable ASHRAE `SET*` comfort band `[L, U]` (default `[22.2, 25.6] °C`), we define exact piecewise-linear integrals (`deficit_integral` + `excess_integral`):
     - `set_discomfort_degree_hours` (`DDH`): $\frac{1}{60}\int [\max(0, \text{SET*} - U) + \max(0, L - \text{SET*})]\,dt$
     - `set_cold_degree_hours` (`CDH`): $\frac{1}{60}\int \max(0, L - \text{SET*})\,dt$
     - `mean_comfort_benefit_degree_hours`: $\text{DDH}_{\text{control}} - \text{DDH}_{\text{candidate}}$
   - Global batch city rollups compute `TwoSidedComfortSummary` across **all** sampled days (independent of hot/sunny eligibility filters), storing `analytics_json["two_sided_comfort"]` (zero DDL) with `net_comfort_benefit_degree_hours`, `overcooling_degree_hours = sum_s w_s max(0, CDH_rc - CDH_ctrl)`, and `overcooling_weighted_days` (`CDH_rc - CDH_ctrl > 0.01 °C·h`).
   - Added 4 temperate / continental / Mediterranean cities (`beijing`, `london`, `melbourne`, `madrid`; 20 built-in cities total). Untrained cities automatically trigger `physics_required` domain gating on `S31-M9`.
3. **Piecewise Activity & Micro-Environment Schedules**:
   - Extended `ACTIVITY_PRESETS` to 7 presets (`seated_rest` `1.0 met`, `outdoor_labor` `4.0 met`, `jogging` `7.0 met`) and added `ActivityPhase` (`sun | shade | indoor`) plus 120-minute `commute_120` and `outdoor_work_120` templates.
   - Module-level micro-environment assumptions (outside `model_parameters`): `shade` blocks direct beam (`DNI = 0`, `GHI = DHI` or `0.2 * GHI` without split, `T_mrt = T_air`, `F_sky <= 0.2`); `indoor` sets `T_air = T_mrt = T_sky = indoor_air_temperature_c`, `RH = indoor_RH`, `GHI = 0`, `F_sky = 0`, `v_air = 0.1 m/s`.
   - `_integrate` chains per-phase `solve_ivp` integrations with continuous state handoff, a `10 s` piecewise energy-audit grid, and phase-specific `met` for `SET*` / `TSENS` / `DISC`. `GaggeBenchmarkRequest` rejects `activity_schedule` explicitly because the ASHRAE reference port assumes constant boundary conditions.
4. **Heat-Load, Regulatory Sweat-Loss, & Dehydration Metrics + Central `METRIC_DIRECTIONS`**:
   - Added `mean_environmental_heat_load_w_m2` ($Q_{\text{sol,abs}} - Q_{\text{conv}} - Q_{\text{lw}}$), `mean_heat_load_reduction_w_m2` ($\text{control} - \text{candidate}$), `mean_sweat_loss_g` ($\int \dot{m}_{\text{rsw}} A_D\,dt / 3600$, capturing total regulatory sweat secretion including dripping sweat), and `peak_dehydration_percent` ($100 \cdot m_{\text{sweat}} / m_{\text{body}}$; respiratory water loss excluded).
   - Centralized `METRIC_DIRECTIONS` and `MAX_AGGREGATED_METRICS` across all 19 `MetricName`s so multi-city aggregation, DE objectives/constraints, surrogate screening, and frontend `defaultSense` never rely on `"cooling" in name` heuristics.
   - Training a new Stage 32 target against a pre-Stage-32 Parquet dataset returns HTTP `422` with explicit missing-column guidance.

## Limitations

- `shade` and `indoor` phase transitions apply step boundary changes without building thermal-mass modeling; respiratory moisture loss is excluded from `WaterBalanceSummary`.
- Pre-Stage-32 persisted surrogate datasets (`S31-D8`) retain their 12 original label columns; training models on the 7 new Stage 32 targets requires generating a Stage 32+ dataset.

```

### File: `backend/docs/decisions/0033-multiyear-climatology-series-minmax-robust-optimization-and-calibrated-aggregate-intervals.md`
```markdown
# ADR 0033: Multi-Year Global Climatology Series, Min-Max Assumption-Robust Optimization, and Aggregate Split-Conformal Interval Calibration

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 33

## Context

Following Stage 32 (`ADR 0032`), which closed all P1 requirement gaps against `sysetm_requirement.md`, three secondary (P2-a) scientific and analytical gaps remained across global climate analysis, inverse material optimization, and surrogate uncertainty quantification:

1. **Multi-Year Climate Adaptation Climatology & Interannual Trend (`sysetm_requirement.md` §4.1, §4.4)**:
   - While surrogate datasets (`Stage 19`) supported multi-year weather training (`years`), global climate adaptation batches (`GlobalBatchCreate`) operated on a single `year` (or single cross-year season) at a time, requiring manual multi-batch comparisons without automated multi-year mean, interannual standard deviation, min–max range, or ordinary least-squares (OLS) annual trend rollups.
2. **Joint Min-Max Robust Optimization Across Environmental & Activity Assumptions (`sysetm_requirement.md` §4.3, §4.4)**:
   - `Stage 17` (`ADR 0017`) introduced post-hoc Robustness Studies that run separate single-variant optimizations and cross-evaluate their optima afterward. However, when two operating regimes pull fabric properties in opposing directions (e.g., outdoor sunny walking vs. cool air-conditioned indoor rest), neither single-variant optimum minimizes the worst-case discomfort across both regimes; solving the true saddle/compromise design requires evaluating all assumption variants inside a single Differential Evolution loop.
3. **Calibrated Aggregate Surrogate Uncertainty Intervals (`sysetm_requirement.md` §4.5)**:
   - `Stage 14` and `Stage 25` calibrated per-day surrogate prediction intervals (`TargetEstimator.margin` / `MlpEnsembleEstimator.margin`), while `Stage 15` (`ScreeningResult`) and `Stage 18` (`AtlasQueryResponse`) averaged per-day lower/upper bounds across sample days and explicitly warned that *"aggregated intervals are weighted means of per-day intervals; they are not calibrated"*. Because day-to-day random errors partially cancel in city-year weighted means while peak aggregations (`max`) shift tails upward, uncalibrated aggregate intervals systematically over-cover mean cooling targets (e.g., `~97%` at `90%` nominal) and can under-cover peak temperature targets (`~82.6%` at `90%` nominal).

## Decisions

1. **Zero-DDL Multi-Year Global Batch Series (`/api/v1/global-batches/series`)**:
   - Added optional `series_id: str | None = None` to `GlobalBatchCreate` (omitted when `None` via `@model_serializer(mode="wrap")`) and excluded `"series_id"` from `REQUEST_HASH_EXCLUDED_FIELDS` (`checkpoints.py`) and `REQUEST_DIFF_EXCLUDED` (`batch_comparison.py`), preserving zero DDL and `100%` checkpoint SHA-256 invariance.
   - `POST /api/v1/global-batches/series` accepts `GlobalBatchSeriesCreate` (`base: GlobalBatchCreate`, `years: list[int]` of length `2..10`, unique sorted calendar years) and submits linked annual `GlobalBatchJob` rows sharing a generated `series_id`.
   - `GET /api/v1/global-batches/series`, `GET /series/{series_id}`, `GET /series/{series_id}/geojson`, and `GET /series/{series_id}/export?format=csv|json` (registered ahead of `GET /{batch_id}`) compute per-city `MetricClimatology` across 6 headline metrics (`annual_average_skin_improvement_c`, `annual_average_set_improvement_c`, `climate_adaptation_rate_percent`, `skin_excess_degree_hours_avoided`, `net_comfort_benefit_degree_hours`, `overcooling_degree_hours`): multi-year `mean`, Bessel-corrected sample `std` (`ddof = 1` when `n >= 2`), `minimum`, `maximum`, and centered OLS linear slope `trend_per_year` ($\sum (y_i - \bar{y})(v_i - \bar{v}) / \sum (y_i - \bar{y})^2$).
2. **Joint Min-Max / Mean Assumption-Robust Optimization (`OptimizationCreate.assumption_variants`)**:
   - Extracted shared `AssumptionVariant` and `resolve_variant_context` into `app/schemas/assumption_variant.py` (re-exported by `app/schemas/robustness.py`).
   - Extended `OptimizationCreate` with `assumption_variants: list[AssumptionVariant] | None = None` (`2..6` unique non-reserved keys) and `assumption_aggregation: CityAggregation = "worst_case"` (both omitted from serialized JSON when `assumption_variants` is `None`).
   - Enforced `search_mode == "physics"` and `initialization == "latinhypercube"` when `assumption_variants` is active, because surrogate models are trained on and bound to a single fixed `(EnvironmentAssumptions, PersonInput)` context.
   - `prepare_samples` prepares weather/control samples per `(variant, city, month)` and `MaterialEvaluator` performs two-level aggregation: first across cities within each variant via `city_aggregation`, then across assumption variants via `assumption_aggregation` (`"worst_case"` uses `METRIC_DIRECTIONS` to take the worst variant per metric: `max` for minimized metrics and `min` for maximized metrics). Per-variant breakdowns are exposed on `CandidateEvaluation.per_variant_metrics` and `OptimizationResult.variant_breakdown`.
3. **Two-Sided Aggregate Split-Conformal Interval Calibration (`AggregateIntervalCalibration`)**:
   - Added `calibrate_aggregate_intervals: bool = True` on `SurrogateTrainingCreate` (omitted when `True`).
   - During `train_and_validate`, out-of-fold `(point, lower, upper)` predictions on the preferred generalization split (`leave_one_city` first) are aggregated to `city_id | year | material_index` units (`>= 3` sample days/unit, `>= 8` units, applying exposure eligibility for cooling targets and `max` for `MAX_AGGREGATED_METRICS`).
   - Signed split-conformal quantile/ensemble margins (`Romano et al., 2019`: $s_u = \max(\hat{l}_u - y_u, y_u - \hat{u}_u)$, quantile $\lceil (n+1)(1-\alpha)\rceil / n$) are stored in `bundle["aggregate_margins"]` (keeping `CURRENT_BUNDLE_FORMAT = 5`) and evaluated honestly via balanced two-half city cross-calibration (`AggregateIntervalCalibration`).
   - At inference time (`atlas.py`, `screening.py`), calibrated bounds clamp around the point prediction (`lower = min(raw_lower - m, point)`, `upper = max(raw_upper + m, point)`), widening under-covering targets ($m > 0$) and sharpening over-covering targets ($m < 0$). In `atlas.py`, `skin_excess_degree_hours_avoided` scales `m` by `total = sum(weight_days)` to convert per-day `°C·h/day` margins into full-period `°C·h` units. Legacy bundles without `aggregate_margins` (`S31-M9` / `S31-A4`) execute the uncalibrated path bit-for-bit (`interval_calibrated = False`).

## Limitations

- Multi-year global batch series aggregate across completed annual child batches; years still running or failed are listed in `missing_years` with explicit warnings until completed.
- Joint `assumption_variants` optimization requires direct physics evaluation (`N_variants` multiplier on thermal simulation budget) rather than surrogate-assisted trust-region search.

```

### File: `backend/docs/decisions/0034-gridded-global-surrogate-atlas-force-restore-ground-and-urban-canyon-geometry.md`
```markdown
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

```

### File: `backend/docs/decisions/0035-global-koppen-surrogate-stage32-atlas-layers-and-context-models.md`
```markdown
# ADR 0035: Climate-Stratified Global Surrogate Training, Stage-32 Atlas Comfort/Heat-Load Layers, Context-Aware Model Registry, Physics Scenario Override, and Multi-Variant Warm-Start

* **Status**: Accepted
* **Date**: 2026-12-17
* **Stage**: 35

## Context

An end-to-end audit of the Stage 34 platform (`ADR 0034`) against `sysetm_requirement.md` (§2, §4.2–§4.5) identified three primary (P1) coverage and generalizability gaps in the machine-learning surrogate and inverse-design acceleration pipeline:

1. **Global Climate Domain Coverage (`G1`, `sysetm_requirement.md` §2, §4.5)**:
   - The persisted Stage 31/33 production model (`S33-M10`) was trained on 16 predominantly tropical, arid, and subtropical-highland cities. Temperate built-in cities added in Stage 32 (`beijing`, `london`, `melbourne`, `madrid`) and cool-temperate / continental / high-elevation cells on the global `10.0°` land grid (`127` cells) frequently fell outside the context domain (`physics_required`).
   - Expanding to `44` sites (`20` built-in cities + `24` climate-stratified global land-grid medoids) × `3` years × `10` targets increases cross-validation workload roughly `7×`, requiring deterministic multi-core training parallelism and optional grouped city hold-out folds (`city_holdout_folds`).
2. **Stage-32 Metrics in Surrogate Models & Climate Atlases (`G2`, `sysetm_requirement.md` §4.2, §4.5)**:
   - Stage 32 (`ADR 0032`) introduced environmental heat-load reduction (`mean_heat_load_reduction_w_m2`), two-sided ASHRAE `SET*` net comfort benefit (`mean_comfort_benefit_degree_hours`), cool-season overcooling (`set_cold_degree_hours` / `overcooling_degree_hours`), sweat loss (`mean_sweat_loss_g`), and dehydration (`peak_dehydration_percent`). None of these targets were trained in a persisted surrogate model or exposed on `SurrogateAtlas` queries, map layers, CSV exports, or physics verification comparisons.
3. **Single-Context Surrogate Binding (`G3`, `sysetm_requirement.md` §4.3–§4.5)**:
   - Every surrogate model is bound to a single fixed `(person, local_start_hour, duration_minutes, environment_assumptions)` context (`context_sha256`). Previously:
     - Default model auto-selection (`resolve_model(..., model_id=None)`) simply chose the most recently completed model without distinguishing general-purpose canonical models (`12:00`, `120 min`, open site, constant activity) from specialized context models (e.g., morning `commute_120` schedule or `urban_canyon_aspect_ratio = 1.0`).
     - Interactive 1D/2D sweeps (`/surrogate/sweep`) could not override activity schedules, exposure hours, or microclimate assumptions on the fly via physics mode.
     - Assumption-robust inverse design (`OptimizationCreate.assumption_variants`, `ADR 0033`) locked `initialization = "latinhypercube"` because a single `surrogate_model_id` could not match multiple variant contexts simultaneously.

## Decisions

1. **Deterministic Parallel Cross-Validation & Grouped City Hold-Out Folds (`training.py`)**:
   - Extracted top-level `_fit_predict_fold` and parallelized `(fold, target)` cross-validation fits plus final multi-target fits via `joblib.Parallel` (`backend="loky"`, `inner_max_num_threads=1`) controlled by `SURROGATE_TRAINING_N_JOBS` (default `1`), preserving bit-identical out-of-fold predictions relative to serial execution.
   - Added optional `city_holdout_folds: int | None = Field(default=None, ge=3, le=50)` on `SurrogateTrainingCreate` (omitted when `None`). When set, `leave_one_city` partitions distinct cities via `GroupKFold(n_splits=min(K, distinct))` while continuing to report per-city out-of-fold MAE and in-domain shares across every held-out city (`## leave_one_city (K grouped city folds)`).
2. **Climate-Stratified `44`-Site Dataset (`S35-D9`), `10`-Target Model (`S35-M11`), & Global `10°` Land Atlas (`S35-A7`)**:
   - Prefetched 2023 ERA5 meteorology across all `127` global `10.0°` land cells (`[-55°, 65°] × [-180°, 180°]`) and clustered 6 standardized climate descriptors (annual mean $T_a$, monthly $T_a$ seasonality std, annual mean RH, annual mean GHI, elevation, normalized $|{\text{lat}}|$) via `KMeans(k=24, random_state=35)` to select `24` representative medoid grid cells alongside `20` stratified hold-out verification cells.
   - Built `S35-D9-44site-3yr-global` (`20` built-in cities + `24` global grid medoids, `2019/2021/2023`, `64` `sobol_simplex` 8-D garments/day = `101,376` rows) and trained calibrated `10`-target `S35-M11-44site-global-10target` (`['prediction', 'ranking', 'aggregate']` accepted across all `10` targets on 11-fold grouped LOCO, LOSO, and LOYO) using full-data Deep Ensembles (`n_rows >= 20,000`, `batch_size = 512`, `tol = 1e-6`, `alpha = l2_regularization`) and a localized Gaussian Shepard/Coons `AnchorBoundaryProjector` ($\sigma = 0.52$) enforcing exact zero residual at the physics anchor garment ($r(x_{\text{ctx}}, m_{\text{anchor}}) \equiv 0$) while preserving 100% backward compatibility with pre-Stage-35 pickled bundles and small datasets.
   - Extended `EnvironmentInput` physical validation bounds to subarctic/polar reanalysis extremes (`air_temperature_c >= -90 °C`, `mean_radiant_temperature_c >= -100 °C`, `sky_temperature_c >= -140 °C`, `wind_speed_m_s <= 60 m/s`) and shortened atomic temporary filenames in `dataset_io.py` / `registry.py` for Windows `MAX_PATH` safety on long `grid_*` site IDs.
3. **Stage-32 Metrics in Climate Atlases (`atlas.py`)**:
   - `build_atlas_context` records `control_set_discomfort_degree_hours`, `control_set_cold_degree_hours`, and `control_sweat_loss_g` per sample day (gracefully returning `None` for `overcooling_degree_hours` on pre-Stage-35 context Parquets).
   - `summarize_cities` and `AtlasCityPrediction` expose `annual_mean_heat_load_reduction_w_m2` (eligible in-domain days when available, else all in-domain days), `net_comfort_benefit_degree_hours`, `overcooling_degree_hours` ($\text{scale}\cdot\sum w_s \max(0, \widehat{\text{CDH}}_{\text{rc},s} - \text{CDH}_{\text{ctrl},s})$), `rc_mean_sweat_loss_g`, and `peak_dehydration_percent` with split-conformal aggregate margin clamping, appended CSV export columns, MapLibre layers, and `compare_with_batch` heat-load verification gating (`1.5 × 2.0 = 3.0 W/m²`).
4. **Context-Aware Model Registry, Physics Scenario Override, & Multi-Variant Surrogate Warm-Start**:
   - Added `app/services/surrogate/model_context.py` (`is_canonical_context`, `context_label`) exposed dynamically on `SurrogateModelResponse` (zero DDL). `resolve_model(..., model_id=None)` and frontend default selectors prefer canonical-context models so specialized context models (`S35-M12` morning commute `08:00`, `S35-M13` urban street canyon $H/W=1.0$) never hijack general-purpose defaults.
   - Added `SurrogateScenarioOverride` (`person`, `local_start_hour`, `duration_minutes`, `environment_assumptions`) on `SurrogatePredictRequest` (omitted when `None`), enforcing `mode == "physics"` (`HTTP 422` otherwise) and keying `_context_cache` by `context_sha256(spec)`.
   - Added `POST /api/v1/surrogate/models/compatible` and `OptimizationCreate.variant_surrogate_model_ids` (`build_variant_warm_start`), enabling surrogate-proposed initial populations for multi-variant min-max / mean robust optimizations while keeping Differential Evolution evaluations strictly in physics mode.

## Limitations

- Because `sobol_simplex` samples `infrared_transmittance` first over `[0, 0.85]` before scaling active band emissivities into `[l_eps, 1 - tau_ir]`, only `~0.4%` of 8-D Sobol draws fall in the IR-opaque, high-window / low-out-of-window selective-emitter corner (`selective_mir_emitter`, where 20-cell hold-out skin MAE is `0.0780 °C` vs `0.0003–0.0358 °C` across broadband metafabric, IR-transparent NanoPE, and white cotton, and `0.0367 °C` pooled across the 4-archetype panel).
- Physics-only `scenario_override` on `/surrogate/sweep` is bounded by `PHYSICS_LIMIT_PER_REQUEST = 64` (`41`-point 1D curves or `7 × 7 = 49`-point 2D grids); millisecond `21 × 21` surrogate sweeps still require training or selecting a context-matching surrogate model.
- Polar latitudes beyond `[-55°, 65°]` and small oceanic islands not resolved at `10.0°` land-mask centers remain handled via custom sites or finer regional `2.5°` / `5.0°` Atlases.

```

### File: `backend/docs/decisions/0036-diurnal-batches-clothing-thermal-mass-uv-and-parquet-pipeline.md`
```markdown
# ADR 0036: Multi-Window Diurnal Global Batches, Transient Clothing Thermal Mass & Respiratory Water Balance, Erythemal UV Diagnostics, and Parquet Weather Pipeline

* **Status:** Accepted
* **Date:** 2026-12-18
* **Stage:** 36 (`G4`, `G5`, `G6`, `G7`)

## Context

Following Stage 35's closure of global 44-site 10-target surrogate modelling, Stage-32 gridded atlas layers, and specialized activity/canyon models (`G1`–`G3`), four domain-depth and data-pipeline gaps remained against `sysetm_requirement.md`:

1. **`G4` — Multi-window diurnal global climate adaptation (`§4.4`, `§6.3`)**: Single global batches evaluate one fixed `local_start_hour` per run. Comparing morning (`08:00`), midday (`12:00`), late-afternoon (`16:00`), and evening (`20:00`) exposure regimes across cities required manual submission and lacked unified diurnal aggregation, best/worst hour detection, spread quantification, and diurnal profile export.
2. **`G5` — Respiratory water loss & transient clothing thermal inertia (`§4.2.1`)**: While `calculate_fluxes` computed respiratory latent heat loss $E_{\text{res,lat}}$ in the core energy balance, `WaterBalanceSummary` reported only regulatory sweat mass loss. In addition, the clothing surface node solved an instantaneous algebraic flux equilibrium ($C_{\text{cl}} = 0$), omitting transient garment thermal capacitance during rapid sun/shade/indoor transitions.
3. **`G6` — Ultraviolet (UV) exposure & UPF protection diagnostics (`§4.1.2`, `§4.2.2`)**: High-reflectance or IR-transparent textiles (such as porous NanoPE or thin white fabrics) differ markedly in ultraviolet (290–400 nm) transmittance, particularly at high-altitude sites such as Lhasa (3650 m), yet simulations and global city summaries reported no erythemal UV Index (UVI), Standard Erythema Dose (SED), or Ultraviolet Protection Factor (UPF) diagnostics.
4. **`G7` — Weather short-gap linear interpolation, Apache Parquet weather export, and 600-cell regional grid capacity (`§4.1.1`, `§4.4`, `§5.1`)**: `normalize_timeline` strictly rejected any 1–3 h missing interior step without an opt-in audited gap-fill policy; `/api/v1/weather/history/export` and the weather cache catalog lacked columnar Apache Parquet export; and `MAX_GRID_POINTS = 400` constrained `5.0°` continental/hemispheric land grids between 401 and 600 cells.

## Decisions

### 1. Zero-DDL Multi-Window Diurnal Global Batches (`G4`)
* Added optional `diurnal_group_id: str | None = None` on `GlobalBatchCreate` (omitted from serialized JSON when `None`) and `GlobalBatchResponse`, excluding `"diurnal_group_id"` from `REQUEST_HASH_EXCLUDED_FIELDS` (`checkpoints.py`) and `REQUEST_DIFF_EXCLUDED` (`batch_comparison.py`) without altering PostgreSQL tables.
* Added `POST /api/v1/global-batches/diurnal`, `GET /api/v1/global-batches/diurnal`, `GET /api/v1/global-batches/diurnal/{diurnal_group_id}`, `/geojson`, and `/export?format=csv|json`, aggregating `2..6` distinct local start hours (`0..23`) across 7 metrics (`DIURNAL_METRIC_KEYS`) with `window_mean`, `minimum`, `maximum`, `spread`, direction-aware `best_hour` / `worst_hour` (minimizing `overcooling_degree_hours`, maximizing cooling/comfort metrics), and Plotly diurnal curves in `/global-analysis/diurnal/[groupId]`.

### 2. Respiratory Water Loss & Opt-In 3rd ODE Clothing Heat-Capacity Node (`G5`)
* Preserved `MODEL_VERSION = "0.11.0"` and `model_parameters.py` untouched.
* Extended `WaterBalanceSummary` with optional `respiratory_water_loss_g`, `total_water_loss_g`, and `total_dehydration_percent_body_mass` by trapezoidally integrating `respiration_latent` [$\text{W}/\text{m}^2$] over the audit time grid and converting via the latent heat of vaporization (`LATENT_HEAT_PER_GRAM_HOUR * 3600` $\text{J}/\text{g}$), leaving `total_sweat_loss_g` and `dehydration_percent_body_mass` bit-identical.
* Added optional `MaterialInput.clothing_heat_capacity_j_m2k: float | None = None` ($C_{\text{cl}} \in [0, 20000]\ \text{J}/(\text{m}^2\cdot\text{K})$ per unit DuBois body area, omitted when `None`, plus helper `clothing_heat_capacity_from_fabric(gsm, c_p, area_factor)`).
* When $C_{\text{cl}} > 0$ on a clothed garment, `_integrate` (both constant and piecewise `activity_schedule` paths) initializes $T_{\text{cl}}(0)$ from the $t = 0$ steady clothing surface balance and integrates the 3-state ODE $[T_{\text{cr}}, T_{\text{sk}}, T_{\text{cl}}]$:
  $$C_{\text{cl}} \frac{dT_{\text{cl}}}{dt} = Q_{\text{store,cl}} = \frac{T_{\text{sk}} - T_{\text{cl}}}{R_{\text{cl,eff}}} + S_{\text{abs,textile}} - \left(C_{\text{conv}}(T_{\text{cl}}) + R_{\text{lw,surface}}(T_{\text{cl}})\right)$$
  with $Q_{\text{store,sk}}$ reduced by $Q_{\text{store,cl}}$ and `_energy_diagnostics` accounting for $C_{\text{cl}}(T_{\text{cl}}(T) - T_{\text{cl}}(0))$, preserving exact whole-system energy conservation ($Q_{\text{store,cr}} + Q_{\text{store,sk}} + Q_{\text{store,cl}} \equiv Q_{\text{net,body}}$, normalized residual $< 0.1\%$). `GaggeBenchmarkRequest` rejects `clothing_heat_capacity_j_m2k > 0` with HTTP 422 because Gagge (1986) assumes massless quasi-steady clothing. When `clothing_heat_capacity_j_m2k` is `None` or `0`, the 2-state solver executes untouched with bit-identical trajectories.

### 3. Erythemal UV Index, SED, and Garment UPF Diagnostics (`G6`)
* Added optional `MaterialInput.ultraviolet_transmittance: float | None = None` (omitted when `None`, excluded from `MATERIAL_PHYSICAL_FIELD_ORDER` so existing material library versions and surrogate dataset hashes remain invariant; falls back to `solar_transmittance` when `None`).
* Implemented `app/services/uv_exposure.py` evaluating solar altitude $\beta(t)$ on a 300 s grid over the exposure window:
  $$\text{UVI}_{\text{clear}}(t) = 12.5\,(\sin\beta)^{2.42}\left(1 + 0.07\max(0, z_{\text{km}})\right), \quad \text{CMF}(t) = \operatorname{clip}\!\left(\frac{\text{GHI}(t)}{1098\mu_0 e^{-0.057/\mu_0}}, 0, 1.2\right)$$
  converting $\text{UVI}(t) = \text{UVI}_{\text{clear}}(t)\cdot\text{CMF}(t)$ to CIE erythemal irradiance $E_{\text{ery}} = \text{UVI}/40\ \text{W}/\text{m}^2$, ambient Standard Erythema Dose ($\text{1 SED} = 100\ \text{J}/\text{m}^2$), beneath-garment skin SED, and AS/NZS 4399 / EN 13758-1 rated UPF ($\min(50, 1/\max(\tau_{\text{UV}}, 10^{-6}))$: `excellent` $\ge 40$, `very_good` $\ge 25$, `good` $\ge 15$, `low` $< 15$).
* Surfaced `uv_exposure` on `WeatherSimulationResponse`, per-sample and city-level UV rollups in `climate_adaptation.py` and `GlobalCityResult.analytics_json["uv_exposure"]`, `mean_uv_dose_sed` as the 8th metric layer on `GlobalAdaptationMap`, and UV + respiratory water cards on `/simulations/[jobId]`.

### 4. Audited Short-Gap Weather Interpolation, Parquet Export, & 600-Point Grid Limit (`G7`)
* Added `EnvironmentAssumptions.weather_gap_fill_hours: int = 0` (`0..3`, omitted when `0`). When `> 0`, `fill_short_gaps` linearly interpolates interior missing steps with $1 \le \text{missing\_steps} \le \text{weather\_gap\_fill\_hours}$ prior to `ensure_window_covered`, recording an explicit audit note in `WeatherQualityReport.notes` while continuing to reject wider gaps (`>= 4` missing hours) with `WeatherGapInWindowError`.
* Extended `GET /api/v1/weather/history/export?format=csv|json|parquet` (`application/vnd.apache.parquet`, Zstandard compression) and added `scripts/export_weather_catalog_parquet.py` to export indexed weather cache files into partitioned `data/exports/weather-parquet/source=<src>/city_id=<cid>/year=<YYYY>/part.parquet` with `manifest.json` using short atomic temp filenames safe under Windows `MAX_PATH`.
* Raised `MAX_GRID_POINTS` from `400` to `600` in `app/schemas/atlas.py` and `frontend/src/types/atlas.ts`.

## Verification Gates (`FG0`–`FG5`)
* **`FG0`**: Zero SHA-256 or trajectory mismatches across all persisted PostgreSQL surrogate datasets, models (including Stage 35 `M11`/`M12`/`M13`), atlases (`A4`–`A7b`), checkpoints, and Stage 32 baseline trajectories.
* **`FG1`**: Live 4-window diurnal analysis (`08:00`, `12:00`, `16:00`, `20:00` local time) across `guangzhou`, `dubai`, `lhasa`, and `singapore` (Jul–Aug 2023), verifying diurnal profiles, GeoJSON, and CSV/JSON exports.
* **`FG2`**: Respiratory water loss positivity and monotonicity in metabolic rate and ambient dryness; 3rd ODE clothing thermal mass attenuating step-solar clothing surface temperature spikes with energy residual `< 0.1%` and exact bit-identity when `clothing_heat_capacity_j_m2k` is `None`.
* **`FG3`**: UV exposure diagnostics across `lhasa` (`3650 m`), `dubai`, and `london` verifying altitude UVI enhancement, UPF category scaling, and non-negative SED doses.
* **`FG4`**: Short-gap interpolation (`1–3 h` filled with audit note; `4 h` rejected with HTTP 422 / `WeatherGapInWindowError`), `/weather/history/export?format=parquet` round-trip parity, partitioned catalog Parquet export, and `MAX_GRID_POINTS == 600` accepting `401..600`-cell `5.0°` grids.
* **`FG5`**: Live FastAPI OpenAPI schema bit-identical to `api-contract.json`.

```

### File: `backend/docs/decisions/0037-final-report-fullstack-docker-optional-auth-and-ops-hygiene.md`
```markdown
# ADR 0037: Consolidated Final Technical Report, Full-Stack Dockerization, Optional Shared API Token, and Non-Destructive Operations Hygiene (`v0.5.0`)

- **Status:** Accepted
- **Date:** 2026-12-18
- **Release:** `v0.5.0` (`MODEL_VERSION = "0.11.0"`)

## Context

Following Stages 35 (`ADR 0035`, closing global 44-site 10-target calibrated surrogate `S35-M11`, global `10.0°` land-grid Climate Atlas `S35-A7`, and specialized models `S35-M12`/`S35-M13`) and 36 (`ADR 0036`, closing synchronized multi-window diurnal global batches, 3rd ODE transient clothing heat-capacity node $C_{\text{cl}}$ + trapezoidal respiratory water balance, UV/UPF `SED` diagnostics, controlled short-gap weather interpolation, Parquet catalog exports, and `600`-cell land grids), three final delivery and operational gaps (`G8`, `G9`, `G10`) remained against `sysetm_requirement.md`:

1. **`G8` (Consolidated Final Report & Top-Level Reproducibility):** Empirical findings and acceptance proofs were distributed across per-stage `docs/acceptance/stage-*/` folders without a single consolidated Master's-level English technical report, publication-grade figure suite, or single-command repository-root reproducibility runner.
2. **`G9` (Full-Stack Containerization & Optional Access Protection):** Local development used `compose.yaml` only for PostgreSQL (`5432`) and Redis (`6379`), lacking production `Dockerfile` images for FastAPI/Celery and Next.js, a self-contained full-stack Compose file covering all 5 Celery queues, and an optional lightweight shared access token for shared lab servers.
3. **`G10` (Stale Cancellation Hygiene & Read-Only Artifact Audit):** Two historical `2026-10-02` global batches (`186ec346-b806-4521-8cc0-2e9fa680be08` and `89edda68-4c7e-45fd-881f-291829cb54e4`) sat indefinitely in `cancelling` with no active worker lease, and there was no automated read-only cross-audit verifying all canonical PostgreSQL records against on-disk SHA-256 artifacts.

## Decision

### 1. Dynamic Consolidated Final Technical Report & Reproducibility Runner (`G8`)
- Added `backend/scripts/build_final_report.py` using headless `matplotlib` (`Agg` backend, imported solely in offline scripts) to generate `docs/final-report/final-report.md` and 6 300-DPI PNG figures in `docs/final-report/figures/`. Every evaluation metric is loaded dynamically from Stage 35–37 JSON bundles, PostgreSQL canonical assets, Parquet metadata, and live deterministic `two_node.py` ODE runs, with a complete `§1`–`§6` traceability matrix against `sysetm_requirement.md`.
- Added `scripts/reproduce_all.py` supporting `--dry-run`, `--skip-tests`, and `--only <step>` across the 10-step verification and report pipeline.

### 2. Isolated Full-Stack Docker Topology & Optional `API_ACCESS_TOKEN` (`G9`)
- Added `backend/Dockerfile` (`python:3.12-slim`, non-root `rcapp`), `frontend/Dockerfile` (`node:22-alpine` multi-stage standalone Next.js 16 runner with `output: "standalone"` in `next.config.ts`), and `radiative-cooling-platform/compose.full.yaml` (`name: radiative-cooling-fullstack`) binding host ports `5433`, `6380`, `8001`, and `3001` with `worker` subscribed to `-Q default,global_standard,global_large,optimization,surrogate` and `compose.yaml` (`5432`/`6379`) preserved untouched.
- Added pure-ASGI `ApiTokenMiddleware` (`app/core/auth.py`, registered inside `CORSMiddleware`) reading `settings.api_access_token` (`API_ACCESS_TOKEN`):
  - **Unset/empty (default):** Strict pass-through with zero runtime overhead and 100% compatibility with existing developer workflows and test suites.
  - **Configured:** Exempts `OPTIONS` and `/api/v1/health`; validates `Authorization: Bearer <token>`, `X-API-Token: <token>`, or `?access_token=<token>` via `secrets.compare_digest`, returning `401` `API_TOKEN_REQUIRED` otherwise.
- Added centralized `frontend/src/lib/api-fetch.ts` (`apiFetch` + `withAccessToken`) wired across all 36 `fetch` calls and all 14 SSE/export URL builders in `api-client.ts`, plus `<ApiTokenControl />` in `NavBar.tsx`.

### 3. Non-Destructive Stale Cancellation Recovery, Read-Only Audit & `v0.5.0` Contract (`G10`)
- Added `POST /api/v1/ops/recover-stale-cancellations` (`older_than_minutes=30`, `dry_run=false`) and `/ops` UI controls, safely transitioning orphaned `cancelling` batches/jobs without live worker leases through legal `job_state.py` state transitions (`cancelling` -> `cancelled` / `partial_completed`) with **zero row deletions**. Executed recovery on PostgreSQL, transitioning `186ec346-...` and `89edda68-...` to `cancelled` (`cancelling_batches = 0`).
- Added strictly read-only `backend/scripts/audit_artifacts.py` generating `docs/acceptance/stage-37/artifact-audit.md` and `artifact-audit.json`, verifying 100% SHA-256 integrity across all protected Stage 31–36 canonical assets.
- Bumped FastAPI application version from `0.4.0` to `0.5.0` and synchronized `api-contract.json`.

## Consequences

- `MODEL_VERSION` remains `"0.11.0"` with zero changes to physical constants, baseline simulation hashes, or PostgreSQL DDL schemas.
- All 10 gaps (`G1`–`G10`) identified against `sysetm_requirement.md` are 100% closed and empirically verified through Gates `GG0`–`GG5`.

```

### File: `backend/docs/decisions/0038-apples-to-apples-surrogate-acceleration-and-end-to-end-benchmarks.md`
```markdown
# ADR 0038: Apples-to-Apples Surrogate Timing Calibration, Bit-Identical Inference Vectorization, and End-to-End `§4.5` Acceleration Benchmarks

- **Status:** Accepted
- **Date:** 2026-12-22
- **Release:** `v0.5.0` (`MODEL_VERSION = "0.11.0"`)

## Context

A whole-project audit against `sysetm_requirement.md` (`§4.5`, `§5.5`) identified that the consolidated technical report (`docs/final-report/final-report.md`) reported only a **`4x` per-evaluation speedup** (`114.53 µs/row` vs `0.0005 s/sim`) for the canonical 44-site 10-target global surrogate `S35-M11`, insufficiently motivating surrogate modeling over direct numerical ODE integration.

Root-cause analysis uncovered three technical issues:

1. **Parquet-Cache Resume Timing Corruption (`0.000492 s/sim`)**: During Stage 35 dataset generation (`S35-D9`, `1,584` chunks), `1,563` chunks resumed from pre-existing `.parquet` files on disk. `_worker_generate_chunk` in `scripts/run_stage35_experiments.py` recorded `pd.read_parquet` disk I/O time (`0.013–0.050 s`) into `SurrogateDatasetChunk.elapsed_seconds` while setting full `simulation_count`, causing `sum(elapsed_seconds) / sum(simulation_count)` to measure Parquet row read latency (`0.000492 s`) rather than 2-node Gagge ODE integration (`~0.0866 s` single-core uncontended; `0.245–0.319 s` under multi-worker contention).
2. **Mismatched Timing Basis & Python/Pandas Wrapper Overhead**:
   - `prediction_microseconds_per_row` measured single-threaded in-memory inference without warmup, whereas `physics_seconds_per_simulation` divided multi-worker chunk wall-clock time (including weather loading and Parquet serialization) by simulation count.
   - `MlpEnsembleEstimator.raw_bounds` invoked `sklearn`'s `MLPRegressor.predict()` `60` separate times per batch across `10` targets × `3` members × `2` (`scaled_x` and `scaled_ax`), re-evaluating identical day-context `anchor_x` rows `N` times per day (`1,024x` redundant anchor forward passes in screening) and repeating `AnchorBoundaryProjector.project` + `np.unique` across all `10` targets.
   - `summarize_cities` in `app/services/surrogate/atlas.py` executed `127 × 3` Pandas DataFrame boolean filters per queried garment (`~511 ms` per garment on the `127`-cell global `10.0°` atlas).
3. **Missing End-to-End `§4.5` Workload Benchmarks**: `final-report.md` lacked a same-hardware end-to-end comparison across the three canonical `§4.5` workflows: (1) interactive millisecond 1D/2D parameter sweeps, (2) multi-city `1,024`-candidate coarse screening + Top-K ODE verification and global land-grid Climate Atlas queries, and (3) trust-region surrogate-assisted Differential Evolution inverse design.

## Decision

### 1. Chunk-Timing Guards & Same-Basis Single-Core Calibration (`app/services/surrogate/benchmark.py`)
- Added `valid_chunk_physics_rate(chunks, min_chunk_seconds=0.25)` to exclude `None` or sub-`0.25 s` disk-cache resume chunks when estimating chunk-level ODE rates in `app/worker/surrogate_tasks.py` and `scripts/run_stage35_experiments.py`, falling back to `calibrate_single_core_physics_seconds(spec)` when chunk timings are absent.
- Fixed `_worker_generate_chunk` in `scripts/run_stage35_experiments.py` to return `elapsed_seconds=None` on Parquet disk-cache hits instead of overwriting database ODE timings.
- Added `measure_single_core_physics_seconds` and `measure_surrogate_microseconds_per_row` to measure warmed-up, single-threaded, in-memory 2-node ODE integration (`evaluate_material`) and 10-target interval inference on the exact same CPU thread.

### 2. Bit-Identical MLP, Atlas & Screening Vectorization (`max_abs_diff = 0.0`)
- Replaced per-member `sklearn` validation wrappers in `MlpEnsembleEstimator.raw_bounds` (`app/services/surrogate/training.py`) with `_mlp_member_predict_unscaled` (direct NumPy BLAS `matmul` + activation + scalar `StandardScaler` inverse transform, with automatic fallback for custom estimators) and shared `preproject_anchor_features` across targets in `predict_table` (`app/services/surrogate/predictor.py`), collapsing identical single-day `anchor_x` matrices to a `1`-row forward pass and multi-day matrices to unique day-context rows.
- Pre-indexed city row slices and control arrays in `app/services/surrogate/atlas.py` (`_preindex_atlas_context`) and batched multi-material `query_atlas` evaluations into a single `predict_table` pass.
- Eliminated repeated per-day `MATERIAL_QUANTITIES` DataFrame `.merge()` calls across `training.py`, `screening.py`, `inference.py`, and `surrogate_assist.py`.
- All optimizations operate purely on runtime inference code; pickled `.joblib` model artifacts (`S35-M11`, `S35-M12`, `S35-M13`, `S33-M10`, `S31-M9`) remain **100% untouched on disk (zero retraining, zero SHA-256 changes, `0.000e+00` numerical parity)**.

### 3. Reproducible `§4.5` End-to-End Benchmark Suite & Final Report Section 6.3 (`scripts/run_stage38_experiments.py`)
- Added `scripts/run_stage38_experiments.py` executing Gates `HG0`–`HG5` (`docs/acceptance/stage-38/metrics.json` and `README.md`), reporting both **pure/marginal surrogate speedup** and **honest end-to-end hybrid wall-clock speedup (explicitly including context/anchor ODEs and Top-K physics verification)** plus **Climate Atlas amortization break-even garment count**.
- Extended `scripts/build_final_report.py` with Section `6.3` and 300-DPI `fig7_surrogate_end_to_end_speedup_benchmarks.png`, aligned Section 3 weather-source terminology (`3` public sources: ERA5, NASA POWER MERRA-2, and Open-Meteo NWP forecast), surfaced model latency/speedup on `/surrogate/models/[modelId]`, and registered `stage38_verify` in `scripts/reproduce_all.py`.

## Consequences

- `MODEL_VERSION` (`"0.11.0"`), physical constants, OpenAPI contract (`api-contract.json`), and all protected Stage 31–37 on-disk SHA-256 checksums remain 100% invariant.
- Every `§4.5` surrogate acceleration claim in `docs/final-report/final-report.md` is backed by reproducible, same-hardware, apples-to-apples empirical benchmarks.

```

### File: `backend/docs/environment-assumptions.md`
```markdown
# Environment assumptions (Stage 12 defaults, ADR 0009)

ERA5 via Open-Meteo supplies air temperature, RH, 10 m wind, GHI, DNI, DHI and,
for the default physical environment, total cloud cover and 0-7 cm soil temperature.
`app/services/environment_model.py` derives the remaining boundary conditions from
`EnvironmentAssumptions`, which is stored with every request and echoed in every result.

| field | default | controls | status |
|---|---|---|---|
| mean_radiant_temperature_method | ground_energy_balance | non-sky longwave temperature = ground surface balance | ADR 0008 |
| sky_temperature_method | brutsaert_cloud | T_sky from Brutsaert + ERA5 cloud cover | ADR 0008 |
| ground_emissivity | 0.95 | ground longwave emissivity | assumed |
| ground_soil_conductance_w_m2k | 15 | surface - 0-7 cm soil coupling | assumed |
| ground_albedo | 0.2 | reflected shortwave on body and ground absorption | assumed |
| sky_view_factor | 0.5 | sky share of the view; zone areas of two-zone garments | assumed |
| zone_view_separation | 0.5 | hemisphere separation of two-zone garments | assumed (ADR 0010) |
| wind_speed_scaling_factor | 1.0 | 10 m wind -> body height | assumed |
| radiation_time_convention | instantaneous_linear | hourly irradiance interpolation | approximation |
| weather_source | open_meteo_era5 | public data source of the hourly boundary conditions; `nasa_power` uses MERRA-2 / CERES and the TS soil proxy; `open_meteo_forecast` serves 0-day-latency NWP analysis & forecast | ADR 0022, ADR 0024 |
| account_for_elevation_pressure | false | ISA barometric pressure scaling $P(z)$ for convection $(P/P_0)^{0.55}$, psychrometric Lewis ratio $P_0/P$, and intrinsic evaporative resistance (omitted from serialization when `false`) | ADR 0025 |

`sky_temperature_method` supports `brutsaert_cloud` (default), `swinbank`, `humidity_offset`, `fixed_offset`, and `reanalysis_longwave` (Stage 26, ADR 0026: derives $T_{\text{sky}} = (L_{\downarrow}/\sigma)^{1/4} - 273.15$ directly from NASA POWER CERES `ALLSKY_SFC_LW_DWN`).

Presets: `open_ground_physical` (default) and `legacy_stage1`
(air_plus_solar_linear + humidity_offset). Requests stored without
`environment_assumptions` are loaded as `legacy_stage1`.

Walking (Stage 13, ADR 0012) changes the relative air speed at the body only;
the ground balance keeps using the ambient wind.

Not represented: urban canyons and shading, ground thermal inertia below 0-7 cm,
angle-dependent projected area factor. Downwelling longwave from NASA POWER
(CERES) is compared with empirical sky rules (`POST /weather/compare`, ADR 0022)
and optionally drives sky longwave exchange directly when
`sky_temperature_method = "reanalysis_longwave"` (ADR 0026).

```

### File: `backend/docs/model-parameters.md`
```markdown
# Model parameters

Parameter set version: `6.0.0`  
SHA-256: `4e08b169ffe11abb73de5a6b130c0cca4a5880cd848c2f6f9f3e42c189ab524c`

Generated by `scripts/render_model_parameters_doc.py`. Do not edit by hand.

| name | value | unit | source type | reference | note |
|---|---|---|---|---|---|
| `stefan_boltzmann_constant` | 5.67037e-08 | W/(m^2 K^4) | standard | CODATA 2018 |  |
| `magnus_a` | 0.61078 | kPa | literature | Murray (1967) J. Appl. Meteorol. 6:203-204 |  |
| `magnus_b` | 17.2694 | - | literature | Murray (1967) J. Appl. Meteorol. 6:203-204 |  |
| `magnus_c` | 237.3 | C | literature | Murray (1967) J. Appl. Meteorol. 6:203-204 |  |
| `body_specific_heat` | 3490 | J/(kg K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_mass_fraction` | 0.1 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 | Gagge lets alpha vary with skin blood flow (alpha = 0.0418 + 0.745/(SKBF + 0.585)). Kept constant here so the node heat capacities are state-independent. |
| `natural_convection_minimum_coefficient` | 3.1 | W/(m^2 K) | literature | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort, Table 6 (seated, v < 0.2 m/s) |  |
| `forced_convection_coefficient` | 8.3 | W/(m^2 K (m/s)^-0.5) | literature | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort, Table 6 (Mitchell 1974: 8.3 v^0.6) | Exponent simplified from 0.6 to 0.5 in this prototype. |
| `effective_radiation_area_ratio_standing` | 0.73 | - | literature | Fanger (1970) Thermal Comfort, McGraw-Hill; ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort (0.73 standing); ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node |  |
| `effective_radiation_area_ratio_sitting` | 0.7 | - | literature | Fanger (1970) Thermal Comfort, McGraw-Hill; ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort (0.70 seated); ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node |  |
| `diffuse_hemisphere_fraction` | 0.5 | - | standard | ASHRAE Standard 55-2020, Normative Appendix C (Arens et al. 2015): ERF = [0.5 f_eff f_svv (I_diff + I_TH R_floor) + f_p f_bes I_dir] alpha_SW / alpha_LW |  |
| `second_radiation_constant` | 14387.8 | um K | standard | CODATA 2018 |  |
| `atmospheric_window_lower_um` | 8 | um | literature | Granqvist & Hjortsberg (1981) J. Appl. Phys. 52:4205-4220 |  |
| `atmospheric_window_upper_um` | 13 | um | literature | Granqvist & Hjortsberg (1981) J. Appl. Phys. 52:4205-4220 |  |
| `emissivity_reference_temperature` | 305 | K | assumed | Project prototype value (radiative-cooling-platform, Stage 0-1) | Typical clothing surface temperature outdoors; affects only the split of selective materials, never gray ones. |
| `clo_to_si` | 0.155 | m^2 K/(W clo) | standard | ISO 9920:2007 |  |
| `clothing_area_factor_slope` | 0.15 | 1/clo | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731; ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node | ASHRAE Fundamentals Ch. 9 quotes 1 + 0.3 clo (McCullough & Jones 1984). 0.15 is retained for parity with the reference model. |
| `lewis_relation` | 16.5 | K/kPa | standard | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort |  |
| `clothing_vapor_permeation_efficiency` | 0.45 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731; ASHRAE 55 SET procedure |  |
| `skin_emissivity` | 0.95 | - | literature | Steketee (1973) Phys. Med. Biol. 18:686-694 |  |
| `core_setpoint_temperature` | 36.8 | C | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_setpoint_temperature` | 33.7 | C | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `sweating_gain_body` | 170 | g/(h m^2 K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `sweating_skin_signal_scale` | 10.7 | K | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_sweat_rate` | 500 | g/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `latent_heat_of_sweat` | 0.68 | W h/g | standard | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort |  |
| `skin_diffusion_fraction` | 0.06 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_clothed_coefficient` | 0.59 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_clothed_exponent` | -0.08 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_nude_coefficient` | 0.38 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_nude_exponent` | -0.29 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_blood_flow_basal` | 6.3 | kg/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `vasodilation_gain` | 120 | kg/(h m^2 K) | literature | ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node | ASHRAE Fundamentals Ch. 9 prints 200; 120 is the value of the SET reference code and is kept for benchmark parity. |
| `vasoconstriction_gain` | 0.5 | 1/K | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_blood_flow_minimum` | 0.5 | kg/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_blood_flow_maximum` | 90 | kg/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `core_skin_conductance_basal` | 5.28 | W/(m^2 K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `blood_heat_capacity_per_flow` | 1.163 | W h/(kg K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `shivering_coefficient` | 19.4 | W/(m^2 K^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `metabolic_rate_per_met` | 58.15 | W/m^2 | standard | ISO 7730:2005 (58.2 W/m^2); ASHRAE 55 (58.15) |  |
| `respiratory_latent_coefficient` | 1.7e-05 | 1/Pa | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) | ISO 7730 uses 1.72e-5. |
| `respiratory_reference_vapor_pressure` | 5867 | Pa | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) |  |
| `respiratory_sensible_coefficient` | 0.0014 | 1/K | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) |  |
| `exhaled_air_temperature` | 34 | C | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) |  |
| `fallback_sky_temperature_offset` | 15 | K | assumed | Project prototype value (radiative-cooling-platform, Stage 0-1) |  |
| `swinbank_coefficient` | 0.0552 | K^-0.5 | literature | Swinbank (1963) Q. J. R. Meteorol. Soc. 89:339-348 |  |
| `brutsaert_coefficient` | 1.24 | (K/hPa)^(1/7) | literature | Brutsaert (1975) Water Resour. Res. 11:742-744 |  |
| `brutsaert_exponent` | 0.142857 | - | literature | Brutsaert (1975) Water Resour. Res. 11:742-744 |  |
| `ground_convection_still_air_coefficient` | 2.8 | W/(m^2 K) | literature | Watmuff, Charters & Proctor (1977) COMPLES 2:56 |  |
| `ground_convection_wind_coefficient` | 3 | W/(m^2 K (m/s)) | literature | Watmuff, Charters & Proctor (1977) COMPLES 2:56 | Evaluated with the body-height wind; a 2 m wind would be slightly lower. |

```

