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
