"""Stage 22 experiments: multi-source weather and data-source robustness (ADR 0022).

Subcommands (API at --api, default http://localhost:8000):

  hashes      Z0a  recompute context_sha256 of every stored surrogate dataset/model (DB access)
  compare     Z3-Z5 cross-source agreement, GHI lag and sky-longwave diagnostic per city x month
  simulate    Z6   one weather simulation per source from a base WeatherSimulationRequest JSON
  batch       Z7   one global batch per source from a base GlobalBatchCreate JSON + comparison
  robustness  Z8   robustness study with variants reference + nasa-power from a base OptimizationCreate
  prefetch    Z11  prefetch twice (second run must be all cached) and print the catalog

Outputs go to docs/acceptance/stage-22/ (``--out``). Every summary records the command.
"""

from __future__ import annotations

import argparse
import calendar
import json
import sys
import time
from pathlib import Path

import httpx

SOURCES = ("open_meteo_era5", "nasa_power")
TERMINAL = {"completed", "partial_completed", "failed", "cancelled"}
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "docs" / "acceptance" / "stage-22"
T_MIN_R = 0.80
GHI_MIN_R = 0.85


def write(out: Path, name: str, text: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(text, encoding="utf-8")
    print(f"wrote {out / name}")


def with_source(request: dict, source: str) -> dict:
    payload = json.loads(json.dumps(request))
    assumptions = dict(payload.get("environment_assumptions") or {})
    if source == "open_meteo_era5":
        assumptions.pop("weather_source", None)
    else:
        assumptions["weather_source"] = source
    payload["environment_assumptions"] = assumptions
    if "name" in payload:
        payload["name"] = f"{payload['name']} [{source}]"[:200]
    return payload


def wait(client: httpx.Client, path: str, poll: float, key: str = "status") -> dict:
    while True:
        detail = client.get(path).json()
        if detail.get(key) in TERMINAL:
            return detail
        time.sleep(poll)


# --- Z0a ----------------------------------------------------------------------

def cmd_hashes(args) -> int:
    sys.path.insert(0, str(ROOT))
    from app.db.session import SessionLocal
    from app.models.surrogate import SurrogateDataset, SurrogateModel
    from app.schemas.surrogate import SurrogateDatasetCreate
    from app.services.surrogate.context import context_sha256

    rows, mismatches = 0, []
    with SessionLocal() as session:
        for table in (SurrogateDataset, SurrogateModel):
            for row in session.query(table).all():
                rows += 1
                recomputed = context_sha256(SurrogateDatasetCreate.model_validate(row.spec_json))
                if recomputed != row.context_sha256:
                    mismatches.append(f"{table.__tablename__} {row.id}: {row.context_sha256} -> {recomputed}")
    lines = ["# Z0a: surrogate context hashes after Stage 22", "",
             f"Command: `python scripts/run_stage22_experiments.py hashes`", "",
             f"Rows checked: {rows}; mismatches: {len(mismatches)}", ""]
    lines += [f"- {m}" for m in mismatches]
    lines.append(f"**Verdict: {'PASSED' if not mismatches else 'FAILED'}**")
    write(args.out, "Z0a-hashes.md", "\n".join(lines) + "\n")
    return 0 if not mismatches else 1


# --- Z3-Z5 --------------------------------------------------------------------

def _row(rows: list[dict], name: str) -> dict:
    return next((r for r in rows if r["variable"] == name), {})


def _fmt(value, spec=".3f") -> str:
    return "-" if value is None else format(value, spec)


def cmd_compare(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=600)
    results = []
    for city in args.cities.split(","):
        for month in args.months.split(","):
            year, mon = map(int, month.split("-"))
            body = {"city_id": city, "start_date": f"{year}-{mon:02d}-01",
                    "end_date": f"{year}-{mon:02d}-{calendar.monthrange(year, mon)[1]:02d}",
                    "sources": list(SOURCES)}
            response = client.post("/api/v1/weather/compare", json=body)
            if response.status_code != 200:
                print(f"{city} {month}: {response.status_code} {response.text}")
                results.append({"city_id": city, "month": month, "error": response.text})
                continue
            results.append({"city_id": city, "month": month, **response.json()})
            print(f"{city} {month}: ok ({response.json()['aligned_hours']} h)")
    write(args.out, "Z4-compare.json", json.dumps(results, indent=2))

    z3 = ["# Z3: GHI cross-correlation lag (NASA POWER vs ERA5)", "",
          f"Command: `python scripts/run_stage22_experiments.py compare --cities {args.cities} "
          f"--months {args.months}`", "", "| city | month | best lag (h) | r at 0 h | pass |", "|---|---|---|---|---|"]
    z4 = ["# Z4: cross-source agreement (b = NASA POWER minus a = ERA5)", "",
          "| city | month | hours | T bias / RMSE / r | RH bias / RMSE | wind bias / RMSE | "
          "GHI bias / RMSE / r | sanity |", "|---|---|---|---|---|---|---|---|"]
    z5 = ["# Z5: sky longwave diagnostic vs NASA POWER ALLSKY_SFC_LW_DWN", "",
          "| city | month | source | sky method | n | bias W/m2 | RMSE W/m2 | r |", "|---|---|---|---|---|---|---|---|"]
    lag_ok = sanity_ok = True
    for r in results:
        cid = r["city_id"]
        if "error" in r:
            z3.append(f"| {cid} | {r['month']} | error | - | NO |")
            lag_ok = False
            continue
        r0 = next((x["pearson_r"] for x in r["ghi_lag"] if x["lag_hours"] == 0), None)
        ok = r["ghi_best_lag_hours"] == 0
        lag_ok &= ok
        z3.append(f"| {cid} | {r['month']} | {r['ghi_best_lag_hours']} | {_fmt(r0)} | {'yes' if ok else 'NO'} |")
        t, rh, ws, g = (_row(r["variables"], n) for n in
                        ("air_temperature_c", "relative_humidity_percent", "wind_speed_m_s", "ghi_w_m2"))
        sane = (t.get("pearson_r") or 0) >= T_MIN_R and (g.get("pearson_r") or 0) >= GHI_MIN_R
        sanity_ok &= sane
        z4.append(f"| {cid} | {r['month']} | {r['aligned_hours']} | "
                  f"{_fmt(t.get('bias_b_minus_a'))} / {_fmt(t.get('rmse'))} / {_fmt(t.get('pearson_r'))} | "
                  f"{_fmt(rh.get('bias_b_minus_a'), '.1f')} / {_fmt(rh.get('rmse'), '.1f')} | "
                  f"{_fmt(ws.get('bias_b_minus_a'), '.2f')} / {_fmt(ws.get('rmse'), '.2f')} | "
                  f"{_fmt(g.get('bias_b_minus_a'), '.1f')} / {_fmt(g.get('rmse'), '.1f')} / {_fmt(g.get('pearson_r'))} | "
                  f"{'yes' if sane else 'NO'} |")
        for c in r["sky_longwave"]:
            z5.append(f"| {cid} | {r['month']} | {c['source']} | {c['sky_method']} | {c['n']} | "
                      f"{_fmt(c['bias_w_m2'], '.1f')} | {_fmt(c['rmse_w_m2'], '.1f')} | {_fmt(c['pearson_r'])} |")
    z3.append(f"\n**Verdict: {'PASSED' if lag_ok else 'FAILED'}**")
    z4.append(f"\nSanity gates: T r >= {T_MIN_R}, GHI r >= {GHI_MIN_R}. "
              f"**Verdict: {'PASSED' if sanity_ok else 'FAILED'}**")
    write(args.out, "Z3-lag.md", "\n".join(z3) + "\n")
    write(args.out, "Z4-agreement.md", "\n".join(z4) + "\n")
    write(args.out, "Z5-sky-longwave.md", "\n".join(z5) + "\n")
    return 0 if lag_ok and sanity_ok else 1


# --- Z6 -----------------------------------------------------------------------

def cmd_simulate(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=600)
    base = json.loads(Path(args.base).read_text(encoding="utf-8"))
    lines = ["# Z6: one weather simulation per source", "",
             f"Command: `python scripts/run_stage22_experiments.py simulate --base {args.base}`", "",
             "| source | provider / model | substitutions | summary |", "|---|---|---|---|"]
    raw = {}
    for source in SOURCES:
        response = client.post("/api/v1/simulations/run-weather", json=with_source(base, source))
        if response.status_code != 200:
            lines.append(f"| {source} | HTTP {response.status_code} | - | {response.text[:200]} |")
            continue
        body = response.json()
        raw[source] = body
        meta = body["weather"]["source"]
        lines.append(f"| {source} | {meta['provider']} / {meta['model']} | "
                     f"{'; '.join(meta.get('substitutions') or []) or '-'} | `{json.dumps(body['summary'])[:300]}` |")
    write(args.out, "Z6-simulate.json", json.dumps(raw, indent=2))
    write(args.out, "Z6-simulate.md", "\n".join(lines) + "\n")
    return 0


# --- Z7 -----------------------------------------------------------------------

def cmd_batch(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=120)
    base = json.loads(Path(args.base).read_text(encoding="utf-8"))
    ids = []
    for source in SOURCES:
        response = client.post("/api/v1/global-batches", json=with_source(base, source))
        if response.status_code >= 400:
            raise SystemExit(f"batch submission failed: {response.status_code} {response.text}")
        ids.append(response.json()["id"])
        print(f"{source}: batch {ids[-1]}")
    details = [wait(client, f"/api/v1/global-batches/{i}", args.poll) for i in ids]
    comparison = client.get("/api/v1/comparisons/global-batches", params={"ids": ",".join(ids)}).json()
    write(args.out, "Z7-batch-comparison.json", json.dumps(comparison, indent=2))
    lines = ["# Z7: global batch per source", "",
             f"Command: `python scripts/run_stage22_experiments.py batch --base {args.base}`", "",
             f"Batches: ERA5 `{ids[0]}` ({details[0]['status']}), NASA POWER `{ids[1]}` ({details[1]['status']}).",
             "", "Comparison (city deltas, Spearman per metric, differing request fields) is in "
             "`Z7-batch-comparison.json`; copy the key values into the acceptance table."]
    write(args.out, "Z7-batch.md", "\n".join(lines) + "\n")
    return 0


# --- Z8 -----------------------------------------------------------------------

def cmd_robustness(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=120)
    base = json.loads(Path(args.base).read_text(encoding="utf-8"))
    presets = {
        p["key"]: p
        for p in client.get("/api/v1/robustness-studies/variant-presets").json()["presets"]
    }
    study = {"name": f"Z8 weather-source robustness: {base.get('name', 'base')}"[:200], "base": base,
             "variants": [presets["reference"], presets["nasa-power"]]}
    response = client.post("/api/v1/robustness-studies", json=study)
    if response.status_code >= 400:
        raise SystemExit(f"study submission failed: {response.status_code} {response.text}")
    study_id = response.json()["id"]
    print(f"study {study_id}")
    detail = wait(client, f"/api/v1/robustness-studies/{study_id}", args.poll)
    write(args.out, "Z8-robustness.json", json.dumps(detail, indent=2))
    write(args.out, "Z8-robustness.md", "\n".join([
        "# Z8: robustness study reference vs nasa-power", "",
        f"Command: `python scripts/run_stage22_experiments.py robustness --base {args.base}`", "",
        f"Study `{study_id}`: status {detail['status']}. Best parameters, stability, effect direction "
        "and cross-evaluation are in `Z8-robustness.json`.",
    ]) + "\n")
    return 0


# --- Z11 ----------------------------------------------------------------------

def _prefetch(client: httpx.Client, body: dict, poll: float) -> dict:
    response = client.post("/api/v1/weather/prefetch", json=body)
    if response.status_code >= 400:
        raise SystemExit(f"prefetch failed: {response.status_code} {response.text}")
    task_id = response.json()["task_id"]
    while True:
        status = client.get(f"/api/v1/weather/prefetch/{task_id}").json()
        if status["state"] in {"SUCCESS", "FAILURE", "REVOKED"}:
            return status
        print(f"  {status['state']} {status['done']}/{status['total']}")
        time.sleep(poll)


def cmd_prefetch(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=120)
    lines = ["# Z11: prefetch, cache hits and catalog", "",
             f"Command: `python scripts/run_stage22_experiments.py prefetch --cities {args.cities} "
             f"--start {args.start} --end {args.end}`", "",
             "| source | run | state | downloaded | cached | failed |", "|---|---|---|---|---|---|"]
    ok = True
    for source in SOURCES:
        body = {"city_ids": args.cities.split(","), "source": source,
                "start_month": args.start, "end_month": args.end}
        for run in (1, 2):
            status = _prefetch(client, body, args.poll)
            s = status.get("summary") or {}
            lines.append(f"| {source} | {run} | {status['state']} | {s.get('downloaded')} | "
                         f"{s.get('cached')} | {s.get('failed')} |")
            if run == 2 and (s.get("downloaded") or s.get("failed")):
                ok = False
    catalog = client.get("/api/v1/weather/catalog").json()
    lines += ["", f"Catalog entries: {len(catalog['entries'])}; total {catalog['total_bytes']} bytes; "
                  f"unindexed payloads: {catalog['unindexed_payloads']}",
              f"\n**Verdict: {'PASSED' if ok else 'FAILED'}** (second run must be all cached)"]
    write(args.out, "Z11-prefetch.md", "\n".join(lines) + "\n")
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--api", default="http://localhost:8000")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--poll", type=float, default=10.0)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("hashes").set_defaults(func=cmd_hashes)
    p = sub.add_parser("compare")
    p.add_argument("--cities", default="guangzhou,dubai,lhasa,singapore")
    p.add_argument("--months", default="2023-01,2023-07")
    p.set_defaults(func=cmd_compare)
    for name, func in (("simulate", cmd_simulate), ("batch", cmd_batch), ("robustness", cmd_robustness)):
        p = sub.add_parser(name)
        p.add_argument("--base", required=True, help="request JSON (ERA5); the script adds the source")
        p.set_defaults(func=func)
    p = sub.add_parser("prefetch")
    p.add_argument("--cities", default="dubai,guangzhou")
    p.add_argument("--start", default="2023-06")
    p.add_argument("--end", default="2023-08")
    p.set_defaults(func=cmd_prefetch)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
