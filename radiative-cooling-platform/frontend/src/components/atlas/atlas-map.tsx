"use client";

import { useEffect, useMemo, useRef } from "react";
import type * as GeoJSON from "geojson";
import * as maplibregl from "maplibre-gl";

import {
  type AtlasMapMetric,
  ATLAS_METRIC_LABELS,
  COOLING_HIGH_RGB,
  COOLING_LOW_RGB,
  NEGATIVE_COLOR,
  coolingDomainFor,
  toFeatureCollection,
} from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasCityPrediction } from "@/types/atlas";

const SOURCE_ID = "atlas-cities";
const LAYER_ID = "atlas-city-circles";

export default function AtlasMap({
  cities,
  metric = "annual_mean_skin_cooling_c",
}: {
  cities: AtlasCityPrediction[];
  metric?: AtlasMapMetric;
}) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const data = useMemo(() => toFeatureCollection(cities, metric), [cities, metric]);
  const domain = useMemo(() => coolingDomainFor(cities, metric), [cities, metric]);
  const dataRef = useRef<GeoJSON.FeatureCollection>(data);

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

    map.on("load", () => {
      map.addSource(SOURCE_ID, { type: "geojson", data: dataRef.current });
      map.addLayer({
        id: LAYER_ID,
        type: "circle",
        source: SOURCE_ID,
        paint: {
          "circle-radius": 8,
          "circle-color": ["get", "color"],
          "circle-opacity": ["get", "opacity"],
          "circle-stroke-color": ["get", "stroke"],
          "circle-stroke-width": ["get", "stroke_width"],
        },
      });

      map.on("click", LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature || feature.geometry.type !== "Point") return;
        const p = (feature.properties ?? {}) as Record<string, unknown>;
        const coordinates = (feature.geometry as GeoJSON.Point).coordinates.slice() as [number, number];
        while (Math.abs(event.lngLat.lng - coordinates[0]) > 180) {
          coordinates[0] += event.lngLat.lng > coordinates[0] ? 360 : -360;
        }
        const trusted = p.source === "surrogate";
        const share = num(p.in_domain_share);

        new maplibregl.Popup({ closeButton: true, closeOnClick: true, maxWidth: "320px" })
          .setLngLat(coordinates)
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
              <div><strong>Adaptation rate:</strong> ${formatNumber(num(p.adaptation_rate_percent), 0, " %")}</div>
              <div><strong>In-domain weight:</strong> ${share === null ? "—" : `${(share * 100).toFixed(0)} %`}</div>
              <div><strong>Rank:</strong> ${num(p.rank) ?? "—"}</div>
              <div style="margin-top:4px;color:${trusted ? "#047857" : "#b45309"}">
                ${trusted ? "Surrogate value" : "Physics required (indicative only)"}
              </div>
            </div>`)
          .addTo(map);
      });
      map.on("mouseenter", LAYER_ID, () => { map.getCanvas().style.cursor = "pointer"; });
      map.on("mouseleave", LAYER_ID, () => { map.getCanvas().style.cursor = ""; });
    });

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    dataRef.current = data;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded()) return;
    (map.getSource(SOURCE_ID) as maplibregl.GeoJSONSource | undefined)?.setData(data);
  }, [data]);

  const gradient = `linear-gradient(to right, rgb(${COOLING_LOW_RGB.join(",")}), rgb(${COOLING_HIGH_RGB.join(",")}))`;

  return (
    <div className="relative">
      <div ref={containerRef} className="h-[32rem] w-full overflow-hidden rounded-2xl" aria-label="Climate atlas map" />
      <div className="pointer-events-none absolute bottom-4 left-4 z-10 space-y-2 rounded-lg bg-white/95 px-4 py-3 text-xs text-slate-900 shadow-lg">
        <p className="font-semibold">{ATLAS_METRIC_LABELS[metric] ?? "Annual mean skin cooling"}</p>
        <div className="flex items-center gap-2">
          <span>{formatNumber(domain[0], 2)}</span>
          <span className="h-2 w-32 rounded" style={{ background: gradient }} />
          <span>{formatNumber(domain[1], 2)} °C</span>
        </div>
        <p className="flex items-center gap-2">
          <span className="h-3 w-3 rounded-full" style={{ backgroundColor: NEGATIVE_COLOR }} /> warmer than control
        </p>
        <p className="flex items-center gap-2">
          <span className="h-3 w-3 rounded-full border-2 border-amber-500 bg-transparent" /> physics required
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