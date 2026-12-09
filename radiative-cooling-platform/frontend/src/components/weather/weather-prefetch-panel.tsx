"use client";

import { useEffect, useMemo, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { TextField } from "@/components/forms/text-field";
import { getWeatherPrefetch, startWeatherPrefetch } from "@/lib/api-client";
import { ENVIRONMENT_PRESETS } from "@/lib/environment-assumptions";
import {
  DEFAULT_WEATHER_SOURCE,
  PREFETCH_MAX_CITIES,
  PREFETCH_MAX_MONTHS,
  WEATHER_SOURCE_IDS,
  defaultPrefetchMonths,
  isPrefetchTerminal,
  monthRange,
  prefetchProgress,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type {
  PrefetchEnvironmentPreset,
  WeatherPrefetchStatus,
  WeatherSourceId,
} from "@/types/weather";

const POLL_MS = 2000;

const ITEM_STATUS_CLASS: Record<string, string> = {
  downloaded: "text-cyan-300",
  cached: "text-emerald-300",
  failed: "text-red-300",
};

type Props = {
  cities: City[];
  /** Called once when a prefetch task reaches a terminal state. */
  onFinished: () => void;
};

/** Stage 22: warm the monthly weather cache for many cities in one Celery task. */
export function WeatherPrefetchPanel({ cities, onFinished }: Props) {
  const defaults = useMemo(() => defaultPrefetchMonths(), []);
  const [selected, setSelected] = useState<string[]>([]);
  const [filter, setFilter] = useState("");
  const [source, setSource] = useState<WeatherSourceId>(DEFAULT_WEATHER_SOURCE);
  const [startMonth, setStartMonth] = useState(defaults.start);
  const [endMonth, setEndMonth] = useState(defaults.end);
  const [preset, setPreset] = useState<PrefetchEnvironmentPreset>("open_ground_physical");
  const [startHour, setStartHour] = useState(12);
  const [durationMinutes, setDurationMinutes] = useState(120);

  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");
  const [taskId, setTaskId] = useState<string | null>(null);
  const [status, setStatus] = useState<WeatherPrefetchStatus | null>(null);
  const [pollError, setPollError] = useState("");

  const months = monthRange(startMonth, endMonth);
  const running = taskId !== null && !isPrefetchTerminal(status?.state);

  const problems: string[] = [];
  if (selected.length === 0) problems.push("Select at least one city.");
  if (selected.length > PREFETCH_MAX_CITIES) problems.push(`Select at most ${PREFETCH_MAX_CITIES} cities.`);
  if (months === 0) problems.push("End month must not be before start month.");
  if (months > PREFETCH_MAX_MONTHS) problems.push(`A prefetch covers at most ${PREFETCH_MAX_MONTHS} months.`);

  const visibleCities = useMemo(() => {
    const needle = filter.trim().toLowerCase();
    if (!needle) return cities;
    return cities.filter((city) =>
      `${city.id} ${city.name} ${city.country}`.toLowerCase().includes(needle),
    );
  }, [cities, filter]);

  useEffect(() => {
    if (!taskId) return;
    let disposed = false;
    let timer: number | undefined;

    async function poll(id: string) {
      try {
        const next = await getWeatherPrefetch(id);
        if (disposed) return;
        setStatus(next);
        setPollError("");
        if (isPrefetchTerminal(next.state)) {
          onFinished();
          return;
        }
      } catch (caught) {
        if (disposed) return;
        setPollError(caught instanceof Error ? caught.message : "Unable to load prefetch status");
      }
      timer = window.setTimeout(() => void poll(id), POLL_MS);
    }

    void poll(taskId);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [taskId, onFinished]);

  function toggle(cityId: string) {
    setSelected((list) =>
      list.includes(cityId) ? list.filter((id) => id !== cityId) : [...list, cityId],
    );
  }

  async function submit() {
    if (problems.length > 0) return;
    setSubmitting(true);
    setSubmitError("");
    setPollError("");
    try {
      const response = await startWeatherPrefetch({
        city_ids: selected,
        source,
        start_month: startMonth,
        end_month: endMonth,
        environment_preset: preset,
        local_start_hour: startHour,
        duration_minutes: durationMinutes,
      });
      setStatus({
        task_id: response.task_id,
        state: "PENDING",
        done: 0,
        total: response.total_items,
        items: [],
        summary: {},
        error: null,
      });
      setTaskId(response.task_id);
    } catch (caught) {
      setSubmitError(caught instanceof Error ? caught.message : "Unable to start prefetch");
    } finally {
      setSubmitting(false);
    }
  }

  const progress = prefetchProgress(status);
  const failed = status?.state?.toUpperCase() === "FAILURE";

  return (
    <div className="space-y-5">
      <div className="grid gap-5 lg:grid-cols-[2fr_3fr]">
        <div>
          <div className="mb-2 flex items-center justify-between text-sm text-slate-300">
            <span>
              Cities ({selected.length} selected, max {PREFETCH_MAX_CITIES})
            </span>
            {selected.length > 0 && (
              <button type="button" onClick={() => setSelected([])}
                className="text-xs text-slate-400 hover:text-white">
                Clear
              </button>
            )}
          </div>
          <input
            value={filter}
            placeholder="Filter cities…"
            onChange={(event) => setFilter(event.target.value)}
            className="mb-2 w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white outline-none focus:border-cyan-500"
          />
          <div className="max-h-64 space-y-1 overflow-y-auto rounded-lg border border-slate-800 bg-slate-950/50 p-2">
            {visibleCities.length === 0 ? (
              <p className="p-2 text-sm text-slate-500">No matching cities.</p>
            ) : (
              visibleCities.map((city) => (
                <label key={city.id}
                  className="flex cursor-pointer items-center gap-2 rounded px-2 py-1 text-sm hover:bg-slate-900">
                  <input type="checkbox" checked={selected.includes(city.id)}
                    onChange={() => toggle(city.id)} className="h-4 w-4 accent-cyan-400" />
                  <span className="text-slate-200">{city.name}</span>
                  <span className="text-xs text-slate-500">{city.country}</span>
                  {city.custom && (
                    <span className="rounded-full border border-violet-800 px-1.5 text-[10px] text-violet-300">
                      custom
                    </span>
                  )}
                  <span className="ml-auto font-mono text-xs text-slate-600">{city.id}</span>
                </label>
              ))
            )}
          </div>
        </div>

        <div className="grid content-start gap-5 md:grid-cols-2">
          <SelectField<WeatherSourceId>
            label="Weather data source"
            value={source}
            options={WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: weatherSourceLabel(id) }))}
            onChange={setSource}
          />
          <SelectField<PrefetchEnvironmentPreset>
            label="Environment preset"
            value={preset}
            options={(Object.keys(ENVIRONMENT_PRESETS) as PrefetchEnvironmentPreset[]).map((name) => ({
              value: name,
              label: ENVIRONMENT_PRESETS[name].label,
            }))}
            hint="Determines the variables requested, hence the cache key."
            onChange={setPreset}
          />
          <TextField label="Start month" type="month" value={startMonth} onChange={setStartMonth} />
          <TextField label="End month" type="month" value={endMonth}
            hint={months > 0 ? `${months} month(s) per city` : undefined} onChange={setEndMonth} />
          <NumberField label="Local start hour" value={startHour} min={0} max={23} step={1}
            hint="Same exposure window as batches and optimizations, so their cache is warmed."
            onChange={setStartHour} />
          <NumberField label="Exposure duration" suffix="min" value={durationMinutes}
            min={10} max={1440} step={10} onChange={setDurationMinutes} />
        </div>
      </div>

      {problems.length > 0 && selected.length > 0 && (
        <ul className="list-inside list-disc text-sm text-amber-300">
          {problems.map((problem) => <li key={problem}>{problem}</li>)}
        </ul>
      )}

      {submitError && (
        <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
          {submitError}
        </div>
      )}

      <button
        type="button"
        onClick={() => void submit()}
        disabled={submitting || running || problems.length > 0}
        className="rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {submitting ? "Submitting…" : running ? "Prefetch running…" : `Prefetch ${selected.length * months} month(s)`}
      </button>

      {status && (
        <div className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
          <div className="flex flex-wrap items-baseline justify-between gap-2 text-sm">
            <span className="text-slate-300">
              Task <span className="font-mono text-slate-400">{status.task_id}</span> ·{" "}
              <span className={failed ? "text-red-300" : "text-cyan-300"}>{status.state}</span>
            </span>
            <span className="text-slate-400">
              {status.done} / {status.total} · {progress}%
            </span>
          </div>
          <div className="mt-3 h-2 w-full overflow-hidden rounded-full bg-slate-800">
            <div
              className={`h-full rounded-full transition-all ${failed ? "bg-red-500" : "bg-cyan-400"}`}
              style={{ width: `${progress}%` }}
            />
          </div>

          {(status.summary.total ?? 0) > 0 && (
            <p className="mt-3 text-sm text-slate-400">
              {status.summary.downloaded ?? 0} downloaded · {status.summary.cached ?? 0} cached ·{" "}
              <span className={(status.summary.failed ?? 0) > 0 ? "text-red-300" : ""}>
                {status.summary.failed ?? 0} failed
              </span>
            </p>
          )}

          {status.error && <p className="mt-3 text-sm text-red-300">{status.error}</p>}
          {pollError && <p className="mt-3 text-sm text-amber-300">{pollError}</p>}

          {status.items.length > 0 && (
            <div className="mt-4 max-h-80 overflow-auto">
              <table className="w-full min-w-160 text-left text-sm">
                <thead className="border-b border-slate-700 text-slate-400">
                  <tr>
                    <th className="px-3 py-2">City</th>
                    <th className="px-3 py-2">Month</th>
                    <th className="px-3 py-2">Status</th>
                    <th className="px-3 py-2">Points</th>
                    <th className="px-3 py-2">Gaps</th>
                    <th className="px-3 py-2">Payload</th>
                  </tr>
                </thead>
                <tbody>
                  {status.items.map((item) => (
                    <tr key={`${item.city_id}-${item.source}-${item.year}-${item.month}`}
                      className="border-b border-slate-800 align-top">
                      <td className="px-3 py-2 font-mono text-slate-200">{item.city_id}</td>
                      <td className="px-3 py-2 font-mono text-slate-300">
                        {item.year}-{String(item.month).padStart(2, "0")}
                      </td>
                      <td className={`px-3 py-2 ${ITEM_STATUS_CLASS[item.status] ?? "text-slate-300"}`}>
                        {item.status}
                        {item.error && <span className="block text-xs text-red-300">{item.error}</span>}
                      </td>
                      <td className="px-3 py-2 text-slate-300">{item.point_count ?? "—"}</td>
                      <td className={`px-3 py-2 ${(item.gap_count ?? 0) > 0 ? "text-amber-300" : "text-slate-300"}`}>
                        {item.gap_count ?? "—"}
                      </td>
                      <td className="px-3 py-2 font-mono text-xs text-slate-500" title={item.payload_sha256 ?? undefined}>
                        {item.payload_sha256 ? `${item.payload_sha256.slice(0, 12)}…` : "—"}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
