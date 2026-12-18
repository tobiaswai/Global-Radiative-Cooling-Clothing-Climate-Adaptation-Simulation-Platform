"use client";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  ASSIST_BOUNDS,
  DEFAULT_SURROGATE_ASSIST,
  SEARCH_MODE_LABELS,
  assistOf,
  searchModeOf,
  validateAssist,
} from "@/lib/surrogate-assist";
import { formatSurrogateModelOptionLabel } from "@/lib/surrogate-context";
import type { OptimizationCreate, SearchMode, SurrogateAssistSpec, SurrogateRule } from "@/types/optimization";
import type { SurrogateModel } from "@/types/surrogate";

type Props = {
  request: OptimizationCreate;
  surrogates: SurrogateModel[];
  disabled?: boolean;
  onModeChange: (mode: SearchMode) => void;
  onModelChange: (id: string | null) => void;
  onAssistChange: (spec: SurrogateAssistSpec) => void;
  onAdoptContext: () => void;
};

type NumericField = {
  key: keyof typeof ASSIST_BOUNDS;
  label: string;
  step: number;
  hint?: string;
};

const ROUND_FIELDS: NumericField[] = [
  { key: "max_rounds", label: "Maximum rounds", step: 1 },
  { key: "infill_per_round", label: "Physics infill per round", step: 1 },
  { key: "physics_budget", label: "Physics budget (assisted rounds)", step: 1, hint: "Polish excluded." },
  { key: "stall_rounds", label: "Stop after rounds without improvement", step: 1 },
];

const TRUST_REGION_FIELDS: NumericField[] = [
  { key: "initial_radius", label: "Initial radius", step: 0.05 },
  { key: "minimum_radius", label: "Minimum radius", step: 0.01 },
  { key: "surrogate_population_multiplier", label: "Surrogate DE population multiplier", step: 1 },
  { key: "surrogate_generations", label: "Surrogate DE generations", step: 5 },
];

const SAFETY_FIELDS: NumericField[] = [
  { key: "minimum_in_domain_share", label: "Minimum in-domain weight share", step: 0.05 },
  { key: "max_infill_error_factor", label: "Infill error limit (x MAE threshold)", step: 0.5 },
  { key: "polish_population_multiplier", label: "Polish population multiplier", step: 1 },
  { key: "polish_generations", label: "Polish generations", step: 1, hint: "0 = no physics polish." },
];

export function SearchModeFields({
  request,
  surrogates,
  disabled = false,
  onModeChange,
  onModelChange,
  onAssistChange,
  onAdoptContext,
}: Props) {
  const mode = searchModeOf(request);
  const assisted = mode === "surrogate_assisted";
  const assist = assistOf(request);
  const problem = assisted ? validateAssist(assist) : null;

  function set<K extends keyof SurrogateAssistSpec>(key: K, value: SurrogateAssistSpec[K]) {
    onAssistChange({ ...assist, [key]: value });
  }

  function renderFields(fields: NumericField[]) {
    return fields.map(({ key, label, step, hint }) => (
      <NumberField
        key={key}
        label={label}
        value={assist[key]}
        min={ASSIST_BOUNDS[key][0]}
        max={ASSIST_BOUNDS[key][1]}
        step={step}
        hint={hint}
        disabled={disabled}
        onChange={(value) => set(key, value)}
      />
    ));
  }

  return (
    <div className="space-y-5">
      <p className="max-w-4xl text-sm text-slate-400">
        Surrogate-assisted search replaces inner differential evolution inside a trust region.
        Every reported candidate is evaluated with physics (ADR 0021).
      </p>
      <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
        <SelectField<SearchMode>
          label="Search mode"
          value={mode}
          disabled={disabled}
          options={(Object.keys(SEARCH_MODE_LABELS) as SearchMode[]).map((value) => ({
            value,
            label: SEARCH_MODE_LABELS[value],
          }))}
          onChange={onModeChange}
        />
        {assisted && (
          <SelectField
            label="Surrogate model (accepted for ranking)"
            value={request.surrogate_model_id ?? ""}
            disabled={disabled}
            options={surrogates.length
              ? surrogates.map((m) => ({ value: m.id, label: formatSurrogateModelOptionLabel(m) }))
              : [{ value: "", label: "No model accepted for ranking" }]}
            onChange={(id) => onModelChange(id || null)}
          />
        )}
        {assisted && (
          <SelectField<SurrogateRule>
            label="Surrogate constraint rule"
            value={assist.ranking}
            disabled={disabled}
            options={[
              { value: "pessimistic", label: "Pessimistic (unfavourable interval bound)" },
              { value: "point", label: "Point prediction" },
            ]}
            onChange={(value) => set("ranking", value)}
          />
        )}
        {assisted && (
          <label className="flex items-center gap-3 self-end pb-2 text-sm">
            <input
              type="checkbox"
              checked={assist.residual_correction}
              disabled={disabled}
              onChange={(event) => set("residual_correction", event.target.checked)}
              className="h-4 w-4 accent-cyan-400"
            />
            Residual correction from physics points
          </label>
        )}
      </div>
      {assisted && surrogates.length === 0 && (
        <p className="text-sm text-amber-300">
          No current surrogate is accepted for ranking. Use physics search or train a ranking model.
        </p>
      )}
      {assisted && request.surrogate_model_id && (
        <button type="button" disabled={disabled} onClick={onAdoptContext}
          className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300 disabled:opacity-50">
          Adopt model context
        </button>
      )}
      {assisted && (
        <details className="rounded-xl border border-slate-800 bg-slate-950/50 p-4">
          <summary className="cursor-pointer text-sm font-semibold">Advanced trust-region settings</summary>
          <div className="mt-4 space-y-5">
            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">{renderFields(ROUND_FIELDS)}</div>
            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">{renderFields(TRUST_REGION_FIELDS)}</div>
            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">{renderFields(SAFETY_FIELDS)}</div>
            <button type="button" disabled={disabled} onClick={() => onAssistChange(DEFAULT_SURROGATE_ASSIST)}
              className="text-xs text-slate-400 underline hover:text-white">
              Reset to defaults
            </button>
          </div>
        </details>
      )}
      {problem && <p role="alert" className="text-sm text-amber-300">{problem}</p>}
    </div>
  );
}
