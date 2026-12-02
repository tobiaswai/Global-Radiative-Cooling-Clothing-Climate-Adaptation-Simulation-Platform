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