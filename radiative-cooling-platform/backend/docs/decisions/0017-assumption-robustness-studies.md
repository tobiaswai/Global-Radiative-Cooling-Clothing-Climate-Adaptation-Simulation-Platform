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
