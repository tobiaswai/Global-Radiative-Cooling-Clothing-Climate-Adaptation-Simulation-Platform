"""Post-processed transient thermal comfort and cumulative exceedance metrics (Stage 24, ADR 0024).

Computes ASHRAE Standard 55 / Gagge et al. (1986) Standard Effective Temperature
(SET*), physiological Thermal Sensation (TSENS), Thermal Discomfort (DISC), and
piecewise-exact running cumulative excess degree-hours at every output point
without modifying the ODE trajectory or MODEL_PARAMETERS.
"""

from __future__ import annotations

import math
from scipy.optimize import brentq

from app.schemas.simulation import PersonInput, TimeSeriesPoint
from app.schemas.simulation_comparison import (
    DEFAULT_CORE_THRESHOLD_C,
    DEFAULT_SKIN_THRESHOLD_C,
)
from app.services.optimization.metrics import excess_integral

MET_TO_W_M2 = 58.15
STEFAN_BOLTZMANN = 5.6697e-8
STANDARD_EMISSIVITY = 0.95
STANDARD_RADIATION_AREA_RATIO = 0.72
LEWIS_RATIO_K_PER_KPA = 16.5
STANDARD_PERMEABILITY_INDEX = 0.45
CLO_TO_M2K_W = 0.155
NEUTRAL_SKIN_C = 33.7
NEUTRAL_CORE_C = 36.8
BASAL_WETTEDNESS = 0.06


def _saturated_vapor_pressure_kpa(temperature_c: float) -> float:
    """Antoine saturation vapor pressure in kPa (Gagge 1986 / ASHRAE 55)."""
    clamped = max(-50.0, min(110.0, temperature_c))
    return math.exp(18.6686 - 4030.183 / (clamped + 235.0)) / 7.50062


def _standard_clothing_clo(met: float) -> float:
    """Activity-adapted standard clothing insulation I_cl,s in clo (ASHRAE 55 SET*)."""
    if met <= 1.0:
        return 0.60
    adapted = 1.2529 / (met + 0.7383) - 0.0953
    return max(0.04, min(0.90, adapted))


def _standard_convective_coefficient(met: float) -> float:
    """Standard calm-air convective coefficient h_c,s in W/(m^2 K) (Gagge 1986)."""
    if met <= 0.85:
        return 3.0
    active = 5.66 * ((met - 0.85) ** 0.39)
    return max(3.0, active)


def compute_instantaneous_set_c(
    *,
    skin_temperature_c: float,
    skin_wettedness: float,
    total_skin_heat_loss_w_m2: float,
    met: float,
) -> float:
    """Solve ASHRAE-55 two-node SET* (°C) matching instantaneous total skin heat loss."""
    w = max(0.0, min(1.0, skin_wettedness))
    clo_s = _standard_clothing_clo(met)
    r_cl_s = CLO_TO_M2K_W * clo_s
    f_cl_s = 1.0 + 0.25 * clo_s
    h_c_s = _standard_convective_coefficient(met)
    p_sk_kpa = _saturated_vapor_pressure_kpa(skin_temperature_c)

    # Iterative clothing surface temperature + radiative conductance inside standard enclosure.
    def residual(env_temp_c: float) -> float:
        t_cl = skin_temperature_c - 0.5 * (skin_temperature_c - env_temp_c)
        for _ in range(4):
            mean_k = 0.5 * (t_cl + env_temp_c) + 273.15
            h_r_s = (
                4.0
                * STANDARD_EMISSIVITY
                * STEFAN_BOLTZMANN
                * STANDARD_RADIATION_AREA_RATIO
                * (mean_k**3)
            )
            h_s = h_c_s + h_r_s
            r_a_s = 1.0 / (f_cl_s * h_s)
            t_cl = (r_a_s * skin_temperature_c + r_cl_s * env_temp_c) / (r_cl_s + r_a_s)

        mean_k = 0.5 * (t_cl + env_temp_c) + 273.15
        h_r_s = (
            4.0
            * STANDARD_EMISSIVITY
            * STEFAN_BOLTZMANN
            * STANDARD_RADIATION_AREA_RATIO
            * (mean_k**3)
        )
        h_s = h_c_s + h_r_s
        h_dry_s = 1.0 / (r_cl_s + 1.0 / (f_cl_s * h_s))
        h_evap_s = (LEWIS_RATIO_K_PER_KPA * STANDARD_PERMEABILITY_INDEX) / (
            r_cl_s + 1.0 / (f_cl_s * h_c_s)
        )
        q_dry = h_dry_s * (skin_temperature_c - env_temp_c)
        q_evap = w * h_evap_s * (p_sk_kpa - 0.50 * _saturated_vapor_pressure_kpa(env_temp_c))
        return (q_dry + q_evap) - total_skin_heat_loss_w_m2

    low_c = -40.0
    high_c = 90.0
    f_low = residual(low_c)
    f_high = residual(high_c)
    if f_low <= 0.0:
        return low_c
    if f_high >= 0.0:
        return high_c
    return float(brentq(residual, low_c, high_c, xtol=1e-5, maxiter=60))


def compute_tsens_and_disc(
    *,
    core_temperature_c: float,
    skin_temperature_c: float,
    skin_wettedness: float,
    skin_blood_flow_kg_h_m2: float,
    met: float,
) -> tuple[float, float]:
    """Gagge (1986) / Fobelets & Gagge (1988) TSENS and DISC on [-5.0, +5.0]."""
    m_w_m2 = met * MET_TO_W_M2
    m_bl = max(0.0, skin_blood_flow_kg_h_m2)
    alpha = 0.0417737 + 0.7451832 / (m_bl + 0.585417)
    alpha = max(0.04, min(0.90, alpha))

    t_body = alpha * skin_temperature_c + (1.0 - alpha) * core_temperature_c
    t_body_low = (0.194 / 58.15) * m_w_m2 + 36.301
    t_body_high = (0.347 / 58.15) * m_w_m2 + 36.669

    if t_body < t_body_low:
        tsens = 0.4685 * (t_body - t_body_low)
    else:
        evap_eff = 0.85
        span = max(0.05, t_body_high - t_body_low)
        tsens = 4.7 * evap_eff * (t_body - t_body_low) / span

    tsens = max(-5.0, min(5.0, tsens))

    if t_body <= t_body_low:
        disc = tsens
    else:
        w = max(0.0, min(1.0, skin_wettedness))
        reg_fraction = max(0.0, w - BASAL_WETTEDNESS) / (1.0 - BASAL_WETTEDNESS)
        disc = 4.7 * reg_fraction
        # Blend body-storage discomfort when wettedness saturates under extreme heat.
        if tsens > disc:
            disc = max(disc, 0.5 * (disc + tsens))

    disc = max(-5.0, min(5.0, disc))
    return tsens, disc


def attach_thermal_comfort_series(
    points: list[TimeSeriesPoint],
    person: PersonInput,
    *,
    skin_threshold_c: float = DEFAULT_SKIN_THRESHOLD_C,
    core_threshold_c: float = DEFAULT_CORE_THRESHOLD_C,
) -> list[TimeSeriesPoint]:
    """Populate Stage 24 thermal-comfort and running exceedance fields in place."""
    if not points:
        return points

    minutes = [float(p.minute) for p in points]
    skins = [float(p.skin_temperature_c) for p in points]
    cores = [float(p.core_temperature_c) for p in points]

    running_skin_dh = 0.0
    running_core_dh = 0.0

    for idx, point in enumerate(points):
        if idx > 0:
            seg_t = [minutes[idx - 1], minutes[idx]]
            running_skin_dh += (
                excess_integral(seg_t, [skins[idx - 1], skins[idx]], skin_threshold_c) / 60.0
            )
            running_core_dh += (
                excess_integral(seg_t, [cores[idx - 1], cores[idx]], core_threshold_c) / 60.0
            )

        wettedness = point.skin_wettedness if point.skin_wettedness is not None else BASAL_WETTEDNESS
        blood_flow = point.skin_blood_flow_kg_h_m2 if point.skin_blood_flow_kg_h_m2 is not None else 6.3
        net_sensible_loss = (
            point.convection_w_m2 + point.longwave_radiation_w_m2 - point.absorbed_solar_w_m2
        )
        total_skin_loss = net_sensible_loss + point.evaporation_w_m2

        schedule = person.activity_schedule
        if (
            schedule
            and point.phase_index is not None
            and 0 <= point.phase_index < len(schedule)
        ):
            effective_met = float(schedule[point.phase_index].met)
        else:
            effective_met = person.met

        set_c = compute_instantaneous_set_c(
            skin_temperature_c=point.skin_temperature_c,
            skin_wettedness=wettedness,
            total_skin_heat_loss_w_m2=total_skin_loss,
            met=effective_met,
        )
        tsens, disc = compute_tsens_and_disc(
            core_temperature_c=point.core_temperature_c,
            skin_temperature_c=point.skin_temperature_c,
            skin_wettedness=wettedness,
            skin_blood_flow_kg_h_m2=blood_flow,
            met=effective_met,
        )

        point.set_temperature_c = round(set_c, 4)
        point.thermal_sensation = round(tsens, 4)
        point.thermal_discomfort = round(disc, 4)
        point.cumulative_skin_excess_degree_hours = round(running_skin_dh, 6)
        point.cumulative_core_excess_degree_hours = round(running_core_dh, 6)

    return points
