# Stage 19 acceptance: multi-year surrogate and temporal validity

Physics unchanged: `MODEL_VERSION 0.11.0`, parameter set `6.0.0`.

| # | Experiment | Expected |
|---|---|---|
| W0 | migration and tests | green; D1/D2 chunk counts unchanged |
| W1 | create D4 and D5 | D4 is 16 cities x 2019/2021/2023; D5 is the 2024 hold-out |
| W2 | train M5 from D4 | `leave_one_year` is present and training years are `[2019, 2021, 2023]` |
| W3 | evaluate M5 on D2/D5 and M4 on D5 | temporal hold-outs and per-year MAE are recorded |
| W4 | build M5 atlases for 2022/2023/2024 | 2022/2024 are validated only if leave-one-year acceptance passed |
| W5 | re-score Stage 18 atlases | old and ADR 0019 verdicts are reported separately |
| W6 | build M4 for 2024 | atlas is unvalidated and values are indicative |
