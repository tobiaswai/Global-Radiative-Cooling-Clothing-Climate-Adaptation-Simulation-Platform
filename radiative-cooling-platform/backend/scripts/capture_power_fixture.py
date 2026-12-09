"""Capture a real NASA POWER hourly response as a test fixture (Stage 22, Z1).

Needs network access. Prints the units, fill value and time keys that the
provider assumes (ADR 0022, D4) so they can be checked against the live API:

    python scripts/capture_power_fixture.py --city dubai --date 2023-07-15
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app.core.cities import get_city  # noqa: E402
from app.services.weather_sources.nasa_power import NasaPowerProvider  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "weather"


async def capture(city_id: str, day: date, out: Path) -> None:
    city = get_city(city_id)
    tz = ZoneInfo(city.timezone)
    provider = NasaPowerProvider()
    start = datetime.combine(day, datetime.min.time(), tzinfo=tz)
    params = provider.build_params(city, start, start + timedelta(days=1),
                                   ("cloud_cover", "soil_temperature_0_to_7cm"))
    payload = await provider.download(params)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, indent=1), encoding="utf-8")
    print(f"wrote {out}")
    print("header:", json.dumps(payload.get("header", {}), indent=1)[:800])
    for name, info in (payload.get("parameters") or {}).items():
        print(f"  {name:22s} units={info.get('units')!r} longname={info.get('longname')!r}")
    series = payload["properties"]["parameter"]
    keys = sorted(series["T2M"])
    print(f"time keys: {keys[0]} .. {keys[-1]} ({len(keys)})")
    points = provider.parse(payload, city)
    print(f"parsed points: {len(points)}; first {points[0].timestamp.isoformat()} "
          f"GHI {points[0].ghi_w_m2:.1f} LW {points[0].longwave_down_w_m2}")
    peak = max(points, key=lambda p: p.ghi_w_m2)
    print(f"GHI peak at local {peak.timestamp.isoformat()} ({peak.ghi_w_m2:.0f} W/m2): "
          "expect about 12:00-13:00 local solar time if the re-stamp convention is right")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--city", default="dubai")
    parser.add_argument("--date", default="2023-07-15")
    args = parser.parse_args()
    day = date.fromisoformat(args.date)
    asyncio.run(capture(args.city, day, FIXTURES / f"nasa_power_{args.city}_{day.isoformat()}.json"))


if __name__ == "__main__":
    main()
