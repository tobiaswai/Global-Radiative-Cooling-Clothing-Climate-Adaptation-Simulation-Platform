"""Stage 24 (ADR 0024): dynamic thermal comfort, cumulative exceedance, and literature presets."""

import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
from app.services.heat_stress import excess_degree_hours
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS
from app.services.reproducibility import parameter_fingerprint
from app.services.thermal_comfort import compute_instantaneous_set_c, compute_tsens_and_disc
from app.services.two_node import MODEL_VERSION, simulate_material


@pytest.mark.unit
def test_model_version_and_parameter_fingerprint_remain_stage21_invariant():
    assert MODEL_VERSION == "0.11.0"
    default_assumptions = EnvironmentAssumptions()
    explicit_era5 = EnvironmentAssumptions(weather_source="open_meteo_era5")
    assert parameter_fingerprint(default_assumptions) == parameter_fingerprint(explicit_era5)


@pytest.mark.unit
def test_instantaneous_set_and_sensation_monotonic_with_cooling():
    set_warm = compute_instantaneous_set_c(
        skin_temperature_c=35.2,
        skin_wettedness=0.45,
        total_skin_heat_loss_w_m2=65.0,
        met=2.2,
    )
    set_cool = compute_instantaneous_set_c(
        skin_temperature_c=35.2,
        skin_wettedness=0.45,
        total_skin_heat_loss_w_m2=135.0,
        met=2.2,
    )
    assert set_cool < set_warm

    tsens_hot, disc_hot = compute_tsens_and_disc(
        core_temperature_c=37.9,
        skin_temperature_c=35.8,
        skin_wettedness=0.75,
        skin_blood_flow_kg_h_m2=45.0,
        met=2.4,
    )
    tsens_mild, disc_mild = compute_tsens_and_disc(
        core_temperature_c=37.1,
        skin_temperature_c=33.8,
        skin_wettedness=0.15,
        skin_blood_flow_kg_h_m2=10.0,
        met=2.4,
    )
    assert tsens_hot > tsens_mild
    assert disc_hot > disc_mild
    assert -5.0 <= tsens_hot <= 5.0
    assert -5.0 <= disc_hot <= 5.0


@pytest.mark.unit
def test_simulate_material_attaches_comfort_and_matches_heat_stress_integral():
    env = EnvironmentInput(
        air_temperature_c=39.0,
        mean_radiant_temperature_c=48.0,
        sky_temperature_c=22.0,
        relative_humidity_percent=35.0,
        wind_speed_m_s=1.2,
        solar_radiation_w_m2=850.0,
        sky_view_factor=0.5,
    )
    person = PersonInput(met=2.6, body_mass_kg=70.0, body_surface_area_m2=1.8)
    control = MaterialInput(
        name="Dark cotton",
        clothing_insulation_clo=0.55,
        solar_reflectance=0.20,
        solar_transmittance=0.0,
        infrared_emissivity=0.90,
    )
    rc = MaterialInput(
        name="Metafabric RC",
        clothing_insulation_clo=0.42,
        solar_reflectance=0.93,
        solar_transmittance=0.0,
        infrared_emissivity=0.95,
    )

    ctrl_res = simulate_material(120, 5, env, person, control)
    rc_res = simulate_material(120, 5, env, person, rc)

    assert all(p.set_temperature_c is not None for p in rc_res.time_series)
    assert all(p.thermal_sensation is not None for p in rc_res.time_series)
    assert all(p.thermal_discomfort is not None for p in rc_res.time_series)

    assert rc_res.time_series[-1].set_temperature_c < ctrl_res.time_series[-1].set_temperature_c

    expected_skin_dh = excess_degree_hours(ctrl_res, "skin_temperature_c", 35.0)
    expected_core_dh = excess_degree_hours(ctrl_res, "core_temperature_c", 38.0)
    assert ctrl_res.time_series[-1].cumulative_skin_excess_degree_hours == pytest.approx(
        expected_skin_dh, abs=1e-6
    )
    assert ctrl_res.time_series[-1].cumulative_core_excess_degree_hours == pytest.approx(
        expected_core_dh, abs=1e-6
    )


@pytest.mark.integration
def test_literature_material_presets_list_and_idempotent_seed(client, db_session):
    from sqlalchemy import delete
    from app.models.material import Material

    presets_resp = client.get("/api/v1/materials/presets")
    assert presets_resp.status_code == 200
    presets = presets_resp.json()
    assert len(presets) == len(LITERATURE_MATERIAL_PRESETS) == 8
    slugs = {p["slug"] for p in presets}
    assert "tio2-pla-ptfe-metafabric" in slugs
    assert "nanope-ir-transparent" in slugs
    assert "selective-mir-window-emitter" in slugs
    assert "asymmetric-two-zone-metafabric" in slugs

    # Ensure deterministic initial state inside the rolled-back test savepoint.
    db_session.execute(delete(Material).where(Material.slug.in_(slugs)))
    db_session.commit()

    first_seed = client.post("/api/v1/materials/seed-presets")
    assert first_seed.status_code == 200
    body_1 = first_seed.json()
    assert body_1["created_count"] == 8
    assert body_1["existing_count"] == 0
    assert len(body_1["items"]) == 8

    second_seed = client.post("/api/v1/materials/seed-presets")
    assert second_seed.status_code == 200
    body_2 = second_seed.json()
    assert body_2["created_count"] == 0
    assert body_2["existing_count"] == 8

    listed = client.get("/api/v1/materials?limit=50").json()
    metafabric = next(m for m in listed["items"] if m["slug"] == "tio2-pla-ptfe-metafabric")
    assert metafabric["solar_reflectance"] == pytest.approx(0.924)
    assert metafabric["infrared_emissivity"] == pytest.approx(0.945)
    assert metafabric["latest_mode"] == "opaque_emitter"
