import { describe, expect, it } from "vitest";

import {
  DEFAULT_DEMO_RC_MATERIAL,
  HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
  applyMaterialOverridesFromParams,
  buildCustomMaterialQuery,
} from "@/lib/canonical-cases";
import {
  fourClimatePreviewToCsv,
  weatherHistoryToCsv,
} from "@/lib/client-export";
import { broadbandEmissivity } from "@/lib/planck";
import type { MaterialInput, WeatherTimeSeries } from "@/types/simulation";

describe("Stage 26 multi-band & two-zone optical handoff fidelity", () => {
  it("preserves NanoPE infrared transmittance and solar transmittance across URL handoffs", () => {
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

    const url = buildCustomMaterialQuery("custom", nanoPe, "dubai");
    expect(url).toContain("tau_sol=0.05");
    expect(url).toContain("tau_ir=0.8");

    const query = new URLSearchParams(url.split("?")[1]);
    const hydrated = applyMaterialOverridesFromParams(DEFAULT_DEMO_RC_MATERIAL, {
      name: query.get("name"),
      rho: query.get("rho"),
      eps: query.get("eps"),
      clo: query.get("clo"),
      tau_sol: query.get("tau_sol"),
      tau_ir: query.get("tau_ir"),
    });

    expect(hydrated.solar_reflectance).toBeCloseTo(0.85, 5);
    expect(hydrated.solar_transmittance).toBeCloseTo(0.05, 5);
    expect(hydrated.infrared_emissivity).toBeCloseTo(0.12, 5);
    expect(hydrated.infrared_transmittance).toBeCloseTo(0.8, 5);
  });

  it("preserves selective 8-13 um window and two-zone ground-facing emissivity", () => {
    const epsW = 0.94;
    const epsN = 0.25;
    const broadband = Number(broadbandEmissivity(epsW, epsN).toFixed(4));
    const selectiveTwoZone: MaterialInput = {
      name: "Selective Two-Zone Garment",
      clothing_insulation_clo: 0.4,
      clothing_area_factor: null,
      solar_reflectance: 0.93,
      solar_transmittance: 0,
      infrared_emissivity: broadband,
      infrared_emissivity_window: epsW,
      infrared_emissivity_ground_facing: 0.18,
      infrared_transmittance: 0,
      projected_solar_area_factor: 0.25,
    };

    const url = buildCustomMaterialQuery("four_climates_matrix", selectiveTwoZone);
    expect(url).toContain(`eps_w=${epsW}`);
    expect(url).toContain("eps_g=0.18");

    const query = new URLSearchParams(url.split("?")[1]);
    const hydrated = applyMaterialOverridesFromParams(DEFAULT_DEMO_RC_MATERIAL, {
      name: query.get("name"),
      rho: query.get("rho"),
      eps: query.get("eps"),
      clo: query.get("clo"),
      eps_w: query.get("eps_w"),
      eps_g: query.get("eps_g"),
    });

    expect(hydrated.infrared_emissivity_window).toBeCloseTo(epsW, 4);
    expect(hydrated.infrared_emissivity_ground_facing).toBeCloseTo(0.18, 4);
    expect(HIGH_ALTITUDE_PRESSURE_THRESHOLD_M).toBe(1000);
  });
});

describe("Stage 26 4-climate preview & hourly weather CSV exporters", () => {
  it("exports 4-climate preview rows with full optical columns", () => {
    const csv = fourClimatePreviewToCsv(DEFAULT_DEMO_RC_MATERIAL, [
      {
        cityId: "lhasa",
        cityName: "Lhasa",
        climateLabel: "High-Altitude Plateau (3650 m)",
        elevationM: 3650,
        meanSkinCoolingC: 1.796,
        finalSkinCoolingC: 2.104,
        finalCoreCoolingC: 0.182,
        setReductionC: 3.45,
        excessAvoidedDegHours: 0.85,
      },
    ]);
    const lines = csv.trim().split("\n");
    expect(lines).toHaveLength(2);
    expect(lines[0]).toContain("infrared_transmittance");
    expect(lines[1]).toContain("lhasa,Lhasa");
    expect(lines[1]).toContain("1.796");
  });

  it("exports cleaned hourly WeatherTimeSeries with downwelling longwave", () => {
    const series: WeatherTimeSeries = {
      city: {
        id: "dubai",
        name: "Dubai",
        country: "UAE",
        latitude: 25.2,
        longitude: 55.27,
        elevation_m: 16,
        timezone: "Asia/Dubai",
        climate_type: "hot_dry",
      },
      requested_start_time: "2023-07-15T12:00:00+04:00",
      requested_end_time: "2023-07-15T14:00:00+04:00",
      points: [
        {
          timestamp: "2023-07-15T12:00:00+04:00",
          air_temperature_c: 41.2,
          relative_humidity_percent: 26,
          wind_speed_m_s: 2.1,
          ghi_w_m2: 980,
          direct_radiation_w_m2: 820,
          diffuse_radiation_w_m2: 160,
          dni_w_m2: 880,
          cloud_cover_percent: 5,
          soil_temperature_c: 46.5,
          longwave_down_w_m2: 412.4,
        },
      ],
      source: {
        provider: "NASA POWER",
        dataset: "POWER Hourly",
        model: "MERRA-2 / CERES",
        latitude: 25.2,
        longitude: 55.27,
        elevation_m: 16,
        timezone: "Asia/Dubai",
        downloaded_at: "2026-12-14T00:00:00Z",
        from_cache: true,
        attribution: "NASA POWER",
        source_id: "nasa_power",
      },
    };
    const csv = weatherHistoryToCsv(series);
    const lines = csv.trim().split("\n");
    expect(lines).toHaveLength(2);
    expect(lines[0]).toContain("longwave_down_w_m2");
    expect(lines[1]).toContain("412.4");
  });
});
