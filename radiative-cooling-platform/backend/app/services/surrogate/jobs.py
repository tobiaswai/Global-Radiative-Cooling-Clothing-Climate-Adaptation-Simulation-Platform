"""ORM -> response conversion for surrogate datasets, models and screenings."""

from __future__ import annotations

from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel, SurrogateScreening
from app.schemas.surrogate import (
    DEFAULT_REGRESSOR_TYPE,
    MODEL_USES,
    SUPPORTED_BUNDLE_FORMATS,
    ScreeningCreate,
    ScreeningDetail,
    ScreeningResponse,
    ScreeningResult,
    SurrogateDatasetChunkResponse,
    SurrogateDatasetCreate,
    SurrogateDatasetDetail,
    SurrogateDatasetResponse,
    SurrogateModelDetail,
    SurrogateModelResponse,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.services.optimization.variables import variable_value
from app.services.surrogate.context import current_fingerprint
from app.services.surrogate.model_context import context_label, is_canonical_context
from app.services.two_node import MODEL_VERSION
from app.services.surrogate.temporal import report_training_years, temporal_validation_passed


def dataset_to_response(d: SurrogateDataset) -> SurrogateDatasetResponse:
    return SurrogateDatasetResponse(
        id=d.id, name=d.name, status=d.status, total_chunks=d.total_chunks,
        completed_chunks=d.completed_chunks, failed_chunks=d.failed_chunks,
        anchored_chunks=d.anchored_chunks or 0, row_count=d.row_count,
        valid_material_count=d.valid_material_count, model_version=d.model_version,
        parameter_fingerprint=d.parameter_fingerprint, context_sha256=d.context_sha256,
        error_message=d.error_message, created_at=d.created_at, updated_at=d.updated_at,
        completed_at=d.completed_at,
        years=report_training_years(None, d.spec_json),
    )


def chunk_to_response(c: SurrogateDatasetChunk) -> SurrogateDatasetChunkResponse:
    return SurrogateDatasetChunkResponse(
        id=c.id, city_id=c.city_id, year=c.year, month=c.month, status=c.status, attempt=c.attempt,
        row_count=c.row_count, skipped_sample_count=len(c.skipped_json or []),
        elapsed_seconds=c.elapsed_seconds, error_message=c.error_message,
        has_anchors=c.anchor_file_path is not None,
        anchor_format=getattr(c, "anchor_format", None),
    )


def dataset_to_detail(d: SurrogateDataset, chunks: list[SurrogateDatasetChunk]) -> SurrogateDatasetDetail:
    return SurrogateDatasetDetail(
        **dataset_to_response(d).model_dump(),
        spec=SurrogateDatasetCreate.model_validate(d.spec_json),
        chunks=[chunk_to_response(c) for c in sorted(chunks, key=lambda c: (c.city_id, c.year or 0, c.month))],
    )


def model_is_stale(m: SurrogateModel) -> bool:
    if m.model_version != MODEL_VERSION:
        return True
    return m.parameter_fingerprint != current_fingerprint(SurrogateDatasetCreate.model_validate(m.spec_json))


def model_accepted_uses(m: SurrogateModel) -> list[str]:
    uses = getattr(m, "accepted_uses", None)
    if uses is not None:
        return list(uses)
    return ["prediction"] if m.accepted else []


def model_is_usable(m: SurrogateModel, use: str = "ranking") -> bool:
    """Accepted for ``use``, current physics and a loadable bundle format.

    A model accepted for prediction is also usable for ranking (ADR 0015 behaviour);
    a model accepted only for ranking is never served as a trusted prediction.
    """
    uses = model_accepted_uses(m)
    allowed = use in uses or (use in ("ranking", "aggregate") and "prediction" in uses)
    return (m.status == "completed" and allowed and m.bundle_format in SUPPORTED_BUNDLE_FORMATS
            and not model_is_stale(m))


def headline_mae(report_json: dict | None) -> dict[str, float]:
    for split in (report_json or {}).get("splits", []):
        if split["split"] == "leave_one_city":
            return {m["target"]: m["mae"] for m in split["metrics"]}
    return {}


def temporal_mae(report_json: dict | None) -> dict[str, float]:
    for split in (report_json or {}).get("splits", []):
        if split["split"] == "leave_one_year":
            metrics = split.get("in_domain_metrics") or split["metrics"]
            return {m["target"]: m["mae"] for m in metrics}
    return {}


def model_target_mode(m: SurrogateModel) -> str:
    return (m.training_spec_json or {}).get("target_mode", "absolute")


def model_regressor_type(m: SurrogateModel) -> str:
    return (m.training_spec_json or {}).get("regressor_type", DEFAULT_REGRESSOR_TYPE)


def model_to_response(m: SurrogateModel) -> SurrogateModelResponse:
    ctx_label = ""
    canonical_ctx = True
    if m.spec_json:
        try:
            parsed_spec = SurrogateDatasetCreate.model_validate(m.spec_json)
            ctx_label = context_label(parsed_spec)
            canonical_ctx = is_canonical_context(parsed_spec)
        except Exception:  # noqa: BLE001
            pass
    return SurrogateModelResponse(
        id=m.id, name=m.name, dataset_id=m.dataset_id, status=m.status, accepted=m.accepted,
        targets=list(m.targets_json), model_version=m.model_version,
        parameter_fingerprint=m.parameter_fingerprint, stale=model_is_stale(m),
        headline_mae=headline_mae(m.report_json), error_message=m.error_message,
        created_at=m.created_at, updated_at=m.updated_at, completed_at=m.completed_at,
        bundle_format=m.bundle_format,
        outdated=m.status == "completed" and m.bundle_format not in SUPPORTED_BUNDLE_FORMATS,
        target_mode=model_target_mode(m),
        regressor_type=model_regressor_type(m),
        accepted_uses=model_accepted_uses(m),
        training_years=report_training_years(m.report_json, m.spec_json),
        temporal_validated_uses=[u for u in MODEL_USES if temporal_validation_passed(m.report_json, u)],
        temporal_mae=temporal_mae(m.report_json),
        context_label=ctx_label,
        canonical_context=canonical_ctx,
    )


def model_to_detail(m: SurrogateModel) -> SurrogateModelDetail:
    spec = SurrogateDatasetCreate.model_validate(m.spec_json)
    report = None if m.report_json is None else ValidationReport.model_validate(m.report_json)
    return SurrogateModelDetail(
        **model_to_response(m).model_dump(),
        training=SurrogateTrainingCreate.model_validate(m.training_spec_json),
        report=report,
        variables=spec.variables,
        base_parameters={n: variable_value(spec.base_material, n) for n in spec.variable_names},
        training_cities=report.training_cities if report else list(spec.city_ids),
        year=spec.year, years=list(spec.all_years), months=spec.months,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        sampling_strategy=spec.sampling_strategy,
    )


def screening_to_response(s: SurrogateScreening) -> ScreeningResponse:
    return ScreeningResponse(
        id=s.id, name=s.name, model_id=s.model_id, status=s.status, stage=s.stage,
        progress=s.progress, error_message=s.error_message, created_at=s.created_at,
        updated_at=s.updated_at, started_at=s.started_at, completed_at=s.completed_at,
        cancel_requested_at=s.cancel_requested_at,
    )


def screening_to_detail(s: SurrogateScreening) -> ScreeningDetail:
    return ScreeningDetail(
        **screening_to_response(s).model_dump(),
        request=ScreeningCreate.model_validate(s.request_json),
        result=None if s.result_json is None else ScreeningResult.model_validate(s.result_json),
    )