import type * as GeoJSON from "geojson";

import { acceptedUses, isUsableModel } from "./screening";
import type {
  AtlasCityPrediction,
  AtlasCreate,
  AtlasMaterial,
  AtlasVerificationComparison,
} from "@/types/atlas";
import type { MetricName } from "@/types/optimization";
import type {
  AggregateRuleFields,
  SurrogateModel,
  TargetPrediction,
} from "@/types/surrogate";

export const MAX_ATLAS_MATERIALS = 8;
export const ATLAS_REQUIRED_TARGET: MetricName = "mean_skin_cooling_c";
export const TERMINAL_ATLAS = new Set<string>(["completed", "failed", "cancelled"]);

export type AtlasMapMetric =
  | "annual_mean_skin_cooling_c"
  | "annual_mean_set_cooling_c"
  | "annual_mean_heat_load_reduction_w_m2"
  | "net_comfort_benefit_degree_hours"
  | "overcooling_degree_hours";

export const ATLAS_METRIC_LABELS: Record<string, string> = {
  annual_mean_skin_cooling_c: "Annual mean skin cooling (°C)",
  annual_mean_set_cooling_c: "Annual mean SET* cooling (°C)",
  adaptation_rate_percent: "Adaptation rate (%)",
  skin_excess_degree_hours_avoided: "Skin °C·h avoided",
  annual_mean_heat_load_reduction_w_m2: "Annual mean heat-load reduction (W/m²)",
  net_comfort_benefit_degree_hours: "All-season net SET* comfort benefit (°C·h)",
  overcooling_degree_hours: "Cool-season overcooling penalty (°C·h)",
};

export const ATLAS_METRIC_UNITS: Record<AtlasMapMetric, string> = {
  annual_mean_skin_cooling_c: "°C",
  annual_mean_set_cooling_c: "°C",
  annual_mean_heat_load_reduction_w_m2: "W/m²",
  net_comfort_benefit_degree_hours: "°C·h",
  overcooling_degree_hours: "°C·h",
};

export function atlasCityMetricPrediction(
  city: AtlasCityPrediction,
  metric: AtlasMapMetric,
): TargetPrediction | null {
  switch (metric) {
    case "annual_mean_set_cooling_c":
      return city.annual_mean_set_cooling_c ?? null;
    case "annual_mean_heat_load_reduction_w_m2":
      return city.annual_mean_heat_load_reduction_w_m2 ?? null;
    case "net_comfort_benefit_degree_hours":
      return city.net_comfort_benefit_degree_hours ?? null;
    case "overcooling_degree_hours":
      return city.overcooling_degree_hours ?? null;
    case "annual_mean_skin_cooling_c":
    default:
      return city.annual_mean_skin_cooling_c ?? null;
  }
}

type ModelLike = Pick<
  SurrogateModel,
  "status" | "accepted" | "accepted_uses" | "stale" | "outdated" | "targets"
>;

/** Same rule as the backend: usable for ranking (or prediction) and predicts skin cooling. */
export function isAtlasCapable(model: ModelLike): boolean {
  const usable = isUsableModel(model, "aggregate") || isUsableModel(model, "ranking");
  return usable && model.targets.includes(ATLAS_REQUIRED_TARGET);
}

export function trustsAggregateValues(
  model: Pick<SurrogateModel, "accepted" | "accepted_uses">,
): boolean {
  const uses = acceptedUses(model);
  return uses.includes("aggregate") || uses.includes("prediction");
}

export type AtlasExposure = Pick<
  AtlasCreate,
  "minimum_air_temperature_c" | "minimum_solar_radiation_w_m2" | "exposure_match_mode"
>;

const AGGREGATE_RULE_FIELDS = [
  ["aggregate_minimum_air_temperature_c", "minimum_air_temperature_c"],
  ["aggregate_minimum_solar_radiation_w_m2", "minimum_solar_radiation_w_m2"],
  ["aggregate_exposure_match_mode", "exposure_match_mode"],
] as const;

export function aggregateRuleMismatch(
  training: AggregateRuleFields | null | undefined,
  request: AtlasExposure,
): (keyof AtlasExposure)[] {
  if (!training) return [];
  return AGGREGATE_RULE_FIELDS
    .filter(([modelField, atlasField]) =>
      modelField in training && training[modelField] !== request[atlasField],
    )
    .map(([, atlasField]) => atlasField);
}

export function exposureFromAggregateRule(
  training: AggregateRuleFields | null | undefined,
  fallback: AtlasExposure,
): AtlasExposure {
  if (!training) return fallback;
  return {
    minimum_air_temperature_c:
      "aggregate_minimum_air_temperature_c" in training
        ? training.aggregate_minimum_air_temperature_c ?? null
        : fallback.minimum_air_temperature_c,
    minimum_solar_radiation_w_m2:
      "aggregate_minimum_solar_radiation_w_m2" in training
        ? training.aggregate_minimum_solar_radiation_w_m2 ?? null
        : fallback.minimum_solar_radiation_w_m2,
    exposure_match_mode:
      training.aggregate_exposure_match_mode ?? fallback.exposure_match_mode,
  };
}

export function describeAggregateRule(
  training: AggregateRuleFields | null | undefined,
): string | null {
  if (!training || !("aggregate_exposure_match_mode" in training)) return null;
  const air = training.aggregate_minimum_air_temperature_c;
  const ghi = training.aggregate_minimum_solar_radiation_w_m2;
  return [
    air == null ? "no air-temperature threshold" : `T_air >= ${air} C`,
    ghi == null ? "no GHI threshold" : `GHI >= ${ghi} W/m2`,
    `match ${training.aggregate_exposure_match_mode}`,
    `limit ${training.aggregate_mae_factor ?? 1} x MAE threshold`,
  ].join(", ");
}

/** Colour domain over non-negative, trusted values. Negative cooling is coloured separately. */
export function coolingDomain(values: Array<number | null | undefined>): [number, number] {
  const finite = values.filter((v): v is number => typeof v === "number" && Number.isFinite(v) && v >= 0);
  if (finite.length === 0) return [0, 1];
  const low = Math.min(...finite);
  const high = Math.max(...finite);
  return high - low < 1e-9 ? [low, low + 1] : [low, high];
}

export function coolingDomainFor(
  cities: AtlasCityPrediction[],
  metric: AtlasMapMetric = "annual_mean_skin_cooling_c",
): [number, number] {
  return coolingDomain(
    cities
      .filter((c) => c.source === "surrogate")
      .map((c) => atlasCityMetricPrediction(c, metric)?.value),
  );
}

export const COOLING_LOW_RGB = [254, 240, 138] as const;
export const COOLING_HIGH_RGB = [30, 64, 175] as const;
export const NEGATIVE_COLOR = "#ef4444";
export const MISSING_COLOR = "#64748b";

export function coolingColor(value: number | null | undefined, domain: [number, number]): string {
  if (typeof value !== "number" || !Number.isFinite(value)) return MISSING_COLOR;
  if (value < 0) return NEGATIVE_COLOR;
  const [low, high] = domain;
  const t = Math.min(1, Math.max(0, (value - low) / (high - low || 1)));
  const rgb = COOLING_LOW_RGB.map((c, i) => Math.round(c + t * (COOLING_HIGH_RGB[i] - c)));
  return `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
}

export function formatInterval(p: TargetPrediction | null | undefined, digits = 2): string {
  if (!p) return "—";
  return `${p.value.toFixed(digits)} [${p.lower.toFixed(digits)}, ${p.upper.toFixed(digits)}]`;
}

export function uniqueLabel(existing: string[], stem: string): string {
  if (!existing.includes(stem)) return stem;
  let n = 2;
  while (existing.includes(`${stem} ${n}`)) n += 1;
  return `${stem} ${n}`;
}

export function duplicateLabels(materials: AtlasMaterial[]): string[] {
  const seen = new Set<string>();
  const duplicates = new Set<string>();
  for (const { label } of materials) {
    const key = label.trim();
    if (seen.has(key)) duplicates.add(key);
    seen.add(key);
  }
  return [...duplicates];
}

/** GeoJSON for MapLibre. Styling is precomputed per feature so the layer needs no domain-dependent expressions. */
export function toFeatureCollection(
  cities: AtlasCityPrediction[],
  metric: AtlasMapMetric = "annual_mean_skin_cooling_c",
): GeoJSON.FeatureCollection<GeoJSON.Point> {
  const domain = coolingDomainFor(cities, metric);
  return {
    type: "FeatureCollection",
    features: cities.map((city) => {
      const trusted = city.source === "surrogate";
      const skin = city.annual_mean_skin_cooling_c;
      const setCool = city.annual_mean_set_cooling_c ?? null;
      const heatLoad = city.annual_mean_heat_load_reduction_w_m2 ?? null;
      const netComfort = city.net_comfort_benefit_degree_hours ?? null;
      const overcool = city.overcooling_degree_hours ?? null;
      const active = atlasCityMetricPrediction(city, metric);
      return {
        type: "Feature",
        geometry: { type: "Point", coordinates: [city.longitude, city.latitude] },
        properties: {
          city_id: city.city_id,
          city_name: city.city_name,
          country: city.country,
          source: city.source,
          value: active?.value ?? null,
          lower: active?.lower ?? null,
          upper: active?.upper ?? null,
          skin_value: skin?.value ?? null,
          skin_lower: skin?.lower ?? null,
          skin_upper: skin?.upper ?? null,
          set_value: setCool?.value ?? null,
          set_lower: setCool?.lower ?? null,
          set_upper: setCool?.upper ?? null,
          heat_load_value: heatLoad?.value ?? null,
          net_comfort_value: netComfort?.value ?? null,
          overcooling_value: overcool?.value ?? null,
          adaptation_rate_percent: city.adaptation_rate_percent,
          in_domain_share: city.in_domain_share,
          rank: city.rank,
          color: trusted ? coolingColor(active?.value, domain) : "#ffffff",
          opacity: trusted ? 0.9 : 0,
          stroke: trusted ? "#ffffff" : "#f59e0b",
          stroke_width: trusted ? 1 : 2.5,
        },
      };
    }),
  };
}

export function isGridCityId(cityId: string): boolean {
  return cityId.trim().toLowerCase().startsWith("grid_");
}

/** Rectangular GeoJSON Polygon cells for Stage 34 Gridded Land Atlases. */
export function toGridCellFeatureCollection(
  cities: AtlasCityPrediction[],
  resolutionDeg: number,
  metric: AtlasMapMetric = "annual_mean_skin_cooling_c",
): GeoJSON.FeatureCollection<GeoJSON.Polygon> {
  const domain = coolingDomainFor(cities, metric);
  const half = Math.max(0.25, resolutionDeg / 2);
  return {
    type: "FeatureCollection",
    features: cities.map((city) => {
      const trusted = city.source === "surrogate";
      const skin = city.annual_mean_skin_cooling_c;
      const setCool = city.annual_mean_set_cooling_c ?? null;
      const heatLoad = city.annual_mean_heat_load_reduction_w_m2 ?? null;
      const netComfort = city.net_comfort_benefit_degree_hours ?? null;
      const overcool = city.overcooling_degree_hours ?? null;
      const active = atlasCityMetricPrediction(city, metric);
      const west = Math.max(-180, city.longitude - half);
      const east = Math.min(180, city.longitude + half);
      const south = Math.max(-85, city.latitude - half);
      const north = Math.min(85, city.latitude + half);
      return {
        type: "Feature",
        geometry: {
          type: "Polygon",
          coordinates: [
            [
              [west, south],
              [east, south],
              [east, north],
              [west, north],
              [west, south],
            ],
          ],
        },
        properties: {
          city_id: city.city_id,
          city_name: city.city_name,
          country: city.country,
          source: city.source,
          center_lng: city.longitude,
          center_lat: city.latitude,
          value: active?.value ?? null,
          lower: active?.lower ?? null,
          upper: active?.upper ?? null,
          skin_value: skin?.value ?? null,
          skin_lower: skin?.lower ?? null,
          skin_upper: skin?.upper ?? null,
          set_value: setCool?.value ?? null,
          set_lower: setCool?.lower ?? null,
          set_upper: setCool?.upper ?? null,
          heat_load_value: heatLoad?.value ?? null,
          net_comfort_value: netComfort?.value ?? null,
          overcooling_value: overcool?.value ?? null,
          adaptation_rate_percent: city.adaptation_rate_percent,
          in_domain_share: city.in_domain_share,
          rank: city.rank,
          color: trusted ? coolingColor(active?.value, domain) : "#64748b",
          fill_opacity: trusted ? 0.72 : 0.28,
          stroke: trusted ? "rgba(255,255,255,0.45)" : "#f59e0b",
          stroke_width: trusted ? 0.8 : 1.8,
          physics_required: !trusted,
        },
      };
    }),
  };
}

export function downloadBlob(blob: Blob, filename: string): void {
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  link.click();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export type VerificationVerdict = "passed" | "failed" | "provisional" | "not_evaluated";

const FINISHED_BATCH = new Set(["completed", "partial_completed"]);

export function verificationVerdict(
  comparison: Pick<AtlasVerificationComparison, "passed" | "batch_status">,
): VerificationVerdict {
  if (comparison.passed === true) return "passed";
  if (comparison.passed === false) return "failed";
  return FINISHED_BATCH.has(comparison.batch_status) ? "not_evaluated" : "provisional";
}

export const VERDICT_LABELS: Record<VerificationVerdict, string> = {
  passed: "PASSED",
  failed: "FAILED",
  provisional: "PROVISIONAL",
  not_evaluated: "not evaluated",
};