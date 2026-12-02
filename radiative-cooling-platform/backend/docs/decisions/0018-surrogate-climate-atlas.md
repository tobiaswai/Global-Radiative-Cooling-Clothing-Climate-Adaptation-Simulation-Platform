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