"""Temporal validity of surrogate models (Stage 19, ADR 0019)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

IN_TRAINING = "in_training"
VALIDATED = "validated_extrapolation"
UNVALIDATED = "unvalidated_extrapolation"
TEMPORAL_SPLIT = "leave_one_year"


def report_training_years(report: Mapping[str, Any] | None, spec: Mapping[str, Any] | None = None) -> list[int]:
    years = list((report or {}).get("training_years") or [])
    if not years and spec:
        years = list(spec.get("years") or ([spec["year"]] if spec.get("year") is not None else []))
    return sorted({int(y) for y in years})


def _temporal_checks_pass(report: Mapping[str, Any], use: str) -> bool:
    checks = [c for c in report.get("acceptance") or []
              if c.get("split") == TEMPORAL_SPLIT and c.get("use", "prediction") == use]
    return bool(checks) and all(bool(c.get("passed")) for c in checks)


def temporal_validation_passed(report: Mapping[str, Any] | None, use: str = "prediction") -> bool:
    if not report or not report.get("temporal_validation"):
        return False
    if use in ("ranking", "aggregate") and _temporal_checks_pass(report, "prediction"):
        return True
    return _temporal_checks_pass(report, use)


def model_temporal(model: Any, use: str = "prediction") -> tuple[list[int], bool]:
    report = getattr(model, "report_json", None) or {}
    return report_training_years(report, getattr(model, "spec_json", None)), temporal_validation_passed(report, use)


def temporal_status(year: int, training_years: Sequence[int], validated: bool) -> str:
    if int(year) in {int(y) for y in training_years}:
        return IN_TRAINING
    return VALIDATED if validated else UNVALIDATED


def span_temporal_status(years: Sequence[int], training_years: Sequence[int], validated: bool) -> str:
    known = {int(y) for y in training_years}
    if years and all(int(y) in known for y in years):
        return IN_TRAINING
    return VALIDATED if validated else UNVALIDATED


def temporal_warning(status: str, year: int | str, training_years: Sequence[int]) -> str | None:
    years = ", ".join(str(y) for y in training_years) or "unknown"
    if status == VALIDATED:
        return (f"{year} is not a training year ({years}); temporal transfer is supported by passing "
                "leave-one-year validation (ADR 0019)")
    if status == UNVALIDATED:
        return (f"{year} is not a training year ({years}) and the model has no passing leave-one-year "
                "validation: values are an unvalidated temporal extrapolation (ADR 0019)")
    return None
