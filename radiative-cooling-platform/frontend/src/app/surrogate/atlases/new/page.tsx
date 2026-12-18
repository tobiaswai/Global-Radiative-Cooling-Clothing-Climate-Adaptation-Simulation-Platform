"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { createAtlas, estimateAtlas, getCities, getSurrogateModel, listSurrogateModels } from "@/lib/api-client";
import {
  aggregateRuleMismatch,
  describeAggregateRule,
  exposureFromAggregateRule,
  isAtlasCapable,
  trustsAggregateValues,
} from "@/lib/atlas";
import { acceptedUses } from "@/lib/screening";
import {
  formatSurrogateModelOptionLabel,
  pickPreferredSurrogateModel,
} from "@/lib/surrogate-context";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import { TEMPORAL_LABELS, formatYears, modelTemporalStatus } from "@/lib/temporal";
import {
  ALLOWED_GRID_RESOLUTIONS,
  MAX_GRID_POINTS,
  type AtlasCreate,
  type AtlasEstimate,
  type AtlasGridSpec,
} from "@/types/atlas";
import type { ExposureMatchMode } from "@/types/global-batch";
import type { City } from "@/types/simulation";
import type { SurrogateModel, SurrogateModelDetail } from "@/types/surrogate";

const FALLBACK_EXPOSURE = {
  minimum_air_temperature_c: 30,
  minimum_solar_radiation_w_m2: 300,
  exposure_match_mode: "all" as const,
};

function defaultRequest(d: SurrogateModelDetail): AtlasCreate {
  return {
    name: `${d.name} climate atlas`,
    model_id: d.id,
    city_ids: null,
    year: d.year,
    start_month: 1,
    end_month: 12,
    sample_days_per_month: 3,
    minimum_skin_improvement_c: 0.2,
    ...exposureFromAggregateRule(d.training, FALLBACK_EXPOSURE),
    minimum_in_domain_share: 0.8,
  };
}

export default function NewAtlasPage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <NewAtlasContent />
    </Suspense>
  );
}

function NewAtlasContent() {
  const router = useRouter();
  const requested = useSearchParams().get("model");
  const [models, setModels] = useState<SurrogateModel[]>([]);
  const [modelsLoaded, setModelsLoaded] = useState(false);
  const [modelId, setModelId] = useState<string | null>(requested);
  const [detail, setDetail] = useState<SurrogateModelDetail | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [request, setRequest] = useState<AtlasCreate | null>(null);
  const [estimate, setEstimate] = useState<{ key: string; data: AtlasEstimate | null; error: string } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    Promise.all([listSurrogateModels(), getCities()])
      .then(([modelList, cityList]) => {
        if (disposed) return;
        const capable = modelList.items.filter(isAtlasCapable);
        setModels(capable);
        setCities(cityList);
        setModelId(
          (current) =>
            current ??
            pickPreferredSurrogateModel(capable, { preferAccepted: true }),
        );
        setModelsLoaded(true);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load");
      });
    return () => { disposed = true; };
  }, []);

  useEffect(() => {
    if (!modelId) return;
    let disposed = false;
    getSurrogateModel(modelId)
      .then((d) => {
        if (disposed) return;
        setDetail(d);
        setRequest(defaultRequest(d));
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load model");
      });
    return () => { disposed = true; };
  }, [modelId]);

  const valid =
    request !== null &&
    !(request.start_month > request.end_month && request.year >= 2100) &&
    (request.grid != null
      ? request.grid.min_latitude < request.grid.max_latitude &&
        request.grid.min_longitude < request.grid.max_longitude
      : request.city_ids === null || request.city_ids.length > 0);
  const requestKey = request ? JSON.stringify(request) : "";

  useEffect(() => {
    if (!request || !valid) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateAtlas(request)
        .then((data) => { if (!disposed) setEstimate({ key: requestKey, data, error: "" }); })
        .catch((caught: unknown) => {
          if (!disposed) {
            setEstimate({ key: requestKey, data: null, error: caught instanceof Error ? caught.message : "Estimate failed" });
          }
        });
    }, 400);
    return () => { disposed = true; window.clearTimeout(timer); };
  }, [request, requestKey, valid]);

  function update<K extends keyof AtlasCreate>(key: K, value: AtlasCreate[K]) {
    setRequest((current) => (current ? { ...current, [key]: value } : current));
  }

  if (modelsLoaded && models.length === 0) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <p className="text-amber-300">
          No current surrogate model is accepted for aggregate prediction or ranking and predicts mean skin cooling. Train one on{" "}
          <Link href="/surrogate" className="underline">Surrogate models</Link>.
        </p>
      </main>
    );
  }

  if (!detail || !request) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
               : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const currentEstimate = estimate?.key === requestKey ? estimate : null;
  const mismatch = aggregateRuleMismatch(detail.training, request);
  const rule = describeAggregateRule(detail.training);
  const allCities = request.grid == null && request.city_ids === null;
  const gridSpec = request.grid ?? null;
  const selected = request.city_ids ?? [];

  function setSpatialMode(mode: "cities" | "grid") {
    setRequest((current) => {
      if (!current) return current;
      if (mode === "grid") {
        const next: AtlasCreate = {
          ...current,
          city_ids: null,
          sample_days_per_month: 1,
          grid: current.grid ?? {
            min_latitude: -55,
            max_latitude: 65,
            min_longitude: -180,
            max_longitude: 180,
            resolution_deg: 10,
          },
        };
        delete next.include_custom_sites;
        return next;
      }
      const next: AtlasCreate = {
        ...current,
        city_ids: null,
      };
      delete next.grid;
      return next;
    });
  }

  function updateGrid(patch: Partial<AtlasGridSpec>) {
    setRequest((current) => {
      if (!current || !current.grid) return current;
      return {
        ...current,
        grid: { ...current.grid, ...patch },
      };
    });
  }

  function toggleCity(cityId: string) {
    const next = selected.includes(cityId) ? selected.filter((c) => c !== cityId) : [...selected, cityId];
    update("city_ids", next);
  }

  async function submit() {
    if (!request) return;
    setSubmitting(true);
    setError("");
    try {
      const atlas = await createAtlas(request);
      router.push(`/surrogate/atlases/${atlas.id}`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to create atlas");
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/atlases" className="hover:text-white">Climate atlases</Link> /{" "}
          <span className="text-slate-200">New</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">New Climate Atlas</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            Person, garments, exposure window and environment assumptions are fixed by the model. Building the atlas
            runs the control (and, for anchored models, the base garment) once per city and sample day; queries
            afterwards need no physics.
          </p>
        </header>

        {error && <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <Section title="Model and period">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <SelectField
              label="Model"
              value={modelId ?? ""}
              options={models.map((m) => ({
                value: m.id,
                label: formatSurrogateModelOptionLabel(m, acceptedUses(m).join("+")),
              }))}
              onChange={setModelId}
            />
            <label className="block md:col-span-2">
              <span className="mb-2 block text-sm text-slate-300">Name</span>
              <input value={request.name} maxLength={200} onChange={(e) => update("name", e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" />
            </label>
            <NumberField label="Weather year" value={request.year} min={1940} max={2100}
              hint={`${TEMPORAL_LABELS[modelTemporalStatus(detail, request.year, "aggregate")]} · trained on ${formatYears(detail.training_years)}`}
              onChange={(v) => update("year", v)} />
            <NumberField label="Start month" value={request.start_month} min={1} max={12}
              onChange={(v) => update("start_month", v)} />
            <NumberField label="End month" value={request.end_month} min={1} max={12}
              hint={`Model trained on months ${detail.months.join(", ")}; other months often fall outside the domain.`}
              onChange={(v) => update("end_month", v)} />
            <NumberField label="Sample days / month" value={request.sample_days_per_month} min={1} max={7}
              onChange={(v) => update("sample_days_per_month", v)} />
            <NumberField label="Minimum in-domain share" value={request.minimum_in_domain_share} min={0} max={1} step={0.05}
              hint="Below this share of weighted days a city is reported as physics required."
              onChange={(v) => update("minimum_in_domain_share", v)} />
          </div>
          {request.start_month > request.end_month && (
            <p className="mt-3 text-sm text-cyan-300">
              Cross-year seasonal window: month {request.start_month} ({request.year}) through month{" "}
              {request.end_month} ({request.year + 1}) — e.g. Southern Hemisphere DJF summer (ADR 0029).
            </p>
          )}
          {!trustsAggregateValues(detail) && (
            <p className="mt-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">
              This model is accepted for ranking only. City values will be indicative and every city will be marked
              &quot;physics required&quot;; ranks between materials within a city remain meaningful.
            </p>
          )}
        </Section>

        <Section title="Exposure and cooling criteria">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <NumberField label="Beneficial if cooling ≥" suffix="°C" value={request.minimum_skin_improvement_c}
              min={-5} max={10} step={0.1} onChange={(v) => update("minimum_skin_improvement_c", v)} />
            <OptionalNumberField label="Minimum air temperature" suffix="°C" value={request.minimum_air_temperature_c}
              placeholder="No threshold" min={-50} max={70} step={0.5}
              onChange={(v) => update("minimum_air_temperature_c", v)} />
            <OptionalNumberField label="Minimum solar radiation" suffix="W/m²" value={request.minimum_solar_radiation_w_m2}
              placeholder="No threshold" min={0} max={1500} step={10}
              onChange={(v) => update("minimum_solar_radiation_w_m2", v)} />
            <SelectField<ExposureMatchMode> label="Exposure match mode" value={request.exposure_match_mode}
              options={[{ value: "all", label: "All criteria must match" }, { value: "any", label: "Any criterion may match" }]}
              onChange={(v) => update("exposure_match_mode", v)} />
          </div>
          {mismatch.length > 0 && (
            <div className="mt-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">
              <p>
                The model&apos;s aggregate acceptance used {rule}. This atlas differs in{" "}
                <span className="font-mono">{mismatch.join(", ")}</span>, so the aggregate error may not apply exactly.
              </p>
              <button
                type="button"
                onClick={() => setRequest((current) =>
                  current
                    ? { ...current, ...exposureFromAggregateRule(detail.training, current) }
                    : current,
                )}
                className="mt-2 rounded-lg border border-amber-700 px-3 py-1.5 text-amber-200"
              >
                Use the model&apos;s exposure rules
              </button>
            </div>
          )}
        </Section>

        <Section
          title={
            gridSpec
              ? `Spatial domain: Land Grid (${gridSpec.resolution_deg}° cells, max ${MAX_GRID_POINTS})`
              : allCities
                ? `Cities (all ${cities.length})`
                : `Cities (${selected.length} selected)`
          }
        >
          <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
            <div className="inline-flex rounded-xl border border-slate-700 bg-slate-950 p-1 text-xs">
              <button
                type="button"
                onClick={() => setSpatialMode("cities")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  !gridSpec ? "bg-cyan-400 text-slate-950" : "text-slate-300 hover:text-white"
                }`}
              >
                Configured Cities
              </button>
              <button
                type="button"
                onClick={() => setSpatialMode("grid")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  gridSpec ? "bg-cyan-400 text-slate-950" : "text-slate-300 hover:text-white"
                }`}
              >
                Global / Regional Land Grid (Stage 34)
              </button>
            </div>
            {gridSpec && (
              <div className="flex flex-wrap gap-2 text-xs">
                <button
                  type="button"
                  onClick={() =>
                    updateGrid({
                      min_latitude: -55,
                      max_latitude: 65,
                      min_longitude: -180,
                      max_longitude: 180,
                      resolution_deg: 10,
                    })
                  }
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  Global Land (10°)
                </button>
                <button
                  type="button"
                  onClick={() =>
                    updateGrid({
                      min_latitude: 5,
                      max_latitude: 45,
                      min_longitude: 70,
                      max_longitude: 135,
                      resolution_deg: 5,
                    })
                  }
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  East &amp; South Asia (5°)
                </button>
                <button
                  type="button"
                  onClick={() =>
                    updateGrid({
                      min_latitude: 15,
                      max_latitude: 45,
                      min_longitude: -10,
                      max_longitude: 60,
                      resolution_deg: 5,
                    })
                  }
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  MENA &amp; Mediterranean (5°)
                </button>
              </div>
            )}
          </div>

          {gridSpec ? (
            <div className="space-y-4">
              <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-5">
                <NumberField
                  label="Min latitude"
                  suffix="°"
                  value={gridSpec.min_latitude}
                  min={-65}
                  max={75}
                  step={2.5}
                  onChange={(v) => updateGrid({ min_latitude: v })}
                />
                <NumberField
                  label="Max latitude"
                  suffix="°"
                  value={gridSpec.max_latitude}
                  min={-65}
                  max={75}
                  step={2.5}
                  onChange={(v) => updateGrid({ max_latitude: v })}
                />
                <NumberField
                  label="Min longitude"
                  suffix="°"
                  value={gridSpec.min_longitude}
                  min={-180}
                  max={180}
                  step={2.5}
                  onChange={(v) => updateGrid({ min_longitude: v })}
                />
                <NumberField
                  label="Max longitude"
                  suffix="°"
                  value={gridSpec.max_longitude}
                  min={-180}
                  max={180}
                  step={2.5}
                  onChange={(v) => updateGrid({ max_longitude: v })}
                />
                <SelectField
                  label="Grid resolution"
                  value={String(gridSpec.resolution_deg)}
                  options={ALLOWED_GRID_RESOLUTIONS.map((r) => ({
                    value: String(r),
                    label: `${r}° × ${r}°`,
                  }))}
                  onChange={(v) => updateGrid({ resolution_deg: Number(v) })}
                />
              </div>
              <p className="text-xs text-slate-400">
                Ocean cells are automatically excluded using the 1 km GLOBE land mask, and DEM elevations are batch-resolved from Open-Meteo for ISA hypobaric &amp; ERA5 weather queries (up to {MAX_GRID_POINTS} land cells).
              </p>
            </div>
          ) : (
            <>
              <div className="mb-4 flex flex-wrap items-center gap-6 text-sm">
                <label className="flex items-center gap-3">
                  <input type="checkbox" checked={allCities} className="h-4 w-4 accent-cyan-400"
                    onChange={(e) => update("city_ids", e.target.checked ? null : [...detail.training_cities])} />
                  All configured built-in cities
                </label>
                {allCities && (
                  <label className="flex items-center gap-2.5 text-slate-300">
                    <input
                      type="checkbox"
                      checked={Boolean(request.include_custom_sites)}
                      className="h-4 w-4 accent-cyan-400"
                      onChange={(e) =>
                        setRequest((current) => {
                          if (!current) return current;
                          const next = { ...current };
                          if (e.target.checked) next.include_custom_sites = true;
                          else delete next.include_custom_sites;
                          return next;
                        })
                      }
                    />
                    Include active custom registered sites (Stage 28)
                  </label>
                )}
              </div>
              <div className="grid gap-2 sm:grid-cols-3 lg:grid-cols-6">
                {cities.map((city) => {
                  const active = allCities || selected.includes(city.id);
                  const trained = detail.training_cities.includes(city.id);
                  return (
                    <button key={city.id} type="button" aria-pressed={active} disabled={allCities}
                      onClick={() => toggleCity(city.id)}
                      className={`rounded-lg border px-3 py-2 text-left text-sm disabled:cursor-default ${
                        active ? "border-cyan-400 bg-cyan-950" : "border-slate-700 bg-slate-950"}`}>
                      {city.name}
                      <span className={`block text-xs ${trained ? "text-emerald-400" : "text-amber-400"}`}>
                        {trained ? "trained" : "not in training set"}
                      </span>
                    </button>
                  );
                })}
              </div>
            </>
          )}
        </Section>

        <Section title="Workload estimate">
          {!valid ? (
            <p className="text-sm text-amber-300">Fix the period or select at least one city.</p>
          ) : currentEstimate?.data ? (
            <>
              <dl className="grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Stat label="Cities" value={currentEstimate.data.city_count} />
                <Stat label="Sample days" value={currentEstimate.data.sample_count} />
                <Stat label="Context simulations" value={currentEstimate.data.context_simulations} />
                <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
                  <dt className="text-xs uppercase tracking-wide text-slate-500">Per sample day</dt>
                  <dd className="mt-2 text-lg font-semibold text-cyan-300">
                    {currentEstimate.data.anchored ? "control + anchor" : "control"}
                  </dd>
                </div>
              </dl>
              {currentEstimate.data.untrained_city_ids.length > 0 && (
                <p className="mt-3 text-sm text-amber-300">
                  Not in the training set (spatial extrapolation): {currentEstimate.data.untrained_city_ids.join(", ")}
                </p>
              )}
              <div className="mt-3 flex items-center gap-3 text-sm">
                <TemporalBadge status={currentEstimate.data.temporal_status} />
                {currentEstimate.data.temporal_status === "unvalidated_extrapolation" && (
                  <span className="text-amber-300">
                    City values will be indicative (ADR 0019); only within-city ranks of materials are supported.
                  </span>
                )}
              </div>
            </>
          ) : currentEstimate?.error ? (
            <p className="text-sm text-amber-300">{currentEstimate.error}</p>
          ) : (
            <p className="text-sm text-slate-400">Calculating…</p>
          )}
        </Section>

        <button type="button" onClick={submit}
          disabled={submitting || !valid || !request.name.trim() || Boolean(currentEstimate?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50">
          {submitting ? "Submitting…" : "Build atlas"}
        </button>
      </div>
    </main>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="mb-5 text-xl font-semibold">{title}</h2>
      {children}
    </section>
  );
}

function Stat({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className="mt-2 text-lg font-semibold text-cyan-300">{value.toLocaleString()}</dd>
    </div>
  );
}