"""Physics anchors for residual surrogates (Stage 15, ADR 0014).

The anchor of a weather sample is the metric vector of the base garment
(every decision variable at its base value) simulated by the physics engine.
An anchored model learns y(material) - y(anchor) for the same sample.
"""

from __future__ import annotations

from typing import get_args

from app.schemas.optimization import MetricName
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.variables import candidate_material, variable_value

ANCHOR_PREFIX = "anchor_"
ANCHOR_KEYS: tuple[str, ...] = ("city_id", "sample_date")
METRICS: tuple[str, ...] = get_args(MetricName)


def anchor_column(metric: str) -> str:
    return f"{ANCHOR_PREFIX}{metric}"


ANCHOR_COLUMNS: tuple[str, ...] = tuple(anchor_column(m) for m in METRICS)


def base_parameters(spec: SurrogateDatasetCreate) -> dict[str, float]:
    return {name: variable_value(spec.base_material, name) for name in spec.variable_names}


def anchor_material(spec: SurrogateDatasetCreate) -> MaterialInput:
    return candidate_material(spec.base_material, base_parameters(spec))


def anchor_values(metrics) -> dict[str, float]:
    """EvaluationMetrics -> {anchor_<metric>: value}."""
    return {anchor_column(m): float(getattr(metrics, m)) for m in METRICS}