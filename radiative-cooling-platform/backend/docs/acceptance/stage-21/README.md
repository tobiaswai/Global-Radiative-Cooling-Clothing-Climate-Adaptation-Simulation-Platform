# Stage 21 acceptance: surrogate-assisted inverse design (ADR 0021)

Physics remains unchanged (`MODEL_VERSION 0.11.0`, parameter set `6.0.0`). Record commands
and observed values; an entry with no value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Y0 | targeted and full pytest; frontend lint/test/build | green; golden unchanged | |
| Y0a | re-render Stage 19 atlas f88054f8 after completion | running batch: PASSED/FAILED becomes PROVISIONAL; completed batch: real verdict | |
| Y0b | atlas on aggregate-only model | accepted where aggregate use applies; values_trusted is temporal/use-gated | |
| Y1 | `/optimizations/estimate` for Y2 | assisted optimizer budget <= 0.3 x physics DE budget | |
| Y2 | Guangzhou Aug skin DH, peak core <= 38, seeds 1-5 | median ratio <= 0.35; objective gate passes | |
| Y3 | Y2 with `ranking=point` | record delta and median ratio compared with pessimistic | |
| Y4 | Lhasa Jul material_demand with skin-DH constraint | feasibility and objective PASS in all seeds | |
| Y5 | Dubai Jul 3 variables, if supported | PASS or record failing seed and stop_reason | |
| Y6 | fallback drills: out-of-domain, mismatched duration, stale model, unreliable model | specified fallback or 422 behavior | |
| Y7 | cancel during surrogate round; kill worker during infill | bounded cancel/lease recovery | |
| Y8 | robustness with surrogate-assisted base | 422/validation rejection | |
| Y9 | export Y2 assisted job | README includes Search section matching result.search | |
| Y10 | UI: choose Surrogate-assisted on `/optimizations/new` | Initialization locked to Latin hypercube; estimate shows physics DE budget and ratio <= 30%; invalid radius disables Start | |
| Y11 | UI: Y2 result page | Search card matches `result.search`; diamonds and dashed rounds/polish boundary are visible | |
| Y12 | UI: atlas verification while batch runs | PROVISIONAL badge, real verdict after batch completion | |
| Y13 | UI: robustness from assisted job | conversion notice is shown and plain physics study submits | |
