import { describe, expect, it } from "vitest";

import { resolveActiveNav } from "@/config/navigation";
import {
  CANONICAL_CASE_CARDS,
  DEFAULT_DEMO_RC_MATERIAL,
  FOUR_REPRESENTATIVE_CLIMATE_SCENES,
  applyOptimizationCanonicalCase,
  applyWeatherCanonicalCase,
  buildCustomMaterialQuery,
} from "@/lib/canonical-cases";
import { gaggeBenchmarkToCsv } from "@/lib/client-export";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  matchPreset,
  withElevationPressure,
} from "@/lib/environment-assumptions";
import {
  AGGREGATE_DEFAULTS,
  DATASET_MATERIAL_COUNTS,
  REGRESSOR_TYPES,
  trainingRequest,
} from "@/lib/surrogate-training";
import type { GaggeBenchmarkResponse } from "@/types/benchmark";
import type { OptimizationCreate } from "@/types/optimization";
import type { WeatherSimulationRequest } from "@/types/simulation";

describe("Stage 25 elevation pressure helpers", () => {
  it("omits account_for_elevation_pressure when disabled and flags custom preset when enabled", () => {
    const enabled = withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true);
    expect(enabled.account_for_elevation_pressure).toBe(true);
    expect(matchPreset(enabled)).toBe("custom");

    const disabled = withElevationPressure(enabled, false);
    expect(disabled).not.toHaveProperty("account_for_elevation_pressure");
    expect(matchPreset(disabled)).toBe("open_ground_physical");
  });
});

describe("Stage 25 surrogate training & dataset builder helpers", () => {
  it("supports gradient_boosting and mlp_ensemble in trainingRequest", () => {
    expect(REGRESSOR_TYPES).toEqual(["gradient_boosting", "mlp_ensemble"]);
    const gbdt = trainingRequest(
      { id: "d1", name: "Global" },
      "physics_informed",
      "anchored_residual",
      AGGREGATE_DEFAULTS,
    );
    expect(gbdt.regressor_type).toBe("gradient_boosting");
    expect(gbdt.name).toBe("Global anchored physics_informed");

    const mlp = trainingRequest(
      { id: "d1", name: "Global" },
      "physics_informed",
      "anchored_residual",
      AGGREGATE_DEFAULTS,
      "mlp_ensemble",
    );
    expect(mlp.regressor_type).toBe("mlp_ensemble");
    expect(mlp.name).toContain("mlp-ensemble");
  });

  it("keeps Sobol dataset counts as powers of two in [16, 4096] and routes /surrogate/datasets/new", () => {
    expect(DATASET_MATERIAL_COUNTS[0]).toBe(16);
    expect(DATASET_MATERIAL_COUNTS.at(-1)).toBe(4096);
    for (const n of DATASET_MATERIAL_COUNTS) {
      expect(n & (n - 1)).toBe(0);
    }
    expect(resolveActiveNav("/surrogate/datasets/new")).toEqual({
      groupId: "ml-surrogate",
      itemHref: "/surrogate",
    });
  });
});

describe("Stage 25 canonical cases and Gagge benchmark CSV export", () => {
  it("defines all four typical climate scenes including Lhasa 3650 m hypobaric pressure", () => {
    expect(FOUR_REPRESENTATIVE_CLIMATE_SCENES.map((s) => s.cityId)).toEqual([
      "guangzhou",
      "singapore",
      "dubai",
      "lhasa",
    ]);
    const lhasa = FOUR_REPRESENTATIVE_CLIMATE_SCENES.find((s) => s.cityId === "lhasa")!;
    expect(lhasa.elevationM).toBe(3650);
    expect(lhasa.environment.atmospheric_pressure_pa).toBeCloseTo(64504.14, 1);
    expect(CANONICAL_CASE_CARDS).toHaveLength(4);
  });

  it("applies canonical weather and optimization cases and builds custom handoff URLs", () => {
    const url = buildCustomMaterialQuery("custom", DEFAULT_DEMO_RC_MATERIAL, "lhasa");
    expect(url).toContain("case=custom");
    expect(url).toContain("city=lhasa");
    expect(url).toContain("rho=0.92");

    const baseWeather: WeatherSimulationRequest = {
      city_id: "dubai",
      start_time_local: "2023-07-15T12:00",
      duration_minutes: 120,
      output_interval_minutes: 1,
      environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
      person: {
        met: 1.2,
        body_mass_kg: 70,
        body_surface_area_m2: 1.8,
        initial_core_temperature_c: 36.8,
        initial_skin_temperature_c: 33.7,
        position: "standing",
      },
      control_material: DEFAULT_DEMO_RC_MATERIAL,
      rc_material: DEFAULT_DEMO_RC_MATERIAL,
    };

    const matrix = applyWeatherCanonicalCase(baseWeather, "four_climates_matrix", {
      rho: "0.94",
    });
    expect(matrix?.mode).toBe("batch_cities");
    expect(matrix?.batchCities).toEqual(["guangzhou", "singapore", "dubai", "lhasa"]);
    expect(matrix?.request.rc_material.solar_reflectance).toBe(0.94);
    expect(matrix?.request.environment_assumptions?.account_for_elevation_pressure).toBe(true);

    const baseOpt: OptimizationCreate = {
      name: "init",
      city_id: "dubai",
      year: 2023,
      months: [7],
      sample_days_per_month: 3,
      local_start_hour: 12,
      duration_minutes: 120,
      output_interval_minutes: 5,
      skin_threshold_c: 35,
      core_threshold_c: 38,
      person: baseWeather.person,
      control_material: DEFAULT_DEMO_RC_MATERIAL,
      base_material: DEFAULT_DEMO_RC_MATERIAL,
      environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
      variables: [],
      objective: { metric: "mean_skin_cooling_c", sense: "maximize" },
      constraints: [],
      algorithm: "differential_evolution",
      population_multiplier: 10,
      max_generations: 20,
      seed: 1,
      secondary_demand_weight: 0.001,
      convergence_tolerance: 0.0001,
      requirement_map: null,
      initialization: "latinhypercube",
      surrogate_model_id: null,
      surrogate_candidate_count: 1024,
      surrogate_init_fraction: 0.5,
    };
    const optApplied = applyOptimizationCanonicalCase(baseOpt, "guangzhou_august");
    expect(optApplied?.request.city_id).toBe("guangzhou");
    expect(optApplied?.request.months).toEqual([8]);
    expect(optApplied?.request.objective.metric).toBe("material_demand");
  });

  it("serializes Gagge benchmark trajectories to CSV", () => {
    const mock: GaggeBenchmarkResponse = {
      reference_model: "Gagge 1986",
      reference_library: "pythermalcomfort",
      reference_library_version: "2.10.0",
      environment_note: "note",
      alignment_applied: [],
      prototype: {
        core_temperature_c: 37.05,
        skin_temperature_c: 34.4,
        evaporation_w_m2: 45.2,
        skin_wettedness: 0.25,
        skin_blood_flow_kg_h_m2: 18.0,
        energy_residual_percent: 0.001,
      },
      gagge: {
        core_temperature_c: 37.02,
        skin_temperature_c: 34.35,
        skin_evaporation_w_m2: 44.8,
        skin_heat_loss_w_m2: 60.0,
        respiratory_heat_loss_w_m2: 8.0,
        skin_blood_flow_kg_h_m2: 17.8,
        skin_wettedness: 0.24,
        standard_effective_temperature_c: 29.5,
      },
      difference_core_temperature_c: 0.03,
      difference_skin_temperature_c: 0.05,
      core_temperature: {
        final_difference_c: 0.03,
        maximum_absolute_difference_c: 0.04,
        root_mean_square_difference_c: 0.02,
        tolerance_c: 0.3,
        passed: true,
      },
      skin_temperature: {
        final_difference_c: 0.05,
        maximum_absolute_difference_c: 0.06,
        root_mean_square_difference_c: 0.03,
        tolerance_c: 1.0,
        passed: true,
      },
      passed: true,
      time_series: [
        {
          minute: 0,
          prototype_core_temperature_c: 36.8,
          prototype_skin_temperature_c: 33.7,
          prototype_evaporation_w_m2: 18.0,
          reference_core_temperature_c: 36.8,
          reference_skin_temperature_c: 33.7,
          reference_evaporation_w_m2: 18.0,
        },
        {
          minute: 60,
          prototype_core_temperature_c: 37.05,
          prototype_skin_temperature_c: 34.4,
          prototype_evaporation_w_m2: 45.2,
          reference_core_temperature_c: 37.02,
          reference_skin_temperature_c: 34.35,
          reference_evaporation_w_m2: 44.8,
        },
      ],
      reference_port_parity: {
        library_core_temperature_c: 37.02,
        port_core_temperature_c: 37.02,
        library_skin_temperature_c: 34.35,
        port_skin_temperature_c: 34.35,
        maximum_absolute_difference_c: 0.0,
      },
      warning: "",
    };

    const csv = gaggeBenchmarkToCsv(mock);
    const lines = csv.trim().split("\n");
    expect(lines).toHaveLength(3);
    expect(lines[0]).toContain("prototype_core_temperature_c");
    expect(lines[2]).toContain("60,37.05,37.02,0.03");
  });
});
