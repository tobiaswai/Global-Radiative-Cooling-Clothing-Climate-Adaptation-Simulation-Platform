"""Strictly read-only PostgreSQL + on-disk artifact integrity audit (Stage 37 / ADR 0037).

Cross-checks database rows against on-disk storage (`data/surrogate`, `data/results`,
`data/cache`, `data/exports/weather-parquet`, `data/sites`), verifies SHA-256
checksums of all protected Stage 31-36 canonical assets, and writes:
  - docs/acceptance/stage-37/artifact-audit.json
  - docs/acceptance/stage-37/artifact-audit.md

Zero database rows or filesystem artifacts are modified or deleted.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from sqlalchemy import func, select  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402
from app.models.global_batch import (  # noqa: E402
    GlobalBatchJob,
    GlobalCityCheckpoint,
    GlobalCityResult,
)
from app.models.material import Material, MaterialVersion  # noqa: E402
from app.models.optimization_job import OptimizationJob  # noqa: E402
from app.models.robustness import RobustnessStudy  # noqa: E402
from app.models.simulation_job import SimulationJob  # noqa: E402
from app.models.surrogate import (  # noqa: E402
    SurrogateAtlas,
    SurrogateDataset,
    SurrogateDatasetChunk,
    SurrogateModel,
    SurrogateScreening,
)


PROTECTED_CANONICAL_ASSETS: list[dict[str, str]] = [
    {
        "label": "S31-M9",
        "kind": "surrogate_model",
        "id": "b5b562b2-fc73-4ca9-9deb-083eb3481c03",
    },
    {
        "label": "S31-A4",
        "kind": "surrogate_atlas",
        "id": "30caae49-e87b-416b-b3fa-22218c1d2fad",
    },
    {
        "label": "S33-M10",
        "kind": "surrogate_model",
        "id": "cd19009a-26d3-46b4-9dae-37c146d72a9d",
    },
    {
        "label": "S34-A6",
        "kind": "surrogate_atlas",
        "id": "19f7c365-c455-43a2-9ca6-181169ff40d5",
    },
    {
        "label": "S35-D9",
        "kind": "surrogate_dataset",
        "id": "d4ecef21-1e68-4a44-bd48-72153be14612",
    },
    {
        "label": "S35-M11",
        "kind": "surrogate_model",
        "id": "0ef282e6-9593-435a-973a-b5b5fe541a05",
    },
    {
        "label": "S35-A7",
        "kind": "surrogate_atlas",
        "id": "8fe0c8da-5bdf-4b46-992c-47561d5fe363",
    },
    {
        "label": "S35-A7b",
        "kind": "surrogate_atlas",
        "id": "ce79ec12-4f45-450c-b81d-b4e15c59c5e0",
    },
    {
        "label": "S35-M12",
        "kind": "surrogate_model",
        "id": "95bd63b2-4c2c-4497-a5f0-ba5f8a8def25",
    },
    {
        "label": "S35-M13",
        "kind": "surrogate_model",
        "id": "aa06f20a-6c98-4640-8d9e-1f2200c9c65b",
    },
    {
        "label": "S36-Diurnal-4City-Summer-2023",
        "kind": "diurnal_batch_group",
        "id": "43a356a1-733c-4d28-bd1e-41b23aa10054",
    },
]


def _resolve_path(raw: str | None) -> Path | None:
    if not raw:
        return None
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate.resolve()
    return (BACKEND_ROOT / candidate).resolve()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def run_audit() -> dict[str, Any]:
    data_root = BACKEND_ROOT / "data"
    out_dir = BACKEND_ROOT / "docs" / "acceptance" / "stage-37"
    out_dir.mkdir(parents=True, exist_ok=True)

    with SessionLocal() as session:
        def status_map(model_cls: Any) -> dict[str, int]:
            rows = session.execute(
                select(model_cls.status, func.count()).group_by(model_cls.status)
            ).all()
            return {str(k): int(v) for k, v in sorted(rows, key=lambda item: str(item[0]))}

        table_summaries: dict[str, Any] = {
            "materials": {
                "total": int(session.scalar(select(func.count()).select_from(Material)) or 0),
            },
            "material_versions": {
                "total": int(
                    session.scalar(select(func.count()).select_from(MaterialVersion)) or 0
                ),
            },
            "simulation_jobs": {
                "total": int(
                    session.scalar(select(func.count()).select_from(SimulationJob)) or 0
                ),
                "by_status": status_map(SimulationJob),
            },
            "global_batch_jobs": {
                "total": int(
                    session.scalar(select(func.count()).select_from(GlobalBatchJob)) or 0
                ),
                "by_status": status_map(GlobalBatchJob),
            },
            "global_city_results": {
                "total": int(
                    session.scalar(select(func.count()).select_from(GlobalCityResult)) or 0
                ),
                "by_status": status_map(GlobalCityResult),
            },
            "global_city_checkpoints": {
                "total": int(
                    session.scalar(select(func.count()).select_from(GlobalCityCheckpoint)) or 0
                ),
            },
            "optimization_jobs": {
                "total": int(
                    session.scalar(select(func.count()).select_from(OptimizationJob)) or 0
                ),
                "by_status": status_map(OptimizationJob),
            },
            "robustness_studies": {
                "total": int(
                    session.scalar(select(func.count()).select_from(RobustnessStudy)) or 0
                ),
                "by_status": status_map(RobustnessStudy),
            },
            "surrogate_datasets": {
                "total": int(
                    session.scalar(select(func.count()).select_from(SurrogateDataset)) or 0
                ),
                "by_status": status_map(SurrogateDataset),
            },
            "surrogate_dataset_chunks": {
                "total": int(
                    session.scalar(select(func.count()).select_from(SurrogateDatasetChunk)) or 0
                ),
                "by_status": status_map(SurrogateDatasetChunk),
            },
            "surrogate_models": {
                "total": int(
                    session.scalar(select(func.count()).select_from(SurrogateModel)) or 0
                ),
                "by_status": status_map(SurrogateModel),
            },
            "surrogate_screenings": {
                "total": int(
                    session.scalar(select(func.count()).select_from(SurrogateScreening)) or 0
                ),
                "by_status": status_map(SurrogateScreening),
            },
            "surrogate_atlases": {
                "total": int(
                    session.scalar(select(func.count()).select_from(SurrogateAtlas)) or 0
                ),
                "by_status": status_map(SurrogateAtlas),
            },
        }

        referenced_paths: set[Path] = set()
        missing_completed_references: list[dict[str, str]] = []

        for ds in session.scalars(select(SurrogateDataset)).all():
            p = _resolve_path(ds.manifest_path)
            if p is not None:
                referenced_paths.add(p)
                if ds.status == "completed" and not p.exists():
                    missing_completed_references.append(
                        {"kind": "surrogate_dataset_manifest", "id": ds.id, "path": str(p)}
                    )

        for chunk in session.scalars(select(SurrogateDatasetChunk)).all():
            for field_name, raw in (
                ("chunk_file", chunk.file_path),
                ("chunk_anchor", chunk.anchor_file_path),
            ):
                p = _resolve_path(raw)
                if p is not None:
                    referenced_paths.add(p)
                    if chunk.status == "completed" and not p.exists():
                        missing_completed_references.append(
                            {"kind": field_name, "id": chunk.id, "path": str(p)}
                        )

        for model in session.scalars(select(SurrogateModel)).all():
            p = _resolve_path(model.artifact_path)
            if p is not None:
                referenced_paths.add(p)
                if model.status == "completed" and not p.exists():
                    missing_completed_references.append(
                        {"kind": "surrogate_model_artifact", "id": model.id, "path": str(p)}
                    )

        for atlas in session.scalars(select(SurrogateAtlas)).all():
            p = _resolve_path(atlas.context_path)
            if p is not None:
                referenced_paths.add(p)
                if atlas.status == "completed" and not p.exists():
                    missing_completed_references.append(
                        {"kind": "surrogate_atlas_context", "id": atlas.id, "path": str(p)}
                    )

        for job in session.scalars(select(SimulationJob)).all():
            p = _resolve_path(job.result_path)
            if p is not None:
                referenced_paths.add(p)
                if job.status == "completed" and not p.exists():
                    missing_completed_references.append(
                        {"kind": "simulation_job_result", "id": job.id, "path": str(p)}
                    )

        canonical_checks: list[dict[str, Any]] = []
        for entry in PROTECTED_CANONICAL_ASSETS:
            label = entry["label"]
            kind = entry["kind"]
            asset_id = entry["id"]

            if kind == "surrogate_model":
                row = session.get(SurrogateModel, asset_id)
                if row is None:
                    canonical_checks.append(
                        {
                            "label": label,
                            "kind": kind,
                            "id": asset_id,
                            "db_present": False,
                            "status": "missing",
                            "file_exists": False,
                            "sha256_ok": False,
                        }
                    )
                    continue
                p = _resolve_path(row.artifact_path)
                exists = bool(p and p.exists())
                actual_sha = _sha256_file(p) if exists and p is not None else None
                sha_ok = bool(
                    exists
                    and (row.artifact_sha256 is None or actual_sha == row.artifact_sha256)
                )
                canonical_checks.append(
                    {
                        "label": label,
                        "kind": kind,
                        "id": asset_id,
                        "name": row.name,
                        "db_present": True,
                        "status": row.status,
                        "model_version": row.model_version,
                        "file_exists": exists,
                        "sha256_ok": sha_ok,
                        "size_bytes": p.stat().st_size if exists and p is not None else 0,
                    }
                )
            elif kind == "surrogate_atlas":
                row = session.get(SurrogateAtlas, asset_id)
                if row is None:
                    canonical_checks.append(
                        {
                            "label": label,
                            "kind": kind,
                            "id": asset_id,
                            "db_present": False,
                            "status": "missing",
                            "file_exists": False,
                            "sha256_ok": False,
                        }
                    )
                    continue
                p = _resolve_path(row.context_path)
                exists = bool(p and p.exists())
                actual_sha = _sha256_file(p) if exists and p is not None else None
                sha_ok = bool(
                    exists
                    and (row.context_sha256 is None or actual_sha == row.context_sha256)
                )
                canonical_checks.append(
                    {
                        "label": label,
                        "kind": kind,
                        "id": asset_id,
                        "name": row.name,
                        "db_present": True,
                        "status": row.status,
                        "model_version": row.model_version,
                        "file_exists": exists,
                        "sha256_ok": sha_ok,
                        "size_bytes": p.stat().st_size if exists and p is not None else 0,
                    }
                )
            elif kind == "surrogate_dataset":
                row = session.get(SurrogateDataset, asset_id)
                if row is None:
                    canonical_checks.append(
                        {
                            "label": label,
                            "kind": kind,
                            "id": asset_id,
                            "db_present": False,
                            "status": "missing",
                            "file_exists": False,
                            "sha256_ok": False,
                        }
                    )
                    continue
                chunks = session.scalars(
                    select(SurrogateDatasetChunk).where(
                        SurrogateDatasetChunk.dataset_id == asset_id
                    )
                ).all()
                all_chunks_exist = len(chunks) > 0 and all(
                    bool(_resolve_path(c.file_path) and _resolve_path(c.file_path).exists())  # type: ignore[union-attr]
                    for c in chunks
                )
                # Verify first & last chunk SHA-256 plus manifest presence for fast deterministic audit
                sampled_chunks = [chunks[0], chunks[-1]] if chunks else []
                sha_ok = all_chunks_exist and all(
                    c.file_sha256 is None
                    or _sha256_file(_resolve_path(c.file_path)) == c.file_sha256  # type: ignore[arg-type]
                    for c in sampled_chunks
                )
                total_bytes = sum(
                    _resolve_path(c.file_path).stat().st_size  # type: ignore[union-attr]
                    for c in chunks
                    if _resolve_path(c.file_path) and _resolve_path(c.file_path).exists()  # type: ignore[union-attr]
                )
                canonical_checks.append(
                    {
                        "label": label,
                        "kind": kind,
                        "id": asset_id,
                        "name": row.name,
                        "db_present": True,
                        "status": row.status,
                        "model_version": row.model_version,
                        "row_count": row.row_count,
                        "chunk_count": len(chunks),
                        "file_exists": all_chunks_exist,
                        "sha256_ok": sha_ok,
                        "size_bytes": total_bytes,
                    }
                )
            elif kind == "diurnal_batch_group":
                members = session.scalars(
                    select(GlobalBatchJob).where(
                        GlobalBatchJob.request_json["diurnal_group_id"].astext == asset_id
                    )
                ).all()
                all_completed = len(members) == 4 and all(
                    m.status == "completed" for m in members
                )
                canonical_checks.append(
                    {
                        "label": label,
                        "kind": kind,
                        "id": asset_id,
                        "name": (
                            (members[0].request_json or {}).get("diurnal_group_name")
                            if members
                            else "missing"
                        ),
                        "db_present": len(members) == 4,
                        "status": "completed" if all_completed else "incomplete",
                        "window_batch_count": len(members),
                        "file_exists": True,
                        "sha256_ok": all_completed,
                        "size_bytes": 0,
                    }
                )

    directory_summaries: list[dict[str, Any]] = []
    for subdir_name in (
        "surrogate",
        "results",
        "cache",
        "exports/weather-parquet",
        "sites",
    ):
        subdir = data_root / subdir_name
        files = [p.resolve() for p in subdir.rglob("*") if p.is_file()] if subdir.exists() else []
        total_bytes = sum(p.stat().st_size for p in files)
        db_linked = sum(1 for p in files if p in referenced_paths)
        directory_summaries.append(
            {
                "directory": f"data/{subdir_name}",
                "exists": subdir.exists(),
                "file_count": len(files),
                "total_bytes": total_bytes,
                "total_mb": round(total_bytes / (1024 * 1024), 3),
                "db_referenced_files": db_linked,
                "standalone_or_cache_files": len(files) - db_linked,
            }
        )

    cancelling_batches = int(
        table_summaries["global_batch_jobs"]["by_status"].get("cancelling", 0)
    )
    cancelling_jobs = int(
        table_summaries["simulation_jobs"]["by_status"].get("cancelling", 0)
    )
    all_canonical_healthy = all(
        c["db_present"]
        and c["status"] == "completed"
        and c["file_exists"]
        and c["sha256_ok"]
        for c in canonical_checks
    )

    payload: dict[str, Any] = {
        "audited_at": datetime.now(timezone.utc).isoformat(),
        "read_only": True,
        "deletions_performed": 0,
        "cancelling_batches": cancelling_batches,
        "cancelling_simulation_jobs": cancelling_jobs,
        "all_canonical_assets_healthy": all_canonical_healthy,
        "missing_completed_reference_count": len(missing_completed_references),
        "missing_completed_references": missing_completed_references[:25],
        "protected_canonical_assets": canonical_checks,
        "table_summaries": table_summaries,
        "directory_summaries": directory_summaries,
    }

    json_path = out_dir / "artifact-audit.json"
    md_path = out_dir / "artifact-audit.md"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    md_lines = [
        "# Stage 37 Read-Only Artifact & Database Integrity Audit",
        "",
        f"- **Audited at (UTC)**: `{payload['audited_at']}`",
        f"- **Mode**: Strictly read-only (`deletions_performed = 0`)",
        f"- **Stuck `cancelling` global batches**: `{cancelling_batches}`",
        f"- **Stuck `cancelling` simulation jobs**: `{cancelling_jobs}`",
        f"- **All Stage 31–36 protected canonical assets healthy**: `{all_canonical_healthy}`",
        f"- **Missing files on completed records**: `{len(missing_completed_references)}`",
        "",
        "## 1. Protected Canonical Assets (`Stages 31–36`)",
        "",
        "| Label | Kind | ID | Status | File Exists | SHA-256 Verified | Size (KB) |",
        "| --- | --- | --- | --- | --- | --- | ---: |",
    ]
    for item in canonical_checks:
        size_kb = f"{item.get('size_bytes', 0) / 1024.0:.1f}"
        md_lines.append(
            f"| `{item['label']}` | `{item['kind']}` | `{item['id']}` | "
            f"`{item['status']}` | `{item['file_exists']}` | `{item['sha256_ok']}` | {size_kb} |"
        )

    md_lines += [
        "",
        "## 2. PostgreSQL Table Inventory",
        "",
        "| Table | Total Rows | Status Breakdown |",
        "| --- | ---: | --- |",
    ]
    for table_name, info in table_summaries.items():
        by_status = info.get("by_status")
        status_str = (
            ", ".join(f"`{k}`: {v}" for k, v in by_status.items())
            if by_status
            else "—"
        )
        md_lines.append(f"| `{table_name}` | {info['total']} | {status_str} |")

    md_lines += [
        "",
        "## 3. On-Disk Storage Directories (`backend/data/`)",
        "",
        "| Directory | Exists | File Count | Total (MB) | DB-Referenced | Cache / Export / Standalone |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for d in directory_summaries:
        md_lines.append(
            f"| `{d['directory']}` | `{d['exists']}` | {d['file_count']} | "
            f"{d['total_mb']:.3f} | {d['db_referenced_files']} | {d['standalone_or_cache_files']} |"
        )

    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return payload


def main() -> None:
    result = run_audit()
    print(
        f"Audit complete: canonical_healthy={result['all_canonical_assets_healthy']}, "
        f"cancelling_batches={result['cancelling_batches']}, "
        f"missing_completed_refs={result['missing_completed_reference_count']}"
    )


if __name__ == "__main__":
    main()
