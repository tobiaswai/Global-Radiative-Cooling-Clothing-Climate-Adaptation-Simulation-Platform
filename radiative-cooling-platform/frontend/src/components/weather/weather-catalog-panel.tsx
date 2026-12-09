"use client";

import { useEffect, useMemo, useState } from "react";

import { SelectField } from "@/components/forms/select-field";
import { getWeatherCatalog } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import { WEATHER_SOURCE_IDS, formatBytes, weatherSourceLabel } from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type { WeatherCatalogResponse } from "@/types/weather";

type Props = {
  cities: City[];
  /** Bump to reload, e.g. after a prefetch finished. */
  version: number;
};

/** Stage 22: index of cached weather payloads (one row per cache file). */
export function WeatherCatalogPanel({ cities, version }: Props) {
  const [cityId, setCityId] = useState("");
  const [source, setSource] = useState("");
  const [catalog, setCatalog] = useState<WeatherCatalogResponse | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getWeatherCatalog({ cityId: cityId || undefined, source: source || undefined })
      .then((response) => {
        if (disposed) return;
        setCatalog(response);
        setError("");
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load catalog");
      });
    return () => {
      disposed = true;
    };
  }, [cityId, source, version]);

  const cityOptions = useMemo(
    () => [
      { value: "", label: "All cities" },
      ...cities.map((city) => ({ value: city.id, label: `${city.name} (${city.id})` })),
    ],
    [cities],
  );

  const entries = catalog?.entries ?? [];

  return (
    <div className="space-y-4">
      <div className="grid gap-5 md:grid-cols-3">
        <SelectField label="City" value={cityId} options={cityOptions} onChange={setCityId} />
        <SelectField
          label="Source"
          value={source}
          options={[
            { value: "", label: "All sources" },
            ...WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: weatherSourceLabel(id) })),
          ]}
          onChange={setSource}
        />
        <div className="rounded-lg border border-slate-800 bg-slate-950/50 p-3 text-sm">
          <p className="text-slate-500">Cached payloads</p>
          <p className="mt-1 text-lg font-semibold text-cyan-300">
            {entries.length} · {formatBytes(catalog?.total_bytes)}
          </p>
        </div>
      </div>

      {error && (
        <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
          {error}
        </div>
      )}

      {catalog && catalog.unindexed_payloads > 0 && (
        <p className="text-sm text-amber-300">
          {catalog.unindexed_payloads} cached payload file(s) have no catalog entry (for example,
          cached before Stage 22) and are not listed or counted in the total size.
        </p>
      )}

      {!catalog ? (
        <p className="text-sm text-slate-400">Loading…</p>
      ) : entries.length === 0 ? (
        <p className="text-sm text-slate-400">No cached payloads match the filters.</p>
      ) : (
        <div className="max-h-120 overflow-auto">
          <table className="w-full min-w-200 text-left text-sm">
            <thead className="sticky top-0 border-b border-slate-700 bg-slate-900 text-slate-400">
              <tr>
                <th className="px-3 py-2">City</th>
                <th className="px-3 py-2">Source</th>
                <th className="px-3 py-2">Dates</th>
                <th className="px-3 py-2">Points</th>
                <th className="px-3 py-2">Gaps</th>
                <th className="px-3 py-2">Variables</th>
                <th className="px-3 py-2">Size</th>
                <th className="px-3 py-2">Payload</th>
                <th className="px-3 py-2">Recorded</th>
              </tr>
            </thead>
            <tbody>
              {entries.map((entry) => (
                <tr key={entry.cache_file} className="border-b border-slate-800 align-top">
                  <td className="px-3 py-2 font-mono text-slate-200">{entry.city_id}</td>
                  <td className="px-3 py-2 text-slate-300">{weatherSourceLabel(entry.source)}</td>
                  <td className="px-3 py-2 font-mono text-xs text-slate-300">
                    {entry.start_date ?? "?"} → {entry.end_date ?? "?"}
                  </td>
                  <td className="px-3 py-2 text-slate-300">{entry.point_count}</td>
                  <td className={`px-3 py-2 ${entry.gap_count > 0 ? "text-amber-300" : "text-slate-300"}`}
                    title={entry.missing_steps > 0 ? `${entry.missing_steps} missing step(s)` : undefined}>
                    {entry.gap_count}
                  </td>
                  <td className="px-3 py-2 text-slate-300" title={entry.variables.join(", ")}>
                    {entry.variables.length}
                  </td>
                  <td className="px-3 py-2 text-slate-300">{formatBytes(entry.byte_size)}</td>
                  <td className="px-3 py-2 font-mono text-xs text-slate-500" title={entry.payload_sha256 ?? entry.cache_file}>
                    {entry.payload_sha256 ? `${entry.payload_sha256.slice(0, 12)}…` : "—"}
                  </td>
                  <td className="px-3 py-2 text-slate-400">{formatRelativeTime(entry.recorded_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
