"use client";

import { formatNumber } from "@/lib/format";
import { MAX_ATLAS_MATERIALS, uniqueLabel } from "@/lib/atlas";
import { VARIABLE_LABELS } from "@/lib/optimization-labels";
import type { AtlasMaterial } from "@/types/atlas";
import type { DecisionVariable, DecisionVariableName } from "@/types/optimization";

type Props = {
  variables: DecisionVariable[];
  base: Record<string, number>;
  materials: AtlasMaterial[];
  disabled?: boolean;
  onChange: (materials: AtlasMaterial[]) => void;
};

export function AtlasMaterialEditor({ variables, base, materials, disabled = false, onChange }: Props) {
  const update = (index: number, next: AtlasMaterial) =>
    onChange(materials.map((m, i) => (i === index ? next : m)));

  function add() {
    const source = materials.at(-1)?.parameters ?? base;
    onChange([
      ...materials,
      { label: uniqueLabel(materials.map((m) => m.label), "Candidate"), parameters: { ...source } },
    ]);
  }

  return (
    <div className="space-y-4">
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