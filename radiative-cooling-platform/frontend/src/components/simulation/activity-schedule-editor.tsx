"use client";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { TextField } from "@/components/forms/text-field";
import { ACTIVITY_PRESETS, type ActivityPresetName } from "@/lib/activity-presets";
import {
  PHASE_EXPOSURE_LABELS,
  PHASE_EXPOSURES,
  SCHEDULE_TEMPLATES,
  type ScheduleTemplateName,
  scheduleTotalMinutes,
  validateScheduleDuration,
} from "@/lib/activity-schedule";
import type { ActivityPhase, BodyPosition, PersonInput, PhaseExposure } from "@/types/simulation";

type Props = {
  person: PersonInput;
  disabled?: boolean;
  durationMinutes?: number;
  onChange: (person: PersonInput) => void;
  onDurationChange?: (minutes: number) => void;
};

function matchPhaseActivity(phase: ActivityPhase): ActivityPresetName | "custom" {
  for (const name of Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]) {
    const p = ACTIVITY_PRESETS[name];
    if (
      p.met === phase.met &&
      p.walking_speed_m_s === (phase.walking_speed_m_s ?? 0) &&
      p.position === (phase.position ?? "standing")
    ) {
      return name;
    }
  }
  return "custom";
}

export function ActivityScheduleEditor({
  person,
  disabled = false,
  durationMinutes,
  onChange,
  onDurationChange,
}: Props) {
  const phases = person.activity_schedule ?? null;
  const enabled = phases !== null && phases.length > 0;
  const totalMinutes = scheduleTotalMinutes(phases);
  const validationError = validateScheduleDuration(phases, durationMinutes);

  function setSchedule(next: ActivityPhase[] | null, syncDuration = false) {
    const cleaned = next && next.length > 0 ? next : undefined;
    const nextPerson: PersonInput = { ...person };
    if (cleaned) {
      nextPerson.activity_schedule = cleaned;
    } else {
      delete nextPerson.activity_schedule;
    }
    onChange(nextPerson);
    if (syncDuration && cleaned && onDurationChange) {
      onDurationChange(scheduleTotalMinutes(cleaned));
    }
  }

  function applyTemplate(templateKey: ScheduleTemplateName) {
    const tpl = SCHEDULE_TEMPLATES[templateKey];
    const cloned = tpl.phases.map((p) => ({ ...p }));
    setSchedule(cloned, true);
  }

  function toggleEnabled() {
    if (enabled) {
      setSchedule(null);
      return;
    }
    const targetDuration = durationMinutes && durationMinutes >= 2 ? durationMinutes : 120;
    if (targetDuration === 120) {
      applyTemplate("commute_120");
      return;
    }
    const firstHalf = Math.max(1, Math.floor(targetDuration / 2));
    const secondHalf = Math.max(1, targetDuration - firstHalf);
    setSchedule(
      [
        {
          label: "Outdoor walk",
          duration_minutes: firstHalf,
          met: person.met,
          walking_speed_m_s: person.walking_speed_m_s ?? 0,
          position: person.position,
          exposure: "sun",
          indoor_air_temperature_c: 26,
          indoor_relative_humidity_percent: 50,
        },
        {
          label: "Shaded / recovery",
          duration_minutes: secondHalf,
          met: 1.4,
          walking_speed_m_s: 0,
          position: "standing",
          exposure: "shade",
          indoor_air_temperature_c: 26,
          indoor_relative_humidity_percent: 50,
        },
      ],
      true,
    );
  }

  function updatePhase(index: number, patch: Partial<ActivityPhase>) {
    if (!phases) return;
    const next = phases.map((item, idx) => (idx === index ? { ...item, ...patch } : item));
    setSchedule(next, false);
  }

  function addPhase() {
    if (!phases || phases.length >= 12) return;
    const next: ActivityPhase[] = [
      ...phases,
      {
        label: `Phase ${phases.length + 1}`,
        duration_minutes: 15,
        met: 1.4,
        walking_speed_m_s: 0,
        position: "standing",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
    ];
    setSchedule(next, true);
  }

  function removePhase(index: number) {
    if (!phases) return;
    if (phases.length <= 1) {
      setSchedule(null);
      return;
    }
    const next = phases.filter((_, idx) => idx !== index);
    setSchedule(next, true);
  }

  return (
    <div className="mt-5 rounded-xl border border-slate-800 bg-slate-950/60 p-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <label className="inline-flex cursor-pointer items-center gap-2.5 text-sm font-medium text-slate-200">
            <input
              type="checkbox"
              checked={enabled}
              disabled={disabled}
              onChange={toggleEnabled}
              className="h-4 w-4 rounded border-slate-600 bg-slate-900 text-cyan-400 focus:ring-cyan-400"
            />
            <span>Piecewise Activity &amp; Micro-Environment Schedule (optional, Stage 32)</span>
          </label>
          <p className="mt-1 text-xs text-slate-400">
            Chain outdoor sun, shaded street/rest, and air-conditioned indoor phases within one simulation.
            Leave unchecked for constant metabolic activity.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2 text-xs">
          {(Object.keys(SCHEDULE_TEMPLATES) as ScheduleTemplateName[]).map((key) => (
            <button
              key={key}
              type="button"
              disabled={disabled}
              onClick={() => applyTemplate(key)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 transition hover:border-cyan-400 hover:text-cyan-200 disabled:opacity-50"
            >
              Load {SCHEDULE_TEMPLATES[key].label}
            </button>
          ))}
        </div>
      </div>

      {enabled && phases && (
        <div className="mt-4 space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
            <span className="text-slate-300">
              Phases: <strong>{phases.length}</strong> / 12 · Total schedule duration:{" "}
              <strong className={validationError ? "text-amber-300" : "text-cyan-300"}>
                {totalMinutes} min
              </strong>
              {durationMinutes !== undefined ? ` (target duration: ${durationMinutes} min)` : ""}
            </span>

            <div className="flex items-center gap-2">
              {onDurationChange && durationMinutes !== undefined && totalMinutes !== durationMinutes && (
                <button
                  type="button"
                  disabled={disabled}
                  onClick={() => onDurationChange(totalMinutes)}
                  className="rounded-md border border-amber-500/60 bg-amber-950/60 px-2.5 py-1 text-amber-200 hover:bg-amber-900/60"
                >
                  Sync simulation duration to {totalMinutes} min
                </button>
              )}
              <button
                type="button"
                disabled={disabled || phases.length >= 12}
                onClick={addPhase}
                className="rounded-md border border-cyan-500/50 bg-cyan-950/40 px-2.5 py-1 text-cyan-200 hover:bg-cyan-900/50 disabled:opacity-40"
              >
                + Add Phase
              </button>
            </div>
          </div>

          {validationError && (
            <p className="rounded-lg border border-amber-800 bg-amber-950/60 px-3 py-2 text-xs text-amber-200">
              {validationError}
            </p>
          )}

          <div className="space-y-3">
            {phases.map((phase, idx) => {
              const exposure = phase.exposure ?? "sun";
              return (
                <div
                  key={idx}
                  className="rounded-lg border border-slate-800 bg-slate-900/90 p-3"
                >
                  <div className="mb-2 flex items-center justify-between text-xs text-slate-400">
                    <span className="font-semibold text-slate-200">Phase {idx + 1}</span>
                    <button
                      type="button"
                      disabled={disabled}
                      onClick={() => removePhase(idx)}
                      className="text-red-300 hover:text-red-200 disabled:opacity-40"
                    >
                      Remove
                    </button>
                  </div>

                  <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-6">
                    <TextField
                      label="Phase Label"
                      value={phase.label ?? ""}
                      disabled={disabled}
                      onChange={(value) => updatePhase(idx, { label: value })}
                    />

                    <NumberField
                      label="Duration"
                      suffix="min"
                      value={phase.duration_minutes}
                      min={1}
                      max={1440}
                      step={1}
                      disabled={disabled}
                      onChange={(value) =>
                        updatePhase(idx, { duration_minutes: Math.max(1, Math.round(value)) })
                      }
                    />

                    <SelectField<ActivityPresetName | "custom">
                      label="Activity Preset"
                      value={matchPhaseActivity(phase)}
                      disabled={disabled}
                      options={[
                        ...(Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]).map((name) => ({
                          value: name,
                          label: ACTIVITY_PRESETS[name].label,
                        })),
                        { value: "custom" as const, label: "Custom" },
                      ]}
                      onChange={(name) => {
                        if (name === "custom") return;
                        const preset = ACTIVITY_PRESETS[name];
                        updatePhase(idx, {
                          met: preset.met,
                          walking_speed_m_s: preset.walking_speed_m_s,
                          position: preset.position,
                        });
                      }}
                    />

                    <NumberField
                      label="Metabolic Rate"
                      suffix="MET"
                      value={phase.met}
                      min={0.7}
                      max={10}
                      step={0.1}
                      disabled={disabled}
                      onChange={(value) => updatePhase(idx, { met: value })}
                    />

                    <NumberField
                      label="Walking Speed"
                      suffix="m/s"
                      value={phase.walking_speed_m_s ?? 0}
                      min={0}
                      max={2.5}
                      step={0.05}
                      disabled={disabled}
                      onChange={(value) => updatePhase(idx, { walking_speed_m_s: value })}
                    />

                    <SelectField<PhaseExposure>
                      label="Exposure"
                      value={exposure}
                      disabled={disabled}
                      options={PHASE_EXPOSURES.map((e) => ({
                        value: e,
                        label: PHASE_EXPOSURE_LABELS[e],
                      }))}
                      onChange={(value) => updatePhase(idx, { exposure: value })}
                    />
                  </div>

                  <div className="mt-3 grid gap-3 sm:grid-cols-3">
                    <SelectField<BodyPosition>
                      label="Posture"
                      value={phase.position ?? "standing"}
                      disabled={disabled}
                      options={[
                        { value: "standing", label: "Standing" },
                        { value: "sitting", label: "Sitting" },
                      ]}
                      onChange={(value) => updatePhase(idx, { position: value })}
                    />

                    {exposure === "indoor" && (
                      <>
                        <NumberField
                          label="Indoor Air / MRT Temp"
                          suffix="°C"
                          value={phase.indoor_air_temperature_c ?? 26}
                          min={10}
                          max={40}
                          step={0.5}
                          disabled={disabled}
                          onChange={(value) =>
                            updatePhase(idx, { indoor_air_temperature_c: value })
                          }
                        />
                        <NumberField
                          label="Indoor Relative Humidity"
                          suffix="%"
                          value={phase.indoor_relative_humidity_percent ?? 50}
                          min={5}
                          max={95}
                          step={1}
                          disabled={disabled}
                          onChange={(value) =>
                            updatePhase(idx, { indoor_relative_humidity_percent: value })
                          }
                        />
                      </>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}
