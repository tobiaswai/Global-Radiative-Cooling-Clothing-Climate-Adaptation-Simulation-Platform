"use client";

import { useEffect, useMemo, useRef, useState } from "react";

import type * as GeoJSON from "geojson";
import * as maplibregl from "maplibre-gl";

import type { GeoJsonFeatureCollection } from "@/types/global-batch";

export type GlobalMapMetric =
  | "climate_adaptation_rate_percent"
  | "annual_average_skin_improvement_c"
  | "annual_average_set_improvement_c"
  | "skin_excess_degree_hours_avoided"
  | "effective_cooling_hours"
  | "net_comfort_benefit_degree_hours"
  | "overcooling_degree_hours"
  | "mean_uv_dose_sed";

export type GlobalMapMetricSpec = {
  key: GlobalMapMetric;
  shortLabel: string;
  legendTitle: string;
  unit: string;
  radiusStops: [number, number, number, number];
  colorStops: [number, string, number, string, number, string, number, string];
  legendItems: { color: string; label: string }[];
};

export const GLOBAL_MAP_METRICS: readonly GlobalMapMetricSpec[] = [
  {
    key: "climate_adaptation_rate_percent",
    shortLabel: "Adaptation rate (%)",
    legendTitle: "Climate Adaptation Rate (%)",
    unit: "%",
    radiusStops: [0, 7, 100, 18],
    colorStops: [0, "#ef4444", 40, "#f59e0b", 70, "#22d3ee", 100, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "No qualifying exposure" },
      { color: "#ef4444", label: "0–39%" },
      { color: "#f59e0b", label: "40–69%" },
      { color: "#22d3ee", label: "70–99%" },
      { color: "#10b981", label: "100%" },
    ],
  },
  {
    key: "annual_average_skin_improvement_c",
    shortLabel: "Mean skin cooling (°C)",
    legendTitle: "Annual Mean Skin Cooling (°C)",
    unit: "°C",
    radiusStops: [-0.2, 7, 1.2, 18],
    colorStops: [-0.2, "#ef4444", 0.0, "#f59e0b", 0.4, "#22d3ee", 1.0, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "No qualifying exposure" },
      { color: "#ef4444", label: "< 0.0 °C (net warming)" },
      { color: "#f59e0b", label: "0.0–0.39 °C" },
      { color: "#22d3ee", label: "0.40–0.99 °C" },
      { color: "#10b981", label: "≥ 1.00 °C" },
    ],
  },
  {
    key: "annual_average_set_improvement_c",
    shortLabel: "Mean SET* reduction (°C)",
    legendTitle: "Annual Mean SET* Reduction (°C)",
    unit: "°C",
    radiusStops: [-0.5, 7, 2.5, 18],
    colorStops: [-0.5, "#ef4444", 0.0, "#f59e0b", 1.0, "#22d3ee", 2.5, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "No qualifying exposure / N/A" },
      { color: "#ef4444", label: "< 0.0 °C (net warming)" },
      { color: "#f59e0b", label: "0.0–0.99 °C" },
      { color: "#22d3ee", label: "1.00–2.49 °C" },
      { color: "#10b981", label: "≥ 2.50 °C" },
    ],
  },
  {
    key: "skin_excess_degree_hours_avoided",
    shortLabel: "Skin °C·h avoided",
    legendTitle: "Skin Excess Degree-Hours Avoided (°C·h)",
    unit: "°C·h",
    radiusStops: [0, 7, 80, 18],
    colorStops: [-5, "#ef4444", 0, "#f59e0b", 20, "#22d3ee", 60, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#ef4444", label: "< 0 °C·h" },
      { color: "#f59e0b", label: "0–19 °C·h" },
      { color: "#22d3ee", label: "20–59 °C·h" },
      { color: "#10b981", label: "≥ 60 °C·h" },
    ],
  },
  {
    key: "effective_cooling_hours",
    shortLabel: "Effective cooling hours (h)",
    legendTitle: "Estimated Beneficial Exposure Hours (h)",
    unit: "h",
    radiusStops: [0, 7, 500, 18],
    colorStops: [0, "#ef4444", 50, "#f59e0b", 200, "#22d3ee", 450, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#ef4444", label: "0–49 h" },
      { color: "#f59e0b", label: "50–199 h" },
      { color: "#22d3ee", label: "200–449 h" },
      { color: "#10b981", label: "≥ 450 h" },
    ],
  },
  {
    key: "net_comfort_benefit_degree_hours",
    shortLabel: "Net comfort benefit (°C·h)",
    legendTitle: "All-Season Net SET* Comfort Benefit (°C·h)",
    unit: "°C·h",
    radiusStops: [-20, 7, 120, 18],
    colorStops: [-30, "#ef4444", 0, "#f59e0b", 30, "#22d3ee", 90, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#ef4444", label: "< 0 °C·h (net overcooling loss)" },
      { color: "#f59e0b", label: "0–29 °C·h" },
      { color: "#22d3ee", label: "30–89 °C·h" },
      { color: "#10b981", label: "≥ 90 °C·h" },
    ],
  },
  {
    key: "overcooling_degree_hours",
    shortLabel: "Overcooling penalty (°C·h)",
    legendTitle: "Cool-Season Overcooling Penalty (°C·h, lower is better)",
    unit: "°C·h",
    radiusStops: [0, 7, 60, 18],
    colorStops: [0, "#10b981", 5, "#22d3ee", 20, "#f59e0b", 60, "#ef4444"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#10b981", label: "0–4.9 °C·h (minimal)" },
      { color: "#22d3ee", label: "5–19.9 °C·h" },
      { color: "#f59e0b", label: "20–59.9 °C·h" },
      { color: "#ef4444", label: "≥ 60 °C·h (severe cool-season penalty)" },
    ],
  },
  {
    key: "mean_uv_dose_sed",
    shortLabel: "Mean UV dose (SED)",
    legendTitle: "Mean Window Ambient UV Dose (SED, 1 SED = 100 J/m²)",
    unit: "SED",
    radiusStops: [0, 7, 15, 18],
    colorStops: [0, "#10b981", 3, "#22d3ee", 7, "#f59e0b", 12, "#ef4444"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#10b981", label: "0–2.9 SED (low)" },
      { color: "#22d3ee", label: "3.0–6.9 SED (moderate)" },
      { color: "#f59e0b", label: "7.0–11.9 SED (high)" },
      { color: "#ef4444", label: "≥ 12.0 SED (extreme / high-altitude)" },
    ],
  },
] as const;

export function getGlobalMapMetricSpec(metric: GlobalMapMetric): GlobalMapMetricSpec {
  return GLOBAL_MAP_METRICS.find((m) => m.key === metric) ?? GLOBAL_MAP_METRICS[0];
}

export function buildGlobalMapRadiusExpression(
  spec: GlobalMapMetricSpec,
): maplibregl.ExpressionSpecification {
  const [v0, r0, v1, r1] = spec.radiusStops;
  return [
    "interpolate",
    ["linear"],
    ["max", v0, ["min", v1, ["coalesce", ["get", spec.key], v0]]],
    v0,
    r0,
    v1,
    r1,
  ];
}

export function buildGlobalMapColorExpression(
  spec: GlobalMapMetricSpec,
): maplibregl.ExpressionSpecification {
  const [s0, c0, s1, c1, s2, c2, s3, c3] = spec.colorStops;
  return [
    "case",
    ["==", ["get", spec.key], null],
    "#64748b",
    [
      "interpolate",
      ["linear"],
      ["max", s0, ["min", s3, ["to-number", ["get", spec.key], s0]]],
      s0,
      c0,
      s1,
      c1,
      s2,
      c2,
      s3,
      c3,
    ],
  ];
}

type Props = {
  data: GeoJsonFeatureCollection;
  defaultMetric?: GlobalMapMetric;
};

const ADAPTATION_SOURCE_ID = "adaptation";
const ADAPTATION_LAYER_ID = "adaptation-circles";

export default function GlobalAdaptationMap({
  data,
  defaultMetric = "climate_adaptation_rate_percent",
}: Props) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const dataRef = useRef<GeoJsonFeatureCollection>(data);
  const [metric, setMetric] = useState<GlobalMapMetric>(defaultMetric);
  const metricRef = useRef<GlobalMapMetric>(metric);

  const availableMetrics = useMemo(() => {
    const hasSet = data.features.some(
      (f) => f.properties?.annual_average_set_improvement_c != null,
    );
    const hasTwoSided = data.features.some(
      (f) => f.properties?.net_comfort_benefit_degree_hours != null,
    );
    const hasUv = data.features.some(
      (f) => f.properties?.mean_uv_dose_sed != null,
    );
    return GLOBAL_MAP_METRICS.filter((m) => {
      if (m.key === "annual_average_set_improvement_c") return hasSet;
      if (
        m.key === "net_comfort_benefit_degree_hours" ||
        m.key === "overcooling_degree_hours"
      ) {
        return hasTwoSided;
      }
      if (m.key === "mean_uv_dose_sed") return hasUv;
      return true;
    });
  }, [data]);

  const activeMetric: GlobalMapMetric = availableMetrics.some((m) => m.key === metric)
    ? metric
    : "climate_adaptation_rate_percent";
  const activeSpec = getGlobalMapMetricSpec(activeMetric);

  useEffect(() => {
    metricRef.current = activeMetric;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded() || !map.getLayer(ADAPTATION_LAYER_ID)) {
      return;
    }
    const spec = getGlobalMapMetricSpec(activeMetric);
    map.setPaintProperty(
      ADAPTATION_LAYER_ID,
      "circle-radius",
      buildGlobalMapRadiusExpression(spec),
    );
    map.setPaintProperty(
      ADAPTATION_LAYER_ID,
      "circle-color",
      buildGlobalMapColorExpression(spec),
    );
  }, [activeMetric]);

  useEffect(() => {
    if (!containerRef.current) {
      return;
    }

    const map = new maplibregl.Map({
      container: containerRef.current,
      style: {
        version: 8,
        sources: {
          openstreetmap: {
            type: "raster",
            tiles: ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
            tileSize: 256,
            attribution: "© OpenStreetMap contributors",
          },
        },
        layers: [
          {
            id: "openstreetmap",
            type: "raster",
            source: "openstreetmap",
          },
        ],
      },
      center: [20, 15],
      zoom: 1.2,
      minZoom: 1,
      maxZoom: 12,
    });

    mapRef.current = map;

    map.addControl(
      new maplibregl.NavigationControl({
        showCompass: true,
        showZoom: true,
        visualizePitch: true,
      }),
      "top-right",
    );

    map.addControl(new maplibregl.FullscreenControl(), "top-right");

    map.on("load", () => {
      const initialSpec = getGlobalMapMetricSpec(metricRef.current);
      map.addSource(ADAPTATION_SOURCE_ID, {
        type: "geojson",
        data: dataRef.current as GeoJSON.FeatureCollection,
      });

      map.addLayer({
        id: ADAPTATION_LAYER_ID,
        type: "circle",
        source: ADAPTATION_SOURCE_ID,
        paint: {
          "circle-radius": buildGlobalMapRadiusExpression(initialSpec),
          "circle-color": buildGlobalMapColorExpression(initialSpec),
          "circle-opacity": 0.85,
          "circle-stroke-color": "#ffffff",
          "circle-stroke-width": 1,
        },
      });

      map.on("click", ADAPTATION_LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature || feature.geometry.type !== "Point") {
          return;
        }

        const properties = (feature.properties ?? {}) as Record<string, unknown>;
        const coordinates = (feature.geometry as GeoJSON.Point).coordinates.slice() as [
          number,
          number,
        ];

        while (Math.abs(event.lngLat.lng - coordinates[0]) > 180) {
          coordinates[0] += event.lngLat.lng > coordinates[0] ? 360 : -360;
        }

        const adaptationRate = readNullableNumber(properties.climate_adaptation_rate_percent);
        const exposureCoverage = readNullableNumber(properties.exposure_coverage_percent);
        const averageSkinCooling = readNullableNumber(
          properties.annual_average_skin_improvement_c,
        );
        const averageSetCooling = readNullableNumber(
          properties.annual_average_set_improvement_c,
        );
        const skinDegreeHoursAvoided = readNullableNumber(
          properties.skin_excess_degree_hours_avoided,
        );
        const maximumSkinCooling = readNullableNumber(properties.maximum_skin_improvement_c);
        const effectiveCoolingHours = readNullableNumber(properties.effective_cooling_hours);
        const netComfortBenefit = readNullableNumber(properties.net_comfort_benefit_degree_hours);
        const overcoolingPenalty = readNullableNumber(properties.overcooling_degree_hours);
        const meanUvDose = readNullableNumber(properties.mean_uv_dose_sed);
        const sampledDayCount = readNullableNumber(properties.sampled_day_count);
        const eligibleSampleCount = readNullableNumber(properties.eligible_sample_count);

        const adaptationText =
          adaptationRate === null ? "No qualifying exposure" : `${adaptationRate.toFixed(1)}%`;
        const coverageText =
          exposureCoverage === null ? "—" : `${exposureCoverage.toFixed(1)}%`;
        const averageSkinText =
          averageSkinCooling === null ? "—" : `${averageSkinCooling.toFixed(2)} °C`;
        const averageSetText =
          averageSetCooling === null ? "—" : `${averageSetCooling.toFixed(2)} °C`;
        const degreeHoursText =
          skinDegreeHoursAvoided === null
            ? "—"
            : `${skinDegreeHoursAvoided.toFixed(1)} °C·h`;
        const maximumSkinText =
          maximumSkinCooling === null ? "—" : `${maximumSkinCooling.toFixed(2)} °C`;
        const effectiveCoolingHoursText =
          effectiveCoolingHours === null ? "—" : `${effectiveCoolingHours.toFixed(1)} hours`;
        const netComfortText =
          netComfortBenefit === null ? "—" : `${netComfortBenefit.toFixed(1)} °C·h`;
        const overcoolingText =
          overcoolingPenalty === null ? "—" : `${overcoolingPenalty.toFixed(1)} °C·h`;
        const uvDoseText =
          meanUvDose === null ? "—" : `${meanUvDose.toFixed(2)} SED`;
        const sampleCountText =
          sampledDayCount === null ? "—" : `${eligibleSampleCount ?? 0} / ${sampledDayCount}`;

        const cityName = escapeHtml(readText(properties.city_name, "Unknown city"));
        const country = escapeHtml(readText(properties.country, "Unknown country"));

        new maplibregl.Popup({
          closeButton: true,
          closeOnClick: true,
          maxWidth: "340px",
        })
          .setLngLat(coordinates)
          .setHTML(`
            <div style="color:#0f172a; min-width:255px; line-height:1.5;">
              <strong style="display:block; font-size:16px; margin-bottom:2px;">
                ${cityName}
              </strong>
              <div style="color:#475569; font-size:13px;">
                ${country}
              </div>
              <hr style="border:0; border-top:1px solid #cbd5e1; margin:10px 0;" />
              <div><strong>Exposure coverage:</strong> ${coverageText}</div>
              <div><strong>Adaptation rate:</strong> ${adaptationText}</div>
              <div><strong>Average skin cooling:</strong> ${averageSkinText}</div>
              <div><strong>Average SET* reduction:</strong> ${averageSetText}</div>
              <div><strong>Skin °C·h avoided:</strong> ${degreeHoursText}</div>
              <div><strong>Maximum skin cooling:</strong> ${maximumSkinText}</div>
              <div><strong>Effective cooling:</strong> ${effectiveCoolingHoursText}</div>
              <div><strong>Net SET* comfort benefit:</strong> ${netComfortText}</div>
              <div><strong>Overcooling penalty:</strong> ${overcoolingText}</div>
              <div><strong>Mean window UV dose:</strong> ${uvDoseText}</div>
              <div><strong>Eligible samples:</strong> ${sampleCountText}</div>
            </div>
          `)
          .addTo(map);
      });

      map.on("mouseenter", ADAPTATION_LAYER_ID, () => {
        map.getCanvas().style.cursor = "pointer";
      });

      map.on("mouseleave", ADAPTATION_LAYER_ID, () => {
        map.getCanvas().style.cursor = "";
      });
    });

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    dataRef.current = data;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded()) {
      return;
    }
    const source = map.getSource(ADAPTATION_SOURCE_ID) as
      | maplibregl.GeoJSONSource
      | undefined;
    if (!source) {
      return;
    }
    source.setData(data as GeoJSON.FeatureCollection);
  }, [data]);

  return (
    <div className="space-y-3">
      <div className="flex flex-wrap items-center gap-2 text-xs">
        <span className="text-slate-400">Map metric:</span>
        {availableMetrics.map((item) => (
          <button
            key={item.key}
            type="button"
            aria-pressed={activeMetric === item.key}
            onClick={() => setMetric(item.key)}
            className={`rounded-lg border px-3 py-1.5 transition ${
              activeMetric === item.key
                ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                : "border-slate-700 text-slate-400 hover:border-slate-500 hover:text-slate-200"
            }`}
          >
            {item.shortLabel}
          </button>
        ))}
      </div>

      <div className="relative">
        <div
          ref={containerRef}
          className="h-140 w-full overflow-hidden rounded-2xl"
          aria-label="Global climate adaptation map"
        />
        <MapLegend spec={activeSpec} />
      </div>
    </div>
  );
}

function MapLegend({ spec }: { spec: GlobalMapMetricSpec }) {
  return (
    <div className="pointer-events-none absolute bottom-4 left-4 z-10 rounded-lg bg-white/95 px-4 py-3 text-xs text-slate-900 shadow-lg">
      <p className="mb-2 font-semibold">{spec.legendTitle}</p>
      <div className="space-y-1.5">
        {spec.legendItems.map((item) => (
          <LegendItem key={item.label} color={item.color} label={item.label} />
        ))}
      </div>
    </div>
  );
}

function LegendItem({ color, label }: { color: string; label: string }) {
  return (
    <div className="flex items-center gap-2">
      <span
        className="h-3 w-3 rounded-full border border-white shadow-sm"
        style={{ backgroundColor: color }}
      />
      <span>{label}</span>
    </div>
  );
}

function readNullableNumber(value: unknown): number | null {
  if (value === null || value === undefined || value === "") {
    return null;
  }
  const numericValue = Number(value);
  if (!Number.isFinite(numericValue)) {
    return null;
  }
  return numericValue;
}

function readText(value: unknown, fallback: string): string {
  if (typeof value !== "string" || value.trim() === "") {
    return fallback;
  }
  return value;
}

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, (character) => {
    const replacements: Record<string, string> = {
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#039;",
    };
    return replacements[character];
  });
}
