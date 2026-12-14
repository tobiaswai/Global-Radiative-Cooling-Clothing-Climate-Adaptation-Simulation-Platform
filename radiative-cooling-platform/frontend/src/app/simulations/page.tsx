"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";

import { getSimulationJobs } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import {
  MAX_COMPARED_SIMULATIONS,
  MIN_COMPARED_SIMULATIONS,
  toggleComparedJobId,
} from "@/lib/simulation-comparison";
import { weatherSourceLabel } from "@/lib/weather-sources";
import type { SimulationJob } from "@/types/simulation";

export default function SimulationJobsPage() {
  const [jobs, setJobs] = useState<SimulationJob[]>([]);
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [cityFilter, setCityFilter] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;

    async function loadJobs() {
      try {
        const response = await getSimulationJobs(50, 0);
        if (!disposed) {
          setJobs(response.items);
          setError("");
        }
      } catch (caught) {
        if (!disposed) {
          setError(caught instanceof Error ? caught.message : "Unable to load jobs");
        }
      } finally {
        if (!disposed) setLoading(false);
      }
    }

    void loadJobs();
    const timer = window.setInterval(loadJobs, 5000);
    return () => {
      disposed = true;
      window.clearInterval(timer);
    };
  }, []);

  const cities = useMemo(
    () => Array.from(new Set(jobs.map((j) => j.city_id))).sort(),
    [jobs],
  );

  const visibleJobs = useMemo(
    () => (cityFilter ? jobs.filter((j) => j.city_id === cityFilter) : jobs),
    [jobs, cityFilter],
  );

  const canCompare = selectedIds.length >= MIN_COMPARED_SIMULATIONS;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Simulation Jobs</p>
            <h1 className="mt-2 text-3xl font-bold">Transient Simulation Jobs</h1>
            <p className="mt-1 text-sm text-slate-400">
              Select {MIN_COMPARED_SIMULATIONS}-{MAX_COMPARED_SIMULATIONS} completed runs to compare
              multiple materials, cities, seasons, or weather sources side by side.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <select
              value={cityFilter}
              onChange={(e) => setCityFilter(e.target.value)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-slate-200"
            >
              <option value="">All cities</option>
              {cities.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>

            {selectedIds.length > 0 && (
              <button
                type="button"
                onClick={() => setSelectedIds([])}
                className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800"
              >
                Clear ({selectedIds.length})
              </button>
            )}

            {canCompare ? (
              <Link
                href={`/simulations/compare?ids=${selectedIds.join(",")}`}
                className="rounded-lg border border-cyan-600 bg-cyan-950 px-5 py-2.5 font-semibold text-cyan-300 hover:bg-cyan-900"
              >
                Compare Selected ({selectedIds.length})
              </Link>
            ) : (
              <span className="rounded-lg border border-slate-800 px-4 py-2.5 text-sm text-slate-500">
                Compare ({selectedIds.length}/{MIN_COMPARED_SIMULATIONS}+)
              </span>
            )}

            <Link
              href="/simulations/weather"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
            >
              New Simulation
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-x-auto rounded-2xl border border-slate-800">
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-900 text-slate-400">
              <tr>
                <th className="px-4 py-4">Compare</th>
                <th className="px-4 py-4">Job</th>
                <th className="px-4 py-4">City &amp; Window</th>
                <th className="px-4 py-4">RC Garment</th>
                <th className="px-4 py-4">Weather Source</th>
                <th className="px-4 py-4">Mean Skin Cooling</th>
                <th className="px-4 py-4">Status</th>
                <th className="px-4 py-4">Actions</th>
              </tr>
            </thead>

            <tbody>
              {visibleJobs.map((job) => {
                const checked = selectedIds.includes(job.id);
                const disabled =
                  job.status !== "completed" ||
                  (!checked && selectedIds.length >= MAX_COMPARED_SIMULATIONS);
                const meanCooling = job.summary?.average_skin_temperature_improvement_c;

                return (
                  <tr key={job.id} className="border-t border-slate-800">
                    <td className="px-4 py-4">
                      <input
                        type="checkbox"
                        aria-label={`Select job ${job.id}`}
                        checked={checked}
                        disabled={disabled}
                        onChange={() =>
                          setSelectedIds((prev) => toggleComparedJobId(prev, job.id))
                        }
                        className="h-4 w-4 accent-cyan-400 disabled:opacity-40"
                      />
                    </td>

                    <td className="px-4 py-4">
                      <Link
                        href={`/simulations/${job.id}`}
                        className="font-mono font-medium text-cyan-300 hover:underline"
                      >
                        {job.id.slice(0, 8)}
                      </Link>
                      <p className="mt-0.5 text-xs text-slate-500">
                        {new Date(job.created_at).toLocaleString()}
                      </p>
                    </td>

                    <td className="px-4 py-4">
                      <span className="font-medium text-slate-200">{job.city_id}</span>
                      {job.start_time_local && (
                        <p className="mt-0.5 font-mono text-xs text-slate-400">
                          {job.start_time_local.slice(0, 16).replace("T", " ")}
                          {job.duration_minutes ? ` · ${job.duration_minutes} min` : ""}
                        </p>
                      )}
                    </td>

                    <td className="px-4 py-4 text-slate-200">
                      {job.rc_material_name ?? "-"}
                    </td>

                    <td className="px-4 py-4">
                      <span className="rounded-full border border-slate-700 px-2.5 py-0.5 text-xs text-slate-300">
                        {job.weather_source === "nasa_power"
                          ? "NASA POWER"
                          : weatherSourceLabel(job.weather_source).split(" ")[0]}
                      </span>
                    </td>

                    <td className="px-4 py-4 font-mono text-cyan-300">
                      {meanCooling != null ? `${formatNumber(meanCooling, 3)} °C` : "-"}
                    </td>

                    <td className="px-4 py-4">
                      <StatusBadge status={job.status} />
                    </td>

                    <td className="px-4 py-4">
                      <Link
                        href={`/simulations/weather?from=${job.id}`}
                        className="text-xs text-slate-300 underline hover:text-cyan-300"
                      >
                        Duplicate &amp; edit
                      </Link>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>

          {loading && (
            <div className="p-10 text-center text-slate-400">Loading...</div>
          )}
        </section>
      </div>
    </main>
  );
}

function StatusBadge({ status }: { status: string }) {
  const colors: Record<string, string> = {
    completed: "bg-emerald-950 text-emerald-300",
    running: "bg-cyan-950 text-cyan-300",
    queued: "bg-amber-950 text-amber-300",
    failed: "bg-red-950 text-red-300",
    cancelled: "bg-slate-800 text-slate-300",
  };

  return (
    <span
      className={`rounded-full px-3 py-1 text-xs font-medium ${
        colors[status] ?? "bg-slate-800 text-slate-300"
      }`}
    >
      {status}
    </span>
  );
}
