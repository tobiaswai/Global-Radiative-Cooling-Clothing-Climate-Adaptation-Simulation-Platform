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
from app.services.global_batch_export import analytics_metric_of, heat_stress_of, two_sided_comfort_of
from app.services.heat_stress import excess_degree_hours
from app.services.optimization.evaluator import SampleWindowSpec, prepare_samples
from app.services.optimization.metrics import set_discomfort_and_cold_dh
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
HEAT_LOAD_REDUCTION = "mean_heat_load_reduction_w_m2"
COMFORT_BENEFIT = "mean_comfort_benefit_degree_hours"
COLD_DOSE = "set_cold_degree_hours"
SWEAT_LOSS = "mean_sweat_loss_g"
PEAK_DEHYDRATION = "peak_dehydration_percent"
BOUND_TOLERANCE = 1e-9
SHARE_TOLERANCE = 1e-12

METRIC_COOLING = "annual_mean_skin_cooling_c"
METRIC_SET_COOLING = "annual_mean_set_cooling_c"
METRIC_RATE = "adaptation_rate_percent"
METRIC_DOSE = "skin_excess_degree_hours_avoided"
METRIC_HEAT_LOAD = "annual_mean_heat_load_reduction_w_m2"
METRIC_NET_COMFORT = "net_comfort_benefit_degree_hours"
METRIC_OVERCOOLING = "overcooling_degree_hours"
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


def _control_two_sided_fields(control: Any, spec: SurrogateDatasetCreate) -> dict[str, float | None]:
    minutes = [float(p.minute) for p in control.time_series]
    c_sets = [getattr(p, "set_temperature_c", None) for p in control.time_series]
    ctrl_ddh: float | None = None
    ctrl_cdh: float | None = None
    if c_sets and all(v is not None for v in c_sets):
        d_val, c_val = set_discomfort_and_cold_dh(
            minutes,
            [float(v) for v in c_sets if v is not None],
            spec.comfort_band_lower_set_c,
            spec.comfort_band_upper_set_c,
        )
        ctrl_ddh = round(d_val, 6)
        ctrl_cdh = round(c_val, 6)
    wb = getattr(control, "water_balance", None)
    ctrl_sweat = None if wb is None else round(float(wb.total_sweat_loss_g), 4)
    return {
        "control_set_discomfort_degree_hours": ctrl_ddh,
        "control_set_cold_degree_hours": ctrl_cdh,
        "control_sweat_loss_g": ctrl_sweat,
    }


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
                **_control_two_sided_fields(sample.control, spec),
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


@dataclass(frozen=True)
class _PreindexedCitySlice:
    city: Any
    total: float
    covered: float
    share: float
    scale: float
    ins_idx: np.ndarray
    row_weights: np.ndarray
    elig_idx: np.ndarray
    eligible_weights: np.ndarray
    elig_sum: float
    ctrl_dose: np.ndarray | None
    ctrl_cdh: np.ndarray | None


@dataclass(frozen=True)
class _PreindexedAtlasContext:
    inside: pd.DataFrame
    inside_len: int
    city_slices: tuple[_PreindexedCitySlice, ...]


def _preindex_atlas_context(context: pd.DataFrame) -> _PreindexedAtlasContext:
    in_domain_mask = context["in_domain"].to_numpy(dtype=bool)
    inside = context.loc[in_domain_mask].reset_index(drop=True)
    ctx_city_col = context["city_id"].astype(str)
    ins_city_col = inside["city_id"].astype(str)
    city_order = list(dict.fromkeys(ctx_city_col))
    ctx_groups = context.groupby(ctx_city_col, sort=False).indices
    ins_groups = inside.groupby(ins_city_col, sort=False).indices

    ctx_weights = context["weight_days"].to_numpy(dtype=float)
    ins_weights = inside["weight_days"].to_numpy(dtype=float)
    ins_eligible = inside["exposure_eligible"].to_numpy(dtype=bool)
    has_ctrl_dose = "control_skin_excess_degree_hours" in inside.columns
    ins_ctrl_dose = (
        inside["control_skin_excess_degree_hours"].to_numpy(dtype=float)
        if has_ctrl_dose
        else None
    )
    has_ctrl_cdh = "control_set_cold_degree_hours" in inside.columns
    ins_ctrl_cdh_series = inside["control_set_cold_degree_hours"] if has_ctrl_cdh else None

    empty_idx = np.empty(0, dtype=int)
    slices: list[_PreindexedCitySlice] = []
    for city_id in city_order:
        city = get_city(city_id)
        c_idx = np.asarray(ctx_groups.get(city_id, empty_idx), dtype=int)
        i_idx = np.asarray(ins_groups.get(city_id, empty_idx), dtype=int)
        total = float(ctx_weights[c_idx].sum()) if len(c_idx) else 0.0
        row_w = ins_weights[i_idx]
        covered = float(row_w.sum()) if len(i_idx) else 0.0
        share = covered / total if total > 0 else 0.0
        scale = (total / covered) if covered > 0 else 1.0
        elig_local = ins_eligible[i_idx]
        e_idx = i_idx[elig_local]
        elig_w = row_w[elig_local]
        elig_sum = float(elig_w.sum()) if len(e_idx) else 0.0
        c_dose = ins_ctrl_dose[i_idx] if (ins_ctrl_dose is not None and len(i_idx)) else None
        c_cdh: np.ndarray | None = None
        if (
            ins_ctrl_cdh_series is not None
            and len(i_idx)
            and bool(ins_ctrl_cdh_series.iloc[i_idx].notna().all())
        ):
            c_cdh = ins_ctrl_cdh_series.iloc[i_idx].to_numpy(dtype=float)
        slices.append(
            _PreindexedCitySlice(
                city=city,
                total=total,
                covered=covered,
                share=share,
                scale=scale,
                ins_idx=i_idx,
                row_weights=row_w,
                elig_idx=e_idx,
                eligible_weights=elig_w,
                elig_sum=elig_sum,
                ctrl_dose=c_dose,
                ctrl_cdh=c_cdh,
            )
        )
    return _PreindexedAtlasContext(
        inside=inside,
        inside_len=len(inside),
        city_slices=tuple(slices),
    )


def _triple_indexed(
    weights: np.ndarray,
    weight_sum: float,
    idx: np.ndarray,
    pred_arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    target: str,
    margin: float | None = None,
) -> TargetPrediction | None:
    if target not in pred_arrays or weight_sum <= 0:
        return None
    p_arr, lo_arr, hi_arr = pred_arrays[target]
    point = float(np.dot(weights, p_arr[idx]) / weight_sum)
    lower = float(np.dot(weights, lo_arr[idx]) / weight_sum)
    upper = float(np.dot(weights, hi_arr[idx]) / weight_sum)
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
    _preindexed: _PreindexedAtlasContext | None = None,
) -> list[AtlasCityPrediction]:
    """Global-batch aggregation per city. ``predictions`` are aligned with the in-domain rows of ``context``."""
    margins = aggregate_margins or {}
    pre = _preindex_atlas_context(context) if _preindexed is None else _preindexed
    pred_arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    for target, (point, lower, upper) in predictions.items():
        if len(point) != pre.inside_len:
            raise ValueError("predictions are not aligned with the in-domain rows of the atlas")
        pred_arrays[target] = (
            np.asarray(point, dtype=float),
            np.asarray(lower, dtype=float),
            np.asarray(upper, dtype=float),
        )

    threshold = request.minimum_skin_improvement_c
    m_cooling = float(margins[COOLING]) if COOLING in margins else None
    m_core = float(margins[CORE]) if CORE in margins else None
    m_set = float(margins[SET_COOLING]) if SET_COOLING in margins else None
    m_heat = float(margins[HEAT_LOAD_REDUCTION]) if HEAT_LOAD_REDUCTION in margins else None
    m_sweat = float(margins[SWEAT_LOSS]) if SWEAT_LOSS in margins else None

    out: list[AtlasCityPrediction] = []
    for cs in pre.city_slices:
        city = cs.city
        total = cs.total
        covered = cs.covered
        share = cs.share
        scale = cs.scale
        ins_idx = cs.ins_idx
        row_weights = cs.row_weights
        elig_idx = cs.elig_idx
        eligible_weights = cs.eligible_weights
        elig_sum = cs.elig_sum

        cooling = _triple_indexed(eligible_weights, elig_sum, elig_idx, pred_arrays, COOLING, m_cooling)
        core = _triple_indexed(eligible_weights, elig_sum, elig_idx, pred_arrays, CORE, m_core)
        set_cooling = _triple_indexed(eligible_weights, elig_sum, elig_idx, pred_arrays, SET_COOLING, m_set)

        rates: list[float | None] = [None, None, None]
        if cooling is not None:
            c_triples = pred_arrays[COOLING]
            rates = [
                round(100.0 * float(eligible_weights[arr[elig_idx] >= threshold].sum()) / elig_sum, 4)
                for arr in c_triples
            ]

        dose, extrapolated = None, False
        if DOSE in pred_arrays and covered > 0 and cs.ctrl_dose is not None:
            control = cs.ctrl_dose
            extrapolated = share < 1.0 - SHARE_TOLERANCE
            p_d, lo_d, hi_d = pred_arrays[DOSE]
            val_dose = float(np.dot(row_weights, control - p_d[ins_idx])) * scale
            lo_dose = float(np.dot(row_weights, control - hi_d[ins_idx])) * scale
            hi_dose = float(np.dot(row_weights, control - lo_d[ins_idx])) * scale
            if DOSE in margins:
                scaled_m = total * float(margins[DOSE])
                lo_dose = min(lo_dose - scaled_m, val_dose)
                hi_dose = max(hi_dose + scaled_m, val_dose)
            dose = TargetPrediction(
                value=round(val_dose, 4),
                lower=round(lo_dose, 4),
                upper=round(hi_dose, 4),
            )

        if elig_sum > 0:
            heat_load = _triple_indexed(
                eligible_weights, elig_sum, elig_idx, pred_arrays, HEAT_LOAD_REDUCTION, m_heat
            )
        else:
            heat_load = _triple_indexed(
                row_weights, covered, ins_idx, pred_arrays, HEAT_LOAD_REDUCTION, m_heat
            )

        net_comfort = None
        if COMFORT_BENEFIT in pred_arrays and covered > 0:
            extrapolated = extrapolated or (share < 1.0 - SHARE_TOLERANCE)
            p_cb, lo_cb, hi_cb = pred_arrays[COMFORT_BENEFIT]
            val_cb = float(np.dot(row_weights, p_cb[ins_idx])) * scale
            lo_cb = min(float(np.dot(row_weights, lo_cb[ins_idx])) * scale, val_cb)
            hi_cb = max(float(np.dot(row_weights, hi_cb[ins_idx])) * scale, val_cb)
            if COMFORT_BENEFIT in margins:
                scaled_m = total * float(margins[COMFORT_BENEFIT])
                lo_cb = min(lo_cb - scaled_m, val_cb)
                hi_cb = max(hi_cb + scaled_m, val_cb)
            net_comfort = TargetPrediction(
                value=round(val_cb, 4),
                lower=round(lo_cb, 4),
                upper=round(hi_cb, 4),
            )

        overcooling = None
        if COLD_DOSE in pred_arrays and covered > 0 and cs.ctrl_cdh is not None:
            extrapolated = extrapolated or (share < 1.0 - SHARE_TOLERANCE)
            ctrl_cdh = cs.ctrl_cdh
            p_cd, lo_cd, hi_cd = pred_arrays[COLD_DOSE]
            val_oc = float(np.dot(row_weights, np.maximum(0.0, p_cd[ins_idx] - ctrl_cdh))) * scale
            lo_oc = min(
                float(np.dot(row_weights, np.maximum(0.0, lo_cd[ins_idx] - ctrl_cdh))) * scale,
                val_oc,
            )
            hi_oc = max(
                float(np.dot(row_weights, np.maximum(0.0, hi_cd[ins_idx] - ctrl_cdh))) * scale,
                val_oc,
            )
            if COLD_DOSE in margins:
                scaled_m = total * float(margins[COLD_DOSE])
                lo_oc = min(lo_oc - scaled_m, val_oc)
                hi_oc = max(hi_oc + scaled_m, val_oc)
            overcooling = TargetPrediction(
                value=round(val_oc, 4),
                lower=round(lo_oc, 4),
                upper=round(hi_oc, 4),
            )

        rc_sweat = _triple_indexed(row_weights, covered, ins_idx, pred_arrays, SWEAT_LOSS, m_sweat)

        peak_dehydration = None
        if PEAK_DEHYDRATION in pred_arrays and len(ins_idx) > 0:
            p_dh, lo_dh, hi_dh = pred_arrays[PEAK_DEHYDRATION]
            val_dh = float(np.max(p_dh[ins_idx]))
            lo_dh = min(float(np.max(lo_dh[ins_idx])), val_dh)
            hi_dh = max(float(np.max(hi_dh[ins_idx])), val_dh)
            if PEAK_DEHYDRATION in margins:
                m_dh = float(margins[PEAK_DEHYDRATION])
                lo_dh = min(lo_dh - m_dh, val_dh)
                hi_dh = max(hi_dh + m_dh, val_dh)
            peak_dehydration = TargetPrediction(
                value=round(val_dh, 6),
                lower=round(lo_dh, 6),
                upper=round(hi_dh, 6),
            )

        trusted = values_trusted and share >= request.minimum_in_domain_share - SHARE_TOLERANCE
        out.append(AtlasCityPrediction(
            city_id=city.id, city_name=city.name, country=city.country, latitude=city.latitude,
            longitude=city.longitude, source="surrogate" if trusted else "physics_required",
            in_domain_share=round(share, 4), weighted_days=int(total),
            eligible_weighted_days=int(elig_sum),
            annual_mean_skin_cooling_c=cooling, annual_mean_core_cooling_c=core,
            annual_mean_set_cooling_c=set_cooling,
            adaptation_rate_percent=rates[0], adaptation_rate_lower_percent=rates[1],
            adaptation_rate_upper_percent=rates[2],
            skin_excess_degree_hours_avoided=dose, degree_hours_extrapolated=extrapolated,
            annual_mean_heat_load_reduction_w_m2=heat_load,
            net_comfort_benefit_degree_hours=net_comfort,
            overcooling_degree_hours=overcooling,
            rc_mean_sweat_loss_g=rc_sweat,
            peak_dehydration_percent=peak_dehydration,
        ))
    return out


def material_summary(cities: Sequence[AtlasCityPrediction]) -> AtlasMaterialSummary:
    trusted = {c.city_id: c.annual_mean_skin_cooling_c.value for c in cities
               if c.source == "surrogate" and c.annual_mean_skin_cooling_c is not None}
    trusted_set = [c.annual_mean_set_cooling_c.value for c in cities
                   if c.source == "surrogate" and c.annual_mean_set_cooling_c is not None]
    trusted_heat = [c.annual_mean_heat_load_reduction_w_m2.value for c in cities
                    if c.source == "surrogate" and c.annual_mean_heat_load_reduction_w_m2 is not None]
    return AtlasMaterialSummary(
        surrogate_city_count=sum(c.source == "surrogate" for c in cities),
        physics_required_city_count=sum(c.source == "physics_required" for c in cities),
        mean_annual_skin_cooling_c=round(float(np.mean(list(trusted.values()))), 6) if trusted else None,
        mean_annual_set_cooling_c=round(float(np.mean(trusted_set)), 6) if trusted_set else None,
        mean_annual_heat_load_reduction_w_m2=round(float(np.mean(trusted_heat)), 4) if trusted_heat else None,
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
    pre = _preindex_atlas_context(context)
    inside = pre.inside
    inside_len = pre.inside_len
    resolved_entries: list[tuple[AtlasMaterial, ResolvedMaterial, dict[str, float], bool]] = []
    valid_batch_indices: list[int] = []
    for pos, item in enumerate(items):
        resolved = resolve_atlas_material(spec, item)
        rounded = {k: round(v, 6) for k, v in resolved.parameters.items()}
        is_valid = resolved.material is not None and not resolved.out_of_range
        mat_sparse = (
            is_valid
            and mat_domain is not None
            and mat_domain.distance_of(resolved.parameters) > mat_domain.threshold
        )
        resolved_entries.append((item, resolved, rounded, mat_sparse))
        if is_valid:
            valid_batch_indices.append(pos)

    batched_predictions: dict[int, dict[str, Triple]] = {}
    rows = 0
    if inside_len > 0 and valid_batch_indices:
        if len(valid_batch_indices) == 1:
            only_pos = valid_batch_indices[0]
            _, only_res, _, _ = resolved_entries[only_pos]
            q_vals = material_quantities(only_res.material)
            table = inside.assign(**only_res.parameters, **q_vals, material_index=0)
            batched_predictions[only_pos] = predict_table(
                bundle,
                with_features(bundle, spec, table),
            )
            rows = inside_len
        else:
            tables = []
            for batch_k, entry_pos in enumerate(valid_batch_indices):
                _, res, _, _ = resolved_entries[entry_pos]
                q_vals = material_quantities(res.material)
                tables.append(inside.assign(**res.parameters, **q_vals, material_index=batch_k))
            combined_table = pd.concat(tables, ignore_index=True)
            combined_preds = predict_table(
                bundle,
                with_features(bundle, spec, combined_table),
            )
            rows = len(combined_table)
            for batch_k, entry_pos in enumerate(valid_batch_indices):
                sl = slice(batch_k * inside_len, (batch_k + 1) * inside_len)
                batched_predictions[entry_pos] = {
                    t: (p[sl], lo[sl], hi[sl])
                    for t, (p, lo, hi) in combined_preds.items()
                }

    results: list[AtlasMaterialResult] = []
    for pos, (item, resolved, rounded, mat_sparse) in enumerate(resolved_entries):
        if resolved.material is None or resolved.out_of_range:
            results.append(AtlasMaterialResult(
                label=item.label, parameters=rounded, valid=resolved.material is not None,
                message=resolved.message, out_of_range_variables=resolved.out_of_range))
            continue
        predictions = batched_predictions.get(pos, {})
        cities = summarize_cities(
            context,
            predictions,
            request=request,
            values_trusted=values_trusted and not mat_sparse,
            aggregate_margins=aggregate_margins,
            _preindexed=pre,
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
    "annual_mean_heat_load_reduction_w_m2", "heat_load_reduction_lower", "heat_load_reduction_upper",
    "net_comfort_benefit_degree_hours", "net_comfort_benefit_lower", "net_comfort_benefit_upper",
    "overcooling_degree_hours", "overcooling_lower", "overcooling_upper",
    "rc_mean_sweat_loss_g", "peak_dehydration_percent",
]


def atlas_query_csv(response: AtlasQueryResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(ATLAS_CSV_HEADER)
    for material in response.materials:
        for c in material.cities:
            cooling, dose = c.annual_mean_skin_cooling_c, c.skin_excess_degree_hours_avoided
            set_cool = c.annual_mean_set_cooling_c
            heat_load = c.annual_mean_heat_load_reduction_w_m2
            net_comfort = c.net_comfort_benefit_degree_hours
            overcool = c.overcooling_degree_hours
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
                None if heat_load is None else heat_load.value,
                None if heat_load is None else heat_load.lower,
                None if heat_load is None else heat_load.upper,
                None if net_comfort is None else net_comfort.value,
                None if net_comfort is None else net_comfort.lower,
                None if net_comfort is None else net_comfort.upper,
                None if overcool is None else overcool.value,
                None if overcool is None else overcool.lower,
                None if overcool is None else overcool.upper,
                None if c.rc_mean_sweat_loss_g is None else c.rc_mean_sweat_loss_g.value,
                None if c.peak_dehydration_percent is None else c.peak_dehydration_percent.value,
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
        comfort_band_lower_set_c=spec.comfort_band_lower_set_c,
        comfort_band_upper_set_c=spec.comfort_band_upper_set_c,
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
    elif metric == METRIC_HEAT_LOAD:
        value = city.annual_mean_heat_load_reduction_w_m2
    elif metric == METRIC_NET_COMFORT:
        value = city.net_comfort_benefit_degree_hours
    elif metric == METRIC_OVERCOOLING:
        value = city.overcooling_degree_hours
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
    elif metric in (METRIC_HEAT_LOAD, METRIC_NET_COMFORT, METRIC_OVERCOOLING):
        value = two_sided_comfort_of(result).get(metric)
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
    heat_load_threshold: float = DEFAULT_MAE_THRESHOLDS[HEAT_LOAD_REDUCTION],
) -> AtlasVerificationComparison:
    physics = {r.city_id: r for r in city_results}
    active_list: list[str] = [METRIC_COOLING]
    if any(c.annual_mean_set_cooling_c is not None for c in material.cities):
        active_list.append(METRIC_SET_COOLING)
    active_list.extend([METRIC_RATE, METRIC_DOSE])
    if any(c.annual_mean_heat_load_reduction_w_m2 is not None for c in material.cities):
        active_list.append(METRIC_HEAT_LOAD)
    if any(c.net_comfort_benefit_degree_hours is not None for c in material.cities):
        active_list.append(METRIC_NET_COMFORT)
    if any(c.overcooling_degree_hours is not None for c in material.cities):
        active_list.append(METRIC_OVERCOOLING)
    active_metrics: tuple[str, ...] = tuple(active_list)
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
        METRIC_HEAT_LOAD: VERIFY_MAE_FACTOR * heat_load_threshold,
        METRIC_NET_COMFORT: None,
        METRIC_OVERCOOLING: None,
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


def heat_load_threshold_of(bundle: dict) -> float:
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    return float(thresholds[HEAT_LOAD_REDUCTION])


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