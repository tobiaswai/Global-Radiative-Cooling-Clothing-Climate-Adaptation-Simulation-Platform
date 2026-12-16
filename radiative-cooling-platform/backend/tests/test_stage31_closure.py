"""Stage 31 (ADR 0031): Warm-start simplex/worst_case parity & model domain reporting tests."""

from __future__ import annotations

from datetime import datetime, timezone

import numpy as np
import pandas as pd
import pytest

from app.models.surrogate import SurrogateModel
from app.schemas.optimization import (
    DecisionVariable,
    MetricConstraint,
    OptimizationCreate,
    OptimizationObjective,
    RequirementMapSpec,
)
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.warm_start import build_warm_start, compatibility_issues
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.jobs import model_to_detail
from app.services.surrogate.model_export import export_model_validation_csv
from app.services.surrogate.report import render_validation_report
from app.services.surrogate.training import build_bundle, train_and_validate
from app.services.two_node import MODEL_VERSION, simulate_material_with_interpolator
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_stage30_closure import EIGHT_DIM_VARIABLES, _make_8d_synthetic_frame
from tests.test_surrogate_core import fast_training, make_spec


@pytest.mark.unit
def test_eight_dim_warm_start_uses_optical_simplex_and_supports_multicity_worst_case(
    hourly_weather, person, control_material, rc_material
):
    selective_base = rc_material.model_copy(
        update={
            "infrared_emissivity": 0.945,
            "infrared_emissivity_window": 0.945,
            "infrared_emissivity_ground_facing": 0.945,
        }
    )
    spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=64,
        sampling_strategy="sobol_simplex",
    )
    targets = ["mean_skin_cooling_c", "mean_set_cooling_c", "peak_set_temperature_c"]
    training = fast_training(
        targets=targets,
        mae_thresholds={
            "mean_skin_cooling_c": 0.2,
            "mean_set_cooling_c": 0.3,
            "peak_set_temperature_c": 0.5,
        },
        validation_splits=[],
    )
    frame = _make_8d_synthetic_frame(spec)
    outcome = train_and_validate(frame, spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m_s31", dataset_id="d_s31")
    bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    bundle["context_domain"] = None

    request = OptimizationCreate(
        name="8D multi-city worst-case warm start",
        city_id="dubai",
        city_ids=["dubai", "guangzhou"],
        city_aggregation="worst_case",
        year=2023,
        months=[7],
        local_start_hour=spec.local_start_hour,
        duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes,
        skin_threshold_c=spec.skin_threshold_c,
        core_threshold_c=spec.core_threshold_c,
        person=person,
        control_material=control_material,
        base_material=selective_base,
        environment_assumptions=LEGACY,
        variables=EIGHT_DIM_VARIABLES,
        objective=OptimizationObjective(metric="mean_set_cooling_c", sense="maximize"),
        constraints=[MetricConstraint(metric="peak_set_temperature_c", operator="<=", threshold=44.0)],
        requirement_map=RequirementMapSpec(
            x_variable="solar_reflectance",
            y_variable="infrared_emissivity_window",
        ),
        initialization="surrogate",
        surrogate_model_id="m_s31",
        surrogate_candidate_count=64,
    )

    # Multi-city worst_case is now compatible with surrogate warm-start and surrogate-assisted search
    assert compatibility_issues(spec, targets, request) == []

    interp = WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY)
    ctrl = simulate_material_with_interpolator(
        spec.duration_minutes, spec.output_interval_minutes, interp, person, control_material
    )
    s_dubai = PreparedSample(hourly_weather.requested_start_time, 10, interp, ctrl, city_id="dubai")
    s_gz = PreparedSample(hourly_weather.requested_start_time, 20, interp, ctrl, city_id="guangzhou")

    evaluator = MaterialEvaluator(request, [s_dubai, s_gz])
    warm = build_warm_start(request, evaluator, [s_dubai, s_gz], bundle, "m_s31")

    assert warm.population is not None
    assert warm.report["strategy"] == "surrogate"
    # Optical-simplex scaling yields 64/64 valid 8D candidates (vs ~15/64 in hypercube)
    assert warm.report["candidates_scored"] == 64
    assert warm.report["valid_candidates"] == 64
    assert warm.report["in_domain_samples"] == 2


@pytest.mark.unit
def test_model_detail_report_and_csv_export_expose_sampling_strategy_and_material_domain(
    client, db_session, person, control_material, rc_material
):
    selective_base = rc_material.model_copy(update={"infrared_emissivity_window": 0.95})
    spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=64,
        sampling_strategy="sobol_simplex",
    )
    training = fast_training(validation_splits=["grouped_kfold"])
    outcome = train_and_validate(_make_8d_synthetic_frame(spec), spec, training)
    assert outcome.report.material_domain_threshold is not None
    assert len(outcome.report.material_domain_columns) == 8

    now = datetime.now(timezone.utc)
    orm_model = SurrogateModel(
        name="S31 Report Check",
        dataset_id=None,
        status="completed",
        accepted=outcome.report.passed,
        accepted_uses=list(outcome.report.accepted_uses),
        training_spec_json=training.model_dump(mode="json"),
        spec_json=spec.model_dump(mode="json"),
        targets_json=list(training.targets),
        report_json=outcome.report.model_dump(mode="json"),
        context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec),
        bundle_format=5,
        created_at=now,
        updated_at=now,
        completed_at=now,
    )
    db_session.add(orm_model)
    db_session.flush()

    detail = model_to_detail(orm_model)
    assert detail.sampling_strategy == "sobol_simplex"

    md = render_validation_report(
        name=detail.name,
        model_id=detail.id,
        dataset_id=detail.dataset_id,
        report=outcome.report,
        training=training,
        sampling_strategy=detail.sampling_strategy,
    )
    assert "Dataset sampling strategy: `sobol_simplex`" in md
    assert "material simplex radius" in md

    csv_text = export_model_validation_csv(detail)
    assert "domain_metadata" in csv_text
    assert "sampling=sobol_simplex" in csv_text
    assert "material_domain" in csv_text

    resp_md = client.get(f"/api/v1/surrogate/models/{orm_model.id}/report.md")
    assert resp_md.status_code == 200
    assert "sobol_simplex" in resp_md.text
    assert "material simplex radius" in resp_md.text
