"""Inspect status and accepted_uses of the newly trained Stage 20 models and selective dataset."""

from __future__ import annotations

import json

from common import ACCEPTANCE, EVIDENCE, client

c = client(120)


def main() -> None:
    g = json.loads((EVIDENCE / "gap1_gap2_jobs.json").read_text(encoding="utf-8"))
    for key in ("m6_d1_id", "m6_d4_id"):
        m = c.get(f"/api/v1/surrogate/models/{g[key]}").json()
        print(key, json.dumps({
            f: m.get(f)
            for f in (
                "id", "name", "status", "bundle_format", "target_mode",
                "accepted", "accepted_uses", "temporal_validated_uses",
                "training_years", "headline_mae", "temporal_mae", "error_message",
            )
        }, indent=2))
        if m.get("status") == "completed":
            rep = c.get(f"/api/v1/surrogate/models/{m['id']}/report.md").text
            out = ACCEPTANCE / "stage-20" / f"validation-report-{m['name']}.md"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(rep, encoding="utf-8")
            print(f"  saved {out} ({len(rep)} bytes)")

    ds = c.get(f"/api/v1/surrogate/datasets/{g['selective_dataset_id']}").json()
    state_ready = sum(1 for ch in ds.get("chunks", []) if (ch.get("anchor_format") or 0) >= 2)
    print("selective_ds", json.dumps({
        "id": ds["id"],
        "name": ds["name"],
        "status": ds["status"],
        "completed_chunks": ds["completed_chunks"],
        "total_chunks": ds["total_chunks"],
        "anchored_chunks": ds["anchored_chunks"],
        "state_anchor_chunks": state_ready,
        "row_count": ds["row_count"],
    }, indent=2))


if __name__ == "__main__":
    main()
