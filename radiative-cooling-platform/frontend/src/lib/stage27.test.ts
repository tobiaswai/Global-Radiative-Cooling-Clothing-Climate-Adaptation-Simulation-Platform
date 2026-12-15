import { describe, expect, it } from "vitest";

import {
  DEFAULT_DEMO_CONTROL_MATERIAL,
  DEFAULT_DEMO_PERSON,
  DEFAULT_DEMO_RC_MATERIAL,
  applyMaterialOverridesFromParams,
  buildGlobalAnalysisMaterialQuery,
  unmodeledAtlasDifferences,
} from "@/lib/canonical-cases";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";
import { broadbandEmissivity } from "@/lib/planck";
import {
  optimizationToGlobalBatchCreate,
  screeningToGlobalBatchCreate,
  surrogateSweepToGlobalBatchCreate,
} from "@/lib/simulation-comparison";
import {
  AGGREGATE_DEFAULTS,
  ATLAS_CORE_TARGETS,
  POINT_LOSSES,
  trainingRequest,
} from "@/lib/surrogate-training";
import type { GlobalBatchCreate } from "@/types/global-batch";
import type { OptimizationJobDetail } from "@/types/optimization";
import type { MaterialInput } from "@/types/simulation";
import type { ScreeningDetail, SurrogateModelContext } from "@/types/surrogate";
import { MAX_WEATHER_HISTORY_MINUTES, WEATHER_BEAT_POLL_SECONDS } from "@/types/weather";

const SAMPLE_ATLAS_CONTEXT: SurrogateModelContext = {
  name: "2-Variable Gray Atlas Model",
  city_ids: ["dubai", "guangzhou", "singapore", "lhasa"],
  year: 2023,
  months: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
  sample_days_per_month: 3,
  local_start_hour: 12,
  duration_minutes: 120,
  output_interval_minutes: 5,
  skin_threshold_c: 35,
  core_threshold_c: 38,
  person: DEFAULT_DEMO_PERSON,
  control_material: DEFAULT_DEMO_CONTROL_MATERIAL,
  base_material: {
    ...DEFAULT_DEMO_RC_MATERIAL,
    clothing_insulation_clo: 0.4,
    infrared_transmittance: 0,
    solar_transmittance: 0,
    infrared_emissivity_window: null,
  },
  environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  variables: [
    { name: "solar_reflectance", lower: 0.15, upper: 0.98, demand_weight: 1 },
    { name: "infrared_emissivity", lower: 0.3, upper: 0.99, demand_weight: 1 },
  ],
  material_count: 512,
  seed: 0,
};

const BASE_GLOBAL_BATCH: GlobalBatchCreate = {
  name: "Base global batch",
  city_ids: ["dubai"],
  year: 2023,
  start_month: 1,
  end_month: 12,
  analysis_resolution: "representative",
  sample_days_per_month: 3,
  daily_stride_days: 1,
  execution_profile: "auto",
  resume_from_checkpoint: true,
  enable_heatwave_analysis: true,
  heatwave_temperature_threshold_c: 35,
  heatwave_minimum_consecutive_days: 3,
  local_start_hour: 12,
  duration_minutes: 120,
  output_interval_minutes: 10,
  minimum_skin_improvement_c: 0.2,
  minimum_air_temperature_c: 30,
  minimum_solar_radiation_w_m2: 300,
  exposure_match_mode: "all",
  skin_threshold_c: 35,
  core_threshold_c: 38,
  person: DEFAULT_DEMO_PERSON,
  control_material: DEFAULT_DEMO_CONTROL_MATERIAL,
  rc_material: DEFAULT_DEMO_RC_MATERIAL,
  environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
};

describe("Stage 27 Home Climate Atlas optical fidelity guard", () => {
  it("flags NanoPE IR transmittance as a critical unmodeled optical difference on 2-var gray Atlases", () => {
    const nanoPe: MaterialInput = {
      name: "NanoPE IR-Transparent Textile",
      clothing_insulation_clo: 0.35,
      clothing_area_factor: null,
      solar_reflectance: 0.85,
      solar_transmittance: 0.05,
      infrared_emissivity: 0.12,
      infrared_transmittance: 0.8,
      projected_solar_area_factor: 0.25,
    };

    const diffs = unmodeledAtlasDifferences(nanoPe, SAMPLE_ATLAS_CONTEXT);
    expect(diffs.some((d) => d.field === "infrared_transmittance" && d.criticalOptics)).toBe(true);
    expect(diffs.some((d) => d.field === "clothing_insulation_clo" && !d.criticalOptics)).toBe(true);
  });

  it("returns zero critical optical differences when candidate matches gray Atlas base architecture", () => {
    const grayCandidate: MaterialInput = {
      ...SAMPLE_ATLAS_CONTEXT.base_material,
      solar_reflectance: 0.94,
      infrared_emissivity: 0.96,
    };
    const diffs = unmodeledAtlasDifferences(grayCandidate, SAMPLE_ATLAS_CONTEXT);
    expect(diffs).toHaveLength(0);
  });
});

describe("Stage 27 Global Climate Batch closed-loop URL & model handoffs", () => {
  it("round-trips multi-band & IR-transparent material properties into /global-analysis", () => {
    const epsW = 0.94;
    const broadband = Number(broadbandEmissivity(epsW, 0.25).toFixed(4));
    const selective: MaterialInput = {
      name: "Selective Metafabric",
      clothing_insulation_clo: 0.38,
      clothing_area_factor: null,
      evaporative_resistance_m2pa_w: 15.5,
      solar_reflectance: 0.93,
      solar_transmittance: 0.02,
      infrared_emissivity: broadband,
      infrared_emissivity_window: epsW,
      infrared_emissivity_ground_facing: 0.2,
      infrared_transmittance: 0,
      projected_solar_area_factor: 0.25,
    };

    const href = buildGlobalAnalysisMaterialQuery(selective, "all_cities");
    expect(href.startsWith("/global-analysis?")).toBe(true);
    const params = new URLSearchParams(href.split("?")[1]);
    const restored = applyMaterialOverridesFromParams(DEFAULT_DEMO_RC_MATERIAL, {
      name: params.get("name"),
      rho: params.get("rho"),
      eps: params.get("eps"),
      clo: params.get("clo"),
      re: params.get("re"),
      tau_sol: params.get("tau_sol"),
      tau_ir: params.get("tau_ir"),
      eps_w: params.get("eps_w"),
      eps_g: params.get("eps_g"),
    });

    expect(restored.name).toBe("Selective Metafabric");
    expect(restored.clothing_insulation_clo).toBeCloseTo(0.38, 4);
    expect(restored.evaporative_resistance_m2pa_w).toBeCloseTo(15.5, 4);
    expect(restored.infrared_emissivity_window).toBeCloseTo(epsW, 4);
    expect(restored.infrared_emissivity_ground_facing).toBeCloseTo(0.2, 4);
  });

  it("converts optimization, sweep, and screening candidates into GlobalBatchCreate payloads", () => {
    const cities = ["dubai", "guangzhou", "singapore", "lhasa"];
    const sweepBatch = surrogateSweepToGlobalBatchCreate(
      BASE_GLOBAL_BATCH,
      SAMPLE_ATLAS_CONTEXT,
      { solar_reflectance: 0.95, infrared_emissivity: 0.97 },
      cities,
    );
    expect(sweepBatch.city_ids).toEqual(cities);
    expect(sweepBatch.rc_material.solar_reflectance).toBeCloseTo(0.95, 5);

    const fakeOpt = {
      id: "opt-1",
      name: "GZ August Search",
      city_id: "guangzhou",
      status: "completed",
      request: {
        city_id: "guangzhou",
        year: 2023,
        months: [6, 7, 8],
        local_start_hour: 12,
        duration_minutes: 120,
        skin_threshold_c: 35,
        core_threshold_c: 38,
        person: DEFAULT_DEMO_PERSON,
        control_material: DEFAULT_DEMO_CONTROL_MATERIAL,
        base_material: DEFAULT_DEMO_RC_MATERIAL,
        environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
      },
      result: {
        best: {
          parameters: {
            solar_reflectance: 0.96,
            infrared_emissivity_window: 0.95,
            infrared_emissivity_outside_window: 0.2,
          },
        },
      },
    } as unknown as OptimizationJobDetail;

    const optBatch = optimizationToGlobalBatchCreate(BASE_GLOBAL_BATCH, fakeOpt, cities);
    expect(optBatch).not.toBeNull();
    expect(optBatch!.start_month).toBe(6);
    expect(optBatch!.end_month).toBe(8);
    expect(optBatch!.rc_material.infrared_emissivity_window).toBeCloseTo(0.95, 4);

    const fakeScreening = {
      id: "scr-1",
      name: "Hot Cities Screening",
      request: { city_ids: ["dubai", "guangzhou"], year: 2023, months: [7, 8] },
      result: {
        recommended: {
          parameters: { solar_reflectance: 0.94, infrared_emissivity: 0.92 },
        },
      },
    } as unknown as ScreeningDetail;
    const scrBatch = screeningToGlobalBatchCreate(
      BASE_GLOBAL_BATCH,
      fakeScreening,
      SAMPLE_ATLAS_CONTEXT,
      cities,
    );
    expect(scrBatch).not.toBeNull();
    expect(scrBatch!.rc_material.solar_reflectance).toBeCloseTo(0.94, 4);
  });
});

describe("Stage 27 surrogate training request hyperparameters & weather limits", () => {
  it("serializes custom target subsets, L1 point_loss, and MLP architecture cleanly", () => {
    expect(POINT_LOSSES).toEqual(["squared_error", "absolute_error"]);
    expect(MAX_WEATHER_HISTORY_MINUTES).toBe(527040);
    expect(WEATHER_BEAT_POLL_SECONDS).toBe(300);

    const gbdtL1 = trainingRequest(
      { id: "ds-1", name: "S13-D1" },
      "regime_informed",
      "anchored_residual",
      AGGREGATE_DEFAULTS,
      "gradient_boosting",
      {
        targets: [...ATLAS_CORE_TARGETS],
        point_loss: "absolute_error",
        max_iter: 600,
        max_leaf_nodes: 63,
      },
    );
    expect(gbdtL1.point_loss).toBe("absolute_error");
    expect(gbdtL1.targets).toEqual([...ATLAS_CORE_TARGETS]);
    expect(gbdtL1.max_iter).toBe(600);
    expect(gbdtL1.max_leaf_nodes).toBe(63);
    expect(gbdtL1.name).toContain("l1");
  });
});
