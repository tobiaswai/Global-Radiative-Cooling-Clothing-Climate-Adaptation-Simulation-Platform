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