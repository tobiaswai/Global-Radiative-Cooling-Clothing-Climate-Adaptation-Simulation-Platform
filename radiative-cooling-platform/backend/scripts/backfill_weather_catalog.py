"""Best-effort catalog sidecars for weather cache files written before Stage 22.

The cache key is a hash, so the request is reconstructed from the payload:
the nearest registered site within 0.3 deg, the source from the payload shape
(Open-Meteo: ``hourly``; NASA POWER: ``properties.parameter``) and the optional
variables present. Files that cannot be attributed are listed and skipped.

    python scripts/backfill_weather_catalog.py [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.core.cities import list_cities  # noqa: E402
from app.services.weather import CACHE_DIRECTORY  # noqa: E402
from app.services.weather_catalog import SIDECAR_SUFFIX, record_catalog_entry, sidecar_path  # noqa: E402
from app.services.weather_quality import DEFAULT_STEP_SECONDS, normalize_timeline, payload_sha256  # noqa: E402
from app.services.weather_sources import get_provider  # noqa: E402
from app.services.weather_sources.nasa_power import OPTIONAL_PARAMETERS  # noqa: E402

MAX_DISTANCE_DEG = 0.3
OPEN_METEO_OPTIONAL = ("cloud_cover", "soil_temperature_0_to_7cm")


def nearest_city(latitude: float, longitude: float):
    best = min(list_cities(include_archived=True),
               key=lambda c: (c.latitude - latitude) ** 2 + (c.longitude - longitude) ** 2)
    distance = ((best.latitude - latitude) ** 2 + (best.longitude - longitude) ** 2) ** 0.5
    return best if distance <= MAX_DISTANCE_DEG else None


def describe(payload: dict):
    if "hourly" in payload:
        hourly = payload["hourly"]
        times = hourly.get("time") or []
        params = {"start_date": times[0][:10], "end_date": times[-1][:10]} if times else {}
        extra = tuple(v for v in OPEN_METEO_OPTIONAL if v in hourly)
        return "open_meteo_era5", float(payload["latitude"]), float(payload["longitude"]), params, extra
    series = (payload.get("properties") or {}).get("parameter")
    if series:
        longitude, latitude = payload["geometry"]["coordinates"][:2]
        keys = sorted(series.get("T2M", {}))
        params = {"start": keys[0][:8], "end": keys[-1][:8]} if keys else {}
        extra = tuple(logical for logical, name in OPTIONAL_PARAMETERS.items() if name in series)
        return "nasa_power", float(latitude), float(longitude), params, extra
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    written, skipped = 0, []
    for path in sorted(CACHE_DIRECTORY.glob("*.json")):
        if path.name.endswith(SIDECAR_SUFFIX) or sidecar_path(path).exists():
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            info = describe(payload)
            if info is None:
                skipped.append((path.name, "unknown payload shape"))
                continue
            source, latitude, longitude, params, extra = info
            city = nearest_city(latitude, longitude)
            if city is None:
                skipped.append((path.name, f"no site within {MAX_DISTANCE_DEG} deg of {latitude},{longitude}"))
                continue
            points = get_provider(source).parse(payload, city)
            cleaned, quality = normalize_timeline(points, expected_step_seconds=DEFAULT_STEP_SECONDS)
        except Exception as error:  # noqa: BLE001 - report and continue
            skipped.append((path.name, str(error)[:120]))
            continue
        print(f"{path.name}: {source} {city.id} {params} {extra}")
        if not args.dry_run:
            record_catalog_entry(path, source_id=source, city_id=city.id, params=params, points=cleaned,
                                 quality=quality, payload_digest=payload_sha256(payload), from_cache=False,
                                 extra_variables=extra)
            written += 1
    print(f"sidecars written: {written}; skipped: {len(skipped)}")
    for name, reason in skipped:
        print(f"  skipped {name}: {reason}")


if __name__ == "__main__":
    main()
