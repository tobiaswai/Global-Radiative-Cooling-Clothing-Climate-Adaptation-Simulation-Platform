import type { BodyPosition, PersonInput } from "@/types/simulation";

export type ActivityPresetName =
  | "seated_rest"
  | "standing"
  | "slow_walk"
  | "moderate_walk"
  | "brisk_walk"
  | "outdoor_labor"
  | "jogging";

/** Mirrors ACTIVITY_PRESETS in app/schemas/activity.py (ADR 0012, ADR 0032). One preset per line. */
export const ACTIVITY_PRESETS: Record<
  ActivityPresetName,
  { label: string; met: number; walking_speed_m_s: number; position: BodyPosition }
> = {
  seated_rest: { label: "Seated rest", met: 1.0, walking_speed_m_s: 0, position: "sitting" },
  standing: { label: "Standing, light activity", met: 1.4, walking_speed_m_s: 0, position: "standing" },
  slow_walk: { label: "Slow walk, 2 km/h", met: 1.9, walking_speed_m_s: 0.56, position: "standing" },
  moderate_walk: { label: "Moderate walk, 4 km/h", met: 2.8, walking_speed_m_s: 1.11, position: "standing" },
  brisk_walk: { label: "Brisk walk, 5 km/h", met: 3.4, walking_speed_m_s: 1.39, position: "standing" },
  outdoor_labor: { label: "Outdoor manual labor", met: 4.0, walking_speed_m_s: 0.5, position: "standing" },
  jogging: { label: "Jogging, 8 km/h", met: 7.0, walking_speed_m_s: 2.22, position: "standing" },
};

export function matchActivity(person: PersonInput): ActivityPresetName | "custom" {
  for (const name of Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]) {
    const preset = ACTIVITY_PRESETS[name];
    if (
      preset.met === person.met &&
      preset.walking_speed_m_s === (person.walking_speed_m_s ?? 0)
    ) {
      return name;
    }
  }
  return "custom";
}
