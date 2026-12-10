# Stage 3 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional, see ADR 0001-0003):
1. Heat capacities 280 -> 135.7 kJ/(m^2 K) (70 kg / 1.8 m^2). Transients are
   roughly twice as fast; the 2 h case is closer to steady state.
2. Explicit clothing surface temperature with f_cl = 1 + 0.15 clo replaces the
   linearised coupling factor.
3. Gagge 1986 controllers replace the prototype's linear gains.

Evidence status:
- "before (2.0.0)": git commit `ac8c483` (model 0.5.0, set 2.0.0, sha `ebc0c64245c3d751ef4bc00bdb0f3bd4b2b8ed696842009f770e5ec4e6603e71`).
- "after (3.0.0)": **NOT RECORDED (historical)**. Parameter set 3.0.0 was never committed as a fixture
  (history goes 2.0.0 `ac8c483` -> 4.0.0 `59ade2a`) and the model has changed since, so it cannot be
  re-measured. Stage 3's historical test run is `pytest-all.txt` (all benchmark tests PASSED).
  The closest committed later states are recorded in the Stage 5/6/10/13 refresh files.

| metric | before (2.0.0) | after (3.0.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 0.7846 | NOT RECORDED (historical) | - |
| final_core_temperature_improvement_c | 0.1362 | NOT RECORDED (historical) | - |
| average_skin_temperature_improvement_c | 0.43 | NOT RECORDED (historical) | - |

model_parameter_set_sha256: ebc0c642... -> NOT RECORDED (3.0.0 never committed)

Gagge benchmark and port parity were not recorded in 2026-09 either. Re-measured on the **current model
(MODEL_VERSION 0.11.0, parameter set 6.0.0)** with `scripts/acceptance_backlog/gagge_current.py`
(default fixture, 60 min, same scenario as `tests/test_gagge_benchmark.py`):
- Gagge benchmark: core max|dT| = 0.2164 C, skin max|dT| = 0.2921 C (both within the Stage 3 tolerances, `passed = True`).
- Reference port parity (60 min, 70 kg): max|dT| = 0.0111 C (limit 0.05 C).
These are present-day values, not the 3.0.0 values.
