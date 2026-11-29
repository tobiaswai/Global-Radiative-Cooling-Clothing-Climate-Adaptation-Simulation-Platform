from types import SimpleNamespace

import numpy as np
import pytest

from app.schemas.surrogate import RankingMetrics, SplitReport, SurrogateTrainingCreate, TargetMetrics
from app.services.surrogate.context import current_fingerprint
from app.services.surrogate.jobs import model_accepted_uses, model_is_usable
from app.services.surrogate.training import acceptance_checks, accepted_uses, ranking_metrics, train_and_validate
from app.services.two_node import MODEL_VERSION
from tests.test_surrogate_core import fast_training, make_spec, synthetic_frame

TARGET = "mean_skin_cooling_c"


def metric(mae: float, coverage: float = 0.85) -> TargetMetrics:
    return TargetMetrics(target=TARGET, count=10, mae=mae, rmse=mae, r2=None,
                         interval_coverage=coverage, mean_interval_width=0.1)


def split(**overrides) -> SplitReport:
    values = dict(split="leave_one_city", fold_count=4, metrics=[metric(0.3)], group_mae={},
                  in_domain_share=0.8, in_domain_metrics=[metric(0.04)],
                  ranking=[RankingMetrics(target=TARGET, day_count=10, median_spearman=0.95,
                                          mean_top1_regret=0.02, p90_top1_regret=0.04)])
    values.update(overrides)
    return SplitReport(**values)


TRAINING = SurrogateTrainingCreate(dataset_id="d", targets=[TARGET])


@pytest.mark.unit
def test_ranking_metrics_perfect_and_reversed():
    days = np.array(["d1"] * 10 + ["d2"] * 10 + ["flat"] * 10)
    y = np.concatenate([np.arange(10.0), np.arange(10.0), np.zeros(10)])
    perfect = ranking_metrics(TARGET, days, y, y)
    reversed_ = ranking_metrics(TARGET, days, y, -y)
    assert perfect.day_count == 2  # the constant day is skipped
    assert perfect.median_spearman == pytest.approx(1.0) and perfect.mean_top1_regret == 0.0
    assert reversed_.median_spearman == pytest.approx(-1.0) and reversed_.mean_top1_regret == pytest.approx(9.0)
    assert ranking_metrics("peak_core_temperature_c", days, y, -y).mean_top1_regret == pytest.approx(9.0)


@pytest.mark.unit
def test_in_domain_basis_accepts_what_all_rows_reject():
    assert accepted_uses(acceptance_checks([split()], TRAINING)) == ["prediction", "ranking"]
    all_rows = TRAINING.model_copy(update={"acceptance_basis": "all"})
    assert accepted_uses(acceptance_checks([split()], all_rows)) == ["ranking"]


@pytest.mark.unit
def test_low_in_domain_share_rejects_every_use():
    assert accepted_uses(acceptance_checks([split(in_domain_share=0.3)], TRAINING)) == []


@pytest.mark.unit
def test_ranking_needs_small_regret_and_coverage():
    bad_regret = split(ranking=[RankingMetrics(target=TARGET, day_count=10, median_spearman=0.95,
                                               mean_top1_regret=0.2, p90_top1_regret=0.3)])
    assert "ranking" not in accepted_uses(acceptance_checks([bad_regret], TRAINING))
    low_coverage = split(in_domain_metrics=[metric(0.04, coverage=0.5)])
    assert accepted_uses(acceptance_checks([low_coverage], TRAINING)) == []


@pytest.mark.unit
def test_training_reports_domain_and_ranking(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec, fast_training(validation_splits=["leave_one_city"]))
    report = outcome.report.splits[0]
    assert report.in_domain_share is not None and 0.0 < report.in_domain_share <= 1.0
    assert set(report.group_in_domain_share) == {"a", "b", "c", "d"}
    assert report.ranking and report.ranking[0].median_spearman > 0.9
    assert "ranking" in outcome.report.accepted_uses
    assert outcome.context_domain is not None


@pytest.mark.unit
def test_model_uses(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)

    def model(**overrides):
        values = dict(status="completed", accepted=False, accepted_uses=None, bundle_format=4,
                      model_version=MODEL_VERSION, parameter_fingerprint=current_fingerprint(spec),
                      spec_json=spec.model_dump(mode="json"))
        values.update(overrides)
        return SimpleNamespace(**values)

    assert model_accepted_uses(model(accepted=True)) == ["prediction"]
    ranking_only = model(accepted_uses=["ranking"])
    assert model_is_usable(ranking_only, "ranking") and not model_is_usable(ranking_only, "prediction")
    assert model_is_usable(model(accepted=True), "ranking")
    assert not model_is_usable(model(accepted_uses=["ranking"], model_version="0.0.0"))