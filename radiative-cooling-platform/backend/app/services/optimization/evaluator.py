"""Prepared samples and the pure evaluate(x) used by every search algorithm.

Preparation happens once: weather is fetched and sliced, interpolators are
built, and the control garment is simulated once per sample day. Afterwards
evaluate(x) only integrates the candidate garment.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timedelta

from app.core.cities import get_city
from app.schemas.assumption_variant import AssumptionVariant, resolve_variant_context
from app.schemas.optimization import EvaluationMetrics, OptimizationCreate
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import MaterialInput, PersonInput, ScenarioResult
from app.services.annual_sampling import build_weighted_sample_days
from app.services.climate_adaptation import get_next_month_start
from app.services.optimization.metrics import aggregate_city_metrics, compute_metrics
from app.services.optimization.variables import candidate_material, variable_value
from app.services.two_node import simulate_material_with_interpolator
from app.services.weather import get_historical_weather_range, slice_weather_time_series
from app.services.weather_interpolation import WeatherInterpolator
from app.services.weather_quality import WeatherDataError
from app.services.environment_model import padding_hours_for, weather_request_options

CACHE_DECIMALS = 6


@dataclass(frozen=True)
class PreparedSample:
    start_time_local: datetime
    weight_days: int
    interpolator: WeatherInterpolator
    control: ScenarioResult
    city_id: str = ""
    variant_key: str = ""
    person: PersonInput | None = None


@dataclass
class PreparationReport:
    samples: list[PreparedSample]
    skipped: list[dict] = field(default_factory=list)
    weather_payload_sha256: dict[str, str | None] = field(default_factory=dict)

@dataclass(frozen=True)
class SampleWindowSpec:
    """Everything prepare_samples reads; OptimizationCreate satisfies it as well."""

    city_id: str
    year: int
    months: tuple[int, ...]
    sample_days_per_month: int
    local_start_hour: int
    duration_minutes: int
    output_interval_minutes: int
    person: PersonInput
    control_material: MaterialInput
    environment_assumptions: EnvironmentAssumptions
    year_months: tuple[tuple[int, int], ...] = ()

async def prepare_samples(
    request: OptimizationCreate | SampleWindowSpec,
    *,
    progress: Callable[[int, str], None] | None = None,
    require_samples: bool = True,
) -> PreparationReport:
    city_ids: tuple[str, ...] = (
        request.effective_city_ids
        if hasattr(request, "effective_city_ids")
        else (request.city_id,)
    )
    window_year_months: tuple[tuple[int, int], ...] = (
        tuple(getattr(request, "year_months", ()) or ())
        or tuple((request.year, m) for m in request.months)
    )
    variants: tuple[AssumptionVariant | None, ...] = tuple(
        getattr(request, "assumption_variants", None) or (None,)
    )
    multi_city = len(city_ids) > 1
    multi_variant = variants != (None,)
    total_chunks = max(1, len(variants) * len(city_ids) * len(window_year_months))
    report = PreparationReport(samples=[])
    chunk_index = 0

    for variant in variants:
        if variant is not None:
            v_assumptions, v_person = resolve_variant_context(
                request.environment_assumptions,
                request.person,
                variant,
            )
            v_key = variant.key
        else:
            v_assumptions = request.environment_assumptions
            v_person = request.person
            v_key = ""

        for cid in city_ids:
            city = get_city(cid)
            for month_year, month in window_year_months:
                if progress:
                    parts = ["preparing"]
                    if multi_variant:
                        parts.append(v_key)
                    if multi_city:
                        parts.append(cid)
                    parts.append(f"{month_year}-{month:02d}")
                    progress(1 + round(18 * chunk_index / total_chunks), "_".join(parts))
                chunk_index += 1

                month_start = datetime(month_year, month, 1)
                prefetch_end = get_next_month_start(year=month_year, month=month) + timedelta(
                    hours=request.local_start_hour, minutes=request.duration_minutes
                )
                pad_hours = padding_hours_for(v_assumptions)
                month_weather = await get_historical_weather_range(
                    city=city, start_time_local=month_start, end_time_local=prefetch_end,
                    padding_hours=pad_hours, require_window_coverage=False,
                    **weather_request_options(v_assumptions),
                )
                if multi_variant and multi_city:
                    sha_key = f"{v_key}:{cid}-{month:02d}"
                elif multi_variant:
                    sha_key = f"{v_key}-{month:02d}"
                elif multi_city:
                    sha_key = f"{cid}-{month:02d}"
                else:
                    sha_key = f"{month:02d}"
                report.weather_payload_sha256[sha_key] = month_weather.source.payload_sha256

                days_in_month = (get_next_month_start(year=month_year, month=month) - month_start).days
                for day, weight in build_weighted_sample_days(
                    days_in_month=days_in_month, sample_count=request.sample_days_per_month
                ):
                    start = datetime(month_year, month, day, request.local_start_hour)
                    try:
                        gap_kwargs = (
                            {"max_gap_fill_steps": v_assumptions.weather_gap_fill_hours}
                            if v_assumptions.weather_gap_fill_hours > 0
                            else {}
                        )
                        sliced = slice_weather_time_series(
                            weather=month_weather, start_time_local=start,
                            duration_minutes=request.duration_minutes, padding_hours=pad_hours,
                            **gap_kwargs,
                        )
                        interpolator = WeatherInterpolator.from_series(
                            sliced, assumptions=v_assumptions
                        )
                        control = simulate_material_with_interpolator(
                            request.duration_minutes, request.output_interval_minutes,
                            interpolator, v_person, request.control_material,
                        )
                    except WeatherDataError as error:
                        skipped_entry = {
                            "sample_date_local": start.isoformat(),
                            "reason_code": error.code,
                            "message": str(error)[:500],
                        }
                        if multi_city:
                            skipped_entry["city_id"] = cid
                        if multi_variant:
                            skipped_entry["variant_key"] = v_key
                        report.skipped.append(skipped_entry)
                        continue

                    report.samples.append(
                        PreparedSample(
                            start,
                            weight,
                            interpolator,
                            control,
                            city_id=cid,
                            variant_key=v_key,
                            person=v_person if multi_variant else None,
                        )
                    )

    if require_samples and not report.samples:
        raise RuntimeError("No usable sample day: every sample failed weather validation")

    return report


class MaterialEvaluator:
    """evaluate(x) -> metrics. Deterministic, memoised on x rounded to 1e-6."""

    def __init__(
        self,
        request: OptimizationCreate,
        samples: Sequence[PreparedSample],
        *,
        on_evaluation: Callable[[int], None] | None = None,
    ) -> None:
        if not samples:
            raise ValueError("MaterialEvaluator requires at least one prepared sample")
        self.request = request
        self.samples = list(samples)
        self.names: tuple[str, ...] = tuple(v.name for v in request.variables)
        self.on_evaluation = on_evaluation
        self.evaluation_count = 0
        self.simulation_count = 0
        self._cache: dict[tuple[float, ...], EvaluationMetrics | None] = {}
        self._city_cache: dict[tuple[float, ...], dict[str, EvaluationMetrics] | None] = {}
        self._variant_cache: dict[tuple[float, ...], dict[str, EvaluationMetrics] | None] = {}

    # --- vector <-> parameters -------------------------------------------
    def key(self, x: Sequence[float]) -> tuple[float, ...]:
        return tuple(round(float(v), CACHE_DECIMALS) for v in x)

    def parameters(self, x: Sequence[float]) -> dict[str, float]:
        return {name: float(value) for name, value in zip(self.names, x, strict=True)}

    def vector(self, parameters: dict[str, float]) -> list[float]:
        return [float(parameters[name]) for name in self.names]

    def base_parameters(self) -> dict[str, float]:
        return {name: variable_value(self.request.base_material, name) for name in self.names}

    def material_for(self, parameters: dict[str, float]) -> MaterialInput | None:
        """Validated candidate, or None when it is physically impossible."""
        try:
            return candidate_material(self.request.base_material, parameters)
        except ValueError:  # pydantic.ValidationError is a ValueError
            return None

    # --- evaluation -------------------------------------------------------
    def evaluate(self, x: Sequence[float]) -> EvaluationMetrics | None:
        key = self.key(x)
        if key in self._cache:
            return self._cache[key]

        material = self.material_for(self.parameters(key))
        if material is None:
            self._cache[key] = None
            return None

        request = self.request
        city_ids = request.effective_city_ids
        multi_city = len(city_ids) > 1
        variants = request.assumption_variants or []
        multi_variant = len(variants) > 0
        pairs = []
        by_city_pairs: dict[str, list] = {cid: [] for cid in city_ids}
        by_variant_city_pairs: dict[str, dict[str, list]] = (
            {v.key: {cid: [] for cid in city_ids} for v in variants}
            if multi_variant
            else {}
        )

        for sample in self.samples:
            sample_person = sample.person or request.person
            candidate = simulate_material_with_interpolator(
                request.duration_minutes, request.output_interval_minutes,
                sample.interpolator, sample_person, material,
            )
            pair = (sample.weight_days, sample.control, candidate)
            pairs.append(pair)
            cid = sample.city_id or request.city_id
            if multi_variant:
                v_key = sample.variant_key or variants[0].key
                by_variant_city_pairs.setdefault(v_key, {}).setdefault(cid, []).append(pair)
            elif multi_city:
                by_city_pairs.setdefault(cid, []).append(pair)

        def _score_pairs(p_list: list) -> EvaluationMetrics:
            return compute_metrics(
                p_list,
                skin_threshold_c=request.skin_threshold_c,
                core_threshold_c=request.core_threshold_c,
                comfort_band_lower_set_c=request.comfort_band_lower_set_c,
                comfort_band_upper_set_c=request.comfort_band_upper_set_c,
            )

        if multi_variant:
            per_variant: dict[str, EvaluationMetrics] = {}
            per_city_across_variants: dict[str, dict[str, EvaluationMetrics]] = {cid: {} for cid in city_ids}
            for v in variants:
                vc_map = {
                    cid: _score_pairs(c_pairs)
                    for cid, c_pairs in by_variant_city_pairs.get(v.key, {}).items()
                    if c_pairs
                }
                if vc_map:
                    per_variant[v.key] = (
                        aggregate_city_metrics(vc_map, mode=request.city_aggregation)
                        if len(vc_map) > 1
                        else next(iter(vc_map.values()))
                    )
                    for cid, m_val in vc_map.items():
                        per_city_across_variants.setdefault(cid, {})[v.key] = m_val

            metrics = aggregate_city_metrics(per_variant, mode=request.assumption_aggregation)
            self._variant_cache[key] = per_variant
            if multi_city:
                self._city_cache[key] = {
                    cid: aggregate_city_metrics(v_map, mode=request.assumption_aggregation)
                    for cid, v_map in per_city_across_variants.items()
                    if v_map
                }
            else:
                self._city_cache[key] = None
        elif multi_city:
            per_city = {
                cid: _score_pairs(c_pairs)
                for cid, c_pairs in by_city_pairs.items()
                if c_pairs
            }
            metrics = aggregate_city_metrics(per_city, mode=request.city_aggregation)
            self._city_cache[key] = per_city
            self._variant_cache[key] = None
        else:
            metrics = _score_pairs(pairs)
            self._city_cache[key] = None
            self._variant_cache[key] = None

        self._cache[key] = metrics
        self.evaluation_count += 1
        self.simulation_count += len(self.samples)

        if self.on_evaluation is not None:
            self.on_evaluation(self.evaluation_count)  # may raise (cancel / lease lost)

        return metrics

    def per_city_metrics(self, parameters: dict[str, float]) -> dict[str, EvaluationMetrics] | None:
        key = self.key(self.vector(parameters))
        return self._city_cache.get(key)

    def per_variant_metrics(self, parameters: dict[str, float]) -> dict[str, EvaluationMetrics] | None:
        key = self.key(self.vector(parameters))
        return self._variant_cache.get(key)

    def cached_points(self) -> list[tuple[dict[str, float], EvaluationMetrics]]:
        """Every successfully evaluated point (parameters rounded to the cache key)."""
        return [
            (self.parameters(key), metrics)
            for key, metrics in self._cache.items()
            if metrics is not None
        ]