import { describe, expect, it } from "vitest";

import { GLOBAL_MAP_METRICS } from "@/components/global-adaptation-map";
import { ACTIVITY_PRESETS } from "@/lib/activity-presets";
import {
  buildPlotlyPhaseOverlays,
  SCHEDULE_TEMPLATES,
  scheduleTotalMinutes,
  validateScheduleDuration,
} from "@/lib/activity-schedule";
import { COMPARISON_METRIC_LABELS } from "@/lib/comparison-labels";
import {
  DEFAULT_COMFORT_BAND_LOWER_SET_C,
  DEFAULT_COMFORT_BAND_UPPER_SET_C,
  MAX_AGGREGATED_METRICS,
  METRIC_DIRECTIONS,
  METRIC_LABELS,
  METRIC_SCALES,
} from "@/lib/optimization-labels";
import { defaultSense } from "@/lib/screening";
import { ALL_SURROGATE_TARGETS } from "@/lib/surrogate-training";

describe("Stage 32 frontend schedule, comfort, and heat-load helpers", () => {
  it("exposes 7 activity presets and 120-minute schedule templates", () => {
    expect(Object.keys(ACTIVITY_PRESETS)).toHaveLength(7);
    expect(ACTIVITY_PRESETS.seated_rest.position).toBe("sitting");
    expect(ACTIVITY_PRESETS.outdoor_labor.met).toBe(4.0);
    expect(ACTIVITY_PRESETS.jogging.met).toBe(7.0);

    expect(scheduleTotalMinutes(SCHEDULE_TEMPLATES.commute_120.phases)).toBe(120);
    expect(scheduleTotalMinutes(SCHEDULE_TEMPLATES.outdoor_work_120.phases)).toBe(120);
    expect(validateScheduleDuration(SCHEDULE_TEMPLATES.commute_120.phases, 120)).toBeNull();
    expect(validateScheduleDuration(SCHEDULE_TEMPLATES.commute_120.phases, 90)).toContain("must equal");
  });

  it("builds Plotly phase rectangles and annotations from resolved activity_phases", () => {
    const overlays = buildPlotlyPhaseOverlays([
      {
        phase_index: 0,
        label: "Sun walk",
        start_minute: 0,
        end_minute: 20,
        met: 2.8,
        walking_speed_m_s: 1.11,
        position: "standing",
        exposure: "sun",
      },
      {
        phase_index: 1,
        label: "Indoor transit",
        start_minute: 20,
        end_minute: 60,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "indoor",
      },
    ]);
    expect(overlays.shapes).toHaveLength(2);
    expect(overlays.annotations).toHaveLength(2);
  });

  it("keeps 19 metrics consistent across labels, directions, scales, defaultSense, and surrogate targets", () => {
    const metricKeys = Object.keys(METRIC_LABELS);
    expect(metricKeys).toHaveLength(19);
    expect(Object.keys(METRIC_DIRECTIONS)).toHaveLength(19);
    expect(ALL_SURROGATE_TARGETS).toHaveLength(19);
    expect(DEFAULT_COMFORT_BAND_LOWER_SET_C).toBe(22.2);
    expect(DEFAULT_COMFORT_BAND_UPPER_SET_C).toBe(25.6);

    expect(defaultSense("mean_heat_load_reduction_w_m2")).toBe("maximize");
    expect(defaultSense("mean_comfort_benefit_degree_hours")).toBe("maximize");
    expect(defaultSense("set_cold_degree_hours")).toBe("minimize");
    expect(defaultSense("peak_dehydration_percent")).toBe("minimize");
    expect(MAX_AGGREGATED_METRICS.has("peak_dehydration_percent")).toBe(true);
    expect(METRIC_SCALES.mean_heat_load_reduction_w_m2).toBe(5);

    expect(GLOBAL_MAP_METRICS.map((m) => m.key)).toContain("net_comfort_benefit_degree_hours");
    expect(GLOBAL_MAP_METRICS.map((m) => m.key)).toContain("overcooling_degree_hours");
    expect(COMPARISON_METRIC_LABELS.net_comfort_benefit_degree_hours).toBeTruthy();
  });
});
