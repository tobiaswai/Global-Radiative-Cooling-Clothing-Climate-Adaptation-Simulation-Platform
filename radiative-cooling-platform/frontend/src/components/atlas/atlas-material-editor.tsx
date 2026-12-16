"use client";

import { useState } from "react";

import { formatNumber } from "@/lib/format";
import { MAX_ATLAS_MATERIALS, uniqueLabel } from "@/lib/atlas";
import { VARIABLE_LABELS } from "@/lib/optimization-labels";
import {
  materialPresetToInput,
  materialToVariableParameters,
} from "@/lib/simulation-comparison";
import {
  FOUR_LITERATURE_ARCHETYPE_SLUGS,
  clampToVariableBounds,
} from "@/lib/sweep-2d";
import type { AtlasMaterial } from "@/types/atlas";
import type { MaterialListItem, MaterialPresetItem } from "@/types/material";
import type { DecisionVariable, DecisionVariableName } from "@/types/optimization";
import type { MaterialInput } from "@/types/simulation";

type Props = {
  variables: DecisionVariable[];
  base: Record<string, number>;
  materials: AtlasMaterial[];
  presets?: MaterialPresetItem[];
  libraryMaterials?: MaterialListItem[];
  onResolveLibraryMaterial?: (materialId: string) => Promise<{
    label: string;
    material: MaterialInput;
  } | null>;
  disabled?: boolean;
  onChange: (materials: AtlasMaterial[]) => void;
};

export function AtlasMaterialEditor({
  variables,
  base,
  materials,
  presets = [],
  libraryMaterials = [],
  onResolveLibraryMaterial,
  disabled = false,
  onChange,
}: Props) {
  const [presetNote, setPresetNote] = useState("");
  const [loadingLibrary, setLoadingLibrary] = useState(false);

  const variableNames = variables.map((v) => v.name);

  const update = (index: number, next: AtlasMaterial) =>
    onChange(materials.map((m, i) => (i === index ? next : m)));

  function projectGarment(label: string, garment: MaterialInput, existingLabels: string[]): {
    entry: AtlasMaterial;
    clampedNames: string[];
  } {
    const projected = materialToVariableParameters(garment, variableNames);
    const merged = { ...base, ...projected };
    const { clamped, clampedNames } = clampToVariableBounds(merged, variables);
    return {
      entry: {
        label: uniqueLabel(existingLabels, label.slice(0, 80)),
        parameters: clamped,
      },
      clampedNames,
    };
  }

  function add() {
    const source = materials.at(-1)?.parameters ?? base;
    onChange([
      ...materials,
      { label: uniqueLabel(materials.map((m) => m.label), "Candidate"), parameters: { ...source } },
    ]);
  }

  function handleAddPreset(slug: string) {
    if (!slug || materials.length >= MAX_ATLAS_MATERIALS) return;
    const preset = presets.find((p) => p.slug === slug);
    if (!preset) return;
    const { entry, clampedNames } = projectGarment(
      preset.name,
      materialPresetToInput(preset),
      materials.map((m) => m.label),
    );
    onChange([...materials, entry]);
    setPresetNote(
      clampedNames.length > 0
        ? `Loaded "${entry.label}" (${clampedNames.join(", ")} clamped to model bounds).`
        : `Loaded literature preset "${entry.label}".`,
    );
  }

  function handleLoadFourArchetypes() {
    const chosen = FOUR_LITERATURE_ARCHETYPE_SLUGS.map((slug) =>
      presets.find((p) => p.slug === slug),
    ).filter((p): p is MaterialPresetItem => Boolean(p));
    if (chosen.length === 0) return;

    const built: AtlasMaterial[] = [];
    const clampedUnion = new Set<string>();
    for (const preset of chosen.slice(0, MAX_ATLAS_MATERIALS)) {
      const { entry, clampedNames } = projectGarment(
        preset.name,
        materialPresetToInput(preset),
        built.map((m) => m.label),
      );
      built.push(entry);
      for (const name of clampedNames) clampedUnion.add(name);
    }
    onChange(built);
    setPresetNote(
      clampedUnion.size > 0
        ? `Loaded ${built.length} literature archetypes (${[...clampedUnion].join(", ")} clamped to model domain).`
        : `Loaded ${built.length} literature archetypes for side-by-side climate query.`,
    );
  }

  async function handleAddLibraryMaterial(materialId: string) {
    if (!materialId || !onResolveLibraryMaterial || materials.length >= MAX_ATLAS_MATERIALS) return;
    setLoadingLibrary(true);
    try {
      const resolved = await onResolveLibraryMaterial(materialId);
      if (!resolved) return;
      const { entry, clampedNames } = projectGarment(
        resolved.label,
        resolved.material,
        materials.map((m) => m.label),
      );
      onChange([...materials, entry]);
      setPresetNote(
        clampedNames.length > 0
          ? `Loaded library material "${entry.label}" (${clampedNames.join(", ")} clamped to model bounds).`
          : `Loaded library material "${entry.label}".`,
      );
    } finally {
      setLoadingLibrary(false);
    }
  }

  return (
    <div className="space-y-4">
      {(presets.length > 0 || libraryMaterials.length > 0) && (
        <div className="flex flex-wrap items-center gap-3 rounded-xl border border-slate-800 bg-slate-950/70 p-3.5 text-xs">
          <span className="font-medium text-slate-300">Quick-load garments:</span>
          {presets.length > 0 && (
            <>
              <select
                aria-label="Add literature preset to atlas query"
                value=""
                disabled={disabled || materials.length >= MAX_ATLAS_MATERIALS}
                onChange={(e) => handleAddPreset(e.target.value)}
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 disabled:opacity-50"
              >
                <option value="">+ Add Literature Preset…</option>
                {presets.map((p) => (
                  <option key={p.slug} value={p.slug}>
                    {p.name}
                  </option>
                ))}
              </select>
              <button
                type="button"
                disabled={disabled}
                onClick={handleLoadFourArchetypes}
                className="rounded-lg border border-cyan-800 bg-cyan-950/50 px-3 py-1.5 font-medium text-cyan-300 hover:bg-cyan-950 disabled:opacity-40"
              >
                Load 4 Literature Archetypes
              </button>
            </>
          )}
          {libraryMaterials.length > 0 && onResolveLibraryMaterial && (
            <select
              aria-label="Add library material to atlas query"
              value=""
              disabled={disabled || loadingLibrary || materials.length >= MAX_ATLAS_MATERIALS}
              onChange={(e) => void handleAddLibraryMaterial(e.target.value)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 disabled:opacity-50"
            >
              <option value="">
                {loadingLibrary ? "Loading library version…" : "+ Add Library Material…"}
              </option>
              {libraryMaterials.map((m) => (
                <option key={m.id} value={m.id}>
                  {m.name} {m.latest_version_number ? `(v${m.latest_version_number})` : ""}
                </option>
              ))}
            </select>
          )}
          {presetNote && <span className="text-cyan-300/90">{presetNote}</span>}
        </div>
      )}

      {materials.map((material, index) => (
        <div key={index} className="rounded-xl border border-slate-800 bg-slate-950/50 p-4">
          <div className="mb-4 flex items-center gap-3">
            <input
              value={material.label}
              maxLength={100}
              disabled={disabled}
              onChange={(e) => update(index, { ...material, label: e.target.value })}
              className="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:opacity-50"
            />
            <button
              type="button"
              disabled={disabled || materials.length <= 1}
              onClick={() => onChange(materials.filter((_, i) => i !== index))}
              className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800 disabled:opacity-40"
            >
              Remove
            </button>
          </div>

          <div className="grid gap-5 md:grid-cols-2">
            {variables.map((v) => {
              const value = material.parameters[v.name] ?? base[v.name] ?? v.lower;
              return (
                <label key={v.name} className="block">
                  <span className="flex justify-between text-sm text-slate-300">
                    <span>{VARIABLE_LABELS[v.name as DecisionVariableName] ?? v.name}</span>
                    <span className="font-mono text-cyan-300">{formatNumber(value, 3)}</span>
                  </span>
                  <input
                    type="range"
                    min={v.lower}
                    max={v.upper}
                    step={(v.upper - v.lower) / 200}
                    value={value}
                    disabled={disabled}
                    onChange={(e) =>
                      update(index, {
                        ...material,
                        parameters: { ...material.parameters, [v.name]: Number(e.target.value) },
                      })
                    }
                    className="mt-2 w-full accent-cyan-400"
                  />
                  <span className="mt-1 flex justify-between text-xs text-slate-500">
                    <span>{v.lower}</span>
                    <span>model range</span>
                    <span>{v.upper}</span>
                  </span>
                </label>
              );
            })}
          </div>
        </div>
      ))}

      <button
        type="button"
        disabled={disabled || materials.length >= MAX_ATLAS_MATERIALS}
        onClick={add}
        className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300 disabled:opacity-40"
      >
        Add material ({materials.length}/{MAX_ATLAS_MATERIALS})
      </button>
    </div>
  );
}