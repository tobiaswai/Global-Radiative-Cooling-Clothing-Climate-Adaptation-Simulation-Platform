import { describe, expect, it } from "vitest";

import {
  isGridCityId,
  toGridCellFeatureCollection,
} from "@/lib/atlas";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  matchPreset,
  withGroundModel,
  withUrbanCanyonAspectRatio,
} from "@/lib/environment-assumptions";
import {
  ALLOWED_GRID_RESOLUTIONS,
  MAX_GRID_POINTS,
  type AtlasCityPrediction,
} from "@/types/atlas";

describe("Stage 34 gridded land atlas & environmental refinements", () => {
  it("builds rectangular GeoJSON Polygon cells for grid_* virtual sites", () => {
    expect(ALLOWED_GRID_RESOLUTIONS).toEqual([2.5, 5.0, 10.0]);
    expect(MAX_GRID_POINTS).toBe(600);
    expect(isGridCityId("grid_n025p00_e110p00_z144")).toBe(true);
    expect(isGridCityId("dubai")).toBe(false);

    const cells: AtlasCityPrediction[] = [
      {
        city_id: "grid_n025p00_e110p00_z144",
        city_name: "Grid 25.00°N 110.00°E",
        country: "Global Land Grid",
        latitude: 25,
        longitude: 110,
        source: "surrogate",
        in_domain_share: 1.0,
        weighted_days: 92,
        eligible_weighted_days: 92,
        annual_mean_skin_cooling_c: { value: 0.85, lower: 0.8, upper: 0.9 },
        annual_mean_core_cooling_c: { value: 0.12, lower: 0.1, upper: 0.14 },
        adaptation_rate_percent: 100,
        adaptation_rate_lower_percent: 100,
        adaptation_rate_upper_percent: 100,
        skin_excess_degree_hours_avoided: { value: 30, lower: 27, upper: 33 },
        degree_hours_extrapolated: false,
        rank: 1,
      },
      {
        city_id: "grid_n035p00_e090p00_z4800",
        city_name: "Grid 35.00°N 90.00°E",
        country: "Global Land Grid",
        latitude: 35,
        longitude: 90,
        source: "physics_required",
        in_domain_share: 0.25,
        weighted_days: 92,
        eligible_weighted_days: 30,
        annual_mean_skin_cooling_c: { value: 0.4, lower: 0.35, upper: 0.45 },
        annual_mean_core_cooling_c: null,
        adaptation_rate_percent: 80,
        adaptation_rate_lower_percent: 70,
        adaptation_rate_upper_percent: 90,
        skin_excess_degree_hours_avoided: null,
        degree_hours_extrapolated: true,
        rank: 2,
      },
    ];

    const fc = toGridCellFeatureCollection(cells, 10.0);
    expect(fc.features).toHaveLength(2);
    expect(fc.features[0].geometry.type).toBe("Polygon");
    expect(fc.features[0].geometry.coordinates[0]).toEqual([
      [105, 20],
      [115, 20],
      [115, 30],
      [105, 30],
      [105, 20],
    ]);
    expect(fc.features[0].properties?.physics_required).toBe(false);
    expect(fc.features[1].properties?.physics_required).toBe(true);
  });

  it("omits default ground_model and urban_canyon_aspect_ratio while marking overrides as custom", () => {
    expect(matchPreset(DEFAULT_ENVIRONMENT_ASSUMPTIONS)).toBe("open_ground_physical");

    const withFr = withGroundModel(DEFAULT_ENVIRONMENT_ASSUMPTIONS, "force_restore");
    expect(withFr.ground_model).toBe("force_restore");
    expect(matchPreset(withFr)).toBe("custom");
    const backToSteady = withGroundModel(withFr, "steady");
    expect("ground_model" in backToSteady).toBe(false);

    const withCanyon = withUrbanCanyonAspectRatio(DEFAULT_ENVIRONMENT_ASSUMPTIONS, 1.5);
    expect(withCanyon.urban_canyon_aspect_ratio).toBe(1.5);
    expect(matchPreset(withCanyon)).toBe("custom");
    const clearedCanyon = withUrbanCanyonAspectRatio(withCanyon, null);
    expect("urban_canyon_aspect_ratio" in clearedCanyon).toBe(false);
  });
});
