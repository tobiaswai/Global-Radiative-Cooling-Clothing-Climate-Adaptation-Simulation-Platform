"""Scrambled Sobol sampling of material variables (ADR 0011; optical simplex ADR 0030)."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from scipy.stats import qmc

from app.schemas.optimization import DecisionVariable
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.variables import (
    OUTSIDE_WINDOW,
    WINDOW,
    candidate_material,
    variable_value,
)

PARAMETER_DECIMALS = 6
SIMPLX_SAFETY_EPS = 1e-6
OPAQUE_IR_BOUNDARY_ATOM = 0.20
OPAQUE_SOLAR_BOUNDARY_ATOM = 0.15

IR_EMISSIVITY_VARIABLES: tuple[str, ...] = (
    "infrared_emissivity",
    WINDOW,
    OUTSIDE_WINDOW,
    "infrared_emissivity_ground_facing",
)


@dataclass(frozen=True)
class SampledMaterial:
    index: int
    parameters: dict[str, float]
    material: MaterialInput


def _sobol(dimension: int, seed: int) -> qmc.Sobol:
    try:  # SciPy >= 1.15
        return qmc.Sobol(d=dimension, scramble=True, rng=np.random.default_rng(seed))
    except TypeError:
        return qmc.Sobol(d=dimension, scramble=True, seed=seed)


def _boundary_unit(u: np.ndarray, lower: float, upper: float, atom: float) -> np.ndarray:
    """Deterministic piecewise-linear map pinning `atom` share of Sobol draws to `lower == 0`."""
    if lower == 0.0 and upper > 0.0 and 0.0 < atom < 1.0:
        return np.maximum(0.0, (u - atom) / (1.0 - atom))
    return u


def _fixed_ir_emissivity_floor(base: MaterialInput, var_names: set[str]) -> float:
    """Minimum active IR emissivity imposed by fixed fields on ``base``."""
    floors: list[float] = []
    if "infrared_emissivity" not in var_names:
        if WINDOW not in var_names and OUTSIDE_WINDOW not in var_names:
            floors.append(float(base.infrared_emissivity))
        else:
            if WINDOW not in var_names:
                floors.append(float(variable_value(base, WINDOW)))
            if OUTSIDE_WINDOW not in var_names:
                floors.append(float(variable_value(base, OUTSIDE_WINDOW)))
    if (
        base.infrared_emissivity_ground_facing is not None
        and "infrared_emissivity_ground_facing" not in var_names
    ):
        floors.append(float(base.infrared_emissivity_ground_facing))
    return max(floors) if floors else 0.0


def scale_optical_simplex_unit(
    unit: np.ndarray,
    variables: Sequence[DecisionVariable],
    base_material: MaterialInput,
) -> np.ndarray:
    """Map unit Sobol draws [0, 1]^d onto coupled shortwave & longwave optical simplexes."""
    names = [v.name for v in variables]
    idx = {name: i for i, name in enumerate(names)}
    bounds = {v.name: (float(v.lower), float(v.upper)) for v in variables}
    var_set = set(names)

    lower = np.asarray([v.lower for v in variables], dtype=float)
    upper = np.asarray([v.upper for v in variables], dtype=float)
    points = qmc.scale(unit, lower, upper)

    # 1. Shortwave simplex: solar_reflectance + solar_transmittance <= 1.0
    has_rho = "solar_reflectance" in idx
    has_tau_sol = "solar_transmittance" in idx
    if has_rho and has_tau_sol:
        i_rho, i_ts = idx["solar_reflectance"], idx["solar_transmittance"]
        l_rho, u_rho = bounds["solar_reflectance"]
        l_ts, u_ts = bounds["solar_transmittance"]
        u_rho_eff = max(l_rho, min(u_rho, 1.0 - l_ts - SIMPLX_SAFETY_EPS))
        rho = l_rho + unit[:, i_rho] * (u_rho_eff - l_rho)
        points[:, i_rho] = rho

        u_ts_eff = np.maximum(l_ts, np.minimum(u_ts, 1.0 - rho - SIMPLX_SAFETY_EPS))
        u_ts_unit = _boundary_unit(unit[:, i_ts], l_ts, u_ts, OPAQUE_SOLAR_BOUNDARY_ATOM)
        points[:, i_ts] = l_ts + u_ts_unit * (u_ts_eff - l_ts)
    elif has_rho:
        fixed_ts = float(base_material.solar_transmittance or 0.0)
        i_rho = idx["solar_reflectance"]
        l_rho, u_rho = bounds["solar_reflectance"]
        u_rho_eff = max(l_rho, min(u_rho, 1.0 - fixed_ts - SIMPLX_SAFETY_EPS))
        points[:, i_rho] = l_rho + unit[:, i_rho] * (u_rho_eff - l_rho)
    elif has_tau_sol:
        fixed_rho = float(base_material.solar_reflectance)
        i_ts = idx["solar_transmittance"]
        l_ts, u_ts = bounds["solar_transmittance"]
        u_ts_eff = max(l_ts, min(u_ts, 1.0 - fixed_rho - SIMPLX_SAFETY_EPS))
        u_ts_unit = _boundary_unit(unit[:, i_ts], l_ts, u_ts_eff, OPAQUE_SOLAR_BOUNDARY_ATOM)
        points[:, i_ts] = l_ts + u_ts_unit * (u_ts_eff - l_ts)

    # 2. Longwave simplex: max(active IR emissivities) + infrared_transmittance <= 1.0
    active_eps = [name for name in IR_EMISSIVITY_VARIABLES if name in idx]
    has_tau_ir = "infrared_transmittance" in idx
    if has_tau_ir:
        i_tir = idx["infrared_transmittance"]
        l_tir, u_tir = bounds["infrared_transmittance"]
        eps_lower_floor = max(
            [bounds[e][0] for e in active_eps] + [_fixed_ir_emissivity_floor(base_material, var_set)]
        )
        u_tir_eff = max(l_tir, min(u_tir, 1.0 - eps_lower_floor - SIMPLX_SAFETY_EPS))
        u_tir_unit = _boundary_unit(unit[:, i_tir], l_tir, u_tir_eff, OPAQUE_IR_BOUNDARY_ATOM)
        tau_ir = l_tir + u_tir_unit * (u_tir_eff - l_tir)
        points[:, i_tir] = tau_ir
    else:
        tau_ir = np.full(len(unit), float(base_material.infrared_transmittance or 0.0))

    for eps_name in active_eps:
        i_eps = idx[eps_name]
        l_eps, u_eps = bounds[eps_name]
        u_eps_eff = np.maximum(l_eps, np.minimum(u_eps, 1.0 - tau_ir - SIMPLX_SAFETY_EPS))
        points[:, i_eps] = l_eps + unit[:, i_eps] * (u_eps_eff - l_eps)

    return points


def _scale_sobol_simplex(unit: np.ndarray, spec: SurrogateDatasetCreate) -> np.ndarray:
    return scale_optical_simplex_unit(unit, spec.variables, spec.base_material)


def sample_materials(spec: SurrogateDatasetCreate) -> tuple[list[SampledMaterial], int]:
    """(valid materials, rejected count). Deterministic for a given spec."""
    names = spec.variable_names
    lower = np.asarray([v.lower for v in spec.variables], dtype=float)
    upper = np.asarray([v.upper for v in spec.variables], dtype=float)

    unit = _sobol(len(names), spec.seed).random_base2(m=int(math.log2(spec.material_count)))
    if getattr(spec, "sampling_strategy", "sobol") == "sobol_simplex":
        points = _scale_sobol_simplex(unit, spec)
    else:
        points = qmc.scale(unit, lower, upper)

    valid: list[SampledMaterial] = []
    rejected = 0
    for index, row in enumerate(points):
        parameters = {name: round(float(value), PARAMETER_DECIMALS) for name, value in zip(names, row)}
        try:
            material = candidate_material(spec.base_material, parameters)
        except ValueError:
            rejected += 1
            continue
        valid.append(SampledMaterial(index=index, parameters=parameters, material=material))
    return valid, rejected
