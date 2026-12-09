# Z3: GHI cross-correlation lag (NASA POWER vs ERA5)

Command: `python scripts/run_stage22_experiments.py compare --cities guangzhou,dubai,lhasa,singapore --months 2023-01,2023-07`

| city | month | best lag (h) | r at 0 h | pass |
|---|---|---|---|---|
| guangzhou | 2023-01 | 0 | 0.959 | yes |
| guangzhou | 2023-07 | 0 | 0.974 | yes |
| dubai | 2023-01 | 0 | 0.978 | yes |
| dubai | 2023-07 | 0 | 0.994 | yes |
| lhasa | 2023-01 | 0 | 0.996 | yes |
| lhasa | 2023-07 | 0 | 0.949 | yes |
| singapore | 2023-01 | 0 | 0.953 | yes |
| singapore | 2023-07 | 0 | 0.938 | yes |

**Verdict: PASSED**
