"""Curated peer-reviewed radiative-cooling and baseline textile presets (Stage 24, ADR 0024)."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.material import Material, MaterialVersion
from app.schemas.material import (
    MaterialListItem,
    MaterialPresetItem,
    MaterialPresetSeedResponse,
    MaterialVersionCreate,
)
from app.schemas.provenance import ParameterSource
from app.services.planck import EMISSIVITY_REFERENCE_K, broadband_emissivity


def _lit(reference: str, note: str | None = None) -> ParameterSource:
    return ParameterSource(source_type="literature", reference=reference, note=note)


def _std(reference: str, note: str | None = None) -> ParameterSource:
    return ParameterSource(source_type="standard", reference=reference, note=note)


_SELECTIVE_WINDOW_EPS = 0.94
_SELECTIVE_OUTSIDE_EPS = 0.25
_SELECTIVE_BROADBAND_EPS = round(
    broadband_emissivity(
        _SELECTIVE_WINDOW_EPS,
        _SELECTIVE_OUTSIDE_EPS,
        reference_k=EMISSIVITY_REFERENCE_K,
    ),
    4,
)

LITERATURE_MATERIAL_PRESETS: tuple[MaterialPresetItem, ...] = (
    MaterialPresetItem(
        slug="conventional-dark-cotton",
        name="Conventional Dark Woven Cotton",
        category="baseline",
        institution="ISO 9920 / ASHRAE 55 Reference",
        citation="ISO 9920:2007; ASHRAE Standard 55-2023",
        description=(
            "Baseline dark dyed cotton shirt fabric with strong visible/NIR solar absorption "
            "and high broadband thermal emissivity."
        ),
        initial_version=MaterialVersionCreate(
            mode="ordinary",
            clothing_insulation_clo=0.55,
            solar_reflectance=0.18,
            solar_transmittance=0.02,
            infrared_emissivity=0.90,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=160.0,
            source_type="standard",
            source_reference="ISO 9920:2007; ASHRAE Standard 55-2023",
            notes="Control dark woven cotton work/casual shirt.",
            parameter_sources={
                "clothing_insulation_clo": _std("ISO 9920:2007 Table A.1"),
                "solar_reflectance": _lit("Typical dark dyed cotton (0.15-0.22)"),
                "infrared_emissivity": _std("ASHRAE 55-2023 textile broadband emissivity ~0.90"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="conventional-white-cotton",
        name="Conventional Bleached White Cotton",
        category="baseline",
        institution="ASHRAE 55 / Zeng et al. Control",
        citation="Zeng et al., Science 373, 692-696 (2021) control textile",
        description=(
            "Standard white cotton shirt fabric; reflects visible light moderately well but "
            "absorbs UV and near-infrared solar bands."
        ),
        initial_version=MaterialVersionCreate(
            mode="ordinary",
            clothing_insulation_clo=0.50,
            solar_reflectance=0.65,
            solar_transmittance=0.05,
            infrared_emissivity=0.90,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=145.0,
            source_type="literature",
            source_reference="Zeng et al., Science 373, 692-696 (2021)",
            notes="White cotton control fabric reported alongside wearable metafabrics.",
            parameter_sources={
                "clothing_insulation_clo": _std("ASHRAE 55-2023 summer shirt ensemble"),
                "solar_reflectance": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
                "infrared_emissivity": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="polyester-sportswear-knit",
        name="Athletic Polyester Knit Jersey",
        category="baseline",
        institution="ISO 9920 Athletic Reference",
        citation="ISO 9920:2007; Havenith et al., Ergonomics (1999)",
        description=(
            "Lightweight, moisture-permeable synthetic athletic jersey with low dry insulation "
            "and measured evaporative resistance."
        ),
        initial_version=MaterialVersionCreate(
            mode="ordinary",
            clothing_insulation_clo=0.36,
            evaporative_resistance_m2pa_w=14.0,
            solar_reflectance=0.52,
            solar_transmittance=0.06,
            infrared_emissivity=0.88,
            infrared_transmittance=0.02,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=125.0,
            source_type="literature",
            source_reference="ISO 9920:2007; Havenith et al., Ergonomics 42, 1999",
            notes="Breathable synthetic knit baseline for active outdoor exercise.",
            parameter_sources={
                "clothing_insulation_clo": _std("ISO 9920:2007 light athletic shirt"),
                "evaporative_resistance_m2pa_w": _lit("Havenith et al., Ergonomics 1999"),
                "solar_reflectance": _lit("Medium-light dyed polyester knit"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="nanope-ir-transparent",
        name="Nanoporous Polyethylene (NanoPE) IR-Transparent Textile",
        category="radiative_cooling",
        institution="Stanford University (Cui Group)",
        citation="Hsu et al., Science 353, 1019-1023 (2016), DOI:10.1126/science.aaf5471",
        description=(
            "50-1000 nm interconnected pores scatter visible light strongly while remaining "
            "highly transparent (~80 %) to 7-14 um human skin thermal radiation."
        ),
        initial_version=MaterialVersionCreate(
            mode="infrared_transparent",
            clothing_insulation_clo=0.35,
            solar_reflectance=0.85,
            solar_transmittance=0.05,
            infrared_emissivity=0.12,
            infrared_transmittance=0.80,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=95.0,
            source_type="literature",
            source_reference="Hsu et al., Science 353, 1019-1023 (2016)",
            notes="IR-transparent personal cooling textile; works best in moderate ambient temperatures.",
            parameter_sources={
                "solar_reflectance": _lit("Hsu et al., Science 2016, DOI:10.1126/science.aaf5471"),
                "infrared_transmittance": _lit("Hsu et al., Science 2016, DOI:10.1126/science.aaf5471"),
                "infrared_emissivity": _lit("Hsu et al., Science 2016, DOI:10.1126/science.aaf5471"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="porous-pvdf-hfp-coating",
        name="Hierarchically Porous P(VdF-HFP) Radiative Cooling Textile",
        category="radiative_cooling",
        institution="Columbia University (Yang Group)",
        citation="Mandal et al., Science 362, 315-319 (2018), DOI:10.1126/science.aat9513",
        description=(
            "Micro-/nano-porous fluoropolymer coating yielding near-unity AM1.5G solar reflectance "
            "(0.96) and broadband sky-window thermal emission (0.97)."
        ),
        initial_version=MaterialVersionCreate(
            mode="opaque_emitter",
            clothing_insulation_clo=0.45,
            solar_reflectance=0.96,
            solar_transmittance=0.0,
            infrared_emissivity=0.97,
            infrared_emissivity_window=0.97,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=185.0,
            source_type="literature",
            source_reference="Mandal et al., Science 362, 315-319 (2018)",
            notes="High-reflectance daytime radiative cooling polymer architecture.",
            parameter_sources={
                "solar_reflectance": _lit("Mandal et al., Science 2018, DOI:10.1126/science.aat9513"),
                "infrared_emissivity": _lit("Mandal et al., Science 2018, DOI:10.1126/science.aat9513"),
                "infrared_emissivity_window": _lit("Mandal et al., Science 2018, DOI:10.1126/science.aat9513"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="tio2-pla-ptfe-metafabric",
        name="Hierarchical TiO2-PLA / PTFE Wearable Metafabric",
        category="radiative_cooling",
        institution="Huazhong Univ. of Science & Technology / Zhejiang Univ.",
        citation="Zeng et al., Science 373, 692-696 (2021), DOI:10.1126/science.abi5484",
        description=(
            "Woven TiO2-PLA composite fiber laminated with porous PTFE for full-band UV-Vis-NIR "
            "scattering (0.924), high MIR emission (0.945), and wearable breathability."
        ),
        initial_version=MaterialVersionCreate(
            mode="opaque_emitter",
            clothing_insulation_clo=0.42,
            evaporative_resistance_m2pa_w=16.5,
            solar_reflectance=0.924,
            solar_transmittance=0.01,
            infrared_emissivity=0.945,
            infrared_emissivity_window=0.945,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=170.0,
            source_type="literature",
            source_reference="Zeng et al., Science 373, 692-696 (2021)",
            notes="Large-scale woven radiative cooling metafabric validated in outdoor wear trials.",
            parameter_sources={
                "solar_reflectance": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
                "infrared_emissivity": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
                "infrared_emissivity_window": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="selective-mir-window-emitter",
        name="Selective 8-13 um Atmospheric-Window Emitter Textile",
        category="radiative_cooling",
        institution="ADR 0007 Selective Emitter Benchmark",
        citation="Raman et al., Nature 515, 540-544 (2014); Zhu et al., Science 373 (2021); ADR 0007",
        description=(
            "High emissivity inside the 8-13 um sky window (0.94) paired with low out-of-window "
            "emissivity (0.25) to reject parasitic longwave heat gain from hot air and ground."
        ),
        initial_version=MaterialVersionCreate(
            mode="hybrid",
            clothing_insulation_clo=0.40,
            solar_reflectance=0.93,
            solar_transmittance=0.0,
            infrared_emissivity=_SELECTIVE_BROADBAND_EPS,
            infrared_emissivity_window=_SELECTIVE_WINDOW_EPS,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=155.0,
            source_type="literature",
            source_reference="Zhu et al., Science 373, 337 (2021); ADR 0007",
            notes=(
                f"Selective emitter with window emissivity {_SELECTIVE_WINDOW_EPS} and "
                f"Planck-weighted 307 K broadband emissivity {_SELECTIVE_BROADBAND_EPS}."
            ),
            parameter_sources={
                "solar_reflectance": _lit("Selective photonic/polymer textile typical value"),
                "infrared_emissivity_window": _lit("8-13 um selective emitter (0.94), ADR 0007"),
                "infrared_emissivity": ParameterSource(
                    source_type="derived",
                    reference="Planck-weighted at 307 K from eps_W=0.94, eps_N=0.25 (ADR 0007)",
                ),
            },
        ),
    ),
    MaterialPresetItem(
        slug="asymmetric-two-zone-metafabric",
        name="Asymmetric Sky-Emitting / Ground-Shielding Two-Zone Garment",
        category="radiative_cooling",
        institution="ADR 0010 Directional Garment Benchmark",
        citation="ADR 0010; Asymmetric outdoor radiative-cooling garment architecture",
        description=(
            "Upper sky-facing garment zone emits strongly (0.95) while lower ground-facing zone "
            "uses low IR emissivity (0.18) to block thermal radiation from sun-heated pavement."
        ),
        initial_version=MaterialVersionCreate(
            mode="hybrid",
            clothing_insulation_clo=0.42,
            solar_reflectance=0.92,
            solar_transmittance=0.0,
            infrared_emissivity=0.95,
            infrared_emissivity_window=0.95,
            infrared_emissivity_ground_facing=0.18,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=165.0,
            source_type="literature",
            source_reference="ADR 0010 two-zone directional garment benchmark",
            notes="Suppresses upward longwave load from hot urban asphalt/desert ground.",
            parameter_sources={
                "solar_reflectance": _lit("High-albedo outer metafabric"),
                "infrared_emissivity": _lit("Sky-facing high-emissivity zone (ADR 0010)"),
                "infrared_emissivity_ground_facing": _lit("Ground-facing low-e shielding zone (ADR 0010)"),
            },
        ),
    ),
)


def list_material_presets() -> list[MaterialPresetItem]:
    return list(LITERATURE_MATERIAL_PRESETS)


def material_to_list_item(material: Material) -> MaterialListItem:
    latest = max(material.versions, key=lambda v: v.version_number, default=None)
    return MaterialListItem(
        id=material.id,
        name=material.name,
        slug=material.slug,
        institution=material.institution,
        is_archived=material.is_archived,
        latest_version_number=None if latest is None else latest.version_number,
        created_at=material.created_at,
        latest_mode=None if latest is None else latest.mode,
        clothing_insulation_clo=None if latest is None else latest.clothing_insulation_clo,
        solar_reflectance=None if latest is None else latest.solar_reflectance,
        infrared_emissivity=None if latest is None else latest.infrared_emissivity,
        infrared_emissivity_window=None if latest is None else latest.infrared_emissivity_window,
        infrared_transmittance=None if latest is None else latest.infrared_transmittance,
    )


def seed_material_presets(session: Session) -> MaterialPresetSeedResponse:
    """Idempotently seed all built-in literature presets missing by slug."""
    preset_slugs = [p.slug for p in LITERATURE_MATERIAL_PRESETS]
    existing_rows = session.scalars(
        select(Material)
        .options(selectinload(Material.versions))
        .where(Material.slug.in_(preset_slugs))
    ).all()
    by_slug = {m.slug: m for m in existing_rows}

    created_slugs: list[str] = []
    existing_slugs: list[str] = []

    for preset in LITERATURE_MATERIAL_PRESETS:
        if preset.slug in by_slug:
            existing_slugs.append(preset.slug)
            continue

        values = preset.initial_version.model_dump(mode="json")
        values["parameter_sources_json"] = values.pop("parameter_sources")
        values.pop("copy_spectra_from_version_id", None)

        material = Material(
            name=preset.name,
            slug=preset.slug,
            description=preset.description,
            institution=preset.institution,
        )
        material.versions.append(MaterialVersion(version_number=1, **values))
        session.add(material)
        created_slugs.append(preset.slug)

    if created_slugs:
        session.commit()

    reloaded = session.scalars(
        select(Material)
        .options(selectinload(Material.versions))
        .where(Material.slug.in_(preset_slugs))
        .execution_options(populate_existing=True)
    ).all()
    reload_by_slug = {m.slug: m for m in reloaded}
    ordered_items = [
        material_to_list_item(reload_by_slug[p.slug])
        for p in LITERATURE_MATERIAL_PRESETS
        if p.slug in reload_by_slug
    ]

    return MaterialPresetSeedResponse(
        created_count=len(created_slugs),
        existing_count=len(existing_slugs),
        created_slugs=created_slugs,
        existing_slugs=existing_slugs,
        items=ordered_items,
    )
