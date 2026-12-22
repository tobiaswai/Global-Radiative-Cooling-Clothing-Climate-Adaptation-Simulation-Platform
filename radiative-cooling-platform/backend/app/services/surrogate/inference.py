"""Surrogate prediction with domain checks and physics fallback (ADR 0011; anchors ADR 0014)."""

from __future__ import annotations

import math
import threading
from collections import OrderedDict
from dataclasses import dataclass, field
from datetime import datetime, time
from time import perf_counter

import anyio
import numpy as np
import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.cities import get_city
from app.models.surrogate import SurrogateModel
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import (
    SUPPORTED_BUNDLE_FORMATS,
    MaterialPrediction,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogatePredictResponse,
    SurrogateScenarioOverride,
    TargetPrediction,
    TemporalStatus,
)
from app.schemas.weather import WeatherTimeSeries
from app.services.environment_model import padding_hours_for, weather_request_options
from app.services.optimization.evaluator import PreparedSample
from app.services.optimization.variables import candidate_material, variable_value
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.model_context import is_canonical_context
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.surrogate.registry import load_bundle
from app.services.surrogate.domain import ContextDomain, box_mask, bundle_context_domain, bundle_material_domain
from app.services.two_node import MODEL_VERSION, simulate_material_with_interpolator
from app.services.weather import get_historical_weather
from app.services.weather_interpolation import WeatherInterpolator
from app.services.surrogate.temporal import model_temporal, temporal_status, temporal_warning

# Stage 26 (ADR 0026): sized >= 42 so a complete 1 + 41-point interactive parameter
# sweep on /surrogate/sweep falls back 100% to authoritative physics whenever the
# model fails prediction acceptance or the weather window / points exceed domain bounds.
PHYSICS_LIMIT_PER_REQUEST = 64
DOMAIN_TOLERANCE = 1e-9
CONTEXT_CACHE_SIZE = 64
CONTEXT_DISTANCE = "context_distance"
MATERIAL_DISTANCE = "material_distance"



class SurrogateModelNotFoundError(LookupError):
    pass


def resolve_model(session: Session, model_id: str | None) -> SurrogateModel:
    if model_id:
        model = session.get(SurrogateModel, model_id)
        if model is None or model.status != "completed":
            raise SurrogateModelNotFoundError(f"Surrogate model {model_id} not found or not trained")
        return model
    candidates = list(
        session.scalars(
            select(SurrogateModel)
            .where(
                SurrogateModel.status == "completed",
                SurrogateModel.accepted.is_(True),
                SurrogateModel.bundle_format.in_(sorted(SUPPORTED_BUNDLE_FORMATS)),
                SurrogateModel.model_version == MODEL_VERSION,  # Stage 15: never auto-select stale models
            )
            .order_by(SurrogateModel.completed_at.desc(), SurrogateModel.created_at.desc())
        ).all()
    )
    if not candidates:
        raise SurrogateModelNotFoundError("No accepted surrogate model is available")
    for candidate in candidates:
        try:
            if candidate.spec_json and is_canonical_context(
                SurrogateDatasetCreate.model_validate(candidate.spec_json)
            ):
                return candidate
        except Exception:  # noqa: BLE001
            continue
    return candidates[0]


def apply_scenario_override(
    spec: SurrogateDatasetCreate,
    override: SurrogateScenarioOverride | None,
) -> tuple[SurrogateDatasetCreate, bool]:
    """Apply optional physics-only scenario overrides and re-validate (including schedule duration)."""
    if override is None or not override.has_overrides:
        return spec, False
    payload = spec.model_dump(mode="json")
    if override.person is not None:
        payload["person"] = override.person.model_dump(mode="json")
    if override.local_start_hour is not None:
        payload["local_start_hour"] = int(override.local_start_hour)
    if override.duration_minutes is not None:
        payload["duration_minutes"] = int(override.duration_minutes)
    if override.environment_assumptions is not None:
        payload["environment_assumptions"] = override.environment_assumptions.model_dump(mode="json")
    return SurrogateDatasetCreate.model_validate(payload), True


def bundle_spec(bundle: dict) -> SurrogateDatasetCreate:
    return SurrogateDatasetCreate.model_validate(bundle["spec"])


def bundle_is_stale(bundle: dict, spec: SurrogateDatasetCreate) -> bool:
    return (bundle["model_version"] != MODEL_VERSION
            or bundle["parameter_fingerprint"] != current_fingerprint(spec))


def domain_violations(features: dict[str, float], ranges: dict[str, tuple[float, float]]) -> list[str]:
    violations = []
    for name, (low, high) in ranges.items():
        value = features.get(name)
        if value is None or not math.isfinite(value):
            continue
        margin = DOMAIN_TOLERANCE * max(1.0, abs(low), abs(high))
        if value < low - margin or value > high + margin:
            violations.append(name)
    return violations


def in_domain_mask(frame: pd.DataFrame, ranges: dict[str, tuple[float, float]]) -> np.ndarray:
    return box_mask(frame, ranges)


def sample_domain_violations(bundle: dict, values: dict[str, float]) -> list[str]:
    """Box (ADR 0011) plus joint context distance (ADR 0016) for one sample day."""
    violations = domain_violations(values, bundle["feature_ranges"])
    domain = bundle_context_domain(bundle)
    if domain is not None and domain.distance_of(values) > domain.threshold:
        violations.append(CONTEXT_DISTANCE)
    return violations


def _first_error(error: ValueError) -> str:
    errors = getattr(error, "errors", None)
    if callable(errors):
        try:
            return str(errors()[0]["msg"])
        except Exception:  # noqa: BLE001
            pass
    return str(error)


# --------------------------------------------------------------------------
# Per-weather-window context (interpolator, control run, anchors), cached
# --------------------------------------------------------------------------

@dataclass
class _Context:
    interpolator: WeatherInterpolator
    weather_values: dict[str, float]
    sample: PreparedSample | None = None
    anchors: dict[str, float] | None = None
    lock: threading.RLock = field(default_factory=threading.RLock, repr=False, compare=False)


class _ContextCache:
    def __init__(self, size: int) -> None:
        self._items: OrderedDict[tuple, _Context] = OrderedDict()
        self._lock = threading.Lock()
        self._size = size

    def get(self, key: tuple) -> _Context | None:
        with self._lock:
            value = self._items.get(key)
            if value is not None:
                self._items.move_to_end(key)
            return value

    def put(self, key: tuple, value: _Context) -> None:
        with self._lock:
            self._items[key] = value
            self._items.move_to_end(key)
            while len(self._items) > self._size:
                self._items.popitem(last=False)

    def clear(self) -> None:
        with self._lock:
            self._items.clear()


_context_cache = _ContextCache(CONTEXT_CACHE_SIZE)


def clear_context_cache() -> None:
    _context_cache.clear()


def _context_for(model_id: str, weather: WeatherTimeSeries, spec: SurrogateDatasetCreate) -> _Context:
    key = (model_id, context_sha256(spec), weather.city.id, weather.source.payload_sha256,
           weather.requested_start_time.isoformat(), weather.requested_end_time.isoformat())
    cached = _context_cache.get(key)
    if cached is not None:
        return cached
    interpolator = WeatherInterpolator.from_series(weather, assumptions=spec.environment_assumptions)
    context = _Context(interpolator, weather_features(interpolator, spec.duration_minutes))
    _context_cache.put(key, context)
    return context


def _ensure_sample(context: _Context, spec: SurrogateDatasetCreate, weather: WeatherTimeSeries) -> int:
    with context.lock:
        if context.sample is not None:
            return 0
        control = simulate_material_with_interpolator(
            spec.duration_minutes, spec.output_interval_minutes, context.interpolator,
            spec.person, spec.control_material,
        )
        context.sample = PreparedSample(weather.requested_start_time, 1, context.interpolator, control)
        return 1


def _ensure_anchors(context: _Context, spec: SurrogateDatasetCreate, weather: WeatherTimeSeries,
                    bundle: dict) -> int:
    with context.lock:
        runs = _ensure_sample(context, spec, weather)
        if context.anchors is None:
            context.anchors = anchor_context_values(context.sample, spec, bundle)
            runs += 1
        return runs


@dataclass
class _Entry:
    parameters: dict[str, float]
    material: MaterialInput | None = None
    features: dict[str, float] | None = None
    violations: list[str] = field(default_factory=list)
    message: str | None = None
    surrogate: dict[str, TargetPrediction] | None = None
    physics: dict[str, float] | None = None
    material_distance: float | None = None


def _prepare_entries(raw_materials: list[dict[str, float]], spec: SurrogateDatasetCreate,
                     context_values: dict[str, float], ranges: dict,
                     material_domain: ContextDomain | None = None) -> list[_Entry]:
    names = spec.variable_names
    base = {n: variable_value(spec.base_material, n) for n in names}
    entries: list[_Entry] = []
    for raw in raw_materials:
        entry = _Entry(parameters={**base, **{k: float(v) for k, v in raw.items() if k in names}})
        unknown = sorted(set(raw) - set(names))
        if unknown:
            entry.message = "unknown variables: " + ", ".join(unknown)
        else:
            try:
                entry.material = candidate_material(spec.base_material, entry.parameters)
                entry.features = {**context_values, **entry.parameters}
                entry.violations = domain_violations(entry.features, ranges)
                if material_domain is not None:
                    mat_dist = material_domain.distance_of(entry.parameters)
                    entry.material_distance = round(mat_dist, 4)
                    if mat_dist > material_domain.threshold:
                        entry.violations.append(MATERIAL_DISTANCE)
            except ValueError as error:
                entry.message = f"physically impossible garment: {_first_error(error)}"[:300]
        entries.append(entry)
    return entries


def predict_from_weather(*, bundle: dict, model_id: str, model_name: str, accepted: bool,
                         request: SurrogatePredictRequest, weather: WeatherTimeSeries,
                         started: float | None = None,
                         temporal_status_value: TemporalStatus | None = None,
                         training_years: list[int] | None = None,
                         spec: SurrogateDatasetCreate | None = None) -> SurrogatePredictResponse:
    started = perf_counter() if started is None else started
    raw_spec = bundle_spec(bundle)
    stale = bundle_is_stale(bundle, raw_spec)
    if spec is None:
        spec, overridden = apply_scenario_override(raw_spec, request.scenario_override)
    else:
        overridden = request.scenario_override is not None and request.scenario_override.has_overrides
    unvalidated_temporal = temporal_status_value == "unvalidated_extrapolation"
    trusted_model = accepted and not stale and not unvalidated_temporal
    targets: list[str] = list(bundle["targets"])
    anchored = is_anchored(bundle)
    wants_surrogate = request.mode != "physics"

    warnings: list[str] = []
    if stale:
        warnings.append("model was trained with a different physics version or parameter fingerprint")
    if not accepted:
        warnings.append("model did not pass its validation thresholds; physics results are authoritative")
    if temporal_status_value is not None:
        years = training_years if training_years is not None else list(bundle.get("training_years", [spec.year]))
        note = temporal_warning(temporal_status_value, request.sample_date.year, years)
        if note:
            warnings.append(note)

    context = _context_for(model_id, weather, spec)
    context_runs = 0
    if anchored and wants_surrogate:
        context_runs += _ensure_anchors(context, spec, weather, bundle)
    context_values = {**context.weather_values, **(context.anchors or {})} if anchored else context.weather_values

    domain = bundle_context_domain(bundle) if wants_surrogate else None
    mat_domain = bundle_material_domain(bundle) if wants_surrogate else None
    context_distance = None if domain is None else domain.distance_of(context_values)
    context_outside = context_distance is not None and context_distance > domain.threshold
    if context_outside:
        warnings.append(
            f"weather window lies {context_distance:.2f} from the nearest training day "
            f"(limit {domain.threshold:.2f}); surrogate not trusted for this window"
        )

    entries = _prepare_entries(request.materials, spec, context_values, bundle["feature_ranges"], mat_domain)
    mat_outside_count = sum(1 for e in entries if MATERIAL_DISTANCE in e.violations)
    if mat_outside_count and mat_domain is not None:
        warnings.append(
            f"{mat_outside_count} material(s) lie outside the training material simplex density "
            f"(distance > {mat_domain.threshold:.2f}); authoritative physics fallback applied where available"
        )
    if context_outside:
        for entry in entries:
            if entry.material is not None:
                entry.violations.append(CONTEXT_DISTANCE)
    valid = [e for e in entries if e.material is not None]

    def trusted(entry: _Entry) -> bool:
        return trusted_model and not entry.violations

    run_surrogate_table = wants_surrogate and (trusted_model or request.mode == "both")
    if run_surrogate_table and valid:
        table = pd.DataFrame([{**e.features, "material_index": i} for i, e in enumerate(valid)])
        quantities = pd.DataFrame(
            [{"material_index": i, **material_quantities(e.material)} for i, e in enumerate(valid)]
        )
        outputs = predict_table(bundle, with_features(bundle, spec, table, quantities))
        for i, entry in enumerate(valid):
            entry.surrogate = {
                t: TargetPrediction(value=round(float(p[i]), 6), lower=round(float(lo[i]), 6),
                                    upper=round(float(hi[i]), 6))
                for t, (p, lo, hi) in outputs.items()
            }

    wanted = [e for e in valid
              if request.mode != "surrogate" or (request.physics_fallback and not trusted(e))]
    limited = wanted[:PHYSICS_LIMIT_PER_REQUEST]
    if limited:
        context_runs += _ensure_sample(context, spec, weather)
        for entry in limited:
            metrics = evaluate_material(context.sample, entry.material, spec)
            entry.physics = {t: float(getattr(metrics, t)) for t in targets}
    if len(wanted) > len(limited):
        warnings.append(f"physics limited to {PHYSICS_LIMIT_PER_REQUEST} evaluations per request; "
                        f"{len(wanted) - len(limited)} point(s) have no trusted result")

    predictions = []
    for entry in entries:
        if entry.material is None:
            source = "none"
        elif request.mode == "physics":
            source = "physics" if entry.physics is not None else "none"
        elif trusted(entry):
            source = "surrogate"
        elif entry.physics is not None:
            source = "physics"
        else:
            source = "none"
        message = entry.message
        if source == "none" and entry.material is not None and message is None:
            message = "surrogate not trusted for this point and no physics evaluation was run"
        exposed_surrogate = (
            entry.surrogate
            if (source == "surrogate" or request.mode == "both")
            else None
        )
        predictions.append(MaterialPrediction(
            parameters=entry.parameters, valid=entry.material is not None,
            within_domain=entry.material is not None and not entry.violations,
            out_of_domain_features=entry.violations, source=source,
            surrogate=exposed_surrogate, physics=entry.physics, message=message,
            material_distance=entry.material_distance,
        ))

    return SurrogatePredictResponse(
        model_id=model_id, model_name=model_name, accepted=accepted, stale=stale,
        city_id=request.city_id, sample_date=request.sample_date,
        city_in_training=request.city_id in bundle["training_cities"],
        start_time_local=weather.requested_start_time, duration_minutes=spec.duration_minutes,
        weather_features={k: (None if math.isnan(v) else round(v, 4)) for k, v in context.weather_values.items()},
        weather_payload_sha256=weather.source.payload_sha256,
        predictions=predictions, physics_evaluations=len(limited),
        physics_limit=PHYSICS_LIMIT_PER_REQUEST,
        elapsed_ms=round((perf_counter() - started) * 1000.0, 2), warnings=warnings,
        target_mode=bundle_target_mode(bundle), context_simulations=context_runs,
        context_distance=None if context_distance is None else round(context_distance, 4),
        context_distance_threshold=None if domain is None else round(domain.threshold, 4),
        material_distance_threshold=None if mat_domain is None else round(mat_domain.threshold, 4),
        temporal_status=temporal_status_value,
        scenario_overridden=overridden,
    )


async def run_prediction(session: Session, request: SurrogatePredictRequest) -> SurrogatePredictResponse:
    started = perf_counter()
    model = await anyio.to_thread.run_sync(resolve_model, session, request.model_id)
    training_years, validated = model_temporal(model, "prediction")
    status = temporal_status(request.sample_date.year, training_years, validated)
    bundle = await anyio.to_thread.run_sync(load_bundle, model.artifact_path, model.artifact_sha256)
    raw_spec = bundle_spec(bundle)
    spec, _ = apply_scenario_override(raw_spec, request.scenario_override)
    city = get_city(request.city_id)
    pad = padding_hours_for(spec.environment_assumptions)
    pad_kwargs = {"padding_hours": pad} if pad != 1 else {}
    weather = await get_historical_weather(
        city=city,
        start_time_local=datetime.combine(request.sample_date, time(spec.local_start_hour)),
        duration_minutes=spec.duration_minutes,
        **pad_kwargs,
        **weather_request_options(spec.environment_assumptions),
    )
    model_id, model_name, accepted = model.id, model.name, model.accepted
    return await anyio.to_thread.run_sync(lambda: predict_from_weather(
        bundle=bundle, model_id=model_id, model_name=model_name, accepted=accepted,
        request=request.model_copy(update={"city_id": city.id}), weather=weather, started=started,
        temporal_status_value=status, training_years=training_years, spec=spec,
    ))