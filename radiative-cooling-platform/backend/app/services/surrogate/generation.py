"""Physics-labelled rows for surrogate training (Stage 13, ADR 0011; anchors Stage 15, ADR 0014)."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any, get_args

import pandas as pd

from app.core.cities import get_city
from app.schemas.optimization import EvaluationMetrics, MetricName
from app.schemas.simulation import MaterialInput, ScenarioResult
from app.schemas.surrogate import SurrogateDatasetCreate, SurrogateDatasetEstimate
from app.services.optimization.evaluator import PreparedSample, SampleWindowSpec, prepare_samples
from app.services.optimization.metrics import compute_metrics
from app.services.surrogate.anchors import (
    ALL_ANCHOR_COLUMNS,
    ANCHOR_COLUMNS,
    ANCHOR_KEYS,
    ANCHOR_STATE_COLUMNS,
    anchor_material,
    anchor_state_values,
    anchor_values,
    uses_anchor_state,
)
from app.services.surrogate.features import WEATHER_FEATURES, weather_feature_names, weather_features
from app.services.surrogate.sampling import sample_materials
from app.services.two_node import simulate_material_with_interpolator

LABEL_COLUMNS: tuple[str, ...] = get_args(MetricName)
CONTEXT_COLUMNS: tuple[str, ...] = (
    "city_id", "latitude", "month", "sample_date", "weight_days", "material_index",
)
ANCHOR_FRAME_COLUMNS: tuple[str, ...] = (*ANCHOR_KEYS, *ALL_ANCHOR_COLUMNS, *ANCHOR_STATE_COLUMNS)
CANCEL_CHECK_EVERY = 16


class SurrogateCancelled(Exception):
    pass


def empty_anchor_frame() -> pd.DataFrame:
    return pd.DataFrame(columns=list(ANCHOR_FRAME_COLUMNS))


@dataclass
class ChunkOutput:
    frame: pd.DataFrame
    anchors: pd.DataFrame = field(default_factory=empty_anchor_frame)
    skipped: list[dict] = field(default_factory=list)
    weather_payload_sha256: str | None = None
    simulation_count: int = 0
    rejected_material_count: int = 0


@dataclass
class AnchorOutput:
    anchors: pd.DataFrame
    simulation_count: int
    weather_payload_sha256: str | None


def frame_columns(spec: SurrogateDatasetCreate) -> list[str]:
    return [
        *CONTEXT_COLUMNS,
        *weather_feature_names(getattr(spec, "environment_assumptions", None)),
        *spec.variable_names,
        *LABEL_COLUMNS,
    ]


def window_spec(spec: SurrogateDatasetCreate, city_id: str, month: int, *, year: int | None = None) -> SampleWindowSpec:
    return SampleWindowSpec(
        city_id=city_id, year=spec.year if year is None else year, months=(month,),
        sample_days_per_month=spec.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes, person=spec.person,
        control_material=spec.control_material,
        environment_assumptions=spec.environment_assumptions,
    )


def simulate_and_score(
    sample: PreparedSample, material: MaterialInput, spec: SurrogateDatasetCreate
) -> tuple[ScenarioResult, EvaluationMetrics]:
    candidate = simulate_material_with_interpolator(
        spec.duration_minutes, spec.output_interval_minutes,
        sample.interpolator, spec.person, material,
    )
    metrics = compute_metrics(
        [(1, sample.control, candidate)],
        skin_threshold_c=spec.skin_threshold_c,
        core_threshold_c=spec.core_threshold_c,
        comfort_band_lower_set_c=spec.comfort_band_lower_set_c,
        comfort_band_upper_set_c=spec.comfort_band_upper_set_c,
    )
    return candidate, metrics


def evaluate_material(
    sample: PreparedSample, material: MaterialInput, spec: SurrogateDatasetCreate
) -> EvaluationMetrics:
    """The single physics evaluation shared by generation, anchors, screening and fallback."""
    return simulate_and_score(sample, material, spec)[1]


def anchor_context_values(
    sample: PreparedSample, spec: SurrogateDatasetCreate, bundle: Mapping[str, Any] | str | None,
    material: MaterialInput | None = None,
) -> dict[str, float]:
    result, metrics = simulate_and_score(sample, material or anchor_material(spec), spec)
    values = anchor_values(metrics)
    if uses_anchor_state(bundle):
        values.update(anchor_state_values(result))
    return values


def anchor_record(
    sample: PreparedSample, city_id: str, material: MaterialInput, spec: SurrogateDatasetCreate
) -> dict:
    result, metrics = simulate_and_score(sample, material, spec)
    return {
        "city_id": city_id,
        "sample_date": sample.start_time_local.date().isoformat(),
        **anchor_values(metrics),
        **anchor_state_values(result),
    }


async def generate_chunk(
    spec: SurrogateDatasetCreate,
    city_id: str,
    month: int,
    *,
    year: int | None = None,
    should_cancel: Callable[[], bool] = lambda: False,
) -> ChunkOutput:
    preparation = await prepare_samples(window_spec(spec, city_id, month, year=year), require_samples=False)
    materials, rejected = sample_materials(spec)
    city = get_city(city_id)
    anchor = anchor_material(spec)

    rows: list[dict] = []
    anchors: list[dict] = []
    simulations = len(preparation.samples)  # one control run per sample day
    for sample in preparation.samples:
        anchors.append(anchor_record(sample, city.id, anchor, spec))
        simulations += 1
        weather = weather_features(sample.interpolator, spec.duration_minutes)
        for position, sampled in enumerate(materials):
            if position % CANCEL_CHECK_EVERY == 0 and should_cancel():
                raise SurrogateCancelled()
            metrics = evaluate_material(sample, sampled.material, spec)
            simulations += 1
            rows.append({
                "city_id": city.id,
                "latitude": city.latitude,
                "month": month,
                "sample_date": sample.start_time_local.date().isoformat(),
                "weight_days": sample.weight_days,
                "material_index": sampled.index,
                **weather,
                **sampled.parameters,
                **{label: getattr(metrics, label) for label in LABEL_COLUMNS},
            })

    return ChunkOutput(
        frame=pd.DataFrame(rows, columns=frame_columns(spec)),
        anchors=pd.DataFrame(anchors, columns=list(ANCHOR_FRAME_COLUMNS)),
        skipped=list(preparation.skipped),
        weather_payload_sha256=preparation.weather_payload_sha256.get(f"{month:02d}"),
        simulation_count=simulations,
        rejected_material_count=rejected,
    )


async def generate_anchor_chunk(spec: SurrogateDatasetCreate, city_id: str, month: int, *, year: int | None = None) -> AnchorOutput:
    """Anchors only (backfill of Stage 13/14 datasets). Same samples as generate_chunk."""
    preparation = await prepare_samples(window_spec(spec, city_id, month, year=year), require_samples=False)
    city = get_city(city_id)
    anchor = anchor_material(spec)
    records = [anchor_record(sample, city.id, anchor, spec) for sample in preparation.samples]
    return AnchorOutput(
        anchors=pd.DataFrame(records, columns=list(ANCHOR_FRAME_COLUMNS)),
        simulation_count=2 * len(preparation.samples),
        weather_payload_sha256=preparation.weather_payload_sha256.get(f"{month:02d}"),
    )


def estimate_dataset_cost(spec: SurrogateDatasetCreate) -> SurrogateDatasetEstimate:
    materials, rejected = sample_materials(spec)
    samples = spec.weather_sample_count()
    return SurrogateDatasetEstimate(
        chunk_count=len(spec.chunk_keys()),
        weather_sample_count=samples,
        material_count=spec.material_count,
        valid_material_count=len(materials),
        rejected_material_count=rejected,
        thermal_simulation_count=samples * (len(materials) + 2),  # + control + anchor
    )


def materials_frame(spec: SurrogateDatasetCreate) -> pd.DataFrame:
    materials, _ = sample_materials(spec)
    return pd.DataFrame([{"material_index": m.index, **m.parameters} for m in materials])