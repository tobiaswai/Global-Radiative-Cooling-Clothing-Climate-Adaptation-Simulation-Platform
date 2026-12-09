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
