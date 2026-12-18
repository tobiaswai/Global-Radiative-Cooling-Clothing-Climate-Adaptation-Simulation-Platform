"""Surrogate model context classification and human-readable labels (Stage 35, ADR 0035)."""

from __future__ import annotations

from app.schemas.activity import SCHEDULE_TEMPLATES
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.surrogate import SurrogateDatasetCreate

CANONICAL_START_HOUR = 12
CANONICAL_DURATION_MINUTES = 120


def is_canonical_context(spec: SurrogateDatasetCreate) -> bool:
    """Return True for the standard open-site midday 120-min constant-activity context.

    Specialized context models (e.g., morning commute schedule or urban street-canyon geometry)
    return False so default model auto-selection prefers general-purpose canonical models.
    """
    if spec.person.activity_schedule is not None:
        return False
    if spec.local_start_hour != CANONICAL_START_HOUR or spec.duration_minutes != CANONICAL_DURATION_MINUTES:
        return False

    env = spec.environment_assumptions
    default_env = EnvironmentAssumptions()
    return (
        env.urban_canyon_aspect_ratio is None
        and env.ground_model == default_env.ground_model
        and abs(env.sky_view_factor - default_env.sky_view_factor) <= 1e-9
        and env.sky_temperature_method == default_env.sky_temperature_method
        and env.mean_radiant_temperature_method == default_env.mean_radiant_temperature_method
    )


def _schedule_short_label(spec: SurrogateDatasetCreate) -> str:
    schedule = spec.person.activity_schedule
    if not schedule:
        return f"{spec.person.met:g} met, v={spec.person.walking_speed_m_s:g} m/s"
    dumped = [p.model_dump(mode="json") for p in schedule]
    for template in SCHEDULE_TEMPLATES.values():
        if [p.model_dump(mode="json") for p in template.phases] == dumped:
            if template.name == "commute_120":
                return "Commute 120"
            if template.name == "outdoor_work_120":
                return "Outdoor work 120"
            return template.label
    return f"{len(schedule)}-phase schedule"


def context_label(spec: SurrogateDatasetCreate) -> str:
    """Concise human-readable summary of a surrogate model's fixed scenario context."""
    parts = [
        _schedule_short_label(spec),
        f"{spec.local_start_hour:02d}:00",
        f"{spec.duration_minutes} min",
    ]
    env = spec.environment_assumptions
    default_env = EnvironmentAssumptions()
    if env.urban_canyon_aspect_ratio is not None:
        parts.append(f"canyon H/W={env.urban_canyon_aspect_ratio:g}")
    elif abs(env.sky_view_factor - default_env.sky_view_factor) > 1e-9:
        parts.append(f"SVF={env.sky_view_factor:g}")
    else:
        parts.append("open site")

    if env.ground_model != default_env.ground_model:
        parts.append(f"ground={env.ground_model}")
    if env.account_for_elevation_pressure:
        parts.append("ISA pressure")
    return " · ".join(parts)
