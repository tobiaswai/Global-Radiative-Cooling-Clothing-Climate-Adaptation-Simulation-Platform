"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { AtlasMaterialEditor } from "@/components/atlas/atlas-material-editor";
import { AtlasResultsTable } from "@/components/atlas/atlas-results-table";
import { AtlasVerificationPanel } from "@/components/atlas/atlas-verification-panel";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import {
  cancelAtlas,
  exportAtlasQuery,
  getAtlas,
  getMaterial,
  getMaterialPresets,
  getMaterialSimulationInput,
  getMaterials,
  getSurrogateModel,
  queryAtlas,
  verifyAtlasMaterial,
} from "@/lib/api-client";
import {
  type AtlasMapMetric,
  TERMINAL_ATLAS,
  aggregateRuleMismatch,
  describeAggregateRule,
  downloadBlob,
  duplicateLabels,
} from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasDetail, AtlasMaterial, AtlasQueryResponse } from "@/types/atlas";
import type { MaterialListItem, MaterialPresetItem } from "@/types/material";
import type { MaterialInput } from "@/types/simulation";
import type { SurrogateModelDetail } from "@/types/surrogate";

const AtlasMap = dynamic(() => import("@/components/atlas/atlas-map"), {
  ssr: false,
  loading: () => (
    <div className="flex h-[32rem] items-center justify-center rounded-2xl bg-slate-950 text-slate-400">
      Loading map…
    </div>
  ),
});

export default function AtlasDetailPage() {
  const { atlasId } = useParams<{ atlasId: string }>();
  const [detail, setDetail] = useState<AtlasDetail | null>(null);
  const [model, setModel] = useState<SurrogateModelDetail | null>(null);
  const [materials, setMaterials] = useState<AtlasMaterial[]>([]);
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [libraryMaterials, setLibraryMaterials] = useState<MaterialListItem[]>([]);
  const [mapMetric, setMapMetric] = useState<AtlasMapMetric>("annual_mean_skin_cooling_c");
  const [result, setResult] = useState<AtlasQueryResponse | null>(null);
  const [shown, setShown] = useState(0);
  const [busy, setBusy] = useState<string | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);

  useEffect(() => {
    let disposed = false;
    Promise.all([
      getMaterialPresets().catch(() => [] as MaterialPresetItem[]),
      getMaterials("", false)
        .then((r) => r.items)
        .catch(() => [] as MaterialListItem[]),
    ]).then(([presetItems, libItems]) => {
      if (disposed) return;
      setPresets(presetItems);
      setLibraryMaterials(libItems);
    });
    return () => {
      disposed = true;
    };
  }, []);

  async function resolveLibraryMaterial(
    materialId: string,
  ): Promise<{ label: string; material: MaterialInput } | null> {
    const mat = await getMaterial(materialId);
    const latest = [...mat.versions].sort((a, b) => b.version_number - a.version_number)[0];
    if (!latest) return null;
    const simInput = await getMaterialSimulationInput(latest.id);
    return {
      label: `${mat.name} (v${latest.version_number})`,
      material: simInput,
    };
  }

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const d = await getAtlas(atlasId);
        if (disposed) return;
        setDetail(d);
        if (!TERMINAL_ATLAS.has(d.status)) timer = window.setTimeout(load, 3000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load atlas");
        timer = window.setTimeout(load, 5000);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [atlasId, revision]);

  const modelId = detail?.model_id ?? null;
  useEffect(() => {
    if (!modelId) return;
    let disposed = false;
    getSurrogateModel(modelId)
      .then((d) => {
        if (disposed) return;
        setModel(d);
        setMaterials((current) =>
          current.length > 0 ? current : [{ label: "Base garment", parameters: { ...d.base_parameters } }],
        );
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load model");
      });
    return () => { disposed = true; };
  }, [modelId]);

  async function run(key: string, action: () => Promise<void>) {
    setBusy(key);
    setError("");
    try {
      await action();
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Request failed");
    } finally {
      setBusy(null);
    }
  }

  function checkLabels(): boolean {
    const duplicates = duplicateLabels(materials);
    if (duplicates.length > 0) {
      setError(`Material labels must be unique: ${duplicates.join(", ")}`);
      return false;
    }
    return true;
  }

  const runQuery = () => checkLabels() && run("query", async () => {
    setResult(await queryAtlas(atlasId, materials));
    setShown(0);
  });
  const runExport = (format: "csv" | "json" = "csv") =>
    checkLabels() &&
    run(`export:${format}`, async () => {
      downloadBlob(
        await exportAtlasQuery(atlasId, materials, format),
        `atlas-${atlasId.slice(0, 8)}.${format}`,
      );
    });
  const runVerify = (material: AtlasMaterial) => run(`verify:${material.label}`, async () => {
    const reqCities = detail?.request.city_ids ?? null;
    const subset = reqCities && reqCities.length > 100 ? reqCities.slice(0, 100) : undefined;
    await verifyAtlasMaterial(atlasId, material, subset);
    setRevision((r) => r + 1);
  });
  const runCancel = () => run("cancel", async () => {
    await cancelAtlas(atlasId);
    setRevision((r) => r + 1);
  });

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
               : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const terminal = TERMINAL_ATLAS.has(detail.status);
  const ready = detail.status === "completed";
  const current = result?.materials[Math.min(shown, result.materials.length - 1)] ?? null;
  const cityName = (id: string | null) => current?.cities.find((c) => c.city_id === id)?.city_name ?? id ?? "—";
  const minimumShare = detail.request.minimum_in_domain_share;
  const mismatch = aggregateRuleMismatch(model?.training, detail.request);
  const rule = describeAggregateRule(model?.training);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/atlases" className="hover:text-white">Climate atlases</Link> /{" "}
          <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {detail.request.start_month > detail.request.end_month
                  ? `${detail.request.year} (month ${detail.request.start_month}) – ${detail.request.year + 1} (month ${detail.request.end_month})`
                  : `${detail.request.year} · months ${detail.request.start_month}–${detail.request.end_month}`}{" "}
                · {detail.request.sample_days_per_month} day(s)/month · model {model?.name ?? detail.model_id?.slice(0, 8) ?? "deleted"} ·{" "}
                <span className="font-mono">{detail.model_version}</span>
                {detail.request.grid && (
                  <span className="ml-2 rounded-full bg-cyan-950 px-2.5 py-0.5 text-xs text-cyan-300">
                    {detail.request.grid.resolution_deg}° land grid
                  </span>
                )}
              </p>
            </div>
            {!terminal && (
              <button type="button" onClick={runCancel}
                disabled={busy !== null || Boolean(detail.cancel_requested_at)}
                className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50">
                {detail.cancel_requested_at ? "Cancel requested…" : "Cancel"}
              </button>
            )}
          </div>
          <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full bg-cyan-400 transition-all" style={{ width: `${detail.progress}%` }} />
          </div>
          <p className="mt-2 text-sm text-slate-400">{detail.status} · {detail.stage} · {detail.progress}%</p>
          {detail.error_message && <p className="mt-3 text-sm text-red-300">{detail.error_message}</p>}
          {error && <p role="alert" className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        {detail.summary && (
          <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Domain coverage</h2>
            <p className="mt-1 text-sm text-slate-400">
              {detail.summary.sample_count} sample days, {detail.summary.in_domain_sample_count} inside the training domain,{" "}
              {detail.summary.skipped_sample_count} skipped · {detail.summary.context_simulations.toLocaleString()} physics
              simulations in {formatNumber(detail.summary.elapsed_seconds, 0)} s · target {detail.summary.target_mode}.
              Cities below {(minimumShare * 100).toFixed(0)} % in-domain weight are reported as physics required.
            </p>
            <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">City</th><th className="px-3 py-2">Training</th>
                  <th className="px-3 py-2">Samples</th><th className="px-3 py-2">Skipped</th>
                  <th className="px-3 py-2">In-domain weight</th><th className="px-3 py-2">Eligible days</th>
                </tr>
              </thead>
              <tbody>
                {detail.summary.cities.map((c) => (
                  <tr key={c.city_id} className="border-b border-slate-800">
                    <td className="px-3 py-2">{c.city_name}<span className="ml-2 text-xs text-slate-500">{c.country}</span></td>
                    <td className={`px-3 py-2 ${c.in_training ? "text-emerald-300" : "text-amber-300"}`}>
                      {c.in_training ? "trained" : "extrapolated"}
                    </td>
                    <td className="px-3 py-2">{c.sample_count}</td>
                    <td className={`px-3 py-2 ${c.skipped_sample_count ? "text-amber-300" : ""}`}>{c.skipped_sample_count}</td>
                    <td className={`px-3 py-2 ${c.in_domain_share < minimumShare ? "text-amber-300" : ""}`}>
                      {(c.in_domain_share * 100).toFixed(0)} %
                    </td>
                    <td className="px-3 py-2">{formatNumber(c.eligible_weighted_days, 0)} / {formatNumber(c.weighted_days, 0)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        )}

        {ready && !detail.model_id && (
          <p className="text-sm text-amber-300">The model of this atlas has been deleted; it can no longer be queried.</p>
        )}

        {ready && model && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="mb-5 text-xl font-semibold">Materials</h2>
            {mismatch.length > 0 && (
              <p className="mb-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">
                Aggregate acceptance used {rule}; this atlas differs in{" "}
                <span className="font-mono">{mismatch.join(", ")}</span>. Query results will carry a warning.
              </p>
            )}
            <AtlasMaterialEditor
              variables={model.variables}
              base={model.base_parameters}
              materials={materials}
              presets={presets}
              libraryMaterials={libraryMaterials}
              onResolveLibraryMaterial={resolveLibraryMaterial}
              disabled={busy !== null}
              onChange={setMaterials}
            />
            <div className="mt-6 flex flex-wrap gap-3">
              <button type="button" onClick={runQuery} disabled={busy !== null || materials.length === 0}
                className="rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:opacity-50">
                {busy === "query" ? "Querying…" : "Query atlas"}
              </button>
              <button type="button" onClick={() => runExport("csv")} disabled={busy !== null || materials.length === 0}
                className="rounded-xl border border-cyan-700 px-6 py-2.5 text-cyan-300 disabled:opacity-50">
                {busy === "export:csv" ? "Exporting CSV…" : "Export CSV"}
              </button>
              <button type="button" onClick={() => runExport("json")} disabled={busy !== null || materials.length === 0}
                className="rounded-xl border border-slate-700 px-6 py-2.5 text-slate-200 hover:bg-slate-800 disabled:opacity-50">
                {busy === "export:json" ? "Exporting JSON…" : "Export JSON"}
              </button>
            </div>
          </section>
        )}

        {result && (
          <>
            <div className="flex flex-wrap items-center gap-3 text-xs">
              <span
                title="ADR 0020: Atlas values are trusted under aggregate or prediction use with temporal validity"
                className={`rounded-full px-2.5 py-1 ${result.values_trusted ? "bg-emerald-950 text-emerald-300" : "bg-amber-950 text-amber-300"}`}
              >
                {result.values_trusted ? "values trusted (aggregate use)" : "values indicative (ranking only)"}
              </span>
              <TemporalBadge status={result.temporal_status} />
              {result.interval_calibrated && (
                <span className="rounded-full bg-emerald-950 px-2.5 py-1 text-emerald-300">
                  calibrated aggregate intervals
                </span>
              )}
              <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">target: {result.target_mode}</span>
              <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">
                {result.prediction_rows.toLocaleString()} surrogate rows
              </span>
              <span className="text-slate-500">{result.elapsed_ms.toFixed(0)} ms</span>
            </div>
            <p className="text-xs text-slate-500">
              Accepted uses: {result.accepted_uses.join(", ") || "none"}.
              City values are trusted under the aggregate use (ADR 0020).
            </p>
            {result.warnings.map((w) => (
              <div key={w} className="rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">{w}</div>
            ))}

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <div className="mb-5 flex flex-wrap gap-2">
                {result.materials.map((m, i) => (
                  <button key={m.label} type="button" aria-pressed={m === current} onClick={() => setShown(i)}
                    className={`rounded-lg border px-3 py-1.5 text-sm ${
                      m === current ? "border-cyan-400 bg-cyan-950 text-cyan-200" : "border-slate-700 text-slate-400"}`}>
                    {m.label}{!m.valid && " ✗"}
                  </button>
                ))}
              </div>

              {current && current.cities.length === 0 && (
                <p className="text-sm text-red-300">
                  {current.message ?? "No prediction for this material."}
                  {current.out_of_range_variables.length > 0 && ` Out of range: ${current.out_of_range_variables.join(", ")}.`}
                </p>
              )}

              {current && current.cities.length > 0 && (
                <>
                  {current.message && <p className="mb-3 text-sm text-amber-300">{current.message}</p>}
                  {(() => {
                    const metricOptions: { key: AtlasMapMetric; label: string; available: boolean }[] = [
                      {
                        key: "annual_mean_skin_cooling_c",
                        label: "Skin cooling (°C)",
                        available: true,
                      },
                      {
                        key: "annual_mean_set_cooling_c",
                        label: "SET* cooling (°C)",
                        available: current.cities.some((c) => c.annual_mean_set_cooling_c != null),
                      },
                      {
                        key: "annual_mean_heat_load_reduction_w_m2",
                        label: "Heat-load reduction (W/m²)",
                        available: current.cities.some((c) => c.annual_mean_heat_load_reduction_w_m2 != null),
                      },
                      {
                        key: "net_comfort_benefit_degree_hours",
                        label: "Net comfort benefit (°C·h)",
                        available: current.cities.some((c) => c.net_comfort_benefit_degree_hours != null),
                      },
                      {
                        key: "overcooling_degree_hours",
                        label: "Overcooling penalty (°C·h)",
                        available: current.cities.some((c) => c.overcooling_degree_hours != null),
                      },
                    ];
                    const availableOptions = metricOptions.filter((opt) => opt.available);
                    const activeMetric = availableOptions.some((opt) => opt.key === mapMetric)
                      ? mapMetric
                      : "annual_mean_skin_cooling_c";
                    return (
                      <>
                        {availableOptions.length > 1 && (
                          <div className="mb-3 flex flex-wrap items-center gap-2 text-xs">
                            <span className="text-slate-400">Map metric:</span>
                            {availableOptions.map((opt) => (
                              <button
                                key={opt.key}
                                type="button"
                                aria-pressed={activeMetric === opt.key}
                                onClick={() => setMapMetric(opt.key)}
                                className={`rounded-lg border px-3 py-1 ${
                                  activeMetric === opt.key
                                    ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                                    : "border-slate-700 text-slate-400"
                                }`}
                              >
                                {opt.label}
                              </button>
                            ))}
                          </div>
                        )}
                        <AtlasMap
                          cities={current.cities}
                          gridResolutionDeg={
                            result.grid?.resolution_deg ??
                            detail.request.grid?.resolution_deg ??
                            null
                          }
                          metric={activeMetric}
                        />
                      </>
                    );
                  })()}
                  <div className="mt-5 flex flex-wrap items-center justify-between gap-4">
                    {current.summary && (
                      <dl className="grid flex-1 gap-4 text-sm sm:grid-cols-2 lg:grid-cols-6">
                        <Stat label="Cities predicted" value={String(current.summary.surrogate_city_count)} />
                        <Stat label="Physics required" value={String(current.summary.physics_required_city_count)} />
                        <Stat label="Mean skin cooling" value={formatNumber(current.summary.mean_annual_skin_cooling_c, 2, " °C")} />
                        <Stat
                          label="Mean SET* cooling"
                          value={formatNumber(current.summary.mean_annual_set_cooling_c ?? null, 2, " °C")}
                        />
                        <Stat
                          label="Mean heat-load red."
                          value={formatNumber(current.summary.mean_annual_heat_load_reduction_w_m2 ?? null, 1, " W/m²")}
                        />
                        <Stat label="Best / worst"
                          value={`${cityName(current.summary.best_city_id)} / ${cityName(current.summary.worst_city_id)}`} />
                      </dl>
                    )}
                    <button type="button" disabled={busy !== null}
                      onClick={() => runVerify({ label: current.label, parameters: current.parameters })}
                      className="rounded-lg border border-emerald-700 px-4 py-2 text-emerald-300 disabled:opacity-50">
                      {busy === `verify:${current.label}` ? "Submitting…" : `Verify "${current.label}" with physics`}
                    </button>
                  </div>
                </>
              )}
            </section>

            <AtlasResultsTable materials={result.materials} />
          </>
        )}

        {detail.verifications.length > 0 && (
          <section className="space-y-4">
            <div>
              <h2 className="text-xl font-semibold">Physics verification</h2>
              <p className="mt-1 max-w-4xl text-sm text-slate-400">
                Each verification is a global batch with exactly the atlas context (same days, thresholds, person,
                garments and environment). The verdict combines the gated metrics; metrics with limit
                &quot;reported&quot; are informative only (ADR 0018).
              </p>
            </div>
            {[...detail.verifications].reverse().map((v) => (
              <AtlasVerificationPanel key={v.batch_id} atlasId={detail.id} record={v} />
            ))}
          </section>
        )}
      </div>
    </main>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className="mt-2 break-words text-lg font-semibold text-cyan-300">{value}</dd>
    </div>
  );
}