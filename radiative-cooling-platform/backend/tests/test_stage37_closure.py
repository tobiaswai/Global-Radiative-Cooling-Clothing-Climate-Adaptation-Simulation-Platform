"""Stage 37 (ADR 0037) unit and integration closure tests:
- Optional shared API_ACCESS_TOKEN middleware (REST, SSE/export query param, health/OPTIONS exemptions, CORS header preservation)
- Non-destructive stale cancellation recovery (dry_run, live-lease skip, legal state transitions, zero deletions)
- Consolidated English final report, figures, link integrity, Docker compose files, and v0.5.0 release version
"""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path
import re
from uuid import uuid4

from fastapi.testclient import TestClient
import pytest
import yaml

from app.api.ops import recover_stale_cancellations
from app.core.config import get_settings
from app.core.time import utc_now
from app.db.session import SessionLocal
from app.main import app
from app.models.global_batch import GlobalBatchJob, GlobalCityResult
from app.services.two_node import MODEL_VERSION


BACKEND_ROOT = Path(__file__).resolve().parents[1]
PLATFORM_ROOT = BACKEND_ROOT.parent
REPO_ROOT = PLATFORM_ROOT.parent


@pytest.mark.unit
def test_release_version_and_physics_invariance() -> None:
    assert app.version == "0.5.0"
    assert MODEL_VERSION == "0.11.0"


@pytest.mark.unit
def test_optional_api_access_token_matrix(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = get_settings()
    client = TestClient(app)

    # 1. Default (unset) -> all endpoints accessible without credentials
    monkeypatch.setattr(settings, "api_access_token", None)
    r_open = client.get("/api/v1/model/metadata")
    assert r_open.status_code == 200

    # 2. Configured secret -> protected endpoints reject unauthenticated or wrong token
    secret = "stage37-test-secret-token"
    monkeypatch.setattr(settings, "api_access_token", secret)

    # Health check and OPTIONS preflight remain open
    r_health = client.get("/api/v1/health")
    assert r_health.status_code == 200
    assert r_health.json()["version"] == "0.5.0"

    r_preflight = client.options(
        "/api/v1/model/metadata",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Authorization,X-API-Token",
        },
    )
    assert r_preflight.status_code == 200

    # Unauthenticated REST call -> 401 with CORS header still attached
    r_unauth = client.get(
        "/api/v1/model/metadata",
        headers={"Origin": "http://localhost:3000"},
    )
    assert r_unauth.status_code == 401
    assert r_unauth.json()["detail"]["code"] == "API_TOKEN_REQUIRED"
    assert r_unauth.headers.get("access-control-allow-origin") == "http://localhost:3000"

    # Wrong token -> 401
    r_wrong = client.get(
        "/api/v1/model/metadata",
        headers={"Authorization": "Bearer wrong-token"},
    )
    assert r_wrong.status_code == 401

    # Valid Authorization: Bearer <token> -> 200
    r_bearer = client.get(
        "/api/v1/model/metadata",
        headers={"Authorization": f"Bearer {secret}"},
    )
    assert r_bearer.status_code == 200

    # Valid X-API-Token header -> 200
    r_header = client.get(
        "/api/v1/model/metadata",
        headers={"X-API-Token": secret},
    )
    assert r_header.status_code == 200

    # Valid ?access_token= query param (used by SSE EventSource & file exports) -> 200
    r_query = client.get(f"/api/v1/model/metadata?access_token={secret}")
    assert r_query.status_code == 200


@pytest.mark.integration
def test_stale_cancellation_recovery_non_destructive() -> None:
    now = utc_now()
    stale_time = now - timedelta(minutes=90)
    stale_batch_id = str(uuid4())
    leased_batch_id = str(uuid4())

    with SessionLocal() as session:
        try:
            stale_batch = GlobalBatchJob(
                id=stale_batch_id,
                status="cancelling",
                stage="cancelling",
                progress=50,
                total_city_count=2,
                completed_city_count=1,
                failed_city_count=0,
                cancelled_city_count=0,
                request_json={"city_ids": ["dubai", "guangzhou"], "year": 2023},
                created_at=stale_time,
                updated_at=stale_time,
                cancel_requested_at=stale_time,
            )
            city_done = GlobalCityResult(
                id=str(uuid4()),
                batch_id=stale_batch_id,
                city_id="dubai",
                city_name="Dubai",
                country="UAE",
                latitude=25.2,
                longitude=55.3,
                status="completed",
                stage="completed",
                progress=100,
                climate_adaptation_rate_percent=75.0,
                annual_average_skin_improvement_c=0.42,
            )
            city_stuck = GlobalCityResult(
                id=str(uuid4()),
                batch_id=stale_batch_id,
                city_id="guangzhou",
                city_name="Guangzhou",
                country="China",
                latitude=23.1,
                longitude=113.3,
                status="running",
                stage="analyzing",
                progress=30,
                lease_owner="dead-worker",
                lease_expires_at=stale_time,
            )

            leased_batch = GlobalBatchJob(
                id=leased_batch_id,
                status="cancelling",
                stage="cancelling",
                progress=10,
                total_city_count=1,
                request_json={"city_ids": ["lhasa"], "year": 2023},
                created_at=stale_time,
                updated_at=stale_time,
                cancel_requested_at=stale_time,
            )
            city_live = GlobalCityResult(
                id=str(uuid4()),
                batch_id=leased_batch_id,
                city_id="lhasa",
                city_name="Lhasa",
                country="China",
                latitude=29.65,
                longitude=91.1,
                status="running",
                stage="analyzing",
                progress=20,
                lease_owner="active-worker",
                lease_expires_at=now + timedelta(minutes=5),
            )
            session.add_all([stale_batch, city_done, city_stuck, leased_batch, city_live])
            session.commit()

            # Dry-run preview must not mutate status
            preview = recover_stale_cancellations(
                session, older_than_minutes=30, dry_run=True
            )
            assert stale_batch_id in preview.recovered_batch_ids
            assert leased_batch_id in preview.skipped_live_lease_batch_ids
            session.refresh(stale_batch)
            assert stale_batch.status == "cancelling"

            # Actual recovery transitions stale_batch to partial_completed (since 1 city completed)
            # and leaves leased_batch untouched
            executed = recover_stale_cancellations(
                session, older_than_minutes=30, dry_run=False
            )
            assert stale_batch_id in executed.recovered_batch_ids
            assert leased_batch_id in executed.skipped_live_lease_batch_ids

            session.refresh(stale_batch)
            session.refresh(city_stuck)
            session.refresh(leased_batch)
            assert stale_batch.status == "partial_completed"
            assert stale_batch.cancelled_city_count == 1
            assert stale_batch.completed_city_count == 1
            assert city_stuck.status == "cancelled"
            assert city_stuck.lease_owner is None
            assert leased_batch.status == "cancelling"
        finally:
            # Clean up ONLY the temporary synthetic rows created inside this test
            for bid in (stale_batch_id, leased_batch_id):
                row = session.get(GlobalBatchJob, bid)
                if row is not None:
                    session.delete(row)
            session.commit()


@pytest.mark.unit
def test_final_report_figures_and_fullstack_compose_integrity() -> None:
    report_path = REPO_ROOT / "docs" / "final-report" / "final-report.md"
    figures_dir = REPO_ROOT / "docs" / "final-report" / "figures"
    assert report_path.exists(), "Consolidated English final report is missing"
    content = report_path.read_text(encoding="utf-8")
    assert "## 9. Complete Requirements Traceability Matrix" in content

    pngs = sorted(figures_dir.glob("*.png"))
    assert len(pngs) >= 6
    for png in pngs:
        assert png.stat().st_size > 20_000, f"Figure {png.name} is unexpectedly small"

    # Verify every relative markdown link in final-report.md resolves on disk
    link_pattern = re.compile(r"\]\((?!https?://|mailto:|#)([^)]+)\)")
    for match in link_pattern.finditer(content):
        rel_target = match.group(1).split("#", 1)[0]
        resolved = (report_path.parent / rel_target).resolve()
        assert resolved.exists(), f"Broken local link in final-report.md: {rel_target} -> {resolved}"

    # Verify compose.full.yaml defines all 6 services and all 5 Celery queues on isolated ports
    compose_full = yaml.safe_load(
        (PLATFORM_ROOT / "compose.full.yaml").read_text(encoding="utf-8")
    )
    services = compose_full["services"]
    assert set(services.keys()) == {
        "postgres",
        "redis",
        "api",
        "worker",
        "beat",
        "frontend",
    }
    worker_cmd = " ".join(str(part) for part in services["worker"]["command"])
    for queue_name in (
        "default",
        "global_standard",
        "global_large",
        "optimization",
        "surrogate",
    ):
        assert queue_name in worker_cmd
