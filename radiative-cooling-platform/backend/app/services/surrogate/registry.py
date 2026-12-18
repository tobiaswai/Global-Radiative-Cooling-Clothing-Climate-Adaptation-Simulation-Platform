"""Model artifact storage. Artifacts are joblib pickles: load only server-made files."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from uuid import uuid4

import joblib

from app.schemas.surrogate import CURRENT_BUNDLE_FORMAT, SUPPORTED_BUNDLE_FORMATS
from app.services.surrogate.dataset_io import file_sha256


class SurrogateArtifactError(RuntimeError):
    pass


class SurrogateArtifactOutdatedError(SurrogateArtifactError):
    """The artifact was written by an older bundle format; the model must be retrained."""


def save_bundle(bundle: dict, path: Path) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.parent / f".t-{uuid4().hex[:12]}.tmp"
    try:
        joblib.dump(bundle, temporary, compress=3)
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
    return file_sha256(path)


@lru_cache(maxsize=4)
def load_bundle(path: str, sha256: str) -> dict:
    artifact = Path(path)
    if not artifact.exists():
        raise SurrogateArtifactError(f"artifact not found: {path}")
    if file_sha256(artifact) != sha256:
        raise SurrogateArtifactError(f"artifact checksum mismatch: {path}")
    bundle = joblib.load(artifact)
    version = bundle.get("format")
    if version not in SUPPORTED_BUNDLE_FORMATS:
        raise SurrogateArtifactOutdatedError(
            f"artifact format {version} is not supported (supported {sorted(SUPPORTED_BUNDLE_FORMATS)}, "
            f"current {CURRENT_BUNDLE_FORMAT}); retrain the model"
        )
    return bundle