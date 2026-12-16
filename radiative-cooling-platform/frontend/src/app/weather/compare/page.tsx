"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";

import { SelectField } from "@/components/forms/select-field";
import { TextField } from "@/components/forms/text-field";
import { compareWeatherSources, getCities } from "@/lib/api-client";
import {
  triggerTextDownload,
  weatherComparisonToCsv,
} from "@/lib/client-export";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import {
  AGREEMENT_TONE_CLASS,
  COMPARISON_MAX_DAYS,
  WEATHER_SOURCE_IDS,
  agreementTone,
  daySpan,
  defaultComparisonWindow,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type {
  SkyLongwaveCheck,
  WeatherComparisonResponse,
  WeatherSourceId,
} from "@/types/weather";

/** Stage 22 (ADR 0022): hour-by-hour agreement of two reanalysis sources at one site. */
export default function WeatherComparePage() {
  const window0 = useMemo(() => defaultComparisonWindow(), []);
  const [cities, setCities] = useState<City[]>([]);
  const [cityId, setCityId] = useState("");
  const [startDate, setStartDate] = useState(window0.start);
  const [endDate, setEndDate] = useState(window0.end);
  const [sourceA, setSourceA] = useState<WeatherSourceId>("open_meteo_era5");
  const [sourceB, setSourceB] = useState<WeatherSourceId>("nasa_power");
  const [result, setResult] = useState<WeatherComparisonResponse | null>(null);
  const [running, setRunning] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getCities()
      .then((response) => {
        if (disposed) return;
        setCities(response);
        setCityId((current) => current || response[0]?.id || "");
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load cities");
      });
    return () => {
      disposed = true;
    };
  }, []);

  const span = daySpan(startDate, endDate);
  const problems: string[] = [];
  if (!cityId) problems.push("Select a city.");
  if (span === 0) problems.push("End date must not be before start date.");
  if (span > COMPARISON_MAX_DAYS) problems.push(`A comparison covers at most ${COMPARISON_MAX_DAYS} days.`);
  if (sourceA === sourceB) problems.push("Choose two different sources.");

  async function submit() {
    if (problems.length > 0) return;
    setRunning(true);
    setError("");
    try {
      setResult(
        await compareWeatherSources({
          city_id: cityId,
          start_date: startDate,
          end_date: endDate,
          sources: [sourceA, sourceB],
        }),
      );
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Comparison failed");
    } finally {
      setRunning(false);
    }
  }

  const sourceOptions = WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: weatherSourceLabel(id) }));

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/weather" className="hover:text-white">Weather data</Link> /{" "}
          <span className="text-slate-200">Compare sources</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">Compare Weather Sources</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            Aligns two sources hour by hour at one site and reports bias, error and correlation per
            variable, the GHI timing lag, and how well the model sky longwave matches a source that
            provides measured-style downwelling longwave.
          </p>
        </header>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="mb-4 flex flex-wrap items-center gap-2 text-xs">
            <span className="text-slate-400">Quick window presets:</span>
            <button
              type="button"
              onClick={() => {
                setStartDate(window0.start);
                setEndDate(window0.end);
              }}
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              NH Summer Month ({window0.start.slice(0, 4)}-07)
            </button>
            <button
              type="button"
              onClick={() => {
                const yr = window0.start.slice(0, 4);
                setStartDate(`${yr}-01-01`);
                setEndDate(`${yr}-01-31`);
              }}
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              SH Summer / NH Winter ({window0.start.slice(0, 4)}-01)
            </button>
            <button
              type="button"
              onClick={() => {
                const yr = window0.start.slice(0, 4);
                setStartDate(`${yr}-01-01`);
                setEndDate(`${yr}-12-31`);
              }}
              className="rounded-lg border border-cyan-800 bg-cyan-950/50 px-3 py-1 text-cyan-300 hover:border-cyan-500"
            >
              Full Annual Reanalysis ({window0.start.slice(0, 4)}-01-01 → {window0.start.slice(0, 4)}-12-31)
            </button>
          </div>

          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-5">
            <SelectField
              label="City"
              value={cityId}
              options={
                cities.length
                  ? cities.map((city) => ({
                      value: city.id,
                      label: `${city.name}${city.custom ? " (custom)" : ""}`,
                    }))
                  : [{ value: "", label: "Loading…" }]
              }
              onChange={setCityId}
            />
            <TextField label="Start date" type="date" value={startDate} onChange={setStartDate} />
            <TextField label="End date" type="date" value={endDate}
              hint={span > 0 ? `${span} day(s), max ${COMPARISON_MAX_DAYS}` : undefined}
              onChange={setEndDate} />
            <SelectField<WeatherSourceId> label="Source A" value={sourceA} options={sourceOptions} onChange={setSourceA} />
            <SelectField<WeatherSourceId> label="Source B" value={sourceB} options={sourceOptions} onChange={setSourceB} />
          </div>

          {problems.length > 0 && cities.length > 0 && (
            <ul className="mt-4 list-inside list-disc text-sm text-amber-300">
              {problems.map((problem) => <li key={problem}>{problem}</li>)}
            </ul>
          )}

          <button
            type="button"
            onClick={() => void submit()}
            disabled={running || problems.length > 0}
            className="mt-5 rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {running ? "Comparing…" : "Compare"}
          </button>
          {running && (
            <p className="mt-2 text-xs text-slate-500">
              Uncached months are downloaded from both providers first; this can take a while.
            </p>
          )}
        </section>

        {error && (
          <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        {result && <ComparisonResult result={result} />}
      </div>
    </main>
  );
}

function ComparisonResult({ result }: { result: WeatherComparisonResponse }) {
  const [a, b] = result.sources;
  const best = result.ghi_best_lag_hours;
  const substitutionEntries = Object.entries(result.substitutions).filter(([, items]) => items.length > 0);
  const skyGroups = groupBySource(result.sky_longwave);

  return (
    <>
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <h2 className="text-xl font-semibold">
            {result.city.name} · {result.start_date} → {result.end_date}
          </h2>
          <div className="flex gap-2">
            <button
              type="button"
              onClick={() =>
                triggerTextDownload(
                  `weather-compare-${result.city.id}-${result.start_date}.csv`,
                  weatherComparisonToCsv(result),
                  "text/csv;charset=utf-8",
                )
              }
              className="rounded-lg bg-cyan-400 px-4 py-1.5 text-xs font-semibold text-slate-950"
            >
              Export CSV
            </button>
            <button
              type="button"
              onClick={() =>
                triggerTextDownload(
                  `weather-compare-${result.city.id}-${result.start_date}.json`,
                  JSON.stringify(result, null, 2),
                  "application/json;charset=utf-8",
                )
              }
              className="rounded-lg border border-slate-700 px-4 py-1.5 text-xs text-slate-200 hover:bg-slate-800"
            >
              Export JSON
            </button>
          </div>
        </div>
        <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
          <Pair label="Aligned hours" value={String(result.aligned_hours)} />
          <Pair label="Source A" value={weatherSourceLabel(a)} />
          <Pair label="Source B" value={weatherSourceLabel(b)} />
          <Pair
            label="Best GHI lag"
            value={best == null ? "—" : `${best > 0 ? "+" : ""}${best} h`}
            tone={best == null ? undefined : best === 0 ? "text-emerald-300" : "text-amber-300"}
          />
        </dl>

        <dl className="mt-4 grid gap-2 text-xs sm:grid-cols-2">
          {Object.entries(result.payload_sha256).map(([source, sha]) => (
            <div key={source}>
              <dt className="inline text-slate-500">{weatherSourceLabel(source)} payload: </dt>
              <dd className="inline font-mono text-slate-400" title={sha ?? undefined}>
                {sha ? `${sha.slice(0, 16)}…` : "—"}
              </dd>
            </div>
          ))}
        </dl>

        {result.warnings.length > 0 && (
          <ul className="mt-4 list-inside list-disc space-y-1 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-300">
            {result.warnings.map((warning) => <li key={warning}>{warning}</li>)}
          </ul>
        )}

        {substitutionEntries.length > 0 && (
          <div className="mt-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm">
            <p className="font-semibold text-amber-300">Substituted variables</p>
            {substitutionEntries.map(([source, items]) => (
              <div key={source} className="mt-2">
                <p className="text-xs text-amber-200">{weatherSourceLabel(source)}</p>
                <ul className="list-inside list-disc text-xs text-amber-300">
                  {items.map((item) => <li key={item}>{item}</li>)}
                </ul>
              </div>
            ))}
          </div>
        )}
      </section>

      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
        <h2 className="text-xl font-semibold">Variable agreement</h2>
        <p className="mt-1 text-sm text-slate-400">
          Bias is B − A. Correlation colour: |r| ≥ 0.9 good, ≥ 0.7 fair, otherwise poor.
        </p>
        <div className="mt-4 overflow-x-auto">
          <table className="w-full min-w-200 text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">Variable</th>
                <th className="px-3 py-2">n</th>
                <th className="px-3 py-2">Mean A</th>
                <th className="px-3 py-2">Mean B</th>
                <th className="px-3 py-2">Bias (B − A)</th>
                <th className="px-3 py-2">MAE</th>
                <th className="px-3 py-2">RMSE</th>
                <th className="px-3 py-2">r</th>
              </tr>
            </thead>
            <tbody>
              {result.variables.map((row) => (
                <tr key={row.variable} className="border-b border-slate-800 align-top">
                  <td className="px-3 py-2">
                    <span className="block text-slate-200">
                      {row.variable} <span className="text-xs text-slate-500">[{row.unit}]</span>
                    </span>
                    {row.note && <span className="block text-xs text-slate-500">{row.note}</span>}
                  </td>
                  <td className="px-3 py-2 text-slate-300">{row.n}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.mean_a, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.mean_b, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatSignedNumber(row.bias_b_minus_a, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.mae, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.rmse, 2)}</td>
                  <td className={`px-3 py-2 font-semibold ${AGREEMENT_TONE_CLASS[agreementTone(row)]}`}>
                    {formatNumber(row.pearson_r, 3)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <div className="grid gap-6 lg:grid-cols-[2fr_3fr]">
        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">GHI timing lag</h2>
          <p className="mt-1 text-sm text-slate-400">
            Correlation r(GHI_A(t), GHI_B(t + lag)). A best lag other than 0 h points to a
            time-stamp convention mismatch.
          </p>
          <table className="mt-4 w-full text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">Lag</th>
                <th className="px-3 py-2">n</th>
                <th className="px-3 py-2">r</th>
              </tr>
            </thead>
            <tbody>
              {result.ghi_lag.map((row) => {
                const isBest = best != null && row.lag_hours === best;
                const highlight = isBest
                  ? best === 0
                    ? "bg-emerald-950/50 text-emerald-300"
                    : "bg-amber-950/50 text-amber-300"
                  : "text-slate-300";
                return (
                  <tr key={row.lag_hours} className={`border-b border-slate-800 ${highlight}`}>
                    <td className="px-3 py-2 font-mono">
                      {row.lag_hours > 0 ? "+" : ""}
                      {row.lag_hours} h{isBest && " (best)"}
                    </td>
                    <td className="px-3 py-2">{row.n}</td>
                    <td className="px-3 py-2">{formatNumber(row.pearson_r, 3)}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Sky longwave check</h2>
          <p className="mt-1 text-sm text-slate-400">
            {result.reference_longwave_source
              ? `Model downwelling longwave from each source's weather, per sky method, against the longwave reported by ${weatherSourceLabel(result.reference_longwave_source)}.`
              : "Neither source provides downwelling longwave, so there is no reference."}
          </p>
          {skyGroups.length > 0 && (
            <div className="mt-4 overflow-x-auto">
              <table className="w-full min-w-160 text-left text-sm">
                <thead className="border-b border-slate-700 text-slate-400">
                  <tr>
                    <th className="px-3 py-2">Sky method</th>
                    <th className="px-3 py-2">n</th>
                    <th className="px-3 py-2">Model</th>
                    <th className="px-3 py-2">Reference</th>
                    <th className="px-3 py-2">Bias</th>
                    <th className="px-3 py-2">RMSE</th>
                    <th className="px-3 py-2">r</th>
                  </tr>
                </thead>
                <tbody>
                  {skyGroups.map(([source, rows]) => (
                    <SkyGroup key={source} source={source} rows={rows} />
                  ))}
                </tbody>
              </table>
              <p className="mt-2 text-xs text-slate-500">Fluxes in W/m².</p>
            </div>
          )}
        </section>
      </div>
    </>
  );
}

function SkyGroup({ source, rows }: { source: string; rows: SkyLongwaveCheck[] }) {
  return (
    <>
      <tr className="border-b border-slate-800 bg-slate-950/60">
        <td colSpan={7} className="px-3 py-2 text-xs font-semibold text-cyan-300">
          Weather from {weatherSourceLabel(source)}
        </td>
      </tr>
      {rows.map((row) => (
        <tr key={`${source}-${row.sky_method}`} className="border-b border-slate-800 text-slate-300">
          <td className="px-3 py-2 font-mono text-xs">{row.sky_method}</td>
          <td className="px-3 py-2">{row.n}</td>
          <td className="px-3 py-2">{formatNumber(row.mean_model_w_m2, 1)}</td>
          <td className="px-3 py-2">{formatNumber(row.mean_reference_w_m2, 1)}</td>
          <td className="px-3 py-2">{formatSignedNumber(row.bias_w_m2, 1)}</td>
          <td className="px-3 py-2">{formatNumber(row.rmse_w_m2, 1)}</td>
          <td className={`px-3 py-2 font-semibold ${AGREEMENT_TONE_CLASS[agreementTone(row)]}`}>
            {formatNumber(row.pearson_r, 3)}
          </td>
        </tr>
      ))}
    </>
  );
}

function groupBySource(rows: SkyLongwaveCheck[]): [string, SkyLongwaveCheck[]][] {
  const groups = new Map<string, SkyLongwaveCheck[]>();
  for (const row of rows) {
    const list = groups.get(row.source) ?? [];
    list.push(row);
    groups.set(row.source, list);
  }
  return [...groups.entries()];
}

function Pair({ label, value, tone }: { label: string; value: string; tone?: string }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className={`mt-1 ${tone ?? "text-slate-200"}`}>{value}</dd>
    </div>
  );
}
