"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";

import { CustomSitesPanel } from "@/components/weather/custom-sites-panel";
import { WeatherCatalogPanel } from "@/components/weather/weather-catalog-panel";
import { WeatherHistoryPanel } from "@/components/weather/weather-history-panel";
import { WeatherPrefetchPanel } from "@/components/weather/weather-prefetch-panel";
import { WeatherRefreshPanel } from "@/components/weather/weather-refresh-panel";
import { WeatherSourcesTable } from "@/components/weather/weather-sources-table";
import { getCities, getWeatherSources } from "@/lib/api-client";
import type { City } from "@/types/simulation";
import type { WeatherSourceInfo } from "@/types/weather";

/** Stage 22, 24 & 26 (ADR 0022/0024/0026): weather sources, hourly explorer, schedule & refresh, custom sites, prefetch and catalog. */
export default function WeatherDataPage() {
  const [sources, setSources] = useState<WeatherSourceInfo[] | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [citiesVersion, setCitiesVersion] = useState(0);
  const [catalogVersion, setCatalogVersion] = useState(0);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getWeatherSources()
      .then((response) => {
        if (!disposed) setSources(response);
      })
      .catch((caught: unknown) => {
        if (!disposed)
          setError(caught instanceof Error ? caught.message : "Unable to load sources");
      });
    return () => {
      disposed = true;
    };
  }, []);

  useEffect(() => {
    let disposed = false;
    getCities()
      .then((response) => {
        if (!disposed) setCities(response);
      })
      .catch((caught: unknown) => {
        if (!disposed)
          setError(caught instanceof Error ? caught.message : "Unable to load cities");
      });
    return () => {
      disposed = true;
    };
  }, [citiesVersion]);

  const refreshCities = useCallback(() => setCitiesVersion((value) => value + 1), []);
  const refreshCatalog = useCallback(() => setCatalogVersion((value) => value + 1), []);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl space-y-8 px-6 py-10">
        <header className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">
              Stage 22, 24 &amp; 26 · ADR 0022 / ADR 0024 / ADR 0026
            </p>
            <h1 className="mt-2 text-3xl font-bold">Weather Data</h1>
            <p className="mt-3 max-w-3xl text-slate-400">
              Historical reanalysis and near-real-time NWP sources, interactive
              hourly series inspection and CSV/JSON export, live scheduled and
              on-demand updates, user-registered sites, bulk prefetch, and cache
              catalog.
            </p>
          </div>
          <Link
            href="/weather/compare"
            className="rounded-xl border border-cyan-700 px-5 py-2.5 text-sm font-semibold text-cyan-300 hover:bg-cyan-950"
          >
            Compare sources →
          </Link>
        </header>

        {error && (
          <div
            role="alert"
            className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300"
          >
            {error}
          </div>
        )}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-4 text-xl font-semibold">Sources</h2>
          {sources === null ? (
            <p className="text-sm text-slate-400">Loading…</p>
          ) : (
            <WeatherSourcesTable sources={sources} />
          )}
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Hourly Meteorological Time-Series Explorer &amp; Export
          </h2>
          <p className="mb-5 mt-1 text-sm text-slate-400">
            Inspect cleaned hourly temperature, humidity, wind, shortwave
            (GHI/DNI/DHI), cloud cover, soil temperature, and CERES downwelling
            longwave for any city and export raw CSV, JSON, or Apache Parquet tables.
          </p>
          <WeatherHistoryPanel cities={cities} onFetched={refreshCatalog} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Scheduled &amp; On-Demand Recent Weather Refresh
          </h2>
          <p className="mb-5 mt-1 text-sm text-slate-400">
            Configure background Celery Beat schedules or update trailing 7-day
            near-real-time weather (Open-Meteo Forecast, 0-day latency) and the
            latest complete reanalysis month on demand.
          </p>
          <WeatherRefreshPanel cities={cities} onFinished={refreshCatalog} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-4 text-xl font-semibold">Custom sites</h2>
          <CustomSitesPanel onSitesChanged={refreshCities} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Bulk Historical Prefetch</h2>
          <p className="mb-5 mt-1 text-sm text-slate-400">
            Downloads whole months per city into the local cache so later batches,
            optimizations and screenings start without network access. Already
            cached months are skipped.
          </p>
          <WeatherPrefetchPanel cities={cities} onFinished={refreshCatalog} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-4 text-xl font-semibold">Cache catalog</h2>
          <WeatherCatalogPanel cities={cities} version={catalogVersion} />
        </section>
      </div>
    </main>
  );
}
