from collections.abc import Callable

from app.core.cities import get_city
from app.schemas.simulation import (
    SimulationSummary,
    WeatherSimulationRequest,
    WeatherSimulationResponse,
)
from app.services.scenario_summary import build_simulation_summary
from app.schemas.weather import (
    WeatherTimeSeries,
)
from app.services.two_node import (
    MODEL_VERSION, simulate_material_with_weather,
)
from app.services.weather import (
    get_historical_weather,
)

from app.services.model_parameters import build_model_metadata

from app.services.environment_model import padding_hours_for, weather_request_options
from app.services.uv_exposure import compute_uv_exposure

MODEL_NAME = "Weather-driven transient two-node prototype"

ProgressCallback = Callable[
    [int, str],
    None,
]

RESULT_WARNING = (
    "This result comes from a weather-driven simplified human thermal "
    "balance prototype. Verification through thermal manikin or human "
    "experiments is still required."
)

def execute_weather_simulation_with_weather(
    *,
    request: WeatherSimulationRequest,
    weather: WeatherTimeSeries,
    city_name: str | None = None,
    progress_callback: ProgressCallback | None = None,
) -> WeatherSimulationResponse:
    def report(progress: int, stage: str) -> None:
        if progress_callback is not None:
            progress_callback(progress, stage)

    if city_name is None:
        city_name = get_city(request.city_id).name

    assumptions = request.environment_assumptions

    report(30, "running_control_simulation")
    control_result = simulate_material_with_weather(
        duration_minutes=request.duration_minutes,
        output_interval_minutes=request.output_interval_minutes,
        weather=weather,
        person=request.person,
        material=request.control_material,
        assumptions=assumptions,
    )

    report(65, "running_radiative_cooling_simulation")
    rc_result = simulate_material_with_weather(
        duration_minutes=request.duration_minutes,
        output_interval_minutes=request.output_interval_minutes,
        weather=weather,
        person=request.person,
        material=request.rc_material,
        assumptions=assumptions,
    )

    report(90, "generating_summary")

    uv_summary = (
        compute_uv_exposure(
            weather=weather,
            duration_minutes=request.duration_minutes,
            control_material=request.control_material,
            rc_material=request.rc_material,
            assumptions=assumptions,
        )
        if hasattr(weather, "city")
        and hasattr(weather, "points")
        and hasattr(weather, "requested_start_time")
        else None
    )

    return WeatherSimulationResponse(
        model_name=MODEL_NAME,
        model_version=MODEL_VERSION,
        city=city_name,
        duration_minutes=request.duration_minutes,
        control=control_result,
        radiative_cooling=rc_result,
        summary=build_simulation_summary(control_result, rc_result),
        warning=RESULT_WARNING,
        weather=weather,
        environment_model_note=" ".join(assumptions.describe()),
        environment_assumptions=assumptions,
        model_metadata=build_model_metadata(),
        uv_exposure=uv_summary,
    )


async def execute_weather_simulation(
    request: WeatherSimulationRequest,
    progress_callback: ProgressCallback | None = None,
) -> WeatherSimulationResponse:
    def report(
        progress: int,
        stage: str,
    ) -> None:
        if progress_callback is not None:
            progress_callback(
                progress,
                stage,
            )

    city = get_city(request.city_id)

    report(
        10,
        "downloading_weather",
    )

    pad_hours = padding_hours_for(request.environment_assumptions)
    pad_kwargs = {"padding_hours": pad_hours} if pad_hours != 1 else {}
    weather = await get_historical_weather(
        city=city,
        start_time_local=request.start_time_local,
        duration_minutes=request.duration_minutes,
        **pad_kwargs,
        **weather_request_options(request.environment_assumptions),
    )

    return execute_weather_simulation_with_weather(
        request=request,
        weather=weather,
        city_name=city.name,
        progress_callback=progress_callback,
    )