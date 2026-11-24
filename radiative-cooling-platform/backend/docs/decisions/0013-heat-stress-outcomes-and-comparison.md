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