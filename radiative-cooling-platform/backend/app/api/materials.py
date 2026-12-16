from typing import Annotated

from fastapi import (
    APIRouter, Depends, File, Form, HTTPException, Query, Response, UploadFile, status,
)

from sqlalchemy import delete, func, or_, select

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import (
    Session,
    selectinload,
)

from app.models.global_batch import GlobalBatchJob
from app.models.optimization_job import OptimizationJob
from app.models.simulation_job import SimulationJob

from app.db.session import get_db
from app.models.material import (
    Material,
    MaterialSpectrum,
    MaterialVersion,
)
from app.schemas.material import (
    InitialSpectrumPayload,
    MaterialCreate,
    MaterialListItem,
    MaterialListResponse,
    MaterialPresetItem,
    MaterialPresetSeedResponse,
    MaterialResponse,
    MaterialUpdate,
    MaterialVersionCreate,
    MaterialVersionResponse,
    SpectrumPoint,
    SpectrumResponse,
    SpectrumSummary,
    StandaloneSpectralDerivationResponse,
    MaterialVersionListItem,
    MaterialVersionListResponse,
)
from app.services.material_presets import (
    list_material_presets,
    material_to_list_item,
    seed_material_presets,
)
from app.services.material_resolution import (
    MaterialVersionNotFoundError,
    load_material_version,
    material_input_from_version,
)
from app.schemas.simulation import MaterialInput
from app.services.spectrum_parser import (
    parse_spectrum_csv,
)

from app.schemas.material import (
    SpectrumBandSummary,
    SolarSpectrumBandSummary,
    SpectralOpticalDerivation,
)
from app.services.planck import EMISSIVITY_REFERENCE_K
from app.services.solar_spectrum import (
    derive_version_optical_parameters,
    summarize_solar_spectrum,
)
from app.services.spectral_summary import summarize_ir_spectrum

router = APIRouter(
    prefix="/api/v1/materials",
    tags=["materials"],
)


def load_material(
    session: Session,
    material_id: str,
) -> Material | None:
    return session.scalar(
        select(Material)
        .options(
            selectinload(Material.versions)
            .selectinload(MaterialVersion.spectra)
        )
        .where(Material.id == material_id)
    )

def version_column_values(request: MaterialVersionCreate) -> dict:
    """Map the API payload to MaterialVersion column names."""
    values = request.model_dump(mode="json")
    values["parameter_sources_json"] = values.pop("parameter_sources")
    values.pop("copy_spectra_from_version_id", None)
    return values


@router.get(
    "/presets",
    response_model=list[MaterialPresetItem],
)
def get_material_presets() -> list[MaterialPresetItem]:
    """Curated literature radiative-cooling and baseline textile presets (Stage 24, ADR 0024)."""
    return list_material_presets()


@router.post(
    "/seed-presets",
    response_model=MaterialPresetSeedResponse,
)
def seed_presets(
    session: Session = Depends(get_db),
) -> MaterialPresetSeedResponse:
    """Idempotently seed missing literature textile presets into the database (Stage 24)."""
    return seed_material_presets(session)


@router.get(
    "/versions",
    response_model=MaterialVersionListResponse,
)
def list_material_versions(
    include_archived: bool = False,
    material_id: str | None = None,
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    session: Session = Depends(get_db),
) -> MaterialVersionListResponse:
    """Flat list of versions for simulation-form pickers (Stage 4)."""
    filters = []

    if not include_archived:
        filters.append(Material.is_archived.is_(False))

    if material_id:
        filters.append(MaterialVersion.material_id == material_id)

    total = session.scalar(
        select(func.count())
        .select_from(MaterialVersion)
        .join(MaterialVersion.material)
        .where(*filters)
    ) or 0

    versions = session.scalars(
        select(MaterialVersion)
        .join(MaterialVersion.material)
        .options(selectinload(MaterialVersion.material))
        .where(*filters)
        .order_by(
            Material.name.asc(),
            MaterialVersion.version_number.desc(),
        )
        .offset(offset)
        .limit(limit)
    ).all()

    return MaterialVersionListResponse(
        items=[
            MaterialVersionListItem(
                id=version.id,
                material_id=version.material_id,
                material_name=version.material.name,
                material_slug=version.material.slug,
                version_number=version.version_number,
                mode=version.mode,
                clothing_insulation_clo=version.clothing_insulation_clo,
                evaporative_resistance_m2pa_w=version.evaporative_resistance_m2pa_w,
                clothing_area_factor=version.clothing_area_factor,
                solar_reflectance=version.solar_reflectance,
                solar_transmittance=version.solar_transmittance,
                infrared_emissivity=version.infrared_emissivity,
                infrared_transmittance=version.infrared_transmittance,
                source_type=version.source_type,
                is_archived=version.material.is_archived,
                created_at=version.created_at,
                infrared_emissivity_window=version.infrared_emissivity_window,
                infrared_emissivity_ground_facing=version.infrared_emissivity_ground_facing,
            )
            for version in versions
        ],
        total=total,
        limit=limit,
        offset=offset,
    )

@router.post(
    "/derive-spectra",
    response_model=StandaloneSpectralDerivationResponse,
)
async def derive_standalone_spectra(
    solar_reflectance: UploadFile | None = File(default=None),
    solar_transmittance: UploadFile | None = File(default=None),
    mir_emissivity: UploadFile | None = File(default=None),
    mir_transmittance: UploadFile | None = File(default=None),
    temperature_k: float = Form(default=EMISSIVITY_REFERENCE_K, ge=200.0, le=400.0),
    elevation_m: float = Form(default=0.0, ge=0.0, le=6000.0),
    existing_solar_reflectance: float = Form(default=0.5, ge=0.0, le=1.0),
    existing_solar_transmittance: float = Form(default=0.0, ge=0.0, le=1.0),
    existing_infrared_emissivity: float = Form(default=0.9, ge=0.0, le=1.0),
    existing_infrared_transmittance: float = Form(default=0.0, ge=0.0, le=1.0),
) -> StandaloneSpectralDerivationResponse:
    """Stateless 1-step spectral CSV parsing and optical parameter derivation prior to v1 creation (Stage 28)."""
    uploads: list[tuple[str, UploadFile | None]] = [
        ("solar_reflectance", solar_reflectance),
        ("solar_transmittance", solar_transmittance),
        ("mir_emissivity", mir_emissivity),
        ("mir_transmittance", mir_transmittance),
    ]
    provided = [(spec_type, upload) for spec_type, upload in uploads if upload is not None]
    if not provided:
        raise HTTPException(status_code=422, detail="Upload at least one CSV spectrum file")

    spectra_map: dict[str, list[dict[str, float]]] = {}
    payloads: list[InitialSpectrumPayload] = []
    for spec_type, upload in provided:
        if not upload.filename or not upload.filename.lower().endswith(".csv"):
            raise HTTPException(
                status_code=422,
                detail=f"Spectrum '{spec_type}' must be a .csv file",
            )
        raw_bytes = await upload.read()
        try:
            parsed = parse_spectrum_csv(raw_bytes)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=f"{spec_type}: {error}") from error
        spectra_map[spec_type] = parsed.points
        payloads.append(
            InitialSpectrumPayload(
                spectrum_type=spec_type,  # type: ignore[arg-type]
                points=[SpectrumPoint(**pt) for pt in parsed.points],
                minimum_wavelength_um=parsed.minimum_wavelength_um,
                maximum_wavelength_um=parsed.maximum_wavelength_um,
                original_filename=upload.filename,
                file_checksum_sha256=parsed.checksum_sha256,
            )
        )

    derivation = derive_version_optical_parameters(
        spectra_map,
        material_version_id="preview",
        version_number=1,
        temperature_k=temperature_k,
        elevation_m=elevation_m,
        existing_solar_reflectance=existing_solar_reflectance,
        existing_solar_transmittance=existing_solar_transmittance,
        existing_infrared_emissivity=existing_infrared_emissivity,
        existing_infrared_transmittance=existing_infrared_transmittance,
    )
    return StandaloneSpectralDerivationResponse(derivation=derivation, spectra=payloads)


@router.post(
    "",
    response_model=MaterialResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_material(
    request: MaterialCreate,
    session: Session = Depends(get_db),
) -> MaterialResponse:
    if request.initial_spectra:
        seen_types = [s.spectrum_type for s in request.initial_spectra]
        if len(seen_types) != len(set(seen_types)):
            raise HTTPException(
                status_code=422,
                detail="Duplicate spectrum_type in initial_spectra",
            )

    material = Material(
        name=request.name,
        slug=request.slug,
        description=request.description,
        institution=request.institution,
    )

    version = MaterialVersion(
        version_number=1,
        **version_column_values(request.initial_version),
    )

    if request.initial_spectra:
        for spec in request.initial_spectra:
            pts = [pt.model_dump(mode="json") for pt in spec.points]
            version.spectra.append(
                MaterialSpectrum(
                    spectrum_type=spec.spectrum_type,
                    wavelength_unit="um",
                    points_json=pts,
                    point_count=len(pts),
                    minimum_wavelength_um=spec.minimum_wavelength_um,
                    maximum_wavelength_um=spec.maximum_wavelength_um,
                    original_filename=spec.original_filename,
                    file_checksum_sha256=spec.file_checksum_sha256,
                )
            )

    material.versions.append(version)
    session.add(material)

    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()

        raise HTTPException(
            status_code=409,
            detail="The material slug already exists",
        ) from error

    created = load_material(
        session,
        material.id,
    )

    if created is None:
        raise HTTPException(
            status_code=500,
            detail="Failed to reload the created material",
        )

    return MaterialResponse.model_validate(
        created
    )


@router.get(
    "",
    response_model=MaterialListResponse,
)
def list_materials(
    include_archived: bool = False,
    search: str | None = None,
    limit: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    offset: int = Query(
        default=0,
        ge=0,
    ),
    session: Session = Depends(get_db),
) -> MaterialListResponse:
    filters = []

    if not include_archived:
        filters.append(
            Material.is_archived.is_(False)
        )

    if search:
        filters.append(
            Material.name.ilike(
                f"%{search.strip()}%"
            )
        )

    total = session.scalar(
        select(func.count())
        .select_from(Material)
        .where(*filters)
    ) or 0

    materials = session.scalars(
        select(Material)
        .options(
            selectinload(Material.versions)
        )
        .where(*filters)
        .order_by(Material.created_at.desc())
        .offset(offset)
        .limit(limit)
    ).all()

    items = [material_to_list_item(material) for material in materials]

    return MaterialListResponse(
        items=items,
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{material_id}",
    response_model=MaterialResponse,
)
def get_material(
    material_id: str,
    session: Session = Depends(get_db),
) -> MaterialResponse:
    material = load_material(
        session,
        material_id,
    )

    if material is None:
        raise HTTPException(
            status_code=404,
            detail="Material not found",
        )

    return MaterialResponse.model_validate(
        material
    )


@router.patch("/{material_id}", response_model=MaterialResponse)
def update_material(
    material_id: str,
    request: MaterialUpdate,
    session: Session = Depends(get_db),
) -> MaterialResponse:
    material = session.get(Material, material_id)
    if material is None:
        raise HTTPException(status_code=404, detail="Material not found")

    for field, value in request.model_dump(exclude_unset=True).items():
        setattr(material, field, value)

    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(
            status_code=409, detail="Material update conflicts with existing data"
        ) from error

    return MaterialResponse.model_validate(load_material(session, material_id))

def count_material_references(session: Session, material_id: str) -> dict[str, int]:
    """Jobs whose control, RC, or optimization base garment used any version of this material."""
    version_ids = select(MaterialVersion.id).where(MaterialVersion.material_id == material_id)

    def count(model) -> int:
        return session.scalar(
            select(func.count()).select_from(model).where(
                or_(
                    model.control_material_version_id.in_(version_ids),
                    model.rc_material_version_id.in_(version_ids),
                )
            )
        ) or 0

    optimization_count = session.scalar(
        select(func.count()).select_from(OptimizationJob).where(
            or_(
                OptimizationJob.control_material_version_id.in_(version_ids),
                OptimizationJob.base_material_version_id.in_(version_ids),
            )
        )
    ) or 0

    return {
        "simulation_job_count": count(SimulationJob),
        "global_batch_count": count(GlobalBatchJob),
        "optimization_job_count": optimization_count,
    }


@router.delete(
    "/{material_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_material(material_id: str, session: Session = Depends(get_db)) -> Response:
    """Hard delete, only when no simulation references any of its versions.

    The job FKs are ON DELETE SET NULL, so deleting a referenced material would
    silently detach provenance. Referenced materials must be archived instead.
    """
    if session.get(Material, material_id) is None:
        raise HTTPException(status_code=404, detail="Material not found")

    references = count_material_references(session, material_id)
    if (
        references["simulation_job_count"]
        or references["global_batch_count"]
        or references["optimization_job_count"]
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "code": "MATERIAL_IN_USE",
                "message": (
                    "Versions of this material are referenced by "
                    f"{references['simulation_job_count']} simulation job(s), "
                    f"{references['global_batch_count']} global batch(es), and "
                    f"{references['optimization_job_count']} optimization job(s). "
                    "Archive it instead: archived materials are hidden from lists "
                    "and pickers but keep their provenance."
                ),
                **references,
            },
        )

    # Versions and spectra go with it via ON DELETE CASCADE.
    session.execute(delete(Material).where(Material.id == material_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.post(
    "/{material_id}/versions",
    response_model=MaterialVersionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_material_version(
    material_id: str,
    request: MaterialVersionCreate,
    session: Session = Depends(get_db),
) -> MaterialVersionResponse:
    material = session.get(
        Material,
        material_id,
    )

    if material is None:
        raise HTTPException(
            status_code=404,
            detail="Material not found",
        )

    latest_version = session.scalar(
        select(
            func.max(
                MaterialVersion.version_number
            )
        )
        .where(
            MaterialVersion.material_id
            == material_id
        )
    ) or 0

    version = MaterialVersion(
        material_id=material_id,
        version_number=latest_version + 1,
        **version_column_values(request),
    )

    if request.copy_spectra_from_version_id:
        source_version = session.get(MaterialVersion, request.copy_spectra_from_version_id)
        if source_version is None or source_version.material_id != material_id:
            raise HTTPException(
                status_code=404,
                detail="Source material version for spectrum copy not found on this material",
            )
        source_spectra = session.scalars(
            select(MaterialSpectrum).where(
                MaterialSpectrum.material_version_id == source_version.id
            )
        ).all()
        for spec in source_spectra:
            version.spectra.append(
                MaterialSpectrum(
                    spectrum_type=spec.spectrum_type,
                    wavelength_unit=spec.wavelength_unit,
                    points_json=list(spec.points_json),
                    point_count=spec.point_count,
                    minimum_wavelength_um=spec.minimum_wavelength_um,
                    maximum_wavelength_um=spec.maximum_wavelength_um,
                    original_filename=spec.original_filename,
                    file_checksum_sha256=spec.file_checksum_sha256,
                )
            )

    session.add(version)
    session.commit()
    reloaded = session.scalar(
        select(MaterialVersion)
        .options(selectinload(MaterialVersion.spectra))
        .where(MaterialVersion.id == version.id)
    )

    return MaterialVersionResponse.model_validate(
        reloaded or version
    )


@router.get(
    "/versions/{version_id}/simulation-input",
    response_model=MaterialInput,
)
def material_version_to_simulation_input(
    version_id: str,
    session: Session = Depends(get_db),
) -> MaterialInput:
    try:
        version = load_material_version(session, version_id)
    except MaterialVersionNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail="Material version not found",
        ) from error

    # MaterialVersionInvalidError propagates to the global 422 handler.
    return material_input_from_version(version)


@router.post(
    "/versions/{version_id}/spectra",
    response_model=SpectrumResponse,
)
async def upload_material_spectrum(
    version_id: str,
    spectrum_type: Annotated[
        str,
        Form(),
    ],
    file: Annotated[
        UploadFile,
        File(),
    ],
    session: Session = Depends(get_db),
) -> SpectrumResponse:
    allowed_types = {
        "solar_reflectance",
        "solar_transmittance",
        "mir_emissivity",
        "mir_transmittance",
    }

    if spectrum_type not in allowed_types:
        raise HTTPException(
            status_code=422,
            detail="Unsupported spectrum type",
        )

    version = session.get(
        MaterialVersion,
        version_id,
    )

    if version is None:
        raise HTTPException(
            status_code=404,
            detail="Material version not found",
        )

    if not file.filename:
        raise HTTPException(
            status_code=422,
            detail="Missing filename",
        )

    if not file.filename.lower().endswith(
        ".csv"
    ):
        raise HTTPException(
            status_code=422,
            detail="Only CSV files are accepted",
        )

    file_bytes = await file.read()

    try:
        parsed = parse_spectrum_csv(
            file_bytes
        )
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    spectrum = session.scalar(
        select(MaterialSpectrum)
        .where(
            MaterialSpectrum.material_version_id
            == version_id,
            MaterialSpectrum.spectrum_type
            == spectrum_type,
        )
    )

    if spectrum is None:
        spectrum = MaterialSpectrum(
            material_version_id=version_id,
            spectrum_type=spectrum_type,
            wavelength_unit="um",
            points_json=parsed.points,
            point_count=len(parsed.points),
            minimum_wavelength_um=(
                parsed.minimum_wavelength_um
            ),
            maximum_wavelength_um=(
                parsed.maximum_wavelength_um
            ),
            original_filename=file.filename,
            file_checksum_sha256=(
                parsed.checksum_sha256
            ),
        )

        session.add(spectrum)
    else:
        spectrum.points_json = parsed.points
        spectrum.point_count = len(
            parsed.points
        )
        spectrum.minimum_wavelength_um = (
            parsed.minimum_wavelength_um
        )
        spectrum.maximum_wavelength_um = (
            parsed.maximum_wavelength_um
        )
        spectrum.original_filename = (
            file.filename
        )
        spectrum.file_checksum_sha256 = (
            parsed.checksum_sha256
        )

    session.commit()
    session.refresh(spectrum)

    return SpectrumResponse(
        summary=SpectrumSummary.model_validate(
            spectrum
        ),
        points=parsed.points,
    )


@router.get(
    "/versions/{version_id}/spectra/{spectrum_type}",
    response_model=SpectrumResponse,
)
def get_material_spectrum(
    version_id: str,
    spectrum_type: str,
    session: Session = Depends(get_db),
) -> SpectrumResponse:
    spectrum = session.scalar(
        select(MaterialSpectrum)
        .where(
            MaterialSpectrum.material_version_id
            == version_id,
            MaterialSpectrum.spectrum_type
            == spectrum_type,
        )
    )

    if spectrum is None:
        raise HTTPException(
            status_code=404,
            detail="Spectrum data not found",
        )

    return SpectrumResponse(
        summary=SpectrumSummary.model_validate(
            spectrum
        ),
        points=spectrum.points_json,
    )

@router.get(
    "/versions/{version_id}/spectra/{spectrum_type}/band-summary",
    response_model=SpectrumBandSummary,
)
def get_spectrum_band_summary(
    version_id: str,
    spectrum_type: str,
    temperature_k: float = Query(default=EMISSIVITY_REFERENCE_K, ge=200.0, le=400.0),
    session: Session = Depends(get_db),
) -> SpectrumBandSummary:
    if spectrum_type not in {"mir_emissivity", "mir_transmittance"}:
        raise HTTPException(status_code=422, detail="Band summary is defined for IR spectra only")

    spectrum = session.scalar(
        select(MaterialSpectrum).where(
            MaterialSpectrum.material_version_id == version_id,
            MaterialSpectrum.spectrum_type == spectrum_type,
        )
    )
    if spectrum is None:
        raise HTTPException(status_code=404, detail="Spectrum data not found")

    return summarize_ir_spectrum(
        spectrum.points_json, spectrum_type=spectrum_type, temperature_k=temperature_k
    )


@router.get(
    "/versions/{version_id}/spectra/{spectrum_type}/solar-summary",
    response_model=SolarSpectrumBandSummary,
)
def get_solar_spectrum_summary(
    version_id: str,
    spectrum_type: str,
    elevation_m: float = Query(default=0.0, ge=0.0, le=6000.0),
    session: Session = Depends(get_db),
) -> SolarSpectrumBandSummary:
    if spectrum_type not in {"solar_reflectance", "solar_transmittance"}:
        raise HTTPException(
            status_code=422,
            detail="Solar summary is defined for solar_reflectance and solar_transmittance only",
        )

    spectrum = session.scalar(
        select(MaterialSpectrum).where(
            MaterialSpectrum.material_version_id == version_id,
            MaterialSpectrum.spectrum_type == spectrum_type,
        )
    )
    if spectrum is None:
        raise HTTPException(status_code=404, detail="Spectrum data not found")

    return summarize_solar_spectrum(
        spectrum.points_json,
        spectrum_type=spectrum_type,  # type: ignore[arg-type]
        elevation_m=elevation_m,
    )


@router.get(
    "/versions/{version_id}/spectral-derivation",
    response_model=SpectralOpticalDerivation,
)
def get_version_spectral_derivation(
    version_id: str,
    temperature_k: float = Query(default=EMISSIVITY_REFERENCE_K, ge=200.0, le=400.0),
    elevation_m: float = Query(default=0.0, ge=0.0, le=6000.0),
    session: Session = Depends(get_db),
) -> SpectralOpticalDerivation:
    version = session.get(MaterialVersion, version_id)
    if version is None:
        raise HTTPException(status_code=404, detail="Material version not found")

    spectra = session.scalars(
        select(MaterialSpectrum).where(MaterialSpectrum.material_version_id == version_id)
    ).all()
    spectra_map = {spec.spectrum_type: spec.points_json for spec in spectra}
    return derive_version_optical_parameters(
        spectra_map,
        material_version_id=version.id,
        version_number=version.version_number,
        temperature_k=temperature_k,
        elevation_m=elevation_m,
        existing_solar_reflectance=version.solar_reflectance,
        existing_solar_transmittance=version.solar_transmittance,
        existing_infrared_emissivity=version.infrared_emissivity,
        existing_infrared_transmittance=version.infrared_transmittance,
    )