import { describe, expect, it } from "vitest";

import {
  ATLAS_METRIC_UNITS,
  atlasCityMetricPrediction,
  coolingDomainFor,
  toFeatureCollection,
  toGridCellFeatureCollection,
} from "@/lib/atlas";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";
import {
  buildCompatibilityProbeRequest,
  buildScenarioOverridePayload,
  findCompatibleModelForVariant,
  formatSurrogateModelOptionLabel,
  pickPreferredSurrogateModel,
} from "@/lib/surrogate-context";
import {
  AGGREGATE_DEFAULTS,
  DEFAULT_TRAINING_HYPERPARAMETERS,
  trainingRequest,
} from "@/lib/surrogate-training";
import type { AtlasCityPrediction } from "@/types/atlas";
import type { OptimizationCreate } from "@/types/optimization";
import type { ModelCompatibility } from "@/types/surrogate";

describe("Stage 35 ML global coverage, Stage-32 Atlas layers & context models", () => {
  it("prefers canonical-context models over newer specialized models", () => {
    const models = [
      { id: "m-canyon", accepted: true, canonical_context: false },
      { id: "m-commute", accepted: true, canonical_context: false },
      { id: "m-global", accepted: true, canonical_context: true },
    ];
    expect(pickPreferredSurrogateModel(models, { preferAccepted: true })).toBe("m-global");
    expect(
      pickPreferredSurrogateModel(models.slice(0, 2), { preferAccepted: true }),
    ).toBe("m-canyon");

    const label = formatSurrogateModelOptionLabel(
      {
        name: "S35-M12-commute",
        target_mode: "anchored_residual",
        context_label: "Commute 120 · 08:00 · 120 min · open site",
        canonical_context: false,
        stale: false,
      },
      "prediction+ranking",
    );
    expect(label).toContain("Commute 120 · 08:00");
    expect(label).toContain("prediction+ranking");
  });

  it("normalizes compatibility probe requests and resolves per-variant compatible models", () => {
    const draft = {
      name: "Robust opt",
      city_id: "guangzhou",
      year: 2023,
      months: [8],
      sample_days_per_month: 3,
      local_start_hour: 12,
      duration_minutes: 120,
      output_interval_minutes: 5,
      skin_threshold_c: 35,
      core_threshold_c: 38,
      person: {
        met: 2.4,
        walking_speed_m_s: 1.1,
        body_mass_kg: 70,
        body_surface_area_m2: 1.8,
        initial_core_temperature_c: 36.8,
        initial_skin_temperature_c: 33.7,
        position: "standing",
      },
      control_material: {
        name: "Ctrl",
        clothing_insulation_clo: 0.5,
        clothing_area_factor: null,
        solar_reflectance: 0.35,
        solar_transmittance: 0,
        infrared_emissivity: 0.9,
        infrared_transmittance: 0,
        projected_solar_area_factor: 0.25,
      },
      base_material: {
        name: "Base",
        clothing_insulation_clo: 0.42,
        clothing_area_factor: null,
        solar_reflectance: 0.9,
        solar_transmittance: 0,
        infrared_emissivity: 0.95,
        infrared_transmittance: 0,
        projected_solar_area_factor: 0.25,
      },
      variables: [{ name: "solar_reflectance", lower: 0.2, upper: 0.96 }],
      objective: { metric: "mean_skin_cooling_c", sense: "maximize" },
      constraints: [],
      algorithm: "differential_evolution",
      population_multiplier: 8,
      max_generations: 10,
      seed: 42,
      secondary_demand_weight: 0.001,
      convergence_tolerance: 0.0001,
      requirement_map: null,
      initialization: "surrogate",
      surrogate_model_id: null,
      surrogate_candidate_count: 1024,
      surrogate_init_fraction: 0.5,
      variant_surrogate_model_ids: { open: "" },
    } as OptimizationCreate;

    const probe = buildCompatibilityProbeRequest(draft);
    expect(probe.initialization).toBe("latinhypercube");
    expect(probe.search_mode).toBe("physics");
    expect(probe.surrogate_model_id).toBeNull();
    expect("variant_surrogate_model_ids" in probe).toBe(false);

    const compatList: ModelCompatibility[] = [
      {
        model_id: "m-open",
        name: "Open",
        accepted_uses: ["prediction", "ranking"],
        context_label: "open site",
        canonical_context: true,
        compatible: false,
        issues: ["[canyon] env differs"],
        variant_issues: { open: [], canyon: ["env differs"] },
      },
      {
        model_id: "m-canyon",
        name: "Canyon",
        accepted_uses: ["prediction", "ranking"],
        context_label: "canyon H/W=1",
        canonical_context: false,
        compatible: false,
        issues: ["[open] env differs"],
        variant_issues: { open: ["env differs"], canyon: [] },
      },
    ];
    expect(findCompatibleModelForVariant(compatList, "open")?.model_id).toBe("m-open");
    expect(findCompatibleModelForVariant(compatList, "canyon")?.model_id).toBe("m-canyon");
  });

  it("supports Stage-32 heat-load, net-comfort, and overcooling layers on Atlas GeoJSON", () => {
    expect(ATLAS_METRIC_UNITS.annual_mean_heat_load_reduction_w_m2).toBe("W/m²");
    expect(ATLAS_METRIC_UNITS.overcooling_degree_hours).toBe("°C·h");

    const cell: AtlasCityPrediction = {
      city_id: "grid_n050p00_e000p00_z45",
      city_name: "Grid 50.00°N 0.00°E",
      country: "Global Land Grid",
      latitude: 50,
      longitude: 0,
      source: "surrogate",
      in_domain_share: 1.0,
      weighted_days: 365,
      eligible_weighted_days: 40,
      annual_mean_skin_cooling_c: { value: 0.42, lower: 0.36, upper: 0.48 },
      annual_mean_core_cooling_c: { value: 0.08, lower: 0.06, upper: 0.1 },
      annual_mean_set_cooling_c: { value: 1.15, lower: 0.95, upper: 1.35 },
      annual_mean_heat_load_reduction_w_m2: { value: 38.5, lower: 35.0, upper: 42.0 },
      net_comfort_benefit_degree_hours: { value: -12.4, lower: -16.0, upper: -8.8 },
      overcooling_degree_hours: { value: 28.6, lower: 24.0, upper: 33.2 },
      adaptation_rate_percent: 85,
      adaptation_rate_lower_percent: 80,
      adaptation_rate_upper_percent: 90,
      skin_excess_degree_hours_avoided: { value: 9.2, lower: 7.5, upper: 10.9 },
      degree_hours_extrapolated: false,
      rank: 1,
    };

    expect(atlasCityMetricPrediction(cell, "annual_mean_heat_load_reduction_w_m2")?.value).toBe(38.5);
    expect(coolingDomainFor([cell], "overcooling_degree_hours")).toEqual([28.6, 29.6]);

    const pointFc = toFeatureCollection([cell], "net_comfort_benefit_degree_hours");
    expect(pointFc.features[0].properties?.value).toBe(-12.4);
    expect(pointFc.features[0].properties?.overcooling_value).toBe(28.6);

    const gridFc = toGridCellFeatureCollection([cell], 10.0, "overcooling_degree_hours");
    expect(gridFc.features[0].properties?.value).toBe(28.6);
    expect(gridFc.features[0].properties?.heat_load_value).toBe(38.5);
  });

  it("omits city_holdout_folds and scenario_override when unset and emits them when configured", () => {
    const baseReq = trainingRequest(
      { id: "ds-1", name: "Global" },
      "regime_informed",
      "anchored_residual",
      AGGREGATE_DEFAULTS,
      "mlp_ensemble",
      DEFAULT_TRAINING_HYPERPARAMETERS,
    );
    expect("city_holdout_folds" in baseReq).toBe(false);

    const groupedReq = trainingRequest(
      { id: "ds-1", name: "Global" },
      "regime_informed",
      "anchored_residual",
      AGGREGATE_DEFAULTS,
      "mlp_ensemble",
      { ...DEFAULT_TRAINING_HYPERPARAMETERS, city_holdout_folds: 11 },
    );
    expect(groupedReq.city_holdout_folds).toBe(11);

    expect(
      buildScenarioOverridePayload({
        enabled: false,
        person: {
          met: 2.4,
          walking_speed_m_s: 1.1,
          body_mass_kg: 70,
          body_surface_area_m2: 1.8,
          initial_core_temperature_c: 36.8,
          initial_skin_temperature_c: 33.7,
          position: "standing",
        },
        localStartHour: 12,
        durationMinutes: 120,
        environmentAssumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
      }),
    ).toBeNull();
  });
});
