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
