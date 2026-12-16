"""ASTM G173-03 AM1.5 Global Tilt solar spectral weighting and dual-band derivation (Stage 23, ADR 0023).

Tabulated knots cover 0.28-2.50 um of ASTM G173-03 (Hemispherical Tilt 37 deg, AM1.5G,
spectral irradiance in W / (m^2 um)), capturing the UV rise (0.28-0.40 um), the visible
peak (0.40-0.70 um), and the NIR continuum with major atmospheric O2 and H2O absorption
troughs (0.76, 0.94, 1.13, 1.38, and 1.87 um).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from app.schemas.material import (
    SolarSpectrumBandSummary,
    SolarSpectrumType,
    SpectralOpticalDerivation,
    SpectrumBandSummary,
)
from app.schemas.provenance import ParameterSource
from app.schemas.simulation import _check_spectral_emissivity
from app.services.environment_model import SEA_LEVEL_PRESSURE_PA, barometric_pressure_pa
from app.services.planck import EMISSIVITY_REFERENCE_K, broadband_emissivity
from app.services.spectral_summary import summarize_ir_spectrum

REFERENCE_SPECTRUM_NAME = "ASTM G173-03 AM1.5 Global Tilt"
REFERENCE_AIR_MASS = 1.5
SOLAR_LOWER_UM = 0.28
UV_UPPER_UM = 0.40
VIS_UPPER_UM = 0.70
SOLAR_UPPER_UM = 2.50

MINIMUM_SOLAR_COVERAGE = 0.90
MINIMUM_IR_WINDOW_COVERAGE = 0.95
SOLAR_SUBGRID_POINTS = 501

# Representative ASTM G173-03 AM1.5 Global Tilt knots: (wavelength_um, irradiance_w_m2_um).
ASTM_G173_AM15G_KNOTS: tuple[tuple[float, float], ...] = (
    (0.280, 0.08),
    (0.290, 0.52),
    (0.300, 1.02),
    (0.310, 50.9),
    (0.320, 181.0),
    (0.330, 395.0),
    (0.340, 446.0),
    (0.350, 483.0),
    (0.360, 518.0),
    (0.370, 642.0),
    (0.380, 660.0),
    (0.390, 720.0),
    (0.400, 1114.0),
    (0.420, 1184.0),
    (0.440, 1390.0),
    (0.460, 1529.0),
    (0.480, 1618.0),
    (0.500, 1545.0),
    (0.520, 1524.0),
    (0.540, 1542.0),
    (0.560, 1496.0),
    (0.580, 1495.0),
    (0.600, 1475.0),
    (0.620, 1456.0),
    (0.650, 1388.0),
    (0.680, 1359.0),
    (0.700, 1298.0),
    (0.720, 1020.0),
    (0.740, 1211.0),
    (0.762, 345.0),   # O2 A-band trough
    (0.780, 1172.0),
    (0.800, 1108.0),
    (0.825, 868.0),   # weak H2O trough
    (0.850, 1003.0),
    (0.880, 948.0),
    (0.900, 796.0),
    (0.940, 260.0),   # H2O rho-sigma-tau trough
    (0.980, 646.0),
    (1.000, 742.0),
    (1.050, 665.0),
    (1.100, 486.0),
    (1.130, 108.0),   # H2O phi trough
    (1.180, 442.0),
    (1.240, 495.0),
    (1.300, 382.0),
    (1.380, 2.5),     # deep H2O psi absorption band
    (1.450, 62.0),
    (1.520, 264.0),
    (1.600, 248.0),
    (1.680, 221.0),
    (1.750, 174.0),
    (1.800, 36.0),
    (1.870, 1.2),     # deep H2O omega absorption band
    (1.960, 62.0),
    (2.050, 95.0),
    (2.150, 86.0),
    (2.250, 72.0),
    (2.350, 56.0),
    (2.450, 26.0),
    (2.500, 9.0),
)

_REF_WAVELENGTHS = np.asarray([w for w, _ in ASTM_G173_AM15G_KNOTS], dtype=float)
_REF_IRRADIANCE = np.asarray([e for _, e in ASTM_G173_AM15G_KNOTS], dtype=float)


@dataclass(frozen=True)
class SolarBandIntegral:
    weighted_irradiance: float
    covered_irradiance: float
    total_band_irradiance: float

    @property
    def average(self) -> float | None:
        if self.covered_irradiance <= 0.0:
            return None
        return self.weighted_irradiance / self.covered_irradiance

    @property
    def coverage(self) -> float:
        if self.total_band_irradiance <= 0.0:
            return 0.0
        return min(1.0, max(0.0, self.covered_irradiance / self.total_band_irradiance))


def _rayleigh_vertical_optical_depth(wavelengths_um: np.ndarray) -> np.ndarray:
    """Hansen & Travis (1974) / Bucholtz (1995) sea-level Rayleigh optical depth tau_R(lambda)."""
    w2 = np.maximum(wavelengths_um, 0.25) ** 2
    w4 = w2 * w2
    return 0.008569 / w4 * (1.0 + 0.0113 / w2 + 0.00013 / w4)


def am15g_irradiance(wavelengths_um: np.ndarray, *, elevation_m: float = 0.0) -> np.ndarray:
    """Piecewise-linear ASTM G173-03 AM1.5G spectral irradiance (W / (m^2 um)).

    When ``elevation_m > 0`` (Stage 28, ADR 0028, e.g. Lhasa 3650 m), scales direct/scattered
    shortwave attenuation by reduced atmospheric column pressure P(z)/P0, capturing high-altitude
    UV enhancement while remaining bit-identical to tabulated AM1.5G at ``elevation_m == 0``.
    """
    base = np.interp(wavelengths_um, _REF_WAVELENGTHS, _REF_IRRADIANCE, left=0.0, right=0.0)
    if elevation_m <= 0.0:
        return base
    pressure_ratio = barometric_pressure_pa(elevation_m) / SEA_LEVEL_PRESSURE_PA
    tau_r = _rayleigh_vertical_optical_depth(np.asarray(wavelengths_um, dtype=float))
    # Limit enhancement factor to physically bounded range (especially below 0.31 um ozone cutoff).
    enhancement = np.exp(np.minimum(1.2, tau_r * REFERENCE_AIR_MASS * max(0.0, 1.0 - pressure_ratio)))
    return base * enhancement


def _reference_band_irradiance(lower_um: float, upper_um: float, *, elevation_m: float = 0.0) -> float:
    if upper_um <= lower_um:
        return 0.0
    inside = _REF_WAVELENGTHS[(_REF_WAVELENGTHS > lower_um) & (_REF_WAVELENGTHS < upper_um)]
    grid = np.unique(np.concatenate([np.linspace(lower_um, upper_um, SOLAR_SUBGRID_POINTS), inside]))
    return float(np.trapezoid(am15g_irradiance(grid, elevation_m=elevation_m), grid))


def solar_band_integral(
    wavelengths: np.ndarray,
    values: np.ndarray,
    lower_um: float,
    upper_um: float,
    *,
    elevation_m: float = 0.0,
) -> SolarBandIntegral:
    total = _reference_band_irradiance(lower_um, upper_um, elevation_m=elevation_m)
    lo = max(lower_um, float(wavelengths[0]))
    hi = min(upper_um, float(wavelengths[-1]))
    if hi <= lo or total <= 0.0:
        return SolarBandIntegral(0.0, 0.0, total)

    sample_knots = wavelengths[(wavelengths > lo) & (wavelengths < hi)]
    ref_knots = _REF_WAVELENGTHS[(_REF_WAVELENGTHS > lo) & (_REF_WAVELENGTHS < hi)]
    grid = np.unique(
        np.concatenate([np.linspace(lo, hi, SOLAR_SUBGRID_POINTS), sample_knots, ref_knots])
    )
    optical = np.interp(grid, wavelengths, values)
    irradiance = am15g_irradiance(grid, elevation_m=elevation_m)

    weighted = float(np.trapezoid(optical * irradiance, grid))
    covered = float(np.trapezoid(irradiance, grid))
    return SolarBandIntegral(
        weighted_irradiance=weighted,
        covered_irradiance=covered,
        total_band_irradiance=total,
    )


def _rounded(value: float | None, digits: int = 5) -> float | None:
    return None if value is None else round(float(value), digits)


def _reference_spectrum_label(elevation_m: float) -> str:
    if elevation_m <= 0.0:
        return REFERENCE_SPECTRUM_NAME
    return f"{REFERENCE_SPECTRUM_NAME} (altitude-adjusted {elevation_m:.0f} m)"


def summarize_solar_spectrum(
    points: list[dict],
    *,
    spectrum_type: SolarSpectrumType,
    elevation_m: float = 0.0,
) -> SolarSpectrumBandSummary:
    wavelengths = np.asarray([p["wavelength_um"] for p in points], dtype=float)
    values = np.asarray([p["value"] for p in points], dtype=float)

    full = solar_band_integral(wavelengths, values, SOLAR_LOWER_UM, SOLAR_UPPER_UM, elevation_m=elevation_m)
    uv = solar_band_integral(wavelengths, values, SOLAR_LOWER_UM, UV_UPPER_UM, elevation_m=elevation_m)
    visible = solar_band_integral(wavelengths, values, UV_UPPER_UM, VIS_UPPER_UM, elevation_m=elevation_m)
    nir = solar_band_integral(wavelengths, values, VIS_UPPER_UM, SOLAR_UPPER_UM, elevation_m=elevation_m)

    usable = full.average is not None and full.coverage >= MINIMUM_SOLAR_COVERAGE

    return SolarSpectrumBandSummary(
        spectrum_type=spectrum_type,
        reference_spectrum=_reference_spectrum_label(elevation_m),
        solar_lower_um=SOLAR_LOWER_UM,
        solar_upper_um=SOLAR_UPPER_UM,
        measured_lower_um=float(wavelengths[0]),
        measured_upper_um=float(wavelengths[-1]),
        solar_weighted_average=_rounded(full.average),
        solar_coverage=round(full.coverage, 5),
        uv_average=_rounded(uv.average),
        uv_coverage=round(uv.coverage, 5),
        visible_average=_rounded(visible.average),
        visible_coverage=round(visible.coverage, 5),
        nir_average=_rounded(nir.average),
        nir_coverage=round(nir.coverage, 5),
        usable_for_version=usable,
    )


def derive_version_optical_parameters(
    spectra_points_by_type: dict[str, list[dict]],
    *,
    material_version_id: str,
    version_number: int,
    temperature_k: float = EMISSIVITY_REFERENCE_K,
    elevation_m: float = 0.0,
    existing_solar_reflectance: float = 0.5,
    existing_solar_transmittance: float = 0.0,
    existing_infrared_emissivity: float = 0.9,
    existing_infrared_transmittance: float = 0.0,
) -> SpectralOpticalDerivation:
    """Combine uploaded solar and MIR spectra on a version into validated MaterialInput fields."""
    solar_refl_summary: SolarSpectrumBandSummary | None = None
    solar_trans_summary: SolarSpectrumBandSummary | None = None
    mir_emis_summary: SpectrumBandSummary | None = None
    mir_trans_summary: SpectrumBandSummary | None = None

    derived_fields: dict[str, float] = {}
    derived_provenance: dict[str, ParameterSource] = {}
    warnings: list[str] = []
    ref_spec_name = _reference_spectrum_label(elevation_m)
    ver_label = f"v{version_number}" if version_number > 0 else "uploaded"

    if "solar_reflectance" in spectra_points_by_type:
        solar_refl_summary = summarize_solar_spectrum(
            spectra_points_by_type["solar_reflectance"],
            spectrum_type="solar_reflectance",
            elevation_m=elevation_m,
        )
        if solar_refl_summary.usable_for_version and solar_refl_summary.solar_weighted_average is not None:
            derived_fields["solar_reflectance"] = round(solar_refl_summary.solar_weighted_average, 4)
            derived_provenance["solar_reflectance"] = ParameterSource(
                source_type="derived",
                reference=(
                    f"{ref_spec_name} weighted integral of {ver_label} "
                    f"solar_reflectance ({SOLAR_LOWER_UM}-{SOLAR_UPPER_UM} um, "
                    f"coverage {solar_refl_summary.solar_coverage * 100:.1f}%)"
                ),
            )
        else:
            warnings.append(
                f"solar_reflectance covers {solar_refl_summary.solar_coverage * 100:.1f}% of AM1.5G "
                f"irradiance (minimum {MINIMUM_SOLAR_COVERAGE * 100:.0f}% required)."
            )

    if "solar_transmittance" in spectra_points_by_type:
        solar_trans_summary = summarize_solar_spectrum(
            spectra_points_by_type["solar_transmittance"],
            spectrum_type="solar_transmittance",
            elevation_m=elevation_m,
        )
        if solar_trans_summary.usable_for_version and solar_trans_summary.solar_weighted_average is not None:
            derived_fields["solar_transmittance"] = round(solar_trans_summary.solar_weighted_average, 4)
            derived_provenance["solar_transmittance"] = ParameterSource(
                source_type="derived",
                reference=(
                    f"{ref_spec_name} weighted integral of {ver_label} "
                    f"solar_transmittance ({SOLAR_LOWER_UM}-{SOLAR_UPPER_UM} um, "
                    f"coverage {solar_trans_summary.solar_coverage * 100:.1f}%)"
                ),
            )
        else:
            warnings.append(
                f"solar_transmittance covers {solar_trans_summary.solar_coverage * 100:.1f}% of AM1.5G "
                f"irradiance (minimum {MINIMUM_SOLAR_COVERAGE * 100:.0f}% required)."
            )

    if "mir_emissivity" in spectra_points_by_type:
        mir_emis_summary = summarize_ir_spectrum(
            spectra_points_by_type["mir_emissivity"],
            spectrum_type="mir_emissivity",
            temperature_k=temperature_k,
        )
        if (
            mir_emis_summary.window_coverage >= MINIMUM_IR_WINDOW_COVERAGE
            and mir_emis_summary.window_average is not None
            and mir_emis_summary.outside_window_average is not None
        ):
            eps_w = round(mir_emis_summary.window_average, 4)
            eps_broad = round(
                broadband_emissivity(
                    mir_emis_summary.window_average,
                    mir_emis_summary.outside_window_average,
                    reference_k=EMISSIVITY_REFERENCE_K,
                ),
                4,
            )
            ref = (
                f"Planck-weighted band average of {ver_label} mir_emissivity "
                f"at {temperature_k} K (8-13 um coverage {mir_emis_summary.window_coverage * 100:.1f}%)"
            )
            derived_fields["infrared_emissivity_window"] = eps_w
            derived_fields["infrared_emissivity"] = eps_broad
            derived_provenance["infrared_emissivity_window"] = ParameterSource(
                source_type="derived", reference=ref
            )
            derived_provenance["infrared_emissivity"] = ParameterSource(
                source_type="derived", reference=ref
            )
        else:
            warnings.append(
                f"mir_emissivity covers {mir_emis_summary.window_coverage * 100:.1f}% of 8-13 um "
                f"blackbody emission (minimum {MINIMUM_IR_WINDOW_COVERAGE * 100:.0f}% required) "
                "or lacks out-of-window points."
            )

    if "mir_transmittance" in spectra_points_by_type:
        mir_trans_summary = summarize_ir_spectrum(
            spectra_points_by_type["mir_transmittance"],
            spectrum_type="mir_transmittance",
            temperature_k=temperature_k,
        )
        if (
            mir_trans_summary.window_coverage >= MINIMUM_IR_WINDOW_COVERAGE
            and mir_trans_summary.window_average is not None
        ):
            derived_fields["infrared_transmittance"] = round(mir_trans_summary.window_average, 4)
            derived_provenance["infrared_transmittance"] = ParameterSource(
                source_type="derived",
                reference=(
                    f"Planck-weighted 8-13 um average of {ver_label} mir_transmittance "
                    f"at {temperature_k} K"
                ),
            )
        else:
            warnings.append(
                f"mir_transmittance covers {mir_trans_summary.window_coverage * 100:.1f}% of 8-13 um "
                f"blackbody emission (minimum {MINIMUM_IR_WINDOW_COVERAGE * 100:.0f}% required)."
            )

    # Validate optical conservation against derived + fallback version values.
    rho_sol = derived_fields.get("solar_reflectance", existing_solar_reflectance)
    tau_sol = derived_fields.get("solar_transmittance", existing_solar_transmittance)
    if rho_sol + tau_sol > 1.0 + 1e-6:
        warnings.append(
            f"Optical conservation violated: solar_reflectance ({rho_sol:.4f}) + "
            f"solar_transmittance ({tau_sol:.4f}) = {rho_sol + tau_sol:.4f} > 1."
        )
        derived_fields.pop("solar_reflectance", None)
        derived_fields.pop("solar_transmittance", None)
        derived_provenance.pop("solar_reflectance", None)
        derived_provenance.pop("solar_transmittance", None)

    eps_ir = derived_fields.get("infrared_emissivity", existing_infrared_emissivity)
    tau_ir = derived_fields.get("infrared_transmittance", existing_infrared_transmittance)
    eps_win = derived_fields.get("infrared_emissivity_window")
    ir_invalid = False
    if eps_ir + tau_ir > 1.0 + 1e-6:
        ir_invalid = True
        warnings.append(
            f"Optical conservation violated: infrared_emissivity ({eps_ir:.4f}) + "
            f"infrared_transmittance ({tau_ir:.4f}) = {eps_ir + tau_ir:.4f} > 1."
        )
    elif eps_win is not None:
        try:
            _check_spectral_emissivity(eps_ir, eps_win, tau_ir)
        except ValueError as exc:
            ir_invalid = True
            warnings.append(f"Infrared band conservation violated: {exc}")

    if ir_invalid:
        for key in ("infrared_emissivity", "infrared_emissivity_window", "infrared_transmittance"):
            derived_fields.pop(key, None)
            derived_provenance.pop(key, None)

    return SpectralOpticalDerivation(
        material_version_id=material_version_id,
        version_number=version_number,
        temperature_k=temperature_k,
        minimum_solar_coverage=MINIMUM_SOLAR_COVERAGE,
        minimum_ir_window_coverage=MINIMUM_IR_WINDOW_COVERAGE,
        solar_reflectance_summary=solar_refl_summary,
        solar_transmittance_summary=solar_trans_summary,
        mir_emissivity_summary=mir_emis_summary,
        mir_transmittance_summary=mir_trans_summary,
        derived_fields=derived_fields,
        derived_provenance=derived_provenance,
        usable=bool(derived_fields),
        warnings=warnings,
    )
