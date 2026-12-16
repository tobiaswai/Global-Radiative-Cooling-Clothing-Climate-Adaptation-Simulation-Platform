"""Activity presets and piecewise activity schedules (Stage 13, ADR 0012; Stage 32, ADR 0032)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

BodyPosition = Literal["standing", "sitting"]

ActivityName = Literal[
    "seated_rest",
    "standing",
    "slow_walk",
    "moderate_walk",
    "brisk_walk",
    "outdoor_labor",
    "jogging",
]

PhaseExposure = Literal["sun", "shade", "indoor"]
ScheduleTemplateName = Literal["commute_120", "outdoor_work_120"]

ISO_8996_WALKING = (
    "ISO 8996:2004, Annex B, walking on level even path (110/165/200 W/m^2 at "
    "2/4/5 km/h); 1 met = 58.15 W/m^2. Verify against the standard before publication."
)


class ActivityPreset(BaseModel):
    name: ActivityName
    label: str
    met: float
    walking_speed_m_s: float
    position: BodyPosition = "standing"
    reference: str


class ActivityPhase(BaseModel):
    """One contiguous segment of a piecewise activity & micro-environment schedule (Stage 32, ADR 0032)."""

    model_config = ConfigDict(extra="forbid")

    label: str | None = Field(default=None, max_length=60)
    duration_minutes: int = Field(ge=1, le=1440)
    met: float = Field(ge=0.7, le=10.0)
    walking_speed_m_s: float = Field(default=0.0, ge=0.0, le=2.5)
    position: BodyPosition = "standing"
    exposure: PhaseExposure = "sun"
    indoor_air_temperature_c: float = Field(default=26.0, ge=10.0, le=40.0)
    indoor_relative_humidity_percent: float = Field(default=50.0, ge=5.0, le=95.0)


class ScheduleTemplate(BaseModel):
    name: ScheduleTemplateName
    label: str
    description: str
    duration_minutes: int
    phases: list[ActivityPhase]


ACTIVITY_PRESETS: dict[str, ActivityPreset] = {
    preset.name: preset
    for preset in (
        ActivityPreset(
            name="seated_rest",
            label="Seated rest",
            met=1.0,
            walking_speed_m_s=0.0,
            position="sitting",
            reference="ISO 8996:2004, Annex B (seated, at rest, 58 W/m^2)",
        ),
        ActivityPreset(
            name="standing",
            label="Standing, light activity",
            met=1.4,
            walking_speed_m_s=0.0,
            position="standing",
            reference="ISO 8996:2004, Annex B (standing, light activity)",
        ),
        ActivityPreset(
            name="slow_walk",
            label="Slow walk, 2 km/h",
            met=1.9,
            walking_speed_m_s=0.56,
            position="standing",
            reference=ISO_8996_WALKING,
        ),
        ActivityPreset(
            name="moderate_walk",
            label="Moderate walk, 4 km/h",
            met=2.8,
            walking_speed_m_s=1.11,
            position="standing",
            reference=ISO_8996_WALKING,
        ),
        ActivityPreset(
            name="brisk_walk",
            label="Brisk walk, 5 km/h",
            met=3.4,
            walking_speed_m_s=1.39,
            position="standing",
            reference=ISO_8996_WALKING,
        ),
        ActivityPreset(
            name="outdoor_labor",
            label="Outdoor manual labor",
            met=4.0,
            walking_speed_m_s=0.5,
            position="standing",
            reference="ISO 8996:2004, Annex B (heavy occupational activity, ~235 W/m^2)",
        ),
        ActivityPreset(
            name="jogging",
            label="Jogging, 8 km/h",
            met=7.0,
            walking_speed_m_s=2.22,
            position="standing",
            reference="Ainsworth et al. 2011 Compendium of Physical Activities (running, 8 km/h)",
        ),
    )
}


SCHEDULE_TEMPLATES: dict[str, ScheduleTemplate] = {
    template.name: template
    for template in (
        ScheduleTemplate(
            name="commute_120",
            label="Urban Commute (120 min)",
            description="20 min sun walk -> 10 min shaded transit wait -> 30 min indoor transit -> 20 min sun walk -> 40 min indoor office",
            duration_minutes=120,
            phases=[
                ActivityPhase(
                    label="Walk to transit",
                    duration_minutes=20,
                    met=2.8,
                    walking_speed_m_s=1.11,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Wait in shade",
                    duration_minutes=10,
                    met=1.4,
                    walking_speed_m_s=0.0,
                    position="standing",
                    exposure="shade",
                ),
                ActivityPhase(
                    label="Indoor transit",
                    duration_minutes=30,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="indoor",
                    indoor_air_temperature_c=26.0,
                    indoor_relative_humidity_percent=50.0,
                ),
                ActivityPhase(
                    label="Walk outdoors",
                    duration_minutes=20,
                    met=2.8,
                    walking_speed_m_s=1.11,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Indoor office",
                    duration_minutes=40,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="indoor",
                    indoor_air_temperature_c=26.0,
                    indoor_relative_humidity_percent=50.0,
                ),
            ],
        ),
        ScheduleTemplate(
            name="outdoor_work_120",
            label="Outdoor Work-Rest Cycles (120 min)",
            description="Two 60-min occupational cycles: 50 min manual labor in sun + 10 min seated recovery in shade",
            duration_minutes=120,
            phases=[
                ActivityPhase(
                    label="Manual labor (Cycle 1)",
                    duration_minutes=50,
                    met=4.0,
                    walking_speed_m_s=0.5,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Shaded rest (Cycle 1)",
                    duration_minutes=10,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="shade",
                ),
                ActivityPhase(
                    label="Manual labor (Cycle 2)",
                    duration_minutes=50,
                    met=4.0,
                    walking_speed_m_s=0.5,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Shaded rest (Cycle 2)",
                    duration_minutes=10,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="shade",
                ),
            ],
        ),
    )
}
