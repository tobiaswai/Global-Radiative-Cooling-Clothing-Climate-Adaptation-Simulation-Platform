"""Export indexed cached weather JSON payloads to partitioned Apache Parquet (Stage 36, ADR 0036).

Partition layout:
    <output_dir>/source=<source_id>/city_id=<city_id>/year=<YYYY>/part.parquet
    <output_dir>/manifest.json

Uses short same-directory atomic temp files (``.t-<hex>.tmp``) so long ``grid_*`` site IDs
remain safely below Windows ``MAX_PATH`` (260 chars).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

import pandas as pd

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.cities import CityConfig, get_city  # noqa: E402
from app.core.config import BACKEND_DIRECTORY  # noqa: E402
from app.services.weather import CACHE_DIRECTORY, read_cached_payload  # noqa: E402
from app.services.weather_catalog import DEFAULT_SOURCE_ID, list_catalog  # noqa: E402
from app.services.weather_prefetch import WEATHER_HISTORY_CSV_HEADERS  # noqa: E402
from app.services.weather_quality import DEFAULT_STEP_SECONDS, normalize_timeline  # noqa: E402
from app.services.weather_sources import get_provider  # noqa: E402

DEFAULT_PARQUET_EXPORT_DIR = BACKEND_DIRECTORY / "data" / "exports" / "weather-parquet"
PARQUET_COLUMNS: list[str] = [*WEATHER_HISTORY_CSV_HEADERS, "payload_sha256"]


def _resolve_city_config(entry: dict[str, Any], payload: dict[str, Any]) -> CityConfig:
    city_id = str(entry.get("city_id") or "")
    try:
        return get_city(city_id)
    except ValueError:
        tz = str(payload.get("timezone") or "UTC")
        if tz in ("GMT", "Etc/GMT", ""):
            tz = "UTC"
        lat = float(entry.get("latitude") if entry.get("latitude") is not None else payload.get("latitude", 0.0))
        lon = float(entry.get("longitude") if entry.get("longitude") is not None else payload.get("longitude", 0.0))
        elev = float(entry.get("elevation_m") if entry.get("elevation_m") is not None else payload.get("elevation", 0.0))
        return CityConfig(
            id=city_id,
            name=city_id,
            country="Global Land Grid" if city_id.startswith("grid_") else "Custom",
            latitude=lat,
            longitude=lon,
            elevation_m=elev,
            timezone=tz,
            climate_type="Gridded Reanalysis",
        )


def _write_parquet_atomic(df: pd.DataFrame, target_path: Path) -> int:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target_path.parent / f".t-{uuid4().hex[:10]}.tmp"
    try:
        df.to_parquet(tmp_path, engine="pyarrow", compression="zstd", index=False)
        os.replace(tmp_path, target_path)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise
    return target_path.stat().st_size


def export_catalog_to_parquet(
    cache_dir: Path | None = None,
    output_dir: Path | None = None,
    *,
    city_ids: Sequence[str] | None = None,
    sources: Sequence[str] | None = None,
    years: Sequence[int] | None = None,
) -> dict[str, Any]:
    src_dir = cache_dir if cache_dir is not None else CACHE_DIRECTORY
    out_dir = output_dir if output_dir is not None else DEFAULT_PARQUET_EXPORT_DIR

    city_filter = {c.strip().lower() for c in city_ids} if city_ids else None
    source_filter = {s.strip() for s in sources} if sources else None
    year_filter = {int(y) for y in years} if years else None

    entries, unindexed = list_catalog(src_dir)
    # Order oldest-to-newest by recorded_at so newer covering refreshes supersede older duplicates.
    ordered_entries = sorted(entries, key=lambda e: str(e.get("recorded_at") or ""))

    partitions: dict[tuple[str, str, int], dict[str, dict[str, Any]]] = {}
    scanned_files = 0
    skipped_files = 0

    for entry in ordered_entries:
        cid = str(entry.get("city_id") or "").strip().lower()
        sid = str(entry.get("source") or DEFAULT_SOURCE_ID)
        if not cid:
            continue
        if city_filter is not None and cid not in city_filter:
            continue
        if source_filter is not None and sid not in source_filter:
            continue

        cache_path = src_dir / str(entry.get("cache_file") or "")
        payload = read_cached_payload(cache_path)
        if payload is None:
            skipped_files += 1
            continue

        try:
            provider = get_provider(sid)
            city_cfg = _resolve_city_config(entry, payload)
            raw_pts = provider.parse(payload, city_cfg)
            cleaned_pts, _ = normalize_timeline(raw_pts, expected_step_seconds=DEFAULT_STEP_SECONDS)
        except Exception:  # noqa: BLE001
            skipped_files += 1
            continue

        scanned_files += 1
        digest = entry.get("payload_sha256")
        for pt in cleaned_pts:
            yr = int(pt.timestamp.year)
            if year_filter is not None and yr not in year_filter:
                continue
            ts_iso = pt.timestamp.isoformat()
            partitions.setdefault((sid, cid, yr), {})[ts_iso] = {
                "timestamp": ts_iso,
                "city_id": cid,
                "source_id": sid,
                "air_temperature_c": float(pt.air_temperature_c),
                "relative_humidity_percent": float(pt.relative_humidity_percent),
                "wind_speed_m_s": float(pt.wind_speed_m_s),
                "ghi_w_m2": float(pt.ghi_w_m2),
                "direct_radiation_w_m2": float(pt.direct_radiation_w_m2),
                "diffuse_radiation_w_m2": float(pt.diffuse_radiation_w_m2),
                "dni_w_m2": float(pt.dni_w_m2),
                "cloud_cover_percent": (
                    None if pt.cloud_cover_percent is None else float(pt.cloud_cover_percent)
                ),
                "soil_temperature_c": (
                    None if pt.soil_temperature_c is None else float(pt.soil_temperature_c)
                ),
                "longwave_down_w_m2": (
                    None if pt.longwave_down_w_m2 is None else float(pt.longwave_down_w_m2)
                ),
                "payload_sha256": digest,
            }

    out_dir.mkdir(parents=True, exist_ok=True)
    partition_records: list[dict[str, Any]] = []
    total_rows = 0
    total_bytes = 0

    for (sid, cid, yr) in sorted(partitions.keys()):
        row_map = partitions[(sid, cid, yr)]
        ordered_rows = [row_map[k] for k in sorted(row_map.keys())]
        df = pd.DataFrame(ordered_rows, columns=PARQUET_COLUMNS)
        rel_path = Path(f"source={sid}") / f"city_id={cid}" / f"year={yr}" / "part.parquet"
        full_path = out_dir / rel_path
        byte_size = _write_parquet_atomic(df, full_path)
        total_rows += len(ordered_rows)
        total_bytes += byte_size
        partition_records.append(
            {
                "source": sid,
                "city_id": cid,
                "year": yr,
                "row_count": len(ordered_rows),
                "byte_size": byte_size,
                "relative_path": rel_path.as_posix(),
            }
        )

    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "cache_directory": str(src_dir),
        "output_directory": str(out_dir),
        "scanned_cache_files": scanned_files,
        "skipped_cache_files": skipped_files,
        "unindexed_cache_files": unindexed,
        "partition_count": len(partition_records),
        "total_rows": total_rows,
        "total_parquet_bytes": total_bytes,
        "columns": PARQUET_COLUMNS,
        "partitions": partition_records,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_tmp = out_dir / f".t-{uuid4().hex[:10]}.tmp"
    try:
        manifest_tmp.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        os.replace(manifest_tmp, manifest_path)
    except Exception:
        manifest_tmp.unlink(missing_ok=True)
        raise

    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Export cached weather catalog to partitioned Parquet.")
    parser.add_argument("--cache-dir", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--city-id", action="append", dest="city_ids", default=None)
    parser.add_argument("--source", action="append", dest="sources", default=None)
    parser.add_argument("--year", action="append", type=int, dest="years", default=None)
    args = parser.parse_args()

    manifest = export_catalog_to_parquet(
        cache_dir=args.cache_dir,
        output_dir=args.output_dir,
        city_ids=args.city_ids,
        sources=args.sources,
        years=args.years,
    )
    print(
        f"Exported {manifest['partition_count']} Parquet partition(s), "
        f"{manifest['total_rows']} hourly rows ({manifest['total_parquet_bytes']} bytes) "
        f"-> {manifest['output_directory']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
