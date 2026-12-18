"use client";

import { useEffect, useMemo, useRef } from "react";
import type * as GeoJSON from "geojson";
import * as maplibregl from "maplibre-gl";

import {
  type AtlasMapMetric,
  ATLAS_METRIC_LABELS,
  ATLAS_METRIC_UNITS,
  COOLING_HIGH_RGB,
  COOLING_LOW_RGB,
  NEGATIVE_COLOR,
  coolingDomainFor,
  isGridCityId,
  toFeatureCollection,
  toGridCellFeatureCollection,
} from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasCityPrediction } from "@/types/atlas";

const POINT_SOURCE_ID = "atlas-cities";
const CIRCLE_LAYER_ID = "atlas-city-circles";
const GRID_SOURCE_ID = "atlas-grid-cells";
const GRID_FILL_LAYER_ID = "atlas-grid-fill";
const GRID_LINE_LAYER_ID = "atlas-grid-line";

const EMPTY_POINTS: GeoJSON.FeatureCollection<GeoJSON.Point> = {
  type: "FeatureCollection",
  features: [],
};
const EMPTY_POLYGONS: GeoJSON.FeatureCollection<GeoJSON.Polygon> = {
  type: "FeatureCollection",
  features: [],
};

export default function AtlasMap({
  cities,
  metric = "annual_mean_skin_cooling_c",
  gridResolutionDeg = null,
}: {
  cities: AtlasCityPrediction[];
  metric?: AtlasMapMetric;
  gridResolutionDeg?: number | null;
}) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);

  const isGrid = useMemo(
    () =>
      (gridResolutionDeg != null && gridResolutionDeg > 0) ||
      (cities.length > 0 && cities.every((c) => isGridCityId(c.city_id))),
    [cities, gridResolutionDeg],
  );
  const effectiveRes = gridResolutionDeg && gridResolutionDeg > 0 ? gridResolutionDeg : 5.0;

  const pointData = useMemo(
    () => (isGrid ? EMPTY_POINTS : toFeatureCollection(cities, metric)),
    [cities, isGrid, metric],
  );
  const gridData = useMemo(
    () => (isGrid ? toGridCellFeatureCollection(cities, effectiveRes, metric) : EMPTY_POLYGONS),
    [cities, effectiveRes, isGrid, metric],
  );
  const domain = useMemo(() => coolingDomainFor(cities, metric), [cities, metric]);
  const pointRef = useRef<GeoJSON.FeatureCollection>(pointData);
  const gridRef = useRef<GeoJSON.FeatureCollection>(gridData);

  useEffect(() => {
    if (!containerRef.current) return;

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
        layers: [{ id: "openstreetmap", type: "raster", source: "openstreetmap" }],
      },
      center: [20, 15],
      zoom: 1.2,
      minZoom: 1,
      maxZoom: 12,
    });
    mapRef.current = map;
    map.addControl(new maplibregl.NavigationControl(), "top-right");
    map.addControl(new maplibregl.FullscreenControl(), "top-right");

    const openPopup = (
      p: Record<string, unknown>,
      coordinates: [number, number],
      clickLng: number,
    ) => {
      const target = coordinates.slice() as [number, number];
      while (Math.abs(clickLng - target[0]) > 180) {
        target[0] += clickLng > target[0] ? 360 : -360;
      }
      const trusted = p.source === "surrogate";
      const share = num(p.in_domain_share);
      new maplibregl.Popup({ closeButton: true, closeOnClick: true, maxWidth: "320px" })
        .setLngLat(target)
        .setHTML(`
          <div style="color:#0f172a;min-width:240px;line-height:1.5">
            <strong style="display:block;font-size:16px">${escapeHtml(String(p.city_name ?? ""))}</strong>
            <div style="color:#475569;font-size:13px">${escapeHtml(String(p.country ?? ""))}</div>
            <hr style="border:0;border-top:1px solid #cbd5e1;margin:8px 0" />
            <div><strong>Skin cooling:</strong> ${formatNumber(num(p.skin_value ?? p.value), 2, " °C")}
              [${formatNumber(num(p.skin_lower ?? p.lower), 2)}, ${formatNumber(num(p.skin_upper ?? p.upper), 2)}]</div>
            ${
              num(p.set_value) !== null
                ? `<div><strong>SET* cooling:</strong> ${formatNumber(num(p.set_value), 2, " °C")}
                    [${formatNumber(num(p.set_lower), 2)}, ${formatNumber(num(p.set_upper), 2)}]</div>`
                : ""
            }
            ${
              num(p.heat_load_value) !== null
                ? `<div><strong>Heat-load red.:</strong> ${formatNumber(num(p.heat_load_value), 1, " W/m²")}</div>`
                : ""
            }
            ${
              num(p.net_comfort_value) !== null
                ? `<div><strong>Net comfort:</strong> ${formatNumber(num(p.net_comfort_value), 1, " °C·h")}</div>`
                : ""
            }
            ${
              num(p.overcooling_value) !== null
                ? `<div><strong>Overcooling:</strong> ${formatNumber(num(p.overcooling_value), 1, " °C·h")}</div>`
                : ""
            }
            <div><strong>Adaptation rate:</strong> ${formatNumber(num(p.adaptation_rate_percent), 0, " %")}</div>
            <div><strong>In-domain weight:</strong> ${share === null ? "—" : `${(share * 100).toFixed(0)} %`}</div>
            <div><strong>Rank:</strong> ${num(p.rank) ?? "—"}</div>
            <div style="margin-top:4px;color:${trusted ? "#047857" : "#b45309"}">
              ${trusted ? "Surrogate value" : "Physics required (out of domain / indicative)"}
            </div>
          </div>`)
        .addTo(map);
    };

    map.on("load", () => {
      map.addSource(GRID_SOURCE_ID, { type: "geojson", data: gridRef.current });
      map.addLayer({
        id: GRID_FILL_LAYER_ID,
        type: "fill",
        source: GRID_SOURCE_ID,
        paint: {
          "fill-color": ["get", "color"],
          "fill-opacity": ["get", "fill_opacity"],
        },
      });
      map.addLayer({
        id: GRID_LINE_LAYER_ID,
        type: "line",
        source: GRID_SOURCE_ID,
        paint: {
          "line-color": ["get", "stroke"],
          "line-width": ["get", "stroke_width"],
        },
      });

      map.addSource(POINT_SOURCE_ID, { type: "geojson", data: pointRef.current });
      map.addLayer({
        id: CIRCLE_LAYER_ID,
        type: "circle",
        source: POINT_SOURCE_ID,
        paint: {
          "circle-radius": 8,
          "circle-color": ["get", "color"],
          "circle-opacity": ["get", "opacity"],
          "circle-stroke-color": ["get", "stroke"],
          "circle-stroke-width": ["get", "stroke_width"],
        },
      });

      map.on("click", CIRCLE_LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature || feature.geometry.type !== "Point") return;
        const p = (feature.properties ?? {}) as Record<string, unknown>;
        openPopup(p, (feature.geometry as GeoJSON.Point).coordinates as [number, number], event.lngLat.lng);
      });

      map.on("click", GRID_FILL_LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature) return;
        const p = (feature.properties ?? {}) as Record<string, unknown>;
        const lng = num(p.center_lng) ?? event.lngLat.lng;
        const lat = num(p.center_lat) ?? event.lngLat.lat;
        openPopup(p, [lng, lat], event.lngLat.lng);
      });

      for (const layerId of [CIRCLE_LAYER_ID, GRID_FILL_LAYER_ID]) {
        map.on("mouseenter", layerId, () => { map.getCanvas().style.cursor = "pointer"; });
        map.on("mouseleave", layerId, () => { map.getCanvas().style.cursor = ""; });
      }
    });

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    pointRef.current = pointData;
    gridRef.current = gridData;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded()) return;
    (map.getSource(POINT_SOURCE_ID) as maplibregl.GeoJSONSource | undefined)?.setData(pointData);
    (map.getSource(GRID_SOURCE_ID) as maplibregl.GeoJSONSource | undefined)?.setData(gridData);
  }, [pointData, gridData]);

  const gradient = `linear-gradient(to right, rgb(${COOLING_LOW_RGB.join(",")}), rgb(${COOLING_HIGH_RGB.join(",")}))`;

  return (
    <div className="relative">
      <div ref={containerRef} className="h-[32rem] w-full overflow-hidden rounded-2xl" aria-label="Climate atlas map" />
      <div className="pointer-events-none absolute bottom-4 left-4 z-10 space-y-2 rounded-lg bg-white/95 px-4 py-3 text-xs text-slate-900 shadow-lg">
        <p className="font-semibold">
          {ATLAS_METRIC_LABELS[metric] ?? "Annual mean skin cooling"}
          {isGrid ? ` · ${effectiveRes}° Land Grid` : ""}
        </p>
        <div className="flex items-center gap-2">
          <span>{formatNumber(domain[0], 2)}</span>
          <span className="h-2 w-32 rounded" style={{ background: gradient }} />
          <span>{formatNumber(domain[1], 2)} {ATLAS_METRIC_UNITS[metric] ?? "°C"}</span>
        </div>
        {metric !== "overcooling_degree_hours" && (
          <p className="flex items-center gap-2">
            <span
              className={`h-3 w-3 ${isGrid ? "rounded-xs" : "rounded-full"}`}
              style={{ backgroundColor: NEGATIVE_COLOR }}
            />{" "}
            {metric === "net_comfort_benefit_degree_hours"
              ? "net comfort loss (overcooling exceeds relief)"
              : "warmer / higher load than control"}
          </p>
        )}
        <p className="flex items-center gap-2">
          <span
            className={`h-3 w-3 border-2 border-amber-500 ${
              isGrid ? "rounded-xs bg-slate-400/40" : "rounded-full bg-transparent"
            }`}
          />{" "}
          physics required (out of domain)
        </p>
      </div>
    </div>
  );
}

function num(value: unknown): number | null {
  if (value === null || value === undefined || value === "" || value === "null") return null;
  const n = Number(value);
  return Number.isFinite(n) ? n : null;
}

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;" })[c]!);
}
