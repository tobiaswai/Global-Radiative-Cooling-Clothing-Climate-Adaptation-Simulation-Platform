"""Check status of the 3 submitted models (d4015a7d, 14c18b0a, 509705e2)."""

from __future__ import annotations

import json
from common import client

c = client(60)
IDS = [
    "d4015a7d-720f-4869-b078-b7921e4ebd97",
    "14c18b0a-3167-42a0-8da3-f419a194d21a",
    "509705e2-6c8e-4d7a-8066-ef1dab8f3aae",
]

for mid in IDS:
    m = c.get(f"/api/v1/surrogate/models/{mid}").json()
    print(json.dumps({
        k: m.get(k)
        for k in ("id", "name", "status", "bundle_format", "accepted", "accepted_uses", "temporal_validated_uses", "error_message")
    }))
