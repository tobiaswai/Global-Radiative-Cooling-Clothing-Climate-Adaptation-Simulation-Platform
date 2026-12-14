import io

import pytest

from app.services.solar_spectrum import (
    MINIMUM_SOLAR_COVERAGE,
    SOLAR_LOWER_UM,
    SOLAR_UPPER_UM,
    derive_version_optical_parameters,
    summarize_solar_spectrum,
)


def make_spectrum(fn, start: float = 0.28, stop: float = 2.50, step: float = 0.01) -> list[dict]:
    count = int(round((stop - start) / step)) + 1
    return [
        {"wavelength_um": round(start + i * step, 4), "value": float(fn(start + i * step))}
        for i in range(count)
    ]


def to_csv_bytes(points: list[dict]) -> bytes:
    lines = ["wavelength_um,value"]
    lines.extend(f"{p['wavelength_um']},{p['value']}" for p in points)
    return ("\n".join(lines) + "\n").encode("utf-8")


@pytest.mark.unit
def test_constant_solar_spectrum_preserves_constant_value():
    summary = summarize_solar_spectrum(
        make_spectrum(lambda _: 0.92),
        spectrum_type="solar_reflectance",
    )
    assert summary.solar_lower_um == pytest.approx(SOLAR_LOWER_UM)
    assert summary.solar_upper_um == pytest.approx(SOLAR_UPPER_UM)
    assert summary.solar_weighted_average == pytest.approx(0.92, abs=1e-4)
    assert summary.uv_average == pytest.approx(0.92, abs=1e-4)
    assert summary.visible_average == pytest.approx(0.92, abs=1e-4)
    assert summary.nir_average == pytest.approx(0.92, abs=1e-4)
    assert summary.solar_coverage == pytest.approx(1.0, abs=1e-4)
    assert summary.usable_for_version is True


@pytest.mark.unit
def test_subband_step_reflectance_separates_uv_visible_and_nir():
    points = make_spectrum(
        lambda w: 0.20 if w <= 0.40 else (0.95 if w <= 0.70 else 0.75),
        step=0.005,
    )
    summary = summarize_solar_spectrum(points, spectrum_type="solar_reflectance")
    assert summary.uv_average == pytest.approx(0.20, abs=0.01)
    assert summary.visible_average == pytest.approx(0.95, abs=0.02)
    assert summary.nir_average == pytest.approx(0.75, abs=0.02)
    assert 0.75 < (summary.solar_weighted_average or 0.0) < 0.95


@pytest.mark.unit
def test_narrow_solar_spectrum_is_rejected_for_version_derivation():
    # Visible-only 0.45-0.65 um covers less than 90% of total AM1.5G energy.
    points = make_spectrum(lambda _: 0.90, start=0.45, stop=0.65, step=0.01)
    summary = summarize_solar_spectrum(points, spectrum_type="solar_reflectance")
    assert summary.solar_coverage < MINIMUM_SOLAR_COVERAGE
    assert summary.usable_for_version is False


@pytest.mark.unit
def test_combined_derivation_flags_optical_conservation_conflict():
    derivation = derive_version_optical_parameters(
        {
            "solar_reflectance": make_spectrum(lambda _: 0.85),
            "solar_transmittance": make_spectrum(lambda _: 0.30),
        },
        material_version_id="ver-1",
        version_number=1,
    )
    assert derivation.usable is False
    assert "solar_reflectance" not in derivation.derived_fields
    assert any("Optical conservation violated" in w for w in derivation.warnings)


@pytest.mark.integration
def test_solar_summary_and_combined_derivation_endpoints(client):
    created = client.post(
        "/api/v1/materials",
        json={
            "name": "Stage 23 Spectral RC Polymer",
            "slug": "stage-23-spectral-rc-polymer",
            "description": "Test material for ASTM G173-03 + Planck derivation",
            "institution": "Test Lab",
            "initial_version": {
                "mode": "opaque_emitter",
                "clothing_insulation_clo": 0.4,
                "solar_reflectance": 0.80,
                "solar_transmittance": 0.0,
                "infrared_emissivity": 0.90,
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "measured",
            },
        },
    )
    assert created.status_code == 201
    version_id = created.json()["versions"][0]["id"]

    solar_csv = to_csv_bytes(make_spectrum(lambda w: 0.94 if w >= 0.40 else 0.82))
    mir_csv = to_csv_bytes(
        make_spectrum(lambda w: 0.96 if 8.0 <= w <= 13.0 else 0.25, start=2.5, stop=25.0, step=0.05)
    )

    r1 = client.post(
        f"/api/v1/materials/versions/{version_id}/spectra",
        data={"spectrum_type": "solar_reflectance"},
        files={"file": ("solar_refl.csv", io.BytesIO(solar_csv), "text/csv")},
    )
    assert r1.status_code == 200

    r2 = client.post(
        f"/api/v1/materials/versions/{version_id}/spectra",
        data={"spectrum_type": "mir_emissivity"},
        files={"file": ("mir_emis.csv", io.BytesIO(mir_csv), "text/csv")},
    )
    assert r2.status_code == 200

    # Reject solar-summary on an IR spectrum type.
    bad = client.get(f"/api/v1/materials/versions/{version_id}/spectra/mir_emissivity/solar-summary")
    assert bad.status_code == 422

    solar_res = client.get(
        f"/api/v1/materials/versions/{version_id}/spectra/solar_reflectance/solar-summary"
    )
    assert solar_res.status_code == 200
    solar_body = solar_res.json()
    assert solar_body["usable_for_version"] is True
    assert 0.90 < solar_body["solar_weighted_average"] < 0.95

    deriv_res = client.get(f"/api/v1/materials/versions/{version_id}/spectral-derivation")
    assert deriv_res.status_code == 200
    deriv = deriv_res.json()
    assert deriv["usable"] is True
    assert "solar_reflectance" in deriv["derived_fields"]
    assert "infrared_emissivity" in deriv["derived_fields"]
    assert "infrared_emissivity_window" in deriv["derived_fields"]
    assert deriv["derived_fields"]["infrared_emissivity_window"] == pytest.approx(0.96, abs=0.02)
