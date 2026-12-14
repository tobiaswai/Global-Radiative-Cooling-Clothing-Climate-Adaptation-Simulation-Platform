import { describe, expect, it } from "vitest";

import {
  encodeCsv,
  simulationResponseToCsv,
  surrogateSweepToCsv,
  weatherComparisonToCsv,
} from "@/lib/client-export";
import {
  candidateToMaterialCreate,
  materialPresetToInput,
  robustnessToWeatherSimulationRequest,
  screeningToWeatherSimulationRequest,
  slugifyMaterialName,
  surrogateSweepToWeatherSimulationRequest,
} from "@/lib/simulation-comparison";
import { WEATHER_SOURCE_IDS, withWeatherSource } from "@/lib/weather-sources";
import type { MaterialPresetItem } from "@/types/material";
import type { RobustnessStudyDetail } from "@/types/robustness";
import type { MaterialInput, SimulationResponse } from "@/types/simulation";
import type { ScreeningDetail, SurrogateModelContext } from "@/types/surrogate";
import type { WeatherComparisonResponse } from "@/types/weather";

const BASE_MATERIAL: MaterialInput = {
  name: "Base RC",
  clothing_insulation_clo: 0.4,
  clothing_area_factor: null,
  solar_reflectance: 0.85,
  solar_transmittance: 0,
  infrared_emissivity: 0.9,
  projected_solar_area_factor: 0.25,
};

const CONTEXT: SurrogateModelContext = {
  name: "Gulf Summer Context",
  city_ids: ["dubai", "phoenix"],
  year: 2023,
  months: [7, 8],
  sample_days_per_month: 3,
  local_start_hour: 12,
  duration_minutes: 120,
  output_interval_minutes: 1,
  skin_threshold_c: 35,
  core_threshold_c: 38,
  person: {
    met: 2.6,
    body_mass_kg: 70,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    position: "standing",
    walking_speed_m_s: 1.1,
  },
  control_material: {
    name: "Cotton",
    clothing_insulation_clo: 0.5,
    clothing_area_factor: null,
    solar_reflectance: 0.4,
    solar_transmittance: 0,
    infrared_emissivity: 0.9,
    projected_solar_area_factor: 0.25,
  },
  base_material: BASE_MATERIAL,
  environment_assumptions: {
    mean_radiant_temperature_method: "ground_energy_balance",
    solar_mrt_gain_k_per_w_m2: 0.012,
    solar_mrt_gain_cap_k: 15,
    sky_temperature_method: "brutsaert_cloud",
    sky_offset_base_k: 5,
    sky_offset_humidity_range_k: 10,
    fixed_sky_offset_k: 15,
    sky_view_factor: 0.5,
    wind_speed_scaling_factor: 1,
    ground_albedo: 0.2,
    radiation_time_convention: "instantaneous_linear",
    ground_emissivity: 0.95,
    ground_soil_conductance_w_m2k: 15,
    zone_view_separation: 0.5,
  },
  variables: [],
  material_count: 256,
  seed: 0,
};

describe("Stage 24 weather sources & forecast source", () => {
  it("includes open_meteo_forecast while keeping open_meteo_era5 as omitted default", () => {
    expect(WEATHER_SOURCE_IDS).toEqual([
      "open_meteo_era5",
      "nasa_power",
      "open_meteo_forecast",
    ]);
    const forecastAssumptions = withWeatherSource(
      CONTEXT.environment_assumptions,
      "open_meteo_forecast",
    );
    expect(forecastAssumptions.weather_source).toBe("open_meteo_forecast");
    const defaultAssumptions = withWeatherSource(forecastAssumptions, "open_meteo_era5");
    expect(defaultAssumptions).not.toHaveProperty("weather_source");
  });
});

describe("Stage 24 closed-loop handoff & material persistence", () => {
  it("converts literature preset to MaterialInput with provenance intact", () => {
    const preset: MaterialPresetItem = {
      slug: "tio2-pla-ptfe-metafabric",
      name: "TiO2-PLA / PTFE Metafabric",
      category: "radiative_cooling",
      institution: "HUST",
      citation: "Zeng et al., Science 2021",
      description: "Wearable metafabric",
      initial_version: {
        mode: "opaque_emitter",
        clothing_insulation_clo: 0.42,
        clothing_area_factor: null,
        evaporative_resistance_m2pa_w: 16.5,
        solar_reflectance: 0.924,
        solar_transmittance: 0.01,
        infrared_emissivity: 0.945,
        infrared_emissivity_window: 0.945,
        infrared_transmittance: 0,
        projected_solar_area_factor: 0.25,
        areal_density_g_m2: 170,
        specific_heat_j_kgk: null,
        source_type: "literature",
        source_reference: "Zeng et al., Science 2021",
        notes: null,
      },
    };
    const input = materialPresetToInput(preset);
    expect(input.solar_reflectance).toBe(0.924);
    expect(input.infrared_emissivity_window).toBe(0.945);
    expect(input.material_version_id).toBeNull();
  });

  it("builds 2h WeatherSimulationRequest from surrogate sweep and screening", () => {
    const sweepReq = surrogateSweepToWeatherSimulationRequest(CONTEXT, {
      cityId: "phoenix",
      sampleDate: "2023-07-20",
      parameters: {
        solar_reflectance: 0.94,
        infrared_emissivity_window: 0.95,
        infrared_emissivity_outside_window: 0.2,
      },
    });
    expect(sweepReq.city_id).toBe("phoenix");
    expect(sweepReq.start_time_local).toBe("2023-07-20T12:00");
    expect(sweepReq.rc_material.solar_reflectance).toBe(0.94);
    expect(sweepReq.rc_material.infrared_emissivity_window).toBe(0.95);
    expect(sweepReq.rc_material.infrared_emissivity).toBeLessThan(0.95);

    const screening = {
      id: "scr-1",
      name: "Desert Screen",
      model_id: "m-1",
      status: "completed",
      stage: "completed",
      progress: 100,
      error_message: null,
      created_at: "",
      updated_at: "",
      started_at: null,
      completed_at: null,
      cancel_requested_at: null,
      request: {
        name: "Desert Screen",
        model_id: "m-1",
        city_ids: ["dubai"],
        year: 2023,
        months: [8],
        sample_days_per_month: 2,
        variables: null,
        material_count: 64,
        seed: 0,
        objective: { metric: "mean_skin_cooling_c", sense: "maximize" },
        constraints: [],
        ranking: "pessimistic",
        top_k: 5,
        audit_count: 2,
        physics_verify: true,
      },
      result: {
        recommended: {
          material_index: 1,
          role: "top",
          parameters: { solar_reflectance: 0.95, infrared_emissivity: 0.96 },
          surrogate_rank: 1,
          surrogate: {},
          surrogate_feasible: true,
          surrogate_objective: 1.2,
          physics: null,
          physics_feasible: true,
          physics_rank: 1,
          inside_interval: null,
        },
      },
    } as unknown as ScreeningDetail;

    const scrReq = screeningToWeatherSimulationRequest(screening, CONTEXT);
    expect(scrReq?.city_id).toBe("dubai");
    expect(scrReq?.start_time_local).toBe("2023-08-15T12:00");
    expect(scrReq?.rc_material.solar_reflectance).toBe(0.95);
  });

  it("builds robustness simulation request and persistent MaterialCreate payload", () => {
    const study = {
      id: "rob-1",
      name: "Wind Sensitivity",
      request: {
        base: {
          city_id: "dubai",
          year: 2023,
          months: [7],
          local_start_hour: 13,
          duration_minutes: 120,
          output_interval_minutes: 1,
          person: CONTEXT.person,
          control_material: CONTEXT.control_material,
          base_material: BASE_MATERIAL,
          environment_assumptions: CONTEXT.environment_assumptions,
        },
      },
      result: {
        outcomes: [],
        cross_evaluation: {
          robust_design: "low_wind",
          design_parameters: {
            low_wind: { solar_reflectance: 0.96, clothing_insulation_clo: 0.32 },
          },
        },
      },
    } as unknown as RobustnessStudyDetail;

    const robReq = robustnessToWeatherSimulationRequest(study);
    expect(robReq?.start_time_local).toBe("2023-07-15T13:00");
    expect(robReq?.rc_material.clothing_insulation_clo).toBe(0.32);

    const slug = slugifyMaterialName("Desert Selective Candidate!", "ab12");
    expect(slug).toBe("desert-selective-candidate-ab12");

    const createPayload = candidateToMaterialCreate({
      baseMaterial: BASE_MATERIAL,
      parameters: {
        solar_reflectance: 0.94,
        infrared_emissivity_window: 0.95,
        infrared_emissivity_outside_window: 0.22,
      },
      name: "Desert Selective Candidate",
      slug,
      sourceReference: "screening scr-1",
    });
    expect(createPayload.initial_version.mode).toBe("hybrid");
    expect(createPayload.initial_version.source_type).toBe("derived");
    expect(createPayload.initial_version.parameter_sources).not.toHaveProperty(
      "infrared_emissivity_outside_window",
    );
  });
});

describe("Stage 24 raw CSV exporters", () => {
  it("escapes CSV quotes and exports simulation comfort, sweep, and weather comparison rows", () => {
    expect(encodeCsv(["a", "b"], [['x,"y"', 1.5]])).toBe('a,b\n"x,""y""",1.5\n');

    const simCsv = simulationResponseToCsv({
      model_name: "prototype",
      model_version: "0.11.0",
      city: "Dubai",
      duration_minutes: 60,
      warning: "",
      summary: {
        final_skin_temperature_improvement_c: 0.8,
        final_core_temperature_improvement_c: 0.2,
        average_skin_temperature_improvement_c: 0.5,
      },
      control: {
        material_name: "Cotton",
        final_core_temperature_c: 37.6,
        final_skin_temperature_c: 35.8,
        peak_core_temperature_c: 37.6,
        peak_skin_temperature_c: 35.8,
        diagnostics: {
          stored_energy_change_j_m2: 0,
          integrated_net_heat_j_m2: 0,
          energy_residual_j_m2: 0,
          normalized_residual_percent: 0,
          maximum_core_step_c: 0,
          maximum_skin_step_c: 0,
          solver_function_evaluations: 10,
        },
        time_series: [
          {
            minute: 0,
            core_temperature_c: 36.8,
            skin_temperature_c: 33.7,
            convection_w_m2: 10,
            longwave_radiation_w_m2: 20,
            evaporation_w_m2: 30,
            absorbed_solar_w_m2: 80,
            core_to_skin_w_m2: 50,
            set_temperature_c: 34.2,
            thermal_sensation: 1.8,
            cumulative_skin_excess_degree_hours: 0,
          },
        ],
      },
      radiative_cooling: {
        material_name: "RC",
        final_core_temperature_c: 37.4,
        final_skin_temperature_c: 35.0,
        peak_core_temperature_c: 37.4,
        peak_skin_temperature_c: 35.0,
        diagnostics: {
          stored_energy_change_j_m2: 0,
          integrated_net_heat_j_m2: 0,
          energy_residual_j_m2: 0,
          normalized_residual_percent: 0,
          maximum_core_step_c: 0,
          maximum_skin_step_c: 0,
          solver_function_evaluations: 10,
        },
        time_series: [
          {
            minute: 0,
            core_temperature_c: 36.8,
            skin_temperature_c: 33.7,
            convection_w_m2: 10,
            longwave_radiation_w_m2: 25,
            evaporation_w_m2: 28,
            absorbed_solar_w_m2: 20,
            core_to_skin_w_m2: 50,
            set_temperature_c: 30.5,
            thermal_sensation: 0.9,
            cumulative_skin_excess_degree_hours: 0,
          },
        ],
      },
    } as SimulationResponse);
    expect(simCsv).toContain("rc_set_temperature_c");
    expect(simCsv).toContain("30.5");

    const sweepCsv = surrogateSweepToCsv({
      sweepVariable: "solar_reflectance",
      targets: ["mean_skin_cooling_c"],
      currentPoint: {
        parameters: { solar_reflectance: 0.9 },
        valid: true,
        within_domain: true,
        out_of_domain_features: [],
        source: "surrogate",
        surrogate: { mean_skin_cooling_c: { value: 1.1, lower: 1.0, upper: 1.2 } },
        physics: null,
        message: null,
      },
      verifiedPoint: {
        parameters: { solar_reflectance: 0.9 },
        valid: true,
        within_domain: true,
        out_of_domain_features: [],
        source: "physics",
        surrogate: { mean_skin_cooling_c: { value: 1.1, lower: 1.0, upper: 1.2 } },
        physics: { mean_skin_cooling_c: 1.13 },
        message: null,
      },
      sweepPoints: [],
    });
    expect(sweepCsv).toContain("current_design");
    expect(sweepCsv).toContain("1.13");

    const wxCsv = weatherComparisonToCsv({
      city: {
        id: "dubai",
        name: "Dubai",
        country: "UAE",
        latitude: 25.2,
        longitude: 55.3,
        elevation_m: 16,
        timezone: "Asia/Dubai",
        climate_type: "hot_arid",
      },
      start_date: "2025-07-01",
      end_date: "2025-07-03",
      sources: ["open_meteo_era5", "nasa_power"],
      aligned_hours: 73,
      variables: [
        {
          variable: "air_temperature_c",
          unit: "C",
          n: 73,
          mean_a: 36.1,
          mean_b: 36.4,
          bias_b_minus_a: 0.3,
          mae: 0.5,
          rmse: 0.6,
          pearson_r: 0.97,
          note: null,
        },
      ],
      ghi_lag: [{ lag_hours: 0, n: 73, pearson_r: 0.99 }],
      ghi_best_lag_hours: 0,
      reference_longwave_source: "nasa_power",
      sky_longwave: [],
      payload_sha256: {},
      substitutions: {},
      warnings: [],
    } as WeatherComparisonResponse);
    expect(wxCsv).toContain("variable_agreement");
    expect(wxCsv).toContain("air_temperature_c");
  });
});
