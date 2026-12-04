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
