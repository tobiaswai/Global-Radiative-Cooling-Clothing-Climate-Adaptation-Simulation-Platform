"""Constants duplicated in the frontend must equal the backend values."""

import re
from pathlib import Path

import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.services.model_parameters import get_parameter_value

FRONTEND = Path(__file__).resolve().parents[2] / "frontend" / "src" / "lib"


def _read(name: str) -> str:
    path = FRONTEND / name
    if not path.exists():
        pytest.skip("frontend sources not available")
    return path.read_text(encoding="utf-8")


@pytest.mark.unit
def test_planck_constants_match_registry():
    text = _read("planck.ts")
    expected = {
        "SECOND_RADIATION_CONSTANT": get_parameter_value("second_radiation_constant"),
        "WINDOW_LOWER_UM": get_parameter_value("atmospheric_window_lower_um"),
        "WINDOW_UPPER_UM": get_parameter_value("atmospheric_window_upper_um"),
        "EMISSIVITY_REFERENCE_K": get_parameter_value("emissivity_reference_temperature"),
    }
    for name, value in expected.items():
        match = re.search(rf"export const {name} = ([0-9.]+)", text)
        assert match, name
        assert float(match.group(1)) == pytest.approx(value), name


@pytest.mark.unit
def test_environment_defaults_match_schema():
    text = _read("environment-assumptions.ts")
    block = re.search(r"DEFAULT_ENVIRONMENT_ASSUMPTIONS[^=]*=\s*\{(.*?)\};", text, flags=re.S)
    assert block, "DEFAULT_ENVIRONMENT_ASSUMPTIONS block not found"
    pairs = dict(re.findall(r"^\s*(\w+):\s*\"?([\w.]+)\"?,?\s*$", block.group(1), flags=re.M))
    for key, value in EnvironmentAssumptions().model_dump().items():
        assert key in pairs, f"{key} missing in DEFAULT_ENVIRONMENT_ASSUMPTIONS"
        if isinstance(value, (int, float)):
            assert float(pairs[key]) == pytest.approx(value), key
        else:
            assert pairs[key] == value, key


@pytest.mark.unit
def test_environment_presets_are_mirrored():
    from app.schemas.environment import ENVIRONMENT_PRESETS
    text = _read("environment-assumptions.ts")
    for name in ENVIRONMENT_PRESETS:
        assert re.search(rf"\b{name}\b", text), f"preset {name} missing in frontend"
        
@pytest.mark.unit
def test_activity_presets_are_mirrored():
    from app.schemas.activity import ACTIVITY_PRESETS
    text = _read("activity-presets.ts")
    for name, preset in ACTIVITY_PRESETS.items():
        match = re.search(rf"{name}:\s*\{{[^}}]*met:\s*([0-9.]+),\s*walking_speed_m_s:\s*([0-9.]+)", text)
        assert match, name
        assert float(match.group(1)) == pytest.approx(preset.met)
        assert float(match.group(2)) == pytest.approx(preset.walking_speed_m_s)


@pytest.mark.unit
def test_temporal_statuses_are_mirrored():
    from typing import get_args

    from app.schemas.surrogate import TemporalStatus

    text = _read("temporal.ts")
    for status in get_args(TemporalStatus):
        assert re.search(rf"\b{status}:", text), f"temporal status {status} missing in frontend"


@pytest.mark.unit
def test_aggregate_training_defaults_are_mirrored():
    from app.schemas.surrogate import SurrogateTrainingCreate

    text = _read("surrogate-training.ts")
    block = re.search(r"AGGREGATE_DEFAULTS[^=]*=\s*\{(.*?)\};", text, flags=re.S)
    assert block, "AGGREGATE_DEFAULTS block not found"
    pairs = dict(re.findall(r"^\s*(\w+):\s*\"?([\w.\-]+)\"?,?\s*$", block.group(1), flags=re.M))
    defaults = SurrogateTrainingCreate(dataset_id="d").model_dump()
    for key in (
        "aggregate_mae_factor",
        "aggregate_minimum_air_temperature_c",
        "aggregate_minimum_solar_radiation_w_m2",
        "aggregate_exposure_match_mode",
    ):
        assert key in pairs, key
        value = defaults[key]
        if value is None:
            assert pairs[key] == "null", key
        elif isinstance(value, str):
            assert pairs[key] == value, key
        else:
            assert float(pairs[key]) == pytest.approx(value), key


@pytest.mark.unit
def test_model_uses_are_mirrored():
    from app.schemas.surrogate import MODEL_USES

    text = _read("screening.ts")
    block = re.search(r"export const MODEL_USES[^=]*=\s*\[(.*?)\]", text, flags=re.S)
    assert block, "MODEL_USES not found"
    assert tuple(re.findall(r'"(\w+)"', block.group(1))) == MODEL_USES


@pytest.mark.unit
def test_regime_feature_set_and_anchor_format_are_mirrored():
    from app.services.surrogate.anchors import ANCHOR_FORMAT_STATE, REGIME_FEATURE_SET

    text = _read("surrogate-training.ts")
    assert f'"{REGIME_FEATURE_SET}"' in text
    match = re.search(r"export const ANCHOR_FORMAT_STATE = (\d+)", text)
    assert match and int(match.group(1)) == ANCHOR_FORMAT_STATE


@pytest.mark.unit
def test_surrogate_assist_defaults_are_mirrored():
    from app.schemas.optimization import SurrogateAssistSpec

    text = _read("surrogate-assist.ts")
    defaults = SurrogateAssistSpec()
    for key, value in defaults.model_dump().items():
        match = re.search(rf"\b{key}:\s*(true|false|[0-9.]+|\"[^\"]+\")", text)
        assert match, f"{key} missing in DEFAULT_SURROGATE_ASSIST"
        rendered = match.group(1)
        if isinstance(value, bool):
            assert rendered == str(value).lower()
        elif isinstance(value, str):
            assert rendered == f'"{value}"'
        else:
            assert float(rendered) == pytest.approx(value)


@pytest.mark.unit
def test_search_modes_strategies_and_stop_reasons_are_mirrored():
    from typing import get_args

    from app.schemas.optimization import SearchMode, SearchStrategy
    from app.services.optimization.surrogate_assist import STOP_REASONS

    text = _read("surrogate-assist.ts")
    for value in (*get_args(SearchMode), *get_args(SearchStrategy)):
        assert re.search(rf"\b{value}:", text), f"{value} missing in frontend labels"
    block = re.search(r"export const STOP_REASONS = \[(.*?)\]", text, flags=re.S)
    assert block, "STOP_REASONS not found"
    assert tuple(re.findall(r'"(\w+)"', block.group(1))) == STOP_REASONS

@pytest.mark.unit
def test_weather_sources_are_mirrored():
    """Stage 22 (ADR 0022): source ids and default in lib/weather-sources.ts."""
    from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WEATHER_SOURCE_IDS

    text = _read("weather-sources.ts")
    ids = re.search(r"WEATHER_SOURCE_IDS[^=]*=\s*\[(.*?)\]", text, flags=re.S)
    assert ids, "WEATHER_SOURCE_IDS not found"
    assert re.findall(r'"([a-z0-9_]+)"', ids.group(1)) == list(WEATHER_SOURCE_IDS)
    default = re.search(r'DEFAULT_WEATHER_SOURCE[^=]*=\s*"([a-z0-9_]+)"', text)
    assert default and default.group(1) == DEFAULT_WEATHER_SOURCE


@pytest.mark.unit
def test_simulation_comparison_and_solar_spectrum_constants_are_mirrored():
    """Stage 23 (ADR 0023): simulation comparison metrics, bounds, and solar spectrum gates."""
    from app.schemas.simulation_comparison import (
        DEFAULT_CORE_THRESHOLD_C,
        DEFAULT_SKIN_THRESHOLD_C,
        MAX_COMPARED_SIMULATIONS,
        MIN_COMPARED_SIMULATIONS,
        SIMULATION_COMPARISON_METRICS,
    )
    from app.services.solar_spectrum import (
        MINIMUM_SOLAR_COVERAGE,
        SOLAR_LOWER_UM,
        SOLAR_UPPER_UM,
    )

    text = _read("simulation-comparison.ts")
    block = re.search(r"export const SIMULATION_COMPARISON_METRICS\s*=\s*\[(.*?)\]", text, flags=re.S)
    assert block, "SIMULATION_COMPARISON_METRICS not found"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', block.group(1))) == SIMULATION_COMPARISON_METRICS

    expected_numbers = {
        "DEFAULT_SKIN_THRESHOLD_C": DEFAULT_SKIN_THRESHOLD_C,
        "DEFAULT_CORE_THRESHOLD_C": DEFAULT_CORE_THRESHOLD_C,
        "MIN_COMPARED_SIMULATIONS": MIN_COMPARED_SIMULATIONS,
        "MAX_COMPARED_SIMULATIONS": MAX_COMPARED_SIMULATIONS,
        "SOLAR_LOWER_UM": SOLAR_LOWER_UM,
        "SOLAR_UPPER_UM": SOLAR_UPPER_UM,
        "MINIMUM_SOLAR_COVERAGE": MINIMUM_SOLAR_COVERAGE,
    }
    for name, expected in expected_numbers.items():
        match = re.search(rf"export const {name} = ([0-9.]+)", text)
        assert match, f"{name} missing in simulation-comparison.ts"
        assert float(match.group(1)) == pytest.approx(expected), name


@pytest.mark.unit
def test_stage24_optional_timeseries_keys_and_channels_are_mirrored():
    """Stage 24 (ADR 0024): comfort & exceedance fields mirrored in time-series.ts and simulation-comparison.ts."""
    ts_text = _read("time-series.ts")
    for key in (
        "set_temperature_c",
        "thermal_sensation",
        "thermal_discomfort",
        "cumulative_skin_excess_degree_hours",
        "cumulative_core_excess_degree_hours",
    ):
        assert f'"{key}"' in ts_text, f"{key} missing in time-series.ts"

    comp_text = _read("simulation-comparison.ts")
    for channel in (
        "rc_set_temperature_c",
        "rc_thermal_sensation",
        "rc_cumulative_skin_excess_degree_hours",
    ):
        assert f'"{channel}"' in comp_text, f"{channel} missing in simulation-comparison.ts"


@pytest.mark.unit
def test_stage25_regressor_types_and_canonical_cities_are_mirrored():
    """Stage 25 (ADR 0025): regressor types and four canonical climate cities."""
    from app.core.cities import CITIES
    from app.schemas.surrogate import DEFAULT_REGRESSOR_TYPE, REGRESSOR_TYPES
    from app.services.environment_model import barometric_pressure_pa

    train_text = _read("surrogate-training.ts")
    block = re.search(r"REGRESSOR_TYPES[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert block, "REGRESSOR_TYPES not found"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', block.group(1))) == REGRESSOR_TYPES
    default = re.search(r'DEFAULT_REGRESSOR_TYPE[^=]*=\s*"([a-z0-9_]+)"', train_text)
    assert default and default.group(1) == DEFAULT_REGRESSOR_TYPE

    cases_text = _read("canonical-cases.ts")
    cities_block = re.search(r"FOUR_TYPICAL_CLIMATE_CITIES\s*=\s*\[(.*?)\]", cases_text, flags=re.S)
    assert cities_block, "FOUR_TYPICAL_CLIMATE_CITIES not found"
    mirrored_cities = re.findall(r'"([a-z0-9\-]+)"', cities_block.group(1))
    assert mirrored_cities == ["guangzhou", "singapore", "dubai", "lhasa"]
    for cid in mirrored_cities:
        assert cid in CITIES

    lhasa_p = round(barometric_pressure_pa(CITIES["lhasa"].elevation_m), 2)
    assert str(lhasa_p) in cases_text


@pytest.mark.unit
def test_stage26_sky_methods_and_altitude_threshold_are_mirrored():
    """Stage 26 (ADR 0026): reanalysis_longwave sky method and high-altitude assist threshold."""
    from typing import get_args

    from app.schemas.environment import SkyTemperatureMethod
    from app.services.surrogate.inference import PHYSICS_LIMIT_PER_REQUEST

    assert PHYSICS_LIMIT_PER_REQUEST >= 64

    types_path = FRONTEND.parent / "types" / "simulation.ts"
    fields_path = FRONTEND.parent / "components" / "simulation" / "environment-assumptions-fields.tsx"
    if not types_path.exists() or not fields_path.exists():
        pytest.skip("frontend sources not available")

    types_text = types_path.read_text(encoding="utf-8")
    fields_text = fields_path.read_text(encoding="utf-8")
    for method in get_args(SkyTemperatureMethod):
        assert f'"{method}"' in types_text, f"{method} missing in types/simulation.ts"
        assert f'"{method}"' in fields_text, f"{method} missing in environment-assumptions-fields.tsx"

    cases_text = _read("canonical-cases.ts")
    match = re.search(r"export const HIGH_ALTITUDE_PRESSURE_THRESHOLD_M = ([0-9.]+)", cases_text)
    assert match and float(match.group(1)) == pytest.approx(1000.0)


@pytest.mark.unit
def test_stage27_point_loss_weather_limits_and_robustness_presets_are_mirrored():
    """Stage 27 (ADR 0027): point_loss, atlas core targets, 1-year weather limit, and robustness presets."""
    from app.schemas.robustness import VARIANT_PRESETS
    from app.schemas.surrogate import ATLAS_CORE_TARGETS, DEFAULT_POINT_LOSS, POINT_LOSSES
    from app.schemas.weather_pipeline import MAX_WEATHER_HISTORY_MINUTES, WEATHER_BEAT_POLL_SECONDS

    assert "ceres-longwave" in VARIANT_PRESETS
    assert "elevation-pressure" in VARIANT_PRESETS

    train_text = _read("surrogate-training.ts")
    losses_block = re.search(r"POINT_LOSSES[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert losses_block, "POINT_LOSSES not found in surrogate-training.ts"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', losses_block.group(1))) == POINT_LOSSES

    default_loss = re.search(r'DEFAULT_POINT_LOSS[^=]*=\s*"([a-z0-9_]+)"', train_text)
    assert default_loss and default_loss.group(1) == DEFAULT_POINT_LOSS

    atlas_targets_block = re.search(r"ATLAS_CORE_TARGETS[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert atlas_targets_block, "ATLAS_CORE_TARGETS not found"
    assert re.findall(r'"([a-z0-9_]+)"', atlas_targets_block.group(1)) == list(ATLAS_CORE_TARGETS)

    weather_types_path = FRONTEND.parent / "types" / "weather.ts"
    weather_types_text = weather_types_path.read_text(encoding="utf-8")
    max_hist = re.search(r"export const MAX_WEATHER_HISTORY_MINUTES = (\d+)", weather_types_text)
    assert max_hist and int(max_hist.group(1)) == MAX_WEATHER_HISTORY_MINUTES
    poll_sec = re.search(r"export const WEATHER_BEAT_POLL_SECONDS = (\d+)", weather_types_text)
    assert poll_sec and int(poll_sec.group(1)) == WEATHER_BEAT_POLL_SECONDS


@pytest.mark.unit
def test_stage28_multicity_set_metrics_comparison_and_physics_switches_are_mirrored():
    """Stage 28 (ADR 0028): 16-run comparison, 366-day weather compare, SET* metrics, and opt-in physics."""
    from app.schemas.robustness import VARIANT_PRESETS
    from app.schemas.simulation_comparison import MAX_COMPARED_SIMULATIONS
    from app.schemas.weather_comparison import MAX_COMPARISON_DAYS

    assert MAX_COMPARED_SIMULATIONS == 16
    assert MAX_COMPARISON_DAYS == 366
    assert "solar-altitude" in VARIANT_PRESETS
    assert "clothing-pumping" in VARIANT_PRESETS

    comp_text = _read("simulation-comparison.ts")
    for ch in ("control_core_temperature_c", "rc_thermal_discomfort"):
        assert f'"{ch}"' in comp_text, f"{ch} missing in simulation-comparison.ts"

    ws_text = _read("weather-sources.ts")
    match = re.search(r"export const COMPARISON_MAX_DAYS = (\d+)", ws_text)
    assert match and int(match.group(1)) == MAX_COMPARISON_DAYS

    opt_text = _read("optimization-labels.ts")
    train_text = _read("surrogate-training.ts")
    for metric in ("mean_set_temperature_c", "peak_set_temperature_c", "mean_set_cooling_c"):
        assert metric in opt_text, f"{metric} missing in optimization-labels.ts"
        assert f'"{metric}"' in train_text, f"{metric} missing in surrogate-training.ts"


@pytest.mark.unit
def test_stage29_peak_set_batch_comparison_and_2d_sweep_limits_are_mirrored():
    """Stage 29 (ADR 0029): peak_set max aggregation, batch comparison SET* label, and 2D sweep bounds."""
    from app.schemas.surrogate import MAX_PREDICTION_MATERIALS
    from app.services.batch_comparison import COMPARISON_METRICS
    from app.services.surrogate.inference import PHYSICS_LIMIT_PER_REQUEST
    from app.services.surrogate.screening import MAX_AGGREGATED

    assert "peak_set_temperature_c" in MAX_AGGREGATED
    assert "annual_average_set_improvement_c" in COMPARISON_METRICS

    labels_text = _read("comparison-labels.ts")
    assert "annual_average_set_improvement_c" in labels_text

    sweep2d_text = _read("sweep-2d.ts")
    fast_res = re.search(r"export const SWEEP_2D_FAST_RESOLUTION = (\d+)", sweep2d_text)
    fallback_res = re.search(r"export const SWEEP_2D_FALLBACK_RESOLUTION = (\d+)", sweep2d_text)
    assert fast_res and (1 + int(fast_res.group(1)) ** 2) <= MAX_PREDICTION_MATERIALS
    assert fallback_res and (1 + int(fallback_res.group(1)) ** 2) <= PHYSICS_LIMIT_PER_REQUEST


@pytest.mark.unit
def test_stage30_sampling_strategies_max_variables_and_paired_overlay_are_mirrored():
    """Stage 30 (ADR 0030): sampling_strategy constants, 8-variable optimization limit, and paired delta overlay."""
    from app.schemas.optimization import MAX_OPTIMIZATION_VARIABLES
    from app.schemas.surrogate import DEFAULT_SAMPLING_STRATEGY, SAMPLING_STRATEGIES

    assert MAX_OPTIMIZATION_VARIABLES == 8
    train_text = _read("surrogate-training.ts")
    strat_block = re.search(r"SAMPLING_STRATEGIES[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert strat_block, "SAMPLING_STRATEGIES not found in surrogate-training.ts"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', strat_block.group(1))) == SAMPLING_STRATEGIES

    default_strat = re.search(r'DEFAULT_SAMPLING_STRATEGY[^=]*=\s*"([a-z0-9_]+)"', train_text)
    assert default_strat and default_strat.group(1) == DEFAULT_SAMPLING_STRATEGY

    opt_types_path = FRONTEND.parent / "types" / "optimization.ts"
    opt_types_text = opt_types_path.read_text(encoding="utf-8")
    max_vars = re.search(r"export const MAX_OPTIMIZATION_VARIABLES = (\d+)", opt_types_text)
    assert max_vars and int(max_vars.group(1)) == MAX_OPTIMIZATION_VARIABLES

    overlay_text = _read("experimental-overlay.ts")
    assert '"paired_delta"' in overlay_text
    assert "buildPairedCoolingSeries" in overlay_text


@pytest.mark.unit
def test_stage32_activity_schedule_and_metrics_are_mirrored():
    """Stage 32 (ADR 0032): schedule templates, comfort band defaults, and 19-metric directions/scales."""
    from typing import get_args

    from app.schemas.activity import SCHEDULE_TEMPLATES
    from app.schemas.optimization import (
        DEFAULT_COMFORT_BAND_LOWER_SET_C,
        DEFAULT_COMFORT_BAND_UPPER_SET_C,
        MAX_AGGREGATED_METRICS,
        METRIC_DIRECTIONS,
        MetricName,
    )
    from app.services.optimization.objective import METRIC_SCALES

    sched_text = _read("activity-schedule.ts")
    for tpl_name, tpl in SCHEDULE_TEMPLATES.items():
        assert re.search(rf"\b{tpl_name}:\s*\{{", sched_text), f"template {tpl_name} missing in frontend"
        assert f"duration_minutes: {tpl.duration_minutes}" in sched_text

    labels_text = _read("optimization-labels.ts")
    low_m = re.search(r"DEFAULT_COMFORT_BAND_LOWER_SET_C\s*=\s*([0-9.]+)", labels_text)
    high_m = re.search(r"DEFAULT_COMFORT_BAND_UPPER_SET_C\s*=\s*([0-9.]+)", labels_text)
    assert low_m and float(low_m.group(1)) == pytest.approx(DEFAULT_COMFORT_BAND_LOWER_SET_C)
    assert high_m and float(high_m.group(1)) == pytest.approx(DEFAULT_COMFORT_BAND_UPPER_SET_C)

    dir_block = re.search(r"METRIC_DIRECTIONS[^=]*=\s*\{(.*?)\};", labels_text, flags=re.S)
    assert dir_block, "METRIC_DIRECTIONS block missing in optimization-labels.ts"
    fe_dirs = dict(re.findall(r'^\s*(\w+):\s*"(minimize|maximize)"', dir_block.group(1), flags=re.M))
    assert fe_dirs == METRIC_DIRECTIONS

    scale_block = re.search(r"METRIC_SCALES[^=]*=\s*\{(.*?)\};", labels_text, flags=re.S)
    assert scale_block, "METRIC_SCALES block missing in optimization-labels.ts"
    fe_scales = {k: float(v) for k, v in re.findall(r"^\s*(\w+):\s*([0-9.]+)", scale_block.group(1), flags=re.M)}
    for m in get_args(MetricName):
        assert fe_scales.get(m) == pytest.approx(METRIC_SCALES[m]), f"scale mismatch for {m}"

    max_block = re.search(r"MAX_AGGREGATED_METRICS[^=]*=\s*new Set[^(]*\(\[(.*?)\]\)", labels_text, flags=re.S)
    assert max_block, "MAX_AGGREGATED_METRICS missing in optimization-labels.ts"
    fe_max = set(re.findall(r'"([a-z0-9_]+)"', max_block.group(1)))
    assert fe_max == set(MAX_AGGREGATED_METRICS)


@pytest.mark.unit
def test_stage33_series_metrics_bounds_and_calibration_fields_are_mirrored():
    """Stage 33 (ADR 0033): multi-year series metrics/bounds, assumption_variants, and aggregate calibration types."""
    from app.schemas.global_batch_series import (
        MAX_SERIES_YEARS,
        MIN_SERIES_YEARS,
        SERIES_METRIC_KEYS,
    )

    gb_types_path = FRONTEND.parent / "types" / "global-batch.ts"
    opt_types_path = FRONTEND.parent / "types" / "optimization.ts"
    surr_types_path = FRONTEND.parent / "types" / "surrogate.ts"
    atlas_types_path = FRONTEND.parent / "types" / "atlas.ts"
    if not gb_types_path.exists():
        pytest.skip("frontend sources not available")

    gb_text = gb_types_path.read_text(encoding="utf-8")
    min_yr = re.search(r"export const MIN_SERIES_YEARS = (\d+)", gb_text)
    max_yr = re.search(r"export const MAX_SERIES_YEARS = (\d+)", gb_text)
    assert min_yr and int(min_yr.group(1)) == MIN_SERIES_YEARS
    assert max_yr and int(max_yr.group(1)) == MAX_SERIES_YEARS

    keys_block = re.search(r"export const SERIES_METRIC_KEYS\s*=\s*\[(.*?)\]", gb_text, flags=re.S)
    assert keys_block, "SERIES_METRIC_KEYS missing in types/global-batch.ts"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', keys_block.group(1))) == SERIES_METRIC_KEYS

    opt_text = opt_types_path.read_text(encoding="utf-8")
    assert "assumption_variants" in opt_text
    assert "per_variant_metrics" in opt_text
    assert "variant_breakdown" in opt_text

    surr_text = surr_types_path.read_text(encoding="utf-8")
    assert "AggregateIntervalCalibration" in surr_text
    assert "aggregate_interval_calibrations" in surr_text
    assert "interval_calibrated" in surr_text

    atlas_text = atlas_types_path.read_text(encoding="utf-8")
    assert "interval_calibrated" in atlas_text


@pytest.mark.unit
def test_stage34_grid_constants_and_environment_refinements_are_mirrored():
    """Stage 34 (ADR 0034): Atlas grid resolutions/bounds, ground_model, and urban_canyon_aspect_ratio."""
    from app.schemas.atlas import ALLOWED_GRID_RESOLUTIONS, MAX_GRID_POINTS
    from app.schemas.robustness import VARIANT_PRESETS

    for preset_key in ("force-restore-ground", "urban-canyon-hw1", "urban-canyon-hw2"):
        assert preset_key in VARIANT_PRESETS

    atlas_types_path = FRONTEND.parent / "types" / "atlas.ts"
    sim_types_path = FRONTEND.parent / "types" / "simulation.ts"
    if not atlas_types_path.exists():
        pytest.skip("frontend sources not available")

    atlas_text = atlas_types_path.read_text(encoding="utf-8")
    max_pts = re.search(r"export const MAX_GRID_POINTS = (\d+)", atlas_text)
    assert max_pts and int(max_pts.group(1)) == MAX_GRID_POINTS

    res_block = re.search(r"export const ALLOWED_GRID_RESOLUTIONS\s*=\s*\[(.*?)\]", atlas_text, flags=re.S)
    assert res_block, "ALLOWED_GRID_RESOLUTIONS missing in types/atlas.ts"
    fe_res = tuple(float(x) for x in re.findall(r"([0-9.]+)", res_block.group(1)))
    assert fe_res == ALLOWED_GRID_RESOLUTIONS

    sim_text = sim_types_path.read_text(encoding="utf-8")
    assert "ground_model" in sim_text
    assert "urban_canyon_aspect_ratio" in sim_text

    env_lib_text = _read("environment-assumptions.ts")
    assert "withGroundModel" in env_lib_text
    assert "withUrbanCanyonAspectRatio" in env_lib_text




