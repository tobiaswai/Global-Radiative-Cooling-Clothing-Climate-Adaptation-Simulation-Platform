"use client";

import { useEffect, useState } from "react";

import { SelectField } from "@/components/forms/select-field";
import {
  getWeatherRefreshConfig,
  triggerWeatherRefresh,
} from "@/lib/api-client";
import {
  WEATHER_SOURCE_IDS,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type {
  WeatherRefreshConfigResponse,
  WeatherRefreshMode,
  WeatherRefreshResponse,
  WeatherSourceId,
} from "@/types/weather";

type WeatherRefreshPanelProps = {
  cities: City[];
  onFinished?: () => void;
};

/**
 * Stage 24 (ADR 0024): scheduled weather update inspection and immediate
 * on-demand refresh across historical reanalysis or near-real-time NWP sources.
 */
export function WeatherRefreshPanel({ cities, onFinished }: WeatherRefreshPanelProps) {
  const [config, setConfig] = useState<WeatherRefreshConfigResponse | null>(null);
  const [selectedCities, setSelectedCities] = useState<string[]>([]);
  const [source, setSource] = useState<WeatherSourceId>("open_meteo_forecast");
  const [mode, setMode] = useState<WeatherRefreshMode>("recent_7d");
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState<WeatherRefreshResponse | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getWeatherRefreshConfig()
      .then((cfg) => {
        if (disposed) return;
        setConfig(cfg);
        setSelectedCities(cfg.default_on_demand_city_ids.slice(0, 4));
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(
            caught instanceof Error
              ? caught.message
              : "Unable to load refresh configuration",
          );
        }
      });
    return () => {
      disposed = true;
    };
  }, []);

  function toggleCity(cityId: string) {
    setSelectedCities((current) => {
      if (current.includes(cityId)) {
        return current.filter((id) => id !== cityId);
      }
      if (current.length >= 8) return current;
      return [...current, cityId];
    });
  }

  async function handleRefresh() {
    if (running || selectedCities.length === 0) return;
    setRunning(true);
    setError("");
    try {
      const res = await triggerWeatherRefresh({
        city_ids: selectedCities,
        sources: [source],
        mode,
      });
      setResult(res);
      onFinished?.();
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "On-demand weather refresh failed",
      );
    } finally {
      setRunning(false);
    }
  }

  return (
    <div className="space-y-5">
      {config && (
        <div className="grid gap-4 rounded-xl border border-slate-800 bg-slate-950/60 p-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
          <div>
            <p className="text-xs text-slate-500">Scheduled Celery Beat Refresh</p>
            <p
              className={`mt-1 font-semibold ${
                config.scheduled_enabled ? "text-emerald-300" : "text-slate-300"
              }`}
            >
              {config.scheduled_enabled
                ? `Enabled (every ${Math.round(config.interval_seconds / 3600)} h)`
                : "Disabled (on-demand active)"}
            </p>
          </div>
          {WEATHER_SOURCE_IDS.map((srcId) => (
            <div key={srcId}>
              <p className="text-xs text-slate-500">{weatherSourceLabel(srcId)}</p>
              <p className="mt-1 font-mono text-xs text-cyan-300">
                latest complete month:{" "}
                {config.latest_complete_month_by_source[srcId] ?? "—"}
              </p>
            </div>
          ))}
        </div>
      )}

      <div className="grid gap-5 md:grid-cols-2">
        <SelectField<WeatherSourceId>
          label="Source to refresh"
          value={source}
          options={WEATHER_SOURCE_IDS.map((id) => ({
            value: id,
            label: weatherSourceLabel(id),
          }))}
          onChange={setSource}
        />
        <SelectField<WeatherRefreshMode>
          label="Refresh window"
          value={mode}
          options={[
            {
              value: "recent_7d",
              label: "Recent 7-day rolling window (0-day latency on Open-Meteo Forecast)",
            },
            {
              value: "latest_complete_month",
              label: "Latest complete calendar month (batch & optimizer cache parity)",
            },
          ]}
          onChange={setMode}
        />
      </div>

      <div>
        <p className="mb-2 text-sm text-slate-300">
          Target cities ({selectedCities.length} selected, up to 8 per on-demand call)
        </p>
        <div className="flex flex-wrap gap-2">
          {cities.map((city) => {
            const active = selectedCities.includes(city.id);
            return (
              <button
                key={city.id}
                type="button"
                onClick={() => toggleCity(city.id)}
                className={`rounded-full border px-3 py-1 text-xs transition ${
                  active
                    ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                    : "border-slate-700 bg-slate-950 text-slate-400 hover:border-slate-600"
                }`}
              >
                {city.name}
              </button>
            );
          })}
        </div>
      </div>

      <div className="flex flex-wrap items-center gap-4">
        <button
          type="button"
          onClick={() => void handleRefresh()}
          disabled={running || selectedCities.length === 0}
          className="rounded-xl bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {running ? "Refreshing weather cache..." : "Refresh Recent Weather Now"}
        </button>
        {result && (
          <span className="text-xs text-slate-300">
            Updated {new Date(result.refreshed_at).toLocaleTimeString()} ·{" "}
            <span className="text-emerald-300">
              {result.summary.downloaded ?? 0} downloaded
            </span>{" "}
            · <span className="text-cyan-300">{result.summary.cached ?? 0} cached</span> ·{" "}
            <span className="text-red-300">{result.summary.failed ?? 0} failed</span>
          </span>
        )}
      </div>

      {error && (
        <div className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
          {error}
        </div>
      )}

      {result && result.items.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-slate-800 bg-slate-950 p-3">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-800 text-slate-400">
              <tr>
                <th className="px-2 py-1.5">City</th>
                <th className="px-2 py-1.5">Source</th>
                <th className="px-2 py-1.5">Period</th>
                <th className="px-2 py-1.5">Status</th>
                <th className="px-2 py-1.5">Hourly points</th>
                <th className="px-2 py-1.5">Payload SHA-256</th>
              </tr>
            </thead>
            <tbody>
              {result.items.map((item) => (
                <tr
                  key={`${item.city_id}-${item.source}-${item.year}-${item.month}`}
                  className="border-b border-slate-900"
                >
                  <td className="px-2 py-1.5 font-medium text-slate-200">{item.city_id}</td>
                  <td className="px-2 py-1.5 text-slate-400">
                    {weatherSourceLabel(item.source)}
                  </td>
                  <td className="px-2 py-1.5 font-mono text-slate-400">
                    {item.year}-{String(item.month).padStart(2, "0")}
                  </td>
                  <td
                    className={`px-2 py-1.5 font-medium ${
                      item.status === "failed"
                        ? "text-red-300"
                        : item.status === "downloaded"
                          ? "text-emerald-300"
                          : "text-cyan-300"
                    }`}
                  >
                    {item.status}
                    {item.error ? `: ${item.error}` : ""}
                  </td>
                  <td className="px-2 py-1.5 font-mono">{item.point_count ?? 0}</td>
                  <td className="px-2 py-1.5 font-mono text-slate-500">
                    {item.payload_sha256 ? `${item.payload_sha256.slice(0, 12)}…` : "—"}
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
