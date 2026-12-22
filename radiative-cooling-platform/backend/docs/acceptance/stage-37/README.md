# Stage 37 Acceptance Report (`ADR 0037` — Release `v0.5.0`)

- **Overall Verdict**: **`PASS`**
- **Platform Release**: `v0.5.0` (`MODEL_VERSION = "0.11.0"`)
- **Generated (UTC)**: `2026-12-22T02:14:03.997452+00:00` (`26.682s`)

## Gate Summary

| Gate | Verdict | Key Empirical Evidence |
| :--- | :---: | :--- |
| `GG0` Physics & Canonical Asset Invariance | `PASS` | `MODEL_VERSION=0.11.0`, Golden Case exit `0`, `11/11` canonical assets SHA-256 verified |
| `GG1` Consolidated Final Report & Reproducer (`G8`) | `PASS` | `docs/final-report/final-report.md` (`24281 B`), `6` 300-DPI PNG figures, `0` broken local links (`55` checked), `reproduce_all.py --dry-run` exit `0` |
| `GG2` Optional Shared API Token (`G9`) | `PASS` | Default unset pass-through; enforced `401 API_TOKEN_REQUIRED` (with CORS headers) + `Bearer` / `X-API-Token` / `?access_token=` `200` + `/api/v1/health` & `OPTIONS` exempt |
| `GG3` Full-Stack Docker Topology (`G9`) | `PASS` | `compose.full.yaml` (`6` services, ports `5433/6380/8001/3001`, all `5` Celery queues) validated via `docker compose config`; dev `compose.yaml` untouched |
| `GG4` Stale Cancellation Recovery & Audit (`G10`) | `PASS` | `cancelling_batches=0`, `186ec346-...` & `89edda68-...` transitioned to `cancelled` (`deletions_performed=0`), `backlog-inventory.md` clean |
| `GG5` Release `v0.5.0` OpenAPI Contract Parity | `PASS` | `app.version=0.5.0`, `118` routes, `218` schemas match `api-contract.json` bit-for-bit |
