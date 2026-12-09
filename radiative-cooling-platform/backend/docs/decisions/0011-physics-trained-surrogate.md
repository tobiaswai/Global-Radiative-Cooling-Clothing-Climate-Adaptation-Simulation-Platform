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
