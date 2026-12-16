"""Stage 34 (ADR 0034) unit & closure tests:
1. Default EnvironmentAssumptions & AtlasCreate omission and SHA-256 invariance.
2. Virtual land-grid site IDs (`grid_*`), `get_city` resolution, IANA `Etc/GMT*` solar timezones, and `global-land-mask` ocean filtering.
3. Deardorff (1978) diurnal force-restore ground thermal inertia (afternoon phase lag, amplitude damping, 24 h padding).
4. Oke (1987) / Masson (2000) 2-D urban street-canyon geometry (monotonic SVF reduction, direct-beam shading, longwave sky obstruction, robustness presets).
"""

from __future__ import annotations

import math

from global_land_mask import globe
import numpy as np
import pytest

from app.core.cities import CITIES, get_city, list_cities
from app.core.grid_sites import (
    format_grid_city_id,
    is_grid_city_id,
    parse_grid_city,
    solar_offset_timezone,
)
from app.schemas.atlas import MAX_GRID_POINTS, AtlasCreate, AtlasGridSpec
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.robustness import VARIANT_PRESETS
from app.schemas.simulation import MaterialInput, PersonInput
from app.services.environment_model import (
    canyon_direct_shade_fraction,
    canyon_sky_view_factor,
    derive_environment,
    padding_hours_for,
)
from app.services.ground_surface import (
    integrate_force_restore_ground_series,
    solve_ground_surface_temperature_c,
)
from app.services.surrogate.grid import land_grid_coordinates, resolve_grid_cities
from app.services.two_node import simulate_material


@pytest.mark.unit
def test_stage34_default_serialization_omission_and_presets():
    env_default = EnvironmentAssumptions()
    dumped_env = env_default.model_dump(mode="json")
    assert "ground_model" not in dumped_env
    assert "urban_canyon_aspect_ratio" not in dumped_env
    assert padding_hours_for(env_default) == 1

    env_fr = EnvironmentAssumptions(ground_model="force_restore", urban_canyon_aspect_ratio=1.5)
    dumped_fr = env_fr.model_dump(mode="json")
    assert dumped_fr["ground_model"] == "force_restore"
    assert dumped_fr["urban_canyon_aspect_ratio"] == pytest.approx(1.5)
    assert padding_hours_for(env_fr) == 24
    notes = " ".join(env_fr.describe())
    assert "Deardorff 1978" in notes
    assert "Oke 1987" in notes

    atlas_default = AtlasCreate(model_id="mdl-1")
    assert "grid" not in atlas_default.model_dump(mode="json")

    atlas_grid = AtlasCreate(
        model_id="mdl-1",
        grid=AtlasGridSpec(
            min_latitude=15.0,
            max_latitude=35.0,
            min_longitude=70.0,
            max_longitude=120.0,
            resolution_deg=10.0,
        ),
    )
    assert atlas_grid.model_dump(mode="json")["grid"]["resolution_deg"] == 10.0

    for key in ("force-restore-ground", "urban-canyon-hw1", "urban-canyon-hw2"):
        assert key in VARIANT_PRESETS


@pytest.mark.unit
def test_virtual_grid_sites_and_global_land_mask_filtering():
    gid = format_grid_city_id(29.65, 91.17, 3650.4)
    assert gid == "grid_n029p65_e091p17_z3650"
    assert is_grid_city_id(gid)

    city = get_city(gid)
    assert city.id == gid
    assert city.latitude == pytest.approx(29.65)
    assert city.longitude == pytest.approx(91.17)
    assert city.elevation_m == pytest.approx(3650.0)
    assert city.timezone == "Etc/GMT-6"
    assert city.climate_type == "grid_cell"

    # West of Greenwich uses positive POSIX Etc/GMT offset; prime meridian uses Etc/GMT
    assert solar_offset_timezone(-75.0) == "Etc/GMT+5"
    assert solar_offset_timezone(0.0) == "Etc/GMT"
    assert solar_offset_timezone(120.0) == "Etc/GMT-8"

    # Built-in city catalog remains untouched (20 cities)
    assert len(CITIES) == 20
    assert all(not c.id.startswith("grid_") for c in list_cities(include_custom=False))

    with pytest.raises(ValueError):
        parse_grid_city("grid_invalid_id")

    # Central Pacific all-ocean box -> rejected because 0 land cells
    ocean_box = AtlasGridSpec(
        min_latitude=-10.0,
        max_latitude=0.0,
        min_longitude=-145.0,
        max_longitude=-135.0,
        resolution_deg=5.0,
    )
    with pytest.raises(ValueError, match="0 land grid cells"):
        land_grid_coordinates(ocean_box)

    # Full global inhabited belt [-55, 65] x [-180, 180] at 10 deg fits within MAX_GRID_POINTS (400)
    global_spec = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=10.0,
    )
    global_coords = land_grid_coordinates(global_spec)
    assert 100 <= len(global_coords) <= MAX_GRID_POINTS
    for lat, lon in global_coords:
        assert bool(globe.is_land(lat, min(179.9999, lon)))

    # Too-dense global 2.5 deg grid exceeds MAX_GRID_POINTS -> rejected cleanly
    dense_global = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=2.5,
    )
    with pytest.raises(ValueError, match="exceeding"):
        land_grid_coordinates(dense_global)

    # Custom elevation_fetcher resolves CityConfig list deterministically
    reg_spec = AtlasGridSpec(
        min_latitude=20.0,
        max_latitude=30.0,
        min_longitude=100.0,
        max_longitude=120.0,
        resolution_deg=5.0,
    )
    resolved_cities = resolve_grid_cities(
        reg_spec,
        elevation_fetcher=lambda pts: [250.0 + 10.0 * i for i in range(len(pts))],
    )
    assert len(resolved_cities) >= 2
    assert all(c.climate_type == "grid_cell" for c in resolved_cities)


@pytest.mark.unit
def test_deardorff_force_restore_ground_afternoon_phase_lag_and_damping():
    # Two consecutive 24-hour diurnal cycles (48 hours, solar peak at 12 h and 36 h)
    hours = np.linspace(0.0, 48.0, 97)
    t_sec = hours * 3600.0
    # Solar noon at h = 12 and h = 36 (GHI = 900 W/m^2 during daytime [6..18] and [30..42])
    phase_hours = hours % 24.0
    ghi = np.where(
        (phase_hours >= 6.0) & (phase_hours <= 18.0),
        900.0 * np.sin(math.pi * (phase_hours - 6.0) / 12.0),
        0.0,
    )
    air_c = 30.0 + 5.0 * np.sin(2.0 * math.pi * (phase_hours - 9.0) / 24.0)
    sky_c = air_c - 14.0
    wind = np.full_like(hours, 1.5)
    soil_c = np.full_like(hours, 31.0)

    steady_tg = np.asarray(
        [
            solve_ground_surface_temperature_c(
                air_c=float(air_c[i]),
                sky_c=float(sky_c[i]),
                ghi_w_m2=float(ghi[i]),
                albedo=0.2,
                wind_speed_m_s=float(wind[i]),
                soil_c=float(soil_c[i]),
                emissivity=0.95,
                conductance_w_m2k=15.0,
            )
            for i in range(len(hours))
        ]
    )
    grid_t, fr_tg = integrate_force_restore_ground_series(
        time_seconds=t_sec,
        air_c=air_c,
        sky_c=sky_c,
        ghi_w_m2=ghi,
        wind_speed_m_s=wind,
        soil_c=soil_c,
        albedo=0.2,
        emissivity=0.95,
        conductance_w_m2k=15.0,
    )

    # Evaluate second day [24 h .. 48 h]
    day2_mask_steady = hours >= 24.0
    peak_hour_steady = float(hours[day2_mask_steady][np.argmax(steady_tg[day2_mask_steady])])
    peak_val_steady = float(np.max(steady_tg[day2_mask_steady]))

    day2_mask_fr = grid_t >= 24.0 * 3600.0
    peak_hour_fr = float(grid_t[day2_mask_fr][np.argmax(fr_tg[day2_mask_fr])] / 3600.0)
    peak_val_fr = float(np.max(fr_tg[day2_mask_fr]))

    # Force-restore peak lags steady peak into the afternoon and damps peak amplitude
    assert peak_hour_fr > peak_hour_steady + 0.5
    assert peak_val_fr < peak_val_steady
    # At 18:00 (h = 42.0, sunset), force-restore ground retains stored afternoon heat
    tg_steady_sunset = float(np.interp(42.0 * 3600.0, t_sec, steady_tg))
    tg_fr_sunset = float(np.interp(42.0 * 3600.0, grid_t, fr_tg))
    assert tg_fr_sunset > tg_steady_sunset + 1.0


@pytest.mark.unit
def test_oke_urban_canyon_geometry_svf_shading_and_longwave_obstruction():
    assert canyon_sky_view_factor(0.5, 1.0) == pytest.approx(0.5 * (math.sqrt(2.0) - 1.0))
    assert canyon_sky_view_factor(0.5, 2.0) < canyon_sky_view_factor(0.5, 1.0) < 0.5

    # Low sun (20 deg) is shaded more strongly than high sun (70 deg), and deeper canyon shades more
    assert canyon_direct_shade_fraction(1.0, 20.0) > canyon_direct_shade_fraction(1.0, 70.0)
    assert canyon_direct_shade_fraction(2.0, 60.0) > canyon_direct_shade_fraction(1.0, 60.0)

    common = dict(
        air_temperature_c=35.0,
        relative_humidity_percent=40.0,
        wind_speed_m_s=1.5,
        ghi_w_m2=850.0,
        direct_normal_irradiance_w_m2=700.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
        cloud_cover_percent=10.0,
        soil_temperature_c=33.0,
        canyon_solar_altitude_deg=55.0,
    )
    env_open = derive_environment(**common, assumptions=EnvironmentAssumptions())
    env_hw1 = derive_environment(
        **common,
        assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=1.0),
    )
    env_hw2 = derive_environment(
        **common,
        assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=2.0),
    )

    assert env_open.sky_view_factor > env_hw1.sky_view_factor > env_hw2.sky_view_factor
    assert (
        env_open.direct_normal_irradiance_w_m2
        > env_hw1.direct_normal_irradiance_w_m2
        > env_hw2.direct_normal_irradiance_w_m2
    )
    assert env_open.solar_radiation_w_m2 > env_hw1.solar_radiation_w_m2 > env_hw2.solar_radiation_w_m2

    # Nighttime radiative cooling check (GHI = 0): obstructed canyon sky reduces net longwave heat loss
    night_common = {
        **common,
        "ghi_w_m2": 0.0,
        "direct_normal_irradiance_w_m2": 0.0,
        "diffuse_horizontal_irradiance_w_m2": 0.0,
        "canyon_solar_altitude_deg": -20.0,
    }
    night_open = derive_environment(**night_common, assumptions=EnvironmentAssumptions())
    night_hw2 = derive_environment(
        **night_common,
        assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=2.0),
    )
    rc_mat = MaterialInput(
        name="Selective emitter",
        clothing_insulation_clo=0.4,
        solar_reflectance=0.92,
        solar_transmittance=0.0,
        infrared_emissivity=0.94,
        infrared_emissivity_window=0.95,
    )
    res_night_open = simulate_material(60, 5, night_open, PersonInput(met=1.4), rc_mat)
    res_night_hw2 = simulate_material(60, 5, night_hw2, PersonInput(met=1.4), rc_mat)
    assert res_night_open.time_series[-1].longwave_radiation_w_m2 > res_night_hw2.time_series[-1].longwave_radiation_w_m2
    assert res_night_open.final_skin_temperature_c < res_night_hw2.final_skin_temperature_c
