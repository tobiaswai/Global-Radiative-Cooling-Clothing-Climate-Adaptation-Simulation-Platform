"use client";

import { useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  getWeatherHistory,
  getWeatherHistoryExportUrl,
} from "@/lib/api-client";
import { triggerTextDownload, weatherHistoryToCsv } from "@/lib/client-export";
import { formatNumber } from "@/lib/format";
import {
  WEATHER_SOURCE_IDS,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City, WeatherTimeSeries } from "@/types/simulation";
import type { WeatherSourceId } from "@/types/weather";

type Props = {
  cities: City[];
  onFetched?: () => void;
};

/**
 * Stage 26 (ADR 0026): interactive inspection and raw CSV/JSON download of
 * cleaned hourly meteorological boundary series (§4.1, §4.3).
 */
export function WeatherHistoryPanel({ cities, onFetched }: Props) {
  const [cityId, setCityId] = useState("dubai");
  const [source, setSource] = useState<WeatherSourceId>("open_meteo_era5");
  const [startTimeLocal, setStartTimeLocal] = useState("2023-07-15T00:00");
  const [durationMinutes, setDurationMinutes] = useState(1440);
  const [series, setSeries] = useState<WeatherTimeSeries | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleInspect() {
    if (loading || !cityId || !startTimeLocal) return;
    setLoading(true);
    setError("");
    try {
      const data = await getWeatherHistory(
        cityId,
        startTimeLocal,
        durationMinutes,
        {
          source,
          includePhysicalExtras: true,
        },
      );
      setSeries(data);
      onFetched?.();
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Unable to load hourly weather series",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-5">
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <SelectField
          label="City"
          value={cityId}
          options={cities.map((c) => ({
            value: c.id,
            label: `${c.name} (${c.elevation_m} m)`,
          }))}
          onChange={setCityId}
        />
        <SelectField<WeatherSourceId>
          label="Weather source"
          value={source}
          options={WEATHER_SOURCE_IDS.map((id) => ({
            value: id,
            label: weatherSourceLabel(id),
          }))}
          onChange={setSource}
        />
        <label className="block">
          <span className="mb-2 block text-sm text-slate-300">
            Local start time
          </span>
          <input
            type="datetime-local"
            value={startTimeLocal}
            onChange={(e) => setStartTimeLocal(e.target.value)}
            className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
          />
        </label>
        <NumberField
          label="Window duration"
          suffix="min"
          value={durationMinutes}
          min={60}
          max={1440}
          step={60}
          onChange={setDurationMinutes}
        />
      </div>

      <div className="flex flex-wrap items-center gap-3">
        <button
          type="button"
          onClick={() => void handleInspect()}
          disabled={loading || cities.length === 0}
          className="rounded-xl bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
        >
          {loading ? "Loading hourly series..." : "Load Hourly Weather Series"}
        </button>
        {series && (
          <>
            <button
              type="button"
              onClick={() =>
                triggerTextDownload(
                  `weather-${series.city.id}-${source}.csv`,
                  weatherHistoryToCsv(series),
                  "text/csv;charset=utf-8",
                )
              }
              className="rounded-xl border border-cyan-700 px-4 py-2 text-xs font-semibold text-cyan-300 hover:bg-cyan-950"
            >
              Export Loaded CSV
            </button>
            <a
              href={getWeatherHistoryExportUrl(
                cityId,
                startTimeLocal,
                durationMinutes,
                source,
                "json",
              )}
              className="rounded-xl border border-slate-700 px-4 py-2 text-xs text-slate-200 hover:bg-slate-800"
            >
              Download Raw JSON
            </a>
            <span className="font-mono text-xs text-slate-400">
              {series.points.length} hourly point(s) ·{" "}
              {series.source.from_cache ? "from cache" : "downloaded"} · SHA-256{" "}
              {series.source.payload_sha256?.slice(0, 12) ?? "—"}…
            </span>
          </>
        )}
      </div>

      {error && (
        <div
          role="alert"
          className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300"
        >
          {error}
        </div>
      )}

      {series && series.points.length > 0 && (
        <div className="max-h-80 overflow-auto rounded-xl border border-slate-800 bg-slate-950 p-3">
          <table className="w-full text-left text-xs">
            <thead className="sticky top-0 border-b border-slate-800 bg-slate-950 text-slate-400">
              <tr>
                <th className="px-2 py-1.5">Local Timestamp</th>
                <th className="px-2 py-1.5">T_air (°C)</th>
                <th className="px-2 py-1.5">RH (%)</th>
                <th className="px-2 py-1.5">Wind (m/s)</th>
                <th className="px-2 py-1.5">GHI (W/m²)</th>
                <th className="px-2 py-1.5">DNI (W/m²)</th>
                <th className="px-2 py-1.5">DHI (W/m²)</th>
                <th className="px-2 py-1.5">Cloud (%)</th>
                <th className="px-2 py-1.5">T_soil (°C)</th>
                <th className="px-2 py-1.5">LW↓ (W/m²)</th>
              </tr>
            </thead>
            <tbody>
              {series.points.map((pt) => (
                <tr key={pt.timestamp} className="border-b border-slate-900 font-mono">
                  <td className="px-2 py-1.5 text-slate-200">
                    {pt.timestamp.slice(0, 19).replace("T", " ")}
                  </td>
                  <td className="px-2 py-1.5 text-cyan-300">
                    {formatNumber(pt.air_temperature_c, 1)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.relative_humidity_percent, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.wind_speed_m_s, 2)}
                  </td>
                  <td className="px-2 py-1.5 text-amber-300">
                    {formatNumber(pt.ghi_w_m2, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.dni_w_m2, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.diffuse_radiation_w_m2, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-400">
                    {pt.cloud_cover_percent != null
                      ? formatNumber(pt.cloud_cover_percent, 0)
                      : "—"}
                  </td>
                  <td className="px-2 py-1.5 text-slate-400">
                    {pt.soil_temperature_c != null
                      ? formatNumber(pt.soil_temperature_c, 1)
                      : "—"}
                  </td>
                  <td className="px-2 py-1.5 text-emerald-300">
                    {pt.longwave_down_w_m2 != null
                      ? formatNumber(pt.longwave_down_w_m2, 1)
                      : "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
