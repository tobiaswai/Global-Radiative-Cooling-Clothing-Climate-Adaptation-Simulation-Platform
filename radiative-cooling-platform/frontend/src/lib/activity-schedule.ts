import type { Layout } from "plotly.js";
import type {
  ActivityPhase,
  ActivityPhaseSummary,
  PhaseExposure,
  ScenarioResult,
} from "@/types/simulation";

export type ScheduleTemplateName = "commute_120" | "outdoor_work_120";

export const PHASE_EXPOSURES: readonly PhaseExposure[] = ["sun", "shade", "indoor"] as const;

export const PHASE_EXPOSURE_LABELS: Record<PhaseExposure, string> = {
  sun: "Sun (full outdoor solar)",
  shade: "Shade (DNI blocked, F_sky ≤ 0.2)",
  indoor: "Indoor (setpoint T_air & RH)",
};

/** Mirrors SCHEDULE_TEMPLATES in app/schemas/activity.py (Stage 32, ADR 0032). */
export const SCHEDULE_TEMPLATES: Record<
  ScheduleTemplateName,
  {
    label: string;
    description: string;
    duration_minutes: number;
    phases: ActivityPhase[];
  }
> = {
  commute_120: {
    label: "Urban Commute (120 min)",
    description:
      "20 min sun walk → 10 min shaded transit wait → 30 min indoor transit → 20 min sun walk → 40 min indoor office",
    duration_minutes: 120,
    phases: [
      {
        label: "Walk to transit",
        duration_minutes: 20,
        met: 2.8,
        walking_speed_m_s: 1.11,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Wait in shade",
        duration_minutes: 10,
        met: 1.4,
        walking_speed_m_s: 0,
        position: "standing",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Indoor transit",
        duration_minutes: 30,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "indoor",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Walk outdoors",
        duration_minutes: 20,
        met: 2.8,
        walking_speed_m_s: 1.11,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Indoor office",
        duration_minutes: 40,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "indoor",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
    ],
  },
  outdoor_work_120: {
    label: "Outdoor Work-Rest Cycles (120 min)",
    description:
      "Two 60-min occupational cycles: 50 min manual labor in sun + 10 min seated recovery in shade",
    duration_minutes: 120,
    phases: [
      {
        label: "Manual labor (Cycle 1)",
        duration_minutes: 50,
        met: 4.0,
        walking_speed_m_s: 0.5,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Shaded rest (Cycle 1)",
        duration_minutes: 10,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Manual labor (Cycle 2)",
        duration_minutes: 50,
        met: 4.0,
        walking_speed_m_s: 0.5,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Shaded rest (Cycle 2)",
        duration_minutes: 10,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
    ],
  },
};

export function scheduleTotalMinutes(phases: readonly ActivityPhase[] | null | undefined): number {
  if (!phases || phases.length === 0) return 0;
  return phases.reduce((sum, p) => sum + (Number.isFinite(p.duration_minutes) ? Math.trunc(p.duration_minutes) : 0), 0);
}

export function validateScheduleDuration(
  phases: readonly ActivityPhase[] | null | undefined,
  durationMinutes?: number,
): string | null {
  if (!phases || phases.length === 0) return null;
  if (phases.length > 12) return "Activity schedule supports at most 12 phases.";
  for (let i = 0; i < phases.length; i += 1) {
    const p = phases[i];
    if (!Number.isFinite(p.duration_minutes) || p.duration_minutes < 1) {
      return `Phase ${i + 1} duration must be at least 1 minute.`;
    }
  }
  if (durationMinutes !== undefined) {
    const total = scheduleTotalMinutes(phases);
    if (total !== durationMinutes) {
      return `Schedule total (${total} min) must equal simulation duration (${durationMinutes} min).`;
    }
  }
  return null;
}

const EXPOSURE_FILL: Record<PhaseExposure, string> = {
  sun: "rgba(251, 191, 36, 0.08)",
  shade: "rgba(148, 163, 184, 0.12)",
  indoor: "rgba(56, 189, 248, 0.11)",
};

export function extractActivityPhases(scenario: ScenarioResult): ActivityPhaseSummary[] {
  if (scenario.activity_phases && scenario.activity_phases.length > 0) {
    return scenario.activity_phases;
  }
  return [];
}

export function buildPlotlyPhaseOverlays(
  phases: readonly ActivityPhaseSummary[],
): Pick<Partial<Layout>, "shapes" | "annotations"> {
  if (!phases || phases.length === 0) {
    return {};
  }
  const shapes: NonNullable<Layout["shapes"]> = phases.map((phase) => ({
    type: "rect",
    xref: "x",
    yref: "paper",
    x0: phase.start_minute,
    x1: phase.end_minute,
    y0: 0,
    y1: 1,
    fillcolor: EXPOSURE_FILL[phase.exposure] ?? EXPOSURE_FILL.sun,
    line: { color: "rgba(148, 163, 184, 0.25)", width: 1, dash: "dot" },
    layer: "below",
  }));

  const annotations: NonNullable<Layout["annotations"]> = phases.map((phase) => ({
    xref: "x",
    yref: "paper",
    x: 0.5 * (phase.start_minute + phase.end_minute),
    y: 0.99,
    yanchor: "top",
    text: `${phase.label} (${phase.exposure})`,
    showarrow: false,
    font: { size: 10, color: "#94a3b8" },
    bgcolor: "rgba(15, 23, 42, 0.72)",
  }));

  return { shapes, annotations };
}
