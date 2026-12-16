"use client";

import { type FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import { ProvenanceEditor } from "@/components/materials/provenance-editor";
import { createMaterial, deriveStandaloneSpectra } from "@/lib/api-client";
import type {
  MaterialCreate,
  MaterialMode,
  MaterialVersionInput,
  SpectralOpticalDerivation,
  SpectrumType,
} from "@/types/material";
import { MaterialVersionFields } from "@/components/materials/material-version-fields";


const initialMaterial: MaterialCreate = {
  name: "",
  slug: "",
  description: "",
  institution: "",
  initial_version: {
    mode: "opaque_emitter",
    clothing_insulation_clo: 0.4,
    clothing_area_factor: null,
    evaporative_resistance_m2pa_w: 18,
    solar_reflectance: 0.92,
    solar_transmittance: 0,
    infrared_emissivity: 0.95,
    infrared_transmittance: 0,
    projected_solar_area_factor: 0.25,
    areal_density_g_m2: 150,
    specific_heat_j_kgk: 1300,
    source_type: "manual",
    source_reference: "",
    notes: "",
  },
};


export default function NewMaterialPage() {
  const router = useRouter();

  const [material, setMaterial] =
    useState(initialMaterial);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");

  const [spectrumFiles, setSpectrumFiles] = useState<Partial<Record<SpectrumType, File>>>({});
  const [spectrumElevationM, setSpectrumElevationM] = useState<number>(0);
  const [derivingSpectra, setDerivingSpectra] = useState(false);
  const [spectralPreview, setSpectralPreview] = useState<SpectralOpticalDerivation | null>(null);
  const [spectralError, setSpectralError] = useState("");

  async function handleDeriveSpectra() {
    if (Object.values(spectrumFiles).filter(Boolean).length === 0) {
      setSpectralError("Select at least one CSV spectrum file before deriving.");
      return;
    }
    setDerivingSpectra(true);
    setSpectralError("");
    try {
      const res = await deriveStandaloneSpectra({
        files: spectrumFiles,
        elevationM: spectrumElevationM,
        existingSolarReflectance: material.initial_version.solar_reflectance,
        existingSolarTransmittance: material.initial_version.solar_transmittance,
        existingInfraredEmissivity: material.initial_version.infrared_emissivity,
        existingInfraredTransmittance: material.initial_version.infrared_transmittance,
      });
      setSpectralPreview(res.derivation);
      const d = res.derivation.derived_fields;
      const nextVersion: MaterialVersionInput = {
        ...material.initial_version,
        ...(d.solar_reflectance != null ? { solar_reflectance: Number(d.solar_reflectance.toFixed(4)) } : {}),
        ...(d.solar_transmittance != null ? { solar_transmittance: Number(d.solar_transmittance.toFixed(4)) } : {}),
        ...(d.infrared_emissivity != null ? { infrared_emissivity: Number(d.infrared_emissivity.toFixed(4)) } : {}),
        ...(d.infrared_emissivity_window != null
          ? { infrared_emissivity_window: Number(d.infrared_emissivity_window.toFixed(4)) }
          : {}),
        ...(d.infrared_transmittance != null
          ? { infrared_transmittance: Number(d.infrared_transmittance.toFixed(4)) }
          : {}),
        source_type: "derived",
        parameter_sources: {
          ...(material.initial_version.parameter_sources ?? {}),
          ...res.derivation.derived_provenance,
        },
      };
      let nextMode: MaterialMode = nextVersion.mode;
      if (nextVersion.infrared_transmittance > 0.2) {
        nextMode = "infrared_transparent";
      } else if (nextVersion.infrared_emissivity_window != null) {
        nextMode = "hybrid";
      }
      nextVersion.mode = nextMode;
      setMaterial({
        ...material,
        initial_version: nextVersion,
        initial_spectra: res.spectra,
      });
    } catch (caught) {
      setSpectralError(caught instanceof Error ? caught.message : "Spectral derivation failed.");
    } finally {
      setDerivingSpectra(false);
    }
  }

  async function handleSubmit(
    event: FormEvent,
  ) {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const created =
        await createMaterial(material);

      router.push(
        `/materials/${created.id}`,
      );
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

  function updateVersion<K extends keyof MaterialVersionInput>(
    field: K,
    value: MaterialVersionInput[K],
  ) {
    setMaterial({
      ...material,
      initial_version: { ...material.initial_version, [field]: value },
    });
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-4xl px-6 py-10">
        <h1 className="text-3xl font-bold">
          New Material
        </h1>

        <form
          onSubmit={handleSubmit}
          className="mt-8 space-y-8"
        >
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">
              Basic Information
            </h2>

            <div className="mt-5 grid gap-5 md:grid-cols-2">
              <TextInput
                label="Material Name"
                value={material.name}
                onChange={(value) =>
                  setMaterial({
                    ...material,
                    name: value,
                  })
                }
              />

              <TextInput
                label="Slug"
                value={material.slug}
                onChange={(value) =>
                  setMaterial({
                    ...material,
                    slug: value
                      .toLowerCase()
                      .replace(
                        /[^a-z0-9]+/g,
                        "-",
                      )
                      .replace(/^-|-$/g, ""),
                  })
                }
              />

              <TextInput
                label="Institution"
                required={false}
                value={
                  material.institution ?? ""
                }
                onChange={(value) =>
                  setMaterial({
                    ...material,
                    institution: value,
                  })
                }
              />

              <TextInput
                label="Source Reference"
                required={false}
                value={
                  material.initial_version
                    .source_reference ?? ""
                }
                onChange={(value) =>
                  updateVersion(
                    "source_reference",
                    value,
                  )
                }
              />
            </div>
          </section>

          <section className="rounded-2xl border border-cyan-900/60 bg-slate-900 p-6">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div>
                <h2 className="text-xl font-semibold">
                  1-Step Spectral CSV Upload &amp; Auto-Derive (Optional, Stage 28)
                </h2>
                <p className="mt-1 text-sm text-slate-400">
                  Upload UV–Vis–NIR (0.28–2.5 µm) and/or MIR (4–25 µm) CSV curves to automatically
                  integrate ASTM G173-03 AM1.5G and 305 K Planck band parameters and attach the raw
                  spectra directly to Version 1 in a single save.
                </p>
              </div>
              <select
                value={spectrumElevationM}
                onChange={(e) => setSpectrumElevationM(Number(e.target.value))}
                disabled={loading || derivingSpectra}
                aria-label="Solar spectrum elevation"
                className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-slate-200"
              >
                <option value={0}>Sea Level AM1.5G (0 m)</option>
                <option value={3650}>Lhasa Plateau UV-Enhanced AM1.5G (3650 m)</option>
              </select>
            </div>

            <div className="mt-4 grid gap-4 md:grid-cols-2">
              {(
                [
                  ["solar_reflectance", "Solar reflectance R(λ) CSV (0.28–2.5 µm)"],
                  ["solar_transmittance", "Solar transmittance τ_sol(λ) CSV (0.28–2.5 µm)"],
                  ["mir_emissivity", "MIR emissivity ε(λ) CSV (4–25 µm)"],
                  ["mir_transmittance", "MIR transmittance τ_IR(λ) CSV (4–25 µm)"],
                ] as const
              ).map(([specType, specLabel]) => (
                <label key={specType} className="block rounded-lg border border-slate-800 bg-slate-950/70 p-3 text-xs">
                  <span className="mb-1.5 block font-medium text-slate-300">{specLabel}</span>
                  <input
                    type="file"
                    accept=".csv,text/csv"
                    disabled={loading || derivingSpectra}
                    onChange={(e) => {
                      const file = e.target.files?.[0];
                      setSpectrumFiles((prev) => ({ ...prev, [specType]: file }));
                    }}
                    className="w-full text-slate-400 file:mr-3 file:rounded file:border-0 file:bg-slate-800 file:px-2.5 file:py-1 file:text-xs file:text-cyan-300"
                  />
                </label>
              ))}
            </div>

            <div className="mt-4 flex flex-wrap items-center gap-3">
              <button
                type="button"
                onClick={() => void handleDeriveSpectra()}
                disabled={loading || derivingSpectra}
                className="rounded-lg border border-cyan-700 bg-cyan-950/50 px-4 py-2 text-sm font-medium text-cyan-200 hover:border-cyan-500 disabled:opacity-50"
              >
                {derivingSpectra
                  ? "Integrating spectra…"
                  : "Parse CSVs & Auto-Fill Version 1 Parameters"}
              </button>
              {material.initial_spectra && material.initial_spectra.length > 0 && (
                <span className="text-xs text-emerald-300">
                  {material.initial_spectra.length} spectrum curve(s) staged for Version 1 (
                  {material.initial_spectra.map((s) => s.spectrum_type).join(", ")})
                </span>
              )}
            </div>

            {spectralError && (
              <p className="mt-3 text-sm text-red-300">{spectralError}</p>
            )}

            {spectralPreview && (
              <div className="mt-3 rounded-lg border border-slate-800 bg-slate-950 p-3 text-xs text-slate-300">
                <p className="font-medium text-cyan-300">
                  Derived optical fields applied to Version 1:{" "}
                  {Object.entries(spectralPreview.derived_fields)
                    .map(([k, v]) => `${k} = ${v.toFixed(4)}`)
                    .join(" · ") || "none (check coverage warnings)"}
                </p>
                {spectralPreview.warnings.length > 0 && (
                  <ul className="mt-1.5 list-inside list-disc text-amber-300">
                    {spectralPreview.warnings.map((w) => (
                      <li key={w}>{w}</li>
                    ))}
                  </ul>
                )}
              </div>
            )}
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">
              Initial Physical Parameters
            </h2>
            <div className="mt-5">
              <MaterialVersionFields
                value={material.initial_version}
                disabled={loading}
                onChange={updateVersion}
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Parameter Provenance</h2>
            <p className="mt-2 text-sm text-slate-400">
              Record where each value came from. Provenance travels with the
              version into every simulation that references it.
            </p>
            <div className="mt-5">
              <ProvenanceEditor
                sources={material.initial_version.parameter_sources ?? null}
                values={material.initial_version}
                disabled={loading}
                onChange={(sources) => updateVersion("parameter_sources", sources)}
              />
            </div>
          </section>

          {error && (
            <div className="rounded-lg bg-red-950 p-4 text-red-300">
              {error}
            </div>
          )}

          <button
            type="submit"
            disabled={loading}
            className="rounded-lg bg-cyan-400 px-7 py-3 font-semibold text-slate-950 disabled:opacity-50"
          >
            {loading
              ? "Creating Material…"
              : "Create Material"}
          </button>
        </form>
      </div>
    </main>
  );
}


function TextInput({
  label,
  value,
  required = true,
  onChange,
}: {
  label: string;
  value: string;
  required?: boolean;
  onChange: (value: string) => void;
}) {
  return (
    <label>
      <span className="mb-2 block text-sm text-slate-300">
        {label}
      </span>

      <input
        required={required}
        value={value}
        onChange={(event) =>
          onChange(event.target.value)
        }
        className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2"
      />
    </label>
  );
}
