# Docs – Acceptance

來源：`backend/docs/acceptance/`

## Directory Structure
```text
backend/docs/acceptance/legacy-stage-3-two-node-prototype/energy-residual.txt
backend/docs/acceptance/legacy-stage-3-two-node-prototype/pytest-all.txt
backend/docs/acceptance/stage-10-spectral/golden-refresh.md
backend/docs/acceptance/stage-10-spectral/optimization-summary.md
backend/docs/acceptance/stage-11-radiant/optimization-summary.md
backend/docs/acceptance/stage-13-surrogate/README.md
backend/docs/acceptance/stage-13-surrogate/golden-refresh.md
backend/docs/acceptance/stage-13-surrogate/temporal-holdout.md
backend/docs/acceptance/stage-14/README.md
backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-base.md
backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-physics_informed.md
backend/docs/acceptance/stage-15/README.md
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.md
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.md
backend/docs/acceptance/stage-15/validation-report-M3-base.md
backend/docs/acceptance/stage-15/validation-report-M3-pi.md
backend/docs/acceptance/stage-16/README.md
backend/docs/acceptance/stage-17/README.md
backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/README.md
backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/README.md
backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/README.md
backend/docs/acceptance/stage-18/README.md
backend/docs/acceptance/stage-18/atlas-1ea8cb6b-Conventional-like_optics.md
backend/docs/acceptance/stage-18/atlas-1ea8cb6b-RC_base.md
backend/docs/acceptance/stage-18/atlas-60d89080-Conventional-like_optics.md
backend/docs/acceptance/stage-18/atlas-60d89080-RC_base.md
backend/docs/acceptance/stage-19/README.md
backend/docs/acceptance/stage-19/atlas-4b140b92-Conventional-like_optics.md
backend/docs/acceptance/stage-19/atlas-4b140b92-RC_base.md
backend/docs/acceptance/stage-19/atlas-840f6aaa-Conventional-like_optics.md
backend/docs/acceptance/stage-19/atlas-840f6aaa-RC_base.md
backend/docs/acceptance/stage-19/atlas-f88054f8-Conventional-like_optics.md
backend/docs/acceptance/stage-19/atlas-f88054f8-RC_base.md
backend/docs/acceptance/stage-19/rescored/README.md
backend/docs/acceptance/stage-19/temporal-holdout-S16-M4-anchored-base.md
backend/docs/acceptance/stage-19/temporal-holdout-S19-M5-anchored-physics_informed.md
backend/docs/acceptance/stage-2/golden-refresh.md
backend/docs/acceptance/stage-20/README.md
backend/docs/acceptance/stage-21/README.md
backend/docs/acceptance/stage-21/Y2-summary.md
backend/docs/acceptance/stage-21/Y3-summary.md
backend/docs/acceptance/stage-21/Y4-aggressive-summary.md
backend/docs/acceptance/stage-21/Y4-balanced-summary.md
backend/docs/acceptance/stage-21/Y4-point-summary.md
backend/docs/acceptance/stage-21/Y4-summary.md
backend/docs/acceptance/stage-21/Y5b-summary.md
backend/docs/acceptance/stage-22/README.md
backend/docs/acceptance/stage-22/Z0a-hashes.md
backend/docs/acceptance/stage-22/Z10-sites.md
backend/docs/acceptance/stage-22/Z11-prefetch.md
backend/docs/acceptance/stage-22/Z12-refresh.md
backend/docs/acceptance/stage-22/Z3-lag.md
backend/docs/acceptance/stage-22/Z4-agreement.md
backend/docs/acceptance/stage-22/Z5-sky-longwave.md
backend/docs/acceptance/stage-22/Z6-simulate.md
backend/docs/acceptance/stage-22/Z7-batch.md
backend/docs/acceptance/stage-22/Z8-robustness.md
backend/docs/acceptance/stage-3-reference-comparison/golden-refresh.md
backend/docs/acceptance/stage-3-reference-comparison/pytest-all.txt
backend/docs/acceptance/stage-4-material-library/pytest-all.txt
backend/docs/acceptance/stage-5-solar-surface/golden-refresh.md
backend/docs/acceptance/stage-5-solar-surface/pytest-all.txt
backend/docs/acceptance/stage-6-consistency/golden-refresh.md
backend/docs/acceptance/stage-8-observability/README.md
backend/docs/acceptance/stage-9-reliability/drills.md
backend/docs/acceptance/stage-optimization/optimization-summary.md
```

---

## Source Code

### File: `backend/docs/acceptance/legacy-stage-3-two-node-prototype/energy-residual.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
plugins: anyio-4.14.2, cov-7.1.0
collecting ... collected 1 item

tests/test_two_node.py::test_energy_balance_residual_is_small PASSED

============================== warnings summary ===============================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 1 passed, 1 warning in 0.02s =========================

```

### File: `backend/docs/acceptance/legacy-stage-3-two-node-prototype/pytest-all.txt`
```text
Python:
C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
Numba cache:
C:/nc
pythermalcomfort:
C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Lib\site-packages\pythermalcomfort\__init__.py
開始執行測試...
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, cov-7.1.0
collecting ... collected 27 items

tests/test_api.py::test_health_endpoint PASSED                           [  3%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  7%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [ 11%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [ 14%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [ 18%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [ 22%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [ 25%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 29%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 33%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 37%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 40%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 44%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 48%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 51%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 55%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 59%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 62%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 66%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 70%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 74%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 77%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 81%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 85%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 88%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 92%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 96%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [100%]

============================== warnings summary ===============================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 27 passed, 1 warning in 0.31s ========================

```

### File: `backend/docs/acceptance/stage-10-spectral/golden-refresh.md`
```markdown
# Stage 10 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes: four registry constants added (second_radiation_constant,
atmospheric_window_lower/upper_um, emissivity_reference_temperature);
MODEL_VERSION 0.7.0 -> 0.8.0. Both fixture garments are gray, so the selective
path is not exercised.

| metric | before (0.7.0) | after (0.8.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | <fill> | must be 0 |
| final_core_temperature_improvement_c | 1.9117 | <fill> | must be 0 |
| average_skin_temperature_improvement_c | 1.2876 | <fill> | must be 0 |

model_parameter_set_sha256: cab48ac8... -> <fill>
parameter_fingerprint: 10003d40... -> <fill>
```

### File: `backend/docs/acceptance/stage-10-spectral/optimization-summary.md`
```markdown
| name | verdict | best | objective | violation | upper feasible (viol) | min x @ max y | min y @ max x | lower bound binding | plateau |
|---|---|---|---|---|---|---|---|---|---|
| J-tol-1e-4-b | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-5 | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-4 | feasible | {'infrared_emissivity': 0.5} | 0.0 | 0.0 | True (0.0) | None | None | None | None |
| I-Lhasa-min-demand-seed-6 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13281778211284515 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-6: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-5 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278593937575026 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-4 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.1327957833133253 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-3 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13277891656662663 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-2 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278631452581038 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-1 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13279345738295323 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H2 - Jul | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.601119 | 7.196338 | False (7.196338) | None | None | False | 0.008264462809917356 |
| H1 -  Aug | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.81147 | 7.75924 | False (7.75924) | None | None | False | 0.008264462809917356 |
| G2 - Equal to air (shaded) | unconstrained | {'infrared_emissivity': 0.99} | 2.375719 | 0.0 | True (0.0) | None | None | None | None |
| G1 - Air + linear solar gain | unconstrained | {'infrared_emissivity': 0.05} | 4.399347 | 0.0 | True (0.0) | None | None | None | None |
| F2-degree-hours-gradient | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 3.25277 | False (3.25277) | None | None | False | 0.008264462809917356 |
| F1-infeasible-out-of-reach | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 9.03097 | False (9.03097) | None | None | False | 0.008264462809917356 |
| L-W 拉薩權重 2:1 / 1:2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.614 | 0.1 | False | 0.2727272727272727 |
|  ⚠ L-W 拉薩權重 2:1 / 1:2: 27% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.55 | False | 0.3305785123966942 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1: 33% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1） | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.05 | False | 0.2809917355371901 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）: 28% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H Dubai peak_core min, ε [0.05,0.99] | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| Exp-E Guangzhou mult=20 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9885} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=10 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9524} | 0.931483 | 0.831483 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9894} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=4 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9873} | 0.931442 | 0.831442 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=3 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9899} | 0.931444 | 0.8314440000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=2 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9853} | 0.931443 | 0.831443 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=1 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9842} | 0.93145 | 0.83145 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | feasible | {'solar_reflectance': 0.827, 'infrared_emissivity': 0.7751} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| Exp-C Dubai July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5004} | 0.969569 | 2.150069000000004 | False (2.2187320000000015) | None | None | False | 0.008264462809917356 |
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-A Guangzhou peak_skin ≤ 33 | infeasible | {'solar_reflectance': 0.9798, 'infrared_emissivity': 0.9886} | 0.931456 | 3.0220899999999986 | False (3.021630000000002) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9866} | 0.803111 | 0.703111 | False (0.702697) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |

## Seed groups

| first name | n | ρ | ε | objective |
|---|---|---|---|---|
| I-Lhasa-min-demand-seed-6 | 6 | 0.4806 ± 0.0000 | 0.5000 ± 0.0000 | 0.1328 ± 0.0000 |
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | 5 | 0.8854 ± 0.0326 | 0.9150 ± 0.0782 | 0.0000 ± 0.0000 |
| Exp-E Guangzhou mult=10 | 8 | 0.9799 ± 0.0001 | 0.9874 ± 0.0019 | 0.9314 ± 0.0000 |

```

### File: `backend/docs/acceptance/stage-11-radiant/optimization-summary.md`
```markdown
| name | verdict | best | objective | violation | upper feasible (viol) | min x @ max y | min y @ max x | lower bound binding | plateau |
|---|---|---|---|---|---|---|---|---|---|
| S11-F3 Guangzhou Aug degree-hours, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | 2.599091 | 0.3354 | False (0.5342) | None | None | False | 0.008264462809917356 |
| S11-H3 Dubai Jul selective, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | 4.038676 | 1.2582 | False (1.2845) | None | None | False | 0.008264462809917356 |
| S11-G3 Dubai Jul gray eps, physical env, K=40 | unconstrained | {'infrared_emissivity': 0.05} | 39.5111 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env, K=5 | unconstrained | {'infrared_emissivity': 0.05} | 39.5341 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env | unconstrained | {'infrared_emissivity': 0.05} | 39.5228 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 1e-05 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 0.0001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 0.001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-I Lhasa Jul material demand seed 5 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28099027611044414 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 4 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5} | 0.28102028811524615 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 3 | feasible | {'solar_reflectance': 0.6823, 'infrared_emissivity': 0.5} | 0.2811007352941177 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 2 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.2810093337334935 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 1 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28101970288115247 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 42 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5002} | 0.28116919267707086 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 42: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-H2 Dubai Jul selective, MRT = air | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.579197 | 0.9026 | False (0.9026) | None | None | False | 0.008264462809917356 |
| S10-H1 Dubai Jul selective, MRT air+solar | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.786867 | 1.0543 | False (1.0543) | None | None | False | 0.008264462809917356 |
| S10-G2 Dubai Jul gray eps, MRT = air | unconstrained | {'infrared_emissivity': 0.9898} | 39.2552 | 0.0 | True (0.0) | None | None | None | None |
| S10-G1 Dubai Jul gray eps, MRT air+solar | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-F2 Guangzhou Aug degree-hours | feasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 0.0 | True (0.0) | 0.98 | 0.99 | False | 0.008264462809917356 |
| S10-F1 Guangzhou Aug exceedance (rerun Exp-B) | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 0.931436 | 8.31436 | False (8.31436) | None | None | False | 0.008264462809917356 |
| J-tol-1e-4-b | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-5 | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-4 | feasible | {'infrared_emissivity': 0.5} | 0.0 | 0.0 | True (0.0) | None | None | None | None |
| I-Lhasa-min-demand-seed-6 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13281778211284515 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-6: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-5 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278593937575026 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-4 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.1327957833133253 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-3 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13277891656662663 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-2 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278631452581038 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-1 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13279345738295323 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H2 - Jul | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.601119 | 7.196338 | False (7.196338) | None | None | False | 0.008264462809917356 |
| H1 -  Aug | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.81147 | 7.75924 | False (7.75924) | None | None | False | 0.008264462809917356 |
| G2 - Equal to air (shaded) | unconstrained | {'infrared_emissivity': 0.99} | 2.375719 | 0.0 | True (0.0) | None | None | None | None |
| G1 - Air + linear solar gain | unconstrained | {'infrared_emissivity': 0.05} | 4.399347 | 0.0 | True (0.0) | None | None | None | None |
| F2-degree-hours-gradient | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 3.25277 | False (3.25277) | None | None | False | 0.008264462809917356 |
| F1-infeasible-out-of-reach | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 9.03097 | False (9.03097) | None | None | False | 0.008264462809917356 |
| L-W 拉薩權重 2:1 / 1:2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.614 | 0.1 | False | 0.2727272727272727 |
|  ⚠ L-W 拉薩權重 2:1 / 1:2: 27% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.55 | False | 0.3305785123966942 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1: 33% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1） | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.05 | False | 0.2809917355371901 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）: 28% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H Dubai peak_core min, ε [0.05,0.99] | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| Exp-E Guangzhou mult=20 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9885} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=10 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9524} | 0.931483 | 0.831483 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9894} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=4 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9873} | 0.931442 | 0.831442 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=3 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9899} | 0.931444 | 0.8314440000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=2 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9853} | 0.931443 | 0.831443 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=1 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9842} | 0.93145 | 0.83145 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | feasible | {'solar_reflectance': 0.827, 'infrared_emissivity': 0.7751} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| Exp-C Dubai July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5004} | 0.969569 | 2.150069000000004 | False (2.2187320000000015) | None | None | False | 0.008264462809917356 |
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-A Guangzhou peak_skin ≤ 33 | infeasible | {'solar_reflectance': 0.9798, 'infrared_emissivity': 0.9886} | 0.931456 | 3.0220899999999986 | False (3.021630000000002) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9866} | 0.803111 | 0.703111 | False (0.702697) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |

## Seed groups

| first name | n | ρ | ε | objective |
|---|---|---|---|---|
| S10-J Dubai Jul peak core, atol 0.0001 | 3 | — | 0.0500 ± 0.0000 | 39.4968 ± 0.0000 |
| S10-I Lhasa Jul material demand seed 5 | 6 | 0.6822 ± 0.0001 | 0.5000 ± 0.0001 | 0.2811 ± 0.0001 |
| S10-F1 Guangzhou Aug exceedance (rerun Exp-B) | 9 | 0.9799 ± 0.0001 | 0.9877 ± 0.0020 | 0.9314 ± 0.0000 |
| I-Lhasa-min-demand-seed-6 | 6 | 0.4806 ± 0.0000 | 0.5000 ± 0.0000 | 0.1328 ± 0.0000 |
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | 5 | 0.8854 ± 0.0326 | 0.9150 ± 0.0782 | 0.0000 ± 0.0000 |

```

### File: `backend/docs/acceptance/stage-13-surrogate/README.md`
```markdown
# Stage 13 acceptance: P0 fixes, walking, physics-trained surrogate

Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| N0a | Re-run Stage 9 drill 9 (global_large batch, kill -9 worker) | re-queued task on `global_large` | |
| N0b | Golden refresh (golden-refresh.md) | all temperatures unchanged; version labels changed | |
| N0c | Export ZIP of a default batch | README shows ground_energy_balance / brutsaert_cloud | |
| N1 | D3 smoke: create, generate, finalize, train | dataset completed; model completed; report renders | |
| N2 | D1 generation (16 cities x 12 months x 3 days x 512 materials) | <1 % failed chunks; record rows, simulations, wall time, workers | |
| N3 | Train M1 on D1; save /report.md as validation-report.md | leave-one-city and leave-one-season meet thresholds -> accepted | |
| N4 | evaluate_surrogate.py M1 on D2 (2022) | MAE within 1.5x thresholds; coverage >= 0.70 | |
| N5 | Cost: report µs/material vs physics s/simulation; /predict latency for 42 materials | sweep request < 1 s after weather cache warm | |
| N6 | Fallback drills: (a) material outside bounds -> source physics; (b) model with passed=false -> physics; (c) bump MODEL_VERSION locally -> stale=true, training refuses dataset (409) | as stated | |
| N7 | Sweep UI vs physics: 10 random designs, "Verify with physics" | physics value inside interval for >= 7 of 10 | |

If N3 fails: increase material_count to 1024 or sample_days_per_month to 5, or inspect
per-city MAE in the report (a single extreme city, e.g. Lhasa, may need its own dataset).
Do not lower thresholds without recording the reason in ADR 0011.
```

### File: `backend/docs/acceptance/stage-13-surrogate/golden-refresh.md`
```markdown
# Stage 13 golden refresh (Dubai 2023-07-15 12:00, 2 h, legacy_stage1)

Causes: MODEL_PARAMETER_SET_VERSION 5.0.0 -> 6.0.0 (label fix, no constant changed in
Stage 13); MODEL_VERSION 0.10.0 -> 0.11.0 (ADR 0012). The fixture person does not walk.

| metric | before | after | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | <fill> | must be 0 |
| final_core_temperature_improvement_c | 1.9117 | <fill> | must be 0 |
| average_skin_temperature_improvement_c | 1.2876 | <fill> | must be 0 |

parameter_fingerprint: 80d30c26... -> <fill>
```

### File: `backend/docs/acceptance/stage-13-surrogate/temporal-holdout.md`
```markdown
# Temporal hold-out – S13-M1 on 2022

Model `e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca`, dataset `b67ab4d9-0b37-4c17-8603-d43b62b5b6b1`, 3072 rows.

| target | n | MAE | threshold | RMSE | R² | coverage |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1073 | 0.05 | 0.2016 | 0.9801 | 0.719 |
| mean_core_cooling_c | 3072 | 0.0316 | 0.03 | 0.0438 | 0.9851 | 0.697 |
| skin_excess_degree_hours | 3072 | 0.1321 | 0.1 | 0.1893 | 0.9915 | 0.657 |
| peak_core_temperature_c | 3072 | 0.0800 | 0.05 | 0.1174 | 0.9898 | 0.643 |

```

### File: `backend/docs/acceptance/stage-14/README.md`
```markdown
# Stage 14 acceptance

Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| P0a | `alembic upgrade head`; /surrogate lists S13-M1 | M1 "outdated – retrain", not accepted; /predict with its id -> 409 | |
| P0b | Set SURROGATE_CHUNK_TIMEOUT_SECONDS=60, start D3, kill -9 the surrogate worker mid-chunk, restart | within 60 s + reaper interval the chunk is queued again, attempt 2, dataset completes | |
| P1 | `run_stage14_experiments.py --surrogate <D1>`; save both /report.md | conformal_margins non-zero; table of LOCO/LOSO MAE base vs physics_informed | |
| P2 | `evaluate_surrogate.py <M2> <D2>` for both models | physics_informed: in-domain MAE <= 1.5x threshold and coverage >= 0.70 for all 4 targets; record out-of-domain share | |
| P3 | R0 detail page and export ZIP | per city avoided = control - RC; annual = sum of monthly; CSV columns present | |
| P4 | `--robustness`, compare R0..R4 | record mean delta and Spearman per metric for R1..R4 vs R0; "robust ranking" only where rho >= 0.8 | |
| P5 | Export one Stage 12 optimization | ZIP opens; README best design and warnings equal the detail page | |
| P6 | "Duplicate & edit" on R0, change only sky view factor, submit, compare with R3 | request differences list is empty (only name differs) | |

If P2 fails with physics_informed: try material_count 2048 or sample_days_per_month 7
for D1, or exclude the extreme city named by the largest per-city MAE. Do not lower
thresholds without recording the reason in ADR 0011. M7 (Stage 15) requires P2.
```

### File: `backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-base.md`
```markdown
# Temporal hold-out – S14-M2-base on 2022

Model `074c8bff-42a4-499a-9d40-87335c7e80b0` (feature set `base`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1110 | 0.07500000000000001 | 0.2069 | 0.9791 | 0.843 | NO |
| mean_core_cooling_c | 3072 | 0.0316 | 0.045 | 0.0440 | 0.9850 | 0.890 | yes |
| skin_excess_degree_hours | 3072 | 0.1435 | 0.15000000000000002 | 0.2027 | 0.9902 | 0.820 | yes |
| peak_core_temperature_c | 3072 | 0.0738 | 0.07500000000000001 | 0.1087 | 0.9913 | 0.908 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0865 | 0.07500000000000001 | 0.1443 | 0.9817 | 0.879 | NO |
| mean_core_cooling_c | 2752 | 0.0305 | 0.045 | 0.0420 | 0.9844 | 0.908 | yes |
| skin_excess_degree_hours | 2752 | 0.1337 | 0.15000000000000002 | 0.1795 | 0.9904 | 0.837 | yes |
| peak_core_temperature_c | 2752 | 0.0728 | 0.07500000000000001 | 0.1057 | 0.9894 | 0.907 | yes |

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-physics_informed.md`
```markdown
# Temporal hold-out – S14-M2-physics_informed on 2022

Model `fa261ec6-7484-4fc0-9307-0c6d8dc30f4d` (feature set `physics_informed`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1121 | 0.07500000000000001 | 0.2155 | 0.9773 | 0.856 | NO |
| mean_core_cooling_c | 3072 | 0.0329 | 0.045 | 0.0445 | 0.9846 | 0.900 | yes |
| skin_excess_degree_hours | 3072 | 0.1443 | 0.15000000000000002 | 0.2102 | 0.9895 | 0.655 | NO |
| peak_core_temperature_c | 3072 | 0.0803 | 0.07500000000000001 | 0.1199 | 0.9894 | 0.911 | NO |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0872 | 0.07500000000000001 | 0.1531 | 0.9793 | 0.893 | NO |
| mean_core_cooling_c | 2752 | 0.0320 | 0.045 | 0.0427 | 0.9838 | 0.917 | yes |
| skin_excess_degree_hours | 2752 | 0.1312 | 0.15000000000000002 | 0.1812 | 0.9902 | 0.682 | NO |
| peak_core_temperature_c | 2752 | 0.0794 | 0.07500000000000001 | 0.1182 | 0.9868 | 0.912 | NO |

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-15/README.md`
```markdown
# Stage 15 acceptance: anchored-residual surrogate (ADR 0014), screening and warm start (ADR 0015)

Physics unchanged: MODEL_VERSION 0.11.0, parameter set 6.0.0, golden fixture must pass unchanged.
Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Q0a | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | all green; `test_golden_dubai_2h` unchanged | |
| Q0b | `/surrogate` lists S14-M2 models | format 2 still loads; target "Absolute"; /predict without model_id never picks a stale model | |
| Q1 | Backfill D1 and D2 anchors | `anchored_chunks == completed_chunks`; cost = 2 simulations per sample day (record wall time); no chunk refused for weather change | |
| Q2 | Train S15-M3-anchored-{physics_informed, base} on D1 | conformal margins non-zero; record LOCO/LOSO MAE vs S14-M2 for all 4 targets | |
| Q3 (P2) | `evaluate_surrogate.py M3 D2` | at least one M3: in-domain MAE <= 1.5x threshold and coverage >= 0.70 for all 4 targets (Verdict PASSED). Gate for Q4/Q5 | |
| Q4 | Screenings S1-S4 | S1: top1_confirmed true, top-k Spearman >= 0.6, audit MAE <= 1.5x threshold for objective/constraint metrics, physics used <= 5 % of full-physics equivalent. S3 vs S1: record whether pessimistic ranking changes the recommendation. S4: record in-domain share and audit MAE on 2022 | |
| Q5 | W1 warm start, 5 seeds | median evaluation ratio <= 0.7; surrogate final <= LHS final + tolerance in every seed; `initialization.strategy == surrogate` in every surrogate run | |
| Q6 | Fallback drills: (a) optimization with a model whose context differs (e.g. duration 60) -> 422 SURROGATE_CONTEXT_MISMATCH; (b) screening with a rejected model -> 409; (c) bump MODEL_VERSION locally -> stale model: warm start falls back to LHS with a warning, screening -> 409 | as stated | |
| Q7 | UI: train anchored model, backfill button, sweep shows target mode and context simulations, new screening, detail plot and table, optimization "Adopt model context" + surrogate start | all reachable; recommended candidate is a physics result | |

If Q3 fails for both M3 models: read the per-city MAE table of the validation report.
A single climate (e.g. Lhasa or Nairobi highlands) usually dominates; either generate a
dedicated dataset for it or exclude it from the model's domain and record that in ADR 0014.
Do not lower thresholds without recording the reason in ADR 0011. Q4/Q5 are not run
without a passing Q3 (screening refuses rejected models by design).
```

### File: `backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.md`
```markdown
# Temporal hold-out – S15-M3-anchored-base on 2022

Model `96363618-e6df-416d-a67e-70d18c471124` (feature set `base`, target mode `anchored_residual`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0956 | 0.0750 | 0.2013 | 0.9802 | 0.808 | NO |
| mean_core_cooling_c | 3072 | 0.0221 | 0.0450 | 0.0315 | 0.9923 | 0.837 | yes |
| skin_excess_degree_hours | 3072 | 0.0739 | 0.1500 | 0.1054 | 0.9974 | 0.870 | yes |
| peak_core_temperature_c | 3072 | 0.0474 | 0.0750 | 0.0697 | 0.9964 | 0.831 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0721 | 0.0750 | 0.1210 | 0.9871 | 0.835 | yes |
| mean_core_cooling_c | 2752 | 0.0207 | 0.0450 | 0.0285 | 0.9928 | 0.858 | yes |
| skin_excess_degree_hours | 2752 | 0.0694 | 0.1500 | 0.0938 | 0.9974 | 0.864 | yes |
| peak_core_temperature_c | 2752 | 0.0463 | 0.0750 | 0.0674 | 0.9957 | 0.854 | yes |

**Verdict: PASSED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_mean_skin_cooling_c | 4.17% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_skin_exceedance_fraction | 2.08% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.md`
```markdown
# Temporal hold-out – S15-M3-anchored-physics_informed on 2022

Model `b8507ebe-f05b-4ede-8c19-2c063780947c` (feature set `physics_informed`, target mode `anchored_residual`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0890 | 0.0750 | 0.1841 | 0.9834 | 0.821 | NO |
| mean_core_cooling_c | 3072 | 0.0220 | 0.0450 | 0.0314 | 0.9923 | 0.842 | yes |
| skin_excess_degree_hours | 3072 | 0.0694 | 0.1500 | 0.0977 | 0.9977 | 0.892 | yes |
| peak_core_temperature_c | 3072 | 0.0473 | 0.0750 | 0.0694 | 0.9964 | 0.840 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0688 | 0.0750 | 0.1138 | 0.9886 | 0.847 | yes |
| mean_core_cooling_c | 2752 | 0.0209 | 0.0450 | 0.0292 | 0.9924 | 0.859 | yes |
| skin_excess_degree_hours | 2752 | 0.0661 | 0.1500 | 0.0888 | 0.9977 | 0.888 | yes |
| peak_core_temperature_c | 2752 | 0.0465 | 0.0750 | 0.0679 | 0.9956 | 0.861 | yes |

**Verdict: PASSED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_mean_skin_cooling_c | 4.17% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_skin_exceedance_fraction | 2.08% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-15/validation-report-M3-base.md`
```markdown
# Surrogate validation report – S15-M3-anchored-base

- Model: `96363618-e6df-416d-a67e-70d18c471124`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 400000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Verdict: **REJECTED**

## Acceptance checks

| split | target | MAE | threshold | coverage | minimum | passed |
|---|---|---|---|---|---|---|
| leave_one_city | mean_skin_cooling_c | 0.1066 | 0.05 | 0.855 | 0.75 | NO |
| leave_one_city | mean_core_cooling_c | 0.0216 | 0.03 | 0.842 | 0.75 | yes |
| leave_one_city | skin_excess_degree_hours | 0.0792 | 0.1 | 0.885 | 0.75 | yes |
| leave_one_city | peak_core_temperature_c | 0.0501 | 0.05 | 0.833 | 0.75 | NO |
| leave_one_season | mean_skin_cooling_c | 0.0775 | 0.05 | 0.832 | 0.75 | NO |
| leave_one_season | mean_core_cooling_c | 0.0208 | 0.03 | 0.877 | 0.75 | yes |
| leave_one_season | skin_excess_degree_hours | 0.0781 | 0.1 | 0.893 | 0.75 | yes |
| leave_one_season | peak_core_temperature_c | 0.0487 | 0.05 | 0.870 | 0.75 | yes |

## grouped_kfold (5 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0629 | 0.1127 | 0.9849 | 0.852 | 0.2696 |
| mean_core_cooling_c | 400000 | 0.0193 | 0.0275 | 0.9938 | 0.888 | 0.0867 |
| skin_excess_degree_hours | 400000 | 0.0709 | 0.0954 | 0.9974 | 0.892 | 1.0513 |
| peak_core_temperature_c | 400000 | 0.0450 | 0.0676 | 0.9959 | 0.883 | 0.1927 |

## leave_one_city (16 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.1066 | 0.3668 | 0.8405 | 0.855 | 0.2918 |
| mean_core_cooling_c | 400000 | 0.0216 | 0.0312 | 0.9920 | 0.842 | 0.0864 |
| skin_excess_degree_hours | 400000 | 0.0792 | 0.1074 | 0.9967 | 0.885 | 1.0495 |
| peak_core_temperature_c | 400000 | 0.0501 | 0.0771 | 0.9947 | 0.833 | 0.1873 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| cairo | 0.0520 | 0.0206 | 0.0717 | 0.0459 |
| darwin | 0.0503 | 0.0277 | 0.0874 | 0.0677 |
| delhi | 0.0563 | 0.0251 | 0.0872 | 0.0570 |
| dubai | 0.0538 | 0.0296 | 0.1005 | 0.0643 |
| guangzhou | 0.0797 | 0.0189 | 0.0691 | 0.0420 |
| houston | 0.0717 | 0.0194 | 0.0762 | 0.0444 |
| lagos | 0.0444 | 0.0273 | 0.0865 | 0.0689 |
| lhasa | 0.8191 | 0.0161 | 0.0653 | 0.0232 |
| manaus | 0.0439 | 0.0254 | 0.0723 | 0.0680 |
| mexico-city | 0.0523 | 0.0151 | 0.0888 | 0.0328 |
| nairobi | 0.0565 | 0.0118 | 0.0660 | 0.0211 |
| phoenix | 0.0912 | 0.0226 | 0.0830 | 0.0526 |
| riyadh | 0.0714 | 0.0258 | 0.0910 | 0.0708 |
| sao-paulo | 0.0563 | 0.0206 | 0.0823 | 0.0480 |
| singapore | 0.0372 | 0.0229 | 0.0677 | 0.0620 |
| sydney | 0.0670 | 0.0161 | 0.0724 | 0.0337 |

## leave_one_season (4 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0775 | 0.1747 | 0.9638 | 0.832 | 0.2807 |
| mean_core_cooling_c | 400000 | 0.0208 | 0.0300 | 0.9927 | 0.877 | 0.0916 |
| skin_excess_degree_hours | 400000 | 0.0781 | 0.1064 | 0.9967 | 0.893 | 0.9557 |
| peak_core_temperature_c | 400000 | 0.0487 | 0.0742 | 0.9950 | 0.870 | 0.2003 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| DJF | 0.1399 | 0.0166 | 0.0765 | 0.0340 |
| JJA | 0.0509 | 0.0257 | 0.0817 | 0.0611 |
| MAM | 0.0634 | 0.0211 | 0.0844 | 0.0501 |
| SON | 0.0556 | 0.0199 | 0.0698 | 0.0496 |

## Cost

- Surrogate: 81.0 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~909x
- Training time: 6930.2 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-15/validation-report-M3-pi.md`
```markdown
# Surrogate validation report – S15-M3-anchored-physics_informed

- Model: `b8507ebe-f05b-4ede-8c19-2c063780947c`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 400000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Verdict: **REJECTED**

## Acceptance checks

| split | target | MAE | threshold | coverage | minimum | passed |
|---|---|---|---|---|---|---|
| leave_one_city | mean_skin_cooling_c | 0.1034 | 0.05 | 0.854 | 0.75 | NO |
| leave_one_city | mean_core_cooling_c | 0.0221 | 0.03 | 0.844 | 0.75 | yes |
| leave_one_city | skin_excess_degree_hours | 0.0803 | 0.1 | 0.879 | 0.75 | yes |
| leave_one_city | peak_core_temperature_c | 0.0508 | 0.05 | 0.834 | 0.75 | NO |
| leave_one_season | mean_skin_cooling_c | 0.0746 | 0.05 | 0.833 | 0.75 | NO |
| leave_one_season | mean_core_cooling_c | 0.0216 | 0.03 | 0.875 | 0.75 | yes |
| leave_one_season | skin_excess_degree_hours | 0.0775 | 0.1 | 0.883 | 0.75 | yes |
| leave_one_season | peak_core_temperature_c | 0.0487 | 0.05 | 0.874 | 0.75 | yes |

## grouped_kfold (5 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0619 | 0.1111 | 0.9854 | 0.857 | 0.2623 |
| mean_core_cooling_c | 400000 | 0.0197 | 0.0279 | 0.9936 | 0.888 | 0.0880 |
| skin_excess_degree_hours | 400000 | 0.0717 | 0.0965 | 0.9973 | 0.874 | 0.9074 |
| peak_core_temperature_c | 400000 | 0.0452 | 0.0683 | 0.9958 | 0.884 | 0.1916 |

## leave_one_city (16 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.1034 | 0.3584 | 0.8477 | 0.854 | 0.2788 |
| mean_core_cooling_c | 400000 | 0.0221 | 0.0320 | 0.9916 | 0.844 | 0.0887 |
| skin_excess_degree_hours | 400000 | 0.0803 | 0.1099 | 0.9965 | 0.879 | 1.0515 |
| peak_core_temperature_c | 400000 | 0.0508 | 0.0773 | 0.9946 | 0.834 | 0.1910 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| cairo | 0.0497 | 0.0209 | 0.0721 | 0.0478 |
| darwin | 0.0493 | 0.0291 | 0.0888 | 0.0695 |
| delhi | 0.0555 | 0.0260 | 0.0856 | 0.0585 |
| dubai | 0.0564 | 0.0311 | 0.1047 | 0.0657 |
| guangzhou | 0.0802 | 0.0187 | 0.0697 | 0.0420 |
| houston | 0.0632 | 0.0199 | 0.0736 | 0.0440 |
| lagos | 0.0445 | 0.0276 | 0.0829 | 0.0670 |
| lhasa | 0.8025 | 0.0177 | 0.0823 | 0.0285 |
| manaus | 0.0423 | 0.0264 | 0.0792 | 0.0658 |
| mexico-city | 0.0501 | 0.0153 | 0.0831 | 0.0347 |
| nairobi | 0.0509 | 0.0115 | 0.0633 | 0.0211 |
| phoenix | 0.0835 | 0.0233 | 0.0880 | 0.0529 |
| riyadh | 0.0712 | 0.0263 | 0.0933 | 0.0715 |
| sao-paulo | 0.0526 | 0.0208 | 0.0806 | 0.0492 |
| singapore | 0.0378 | 0.0236 | 0.0671 | 0.0609 |
| sydney | 0.0619 | 0.0161 | 0.0702 | 0.0335 |

## leave_one_season (4 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0746 | 0.1648 | 0.9678 | 0.833 | 0.2768 |
| mean_core_cooling_c | 400000 | 0.0216 | 0.0310 | 0.9921 | 0.875 | 0.0925 |
| skin_excess_degree_hours | 400000 | 0.0775 | 0.1050 | 0.9968 | 0.883 | 0.9401 |
| peak_core_temperature_c | 400000 | 0.0487 | 0.0742 | 0.9950 | 0.874 | 0.2040 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| DJF | 0.1292 | 0.0167 | 0.0720 | 0.0345 |
| JJA | 0.0523 | 0.0267 | 0.0842 | 0.0617 |
| MAM | 0.0607 | 0.0219 | 0.0837 | 0.0489 |
| SON | 0.0562 | 0.0210 | 0.0701 | 0.0495 |

## Cost

- Surrogate: 47.7 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~1,543x
- Training time: 7064.9 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-16/README.md`
```markdown
# Stage 16 acceptance: domain-aware, use-specific surrogate acceptance (ADR 0016)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| T0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; M3 models show "prediction"/"rejected" per old status | |
| T1 | Re-run one Stage 15 W1 surrogate seed | `/optimizations/{id}` result has `initialization.strategy == surrogate`; UI panel filled | |
| T2 | `run_stage16_experiments.py --train <D1>`; save both report.md | LOCO in-domain share per group recorded; Lhasa share < others; accepted_uses recorded | |
| T3 | Compare all-row vs in-domain LOCO/LOSO MAE vs M3 | in-domain MAE of each target; record whether prediction is accepted (not required) | |
| T4 | `evaluate_surrogate.py <M4> <D2>` | in-domain share (box + context) >= 0.7; ranking median Spearman >= 0.8 for objective metrics | |
| T5 (= Q4) | `run_stage15_experiments.py --screen <M4>` with M4 accepted for ranking | S1: top1_confirmed, top-k Spearman >= 0.6, audit MAE <= 1.5x threshold, physics <= 5 % of full | |
| T6 (= Q5) | `run_stage15_experiments.py --warm-start <M4>`; `summarize_warm_start.py` | median eval ratio <= 0.7; strategy == surrogate in every surrogate run | |
| T7 | Drills: (a) sweep a city/date far from training -> context distance > radius, source physics; (b) ranking-only model: /predict source never "surrogate", screening allowed; (c) optional `--quantile-sweep`: record accepted_uses and in-domain shares for q = 0.9 / 0.95 / 0.99 | as stated | |

If T2 rejects ranking: read the ranking table. If the regret fails only for
peak_core_temperature_c (small within-day spread), record it; the ranking objective in
S1 is skin_excess_degree_hours. Do not raise regret_factor without recording why in ADR 0016.
```

### File: `backend/docs/acceptance/stage-17/README.md`
```markdown
# Stage 17 acceptance: assumption-robustness studies (ADR 0017)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record raw commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| U0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged | green after the child-ordering fix (study_to_detail orders children by request; regression test added) |
| U1 | `--only U1` Guangzhou Aug ρ × ε | ρ stable at upper bound; ε direction recorded | study aa4b4892: ρ = 0.980 in all 5 variants (spread 0 %). ε **mixed**: raises skin DH in reference, canyon, standing; lowers it in legacy, shaded. Verdict **assumption-dependent**: feasible in legacy/shaded/standing, infeasible in reference (peak core 38.34 C) and canyon (38.49 C). Robust design = reference (ρ 0.98, ε 0.50) by least worst-case violation 0.493 K |
| U2 | `--only U2` Dubai Jul selective | ε_N direction, robust design, soil flag | study 94d51adb: ρ = 0.98 and ε_N = 0.05 stable, ε_N direction **consistent** (raising ε_N always raises skin DH). ε_W **mixed** (0.50 in reference/soil-k5, 0.99 in legacy/shaded/soil-k40). Infeasible in all variants; robust = reference by least violation 1.305. No soil warning (reference uses ground_energy_balance) |
| U3 | `--only U3` Lhasa material demand | ρ envelope; feasible everywhere | study a2686b22: feasible in all 5. Envelope ρ ≥ 0.640 (canyon), ε ≥ 0.500 (all at lower bound). Robust design = canyon (ρ 0.600, ε 0.500), feasible everywhere, worst-case regret 2.21 |
| U4 | diagonal vs child optimum | no "does not reproduce" warning | none in U1, U2, U3 (diagonal equals child best_objective to 1e-6) |
| U5 | cancel a running study | cancelling -> cancelled | (record drill) |
| U6 | kill -9 during one child | child re-queued, study completes | (record drill) |
| U7 | export ZIP | README = detail page | (record drill) |

Finding recorded for ADR 0009: in U2 the optimum ε_W flips between soil-k5 (0.50) and soil-k40 (0.99).
The full-range ε_W effect is only ~0.01 K·h (S11-H3), about 2x the "flat" threshold, so ε_W is
weakly identified under the physical environment; the earlier K4 statement "material conclusions do
not depend on K" holds for ρ and ε_N, not for ε_W.
```

### File: `backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/README.md`
```markdown
# S17-U2 Dubai Jul selective

- Study `94d51adb-00bb-4c40-b202-85c1163cb684`, status completed, model 0.11.0
- City dubai, year 2023, months [7]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, soil-k5, soil-k40

## Conclusions

- Verdict 'infeasible' in all 5 completed variants.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity_window depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity_window raises skin_excess_degree_hours in reference, soil-k5 but lowers it in legacy, shaded, soil-k40: the direction of the material recommendation for infrared_emissivity_window is assumption-dependent.
- Best infrared_emissivity_outside_window is stable across variants: 0.050–0.050 (0% of its search range).
- No variant reaches a feasible infrared_emissivity_window on its requirement map.
- No variant reaches a feasible infrared_emissivity_outside_window on its requirement map.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity_window = 0.500, infrared_emissivity_outside_window = 0.050) has the smallest worst-case constraint violation (1.3).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.

```

### File: `backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/README.md`
```markdown
# S17-U3 Lhasa Jul material demand

- Study `a2686b22-0b11-4465-bc83-8d5e8be7fbc6`, status completed, model 0.11.0
- City lhasa, year 2023, months [7]
- Objective: minimize `material_demand`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- Verdict 'feasible' in all 5 completed variants.
- Best solar_reflectance depends on the assumptions: 0.300 (standing) to 0.600 (canyon), 44% of its search range.
- Best infrared_emissivity is stable across variants: 0.500–0.500 (0% of its search range).
- Increasing infrared_emissivity raises skin_excess_degree_hours in canyon but lowers it in reference, legacy, shaded, standing: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.640 meets the map constraints in all variants (most demanding of the per-variant readings).
- infrared_emissivity ≥ 0.500 meets the map constraints in all variants (most demanding of the per-variant readings).
- Robust design: 'canyon' (solar_reflectance = 0.600, infrared_emissivity = 0.500) is feasible in every variant with the smallest worst-case regret (2.21 objective-scale units).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors
- objective is material_demand: regret compares material demand only; the physics enters through feasibility

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.

```

### File: `backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/README.md`
```markdown
# S17-U1 Guangzhou Aug degree-hours

- Study `aa4b4892-a712-4ee3-b4fd-11029c691eb1`, status completed, model 0.11.0
- City guangzhou, year 2023, months [8]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- The verdict depends on the assumptions: feasible in legacy, shaded, standing; infeasible in reference, canyon.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity raises skin_excess_degree_hours in reference, canyon, standing but lowers it in legacy, shaded: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.980 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- infrared_emissivity ≥ 0.990 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity = 0.500) has the smallest worst-case constraint violation (0.493).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.

```

### File: `backend/docs/acceptance/stage-18/README.md`
```markdown
# Stage 18 acceptance: surrogate climate atlas (ADR 0018)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Use the Stage 16 M4 model.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| V0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; `test_atlas_aggregation_reproduces_global_batch_physics` passes | |
| V1 | `--create <M4> --year 2023` (16 cities, Jan-Dec) | context_simulations = 2 x samples; record build time and in-domain share per city (Lhasa lowest) | |
| V2 | `--query <A2023>` (4 materials) | elapsed_ms < 1000; physics_required cities = share < 0.8 | |
| V3 | `--verify` then `--compare` on A2023 | skin-cooling MAE <= 1.5 x threshold, city Spearman >= 0.8, adaptation-rate MAE <= 10 pp | |
| V4 | V1-V3 with `--year 2022` (temporal hold-out) | same gates; record which fail | |
| V5 | atlas on a ranking-only model | values_trusted false; every city physics_required; ranks present | |
| V6 | bump MODEL_VERSION locally | query -> 409 "stale; rebuild" | |
| V7 | cancel during build | running -> cancelled within one heartbeat (5 s) | |
| V8 | `/query/export` | CSV opens; one row per material x city | |

If V3 passes but V4 fails, the error is temporal drift rather than aggregation: report the 2022 numbers
and keep atlases on unseen years labelled "indicative" until a model trained on several years exists.
Do not loosen the gates without recording the reason in ADR 0018.
```

### File: `backend/docs/acceptance/stage-18/atlas-1ea8cb6b-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `1ea8cb6b-69f9-4302-a167-4911fe7e017a`, batch `4df94b7f-b7b7-4645-8ed0-94aec55fcda5` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.021555 | -0.005408 | 0.090858 | 1.0 | 0.9341 | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 7.5862 | -7.5862 | 42.5595 | 0.8571 | 0.953 | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 7.780581 | 6.633944 | 14.0346 | 1.0 | 0.9735 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.280399 | [0.200, 0.353] | 0.2704 | 0.009999 | True |
| dubai | adaptation_rate_percent | 73.9316 | [73.932, 82.906] | 87.1795 | -13.2479 | True |
| dubai | skin_excess_degree_hours_avoided | 166.455 | [84.555, 803.972] | 154.1109 | 12.3441 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.31862 | [0.216, 0.407] | 0.3285 | -0.00988 | True |
| guangzhou | adaptation_rate_percent | 93.8272 | [62.963, 100.000] | 100.0 | -6.1728 | True |
| guangzhou | skin_excess_degree_hours_avoided | 149.1063 | [64.790, 575.423] | 145.6384 | 3.4679 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 50.0947 | [6.300, 225.007] | 46.3137 | 3.781 | True |
| singapore | annual_mean_skin_cooling_c | 0.364311 | [0.292, 0.405] | 0.3387 | 0.025611 | True |
| singapore | adaptation_rate_percent | 100.0 | [90.984, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 259.7277 | [180.405, 946.869] | 245.6931 | 14.0346 | True |
| delhi | annual_mean_skin_cooling_c | 0.298289 | [0.209, 0.378] | 0.2981 | 0.000189 | True |
| delhi | adaptation_rate_percent | 79.902 | [70.098, 95.098] | 85.2941 | -5.3921 | True |
| delhi | skin_excess_degree_hours_avoided | 170.0293 | [78.383, 727.495] | 161.1005 | 8.9288 | True |
| riyadh | annual_mean_skin_cooling_c | 0.202302 | [0.084, 0.322] | 0.269 | -0.066698 | True |
| riyadh | adaptation_rate_percent | 62.8866 | [21.134, 78.350] | 78.3505 | -15.4639 | True |
| riyadh | skin_excess_degree_hours_avoided | 139.2591 | [28.289, 577.814] | 140.6754 | -1.4163 | True |
| cairo | annual_mean_skin_cooling_c | 0.288544 | [0.205, 0.363] | 0.2785 | 0.010044 | True |
| cairo | adaptation_rate_percent | 72.6776 | [67.213, 83.607] | 79.2746 | -6.597 | True |
| cairo | skin_excess_degree_hours_avoided | 156.5401 | [77.396, 670.830] | 144.6731 | 11.867 | True |
| lagos | annual_mean_skin_cooling_c | 0.369099 | [0.301, 0.413] | 0.3537 | 0.015399 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 243.0952 | [155.577, 873.408] | 240.6254 | 2.4698 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 96.1711 | [20.037, 409.541] | 82.5556 | 13.6155 | True |
| phoenix | annual_mean_skin_cooling_c | 0.275994 | [0.183, 0.366] | 0.2722 | 0.003794 | True |
| phoenix | adaptation_rate_percent | 82.7586 | [53.448, 88.506] | 83.6957 | -0.9371 | True |
| phoenix | skin_excess_degree_hours_avoided | 147.0222 | [73.765, 627.787] | 136.4602 | 10.562 | True |
| houston | annual_mean_skin_cooling_c | 0.333411 | [0.261, 0.407] | 0.3216 | 0.011811 | True |
| houston | adaptation_rate_percent | 91.0714 | [82.143, 100.000] | 100.0 | -8.9286 | True |
| houston | skin_excess_degree_hours_avoided | 151.6412 | [65.481, 596.171] | 155.4242 | -3.783 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.061566 | [0.035, 0.201] | 0.0828 | -0.021234 | True |
| mexico-city | adaptation_rate_percent | 0.0 | [0.000, 100.000] | 0.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 83.6425 | [19.985, 590.745] | 70.625 | 13.0175 | True |
| manaus | annual_mean_skin_cooling_c | 0.361589 | [0.288, 0.406] | 0.3336 | 0.027989 | True |
| manaus | adaptation_rate_percent | 100.0 | [94.505, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 240.2303 | [146.124, 935.937] | 227.7673 | 12.463 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.364088 | [0.266, 0.428] | 0.3559 | 0.008188 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [80.769, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 132.2581 | [61.351, 586.647] | 129.0811 | 3.177 | True |
| darwin | annual_mean_skin_cooling_c | 0.308327 | [0.213, 0.377] | 0.3084 | -7.3e-05 | True |
| darwin | adaptation_rate_percent | 83.2237 | [66.118, 93.421] | 90.1316 | -6.9079 | True |
| darwin | skin_excess_degree_hours_avoided | 226.6665 | [115.200, 924.358] | 221.0785 | 5.588 | True |
| sydney | annual_mean_skin_cooling_c | 0.192042 | [0.128, 0.305] | 0.2829 | -0.090858 | True |
| sydney | adaptation_rate_percent | 31.25 | [31.250, 65.625] | 73.8095 | -42.5595 | True |
| sydney | skin_excess_degree_hours_avoided | 81.0536 | [12.739, 353.388] | 85.0274 | -3.9738 | True |


```

### File: `backend/docs/acceptance/stage-18/atlas-1ea8cb6b-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `1ea8cb6b-69f9-4302-a167-4911fe7e017a`, batch `8ecceb41-206e-4425-a175-3ce0f05519a9` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.058193 | 0.033419 | 0.173139 | 0.8571 | 0.9429 | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 9.514119 | 4.915294 | 25.2503 | 0.875 | 1.0 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.339834 | [1.238, 1.341] | 1.2785 | 0.061334 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 814.9465 | [778.416, 846.328] | 800.2994 | 14.6471 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.223756 | [1.153, 1.225] | 1.1886 | 0.035156 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 577.343 | [555.569, 611.198] | 571.7072 | 5.6358 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 228.3933 | [214.750, 234.107] | 203.143 | 25.2503 | True |
| singapore | annual_mean_skin_cooling_c | 1.469857 | [1.395, 1.470] | 1.4409 | 0.028957 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 945.2819 | [919.666, 1005.965] | 943.1964 | 2.0855 | True |
| delhi | annual_mean_skin_cooling_c | 1.291829 | [1.209, 1.294] | 1.2515 | 0.040329 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 730.6945 | [705.944, 766.965] | 711.69 | 19.0045 | True |
| riyadh | annual_mean_skin_cooling_c | 1.045415 | [0.929, 1.046] | 0.972 | 0.073415 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 578.9414 | [550.455, 598.880] | 574.1418 | 4.7996 | True |
| cairo | annual_mean_skin_cooling_c | 1.28162 | [1.192, 1.283] | 1.1867 | 0.09492 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 673.7017 | [650.649, 698.841] | 654.7877 | 18.914 | True |
| lagos | annual_mean_skin_cooling_c | 1.562579 | [1.471, 1.564] | 1.5358 | 0.026779 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 862.2653 | [846.460, 919.591] | 869.7352 | -7.4699 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 408.3445 | [392.443, 425.151] | 405.3368 | 3.0077 | True |
| phoenix | annual_mean_skin_cooling_c | 1.295922 | [1.181, 1.297] | 1.2192 | 0.076722 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 634.4322 | [605.726, 653.934] | 629.0413 | 5.3909 | True |
| houston | annual_mean_skin_cooling_c | 1.465426 | [1.368, 1.467] | 1.4657 | -0.000274 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 600.2577 | [577.396, 624.600] | 601.0226 | -0.7649 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.912372 | [0.835, 0.912] | 0.8457 | 0.066672 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 587.2818 | [571.034, 614.120] | 591.2191 | -3.9373 | True |
| manaus | annual_mean_skin_cooling_c | 1.526567 | [1.434, 1.527] | 1.4893 | 0.037267 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 935.7394 | [911.556, 983.604] | 932.264 | 3.4754 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.36723 | [1.276, 1.367] | 1.3166 | 0.05063 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 585.8121 | [568.321, 616.060] | 582.9745 | 2.8376 | True |
| darwin | annual_mean_skin_cooling_c | 1.390104 | [1.288, 1.391] | 1.341 | 0.049104 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 931.0722 | [901.592, 977.801] | 920.6853 | 10.3869 | True |
| sydney | annual_mean_skin_cooling_c | 1.091761 | [0.996, 1.092] | 1.2649 | -0.173139 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 355.2812 | [339.519, 369.849] | 379.8997 | -24.6185 | True |


```

### File: `backend/docs/acceptance/stage-18/atlas-60d89080-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `89146012-4ced-4b36-a499-5063ced5cec4` (completed). Verdict: **FAILED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.031172 | -0.019813 | 0.139719 | 1.0 | 0.3791 | 0.07500000000000001 | False |
| adaptation_rate_percent | 13 | 8.347715 | -8.347715 | 65.5172 | 0.9231 | 0.5967 | 10.0 | True |
| skin_excess_degree_hours_avoided | 15 | 11.449473 | 11.449473 | 23.9638 | 1.0 | 0.9786 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.285491 | [0.203, 0.378] | 0.3027 | -0.017209 | True |
| dubai | adaptation_rate_percent | 82.4034 | [65.236, 95.708] | 88.6792 | -6.2758 | True |
| dubai | skin_excess_degree_hours_avoided | 204.7721 | [123.022, 812.790] | 186.7602 | 18.0119 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.322443 | [0.241, 0.395] | 0.3101 | 0.012343 | True |
| guangzhou | adaptation_rate_percent | 92.3077 | [78.322, 92.308] | 92.3077 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 171.3118 | [97.770, 591.805] | 153.811 | 17.5008 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | adaptation_rate_percent | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | skin_excess_degree_hours_avoided | 46.3836 | [-2.163, 292.656] | 43.8857 | None | atlas in-domain share below the minimum |
| singapore | annual_mean_skin_cooling_c | 0.334032 | [0.246, 0.422] | 0.3432 | -0.009168 | True |
| singapore | adaptation_rate_percent | 100.0 | [63.158, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 243.2484 | [123.063, 802.978] | 238.9077 | 4.3407 | True |
| delhi | annual_mean_skin_cooling_c | 0.308042 | [0.220, 0.410] | 0.3132 | -0.005158 | True |
| delhi | adaptation_rate_percent | 95.3271 | [71.495, 95.327] | 95.3271 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 190.3058 | [103.076, 759.616] | 176.8791 | 13.4267 | True |
| riyadh | annual_mean_skin_cooling_c | 0.203133 | [0.080, 0.305] | 0.2452 | -0.042067 | True |
| riyadh | adaptation_rate_percent | 57.0093 | [28.505, 71.028] | 71.028 | -14.0187 | True |
| riyadh | skin_excess_degree_hours_avoided | 142.5499 | [37.419, 545.671] | 138.5936 | 3.9563 | True |
| cairo | annual_mean_skin_cooling_c | 0.26521 | [0.170, 0.358] | 0.3102 | -0.04499 | True |
| cairo | adaptation_rate_percent | 82.0809 | [46.821, 82.081] | 82.0809 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 161.7906 | [71.200, 587.871] | 147.7668 | 14.0238 | True |
| lagos | annual_mean_skin_cooling_c | 0.315471 | [0.245, 0.385] | 0.3136 | 0.001871 | True |
| lagos | adaptation_rate_percent | 74.6835 | [74.683, 100.000] | 74.6835 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 235.3515 | [148.735, 809.337] | 219.3032 | 16.0483 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 92.1068 | [23.226, 479.263] | 79.4751 | 12.6317 | True |
| phoenix | annual_mean_skin_cooling_c | 0.282477 | [0.203, 0.365] | 0.2768 | 0.005677 | True |
| phoenix | adaptation_rate_percent | 77.5956 | [61.202, 83.607] | 83.6066 | -6.011 | True |
| phoenix | skin_excess_degree_hours_avoided | 139.3889 | [61.398, 701.172] | 138.3488 | 1.0401 | True |
| houston | annual_mean_skin_cooling_c | 0.337483 | [0.272, 0.375] | 0.3184 | 0.019083 | True |
| houston | adaptation_rate_percent | 83.7398 | [83.740, 91.870] | 100.0 | -16.2602 | True |
| houston | skin_excess_degree_hours_avoided | 156.4351 | [73.866, 664.108] | 147.995 | 8.4401 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 92.5363 | [27.553, 663.145] | 68.5725 | 23.9638 | True |
| manaus | annual_mean_skin_cooling_c | 0.363153 | [0.296, 0.406] | 0.3368 | 0.026353 | True |
| manaus | adaptation_rate_percent | 100.0 | [95.556, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 252.8144 | [159.010, 971.332] | 232.7614 | 20.053 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.205381 | [0.138, 0.378] | 0.3451 | -0.139719 | True |
| sao-paulo | adaptation_rate_percent | 34.4828 | [0.000, 100.000] | 100.0 | -65.5172 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 117.8687 | [38.154, 482.218] | 116.4403 | 1.4284 | True |
| darwin | annual_mean_skin_cooling_c | 0.312209 | [0.229, 0.377] | 0.3037 | 0.008509 | True |
| darwin | adaptation_rate_percent | 85.6643 | [67.832, 92.657] | 86.1017 | -0.4374 | True |
| darwin | skin_excess_degree_hours_avoided | 222.1933 | [112.923, 961.810] | 213.6145 | 8.5788 | True |
| sydney | annual_mean_skin_cooling_c | 0.295309 | [0.210, 0.404] | 0.3684 | -0.073091 | True |
| sydney | adaptation_rate_percent | 100.0 | [50.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 91.421 | [23.480, 390.758] | 83.1233 | 8.2977 | True |


```

### File: `backend/docs/acceptance/stage-18/atlas-60d89080-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `6b675e5d-3b61-48e0-8304-88f3bbf83b4c` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.044259 | 0.043355 | 0.072847 | 0.9231 | 0.989 | 0.07500000000000001 | True |
| adaptation_rate_percent | 13 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 15 | 12.816753 | 9.04706 | 40.0674 | 0.8 | 0.9929 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.268024 | [1.177, 1.272] | 1.2739 | -0.005876 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 817.4572 | [783.934, 848.054] | 808.2673 | 9.1899 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.293152 | [1.214, 1.293] | 1.2595 | 0.033652 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 586.665 | [570.093, 624.315] | 572.784 | 13.881 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | adaptation_rate_percent | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | skin_excess_degree_hours_avoided | 292.0615 | [278.937, 306.386] | 245.2219 | None | atlas in-domain share below the minimum |
| singapore | annual_mean_skin_cooling_c | 1.341141 | [1.254, 1.341] | 1.3041 | 0.037041 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 799.6994 | [781.897, 856.261] | 799.3054 | 0.394 | True |
| delhi | annual_mean_skin_cooling_c | 1.378328 | [1.275, 1.381] | 1.3285 | 0.049828 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 766.3209 | [736.380, 796.297] | 735.2327 | 31.0882 | True |
| riyadh | annual_mean_skin_cooling_c | 1.007047 | [0.891, 1.007] | 0.9342 | 0.072847 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 549.7565 | [518.773, 569.806] | 539.0211 | 10.7354 | True |
| cairo | annual_mean_skin_cooling_c | 1.150402 | [1.062, 1.153] | 1.0965 | 0.053902 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 594.8489 | [572.198, 612.241] | 584.1528 | 10.6961 | True |
| lagos | annual_mean_skin_cooling_c | 1.351715 | [1.276, 1.352] | 1.3189 | 0.032815 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 800.4477 | [784.873, 857.120] | 805.664 | -5.2163 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 475.2954 | [458.231, 499.624] | 475.3666 | -0.0712 | True |
| phoenix | annual_mean_skin_cooling_c | 1.382855 | [1.267, 1.385] | 1.3235 | 0.059355 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 706.4906 | [677.654, 726.027] | 697.499 | 8.9916 | True |
| houston | annual_mean_skin_cooling_c | 1.564516 | [1.467, 1.565] | 1.5263 | 0.038216 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 664.315 | [646.691, 694.277] | 624.2476 | 40.0674 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 654.9555 | [640.517, 688.516] | 666.7636 | -11.8081 | True |
| manaus | annual_mean_skin_cooling_c | 1.582888 | [1.485, 1.583] | 1.5423 | 0.040588 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 967.3152 | [945.592, 1021.689] | 967.6597 | -0.3445 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.115216 | [1.033, 1.116] | 1.0565 | 0.058716 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 481.8153 | [465.029, 506.412] | 478.5458 | 3.2695 | True |
| darwin | annual_mean_skin_cooling_c | 1.43255 | [1.337, 1.434] | 1.4092 | 0.02335 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 960.0269 | [937.960, 1014.852] | 970.8595 | -10.8326 | True |
| sydney | annual_mean_skin_cooling_c | 1.263976 | [1.174, 1.264] | 1.1948 | 0.069176 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 390.9357 | [376.626, 409.010] | 355.2702 | 35.6655 | True |


```

### File: `backend/docs/acceptance/stage-19/README.md`
```markdown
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

```

### File: `backend/docs/acceptance/stage-19/atlas-4b140b92-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `4b140b92-4ccc-4e7a-819a-0db6e4e90d26`, batch `dad18416-b8ea-48bc-9180-c28ca52c81da` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.027902 | -0.025254 | 0.083242 | 1.0 | 0.8022 | 0.034673 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 8.596257 | -8.182886 | 26.1905 | 0.7857 | 0.8212 | 10.573714 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 15.847381 | -15.763331 | 27.6902 | 1.0 | 0.9912 | 58.693057 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.312054 | [0.258, 0.372] | 0.3226 | -0.010546 | True |
| dubai | adaptation_rate_percent | 91.0714 | [81.250, 100.000] | 95.9184 | -4.847 | True |
| dubai | skin_excess_degree_hours_avoided | 151.3018 | [125.169, 863.278] | 177.8664 | -26.5646 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.273852 | [0.223, 0.366] | 0.3132 | -0.039348 | True |
| guangzhou | adaptation_rate_percent | 91.129 | [65.323, 91.129] | 100.0 | -8.871 | True |
| guangzhou | skin_excess_degree_hours_avoided | 136.8529 | [63.067, 555.985] | 144.6498 | -7.7969 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 47.6936 | [3.146, 268.822] | 47.0212 | 0.6724 | True |
| singapore | annual_mean_skin_cooling_c | 0.32016 | [0.301, 0.382] | 0.3422 | -0.02204 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 239.2589 | [188.803, 917.716] | 254.2605 | -15.0016 | True |
| delhi | annual_mean_skin_cooling_c | 0.280278 | [0.214, 0.365] | 0.3196 | -0.039322 | True |
| delhi | adaptation_rate_percent | 84.375 | [63.021, 94.792] | 95.7265 | -11.3515 | True |
| delhi | skin_excess_degree_hours_avoided | 155.3155 | [106.996, 730.210] | 181.5648 | -26.2493 | True |
| riyadh | annual_mean_skin_cooling_c | 0.234388 | [0.088, 0.283] | 0.242 | -0.007612 | True |
| riyadh | adaptation_rate_percent | 68.0 | [31.556, 77.333] | 65.1064 | 2.8936 | True |
| riyadh | skin_excess_degree_hours_avoided | 119.166 | [49.717, 604.864] | 142.2314 | -23.0654 | True |
| cairo | annual_mean_skin_cooling_c | 0.311612 | [0.235, 0.369] | 0.323 | -0.011388 | True |
| cairo | adaptation_rate_percent | 86.2745 | [73.203, 92.811] | 92.8105 | -6.536 | True |
| cairo | skin_excess_degree_hours_avoided | 125.0819 | [78.794, 665.196] | 141.219 | -16.1371 | True |
| lagos | annual_mean_skin_cooling_c | 0.31976 | [0.279, 0.386] | 0.3398 | -0.02004 | True |
| lagos | adaptation_rate_percent | 100.0 | [82.099, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 195.2312 | [124.808, 842.544] | 222.9214 | -27.6902 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 70.1051 | [28.956, 497.597] | 74.7495 | -4.6444 | True |
| phoenix | annual_mean_skin_cooling_c | 0.28273 | [0.168, 0.331] | 0.2697 | 0.01303 | True |
| phoenix | adaptation_rate_percent | 79.2208 | [39.610, 85.714] | 87.3563 | -8.1355 | True |
| phoenix | skin_excess_degree_hours_avoided | 125.8779 | [64.435, 637.974] | 142.4313 | -16.5534 | True |
| houston | annual_mean_skin_cooling_c | 0.304093 | [0.269, 0.384] | 0.324 | -0.019907 | True |
| houston | adaptation_rate_percent | 100.0 | [74.390, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 119.6907 | [67.075, 564.876] | 125.1493 | -5.4586 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.239008 | [0.078, 0.292] | 0.2335 | 0.005508 | True |
| mexico-city | adaptation_rate_percent | 60.7843 | [0.000, 80.392] | 80.3922 | -19.6079 | True |
| mexico-city | skin_excess_degree_hours_avoided | 79.9145 | [38.592, 653.136] | 91.4322 | -11.5177 | True |
| manaus | annual_mean_skin_cooling_c | 0.323988 | [0.292, 0.381] | 0.3356 | -0.011612 | True |
| manaus | adaptation_rate_percent | 100.0 | [95.868, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 210.3555 | [169.272, 1007.522] | 232.4558 | -22.1003 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.224158 | [0.107, 0.325] | 0.3074 | -0.083242 | True |
| sao-paulo | adaptation_rate_percent | 50.0 | [0.000, 100.000] | 76.1905 | -26.1905 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 100.4077 | [46.966, 541.557] | 111.6604 | -11.2527 | True |
| darwin | annual_mean_skin_cooling_c | 0.27925 | [0.220, 0.366] | 0.3225 | -0.04325 | True |
| darwin | adaptation_rate_percent | 89.7959 | [69.048, 100.000] | 96.7105 | -6.9146 | True |
| darwin | skin_excess_degree_hours_avoided | 202.0938 | [133.488, 957.374] | 228.9493 | -26.8555 | True |
| sydney | annual_mean_skin_cooling_c | 0.283115 | [0.208, 0.385] | 0.3469 | -0.063785 | True |
| sydney | adaptation_rate_percent | 75.0 | [50.000, 100.000] | 100.0 | -25.0 | True |
| sydney | skin_excess_degree_hours_avoided | 91.6562 | [41.693, 391.199] | 103.6542 | -11.998 | True |

- city rank agreement of annual_mean_skin_cooling_c is reported, not gated: physics spread across cities 0.035 °C < 2 x MAE limit 0.075 (ADR 0019)

```

### File: `backend/docs/acceptance/stage-19/atlas-4b140b92-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `4b140b92-4ccc-4e7a-819a-0db6e4e90d26`, batch `e7dee29f-2d38-46dc-85fe-0356b3437937` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.033629 | 0.033225 | 0.130322 | 0.9286 | 0.978 | 0.19843 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 15.346406 | 9.441331 | 40.5537 | 0.6875 | 0.9882 | 206.422907 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.39481 | [1.340, 1.432] | 1.3843 | 0.01051 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 866.4586 | [840.770, 899.043] | 873.3961 | -6.9375 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.277787 | [1.220, 1.292] | 1.2329 | 0.044887 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 558.9734 | [541.143, 578.996] | 549.8247 | 9.1487 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 270.3029 | [258.857, 272.942] | 229.7492 | 40.5537 | True |
| singapore | annual_mean_skin_cooling_c | 1.440074 | [1.380, 1.448] | 1.4167 | 0.023374 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 926.9352 | [904.501, 958.056] | 916.4132 | 10.522 | True |
| delhi | annual_mean_skin_cooling_c | 1.244264 | [1.184, 1.270] | 1.2165 | 0.027764 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 734.5383 | [713.049, 754.416] | 745.452 | -10.9137 | True |
| riyadh | annual_mean_skin_cooling_c | 1.017749 | [0.925, 1.038] | 0.9639 | 0.053849 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 609.8455 | [583.312, 626.144] | 602.6584 | 7.1871 | True |
| cairo | annual_mean_skin_cooling_c | 1.332046 | [1.262, 1.363] | 1.3161 | 0.015946 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 663.9586 | [645.107, 687.559] | 663.893 | 0.0656 | True |
| lagos | annual_mean_skin_cooling_c | 1.509635 | [1.438, 1.525] | 1.488 | 0.021635 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 851.9393 | [827.581, 879.808] | 841.2419 | 10.6974 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 490.5429 | [471.398, 513.186] | 496.2617 | -5.7188 | True |
| phoenix | annual_mean_skin_cooling_c | 1.304676 | [1.223, 1.345] | 1.3075 | -0.002824 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 644.756 | [617.013, 660.036] | 665.6257 | -20.8697 | True |
| houston | annual_mean_skin_cooling_c | 1.58084 | [1.505, 1.604] | 1.5616 | 0.01924 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 569.7686 | [552.368, 586.897] | 531.1961 | 38.5725 | True |
| mexico-city | annual_mean_skin_cooling_c | 1.064622 | [0.939, 1.065] | 0.9343 | 0.130322 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 656.7708 | [629.021, 678.384] | 659.5717 | -2.8009 | True |
| manaus | annual_mean_skin_cooling_c | 1.551871 | [1.495, 1.581] | 1.5488 | 0.003071 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 1012.2792 | [990.903, 1049.828] | 984.8899 | 27.3893 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.058291 | [0.977, 1.076] | 1.0076 | 0.050691 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 544.5045 | [525.447, 561.058] | 525.493 | 19.0115 | True |
| darwin | annual_mean_skin_cooling_c | 1.437074 | [1.356, 1.460] | 1.4254 | 0.011674 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 972.1701 | [940.854, 1000.607] | 949.768 | 22.4021 | True |
| sydney | annual_mean_skin_cooling_c | 1.268312 | [1.183, 1.278] | 1.2133 | 0.055012 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 391.8339 | [380.283, 403.238] | 379.0819 | 12.752 | True |


```

### File: `backend/docs/acceptance/stage-19/atlas-840f6aaa-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `840f6aaa-b76d-4b03-9ff0-a77df21f8d36`, batch `d797f4fc-dda5-46d8-8db9-fa1a43109cc5` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.025762 | -0.017026 | 0.049704 | 1.0 | 0.9077 | 0.065318 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 7.478771 | -3.737271 | 26.1905 | 0.7857 | 0.5679 | 25.070401 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 19.962931 | -19.962931 | 34.4311 | 1.0 | 0.9529 | 58.739612 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.255313 | [0.193, 0.329] | 0.2704 | -0.015087 | True |
| dubai | adaptation_rate_percent | 81.3084 | [71.495, 85.981] | 87.1795 | -5.8711 | True |
| dubai | skin_excess_degree_hours_avoided | 126.7213 | [78.437, 787.019] | 154.1109 | -27.3896 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.278796 | [0.221, 0.370] | 0.3285 | -0.049704 | True |
| guangzhou | adaptation_rate_percent | 81.4815 | [62.963, 100.000] | 100.0 | -18.5185 | True |
| guangzhou | skin_excess_degree_hours_avoided | 127.3815 | [72.365, 586.960] | 145.6384 | -18.2569 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 38.684 | [1.236, 226.064] | 46.3137 | -7.6297 | True |
| singapore | annual_mean_skin_cooling_c | 0.311228 | [0.296, 0.380] | 0.3387 | -0.027472 | True |
| singapore | adaptation_rate_percent | 100.0 | [90.984, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 226.9135 | [184.987, 944.495] | 245.6931 | -18.7796 | True |
| delhi | annual_mean_skin_cooling_c | 0.276195 | [0.204, 0.354] | 0.2981 | -0.021905 | True |
| delhi | adaptation_rate_percent | 84.456 | [68.394, 94.819] | 85.2941 | -0.8381 | True |
| delhi | skin_excess_degree_hours_avoided | 137.7151 | [78.820, 727.206] | 161.1005 | -23.3854 | True |
| riyadh | annual_mean_skin_cooling_c | 0.228134 | [0.071, 0.300] | 0.269 | -0.040866 | True |
| riyadh | adaptation_rate_percent | 73.1959 | [15.979, 73.196] | 78.3505 | -5.1546 | True |
| riyadh | skin_excess_degree_hours_avoided | 106.2443 | [32.781, 575.441] | 140.6754 | -34.4311 | True |
| cairo | annual_mean_skin_cooling_c | 0.289587 | [0.205, 0.334] | 0.2785 | 0.011087 | True |
| cairo | adaptation_rate_percent | 72.6776 | [72.678, 83.607] | 79.2746 | -6.597 | True |
| cairo | skin_excess_degree_hours_avoided | 134.6654 | [87.226, 668.457] | 144.6731 | -10.0077 | True |
| lagos | annual_mean_skin_cooling_c | 0.326261 | [0.293, 0.401] | 0.3537 | -0.027439 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 219.3078 | [163.015, 871.034] | 240.6254 | -21.3176 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 76.5051 | [27.174, 406.636] | 82.5556 | -6.0505 | True |
| phoenix | annual_mean_skin_cooling_c | 0.255809 | [0.168, 0.320] | 0.2722 | -0.016391 | True |
| phoenix | adaptation_rate_percent | 80.5195 | [53.896, 80.519] | 83.6957 | -3.1762 | True |
| phoenix | skin_excess_degree_hours_avoided | 116.2246 | [70.502, 608.938] | 136.4602 | -20.2356 | True |
| houston | annual_mean_skin_cooling_c | 0.302249 | [0.251, 0.370] | 0.3216 | -0.019351 | True |
| houston | adaptation_rate_percent | 91.0714 | [82.143, 100.000] | 100.0 | -8.9286 | True |
| houston | skin_excess_degree_hours_avoided | 126.0872 | [69.597, 593.797] | 155.4242 | -29.337 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.126717 | [0.043, 0.201] | 0.0828 | 0.043917 | True |
| mexico-city | adaptation_rate_percent | 0.0 | [0.000, 100.000] | 0.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 64.2924 | [25.757, 588.373] | 70.625 | -6.3326 | True |
| manaus | annual_mean_skin_cooling_c | 0.30858 | [0.283, 0.378] | 0.3336 | -0.02502 | True |
| manaus | adaptation_rate_percent | 100.0 | [94.505, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 203.9098 | [157.181, 933.563] | 227.7673 | -23.8575 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.327398 | [0.257, 0.391] | 0.3559 | -0.028502 | True |
| sao-paulo | adaptation_rate_percent | 80.7692 | [80.769, 100.000] | 100.0 | -19.2308 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 112.5368 | [67.323, 600.695] | 129.0811 | -16.5443 | True |
| darwin | annual_mean_skin_cooling_c | 0.28062 | [0.201, 0.355] | 0.3084 | -0.02778 | True |
| darwin | adaptation_rate_percent | 79.9342 | [66.118, 93.421] | 90.1316 | -10.1974 | True |
| darwin | skin_excess_degree_hours_avoided | 187.0526 | [118.202, 921.984] | 221.0785 | -34.0259 | True |
| sydney | annual_mean_skin_cooling_c | 0.289052 | [0.166, 0.360] | 0.2829 | 0.006152 | True |
| sydney | adaptation_rate_percent | 100.0 | [47.619, 100.000] | 73.8095 | 26.1905 | True |
| sydney | skin_excess_degree_hours_avoided | 63.2015 | [23.726, 356.239] | 85.0274 | -21.8259 | True |

- city rank agreement of annual_mean_skin_cooling_c is reported, not gated: physics spread across cities 0.065 °C < 2 x MAE limit 0.075 (ADR 0019)

```

### File: `backend/docs/acceptance/stage-19/atlas-840f6aaa-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `840f6aaa-b76d-4b03-9ff0-a77df21f8d36`, batch `8ad351c6-c486-4bf8-966a-72fd3e50a009` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.033957 | 0.03054 | 0.103859 | 0.8571 | 0.9604 | 0.184944 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 12.149056 | 7.074606 | 24.9298 | 0.6875 | 0.9794 | 204.438707 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.300587 | [1.229, 1.332] | 1.2785 | 0.022087 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 796.988 | [768.884, 821.784] | 800.2994 | -3.3114 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.225109 | [1.166, 1.234] | 1.1886 | 0.036509 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 596.637 | [576.578, 612.477] | 571.7072 | 24.9298 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 227.3913 | [219.012, 232.994] | 203.143 | 24.2483 | True |
| singapore | annual_mean_skin_cooling_c | 1.462606 | [1.404, 1.472] | 1.4409 | 0.021706 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 954.2267 | [932.596, 985.334] | 943.1964 | 11.0303 | True |
| delhi | annual_mean_skin_cooling_c | 1.278021 | [1.214, 1.303] | 1.2515 | 0.026521 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 734.0562 | [711.875, 754.896] | 711.69 | 22.3662 | True |
| riyadh | annual_mean_skin_cooling_c | 1.02799 | [0.922, 1.041] | 0.972 | 0.05599 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 583.4962 | [555.440, 597.061] | 574.1418 | 9.3544 | True |
| cairo | annual_mean_skin_cooling_c | 1.274177 | [1.194, 1.295] | 1.1867 | 0.087477 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 670.049 | [649.308, 690.724] | 654.7877 | 15.2613 | True |
| lagos | annual_mean_skin_cooling_c | 1.543781 | [1.474, 1.562] | 1.5358 | 0.007981 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 874.825 | [857.123, 907.594] | 869.7352 | 5.0898 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 406.2206 | [389.231, 416.958] | 405.3368 | 0.8838 | True |
| phoenix | annual_mean_skin_cooling_c | 1.237888 | [1.153, 1.274] | 1.2192 | 0.018688 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 616.478 | [588.575, 633.765] | 629.0413 | -12.5633 | True |
| houston | annual_mean_skin_cooling_c | 1.441777 | [1.377, 1.465] | 1.4657 | -0.023923 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 600.8505 | [581.314, 615.959] | 601.0226 | -0.1721 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.949559 | [0.844, 0.950] | 0.8457 | 0.103859 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 588.7605 | [565.641, 608.185] | 591.2191 | -2.4586 | True |
| manaus | annual_mean_skin_cooling_c | 1.49113 | [1.443, 1.523] | 1.4893 | 0.00183 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 940.9769 | [919.933, 972.317] | 932.264 | 8.7129 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.349288 | [1.280, 1.370] | 1.3166 | 0.032688 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 602.623 | [586.315, 623.660] | 582.9745 | 19.6485 | True |
| darwin | annual_mean_skin_cooling_c | 1.371184 | [1.288, 1.396] | 1.341 | 0.030184 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 932.9493 | [906.604, 964.533] | 920.6853 | 12.264 | True |
| sydney | annual_mean_skin_cooling_c | 1.270862 | [1.162, 1.281] | 1.2649 | 0.005962 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 357.8095 | [344.260, 367.663] | 379.8997 | -22.0902 | True |


```

### File: `backend/docs/acceptance/stage-19/atlas-f88054f8-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `f88054f8-5241-4cf3-b749-3d426a2ca4a5`, batch `7a3c8bf3-37c7-474e-8232-3339f1f58f09` (running). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 2 | 0.014894 | -0.014894 | 0.017953 | 1.0 | None | 0.0037 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 2 | 4.27385 | -4.27385 | 6.993 | 1.0 | None | 1.81425 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 2 | 10.88965 | -10.10645 | 20.9961 | 1.0 | None | 16.4746 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.290866 | [0.198, 0.347] | 0.3027 | -0.011834 | True |
| dubai | adaptation_rate_percent | 87.1245 | [60.515, 91.416] | 88.6792 | -1.5547 | True |
| dubai | skin_excess_degree_hours_avoided | 165.7641 | [121.547, 810.386] | 186.7602 | -20.9961 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.292147 | [0.249, 0.369] | 0.3101 | -0.017953 | True |
| guangzhou | adaptation_rate_percent | 85.3147 | [78.322, 92.308] | 92.3077 | -6.993 | True |
| guangzhou | skin_excess_degree_hours_avoided | 154.5942 | [96.131, 590.259] | 153.811 | 0.7832 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | physics city is running |
| lhasa | adaptation_rate_percent | None | — | None | None | physics city is running |
| lhasa | skin_excess_degree_hours_avoided | 36.7363 | [3.663, 264.889] | None | None | physics city is running |
| singapore | annual_mean_skin_cooling_c | 0.298509 | [0.249, 0.385] | None | None | physics city is running |
| singapore | adaptation_rate_percent | 100.0 | [72.807, 100.000] | None | None | physics city is running |
| singapore | skin_excess_degree_hours_avoided | 213.8194 | [126.010, 800.604] | None | None | physics city is running |
| delhi | annual_mean_skin_cooling_c | 0.298887 | [0.215, 0.358] | None | None | physics city is queued |
| delhi | adaptation_rate_percent | 88.587 | [77.717, 94.565] | None | None | physics city is queued |
| delhi | skin_excess_degree_hours_avoided | 155.6791 | [104.826, 713.186] | None | None | physics city is queued |
| riyadh | annual_mean_skin_cooling_c | 0.232903 | [0.079, 0.287] | None | None | physics city is queued |
| riyadh | adaptation_rate_percent | 68.0412 | [21.134, 73.196] | None | None | physics city is queued |
| riyadh | skin_excess_degree_hours_avoided | 119.1962 | [39.700, 541.188] | None | None | physics city is queued |
| cairo | annual_mean_skin_cooling_c | 0.275734 | [0.168, 0.332] | None | None | physics city is queued |
| cairo | adaptation_rate_percent | 76.3006 | [46.821, 82.081] | None | None | physics city is queued |
| cairo | skin_excess_degree_hours_avoided | 134.138 | [82.094, 588.837] | None | None | physics city is queued |
| lagos | annual_mean_skin_cooling_c | 0.267871 | [0.239, 0.345] | None | None | physics city is queued |
| lagos | adaptation_rate_percent | 74.6835 | [74.683, 100.000] | None | None | physics city is queued |
| lagos | skin_excess_degree_hours_avoided | 202.3302 | [146.996, 806.963] | None | None | physics city is queued |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| nairobi | adaptation_rate_percent | None | — | None | None | physics city is queued |
| nairobi | skin_excess_degree_hours_avoided | 76.5345 | [27.453, 476.667] | None | None | physics city is queued |
| phoenix | annual_mean_skin_cooling_c | 0.276691 | [0.182, 0.338] | None | None | physics city is queued |
| phoenix | adaptation_rate_percent | 77.5956 | [61.202, 83.607] | None | None | physics city is queued |
| phoenix | skin_excess_degree_hours_avoided | 114.1854 | [68.563, 698.798] | None | None | physics city is queued |
| houston | annual_mean_skin_cooling_c | 0.294027 | [0.240, 0.366] | None | None | physics city is queued |
| houston | adaptation_rate_percent | 83.7398 | [83.740, 100.000] | None | None | physics city is queued |
| houston | skin_excess_degree_hours_avoided | 120.7477 | [71.634, 625.582] | None | None | physics city is queued |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| mexico-city | adaptation_rate_percent | None | — | None | None | physics city is queued |
| mexico-city | skin_excess_degree_hours_avoided | 75.2912 | [43.181, 662.670] | None | None | physics city is queued |
| manaus | annual_mean_skin_cooling_c | 0.318622 | [0.287, 0.379] | None | None | physics city is queued |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| manaus | skin_excess_degree_hours_avoided | 211.979 | [160.841, 968.959] | None | None | physics city is queued |
| sao-paulo | annual_mean_skin_cooling_c | 0.219867 | [0.120, 0.333] | None | None | physics city is queued |
| sao-paulo | adaptation_rate_percent | 65.5172 | [0.000, 100.000] | None | None | physics city is queued |
| sao-paulo | skin_excess_degree_hours_avoided | 96.6863 | [45.755, 479.845] | None | None | physics city is queued |
| darwin | annual_mean_skin_cooling_c | 0.27322 | [0.212, 0.357] | None | None | physics city is queued |
| darwin | adaptation_rate_percent | 85.1449 | [66.667, 92.391] | None | None | physics city is queued |
| darwin | skin_excess_degree_hours_avoided | 184.9738 | [125.252, 946.261] | None | None | physics city is queued |
| sydney | annual_mean_skin_cooling_c | 0.326035 | [0.185, 0.355] | None | None | physics city is queued |
| sydney | adaptation_rate_percent | 100.0 | [50.000, 100.000] | None | None | physics city is queued |
| sydney | skin_excess_degree_hours_avoided | 68.8415 | [24.909, 366.577] | None | None | physics city is queued |

- verification batch is running; comparison is provisional
- city rank agreement needs at least 3 compared cities

```

### File: `backend/docs/acceptance/stage-19/atlas-f88054f8-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `f88054f8-5241-4cf3-b749-3d426a2ca4a5`, batch `ae09635b-c59c-4dfc-b466-6b6d7fc255af` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.034686 | 0.023307 | 0.0686 | 0.9231 | 0.9505 | 0.167106 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 13 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 10.04175 | 4.529262 | 21.7594 | 0.875 | 0.9882 | 196.654945 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.247753 | [1.178, 1.279] | 1.2739 | -0.026147 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 811.8131 | [787.545, 839.621] | 808.2673 | 3.5458 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.290941 | [1.231, 1.309] | 1.2595 | 0.031441 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 594.5434 | [574.916, 613.783] | 572.784 | 21.7594 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 263.4661 | [252.231, 273.807] | 245.2219 | 18.2442 | True |
| singapore | annual_mean_skin_cooling_c | 1.330334 | [1.266, 1.346] | 1.3041 | 0.026234 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 813.7628 | [792.623, 838.779] | 799.3054 | 14.4574 | True |
| delhi | annual_mean_skin_cooling_c | 1.299381 | [1.231, 1.321] | 1.3285 | -0.029119 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 718.6811 | [695.267, 736.366] | 735.2327 | -16.5516 | True |
| riyadh | annual_mean_skin_cooling_c | 0.995747 | [0.904, 1.013] | 0.9342 | 0.061547 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 549.8268 | [522.846, 561.471] | 539.0211 | 10.8057 | True |
| cairo | annual_mean_skin_cooling_c | 1.153933 | [1.059, 1.168] | 1.0965 | 0.057433 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 594.6249 | [576.086, 606.191] | 584.1528 | 10.4721 | True |
| lagos | annual_mean_skin_cooling_c | 1.337819 | [1.276, 1.349] | 1.3189 | 0.018919 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 811.6203 | [794.878, 842.065] | 805.664 | 5.9563 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 474.1813 | [454.629, 493.264] | 475.3666 | -1.1853 | True |
| phoenix | annual_mean_skin_cooling_c | 1.366591 | [1.279, 1.405] | 1.3235 | 0.043091 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 703.091 | [676.990, 723.679] | 697.499 | 5.592 | True |
| houston | annual_mean_skin_cooling_c | 1.533685 | [1.463, 1.560] | 1.5263 | 0.007385 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 628.2749 | [614.459, 648.655] | 624.2476 | 4.0273 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 657.151 | [632.762, 683.498] | 666.7636 | -9.6126 | True |
| manaus | annual_mean_skin_cooling_c | 1.545347 | [1.491, 1.573] | 1.5423 | 0.003047 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 974.103 | [949.634, 1009.830] | 967.6597 | 6.4433 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.11576 | [1.033, 1.119] | 1.0565 | 0.05926 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 482.844 | [466.845, 497.368] | 478.5458 | 4.2982 | True |
| darwin | annual_mean_skin_cooling_c | 1.390505 | [1.321, 1.412] | 1.4092 | -0.018695 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 954.1091 | [930.655, 989.585] | 970.8595 | -16.7504 | True |
| sydney | annual_mean_skin_cooling_c | 1.2634 | [1.173, 1.278] | 1.1948 | 0.0686 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 366.2366 | [353.502, 379.672] | 355.2702 | 10.9664 | True |


```

### File: `backend/docs/acceptance/stage-19/rescored/README.md`
```markdown
# Stage 18 verifications re-scored under ADR 0019

Same physics batches; only the city rank gate differs.

| atlas | material | n | MAE | limit | Spearman | physics spread | rank gated | Stage 18 | ADR 0019 |
|---|---|---|---|---|---|---|---|---|---|
| 60d89080 | RC base | 13 | 0.044259 | 0.07500000000000001 | 0.989 | 0.167106 | True | PASSED | PASSED |
| 60d89080 | Conventional-like optics | 13 | 0.031172 | 0.07500000000000001 | 0.3791 | 0.029997 | False | FAILED | PASSED |
| 1ea8cb6b | RC base | 14 | 0.058193 | 0.07500000000000001 | 0.9429 | 0.184944 | True | PASSED | PASSED |
| 1ea8cb6b | Conventional-like optics | 14 | 0.021555 | 0.07500000000000001 | 0.9341 | 0.065318 | False | PASSED | PASSED |

```

### File: `backend/docs/acceptance/stage-19/temporal-holdout-S16-M4-anchored-base.md`
```markdown
# Temporal hold-out – S16-M4-anchored-base on 2024

Training years: 2023; hold-out years: 2024.

Model `a98e5b18-38fe-42bc-a9ac-419870089a91` (feature set `base`, target mode `anchored_residual`), dataset `4bdc24f0-081f-4db7-aa64-1a1caa908cb0`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1029 | 0.0750 | 0.1937 | 0.9815 | 0.806 | NO |
| mean_core_cooling_c | 3072 | 0.0193 | 0.0450 | 0.0291 | 0.9911 | 0.867 | yes |
| skin_excess_degree_hours | 3072 | 0.0706 | 0.1500 | 0.1018 | 0.9975 | 0.897 | yes |
| peak_core_temperature_c | 3072 | 0.0394 | 0.0750 | 0.0612 | 0.9971 | 0.879 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0755 | 0.0750 | 0.1101 | 0.9909 | 0.823 | NO |
| mean_core_cooling_c | 2752 | 0.0192 | 0.0450 | 0.0288 | 0.9911 | 0.865 | yes |
| skin_excess_degree_hours | 2752 | 0.0714 | 0.1500 | 0.1019 | 0.9971 | 0.891 | yes |
| peak_core_temperature_c | 2752 | 0.0399 | 0.0750 | 0.0620 | 0.9964 | 0.882 | yes |

## Within-day ranking (in-domain rows)

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 43 | 0.993 | 0.0068 | 0.0241 |
| mean_core_cooling_c | 43 | 0.992 | 0.0055 | 0.0202 |
| skin_excess_degree_hours | 40 | 0.993 | 0.0066 | 0.0293 |
| peak_core_temperature_c | 43 | 0.989 | 0.0055 | 0.0179 |

**Verdict: FAILED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 4.17% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_core_excess_degree_hours | 2.08% |
| anchor_mean_skin_cooling_c | 2.08% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_peak_skin_temperature_c | 2.08% |
| anchor_skin_excess_degree_hours | 2.08% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| context_distance (joint, radius 1.989) | 6.25% |

```

### File: `backend/docs/acceptance/stage-19/temporal-holdout-S19-M5-anchored-physics_informed.md`
```markdown
# Temporal hold-out – S19-M5-anchored-physics_informed on 2024

Training years: 2019, 2021, 2023; hold-out years: 2024.

Model `f4a625e3-8e03-4649-abad-35a89ceda61d` (feature set `physics_informed`, target mode `anchored_residual`), dataset `4bdc24f0-081f-4db7-aa64-1a1caa908cb0`, 3072 rows, 2880 in-domain (93.8%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0922 | 0.0750 | 0.1622 | 0.9870 | 0.777 | NO |
| mean_core_cooling_c | 3072 | 0.0202 | 0.0450 | 0.0303 | 0.9903 | 0.835 | yes |
| skin_excess_degree_hours | 3072 | 0.0751 | 0.1500 | 0.1042 | 0.9974 | 0.834 | yes |
| peak_core_temperature_c | 3072 | 0.0442 | 0.0750 | 0.0710 | 0.9962 | 0.851 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2880 | 0.0901 | 0.0750 | 0.1608 | 0.9864 | 0.779 | NO |
| mean_core_cooling_c | 2880 | 0.0200 | 0.0450 | 0.0299 | 0.9901 | 0.833 | yes |
| skin_excess_degree_hours | 2880 | 0.0736 | 0.1500 | 0.1015 | 0.9971 | 0.831 | yes |
| peak_core_temperature_c | 2880 | 0.0440 | 0.0750 | 0.0710 | 0.9952 | 0.850 | yes |

## Within-day ranking (in-domain rows)

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 45 | 0.993 | 0.0028 | 0.0083 |
| mean_core_cooling_c | 45 | 0.993 | 0.0049 | 0.0158 |
| skin_excess_degree_hours | 40 | 0.992 | 0.0086 | 0.0288 |
| peak_core_temperature_c | 45 | 0.989 | 0.0059 | 0.0223 |

**Verdict: FAILED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| anchor_core_exceedance_fraction | 2.08% |
| anchor_core_excess_degree_hours | 2.08% |
| anchor_mean_skin_cooling_c | 2.08% |
| anchor_mean_skin_temperature_c | 2.08% |
| anchor_peak_core_temperature_c | 2.08% |
| anchor_skin_exceedance_fraction | 2.08% |
| anchor_skin_excess_degree_hours | 2.08% |
| context_distance (joint, radius 1.844) | 2.08% |

```

### File: `backend/docs/acceptance/stage-2/golden-refresh.md`
```markdown
# Stage 2 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Cause: evaporation limited by explicit Re,cl. Previous factor 1/(1 + 0.45·clo·h_c)
was equivalent to Re,cl ≈ 27.3·clo m²·Pa/W; new default derivation R_cl/(LR·i_cl)
with i_cl = 0.45 gives Re,cl ≈ 20.9·clo m²·Pa/W (control 0.5 clo: 13.6 → 10.4;
RC 0.4 clo: 10.9 → 8.4). Expect slightly lower skin temperatures for both garments.

| metric | before | after | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 1.3193 | <fill> | |
| final_core_temperature_improvement_c | 0.6571 | <fill> | |
| average_skin_temperature_improvement_c | 0.9531 | <fill> | |

model_parameter_set_sha256: <fill>
```

### File: `backend/docs/acceptance/stage-20/README.md`
```markdown
# Stage 20 acceptance: regime-aware surrogate and aggregate acceptance (ADR 0020)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| X9 | frontend: `npm test`, `npm run lint`, `npm run build`; `pytest tests/test_frontend_mirrors.py` | green | `npm test`: 50 passed; lint passed; build passed; frontend mirror: 8 passed |
| F-1 | training form: absolute target hides regime_informed | as specified | Implemented |
| F-2/F-3 | chunk panel shows anchor_format; state backfill polls until N/N | as specified | Implemented |
| F-4 | regime training without state anchors | 409 message shown | Backend/API connected |
| F-5 | model detail page: per-day vs aggregate, acceptance by use, aggregate and regime tables | as specified | Implemented |
| F-6 | aggregate-only model badges and links | aggregate + ranking; no trusted /predict | Implemented |
| F-7 | atlas form pre-fills model aggregate rules; mismatch note and reset | as specified | Implemented |
| F-8 | atlas query badge "values trusted (aggregate use)" and mismatch warning | as specified | Implemented |

```

### File: `backend/docs/acceptance/stage-21/README.md`
```markdown
# Stage 21 acceptance: surrogate-assisted inverse design (ADR 0021)

Physics remains unchanged (`MODEL_VERSION 0.11.0`, parameter set `6.0.0`). Record commands
and observed values; an entry with no value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Y0 | targeted and full pytest; frontend lint/test/build | green; golden unchanged | |
| Y0a | re-render Stage 19 atlas f88054f8 after completion | running batch: PASSED/FAILED becomes PROVISIONAL; completed batch: real verdict | NOT RUN: `Y0a-trigger.json` contains `{"detail":"Not Found"}` (atlas id not found); rerun with the full atlas id |
| Y0b | atlas on aggregate-only model | accepted where aggregate use applies; values_trusted is temporal/use-gated | |
| Y1 | `/optimizations/estimate` for Y2 | assisted optimizer budget <= 0.3 x physics DE budget | |
| Y2 | Guangzhou Aug skin DH, peak core <= 38, seeds 1-5 | median ratio <= 0.35; objective gate passes | PASSED: median ratio 0.281; delta objective 0.0000 in all seeds (both infeasible; best rho 0.98, eps 0.5) (`Y2-summary.md`) |
| Y3 | Y2 with `ranking=point` | record delta and median ratio compared with pessimistic | identical to pessimistic: delta 0.0000, median ratio 0.281 (`Y3-summary.md`) |
| Y4 | Lhasa Jul material_demand with skin-DH constraint | feasibility and objective PASS in all seeds | default settings FAILED (ratio 0.419, delta +0.22..+0.62); `point` FAILED (0.391, +0.43); aggressive objective ok but ratio 0.596 FAILED; balanced settings PASSED (ratio 0.313, delta +0.011..+0.035) (`Y4-*-summary.md`; ADR 0021 Stage 22 amendment) |
| Y5 | Dubai Jul 3 variables, if supported | PASS or record failing seed and stop_reason | 3 variables not supported by the model: 422 `SURROGATE_CONTEXT_MISMATCH` (window emissivities are not model variables) (`Y5-run.log`); gray 2-variable Y5b PASSED, ratio 0.147 (`Y5b-summary.md`) |
| Y6 | fallback drills: out-of-domain, mismatched duration, stale model, unreliable model | specified fallback or 422 behavior | |
| Y7 | cancel during surrogate round; kill worker during infill | bounded cancel/lease recovery | |
| Y8 | robustness with surrogate-assisted base | 422/validation rejection | |
| Y9 | export Y2 assisted job | README includes Search section matching result.search | |
| Y10 | UI: choose Surrogate-assisted on `/optimizations/new` | Initialization locked to Latin hypercube; estimate shows physics DE budget and ratio <= 30%; invalid radius disables Start | |
| Y11 | UI: Y2 result page | Search card matches `result.search`; diamonds and dashed rounds/polish boundary are visible | |
| Y12 | UI: atlas verification while batch runs | PROVISIONAL badge, real verdict after batch completion | |
| Y13 | UI: robustness from assisted job | conversion notice is shown and plain physics study submits | |

```

### File: `backend/docs/acceptance/stage-21/Y2-summary.md`
```markdown
# Y2-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 722 / 209 | 0.289 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 2 | infeasible / infeasible | +0.0000 | 617 / 208 | 0.337 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 3 | infeasible / infeasible | +0.0000 | 743 / 208 | 0.280 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 4 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 5 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |

Median evaluation ratio: 0.281
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y3-summary.md`
```markdown
# Y2-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 722 / 209 | 0.289 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 2 | infeasible / infeasible | +0.0000 | 617 / 208 | 0.337 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 3 | infeasible / infeasible | +0.0000 | 743 / 208 | 0.280 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 4 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 5 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |

Median evaluation ratio: 0.281
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y4-aggressive-summary.md`
```markdown
# Y4-base-aggressive: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | -0.0010 | 628 / 373 | 0.594 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805798, 'infrared_emissivity': 0.500085} | yes |
| 2 | feasible / feasible | +0.0007 | 626 / 373 | 0.596 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805864, 'infrared_emissivity': 0.500019} | yes |
| 3 | feasible / feasible | -0.0014 | 626 / 369 | 0.589 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805819, 'infrared_emissivity': 0.500001} | yes |
| 4 | feasible / feasible | +0.0000 | 626 / 375 | 0.599 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.8058, 'infrared_emissivity': 0.500022} | yes |
| 5 | feasible / feasible | +0.0034 | 627 / 376 | 0.600 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.806162, 'infrared_emissivity': 0.50017} | yes |

Median evaluation ratio: 0.596
**Verdict: FAILED**

```

### File: `backend/docs/acceptance/stage-21/Y4-balanced-summary.md`
```markdown
# Y4-base-balanced: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.0347 | 628 / 195 | 0.311 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.810733, 'infrared_emissivity': 0.50002} | yes |
| 2 | feasible / feasible | +0.0105 | 626 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.806873, 'infrared_emissivity': 0.500256} | yes |
| 3 | feasible / feasible | +0.0215 | 626 / 193 | 0.308 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.808576, 'infrared_emissivity': 0.500262} | yes |
| 4 | feasible / feasible | +0.0195 | 626 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.806575, 'infrared_emissivity': 0.501371} | yes |
| 5 | feasible / feasible | +0.0227 | 627 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.808133, 'infrared_emissivity': 0.500641} | yes |

Median evaluation ratio: 0.313
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y4-point-summary.md`
```markdown
# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.4321 | 628 / 243 | 0.387 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864646, 'infrared_emissivity': 0.500119} | NO |
| 2 | feasible / feasible | +0.4322 | 626 / 246 | 0.393 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.86449, 'infrared_emissivity': 0.500065} | NO |
| 3 | feasible / feasible | +0.4334 | 626 / 245 | 0.391 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864608, 'infrared_emissivity': 0.500245} | NO |
| 4 | feasible / feasible | +0.4326 | 626 / 246 | 0.393 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864652, 'infrared_emissivity': 0.500005} | NO |
| 5 | feasible / feasible | +0.4308 | 627 / 243 | 0.388 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864488, 'infrared_emissivity': 0.500021} | NO |

Median evaluation ratio: 0.391
**Verdict: FAILED**

```

### File: `backend/docs/acceptance/stage-21/Y4-summary.md`
```markdown
# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.6231 | 628 / 263 | 0.419 | surrogate_assisted (trust_region_converged, 8 rounds) | {'solar_reflectance': 0.890761, 'infrared_emissivity': 0.500024} | NO |
| 2 | feasible / feasible | +0.2167 | 626 / 252 | 0.403 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.806891, 'infrared_emissivity': 0.520454} | NO |
| 3 | feasible / feasible | +0.6191 | 626 / 257 | 0.411 | surrogate_assisted (trust_region_converged, 7 rounds) | {'solar_reflectance': 0.889937, 'infrared_emissivity': 0.500196} | NO |
| 4 | feasible / feasible | +0.6210 | 626 / 270 | 0.431 | surrogate_assisted (trust_region_converged, 9 rounds) | {'solar_reflectance': 0.890272, 'infrared_emissivity': 0.500004} | NO |
| 5 | feasible / feasible | +0.6216 | 627 / 270 | 0.431 | surrogate_assisted (trust_region_converged, 9 rounds) | {'solar_reflectance': 0.889898, 'infrared_emissivity': 0.500407} | NO |

Median evaluation ratio: 0.419
**Verdict: FAILED**

```

### File: `backend/docs/acceptance/stage-21/Y5b-summary.md`
```markdown
# Y5b-dubai-gray: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 624 / 92 | 0.147 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 2 | infeasible / infeasible | +0.0000 | 625 / 99 | 0.158 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 3 | infeasible / infeasible | +0.0000 | 623 / 91 | 0.146 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 4 | infeasible / infeasible | +0.0000 | 626 / 92 | 0.147 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 5 | infeasible / infeasible | +0.0000 | 626 / 92 | 0.147 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |

Median evaluation ratio: 0.147
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/README.md`
```markdown
# Stage 22 acceptance: multi-source weather and data-source robustness (ADR 0022)

Physics is unchanged (`MODEL_VERSION 0.11.0`, parameter set `6.0.0`). Record commands
and observed values; a row without a value is not accepted. The `simulate`, `batch` and
`robustness` subcommands take an ERA5 request JSON (`--base`, like the Stage 21 `Y*-base.json`)
and add `environment_assumptions.weather_source` themselves.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Z0 | full pytest; frontend `npm run lint`, `npm test`, `npm run build` | green; golden unchanged | pytest `572 passed` (526 Stage 21 + 46 Stage 22, golden unchanged, `sidecars: 0`); frontend `npm run lint` clean, `npm test` `86/86` (15 files), `npx next build --webpack` passed (26 routes incl. `/weather` and `/weather/compare`) |
| Z0a | `python scripts/run_stage22_experiments.py hashes` | 0 context-hash mismatches | 37 rows (datasets + models), 0 mismatches, PASSED (`Z0a-hashes.md`) |
| Z1 | `python scripts/capture_power_fixture.py --city dubai --date 2023-07-15` | units W/m^2 (or Wh/m^2), %, C, m/s; fill -999; GHI peak near local solar noon | POWER Hourly API `v2.10.5` (`MERRA2`, `SYN1DEG`): radiative fluxes `Wh/m^2`, `CLOUD_AMT`/`RH2M` `%`, `T2M`/`TS` `C`, `WS10M` `m/s`, `fill_value=-999.0`, 48 UTC keys, GHI peak at `12:00+04:00` (`828 W/m^2`); saved to `tests/fixtures/weather/nasa_power_dubai_2023-07-15.json`, PASSED |
| Z2 | `GET /weather/history?city_id=dubai&start_time_local=2023-07-16T10:00:00&source=nasa_power` twice | no gap in window; second `from_cache=true`; `source_id=nasa_power` | HTTP 200 (5 points, `gaps=0`, `source_id=nasa_power`); 1st `from_cache=false`, 2nd `from_cache=true`, PASSED |
| Z3 | `python scripts/run_stage22_experiments.py compare --cities guangzhou,dubai,lhasa,singapore --months 2023-01,2023-07` | best GHI lag 0 h everywhere (`Z3-lag.md`) | best lag `0 h` in `8/8` city-months (`r` at `0 h`: `0.938–0.996`), PASSED (`Z3-lag.md`) |
| Z4 | same run, `Z4-agreement.md` | record bias/RMSE; T `r >= 0.80`, GHI `r >= 0.85` | 745 aligned hours each; GHI `r = 0.938–0.996`, T `r = 0.848–0.947`; lowland T RMSE `0.98–2.48 C`, Lhasa (3650 m, no POWER elevation downscaling) T bias `-4.78` to `-5.68 C`, PASSED (`Z4-agreement.md`) |
| Z5 | same run, `Z5-sky-longwave.md` | record sky rules vs POWER `ALLSKY_SFC_LW_DWN` | `brutsaert_cloud` lowers RMSE vs clear-sky `swinbank` in Guangzhou & Singapore (`24.0–36.3` vs `33.9–50.6 W/m^2` on POWER inputs) with a `+18.6` to `+35.5 W/m^2` warm-sky bias in deep tropical cloudiness (high clouds emit below `T_air`), RECORDED (`Z5-sky-longwave.md`) |
| Z6 | `python scripts/run_stage22_experiments.py simulate --base experiments/z6-dubai-2h.json` | both succeed; POWER result lists the TS substitution; record delta mean skin cooling | ERA5 mean skin cooling `1.2716 C` (final `2.1358 C`), POWER `0.9227 C` (final `1.6477 C`, `Delta = -0.3489 C`), POWER lists `soil_temperature_c <- NASA POWER TS`, PASSED (`Z6-simulate.md`) |
| Z7 | `python scripts/run_stage22_experiments.py batch --base experiments/z7-4cities-jul.json` | both complete; record city deltas and Spearman | ERA5 `82d8b865` & POWER `67386bc4` completed (4/4 cities); `skin_excess_degree_hours_avoided` and `core_excess_degree_hours_avoided` Spearman `1.000` (`rc_core_exceedance_days` `0.8889`); Dubai/Guangzhou mean skin cooling `Delta = -0.200 / -0.153 C`, PASSED (`Z7-batch-comparison.json`) |
| Z8 | `python scripts/run_stage22_experiments.py robustness --base experiments/z8-guangzhou-aug.json` | study completes; record spread, stability and effect direction | study `23351dc5` completed: both `infeasible` (`verdict_consistent=true`), best `rho=0.980` (`spread=0%`, `stable=true`, sign `-1`), best `eps=0.500` (`spread=0%`, `stable=true`, sign `+1`), cross-evaluation `max_regret=0.0`, PASSED (`Z8-robustness.json`) |
| Z9 | Y2 assisted request with `weather_source=nasa_power` and ERA5 model `0e61a0c7-...` | 422 `SURROGATE_CONTEXT_MISMATCH` with issue `weather_source: model open_meteo_era5 vs request nasa_power` | HTTP 422 `{"code": "SURROGATE_CONTEXT_MISMATCH", "issues": ["weather_source: model open_meteo_era5 vs request nasa_power"]}`, PASSED |
| Z10 | `POST /weather/sites` kuwait-city -> simulation -> 1-month batch -> `DELETE` | hidden from lists; batch detail still loads; `dubai` id -> 409 | `dubai` -> HTTP 409; `kuwait-city` -> HTTP 201, sim mean skin cooling `1.2872 C`, batch `24a080db` `completed`; `DELETE` -> HTTP 200, absent from `/sites` and `/cities`, batch `24a080db` reloads HTTP 200 (`completed`), PASSED (`Z10-sites.md`) |
| Z11 | `python scripts/run_stage22_experiments.py prefetch --cities dubai,guangzhou --start 2023-06 --end 2023-08` | second run all cached; catalog lists entries; a batch on those months downloads nothing | ERA5 run 1/2: `6 cached`; POWER run 1: `6 downloaded`, run 2: `6 cached` (`0 failed`); catalog recorded 24 entries (`2.48 MB`), PASSED (`Z11-prefetch.md`) |
| Z12 | `WEATHER_REFRESH_ENABLED=true`, `WEATHER_REFRESH_CITY_IDS=dubai`; run `weather.refresh_recent` twice | first fetches the latest complete month; second cached | target `dubai` `2026-11`: run 1 `downloaded` (`737` points, `0` gaps), run 2 `cached` (`737` points, `0` gaps), PASSED (`Z12-refresh.md`) |
| Z13 | POWER `2000-06-15` and `2026-12-08`; ERA5 `2026-12-08` | 422 with explicit message; ERA5 behaviour unchanged | POWER `2000-06-15` -> 422 (`start on 2001-01-01`); POWER `2026-12-08` -> 422 (`no later than 2026-12-02`); ERA5 `2026-12-08` -> 422 (`no later than 2026-12-04`), PASSED |
| Z14 | UI: environment fields source select (preset change keeps the source); `/weather` sources, sites, prefetch, catalog; `/weather/compare` tables; result page source badge | as specified | implemented and verified via unit tests (`weather-sources.test.ts` 24/24, `environment-assumptions.test.ts` 3/3), backend mirror test (`test_weather_sources_are_mirrored`), and Next.js static route build (`/weather`, `/weather/compare`) |

```

### File: `backend/docs/acceptance/stage-22/Z0a-hashes.md`
```markdown
# Z0a: surrogate context hashes after Stage 22

Command: `python scripts/run_stage22_experiments.py hashes`

Rows checked: 37; mismatches: 0

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z10-sites.md`
```markdown
# Z10: custom site lifecycle (`kuwait-city`)

- Built-in id collision (`POST /weather/sites` with `id=dubai`): HTTP 409
- Create `kuwait-city`: HTTP 201, warnings `[]`
- Simulation (`2023-07-15T10:00`, 2 h): HTTP 200, average skin improvement `1.2872` C
- 1-month batch `24a080db-87b1-427c-978d-5e70456c1b7e`: status `completed`
- Archive `DELETE /weather/sites/kuwait-city`: HTTP 200; in `/sites`: `False`; in `/cities`: `False`
- Reload batch `24a080db-87b1-427c-978d-5e70456c1b7e` after archiving: HTTP 200 (`completed`)

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z11-prefetch.md`
```markdown
# Z11: prefetch, cache hits and catalog

Command: `python scripts/run_stage22_experiments.py prefetch --cities dubai,guangzhou --start 2023-06 --end 2023-08`

| source | run | state | downloaded | cached | failed |
|---|---|---|---|---|---|
| open_meteo_era5 | 1 | SUCCESS | 0 | 6 | 0 |
| open_meteo_era5 | 2 | SUCCESS | 0 | 6 | 0 |
| nasa_power | 1 | SUCCESS | 6 | 0 | 0 |
| nasa_power | 2 | SUCCESS | 0 | 6 | 0 |

Catalog entries: 24; total 2477256 bytes; unindexed payloads: 3064

**Verdict: PASSED** (second run must be all cached)

```

### File: `backend/docs/acceptance/stage-22/Z12-refresh.md`
```markdown
# Z12: scheduled refresh (`weather.refresh_recent`)

- Run 1: `dubai` `2026-11` (open_meteo_era5) -> status `downloaded`, points `737`, gaps `0`
- Run 2: `dubai` `2026-11` (open_meteo_era5) -> status `cached`, points `737`, gaps `0`

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z3-lag.md`
```markdown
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

```

### File: `backend/docs/acceptance/stage-22/Z4-agreement.md`
```markdown
# Z4: cross-source agreement (b = NASA POWER minus a = ERA5)

| city | month | hours | T bias / RMSE / r | RH bias / RMSE | wind bias / RMSE | GHI bias / RMSE / r | sanity |
|---|---|---|---|---|---|---|---|
| guangzhou | 2023-01 | 745 | -0.741 / 2.475 / 0.911 | 5.7 / 12.0 | 0.94 / 1.31 | 5.0 / 58.2 / 0.959 | yes |
| guangzhou | 2023-07 | 745 | -1.084 / 1.829 / 0.854 | 6.2 / 9.7 | 0.64 / 1.14 | -0.2 / 63.1 / 0.974 | yes |
| dubai | 2023-01 | 745 | 0.441 / 1.457 / 0.917 | 1.8 / 8.4 | 0.44 / 1.53 | -26.1 / 61.9 / 0.978 | yes |
| dubai | 2023-07 | 745 | -1.108 / 1.842 / 0.947 | 6.3 / 11.3 | -0.17 / 1.26 | -35.0 / 59.9 / 0.994 | yes |
| lhasa | 2023-01 | 745 | -5.680 / 6.223 / 0.894 | 0.2 / 14.1 | 1.41 / 2.06 | 9.2 / 30.5 / 0.996 | yes |
| lhasa | 2023-07 | 745 | -4.782 / 5.464 / 0.852 | 1.5 / 10.4 | 0.97 / 1.29 | -2.4 / 89.7 / 0.949 | yes |
| singapore | 2023-01 | 745 | -0.206 / 0.979 / 0.865 | 1.8 / 6.2 | 0.37 / 0.89 | -9.4 / 73.2 / 0.953 | yes |
| singapore | 2023-07 | 745 | -0.113 / 0.992 / 0.848 | 1.8 / 6.0 | 0.59 / 0.92 | -5.3 / 86.5 / 0.938 | yes |

Sanity gates: T r >= 0.8, GHI r >= 0.85. **Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z5-sky-longwave.md`
```markdown
# Z5: sky longwave diagnostic vs NASA POWER ALLSKY_SFC_LW_DWN

| city | month | source | sky method | n | bias W/m2 | RMSE W/m2 | r |
|---|---|---|---|---|---|---|---|
| guangzhou | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 8.8 | 29.9 | 0.712 |
| guangzhou | 2023-01 | open_meteo_era5 | fixed_offset | 745 | -22.5 | 39.5 | 0.606 |
| guangzhou | 2023-01 | open_meteo_era5 | swinbank | 745 | -35.9 | 48.4 | 0.605 |
| guangzhou | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | 19.0 | 32.5 | 0.859 |
| guangzhou | 2023-01 | nasa_power | humidity_offset | 745 | 8.0 | 27.9 | 0.755 |
| guangzhou | 2023-01 | nasa_power | fixed_offset | 745 | -25.7 | 39.5 | 0.672 |
| guangzhou | 2023-01 | nasa_power | swinbank | 745 | -40.0 | 50.6 | 0.670 |
| guangzhou | 2023-01 | nasa_power | brutsaert_cloud | 745 | 18.6 | 24.0 | 0.965 |
| guangzhou | 2023-07 | open_meteo_era5 | humidity_offset | 745 | 0.9 | 13.2 | 0.650 |
| guangzhou | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -42.4 | 44.5 | 0.645 |
| guangzhou | 2023-07 | open_meteo_era5 | swinbank | 745 | -23.2 | 28.9 | 0.644 |
| guangzhou | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 33.8 | 36.8 | 0.678 |
| guangzhou | 2023-07 | nasa_power | humidity_offset | 745 | -1.8 | 10.1 | 0.885 |
| guangzhou | 2023-07 | nasa_power | fixed_offset | 745 | -48.3 | 49.0 | 0.866 |
| guangzhou | 2023-07 | nasa_power | swinbank | 745 | -31.9 | 33.9 | 0.865 |
| guangzhou | 2023-07 | nasa_power | brutsaert_cloud | 745 | 26.8 | 28.8 | 0.842 |
| dubai | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 4.5 | 17.8 | 0.520 |
| dubai | 2023-01 | open_meteo_era5 | fixed_offset | 745 | -26.8 | 34.2 | 0.319 |
| dubai | 2023-01 | open_meteo_era5 | swinbank | 745 | -30.9 | 39.6 | 0.317 |
| dubai | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | -1.7 | 28.0 | 0.644 |
| dubai | 2023-01 | nasa_power | humidity_offset | 745 | 7.8 | 18.0 | 0.596 |
| dubai | 2023-01 | nasa_power | fixed_offset | 745 | -24.7 | 31.0 | 0.405 |
| dubai | 2023-01 | nasa_power | swinbank | 745 | -28.1 | 34.6 | 0.404 |
| dubai | 2023-01 | nasa_power | brutsaert_cloud | 745 | 22.5 | 27.7 | 0.858 |
| dubai | 2023-07 | open_meteo_era5 | humidity_offset | 745 | 1.3 | 14.6 | 0.599 |
| dubai | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -29.2 | 34.3 | 0.632 |
| dubai | 2023-07 | open_meteo_era5 | swinbank | 745 | 10.1 | 30.0 | 0.630 |
| dubai | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 19.6 | 29.4 | 0.539 |
| dubai | 2023-07 | nasa_power | humidity_offset | 745 | -1.7 | 13.2 | 0.656 |
| dubai | 2023-07 | nasa_power | fixed_offset | 745 | -35.9 | 38.7 | 0.640 |
| dubai | 2023-07 | nasa_power | swinbank | 745 | -0.3 | 20.5 | 0.639 |
| dubai | 2023-07 | nasa_power | brutsaert_cloud | 745 | 44.0 | 46.0 | 0.826 |
| lhasa | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 99.8 | 101.5 | 0.566 |
| lhasa | 2023-01 | open_meteo_era5 | fixed_offset | 745 | 88.3 | 90.6 | 0.531 |
| lhasa | 2023-01 | open_meteo_era5 | swinbank | 745 | 57.8 | 62.8 | 0.528 |
| lhasa | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | 47.8 | 63.6 | 0.633 |
| lhasa | 2023-01 | nasa_power | humidity_offset | 745 | 77.0 | 78.3 | 0.708 |
| lhasa | 2023-01 | nasa_power | fixed_offset | 745 | 66.2 | 68.5 | 0.609 |
| lhasa | 2023-01 | nasa_power | swinbank | 745 | 30.7 | 36.8 | 0.606 |
| lhasa | 2023-01 | nasa_power | brutsaert_cloud | 745 | 18.3 | 26.9 | 0.894 |
| lhasa | 2023-07 | open_meteo_era5 | humidity_offset | 745 | 33.8 | 38.4 | 0.511 |
| lhasa | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -0.4 | 17.7 | 0.556 |
| lhasa | 2023-07 | open_meteo_era5 | swinbank | 745 | -11.7 | 22.5 | 0.555 |
| lhasa | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 68.0 | 71.6 | 0.444 |
| lhasa | 2023-07 | nasa_power | humidity_offset | 745 | 11.1 | 19.2 | 0.667 |
| lhasa | 2023-07 | nasa_power | fixed_offset | 745 | -22.0 | 27.1 | 0.717 |
| lhasa | 2023-07 | nasa_power | swinbank | 745 | -40.7 | 45.2 | 0.716 |
| lhasa | 2023-07 | nasa_power | brutsaert_cloud | 745 | 35.0 | 43.0 | 0.525 |
| singapore | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 1.5 | 8.8 | 0.663 |
| singapore | 2023-01 | open_meteo_era5 | fixed_offset | 745 | -45.4 | 46.2 | 0.657 |
| singapore | 2023-01 | open_meteo_era5 | swinbank | 745 | -37.1 | 38.7 | 0.656 |
| singapore | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | 37.2 | 38.6 | 0.604 |
| singapore | 2023-01 | nasa_power | humidity_offset | 745 | 1.4 | 7.6 | 0.861 |
| singapore | 2023-01 | nasa_power | fixed_offset | 745 | -46.5 | 46.9 | 0.828 |
| singapore | 2023-01 | nasa_power | swinbank | 745 | -38.7 | 39.3 | 0.828 |
| singapore | 2023-01 | nasa_power | brutsaert_cloud | 745 | 35.5 | 36.3 | 0.756 |
| singapore | 2023-07 | open_meteo_era5 | humidity_offset | 745 | -1.5 | 9.3 | 0.545 |
| singapore | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -48.1 | 49.1 | 0.553 |
| singapore | 2023-07 | open_meteo_era5 | swinbank | 745 | -35.8 | 37.8 | 0.553 |
| singapore | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 31.1 | 33.7 | 0.516 |
| singapore | 2023-07 | nasa_power | humidity_offset | 745 | -1.1 | 7.9 | 0.750 |
| singapore | 2023-07 | nasa_power | fixed_offset | 745 | -48.8 | 49.3 | 0.786 |
| singapore | 2023-07 | nasa_power | swinbank | 745 | -36.7 | 37.4 | 0.786 |
| singapore | 2023-07 | nasa_power | brutsaert_cloud | 745 | 29.8 | 31.5 | 0.630 |

```

### File: `backend/docs/acceptance/stage-22/Z6-simulate.md`
```markdown
# Z6: one weather simulation per source

Command: `python scripts/run_stage22_experiments.py simulate --base experiments\z6-dubai-2h.json`

| source | provider / model | substitutions | summary |
|---|---|---|---|
| open_meteo_era5 | Open-Meteo / ERA5 | - | `{"final_skin_temperature_improvement_c": 2.1358, "final_core_temperature_improvement_c": 1.9066, "average_skin_temperature_improvement_c": 1.2716, "averaging_method": "time_weighted_trapezoid"}` |
| nasa_power | NASA POWER / MERRA-2 / CERES SYN1deg | soil_temperature_c <- NASA POWER TS (earth skin temperature); ERA5 provides the 0-7 cm soil layer | `{"final_skin_temperature_improvement_c": 1.6477, "final_core_temperature_improvement_c": 1.4435, "average_skin_temperature_improvement_c": 0.9227, "averaging_method": "time_weighted_trapezoid"}` |

```

### File: `backend/docs/acceptance/stage-22/Z7-batch.md`
```markdown
# Z7: global batch per source

Command: `python scripts/run_stage22_experiments.py batch --base experiments\z7-4cities-jul.json`

Batches: ERA5 `82d8b865-8631-4dd4-a07e-f46d1d46c041` (completed), NASA POWER `67386bc4-d590-4a5a-a05c-df88acc9ad72` (completed).

Comparison (city deltas, Spearman per metric, differing request fields) is in `Z7-batch-comparison.json`; copy the key values into the acceptance table.

```

### File: `backend/docs/acceptance/stage-22/Z8-robustness.md`
```markdown
# Z8: robustness study reference vs nasa-power

Command: `python scripts/run_stage22_experiments.py robustness --base experiments\z8-guangzhou-aug.json`

Study `23351dc5-22ec-49de-9f00-98f22f12e4ab`: status completed. Best parameters, stability, effect direction and cross-evaluation are in `Z8-robustness.json`.

```

### File: `backend/docs/acceptance/stage-3-reference-comparison/golden-refresh.md`
```markdown
# Stage 3 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional, see ADR 0001-0003):
1. Heat capacities 280 -> 135.7 kJ/(m^2 K) (70 kg / 1.8 m^2). Transients are
   roughly twice as fast; the 2 h case is closer to steady state.
2. Explicit clothing surface temperature with f_cl = 1 + 0.15 clo replaces the
   linearised coupling factor.
3. Gagge 1986 controllers replace the prototype's linear gains.

| metric | before (2.0.0) | after (3.0.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 0.7846 | <fill> | |
| final_core_temperature_improvement_c | 0.1362 | <fill> | |
| average_skin_temperature_improvement_c | 0.43 | <fill> | |

model_parameter_set_sha256: ebc0c642... -> <fill>
Gagge benchmark (default fixture, 60 min): core max|dT| = <fill> C, skin max|dT| = <fill> C
Reference port parity (60 min, 70 kg): max|dT| = <fill> C
```

### File: `backend/docs/acceptance/stage-3-reference-comparison/pytest-all.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 203 items

tests/core/test_numba_cache_integration.py::test_numba_writes_cache_files_to_configured_directory PASSED [  0%]
tests/core/test_runtime.py::test_uses_configured_cache_directory PASSED  [  0%]
tests/core/test_runtime.py::test_environment_variable_takes_precedence PASSED [  1%]
tests/core/test_runtime.py::test_uses_cross_platform_temporary_default PASSED [  1%]
tests/core/test_runtime.py::test_creates_missing_parent_directories PASSED [  2%]
tests/test_api.py::test_health_endpoint PASSED                           [  2%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  3%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [  3%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [  4%]
tests/test_body.py::test_default_person_reproduces_gagge_lumped_value PASSED [  4%]
tests/test_body.py::test_heavier_person_has_larger_capacity_per_area PASSED [  5%]
tests/test_body.py::test_larger_surface_area_lowers_capacity_per_area PASSED [  5%]
tests/test_cities.py::test_get_city_returns_supported_city PASSED        [  6%]
tests/test_cities.py::test_get_city_normalizes_case_and_spaces PASSED    [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[dubai] PASSED [  7%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[guangzhou] PASSED [  7%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[lhasa] PASSED [  8%]
tests/test_cities.py::test_get_city_rejects_unknown_city PASSED          [  8%]
tests/test_cities.py::test_unknown_city_error_lists_supported_cities PASSED [  9%]
tests/test_climate_adaptation.py::test_global_batch_month_range PASSED   [  9%]
tests/test_climate_adaptation.py::test_global_batch_rejects_duplicate_cities PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [ 11%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [ 11%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 12%]
tests/test_clothing.py::test_derived_evaporative_resistance_matches_formula PASSED [ 12%]
tests/test_clothing.py::test_none_resistance_is_derived_and_flagged PASSED [ 13%]
tests/test_clothing.py::test_explicit_resistance_overrides_derivation PASSED [ 13%]
tests/test_clothing.py::test_higher_resistance_lowers_maximum_evaporation PASSED [ 14%]
tests/test_clothing.py::test_explicit_derived_value_reproduces_none_result PASSED [ 14%]
tests/test_clothing.py::test_impermeable_garment_ends_warmer PASSED      [ 15%]
tests/test_clothing.py::test_infrared_transmittance_amplifies_longwave_exchange PASSED [ 15%]
tests/test_clothing.py::test_area_factor_is_derived_and_flagged PASSED   [ 16%]
tests/test_clothing.py::test_explicit_area_factor_overrides_derivation PASSED [ 16%]
tests/test_clothing.py::test_clothing_surface_balance_is_consistent PASSED [ 17%]
tests/test_clothing.py::test_nude_surface_temperature_equals_skin PASSED [ 17%]
tests/test_clothing.py::test_emissivity_plus_transmittance_above_one_is_rejected PASSED [ 18%]
tests/test_clothing.py::test_unknown_parameter_source_key_is_rejected PASSED [ 18%]
tests/test_cors.py::test_allows_configured_origin PASSED                 [ 19%]
tests/test_cors.py::test_allows_configured_preflight_request PASSED      [ 19%]
tests/test_cors.py::test_rejects_unknown_preflight_origin PASSED         [ 20%]
tests/test_cors.py::test_rejects_duplicate_cors_registration PASSED      [ 20%]
tests/test_cors.py::test_main_application_registers_cors_once PASSED     [ 21%]
tests/test_environment_model.py::test_defaults_reproduce_stage_1_formulas PASSED [ 21%]
tests/test_environment_model.py::test_swinbank_clear_sky PASSED          [ 22%]
tests/test_environment_model.py::test_wind_scaling_and_negative_inputs_are_clamped PASSED [ 22%]
tests/test_environment_model.py::test_describe_mentions_every_active_rule PASSED [ 23%]
tests/test_exposure_statistics.py::test_time_weighted_mean_matches_trapezoid PASSED [ 23%]
tests/test_exposure_statistics.py::test_statistics_use_exposure_window_not_padded_points PASSED [ 24%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[1] PASSED [ 24%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[3] PASSED [ 25%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[6] PASSED [ 25%]
tests/test_exposure_statistics.py::test_half_hour_start_uses_interpolated_boundary PASSED [ 26%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 26%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 27%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 27%]
tests/test_gagge_benchmark.py::test_gagge_api_converts_service_error_to_500 PASSED [ 28%]
tests/test_gagge_benchmark.py::test_benchmark_returns_aligned_transient_series PASSED [ 28%]
tests/test_gagge_benchmark.py::test_default_case_is_within_stage_3_tolerances PASSED [ 29%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[38.0-45.0-1.5-40.0-2.6-0.5] PASSED [ 29%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[30.0-30.0-0.3-60.0-1.2-0.6] PASSED [ 30%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[42.0-42.0-2.0-20.0-2.0-0.4] PASSED [ 30%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[34.0-36.0-1.0-85.0-1.8-0.5] PASSED [ 31%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[25.0-25.0-0.1-50.0-1.0-1.0] PASSED [ 31%]
tests/test_gagge_reference.py::test_port_returns_one_point_per_minute_plus_initial_state PASSED [ 32%]
tests/test_gagge_reference.py::test_heavier_body_warms_more_slowly PASSED [ 32%]
tests/test_global_batch_geojson.py::test_geojson_structure PASSED        [ 33%]
tests/test_golden_dubai_2h.py::test_dubai_two_hour_golden_case PASSED    [ 33%]
tests/test_job_service.py::test_job_to_response_maps_job_fields PASSED   [ 33%]
tests/test_job_service.py::test_job_to_detail_validates_saved_request PASSED [ 34%]
tests/test_job_service.py::test_get_job_or_none_uses_session_get PASSED  [ 34%]
tests/test_job_service.py::test_get_job_or_none_returns_none PASSED      [ 35%]
tests/test_model_parameters.py::test_every_parameter_has_unit_and_reference PASSED [ 35%]
tests/test_model_parameters.py::test_manifest_sha_is_stable_and_hex PASSED [ 36%]
tests/test_model_parameters.py::test_unknown_parameter_raises PASSED     [ 36%]
tests/test_model_parameters.py::test_model_parameter_endpoint PASSED     [ 37%]
tests/test_model_parameters.py::test_default_assumptions_endpoint PASSED [ 37%]
tests/test_parameter_participation.py::test_every_material_field_participates[absorbed_solar_to_body_fraction-0.6] PASSED [ 38%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_area_factor-1.4] PASSED [ 38%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_insulation_clo-0.9] PASSED [ 39%]
tests/test_parameter_participation.py::test_every_material_field_participates[evaporative_resistance_m2pa_w-40.0] PASSED [ 39%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_emissivity-0.5] PASSED [ 40%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_transmittance-0.15] PASSED [ 40%]
tests/test_parameter_participation.py::test_every_material_field_participates[projected_solar_area_factor-0.4] PASSED [ 41%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_reflectance-0.7] PASSED [ 41%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_transmittance-0.2] PASSED [ 42%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_mass_kg-95.0] PASSED [ 42%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_surface_area_m2-2.4] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_core_temperature_c-37.4] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_skin_temperature_c-31.0] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_person_field_participates[met-1.2] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update0-perturbed_update0] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update1-perturbed_update1] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update2-perturbed_update2] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update3-perturbed_update3] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update4-perturbed_update4] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update5-perturbed_update5] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update6-perturbed_update6] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update7-perturbed_update7] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update8-perturbed_update8] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update9-perturbed_update9] PASSED [ 49%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 50%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 50%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 51%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 51%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 52%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 52%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 53%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 53%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 54%]
tests/test_result_export.py::test_missing_stage_3_diagnostics_export_as_blank_cells PASSED [ 54%]
tests/test_result_export.py::test_stage_3_diagnostics_are_exported_when_present PASSED [ 55%]
tests/test_result_export.py::test_result_csv_contains_expected_headers PASSED [ 55%]
tests/test_result_export.py::test_result_csv_contains_control_and_rc_values PASSED [ 56%]
tests/test_result_export.py::test_result_csv_with_empty_time_series_contains_only_headers PASSED [ 56%]
tests/test_result_export.py::test_result_csv_rejects_different_time_series_lengths PASSED [ 57%]
tests/test_result_export.py::test_result_json_serializes_model_dump_as_unicode PASSED [ 57%]
tests/test_result_storage.py::test_save_simulation_result_creates_gzip_json_file PASSED [ 58%]
tests/test_result_storage.py::test_save_simulation_result_creates_missing_directory PASSED [ 58%]
tests/test_result_storage.py::test_save_simulation_result_removes_temporary_file PASSED [ 59%]
tests/test_result_storage.py::test_save_simulation_result_preserves_unicode PASSED [ 59%]
tests/test_result_storage.py::test_save_simulation_result_replaces_existing_file PASSED [ 60%]
tests/test_result_storage.py::test_load_simulation_result_reads_and_validates_payload PASSED [ 60%]
tests/test_result_storage.py::test_load_simulation_result_raises_for_missing_file PASSED [ 61%]
tests/test_spectrum_parser.py::test_parse_valid_spectrum_csv PASSED      [ 61%]
tests/test_spectrum_parser.py::test_reject_value_above_one PASSED        [ 62%]
tests/test_spectrum_parser.py::test_reject_unsorted_wavelengths PASSED   [ 62%]
tests/test_spectrum_parser.py::test_parse_spectrum_returns_checksum PASSED [ 63%]
tests/test_spectrum_parser.py::test_parse_normalizes_header_names PASSED [ 63%]
tests/test_spectrum_parser.py::test_reject_empty_spectrum PASSED         [ 64%]
tests/test_spectrum_parser.py::test_reject_non_utf8_spectrum PASSED      [ 64%]
tests/test_spectrum_parser.py::test_reject_missing_wavelength_column PASSED [ 65%]
tests/test_spectrum_parser.py::test_reject_missing_value_column PASSED   [ 65%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[not-a-number,0.8] PASSED [ 66%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[0.3,not-a-number] PASSED [ 66%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[nan,0.8-wavelength] PASSED [ 66%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,nan-spectrum value] PASSED [ 67%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[-0.3,0.8-positive] PASSED [ 67%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,-0.1-between 0 and 1] PASSED [ 68%]
tests/test_spectrum_parser.py::test_reject_single_data_point PASSED      [ 68%]
tests/test_spectrum_parser.py::test_reject_file_above_size_limit PASSED  [ 69%]
tests/test_spectrum_parser.py::test_reject_too_many_points PASSED        [ 69%]
tests/test_stage_4_2_export.py::test_export_contains_required_files PASSED [ 70%]
tests/test_stage_4_2_exposure.py::test_all_mode_requires_all_thresholds PASSED [ 70%]
tests/test_stage_4_2_exposure.py::test_any_mode_requires_one_threshold PASSED [ 71%]
tests/test_stage_4_2_exposure.py::test_no_threshold_means_all_samples_eligible PASSED [ 71%]
tests/test_stage_4_2_sampling.py::test_three_samples_cover_entire_month PASSED [ 72%]
tests/test_stage_4_2_sampling.py::test_one_legacy_sample_uses_requested_day PASSED [ 72%]
tests/test_stage_4_2_sampling.py::test_sample_count_cannot_exceed_month_days PASSED [ 73%]
tests/test_stage_4_3_estimate.py::test_daily_batch_estimate PASSED       [ 73%]
tests/test_stage_4_3_sampling.py::test_daily_stride_one_has_one_sample_per_day PASSED [ 74%]
tests/test_stage_4_3_sampling.py::test_daily_stride_seven_covers_month PASSED [ 74%]
tests/test_stage_4_3_sampling.py::test_leap_year_daily_plan_has_366_samples PASSED [ 75%]
tests/test_stage_4_3_sampling.py::test_month_plan_returns_actual_dates PASSED [ 75%]
tests/test_stage_4_3_weather_slice.py::test_slice_weather_includes_padding PASSED [ 76%]
tests/test_stage_4_3_weather_slice.py::test_slice_fails_when_range_not_covered PASSED [ 76%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile PASSED       [ 77%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile_uses_weights PASSED [ 77%]
tests/test_stage_4_4_analytics.py::test_detects_consecutive_heatwave PASSED [ 78%]
tests/test_stage_4_4_analytics.py::test_non_consecutive_hot_days_are_not_heatwave PASSED [ 78%]
tests/test_stage_4_4_checkpoint.py::test_retry_preserves_checkpoint_when_enabled PASSED [ 79%]
tests/test_stage_4_4_checkpoint.py::test_monthly_checkpoint_round_trip PASSED [ 79%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 80%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 80%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 81%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 81%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 82%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 82%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [ 83%]
tests/test_weather_api.py::test_weather_cities_endpoint PASSED           [ 83%]
tests/test_weather_api.py::test_weather_history_endpoint PASSED          [ 84%]
tests/test_weather_api.py::test_weather_history_rejects_unknown_city PASSED [ 84%]
tests/test_weather_api.py::test_weather_history_converts_service_error_to_502 PASSED [ 85%]
tests/test_weather_api.py::test_weather_history_validates_duration[0] PASSED [ 85%]
tests/test_weather_api.py::test_weather_history_validates_duration[1441] PASSED [ 86%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_start PASSED [ 86%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_half_hour PASSED [ 87%]
tests/test_weather_interpolation.py::test_environment_clamps_negative_wind_and_solar PASSED [ 87%]
tests/test_weather_interpolation.py::test_mean_radiant_temperature_increase_is_capped PASSED [ 88%]
tests/test_weather_interpolation.py::test_interpolation_outside_range_raises PASSED [ 88%]
tests/test_weather_interpolation.py::test_interpolation_at_exact_boundaries_is_allowed PASSED [ 89%]
tests/test_weather_interpolation.py::test_from_series_rejects_series_not_covering_requested_window PASSED [ 89%]
tests/test_weather_quality.py::test_unsorted_input_is_sorted_and_noted PASSED [ 90%]
tests/test_weather_quality.py::test_identical_duplicate_is_removed PASSED [ 90%]
tests/test_weather_quality.py::test_conflicting_duplicate_is_rejected PASSED [ 91%]
tests/test_weather_quality.py::test_naive_timestamp_is_rejected PASSED   [ 91%]
tests/test_weather_quality.py::test_gap_is_reported_but_not_raised_by_normalize PASSED [ 92%]
tests/test_weather_quality.py::test_window_with_gap_inside_is_rejected PASSED [ 92%]
tests/test_weather_quality.py::test_window_outside_gap_is_accepted PASSED [ 93%]
tests/test_weather_quality.py::test_missing_tail_is_rejected PASSED      [ 93%]
tests/test_weather_quality.py::test_exact_boundaries_are_accepted PASSED [ 94%]
tests/test_weather_service.py::test_historical_weather_with_mock PASSED  [ 94%]
tests/test_weather_simulation.py::test_execute_weather_simulation PASSED [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation_without_callback PASSED [ 95%]
tests/test_worker_tasks.py::test_update_job_updates_fields_and_commits PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_rejects_missing_job PASSED   [ 96%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[queued] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[running] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[completed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[failed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelling] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelled] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_rejects_missing_job PASSED [100%]

============================= 203 passed in 2.83s =============================

```

### File: `backend/docs/acceptance/stage-4-material-library/pytest-all.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 229 items

tests/core/test_numba_cache_integration.py::test_numba_writes_cache_files_to_configured_directory PASSED [  0%]
tests/core/test_runtime.py::test_uses_configured_cache_directory PASSED  [  0%]
tests/core/test_runtime.py::test_environment_variable_takes_precedence PASSED [  1%]
tests/core/test_runtime.py::test_uses_cross_platform_temporary_default PASSED [  1%]
tests/core/test_runtime.py::test_creates_missing_parent_directories PASSED [  2%]
tests/test_api.py::test_health_endpoint PASSED                           [  2%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  3%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [  3%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [  3%]
tests/test_body.py::test_default_person_reproduces_gagge_lumped_value PASSED [  4%]
tests/test_body.py::test_heavier_person_has_larger_capacity_per_area PASSED [  4%]
tests/test_body.py::test_larger_surface_area_lowers_capacity_per_area PASSED [  5%]
tests/test_cities.py::test_get_city_returns_supported_city PASSED        [  5%]
tests/test_cities.py::test_get_city_normalizes_case_and_spaces PASSED    [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[dubai] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[guangzhou] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[lhasa] PASSED [  7%]
tests/test_cities.py::test_get_city_rejects_unknown_city PASSED          [  7%]
tests/test_cities.py::test_unknown_city_error_lists_supported_cities PASSED [  8%]
tests/test_climate_adaptation.py::test_global_batch_month_range PASSED   [  8%]
tests/test_climate_adaptation.py::test_global_batch_rejects_duplicate_cities PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 10%]
tests/test_clothing.py::test_derived_evaporative_resistance_matches_formula PASSED [ 11%]
tests/test_clothing.py::test_none_resistance_is_derived_and_flagged PASSED [ 11%]
tests/test_clothing.py::test_explicit_resistance_overrides_derivation PASSED [ 12%]
tests/test_clothing.py::test_higher_resistance_lowers_maximum_evaporation PASSED [ 12%]
tests/test_clothing.py::test_explicit_derived_value_reproduces_none_result PASSED [ 13%]
tests/test_clothing.py::test_impermeable_garment_ends_warmer PASSED      [ 13%]
tests/test_clothing.py::test_infrared_transmittance_amplifies_longwave_exchange PASSED [ 13%]
tests/test_clothing.py::test_area_factor_is_derived_and_flagged PASSED   [ 14%]
tests/test_clothing.py::test_explicit_area_factor_overrides_derivation PASSED [ 14%]
tests/test_clothing.py::test_clothing_surface_balance_is_consistent PASSED [ 15%]
tests/test_clothing.py::test_nude_surface_temperature_equals_skin PASSED [ 15%]
tests/test_clothing.py::test_emissivity_plus_transmittance_above_one_is_rejected PASSED [ 16%]
tests/test_clothing.py::test_unknown_parameter_source_key_is_rejected PASSED [ 16%]
tests/test_cors.py::test_allows_configured_origin PASSED                 [ 17%]
tests/test_cors.py::test_allows_configured_preflight_request PASSED      [ 17%]
tests/test_cors.py::test_rejects_unknown_preflight_origin PASSED         [ 17%]
tests/test_cors.py::test_rejects_duplicate_cors_registration PASSED      [ 18%]
tests/test_cors.py::test_main_application_registers_cors_once PASSED     [ 18%]
tests/test_environment_model.py::test_defaults_reproduce_stage_1_formulas PASSED [ 19%]
tests/test_environment_model.py::test_swinbank_clear_sky PASSED          [ 19%]
tests/test_environment_model.py::test_wind_scaling_and_negative_inputs_are_clamped PASSED [ 20%]
tests/test_environment_model.py::test_describe_mentions_every_active_rule PASSED [ 20%]
tests/test_exposure_statistics.py::test_time_weighted_mean_matches_trapezoid PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_use_exposure_window_not_padded_points PASSED [ 21%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[1] PASSED [ 21%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[3] PASSED [ 22%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[6] PASSED [ 22%]
tests/test_exposure_statistics.py::test_half_hour_start_uses_interpolated_boundary PASSED [ 23%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 23%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 24%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 24%]
tests/test_gagge_benchmark.py::test_gagge_api_converts_service_error_to_500 PASSED [ 24%]
tests/test_gagge_benchmark.py::test_benchmark_returns_aligned_transient_series PASSED [ 25%]
tests/test_gagge_benchmark.py::test_default_case_is_within_stage_3_tolerances PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[38.0-45.0-1.5-40.0-2.6-0.5] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[30.0-30.0-0.3-60.0-1.2-0.6] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[42.0-42.0-2.0-20.0-2.0-0.4] PASSED [ 27%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[34.0-36.0-1.0-85.0-1.8-0.5] PASSED [ 27%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[25.0-25.0-0.1-50.0-1.0-1.0] PASSED [ 27%]
tests/test_gagge_reference.py::test_port_returns_one_point_per_minute_plus_initial_state PASSED [ 28%]
tests/test_gagge_reference.py::test_heavier_body_warms_more_slowly PASSED [ 28%]
tests/test_global_batch_geojson.py::test_geojson_structure PASSED        [ 29%]
tests/test_golden_dubai_2h.py::test_dubai_two_hour_golden_case PASSED    [ 29%]
tests/test_job_service.py::test_job_to_response_maps_job_fields PASSED   [ 30%]
tests/test_job_service.py::test_job_to_detail_validates_saved_request PASSED [ 30%]
tests/test_job_service.py::test_get_job_or_none_uses_session_get PASSED  [ 31%]
tests/test_job_service.py::test_get_job_or_none_returns_none PASSED      [ 31%]
tests/test_material_fields.py::test_manifest_covers_every_physical_field_in_order PASSED [ 31%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_insulation_clo] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[evaporative_resistance_m2pa_w] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_area_factor] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_reflectance] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_transmittance] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_emissivity] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_transmittance] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[projected_solar_area_factor] PASSED [ 35%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[absorbed_solar_to_body_fraction] PASSED [ 35%]
tests/test_material_fields.py::test_nullable_fields_declare_their_derivation PASSED [ 36%]
tests/test_material_resolution.py::test_input_without_version_id_is_returned_untouched PASSED [ 36%]
tests/test_material_resolution.py::test_omitted_fields_are_hydrated_from_the_version PASSED [ 37%]
tests/test_material_resolution.py::test_matching_explicit_values_are_accepted PASSED [ 37%]
tests/test_material_resolution.py::test_conflicting_explicit_value_is_rejected PASSED [ 37%]
tests/test_material_resolution.py::test_explicit_null_against_stored_value_is_a_conflict PASSED [ 38%]
tests/test_material_resolution.py::test_unknown_version_raises PASSED    [ 38%]
tests/test_material_resolution.py::test_legacy_version_outside_bounds_is_reported PASSED [ 39%]
tests/test_material_resolution.py::test_display_name_is_truncated_to_input_limit PASSED [ 39%]
tests/test_material_resolution.py::test_request_level_resolution_only_replaces_linked_materials PASSED [ 40%]
tests/test_materials_api.py::test_material_library_round_trip PASSED     [ 40%]
tests/test_materials_api.py::test_version_with_unknown_provenance_key_is_rejected_on_write PASSED [ 41%]
tests/test_model_parameters.py::test_every_parameter_has_unit_and_reference PASSED [ 41%]
tests/test_model_parameters.py::test_manifest_sha_is_stable_and_hex PASSED [ 41%]
tests/test_model_parameters.py::test_unknown_parameter_raises PASSED     [ 42%]
tests/test_model_parameters.py::test_model_parameter_endpoint PASSED     [ 42%]
tests/test_model_parameters.py::test_default_assumptions_endpoint PASSED [ 43%]
tests/test_model_parameters.py::test_model_metadata_endpoint PASSED      [ 43%]
tests/test_model_parameters.py::test_single_parameter_endpoint PASSED    [ 44%]
tests/test_model_parameters.py::test_material_fields_endpoint PASSED     [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[absorbed_solar_to_body_fraction-0.6] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_area_factor-1.4] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_insulation_clo-0.9] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[evaporative_resistance_m2pa_w-40.0] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_emissivity-0.5] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_transmittance-0.15] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_material_field_participates[projected_solar_area_factor-0.4] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_reflectance-0.7] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_transmittance-0.2] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_mass_kg-95.0] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_surface_area_m2-2.4] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_core_temperature_c-37.4] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_skin_temperature_c-31.0] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_person_field_participates[met-1.2] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update0-perturbed_update0] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update1-perturbed_update1] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update2-perturbed_update2] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update3-perturbed_update3] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update4-perturbed_update4] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update5-perturbed_update5] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update6-perturbed_update6] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update7-perturbed_update7] PASSED [ 54%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update8-perturbed_update8] PASSED [ 54%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update9-perturbed_update9] PASSED [ 55%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 55%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 55%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 56%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 56%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 58%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 58%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 58%]
tests/test_result_export.py::test_missing_stage_3_diagnostics_export_as_blank_cells PASSED [ 59%]
tests/test_result_export.py::test_stage_3_diagnostics_are_exported_when_present PASSED [ 59%]
tests/test_result_export.py::test_result_csv_contains_expected_headers PASSED [ 60%]
tests/test_result_export.py::test_result_csv_contains_control_and_rc_values PASSED [ 60%]
tests/test_result_export.py::test_result_csv_with_empty_time_series_contains_only_headers PASSED [ 61%]
tests/test_result_export.py::test_result_csv_rejects_different_time_series_lengths PASSED [ 61%]
tests/test_result_export.py::test_result_json_serializes_model_dump_as_unicode PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_creates_gzip_json_file PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_creates_missing_directory PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_removes_temporary_file PASSED [ 63%]
tests/test_result_storage.py::test_save_simulation_result_preserves_unicode PASSED [ 63%]
tests/test_result_storage.py::test_save_simulation_result_replaces_existing_file PASSED [ 64%]
tests/test_result_storage.py::test_load_simulation_result_reads_and_validates_payload PASSED [ 64%]
tests/test_result_storage.py::test_load_simulation_result_raises_for_missing_file PASSED [ 65%]
tests/test_route_registration.py::test_method_and_path_pairs_are_unique PASSED [ 65%]
tests/test_spectrum_parser.py::test_parse_valid_spectrum_csv PASSED      [ 65%]
tests/test_spectrum_parser.py::test_reject_value_above_one PASSED        [ 66%]
tests/test_spectrum_parser.py::test_reject_unsorted_wavelengths PASSED   [ 66%]
tests/test_spectrum_parser.py::test_parse_spectrum_returns_checksum PASSED [ 67%]
tests/test_spectrum_parser.py::test_parse_normalizes_header_names PASSED [ 67%]
tests/test_spectrum_parser.py::test_reject_empty_spectrum PASSED         [ 68%]
tests/test_spectrum_parser.py::test_reject_non_utf8_spectrum PASSED      [ 68%]
tests/test_spectrum_parser.py::test_reject_missing_wavelength_column PASSED [ 68%]
tests/test_spectrum_parser.py::test_reject_missing_value_column PASSED   [ 69%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[not-a-number,0.8] PASSED [ 69%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[0.3,not-a-number] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[nan,0.8-wavelength] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,nan-spectrum value] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[-0.3,0.8-positive] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,-0.1-between 0 and 1] PASSED [ 72%]
tests/test_spectrum_parser.py::test_reject_single_data_point PASSED      [ 72%]
tests/test_spectrum_parser.py::test_reject_file_above_size_limit PASSED  [ 72%]
tests/test_spectrum_parser.py::test_reject_too_many_points PASSED        [ 73%]
tests/test_stage_4_2_export.py::test_export_contains_required_files PASSED [ 73%]
tests/test_stage_4_2_exposure.py::test_all_mode_requires_all_thresholds PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_any_mode_requires_one_threshold PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_no_threshold_means_all_samples_eligible PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_three_samples_cover_entire_month PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_one_legacy_sample_uses_requested_day PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_sample_count_cannot_exceed_month_days PASSED [ 76%]
tests/test_stage_4_3_estimate.py::test_daily_batch_estimate PASSED       [ 76%]
tests/test_stage_4_3_sampling.py::test_daily_stride_one_has_one_sample_per_day PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_daily_stride_seven_covers_month PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_leap_year_daily_plan_has_366_samples PASSED [ 78%]
tests/test_stage_4_3_sampling.py::test_month_plan_returns_actual_dates PASSED [ 78%]
tests/test_stage_4_3_weather_slice.py::test_slice_weather_includes_padding PASSED [ 79%]
tests/test_stage_4_3_weather_slice.py::test_slice_fails_when_range_not_covered PASSED [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile PASSED       [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile_uses_weights PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_detects_consecutive_heatwave PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_non_consecutive_hot_days_are_not_heatwave PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_retry_preserves_checkpoint_when_enabled PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_monthly_checkpoint_round_trip PASSED [ 82%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 82%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 82%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 83%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 83%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 84%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 84%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [ 85%]
tests/test_weather_api.py::test_weather_cities_endpoint PASSED           [ 85%]
tests/test_weather_api.py::test_weather_history_endpoint PASSED          [ 86%]
tests/test_weather_api.py::test_weather_history_rejects_unknown_city PASSED [ 86%]
tests/test_weather_api.py::test_weather_history_converts_service_error_to_502 PASSED [ 86%]
tests/test_weather_api.py::test_weather_history_validates_duration[0] PASSED [ 87%]
tests/test_weather_api.py::test_weather_history_validates_duration[1441] PASSED [ 87%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_start PASSED [ 88%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_half_hour PASSED [ 88%]
tests/test_weather_interpolation.py::test_environment_clamps_negative_wind_and_solar PASSED [ 89%]
tests/test_weather_interpolation.py::test_mean_radiant_temperature_increase_is_capped PASSED [ 89%]
tests/test_weather_interpolation.py::test_interpolation_outside_range_raises PASSED [ 89%]
tests/test_weather_interpolation.py::test_interpolation_at_exact_boundaries_is_allowed PASSED [ 90%]
tests/test_weather_interpolation.py::test_from_series_rejects_series_not_covering_requested_window PASSED [ 90%]
tests/test_weather_quality.py::test_unsorted_input_is_sorted_and_noted PASSED [ 91%]
tests/test_weather_quality.py::test_identical_duplicate_is_removed PASSED [ 91%]
tests/test_weather_quality.py::test_conflicting_duplicate_is_rejected PASSED [ 92%]
tests/test_weather_quality.py::test_naive_timestamp_is_rejected PASSED   [ 92%]
tests/test_weather_quality.py::test_gap_is_reported_but_not_raised_by_normalize PASSED [ 93%]
tests/test_weather_quality.py::test_window_with_gap_inside_is_rejected PASSED [ 93%]
tests/test_weather_quality.py::test_window_outside_gap_is_accepted PASSED [ 93%]
tests/test_weather_quality.py::test_missing_tail_is_rejected PASSED      [ 94%]
tests/test_weather_quality.py::test_exact_boundaries_are_accepted PASSED [ 94%]
tests/test_weather_service.py::test_historical_weather_with_mock PASSED  [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation PASSED [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation_without_callback PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_updates_fields_and_commits PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_rejects_missing_job PASSED   [ 96%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[queued] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[running] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[completed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[failed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelling] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelled] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_rejects_missing_job PASSED [100%]

============================= 229 passed in 3.03s =============================

```

### File: `backend/docs/acceptance/stage-5-solar-surface/golden-refresh.md`
```markdown
# Stage 5 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional, ADR 0005-0006):
1. Absorbed solar is a source term in the clothing surface balance; the
   0.35 skin fraction is gone. Expect less solar heat reaching the skin for
   the control garment (dark, alpha = 0.6) at 5-6 m/s wind.
2. Body-incident shortwave uses the ERA5 beam/diffuse split with f_p on DNI,
   sky-diffuse and ground-reflected terms (albedo 0.2). At Dubai noon the
   incident irradiance rises from ~225 to ~280 W/m^2 (per A_D).
3. Registry key rename (effective_radiation_area_ratio -> _standing) and two
   new constants change the fingerprint even where values are unchanged.

| metric | before (3.0.0) | after (4.0.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 1.7815 | <fill> | |
| final_core_temperature_improvement_c | 1.6117 | <fill> | |
| average_skin_temperature_improvement_c | 1.0721 | <fill> | |

model_parameter_set_sha256: 5e0cbe09... -> <fill>
parameter_fingerprint: 40799058... -> <fill>
Gagge benchmark (default fixture, 60 min): unchanged (solar = 0 in the benchmark).
```

### File: `backend/docs/acceptance/stage-5-solar-surface/pytest-all.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 243 items

tests/core/test_numba_cache_integration.py::test_numba_writes_cache_files_to_configured_directory PASSED [  0%]
tests/core/test_runtime.py::test_uses_configured_cache_directory PASSED  [  0%]
tests/core/test_runtime.py::test_environment_variable_takes_precedence PASSED [  1%]
tests/core/test_runtime.py::test_uses_cross_platform_temporary_default PASSED [  1%]
tests/core/test_runtime.py::test_creates_missing_parent_directories PASSED [  2%]
tests/test_api.py::test_health_endpoint PASSED                           [  2%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  2%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [  3%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [  3%]
tests/test_body.py::test_default_person_reproduces_gagge_lumped_value PASSED [  4%]
tests/test_body.py::test_heavier_person_has_larger_capacity_per_area PASSED [  4%]
tests/test_body.py::test_larger_surface_area_lowers_capacity_per_area PASSED [  4%]
tests/test_cities.py::test_get_city_returns_supported_city PASSED        [  5%]
tests/test_cities.py::test_get_city_normalizes_case_and_spaces PASSED    [  5%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[dubai] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[guangzhou] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[lhasa] PASSED [  6%]
tests/test_cities.py::test_get_city_rejects_unknown_city PASSED          [  7%]
tests/test_cities.py::test_unknown_city_error_lists_supported_cities PASSED [  7%]
tests/test_climate_adaptation.py::test_global_batch_month_range PASSED   [  8%]
tests/test_climate_adaptation.py::test_global_batch_rejects_duplicate_cities PASSED [  8%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 10%]
tests/test_clothing.py::test_derived_evaporative_resistance_matches_formula PASSED [ 10%]
tests/test_clothing.py::test_none_resistance_is_derived_and_flagged PASSED [ 11%]
tests/test_clothing.py::test_explicit_resistance_overrides_derivation PASSED [ 11%]
tests/test_clothing.py::test_higher_resistance_lowers_maximum_evaporation PASSED [ 11%]
tests/test_clothing.py::test_explicit_derived_value_reproduces_none_result PASSED [ 12%]
tests/test_clothing.py::test_impermeable_garment_ends_warmer PASSED      [ 12%]
tests/test_clothing.py::test_infrared_transmittance_amplifies_longwave_exchange PASSED [ 13%]
tests/test_clothing.py::test_area_factor_is_derived_and_flagged PASSED   [ 13%]
tests/test_clothing.py::test_explicit_area_factor_overrides_derivation PASSED [ 13%]
tests/test_clothing.py::test_clothing_surface_balance_is_consistent PASSED [ 14%]
tests/test_clothing.py::test_nude_surface_temperature_equals_skin PASSED [ 14%]
tests/test_clothing.py::test_emissivity_plus_transmittance_above_one_is_rejected PASSED [ 15%]
tests/test_clothing.py::test_unknown_parameter_source_key_is_rejected PASSED [ 15%]
tests/test_cors.py::test_allows_configured_origin PASSED                 [ 16%]
tests/test_cors.py::test_allows_configured_preflight_request PASSED      [ 16%]
tests/test_cors.py::test_rejects_unknown_preflight_origin PASSED         [ 16%]
tests/test_cors.py::test_rejects_duplicate_cors_registration PASSED      [ 17%]
tests/test_cors.py::test_main_application_registers_cors_once PASSED     [ 17%]
tests/test_environment_model.py::test_defaults_reproduce_stage_1_formulas PASSED [ 18%]
tests/test_environment_model.py::test_swinbank_clear_sky PASSED          [ 18%]
tests/test_environment_model.py::test_wind_scaling_and_negative_inputs_are_clamped PASSED [ 18%]
tests/test_environment_model.py::test_describe_mentions_every_active_rule PASSED [ 19%]
tests/test_exposure_statistics.py::test_time_weighted_mean_matches_trapezoid PASSED [ 19%]
tests/test_exposure_statistics.py::test_statistics_use_exposure_window_not_padded_points PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[1] PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[3] PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[6] PASSED [ 21%]
tests/test_exposure_statistics.py::test_half_hour_start_uses_interpolated_boundary PASSED [ 21%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 22%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 22%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 23%]
tests/test_gagge_benchmark.py::test_gagge_api_converts_service_error_to_500 PASSED [ 23%]
tests/test_gagge_benchmark.py::test_benchmark_returns_aligned_transient_series PASSED [ 23%]
tests/test_gagge_benchmark.py::test_default_case_is_within_stage_3_tolerances PASSED [ 24%]
tests/test_gagge_benchmark.py::test_sitting_posture_runs_and_reports_seated_area_ratio PASSED [ 24%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[38.0-45.0-1.5-40.0-2.6-0.5] PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[30.0-30.0-0.3-60.0-1.2-0.6] PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[42.0-42.0-2.0-20.0-2.0-0.4] PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[34.0-36.0-1.0-85.0-1.8-0.5] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[25.0-25.0-0.1-50.0-1.0-1.0] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_returns_one_point_per_minute_plus_initial_state PASSED [ 27%]
tests/test_gagge_reference.py::test_heavier_body_warms_more_slowly PASSED [ 27%]
tests/test_global_batch_geojson.py::test_geojson_structure PASSED        [ 27%]
tests/test_global_batches_api.py::test_global_batch_records_material_version_links PASSED [ 28%]
tests/test_golden_dubai_2h.py::test_dubai_two_hour_golden_case PASSED    [ 28%]
tests/test_job_service.py::test_job_to_response_maps_job_fields PASSED   [ 29%]
tests/test_job_service.py::test_job_to_detail_validates_saved_request PASSED [ 29%]
tests/test_job_service.py::test_get_job_or_none_uses_session_get PASSED  [ 30%]
tests/test_job_service.py::test_get_job_or_none_returns_none PASSED      [ 30%]
tests/test_material_fields.py::test_manifest_covers_every_physical_field_in_order PASSED [ 30%]
tests/test_material_fields.py::test_deprecated_field_is_still_accepted_in_provenance PASSED [ 31%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_insulation_clo] PASSED [ 31%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[evaporative_resistance_m2pa_w] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_area_factor] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_reflectance] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_transmittance] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_emissivity] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_transmittance] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[projected_solar_area_factor] PASSED [ 34%]
tests/test_material_fields.py::test_nullable_fields_declare_their_derivation PASSED [ 34%]
tests/test_material_resolution.py::test_input_without_version_id_is_returned_untouched PASSED [ 35%]
tests/test_material_resolution.py::test_omitted_fields_are_hydrated_from_the_version PASSED [ 35%]
tests/test_material_resolution.py::test_matching_explicit_values_are_accepted PASSED [ 36%]
tests/test_material_resolution.py::test_conflicting_explicit_value_is_rejected PASSED [ 36%]
tests/test_material_resolution.py::test_explicit_null_against_stored_value_is_a_conflict PASSED [ 37%]
tests/test_material_resolution.py::test_unknown_version_raises PASSED    [ 37%]
tests/test_material_resolution.py::test_legacy_version_outside_bounds_is_reported PASSED [ 37%]
tests/test_material_resolution.py::test_display_name_is_truncated_to_input_limit PASSED [ 38%]
tests/test_material_resolution.py::test_request_level_resolution_only_replaces_linked_materials PASSED [ 38%]
tests/test_materials_api.py::test_material_library_round_trip PASSED     [ 39%]
tests/test_materials_api.py::test_version_with_unknown_provenance_key_is_rejected_on_write PASSED [ 39%]
tests/test_model_parameters.py::test_every_parameter_has_unit_and_reference PASSED [ 39%]
tests/test_model_parameters.py::test_manifest_sha_is_stable_and_hex PASSED [ 40%]
tests/test_model_parameters.py::test_unknown_parameter_raises PASSED     [ 40%]
tests/test_model_parameters.py::test_model_parameter_endpoint PASSED     [ 41%]
tests/test_model_parameters.py::test_default_assumptions_endpoint PASSED [ 41%]
tests/test_model_parameters.py::test_model_metadata_endpoint PASSED      [ 41%]
tests/test_model_parameters.py::test_single_parameter_endpoint PASSED    [ 42%]
tests/test_model_parameters.py::test_material_fields_endpoint PASSED     [ 42%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_area_factor-1.4] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_insulation_clo-0.9] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_material_field_participates[evaporative_resistance_m2pa_w-40.0] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_emissivity-0.5] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_transmittance-0.15] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[projected_solar_area_factor-0.4] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_reflectance-0.7] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_transmittance-0.2] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_mass_kg-95.0] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_surface_area_m2-2.4] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_core_temperature_c-37.4] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_skin_temperature_c-31.0] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_person_field_participates[met-1.2] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_person_field_participates[position-sitting] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update0-perturbed_update0] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update1-perturbed_update1] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update2-perturbed_update2] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update3-perturbed_update3] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update4-perturbed_update4] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update5-perturbed_update5] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update6-perturbed_update6] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update7-perturbed_update7] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update8-perturbed_update8] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update9-perturbed_update9] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update0-perturbed_update0] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update1-perturbed_update1] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update2-perturbed_update2] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update3-perturbed_update3] PASSED [ 54%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 54%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 55%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 55%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 55%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 56%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 56%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 58%]
tests/test_result_export.py::test_missing_stage_3_diagnostics_export_as_blank_cells PASSED [ 58%]
tests/test_result_export.py::test_stage_3_diagnostics_are_exported_when_present PASSED [ 58%]
tests/test_result_export.py::test_result_csv_contains_expected_headers PASSED [ 59%]
tests/test_result_export.py::test_result_csv_contains_control_and_rc_values PASSED [ 59%]
tests/test_result_export.py::test_result_csv_with_empty_time_series_contains_only_headers PASSED [ 60%]
tests/test_result_export.py::test_result_csv_rejects_different_time_series_lengths PASSED [ 60%]
tests/test_result_export.py::test_result_json_serializes_model_dump_as_unicode PASSED [ 60%]
tests/test_result_storage.py::test_save_simulation_result_creates_gzip_json_file PASSED [ 61%]
tests/test_result_storage.py::test_save_simulation_result_creates_missing_directory PASSED [ 61%]
tests/test_result_storage.py::test_save_simulation_result_removes_temporary_file PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_preserves_unicode PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_replaces_existing_file PASSED [ 62%]
tests/test_result_storage.py::test_load_simulation_result_reads_and_validates_payload PASSED [ 63%]
tests/test_result_storage.py::test_load_simulation_result_raises_for_missing_file PASSED [ 63%]
tests/test_route_registration.py::test_method_and_path_pairs_are_unique PASSED [ 64%]
tests/test_solar.py::test_without_split_ghi_is_beam_on_projected_area PASSED [ 64%]
tests/test_solar.py::test_split_components_follow_ashrae_55_geometry PASSED [ 65%]
tests/test_solar.py::test_partial_split_is_rejected PASSED               [ 65%]
tests/test_solar.py::test_transmittance_routes_solar_to_skin PASSED      [ 65%]
tests/test_solar.py::test_posture_selects_radiation_area_ratio PASSED    [ 66%]
tests/test_spectrum_parser.py::test_parse_valid_spectrum_csv PASSED      [ 66%]
tests/test_spectrum_parser.py::test_reject_value_above_one PASSED        [ 67%]
tests/test_spectrum_parser.py::test_reject_unsorted_wavelengths PASSED   [ 67%]
tests/test_spectrum_parser.py::test_parse_spectrum_returns_checksum PASSED [ 67%]
tests/test_spectrum_parser.py::test_parse_normalizes_header_names PASSED [ 68%]
tests/test_spectrum_parser.py::test_reject_empty_spectrum PASSED         [ 68%]
tests/test_spectrum_parser.py::test_reject_non_utf8_spectrum PASSED      [ 69%]
tests/test_spectrum_parser.py::test_reject_missing_wavelength_column PASSED [ 69%]
tests/test_spectrum_parser.py::test_reject_missing_value_column PASSED   [ 69%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[not-a-number,0.8] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[0.3,not-a-number] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[nan,0.8-wavelength] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,nan-spectrum value] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[-0.3,0.8-positive] PASSED [ 72%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,-0.1-between 0 and 1] PASSED [ 72%]
tests/test_spectrum_parser.py::test_reject_single_data_point PASSED      [ 72%]
tests/test_spectrum_parser.py::test_reject_file_above_size_limit PASSED  [ 73%]
tests/test_spectrum_parser.py::test_reject_too_many_points PASSED        [ 73%]
tests/test_stage_4_2_export.py::test_export_contains_required_files PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_all_mode_requires_all_thresholds PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_any_mode_requires_one_threshold PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_no_threshold_means_all_samples_eligible PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_three_samples_cover_entire_month PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_one_legacy_sample_uses_requested_day PASSED [ 76%]
tests/test_stage_4_2_sampling.py::test_sample_count_cannot_exceed_month_days PASSED [ 76%]
tests/test_stage_4_3_estimate.py::test_daily_batch_estimate PASSED       [ 76%]
tests/test_stage_4_3_sampling.py::test_daily_stride_one_has_one_sample_per_day PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_daily_stride_seven_covers_month PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_leap_year_daily_plan_has_366_samples PASSED [ 78%]
tests/test_stage_4_3_sampling.py::test_month_plan_returns_actual_dates PASSED [ 78%]
tests/test_stage_4_3_weather_slice.py::test_slice_weather_includes_padding PASSED [ 79%]
tests/test_stage_4_3_weather_slice.py::test_slice_fails_when_range_not_covered PASSED [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile PASSED       [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile_uses_weights PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_detects_consecutive_heatwave PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_non_consecutive_hot_days_are_not_heatwave PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_retry_preserves_checkpoint_when_enabled PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_monthly_checkpoint_round_trip PASSED [ 81%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 82%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 82%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 83%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 83%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 83%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 84%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [ 84%]
tests/test_two_node.py::test_absorbed_solar_raises_clothing_surface_temperature PASSED [ 85%]
tests/test_two_node.py::test_surface_re_emits_part_of_the_absorbed_solar PASSED [ 85%]
tests/test_two_node.py::test_deprecated_absorbed_fraction_is_ignored PASSED [ 86%]
tests/test_weather_api.py::test_weather_cities_endpoint PASSED           [ 86%]
tests/test_weather_api.py::test_weather_history_endpoint PASSED          [ 86%]
tests/test_weather_api.py::test_weather_history_rejects_unknown_city PASSED [ 87%]
tests/test_weather_api.py::test_weather_history_converts_service_error_to_502 PASSED [ 87%]
tests/test_weather_api.py::test_weather_history_validates_duration[0] PASSED [ 88%]
tests/test_weather_api.py::test_weather_history_validates_duration[1441] PASSED [ 88%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_start PASSED [ 88%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_half_hour PASSED [ 89%]
tests/test_weather_interpolation.py::test_environment_clamps_negative_wind_and_solar PASSED [ 89%]
tests/test_weather_interpolation.py::test_mean_radiant_temperature_increase_is_capped PASSED [ 90%]
tests/test_weather_interpolation.py::test_interpolation_outside_range_raises PASSED [ 90%]
tests/test_weather_interpolation.py::test_interpolation_at_exact_boundaries_is_allowed PASSED [ 90%]
tests/test_weather_interpolation.py::test_from_series_rejects_series_not_covering_requested_window PASSED [ 91%]
tests/test_weather_quality.py::test_unsorted_input_is_sorted_and_noted PASSED [ 91%]
tests/test_weather_quality.py::test_identical_duplicate_is_removed PASSED [ 92%]
tests/test_weather_quality.py::test_conflicting_duplicate_is_rejected PASSED [ 92%]
tests/test_weather_quality.py::test_naive_timestamp_is_rejected PASSED   [ 93%]
tests/test_weather_quality.py::test_gap_is_reported_but_not_raised_by_normalize PASSED [ 93%]
tests/test_weather_quality.py::test_window_with_gap_inside_is_rejected PASSED [ 93%]
tests/test_weather_quality.py::test_window_outside_gap_is_accepted PASSED [ 94%]
tests/test_weather_quality.py::test_missing_tail_is_rejected PASSED      [ 94%]
tests/test_weather_quality.py::test_exact_boundaries_are_accepted PASSED [ 95%]
tests/test_weather_service.py::test_historical_weather_with_mock PASSED  [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation PASSED [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation_without_callback PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_updates_fields_and_commits PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_rejects_missing_job PASSED   [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[queued] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[running] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[completed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[failed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelling] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelled] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_rejects_missing_job PASSED [100%]

============================= 243 passed in 3.95s =============================

```

### File: `backend/docs/acceptance/stage-6-consistency/golden-refresh.md`
```markdown
# Stage 6 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional):
1. Summary average is now the time-weighted trapezoidal mean shared by all
   three pipelines (PR-1a). Trajectories are unchanged.
2. `EnvironmentAssumptions.radiation_time_convention` added (default keeps the
   legacy linear behaviour) -> parameter fingerprint changes although no
   constant changed. MODEL_PARAMETER_SET_VERSION stays 4.0.0.
3. MODEL_VERSION 0.6.0 -> 0.7.0.

| metric | before (0.6.0) | after (0.7.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | 2.1232 | 0 |
| final_core_temperature_improvement_c | 1.9117 | 1.9117 | 0 |
| average_skin_temperature_improvement_c | 1.2703 | 1.2876 | +0.0173 (definition) |

Every control/radiative_cooling point: unchanged to 1e-6 (audit grid does not
alter solve_ivp stepping). parameter_fingerprint: 19ebfc73... -> <fill from run>
```

### File: `backend/docs/acceptance/stage-8-observability/README.md`
```markdown
# Stage 8 acceptance: observability, frontend reliability surface, resume benchmark

## Stage 7 defects fixed first (Step 0)
1. Beat schedule pointed at a non-existent task name -> reaper never ran.
2. `from fastapi import logger` -> AttributeError on the city failure path.
3. `/cancel` registered twice; the live one never set `cancel_requested_at`.
4. `BatchStatus` lacked `partial_completed`; `derive_batch_status` disagreed
   with `refresh_batch_status`.
5. `load_resume_state` assumed `start_month == 1`.

## New surface
- `GET  /global-batches/{id}`                      lease_state, checkpoint_months, attempt, cancel_requested_at
- `GET  /global-batches/{id}/events`               SSE: progress / terminal (lightweight snapshot)
- `GET  /global-batches/{id}/cities/{cid}/checkpoints`  durable checkpoints + resume_from_month
- `GET  /ops/status`                               broker, workers, lease summary, recovery bound
- Frontend: Reliability panel, lease badges, checkpoint timeline, data-quality
  panel, durable checkpoint list, batch list page, Operations page.

## Manual drills (record outputs in drills.md)
1. Start a 12-month batch for 3 cities. Confirm the batch page shows
   "Updates via server-sent events" and per-city cells turn green monthly.
2. `kill -9` the worker. Within TTL + reaper interval the city shows
   "Lease expired" then "Lease live" with a new owner and the "Resumed" tag;
   `resume_from_month` on the checkpoint endpoint equals last green cell + 1.
3. Stop the API's reverse proxy SSE support (or block /events): the page
   switches to "Updates via polling" without losing state.
4. Cancel a running batch: button turns into "Cancel requested - finishing
   current month"; no new checkpoint rows appear after the request timestamp.
5. Stop Redis: /ops shows "Broker unreachable", API still answers 200.
6. `RECORD_BENCHMARK=1 pytest tests/test_stage_8_resume_benchmark.py`
   -> resume-benchmark.json with resumed_equals_full == true.

## Known limitation carried from Stage 7
Months restored from a checkpoint have no `monthly_weather_payload_sha256`
entry (no weather is fetched for them). The checkpoint row's own
`payload_sha256` (exposed in Stage 8) is the reproducibility anchor instead.
```

### File: `backend/docs/acceptance/stage-9-reliability/drills.md`
```markdown
# Stage 9 reliability drills

Each drill is run against docker-compose with one API, one Celery worker on
`default,global_standard,global_large`, and beat. Record the raw command and
the observed values; a drill without a recorded value is not accepted.

| # | Drill | Expected | Observed (fill) |
|---|---|---|---|
| 1 | Submit a single job, `kill -9` the worker mid-run | within TTL + reaper interval (180 + 60 s) `/simulations/jobs/{id}` shows `lease_state: expired` then `queued`, then `running` with a new `lease_owner`; `attempt` == 2 | |
| 2 | Redeliver a completed job message (`celery call simulation.run_weather --args '["<id>"]'`) | task returns `{"status": "skipped", "reason": "lease_not_acquired"}`; row untouched | |
| 3 | Cancel a running single job | status `cancelling` -> `cancelled` within one heartbeat; no result file written | |
| 4 | 12-month, 3-city batch, `kill -9` the worker after month 4 | city shows `Lease expired` -> `Lease live` (new owner) with the `Resumed` tag; `/checkpoints` has `resume_from_month: 5`; all rows `provenance_matches_batch: true` | |
| 5 | Bump `MODEL_VERSION` locally, retry the batch from drill 4 | `/checkpoints` shows every row `not resumable`; `data_quality.checkpoints_discarded` lists 12 months; result recomputed from month 1 | |
| 6 | Retry with `resume_from_checkpoint: false` | checkpoint rows deleted before the worker starts; `resumed_from_checkpoint: false` | |
| 7 | Block `/events` at the reverse proxy | both pages switch to "Updates via polling" and stop polling at terminal status | |
| 8 | Stop Redis | `/ops/status` -> `broker_reachable: false`; `/simulations/run-weather` still 200 from cache | |
| 9 | `global_large` batch, force one city failure | re-queued task appears on `global_large`, not `global_standard` (`celery -A app.worker.celery_app inspect reserved`) | |
```

### File: `backend/docs/acceptance/stage-optimization/optimization-summary.md`
```markdown
| name | verdict | best | objective | violation | upper feasible (viol) | min x @ max y | min y @ max x | x lower binding | plateau |
|---|---|---|---|---|---|---|---|---|---|
| Exp-A Guangzhou peak_skin ≤ 33 | infeasible | {'solar_reflectance': 0.9798, 'infrared_emissivity': 0.9886} | 0.931456 | 3.0220899999999986 | False (3.021630000000002) | None | None | False | 0.008264462809917356 |
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-C Dubai July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5004} | 0.969569 | 2.150069000000004 | False (2.2187320000000015) | None | None | False | 0.008264462809917356 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | feasible | {'solar_reflectance': 0.827, 'infrared_emissivity': 0.7751} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| Exp-D Guangzhou seed=1 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9842} | 0.93145 | 0.83145 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=2 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9853} | 0.931443 | 0.831443 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=3 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9899} | 0.931444 | 0.8314440000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=4 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9873} | 0.931442 | 0.831442 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9894} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=10 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=20 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9885} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9524} | 0.931483 | 0.831483 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| F1-infeasible-out-of-reach | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 9.03097 | False (9.03097) | None | None | False | 0.008264462809917356 |
| F2-degree-hours-gradient | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 3.25277 | False (3.25277) | None | None | False | 0.008264462809917356 |
| G1 - Air + linear solar gain | unconstrained | {'infrared_emissivity': 0.05} | 4.399347 | 0.0 | True (0.0) | None | None | None | None |
| G2 - Equal to air (shaded) | unconstrained | {'infrared_emissivity': 0.99} | 2.375719 | 0.0 | True (0.0) | None | None | None | None |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9866} | 0.803111 | 0.703111 | False (0.702697) | None | None | False | 0.008264462809917356 |
| H Dubai peak_core min, ε [0.05,0.99] | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| H1 -  Aug | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.81147 | 7.75924 | False (7.75924) | None | None | False | 0.008264462809917356 |
| H2 - Jul | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.601119 | 7.196338 | False (7.196338) | None | None | False | 0.008264462809917356 |
| I-Lhasa-min-demand-seed-1 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13279345738295323 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-2 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278631452581038 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-3 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13277891656662663 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-4 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.1327957833133253 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-5 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278593937575026 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-6 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13281778211284515 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-6: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| J-tol-1e-4 | feasible | {'infrared_emissivity': 0.5} | 0.0 | 0.0 | True (0.0) | None | None | None | None |
| J-tol-1e-4-b | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-5 | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| L 拉薩：最低需求（parameter_demand，權重 1:1） | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.05 | False | 0.2809917355371901 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）: 28% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.55 | False | 0.3305785123966942 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1: 33% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L-W 拉薩權重 2:1 / 1:2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.614 | 0.1 | False | 0.2727272727272727 |
|  ⚠ L-W 拉薩權重 2:1 / 1:2: 27% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-F1 Guangzhou Aug exceedance (rerun Exp-B) | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 0.931436 | 8.31436 | False (8.31436) | None | None | False | 0.008264462809917356 |
| S10-F2 Guangzhou Aug degree-hours | feasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 0.0 | True (0.0) | 0.98 | 0.99 | False | 0.008264462809917356 |
| S10-G1 Dubai Jul gray eps, MRT air+solar | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-G2 Dubai Jul gray eps, MRT = air | unconstrained | {'infrared_emissivity': 0.9898} | 39.2552 | 0.0 | True (0.0) | None | None | None | None |
| S10-H1 Dubai Jul selective, MRT air+solar | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.786867 | 1.0543 | False (1.0543) | None | None | False | 0.008264462809917356 |
| S10-H2 Dubai Jul selective, MRT = air | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.579197 | 0.9026 | False (0.9026) | None | None | False | 0.008264462809917356 |
| S10-I Lhasa Jul material demand seed 1 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28101970288115247 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 2 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.2810093337334935 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 3 | feasible | {'solar_reflectance': 0.6823, 'infrared_emissivity': 0.5} | 0.2811007352941177 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 4 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5} | 0.28102028811524615 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 42 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5002} | 0.28116919267707086 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 42: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 5 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28099027611044414 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-J Dubai Jul peak core, atol 0.0001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 0.001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 1e-05 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S11-F3 Guangzhou Aug degree-hours, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | 2.599091 | 0.3354 | False (0.5342) | None | None | False | 0.008264462809917356 |
| S11-G3 Dubai Jul gray eps, physical env | unconstrained | {'infrared_emissivity': 0.05} | 39.5228 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env, K=40 | unconstrained | {'infrared_emissivity': 0.05} | 39.5111 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env, K=5 | unconstrained | {'infrared_emissivity': 0.05} | 39.5341 | 0.0 | True (0.0) | None | None | None | None |
| S11-H3 Dubai Jul selective, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | 4.038676 | 1.2582 | False (1.2845) | None | None | False | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.0 | unconstrained | {'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 39.5228 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.25 | unconstrained | {'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 39.5228 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.5 | unconstrained | {'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 39.5228 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.75 | unconstrained | {'infrared_emissivity': 0.9899, 'infrared_emissivity_ground_facing': 0.05} | 39.4187 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L5 Guangzhou Aug eps + eps_g | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 2.318463 | 0.1163 | False (0.1554) | None | None | False | 0.008264462809917356 |

## Seed groups

| first name | n | solar_reflectance | infrared_emissivity | infrared_emissivity_window | infrared_emissivity_outside_window | infrared_emissivity_ground_facing | objective |
|---|---|---|---|---|---|---|---|
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | 9 | 0.9799 ± 0.0001 | 0.9877 ± 0.0020 | — | — | — | 0.9314 ± 0.0000 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | 5 | 0.8854 ± 0.0326 | 0.9150 ± 0.0782 | — | — | — | 0.0000 ± 0.0000 |
| H Dubai peak_core min, ε [0.05,0.99] | 3 | — | 0.0500 ± 0.0000 | — | — | — | 39.4968 ± 0.0000 |
| I-Lhasa-min-demand-seed-1 | 6 | 0.4806 ± 0.0000 | 0.5000 ± 0.0000 | — | — | — | 0.1328 ± 0.0000 |
| S10-I Lhasa Jul material demand seed 1 | 6 | 0.6822 ± 0.0001 | 0.5000 ± 0.0001 | — | — | — | 0.2811 ± 0.0001 |

```

