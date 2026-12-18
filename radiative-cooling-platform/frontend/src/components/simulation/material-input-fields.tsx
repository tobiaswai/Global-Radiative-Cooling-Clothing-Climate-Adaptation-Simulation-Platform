"use client";

import { useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { MaterialVersionPicker } from "@/components/simulation/material-version-picker";
import { getMaterialPresets } from "@/lib/api-client";
import { EMISSIVITY_REFERENCE_K, checkSpectralEmissivity } from "@/lib/planck";
import { materialPresetToInput } from "@/lib/simulation-comparison";
import type { MaterialPresetItem } from "@/types/material";
import type { MaterialInput, ParameterSource } from "@/types/simulation";

type PhysicalKey = Exclude<
  keyof MaterialInput,
  | "name"
  | "material_version_id"
  | "parameter_sources"
  | "source_type"
  | "source_reference"
  | "absorbed_solar_to_body_fraction"
  | "clothing_heat_capacity_j_m2k"
  | "ultraviolet_transmittance"
>;

type MaterialInputFieldsProps = {
  material: MaterialInput;
  showName?: boolean;
  enableLibrary?: boolean;
  disabled?: boolean;
  onChange: (material: MaterialInput) => void;
};

export function MaterialInputFields({
  material,
  showName = false,
  enableLibrary = false,
  disabled = false,
  onChange,
}: MaterialInputFieldsProps) {
  const linked = Boolean(material.material_version_id);
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [fabricGsm, setFabricGsm] = useState<number>(180);
  const [fabricCp, setFabricCp] = useState<number>(1300);

  useEffect(() => {
    if (!enableLibrary) return;
    let disposed = false;
    getMaterialPresets()
      .then((items) => {
        if (!disposed) setPresets(items);
      })
      .catch(() => {
        // Optional convenience list; form stays usable offline.
      });
    return () => {
      disposed = true;
    };
  }, [enableLibrary]);

  function updatePhysical<K extends PhysicalKey>(key: K, value: MaterialInput[K]) {
    const next: MaterialInput = { ...material, [key]: value };
    if (linked) {
      next.material_version_id = null;
      next.parameter_sources = null;
      next.source_type = null;
      next.source_reference = null;
    }
    onChange(next);
  }

  function updateOptionalExtension(
    key: "clothing_heat_capacity_j_m2k" | "ultraviolet_transmittance",
    value: number | null,
  ) {
    const next: MaterialInput = { ...material };
    if (value === null || value === undefined) {
      delete next[key];
    } else {
      next[key] = value;
    }
    onChange(next);
  }

  function deriveClothingHeatCapacity() {
    const fCl =
      material.clothing_area_factor ??
      1 + 0.15 * material.clothing_insulation_clo;
    const cCl = Number(((fabricGsm / 1000) * fabricCp * fCl).toFixed(2));
    updateOptionalExtension("clothing_heat_capacity_j_m2k", cCl);
  }

  function applyPreset(slug: string) {
    const chosen = presets.find((p) => p.slug === slug);
    if (!chosen) return;
    onChange(materialPresetToInput(chosen));
  }

  const windowValue = material.infrared_emissivity_window ?? null;
  const spectral =
    windowValue === null
      ? null
      : checkSpectralEmissivity(
          material.infrared_emissivity,
          windowValue,
          material.infrared_transmittance ?? 0,
        );

  return (
    <div className="space-y-5">
      {enableLibrary && (
        <div className="space-y-3">
          <MaterialVersionPicker material={material} disabled={disabled} onChange={onChange} />
          {presets.length > 0 && (
            <label className="block">
              <span className="mb-1.5 block text-xs font-medium text-slate-400">
                Or quick-load a peer-reviewed literature textile preset
              </span>
              <select
                defaultValue=""
                disabled={disabled}
                onChange={(e) => {
                  if (e.target.value) {
                    applyPreset(e.target.value);
                    e.target.value = "";
                  }
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-slate-200 outline-none focus:border-cyan-500 disabled:opacity-50"
              >
                <option value="">Select literature preset (cotton, NanoPE, P(VdF-HFP), TiO2-PLA/PTFE...)</option>
                {presets.map((p) => (
                  <option key={p.slug} value={p.slug}>
                    [{p.category === "baseline" ? "Baseline" : "RC"}] {p.name} — ρ={p.initial_version.solar_reflectance}, ε={p.initial_version.infrared_emissivity}
                  </option>
                ))}
              </select>
            </label>
          )}
        </div>
      )}

      {linked && (
        <p className="text-xs text-slate-500">
          Values come from the linked library version. Editing any physical value removes the
          link so the result is not attributed to that version.
        </p>
      )}

      <div className="grid gap-5 sm:grid-cols-2">
        {showName && (
          <label className="block sm:col-span-2">
            <span className="mb-2 block text-sm text-slate-300">Material Name</span>
            <input
              type="text"
              value={material.name}
              maxLength={100}
              disabled={disabled}
              onChange={(event) => onChange({ ...material, name: event.target.value })}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
            />
          </label>
        )}

        <NumberField
          label="Clothing Insulation"
          suffix="clo"
          value={material.clothing_insulation_clo}
          min={0}
          max={5}
          step={0.05}
          disabled={disabled}
          onChange={(value) => updatePhysical("clothing_insulation_clo", value)}
        />
        <OptionalNumberField
          label="Evaporative Resistance (Re,cl)"
          suffix="m²·Pa/W"
          value={material.evaporative_resistance_m2pa_w ?? null}
          placeholder="Derived from clo"
          min={0}
          max={1000}
          step={0.5}
          disabled={disabled}
          hint="Leave empty to derive R_cl / (LR · i_cl)."
          onChange={(value) => updatePhysical("evaporative_resistance_m2pa_w", value)}
        />
        <OptionalNumberField
          label="Clothing Area Factor (f_cl)"
          value={material.clothing_area_factor}
          placeholder="Derived from clo"
          min={1}
          max={2}
          step={0.01}
          disabled={disabled}
          hint="Leave empty to derive 1 + 0.15 · clo."
          onChange={(value) => updatePhysical("clothing_area_factor", value)}
        />
        <NumberField
          label="Solar Reflectance"
          value={material.solar_reflectance}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          onChange={(value) => updatePhysical("solar_reflectance", value)}
        />
        <NumberField
          label="Solar Transmittance"
          value={material.solar_transmittance}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          onChange={(value) => updatePhysical("solar_transmittance", value)}
        />
        <NumberField
          label="Infrared Emissivity (broadband ε)"
          value={material.infrared_emissivity}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint={`Planck-weighted at ${EMISSIVITY_REFERENCE_K} K.`}
          onChange={(value) => updatePhysical("infrared_emissivity", value)}
        />
        <OptionalNumberField
          label="IR Emissivity, 8–13 µm window (ε_W)"
          value={windowValue}
          placeholder="Gray emitter (= ε)"
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint="Leave empty for a gray textile. Set it for a selective emitter (ADR 0007)."
          onChange={(value) => updatePhysical("infrared_emissivity_window", value)}
        />
        <OptionalNumberField
          label="Ground-facing IR emissivity (ε_g)"
          value={material.infrared_emissivity_ground_facing ?? null}
          placeholder="Uniform garment"
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint="Gray emissivity of the zone facing the ground. Empty = same optics everywhere (ADR 0010)."
          onChange={(value) => updatePhysical("infrared_emissivity_ground_facing", value)}
        />
        <NumberField
          label="Infrared Transmittance"
          value={material.infrared_transmittance ?? 0}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint="Emissivity + transmittance must not exceed 1."
          onChange={(value) => updatePhysical("infrared_transmittance", value)}
        />
        <NumberField
          label="Projected Solar Area Factor"
          value={material.projected_solar_area_factor}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          onChange={(value) => updatePhysical("projected_solar_area_factor", value)}
        />
        <OptionalNumberField
          label="Clothing Heat Capacity (C_cl)"
          suffix="J/(m²·K)"
          value={material.clothing_heat_capacity_j_m2k ?? null}
          placeholder="Quasi-steady (0 / empty)"
          min={0}
          max={20000}
          step={10}
          disabled={disabled}
          hint="Optional 3rd ODE state for transient garment thermal inertia (Stage 36)."
          onChange={(value) => updateOptionalExtension("clothing_heat_capacity_j_m2k", value)}
        />
        <OptionalNumberField
          label="UV Transmittance (290–400 nm, τ_UV)"
          value={material.ultraviolet_transmittance ?? null}
          placeholder="Fallback to solar τ"
          min={0}
          max={1}
          step={0.005}
          disabled={disabled}
          hint="Used for UPF and skin SED UV exposure diagnostics (Stage 36)."
          onChange={(value) => updateOptionalExtension("ultraviolet_transmittance", value)}
        />
      </div>

      <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-3 text-xs text-slate-400">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <span>
            Derive <span className="font-mono text-slate-300">C_cl = (gsm / 1000) · c_p · f_cl</span>{" "}
            from fabric areal density and specific heat:
          </span>
          <div className="flex flex-wrap items-center gap-2">
            <label className="inline-flex items-center gap-1">
              <span>gsm</span>
              <input
                type="number"
                min={20}
                max={1000}
                step={10}
                value={fabricGsm}
                disabled={disabled}
                onChange={(e) => setFabricGsm(Math.max(0, Number(e.target.value) || 0))}
                className="w-16 rounded border border-slate-700 bg-slate-900 px-1.5 py-0.5 font-mono text-slate-200"
              />
            </label>
            <label className="inline-flex items-center gap-1">
              <span>c_p [J/(kg·K)]</span>
              <input
                type="number"
                min={500}
                max={3000}
                step={50}
                value={fabricCp}
                disabled={disabled}
                onChange={(e) => setFabricCp(Math.max(0, Number(e.target.value) || 0))}
                className="w-20 rounded border border-slate-700 bg-slate-900 px-1.5 py-0.5 font-mono text-slate-200"
              />
            </label>
            <button
              type="button"
              disabled={disabled}
              onClick={deriveClothingHeatCapacity}
              className="rounded border border-cyan-800 px-2.5 py-1 font-medium text-cyan-300 hover:bg-cyan-950 disabled:opacity-50"
            >
              Apply C_cl
            </button>
          </div>
        </div>
      </div>

      {spectral && (
        <p
          role={spectral.error ? "alert" : undefined}
          className={`text-sm ${spectral.error ? "text-amber-300" : "text-slate-400"}`}
        >
          {spectral.error ?? `Derived out-of-window emissivity ε_N = ${spectral.outside.toFixed(3)}.`}
        </p>
      )}

      <ProvenanceBadges sources={material.parameter_sources} />
    </div>
  );
}

function ProvenanceBadges({
  sources,
}: {
  sources: Record<string, ParameterSource> | null | undefined;
}) {
  const entries = Object.entries(sources ?? {});
  if (entries.length === 0) return null;

  return (
    <div>
      <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">
        Parameter provenance
      </p>
      <ul className="mt-2 flex flex-wrap gap-2">
        {entries.map(([field, source]) => (
          <li
            key={field}
            title={source.reference ?? undefined}
            className="rounded-full border border-slate-700 bg-slate-950 px-2.5 py-1 text-xs text-slate-300"
          >
            <span className="font-mono">{field}</span>
            <span className="ml-1 text-cyan-300">{source.source_type}</span>
            {source.reference && (
              <span className="ml-1 text-slate-500">— {source.reference}</span>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}
