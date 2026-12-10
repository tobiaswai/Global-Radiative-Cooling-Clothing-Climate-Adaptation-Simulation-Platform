"""Exploration: /predict behaviour for ranking-only models (acceptance backlog)."""

import json

from common import M4_BASE, M4_PI, M5_BASE, client

c = client(300)
materials = [{"solar_reflectance": 0.9, "infrared_emissivity": 0.95, "infrared_emissivity_ground_facing": 0.95,
              "clothing_insulation_clo": 0.4}]
for name, mid in (("M4-base", M4_BASE), ("M5-base", M5_BASE)):
    r = c.post("/api/v1/surrogate/predict", json={"model_id": mid, "city_id": "dubai", "sample_date": "2023-07-15",
                                                  "materials": materials, "mode": "both"})
    print(name, r.status_code)
    if r.status_code == 200:
        b = r.json()
        print(json.dumps({k: b[k] for k in ("accepted", "stale", "city_in_training", "elapsed_ms", "context_simulations",
                                            "context_distance", "context_distance_threshold", "temporal_status",
                                            "warnings", "physics_evaluations")}, default=str)[:900])
        p = b["predictions"][0]
        print("source", p["source"], "valid", p["valid"], "domain", p["within_domain"], "msg", p.get("message"))
        print("surrogate", json.dumps(p.get("surrogate"))[:300])
        print("physics", json.dumps(p.get("physics"))[:300])
    else:
        print(r.text[:400])
