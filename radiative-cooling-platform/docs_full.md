# Source from `backend/docs/`

## Directory Structure
```text
backend/docs/acceptance/legacy-stage-3-two-node-prototype/energy-residual.txt
backend/docs/acceptance/legacy-stage-3-two-node-prototype/pytest-all.txt
backend/docs/acceptance/stage-10-spectral/golden-refresh.md
backend/docs/acceptance/stage-10-spectral/optimization-summary.json
backend/docs/acceptance/stage-10-spectral/optimization-summary.md
backend/docs/acceptance/stage-11-radiant/optimization-summary.json
backend/docs/acceptance/stage-11-radiant/optimization-summary.md
backend/docs/acceptance/stage-13-surrogate/README.md
backend/docs/acceptance/stage-13-surrogate/golden-refresh.md
backend/docs/acceptance/stage-13-surrogate/temporal-holdout.md
backend/docs/acceptance/stage-14/README.md
backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-base.md
backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-physics_informed.md
backend/docs/acceptance/stage-15/README.md
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.json
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.md
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.json
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.md
backend/docs/acceptance/stage-15/validation-report-M3-base.md
backend/docs/acceptance/stage-15/validation-report-M3-pi.md
backend/docs/acceptance/stage-16/README.md
backend/docs/acceptance/stage-17/README.md
backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/README.md
backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/result.json
backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/README.md
backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/result.json
backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/README.md
backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/result.json
backend/docs/acceptance/stage-2/golden-refresh.md
backend/docs/acceptance/stage-3-reference-comparison/golden-refresh.md
backend/docs/acceptance/stage-3-reference-comparison/pytest-all.txt
backend/docs/acceptance/stage-4-material-library/pytest-all.txt
backend/docs/acceptance/stage-5-solar-surface/golden-refresh.md
backend/docs/acceptance/stage-5-solar-surface/pytest-all.txt
backend/docs/acceptance/stage-6-consistency/golden-refresh.md
backend/docs/acceptance/stage-8-observability/README.md
backend/docs/acceptance/stage-8-observability/resume-benchmark.json
backend/docs/acceptance/stage-9-reliability/drills.md
backend/docs/acceptance/stage-optimization/optimization-summary.md
backend/docs/decisions/0001-body-surface-area.md
backend/docs/decisions/0002-gagge-controllers.md
backend/docs/decisions/0003-clothing-surface-balance.md
backend/docs/decisions/0004-material-library-provenance.md
backend/docs/decisions/0005-solar-on-clothing-surface.md
backend/docs/decisions/0006-shortwave-geometry-and-posture.md
backend/docs/decisions/0007-two-band-longwave-and-requirement-search.md
backend/docs/decisions/0008-physical-radiant-environment.md
backend/docs/decisions/0009-physical-environment-default.md
backend/docs/decisions/0010-two-zone-garment-longwave.md
backend/docs/decisions/0011-physics-trained-surrogate.md
backend/docs/decisions/0012-walking-relative-air-speed.md
backend/docs/decisions/0013-heat-stress-outcomes-and-comparison.md
backend/docs/decisions/0014-anchored-residual-surrogate.md
backend/docs/decisions/0015-surrogate-screening-and-warm-start.md
backend/docs/decisions/0016-domain-aware-use-specific-acceptance.md
backend/docs/decisions/0017-assumption-robustness-studies.md
backend/docs/environment-assumptions.md
backend/docs/model-parameters.md
```

---

## Source Code Files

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

### File: `backend/docs/acceptance/stage-10-spectral/optimization-summary.json`
```json
{
  "runs": [
    {
      "name": "J-tol-1e-4-b",
      "id": "e1db6442",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.439081,
      "best_violation": 4.098262,
      "best_metrics": {
        "peak_skin_temperature_c": 37.0226,
        "skin_exceedance_fraction": 0.939092,
        "peak_core_temperature_c": 38.2201,
        "mean_skin_cooling_c": 1.37305
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 4.098262,
      "upper_peak_skin": 37.0226,
      "evaluations": 122,
      "generations": 11,
      "seconds": 15.858,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "skin_excess_degree_hours <= 0.5: violated by 1.939, but the whole search range moves skin_excess_degree_hours by only about 0.08524 (linearised at the optimum); the target is out of reach of the selected variables",
        "peak_core_temperature_c <= 38: violated by 0.2201, but the whole search range moves peak_core_temperature_c by only about 0.058 (linearised at the optimum); the target is out of reach of the selected variables"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0242,
            "mean_skin_cooling_c": 0.0432,
            "mean_skin_temperature_c": -0.0432,
            "peak_core_temperature_c": -0.058,
            "peak_skin_temperature_c": -0.07,
            "core_exceedance_fraction": -0.0151,
            "core_excess_degree_hours": -0.00906,
            "skin_exceedance_fraction": -0.001,
            "skin_excess_degree_hours": -0.08524
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "J-tol-1e-5",
      "id": "d5c68053",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.439081,
      "best_violation": 4.098262,
      "best_metrics": {
        "peak_skin_temperature_c": 37.0226,
        "skin_exceedance_fraction": 0.939092,
        "peak_core_temperature_c": 38.2201,
        "mean_skin_cooling_c": 1.37305
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 4.098262,
      "upper_peak_skin": 37.0226,
      "evaluations": 151,
      "generations": 14,
      "seconds": 19.536,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "skin_excess_degree_hours <= 0.5: violated by 1.939, but the whole search range moves skin_excess_degree_hours by only about 0.08524 (linearised at the optimum); the target is out of reach of the selected variables",
        "peak_core_temperature_c <= 38: violated by 0.2201, but the whole search range moves peak_core_temperature_c by only about 0.058 (linearised at the optimum); the target is out of reach of the selected variables"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0242,
            "mean_skin_cooling_c": 0.0432,
            "mean_skin_temperature_c": -0.0432,
            "peak_core_temperature_c": -0.058,
            "peak_skin_temperature_c": -0.07,
            "core_exceedance_fraction": -0.0151,
            "core_excess_degree_hours": -0.00906,
            "skin_exceedance_fraction": -0.001,
            "skin_excess_degree_hours": -0.08524
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "J-tol-1e-4",
      "id": "fc14744e",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.4582,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0794,
        "mean_skin_cooling_c": 1.54682
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 34.1105,
      "evaluations": 115,
      "generations": 13,
      "seconds": 15.392,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.5245,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0176,
            "mean_skin_cooling_c": 0.4606,
            "mean_skin_temperature_c": -0.4606,
            "peak_core_temperature_c": -0.044,
            "peak_skin_temperature_c": -0.366,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": 0.0,
            "skin_excess_degree_hours": 0.0
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-6",
      "id": "5792f168",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 6,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13281778211284515,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640023,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23334
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 745,
      "generations": 30,
      "seconds": 98.687,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446585,
          "probe_high": 0.514585,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.63,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.628,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19147,
            "skin_excess_degree_hours": -2.10386
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524534,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059517,
            "mean_skin_cooling_c": 0.364694,
            "mean_skin_temperature_c": -0.364894,
            "peak_core_temperature_c": -0.087878,
            "peak_skin_temperature_c": -0.315562,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260399,
            "skin_excess_degree_hours": -0.438132
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-5",
      "id": "f2dc6007",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13278593937575026,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640091,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23329
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 741,
      "generations": 30,
      "seconds": 96.962,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446575,
          "probe_high": 0.514575,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.6298,
            "mean_skin_temperature_c": -1.6299,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.627,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.191,
            "skin_excess_degree_hours": -2.10381
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.52451,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059376,
            "mean_skin_cooling_c": 0.364851,
            "mean_skin_temperature_c": -0.364851,
            "peak_core_temperature_c": -0.087964,
            "peak_skin_temperature_c": -0.313872,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.259994,
            "skin_excess_degree_hours": -0.438201
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-4",
      "id": "bf4a830c",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.1327957833133253,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640071,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23332
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 743,
      "generations": 30,
      "seconds": 94.39,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446587,
          "probe_high": 0.514587,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.63,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.628,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19152,
            "skin_excess_degree_hours": -2.10391
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524511,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059373,
            "mean_skin_cooling_c": 0.364836,
            "mean_skin_temperature_c": -0.364836,
            "peak_core_temperature_c": -0.087961,
            "peak_skin_temperature_c": -0.315858,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260303,
            "skin_excess_degree_hours": -0.438103
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-3",
      "id": "17bea257",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13277891656662663,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640091,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23328
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 738,
      "generations": 30,
      "seconds": 95.516,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446571,
          "probe_high": 0.514571,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.6298,
            "mean_skin_temperature_c": -1.6299,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.627,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19092,
            "skin_excess_degree_hours": -2.10384
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524506,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059385,
            "mean_skin_cooling_c": 0.364711,
            "mean_skin_temperature_c": -0.364711,
            "peak_core_temperature_c": -0.087978,
            "peak_skin_temperature_c": -0.313923,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.259916,
            "skin_excess_degree_hours": -0.438013
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-2",
      "id": "3f44794e",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13278631452581038,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640071,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23331
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 742,
      "generations": 30,
      "seconds": 94.727,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446588,
          "probe_high": 0.514588,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.6299,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.627,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19155,
            "skin_excess_degree_hours": -2.10388
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524501,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059398,
            "mean_skin_cooling_c": 0.364785,
            "mean_skin_temperature_c": -0.364785,
            "peak_core_temperature_c": -0.087996,
            "peak_skin_temperature_c": -0.315987,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260409,
            "skin_excess_degree_hours": -0.438162
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-1",
      "id": "7575e16b",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13279345738295323,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640071,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23332
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 740,
      "generations": 30,
      "seconds": 100.325,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446588,
          "probe_high": 0.514588,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.63,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.628,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19152,
            "skin_excess_degree_hours": -2.10391
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524508,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059381,
            "mean_skin_cooling_c": 0.364881,
            "mean_skin_temperature_c": -0.364881,
            "peak_core_temperature_c": -0.087971,
            "peak_skin_temperature_c": -0.315897,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260335,
            "skin_excess_degree_hours": -0.438157
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "H2 - Jul",
      "id": "565fe333",
      "city": "dubai",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.99,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 3.601119,
      "best_violation": 7.196338,
      "best_metrics": {
        "peak_skin_temperature_c": 37.8585,
        "skin_exceedance_fraction": 0.970815,
        "peak_core_temperature_c": 38.9941,
        "mean_skin_cooling_c": 1.83442
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 7.196338,
      "upper_peak_skin": 37.8585,
      "evaluations": 1057,
      "generations": 30,
      "seconds": 390.447,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.17,
            "mean_skin_cooling_c": 1.6002,
            "mean_skin_temperature_c": -1.6002,
            "peak_core_temperature_c": -2.128,
            "peak_skin_temperature_c": -2.358,
            "core_exceedance_fraction": -1.3186,
            "core_excess_degree_hours": -1.61602,
            "skin_exceedance_fraction": -0.01734,
            "skin_excess_degree_hours": -3.17794
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0706,
            "mean_skin_cooling_c": 0.0966,
            "mean_skin_temperature_c": -0.0966,
            "peak_core_temperature_c": -0.132,
            "peak_skin_temperature_c": -0.148,
            "core_exceedance_fraction": -0.08828,
            "core_excess_degree_hours": -0.09152,
            "skin_exceedance_fraction": -0.00102,
            "skin_excess_degree_hours": -0.19194
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0792,
            "mean_skin_cooling_c": -0.1088,
            "mean_skin_temperature_c": 0.109,
            "peak_core_temperature_c": 0.148,
            "peak_skin_temperature_c": 0.164,
            "core_exceedance_fraction": 0.10078,
            "core_excess_degree_hours": 0.1036,
            "skin_exceedance_fraction": 0.00136,
            "skin_excess_degree_hours": 0.21608
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "H1 -  Aug",
      "id": "75b42686",
      "city": "dubai",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.99,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 3.81147,
      "best_violation": 7.75924,
      "best_metrics": {
        "peak_skin_temperature_c": 38.0157,
        "skin_exceedance_fraction": 0.971934,
        "peak_core_temperature_c": 39.1363,
        "mean_skin_cooling_c": 1.9489
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 7.75924,
      "upper_peak_skin": 38.0157,
      "evaluations": 1059,
      "generations": 30,
      "seconds": 398.358,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "low infrared_emissivity_outside_window is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.2016,
            "mean_skin_cooling_c": 1.6318,
            "mean_skin_temperature_c": -1.6318,
            "peak_core_temperature_c": -2.132,
            "peak_skin_temperature_c": -2.36,
            "core_exceedance_fraction": -0.98534,
            "core_excess_degree_hours": -1.88278,
            "skin_exceedance_fraction": -0.01594,
            "skin_excess_degree_hours": -3.24296
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0392,
            "mean_skin_cooling_c": 0.0536,
            "mean_skin_temperature_c": -0.0536,
            "peak_core_temperature_c": -0.072,
            "peak_skin_temperature_c": -0.08,
            "core_exceedance_fraction": -0.03626,
            "core_excess_degree_hours": -0.05958,
            "skin_exceedance_fraction": -0.0005,
            "skin_excess_degree_hours": -0.1065
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.189,
            "mean_skin_cooling_c": -0.2574,
            "mean_skin_temperature_c": 0.2574,
            "peak_core_temperature_c": 0.344,
            "peak_skin_temperature_c": 0.38,
            "core_exceedance_fraction": 0.17052,
            "core_excess_degree_hours": 0.28852,
            "skin_exceedance_fraction": 0.0027,
            "skin_excess_degree_hours": 0.51134
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "G2 - Equal to air (shaded)",
      "id": "b0738e64",
      "city": "guangzhou",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.375719,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 36.8985,
        "skin_exceedance_fraction": 0.933548,
        "peak_core_temperature_c": 38.1176,
        "mean_skin_cooling_c": 1.45854
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 36.8985,
      "evaluations": 142,
      "generations": 13,
      "seconds": 17.643,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.943,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.1172,
            "mean_skin_cooling_c": 0.1942,
            "mean_skin_temperature_c": -0.1944,
            "peak_core_temperature_c": -0.258,
            "peak_skin_temperature_c": -0.286,
            "core_exceedance_fraction": -0.09108,
            "core_excess_degree_hours": -0.0269,
            "skin_exceedance_fraction": -0.00878,
            "skin_excess_degree_hours": -0.37704
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "G1 - Air + linear solar gain",
      "id": "9524b52a",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 4.399347,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 72,
      "generations": 7,
      "seconds": 9.55,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0556,
            "mean_skin_cooling_c": -0.0738,
            "mean_skin_temperature_c": 0.0738,
            "peak_core_temperature_c": 0.114,
            "peak_skin_temperature_c": 0.12,
            "core_exceedance_fraction": 0.01758,
            "core_excess_degree_hours": 0.09776,
            "skin_exceedance_fraction": 0.00108,
            "skin_excess_degree_hours": 0.14612
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "F2-degree-hours-gradient",
      "id": "53682159",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.126385,
      "best_violation": 3.25277,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7782,
        "skin_exceedance_fraction": 0.931436,
        "peak_core_temperature_c": 37.9969,
        "mean_skin_cooling_c": 1.53443
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 3.25277,
      "upper_peak_skin": 36.7782,
      "evaluations": 442,
      "generations": 15,
      "seconds": 57.356,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.701,
            "mean_skin_cooling_c": 1.3778,
            "mean_skin_temperature_c": -1.3778,
            "peak_core_temperature_c": -1.886,
            "peak_skin_temperature_c": -2.068,
            "core_exceedance_fraction": -0.87962,
            "core_excess_degree_hours": -0.08126,
            "skin_exceedance_fraction": -0.0664,
            "skin_excess_degree_hours": -2.66524
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0144,
            "mean_skin_cooling_c": 0.0336,
            "mean_skin_temperature_c": -0.0336,
            "peak_core_temperature_c": -0.036,
            "peak_skin_temperature_c": -0.046,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.00058,
            "skin_excess_degree_hours": -0.06666
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "F1-infeasible-out-of-reach",
      "id": "4a13bad4",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.0; peak_core_temperature_c <= 38.0; peak_skin_temperature_c <= 32.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.126385,
      "best_violation": 9.03097,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7782,
        "skin_exceedance_fraction": 0.931436,
        "peak_core_temperature_c": 37.9969,
        "mean_skin_cooling_c": 1.53443
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 9.03097,
      "upper_peak_skin": 36.7782,
      "evaluations": 739,
      "generations": 30,
      "seconds": 94.374,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "peak_skin_temperature_c <= 32: violated by 4.778, but the whole search range moves peak_skin_temperature_c by only about 2.114 (linearised at the optimum); the target is out of reach of the selected variables"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.701,
            "mean_skin_cooling_c": 1.3778,
            "mean_skin_temperature_c": -1.3778,
            "peak_core_temperature_c": -1.886,
            "peak_skin_temperature_c": -2.068,
            "core_exceedance_fraction": -0.87962,
            "core_excess_degree_hours": -0.08126,
            "skin_exceedance_fraction": -0.0664,
            "skin_excess_degree_hours": -2.66524
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0144,
            "mean_skin_cooling_c": 0.0336,
            "mean_skin_temperature_c": -0.0336,
            "peak_core_temperature_c": -0.036,
            "peak_skin_temperature_c": -0.046,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.00058,
            "skin_excess_degree_hours": -0.06666
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "L-W \u62c9\u85a9\u6b0a\u91cd 2:1 / 1:2",
      "id": "8ba7a747",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7243,
      "evaluations": 242,
      "generations": 5,
      "seconds": 31.655,
      "plateau_fraction": 0.2727272727272727,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.614,
      "min_y_at_max_x": 0.1,
      "feasible_cell_share": 0.355,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.1,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.188,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.276,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.364,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.452,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.54,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.628,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.716,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.804,
          "minimum_x": 0.614,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.614,
          "required_x": null
        },
        {
          "y": 0.98,
          "minimum_x": 0.614,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 5",
      "id": "caffdcbc",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 202,
      "generations": 3,
      "seconds": 27.078,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 4",
      "id": "3d83bbf7",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 222,
      "generations": 4,
      "seconds": 29.775,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 3",
      "id": "3ebaa2be",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 222,
      "generations": 4,
      "seconds": 29.239,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 2",
      "id": "f0897399",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 222,
      "generations": 4,
      "seconds": 28.744,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 1",
      "id": "dd922952",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 281,
      "generations": 7,
      "seconds": 36.664,
      "plateau_fraction": 0.3305785123966942,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.628,
      "min_y_at_max_x": 0.55,
      "feasible_cell_share": 0.413,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.55,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.594,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.638,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.682,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.726,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.77,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.814,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.858,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.902,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.946,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.628,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09",
      "id": "d72418b5",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 242,
      "generations": 5,
      "seconds": 31.319,
      "plateau_fraction": 0.2809917355371901,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.628,
      "min_y_at_max_x": 0.05,
      "feasible_cell_share": 0.355,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.628,
          "required_x": null
        }
      ]
    },
    {
      "name": "H Dubai peak_core min, \u03b5 [0.05,0.99]",
      "id": "d93fc6a6",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.4968,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 23,
      "generations": 1,
      "seconds": 3.075,
      "plateau_fraction": null,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "Exp-E Guangzhou mult=20",
      "id": "e73cb312",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 20,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9885
      },
      "best_objective": 0.93144,
      "best_violation": 0.8314400000000001,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7784,
        "skin_exceedance_fraction": 0.93144,
        "peak_core_temperature_c": 37.997,
        "mean_skin_cooling_c": 1.5343
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 1042,
      "generations": 22,
      "seconds": 142.371,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-E Guangzhou mult=10",
      "id": "54d8da07",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9876
      },
      "best_objective": 0.931447,
      "best_violation": 0.831447,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931447,
        "peak_core_temperature_c": 37.9972,
        "mean_skin_cooling_c": 1.53411
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 72.705,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-E Guangzhou mult=5",
      "id": "66f1f154",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 5,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9524
      },
      "best_objective": 0.931483,
      "best_violation": 0.831483,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7819,
        "skin_exceedance_fraction": 0.931483,
        "peak_core_temperature_c": 37.9998,
        "mean_skin_cooling_c": 1.53179
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 340,
      "generations": 21,
      "seconds": 45.3,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=5",
      "id": "98519f18",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9894
      },
      "best_objective": 0.93144,
      "best_violation": 0.8314400000000001,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7784,
        "skin_exceedance_fraction": 0.93144,
        "peak_core_temperature_c": 37.997,
        "mean_skin_cooling_c": 1.53431
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 501,
      "generations": 18,
      "seconds": 71.1,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=4",
      "id": "e5877c0f",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9873
      },
      "best_objective": 0.931442,
      "best_violation": 0.831442,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7785,
        "skin_exceedance_fraction": 0.931442,
        "peak_core_temperature_c": 37.9971,
        "mean_skin_cooling_c": 1.53421
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 72.227,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=3",
      "id": "9f03fcea",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9899
      },
      "best_objective": 0.931444,
      "best_violation": 0.8314440000000001,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7784,
        "skin_exceedance_fraction": 0.931444,
        "peak_core_temperature_c": 37.997,
        "mean_skin_cooling_c": 1.53428
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 520,
      "generations": 19,
      "seconds": 73.434,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=2",
      "id": "d8f0070d",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9853
      },
      "best_objective": 0.931443,
      "best_violation": 0.831443,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931443,
        "peak_core_temperature_c": 37.9973,
        "mean_skin_cooling_c": 1.53408
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 522,
      "generations": 19,
      "seconds": 70.077,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=1",
      "id": "c1f10bd8",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9842
      },
      "best_objective": 0.93145,
      "best_violation": 0.83145,
      "best_metrics": {
        "peak_skin_temperature_c": 36.779,
        "skin_exceedance_fraction": 0.93145,
        "peak_core_temperature_c": 37.9975,
        "mean_skin_cooling_c": 1.53389
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 462,
      "generations": 16,
      "seconds": 64.497,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-C Lhasa July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
      "id": "455d0022",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.827,
        "infrared_emissivity": 0.7751
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.5537,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0906,
        "mean_skin_cooling_c": 1.49506
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 200,
      "generations": 3,
      "seconds": 27.69,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-C Dubai July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
      "id": "f99754dc",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.5004
      },
      "best_objective": 0.969569,
      "best_violation": 2.150069000000004,
      "best_metrics": {
        "peak_skin_temperature_c": 38.188,
        "skin_exceedance_fraction": 0.969569,
        "peak_core_temperature_c": 39.2805,
        "mean_skin_cooling_c": 1.70892
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 2.2187320000000015,
      "upper_peak_skin": 38.2597,
      "evaluations": 621,
      "generations": 24,
      "seconds": 89.03,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-B Guangzhou skin_exceedance \u2264 0.1 + peak_core \u2264 38",
      "id": "b25a5038",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9876
      },
      "best_objective": 0.931447,
      "best_violation": 0.831447,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931447,
        "peak_core_temperature_c": 37.9972,
        "mean_skin_cooling_c": 1.53411
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 72.203,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-A Guangzhou peak_skin \u2264 33",
      "id": "314795f8",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "mean_skin_temperature_c <= 33.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9798,
        "infrared_emissivity": 0.9886
      },
      "best_objective": 0.931456,
      "best_violation": 3.0220899999999986,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7789,
        "skin_exceedance_fraction": 0.931456,
        "peak_core_temperature_c": 37.9975,
        "mean_skin_cooling_c": 1.53397
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 3.021630000000002,
      "upper_peak_skin": 36.7782,
      "evaluations": 500,
      "generations": 18,
      "seconds": 68.218,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Guangzhou August requirement search",
      "id": "d2d9cca2",
      "city": "guangzhou",
      "months": [
        9
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9866
      },
      "best_objective": 0.803111,
      "best_violation": 0.703111,
      "best_metrics": {
        "peak_skin_temperature_c": 36.6638,
        "skin_exceedance_fraction": 0.803111,
        "peak_core_temperature_c": 37.9028,
        "mean_skin_cooling_c": 1.54986
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.702697,
      "upper_peak_skin": 36.6635,
      "evaluations": 481,
      "generations": 17,
      "seconds": 64.969,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Guangzhou August requirement search",
      "id": "6300b97f",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9876
      },
      "best_objective": 0.931447,
      "best_violation": 0.831447,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931447,
        "peak_core_temperature_c": 37.9972,
        "mean_skin_cooling_c": 1.53411
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 67.048,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    }
  ],
  "curves": [
    [
      {
        "name": "J-tol-1e-4-b",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            1004.099012
          ],
          [
            31,
            1004.099012
          ],
          [
            41,
            1004.099012
          ],
          [
            50,
            1004.099012
          ],
          [
            60,
            1004.099006
          ],
          [
            70,
            1004.098788
          ],
          [
            80,
            1004.098602
          ],
          [
            90,
            1004.098386
          ],
          [
            100,
            1004.098274
          ],
          [
            109,
            1004.098274
          ],
          [
            119,
            1004.098268
          ]
        ]
      }
    ],
    [
      {
        "name": "J-tol-1e-5",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            1004.099012
          ],
          [
            31,
            1004.099012
          ],
          [
            41,
            1004.099012
          ],
          [
            50,
            1004.099012
          ],
          [
            60,
            1004.099006
          ],
          [
            70,
            1004.098788
          ],
          [
            80,
            1004.098602
          ],
          [
            90,
            1004.098386
          ],
          [
            100,
            1004.098274
          ],
          [
            109,
            1004.098274
          ],
          [
            119,
            1004.098268
          ],
          [
            129,
            1004.098268
          ],
          [
            138,
            1004.098268
          ],
          [
            148,
            1004.098268
          ]
        ]
      }
    ],
    [
      {
        "name": "J-tol-1e-4",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            0.12419886329825881
          ],
          [
            31,
            0.12419886329825881
          ],
          [
            41,
            0.02650373477167746
          ],
          [
            48,
            0.003126385869926268
          ],
          [
            55,
            0.003126385869926268
          ],
          [
            62,
            0.0019088905598226096
          ],
          [
            69,
            1.4294289389337618e-05
          ],
          [
            79,
            1.4294289389337618e-05
          ],
          [
            87,
            1.4294289389337618e-05
          ],
          [
            95,
            1.4294289389337618e-05
          ],
          [
            100,
            1.4294289389337618e-05
          ],
          [
            106,
            1.4294289389337618e-05
          ],
          [
            112,
            1.3417167359001636e-05
          ]
        ]
      }
    ],
    [
      {
        "name": "I-Lhasa-min-demand-seed-6",
        "multiplier": 10,
        "seed": 6,
        "curve": [
          [
            41,
            2.725480144698141
          ],
          [
            61,
            1.598835370531701
          ],
          [
            81,
            1.5478510981423146
          ],
          [
            101,
            1.5478510981423146
          ],
          [
            121,
            1.5478510981423146
          ],
          [
            140,
            1.5369202950974914
          ],
          [
            160,
            1.465948708721182
          ],
          [
            180,
            1.3675561438005515
          ],
          [
            200,
            1.3634688732763527
          ],
          [
            220,
            1.3634688732763527
          ],
          [
            240,
            1.3634688732763527
          ],
          [
            260,
            1.3634688732763527
          ],
          [
            280,
            1.3634688732763527
          ],
          [
            300,
            1.339794197141067
          ],
          [
            320,
            1.339794197141067
          ],
          [
            340,
            1.3306093445884033
          ],
          [
            360,
            1.3306093445884033
          ],
          [
            380,
            1.3306093445884033
          ],
          [
            400,
            1.3306093445884033
          ],
          [
            420,
            1.3306093445884033
          ],
          [
            440,
            1.3297571142457987
          ],
          [
            460,
            1.3291632894734318
          ],
          [
            480,
            1.3291632894734318
          ],
          [
            500,
            1.3287215096567502
          ],
          [
            520,
            1.3287215096567502
          ],
          [
            540,
            1.3287215096567502
          ],
          [
            560,
            1.3287215096567502
          ],
          [
            580,
            1.3284476752662768
          ],
          [
            600,
            1.3281794657026815
          ],
          [
            620,
            1.3281794657026815
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            41,
            1.5292830036810803
          ],
          [
            61,
            1.5292830036810803
          ],
          [
            81,
            1.5292830036810803
          ],
          [
            101,
            1.5292830036810803
          ],
          [
            121,
            1.4607648156879218
          ],
          [
            141,
            1.4607648156879218
          ],
          [
            161,
            1.4607648156879218
          ],
          [
            181,
            1.4171332085650026
          ],
          [
            201,
            1.4171332085650026
          ],
          [
            221,
            1.3728744617458266
          ],
          [
            240,
            1.3728744617458266
          ],
          [
            260,
            1.361810141718447
          ],
          [
            279,
            1.3536817243271273
          ],
          [
            299,
            1.3468589721727313
          ],
          [
            319,
            1.3386054717959472
          ],
          [
            339,
            1.3386054717959472
          ],
          [
            358,
            1.3343128841499385
          ],
          [
            378,
            1.3307640871083941
          ],
          [
            397,
            1.3307640871083941
          ],
          [
            416,
            1.3307640871083941
          ],
          [
            436,
            1.3307640871083941
          ],
          [
            456,
            1.3307640871083941
          ],
          [
            476,
            1.3303804838488786
          ],
          [
            496,
            1.3299043303075035
          ],
          [
            516,
            1.3299043303075035
          ],
          [
            536,
            1.3295923702657089
          ],
          [
            556,
            1.328056453426605
          ],
          [
            576,
            1.328056453426605
          ],
          [
            596,
            1.3278584691055884
          ],
          [
            616,
            1.3278584691055884
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            1.729880422247806
          ],
          [
            61,
            1.6799872040850212
          ],
          [
            81,
            1.6799872040850212
          ],
          [
            101,
            1.6547900846508197
          ],
          [
            121,
            1.6437144237757906
          ],
          [
            141,
            1.623616521621123
          ],
          [
            161,
            1.623616521621123
          ],
          [
            181,
            1.5641344168798426
          ],
          [
            201,
            1.3559318642132812
          ],
          [
            221,
            1.3559318642132812
          ],
          [
            241,
            1.3559318642132812
          ],
          [
            261,
            1.3419121720792855
          ],
          [
            281,
            1.3419121720792855
          ],
          [
            301,
            1.3320194322777945
          ],
          [
            321,
            1.3320194322777945
          ],
          [
            341,
            1.3320194322777945
          ],
          [
            361,
            1.3320194322777945
          ],
          [
            381,
            1.3320194322777945
          ],
          [
            401,
            1.3300724140689446
          ],
          [
            421,
            1.3290957659648432
          ],
          [
            441,
            1.3289414245448143
          ],
          [
            461,
            1.3289414245448143
          ],
          [
            481,
            1.3282399626102788
          ],
          [
            501,
            1.3280759133480309
          ],
          [
            520,
            1.3280759133480309
          ],
          [
            540,
            1.3280143179772
          ],
          [
            560,
            1.3280143179772
          ],
          [
            578,
            1.3280143179772
          ],
          [
            598,
            1.327990757817316
          ],
          [
            618,
            1.3279587323065796
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            1.8527381509754774
          ],
          [
            60,
            1.8527381509754774
          ],
          [
            80,
            1.4154372964864161
          ],
          [
            99,
            1.4154372964864161
          ],
          [
            118,
            1.3691064459319628
          ],
          [
            138,
            1.3691064459319628
          ],
          [
            158,
            1.3691064459319628
          ],
          [
            177,
            1.3691064459319628
          ],
          [
            197,
            1.3691064459319628
          ],
          [
            217,
            1.345921601140767
          ],
          [
            237,
            1.345921601140767
          ],
          [
            256,
            1.3330455565885628
          ],
          [
            276,
            1.3293164099520034
          ],
          [
            296,
            1.3293164099520034
          ],
          [
            316,
            1.3293164099520034
          ],
          [
            336,
            1.3293164099520034
          ],
          [
            356,
            1.3293164099520034
          ],
          [
            376,
            1.3293164099520034
          ],
          [
            396,
            1.3281384448367912
          ],
          [
            416,
            1.3281384448367912
          ],
          [
            436,
            1.3281384448367912
          ],
          [
            456,
            1.3281384448367912
          ],
          [
            476,
            1.3281384448367912
          ],
          [
            496,
            1.327807766946713
          ],
          [
            516,
            1.327807766946713
          ],
          [
            536,
            1.327807766946713
          ],
          [
            555,
            1.327787456200275
          ],
          [
            574,
            1.327787456200275
          ],
          [
            594,
            1.327787456200275
          ],
          [
            613,
            1.327787456200275
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            1.5664646926005046
          ],
          [
            61,
            1.5664646926005046
          ],
          [
            81,
            1.5664646926005046
          ],
          [
            101,
            1.5664646926005046
          ],
          [
            121,
            1.5664646926005046
          ],
          [
            141,
            1.4719367335876792
          ],
          [
            161,
            1.3822842548434382
          ],
          [
            181,
            1.3822842548434382
          ],
          [
            201,
            1.3822842548434382
          ],
          [
            220,
            1.3822842548434382
          ],
          [
            240,
            1.3822842548434382
          ],
          [
            260,
            1.3781904250433226
          ],
          [
            280,
            1.3680592186835276
          ],
          [
            300,
            1.351534187048356
          ],
          [
            320,
            1.3350660871380085
          ],
          [
            340,
            1.3350660871380085
          ],
          [
            360,
            1.3348799081452878
          ],
          [
            379,
            1.3348799081452878
          ],
          [
            399,
            1.330306471618344
          ],
          [
            419,
            1.330306471618344
          ],
          [
            439,
            1.3283548384395156
          ],
          [
            459,
            1.3283548384395156
          ],
          [
            479,
            1.327928722651613
          ],
          [
            498,
            1.327928722651613
          ],
          [
            518,
            1.327928722651613
          ],
          [
            538,
            1.327928722651613
          ],
          [
            558,
            1.327928722651613
          ],
          [
            577,
            1.327928722651613
          ],
          [
            597,
            1.3278826544129452
          ],
          [
            617,
            1.3278582904823035
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            1.8118347063681985
          ],
          [
            61,
            1.7758508943555684
          ],
          [
            81,
            1.5007268420767232
          ],
          [
            100,
            1.5007268420767232
          ],
          [
            120,
            1.4122775078159184
          ],
          [
            140,
            1.4122775078159184
          ],
          [
            160,
            1.4122775078159184
          ],
          [
            180,
            1.3817195153238748
          ],
          [
            200,
            1.3817195153238748
          ],
          [
            220,
            1.3817195153238748
          ],
          [
            240,
            1.3577050714747463
          ],
          [
            260,
            1.3577050714747463
          ],
          [
            280,
            1.3577050714747463
          ],
          [
            300,
            1.3577050714747463
          ],
          [
            319,
            1.3577050714747463
          ],
          [
            339,
            1.3577050714747463
          ],
          [
            359,
            1.3577050714747463
          ],
          [
            378,
            1.3485231072777852
          ],
          [
            397,
            1.3397171477488845
          ],
          [
            416,
            1.3397171477488845
          ],
          [
            436,
            1.3373984308259703
          ],
          [
            456,
            1.3324943879126787
          ],
          [
            476,
            1.3324943879126787
          ],
          [
            496,
            1.3317163027859131
          ],
          [
            516,
            1.3294027261203512
          ],
          [
            536,
            1.3294027261203512
          ],
          [
            556,
            1.3294027261203512
          ],
          [
            576,
            1.3284983396148815
          ],
          [
            595,
            1.3284983396148815
          ],
          [
            615,
            1.3279349382132637
          ]
        ]
      }
    ],
    [
      {
        "name": "H2 - Jul",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1007.756422
          ],
          [
            91,
            1007.562784
          ],
          [
            120,
            1007.51585
          ],
          [
            150,
            1007.51585
          ],
          [
            180,
            1007.432442
          ],
          [
            210,
            1007.307522
          ],
          [
            240,
            1007.307522
          ],
          [
            270,
            1007.307522
          ],
          [
            300,
            1007.295212
          ],
          [
            330,
            1007.286162
          ],
          [
            360,
            1007.260034
          ],
          [
            390,
            1007.258342
          ],
          [
            420,
            1007.247392
          ],
          [
            450,
            1007.218202
          ],
          [
            480,
            1007.212878
          ],
          [
            510,
            1007.212878
          ],
          [
            539,
            1007.2096
          ],
          [
            569,
            1007.2096
          ],
          [
            599,
            1007.201024
          ],
          [
            629,
            1007.201024
          ],
          [
            659,
            1007.201024
          ],
          [
            689,
            1007.198248
          ],
          [
            719,
            1007.198248
          ],
          [
            749,
            1007.197504
          ],
          [
            779,
            1007.197504
          ],
          [
            809,
            1007.197504
          ],
          [
            839,
            1007.197504
          ],
          [
            869,
            1007.197504
          ],
          [
            899,
            1007.197504
          ],
          [
            929,
            1007.197504
          ]
        ]
      }
    ],
    [
      {
        "name": "H1 -  Aug",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1007.962926
          ],
          [
            91,
            1007.962926
          ],
          [
            121,
            1007.86505
          ],
          [
            151,
            1007.86505
          ],
          [
            181,
            1007.86505
          ],
          [
            211,
            1007.805542
          ],
          [
            241,
            1007.805542
          ],
          [
            271,
            1007.805542
          ],
          [
            301,
            1007.805542
          ],
          [
            331,
            1007.805542
          ],
          [
            361,
            1007.805542
          ],
          [
            391,
            1007.805542
          ],
          [
            421,
            1007.805542
          ],
          [
            451,
            1007.805542
          ],
          [
            481,
            1007.80406
          ],
          [
            511,
            1007.795122
          ],
          [
            541,
            1007.793032
          ],
          [
            571,
            1007.781754
          ],
          [
            601,
            1007.777556
          ],
          [
            631,
            1007.777556
          ],
          [
            661,
            1007.775496
          ],
          [
            691,
            1007.77518
          ],
          [
            721,
            1007.76721
          ],
          [
            751,
            1007.766408
          ],
          [
            781,
            1007.766408
          ],
          [
            811,
            1007.766398
          ],
          [
            841,
            1007.762224
          ],
          [
            871,
            1007.762224
          ],
          [
            901,
            1007.762206
          ],
          [
            931,
            1007.762206
          ]
        ]
      }
    ],
    [
      {
        "name": "G2 - Equal to air (shaded)",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.028599277494516084
          ],
          [
            31,
            -0.028599277494516084
          ],
          [
            41,
            -0.028599277494516084
          ],
          [
            50,
            -0.028599277494516084
          ],
          [
            60,
            -0.02864318981492294
          ],
          [
            70,
            -0.029294336729074406
          ],
          [
            80,
            -0.029917516249253807
          ],
          [
            90,
            -0.030502763497541354
          ],
          [
            100,
            -0.030984115447982748
          ],
          [
            110,
            -0.03098411712512213
          ],
          [
            120,
            -0.030994095917564895
          ],
          [
            130,
            -0.031022045106164593
          ],
          [
            139,
            -0.03102205148363758
          ]
        ]
      }
    ],
    [
      {
        "name": "G1 - Air + linear solar gain",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.23980558011366981
          ],
          [
            31,
            -0.23980558011366981
          ],
          [
            41,
            -0.24271134962652227
          ],
          [
            48,
            -0.24336568736141298
          ],
          [
            55,
            -0.24336568736141298
          ],
          [
            62,
            -0.24340580911094425
          ],
          [
            69,
            -0.24346999857057136
          ]
        ]
      }
    ],
    [
      {
        "name": "F2-degree-hours-gradient",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1003.568282
          ],
          [
            61,
            1003.36176
          ],
          [
            80,
            1003.36176
          ],
          [
            100,
            1003.276918
          ],
          [
            119,
            1003.276918
          ],
          [
            139,
            1003.276918
          ],
          [
            159,
            1003.276918
          ],
          [
            179,
            1003.276918
          ],
          [
            199,
            1003.276918
          ],
          [
            219,
            1003.276918
          ],
          [
            239,
            1003.275298
          ],
          [
            259,
            1003.26127
          ],
          [
            279,
            1003.26127
          ],
          [
            299,
            1003.26127
          ],
          [
            319,
            1003.26127
          ]
        ]
      }
    ],
    [
      {
        "name": "F1-infeasible-out-of-reach",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1009.437382
          ],
          [
            61,
            1009.17116
          ],
          [
            80,
            1009.17116
          ],
          [
            100,
            1009.062618
          ],
          [
            119,
            1009.062618
          ],
          [
            139,
            1009.062618
          ],
          [
            159,
            1009.062618
          ],
          [
            179,
            1009.062618
          ],
          [
            199,
            1009.062618
          ],
          [
            219,
            1009.062618
          ],
          [
            239,
            1009.060598
          ],
          [
            259,
            1009.04257
          ],
          [
            279,
            1009.04257
          ],
          [
            299,
            1009.04257
          ],
          [
            319,
            1009.04257
          ],
          [
            339,
            1009.041766
          ],
          [
            359,
            1009.033464
          ],
          [
            379,
            1009.033464
          ],
          [
            399,
            1009.031698
          ],
          [
            419,
            1009.031698
          ],
          [
            439,
            1009.031698
          ],
          [
            458,
            1009.031698
          ],
          [
            478,
            1009.031698
          ],
          [
            497,
            1009.031698
          ],
          [
            516,
            1009.031698
          ],
          [
            536,
            1009.031698
          ],
          [
            556,
            1009.031698
          ],
          [
            576,
            1009.031698
          ],
          [
            596,
            1009.031698
          ],
          [
            616,
            1009.031564
          ]
        ]
      }
    ],
    [
      {
        "name": "L-W \u62c9\u85a9\u6b0a\u91cd 2:1 / 1:2",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ],
          [
            121,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ]
        ]
      },
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ]
        ]
      },
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ]
        ]
      },
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ]
        ]
      },
      {
        "name": "Exp-C Lhasa July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            40,
            0.0
          ],
          [
            59,
            0.0
          ],
          [
            79,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            100,
            0.0
          ],
          [
            120,
            0.0
          ],
          [
            140,
            0.0
          ],
          [
            160,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ],
          [
            121,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "H Dubai peak_core min, \u03b5 [0.05,0.99]",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            39.4982
          ]
        ]
      }
    ],
    [
      {
        "name": "Exp-E Guangzhou mult=20",
        "multiplier": 20,
        "seed": 42,
        "curve": [
          [
            81,
            856.0663339999966
          ],
          [
            121,
            856.0663339999966
          ],
          [
            161,
            851.7379060000022
          ],
          [
            201,
            851.7379060000022
          ],
          [
            241,
            835.100569000001
          ],
          [
            281,
            834.3505189999992
          ],
          [
            321,
            834.3505189999992
          ],
          [
            361,
            832.4575259999999
          ],
          [
            401,
            832.4575259999999
          ],
          [
            441,
            832.4575259999999
          ],
          [
            481,
            832.4575259999999
          ],
          [
            521,
            832.3944630000001
          ],
          [
            561,
            832.3944630000001
          ],
          [
            601,
            832.3944630000001
          ],
          [
            641,
            832.3854540000001
          ],
          [
            681,
            832.37144
          ],
          [
            721,
            832.37144
          ],
          [
            761,
            832.37144
          ],
          [
            801,
            832.37144
          ],
          [
            841,
            832.37144
          ],
          [
            881,
            832.37144
          ],
          [
            921,
            832.37144
          ]
        ]
      },
      {
        "name": "Exp-E Guangzhou mult=10",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            913.8961620000011
          ],
          [
            61,
            856.4090770000024
          ],
          [
            80,
            856.4090770000024
          ],
          [
            100,
            835.4835520000001
          ],
          [
            119,
            835.4835520000001
          ],
          [
            139,
            835.4835520000001
          ],
          [
            159,
            835.4835520000001
          ],
          [
            179,
            835.4835520000001
          ],
          [
            199,
            835.4835520000001
          ],
          [
            219,
            835.4835520000001
          ],
          [
            239,
            835.4835520000001
          ],
          [
            259,
            832.395464
          ],
          [
            279,
            832.395464
          ],
          [
            299,
            832.395464
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.387456
          ],
          [
            378,
            832.380449
          ],
          [
            398,
            832.378447
          ]
        ]
      },
      {
        "name": "Exp-E Guangzhou mult=5",
        "multiplier": 5,
        "seed": 42,
        "curve": [
          [
            21,
            889.8420090000011
          ],
          [
            31,
            877.0468140000022
          ],
          [
            40,
            877.0468140000022
          ],
          [
            50,
            877.0468140000022
          ],
          [
            60,
            877.0468140000022
          ],
          [
            70,
            877.0468140000022
          ],
          [
            80,
            877.0468140000022
          ],
          [
            90,
            834.9655339999978
          ],
          [
            100,
            834.9655339999978
          ],
          [
            110,
            833.3325010000016
          ],
          [
            120,
            833.3325010000016
          ],
          [
            130,
            833.3325010000016
          ],
          [
            140,
            833.3325010000016
          ],
          [
            150,
            833.3325010000016
          ],
          [
            159,
            833.3325010000016
          ],
          [
            169,
            833.3325010000016
          ],
          [
            179,
            833.3325010000016
          ],
          [
            189,
            832.419488
          ],
          [
            199,
            832.4144829999999
          ],
          [
            209,
            832.4144829999999
          ],
          [
            219,
            832.4144829999999
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            40,
            896.7895560000005
          ],
          [
            60,
            847.1709389999987
          ],
          [
            80,
            846.0388070000012
          ],
          [
            100,
            845.3557240000024
          ],
          [
            120,
            832.465534
          ],
          [
            140,
            832.465534
          ],
          [
            160,
            832.465534
          ],
          [
            180,
            832.413482
          ],
          [
            200,
            832.413482
          ],
          [
            220,
            832.3854540000001
          ],
          [
            240,
            832.3854540000001
          ],
          [
            260,
            832.3854540000001
          ],
          [
            280,
            832.376445
          ],
          [
            300,
            832.37144
          ],
          [
            320,
            832.37144
          ],
          [
            340,
            832.37144
          ],
          [
            360,
            832.37144
          ],
          [
            380,
            832.37144
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            880.2294969999975
          ],
          [
            61,
            880.2294969999975
          ],
          [
            81,
            880.2294969999975
          ],
          [
            101,
            837.4636319999993
          ],
          [
            121,
            837.4376059999993
          ],
          [
            141,
            837.4376059999993
          ],
          [
            161,
            837.4376059999993
          ],
          [
            181,
            834.4175859999992
          ],
          [
            201,
            833.0965649999986
          ],
          [
            221,
            832.5725410000033
          ],
          [
            240,
            832.387456
          ],
          [
            259,
            832.387456
          ],
          [
            279,
            832.387456
          ],
          [
            298,
            832.387456
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.3854540000001
          ],
          [
            378,
            832.3814500000001
          ],
          [
            398,
            832.373442
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            847.444713000001
          ],
          [
            61,
            847.444713000001
          ],
          [
            81,
            847.444713000001
          ],
          [
            101,
            836.2016699999988
          ],
          [
            121,
            836.2016699999988
          ],
          [
            141,
            836.2016699999988
          ],
          [
            161,
            836.2016699999988
          ],
          [
            181,
            834.713582000002
          ],
          [
            201,
            834.713582000002
          ],
          [
            221,
            834.713582000002
          ],
          [
            241,
            832.4254940000001
          ],
          [
            261,
            832.4254940000001
          ],
          [
            281,
            832.413482
          ],
          [
            301,
            832.413482
          ],
          [
            321,
            832.404473
          ],
          [
            341,
            832.397466
          ],
          [
            361,
            832.3894580000001
          ],
          [
            380,
            832.3754440000001
          ],
          [
            399,
            832.3754440000001
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            885.0625300000006
          ],
          [
            61,
            866.7189869999995
          ],
          [
            81,
            855.6209890000005
          ],
          [
            101,
            855.6209890000005
          ],
          [
            121,
            855.6209890000005
          ],
          [
            141,
            855.6209890000005
          ],
          [
            161,
            855.6209890000005
          ],
          [
            181,
            843.3087769999967
          ],
          [
            201,
            839.2487169999989
          ],
          [
            221,
            839.0046729999993
          ],
          [
            241,
            832.387456
          ],
          [
            261,
            832.387456
          ],
          [
            281,
            832.387456
          ],
          [
            301,
            832.387456
          ],
          [
            321,
            832.387456
          ],
          [
            341,
            832.387456
          ],
          [
            361,
            832.387456
          ],
          [
            381,
            832.3854540000001
          ],
          [
            401,
            832.374443
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            885.1262929999987
          ],
          [
            61,
            855.9562239999967
          ],
          [
            81,
            851.8961639999987
          ],
          [
            101,
            845.8408090000015
          ],
          [
            121,
            843.4737420000032
          ],
          [
            141,
            837.6216900000026
          ],
          [
            161,
            837.6216900000026
          ],
          [
            181,
            832.3944630000001
          ],
          [
            201,
            832.3944630000001
          ],
          [
            221,
            832.3944630000001
          ],
          [
            241,
            832.3944630000001
          ],
          [
            261,
            832.3944630000001
          ],
          [
            281,
            832.3944630000001
          ],
          [
            301,
            832.387456
          ],
          [
            321,
            832.3814500000001
          ],
          [
            341,
            832.3814500000001
          ]
        ]
      },
      {
        "name": "Exp-B Guangzhou skin_exceedance \u2264 0.1 + peak_core \u2264 38",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            913.8961620000011
          ],
          [
            61,
            856.4090770000024
          ],
          [
            80,
            856.4090770000024
          ],
          [
            100,
            835.4835520000001
          ],
          [
            119,
            835.4835520000001
          ],
          [
            139,
            835.4835520000001
          ],
          [
            159,
            835.4835520000001
          ],
          [
            179,
            835.4835520000001
          ],
          [
            199,
            835.4835520000001
          ],
          [
            219,
            835.4835520000001
          ],
          [
            239,
            835.4835520000001
          ],
          [
            259,
            832.395464
          ],
          [
            279,
            832.395464
          ],
          [
            299,
            832.395464
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.387456
          ],
          [
            378,
            832.380449
          ],
          [
            398,
            832.378447
          ]
        ]
      },
      {
        "name": "Guangzhou August requirement search",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            913.8961620000011
          ],
          [
            61,
            856.4090770000024
          ],
          [
            80,
            856.4090770000024
          ],
          [
            100,
            835.4835520000001
          ],
          [
            119,
            835.4835520000001
          ],
          [
            139,
            835.4835520000001
          ],
          [
            159,
            835.4835520000001
          ],
          [
            179,
            835.4835520000001
          ],
          [
            199,
            835.4835520000001
          ],
          [
            219,
            835.4835520000001
          ],
          [
            239,
            835.4835520000001
          ],
          [
            259,
            832.395464
          ],
          [
            279,
            832.395464
          ],
          [
            299,
            832.395464
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.387456
          ],
          [
            378,
            832.380449
          ],
          [
            398,
            832.378447
          ]
        ]
      }
    ],
    [
      {
        "name": "Exp-C Dubai July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            2208.255085000003
          ],
          [
            61,
            2208.255085000003
          ],
          [
            81,
            2178.0948249999983
          ],
          [
            101,
            2161.7336640000003
          ],
          [
            121,
            2161.7336640000003
          ],
          [
            141,
            2161.7336640000003
          ],
          [
            161,
            2158.2036339999977
          ],
          [
            181,
            2157.297628000003
          ],
          [
            201,
            2154.674605000002
          ],
          [
            221,
            2154.572602999999
          ],
          [
            241,
            2154.572602999999
          ],
          [
            261,
            2154.572602999999
          ],
          [
            281,
            2152.5525829999965
          ],
          [
            300,
            2152.5525829999965
          ],
          [
            320,
            2152.2495800000006
          ],
          [
            340,
            2152.2495800000006
          ],
          [
            360,
            2152.2495800000006
          ],
          [
            380,
            2151.9475779999984
          ],
          [
            400,
            2151.8465770000016
          ],
          [
            420,
            2151.3405709999993
          ],
          [
            440,
            2151.3405709999993
          ],
          [
            460,
            2151.3405709999993
          ],
          [
            480,
            2151.140571
          ],
          [
            500,
            2151.0385690000035
          ]
        ]
      }
    ],
    [
      {
        "name": "Exp-A Guangzhou peak_skin \u2264 33",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            3083.594161999997
          ],
          [
            61,
            3044.3620770000007
          ],
          [
            80,
            3044.3620770000007
          ],
          [
            100,
            3027.921551999998
          ],
          [
            119,
            3027.921551999998
          ],
          [
            139,
            3027.921551999998
          ],
          [
            159,
            3027.921551999998
          ],
          [
            179,
            3027.921551999998
          ],
          [
            199,
            3027.921551999998
          ],
          [
            219,
            3027.921551999998
          ],
          [
            239,
            3027.5515950000013
          ],
          [
            259,
            3024.7315060000014
          ],
          [
            279,
            3024.7315060000014
          ],
          [
            299,
            3024.7315060000014
          ],
          [
            319,
            3024.7315060000014
          ],
          [
            339,
            3024.5815050000033
          ],
          [
            359,
            3023.0214559999986
          ],
          [
            379,
            3023.0214559999986
          ]
        ]
      }
    ],
    [
      {
        "name": "Guangzhou August requirement search",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            734.067234
          ],
          [
            61,
            728.749922
          ],
          [
            81,
            720.40959
          ],
          [
            101,
            706.588783
          ],
          [
            121,
            706.588783
          ],
          [
            141,
            706.588783
          ],
          [
            161,
            706.588783
          ],
          [
            181,
            706.588783
          ],
          [
            200,
            706.588783
          ],
          [
            220,
            704.742939
          ],
          [
            240,
            704.742939
          ],
          [
            260,
            704.4246210000001
          ],
          [
            280,
            704.4246210000001
          ],
          [
            300,
            704.312509
          ],
          [
            320,
            704.214411
          ],
          [
            340,
            704.151348
          ],
          [
            360,
            703.9141109999999
          ]
        ]
      }
    ]
  ]
}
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

### File: `backend/docs/acceptance/stage-11-radiant/optimization-summary.json`
```json
{
  "runs": [
    {
      "name": "S11-F3 Guangzhou Aug degree-hours, physical env",
      "id": "a87648bc",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.5
      },
      "best_objective": 2.599091,
      "best_violation": 0.3354,
      "best_metrics": {
        "peak_skin_temperature_c": 37.1554,
        "skin_exceedance_fraction": 0.941723,
        "peak_core_temperature_c": 38.3354,
        "mean_skin_cooling_c": 1.60354
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.5342,
      "upper_peak_skin": 37.3659,
      "evaluations": 742,
      "generations": 30,
      "seconds": 130.677,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "performance worsens as infrared_emissivity becomes more demanding; its demand_direction is probably inverted for this scenario"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.9052,
            "mean_skin_cooling_c": 1.3912,
            "mean_skin_temperature_c": -1.3912,
            "peak_core_temperature_c": -2.126,
            "peak_skin_temperature_c": -2.318,
            "core_exceedance_fraction": -1.1637,
            "core_excess_degree_hours": -0.542,
            "skin_exceedance_fraction": -0.06534,
            "skin_excess_degree_hours": -2.70808
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.5245,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0918,
            "mean_skin_cooling_c": -0.1436,
            "mean_skin_temperature_c": 0.1436,
            "peak_core_temperature_c": 0.218,
            "peak_skin_temperature_c": 0.23,
            "core_exceedance_fraction": 0.12934,
            "core_excess_degree_hours": 0.04756,
            "skin_exceedance_fraction": 0.00772,
            "skin_excess_degree_hours": 0.27796
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "worsens"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "S11-H3 Dubai Jul selective, physical env",
      "id": "683ee690",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.5,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 4.038676,
      "best_violation": 1.2582,
      "best_metrics": {
        "peak_skin_temperature_c": 38.1659,
        "skin_exceedance_fraction": 0.969219,
        "peak_core_temperature_c": 39.2582,
        "mean_skin_cooling_c": 1.9629
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 1.2845,
      "upper_peak_skin": 38.1942,
      "evaluations": 1059,
      "generations": 30,
      "seconds": 321.111,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "map metric is non-monotone along infrared_emissivity_window; requirement readings are least-demanding feasible values, not thresholds"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.2342,
            "mean_skin_cooling_c": 1.668,
            "mean_skin_temperature_c": -1.668,
            "peak_core_temperature_c": -2.39,
            "peak_skin_temperature_c": -2.59,
            "core_exceedance_fraction": -0.5562,
            "core_excess_degree_hours": -2.07684,
            "skin_exceedance_fraction": -0.02022,
            "skin_excess_degree_hours": -3.30976
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.5,
          "probe_high": 0.5245,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0042,
            "mean_skin_cooling_c": -0.0054,
            "mean_skin_temperature_c": 0.0056,
            "peak_core_temperature_c": 0.026,
            "peak_skin_temperature_c": 0.03,
            "core_exceedance_fraction": 0.00372,
            "core_excess_degree_hours": 0.00532,
            "skin_exceedance_fraction": 0.0002,
            "skin_excess_degree_hours": 0.01074
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.2732,
            "mean_skin_cooling_c": -0.3708,
            "mean_skin_temperature_c": 0.3708,
            "peak_core_temperature_c": 0.572,
            "peak_skin_temperature_c": 0.62,
            "core_exceedance_fraction": 0.13248,
            "core_excess_degree_hours": 0.4536,
            "skin_exceedance_fraction": 0.00486,
            "skin_excess_degree_hours": 0.73544
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "mixed",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "S11-G3 Dubai Jul gray eps, physical env, K=40",
      "id": "ff17a793",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.5111,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4405,
        "skin_exceedance_fraction": 0.971302,
        "peak_core_temperature_c": 39.5111,
        "mean_skin_cooling_c": 1.65911
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.7957,
      "evaluations": 72,
      "generations": 7,
      "seconds": 8.967,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.1606,
            "mean_skin_cooling_c": -0.2164,
            "mean_skin_temperature_c": 0.2164,
            "peak_core_temperature_c": 0.376,
            "peak_skin_temperature_c": 0.416,
            "core_exceedance_fraction": 0.05414,
            "core_excess_degree_hours": 0.28108,
            "skin_exceedance_fraction": 0.00252,
            "skin_excess_degree_hours": 0.42948
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S11-G3 Dubai Jul gray eps, physical env, K=5",
      "id": "271e6073",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.5341,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4644,
        "skin_exceedance_fraction": 0.971487,
        "peak_core_temperature_c": 39.5341,
        "mean_skin_cooling_c": 1.86663
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 39.1941,
      "evaluations": 72,
      "generations": 7,
      "seconds": 7.714,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.373,
            "mean_skin_cooling_c": -0.4974,
            "mean_skin_temperature_c": 0.4972,
            "peak_core_temperature_c": 0.804,
            "peak_skin_temperature_c": 0.86,
            "core_exceedance_fraction": 0.1266,
            "core_excess_degree_hours": 0.65124,
            "skin_exceedance_fraction": 0.00584,
            "skin_excess_degree_hours": 0.9869
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S11-G3 Dubai Jul gray eps, physical env",
      "id": "1c8ca1ae",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.5228,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4527,
        "skin_exceedance_fraction": 0.971396,
        "peak_core_temperature_c": 39.5228,
        "mean_skin_cooling_c": 1.76575
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.9997,
      "evaluations": 72,
      "generations": 7,
      "seconds": 7.484,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.2694,
            "mean_skin_cooling_c": -0.3604,
            "mean_skin_temperature_c": 0.3604,
            "peak_core_temperature_c": 0.596,
            "peak_skin_temperature_c": 0.644,
            "core_exceedance_fraction": 0.0914,
            "core_excess_degree_hours": 0.47054,
            "skin_exceedance_fraction": 0.0042,
            "skin_excess_degree_hours": 0.71536
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S10-J Dubai Jul peak core, atol 1e-05",
      "id": "7a55bcc4",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.4968,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 72,
      "generations": 7,
      "seconds": 5.041,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0556,
            "mean_skin_cooling_c": -0.0738,
            "mean_skin_temperature_c": 0.0738,
            "peak_core_temperature_c": 0.114,
            "peak_skin_temperature_c": 0.12,
            "core_exceedance_fraction": 0.01758,
            "core_excess_degree_hours": 0.09776,
            "skin_exceedance_fraction": 0.00108,
            "skin_excess_degree_hours": 0.14612
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S10-J Dubai Jul peak core, atol 0.0001",
      "id": "8641043d",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.4968,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 72,
      "generations": 7,
      "seconds": 5.244,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0556,
            "mean_skin_cooling_c": -0.0738,
            "mean_skin_temperature_c": 0.0738,
            "peak_core_temperature_c": 0.114,
            "peak_skin_temperature_c": 0.12,
            "core_exceedance_fraction": 0.01758,
            "core_excess_degree_hours": 0.09776,
            "skin_exceedance_fraction": 0.00108,
            "skin_excess_degree_hours": 0.14612
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S10-J Dubai Jul peak core, atol 0.001",
      "id": "31b5a6fb",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.4968,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 58,
      "generations": 5,
      "seconds": 4.144,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0556,
            "mean_skin_cooling_c": -0.0738,
            "mean_skin_temperature_c": 0.0738,
            "peak_core_temperature_c": 0.114,
            "peak_skin_temperature_c": 0.12,
            "core_exceedance_fraction": 0.01758,
            "core_excess_degree_hours": 0.09776,
            "skin_exceedance_fraction": 0.00108,
            "skin_excess_degree_hours": 0.14612
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S10-I Lhasa Jul material demand seed 5",
      "id": "2e6315fc",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.6821,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.28099027611044414,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.2484,
        "skin_exceedance_fraction": 0.099278,
        "peak_core_temperature_c": 37.2008,
        "mean_skin_cooling_c": 0.77464
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 740,
      "generations": 30,
      "seconds": 53.865,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.648144,
          "probe_high": 0.716144,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2353,
            "mean_skin_cooling_c": 2.0528,
            "mean_skin_temperature_c": -2.0529,
            "peak_core_temperature_c": -0.41,
            "peak_skin_temperature_c": -2.109,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -2.86147,
            "skin_excess_degree_hours": -0.65523
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524502,
          "full_range_effects": {
            "mean_core_cooling_c": 0.042397,
            "mean_skin_cooling_c": 0.397168,
            "mean_skin_temperature_c": -0.397168,
            "peak_core_temperature_c": -0.067994,
            "peak_skin_temperature_c": -0.341972,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.219762,
            "skin_excess_degree_hours": -0.065375
          }
        }
      ],
      "required_x_at_best_y": 0.572,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": 0.572
        }
      ]
    },
    {
      "name": "S10-I Lhasa Jul material demand seed 4",
      "id": "b7748a52",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.6822,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.28102028811524615,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.2483,
        "skin_exceedance_fraction": 0.099096,
        "peak_core_temperature_c": 37.2008,
        "mean_skin_cooling_c": 0.77472
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 745,
      "generations": 30,
      "seconds": 66.244,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.648164,
          "probe_high": 0.716164,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2352,
            "mean_skin_cooling_c": 2.053,
            "mean_skin_temperature_c": -2.0531,
            "peak_core_temperature_c": -0.409,
            "peak_skin_temperature_c": -2.109,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -2.86093,
            "skin_excess_degree_hours": -0.65486
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524517,
          "full_range_effects": {
            "mean_core_cooling_c": 0.042371,
            "mean_skin_cooling_c": 0.397524,
            "mean_skin_temperature_c": -0.397324,
            "peak_core_temperature_c": -0.067953,
            "peak_skin_temperature_c": -0.341763,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.21677,
            "skin_excess_degree_hours": -0.065415
          }
        }
      ],
      "required_x_at_best_y": 0.572,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": 0.572
        }
      ]
    },
    {
      "name": "S10-I Lhasa Jul material demand seed 3",
      "id": "b4adb273",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.6823,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.2811007352941177,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.2479,
        "skin_exceedance_fraction": 0.094872,
        "peak_core_temperature_c": 37.2007,
        "mean_skin_cooling_c": 0.7751
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 741,
      "generations": 30,
      "seconds": 60.952,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.648297,
          "probe_high": 0.716297,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2353,
            "mean_skin_cooling_c": 2.0534,
            "mean_skin_temperature_c": -2.0535,
            "peak_core_temperature_c": -0.41,
            "peak_skin_temperature_c": -2.109,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -2.85519,
            "skin_excess_degree_hours": -0.6528
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.5245,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0424,
            "mean_skin_cooling_c": 0.3974,
            "mean_skin_temperature_c": -0.3972,
            "peak_core_temperature_c": -0.068,
            "peak_skin_temperature_c": -0.342,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.13488,
            "skin_excess_degree_hours": -0.06524
          }
        }
      ],
      "required_x_at_best_y": 0.572,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": 0.572
        }
      ]
    },
    {
      "name": "S10-I Lhasa Jul material demand seed 2",
      "id": "10b038e3",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.6821,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.2810093337334935,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.2484,
        "skin_exceedance_fraction": 0.099278,
        "peak_core_temperature_c": 37.2008,
        "mean_skin_cooling_c": 0.77464
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 744,
      "generations": 30,
      "seconds": 56.856,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.648138,
          "probe_high": 0.716138,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2353,
            "mean_skin_cooling_c": 2.0528,
            "mean_skin_temperature_c": -2.0529,
            "peak_core_temperature_c": -0.41,
            "peak_skin_temperature_c": -2.109,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -2.86147,
            "skin_excess_degree_hours": -0.65523
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524525,
          "full_range_effects": {
            "mean_core_cooling_c": 0.042357,
            "mean_skin_cooling_c": 0.397195,
            "mean_skin_temperature_c": -0.397195,
            "peak_core_temperature_c": -0.067931,
            "peak_skin_temperature_c": -0.341651,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.237038,
            "skin_excess_degree_hours": -0.065333
          }
        }
      ],
      "required_x_at_best_y": 0.572,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": 0.572
        }
      ]
    },
    {
      "name": "S10-I Lhasa Jul material demand seed 1",
      "id": "4921de23",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.6821,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.28101970288115247,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.2483,
        "skin_exceedance_fraction": 0.09921,
        "peak_core_temperature_c": 37.2008,
        "mean_skin_cooling_c": 0.77465
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 742,
      "generations": 30,
      "seconds": 63.392,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.648141,
          "probe_high": 0.716141,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2353,
            "mean_skin_cooling_c": 2.0529,
            "mean_skin_temperature_c": -2.0529,
            "peak_core_temperature_c": -0.41,
            "peak_skin_temperature_c": -2.109,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -2.86129,
            "skin_excess_degree_hours": -0.65522
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524533,
          "full_range_effects": {
            "mean_core_cooling_c": 0.042343,
            "mean_skin_cooling_c": 0.397265,
            "mean_skin_temperature_c": -0.397465,
            "peak_core_temperature_c": -0.067909,
            "peak_skin_temperature_c": -0.34154,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.23726,
            "skin_excess_degree_hours": -0.065412
          }
        }
      ],
      "required_x_at_best_y": 0.572,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": 0.572
        }
      ]
    },
    {
      "name": "S10-I Lhasa Jul material demand seed 42",
      "id": "04d5daf6",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.6822,
        "infrared_emissivity": 0.5002
      },
      "best_objective": 0.28116919267707086,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.2482,
        "skin_exceedance_fraction": 0.097058,
        "peak_core_temperature_c": 37.2007,
        "mean_skin_cooling_c": 0.77485
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 745,
      "generations": 30,
      "seconds": 59.941,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.648175,
          "probe_high": 0.716175,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2353,
            "mean_skin_cooling_c": 2.053,
            "mean_skin_temperature_c": -2.0529,
            "peak_core_temperature_c": -0.409,
            "peak_skin_temperature_c": -2.109,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -2.85859,
            "skin_excess_degree_hours": -0.65408
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524655,
          "full_range_effects": {
            "mean_core_cooling_c": 0.042133,
            "mean_skin_cooling_c": 0.397287,
            "mean_skin_temperature_c": -0.397287,
            "peak_core_temperature_c": -0.067573,
            "peak_skin_temperature_c": -0.341837,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.216212,
            "skin_excess_degree_hours": -0.065347
          }
        }
      ],
      "required_x_at_best_y": 0.572,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": 0.708
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": 0.64
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": 0.572
        }
      ]
    },
    {
      "name": "S10-H2 Dubai Jul selective, MRT = air",
      "id": "bddb5ea5",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.99,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 3.579197,
      "best_violation": 0.9026,
      "best_metrics": {
        "peak_skin_temperature_c": 37.7778,
        "skin_exceedance_fraction": 0.965799,
        "peak_core_temperature_c": 38.9026,
        "mean_skin_cooling_c": 1.76056
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.9026,
      "upper_peak_skin": 37.7778,
      "evaluations": 1059,
      "generations": 30,
      "seconds": 247.742,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.1596,
            "mean_skin_cooling_c": 1.5974,
            "mean_skin_temperature_c": -1.5976,
            "peak_core_temperature_c": -2.306,
            "peak_skin_temperature_c": -2.502,
            "core_exceedance_fraction": -1.04236,
            "core_excess_degree_hours": -1.67444,
            "skin_exceedance_fraction": -0.0285,
            "skin_excess_degree_hours": -3.16302
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0696,
            "mean_skin_cooling_c": 0.0962,
            "mean_skin_temperature_c": -0.0964,
            "peak_core_temperature_c": -0.14,
            "peak_skin_temperature_c": -0.15,
            "core_exceedance_fraction": -0.07094,
            "core_excess_degree_hours": -0.09718,
            "skin_exceedance_fraction": -0.002,
            "skin_excess_degree_hours": -0.19062
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0528,
            "mean_skin_cooling_c": -0.0726,
            "mean_skin_temperature_c": 0.0726,
            "peak_core_temperature_c": 0.118,
            "peak_skin_temperature_c": 0.126,
            "core_exceedance_fraction": 0.0443,
            "core_excess_degree_hours": 0.07838,
            "skin_exceedance_fraction": 0.0017,
            "skin_excess_degree_hours": 0.1435
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "S10-H1 Dubai Jul selective, MRT air+solar",
      "id": "a35ed126",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.99,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 3.786867,
      "best_violation": 1.0543,
      "best_metrics": {
        "peak_skin_temperature_c": 37.9421,
        "skin_exceedance_fraction": 0.967561,
        "peak_core_temperature_c": 39.0543,
        "mean_skin_cooling_c": 1.8633
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 1.0543,
      "upper_peak_skin": 37.9421,
      "evaluations": 1059,
      "generations": 30,
      "seconds": 218.873,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "low infrared_emissivity_outside_window is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.178,
            "mean_skin_cooling_c": 1.6076,
            "mean_skin_temperature_c": -1.6074,
            "peak_core_temperature_c": -2.308,
            "peak_skin_temperature_c": -2.504,
            "core_exceedance_fraction": -0.74958,
            "core_excess_degree_hours": -1.8592,
            "skin_exceedance_fraction": -0.02214,
            "skin_excess_degree_hours": -3.18626
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.038,
            "mean_skin_cooling_c": 0.052,
            "mean_skin_temperature_c": -0.052,
            "peak_core_temperature_c": -0.074,
            "peak_skin_temperature_c": -0.082,
            "core_exceedance_fraction": -0.02664,
            "core_excess_degree_hours": -0.05896,
            "skin_exceedance_fraction": -0.00064,
            "skin_excess_degree_hours": -0.10308
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.1582,
            "mean_skin_cooling_c": -0.2164,
            "mean_skin_temperature_c": 0.2162,
            "peak_core_temperature_c": 0.322,
            "peak_skin_temperature_c": 0.348,
            "core_exceedance_fraction": 0.10502,
            "core_excess_degree_hours": 0.24818,
            "skin_exceedance_fraction": 0.00316,
            "skin_excess_degree_hours": 0.42852
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "S10-G2 Dubai Jul gray eps, MRT = air",
      "id": "6711d887",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.9898
      },
      "best_objective": 39.2552,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.1595,
        "skin_exceedance_fraction": 0.969499,
        "peak_core_temperature_c": 39.2552,
        "mean_skin_cooling_c": 1.52149
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.1594,
      "evaluations": 133,
      "generations": 12,
      "seconds": 9.882,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.942759,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.101878,
            "mean_skin_cooling_c": 0.138092,
            "mean_skin_temperature_c": -0.138092,
            "peak_core_temperature_c": -0.189031,
            "peak_skin_temperature_c": -0.208929,
            "core_exceedance_fraction": -0.054083,
            "core_excess_degree_hours": -0.167441,
            "skin_exceedance_fraction": -0.001453,
            "skin_excess_degree_hours": -0.274114
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S10-G1 Dubai Jul gray eps, MRT air+solar",
      "id": "3a65ab74",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.4968,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 72,
      "generations": 7,
      "seconds": 5.406,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0556,
            "mean_skin_cooling_c": -0.0738,
            "mean_skin_temperature_c": 0.0738,
            "peak_core_temperature_c": 0.114,
            "peak_skin_temperature_c": 0.12,
            "core_exceedance_fraction": 0.01758,
            "core_excess_degree_hours": 0.09776,
            "skin_exceedance_fraction": 0.00108,
            "skin_excess_degree_hours": 0.14612
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "S10-F2 Guangzhou Aug degree-hours",
      "id": "e809dfd1",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.126385,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7782,
        "skin_exceedance_fraction": 0.931436,
        "peak_core_temperature_c": 37.9969,
        "mean_skin_cooling_c": 1.53443
      },
      "baseline_feasible": false,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 36.7782,
      "evaluations": 741,
      "generations": 30,
      "seconds": 61.16,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.701,
            "mean_skin_cooling_c": 1.3778,
            "mean_skin_temperature_c": -1.3778,
            "peak_core_temperature_c": -1.886,
            "peak_skin_temperature_c": -2.068,
            "core_exceedance_fraction": -0.87962,
            "core_excess_degree_hours": -0.08126,
            "skin_exceedance_fraction": -0.0664,
            "skin_excess_degree_hours": -2.66524
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0144,
            "mean_skin_cooling_c": 0.0336,
            "mean_skin_temperature_c": -0.0336,
            "peak_core_temperature_c": -0.036,
            "peak_skin_temperature_c": -0.046,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.00058,
            "skin_excess_degree_hours": -0.06666
          }
        }
      ],
      "required_x_at_best_y": 0.98,
      "required_y_at_best_x": 0.99,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.98,
      "min_y_at_max_x": 0.99,
      "feasible_cell_share": 0.008,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.98,
          "required_x": 0.98
        }
      ]
    },
    {
      "name": "S10-F1 Guangzhou Aug exceedance (rerun Exp-B)",
      "id": "f3396795",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.99
      },
      "best_objective": 0.931436,
      "best_violation": 8.31436,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7782,
        "skin_exceedance_fraction": 0.931436,
        "peak_core_temperature_c": 37.9969,
        "mean_skin_cooling_c": 1.53443
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 8.31436,
      "upper_peak_skin": 36.7782,
      "evaluations": 661,
      "generations": 26,
      "seconds": 49.062,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "skin_exceedance_fraction <= 0.1: violated by 0.8314, but the whole search range moves skin_exceedance_fraction by only about 0.06698 (linearised at the optimum); the target is out of reach of the selected variables",
        "skin_exceedance_fraction is saturated: the threshold is crossed in almost the whole design space, so the metric has no usable gradient. Use skin_excess_degree_hours, which keeps one."
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.701,
            "mean_skin_cooling_c": 1.3778,
            "mean_skin_temperature_c": -1.3778,
            "peak_core_temperature_c": -1.886,
            "peak_skin_temperature_c": -2.068,
            "core_exceedance_fraction": -0.87962,
            "core_excess_degree_hours": -0.08126,
            "skin_exceedance_fraction": -0.0664,
            "skin_excess_degree_hours": -2.66524
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0144,
            "mean_skin_cooling_c": 0.0336,
            "mean_skin_temperature_c": -0.0336,
            "peak_core_temperature_c": -0.036,
            "peak_skin_temperature_c": -0.046,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.00058,
            "skin_excess_degree_hours": -0.06666
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "J-tol-1e-4-b",
      "id": "e1db6442",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.439081,
      "best_violation": 4.098262,
      "best_metrics": {
        "peak_skin_temperature_c": 37.0226,
        "skin_exceedance_fraction": 0.939092,
        "peak_core_temperature_c": 38.2201,
        "mean_skin_cooling_c": 1.37305
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 4.098262,
      "upper_peak_skin": 37.0226,
      "evaluations": 122,
      "generations": 11,
      "seconds": 15.858,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "skin_excess_degree_hours <= 0.5: violated by 1.939, but the whole search range moves skin_excess_degree_hours by only about 0.08524 (linearised at the optimum); the target is out of reach of the selected variables",
        "peak_core_temperature_c <= 38: violated by 0.2201, but the whole search range moves peak_core_temperature_c by only about 0.058 (linearised at the optimum); the target is out of reach of the selected variables"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0242,
            "mean_skin_cooling_c": 0.0432,
            "mean_skin_temperature_c": -0.0432,
            "peak_core_temperature_c": -0.058,
            "peak_skin_temperature_c": -0.07,
            "core_exceedance_fraction": -0.0151,
            "core_excess_degree_hours": -0.00906,
            "skin_exceedance_fraction": -0.001,
            "skin_excess_degree_hours": -0.08524
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "J-tol-1e-5",
      "id": "d5c68053",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.439081,
      "best_violation": 4.098262,
      "best_metrics": {
        "peak_skin_temperature_c": 37.0226,
        "skin_exceedance_fraction": 0.939092,
        "peak_core_temperature_c": 38.2201,
        "mean_skin_cooling_c": 1.37305
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 4.098262,
      "upper_peak_skin": 37.0226,
      "evaluations": 151,
      "generations": 14,
      "seconds": 19.536,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "skin_excess_degree_hours <= 0.5: violated by 1.939, but the whole search range moves skin_excess_degree_hours by only about 0.08524 (linearised at the optimum); the target is out of reach of the selected variables",
        "peak_core_temperature_c <= 38: violated by 0.2201, but the whole search range moves peak_core_temperature_c by only about 0.058 (linearised at the optimum); the target is out of reach of the selected variables"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0242,
            "mean_skin_cooling_c": 0.0432,
            "mean_skin_temperature_c": -0.0432,
            "peak_core_temperature_c": -0.058,
            "peak_skin_temperature_c": -0.07,
            "core_exceedance_fraction": -0.0151,
            "core_excess_degree_hours": -0.00906,
            "skin_exceedance_fraction": -0.001,
            "skin_excess_degree_hours": -0.08524
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "J-tol-1e-4",
      "id": "fc14744e",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.4582,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0794,
        "mean_skin_cooling_c": 1.54682
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 34.1105,
      "evaluations": 115,
      "generations": 13,
      "seconds": 15.392,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.5245,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0176,
            "mean_skin_cooling_c": 0.4606,
            "mean_skin_temperature_c": -0.4606,
            "peak_core_temperature_c": -0.044,
            "peak_skin_temperature_c": -0.366,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": 0.0,
            "skin_excess_degree_hours": 0.0
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-6",
      "id": "5792f168",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 6,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13281778211284515,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640023,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23334
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 745,
      "generations": 30,
      "seconds": 98.687,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446585,
          "probe_high": 0.514585,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.63,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.628,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19147,
            "skin_excess_degree_hours": -2.10386
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524534,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059517,
            "mean_skin_cooling_c": 0.364694,
            "mean_skin_temperature_c": -0.364894,
            "peak_core_temperature_c": -0.087878,
            "peak_skin_temperature_c": -0.315562,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260399,
            "skin_excess_degree_hours": -0.438132
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-5",
      "id": "f2dc6007",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13278593937575026,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640091,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23329
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 741,
      "generations": 30,
      "seconds": 96.962,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446575,
          "probe_high": 0.514575,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.6298,
            "mean_skin_temperature_c": -1.6299,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.627,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.191,
            "skin_excess_degree_hours": -2.10381
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.52451,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059376,
            "mean_skin_cooling_c": 0.364851,
            "mean_skin_temperature_c": -0.364851,
            "peak_core_temperature_c": -0.087964,
            "peak_skin_temperature_c": -0.313872,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.259994,
            "skin_excess_degree_hours": -0.438201
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-4",
      "id": "bf4a830c",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.1327957833133253,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640071,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23332
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 743,
      "generations": 30,
      "seconds": 94.39,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446587,
          "probe_high": 0.514587,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.63,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.628,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19152,
            "skin_excess_degree_hours": -2.10391
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524511,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059373,
            "mean_skin_cooling_c": 0.364836,
            "mean_skin_temperature_c": -0.364836,
            "peak_core_temperature_c": -0.087961,
            "peak_skin_temperature_c": -0.315858,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260303,
            "skin_excess_degree_hours": -0.438103
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-3",
      "id": "17bea257",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13277891656662663,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640091,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23328
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 738,
      "generations": 30,
      "seconds": 95.516,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446571,
          "probe_high": 0.514571,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.6298,
            "mean_skin_temperature_c": -1.6299,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.627,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19092,
            "skin_excess_degree_hours": -2.10384
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524506,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059385,
            "mean_skin_cooling_c": 0.364711,
            "mean_skin_temperature_c": -0.364711,
            "peak_core_temperature_c": -0.087978,
            "peak_skin_temperature_c": -0.313923,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.259916,
            "skin_excess_degree_hours": -0.438013
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-2",
      "id": "3f44794e",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13278631452581038,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640071,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23331
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 742,
      "generations": 30,
      "seconds": 94.727,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446588,
          "probe_high": 0.514588,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.6299,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.627,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19155,
            "skin_excess_degree_hours": -2.10388
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524501,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059398,
            "mean_skin_cooling_c": 0.364785,
            "mean_skin_temperature_c": -0.364785,
            "peak_core_temperature_c": -0.087996,
            "peak_skin_temperature_c": -0.315987,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260409,
            "skin_excess_degree_hours": -0.438162
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "I-Lhasa-min-demand-seed-1",
      "id": "7575e16b",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.4806,
        "infrared_emissivity": 0.5
      },
      "best_objective": 0.13279345738295323,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 35.7972,
        "skin_exceedance_fraction": 0.640071,
        "peak_core_temperature_c": 37.3287,
        "mean_skin_cooling_c": 0.23332
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 740,
      "generations": 30,
      "seconds": 100.325,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range",
        "infrared_emissivity requirement reads at its least demanding bound (0.5): the true requirement lies beyond the searched range",
        "41% of map cells share the minimum; ties are resolved towards the least demanding design",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.446588,
          "probe_high": 0.514588,
          "full_range_effects": {
            "mean_core_cooling_c": 0.2778,
            "mean_skin_cooling_c": 1.63,
            "mean_skin_temperature_c": -1.63,
            "peak_core_temperature_c": -0.451,
            "peak_skin_temperature_c": -1.628,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -1.19152,
            "skin_excess_degree_hours": -2.10391
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.5,
          "probe_high": 0.524508,
          "full_range_effects": {
            "mean_core_cooling_c": 0.059381,
            "mean_skin_cooling_c": 0.364881,
            "mean_skin_temperature_c": -0.364881,
            "peak_core_temperature_c": -0.087971,
            "peak_skin_temperature_c": -0.315897,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.260335,
            "skin_excess_degree_hours": -0.438157
          }
        }
      ],
      "required_x_at_best_y": 0.368,
      "required_y_at_best_x": 0.5,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.368,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.81,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.549,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.598,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.647,
          "minimum_x": 0.504,
          "required_x": 0.504
        },
        {
          "y": 0.696,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.745,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.794,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.843,
          "minimum_x": 0.436,
          "required_x": 0.436
        },
        {
          "y": 0.892,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.941,
          "minimum_x": 0.368,
          "required_x": 0.368
        },
        {
          "y": 0.99,
          "minimum_x": 0.368,
          "required_x": 0.368
        }
      ]
    },
    {
      "name": "H2 - Jul",
      "id": "565fe333",
      "city": "dubai",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.99,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 3.601119,
      "best_violation": 7.196338,
      "best_metrics": {
        "peak_skin_temperature_c": 37.8585,
        "skin_exceedance_fraction": 0.970815,
        "peak_core_temperature_c": 38.9941,
        "mean_skin_cooling_c": 1.83442
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 7.196338,
      "upper_peak_skin": 37.8585,
      "evaluations": 1057,
      "generations": 30,
      "seconds": 390.447,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.17,
            "mean_skin_cooling_c": 1.6002,
            "mean_skin_temperature_c": -1.6002,
            "peak_core_temperature_c": -2.128,
            "peak_skin_temperature_c": -2.358,
            "core_exceedance_fraction": -1.3186,
            "core_excess_degree_hours": -1.61602,
            "skin_exceedance_fraction": -0.01734,
            "skin_excess_degree_hours": -3.17794
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0706,
            "mean_skin_cooling_c": 0.0966,
            "mean_skin_temperature_c": -0.0966,
            "peak_core_temperature_c": -0.132,
            "peak_skin_temperature_c": -0.148,
            "core_exceedance_fraction": -0.08828,
            "core_excess_degree_hours": -0.09152,
            "skin_exceedance_fraction": -0.00102,
            "skin_excess_degree_hours": -0.19194
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0792,
            "mean_skin_cooling_c": -0.1088,
            "mean_skin_temperature_c": 0.109,
            "peak_core_temperature_c": 0.148,
            "peak_skin_temperature_c": 0.164,
            "core_exceedance_fraction": 0.10078,
            "core_excess_degree_hours": 0.1036,
            "skin_exceedance_fraction": 0.00136,
            "skin_excess_degree_hours": 0.21608
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "H1 -  Aug",
      "id": "75b42686",
      "city": "dubai",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity_window": 0.99,
        "infrared_emissivity_outside_window": 0.05
      },
      "best_objective": 3.81147,
      "best_violation": 7.75924,
      "best_metrics": {
        "peak_skin_temperature_c": 38.0157,
        "skin_exceedance_fraction": 0.971934,
        "peak_core_temperature_c": 39.1363,
        "mean_skin_cooling_c": 1.9489
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 7.75924,
      "upper_peak_skin": 38.0157,
      "evaluations": 1059,
      "generations": 30,
      "seconds": 398.358,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity_window sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "best infrared_emissivity_outside_window sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "low infrared_emissivity_outside_window is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 1.2016,
            "mean_skin_cooling_c": 1.6318,
            "mean_skin_temperature_c": -1.6318,
            "peak_core_temperature_c": -2.132,
            "peak_skin_temperature_c": -2.36,
            "core_exceedance_fraction": -0.98534,
            "core_excess_degree_hours": -1.88278,
            "skin_exceedance_fraction": -0.01594,
            "skin_excess_degree_hours": -3.24296
          }
        },
        {
          "name": "infrared_emissivity_window",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0392,
            "mean_skin_cooling_c": 0.0536,
            "mean_skin_temperature_c": -0.0536,
            "peak_core_temperature_c": -0.072,
            "peak_skin_temperature_c": -0.08,
            "core_exceedance_fraction": -0.03626,
            "core_excess_degree_hours": -0.05958,
            "skin_exceedance_fraction": -0.0005,
            "skin_excess_degree_hours": -0.1065
          }
        },
        {
          "name": "infrared_emissivity_outside_window",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.189,
            "mean_skin_cooling_c": -0.2574,
            "mean_skin_temperature_c": 0.2574,
            "peak_core_temperature_c": 0.344,
            "peak_skin_temperature_c": 0.38,
            "core_exceedance_fraction": 0.17052,
            "core_excess_degree_hours": 0.28852,
            "skin_exceedance_fraction": 0.0027,
            "skin_excess_degree_hours": 0.51134
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "infrared_emissivity_window \u00d7 infrared_emissivity_outside_window",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "G2 - Equal to air (shaded)",
      "id": "b0738e64",
      "city": "guangzhou",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.375719,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 36.8985,
        "skin_exceedance_fraction": 0.933548,
        "peak_core_temperature_c": 38.1176,
        "mean_skin_cooling_c": 1.45854
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 36.8985,
      "evaluations": 142,
      "generations": 13,
      "seconds": 17.643,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.943,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.1172,
            "mean_skin_cooling_c": 0.1942,
            "mean_skin_temperature_c": -0.1944,
            "peak_core_temperature_c": -0.258,
            "peak_skin_temperature_c": -0.286,
            "core_exceedance_fraction": -0.09108,
            "core_excess_degree_hours": -0.0269,
            "skin_exceedance_fraction": -0.00878,
            "skin_excess_degree_hours": -0.37704
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "G1 - Air + linear solar gain",
      "id": "9524b52a",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 4.399347,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 72,
      "generations": 7,
      "seconds": 9.55,
      "plateau_fraction": null,
      "warnings": [
        "best infrared_emissivity sits at its lower search bound (0.05); the optimum may lie outside the searched range",
        "best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)",
        "low infrared_emissivity is favoured because T_mrt = T_air + solar gain places the non-sky hemisphere above the clothing surface; repeat with mean_radiant_temperature_method = equal_to_air before reporting this"
      ],
      "sensitivities": [
        {
          "name": "infrared_emissivity",
          "probe_low": 0.05,
          "probe_high": 0.097,
          "full_range_effects": {
            "mean_core_cooling_c": -0.0556,
            "mean_skin_cooling_c": -0.0738,
            "mean_skin_temperature_c": 0.0738,
            "peak_core_temperature_c": 0.114,
            "peak_skin_temperature_c": 0.12,
            "core_exceedance_fraction": 0.01758,
            "core_excess_degree_hours": 0.09776,
            "skin_exceedance_fraction": 0.00108,
            "skin_excess_degree_hours": 0.14612
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "F2-degree-hours-gradient",
      "id": "53682159",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.5; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.126385,
      "best_violation": 3.25277,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7782,
        "skin_exceedance_fraction": 0.931436,
        "peak_core_temperature_c": 37.9969,
        "mean_skin_cooling_c": 1.53443
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 3.25277,
      "upper_peak_skin": 36.7782,
      "evaluations": 442,
      "generations": 15,
      "seconds": 57.356,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.701,
            "mean_skin_cooling_c": 1.3778,
            "mean_skin_temperature_c": -1.3778,
            "peak_core_temperature_c": -1.886,
            "peak_skin_temperature_c": -2.068,
            "core_exceedance_fraction": -0.87962,
            "core_excess_degree_hours": -0.08126,
            "skin_exceedance_fraction": -0.0664,
            "skin_excess_degree_hours": -2.66524
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0144,
            "mean_skin_cooling_c": 0.0336,
            "mean_skin_temperature_c": -0.0336,
            "peak_core_temperature_c": -0.036,
            "peak_skin_temperature_c": -0.046,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.00058,
            "skin_excess_degree_hours": -0.06666
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "F1-infeasible-out-of-reach",
      "id": "4a13bad4",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_excess_degree_hours <= 0.0; peak_core_temperature_c <= 38.0; peak_skin_temperature_c <= 32.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.99
      },
      "best_objective": 2.126385,
      "best_violation": 9.03097,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7782,
        "skin_exceedance_fraction": 0.931436,
        "peak_core_temperature_c": 37.9969,
        "mean_skin_cooling_c": 1.53443
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 9.03097,
      "upper_peak_skin": 36.7782,
      "evaluations": 739,
      "generations": 30,
      "seconds": 94.374,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [
        "best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range",
        "best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range",
        "peak_skin_temperature_c <= 32: violated by 4.778, but the whole search range moves peak_skin_temperature_c by only about 2.114 (linearised at the optimum); the target is out of reach of the selected variables"
      ],
      "sensitivities": [
        {
          "name": "solar_reflectance",
          "probe_low": 0.946,
          "probe_high": 0.98,
          "full_range_effects": {
            "mean_core_cooling_c": 0.701,
            "mean_skin_cooling_c": 1.3778,
            "mean_skin_temperature_c": -1.3778,
            "peak_core_temperature_c": -1.886,
            "peak_skin_temperature_c": -2.068,
            "core_exceedance_fraction": -0.87962,
            "core_excess_degree_hours": -0.08126,
            "skin_exceedance_fraction": -0.0664,
            "skin_excess_degree_hours": -2.66524
          }
        },
        {
          "name": "infrared_emissivity",
          "probe_low": 0.9655,
          "probe_high": 0.99,
          "full_range_effects": {
            "mean_core_cooling_c": 0.0144,
            "mean_skin_cooling_c": 0.0336,
            "mean_skin_temperature_c": -0.0336,
            "peak_core_temperature_c": -0.036,
            "peak_skin_temperature_c": -0.046,
            "core_exceedance_fraction": 0.0,
            "core_excess_degree_hours": 0.0,
            "skin_exceedance_fraction": -0.00058,
            "skin_excess_degree_hours": -0.06666
          }
        }
      ],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        "improves",
        "improves"
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "L-W \u62c9\u85a9\u6b0a\u91cd 2:1 / 1:2",
      "id": "8ba7a747",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7243,
      "evaluations": 242,
      "generations": 5,
      "seconds": 31.655,
      "plateau_fraction": 0.2727272727272727,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.614,
      "min_y_at_max_x": 0.1,
      "feasible_cell_share": 0.355,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.1,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.188,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.276,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.364,
          "minimum_x": 0.802,
          "required_x": null
        },
        {
          "y": 0.452,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.54,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.628,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.716,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.804,
          "minimum_x": 0.614,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.614,
          "required_x": null
        },
        {
          "y": 0.98,
          "minimum_x": 0.614,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 5",
      "id": "caffdcbc",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 202,
      "generations": 3,
      "seconds": 27.078,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 4",
      "id": "3d83bbf7",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 222,
      "generations": 4,
      "seconds": 29.775,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 3",
      "id": "3ebaa2be",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 222,
      "generations": 4,
      "seconds": 29.239,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 2",
      "id": "f0897399",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 222,
      "generations": 4,
      "seconds": 28.744,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 1",
      "id": "dd922952",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 281,
      "generations": 7,
      "seconds": 36.664,
      "plateau_fraction": 0.3305785123966942,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.628,
      "min_y_at_max_x": 0.55,
      "feasible_cell_share": 0.413,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.55,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.594,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.638,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.682,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.726,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.77,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.814,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.858,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.902,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.946,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.628,
          "required_x": null
        }
      ]
    },
    {
      "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09",
      "id": "d72418b5",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.9,
        "infrared_emissivity": 0.95
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.1375,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0433,
        "mean_skin_cooling_c": 1.96577
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 242,
      "generations": 5,
      "seconds": 31.319,
      "plateau_fraction": 0.2809917355371901,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.628,
      "min_y_at_max_x": 0.05,
      "feasible_cell_share": 0.355,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.05,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.144,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.238,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.332,
          "minimum_x": 0.804,
          "required_x": null
        },
        {
          "y": 0.426,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.52,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.614,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.708,
          "minimum_x": 0.716,
          "required_x": null
        },
        {
          "y": 0.802,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.896,
          "minimum_x": 0.628,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.628,
          "required_x": null
        }
      ]
    },
    {
      "name": "H Dubai peak_core min, \u03b5 [0.05,0.99]",
      "id": "d93fc6a6",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "",
      "verdict": "unconstrained",
      "best": {
        "infrared_emissivity": 0.05
      },
      "best_objective": 39.4968,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 38.4243,
        "skin_exceedance_fraction": 0.971222,
        "peak_core_temperature_c": 39.4968,
        "mean_skin_cooling_c": 1.55468
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 38.5257,
      "evaluations": 23,
      "generations": 1,
      "seconds": 3.075,
      "plateau_fraction": null,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ]
    },
    {
      "name": "Exp-E Guangzhou mult=20",
      "id": "e73cb312",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 20,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9885
      },
      "best_objective": 0.93144,
      "best_violation": 0.8314400000000001,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7784,
        "skin_exceedance_fraction": 0.93144,
        "peak_core_temperature_c": 37.997,
        "mean_skin_cooling_c": 1.5343
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 1042,
      "generations": 22,
      "seconds": 142.371,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-E Guangzhou mult=10",
      "id": "54d8da07",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9876
      },
      "best_objective": 0.931447,
      "best_violation": 0.831447,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931447,
        "peak_core_temperature_c": 37.9972,
        "mean_skin_cooling_c": 1.53411
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 72.705,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-E Guangzhou mult=5",
      "id": "66f1f154",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 5,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9524
      },
      "best_objective": 0.931483,
      "best_violation": 0.831483,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7819,
        "skin_exceedance_fraction": 0.931483,
        "peak_core_temperature_c": 37.9998,
        "mean_skin_cooling_c": 1.53179
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 340,
      "generations": 21,
      "seconds": 45.3,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=5",
      "id": "98519f18",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 5,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9894
      },
      "best_objective": 0.93144,
      "best_violation": 0.8314400000000001,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7784,
        "skin_exceedance_fraction": 0.93144,
        "peak_core_temperature_c": 37.997,
        "mean_skin_cooling_c": 1.53431
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 501,
      "generations": 18,
      "seconds": 71.1,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=4",
      "id": "e5877c0f",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 4,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9873
      },
      "best_objective": 0.931442,
      "best_violation": 0.831442,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7785,
        "skin_exceedance_fraction": 0.931442,
        "peak_core_temperature_c": 37.9971,
        "mean_skin_cooling_c": 1.53421
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 72.227,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=3",
      "id": "9f03fcea",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 3,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9899
      },
      "best_objective": 0.931444,
      "best_violation": 0.8314440000000001,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7784,
        "skin_exceedance_fraction": 0.931444,
        "peak_core_temperature_c": 37.997,
        "mean_skin_cooling_c": 1.53428
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 520,
      "generations": 19,
      "seconds": 73.434,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=2",
      "id": "d8f0070d",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 2,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9853
      },
      "best_objective": 0.931443,
      "best_violation": 0.831443,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931443,
        "peak_core_temperature_c": 37.9973,
        "mean_skin_cooling_c": 1.53408
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 522,
      "generations": 19,
      "seconds": 70.077,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-D Guangzhou seed=1",
      "id": "c1f10bd8",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 1,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9842
      },
      "best_objective": 0.93145,
      "best_violation": 0.83145,
      "best_metrics": {
        "peak_skin_temperature_c": 36.779,
        "skin_exceedance_fraction": 0.93145,
        "peak_core_temperature_c": 37.9975,
        "mean_skin_cooling_c": 1.53389
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 462,
      "generations": 16,
      "seconds": 64.497,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-C Lhasa July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
      "id": "455d0022",
      "city": "lhasa",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "feasible",
      "best": {
        "solar_reflectance": 0.827,
        "infrared_emissivity": 0.7751
      },
      "best_objective": 0.0,
      "best_violation": 0.0,
      "best_metrics": {
        "peak_skin_temperature_c": 34.5537,
        "skin_exceedance_fraction": 0.0,
        "peak_core_temperature_c": 37.0906,
        "mean_skin_cooling_c": 1.49506
      },
      "baseline_feasible": true,
      "upper_feasible": true,
      "upper_violation": 0.0,
      "upper_peak_skin": 33.7608,
      "evaluations": 200,
      "generations": 3,
      "seconds": 27.69,
      "plateau_fraction": 0.4132231404958678,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": 0.572,
      "min_y_at_max_x": 0.5,
      "feasible_cell_share": 0.521,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": 0.708,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": 0.64,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": 0.572,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-C Dubai July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
      "id": "f99754dc",
      "city": "dubai",
      "months": [
        7
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.5004
      },
      "best_objective": 0.969569,
      "best_violation": 2.150069000000004,
      "best_metrics": {
        "peak_skin_temperature_c": 38.188,
        "skin_exceedance_fraction": 0.969569,
        "peak_core_temperature_c": 39.2805,
        "mean_skin_cooling_c": 1.70892
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 2.2187320000000015,
      "upper_peak_skin": 38.2597,
      "evaluations": 621,
      "generations": 24,
      "seconds": 89.03,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-B Guangzhou skin_exceedance \u2264 0.1 + peak_core \u2264 38",
      "id": "b25a5038",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9876
      },
      "best_objective": 0.931447,
      "best_violation": 0.831447,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931447,
        "peak_core_temperature_c": 37.9972,
        "mean_skin_cooling_c": 1.53411
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 72.203,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Exp-A Guangzhou peak_skin \u2264 33",
      "id": "314795f8",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "mean_skin_temperature_c <= 33.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9798,
        "infrared_emissivity": 0.9886
      },
      "best_objective": 0.931456,
      "best_violation": 3.0220899999999986,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7789,
        "skin_exceedance_fraction": 0.931456,
        "peak_core_temperature_c": 37.9975,
        "mean_skin_cooling_c": 1.53397
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 3.021630000000002,
      "upper_peak_skin": 36.7782,
      "evaluations": 500,
      "generations": 18,
      "seconds": 68.218,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Guangzhou August requirement search",
      "id": "d2d9cca2",
      "city": "guangzhou",
      "months": [
        9
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.98,
        "infrared_emissivity": 0.9866
      },
      "best_objective": 0.803111,
      "best_violation": 0.703111,
      "best_metrics": {
        "peak_skin_temperature_c": 36.6638,
        "skin_exceedance_fraction": 0.803111,
        "peak_core_temperature_c": 37.9028,
        "mean_skin_cooling_c": 1.54986
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.702697,
      "upper_peak_skin": 36.6635,
      "evaluations": 481,
      "generations": 17,
      "seconds": 64.969,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    },
    {
      "name": "Guangzhou August requirement search",
      "id": "6300b97f",
      "city": "guangzhou",
      "months": [
        8
      ],
      "seed": 42,
      "mult": 10,
      "constraints": "skin_exceedance_fraction <= 0.1; peak_core_temperature_c <= 38.0",
      "verdict": "infeasible",
      "best": {
        "solar_reflectance": 0.9799,
        "infrared_emissivity": 0.9876
      },
      "best_objective": 0.931447,
      "best_violation": 0.831447,
      "best_metrics": {
        "peak_skin_temperature_c": 36.7787,
        "skin_exceedance_fraction": 0.931447,
        "peak_core_temperature_c": 37.9972,
        "mean_skin_cooling_c": 1.53411
      },
      "baseline_feasible": false,
      "upper_feasible": false,
      "upper_violation": 0.8314360000000001,
      "upper_peak_skin": 36.7782,
      "evaluations": 519,
      "generations": 19,
      "seconds": 67.048,
      "plateau_fraction": 0.008264462809917356,
      "warnings": [],
      "sensitivities": [],
      "required_x_at_best_y": null,
      "required_y_at_best_x": null,
      "objective_trend": [
        null,
        null
      ],
      "map": "solar_reflectance \u00d7 infrared_emissivity",
      "min_x_at_max_y": null,
      "min_y_at_max_x": null,
      "feasible_cell_share": 0.0,
      "x_lower_bound_binding": false,
      "frontier": [
        {
          "y": 0.5,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.549,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.598,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.647,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.696,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.745,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.794,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.843,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.892,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.941,
          "minimum_x": null,
          "required_x": null
        },
        {
          "y": 0.99,
          "minimum_x": null,
          "required_x": null
        }
      ]
    }
  ],
  "curves": [
    [
      {
        "name": "S11-F3 Guangzhou Aug degree-hours, physical env",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1000.4408
          ],
          [
            61,
            1000.4408
          ],
          [
            81,
            1000.3953
          ],
          [
            101,
            1000.3801
          ],
          [
            121,
            1000.3532
          ],
          [
            141,
            1000.3532
          ],
          [
            161,
            1000.3532
          ],
          [
            181,
            1000.3532
          ],
          [
            200,
            1000.3532
          ],
          [
            220,
            1000.3503
          ],
          [
            240,
            1000.3433
          ],
          [
            260,
            1000.3366
          ],
          [
            280,
            1000.3366
          ],
          [
            300,
            1000.3366
          ],
          [
            320,
            1000.3366
          ],
          [
            340,
            1000.3366
          ],
          [
            360,
            1000.3366
          ],
          [
            380,
            1000.3366
          ],
          [
            400,
            1000.3364
          ],
          [
            420,
            1000.3364
          ],
          [
            440,
            1000.3362
          ],
          [
            460,
            1000.3362
          ],
          [
            480,
            1000.3357
          ],
          [
            500,
            1000.3357
          ],
          [
            519,
            1000.3355
          ],
          [
            539,
            1000.3355
          ],
          [
            559,
            1000.3355
          ],
          [
            579,
            1000.3355
          ],
          [
            599,
            1000.3355
          ],
          [
            619,
            1000.3355
          ]
        ]
      }
    ],
    [
      {
        "name": "S11-H3 Dubai Jul selective, physical env",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1001.3258
          ],
          [
            91,
            1001.3258
          ],
          [
            121,
            1001.3033
          ],
          [
            151,
            1001.3033
          ],
          [
            181,
            1001.2845
          ],
          [
            211,
            1001.2845
          ],
          [
            241,
            1001.2726
          ],
          [
            271,
            1001.2726
          ],
          [
            301,
            1001.2726
          ],
          [
            331,
            1001.2726
          ],
          [
            361,
            1001.2666
          ],
          [
            391,
            1001.2666
          ],
          [
            421,
            1001.2666
          ],
          [
            451,
            1001.2641
          ],
          [
            481,
            1001.2641
          ],
          [
            511,
            1001.2641
          ],
          [
            541,
            1001.2641
          ],
          [
            571,
            1001.2641
          ],
          [
            601,
            1001.2629
          ],
          [
            631,
            1001.2619
          ],
          [
            661,
            1001.26
          ],
          [
            691,
            1001.26
          ],
          [
            721,
            1001.2599
          ],
          [
            751,
            1001.2599
          ],
          [
            781,
            1001.2592
          ],
          [
            811,
            1001.2588
          ],
          [
            841,
            1001.2588
          ],
          [
            871,
            1001.2588
          ],
          [
            901,
            1001.2588
          ],
          [
            931,
            1001.2588
          ]
        ]
      }
    ],
    [
      {
        "name": "S11-G3 Dubai Jul gray eps, physical env, K=40",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.30588758011367134
          ],
          [
            31,
            -0.30588758011367134
          ],
          [
            41,
            -0.309597349626526
          ],
          [
            48,
            -0.31049968736141054
          ],
          [
            55,
            -0.31049968736141054
          ],
          [
            62,
            -0.31059980911094487
          ],
          [
            69,
            -0.3105999985705719
          ]
        ]
      }
    ],
    [
      {
        "name": "S11-G3 Dubai Jul gray eps, physical env, K=5",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.6498875801136725
          ],
          [
            31,
            -0.6498875801136725
          ],
          [
            41,
            -0.6577973496265246
          ],
          [
            48,
            -0.6596996873614138
          ],
          [
            55,
            -0.6596996873614138
          ],
          [
            62,
            -0.659799809110941
          ],
          [
            69,
            -0.6599999985705677
          ]
        ]
      }
    ],
    [
      {
        "name": "S11-G3 Dubai Jul gray eps, physical env",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.4814875801136742
          ],
          [
            31,
            -0.4814875801136742
          ],
          [
            41,
            -0.48739734962652376
          ],
          [
            48,
            -0.48879968736141066
          ],
          [
            55,
            -0.48879968736141066
          ],
          [
            62,
            -0.488899809110945
          ],
          [
            69,
            -0.48899999857057536
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-J Dubai Jul peak core, atol 1e-05",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.09278758011367416
          ],
          [
            31,
            -0.09278758011367416
          ],
          [
            41,
            -0.0938973496265207
          ],
          [
            48,
            -0.09419968736141374
          ],
          [
            55,
            -0.09419968736141374
          ],
          [
            62,
            -0.09419980911094475
          ],
          [
            69,
            -0.09419999857057179
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-J Dubai Jul peak core, atol 0.0001",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.09278758011367416
          ],
          [
            31,
            -0.09278758011367416
          ],
          [
            41,
            -0.0938973496265207
          ],
          [
            48,
            -0.09419968736141374
          ],
          [
            55,
            -0.09419968736141374
          ],
          [
            62,
            -0.09419980911094475
          ],
          [
            69,
            -0.09419999857057179
          ]
        ]
      },
      {
        "name": "S10-G1 Dubai Jul gray eps, MRT air+solar",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.09278758011367416
          ],
          [
            31,
            -0.09278758011367416
          ],
          [
            41,
            -0.0938973496265207
          ],
          [
            48,
            -0.09419968736141374
          ],
          [
            55,
            -0.09419968736141374
          ],
          [
            62,
            -0.09419980911094475
          ],
          [
            69,
            -0.09419999857057179
          ]
        ]
      },
      {
        "name": "H Dubai peak_core min, \u03b5 [0.05,0.99]",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            39.4982
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-J Dubai Jul peak core, atol 0.001",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.09278758011367416
          ],
          [
            31,
            -0.09278758011367416
          ],
          [
            41,
            -0.0938973496265207
          ],
          [
            48,
            -0.09419968736141374
          ],
          [
            55,
            -0.09419968736141374
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-I Lhasa Jul material demand seed 5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            41,
            3.6653589139606555
          ],
          [
            61,
            3.4199656532811797
          ],
          [
            81,
            2.9414455669467836
          ],
          [
            101,
            2.9414455669467836
          ],
          [
            121,
            2.9414455669467836
          ],
          [
            141,
            2.9414455669467836
          ],
          [
            161,
            2.9414455669467836
          ],
          [
            180,
            2.9414455669467836
          ],
          [
            200,
            2.8795337866376847
          ],
          [
            220,
            2.8644898713114877
          ],
          [
            240,
            2.8644898713114877
          ],
          [
            260,
            2.849701745678628
          ],
          [
            279,
            2.849701745678628
          ],
          [
            299,
            2.8404467289653343
          ],
          [
            319,
            2.8190808087408294
          ],
          [
            339,
            2.8190808087408294
          ],
          [
            358,
            2.8190808087408294
          ],
          [
            378,
            2.8190808087408294
          ],
          [
            397,
            2.8190808087408294
          ],
          [
            415,
            2.8190808087408294
          ],
          [
            435,
            2.815350993908771
          ],
          [
            455,
            2.812602264753319
          ],
          [
            475,
            2.812602264753319
          ],
          [
            495,
            2.811780356579539
          ],
          [
            515,
            2.811780356579539
          ],
          [
            535,
            2.811780356579539
          ],
          [
            555,
            2.810245307298861
          ],
          [
            575,
            2.810245307298861
          ],
          [
            595,
            2.809904752543535
          ],
          [
            615,
            2.809904752543535
          ]
        ]
      },
      {
        "name": "S10-I Lhasa Jul material demand seed 4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            4.167440719884437
          ],
          [
            61,
            3.3276060310085462
          ],
          [
            81,
            3.3276060310085462
          ],
          [
            101,
            3.3276060310085462
          ],
          [
            121,
            3.1343351819145524
          ],
          [
            141,
            3.1343351819145524
          ],
          [
            161,
            2.8506096746178935
          ],
          [
            181,
            2.8506096746178935
          ],
          [
            201,
            2.818945970924694
          ],
          [
            221,
            2.818945970924694
          ],
          [
            241,
            2.818945970924694
          ],
          [
            261,
            2.818945970924694
          ],
          [
            280,
            2.818945970924694
          ],
          [
            300,
            2.818945970924694
          ],
          [
            320,
            2.818155942043432
          ],
          [
            340,
            2.8174647361770067
          ],
          [
            360,
            2.8137867474522853
          ],
          [
            380,
            2.8137867474522853
          ],
          [
            400,
            2.8137867474522853
          ],
          [
            420,
            2.8129160608943353
          ],
          [
            440,
            2.8129160608943353
          ],
          [
            460,
            2.8129160608943353
          ],
          [
            480,
            2.8129160608943353
          ],
          [
            500,
            2.8129160608943353
          ],
          [
            520,
            2.8108666358444214
          ],
          [
            540,
            2.8108666358444214
          ],
          [
            560,
            2.8108666358444214
          ],
          [
            580,
            2.8104522577836946
          ],
          [
            600,
            2.8101970814156427
          ],
          [
            620,
            2.8101970814156427
          ]
        ]
      },
      {
        "name": "S10-I Lhasa Jul material demand seed 3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            3.1457771119366464
          ],
          [
            61,
            3.1457771119366464
          ],
          [
            80,
            3.1457771119366464
          ],
          [
            100,
            3.1457771119366464
          ],
          [
            119,
            2.902297824842083
          ],
          [
            139,
            2.902297824842083
          ],
          [
            159,
            2.8723465927469842
          ],
          [
            179,
            2.850199569573795
          ],
          [
            198,
            2.850199569573795
          ],
          [
            218,
            2.850199569573795
          ],
          [
            238,
            2.850199569573795
          ],
          [
            258,
            2.8499661654932256
          ],
          [
            278,
            2.834182681749017
          ],
          [
            298,
            2.834182681749017
          ],
          [
            318,
            2.834182681749017
          ],
          [
            338,
            2.834182681749017
          ],
          [
            358,
            2.834182681749017
          ],
          [
            378,
            2.8308040203882467
          ],
          [
            397,
            2.8308040203882467
          ],
          [
            417,
            2.828673831947568
          ],
          [
            437,
            2.8225439064199254
          ],
          [
            457,
            2.8225439064199254
          ],
          [
            477,
            2.8171947996837496
          ],
          [
            497,
            2.8139162787841996
          ],
          [
            517,
            2.8139162787841996
          ],
          [
            537,
            2.8123514777801932
          ],
          [
            557,
            2.8123514777801932
          ],
          [
            577,
            2.8123514777801932
          ],
          [
            597,
            2.811359107330563
          ],
          [
            617,
            2.8110130229618937
          ]
        ]
      },
      {
        "name": "S10-I Lhasa Jul material demand seed 2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            3.409564303255324
          ],
          [
            61,
            3.1232841545810186
          ],
          [
            81,
            2.9284955406835227
          ],
          [
            101,
            2.9284955406835227
          ],
          [
            121,
            2.9284955406835227
          ],
          [
            141,
            2.9284955406835227
          ],
          [
            161,
            2.8664069385067656
          ],
          [
            181,
            2.8334306045948123
          ],
          [
            201,
            2.8334306045948123
          ],
          [
            221,
            2.8334306045948123
          ],
          [
            241,
            2.832155231167287
          ],
          [
            261,
            2.832155231167287
          ],
          [
            281,
            2.832155231167287
          ],
          [
            301,
            2.8301280751798057
          ],
          [
            321,
            2.8225751790086715
          ],
          [
            341,
            2.8225751790086715
          ],
          [
            361,
            2.8140284615126125
          ],
          [
            381,
            2.8140284615126125
          ],
          [
            401,
            2.8140284615126125
          ],
          [
            421,
            2.813083218700646
          ],
          [
            441,
            2.813083218700646
          ],
          [
            461,
            2.8114070172606165
          ],
          [
            481,
            2.8114070172606165
          ],
          [
            501,
            2.81139333218027
          ],
          [
            521,
            2.811378073955975
          ],
          [
            541,
            2.811378073955975
          ],
          [
            561,
            2.8111593650095106
          ],
          [
            580,
            2.81112847557509
          ],
          [
            599,
            2.8103549765273326
          ],
          [
            619,
            2.810098850318873
          ]
        ]
      },
      {
        "name": "S10-I Lhasa Jul material demand seed 1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            3.16508068644475
          ],
          [
            61,
            3.16508068644475
          ],
          [
            81,
            2.916888182648968
          ],
          [
            101,
            2.916888182648968
          ],
          [
            120,
            2.916888182648968
          ],
          [
            140,
            2.9064306996749876
          ],
          [
            160,
            2.9064306996749876
          ],
          [
            180,
            2.9064306996749876
          ],
          [
            200,
            2.8995139370649894
          ],
          [
            220,
            2.8905580704631273
          ],
          [
            240,
            2.858017238371102
          ],
          [
            260,
            2.838681827361903
          ],
          [
            280,
            2.838681827361903
          ],
          [
            300,
            2.829073929466268
          ],
          [
            320,
            2.823808161103473
          ],
          [
            340,
            2.8218731556872427
          ],
          [
            360,
            2.8155494671225947
          ],
          [
            380,
            2.815467677253977
          ],
          [
            400,
            2.815467677253977
          ],
          [
            420,
            2.815467677253977
          ],
          [
            440,
            2.815467677253977
          ],
          [
            460,
            2.8119842485464472
          ],
          [
            480,
            2.8118813708365717
          ],
          [
            499,
            2.8108334648779874
          ],
          [
            519,
            2.8108334648779874
          ],
          [
            539,
            2.8104361473324877
          ],
          [
            559,
            2.810342513542326
          ],
          [
            578,
            2.8101958023424314
          ],
          [
            597,
            2.8101958023424314
          ],
          [
            617,
            2.8101958023424314
          ]
        ]
      },
      {
        "name": "S10-I Lhasa Jul material demand seed 42",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            3.476399860869772
          ],
          [
            61,
            3.391572008203582
          ],
          [
            81,
            3.0036016311399805
          ],
          [
            101,
            3.0036016311399805
          ],
          [
            121,
            3.0036016311399805
          ],
          [
            141,
            3.0036016311399805
          ],
          [
            161,
            3.0036016311399805
          ],
          [
            181,
            3.0036016311399805
          ],
          [
            200,
            3.0036016311399805
          ],
          [
            220,
            3.0036016311399805
          ],
          [
            240,
            3.0036016311399805
          ],
          [
            260,
            2.978553131420508
          ],
          [
            280,
            2.978553131420508
          ],
          [
            300,
            2.9154370856229597
          ],
          [
            320,
            2.8597633934291213
          ],
          [
            340,
            2.858188104178963
          ],
          [
            360,
            2.8255393497314367
          ],
          [
            380,
            2.8255393497314367
          ],
          [
            400,
            2.8255393497314367
          ],
          [
            420,
            2.8238872009941556
          ],
          [
            440,
            2.8208313974973787
          ],
          [
            460,
            2.8161741791825956
          ],
          [
            480,
            2.8161741791825956
          ],
          [
            500,
            2.813328151957793
          ],
          [
            520,
            2.8116910994534283
          ],
          [
            540,
            2.8116910994534283
          ],
          [
            560,
            2.8116910994534283
          ],
          [
            580,
            2.8116910994534283
          ],
          [
            600,
            2.8116910994534283
          ],
          [
            620,
            2.8116910994534283
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-H2 Dubai Jul selective, MRT = air",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1001.0325
          ],
          [
            91,
            1001.0105
          ],
          [
            121,
            1000.9834
          ],
          [
            151,
            1000.9539
          ],
          [
            181,
            1000.9539
          ],
          [
            211,
            1000.9539
          ],
          [
            241,
            1000.9297
          ],
          [
            271,
            1000.9297
          ],
          [
            301,
            1000.9297
          ],
          [
            331,
            1000.9297
          ],
          [
            361,
            1000.9145
          ],
          [
            391,
            1000.9094
          ],
          [
            421,
            1000.9094
          ],
          [
            451,
            1000.9094
          ],
          [
            481,
            1000.9076
          ],
          [
            511,
            1000.9076
          ],
          [
            541,
            1000.9076
          ],
          [
            571,
            1000.9048
          ],
          [
            601,
            1000.9048
          ],
          [
            631,
            1000.9048
          ],
          [
            661,
            1000.9048
          ],
          [
            691,
            1000.9048
          ],
          [
            721,
            1000.9046
          ],
          [
            751,
            1000.9046
          ],
          [
            781,
            1000.9032
          ],
          [
            811,
            1000.9032
          ],
          [
            841,
            1000.9032
          ],
          [
            871,
            1000.9032
          ],
          [
            901,
            1000.9032
          ],
          [
            931,
            1000.9032
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-H1 Dubai Jul selective, MRT air+solar",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1001.1078
          ],
          [
            91,
            1001.1078
          ],
          [
            121,
            1001.0816
          ],
          [
            151,
            1001.0816
          ],
          [
            181,
            1001.0816
          ],
          [
            211,
            1001.0665
          ],
          [
            241,
            1001.0665
          ],
          [
            271,
            1001.0665
          ],
          [
            301,
            1001.0665
          ],
          [
            331,
            1001.0665
          ],
          [
            361,
            1001.0665
          ],
          [
            391,
            1001.0665
          ],
          [
            421,
            1001.0665
          ],
          [
            451,
            1001.0621
          ],
          [
            481,
            1001.0621
          ],
          [
            511,
            1001.0621
          ],
          [
            541,
            1001.0621
          ],
          [
            571,
            1001.0615
          ],
          [
            601,
            1001.0599
          ],
          [
            631,
            1001.0577
          ],
          [
            661,
            1001.0577
          ],
          [
            691,
            1001.0577
          ],
          [
            721,
            1001.0561
          ],
          [
            751,
            1001.0553
          ],
          [
            781,
            1001.0553
          ],
          [
            811,
            1001.0553
          ],
          [
            841,
            1001.0553
          ],
          [
            871,
            1001.0548
          ],
          [
            901,
            1001.0547
          ],
          [
            931,
            1001.0546
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-G2 Dubai Jul gray eps, MRT = air",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.006403277494512426
          ],
          [
            31,
            -0.006403277494512426
          ],
          [
            41,
            -0.006403277494512426
          ],
          [
            50,
            -0.00640341976569752
          ],
          [
            60,
            -0.007000141199377919
          ],
          [
            70,
            -0.007000141199377919
          ],
          [
            80,
            -0.007000141199377919
          ],
          [
            90,
            -0.007000220847948639
          ],
          [
            100,
            -0.007000220847948639
          ],
          [
            110,
            -0.007000220847948639
          ],
          [
            120,
            -0.007000220847948639
          ],
          [
            130,
            -0.007000255878689288
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-F2 Guangzhou Aug degree-hours",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1000.0788
          ],
          [
            61,
            1000.0234
          ],
          [
            80,
            1000.0234
          ],
          [
            100,
            1000.003
          ],
          [
            119,
            1000.003
          ],
          [
            139,
            1000.003
          ],
          [
            159,
            1000.003
          ],
          [
            179,
            1000.003
          ],
          [
            199,
            1000.003
          ],
          [
            219,
            1000.003
          ],
          [
            239,
            1000.003
          ],
          [
            259,
            -0.6345921643162162
          ],
          [
            279,
            -0.6345921643162162
          ],
          [
            299,
            -0.6345921643162162
          ],
          [
            318,
            -0.636103547256715
          ],
          [
            338,
            -0.636103547256715
          ],
          [
            358,
            -0.636103547256715
          ],
          [
            378,
            -0.6370462244620663
          ],
          [
            398,
            -0.6370462244620663
          ],
          [
            418,
            -0.6370462244620663
          ],
          [
            438,
            -0.6381841199483019
          ],
          [
            458,
            -0.6381920543707787
          ],
          [
            478,
            -0.6381920543707787
          ],
          [
            498,
            -0.6382000090259227
          ],
          [
            518,
            -0.6382000090259227
          ],
          [
            538,
            -0.6382000090259227
          ],
          [
            558,
            -0.6382000090259227
          ],
          [
            578,
            -0.6382000090259227
          ],
          [
            598,
            -0.6382000090259227
          ],
          [
            618,
            -0.6382740139242866
          ]
        ]
      }
    ],
    [
      {
        "name": "S10-F1 Guangzhou Aug exceedance (rerun Exp-B)",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1008.42042
          ],
          [
            61,
            1008.34417
          ],
          [
            80,
            1008.34417
          ],
          [
            100,
            1008.31852
          ],
          [
            119,
            1008.31852
          ],
          [
            139,
            1008.31852
          ],
          [
            159,
            1008.31852
          ],
          [
            179,
            1008.31852
          ],
          [
            199,
            1008.31852
          ],
          [
            219,
            1008.31852
          ],
          [
            239,
            1008.31852
          ],
          [
            259,
            1008.31464
          ],
          [
            279,
            1008.31464
          ],
          [
            299,
            1008.31464
          ],
          [
            318,
            1008.31456
          ],
          [
            338,
            1008.31456
          ],
          [
            358,
            1008.31456
          ],
          [
            378,
            1008.31449
          ],
          [
            398,
            1008.31447
          ],
          [
            418,
            1008.31443
          ],
          [
            438,
            1008.3144
          ],
          [
            458,
            1008.3144
          ],
          [
            478,
            1008.3144
          ],
          [
            498,
            1008.3144
          ],
          [
            518,
            1008.31439
          ],
          [
            538,
            1008.31437
          ]
        ]
      },
      {
        "name": "Exp-E Guangzhou mult=20",
        "multiplier": 20,
        "seed": 42,
        "curve": [
          [
            81,
            856.0663339999966
          ],
          [
            121,
            856.0663339999966
          ],
          [
            161,
            851.7379060000022
          ],
          [
            201,
            851.7379060000022
          ],
          [
            241,
            835.100569000001
          ],
          [
            281,
            834.3505189999992
          ],
          [
            321,
            834.3505189999992
          ],
          [
            361,
            832.4575259999999
          ],
          [
            401,
            832.4575259999999
          ],
          [
            441,
            832.4575259999999
          ],
          [
            481,
            832.4575259999999
          ],
          [
            521,
            832.3944630000001
          ],
          [
            561,
            832.3944630000001
          ],
          [
            601,
            832.3944630000001
          ],
          [
            641,
            832.3854540000001
          ],
          [
            681,
            832.37144
          ],
          [
            721,
            832.37144
          ],
          [
            761,
            832.37144
          ],
          [
            801,
            832.37144
          ],
          [
            841,
            832.37144
          ],
          [
            881,
            832.37144
          ],
          [
            921,
            832.37144
          ]
        ]
      },
      {
        "name": "Exp-E Guangzhou mult=10",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            913.8961620000011
          ],
          [
            61,
            856.4090770000024
          ],
          [
            80,
            856.4090770000024
          ],
          [
            100,
            835.4835520000001
          ],
          [
            119,
            835.4835520000001
          ],
          [
            139,
            835.4835520000001
          ],
          [
            159,
            835.4835520000001
          ],
          [
            179,
            835.4835520000001
          ],
          [
            199,
            835.4835520000001
          ],
          [
            219,
            835.4835520000001
          ],
          [
            239,
            835.4835520000001
          ],
          [
            259,
            832.395464
          ],
          [
            279,
            832.395464
          ],
          [
            299,
            832.395464
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.387456
          ],
          [
            378,
            832.380449
          ],
          [
            398,
            832.378447
          ]
        ]
      },
      {
        "name": "Exp-E Guangzhou mult=5",
        "multiplier": 5,
        "seed": 42,
        "curve": [
          [
            21,
            889.8420090000011
          ],
          [
            31,
            877.0468140000022
          ],
          [
            40,
            877.0468140000022
          ],
          [
            50,
            877.0468140000022
          ],
          [
            60,
            877.0468140000022
          ],
          [
            70,
            877.0468140000022
          ],
          [
            80,
            877.0468140000022
          ],
          [
            90,
            834.9655339999978
          ],
          [
            100,
            834.9655339999978
          ],
          [
            110,
            833.3325010000016
          ],
          [
            120,
            833.3325010000016
          ],
          [
            130,
            833.3325010000016
          ],
          [
            140,
            833.3325010000016
          ],
          [
            150,
            833.3325010000016
          ],
          [
            159,
            833.3325010000016
          ],
          [
            169,
            833.3325010000016
          ],
          [
            179,
            833.3325010000016
          ],
          [
            189,
            832.419488
          ],
          [
            199,
            832.4144829999999
          ],
          [
            209,
            832.4144829999999
          ],
          [
            219,
            832.4144829999999
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            40,
            896.7895560000005
          ],
          [
            60,
            847.1709389999987
          ],
          [
            80,
            846.0388070000012
          ],
          [
            100,
            845.3557240000024
          ],
          [
            120,
            832.465534
          ],
          [
            140,
            832.465534
          ],
          [
            160,
            832.465534
          ],
          [
            180,
            832.413482
          ],
          [
            200,
            832.413482
          ],
          [
            220,
            832.3854540000001
          ],
          [
            240,
            832.3854540000001
          ],
          [
            260,
            832.3854540000001
          ],
          [
            280,
            832.376445
          ],
          [
            300,
            832.37144
          ],
          [
            320,
            832.37144
          ],
          [
            340,
            832.37144
          ],
          [
            360,
            832.37144
          ],
          [
            380,
            832.37144
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            880.2294969999975
          ],
          [
            61,
            880.2294969999975
          ],
          [
            81,
            880.2294969999975
          ],
          [
            101,
            837.4636319999993
          ],
          [
            121,
            837.4376059999993
          ],
          [
            141,
            837.4376059999993
          ],
          [
            161,
            837.4376059999993
          ],
          [
            181,
            834.4175859999992
          ],
          [
            201,
            833.0965649999986
          ],
          [
            221,
            832.5725410000033
          ],
          [
            240,
            832.387456
          ],
          [
            259,
            832.387456
          ],
          [
            279,
            832.387456
          ],
          [
            298,
            832.387456
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.3854540000001
          ],
          [
            378,
            832.3814500000001
          ],
          [
            398,
            832.373442
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            847.444713000001
          ],
          [
            61,
            847.444713000001
          ],
          [
            81,
            847.444713000001
          ],
          [
            101,
            836.2016699999988
          ],
          [
            121,
            836.2016699999988
          ],
          [
            141,
            836.2016699999988
          ],
          [
            161,
            836.2016699999988
          ],
          [
            181,
            834.713582000002
          ],
          [
            201,
            834.713582000002
          ],
          [
            221,
            834.713582000002
          ],
          [
            241,
            832.4254940000001
          ],
          [
            261,
            832.4254940000001
          ],
          [
            281,
            832.413482
          ],
          [
            301,
            832.413482
          ],
          [
            321,
            832.404473
          ],
          [
            341,
            832.397466
          ],
          [
            361,
            832.3894580000001
          ],
          [
            380,
            832.3754440000001
          ],
          [
            399,
            832.3754440000001
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            885.0625300000006
          ],
          [
            61,
            866.7189869999995
          ],
          [
            81,
            855.6209890000005
          ],
          [
            101,
            855.6209890000005
          ],
          [
            121,
            855.6209890000005
          ],
          [
            141,
            855.6209890000005
          ],
          [
            161,
            855.6209890000005
          ],
          [
            181,
            843.3087769999967
          ],
          [
            201,
            839.2487169999989
          ],
          [
            221,
            839.0046729999993
          ],
          [
            241,
            832.387456
          ],
          [
            261,
            832.387456
          ],
          [
            281,
            832.387456
          ],
          [
            301,
            832.387456
          ],
          [
            321,
            832.387456
          ],
          [
            341,
            832.387456
          ],
          [
            361,
            832.387456
          ],
          [
            381,
            832.3854540000001
          ],
          [
            401,
            832.374443
          ]
        ]
      },
      {
        "name": "Exp-D Guangzhou seed=1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            885.1262929999987
          ],
          [
            61,
            855.9562239999967
          ],
          [
            81,
            851.8961639999987
          ],
          [
            101,
            845.8408090000015
          ],
          [
            121,
            843.4737420000032
          ],
          [
            141,
            837.6216900000026
          ],
          [
            161,
            837.6216900000026
          ],
          [
            181,
            832.3944630000001
          ],
          [
            201,
            832.3944630000001
          ],
          [
            221,
            832.3944630000001
          ],
          [
            241,
            832.3944630000001
          ],
          [
            261,
            832.3944630000001
          ],
          [
            281,
            832.3944630000001
          ],
          [
            301,
            832.387456
          ],
          [
            321,
            832.3814500000001
          ],
          [
            341,
            832.3814500000001
          ]
        ]
      },
      {
        "name": "Exp-B Guangzhou skin_exceedance \u2264 0.1 + peak_core \u2264 38",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            913.8961620000011
          ],
          [
            61,
            856.4090770000024
          ],
          [
            80,
            856.4090770000024
          ],
          [
            100,
            835.4835520000001
          ],
          [
            119,
            835.4835520000001
          ],
          [
            139,
            835.4835520000001
          ],
          [
            159,
            835.4835520000001
          ],
          [
            179,
            835.4835520000001
          ],
          [
            199,
            835.4835520000001
          ],
          [
            219,
            835.4835520000001
          ],
          [
            239,
            835.4835520000001
          ],
          [
            259,
            832.395464
          ],
          [
            279,
            832.395464
          ],
          [
            299,
            832.395464
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.387456
          ],
          [
            378,
            832.380449
          ],
          [
            398,
            832.378447
          ]
        ]
      },
      {
        "name": "Guangzhou August requirement search",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            913.8961620000011
          ],
          [
            61,
            856.4090770000024
          ],
          [
            80,
            856.4090770000024
          ],
          [
            100,
            835.4835520000001
          ],
          [
            119,
            835.4835520000001
          ],
          [
            139,
            835.4835520000001
          ],
          [
            159,
            835.4835520000001
          ],
          [
            179,
            835.4835520000001
          ],
          [
            199,
            835.4835520000001
          ],
          [
            219,
            835.4835520000001
          ],
          [
            239,
            835.4835520000001
          ],
          [
            259,
            832.395464
          ],
          [
            279,
            832.395464
          ],
          [
            299,
            832.395464
          ],
          [
            318,
            832.387456
          ],
          [
            338,
            832.387456
          ],
          [
            358,
            832.387456
          ],
          [
            378,
            832.380449
          ],
          [
            398,
            832.378447
          ]
        ]
      }
    ],
    [
      {
        "name": "J-tol-1e-4-b",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            1004.099012
          ],
          [
            31,
            1004.099012
          ],
          [
            41,
            1004.099012
          ],
          [
            50,
            1004.099012
          ],
          [
            60,
            1004.099006
          ],
          [
            70,
            1004.098788
          ],
          [
            80,
            1004.098602
          ],
          [
            90,
            1004.098386
          ],
          [
            100,
            1004.098274
          ],
          [
            109,
            1004.098274
          ],
          [
            119,
            1004.098268
          ]
        ]
      }
    ],
    [
      {
        "name": "J-tol-1e-5",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            1004.099012
          ],
          [
            31,
            1004.099012
          ],
          [
            41,
            1004.099012
          ],
          [
            50,
            1004.099012
          ],
          [
            60,
            1004.099006
          ],
          [
            70,
            1004.098788
          ],
          [
            80,
            1004.098602
          ],
          [
            90,
            1004.098386
          ],
          [
            100,
            1004.098274
          ],
          [
            109,
            1004.098274
          ],
          [
            119,
            1004.098268
          ],
          [
            129,
            1004.098268
          ],
          [
            138,
            1004.098268
          ],
          [
            148,
            1004.098268
          ]
        ]
      }
    ],
    [
      {
        "name": "J-tol-1e-4",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            0.12419886329825881
          ],
          [
            31,
            0.12419886329825881
          ],
          [
            41,
            0.02650373477167746
          ],
          [
            48,
            0.003126385869926268
          ],
          [
            55,
            0.003126385869926268
          ],
          [
            62,
            0.0019088905598226096
          ],
          [
            69,
            1.4294289389337618e-05
          ],
          [
            79,
            1.4294289389337618e-05
          ],
          [
            87,
            1.4294289389337618e-05
          ],
          [
            95,
            1.4294289389337618e-05
          ],
          [
            100,
            1.4294289389337618e-05
          ],
          [
            106,
            1.4294289389337618e-05
          ],
          [
            112,
            1.3417167359001636e-05
          ]
        ]
      }
    ],
    [
      {
        "name": "I-Lhasa-min-demand-seed-6",
        "multiplier": 10,
        "seed": 6,
        "curve": [
          [
            41,
            2.725480144698141
          ],
          [
            61,
            1.598835370531701
          ],
          [
            81,
            1.5478510981423146
          ],
          [
            101,
            1.5478510981423146
          ],
          [
            121,
            1.5478510981423146
          ],
          [
            140,
            1.5369202950974914
          ],
          [
            160,
            1.465948708721182
          ],
          [
            180,
            1.3675561438005515
          ],
          [
            200,
            1.3634688732763527
          ],
          [
            220,
            1.3634688732763527
          ],
          [
            240,
            1.3634688732763527
          ],
          [
            260,
            1.3634688732763527
          ],
          [
            280,
            1.3634688732763527
          ],
          [
            300,
            1.339794197141067
          ],
          [
            320,
            1.339794197141067
          ],
          [
            340,
            1.3306093445884033
          ],
          [
            360,
            1.3306093445884033
          ],
          [
            380,
            1.3306093445884033
          ],
          [
            400,
            1.3306093445884033
          ],
          [
            420,
            1.3306093445884033
          ],
          [
            440,
            1.3297571142457987
          ],
          [
            460,
            1.3291632894734318
          ],
          [
            480,
            1.3291632894734318
          ],
          [
            500,
            1.3287215096567502
          ],
          [
            520,
            1.3287215096567502
          ],
          [
            540,
            1.3287215096567502
          ],
          [
            560,
            1.3287215096567502
          ],
          [
            580,
            1.3284476752662768
          ],
          [
            600,
            1.3281794657026815
          ],
          [
            620,
            1.3281794657026815
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            41,
            1.5292830036810803
          ],
          [
            61,
            1.5292830036810803
          ],
          [
            81,
            1.5292830036810803
          ],
          [
            101,
            1.5292830036810803
          ],
          [
            121,
            1.4607648156879218
          ],
          [
            141,
            1.4607648156879218
          ],
          [
            161,
            1.4607648156879218
          ],
          [
            181,
            1.4171332085650026
          ],
          [
            201,
            1.4171332085650026
          ],
          [
            221,
            1.3728744617458266
          ],
          [
            240,
            1.3728744617458266
          ],
          [
            260,
            1.361810141718447
          ],
          [
            279,
            1.3536817243271273
          ],
          [
            299,
            1.3468589721727313
          ],
          [
            319,
            1.3386054717959472
          ],
          [
            339,
            1.3386054717959472
          ],
          [
            358,
            1.3343128841499385
          ],
          [
            378,
            1.3307640871083941
          ],
          [
            397,
            1.3307640871083941
          ],
          [
            416,
            1.3307640871083941
          ],
          [
            436,
            1.3307640871083941
          ],
          [
            456,
            1.3307640871083941
          ],
          [
            476,
            1.3303804838488786
          ],
          [
            496,
            1.3299043303075035
          ],
          [
            516,
            1.3299043303075035
          ],
          [
            536,
            1.3295923702657089
          ],
          [
            556,
            1.328056453426605
          ],
          [
            576,
            1.328056453426605
          ],
          [
            596,
            1.3278584691055884
          ],
          [
            616,
            1.3278584691055884
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            1.729880422247806
          ],
          [
            61,
            1.6799872040850212
          ],
          [
            81,
            1.6799872040850212
          ],
          [
            101,
            1.6547900846508197
          ],
          [
            121,
            1.6437144237757906
          ],
          [
            141,
            1.623616521621123
          ],
          [
            161,
            1.623616521621123
          ],
          [
            181,
            1.5641344168798426
          ],
          [
            201,
            1.3559318642132812
          ],
          [
            221,
            1.3559318642132812
          ],
          [
            241,
            1.3559318642132812
          ],
          [
            261,
            1.3419121720792855
          ],
          [
            281,
            1.3419121720792855
          ],
          [
            301,
            1.3320194322777945
          ],
          [
            321,
            1.3320194322777945
          ],
          [
            341,
            1.3320194322777945
          ],
          [
            361,
            1.3320194322777945
          ],
          [
            381,
            1.3320194322777945
          ],
          [
            401,
            1.3300724140689446
          ],
          [
            421,
            1.3290957659648432
          ],
          [
            441,
            1.3289414245448143
          ],
          [
            461,
            1.3289414245448143
          ],
          [
            481,
            1.3282399626102788
          ],
          [
            501,
            1.3280759133480309
          ],
          [
            520,
            1.3280759133480309
          ],
          [
            540,
            1.3280143179772
          ],
          [
            560,
            1.3280143179772
          ],
          [
            578,
            1.3280143179772
          ],
          [
            598,
            1.327990757817316
          ],
          [
            618,
            1.3279587323065796
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            1.8527381509754774
          ],
          [
            60,
            1.8527381509754774
          ],
          [
            80,
            1.4154372964864161
          ],
          [
            99,
            1.4154372964864161
          ],
          [
            118,
            1.3691064459319628
          ],
          [
            138,
            1.3691064459319628
          ],
          [
            158,
            1.3691064459319628
          ],
          [
            177,
            1.3691064459319628
          ],
          [
            197,
            1.3691064459319628
          ],
          [
            217,
            1.345921601140767
          ],
          [
            237,
            1.345921601140767
          ],
          [
            256,
            1.3330455565885628
          ],
          [
            276,
            1.3293164099520034
          ],
          [
            296,
            1.3293164099520034
          ],
          [
            316,
            1.3293164099520034
          ],
          [
            336,
            1.3293164099520034
          ],
          [
            356,
            1.3293164099520034
          ],
          [
            376,
            1.3293164099520034
          ],
          [
            396,
            1.3281384448367912
          ],
          [
            416,
            1.3281384448367912
          ],
          [
            436,
            1.3281384448367912
          ],
          [
            456,
            1.3281384448367912
          ],
          [
            476,
            1.3281384448367912
          ],
          [
            496,
            1.327807766946713
          ],
          [
            516,
            1.327807766946713
          ],
          [
            536,
            1.327807766946713
          ],
          [
            555,
            1.327787456200275
          ],
          [
            574,
            1.327787456200275
          ],
          [
            594,
            1.327787456200275
          ],
          [
            613,
            1.327787456200275
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            1.5664646926005046
          ],
          [
            61,
            1.5664646926005046
          ],
          [
            81,
            1.5664646926005046
          ],
          [
            101,
            1.5664646926005046
          ],
          [
            121,
            1.5664646926005046
          ],
          [
            141,
            1.4719367335876792
          ],
          [
            161,
            1.3822842548434382
          ],
          [
            181,
            1.3822842548434382
          ],
          [
            201,
            1.3822842548434382
          ],
          [
            220,
            1.3822842548434382
          ],
          [
            240,
            1.3822842548434382
          ],
          [
            260,
            1.3781904250433226
          ],
          [
            280,
            1.3680592186835276
          ],
          [
            300,
            1.351534187048356
          ],
          [
            320,
            1.3350660871380085
          ],
          [
            340,
            1.3350660871380085
          ],
          [
            360,
            1.3348799081452878
          ],
          [
            379,
            1.3348799081452878
          ],
          [
            399,
            1.330306471618344
          ],
          [
            419,
            1.330306471618344
          ],
          [
            439,
            1.3283548384395156
          ],
          [
            459,
            1.3283548384395156
          ],
          [
            479,
            1.327928722651613
          ],
          [
            498,
            1.327928722651613
          ],
          [
            518,
            1.327928722651613
          ],
          [
            538,
            1.327928722651613
          ],
          [
            558,
            1.327928722651613
          ],
          [
            577,
            1.327928722651613
          ],
          [
            597,
            1.3278826544129452
          ],
          [
            617,
            1.3278582904823035
          ]
        ]
      },
      {
        "name": "I-Lhasa-min-demand-seed-1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            1.8118347063681985
          ],
          [
            61,
            1.7758508943555684
          ],
          [
            81,
            1.5007268420767232
          ],
          [
            100,
            1.5007268420767232
          ],
          [
            120,
            1.4122775078159184
          ],
          [
            140,
            1.4122775078159184
          ],
          [
            160,
            1.4122775078159184
          ],
          [
            180,
            1.3817195153238748
          ],
          [
            200,
            1.3817195153238748
          ],
          [
            220,
            1.3817195153238748
          ],
          [
            240,
            1.3577050714747463
          ],
          [
            260,
            1.3577050714747463
          ],
          [
            280,
            1.3577050714747463
          ],
          [
            300,
            1.3577050714747463
          ],
          [
            319,
            1.3577050714747463
          ],
          [
            339,
            1.3577050714747463
          ],
          [
            359,
            1.3577050714747463
          ],
          [
            378,
            1.3485231072777852
          ],
          [
            397,
            1.3397171477488845
          ],
          [
            416,
            1.3397171477488845
          ],
          [
            436,
            1.3373984308259703
          ],
          [
            456,
            1.3324943879126787
          ],
          [
            476,
            1.3324943879126787
          ],
          [
            496,
            1.3317163027859131
          ],
          [
            516,
            1.3294027261203512
          ],
          [
            536,
            1.3294027261203512
          ],
          [
            556,
            1.3294027261203512
          ],
          [
            576,
            1.3284983396148815
          ],
          [
            595,
            1.3284983396148815
          ],
          [
            615,
            1.3279349382132637
          ]
        ]
      }
    ],
    [
      {
        "name": "H2 - Jul",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1007.756422
          ],
          [
            91,
            1007.562784
          ],
          [
            120,
            1007.51585
          ],
          [
            150,
            1007.51585
          ],
          [
            180,
            1007.432442
          ],
          [
            210,
            1007.307522
          ],
          [
            240,
            1007.307522
          ],
          [
            270,
            1007.307522
          ],
          [
            300,
            1007.295212
          ],
          [
            330,
            1007.286162
          ],
          [
            360,
            1007.260034
          ],
          [
            390,
            1007.258342
          ],
          [
            420,
            1007.247392
          ],
          [
            450,
            1007.218202
          ],
          [
            480,
            1007.212878
          ],
          [
            510,
            1007.212878
          ],
          [
            539,
            1007.2096
          ],
          [
            569,
            1007.2096
          ],
          [
            599,
            1007.201024
          ],
          [
            629,
            1007.201024
          ],
          [
            659,
            1007.201024
          ],
          [
            689,
            1007.198248
          ],
          [
            719,
            1007.198248
          ],
          [
            749,
            1007.197504
          ],
          [
            779,
            1007.197504
          ],
          [
            809,
            1007.197504
          ],
          [
            839,
            1007.197504
          ],
          [
            869,
            1007.197504
          ],
          [
            899,
            1007.197504
          ],
          [
            929,
            1007.197504
          ]
        ]
      }
    ],
    [
      {
        "name": "H1 -  Aug",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            61,
            1007.962926
          ],
          [
            91,
            1007.962926
          ],
          [
            121,
            1007.86505
          ],
          [
            151,
            1007.86505
          ],
          [
            181,
            1007.86505
          ],
          [
            211,
            1007.805542
          ],
          [
            241,
            1007.805542
          ],
          [
            271,
            1007.805542
          ],
          [
            301,
            1007.805542
          ],
          [
            331,
            1007.805542
          ],
          [
            361,
            1007.805542
          ],
          [
            391,
            1007.805542
          ],
          [
            421,
            1007.805542
          ],
          [
            451,
            1007.805542
          ],
          [
            481,
            1007.80406
          ],
          [
            511,
            1007.795122
          ],
          [
            541,
            1007.793032
          ],
          [
            571,
            1007.781754
          ],
          [
            601,
            1007.777556
          ],
          [
            631,
            1007.777556
          ],
          [
            661,
            1007.775496
          ],
          [
            691,
            1007.77518
          ],
          [
            721,
            1007.76721
          ],
          [
            751,
            1007.766408
          ],
          [
            781,
            1007.766408
          ],
          [
            811,
            1007.766398
          ],
          [
            841,
            1007.762224
          ],
          [
            871,
            1007.762224
          ],
          [
            901,
            1007.762206
          ],
          [
            931,
            1007.762206
          ]
        ]
      }
    ],
    [
      {
        "name": "G2 - Equal to air (shaded)",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.028599277494516084
          ],
          [
            31,
            -0.028599277494516084
          ],
          [
            41,
            -0.028599277494516084
          ],
          [
            50,
            -0.028599277494516084
          ],
          [
            60,
            -0.02864318981492294
          ],
          [
            70,
            -0.029294336729074406
          ],
          [
            80,
            -0.029917516249253807
          ],
          [
            90,
            -0.030502763497541354
          ],
          [
            100,
            -0.030984115447982748
          ],
          [
            110,
            -0.03098411712512213
          ],
          [
            120,
            -0.030994095917564895
          ],
          [
            130,
            -0.031022045106164593
          ],
          [
            139,
            -0.03102205148363758
          ]
        ]
      }
    ],
    [
      {
        "name": "G1 - Air + linear solar gain",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            21,
            -0.23980558011366981
          ],
          [
            31,
            -0.23980558011366981
          ],
          [
            41,
            -0.24271134962652227
          ],
          [
            48,
            -0.24336568736141298
          ],
          [
            55,
            -0.24336568736141298
          ],
          [
            62,
            -0.24340580911094425
          ],
          [
            69,
            -0.24346999857057136
          ]
        ]
      }
    ],
    [
      {
        "name": "F2-degree-hours-gradient",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1003.568282
          ],
          [
            61,
            1003.36176
          ],
          [
            80,
            1003.36176
          ],
          [
            100,
            1003.276918
          ],
          [
            119,
            1003.276918
          ],
          [
            139,
            1003.276918
          ],
          [
            159,
            1003.276918
          ],
          [
            179,
            1003.276918
          ],
          [
            199,
            1003.276918
          ],
          [
            219,
            1003.276918
          ],
          [
            239,
            1003.275298
          ],
          [
            259,
            1003.26127
          ],
          [
            279,
            1003.26127
          ],
          [
            299,
            1003.26127
          ],
          [
            319,
            1003.26127
          ]
        ]
      }
    ],
    [
      {
        "name": "F1-infeasible-out-of-reach",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            1009.437382
          ],
          [
            61,
            1009.17116
          ],
          [
            80,
            1009.17116
          ],
          [
            100,
            1009.062618
          ],
          [
            119,
            1009.062618
          ],
          [
            139,
            1009.062618
          ],
          [
            159,
            1009.062618
          ],
          [
            179,
            1009.062618
          ],
          [
            199,
            1009.062618
          ],
          [
            219,
            1009.062618
          ],
          [
            239,
            1009.060598
          ],
          [
            259,
            1009.04257
          ],
          [
            279,
            1009.04257
          ],
          [
            299,
            1009.04257
          ],
          [
            319,
            1009.04257
          ],
          [
            339,
            1009.041766
          ],
          [
            359,
            1009.033464
          ],
          [
            379,
            1009.033464
          ],
          [
            399,
            1009.031698
          ],
          [
            419,
            1009.031698
          ],
          [
            439,
            1009.031698
          ],
          [
            458,
            1009.031698
          ],
          [
            478,
            1009.031698
          ],
          [
            497,
            1009.031698
          ],
          [
            516,
            1009.031698
          ],
          [
            536,
            1009.031698
          ],
          [
            556,
            1009.031698
          ],
          [
            576,
            1009.031698
          ],
          [
            596,
            1009.031698
          ],
          [
            616,
            1009.031564
          ]
        ]
      }
    ],
    [
      {
        "name": "L-W \u62c9\u85a9\u6b0a\u91cd 2:1 / 1:2",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ],
          [
            121,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 5",
        "multiplier": 10,
        "seed": 5,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ]
        ]
      },
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 4",
        "multiplier": 10,
        "seed": 4,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ]
        ]
      },
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 3",
        "multiplier": 10,
        "seed": 3,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ]
        ]
      },
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 2",
        "multiplier": 10,
        "seed": 2,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ]
        ]
      },
      {
        "name": "Exp-C Lhasa July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            40,
            0.0
          ],
          [
            59,
            0.0
          ],
          [
            79,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09seed 1",
        "multiplier": 10,
        "seed": 1,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            100,
            0.0
          ],
          [
            120,
            0.0
          ],
          [
            140,
            0.0
          ],
          [
            160,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "L \u62c9\u85a9\uff1a\u6700\u4f4e\u9700\u6c42\uff08parameter_demand\uff0c\u6b0a\u91cd 1:1\uff09",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            0.0
          ],
          [
            61,
            0.0
          ],
          [
            81,
            0.0
          ],
          [
            101,
            0.0
          ],
          [
            121,
            0.0
          ]
        ]
      }
    ],
    [
      {
        "name": "Exp-C Dubai July skin_exceedance \u2264 0.1 + peak_core \u2264 38",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            2208.255085000003
          ],
          [
            61,
            2208.255085000003
          ],
          [
            81,
            2178.0948249999983
          ],
          [
            101,
            2161.7336640000003
          ],
          [
            121,
            2161.7336640000003
          ],
          [
            141,
            2161.7336640000003
          ],
          [
            161,
            2158.2036339999977
          ],
          [
            181,
            2157.297628000003
          ],
          [
            201,
            2154.674605000002
          ],
          [
            221,
            2154.572602999999
          ],
          [
            241,
            2154.572602999999
          ],
          [
            261,
            2154.572602999999
          ],
          [
            281,
            2152.5525829999965
          ],
          [
            300,
            2152.5525829999965
          ],
          [
            320,
            2152.2495800000006
          ],
          [
            340,
            2152.2495800000006
          ],
          [
            360,
            2152.2495800000006
          ],
          [
            380,
            2151.9475779999984
          ],
          [
            400,
            2151.8465770000016
          ],
          [
            420,
            2151.3405709999993
          ],
          [
            440,
            2151.3405709999993
          ],
          [
            460,
            2151.3405709999993
          ],
          [
            480,
            2151.140571
          ],
          [
            500,
            2151.0385690000035
          ]
        ]
      }
    ],
    [
      {
        "name": "Exp-A Guangzhou peak_skin \u2264 33",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            3083.594161999997
          ],
          [
            61,
            3044.3620770000007
          ],
          [
            80,
            3044.3620770000007
          ],
          [
            100,
            3027.921551999998
          ],
          [
            119,
            3027.921551999998
          ],
          [
            139,
            3027.921551999998
          ],
          [
            159,
            3027.921551999998
          ],
          [
            179,
            3027.921551999998
          ],
          [
            199,
            3027.921551999998
          ],
          [
            219,
            3027.921551999998
          ],
          [
            239,
            3027.5515950000013
          ],
          [
            259,
            3024.7315060000014
          ],
          [
            279,
            3024.7315060000014
          ],
          [
            299,
            3024.7315060000014
          ],
          [
            319,
            3024.7315060000014
          ],
          [
            339,
            3024.5815050000033
          ],
          [
            359,
            3023.0214559999986
          ],
          [
            379,
            3023.0214559999986
          ]
        ]
      }
    ],
    [
      {
        "name": "Guangzhou August requirement search",
        "multiplier": 10,
        "seed": 42,
        "curve": [
          [
            41,
            734.067234
          ],
          [
            61,
            728.749922
          ],
          [
            81,
            720.40959
          ],
          [
            101,
            706.588783
          ],
          [
            121,
            706.588783
          ],
          [
            141,
            706.588783
          ],
          [
            161,
            706.588783
          ],
          [
            181,
            706.588783
          ],
          [
            200,
            706.588783
          ],
          [
            220,
            704.742939
          ],
          [
            240,
            704.742939
          ],
          [
            260,
            704.4246210000001
          ],
          [
            280,
            704.4246210000001
          ],
          [
            300,
            704.312509
          ],
          [
            320,
            704.214411
          ],
          [
            340,
            704.151348
          ],
          [
            360,
            703.9141109999999
          ]
        ]
      }
    ]
  ]
}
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

### File: `backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.json`
```json
{
  "model_id": "96363618-e6df-416d-a67e-70d18c471124",
  "dataset_id": "e01149e0-c2ca-4b69-b226-d027e1ef6b3b",
  "passed": true,
  "in_domain_share": 0.8958333333333334,
  "out_of_domain_share": {
    "air_temperature_max_c": 0.020833333333333332,
    "air_temperature_mean_c": 0.041666666666666664,
    "anchor_core_exceedance_fraction": 0.020833333333333332,
    "anchor_mean_skin_cooling_c": 0.041666666666666664,
    "anchor_mean_skin_temperature_c": 0.041666666666666664,
    "anchor_peak_core_temperature_c": 0.041666666666666664,
    "anchor_skin_exceedance_fraction": 0.020833333333333332,
    "dni_mean_w_m2": 0.020833333333333332,
    "sky_temperature_mean_c": 0.08333333333333333,
    "surround_temperature_max_c": 0.020833333333333332,
    "surround_temperature_mean_c": 0.020833333333333332,
    "wind_speed_mean_m_s": 0.020833333333333332
  }
}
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

### File: `backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.json`
```json
{
  "model_id": "b8507ebe-f05b-4ede-8c19-2c063780947c",
  "dataset_id": "e01149e0-c2ca-4b69-b226-d027e1ef6b3b",
  "passed": true,
  "in_domain_share": 0.8958333333333334,
  "out_of_domain_share": {
    "air_temperature_max_c": 0.020833333333333332,
    "air_temperature_mean_c": 0.041666666666666664,
    "anchor_core_exceedance_fraction": 0.020833333333333332,
    "anchor_mean_skin_cooling_c": 0.041666666666666664,
    "anchor_mean_skin_temperature_c": 0.041666666666666664,
    "anchor_peak_core_temperature_c": 0.041666666666666664,
    "anchor_skin_exceedance_fraction": 0.020833333333333332,
    "dni_mean_w_m2": 0.020833333333333332,
    "sky_temperature_mean_c": 0.08333333333333333,
    "surround_temperature_max_c": 0.020833333333333332,
    "surround_temperature_mean_c": 0.020833333333333332,
    "wind_speed_mean_m_s": 0.020833333333333332
  }
}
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

### File: `backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/result.json`
```json
{
  "id": "94d51adb-00bb-4c40-b202-85c1163cb684",
  "name": "S17-U2 Dubai Jul selective",
  "status": "completed",
  "stage": "completed",
  "progress": 100,
  "variant_count": 5,
  "error_message": null,
  "created_at": "2026-11-30T05:23:52.649203Z",
  "updated_at": "2026-11-30T05:44:04.647477Z",
  "started_at": "2026-11-30T05:23:52.645702Z",
  "completed_at": "2026-11-30T05:44:04.647477Z",
  "cancel_requested_at": null,
  "request": {
    "name": "S17-U2 Dubai Jul selective",
    "base": {
      "name": "S17-U2 Dubai Jul selective",
      "city_id": "dubai",
      "year": 2023,
      "months": [
        7
      ],
      "sample_days_per_month": 3,
      "local_start_hour": 12,
      "duration_minutes": 120,
      "output_interval_minutes": 5,
      "skin_threshold_c": 35.0,
      "core_threshold_c": 38.0,
      "person": {
        "met": 2.6,
        "body_surface_area_m2": 1.8,
        "body_mass_kg": 70.0,
        "initial_core_temperature_c": 36.8,
        "initial_skin_temperature_c": 33.7,
        "position": "standing",
        "walking_speed_m_s": 0.0
      },
      "control_material": {
        "name": "Conventional clothing",
        "clothing_insulation_clo": 0.5,
        "evaporative_resistance_m2pa_w": null,
        "clothing_area_factor": null,
        "solar_reflectance": 0.3,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.9,
        "infrared_emissivity_window": null,
        "infrared_emissivity_ground_facing": null,
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "absorbed_solar_to_body_fraction": 0.35,
        "material_version_id": null,
        "source_type": null,
        "source_reference": null,
        "parameter_sources": null
      },
      "base_material": {
        "name": "RC candidate",
        "clothing_insulation_clo": 0.4,
        "evaporative_resistance_m2pa_w": null,
        "clothing_area_factor": null,
        "solar_reflectance": 0.9,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.95,
        "infrared_emissivity_window": null,
        "infrared_emissivity_ground_facing": null,
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "absorbed_solar_to_body_fraction": 0.35,
        "material_version_id": null,
        "source_type": null,
        "source_reference": null,
        "parameter_sources": null
      },
      "environment_assumptions": {
        "mean_radiant_temperature_method": "ground_energy_balance",
        "solar_mrt_gain_k_per_w_m2": 0.012,
        "solar_mrt_gain_cap_k": 15.0,
        "sky_temperature_method": "brutsaert_cloud",
        "sky_offset_base_k": 5.0,
        "sky_offset_humidity_range_k": 10.0,
        "fixed_sky_offset_k": 15.0,
        "sky_view_factor": 0.5,
        "wind_speed_scaling_factor": 1.0,
        "ground_albedo": 0.2,
        "radiation_time_convention": "instantaneous_linear",
        "ground_emissivity": 0.95,
        "ground_soil_conductance_w_m2k": 15.0,
        "zone_view_separation": 0.5
      },
      "variables": [
        {
          "name": "solar_reflectance",
          "lower": 0.3,
          "upper": 0.98,
          "demand_direction": null,
          "demand_weight": 1.0
        },
        {
          "name": "infrared_emissivity_window",
          "lower": 0.5,
          "upper": 0.99,
          "demand_direction": null,
          "demand_weight": 1.0
        },
        {
          "name": "infrared_emissivity_outside_window",
          "lower": 0.05,
          "upper": 0.99,
          "demand_direction": null,
          "demand_weight": 1.0
        }
      ],
      "objective": {
        "metric": "skin_excess_degree_hours",
        "sense": "minimize"
      },
      "constraints": [
        {
          "metric": "peak_core_temperature_c",
          "operator": "<=",
          "threshold": 38.0,
          "scale": null
        }
      ],
      "algorithm": "differential_evolution",
      "population_multiplier": 10,
      "max_generations": 30,
      "seed": 42,
      "secondary_demand_weight": 0.001,
      "convergence_tolerance": 0.0001,
      "requirement_map": {
        "x_variable": "infrared_emissivity_window",
        "y_variable": "infrared_emissivity_outside_window",
        "resolution": 11
      },
      "initialization": "latinhypercube",
      "surrogate_model_id": null,
      "surrogate_candidate_count": 1024,
      "surrogate_init_fraction": 0.5
    },
    "variants": [
      {
        "key": "reference",
        "label": "As requested (reference)",
        "environment_overrides": {},
        "person_overrides": {}
      },
      {
        "key": "legacy",
        "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
        "environment_overrides": {
          "sky_temperature_method": "humidity_offset",
          "mean_radiant_temperature_method": "air_plus_solar_linear"
        },
        "person_overrides": {}
      },
      {
        "key": "shaded",
        "label": "Shaded surroundings (T_surround = T_air)",
        "environment_overrides": {
          "mean_radiant_temperature_method": "equal_to_air"
        },
        "person_overrides": {}
      },
      {
        "key": "soil-k5",
        "label": "Weak ground-soil coupling (K = 5 W/(m²K))",
        "environment_overrides": {
          "ground_soil_conductance_w_m2k": 5.0
        },
        "person_overrides": {}
      },
      {
        "key": "soil-k40",
        "label": "Strong ground-soil coupling (K = 40 W/(m²K))",
        "environment_overrides": {
          "ground_soil_conductance_w_m2k": 40.0
        },
        "person_overrides": {}
      }
    ],
    "stability_tolerance_fraction": 0.1,
    "cross_evaluate": true
  },
  "children": [
    {
      "optimization_id": "534c0685-80a9-4a36-b62f-07c2fa94fe5b",
      "variant_key": "reference",
      "label": "As requested (reference)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 1059,
      "verdict": "infeasible"
    },
    {
      "optimization_id": "f1177f95-35d0-45c0-899c-508bf8db73ae",
      "variant_key": "legacy",
      "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 1059,
      "verdict": "infeasible"
    },
    {
      "optimization_id": "c92f8356-aa7c-4077-96ce-3bcad7c40f3b",
      "variant_key": "shaded",
      "label": "Shaded surroundings (T_surround = T_air)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 1059,
      "verdict": "infeasible"
    },
    {
      "optimization_id": "6607bab1-a23e-4b66-8200-433c57906fa5",
      "variant_key": "soil-k5",
      "label": "Weak ground-soil coupling (K = 5 W/(m²K))",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 1057,
      "verdict": "infeasible"
    },
    {
      "optimization_id": "76d88980-0016-46d1-8658-12fdf8518c64",
      "variant_key": "soil-k40",
      "label": "Strong ground-soil coupling (K = 40 W/(m²K))",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 1058,
      "verdict": "infeasible"
    }
  ],
  "result": {
    "objective_metric": "skin_excess_degree_hours",
    "objective_sense": "minimize",
    "outcomes": [
      {
        "key": "reference",
        "label": "As requested (reference)",
        "optimization_id": "534c0685-80a9-4a36-b62f-07c2fa94fe5b",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.5,
          "infrared_emissivity_outside_window": 0.05
        },
        "best_objective": 4.038676,
        "best_feasible": false,
        "best_material_demand": 0.666667,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.99933,
          "peak_skin_temperature_c": 38.1659,
          "peak_core_temperature_c": 39.2582,
          "skin_exceedance_fraction": 0.969219,
          "core_exceedance_fraction": 0.590498,
          "mean_skin_cooling_c": 1.9629,
          "mean_core_cooling_c": 1.49177,
          "skin_excess_degree_hours": 4.038676,
          "core_excess_degree_hours": 0.617344
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 5,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cefdfd8d4796"
      },
      {
        "key": "legacy",
        "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
        "optimization_id": "f1177f95-35d0-45c0-899c-508bf8db73ae",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.99,
          "infrared_emissivity_outside_window": 0.05
        },
        "best_objective": 3.786867,
        "best_feasible": false,
        "best_material_demand": 1.0,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.87235,
          "peak_skin_temperature_c": 37.9421,
          "peak_core_temperature_c": 39.0543,
          "skin_exceedance_fraction": 0.967561,
          "core_exceedance_fraction": 0.533573,
          "mean_skin_cooling_c": 1.8633,
          "mean_core_cooling_c": 1.40984,
          "skin_excess_degree_hours": 3.786867,
          "core_excess_degree_hours": 0.469625
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 5,
        "environment_label": "air_plus_solar_linear / humidity_offset, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "11af93da5f589d89b6bb51fe23d7ecdae3caf3c8bba0c262b92089ade126795b"
      },
      {
        "key": "shaded",
        "label": "Shaded surroundings (T_surround = T_air)",
        "optimization_id": "c92f8356-aa7c-4077-96ce-3bcad7c40f3b",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.99,
          "infrared_emissivity_outside_window": 0.05
        },
        "best_objective": 3.636373,
        "best_feasible": false,
        "best_material_demand": 1.0,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.79638,
          "peak_skin_temperature_c": 37.8471,
          "peak_core_temperature_c": 38.9652,
          "skin_exceedance_fraction": 0.966444,
          "core_exceedance_fraction": 0.489014,
          "mean_skin_cooling_c": 1.75472,
          "mean_core_cooling_c": 1.32293,
          "skin_excess_degree_hours": 3.636373,
          "core_excess_degree_hours": 0.386768
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 3,
        "environment_label": "equal_to_air / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "d5d8245d80c8e463a8112a95821e607296bca8647ab935c1a9f0cb30a7c9fd58"
      },
      {
        "key": "soil-k5",
        "label": "Weak ground-soil coupling (K = 5 W/(m²K))",
        "optimization_id": "6607bab1-a23e-4b66-8200-433c57906fa5",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.5,
          "infrared_emissivity_outside_window": 0.05
        },
        "best_objective": 4.099111,
        "best_feasible": false,
        "best_material_demand": 0.666667,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 37.02984,
          "peak_skin_temperature_c": 38.2143,
          "peak_core_temperature_c": 39.3048,
          "skin_exceedance_fraction": 0.969663,
          "core_exceedance_fraction": 0.602296,
          "mean_skin_cooling_c": 2.04065,
          "mean_core_cooling_c": 1.55409,
          "skin_excess_degree_hours": 4.099111,
          "core_excess_degree_hours": 0.654277
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 5,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "63527a269ce7c4973d0cf38a91c8d2ffa5bd2011dc35ada0e9633ca737038f0e"
      },
      {
        "key": "soil-k40",
        "label": "Strong ground-soil coupling (K = 40 W/(m²K))",
        "optimization_id": "76d88980-0016-46d1-8658-12fdf8518c64",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.99,
          "infrared_emissivity_outside_window": 0.05
        },
        "best_objective": 3.935037,
        "best_feasible": false,
        "best_material_demand": 1.0,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.94709,
          "peak_skin_temperature_c": 38.1038,
          "peak_core_temperature_c": 39.1978,
          "skin_exceedance_fraction": 0.968569,
          "core_exceedance_fraction": 0.57061,
          "mean_skin_cooling_c": 1.90071,
          "mean_core_cooling_c": 1.44106,
          "skin_excess_degree_hours": 3.935037,
          "core_excess_degree_hours": 0.553542
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 3,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "1c0d1d5b6b70e8fa9151bf9628aff13e8e621aafc7e686577a415eae1905496e"
      }
    ],
    "completed_variant_count": 5,
    "verdicts": {
      "legacy": "infeasible",
      "shaded": "infeasible",
      "soil-k5": "infeasible",
      "soil-k40": "infeasible",
      "reference": "infeasible"
    },
    "verdict_consistent": true,
    "parameters": [
      {
        "name": "solar_reflectance",
        "lower": 0.3,
        "upper": 0.98,
        "values": {
          "legacy": 0.98,
          "shaded": 0.98,
          "soil-k5": 0.98,
          "soil-k40": 0.98,
          "reference": 0.98
        },
        "minimum": 0.98,
        "maximum": 0.98,
        "relative_spread": 0.0,
        "stable": true,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "legacy": -1,
          "shaded": -1,
          "soil-k5": -1,
          "soil-k40": -1,
          "reference": -1
        },
        "direction": "consistent"
      },
      {
        "name": "infrared_emissivity_window",
        "lower": 0.5,
        "upper": 0.99,
        "values": {
          "legacy": 0.99,
          "shaded": 0.99,
          "soil-k5": 0.5,
          "soil-k40": 0.99,
          "reference": 0.5
        },
        "minimum": 0.5,
        "maximum": 0.99,
        "relative_spread": 1.0,
        "stable": false,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "legacy": -1,
          "shaded": -1,
          "soil-k5": 1,
          "soil-k40": -1,
          "reference": 1
        },
        "direction": "mixed"
      },
      {
        "name": "infrared_emissivity_outside_window",
        "lower": 0.05,
        "upper": 0.99,
        "values": {
          "legacy": 0.05,
          "shaded": 0.05,
          "soil-k5": 0.05,
          "soil-k40": 0.05,
          "reference": 0.05
        },
        "minimum": 0.05,
        "maximum": 0.05,
        "relative_spread": 0.0,
        "stable": true,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "legacy": 1,
          "shaded": 1,
          "soil-k5": 1,
          "soil-k40": 1,
          "reference": 1
        },
        "direction": "consistent"
      }
    ],
    "requirements": [
      {
        "axis": "x",
        "variable": "infrared_emissivity_window",
        "demand_direction": "increasing",
        "per_variant": {
          "legacy": null,
          "shaded": null,
          "soil-k5": null,
          "soil-k40": null,
          "reference": null
        },
        "envelope": null,
        "unreachable_in": [
          "legacy",
          "reference",
          "shaded",
          "soil-k40",
          "soil-k5"
        ]
      },
      {
        "axis": "y",
        "variable": "infrared_emissivity_outside_window",
        "demand_direction": "decreasing",
        "per_variant": {
          "legacy": null,
          "shaded": null,
          "soil-k5": null,
          "soil-k40": null,
          "reference": null
        },
        "envelope": null,
        "unreachable_in": [
          "legacy",
          "reference",
          "shaded",
          "soil-k40",
          "soil-k5"
        ]
      }
    ],
    "cross_evaluation": {
      "objective_metric": "skin_excess_degree_hours",
      "objective_scale": 0.5,
      "designs": [
        "baseline",
        "reference",
        "legacy",
        "shaded",
        "soil-k5",
        "soil-k40"
      ],
      "variants": [
        "reference",
        "legacy",
        "shaded",
        "soil-k5",
        "soil-k40"
      ],
      "design_parameters": {
        "legacy": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.99,
          "infrared_emissivity_outside_window": 0.05
        },
        "shaded": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.99,
          "infrared_emissivity_outside_window": 0.05
        },
        "soil-k5": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.5,
          "infrared_emissivity_outside_window": 0.05
        },
        "baseline": {
          "solar_reflectance": 0.9,
          "infrared_emissivity_window": 0.95,
          "infrared_emissivity_outside_window": 0.95
        },
        "soil-k40": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.99,
          "infrared_emissivity_outside_window": 0.05
        },
        "reference": {
          "solar_reflectance": 0.98,
          "infrared_emissivity_window": 0.5,
          "infrared_emissivity_outside_window": 0.05
        }
      },
      "cells": [
        {
          "design": "baseline",
          "variant": "reference",
          "feasible": false,
          "objective_value": 5.025621,
          "regret": 1.97389,
          "constraint_violation": 2.0118,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.49621,
            "peak_skin_temperature_c": 38.98,
            "peak_core_temperature_c": 40.0118,
            "skin_exceedance_fraction": 0.974464,
            "core_exceedance_fraction": 0.708879,
            "mean_skin_cooling_c": 1.46602,
            "mean_core_cooling_c": 1.11984,
            "skin_excess_degree_hours": 5.025621,
            "core_excess_degree_hours": 1.273435
          }
        },
        {
          "design": "baseline",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 4.521082,
          "regret": 1.46843,
          "constraint_violation": 1.591,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.2424,
            "peak_skin_temperature_c": 38.5221,
            "peak_core_temperature_c": 39.591,
            "skin_exceedance_fraction": 0.972095,
            "core_exceedance_fraction": 0.658573,
            "mean_skin_cooling_c": 1.49325,
            "mean_core_cooling_c": 1.13556,
            "skin_excess_degree_hours": 4.521082,
            "core_excess_degree_hours": 0.930853
          }
        },
        {
          "design": "baseline",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 4.115166,
          "regret": 0.957586,
          "constraint_violation": 1.3181,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.038,
            "peak_skin_temperature_c": 38.2288,
            "peak_core_temperature_c": 39.3181,
            "skin_exceedance_fraction": 0.969874,
            "core_exceedance_fraction": 0.600365,
            "mean_skin_cooling_c": 1.5131,
            "mean_core_cooling_c": 1.14577,
            "skin_excess_degree_hours": 4.115166,
            "core_excess_degree_hours": 0.667605
          }
        },
        {
          "design": "baseline",
          "variant": "soil-k5",
          "feasible": false,
          "objective_value": 5.266515,
          "regret": 2.334808,
          "constraint_violation": 2.1941,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.61735,
            "peak_skin_temperature_c": 39.1678,
            "peak_core_temperature_c": 40.1941,
            "skin_exceedance_fraction": 0.975534,
            "core_exceedance_fraction": 0.727808,
            "mean_skin_cooling_c": 1.45313,
            "mean_core_cooling_c": 1.11182,
            "skin_excess_degree_hours": 5.266515,
            "core_excess_degree_hours": 1.44417
          }
        },
        {
          "design": "baseline",
          "variant": "soil-k40",
          "feasible": false,
          "objective_value": 4.77169,
          "regret": 1.673306,
          "constraint_violation": 1.8217,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.36845,
            "peak_skin_temperature_c": 38.7828,
            "peak_core_temperature_c": 39.8217,
            "skin_exceedance_fraction": 0.973237,
            "core_exceedance_fraction": 0.685279,
            "mean_skin_cooling_c": 1.47935,
            "mean_core_cooling_c": 1.12766,
            "skin_excess_degree_hours": 4.77169,
            "core_excess_degree_hours": 1.097276
          }
        },
        {
          "design": "reference",
          "variant": "reference",
          "feasible": false,
          "objective_value": 4.038676,
          "regret": 0.0,
          "constraint_violation": 1.2582,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.99933,
            "peak_skin_temperature_c": 38.1659,
            "peak_core_temperature_c": 39.2582,
            "skin_exceedance_fraction": 0.969219,
            "core_exceedance_fraction": 0.590498,
            "mean_skin_cooling_c": 1.9629,
            "mean_core_cooling_c": 1.49177,
            "skin_excess_degree_hours": 4.038676,
            "core_excess_degree_hours": 0.617344
          }
        },
        {
          "design": "reference",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 3.893408,
          "regret": 0.213082,
          "constraint_violation": 1.1311,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.92604,
            "peak_skin_temperature_c": 38.0267,
            "peak_core_temperature_c": 39.1311,
            "skin_exceedance_fraction": 0.968213,
            "core_exceedance_fraction": 0.558806,
            "mean_skin_cooling_c": 1.80961,
            "mean_core_cooling_c": 1.37059,
            "skin_excess_degree_hours": 3.893408,
            "core_excess_degree_hours": 0.531694
          }
        },
        {
          "design": "reference",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 3.806305,
          "regret": 0.339864,
          "constraint_violation": 1.0784,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.8821,
            "peak_skin_temperature_c": 37.9705,
            "peak_core_temperature_c": 39.0784,
            "skin_exceedance_fraction": 0.967614,
            "core_exceedance_fraction": 0.53806,
            "mean_skin_cooling_c": 1.669,
            "mean_core_cooling_c": 1.2605,
            "skin_excess_degree_hours": 3.806305,
            "core_excess_degree_hours": 0.480897
          }
        },
        {
          "design": "reference",
          "variant": "soil-k5",
          "feasible": false,
          "objective_value": 4.099111,
          "regret": 0.0,
          "constraint_violation": 1.3048,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.02984,
            "peak_skin_temperature_c": 38.2143,
            "peak_core_temperature_c": 39.3048,
            "skin_exceedance_fraction": 0.969663,
            "core_exceedance_fraction": 0.602296,
            "mean_skin_cooling_c": 2.04065,
            "mean_core_cooling_c": 1.55409,
            "skin_excess_degree_hours": 4.099111,
            "core_excess_degree_hours": 0.654277
          }
        },
        {
          "design": "reference",
          "variant": "soil-k40",
          "feasible": false,
          "objective_value": 3.974562,
          "regret": 0.07905,
          "constraint_violation": 1.2093,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.96697,
            "peak_skin_temperature_c": 38.1149,
            "peak_core_temperature_c": 39.2093,
            "skin_exceedance_fraction": 0.968749,
            "core_exceedance_fraction": 0.577258,
            "mean_skin_cooling_c": 1.88083,
            "mean_core_cooling_c": 1.42622,
            "skin_excess_degree_hours": 3.974562,
            "core_excess_degree_hours": 0.57869
          }
        },
        {
          "design": "legacy",
          "variant": "reference",
          "feasible": false,
          "objective_value": 4.048989,
          "regret": 0.020626,
          "constraint_violation": 1.2845,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.00461,
            "peak_skin_temperature_c": 38.1942,
            "peak_core_temperature_c": 39.2845,
            "skin_exceedance_fraction": 0.969403,
            "core_exceedance_fraction": 0.59396,
            "mean_skin_cooling_c": 1.95763,
            "mean_core_cooling_c": 1.48794,
            "skin_excess_degree_hours": 4.048989,
            "core_excess_degree_hours": 0.622348
          }
        },
        {
          "design": "legacy",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 3.786867,
          "regret": 0.0,
          "constraint_violation": 1.0543,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.87235,
            "peak_skin_temperature_c": 37.9421,
            "peak_core_temperature_c": 39.0543,
            "skin_exceedance_fraction": 0.967561,
            "core_exceedance_fraction": 0.533573,
            "mean_skin_cooling_c": 1.8633,
            "mean_core_cooling_c": 1.40984,
            "skin_excess_degree_hours": 3.786867,
            "core_excess_degree_hours": 0.469625
          }
        },
        {
          "design": "legacy",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 3.636373,
          "regret": 0.0,
          "constraint_violation": 0.9652,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.79638,
            "peak_skin_temperature_c": 37.8471,
            "peak_core_temperature_c": 38.9652,
            "skin_exceedance_fraction": 0.966444,
            "core_exceedance_fraction": 0.489014,
            "mean_skin_cooling_c": 1.75472,
            "mean_core_cooling_c": 1.32293,
            "skin_excess_degree_hours": 3.636373,
            "core_excess_degree_hours": 0.386768
          }
        },
        {
          "design": "legacy",
          "variant": "soil-k5",
          "feasible": false,
          "objective_value": 4.156351,
          "regret": 0.11448,
          "constraint_violation": 1.3672,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.05878,
            "peak_skin_temperature_c": 38.2799,
            "peak_core_temperature_c": 39.3672,
            "skin_exceedance_fraction": 0.970163,
            "core_exceedance_fraction": 0.613584,
            "mean_skin_cooling_c": 2.0117,
            "mean_core_cooling_c": 1.53252,
            "skin_excess_degree_hours": 4.156351,
            "core_excess_degree_hours": 0.689002
          }
        },
        {
          "design": "legacy",
          "variant": "soil-k40",
          "feasible": false,
          "objective_value": 3.935037,
          "regret": 0.0,
          "constraint_violation": 1.1978,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.94709,
            "peak_skin_temperature_c": 38.1038,
            "peak_core_temperature_c": 39.1978,
            "skin_exceedance_fraction": 0.968569,
            "core_exceedance_fraction": 0.57061,
            "mean_skin_cooling_c": 1.90071,
            "mean_core_cooling_c": 1.44106,
            "skin_excess_degree_hours": 3.935037,
            "core_excess_degree_hours": 0.553542
          }
        },
        {
          "design": "shaded",
          "variant": "reference",
          "feasible": false,
          "objective_value": 4.048989,
          "regret": 0.020626,
          "constraint_violation": 1.2845,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.00461,
            "peak_skin_temperature_c": 38.1942,
            "peak_core_temperature_c": 39.2845,
            "skin_exceedance_fraction": 0.969403,
            "core_exceedance_fraction": 0.59396,
            "mean_skin_cooling_c": 1.95763,
            "mean_core_cooling_c": 1.48794,
            "skin_excess_degree_hours": 4.048989,
            "core_excess_degree_hours": 0.622348
          }
        },
        {
          "design": "shaded",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 3.786867,
          "regret": 0.0,
          "constraint_violation": 1.0543,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.87235,
            "peak_skin_temperature_c": 37.9421,
            "peak_core_temperature_c": 39.0543,
            "skin_exceedance_fraction": 0.967561,
            "core_exceedance_fraction": 0.533573,
            "mean_skin_cooling_c": 1.8633,
            "mean_core_cooling_c": 1.40984,
            "skin_excess_degree_hours": 3.786867,
            "core_excess_degree_hours": 0.469625
          }
        },
        {
          "design": "shaded",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 3.636373,
          "regret": 0.0,
          "constraint_violation": 0.9652,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.79638,
            "peak_skin_temperature_c": 37.8471,
            "peak_core_temperature_c": 38.9652,
            "skin_exceedance_fraction": 0.966444,
            "core_exceedance_fraction": 0.489014,
            "mean_skin_cooling_c": 1.75472,
            "mean_core_cooling_c": 1.32293,
            "skin_excess_degree_hours": 3.636373,
            "core_excess_degree_hours": 0.386768
          }
        },
        {
          "design": "shaded",
          "variant": "soil-k5",
          "feasible": false,
          "objective_value": 4.156351,
          "regret": 0.11448,
          "constraint_violation": 1.3672,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.05878,
            "peak_skin_temperature_c": 38.2799,
            "peak_core_temperature_c": 39.3672,
            "skin_exceedance_fraction": 0.970163,
            "core_exceedance_fraction": 0.613584,
            "mean_skin_cooling_c": 2.0117,
            "mean_core_cooling_c": 1.53252,
            "skin_excess_degree_hours": 4.156351,
            "core_excess_degree_hours": 0.689002
          }
        },
        {
          "design": "shaded",
          "variant": "soil-k40",
          "feasible": false,
          "objective_value": 3.935037,
          "regret": 0.0,
          "constraint_violation": 1.1978,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.94709,
            "peak_skin_temperature_c": 38.1038,
            "peak_core_temperature_c": 39.1978,
            "skin_exceedance_fraction": 0.968569,
            "core_exceedance_fraction": 0.57061,
            "mean_skin_cooling_c": 1.90071,
            "mean_core_cooling_c": 1.44106,
            "skin_excess_degree_hours": 3.935037,
            "core_excess_degree_hours": 0.553542
          }
        },
        {
          "design": "soil-k5",
          "variant": "reference",
          "feasible": false,
          "objective_value": 4.038676,
          "regret": 0.0,
          "constraint_violation": 1.2582,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.99933,
            "peak_skin_temperature_c": 38.1659,
            "peak_core_temperature_c": 39.2582,
            "skin_exceedance_fraction": 0.969219,
            "core_exceedance_fraction": 0.590498,
            "mean_skin_cooling_c": 1.9629,
            "mean_core_cooling_c": 1.49177,
            "skin_excess_degree_hours": 4.038676,
            "core_excess_degree_hours": 0.617344
          }
        },
        {
          "design": "soil-k5",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 3.893408,
          "regret": 0.213082,
          "constraint_violation": 1.1311,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.92604,
            "peak_skin_temperature_c": 38.0267,
            "peak_core_temperature_c": 39.1311,
            "skin_exceedance_fraction": 0.968213,
            "core_exceedance_fraction": 0.558806,
            "mean_skin_cooling_c": 1.80961,
            "mean_core_cooling_c": 1.37059,
            "skin_excess_degree_hours": 3.893408,
            "core_excess_degree_hours": 0.531694
          }
        },
        {
          "design": "soil-k5",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 3.806305,
          "regret": 0.339864,
          "constraint_violation": 1.0784,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.8821,
            "peak_skin_temperature_c": 37.9705,
            "peak_core_temperature_c": 39.0784,
            "skin_exceedance_fraction": 0.967614,
            "core_exceedance_fraction": 0.53806,
            "mean_skin_cooling_c": 1.669,
            "mean_core_cooling_c": 1.2605,
            "skin_excess_degree_hours": 3.806305,
            "core_excess_degree_hours": 0.480897
          }
        },
        {
          "design": "soil-k5",
          "variant": "soil-k5",
          "feasible": false,
          "objective_value": 4.099111,
          "regret": 0.0,
          "constraint_violation": 1.3048,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.02984,
            "peak_skin_temperature_c": 38.2143,
            "peak_core_temperature_c": 39.3048,
            "skin_exceedance_fraction": 0.969663,
            "core_exceedance_fraction": 0.602296,
            "mean_skin_cooling_c": 2.04065,
            "mean_core_cooling_c": 1.55409,
            "skin_excess_degree_hours": 4.099111,
            "core_excess_degree_hours": 0.654277
          }
        },
        {
          "design": "soil-k5",
          "variant": "soil-k40",
          "feasible": false,
          "objective_value": 3.974562,
          "regret": 0.07905,
          "constraint_violation": 1.2093,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.96697,
            "peak_skin_temperature_c": 38.1149,
            "peak_core_temperature_c": 39.2093,
            "skin_exceedance_fraction": 0.968749,
            "core_exceedance_fraction": 0.577258,
            "mean_skin_cooling_c": 1.88083,
            "mean_core_cooling_c": 1.42622,
            "skin_excess_degree_hours": 3.974562,
            "core_excess_degree_hours": 0.57869
          }
        },
        {
          "design": "soil-k40",
          "variant": "reference",
          "feasible": false,
          "objective_value": 4.048989,
          "regret": 0.020626,
          "constraint_violation": 1.2845,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.00461,
            "peak_skin_temperature_c": 38.1942,
            "peak_core_temperature_c": 39.2845,
            "skin_exceedance_fraction": 0.969403,
            "core_exceedance_fraction": 0.59396,
            "mean_skin_cooling_c": 1.95763,
            "mean_core_cooling_c": 1.48794,
            "skin_excess_degree_hours": 4.048989,
            "core_excess_degree_hours": 0.622348
          }
        },
        {
          "design": "soil-k40",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 3.786867,
          "regret": 0.0,
          "constraint_violation": 1.0543,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.87235,
            "peak_skin_temperature_c": 37.9421,
            "peak_core_temperature_c": 39.0543,
            "skin_exceedance_fraction": 0.967561,
            "core_exceedance_fraction": 0.533573,
            "mean_skin_cooling_c": 1.8633,
            "mean_core_cooling_c": 1.40984,
            "skin_excess_degree_hours": 3.786867,
            "core_excess_degree_hours": 0.469625
          }
        },
        {
          "design": "soil-k40",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 3.636373,
          "regret": 0.0,
          "constraint_violation": 0.9652,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.79638,
            "peak_skin_temperature_c": 37.8471,
            "peak_core_temperature_c": 38.9652,
            "skin_exceedance_fraction": 0.966444,
            "core_exceedance_fraction": 0.489014,
            "mean_skin_cooling_c": 1.75472,
            "mean_core_cooling_c": 1.32293,
            "skin_excess_degree_hours": 3.636373,
            "core_excess_degree_hours": 0.386768
          }
        },
        {
          "design": "soil-k40",
          "variant": "soil-k5",
          "feasible": false,
          "objective_value": 4.156351,
          "regret": 0.11448,
          "constraint_violation": 1.3672,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 37.05878,
            "peak_skin_temperature_c": 38.2799,
            "peak_core_temperature_c": 39.3672,
            "skin_exceedance_fraction": 0.970163,
            "core_exceedance_fraction": 0.613584,
            "mean_skin_cooling_c": 2.0117,
            "mean_core_cooling_c": 1.53252,
            "skin_excess_degree_hours": 4.156351,
            "core_excess_degree_hours": 0.689002
          }
        },
        {
          "design": "soil-k40",
          "variant": "soil-k40",
          "feasible": false,
          "objective_value": 3.935037,
          "regret": 0.0,
          "constraint_violation": 1.1978,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.94709,
            "peak_skin_temperature_c": 38.1038,
            "peak_core_temperature_c": 39.1978,
            "skin_exceedance_fraction": 0.968569,
            "core_exceedance_fraction": 0.57061,
            "mean_skin_cooling_c": 1.90071,
            "mean_core_cooling_c": 1.44106,
            "skin_excess_degree_hours": 3.935037,
            "core_excess_degree_hours": 0.553542
          }
        }
      ],
      "max_regret": {
        "legacy": 0.11448,
        "shaded": 0.11448,
        "soil-k5": 0.339864,
        "baseline": 2.334808,
        "soil-k40": 0.11448,
        "reference": 0.339864
      },
      "feasible_everywhere": {
        "legacy": false,
        "shaded": false,
        "soil-k5": false,
        "baseline": false,
        "soil-k40": false,
        "reference": false
      },
      "worst_violation": {
        "legacy": 1.3672,
        "shaded": 1.3672,
        "soil-k5": 1.3048,
        "baseline": 2.1941,
        "soil-k40": 1.3672,
        "reference": 1.3048
      },
      "robust_design": "reference",
      "robust_basis": "least_violation",
      "simulation_count": 60
    },
    "conclusions": [
      "Verdict 'infeasible' in all 5 completed variants.",
      "Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).",
      "Best infrared_emissivity_window depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.",
      "Increasing infrared_emissivity_window raises skin_excess_degree_hours in reference, soil-k5 but lowers it in legacy, shaded, soil-k40: the direction of the material recommendation for infrared_emissivity_window is assumption-dependent.",
      "Best infrared_emissivity_outside_window is stable across variants: 0.050–0.050 (0% of its search range).",
      "No variant reaches a feasible infrared_emissivity_window on its requirement map.",
      "No variant reaches a feasible infrared_emissivity_outside_window on its requirement map.",
      "No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity_window = 0.500, infrared_emissivity_outside_window = 0.050) has the smallest worst-case constraint violation (1.3)."
    ],
    "warnings": [
      "requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors"
    ],
    "model_version": "0.11.0",
    "elapsed_seconds": 6.183
  }
}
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

### File: `backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/result.json`
```json
{
  "id": "a2686b22-0b11-4465-bc83-8d5e8be7fbc6",
  "name": "S17-U3 Lhasa Jul material demand",
  "status": "completed",
  "stage": "completed",
  "progress": 100,
  "variant_count": 5,
  "error_message": null,
  "created_at": "2026-11-30T05:23:52.858036Z",
  "updated_at": "2026-11-30T05:44:27.196208Z",
  "started_at": "2026-11-30T05:23:52.856758Z",
  "completed_at": "2026-11-30T05:44:27.196208Z",
  "cancel_requested_at": null,
  "request": {
    "name": "S17-U3 Lhasa Jul material demand",
    "base": {
      "name": "S17-U3 Lhasa Jul material demand",
      "city_id": "lhasa",
      "year": 2023,
      "months": [
        7
      ],
      "sample_days_per_month": 3,
      "local_start_hour": 12,
      "duration_minutes": 120,
      "output_interval_minutes": 5,
      "skin_threshold_c": 35.0,
      "core_threshold_c": 38.0,
      "person": {
        "met": 2.6,
        "body_surface_area_m2": 1.8,
        "body_mass_kg": 70.0,
        "initial_core_temperature_c": 36.8,
        "initial_skin_temperature_c": 33.7,
        "position": "standing",
        "walking_speed_m_s": 0.0
      },
      "control_material": {
        "name": "Conventional clothing",
        "clothing_insulation_clo": 0.5,
        "evaporative_resistance_m2pa_w": null,
        "clothing_area_factor": null,
        "solar_reflectance": 0.3,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.9,
        "infrared_emissivity_window": null,
        "infrared_emissivity_ground_facing": null,
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "absorbed_solar_to_body_fraction": 0.35,
        "material_version_id": null,
        "source_type": null,
        "source_reference": null,
        "parameter_sources": null
      },
      "base_material": {
        "name": "RC candidate",
        "clothing_insulation_clo": 0.4,
        "evaporative_resistance_m2pa_w": null,
        "clothing_area_factor": null,
        "solar_reflectance": 0.9,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.95,
        "infrared_emissivity_window": null,
        "infrared_emissivity_ground_facing": null,
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "absorbed_solar_to_body_fraction": 0.35,
        "material_version_id": null,
        "source_type": null,
        "source_reference": null,
        "parameter_sources": null
      },
      "environment_assumptions": {
        "mean_radiant_temperature_method": "ground_energy_balance",
        "solar_mrt_gain_k_per_w_m2": 0.012,
        "solar_mrt_gain_cap_k": 15.0,
        "sky_temperature_method": "brutsaert_cloud",
        "sky_offset_base_k": 5.0,
        "sky_offset_humidity_range_k": 10.0,
        "fixed_sky_offset_k": 15.0,
        "sky_view_factor": 0.5,
        "wind_speed_scaling_factor": 1.0,
        "ground_albedo": 0.2,
        "radiation_time_convention": "instantaneous_linear",
        "ground_emissivity": 0.95,
        "ground_soil_conductance_w_m2k": 15.0,
        "zone_view_separation": 0.5
      },
      "variables": [
        {
          "name": "solar_reflectance",
          "lower": 0.3,
          "upper": 0.98,
          "demand_direction": null,
          "demand_weight": 1.0
        },
        {
          "name": "infrared_emissivity",
          "lower": 0.5,
          "upper": 0.99,
          "demand_direction": null,
          "demand_weight": 1.0
        }
      ],
      "objective": {
        "metric": "material_demand",
        "sense": "minimize"
      },
      "constraints": [
        {
          "metric": "skin_excess_degree_hours",
          "operator": "<=",
          "threshold": 0.5,
          "scale": null
        },
        {
          "metric": "peak_core_temperature_c",
          "operator": "<=",
          "threshold": 38.0,
          "scale": null
        }
      ],
      "algorithm": "differential_evolution",
      "population_multiplier": 10,
      "max_generations": 30,
      "seed": 42,
      "secondary_demand_weight": 0.001,
      "convergence_tolerance": 0.0001,
      "requirement_map": {
        "x_variable": "solar_reflectance",
        "y_variable": "infrared_emissivity",
        "resolution": 11
      },
      "initialization": "latinhypercube",
      "surrogate_model_id": null,
      "surrogate_candidate_count": 1024,
      "surrogate_init_fraction": 0.5
    },
    "variants": [
      {
        "key": "reference",
        "label": "As requested (reference)",
        "environment_overrides": {},
        "person_overrides": {}
      },
      {
        "key": "legacy",
        "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
        "environment_overrides": {
          "sky_temperature_method": "humidity_offset",
          "mean_radiant_temperature_method": "air_plus_solar_linear"
        },
        "person_overrides": {}
      },
      {
        "key": "shaded",
        "label": "Shaded surroundings (T_surround = T_air)",
        "environment_overrides": {
          "mean_radiant_temperature_method": "equal_to_air"
        },
        "person_overrides": {}
      },
      {
        "key": "canyon",
        "label": "Street-canyon proxy (sky view factor 0.3)",
        "environment_overrides": {
          "sky_view_factor": 0.3
        },
        "person_overrides": {}
      },
      {
        "key": "standing",
        "label": "Standing still (ISO 8996 light activity)",
        "environment_overrides": {},
        "person_overrides": {
          "met": 1.4,
          "walking_speed_m_s": 0.0
        }
      }
    ],
    "stability_tolerance_fraction": 0.1,
    "cross_evaluate": true
  },
  "children": [
    {
      "optimization_id": "cea1db81-f04d-492a-88b4-01929bbb2c1d",
      "variant_key": "reference",
      "label": "As requested (reference)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 742,
      "verdict": "feasible"
    },
    {
      "optimization_id": "801497a9-b5ca-4960-a9c4-ddc7250ad13f",
      "variant_key": "legacy",
      "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 746,
      "verdict": "feasible"
    },
    {
      "optimization_id": "5850f8d4-405e-4b55-b698-4708c479a223",
      "variant_key": "shaded",
      "label": "Shaded surroundings (T_surround = T_air)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 744,
      "verdict": "feasible"
    },
    {
      "optimization_id": "11de7b3a-9082-48fa-88f9-60e895c80260",
      "variant_key": "canyon",
      "label": "Street-canyon proxy (sky view factor 0.3)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 744,
      "verdict": "feasible"
    },
    {
      "optimization_id": "40e3a989-a0d2-40d9-bbfa-e8ac6e09337e",
      "variant_key": "standing",
      "label": "Standing still (ISO 8996 light activity)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 742,
      "verdict": "feasible"
    }
  ],
  "result": {
    "objective_metric": "material_demand",
    "objective_sense": "minimize",
    "outcomes": [
      {
        "key": "reference",
        "label": "As requested (reference)",
        "optimization_id": "cea1db81-f04d-492a-88b4-01929bbb2c1d",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.582544,
          "infrared_emissivity": 0.500021
        },
        "best_objective": 0.2077743697478992,
        "best_feasible": true,
        "best_material_demand": 0.207774,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 34.97626,
          "peak_skin_temperature_c": 35.8517,
          "peak_core_temperature_c": 37.3444,
          "skin_exceedance_fraction": 0.610164,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 0.54149,
          "mean_core_cooling_c": 0.10857,
          "skin_excess_degree_hours": 0.499706,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.572,
        "required_y": 0.5,
        "warning_count": 2,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cefdfd8d4796"
      },
      {
        "key": "legacy",
        "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
        "optimization_id": "801497a9-b5ca-4960-a9c4-ddc7250ad13f",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.480593,
          "infrared_emissivity": 0.50001
        },
        "best_objective": 0.1327991746698679,
        "best_feasible": true,
        "best_material_demand": 0.132799,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 34.99898,
          "peak_skin_temperature_c": 35.7972,
          "peak_core_temperature_c": 37.3287,
          "skin_exceedance_fraction": 0.640023,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 0.23334,
          "mean_core_cooling_c": 0.04149,
          "skin_excess_degree_hours": 0.499927,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.368,
        "required_y": 0.5,
        "warning_count": 5,
        "environment_label": "air_plus_solar_linear / humidity_offset, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "11af93da5f589d89b6bb51fe23d7ecdae3caf3c8bba0c262b92089ade126795b"
      },
      {
        "key": "shaded",
        "label": "Shaded surroundings (T_surround = T_air)",
        "optimization_id": "5850f8d4-405e-4b55-b698-4708c479a223",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.459684,
          "infrared_emissivity": 0.500011
        },
        "best_objective": 0.11742593037214885,
        "best_feasible": true,
        "best_material_demand": 0.117426,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 34.98616,
          "peak_skin_temperature_c": 35.8164,
          "peak_core_temperature_c": 37.3348,
          "skin_exceedance_fraction": 0.623054,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 0.15832,
          "mean_core_cooling_c": 0.02697,
          "skin_excess_degree_hours": 0.499833,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.3,
        "required_y": 0.5,
        "warning_count": 4,
        "environment_label": "equal_to_air / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "d5d8245d80c8e463a8112a95821e607296bca8647ab935c1a9f0cb30a7c9fd58"
      },
      {
        "key": "canyon",
        "label": "Street-canyon proxy (sky view factor 0.3)",
        "optimization_id": "11de7b3a-9082-48fa-88f9-60e895c80260",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.600333,
          "infrared_emissivity": 0.500042
        },
        "best_objective": 0.22087594537815128,
        "best_feasible": true,
        "best_material_demand": 0.220876,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 34.97625,
          "peak_skin_temperature_c": 35.8415,
          "peak_core_temperature_c": 37.3404,
          "skin_exceedance_fraction": 0.613423,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 0.59647,
          "mean_core_cooling_c": 0.12209,
          "skin_excess_degree_hours": 0.499547,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.64,
        "required_y": 0.5,
        "warning_count": 3,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.3; 2.6 met, 0 m/s",
        "parameter_fingerprint": "575b89683fd7575b404b56d8b0cc9b916778353ab257e1e0a762efa9cb6d4c87"
      },
      {
        "key": "standing",
        "label": "Standing still (ISO 8996 light activity)",
        "optimization_id": "40e3a989-a0d2-40d9-bbfa-e8ac6e09337e",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.3,
          "infrared_emissivity": 0.5
        },
        "best_objective": 0.0,
        "best_feasible": true,
        "best_material_demand": 0.0,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 34.80467,
          "peak_skin_temperature_c": 35.9948,
          "peak_core_temperature_c": 37.1352,
          "skin_exceedance_fraction": 0.502836,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": -0.09988,
          "mean_core_cooling_c": -0.01104,
          "skin_excess_degree_hours": 0.468831,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.3,
        "required_y": 0.5,
        "warning_count": 5,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 1.4 met, 0 m/s",
        "parameter_fingerprint": "38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cefdfd8d4796"
      }
    ],
    "completed_variant_count": 5,
    "verdicts": {
      "canyon": "feasible",
      "legacy": "feasible",
      "shaded": "feasible",
      "standing": "feasible",
      "reference": "feasible"
    },
    "verdict_consistent": true,
    "parameters": [
      {
        "name": "solar_reflectance",
        "lower": 0.3,
        "upper": 0.98,
        "values": {
          "canyon": 0.600333,
          "legacy": 0.480593,
          "shaded": 0.459684,
          "standing": 0.3,
          "reference": 0.582544
        },
        "minimum": 0.3,
        "maximum": 0.600333,
        "relative_spread": 0.441666,
        "stable": false,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "canyon": -1,
          "legacy": -1,
          "shaded": -1,
          "standing": -1,
          "reference": -1
        },
        "direction": "consistent"
      },
      {
        "name": "infrared_emissivity",
        "lower": 0.5,
        "upper": 0.99,
        "values": {
          "canyon": 0.500042,
          "legacy": 0.50001,
          "shaded": 0.500011,
          "standing": 0.5,
          "reference": 0.500021
        },
        "minimum": 0.5,
        "maximum": 0.500042,
        "relative_spread": 8.6e-05,
        "stable": true,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "canyon": 1,
          "legacy": -1,
          "shaded": -1,
          "standing": -1,
          "reference": -1
        },
        "direction": "mixed"
      }
    ],
    "requirements": [
      {
        "axis": "x",
        "variable": "solar_reflectance",
        "demand_direction": "increasing",
        "per_variant": {
          "canyon": 0.64,
          "legacy": 0.368,
          "shaded": 0.3,
          "standing": 0.3,
          "reference": 0.572
        },
        "envelope": 0.64,
        "unreachable_in": []
      },
      {
        "axis": "y",
        "variable": "infrared_emissivity",
        "demand_direction": "increasing",
        "per_variant": {
          "canyon": 0.5,
          "legacy": 0.5,
          "shaded": 0.5,
          "standing": 0.5,
          "reference": 0.5
        },
        "envelope": 0.5,
        "unreachable_in": []
      }
    ],
    "cross_evaluation": {
      "objective_metric": "material_demand",
      "objective_scale": 0.1,
      "designs": [
        "baseline",
        "reference",
        "legacy",
        "shaded",
        "canyon",
        "standing"
      ],
      "variants": [
        "reference",
        "legacy",
        "shaded",
        "canyon",
        "standing"
      ],
      "design_parameters": {
        "canyon": {
          "solar_reflectance": 0.600333,
          "infrared_emissivity": 0.500042
        },
        "legacy": {
          "solar_reflectance": 0.480593,
          "infrared_emissivity": 0.50001
        },
        "shaded": {
          "solar_reflectance": 0.459684,
          "infrared_emissivity": 0.500011
        },
        "baseline": {
          "solar_reflectance": 0.9,
          "infrared_emissivity": 0.95
        },
        "standing": {
          "solar_reflectance": 0.3,
          "infrared_emissivity": 0.5
        },
        "reference": {
          "solar_reflectance": 0.582544,
          "infrared_emissivity": 0.500021
        }
      },
      "cells": [
        {
          "design": "baseline",
          "variant": "reference",
          "feasible": true,
          "objective_value": 0.9003601440576231,
          "regret": 6.925858,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 33.95404,
            "peak_skin_temperature_c": 35.0068,
            "peak_core_temperature_c": 37.1564,
            "skin_exceedance_fraction": 0.002504,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.56371,
            "mean_core_cooling_c": 0.2219,
            "skin_excess_degree_hours": 1.7e-05,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "baseline",
          "variant": "legacy",
          "feasible": true,
          "objective_value": 0.9003601440576231,
          "regret": 7.67561,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 33.26654,
            "peak_skin_temperature_c": 34.1375,
            "peak_core_temperature_c": 37.0433,
            "skin_exceedance_fraction": 0.0,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.96577,
            "mean_core_cooling_c": 0.1912,
            "skin_excess_degree_hours": 0.0,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "baseline",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 0.9003601440576231,
          "regret": 7.829342,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 33.01531,
            "peak_skin_temperature_c": 34.0358,
            "peak_core_temperature_c": 37.036,
            "skin_exceedance_fraction": 0.0,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 2.12917,
            "mean_core_cooling_c": 0.17561,
            "skin_excess_degree_hours": 0.0,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "baseline",
          "variant": "canyon",
          "feasible": true,
          "objective_value": 0.9003601440576231,
          "regret": 6.794842,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.27281,
            "peak_skin_temperature_c": 35.2874,
            "peak_core_temperature_c": 37.207,
            "skin_exceedance_fraction": 0.092671,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.29991,
            "mean_core_cooling_c": 0.21059,
            "skin_excess_degree_hours": 0.027058,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "baseline",
          "variant": "standing",
          "feasible": true,
          "objective_value": 0.9003601440576231,
          "regret": 9.003601,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 31.03925,
            "peak_skin_temperature_c": 33.7,
            "peak_core_temperature_c": 36.8797,
            "skin_exceedance_fraction": 0.0,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 3.66554,
            "mean_core_cooling_c": 0.09656,
            "skin_excess_degree_hours": 0.0,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "reference",
          "feasible": true,
          "objective_value": 0.2077743697478992,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.97626,
            "peak_skin_temperature_c": 35.8517,
            "peak_core_temperature_c": 37.3444,
            "skin_exceedance_fraction": 0.610164,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.54149,
            "mean_core_cooling_c": 0.10857,
            "skin_excess_degree_hours": 0.499706,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "legacy",
          "feasible": true,
          "objective_value": 0.2077743697478992,
          "regret": 0.749752,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.74086,
            "peak_skin_temperature_c": 35.5373,
            "peak_core_temperature_c": 37.2625,
            "skin_exceedance_fraction": 0.449525,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.49146,
            "mean_core_cooling_c": 0.08181,
            "skin_excess_degree_hours": 0.222331,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 0.2077743697478992,
          "regret": 0.903484,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.66924,
            "peak_skin_temperature_c": 35.5025,
            "peak_core_temperature_c": 37.255,
            "skin_exceedance_fraction": 0.428945,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.47524,
            "mean_core_cooling_c": 0.07494,
            "skin_excess_degree_hours": 0.173844,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 0.2077743697478992,
          "regret": -0.131016,
          "constraint_violation": 0.096234,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.01475,
            "peak_skin_temperature_c": 35.8784,
            "peak_core_temperature_c": 37.351,
            "skin_exceedance_fraction": 0.638425,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.55797,
            "mean_core_cooling_c": 0.11553,
            "skin_excess_degree_hours": 0.548117,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "standing",
          "feasible": true,
          "objective_value": 0.2077743697478992,
          "regret": 2.077744,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 33.63958,
            "peak_skin_temperature_c": 35.0764,
            "peak_core_temperature_c": 36.9755,
            "skin_exceedance_fraction": 0.015941,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.06521,
            "mean_core_cooling_c": 0.0643,
            "skin_excess_degree_hours": 0.001221,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "reference",
          "feasible": false,
          "objective_value": 0.1327991746698679,
          "regret": -0.749752,
          "constraint_violation": 0.638474,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.21045,
            "peak_skin_temperature_c": 36.0757,
            "peak_core_temperature_c": 37.4136,
            "skin_exceedance_fraction": 0.732222,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.3073,
            "mean_core_cooling_c": 0.06598,
            "skin_excess_degree_hours": 0.819237,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "legacy",
          "feasible": true,
          "objective_value": 0.1327991746698679,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.99898,
            "peak_skin_temperature_c": 35.7972,
            "peak_core_temperature_c": 37.3287,
            "skin_exceedance_fraction": 0.640023,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.23334,
            "mean_core_cooling_c": 0.04149,
            "skin_excess_degree_hours": 0.499927,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 0.1327991746698679,
          "regret": 0.153732,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.93514,
            "peak_skin_temperature_c": 35.7663,
            "peak_core_temperature_c": 37.3209,
            "skin_exceedance_fraction": 0.58583,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.20935,
            "mean_core_cooling_c": 0.03543,
            "skin_excess_degree_hours": 0.437906,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 0.1327991746698679,
          "regret": -0.880768,
          "constraint_violation": 0.683124,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.22315,
            "peak_skin_temperature_c": 36.0774,
            "peak_core_temperature_c": 37.4128,
            "skin_exceedance_fraction": 0.737446,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.34957,
            "mean_core_cooling_c": 0.0768,
            "skin_excess_degree_hours": 0.841562,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "standing",
          "feasible": true,
          "objective_value": 0.1327991746698679,
          "regret": 1.327992,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.12805,
            "peak_skin_temperature_c": 35.461,
            "peak_core_temperature_c": 37.0276,
            "skin_exceedance_fraction": 0.093517,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.57674,
            "mean_core_cooling_c": 0.04162,
            "skin_excess_degree_hours": 0.044281,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "reference",
          "feasible": false,
          "objective_value": 0.11742593037214885,
          "regret": -0.903484,
          "constraint_violation": 0.7738,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.25564,
            "peak_skin_temperature_c": 36.1186,
            "peak_core_temperature_c": 37.4281,
            "skin_exceedance_fraction": 0.746732,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.26211,
            "mean_core_cooling_c": 0.05697,
            "skin_excess_degree_hours": 0.8869,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 0.11742593037214885,
          "regret": -0.153732,
          "constraint_violation": 0.13217,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.0485,
            "peak_skin_temperature_c": 35.8466,
            "peak_core_temperature_c": 37.3427,
            "skin_exceedance_fraction": 0.672547,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.18381,
            "mean_core_cooling_c": 0.03288,
            "skin_excess_degree_hours": 0.566085,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 0.11742593037214885,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.98616,
            "peak_skin_temperature_c": 35.8164,
            "peak_core_temperature_c": 37.3348,
            "skin_exceedance_fraction": 0.623054,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.15832,
            "mean_core_cooling_c": 0.02697,
            "skin_excess_degree_hours": 0.499833,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 0.11742593037214885,
          "regret": -1.0345,
          "constraint_violation": 0.805632,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.26362,
            "peak_skin_temperature_c": 36.1158,
            "peak_core_temperature_c": 37.4257,
            "skin_exceedance_fraction": 0.74983,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.3091,
            "mean_core_cooling_c": 0.06864,
            "skin_excess_degree_hours": 0.902816,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "standing",
          "feasible": true,
          "objective_value": 0.11742593037214885,
          "regret": 1.174259,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.21715,
            "peak_skin_temperature_c": 35.5317,
            "peak_core_temperature_c": 37.0391,
            "skin_exceedance_fraction": 0.194267,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.48764,
            "mean_core_cooling_c": 0.03625,
            "skin_excess_degree_hours": 0.063503,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "reference",
          "feasible": true,
          "objective_value": 0.22087594537815128,
          "regret": 0.131016,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.93276,
            "peak_skin_temperature_c": 35.8099,
            "peak_core_temperature_c": 37.3325,
            "skin_exceedance_fraction": 0.579653,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.58499,
            "mean_core_cooling_c": 0.11575,
            "skin_excess_degree_hours": 0.448013,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "legacy",
          "feasible": true,
          "objective_value": 0.22087594537815128,
          "regret": 0.880768,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.69269,
            "peak_skin_temperature_c": 35.4885,
            "peak_core_temperature_c": 37.2512,
            "skin_exceedance_fraction": 0.426679,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.53963,
            "mean_core_cooling_c": 0.08854,
            "skin_excess_degree_hours": 0.179698,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 0.22087594537815128,
          "regret": 1.0345,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.61947,
            "peak_skin_temperature_c": 35.4528,
            "peak_core_temperature_c": 37.2438,
            "skin_exceedance_fraction": 0.401757,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.52502,
            "mean_core_cooling_c": 0.0815,
            "skin_excess_degree_hours": 0.132453,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "canyon",
          "feasible": true,
          "objective_value": 0.22087594537815128,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.97625,
            "peak_skin_temperature_c": 35.8415,
            "peak_core_temperature_c": 37.3404,
            "skin_exceedance_fraction": 0.613423,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.59647,
            "mean_core_cooling_c": 0.12209,
            "skin_excess_degree_hours": 0.499547,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "standing",
          "feasible": true,
          "objective_value": 0.22087594537815128,
          "regret": 2.208759,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 33.54298,
            "peak_skin_temperature_c": 35.0019,
            "peak_core_temperature_c": 36.9671,
            "skin_exceedance_fraction": 0.000396,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.16181,
            "mean_core_cooling_c": 0.06758,
            "skin_excess_degree_hours": 1e-06,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "reference",
          "feasible": false,
          "objective_value": 0.0,
          "regret": -2.077744,
          "constraint_violation": 1.786188,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.57204,
            "peak_skin_temperature_c": 36.3761,
            "peak_core_temperature_c": 37.5471,
            "skin_exceedance_fraction": 0.825176,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": -0.05429,
            "mean_core_cooling_c": -0.01444,
            "skin_excess_degree_hours": 1.393094,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 0.0,
          "regret": -1.327992,
          "constraint_violation": 1.17799,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.39441,
            "peak_skin_temperature_c": 36.1877,
            "peak_core_temperature_c": 37.4519,
            "skin_exceedance_fraction": 0.791461,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": -0.16209,
            "mean_core_cooling_c": -0.03584,
            "skin_excess_degree_hours": 1.088995,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 0.0,
          "regret": -1.174259,
          "constraint_violation": 1.024858,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.34136,
            "peak_skin_temperature_c": 36.1622,
            "peak_core_temperature_c": 37.4436,
            "skin_exceedance_fraction": 0.773642,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": -0.19688,
            "mean_core_cooling_c": -0.04085,
            "skin_excess_degree_hours": 1.012429,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 0.0,
          "regret": -2.208759,
          "constraint_violation": 1.7232,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.54977,
            "peak_skin_temperature_c": 36.3609,
            "peak_core_temperature_c": 37.5292,
            "skin_exceedance_fraction": 0.819755,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 0.02295,
            "mean_core_cooling_c": 0.00427,
            "skin_excess_degree_hours": 1.3616,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "standing",
          "feasible": true,
          "objective_value": 0.0,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 34.80467,
            "peak_skin_temperature_c": 35.9948,
            "peak_core_temperature_c": 37.1352,
            "skin_exceedance_fraction": 0.502836,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": -0.09988,
            "mean_core_cooling_c": -0.01104,
            "skin_excess_degree_hours": 0.468831,
            "core_excess_degree_hours": 0.0
          }
        }
      ],
      "max_regret": {
        "canyon": 2.208759,
        "legacy": 1.327992,
        "shaded": 1.174259,
        "baseline": 9.003601,
        "standing": 0.0,
        "reference": 2.077744
      },
      "feasible_everywhere": {
        "canyon": true,
        "legacy": false,
        "shaded": false,
        "baseline": true,
        "standing": false,
        "reference": false
      },
      "worst_violation": {
        "canyon": 0.0,
        "legacy": 0.683124,
        "shaded": 0.805632,
        "baseline": 0.0,
        "standing": 1.786188,
        "reference": 0.096234
      },
      "robust_design": "canyon",
      "robust_basis": "feasible_everywhere",
      "simulation_count": 105
    },
    "conclusions": [
      "Verdict 'feasible' in all 5 completed variants.",
      "Best solar_reflectance depends on the assumptions: 0.300 (standing) to 0.600 (canyon), 44% of its search range.",
      "Best infrared_emissivity is stable across variants: 0.500–0.500 (0% of its search range).",
      "Increasing infrared_emissivity raises skin_excess_degree_hours in canyon but lowers it in reference, legacy, shaded, standing: the direction of the material recommendation for infrared_emissivity is assumption-dependent.",
      "solar_reflectance ≥ 0.640 meets the map constraints in all variants (most demanding of the per-variant readings).",
      "infrared_emissivity ≥ 0.500 meets the map constraints in all variants (most demanding of the per-variant readings).",
      "Robust design: 'canyon' (solar_reflectance = 0.600, infrared_emissivity = 0.500) is feasible in every variant with the smallest worst-case regret (2.21 objective-scale units)."
    ],
    "warnings": [
      "requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors",
      "objective is material_demand: regret compares material demand only; the physics enters through feasibility"
    ],
    "model_version": "0.11.0",
    "elapsed_seconds": 5.965
  }
}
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

### File: `backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/result.json`
```json
{
  "id": "aa4b4892-a712-4ee3-b4fd-11029c691eb1",
  "name": "S17-U1 Guangzhou Aug degree-hours",
  "status": "completed",
  "stage": "completed",
  "progress": 100,
  "variant_count": 5,
  "error_message": null,
  "created_at": "2026-11-30T05:16:38.130106Z",
  "updated_at": "2026-11-30T05:21:12.170038Z",
  "started_at": "2026-11-30T05:16:38.123414Z",
  "completed_at": "2026-11-30T05:21:12.170038Z",
  "cancel_requested_at": null,
  "request": {
    "name": "S17-U1 Guangzhou Aug degree-hours",
    "base": {
      "name": "S17-U1 Guangzhou Aug degree-hours",
      "city_id": "guangzhou",
      "year": 2023,
      "months": [
        8
      ],
      "sample_days_per_month": 3,
      "local_start_hour": 12,
      "duration_minutes": 120,
      "output_interval_minutes": 5,
      "skin_threshold_c": 35.0,
      "core_threshold_c": 38.0,
      "person": {
        "met": 2.6,
        "body_surface_area_m2": 1.8,
        "body_mass_kg": 70.0,
        "initial_core_temperature_c": 36.8,
        "initial_skin_temperature_c": 33.7,
        "position": "standing",
        "walking_speed_m_s": 0.0
      },
      "control_material": {
        "name": "Conventional clothing",
        "clothing_insulation_clo": 0.5,
        "evaporative_resistance_m2pa_w": null,
        "clothing_area_factor": null,
        "solar_reflectance": 0.3,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.9,
        "infrared_emissivity_window": null,
        "infrared_emissivity_ground_facing": null,
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "absorbed_solar_to_body_fraction": 0.35,
        "material_version_id": null,
        "source_type": null,
        "source_reference": null,
        "parameter_sources": null
      },
      "base_material": {
        "name": "RC candidate",
        "clothing_insulation_clo": 0.4,
        "evaporative_resistance_m2pa_w": null,
        "clothing_area_factor": null,
        "solar_reflectance": 0.9,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.95,
        "infrared_emissivity_window": null,
        "infrared_emissivity_ground_facing": null,
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "absorbed_solar_to_body_fraction": 0.35,
        "material_version_id": null,
        "source_type": null,
        "source_reference": null,
        "parameter_sources": null
      },
      "environment_assumptions": {
        "mean_radiant_temperature_method": "ground_energy_balance",
        "solar_mrt_gain_k_per_w_m2": 0.012,
        "solar_mrt_gain_cap_k": 15.0,
        "sky_temperature_method": "brutsaert_cloud",
        "sky_offset_base_k": 5.0,
        "sky_offset_humidity_range_k": 10.0,
        "fixed_sky_offset_k": 15.0,
        "sky_view_factor": 0.5,
        "wind_speed_scaling_factor": 1.0,
        "ground_albedo": 0.2,
        "radiation_time_convention": "instantaneous_linear",
        "ground_emissivity": 0.95,
        "ground_soil_conductance_w_m2k": 15.0,
        "zone_view_separation": 0.5
      },
      "variables": [
        {
          "name": "solar_reflectance",
          "lower": 0.3,
          "upper": 0.98,
          "demand_direction": null,
          "demand_weight": 1.0
        },
        {
          "name": "infrared_emissivity",
          "lower": 0.5,
          "upper": 0.99,
          "demand_direction": null,
          "demand_weight": 1.0
        }
      ],
      "objective": {
        "metric": "skin_excess_degree_hours",
        "sense": "minimize"
      },
      "constraints": [
        {
          "metric": "peak_core_temperature_c",
          "operator": "<=",
          "threshold": 38.0,
          "scale": null
        }
      ],
      "algorithm": "differential_evolution",
      "population_multiplier": 10,
      "max_generations": 30,
      "seed": 42,
      "secondary_demand_weight": 0.001,
      "convergence_tolerance": 0.0001,
      "requirement_map": {
        "x_variable": "solar_reflectance",
        "y_variable": "infrared_emissivity",
        "resolution": 11
      },
      "initialization": "latinhypercube",
      "surrogate_model_id": null,
      "surrogate_candidate_count": 1024,
      "surrogate_init_fraction": 0.5
    },
    "variants": [
      {
        "key": "reference",
        "label": "As requested (reference)",
        "environment_overrides": {},
        "person_overrides": {}
      },
      {
        "key": "legacy",
        "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
        "environment_overrides": {
          "sky_temperature_method": "humidity_offset",
          "mean_radiant_temperature_method": "air_plus_solar_linear"
        },
        "person_overrides": {}
      },
      {
        "key": "shaded",
        "label": "Shaded surroundings (T_surround = T_air)",
        "environment_overrides": {
          "mean_radiant_temperature_method": "equal_to_air"
        },
        "person_overrides": {}
      },
      {
        "key": "canyon",
        "label": "Street-canyon proxy (sky view factor 0.3)",
        "environment_overrides": {
          "sky_view_factor": 0.3
        },
        "person_overrides": {}
      },
      {
        "key": "standing",
        "label": "Standing still (ISO 8996 light activity)",
        "environment_overrides": {},
        "person_overrides": {
          "met": 1.4,
          "walking_speed_m_s": 0.0
        }
      }
    ],
    "stability_tolerance_fraction": 0.1,
    "cross_evaluate": true
  },
  "children": [
    {
      "optimization_id": "ff4a8fe9-e313-4ca0-ada5-962c619fa8f4",
      "variant_key": "reference",
      "label": "As requested (reference)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 742,
      "verdict": "infeasible"
    },
    {
      "optimization_id": "3559e374-7873-44b2-afd5-12d8c1785bc4",
      "variant_key": "legacy",
      "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 741,
      "verdict": "feasible"
    },
    {
      "optimization_id": "5e9d919d-f24d-43c0-8ee8-08f2ff8fd4b2",
      "variant_key": "shaded",
      "label": "Shaded surroundings (T_surround = T_air)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 738,
      "verdict": "feasible"
    },
    {
      "optimization_id": "d8ffb727-b4c2-4b9a-bf63-52c9f8f03bcd",
      "variant_key": "canyon",
      "label": "Street-canyon proxy (sky view factor 0.3)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 701,
      "verdict": "infeasible"
    },
    {
      "optimization_id": "93b40f65-13d1-49b7-83ad-d1375f9a6a47",
      "variant_key": "standing",
      "label": "Standing still (ISO 8996 light activity)",
      "status": "completed",
      "stage": "completed",
      "progress": 100,
      "evaluation_count": 741,
      "verdict": "feasible"
    }
  ],
  "result": {
    "objective_metric": "skin_excess_degree_hours",
    "objective_sense": "minimize",
    "outcomes": [
      {
        "key": "reference",
        "label": "As requested (reference)",
        "optimization_id": "ff4a8fe9-e313-4ca0-ada5-962c619fa8f4",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.5
        },
        "best_objective": 2.599091,
        "best_feasible": false,
        "best_material_demand": 0.5,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.26454,
          "peak_skin_temperature_c": 37.1554,
          "peak_core_temperature_c": 38.3354,
          "skin_exceedance_fraction": 0.941723,
          "core_exceedance_fraction": 0.118456,
          "mean_skin_cooling_c": 1.60354,
          "mean_core_cooling_c": 1.16782,
          "skin_excess_degree_hours": 2.599091,
          "core_excess_degree_hours": 0.040999
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 4,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cefdfd8d4796"
      },
      {
        "key": "legacy",
        "label": "Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
        "optimization_id": "3559e374-7873-44b2-afd5-12d8c1785bc4",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.99
        },
        "best_objective": 2.126385,
        "best_feasible": true,
        "best_material_demand": 1.0,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.02163,
          "peak_skin_temperature_c": 36.7782,
          "peak_core_temperature_c": 37.9969,
          "skin_exceedance_fraction": 0.931436,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 1.53443,
          "mean_core_cooling_c": 1.06667,
          "skin_excess_degree_hours": 2.126385,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.98,
        "required_y": 0.99,
        "warning_count": 3,
        "environment_label": "air_plus_solar_linear / humidity_offset, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "11af93da5f589d89b6bb51fe23d7ecdae3caf3c8bba0c262b92089ade126795b"
      },
      {
        "key": "shaded",
        "label": "Shaded surroundings (T_surround = T_air)",
        "optimization_id": "5e9d919d-f24d-43c0-8ee8-08f2ff8fd4b2",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.99
        },
        "best_objective": 2.045011,
        "best_feasible": true,
        "best_material_demand": 1.0,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 35.97884,
          "peak_skin_temperature_c": 36.6685,
          "peak_core_temperature_c": 37.8958,
          "skin_exceedance_fraction": 0.928484,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 1.538,
          "mean_core_cooling_c": 1.06288,
          "skin_excess_degree_hours": 2.045011,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.98,
        "required_y": 0.5,
        "warning_count": 3,
        "environment_label": "equal_to_air / brutsaert_cloud, F_sky 0.5; 2.6 met, 0 m/s",
        "parameter_fingerprint": "d5d8245d80c8e463a8112a95821e607296bca8647ab935c1a9f0cb30a7c9fd58"
      },
      {
        "key": "canyon",
        "label": "Street-canyon proxy (sky view factor 0.3)",
        "optimization_id": "d8ffb727-b4c2-4b9a-bf63-52c9f8f03bcd",
        "status": "completed",
        "verdict": "infeasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.5
        },
        "best_objective": 2.781653,
        "best_feasible": false,
        "best_material_demand": 0.5,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 36.35826,
          "peak_skin_temperature_c": 37.3285,
          "peak_core_temperature_c": 38.4931,
          "skin_exceedance_fraction": 0.946084,
          "core_exceedance_fraction": 0.193704,
          "mean_skin_cooling_c": 1.54728,
          "mean_core_cooling_c": 1.13493,
          "skin_excess_degree_hours": 2.781653,
          "core_excess_degree_hours": 0.082119
        },
        "required_x": null,
        "required_y": null,
        "warning_count": 4,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.3; 2.6 met, 0 m/s",
        "parameter_fingerprint": "575b89683fd7575b404b56d8b0cc9b916778353ab257e1e0a762efa9cb6d4c87"
      },
      {
        "key": "standing",
        "label": "Standing still (ISO 8996 light activity)",
        "optimization_id": "93b40f65-13d1-49b7-83ad-d1375f9a6a47",
        "status": "completed",
        "verdict": "feasible",
        "best_parameters": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.5
        },
        "best_objective": 1.064565,
        "best_feasible": true,
        "best_material_demand": 0.5,
        "best_metrics": {
          "sample_count": 3,
          "mean_skin_temperature_c": 35.4813,
          "peak_skin_temperature_c": 35.8137,
          "peak_core_temperature_c": 37.1331,
          "skin_exceedance_fraction": 0.908593,
          "core_exceedance_fraction": 0.0,
          "mean_skin_cooling_c": 1.28449,
          "mean_core_cooling_c": 0.46087,
          "skin_excess_degree_hours": 1.064565,
          "core_excess_degree_hours": 0.0
        },
        "required_x": 0.436,
        "required_y": 0.5,
        "warning_count": 5,
        "environment_label": "ground_energy_balance / brutsaert_cloud, F_sky 0.5; 1.4 met, 0 m/s",
        "parameter_fingerprint": "38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cefdfd8d4796"
      }
    ],
    "completed_variant_count": 5,
    "verdicts": {
      "canyon": "infeasible",
      "legacy": "feasible",
      "shaded": "feasible",
      "standing": "feasible",
      "reference": "infeasible"
    },
    "verdict_consistent": false,
    "parameters": [
      {
        "name": "solar_reflectance",
        "lower": 0.3,
        "upper": 0.98,
        "values": {
          "canyon": 0.98,
          "legacy": 0.98,
          "shaded": 0.98,
          "standing": 0.98,
          "reference": 0.98
        },
        "minimum": 0.98,
        "maximum": 0.98,
        "relative_spread": 0.0,
        "stable": true,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "canyon": -1,
          "legacy": -1,
          "shaded": -1,
          "standing": -1,
          "reference": -1
        },
        "direction": "consistent"
      },
      {
        "name": "infrared_emissivity",
        "lower": 0.5,
        "upper": 0.99,
        "values": {
          "canyon": 0.5,
          "legacy": 0.99,
          "shaded": 0.99,
          "standing": 0.5,
          "reference": 0.5
        },
        "minimum": 0.5,
        "maximum": 0.99,
        "relative_spread": 1.0,
        "stable": false,
        "effect_metric": "skin_excess_degree_hours",
        "effect_signs": {
          "canyon": 1,
          "legacy": -1,
          "shaded": -1,
          "standing": 1,
          "reference": 1
        },
        "direction": "mixed"
      }
    ],
    "requirements": [
      {
        "axis": "x",
        "variable": "solar_reflectance",
        "demand_direction": "increasing",
        "per_variant": {
          "canyon": null,
          "legacy": 0.98,
          "shaded": 0.98,
          "standing": 0.436,
          "reference": null
        },
        "envelope": 0.98,
        "unreachable_in": [
          "canyon",
          "reference"
        ]
      },
      {
        "axis": "y",
        "variable": "infrared_emissivity",
        "demand_direction": "increasing",
        "per_variant": {
          "canyon": null,
          "legacy": 0.99,
          "shaded": 0.5,
          "standing": 0.5,
          "reference": null
        },
        "envelope": 0.99,
        "unreachable_in": [
          "canyon",
          "reference"
        ]
      }
    ],
    "cross_evaluation": {
      "objective_metric": "skin_excess_degree_hours",
      "objective_scale": 0.5,
      "designs": [
        "baseline",
        "reference",
        "legacy",
        "shaded",
        "canyon",
        "standing"
      ],
      "variants": [
        "reference",
        "legacy",
        "shaded",
        "canyon",
        "standing"
      ],
      "design_parameters": {
        "canyon": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.5
        },
        "legacy": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.99
        },
        "shaded": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.99
        },
        "baseline": {
          "solar_reflectance": 0.9,
          "infrared_emissivity": 0.95
        },
        "standing": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.5
        },
        "reference": {
          "solar_reflectance": 0.98,
          "infrared_emissivity": 0.5
        }
      },
      "cells": [
        {
          "design": "baseline",
          "variant": "reference",
          "feasible": false,
          "objective_value": 3.130694,
          "regret": 1.063206,
          "constraint_violation": 0.7497,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.537,
            "peak_skin_temperature_c": 37.6003,
            "peak_core_temperature_c": 38.7497,
            "skin_exceedance_fraction": 0.955001,
            "core_exceedance_fraction": 0.293219,
            "mean_skin_cooling_c": 1.33108,
            "mean_core_cooling_c": 0.98493,
            "skin_excess_degree_hours": 3.130694,
            "core_excess_degree_hours": 0.188268
          }
        },
        {
          "design": "baseline",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 2.446027,
          "regret": 0.639284,
          "constraint_violation": 0.2249,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.18653,
            "peak_skin_temperature_c": 37.0283,
            "peak_core_temperature_c": 38.2249,
            "skin_exceedance_fraction": 0.939176,
            "core_exceedance_fraction": 0.091048,
            "mean_skin_cooling_c": 1.36953,
            "mean_core_cooling_c": 0.97997,
            "skin_excess_degree_hours": 2.446027,
            "core_excess_degree_hours": 0.021196
          }
        },
        {
          "design": "baseline",
          "variant": "shaded",
          "feasible": false,
          "objective_value": 2.363469,
          "regret": 0.636916,
          "constraint_violation": 0.125,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.14358,
            "peak_skin_temperature_c": 36.9205,
            "peak_core_temperature_c": 38.125,
            "skin_exceedance_fraction": 0.936517,
            "core_exceedance_fraction": 0.057003,
            "mean_skin_cooling_c": 1.37325,
            "mean_core_cooling_c": 0.97729,
            "skin_excess_degree_hours": 2.363469,
            "core_excess_degree_hours": 0.007251
          }
        },
        {
          "design": "baseline",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 3.431375,
          "regret": 1.299444,
          "constraint_violation": 1.012,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.68973,
            "peak_skin_temperature_c": 37.8863,
            "peak_core_temperature_c": 39.012,
            "skin_exceedance_fraction": 0.960062,
            "core_exceedance_fraction": 0.38987,
            "mean_skin_cooling_c": 1.21582,
            "mean_core_cooling_c": 0.90562,
            "skin_excess_degree_hours": 3.431375,
            "core_excess_degree_hours": 0.311319
          }
        },
        {
          "design": "baseline",
          "variant": "standing",
          "feasible": true,
          "objective_value": 1.517814,
          "regret": 0.906498,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.72219,
            "peak_skin_temperature_c": 36.0768,
            "peak_core_temperature_c": 37.2037,
            "skin_exceedance_fraction": 0.935975,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.0436,
            "mean_core_cooling_c": 0.4136,
            "skin_excess_degree_hours": 1.517814,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "reference",
          "feasible": false,
          "objective_value": 2.599091,
          "regret": 0.0,
          "constraint_violation": 0.3354,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.26454,
            "peak_skin_temperature_c": 37.1554,
            "peak_core_temperature_c": 38.3354,
            "skin_exceedance_fraction": 0.941723,
            "core_exceedance_fraction": 0.118456,
            "mean_skin_cooling_c": 1.60354,
            "mean_core_cooling_c": 1.16782,
            "skin_excess_degree_hours": 2.599091,
            "core_excess_degree_hours": 0.040999
          }
        },
        {
          "design": "reference",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 2.198649,
          "regret": 0.144528,
          "constraint_violation": 0.0379,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.05807,
            "peak_skin_temperature_c": 36.8289,
            "peak_core_temperature_c": 38.0379,
            "skin_exceedance_fraction": 0.932042,
            "core_exceedance_fraction": 0.018773,
            "mean_skin_cooling_c": 1.49798,
            "mean_core_cooling_c": 1.05083,
            "skin_excess_degree_hours": 2.198649,
            "core_excess_degree_hours": 0.000714
          }
        },
        {
          "design": "reference",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 2.153496,
          "regret": 0.21697,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.03438,
            "peak_skin_temperature_c": 36.7674,
            "peak_core_temperature_c": 37.9813,
            "skin_exceedance_fraction": 0.930455,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.48246,
            "mean_core_cooling_c": 1.03573,
            "skin_excess_degree_hours": 2.153496,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "reference",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 2.781653,
          "regret": 0.0,
          "constraint_violation": 0.4931,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.35826,
            "peak_skin_temperature_c": 37.3285,
            "peak_core_temperature_c": 38.4931,
            "skin_exceedance_fraction": 0.946084,
            "core_exceedance_fraction": 0.193704,
            "mean_skin_cooling_c": 1.54728,
            "mean_core_cooling_c": 1.13493,
            "skin_excess_degree_hours": 2.781653,
            "core_excess_degree_hours": 0.082119
          }
        },
        {
          "design": "reference",
          "variant": "standing",
          "feasible": true,
          "objective_value": 1.064565,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.4813,
            "peak_skin_temperature_c": 35.8137,
            "peak_core_temperature_c": 37.1331,
            "skin_exceedance_fraction": 0.908593,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.28449,
            "mean_core_cooling_c": 0.46087,
            "skin_excess_degree_hours": 1.064565,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "reference",
          "feasible": false,
          "objective_value": 2.854895,
          "regret": 0.511608,
          "constraint_violation": 0.5342,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.3963,
            "peak_skin_temperature_c": 37.3659,
            "peak_core_temperature_c": 38.5342,
            "skin_exceedance_fraction": 0.948745,
            "core_exceedance_fraction": 0.218768,
            "mean_skin_cooling_c": 1.47178,
            "mean_core_cooling_c": 1.08146,
            "skin_excess_degree_hours": 2.854895,
            "core_excess_degree_hours": 0.099585
          }
        },
        {
          "design": "legacy",
          "variant": "legacy",
          "feasible": true,
          "objective_value": 2.126385,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.02163,
            "peak_skin_temperature_c": 36.7782,
            "peak_core_temperature_c": 37.9969,
            "skin_exceedance_fraction": 0.931436,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.53443,
            "mean_core_cooling_c": 1.06667,
            "skin_excess_degree_hours": 2.126385,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 2.045011,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.97884,
            "peak_skin_temperature_c": 36.6685,
            "peak_core_temperature_c": 37.8958,
            "skin_exceedance_fraction": 0.928484,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.538,
            "mean_core_cooling_c": 1.06288,
            "skin_excess_degree_hours": 2.045011,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "legacy",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 3.194159,
          "regret": 0.825012,
          "constraint_violation": 0.824,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.56929,
            "peak_skin_temperature_c": 37.6827,
            "peak_core_temperature_c": 38.824,
            "skin_exceedance_fraction": 0.956376,
            "core_exceedance_fraction": 0.306587,
            "mean_skin_cooling_c": 1.33626,
            "mean_core_cooling_c": 0.99073,
            "skin_excess_degree_hours": 3.194159,
            "core_excess_degree_hours": 0.215382
          }
        },
        {
          "design": "legacy",
          "variant": "standing",
          "feasible": true,
          "objective_value": 1.295624,
          "regret": 0.462118,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.60529,
            "peak_skin_temperature_c": 35.9517,
            "peak_core_temperature_c": 37.168,
            "skin_exceedance_fraction": 0.925559,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.1605,
            "mean_core_cooling_c": 0.43771,
            "skin_excess_degree_hours": 1.295624,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "reference",
          "feasible": false,
          "objective_value": 2.854895,
          "regret": 0.511608,
          "constraint_violation": 0.5342,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.3963,
            "peak_skin_temperature_c": 37.3659,
            "peak_core_temperature_c": 38.5342,
            "skin_exceedance_fraction": 0.948745,
            "core_exceedance_fraction": 0.218768,
            "mean_skin_cooling_c": 1.47178,
            "mean_core_cooling_c": 1.08146,
            "skin_excess_degree_hours": 2.854895,
            "core_excess_degree_hours": 0.099585
          }
        },
        {
          "design": "shaded",
          "variant": "legacy",
          "feasible": true,
          "objective_value": 2.126385,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.02163,
            "peak_skin_temperature_c": 36.7782,
            "peak_core_temperature_c": 37.9969,
            "skin_exceedance_fraction": 0.931436,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.53443,
            "mean_core_cooling_c": 1.06667,
            "skin_excess_degree_hours": 2.126385,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 2.045011,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.97884,
            "peak_skin_temperature_c": 36.6685,
            "peak_core_temperature_c": 37.8958,
            "skin_exceedance_fraction": 0.928484,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.538,
            "mean_core_cooling_c": 1.06288,
            "skin_excess_degree_hours": 2.045011,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "shaded",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 3.194159,
          "regret": 0.825012,
          "constraint_violation": 0.824,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.56929,
            "peak_skin_temperature_c": 37.6827,
            "peak_core_temperature_c": 38.824,
            "skin_exceedance_fraction": 0.956376,
            "core_exceedance_fraction": 0.306587,
            "mean_skin_cooling_c": 1.33626,
            "mean_core_cooling_c": 0.99073,
            "skin_excess_degree_hours": 3.194159,
            "core_excess_degree_hours": 0.215382
          }
        },
        {
          "design": "shaded",
          "variant": "standing",
          "feasible": true,
          "objective_value": 1.295624,
          "regret": 0.462118,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.60529,
            "peak_skin_temperature_c": 35.9517,
            "peak_core_temperature_c": 37.168,
            "skin_exceedance_fraction": 0.925559,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.1605,
            "mean_core_cooling_c": 0.43771,
            "skin_excess_degree_hours": 1.295624,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "reference",
          "feasible": false,
          "objective_value": 2.599091,
          "regret": 0.0,
          "constraint_violation": 0.3354,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.26454,
            "peak_skin_temperature_c": 37.1554,
            "peak_core_temperature_c": 38.3354,
            "skin_exceedance_fraction": 0.941723,
            "core_exceedance_fraction": 0.118456,
            "mean_skin_cooling_c": 1.60354,
            "mean_core_cooling_c": 1.16782,
            "skin_excess_degree_hours": 2.599091,
            "core_excess_degree_hours": 0.040999
          }
        },
        {
          "design": "canyon",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 2.198649,
          "regret": 0.144528,
          "constraint_violation": 0.0379,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.05807,
            "peak_skin_temperature_c": 36.8289,
            "peak_core_temperature_c": 38.0379,
            "skin_exceedance_fraction": 0.932042,
            "core_exceedance_fraction": 0.018773,
            "mean_skin_cooling_c": 1.49798,
            "mean_core_cooling_c": 1.05083,
            "skin_excess_degree_hours": 2.198649,
            "core_excess_degree_hours": 0.000714
          }
        },
        {
          "design": "canyon",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 2.153496,
          "regret": 0.21697,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.03438,
            "peak_skin_temperature_c": 36.7674,
            "peak_core_temperature_c": 37.9813,
            "skin_exceedance_fraction": 0.930455,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.48246,
            "mean_core_cooling_c": 1.03573,
            "skin_excess_degree_hours": 2.153496,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "canyon",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 2.781653,
          "regret": 0.0,
          "constraint_violation": 0.4931,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.35826,
            "peak_skin_temperature_c": 37.3285,
            "peak_core_temperature_c": 38.4931,
            "skin_exceedance_fraction": 0.946084,
            "core_exceedance_fraction": 0.193704,
            "mean_skin_cooling_c": 1.54728,
            "mean_core_cooling_c": 1.13493,
            "skin_excess_degree_hours": 2.781653,
            "core_excess_degree_hours": 0.082119
          }
        },
        {
          "design": "canyon",
          "variant": "standing",
          "feasible": true,
          "objective_value": 1.064565,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.4813,
            "peak_skin_temperature_c": 35.8137,
            "peak_core_temperature_c": 37.1331,
            "skin_exceedance_fraction": 0.908593,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.28449,
            "mean_core_cooling_c": 0.46087,
            "skin_excess_degree_hours": 1.064565,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "reference",
          "feasible": false,
          "objective_value": 2.599091,
          "regret": 0.0,
          "constraint_violation": 0.3354,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.26454,
            "peak_skin_temperature_c": 37.1554,
            "peak_core_temperature_c": 38.3354,
            "skin_exceedance_fraction": 0.941723,
            "core_exceedance_fraction": 0.118456,
            "mean_skin_cooling_c": 1.60354,
            "mean_core_cooling_c": 1.16782,
            "skin_excess_degree_hours": 2.599091,
            "core_excess_degree_hours": 0.040999
          }
        },
        {
          "design": "standing",
          "variant": "legacy",
          "feasible": false,
          "objective_value": 2.198649,
          "regret": 0.144528,
          "constraint_violation": 0.0379,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.05807,
            "peak_skin_temperature_c": 36.8289,
            "peak_core_temperature_c": 38.0379,
            "skin_exceedance_fraction": 0.932042,
            "core_exceedance_fraction": 0.018773,
            "mean_skin_cooling_c": 1.49798,
            "mean_core_cooling_c": 1.05083,
            "skin_excess_degree_hours": 2.198649,
            "core_excess_degree_hours": 0.000714
          }
        },
        {
          "design": "standing",
          "variant": "shaded",
          "feasible": true,
          "objective_value": 2.153496,
          "regret": 0.21697,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.03438,
            "peak_skin_temperature_c": 36.7674,
            "peak_core_temperature_c": 37.9813,
            "skin_exceedance_fraction": 0.930455,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.48246,
            "mean_core_cooling_c": 1.03573,
            "skin_excess_degree_hours": 2.153496,
            "core_excess_degree_hours": 0.0
          }
        },
        {
          "design": "standing",
          "variant": "canyon",
          "feasible": false,
          "objective_value": 2.781653,
          "regret": 0.0,
          "constraint_violation": 0.4931,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 36.35826,
            "peak_skin_temperature_c": 37.3285,
            "peak_core_temperature_c": 38.4931,
            "skin_exceedance_fraction": 0.946084,
            "core_exceedance_fraction": 0.193704,
            "mean_skin_cooling_c": 1.54728,
            "mean_core_cooling_c": 1.13493,
            "skin_excess_degree_hours": 2.781653,
            "core_excess_degree_hours": 0.082119
          }
        },
        {
          "design": "standing",
          "variant": "standing",
          "feasible": true,
          "objective_value": 1.064565,
          "regret": 0.0,
          "constraint_violation": 0.0,
          "metrics": {
            "sample_count": 3,
            "mean_skin_temperature_c": 35.4813,
            "peak_skin_temperature_c": 35.8137,
            "peak_core_temperature_c": 37.1331,
            "skin_exceedance_fraction": 0.908593,
            "core_exceedance_fraction": 0.0,
            "mean_skin_cooling_c": 1.28449,
            "mean_core_cooling_c": 0.46087,
            "skin_excess_degree_hours": 1.064565,
            "core_excess_degree_hours": 0.0
          }
        }
      ],
      "max_regret": {
        "canyon": 0.21697,
        "legacy": 0.825012,
        "shaded": 0.825012,
        "baseline": 1.299444,
        "standing": 0.21697,
        "reference": 0.21697
      },
      "feasible_everywhere": {
        "canyon": false,
        "legacy": false,
        "shaded": false,
        "baseline": false,
        "standing": false,
        "reference": false
      },
      "worst_violation": {
        "canyon": 0.4931,
        "legacy": 0.824,
        "shaded": 0.824,
        "baseline": 1.012,
        "standing": 0.4931,
        "reference": 0.4931
      },
      "robust_design": "reference",
      "robust_basis": "least_violation",
      "simulation_count": 60
    },
    "conclusions": [
      "The verdict depends on the assumptions: feasible in legacy, shaded, standing; infeasible in reference, canyon.",
      "Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).",
      "Best infrared_emissivity depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.",
      "Increasing infrared_emissivity raises skin_excess_degree_hours in reference, canyon, standing but lowers it in legacy, shaded: the direction of the material recommendation for infrared_emissivity is assumption-dependent.",
      "solar_reflectance ≥ 0.980 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.",
      "infrared_emissivity ≥ 0.990 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.",
      "No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity = 0.500) has the smallest worst-case constraint violation (0.493)."
    ],
    "warnings": [
      "requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors"
    ],
    "model_version": "0.11.0",
    "elapsed_seconds": 2.624
  }
}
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

### File: `backend/docs/acceptance/stage-8-observability/resume-benchmark.json`
```json
{
  "recorded_at": "2026-11-19T17:17:55.628429+08:00",
  "crash_after_month": 4,
  "full_run_seconds": 0.434,
  "resumed_run_seconds": 0.374,
  "months_restored": 4,
  "months_computed": 8,
  "weather_fetches_full": 12,
  "weather_fetches_resumed": 8,
  "resumed_equals_full": true
}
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

### File: `backend/docs/decisions/0001-body-surface-area.md`
```markdown
# ADR 0001: body_surface_area_m2 is currently informational — RESOLVED (Stage 3)

Finding (Stage 2): heat capacities were fixed per m^2 (245 + 35 kJ/(m^2 K)), so
`PersonInput.body_surface_area_m2` had no effect and the lumped value was
about 2x the Gagge two-node value for 70 kg / 1.8 m^2.

Resolution (Stage 3, PR-1): `PersonInput.body_mass_kg` (default 70) added.
C_core = m c_p (1 - alpha) / A_D, C_skin = m c_p alpha / A_D with
c_p = 3490 J/(kg K) and alpha = 0.1 (Gagge 1986). Default person gives
135.7 kJ/(m^2 K), matching the reference model. alpha is kept constant
(Gagge varies it with skin blood flow) so node capacities are state-independent
and the energy diagnostics stay exact. `test_body_surface_area_participates`
xfail removed; both fields are now covered by test_parameter_participation.
```

### File: `backend/docs/decisions/0002-gagge-controllers.md`
```markdown
# ADR 0002: adopt the Gagge (1986) thermoregulatory controllers

Context: the prototype used separate linear gains for sweating and skin blood
flow (170/200 g/(h m^2 K), 75/20 kg/(h m^2 K)) marked `assumed`. A transient
comparison with the reference cannot separate controller differences from
clothing/radiation differences while these remain arbitrary.

Decision: use the controllers of Gagge, Fobelets & Berglund (1986) as
implemented in the ASHRAE 55 SET reference procedure:
- m_rsw = 170 * WSIG_body * exp(WSIG_sk / 10.7), <= 500 g/(h m^2)
- SKBF  = (6.3 + 120 * WSIG_cr) / (1 + 0.5 * CSIG_sk), clamped [0.5, 90]
- w     = min(0.06 + 0.94 E_rsw / E_max, w_max), w_max = 0.59 v^-0.08 (clothed)
- M_shiv = 19.4 * CSIG_sk * CSIG_cr
All constants are `literature`. The platform's contribution is the clothing
optical/radiative model, not thermoregulation.

Known difference kept: when w is capped, the reference sets
E_skin = (0.06 + w_max) E_max; the prototype uses E_skin = w_max E_max.
```

### File: `backend/docs/decisions/0003-clothing-surface-balance.md`
```markdown
# ADR 0003: explicit clothing surface temperature; solar stays on the skin node

Decision: solve (T_sk - T_cl)/R_cl = f_cl [h_c (T_cl - T_a) + eps sigma (T_cl^4 - T_env^4)]
each evaluation (Newton, monotone). f_cl = material value or 1 + 0.15 clo, and
also enters Re,a = 1/(LR f_cl h_c). The `assumed` linearised h_r is removed.
T_cl is exported (`clothing_surface_temperature_c`) because it governs the net
sky radiation of a radiative-cooling garment.

Kept simplification: absorbed solar is still deposited on the skin via
`absorbed_solar_to_body_fraction` and does not enter the surface balance.
Moving it to the surface would remove a MaterialInput field and a DB column
and requires spectral data; scheduled for Stage 4. Recorded in
`assumptions_applied` of every result.

Effective radiation area (added after the first Stage 3 benchmark run): the
surface balance and both longwave terms are scaled by A_r/A_D = 0.73
(Fanger 1970, standing). Without it the prototype exchanged ~37 % more
longwave radiation than the reference, which appeared as a +0.30 K core bias
after 60 min in the default benchmark scenario (T_mrt = 45 C > T_cl).
```

### File: `backend/docs/decisions/0004-material-library-provenance.md`
```markdown
# ADR 0004: material library references are resolved server-side and verified

Context: `MaterialInput.material_version_id` existed since Stage 2 but had no
effect; any client could claim a version while sending different numbers.

Decision (Stage 4, PR-4):
- Resolution happens once at the API boundary (`services/material_resolution`).
  Omitted physical fields are hydrated from the immutable version; supplied
  fields must match (rel/abs 1e-9) or the request fails with
  `MATERIAL_PARAMETER_CONFLICT`. Provenance fields are hydrated when omitted.
- The resolved request is what is persisted; workers never touch the library.
- `simulation_jobs` / `global_batch_jobs` record the version ids (FK, SET NULL)
  so a material version can list the simulations that used it.
- Every stored version must be a valid `MaterialInput`: write bounds and DB
  CHECK constraints now mirror the input schema.

Not changed: physics, `MODEL_PARAMETER_SET_VERSION` (3.0.0), golden fixture.
```

### File: `backend/docs/decisions/0005-solar-on-clothing-surface.md`
```markdown
# ADR 0005: absorbed solar enters the clothing surface balance

Context: since Stage 0 the solar radiation absorbed by the textile was
deposited on the skin node scaled by `absorbed_solar_to_body_fraction` (0.35,
`assumed`). ADR 0003 deferred moving it to the surface to Stage 4; Stage 4
did not do it.

Decision (Stage 5):
- The surface balance gains a source term:
  (T_sk - T_cl)/R_cl + S_abs = f_cl [h_c (T_cl - T_a) + (A_r/A_D) eps sigma (T_cl^4 - T_env^4)],
  S_abs = alpha_sol * I_body per unit A_D. The residual stays strictly
  decreasing and concave, so the Newton solver is unchanged.
- Solar transmitted through the textile (tau_sol * I_body) is deposited on
  the skin node (skin shortwave reflectance neglected; first-order).
- `TimeSeriesPoint.absorbed_solar_w_m2` now means "solar entering the
  clothing-body system" (= S_abs + S_trans). The skin storage equation keeps
  its form, so the energy diagnostics are unchanged.
- `absorbed_solar_to_body_fraction` is DEPRECATED: kept in MaterialInput,
  MaterialVersionCreate and the DB column so stored requests and versions
  keep loading; removed from MATERIAL_PHYSICAL_FIELD_ORDER, the field
  manifest, the participation test and library-conflict verification.
  Provenance keys naming it are still accepted.

Consequence: the share of absorbed solar that reaches the skin is now an
outcome (higher with low wind and dark textiles, lower with high wind), not a
fixed 35 %. Removes one `assumed` model input.
```

### File: `backend/docs/decisions/0006-shortwave-geometry-and-posture.md`
```markdown
# ADR 0006: beam/diffuse split for body-incident shortwave; posture

Context: ERA5 supplies GHI, DNI, DHI. Stages 0-4 used GHI only and applied
the projected area factor f_p (a beam quantity) to it, which is geometrically
inconsistent. A_r/A_D was fixed at the standing value.

Decision (Stage 5):
- I_body = f_p * DNI + 0.5 f_eff F_sky DHI + 0.5 f_eff rho_g GHI
  (ASHRAE 55-2020 Appendix C geometry; measured DHI instead of 0.2 I_dir;
  sky view factor limits the sky-diffuse term; f_bes = 1).
- Fallback without DNI/DHI: I_body = f_p * GHI (legacy). Recorded in
  `assumptions_applied`. `EnvironmentInput` rejects a partial split.
- `EnvironmentAssumptions.ground_albedo` (0.2, assumed) feeds the reflected term.
- `PersonInput.position` in {standing, sitting} selects
  `effective_radiation_area_ratio_{standing,sitting}` (0.73 / 0.70) for both
  longwave exchange and the diffuse shortwave terms. The Gagge reference and
  library receive the same posture.

Not done (Stage 6): f_p as a function of solar altitude and posture
(ASHRAE 55 Table C-1; requires solar position from lat/lon/time, which the
weather series already carries); f_bes < 1 for partial shade; spectral
weighting of rho_sol / eps_IR from uploaded spectra.

MODEL_PARAMETER_SET_VERSION 3.0.0 -> 4.0.0; MODEL_VERSION 0.5.0 -> 0.6.0.
```

### File: `backend/docs/decisions/0007-two-band-longwave-and-requirement-search.md`
```markdown
# ADR 0007: two-band longwave exchange; feasibility-first requirement search

## Context
Stage 9 acceptance runs (docs/acceptance/stage-optimization):
1. Dubai July: the optimum sat at eps = 0.5 (lower bound); with eps in
   [0.05, 0.99], eps = 0.05 lowered peak core by ~0.1 K. A single broadband
   eps cannot represent a selective emitter, and the default
   T_mrt = T_air + min(15, 0.012 GHI) makes the non-sky hemisphere hotter
   than the clothing surface.
2. Guangzhou August: skin_exceedance_fraction stayed 0.93-0.97 over the
   whole design space; the time-fraction metric has no gradient there.
3. Lhasa: 41 % of map cells tied at 0; the reported "best" was the baseline.
4. A 39.5 C objective with tol = 1e-3 converged after one generation.

## Decision
Physics
- MaterialInput.infrared_emissivity is the broadband value Planck-weighted at
  emissivity_reference_temperature (305 K). Optional infrared_emissivity_window
  is eps_W in 8-13 um; eps_N follows from
  F_W eps_W + (1 - F_W) eps_N = eps.
- Selective path: emission and absorption are split into window and
  out-of-window bands. Outside the window the sky is opaque at T_air; inside
  it eps_sky,W is chosen so the broadband sky radiance equals sigma T_sky^4 of
  the configured sky method. Surroundings (1 - F_sky) are blackbodies at T_mrt.
- Gray materials keep the Stage 6 code path: trajectories unchanged.
- Skin emission through tau_IR stays gray (first order).
Search
- New metrics skin/core_excess_degree_hours (exact integral of
  max(0, T - threshold)).
- Constraints normalised by per-metric scales; feasible points always rank
  above infeasible ones; objective normalised against the baseline; DE uses
  tol = 0, atol = convergence_tolerance.
- material_demand objective and tie-breaker; per-variable demand_direction.
- Requirement readings are least-demanding feasible values (no monotonicity
  assumption); backend emits warnings and a sensitivity table.

## Consequences
- MODEL_PARAMETER_SET_VERSION 4.0.0 -> 5.0.0 (four constants);
  MODEL_VERSION 0.7.0 -> 0.8.0. Fingerprint changes; gray trajectories do not.
- Stage 9 checkpoints become non-resumable (model_version differs).
- Results that favour low eps or low eps_N under air_plus_solar_linear must be
  repeated with equal_to_air before being reported (experiment G).

## Not done
Solar spectral weighting (needs ASTM G173), angle-dependent f_p,
sky emissivity from cloud cover, multi-objective search.
```

### File: `backend/docs/decisions/0008-physical-radiant-environment.md`
```markdown
# ADR 0008: physical sky and ground temperatures

## Context
Since Stage 5 the body-incident shortwave (beam, sky diffuse, ground reflected)
is computed explicitly. The legacy rule T_mrt = T_air + min(15 K, 0.012 GHI)
still raises the longwave temperature of the non-sky view with GHI, so the
sun is counted twice and the surroundings act as a hot longwave source.
Stage 10 experiment G was designed to expose the consequence: optimizers
favour low (out-of-window) emissivity in Dubai.

## Decision
New, opt-in methods using ERA5 variables available from Open-Meteo:
- sky_temperature_method = brutsaert_cloud:
  eps = c + (1 - c) 1.24 (e_a[hPa]/T_a[K])^(1/7), T_sky = eps^(1/4) T_a,
  c = ERA5 total cloud cover. Consistent with ADR 0007: overcast -> T_sky = T_air.
- mean_radiant_temperature_method = ground_energy_balance: the non-sky view is
  the ground surface at the root of
  (1 - rho_g) GHI + eps_g sigma T_sky^4 = eps_g sigma T_g^4 + h_g (T_g - T_a) + K (T_g - T_soil),
  h_g = 2.8 + 3.0 v (Watmuff 1977), T_soil = ERA5 0-7 cm layer.
- Extra Open-Meteo variables are requested only when these methods are active;
  default requests, caches and payload hashes are byte-identical.
- Time series record the sky and surroundings temperatures used.

## Consequences
- MODEL_PARAMETER_SET_VERSION 6.0.0 (4 constants), MODEL_VERSION 0.9.0.
  Default trajectories unchanged; fingerprints and checkpoint request hashes change.
- Defaults are NOT switched. Switching is a Stage 12 decision gated by experiment K.

## Limitations
- Steady ground balance: no thermal inertia beyond the 0-7 cm layer, so the
  afternoon peak is reached too early and the evening ground is too cool.
- K (surface-soil conductance) is assumed; experiment K4 quantifies its effect.
- Horizontal open ground only; walls, shading and urban canyons are not modelled.
- Using ERA5 total cloud cover as the Crawford-Duchon cloud fraction is an approximation.
```

### File: `backend/docs/decisions/0009-physical-environment-default.md`
```markdown
# ADR 0009: physical radiant environment becomes the default

## Context
Stage 11 (ADR 0008) added opt-in physical sky and ground temperatures and gated a
default switch on experiment K. K1 passed in all three cities; K4 showed the
material conclusions do not depend on the unmeasured surface-soil conductance;
K5 showed annual skin improvement changes by ~0.03 C in Dubai and Guangzhou.
The legacy rule counts the sun twice (ADR 0008) and has no remaining advantage.

## Decision
- EnvironmentAssumptions() defaults to ground_energy_balance + brutsaert_cloud.
- Named presets: open_ground_physical (= default) and legacy_stage1.
- Stored request_json without environment_assumptions (pre-Stage 2) is loaded
  with legacy_stage1 through services.stored_requests; payloads with explicit
  assumptions (Stage 2+) keep them.
- Golden fixture pinned to legacy_stage1; its temperatures must not change.

## Consequences
- Default requests fetch cloud_cover and soil_temperature_0_to_7cm: new cache
  entries and payload hashes for default runs; samples with missing values are
  skipped as WEATHER_MISSING_VARIABLE.
- Tests on synthetic weather must pin legacy_stage1 or provide the variables.
- API clients that omit environment_assumptions get different results.
```

### File: `backend/docs/decisions/0010-two-zone-garment-longwave.md`
```markdown
# ADR 0010: sky-facing and ground-facing garment zones

## Context
Under the physical environment the ground can be 10-20 K warmer than the air
(K1), and optimisers choose low emissivity (K2-K4) even though high emissivity
is what radiates to the sky. A uniform garment must compromise (K3: eps_W 0.5).

## Decision
- Optional MaterialInput.infrared_emissivity_ground_facing (gray). None -> the
  Stage 11 code path, bit-identical.
- Zone areas F and 1 - F (F = sky view factor); sky views F + s(1 - F) and
  F(1 - s), s = zone_view_separation in [0, 1], default 0.5 (assumed).
  The area-weighted sky view equals F for every s.
- Sky-facing zone: existing gray or selective optics. Ground-facing zone: gray.
- One clothing surface temperature shared by both zones; skin emission
  transmitted through the textile sees the body-average field.
- Optimisation variable infrared_emissivity_ground_facing (demand: decreasing).

## Consequences
- MODEL_VERSION 0.10.0; parameter registry unchanged (6.0.0).
- s = 0 makes the two zones indistinguishable (area-weighted emissivity only).

## Limitations
- Shared surface temperature: in reality the ground-facing zone can be warmer
  than the sky-facing one; the benefit of a low eps_g is therefore uncertain
  in both directions and should be read as a first-order estimate.
- Zone areas tied to F is an idealisation of an open site and a standing person.
- s is not measured; results are reported as a sweep (experiment L2).
- The ground-facing zone has the same solar optics as the rest of the garment.
```

### File: `backend/docs/decisions/0011-physics-trained-surrogate.md`
```markdown
# ADR 0011: physics-trained surrogate models

## Context
Brief section 4.5: global multi-city x multi-material evaluation is too slow for
interactive sweeps (~0.05-0.1 s per 2 h simulation). The physics engine stays the
source of truth; a surrogate only accelerates exploration.

## Decision
Dataset
- Unit: (city, sample day, exposure window, material). Weather days come from the
  same weighted sampling as optimization (3 days/month default); materials are a
  scrambled Sobol sample (power of two) over declared decision-variable ranges,
  shared across all weather samples (crossed design). Impossible garments are dropped.
- Fixed per dataset ("context", hashed as context_sha256): start hour, duration,
  output interval, thresholds, person, control garment, fixed fields of the base
  garment, environment assumptions, variable ranges. A model is only valid in its context.
- Features: exposure-window means/maxima of the *derived* environment (air T, RH,
  vapour pressure, body-height wind, GHI, DNI, DHI, modelled T_sky and T_surround)
  plus the material variables. No city id or latitude: the model must generalise
  through weather, which leave-one-city validation tests.
- Labels: the nine EvaluationMetrics of the candidate vs the control (compute_metrics).
- Generation is chunked by (city, month), written as Parquet with SHA-256, and
  stamped with MODEL_VERSION and parameter_fingerprint.

Model
- scikit-learn HistGradientBoostingRegressor per target: squared-error point model
  plus quantile models (default 0.1 / 0.9), widened by split-conformal calibration
  (CQR) on ~25 % held-out training cities; lower <= point <= upper enforced.
- Validation: grouped k-fold by (city, day), leave-one-city, leave-one-season
  (hemisphere-adjusted). Acceptance requires, for leave-one-city and leave-one-season,
  MAE <= per-target threshold and interval coverage >= 0.75 (nominal 0.80).
- Artifacts: joblib bundle with checksum, feature ranges, context and provenance.

Inference
- Surrogate output is used ("source = surrogate") only if the model is accepted,
  not stale (same MODEL_VERSION and parameter_fingerprint) and every feature lies
  inside the training range. Otherwise the request falls back to physics
  (bounded per request) or reports "none".

## Consequences
- Any physics change invalidates datasets and models automatically (stale flag).
- Reported conclusions and final material recommendations use physics results.

## Limitations
- Domain check is a per-feature box, not a density estimate; joint extrapolation
  inside the box is possible and is quantified only by the validation splits.
- Conformal calibration assumes held-out cities are exchangeable with new cities;
  coverage for cities far outside the training climate is not guaranteed.
- Chunk tasks rely on Celery redelivery (acks_late), not leases; a chunk running longer
  than the broker visibility timeout can be computed twice (results are identical).
- joblib artifacts are pickles: only load artifacts produced by this server.

## Amendment (Stage 14)
- Bug fix: Stage 13 refitted the deployed estimators without calibration groups, so
  every bundle had a conformal margin of 0 while CV reports were calibrated. Fixed;
  bundle format 2; format-1 models are marked not accepted by migration c3f5a8d1e924.
- Feature sets: `base` (Stage 13) and `physics_informed` (default), which adds incident
  and absorbed solar proxies and sky / ground longwave exchange proxies computed from
  window means and per-material quantities. The domain box still covers weather
  features and variable bounds only.
- Temporal hold-out is judged on in-domain rows (out-of-domain rows go to physics);
  the out-of-domain share per feature is reported.
- Stuck chunks (running > SURROGATE_CHUNK_TIMEOUT_SECONDS) are re-queued up to
  SURROGATE_CHUNK_MAX_ATTEMPTS; stuck training runs are failed by surrogate.reap_stuck.

## Amendment (Stage 15)
- Anchored-residual targets (ADR 0014) are the recommended mode; absolute models remain
  supported. Bundle format 3; formats 2 and 3 are loadable.
- Automatic model selection (`/predict` without `model_id`) excludes models of another
  MODEL_VERSION.
- Surrogate uses beyond sweeps (screening, DE warm start) are specified in ADR 0015.

## Amendment (Stage 16)
Acceptance is judged on in-domain rows of each fold and split into prediction and
ranking uses (ADR 0016). The domain check adds a joint context-distance test (bundle format 4).
```

### File: `backend/docs/decisions/0012-walking-relative-air-speed.md`
```markdown
# ADR 0012: walking speed enters the relative air speed

## Context
The project brief asks for street-walking scenarios (e.g. two hours in Dubai).
Until Stage 12 only `met` described activity; the body saw the ambient wind only,
although walking at 1.1 m/s in still air roughly triples h_c relative to 3.1 W/(m^2 K).

## Decision
- `PersonInput.walking_speed_m_s` (default 0, <= 2.5 m/s).
- Relative air speed v_rel = sqrt(v_wind^2 + v_walk^2): the RMS relative speed for a
  walking direction uniformly distributed against the wind. It replaces the wind in
  h_c, Re,a (through h_c) and w_max. The ground balance keeps the ambient wind.
- Activity presets (standing, slow/moderate/brisk walk) set met and walking speed
  together; values from ISO 8996:2004 Annex B (to be verified against the standard).
- Zero walking returns the wind speed exactly, so existing results are bit-identical.

## Consequences
- MODEL_VERSION 0.11.0; parameter registry unchanged (6.0.0 after the Stage 13 version fix).
- Checkpoints of earlier versions are not resumable (model_version differs).
- Must precede the surrogate dataset (ADR 0011).

## Limitations
- Clothing pumping (reduced insulation and evaporative resistance when walking),
  body-segment swing and solar-geometry changes with heading are not modelled.
- A fixed heading against the wind would give |v_wind - v_walk|; the RMS form is a
  direction-averaged approximation.
```

### File: `backend/docs/decisions/0013-heat-stress-outcomes-and-comparison.md`
```markdown
# ADR 0013: heat-stress outcomes in global batches; batch comparison

## Context
The adaptation rate is the share of exposure-eligible days on which mean skin cooling
exceeds a threshold. It says nothing about how much heat stress remains with or without
the garment, and Stage 12 showed that conclusions depend on environment assumptions
that are not measured. Readers need (a) a dose-like outcome and (b) a way to see how
city-level results move when one assumption changes.

## Decision
- Per sample, for control and RC garments: skin and core excess degree-hours above
  `skin_threshold_c` / `core_threshold_c` (exact piecewise-linear integral, same as the
  optimization metrics) and peak core temperature.
- Month: weight-day sums; city: totals, avoided = control - RC, reduction percent and
  weighted days with peak core above the threshold.
- All sampled days count, not only exposure-eligible ones: heat stress is an outcome.
- Thresholds are request fields (defaults 35 C / 38 C) and part of the checkpoint request hash.
- Comparison of 2-6 batches: common completed cities, deltas against a baseline,
  Spearman rank agreement of cities per metric, and the list of request fields that differ.
- "Duplicate & edit" clones a stored request so a single assumption can be varied.

## Consequences
- Physics unchanged; MODEL_VERSION unchanged; golden fixture unchanged.
- Checkpoints written before Stage 14 are not resumable (request hash differs) and
  results stored before Stage 14 have no heat_stress block.

## Limitations
- Thresholds are not clinical or occupational limits.
- Degree-hours refer to one configured daily exposure, not to a real person's year.
- Representative-day weights spread one sample over up to ~10 days; daily resolution
  is needed for event-level statements.
- Spearman with fewer than ~8 common cities is noisy; it is shown, not used for decisions.
```

### File: `backend/docs/decisions/0014-anchored-residual-surrogate.md`
```markdown
# ADR 0014: anchored-residual surrogate targets

## Context
Stage 14 P2 failed on the 2022 hold-out: `mean_skin_cooling_c` in-domain MAE 0.087
(limit 0.075) for both feature sets; physics-informed features made coverage of
`skin_excess_degree_hours` and MAE of `peak_core_temperature_c` worse. The error is
in the absolute level of each sample day: window means of the weather cannot describe
the 2 h transient, the initial state and the timing within the window. Adding
material x weather interaction features does not address that.

## Decision
- For every weather sample day the physics engine simulates the base garment (every
  decision variable at its base value) in addition to the control. Its nine metrics
  are the day's "anchor" (`anchor_<metric>`), stored per chunk in
  `anchors-<city>-<month>.parquet` (SHA-256 in the chunk row).
- `target_mode = anchored_residual`: models learn y(material) - y(anchor) with the
  anchors as extra features; predictions add the anchor back. Validation and
  acceptance are always reported on the absolute metric.
- The domain box includes the anchors. Inference computes control and anchor once per
  (model, weather window) and caches them (LRU, 64 entries).
- Existing datasets are backfilled (`POST /surrogate/datasets/{id}/backfill-anchors`);
  backfill refuses chunks whose weather payload hash changed since generation.
- Bundle format 3 (adds `target_mode`); format 2 bundles remain loadable.
- `target_mode = absolute` keeps the Stage 13/14 behaviour.

## Consequences
- Physics, MODEL_VERSION and the golden fixture are unchanged.
- Dataset cost: + 1 simulation per sample day (< 0.2 % for 512 materials).
- Each anchored prediction for a new weather window costs 2 physics simulations
  (~0.1-0.2 s) before the surrogate answers; repeated sweeps of the same window are cached.

## Limitations
- The surrogate is no longer physics-free at inference time; this is intended (brief 4.5:
  the surrogate does not replace physics).
- The residual still has to generalise across materials far from the base garment; large
  material distances keep their error.
- The anchor fixes the base garment of the model context; models are not transferable to
  a different base garment.
```

### File: `backend/docs/decisions/0015-surrogate-screening-and-warm-start.md`
```markdown
# ADR 0015: surrogate screening with physics verification; surrogate warm start

## Context
Brief 4.5 names two uses beyond interactive sweeps: coarse ranking of large material
spaces with physics refinement of the candidates, and a low-cost evaluator in the
optimizer with physics near the optimum. Both must keep physics as the source of
reported results.

## Decision
Screening (`surrogate_screenings`, `POST /surrogate/screenings`)
- Requires an accepted, current model; cities, months, year, Sobol material count
  (power of two) and narrower variable ranges are chosen per screening.
- Days outside the training box are excluded from ranking and verification
  (`SURROGATE_OUT_OF_DOMAIN`). Aggregation: weighted mean over days, max for peaks
  (same rule as `compute_metrics`).
- Ranking is feasibility-first with normalised violations; `pessimistic` uses the
  unfavourable bound of each interval, `point` the point prediction.
- Physics verifies the top-k, a seeded random audit set (to measure error outside the
  top-k) and the base garment. The recommendation is physics rank 1 among verified
  candidates. Reported: top-k Spearman, top-1 confirmation, audit MAE and coverage,
  and physics simulations used vs the full-physics equivalent.

Warm start (`OptimizationCreate.initialization = surrogate`)
- The model context must equal the optimization request (person, garments, window,
  thresholds, environment, variable ranges inside the model's, metrics are targets);
  otherwise 422 `SURROGATE_CONTEXT_MISMATCH`.
- `surrogate_candidate_count` Sobol points are ranked with the same scalarisation as DE;
  the best `surrogate_init_fraction` of the population is taken from them, the rest is
  Latin hypercube. Model variables the optimization does not vary take the value of the
  actual candidate garment.
- DE evaluates every member with physics; the result records the initialization and the
  physics value of the surrogate's predicted best. Any failure falls back to Latin
  hypercube with a warning.

## Consequences
- No physics change. Optimization results stay physics results; only search efficiency
  changes. Screening recommendations are physics results of verified candidates.

## Limitations
- Aggregated intervals are weighted means of per-day intervals, not calibrated intervals
  of the aggregate.
- A material that the surrogate ranks far below the top-k is never verified; the audit
  set bounds, but does not eliminate, that risk.
- Warm start helps only when the surrogate's optimum region overlaps the physics optimum;
  Q5 measures it.
- The surrogate is not used inside the DE loop (no surrogate-only generations); this would
  be the next step if Q5 shows the warm start is reliable.
```

### File: `backend/docs/decisions/0016-domain-aware-use-specific-acceptance.md`
```markdown
# ADR 0016: domain-aware cross-validation and use-specific surrogate acceptance

## Context
Stage 15 M3 models passed the 2022 temporal hold-out (Q3) but were REJECTED by
leave-one-city: mean_skin_cooling_c MAE 0.103-0.107 (limit 0.05), dominated by Lhasa
(0.80-0.82; other cities 0.04-0.09). Rejected models cannot be used for screening or
warm start, so Q4/Q5 were blocked. Two flaws:
1. Acceptance counted rows that production would never serve: in production, rows
   outside the training domain go to physics (ADR 0011); cross-validation ignored that.
2. One criterion (absolute MAE) was applied to two different uses. Screening and warm
   start only need the within-day order of materials, and their results are always
   physics-verified (ADR 0015).
The per-feature box also misses joint extrapolation (ADR 0011 limitation).

## Decision
- Context domain: nearest-neighbour distance in a robustly scaled space (median/IQR) of
  day-level context (weather features; anchors for anchored models). Radius = q-quantile
  (default 0.95) of training days' distance to the nearest day of another city. Used with
  the box in /predict, screening and warm start. Stored in bundle format 4.
- Cross-validation: for leave-one-city and leave-one-season, each fold marks test rows
  inside the fold's own training domain. Reports all-row and in-domain metrics, the
  in-domain share overall and per held-out group, and within-day ranking metrics.
- Uses, each with its own checks per acceptance split and target:
  - prediction (trusted interactive values): in-domain MAE <= unchanged threshold,
    coverage >= 0.75, in-domain share >= 0.5.
  - ranking (screening, warm start): in-domain mean top-1 regret <= regret_factor x MAE
    threshold (default 1.0), median within-day Spearman >= 0.8, coverage >= 0.75,
    in-domain share >= 0.5.
- `accepted` == accepted for prediction (backward compatible). New `accepted_uses`.
  Screening and warm start require ranking (prediction implies ranking). /predict trusts
  only prediction. Models trained before Stage 16 are backfilled as ["prediction"] or [].
- Thresholds of ADR 0011 are not lowered. `acceptance_basis = "all"` reproduces the
  Stage 15 rule.

## Consequences
- No physics change; MODEL_VERSION and the golden fixture unchanged.
- An accepted model can serve fewer weather windows than before (joint check); those
  windows go to physics, which is reported as context_distance.
- Extreme climates absent from training (e.g. Lhasa when held out) are excluded rather
  than accepted with large error; the per-group in-domain share makes this visible.

## Limitations
- The radius is relative to training-city spacing; with few cities it is coarse.
- In-domain acceptance shifts the burden to physics fallback; a model can pass while
  serving only part of the space. The share gate bounds this; the share is reported.
- Ranking metrics are per sample day; aggregated multi-day ranking (screening) is
  verified by physics, not by these metrics.
- Top-1 regret uses the training material distribution, not the screening one.
```

### File: `backend/docs/decisions/0017-assumption-robustness-studies.md`
```markdown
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
```

### File: `backend/docs/environment-assumptions.md`
```markdown
# Environment assumptions (Stage 12 defaults, ADR 0009)

ERA5 via Open-Meteo supplies air temperature, RH, 10 m wind, GHI, DNI, DHI and,
for the default physical environment, total cloud cover and 0-7 cm soil temperature.
`app/services/environment_model.py` derives the remaining boundary conditions from
`EnvironmentAssumptions`, which is stored with every request and echoed in every result.

| field | default | controls | status |
|---|---|---|---|
| mean_radiant_temperature_method | ground_energy_balance | non-sky longwave temperature = ground surface balance | ADR 0008 |
| sky_temperature_method | brutsaert_cloud | T_sky from Brutsaert + ERA5 cloud cover | ADR 0008 |
| ground_emissivity | 0.95 | ground longwave emissivity | assumed |
| ground_soil_conductance_w_m2k | 15 | surface - 0-7 cm soil coupling | assumed |
| ground_albedo | 0.2 | reflected shortwave on body and ground absorption | assumed |
| sky_view_factor | 0.5 | sky share of the view; zone areas of two-zone garments | assumed |
| zone_view_separation | 0.5 | hemisphere separation of two-zone garments | assumed (ADR 0010) |
| wind_speed_scaling_factor | 1.0 | 10 m wind -> body height | assumed |
| radiation_time_convention | instantaneous_linear | hourly irradiance interpolation | approximation |

Presets: `open_ground_physical` (default) and `legacy_stage1`
(air_plus_solar_linear + humidity_offset). Requests stored without
`environment_assumptions` are loaded as `legacy_stage1`.

Walking (Stage 13, ADR 0012) changes the relative air speed at the body only;
the ground balance keeps using the ambient wind.

Not represented: urban canyons and shading, ground thermal inertia below 0-7 cm,
measured downwelling longwave, angle-dependent projected area factor.
```

### File: `backend/docs/model-parameters.md`
```markdown
# Model parameters

Parameter set version: `6.0.0`  
SHA-256: `4e08b169ffe11abb73de5a6b130c0cca4a5880cd848c2f6f9f3e42c189ab524c`

Generated by `scripts/render_model_parameters_doc.py`. Do not edit by hand.

| name | value | unit | source type | reference | note |
|---|---|---|---|---|---|
| `stefan_boltzmann_constant` | 5.67037e-08 | W/(m^2 K^4) | standard | CODATA 2018 |  |
| `magnus_a` | 0.61078 | kPa | literature | Murray (1967) J. Appl. Meteorol. 6:203-204 |  |
| `magnus_b` | 17.2694 | - | literature | Murray (1967) J. Appl. Meteorol. 6:203-204 |  |
| `magnus_c` | 237.3 | C | literature | Murray (1967) J. Appl. Meteorol. 6:203-204 |  |
| `body_specific_heat` | 3490 | J/(kg K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_mass_fraction` | 0.1 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 | Gagge lets alpha vary with skin blood flow (alpha = 0.0418 + 0.745/(SKBF + 0.585)). Kept constant here so the node heat capacities are state-independent. |
| `natural_convection_minimum_coefficient` | 3.1 | W/(m^2 K) | literature | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort, Table 6 (seated, v < 0.2 m/s) |  |
| `forced_convection_coefficient` | 8.3 | W/(m^2 K (m/s)^-0.5) | literature | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort, Table 6 (Mitchell 1974: 8.3 v^0.6) | Exponent simplified from 0.6 to 0.5 in this prototype. |
| `effective_radiation_area_ratio_standing` | 0.73 | - | literature | Fanger (1970) Thermal Comfort, McGraw-Hill; ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort (0.73 standing); ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node |  |
| `effective_radiation_area_ratio_sitting` | 0.7 | - | literature | Fanger (1970) Thermal Comfort, McGraw-Hill; ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort (0.70 seated); ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node |  |
| `diffuse_hemisphere_fraction` | 0.5 | - | standard | ASHRAE Standard 55-2020, Normative Appendix C (Arens et al. 2015): ERF = [0.5 f_eff f_svv (I_diff + I_TH R_floor) + f_p f_bes I_dir] alpha_SW / alpha_LW |  |
| `second_radiation_constant` | 14387.8 | um K | standard | CODATA 2018 |  |
| `atmospheric_window_lower_um` | 8 | um | literature | Granqvist & Hjortsberg (1981) J. Appl. Phys. 52:4205-4220 |  |
| `atmospheric_window_upper_um` | 13 | um | literature | Granqvist & Hjortsberg (1981) J. Appl. Phys. 52:4205-4220 |  |
| `emissivity_reference_temperature` | 305 | K | assumed | Project prototype value (radiative-cooling-platform, Stage 0-1) | Typical clothing surface temperature outdoors; affects only the split of selective materials, never gray ones. |
| `clo_to_si` | 0.155 | m^2 K/(W clo) | standard | ISO 9920:2007 |  |
| `clothing_area_factor_slope` | 0.15 | 1/clo | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731; ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node | ASHRAE Fundamentals Ch. 9 quotes 1 + 0.3 clo (McCullough & Jones 1984). 0.15 is retained for parity with the reference model. |
| `lewis_relation` | 16.5 | K/kPa | standard | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort |  |
| `clothing_vapor_permeation_efficiency` | 0.45 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731; ASHRAE 55 SET procedure |  |
| `skin_emissivity` | 0.95 | - | literature | Steketee (1973) Phys. Med. Biol. 18:686-694 |  |
| `core_setpoint_temperature` | 36.8 | C | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_setpoint_temperature` | 33.7 | C | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `sweating_gain_body` | 170 | g/(h m^2 K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `sweating_skin_signal_scale` | 10.7 | K | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_sweat_rate` | 500 | g/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `latent_heat_of_sweat` | 0.68 | W h/g | standard | ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort |  |
| `skin_diffusion_fraction` | 0.06 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_clothed_coefficient` | 0.59 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_clothed_exponent` | -0.08 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_nude_coefficient` | 0.38 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `maximum_wettedness_nude_exponent` | -0.29 | - | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_blood_flow_basal` | 6.3 | kg/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `vasodilation_gain` | 120 | kg/(h m^2 K) | literature | ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node | ASHRAE Fundamentals Ch. 9 prints 200; 120 is the value of the SET reference code and is kept for benchmark parity. |
| `vasoconstriction_gain` | 0.5 | 1/K | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_blood_flow_minimum` | 0.5 | kg/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `skin_blood_flow_maximum` | 90 | kg/(h m^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `core_skin_conductance_basal` | 5.28 | W/(m^2 K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `blood_heat_capacity_per_flow` | 1.163 | W h/(kg K) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `shivering_coefficient` | 19.4 | W/(m^2 K^2) | literature | Gagge, Fobelets & Berglund (1986). A standard predictive index of human response to the thermal environment. ASHRAE Trans. 92(2B):709-731 |  |
| `metabolic_rate_per_met` | 58.15 | W/m^2 | standard | ISO 7730:2005 (58.2 W/m^2); ASHRAE 55 (58.15) |  |
| `respiratory_latent_coefficient` | 1.7e-05 | 1/Pa | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) | ISO 7730 uses 1.72e-5. |
| `respiratory_reference_vapor_pressure` | 5867 | Pa | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) |  |
| `respiratory_sensible_coefficient` | 0.0014 | 1/K | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) |  |
| `exhaled_air_temperature` | 34 | C | standard | ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss) |  |
| `fallback_sky_temperature_offset` | 15 | K | assumed | Project prototype value (radiative-cooling-platform, Stage 0-1) |  |
| `swinbank_coefficient` | 0.0552 | K^-0.5 | literature | Swinbank (1963) Q. J. R. Meteorol. Soc. 89:339-348 |  |
| `brutsaert_coefficient` | 1.24 | (K/hPa)^(1/7) | literature | Brutsaert (1975) Water Resour. Res. 11:742-744 |  |
| `brutsaert_exponent` | 0.142857 | - | literature | Brutsaert (1975) Water Resour. Res. 11:742-744 |  |
| `ground_convection_still_air_coefficient` | 2.8 | W/(m^2 K) | literature | Watmuff, Charters & Proctor (1977) COMPLES 2:56 |  |
| `ground_convection_wind_coefficient` | 3 | W/(m^2 K (m/s)) | literature | Watmuff, Charters & Proctor (1977) COMPLES 2:56 | Evaluated with the body-height wind; a 2 m wind would be slightly lower. |

```

