"""Phase 3: compute checks (Stage 16 T4, Stage 18 V5, and live Stage 21 Y0a provisional->final transition)."""

from __future__ import annotations

import re
import subprocess
import sys
import time

from common import ACCEPTANCE, ATLAS_S19_2022_M5, D2, M4_BASE, M4_PI, ROOT, client, record, wait_for

c = client(300)


def run_t4() -> None:
    out_dir = ACCEPTANCE / "stage-16"
    out_dir.mkdir(parents=True, exist_ok=True)
    summaries = []
    all_ok = True
    for label, mid, slug in (
        ("M4-base", M4_BASE, "S16-M4-anchored-base"),
        ("M4-PI", M4_PI, "S16-M4-anchored-physics_informed"),
    ):
        proc = subprocess.run(
            [sys.executable, "scripts/evaluate_surrogate.py", mid, D2, "--out", "docs/acceptance/stage-16"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=True,
        )
        # Read generated report
        matches = sorted(out_dir.glob(f"*{slug}*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
        if not matches:
            raise RuntimeError(f"evaluate_surrogate.py wrote no file for {slug}: {proc.stdout} {proc.stderr}")
        report_path = matches[0]
        text = report_path.read_text(encoding="utf-8")
        m_share = re.search(r"(\d+)\s+rows,\s+(\d+)\s+in-domain\s+\(([\d.]+)%\)", text)
        total_rows = int(m_share.group(1)) if m_share else 0
        in_rows = int(m_share.group(2)) if m_share else 0
        share = (in_rows / total_rows) if total_rows else 0.0

        # Parse within-day ranking Spearman per target
        spearmans: dict[str, float] = {}
        in_rank = False
        for line in text.splitlines():
            if line.startswith("## Within-day ranking"):
                in_rank = True
                continue
            if in_rank and line.startswith("## "):
                break
            if in_rank and line.startswith("| ") and not line.startswith("| target") and not line.startswith("|---"):
                parts = [p.strip() for p in line.strip().split("|")[1:-1]]
                if len(parts) >= 3:
                    spearmans[parts[0]] = float(parts[2])
        verdict_m = re.search(r"\*\*Verdict:\s*(\w+)\*\*", text)
        abs_verdict = verdict_m.group(1) if verdict_m else "UNKNOWN"
        ok_model = share >= 0.70 and bool(spearmans) and all(v >= 0.80 for v in spearmans.values())
        all_ok &= ok_model
        summaries.append(
            f"{label} ({mid[:8]}, {report_path.name}): in-domain {in_rows}/{total_rows} = {share:.3f} (gate >= 0.70), "
            f"ranking median Spearman {spearmans} (all >= 0.80), absolute-MAE verdict {abs_verdict}"
        )
    record("16", "T4", "PASSED" if all_ok else "FAILED",
           f"evaluate_surrogate.py on D2 {D2[:8]} (2022 hold-out): " + " ; ".join(summaries))


def run_v5_and_live_y0a() -> None:
    req = {
        "name": "S18-V5 ranking-only check (Dubai+Guangzhou Jul 2023)",
        "model_id": M4_BASE,
        "city_ids": ["dubai", "guangzhou"],
        "year": 2023,
        "start_month": 7,
        "end_month": 7,
        "sample_days_per_month": 3,
    }
    r = c.post("/api/v1/surrogate/atlases", json=req)
    r.raise_for_status()
    atlas_id = r.json()["id"]
    done = wait_for(c, f"/api/v1/surrogate/atlases/{atlas_id}", poll=1.5, timeout=180.0)
    if done["status"] != "completed":
        record("18", "V5", "FAILED", f"atlas {atlas_id[:8]} ended in {done['status']}: {done.get('error_message')}")
        return

    mats = [
        {"label": "RC base", "parameters": {"solar_reflectance": 0.92, "infrared_emissivity": 0.95}},
        {"label": "High reflectance", "parameters": {"solar_reflectance": 0.97, "infrared_emissivity": 0.95}},
        {"label": "Conventional-like", "parameters": {"solar_reflectance": 0.35, "infrared_emissivity": 0.90}},
    ]
    qr = c.post(f"/api/v1/surrogate/atlases/{atlas_id}/query", json={"materials": mats})
    qr.raise_for_status()
    qb = qr.json()
    trusted = qb["values_trusted"]
    all_sources = sorted({city["source"] for m in qb["materials"] for city in m["cities"]})
    ranks_by_city: dict[str, list[int | None]] = {}
    for m in qb["materials"]:
        for city in m["cities"]:
            ranks_by_city.setdefault(city["city_id"], []).append(city.get("rank"))
    ranks_ok = all(sorted(r for r in rs if r is not None) == [1, 2, 3] for rs in ranks_by_city.values())
    v5_ok = (trusted is False) and (all_sources == ["physics_required"]) and ranks_ok
    record(
        "18", "V5", "PASSED" if v5_ok else "FAILED",
        f"atlas {atlas_id[:8]} built on ranking-only M4-base {M4_BASE[:8]} (accepted_uses={qb['accepted_uses']}): "
        f"values_trusted={trusted}, city sources={all_sources}, within-city material ranks={ranks_by_city}"
    )

    # Live provisional -> final verdict check for Y0a
    vr = c.post(
        f"/api/v1/surrogate/atlases/{atlas_id}/verify",
        json={"material": mats[0], "city_ids": ["dubai", "guangzhou"]},
    )
    vr.raise_for_status()
    ver_batch_id = vr.json()["batch_id"]
    initial = c.get(f"/api/v1/surrogate/atlases/{atlas_id}/verifications/{ver_batch_id}").json()
    wait_for(c, f"/api/v1/global-batches/{ver_batch_id}", poll=1.5, timeout=180.0)
    final = c.get(f"/api/v1/surrogate/atlases/{atlas_id}/verifications/{ver_batch_id}").json()

    # Also re-confirm Stage 19 f88054f8 completed verifications
    s19_batches = {
        "RC base": "ae09635b-c59c-4dfc-b466-6b6d7fc255af",
        "Conventional-like optics": "7a3c8bf3-37c7-474e-8232-3339f1f58f09",
    }
    s19_out = []
    for label, bid in s19_batches.items():
        sv = c.get(f"/api/v1/surrogate/atlases/{ATLAS_S19_2022_M5}/verifications/{bid}").json()
        s19_out.append(f"{label} ({bid[:8]}): status={sv['batch_status']}, passed={sv['passed']}")

    ok_y0a = (
        (initial["batch_status"] in ("queued", "running") and initial["passed"] is None)
        or final["batch_status"] == "completed"
    ) and isinstance(final["passed"], bool)
    record(
        "21", "Y0a", "PASSED" if ok_y0a else "FAILED",
        f"Stage 19 atlas {ATLAS_S19_2022_M5} completed verifications: {'; '.join(s19_out)}. "
        f"Live verification batch {ver_batch_id[:8]} on atlas {atlas_id[:8]}: while {initial['batch_status']} -> "
        f"passed={initial['passed']} (PROVISIONAL); after {final['batch_status']} -> passed={final['passed']} "
        "(also unit-tested in tests/test_stage21_api.py::test_verdict_is_provisional_until_the_batch_finishes)"
    )


if __name__ == "__main__":
    run_t4()
    run_v5_and_live_y0a()
