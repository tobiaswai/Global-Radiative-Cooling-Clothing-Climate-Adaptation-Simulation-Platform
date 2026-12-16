"""Surrogate climate atlas: precomputed day context + fast material queries (Stage 18, ADR 0018).

Build: per (city, sample day) run the control garment, the anchor (anchored models), the weather
features, the domain check, the exposure statistics and the control degree-hours once.
Query: surrogate inference on in-domain days only, aggregated with the global-batch rules, so a
verification batch with the same context measures surrogate error and nothing else.
"""

from __future__ import annotations

import asyncio
import csv
import io
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from functools import lru_cache
from pathlib import Path
from time import perf_counter
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from app.core.cities import get_city
from app.schemas.atlas import (
    AtlasCityContext, AtlasCityPrediction, AtlasComparisonRow, AtlasContextSummary, AtlasCreate,
    AtlasDetail, AtlasMaterial, AtlasMaterialResult, AtlasMaterialSummary, AtlasMetricSummary,
    AtlasQueryResponse, AtlasResponse, AtlasVerificationComparison, AtlasVerificationRecord,
)
from app.schemas.global_batch import GlobalBatchCreate
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import DEFAULT_MAE_THRESHOLDS, SurrogateDatasetCreate, TargetPrediction
from app.services.climate_adaptation import get_next_month_start, is_exposure_eligible
from app.services.environment_model import padding_hours_for, weather_request_options
from app.services.exposure_statistics import time_weighted_mean
from app.services.global_batch_export import analytics_metric_of, heat_stress_of
from app.services.heat_stress import excess_degree_hours
from app.services.optimization.evaluator import SampleWindowSpec, prepare_samples
from app.services.weather import get_historical_weather_range
from app.services.optimization.variables import candidate_material
from app.services.surrogate.anchors import anchor_material, base_parameters
from app.services.surrogate.domain import bundle_material_domain
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.dataset_io import file_sha256
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.inference import MATERIAL_DISTANCE, sample_domain_violations
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.weather_interpolation import WeatherInterpolator
from app.services.surrogate.temporal import IN_TRAINING, temporal_warning

COOLING = "mean_skin_cooling_c"
CORE = "mean_core_cooling_c"
SET_COOLING = "mean_set_cooling_c"
DOSE = "skin_excess_degree_hours"
BOUND_TOLERANCE = 1e-9
SHARE_TOLERANCE = 1e-12

METRIC_COOLING = "annual_mean_skin_cooling_c"
METRIC_SET_COOLING = "annual_mean_set_cooling_c"
METRIC_RATE = "adaptation_rate_percent"
METRIC_DOSE = "skin_excess_degree_hours_avoided"
VERIFY_METRICS: tuple[str, ...] = (METRIC_COOLING, METRIC_RATE, METRIC_DOSE)
VERIFY_MAE_FACTOR = 1.5
VERIFY_MIN_SPEARMAN = 0.8
VERIFY_RATE_MAE_PP = 10.0
MIN_SPEARMAN_CITIES = 3
RANK_SPREAD_FACTOR = 2.0

Progress = Callable[[int, str], None]
Triple = tuple[np.ndarray, np.ndarray, np.ndarray]


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------

def window_exposure(interpolator: WeatherInterpolator, duration_minutes: int) -> tuple[float, float]:
    """Exposure-window mean air temperature and GHI, identical to compute_exposure_window_statistics."""
    end = duration_minutes * 60.0
    relative = interpolator.relative_seconds
    knots = np.concatenate(([0.0], relative[(relative > 0.0) & (relative < end)], [end]))
    air = np.interp(knots, relative, interpolator.temperatures)
    ghi = np.maximum(0.0, np.interp(knots, relative, interpolator.ghi_values))
    return time_weighted_mean(knots, air), time_weighted_mean(knots, ghi)


def atlas_window(spec: SurrogateDatasetCreate, request: AtlasCreate, city_id: str) -> SampleWindowSpec:
    return SampleWindowSpec(
        city_id=city_id, year=request.year, months=request.months,
        sample_days_per_month=request.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes, person=spec.person,
        control_material=spec.control_material, environment_assumptions=spec.environment_assumptions,
        year_months=request.ordered_year_months,
    )


@dataclass
class AtlasContextOutput:
    frame: pd.DataFrame
    summary: AtlasContextSummary


async def build_atlas_context(
    request: AtlasCreate, bundle: dict, *, progress: Progress = lambda p, s: None,
) -> AtlasContextOutput:
    started = perf_counter()
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    anchored = is_anchored(bundle)
    anchor = anchor_material(spec) if anchored else None
    cities = [get_city(c) for c in (request.city_ids or [])]
    if not cities:
        raise ValueError("atlas has no cities")

    rows: list[dict] = []
    skipped: list[dict] = []
    payloads: dict[str, str | None] = {}
    simulations = 0
    for position, city in enumerate(cities):
        progress(2 + round(93 * position / len(cities)), f"preparing_{city.id}")
        if city.id.startswith("grid_") and len(request.ordered_year_months) > 1:
            first_y, first_m = request.ordered_year_months[0]
            last_y, last_m = request.ordered_year_months[-1]
            span_start = datetime(first_y, first_m, 1)
            span_end = get_next_month_start(year=last_y, month=last_m) + timedelta(
                hours=spec.local_start_hour,
                minutes=spec.duration_minutes,
            )
            for attempt in range(3):
                try:
                    await get_historical_weather_range(
                        city=city,
                        start_time_local=span_start,
                        end_time_local=span_end,
                        padding_hours=padding_hours_for(spec.environment_assumptions),
                        require_window_coverage=False,
                        **weather_request_options(spec.environment_assumptions),
                    )
                    break
                except Exception:  # noqa: BLE001
                    if attempt == 2:
                        break
                    await asyncio.sleep(1.0 * (attempt + 1))
        report = await prepare_samples(atlas_window(spec, request, city.id), require_samples=False)
        skipped.extend({**item, "city_id": city.id} for item in report.skipped)
        payloads.update({f"{city.id}-{month}": sha for month, sha in report.weather_payload_sha256.items()})
        for sample in report.samples:
            progress(2 + round(93 * position / len(cities)), f"analyzing_{city.id}")
            simulations += 1  # control run inside prepare_samples
            values = weather_features(sample.interpolator, spec.duration_minutes)
            if anchored:
                values.update(anchor_context_values(sample, spec, bundle, anchor))
                simulations += 1
            violations = sample_domain_violations(bundle, values)
            air, ghi = window_exposure(sample.interpolator, spec.duration_minutes)
            rows.append({
                "city_id": city.id,
                "latitude": city.latitude,
                "month": sample.start_time_local.month,
                "sample_date": sample.start_time_local.date().isoformat(),
                "weight_days": int(sample.weight_days),
                "exposure_mean_air_temperature_c": air,
                "exposure_mean_ghi_w_m2": ghi,
                "exposure_eligible": bool(is_exposure_eligible(
                    mean_air_temperature_c=air, mean_solar_radiation_w_m2=ghi, request=request)),
                "control_skin_excess_degree_hours": excess_degree_hours(
                    sample.control, "skin_temperature_c", spec.skin_threshold_c),
                "in_domain": not violations,
                "domain_violations": ",".join(violations),
                **values,
            })
    if not rows:
        raise RuntimeError("No usable sample day: every sample failed weather validation")

    frame = pd.DataFrame(rows)
    training = set(bundle.get("training_cities", []))
    contexts = []
    for city in cities:
        part = frame[frame["city_id"] == city.id]
        weights = part["weight_days"].to_numpy(dtype=float)
        inside = part["in_domain"].to_numpy(dtype=bool)
        eligible = inside & part["exposure_eligible"].to_numpy(dtype=bool)
        total = float(weights.sum())
        contexts.append(AtlasCityContext(
            city_id=city.id, city_name=city.name, country=city.country, latitude=city.latitude,
            longitude=city.longitude, in_training=city.id in training, sample_count=len(part),
            skipped_sample_count=sum(1 for s in skipped if s["city_id"] == city.id),
            weighted_days=int(total), in_domain_weighted_days=int(weights[inside].sum()),
            eligible_weighted_days=int(weights[eligible].sum()),
            in_domain_share=round(float(weights[inside].sum()) / total, 4) if total > 0 else 0.0,
        ))

    summary = AtlasContextSummary(
        target_mode=bundle_target_mode(bundle), sample_count=len(frame),
        in_domain_sample_count=int(frame["in_domain"].sum()), skipped_sample_count=len(skipped),
        context_simulations=simulations, cities=contexts,
        untrained_city_ids=sorted(c.id for c in cities if c.id not in training),
        skipped_samples=skipped, weather_payload_sha256=payloads,
        elapsed_seconds=round(perf_counter() - started, 3),
    )
    return AtlasContextOutput(frame, summary)


@lru_cache(maxsize=8)
def load_atlas_context(path: str, sha256: str) -> pd.DataFrame:
    """Read-only cached context. Callers must not mutate the returned frame."""
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"atlas context not found: {path}")
    if file_sha256(file) != sha256:
        raise ValueError(f"atlas context checksum mismatch: {path}")
    return pd.read_parquet(file)


# --------------------------------------------------------------------------
# Query
# --------------------------------------------------------------------------

@dataclass
class ResolvedMaterial:
    label: str
    parameters: dict[str, float]
    material: MaterialInput | None
    message: str | None
    out_of_range: list[str]


def resolve_atlas_material(spec: SurrogateDatasetCreate, item: AtlasMaterial) -> ResolvedMaterial:
    names = spec.variable_names
    parameters = {**base_parameters(spec), **{k: float(v) for k, v in item.parameters.items() if k in names}}
    unknown = sorted(set(item.parameters) - set(names))
    if unknown:
        return ResolvedMaterial(item.label, parameters, None,
                                "not variables of the surrogate model: " + ", ".join(unknown), [])
    try:
        material = candidate_material(spec.base_material, parameters)
    except ValueError as error:
        return ResolvedMaterial(item.label, parameters, None, f"physically impossible garment: {error}"[:300], [])
    out = [v.name for v in spec.variables
           if parameters[v.name] < v.lower - BOUND_TOLERANCE or parameters[v.name] > v.upper + BOUND_TOLERANCE]
    message = None if not out else "outside the surrogate training range: " + ", ".join(out)
    return ResolvedMaterial(item.label, parameters, material, message, out)


def _weighted_mean(weights: np.ndarray, values: np.ndarray) -> float | None:
    total = float(weights.sum())
    return None if total <= 0 else float(np.dot(weights, values) / total)


def _triple(
    weights: np.ndarray,
    frame: pd.DataFrame,
    target: str,
    margin: float | None = None,
) -> TargetPrediction | None:
    if f"p:{target}" not in frame.columns:
        return None
    point = _weighted_mean(weights, frame[f"p:{target}"].to_numpy(dtype=float))
    if point is None:
        return None
    lower = _weighted_mean(weights, frame[f"lo:{target}"].to_numpy(dtype=float))
    upper = _weighted_mean(weights, frame[f"hi:{target}"].to_numpy(dtype=float))
    if margin is not None:
        lower = min(lower - margin, point)
        upper = max(upper + margin, point)
    return TargetPrediction(value=round(point, 6), lower=round(lower, 6), upper=round(upper, 6))


def summarize_cities(
    context: pd.DataFrame,
    predictions: dict[str, Triple],
    *,
    request: AtlasCreate,
    values_trusted: bool,
    aggregate_margins: dict[str, float] | None = None,
) -> list[AtlasCityPrediction]:
    """Global-batch aggregation per city. ``predictions`` are aligned with the in-domain rows of ``context``."""
    margins = aggregate_margins or {}
    inside = context.loc[context["in_domain"].to_numpy(dtype=bool)].reset_index(drop=True)
    for target, (point, lower, upper) in predictions.items():
        if len(point) != len(inside):
            raise ValueError("predictions are not aligned with the in-domain rows of the atlas")
        inside[f"p:{target}"] = np.asarray(point, dtype=float)
        inside[f"lo:{target}"] = np.asarray(lower, dtype=float)
        inside[f"hi:{target}"] = np.asarray(upper, dtype=float)

    threshold = request.minimum_skin_improvement_c
    out: list[AtlasCityPrediction] = []
    for city_id in dict.fromkeys(context["city_id"].astype(str)):
        city = get_city(city_id)
        everything = context[context["city_id"] == city_id]
        rows = inside[inside["city_id"] == city_id]
        total = float(everything["weight_days"].sum())
        covered = float(rows["weight_days"].sum())
        share = covered / total if total > 0 else 0.0
        eligible = rows[rows["exposure_eligible"].to_numpy(dtype=bool)]
        eligible_weights = eligible["weight_days"].to_numpy(dtype=float)

        cooling = _triple(
            eligible_weights,
            eligible,
            COOLING,
            float(margins[COOLING]) if COOLING in margins else None,
        )
        core = _triple(
            eligible_weights,
            eligible,
            CORE,
            float(margins[CORE]) if CORE in margins else None,
        )
        set_cooling = _triple(
            eligible_weights,
            eligible,
            SET_COOLING,
            float(margins[SET_COOLING]) if SET_COOLING in margins else None,
        )
        rates: list[float | None] = [None, None, None]
        if cooling is not None:
            denominator = float(eligible_weights.sum())
            rates = [
                round(100.0 * float(eligible_weights[eligible[f"{p}:{COOLING}"].to_numpy(dtype=float)
                                                      >= threshold].sum()) / denominator, 4)
                for p in ("p", "lo", "hi")
            ]

        dose, extrapolated = None, False
        if f"p:{DOSE}" in rows.columns and covered > 0:
            weights = rows["weight_days"].to_numpy(dtype=float)
            control = rows["control_skin_excess_degree_hours"].to_numpy(dtype=float)
            scale = total / covered
            extrapolated = share < 1.0 - SHARE_TOLERANCE

            def avoided_raw(column: str) -> float:
                return float(np.dot(weights, control - rows[column].to_numpy(dtype=float))) * scale

            val_dose = avoided_raw(f"p:{DOSE}")
            lo_dose = avoided_raw(f"hi:{DOSE}")
            hi_dose = avoided_raw(f"lo:{DOSE}")
            if DOSE in margins:
                scaled_m = total * float(margins[DOSE])
                lo_dose = min(lo_dose - scaled_m, val_dose)
                hi_dose = max(hi_dose + scaled_m, val_dose)
            dose = TargetPrediction(
                value=round(val_dose, 4),
                lower=round(lo_dose, 4),
                upper=round(hi_dose, 4),
            )

        trusted = values_trusted and share >= request.minimum_in_domain_share - SHARE_TOLERANCE
        out.append(AtlasCityPrediction(
            city_id=city.id, city_name=city.name, country=city.country, latitude=city.latitude,
            longitude=city.longitude, source="surrogate" if trusted else "physics_required",
            in_domain_share=round(share, 4), weighted_days=int(total),
            eligible_weighted_days=int(eligible_weights.sum()),
            annual_mean_skin_cooling_c=cooling, annual_mean_core_cooling_c=core,
            annual_mean_set_cooling_c=set_cooling,
            adaptation_rate_percent=rates[0], adaptation_rate_lower_percent=rates[1],
            adaptation_rate_upper_percent=rates[2],
            skin_excess_degree_hours_avoided=dose, degree_hours_extrapolated=extrapolated,
        ))
    return out


def material_summary(cities: Sequence[AtlasCityPrediction]) -> AtlasMaterialSummary:
    trusted = {c.city_id: c.annual_mean_skin_cooling_c.value for c in cities
               if c.source == "surrogate" and c.annual_mean_skin_cooling_c is not None}
    trusted_set = [c.annual_mean_set_cooling_c.value for c in cities
                   if c.source == "surrogate" and c.annual_mean_set_cooling_c is not None]
    return AtlasMaterialSummary(
        surrogate_city_count=sum(c.source == "surrogate" for c in cities),
        physics_required_city_count=sum(c.source == "physics_required" for c in cities),
        mean_annual_skin_cooling_c=round(float(np.mean(list(trusted.values()))), 6) if trusted else None,
        mean_annual_set_cooling_c=round(float(np.mean(trusted_set)), 6) if trusted_set else None,
        best_city_id=max(trusted, key=trusted.get) if trusted else None,
        worst_city_id=min(trusted, key=trusted.get) if trusted else None,
    )


AGGREGATE_RULE_FIELDS = (
    ("aggregate_minimum_air_temperature_c", "minimum_air_temperature_c"),
    ("aggregate_minimum_solar_radiation_w_m2", "minimum_solar_radiation_w_m2"),
    ("aggregate_exposure_match_mode", "exposure_match_mode"),
)


def aggregate_rule_mismatch(bundle: dict, request: AtlasCreate) -> list[str]:
    training = bundle.get("training") or {}
    return [atlas_field for model_field, atlas_field in AGGREGATE_RULE_FIELDS
            if model_field in training and training[model_field] != getattr(request, atlas_field)]


def rank_materials(results: Sequence[AtlasMaterialResult]) -> None:
    """Within-city rank by annual mean skin cooling (ranking use, ADR 0016)."""
    valid = [r for r in results if r.cities]
    if not valid:
        return
    for index in range(len(valid[0].cities)):
        scored = [(r.cities[index].annual_mean_skin_cooling_c.value, r) for r in valid
                  if r.cities[index].annual_mean_skin_cooling_c is not None]
        for rank, (_, result) in enumerate(sorted(scored, key=lambda item: -item[0]), start=1):
            result.cities[index].rank = rank


def query_atlas(
    bundle: dict, context: pd.DataFrame, request: AtlasCreate, items: Sequence[AtlasMaterial], *,
    atlas_id: str, model_id: str, values_trusted: bool, accepted_uses: Sequence[str],
    temporal_status: str = IN_TRAINING, training_years: Sequence[int] = (),
) -> AtlasQueryResponse:
    started = perf_counter()
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    mat_domain = bundle_material_domain(bundle)
    aggregate_margins = {k: float(v) for k, v in (bundle.get("aggregate_margins") or {}).items()}
    interval_calibrated = bool(aggregate_margins)
    inside = context.loc[context["in_domain"].to_numpy(dtype=bool)].reset_index(drop=True)
    results: list[AtlasMaterialResult] = []
    rows = 0
    for item in items:
        resolved = resolve_atlas_material(spec, item)
        rounded = {k: round(v, 6) for k, v in resolved.parameters.items()}
        if resolved.material is None or resolved.out_of_range:
            results.append(AtlasMaterialResult(
                label=item.label, parameters=rounded, valid=resolved.material is not None,
                message=resolved.message, out_of_range_variables=resolved.out_of_range))
            continue
        mat_sparse = (
            mat_domain is not None
            and mat_domain.distance_of(resolved.parameters) > mat_domain.threshold
        )
        predictions: dict[str, Triple] = {}
        if len(inside):
            table = inside.assign(**resolved.parameters, material_index=0)
            quantities = pd.DataFrame([{"material_index": 0, **material_quantities(resolved.material)}])
            predictions = predict_table(bundle, with_features(bundle, spec, table, quantities))
            rows += len(table)
        cities = summarize_cities(
            context,
            predictions,
            request=request,
            values_trusted=values_trusted and not mat_sparse,
            aggregate_margins=aggregate_margins,
        )
        mat_message = (
            "material lies in a sparse region of the training material simplex "
            f"(distance > {mat_domain.threshold:.2f}); verify with physics"
            if mat_sparse and mat_domain is not None
            else None
        )
        results.append(AtlasMaterialResult(
            label=item.label,
            parameters=rounded,
            valid=True,
            message=mat_message,
            out_of_range_variables=[MATERIAL_DISTANCE] if mat_sparse else [],
            cities=cities,
            summary=material_summary(cities),
        ))
    rank_materials(results)

    warnings: list[str] = []
    year_label: int | str = (
        f"{request.year}–{request.year + 1}" if request.start_month > request.end_month else request.year
    )
    note = temporal_warning(temporal_status, year_label, training_years)
    if note:
        warnings.append(note)
    if not values_trusted:
        warnings.append("model is not accepted for aggregate prediction, is stale, or the year is an unvalidated "
                        "temporal extrapolation: city values are indicative; only within-city ranks are supported "
                        "(ADR 0016, ADR 0020). Verify with physics.")
    mismatched = aggregate_rule_mismatch(bundle, request)
    if mismatched:
        warnings.append("aggregate acceptance used different exposure rules ("
                        + ", ".join(mismatched) + "); the aggregate error may not apply exactly")
    untrained = sorted(set(context["city_id"].astype(str)) - set(bundle.get("training_cities", [])))
    if untrained:
        warnings.append("cities not in the training set (generalisation tested only by leave-one-city): "
                        + ", ".join(untrained))
    physics_required = sorted({c.city_id for r in results for c in r.cities if c.source == "physics_required"})
    if physics_required and values_trusted:
        warnings.append("in-domain share below the minimum, run physics for: " + ", ".join(physics_required))
    if any(c.degree_hours_extrapolated for r in results for c in r.cities):
        warnings.append("degree-hours avoided are scaled from in-domain days to all days where coverage < 100 %")
    if not interval_calibrated:
        warnings.append("aggregated intervals are weighted means of per-day intervals; they are not calibrated")

    return AtlasQueryResponse(
        atlas_id=atlas_id, model_id=model_id, target_mode=bundle_target_mode(bundle),
        values_trusted=values_trusted, accepted_uses=list(accepted_uses),
        minimum_in_domain_share=request.minimum_in_domain_share, materials=results,
        prediction_rows=rows, elapsed_ms=round((perf_counter() - started) * 1000.0, 2), warnings=warnings,
        temporal_status=temporal_status, training_years=list(training_years),
        interval_calibrated=interval_calibrated,
        grid=request.grid,
    )


ATLAS_CSV_HEADER = [
    "material", "city_id", "city_name", "country", "latitude", "longitude", "source", "in_domain_share",
    "eligible_weighted_days", "annual_mean_skin_cooling_c", "skin_cooling_lower", "skin_cooling_upper",
    "adaptation_rate_percent", "adaptation_rate_lower_percent", "adaptation_rate_upper_percent",
    "skin_excess_degree_hours_avoided", "degree_hours_extrapolated", "rank",
    "annual_mean_set_cooling_c", "set_cooling_lower", "set_cooling_upper",
]


def atlas_query_csv(response: AtlasQueryResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(ATLAS_CSV_HEADER)
    for material in response.materials:
        for c in material.cities:
            cooling, dose = c.annual_mean_skin_cooling_c, c.skin_excess_degree_hours_avoided
            set_cool = c.annual_mean_set_cooling_c
            writer.writerow([
                material.label, c.city_id, c.city_name, c.country, c.latitude, c.longitude, c.source,
                c.in_domain_share, c.eligible_weighted_days,
                None if cooling is None else cooling.value, None if cooling is None else cooling.lower,
                None if cooling is None else cooling.upper, c.adaptation_rate_percent,
                c.adaptation_rate_lower_percent, c.adaptation_rate_upper_percent,
                None if dose is None else dose.value, c.degree_hours_extrapolated, c.rank,
                None if set_cool is None else set_cool.value,
                None if set_cool is None else set_cool.lower,
                None if set_cool is None else set_cool.upper,
            ])
    return output.getvalue()


def atlas_query_json(response: AtlasQueryResponse) -> str:
    return response.model_dump_json(indent=2)


# --------------------------------------------------------------------------
# Physics verification
# --------------------------------------------------------------------------

def verification_batch_request(
    request: AtlasCreate, spec: SurrogateDatasetCreate, material: MaterialInput, *, label: str,
    city_ids: Sequence[str],
) -> GlobalBatchCreate:
    """A global batch whose context equals the atlas context (ADR 0018)."""
    return GlobalBatchCreate(
        name=f"Atlas verification: {label}"[:200], city_ids=list(city_ids), year=request.year,
        start_month=request.start_month, end_month=request.end_month,
        analysis_resolution="representative", sample_days_per_month=request.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes,
        minimum_skin_improvement_c=request.minimum_skin_improvement_c,
        minimum_air_temperature_c=request.minimum_air_temperature_c,
        minimum_solar_radiation_w_m2=request.minimum_solar_radiation_w_m2,
        exposure_match_mode=request.exposure_match_mode,
        skin_threshold_c=spec.skin_threshold_c, core_threshold_c=spec.core_threshold_c,
        person=spec.person, control_material=spec.control_material,
        rc_material=material.model_copy(update={"name": label[:100]}),
        environment_assumptions=spec.environment_assumptions,
        enable_heatwave_analysis=False,
    )


def _atlas_value(city: AtlasCityPrediction, metric: str) -> tuple[float, float, float] | None:
    if metric == METRIC_RATE:
        if city.adaptation_rate_percent is None:
            return None
        return city.adaptation_rate_percent, city.adaptation_rate_lower_percent, city.adaptation_rate_upper_percent
    if metric == METRIC_COOLING:
        value = city.annual_mean_skin_cooling_c
    elif metric == METRIC_SET_COOLING:
        value = city.annual_mean_set_cooling_c
    else:
        value = city.skin_excess_degree_hours_avoided
    return None if value is None else (value.value, value.lower, value.upper)


def _physics_value(result: Any, metric: str) -> float | None:
    if metric == METRIC_COOLING:
        value = result.annual_average_skin_improvement_c
    elif metric == METRIC_SET_COOLING:
        value = analytics_metric_of(result, "annual_average_set_improvement_c")
    elif metric == METRIC_RATE:
        value = result.climate_adaptation_rate_percent
    else:
        value = heat_stress_of(result).get("skin_excess_degree_hours_avoided")
    return None if value is None else float(value)


def _spearman(a: Sequence[float], b: Sequence[float]) -> float | None:
    if len(a) < MIN_SPEARMAN_CITIES or np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    value = float(spearmanr(a, b).statistic)
    return None if math.isnan(value) else round(value, 4)


def compare_with_batch(
    material: AtlasMaterialResult, city_results: Sequence[Any], *, atlas_id: str, batch_id: str,
    batch_status: str, minimum_share: float, cooling_threshold: float,
) -> AtlasVerificationComparison:
    physics = {r.city_id: r for r in city_results}
    has_set_cooling = any(c.annual_mean_set_cooling_c is not None for c in material.cities)
    active_metrics: tuple[str, ...] = (
        (METRIC_COOLING, METRIC_SET_COOLING, METRIC_RATE, METRIC_DOSE)
        if has_set_cooling
        else VERIFY_METRICS
    )
    rows: list[AtlasComparisonRow] = []
    pairs: dict[str, list[tuple[float, float, bool]]] = {m: [] for m in active_metrics}

    for city in material.cities:
        result = physics.get(city.city_id)
        for metric in active_metrics:
            atlas = _atlas_value(city, metric)
            observed = None if result is None or result.status != "completed" else _physics_value(result, metric)
            reason = None
            if result is None:
                reason = "city not in the verification batch"
            elif result.status != "completed":
                reason = f"physics city is {result.status}"
            elif city.in_domain_share < minimum_share - SHARE_TOLERANCE:
                reason = "atlas in-domain share below the minimum"
            elif atlas is None:
                reason = "no atlas value (no eligible in-domain day, or target not modelled)"
            elif observed is None:
                reason = "no physics value"
            if reason is not None:
                rows.append(AtlasComparisonRow(
                    city_id=city.city_id, city_name=city.city_name, metric=metric,
                    atlas=None if atlas is None else atlas[0], atlas_lower=None if atlas is None else atlas[1],
                    atlas_upper=None if atlas is None else atlas[2], physics=observed, error=None,
                    inside_interval=None, compared=False, reason=reason))
                continue
            value, lower, upper = atlas
            inside = lower - BOUND_TOLERANCE <= observed <= upper + BOUND_TOLERANCE
            rows.append(AtlasComparisonRow(
                city_id=city.city_id, city_name=city.city_name, metric=metric, atlas=value, atlas_lower=lower,
                atlas_upper=upper, physics=observed, error=round(value - observed, 6), inside_interval=inside,
                compared=True))
            pairs[metric].append((value, observed, inside))

    limits = {
        METRIC_COOLING: VERIFY_MAE_FACTOR * cooling_threshold,
        METRIC_SET_COOLING: None,
        METRIC_RATE: VERIFY_RATE_MAE_PP,
        METRIC_DOSE: None,
    }
    metrics: list[AtlasMetricSummary] = []
    for metric in active_metrics:
        data = pairs[metric]
        limit = limits[metric]
        if not data:
            metrics.append(AtlasMetricSummary(metric=metric, count=0, mae=None, bias=None, max_abs_error=None,
                                              interval_coverage=None, spearman=None, limit=limit, passed=None))
            continue
        errors = np.asarray([a - p for a, p, _ in data])
        observed = np.asarray([p for _, p, _ in data])
        spread = round(float(observed.std()), 6) if len(observed) > 1 else 0.0
        spearman = _spearman([a for a, _, _ in data], [p for _, p, _ in data])
        mae = float(np.mean(np.abs(errors)))
        passed = None
        rank_gated = None
        if limit is not None:
            passed = mae <= limit
            if metric == METRIC_COOLING:
                rank_gated = len(data) >= MIN_SPEARMAN_CITIES and spread >= RANK_SPREAD_FACTOR * limit
                if rank_gated:
                    passed = passed and spearman is not None and spearman >= VERIFY_MIN_SPEARMAN
        metrics.append(AtlasMetricSummary(
            metric=metric, count=len(data), mae=round(mae, 6), bias=round(float(errors.mean()), 6),
            max_abs_error=round(float(np.max(np.abs(errors))), 6),
            interval_coverage=round(float(np.mean([i for _, _, i in data])), 4),
            spearman=spearman, limit=limit, passed=passed,
            physics_spread=spread, rank_gated=rank_gated))

    gated = [m for m in metrics if m.limit is not None]
    finished = batch_status in ("completed", "partial_completed")
    overall = (
        None if not finished or any(m.count == 0 for m in gated)
        else all(bool(m.passed) for m in gated)
    )
    warnings: list[str] = []
    if batch_status not in ("completed", "partial_completed"):
        warnings.append(f"verification batch is {batch_status}; comparison is provisional")
    cooling = next(m for m in metrics if m.metric == METRIC_COOLING)
    if cooling.count < MIN_SPEARMAN_CITIES:
        warnings.append(f"city rank agreement needs at least {MIN_SPEARMAN_CITIES} compared cities")
    elif cooling.rank_gated is False:
        warnings.append(
            f"city rank agreement of {METRIC_COOLING} is reported, not gated: physics spread across cities "
            f"{cooling.physics_spread:.3f} °C < {RANK_SPREAD_FACTOR:g} x MAE limit {cooling.limit:.3f} (ADR 0019)"
        )
    if not material.cities:
        warnings.append(material.message or "material has no atlas prediction")
    return AtlasVerificationComparison(
        atlas_id=atlas_id, batch_id=batch_id, batch_status=batch_status, label=material.label,
        parameters=material.parameters, rows=rows, metrics=metrics, passed=overall, warnings=warnings)


def cooling_threshold_of(bundle: dict) -> float:
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    return float(thresholds[COOLING])


# --------------------------------------------------------------------------
# ORM -> response
# --------------------------------------------------------------------------

def atlas_to_response(atlas) -> AtlasResponse:
    return AtlasResponse(
        id=atlas.id, name=atlas.name, model_id=atlas.model_id, status=atlas.status, stage=atlas.stage,
        progress=atlas.progress, model_version=atlas.model_version, error_message=atlas.error_message,
        created_at=atlas.created_at, updated_at=atlas.updated_at, started_at=atlas.started_at,
        completed_at=atlas.completed_at, cancel_requested_at=atlas.cancel_requested_at,
    )


def atlas_to_detail(atlas) -> AtlasDetail:
    return AtlasDetail(
        **atlas_to_response(atlas).model_dump(),
        request=AtlasCreate.model_validate(atlas.request_json),
        summary=None if atlas.summary_json is None else AtlasContextSummary.model_validate(atlas.summary_json),
        verifications=[AtlasVerificationRecord.model_validate(v) for v in (atlas.verifications_json or [])],
    )