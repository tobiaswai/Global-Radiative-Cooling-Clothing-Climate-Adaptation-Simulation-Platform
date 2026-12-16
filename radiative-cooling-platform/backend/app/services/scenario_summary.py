"""Shared control-vs-RC summary (Stage 6, PR-1a).

Every entry point that compares a control garment with a radiative-cooling
garment -- fixed environment (/simulations/run), single weather run
(/simulations/run-weather, Celery job) and annual sampling
(climate_adaptation) -- must build its summary here. "Average improvement"
therefore has exactly one meaning: the time-weighted (trapezoidal) mean of
the paired temperature difference over the exposure window.

The two series are paired point by point and must share the same time axis;
equal length alone is not sufficient.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
)
from app.schemas.simulation import ScenarioResult, SimulationSummary
from app.services.exposure_statistics import time_weighted_mean


AVERAGING_METHOD = "time_weighted_trapezoid"
PAIRING_TOLERANCE_MINUTES = 1e-6


class ScenarioPairingError(ValueError):
    """Control and RC time series do not share the same time axis."""


@dataclass(frozen=True)
class PairedImprovement:
    """control - rc at every shared output time (positive = RC is cooler)."""

    minutes: list[float]
    skin_c: list[float]
    core_c: list[float]
    set_c: list[float] | None = None

    @property
    def average_skin_c(self) -> float:
        return time_weighted_mean(self.minutes, self.skin_c)

    @property
    def average_core_c(self) -> float:
        return time_weighted_mean(self.minutes, self.core_c)

    @property
    def average_set_c(self) -> float | None:
        if not self.set_c:
            return None
        return time_weighted_mean(self.minutes, self.set_c)

    @property
    def final_skin_c(self) -> float:
        return self.skin_c[-1]

    @property
    def final_core_c(self) -> float:
        return self.core_c[-1]

    @property
    def final_set_c(self) -> float | None:
        if not self.set_c:
            return None
        return self.set_c[-1]

    @property
    def maximum_skin_c(self) -> float:
        return max(self.skin_c)


def pair_scenarios(control: ScenarioResult, rc: ScenarioResult) -> PairedImprovement:
    control_points = control.time_series
    rc_points = rc.time_series

    if not control_points or not rc_points:
        raise ScenarioPairingError("Cannot summarise an empty time series")

    if len(control_points) != len(rc_points):
        raise ScenarioPairingError(
            f"Series length mismatch: {len(control_points)} control vs "
            f"{len(rc_points)} radiative-cooling points"
        )

    minutes: list[float] = []
    skin: list[float] = []
    core: list[float] = []
    set_diffs: list[float] = []
    has_all_set = True

    for index, (c, r) in enumerate(zip(control_points, rc_points, strict=True)):
        if abs(c.minute - r.minute) > PAIRING_TOLERANCE_MINUTES:
            raise ScenarioPairingError(
                f"Time axis mismatch at index {index}: "
                f"control minute {c.minute} vs RC minute {r.minute}"
            )
        minutes.append(c.minute)
        skin.append(c.skin_temperature_c - r.skin_temperature_c)
        core.append(c.core_temperature_c - r.core_temperature_c)
        c_set = getattr(c, "set_temperature_c", None)
        r_set = getattr(r, "set_temperature_c", None)
        if c_set is not None and r_set is not None:
            set_diffs.append(c_set - r_set)
        else:
            has_all_set = False

    return PairedImprovement(
        minutes=minutes,
        skin_c=skin,
        core_c=core,
        set_c=set_diffs if has_all_set and len(set_diffs) == len(minutes) else None,
    )


def build_simulation_summary(
    control: ScenarioResult,
    rc: ScenarioResult,
    *,
    comfort_band_lower_set_c: float = DEFAULT_COMFORT_BAND_LOWER_SET_C,
    comfort_band_upper_set_c: float = DEFAULT_COMFORT_BAND_UPPER_SET_C,
) -> SimulationSummary:
    from app.services.optimization.metrics import (
        scenario_environmental_heat_load_series,
        set_discomfort_and_cold_dh,
    )

    paired = pair_scenarios(control, rc)
    ctrl_loads = scenario_environmental_heat_load_series(control)
    rc_loads = scenario_environmental_heat_load_series(rc)
    heat_load_red = (
        None
        if ctrl_loads is None or rc_loads is None
        else round(
            time_weighted_mean(
                paired.minutes,
                [cl - rl for cl, rl in zip(ctrl_loads, rc_loads, strict=True)],
            ),
            4,
        )
    )

    ctrl_wb = getattr(control, "water_balance", None)
    rc_wb = getattr(rc, "water_balance", None)
    ctrl_sweat = None if ctrl_wb is None else ctrl_wb.total_sweat_loss_g
    rc_sweat = None if rc_wb is None else rc_wb.total_sweat_loss_g
    sweat_red = (
        None
        if ctrl_sweat is None or rc_sweat is None
        else round(ctrl_sweat - rc_sweat, 4)
    )
    ctrl_dehyd = None if ctrl_wb is None else ctrl_wb.dehydration_percent_body_mass
    rc_dehyd = None if rc_wb is None else rc_wb.dehydration_percent_body_mass

    ctrl_cold_dh: float | None = None
    rc_cold_dh: float | None = None
    net_benefit_dh: float | None = None
    c_sets = [getattr(p, "set_temperature_c", None) for p in control.time_series]
    r_sets = [getattr(p, "set_temperature_c", None) for p in rc.time_series]
    if all(v is not None for v in c_sets) and all(v is not None for v in r_sets):
        ctrl_ddh, ctrl_cdh = set_discomfort_and_cold_dh(
            paired.minutes,
            [float(v) for v in c_sets if v is not None],
            comfort_band_lower_set_c,
            comfort_band_upper_set_c,
        )
        rc_ddh, rc_cdh = set_discomfort_and_cold_dh(
            paired.minutes,
            [float(v) for v in r_sets if v is not None],
            comfort_band_lower_set_c,
            comfort_band_upper_set_c,
        )
        ctrl_cold_dh = round(ctrl_cdh, 6)
        rc_cold_dh = round(rc_cdh, 6)
        net_benefit_dh = round(ctrl_ddh - rc_ddh, 6)

    return SimulationSummary(
        final_skin_temperature_improvement_c=round(paired.final_skin_c, 4),
        final_core_temperature_improvement_c=round(paired.final_core_c, 4),
        average_skin_temperature_improvement_c=round(paired.average_skin_c, 4),
        averaging_method=AVERAGING_METHOD,
        average_set_temperature_improvement_c=(
            None if paired.average_set_c is None else round(paired.average_set_c, 4)
        ),
        average_heat_load_reduction_w_m2=heat_load_red,
        control_sweat_loss_g=ctrl_sweat,
        rc_sweat_loss_g=rc_sweat,
        sweat_loss_reduction_g=sweat_red,
        control_dehydration_percent=ctrl_dehyd,
        rc_dehydration_percent=rc_dehyd,
        control_set_cold_degree_hours=ctrl_cold_dh,
        rc_set_cold_degree_hours=rc_cold_dh,
        net_comfort_benefit_degree_hours=net_benefit_dh,
    )