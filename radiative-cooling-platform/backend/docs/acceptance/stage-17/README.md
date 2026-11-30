# Stage 17 acceptance: assumption-robustness studies (ADR 0017)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record raw commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| U0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged | |
| U1 | `run_stage17_experiments.py --only U1` (Guangzhou Aug, ρ x ε, degree-hours, 5 default variants) | ρ stable at its upper bound in every variant; record ε direction (expect "mixed": legacy favours low ε, physical env per S11-F3) | |
| U2 | `--only U2` (Dubai Jul selective ρ, ε_W, ε_N; reference/legacy/shaded/soil-k5/soil-k40) | record direction of ε_N and the robust design; soil variants flagged only when not ground balance | |
| U3 | `--only U3` (Lhasa Jul material demand) | requirement envelope for ρ reported; verdict feasible in every variant | |
| U4 | Any study: diagonal of the cross-evaluation vs child best objective | no "does not reproduce" warning | |
| U5 | Cancel a running study | children queued -> cancelled, running -> cancelling -> cancelled; study cancelled within one beat interval | |
| U6 | `kill -9` the optimization worker during one child | child re-queued by the reaper (attempt 2); study completes; result lists all variants | |
| U7 | Export ZIP | README conclusions equal the detail page; CSVs open | |

If U1 shows ε stable and "consistent", record it: the Stage 10-11 disagreement came from the
legacy proxy, and the study then shows that the physical variants agree.