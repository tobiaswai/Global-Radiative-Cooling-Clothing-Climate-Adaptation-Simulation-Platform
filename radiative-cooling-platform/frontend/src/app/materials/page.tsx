"use client";

import Link from "next/link";
import { FormEvent, useEffect, useState } from "react";

import { getMaterials, seedMaterialPresets } from "@/lib/api-client";
import type { MaterialListItem } from "@/types/material";

export default function MaterialsPage() {
  const [materials, setMaterials] = useState<MaterialListItem[]>([]);
  const [search, setSearch] = useState("");
  const [includeArchived, setIncludeArchived] = useState(false);
  const [loading, setLoading] = useState(true);
  const [seeding, setSeeding] = useState(false);
  const [seedMessage, setSeedMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    let ignore = false;

    getMaterials()
      .then((response) => {
        if (!ignore) {
          setMaterials(response.items);
        }
      })
      .catch((caughtError: unknown) => {
        if (!ignore) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Failed to load materials.",
          );
        }
      })
      .finally(() => {
        if (!ignore) {
          setLoading(false);
        }
      });

    return () => {
      ignore = true;
    };
  }, []);

  async function reload(nextSearch: string, nextIncludeArchived: boolean) {
    setLoading(true);
    setError("");

    try {
      const response = await getMaterials(nextSearch, nextIncludeArchived);
      setMaterials(response.items);
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Failed to load materials.",
      );
    } finally {
      setLoading(false);
    }
  }

  async function handleSearchSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await reload(search, includeArchived);
  }

  async function handleSeedPresets() {
    if (seeding) return;
    setSeeding(true);
    setError("");
    setSeedMessage("");
    try {
      const outcome = await seedMaterialPresets();
      setSeedMessage(
        `Literature presets ready: ${outcome.created_count} newly added, ${outcome.existing_count} already in library.`,
      );
      await reload(search, includeArchived);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Failed to seed literature presets.",
      );
    } finally {
      setSeeding(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Material Database</p>
            <h1 className="mt-2 text-3xl font-bold">
              Radiative Cooling Materials
            </h1>
            <p className="mt-2 max-w-3xl text-sm text-slate-400">
              Immutable versioned optical and thermal textile records with peer-reviewed
              literature presets and spectral band derivations.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <button
              type="button"
              onClick={() => void handleSeedPresets()}
              disabled={seeding || loading}
              className="rounded-lg border border-cyan-700 px-4 py-2.5 text-sm font-semibold text-cyan-300 transition hover:bg-cyan-950 disabled:opacity-50"
            >
              {seeding ? "Seeding presets..." : "Seed Literature Presets (8)"}
            </button>
            <Link
              href="/materials/new"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
            >
              New material
            </Link>
          </div>
        </header>

        {seedMessage && (
          <div className="mt-6 rounded-lg border border-emerald-800 bg-emerald-950/40 p-3.5 text-sm text-emerald-200">
            {seedMessage}
          </div>
        )}

        <form className="mt-8 flex flex-wrap gap-3" onSubmit={handleSearchSubmit}>
          <input
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search materials"
            className="max-w-md flex-1 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2"
          />

          <button
            type="submit"
            disabled={loading}
            className="rounded-lg border border-slate-700 px-5 py-2 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Loading…" : "Search"}
          </button>
          <label className="flex items-center gap-2 text-sm text-slate-300">
            <input
              type="checkbox"
              checked={includeArchived}
              disabled={loading}
              onChange={(event) => {
                setIncludeArchived(event.target.checked);
                void reload(search, event.target.checked);
              }}
              className="h-4 w-4 accent-cyan-400"
            />
            Show archived
          </label>
        </form>

        {error && (
          <div className="mt-6 rounded-lg bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-x-auto rounded-2xl border border-slate-800">
          <table className="w-full min-w-[60rem] text-left">
            <thead className="bg-slate-900 text-sm text-slate-400">
              <tr>
                <th className="px-5 py-4">Material</th>
                <th className="px-4 py-4">Mode</th>
                <th className="px-4 py-4">Optics (ρ_sol / ε_IR / ε_W / τ_IR)</th>
                <th className="px-4 py-4">clo</th>
                <th className="px-4 py-4">Institution</th>
                <th className="px-4 py-4">Version</th>
                <th className="px-5 py-4">Created At</th>
              </tr>
            </thead>

            <tbody>
              {materials.map((material) => (
                <tr
                  key={material.id}
                  className="border-t border-slate-800 bg-slate-950"
                >
                  <td className="px-5 py-4">
                    <Link
                      href={`/materials/${material.id}`}
                      className="font-medium text-cyan-300 hover:underline"
                    >
                      {material.name}
                    </Link>
                    {material.is_archived && (
                      <span className="ml-2 rounded-full bg-slate-800 px-2 py-0.5 text-xs text-slate-400">
                        archived
                      </span>
                    )}
                    <p className="mt-1 font-mono text-xs text-slate-500">
                      {material.slug}
                    </p>
                  </td>

                  <td className="px-4 py-4 font-mono text-xs text-slate-300">
                    {material.latest_mode ?? "—"}
                  </td>

                  <td className="px-4 py-4 font-mono text-xs text-cyan-300">
                    {material.solar_reflectance != null
                      ? `${material.solar_reflectance.toFixed(2)} / ${(material.infrared_emissivity ?? 0).toFixed(2)} / ${
                          material.infrared_emissivity_window != null
                            ? material.infrared_emissivity_window.toFixed(2)
                            : "gray"
                        } / ${(material.infrared_transmittance ?? 0).toFixed(2)}`
                      : "—"}
                  </td>

                  <td className="px-4 py-4 font-mono text-xs text-slate-300">
                    {material.clothing_insulation_clo != null
                      ? material.clothing_insulation_clo.toFixed(2)
                      : "—"}
                  </td>

                  <td className="px-4 py-4 text-sm text-slate-300">
                    {material.institution ?? "—"}
                  </td>

                  <td className="px-4 py-4 text-sm">
                    {material.latest_version_number
                      ? `v${material.latest_version_number}`
                      : "—"}
                  </td>

                  <td className="px-5 py-4 text-sm text-slate-400">
                    {new Date(material.created_at).toLocaleDateString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && (
            <div className="p-10 text-center text-slate-400">Loading…</div>
          )}

          {!loading && materials.length === 0 && (
            <div className="p-10 text-center text-slate-400">
              No materials available. Click &quot;Seed Literature Presets (8)&quot; to populate
              peer-reviewed baseline and radiative-cooling textiles.
            </div>
          )}
        </section>
      </div>
    </main>
  );
}
