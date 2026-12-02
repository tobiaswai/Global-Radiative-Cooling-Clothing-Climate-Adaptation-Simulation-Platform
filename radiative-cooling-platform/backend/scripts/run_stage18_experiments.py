"""Stage 18 surrogate climate atlas (ADR 0018).

Usage (from backend/, API + surrogate worker running):
    python scripts/run_stage18_experiments.py --create <model_id> [--year 2023]
    python scripts/run_stage18_experiments.py --query <atlas_id>
    python scripts/run_stage18_experiments.py --verify <atlas_id>
    python scripts/run_stage18_experiments.py --compare <atlas_id> [--out docs/acceptance/stage-18]
"""

from __future__ import annotations

import argparse
from pathlib import Path

import httpx

CANDIDATES = [
    ("RC base", {}),
    ("High reflectance", {"solar_reflectance": 0.97}),
    ("Low ground-facing eps", {"infrared_emissivity_ground_facing": 0.2}),
    ("Conventional-like optics", {"solar_reflectance": 0.35, "infrared_emissivity": 0.9}),
]
VERIFY = ("RC base", "Conventional-like optics")


def materials(client: httpx.Client, atlas_id: str) -> list[dict]:
    atlas = client.get(f"/api/v1/surrogate/atlases/{atlas_id}").json()
    names = {v["name"] for v in client.get(f"/api/v1/surrogate/models/{atlas['model_id']}/context").json()["variables"]}
    return [{"label": label, "parameters": {k: v for k, v in p.items() if k in names}} for label, p in CANDIDATES]


def markdown(c: dict) -> str:
    lines = [f"# Atlas verification – {c['label']}", "", f"Atlas `{c['atlas_id']}`, batch `{c['batch_id']}` "
             f"({c['batch_status']}). Verdict: **{ {True: 'PASSED', False: 'FAILED', None: 'NOT EVALUATED'}[c['passed']] }**",
             "", "| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in c["metrics"]:
        lines.append(f"| {m['metric']} | {m['count']} | {m['mae']} | {m['bias']} | {m['max_abs_error']} | "
                     f"{m['interval_coverage']} | {m['spearman']} | {m.get('physics_spread')} | "
                     f"{m.get('rank_gated')} | {m['limit']} | {m['passed']} |")
    lines += ["", "| city | metric | atlas | interval | physics | error | compared |", "|---|---|---|---|---|---|---|"]
    for r in c["rows"]:
        interval = "—" if r["atlas_lower"] is None else f"[{r['atlas_lower']:.3f}, {r['atlas_upper']:.3f}]"
        lines.append(f"| {r['city_id']} | {r['metric']} | {r['atlas']} | {interval} | {r['physics']} | "
                     f"{r['error']} | {r['compared'] or r['reason']} |")
    return "\n".join(lines + ["", *[f"- {w}" for w in c["warnings"]]]) + "\n"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--base-url", default="http://localhost:8000")
    p.add_argument("--create", default="")
    p.add_argument("--year", type=int, default=2023)
    p.add_argument("--query", default="")
    p.add_argument("--verify", default="")
    p.add_argument("--compare", default="")
    p.add_argument("--out", default="docs/acceptance/stage-18")
    a = p.parse_args()

    with httpx.Client(base_url=a.base_url, timeout=300) as client:
        if a.create:
            body = {"name": f"S18-A {a.year}", "model_id": a.create, "year": a.year}
            e = client.post("/api/v1/surrogate/atlases/estimate", json=body)
            e.raise_for_status()
            r = client.post("/api/v1/surrogate/atlases", json=body)
            r.raise_for_status()
            print(f"atlas {r.json()['id']}  samples={e.json()['sample_count']}  "
                  f"context simulations={e.json()['context_simulations']}")
        if a.query:
            r = client.post(f"/api/v1/surrogate/atlases/{a.query}/query", json={"materials": materials(client, a.query)})
            r.raise_for_status()
            body = r.json()
            print(f"{body['prediction_rows']} rows in {body['elapsed_ms']} ms, values_trusted={body['values_trusted']}")
            for m in body["materials"]:
                print(f"  {m['label']:26s} {m['summary'] or m['message']}")
        if a.verify:
            for item in materials(client, a.verify):
                if item["label"] in VERIFY:
                    r = client.post(f"/api/v1/surrogate/atlases/{a.verify}/verify", json={"material": item})
                    r.raise_for_status()
                    print(f"verify {item['label']:26s} batch {r.json()['batch_id']}")
        if a.compare:
            atlas = client.get(f"/api/v1/surrogate/atlases/{a.compare}").json()
            out = Path(a.out)
            out.mkdir(parents=True, exist_ok=True)
            for v in atlas["verifications"]:
                c = client.get(f"/api/v1/surrogate/atlases/{a.compare}/verifications/{v['batch_id']}").json()
                path = out / f"atlas-{a.compare[:8]}-{v['label'].replace(' ', '_')}.md"
                path.write_text(markdown(c), encoding="utf-8")
                print(f"{v['label']:26s} passed={c['passed']}  -> {path}")


if __name__ == "__main__":
    main()