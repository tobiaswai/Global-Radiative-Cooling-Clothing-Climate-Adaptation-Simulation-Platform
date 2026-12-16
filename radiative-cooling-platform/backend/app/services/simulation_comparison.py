"""Side-by-side comparison of transient weather-driven simulation jobs (Stage 23–24, ADR 0023/0024)."""

from __future__ import annotations

import csv
import io
import json
import math
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np

from app.schemas.simulation import WeatherSimulationRequest, WeatherSimulationResponse
from app.schemas.simulation_comparison import (
    DEFAULT_CORE_THRESHOLD_C,
    DEFAULT_SKIN_THRESHOLD_C,
    MAX_COMPARED_SIMULATIONS,
    MIN_COMPARED_SIMULATIONS,
    SIMULATION_COMPARISON_METRICS,
    SimulationComparisonMember,
    SimulationComparisonResponse,
    SimulationMetricComparisonRow,
    SimulationRequestDifference,
    SimulationSeriesPointComparison,
)
from app.services.heat_stress import excess_degree_hours
from app.services.optimization.metrics import excess_integral
from app.services.reproducibility import flatten_snapshot
from app.services.stored_requests import load_stored_request


class SimulationComparisonError(ValueError):
    """Invalid selection of simulation jobs for comparison."""


@dataclass(frozen=True)
class LoadedSimulationRun:
    job: Any
    request: WeatherSimulationRequest
    result: WeatherSimulationResponse


def _finite(value: Any) -> float | None:
    if value is None:
        return None
    val = float(value)
    return val if math.isfinite(val) else None


def _member(run: LoadedSimulationRun) -> SimulationComparisonMember:
    req = run.request
    assumptions = req.environment_assumptions
    return SimulationComparisonMember(
        id=run.job.id,
        city_id=req.city_id,
        city_name=run.result.city,
        start_time_local=req.start_time_local,
        duration_minutes=req.duration_minutes,
        output_interval_minutes=req.output_interval_minutes,
        weather_source=assumptions.weather_source,
        environment_label=(
            f"{assumptions.mean_radiant_temperature_method} / "
            f"{assumptions.sky_temperature_method}"
        ),
        model_version=run.result.model_version,
        control_material_name=req.control_material.name,
        rc_material_name=req.rc_material.name,
        rc_solar_reflectance=req.rc_material.solar_reflectance,
        rc_infrared_emissivity=req.rc_material.infrared_emissivity,
        rc_infrared_emissivity_window=req.rc_material.infrared_emissivity_window,
        rc_infrared_emissivity_ground_facing=req.rc_material.infrared_emissivity_ground_facing,
        rc_clothing_insulation_clo=req.rc_material.clothing_insulation_clo,
        met=req.person.met,
        walking_speed_m_s=req.person.walking_speed_m_s,
        created_at=run.job.created_at,
    )


def _compute_run_metrics(
    run: LoadedSimulationRun,
    *,
    skin_threshold_c: float,
    core_threshold_c: float,
) -> dict[str, float | None]:
    control = run.result.control
    rc = run.result.radiative_cooling
    summary = run.result.summary

    control_skin_dh = excess_degree_hours(control, "skin_temperature_c", skin_threshold_c)
    rc_skin_dh = excess_degree_hours(rc, "skin_temperature_c", skin_threshold_c)
    control_core_dh = excess_degree_hours(control, "core_temperature_c", core_threshold_c)
    rc_core_dh = excess_degree_hours(rc, "core_temperature_c", core_threshold_c)

    rc_final_set = rc.time_series[-1].set_temperature_c if rc.time_series else None
    ctrl_final_set = control.time_series[-1].set_temperature_c if control.time_series else None
    set_improvement = (
        None
        if rc_final_set is None or ctrl_final_set is None
        else ctrl_final_set - rc_final_set
    )

    return {
        "average_skin_temperature_improvement_c": float(summary.average_skin_temperature_improvement_c),
        "final_skin_temperature_improvement_c": float(summary.final_skin_temperature_improvement_c),
        "final_core_temperature_improvement_c": float(summary.final_core_temperature_improvement_c),
        "rc_peak_skin_temperature_c": float(rc.peak_skin_temperature_c),
        "rc_peak_core_temperature_c": float(rc.peak_core_temperature_c),
        "rc_skin_excess_degree_hours": rc_skin_dh,
        "skin_excess_degree_hours_avoided": control_skin_dh - rc_skin_dh,
        "rc_core_excess_degree_hours": rc_core_dh,
        "core_excess_degree_hours_avoided": control_core_dh - rc_core_dh,
        "rc_final_set_temperature_c": rc_final_set,
        "final_set_temperature_improvement_c": set_improvement,
    }


def _request_differences(runs: Sequence[LoadedSimulationRun]) -> list[SimulationRequestDifference]:
    flats = [
        flatten_snapshot(run.request.model_dump(mode="json"))
        for run in runs
    ]
    keys = sorted(set().union(*flats))
    return [
        SimulationRequestDifference(field=key, values=[flat.get(key) for flat in flats])
        for key in keys
        if len({repr(flat.get(key)) for flat in flats}) > 1
    ]


def _interp_series(
    minutes: np.ndarray,
    values: list[float | None],
    target_grid: np.ndarray,
) -> list[float | None]:
    if len(minutes) == 0 or any(v is None for v in values):
        return [None] * len(target_grid)
    numeric = np.asarray(values, dtype=float)
    min_t = float(minutes[0])
    max_t = float(minutes[-1])
    interpolated = np.interp(target_grid, minutes, numeric)
    out: list[float | None] = []
    for t, val in zip(target_grid, interpolated, strict=True):
        if t < min_t - 1e-9 or t > max_t + 1e-9:
            out.append(None)
        else:
            out.append(round(float(val), 5))
    return out


def _running_excess_series(
    minutes: np.ndarray,
    values: list[float],
    threshold_c: float,
) -> list[float]:
    running = 0.0
    out = [0.0]
    for idx in range(1, len(minutes)):
        seg_t = [float(minutes[idx - 1]), float(minutes[idx])]
        running += excess_integral(seg_t, [values[idx - 1], values[idx]], threshold_c) / 60.0
        out.append(running)
    return out


def _align_time_series(
    runs: Sequence[LoadedSimulationRun],
    *,
    skin_threshold_c: float,
) -> tuple[list[float], list[SimulationSeriesPointComparison]]:
    minute_sets = [
        np.asarray([round(float(p.minute), 6) for p in run.result.radiative_cooling.time_series], dtype=float)
        for run in runs
    ]
    union_grid = np.unique(np.concatenate(minute_sets)) if minute_sets else np.asarray([], dtype=float)
    aligned_minutes = [round(float(m), 6) for m in union_grid]

    channels = (
        "rc_skin_temperature_c",
        "rc_core_temperature_c",
        "control_skin_temperature_c",
        "skin_cooling_c",
        "core_cooling_c",
        "rc_clothing_surface_temperature_c",
        "rc_longwave_radiation_w_m2",
        "rc_evaporation_w_m2",
        "rc_absorbed_solar_w_m2",
        "rc_set_temperature_c",
        "rc_thermal_sensation",
        "rc_cumulative_skin_excess_degree_hours",
        "control_core_temperature_c",
        "rc_thermal_discomfort",
    )
    per_channel: dict[str, list[list[float | None]]] = {name: [] for name in channels}

    for run, minutes in zip(runs, minute_sets, strict=True):
        ctrl_pts = run.result.control.time_series
        rc_pts = run.result.radiative_cooling.time_series

        per_channel["rc_skin_temperature_c"].append(
            _interp_series(minutes, [p.skin_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["rc_core_temperature_c"].append(
            _interp_series(minutes, [p.core_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["control_skin_temperature_c"].append(
            _interp_series(minutes, [p.skin_temperature_c for p in ctrl_pts], union_grid)
        )
        per_channel["skin_cooling_c"].append(
            _interp_series(
                minutes,
                [c.skin_temperature_c - r.skin_temperature_c for c, r in zip(ctrl_pts, rc_pts, strict=True)],
                union_grid,
            )
        )
        per_channel["core_cooling_c"].append(
            _interp_series(
                minutes,
                [c.core_temperature_c - r.core_temperature_c for c, r in zip(ctrl_pts, rc_pts, strict=True)],
                union_grid,
            )
        )
        per_channel["rc_clothing_surface_temperature_c"].append(
            _interp_series(minutes, [p.clothing_surface_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["rc_longwave_radiation_w_m2"].append(
            _interp_series(minutes, [p.longwave_radiation_w_m2 for p in rc_pts], union_grid)
        )
        per_channel["rc_evaporation_w_m2"].append(
            _interp_series(minutes, [p.evaporation_w_m2 for p in rc_pts], union_grid)
        )
        per_channel["rc_absorbed_solar_w_m2"].append(
            _interp_series(minutes, [p.absorbed_solar_w_m2 for p in rc_pts], union_grid)
        )
        per_channel["rc_set_temperature_c"].append(
            _interp_series(minutes, [p.set_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["rc_thermal_sensation"].append(
            _interp_series(minutes, [p.thermal_sensation for p in rc_pts], union_grid)
        )
        running_skin_excess = (
            _running_excess_series(minutes, [p.skin_temperature_c for p in rc_pts], skin_threshold_c)
            if len(rc_pts) > 0
            else []
        )
        per_channel["rc_cumulative_skin_excess_degree_hours"].append(
            _interp_series(minutes, running_skin_excess, union_grid)
        )
        per_channel["control_core_temperature_c"].append(
            _interp_series(minutes, [p.core_temperature_c for p in ctrl_pts], union_grid)
        )
        per_channel["rc_thermal_discomfort"].append(
            _interp_series(minutes, [p.thermal_discomfort for p in rc_pts], union_grid)
        )

    points: list[SimulationSeriesPointComparison] = []
    for idx, minute in enumerate(aligned_minutes):
        points.append(
            SimulationSeriesPointComparison(
                minute=minute,
                rc_skin_temperature_c=[series[idx] for series in per_channel["rc_skin_temperature_c"]],
                rc_core_temperature_c=[series[idx] for series in per_channel["rc_core_temperature_c"]],
                control_skin_temperature_c=[series[idx] for series in per_channel["control_skin_temperature_c"]],
                skin_cooling_c=[series[idx] for series in per_channel["skin_cooling_c"]],
                core_cooling_c=[series[idx] for series in per_channel["core_cooling_c"]],
                rc_clothing_surface_temperature_c=[
                    series[idx] for series in per_channel["rc_clothing_surface_temperature_c"]
                ],
                rc_longwave_radiation_w_m2=[
                    series[idx] for series in per_channel["rc_longwave_radiation_w_m2"]
                ],
                rc_evaporation_w_m2=[series[idx] for series in per_channel["rc_evaporation_w_m2"]],
                rc_absorbed_solar_w_m2=[series[idx] for series in per_channel["rc_absorbed_solar_w_m2"]],
                rc_set_temperature_c=[series[idx] for series in per_channel["rc_set_temperature_c"]],
                rc_thermal_sensation=[series[idx] for series in per_channel["rc_thermal_sensation"]],
                rc_cumulative_skin_excess_degree_hours=[
                    series[idx] for series in per_channel["rc_cumulative_skin_excess_degree_hours"]
                ],
                control_core_temperature_c=[
                    series[idx] for series in per_channel["control_core_temperature_c"]
                ],
                rc_thermal_discomfort=[
                    series[idx] for series in per_channel["rc_thermal_discomfort"]
                ],
            )
        )
    return aligned_minutes, points


def compare_simulations(
    jobs_and_results: Sequence[tuple[Any, WeatherSimulationResponse]],
    *,
    baseline_id: str | None = None,
    skin_threshold_c: float = DEFAULT_SKIN_THRESHOLD_C,
    core_threshold_c: float = DEFAULT_CORE_THRESHOLD_C,
) -> SimulationComparisonResponse:
    ids = [job.id for job, _ in jobs_and_results]
    if not MIN_COMPARED_SIMULATIONS <= len(ids) <= MAX_COMPARED_SIMULATIONS:
        raise SimulationComparisonError(
            f"compare between {MIN_COMPARED_SIMULATIONS} and {MAX_COMPARED_SIMULATIONS} simulations"
        )
    if len(set(ids)) != len(ids):
        raise SimulationComparisonError("simulation job ids must be unique")

    baseline_id = baseline_id or ids[0]
    if baseline_id not in ids:
        raise SimulationComparisonError("baseline must be one of the compared simulation jobs")
    base_idx = ids.index(baseline_id)

    runs = [
        LoadedSimulationRun(
            job=job,
            request=load_stored_request(WeatherSimulationRequest, job.request_json),
            result=result,
        )
        for job, result in jobs_and_results
    ]

    per_run_metrics = [
        _compute_run_metrics(run, skin_threshold_c=skin_threshold_c, core_threshold_c=core_threshold_c)
        for run in runs
    ]

    metric_rows: list[SimulationMetricComparisonRow] = []
    for metric in SIMULATION_COMPARISON_METRICS:
        raw_vals = [_finite(m.get(metric)) for m in per_run_metrics]
        base_val = raw_vals[base_idx]
        metric_rows.append(
            SimulationMetricComparisonRow(
                metric=metric,
                values=[None if v is None else round(v, 5) for v in raw_vals],
                deltas=[
                    None if v is None or base_val is None else round(v - base_val, 5)
                    for v in raw_vals
                ],
            )
        )

    aligned_minutes, time_series = _align_time_series(runs, skin_threshold_c=skin_threshold_c)
    members = [_member(run) for run in runs]
    differences = _request_differences(runs)

    warnings: list[str] = []
    if len({m.model_version for m in members if m.model_version}) > 1:
        warnings.append(
            "simulations were computed with different model versions; differences mix physics and setup"
        )
    if len({m.weather_source for m in members}) > 1:
        warnings.append(
            "simulations use different weather data sources (ADR 0022); differences include reanalysis offsets"
        )
    if len({m.duration_minutes for m in members}) > 1:
        warnings.append(
            "simulations have different durations; shorter runs have blank values after their end minute"
        )
    if len({m.output_interval_minutes for m in members}) > 1:
        warnings.append(
            "simulations have different output intervals; coarser series are linearly interpolated onto the union minute grid"
        )
    control_snapshots = {
        json.dumps(run.request.control_material.model_dump(mode="json", exclude={"name"}), sort_keys=True)
        for run in runs
    }
    if len(control_snapshots) > 1:
        warnings.append(
            "simulations use different control clothing parameters; cooling improvements (control - RC) are relative to each job's own control"
        )

    return SimulationComparisonResponse(
        baseline_job_id=baseline_id,
        skin_threshold_c=skin_threshold_c,
        core_threshold_c=core_threshold_c,
        members=members,
        metrics=list(SIMULATION_COMPARISON_METRICS),
        metric_rows=metric_rows,
        aligned_minutes=aligned_minutes,
        time_series=time_series,
        request_differences=differences,
        warnings=warnings,
    )


def _member_tag(index: int, member: SimulationComparisonMember) -> str:
    letter = chr(65 + index)
    return f"{letter}_{member.city_id}_{member.id[:8]}"


def simulation_comparison_summary_csv(comparison: SimulationComparisonResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    tags = [_member_tag(i, m) for i, m in enumerate(comparison.members)]
    header = ["metric"]
    for tag in tags:
        header.extend([f"{tag}_value", f"{tag}_delta_vs_baseline"])
    writer.writerow(header)

    for row in comparison.metric_rows:
        line: list[Any] = [row.metric]
        for val, delta in zip(row.values, row.deltas, strict=True):
            line.extend(["" if val is None else val, "" if delta is None else delta])
        writer.writerow(line)
    return output.getvalue()


def simulation_comparison_timeseries_csv(comparison: SimulationComparisonResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    tags = [_member_tag(i, m) for i, m in enumerate(comparison.members)]
    series_fields = (
        "rc_skin_temperature_c",
        "rc_core_temperature_c",
        "control_skin_temperature_c",
        "skin_cooling_c",
        "core_cooling_c",
        "rc_clothing_surface_temperature_c",
        "rc_longwave_radiation_w_m2",
        "rc_evaporation_w_m2",
        "rc_absorbed_solar_w_m2",
        "rc_set_temperature_c",
        "rc_thermal_sensation",
        "rc_cumulative_skin_excess_degree_hours",
        "control_core_temperature_c",
        "rc_thermal_discomfort",
    )
    header = ["minute"]
    for tag in tags:
        for field in series_fields:
            header.append(f"{tag}_{field}")
    writer.writerow(header)

    for point in comparison.time_series:
        line: list[Any] = [point.minute]
        for idx in range(len(tags)):
            for field in series_fields:
                val = getattr(point, field)[idx]
                line.append("" if val is None else val)
        writer.writerow(line)
    return output.getvalue()


def simulation_comparison_json(comparison: SimulationComparisonResponse) -> str:
    return json.dumps(comparison.model_dump(mode="json"), ensure_ascii=False, indent=2)
