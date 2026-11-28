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