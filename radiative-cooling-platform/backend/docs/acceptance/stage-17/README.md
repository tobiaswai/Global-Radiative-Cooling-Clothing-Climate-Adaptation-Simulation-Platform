# Stage 17 acceptance: assumption-robustness studies (ADR 0017)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record raw commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| U0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged | green after the child-ordering fix (study_to_detail orders children by request; regression test added) |
| U1 | `--only U1` Guangzhou Aug ρ × ε | ρ stable at upper bound; ε direction recorded | study aa4b4892: ρ = 0.980 in all 5 variants (spread 0 %). ε **mixed**: raises skin DH in reference, canyon, standing; lowers it in legacy, shaded. Verdict **assumption-dependent**: feasible in legacy/shaded/standing, infeasible in reference (peak core 38.34 C) and canyon (38.49 C). Robust design = reference (ρ 0.98, ε 0.50) by least worst-case violation 0.493 K |
| U2 | `--only U2` Dubai Jul selective | ε_N direction, robust design, soil flag | study 94d51adb: ρ = 0.98 and ε_N = 0.05 stable, ε_N direction **consistent** (raising ε_N always raises skin DH). ε_W **mixed** (0.50 in reference/soil-k5, 0.99 in legacy/shaded/soil-k40). Infeasible in all variants; robust = reference by least violation 1.305. No soil warning (reference uses ground_energy_balance) |
| U3 | `--only U3` Lhasa material demand | ρ envelope; feasible everywhere | study a2686b22: feasible in all 5. Envelope ρ ≥ 0.640 (canyon), ε ≥ 0.500 (all at lower bound). Robust design = canyon (ρ 0.600, ε 0.500), feasible everywhere, worst-case regret 2.21 |
| U4 | diagonal vs child optimum | no "does not reproduce" warning | none in U1, U2, U3 (diagonal equals child best_objective to 1e-6) |
| U5 | cancel a running study | cancelling -> cancelled | PASSED: study e605a130: POST /robustness-studies/e605a130/cancel while running -> status=cancelling -> cancelled in 1.1 s (children: ['cancelled', 'cancelled']) |
| U6 | kill -9 during one child | child re-queued, study completes | PASSED: study 33361da8: killed worker pid=26680 during child e57d77c1 (variant=reference); reaper re-queued child -> child status=completed, attempt=2; parent study finalized to status=completed |
| U7 | export ZIP | README = detail page | PASSED: export of S17-U3 a2686b22 (README.md, variants.csv, parameters.csv, cross-evaluation.csv, result.json): all 7 detail conclusions and all warnings appear verbatim in README.md |

Finding recorded for ADR 0009: in U2 the optimum ε_W flips between soil-k5 (0.50) and soil-k40 (0.99).
The full-range ε_W effect is only ~0.01 K·h (S11-H3), about 2x the "flat" threshold, so ε_W is
weakly identified under the physical environment; the earlier K4 statement "material conclusions do
not depend on K" holds for ρ and ε_N, not for ε_W.
