# ADR 0037: Consolidated Final Technical Report, Full-Stack Dockerization, Optional Shared API Token, and Non-Destructive Operations Hygiene (`v0.5.0`)

- **Status:** Accepted
- **Date:** 2026-12-18
- **Release:** `v0.5.0` (`MODEL_VERSION = "0.11.0"`)

## Context

Following Stages 35 (`ADR 0035`, closing global 44-site 10-target calibrated surrogate `S35-M11`, global `10.0°` land-grid Climate Atlas `S35-A7`, and specialized models `S35-M12`/`S35-M13`) and 36 (`ADR 0036`, closing synchronized multi-window diurnal global batches, 3rd ODE transient clothing heat-capacity node $C_{\text{cl}}$ + trapezoidal respiratory water balance, UV/UPF `SED` diagnostics, controlled short-gap weather interpolation, Parquet catalog exports, and `600`-cell land grids), three final delivery and operational gaps (`G8`, `G9`, `G10`) remained against `sysetm_requirement.md`:

1. **`G8` (Consolidated Final Report & Top-Level Reproducibility):** Empirical findings and acceptance proofs were distributed across per-stage `docs/acceptance/stage-*/` folders without a single consolidated Master's-level English technical report, publication-grade figure suite, or single-command repository-root reproducibility runner.
2. **`G9` (Full-Stack Containerization & Optional Access Protection):** Local development used `compose.yaml` only for PostgreSQL (`5432`) and Redis (`6379`), lacking production `Dockerfile` images for FastAPI/Celery and Next.js, a self-contained full-stack Compose file covering all 5 Celery queues, and an optional lightweight shared access token for shared lab servers.
3. **`G10` (Stale Cancellation Hygiene & Read-Only Artifact Audit):** Two historical `2026-10-02` global batches (`186ec346-b806-4521-8cc0-2e9fa680be08` and `89edda68-4c7e-45fd-881f-291829cb54e4`) sat indefinitely in `cancelling` with no active worker lease, and there was no automated read-only cross-audit verifying all canonical PostgreSQL records against on-disk SHA-256 artifacts.

## Decision

### 1. Dynamic Consolidated Final Technical Report & Reproducibility Runner (`G8`)
- Added `backend/scripts/build_final_report.py` using headless `matplotlib` (`Agg` backend, imported solely in offline scripts) to generate `docs/final-report/final-report.md` and 6 300-DPI PNG figures in `docs/final-report/figures/`. Every evaluation metric is loaded dynamically from Stage 35–37 JSON bundles, PostgreSQL canonical assets, Parquet metadata, and live deterministic `two_node.py` ODE runs, with a complete `§1`–`§6` traceability matrix against `sysetm_requirement.md`.
- Added `scripts/reproduce_all.py` supporting `--dry-run`, `--skip-tests`, and `--only <step>` across the 10-step verification and report pipeline.

### 2. Isolated Full-Stack Docker Topology & Optional `API_ACCESS_TOKEN` (`G9`)
- Added `backend/Dockerfile` (`python:3.12-slim`, non-root `rcapp`), `frontend/Dockerfile` (`node:22-alpine` multi-stage standalone Next.js 16 runner with `output: "standalone"` in `next.config.ts`), and `radiative-cooling-platform/compose.full.yaml` (`name: radiative-cooling-fullstack`) binding host ports `5433`, `6380`, `8001`, and `3001` with `worker` subscribed to `-Q default,global_standard,global_large,optimization,surrogate` and `compose.yaml` (`5432`/`6379`) preserved untouched.
- Added pure-ASGI `ApiTokenMiddleware` (`app/core/auth.py`, registered inside `CORSMiddleware`) reading `settings.api_access_token` (`API_ACCESS_TOKEN`):
  - **Unset/empty (default):** Strict pass-through with zero runtime overhead and 100% compatibility with existing developer workflows and test suites.
  - **Configured:** Exempts `OPTIONS` and `/api/v1/health`; validates `Authorization: Bearer <token>`, `X-API-Token: <token>`, or `?access_token=<token>` via `secrets.compare_digest`, returning `401` `API_TOKEN_REQUIRED` otherwise.
- Added centralized `frontend/src/lib/api-fetch.ts` (`apiFetch` + `withAccessToken`) wired across all 36 `fetch` calls and all 14 SSE/export URL builders in `api-client.ts`, plus `<ApiTokenControl />` in `NavBar.tsx`.

### 3. Non-Destructive Stale Cancellation Recovery, Read-Only Audit & `v0.5.0` Contract (`G10`)
- Added `POST /api/v1/ops/recover-stale-cancellations` (`older_than_minutes=30`, `dry_run=false`) and `/ops` UI controls, safely transitioning orphaned `cancelling` batches/jobs without live worker leases through legal `job_state.py` state transitions (`cancelling` -> `cancelled` / `partial_completed`) with **zero row deletions**. Executed recovery on PostgreSQL, transitioning `186ec346-...` and `89edda68-...` to `cancelled` (`cancelling_batches = 0`).
- Added strictly read-only `backend/scripts/audit_artifacts.py` generating `docs/acceptance/stage-37/artifact-audit.md` and `artifact-audit.json`, verifying 100% SHA-256 integrity across all protected Stage 31–36 canonical assets.
- Bumped FastAPI application version from `0.4.0` to `0.5.0` and synchronized `api-contract.json`.

## Consequences

- `MODEL_VERSION` remains `"0.11.0"` with zero changes to physical constants, baseline simulation hashes, or PostgreSQL DDL schemas.
- All 10 gaps (`G1`–`G10`) identified against `sysetm_requirement.md` are 100% closed and empirically verified through Gates `GG0`–`GG5`.
