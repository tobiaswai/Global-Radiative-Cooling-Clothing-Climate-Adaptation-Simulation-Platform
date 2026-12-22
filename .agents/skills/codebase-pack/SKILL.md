---
name: codebase-pack
description: >-
  Pack backend and frontend source code into modular Markdown bundles, and guide
  token-efficient whole-project analysis when reviewing architecture or planning
  the next development Stage. Use this skill when the user asks to pack/bundle
  the codebase, refresh pack/*.md or frontend_*.md files, or analyze the whole
  project using packed files.
---

# Codebase Pack & Whole-Project Analysis Skill

This workspace includes two Python scripts that snapshot the backend, docs/tests, and frontend into modular Markdown files (`radiative-cooling-platform/pack/*.md` and `radiative-cooling-platform/frontend/frontend_*.md`).

## 1. Regenerating Codebase Bundles

Run each script from its expected working directory (both scripts resolve paths relative to their own folder):

1. **Backend, Tests & Docs** (run inside `radiative-cooling-platform/`):
   ```powershell
   Set-Location "radiative-cooling-platform"
   python pack_selected.py
   ```
   - Script: [pack_selected.py](../../../radiative-cooling-platform/pack_selected.py)
   - Output directory: `radiative-cooling-platform/pack/`
   - Deduplication: `01_models` through `06_workers` are packed first; `07_misc` automatically excludes any file already collected in `01`–`06`.

2. **Frontend Core & Pages** (run inside `radiative-cooling-platform/frontend/`):
   ```powershell
   Set-Location "radiative-cooling-platform/frontend"
   python bundle_frontend.py
   ```
   - Script: [bundle_frontend.py](../../../radiative-cooling-platform/frontend/bundle_frontend.py)
   - Outputs:
     - `radiative-cooling-platform/frontend/frontend_core.md`
     - `radiative-cooling-platform/frontend/frontend_pages.md`

3. **Verification**:
   - Confirm `pack_selected.py` prints `✅ 全部完成` and check the summary table (expect 10 Markdown files totaling ~3.3 MB, with `07_misc.md` around ~14 KB).
   - Confirm `bundle_frontend.py` prints `✅ wrote frontend_core.md` and `✅ wrote frontend_pages.md`.

---

## 2. Bundle Inventory Reference

| Bundle Path (under `radiative-cooling-platform/`) | Approx. Size | Contents |
| :--- | :--- | :--- |
| `pack/docs_other.md` | ~169 KB | ADRs (`backend/docs/decisions/`), model parameters, environment assumptions |
| `pack/01_models.md` | ~41 KB | SQLAlchemy / DB models (`backend/app/models`) |
| `pack/05_core_config.md` | ~32 KB | Core settings & city configs (`backend/app/core`) |
| `pack/07_misc.md` | ~14 KB | `app/main.py`, `app/db`, `app/utils`, root backend configs not in `01`–`06` |
| `pack/06_workers.md` | ~81 KB | Celery app & async tasks (`backend/app/worker`) |
| `pack/04_api.md` | ~163 KB | FastAPI routers & endpoints (`backend/app/api`) |
| `pack/02_schemas.md` | ~199 KB | Pydantic request/response schemas (`backend/app/schemas`) |
| `pack/docs_acceptance.md` | ~931 KB | Stage acceptance Markdown/text reports (`backend/docs/acceptance`) |
| `pack/tests_full.md` | ~699 KB | Backend test suite (`backend/tests`) |
| `pack/03_services.md` | ~932 KB | Physics engine, surrogate ML, optimization & services (`backend/app/services`) |
| `frontend/frontend_core.md` | ~490 KB | Frontend configs, TS types, API/lib helpers, shared components |
| `frontend/frontend_pages.md` | ~964 KB | Next.js App Router pages & feature components |

---

## 3. Token-Efficient Whole-Project Analysis (IDE Guardrails)

When operating inside the IDE with direct filesystem access, **never read all bundle files in full at once** (totaling ~4.7 MB). Follow this tiered reading order when planning a new Stage or conducting an architectural review:

1. **Start with Architecture & Recent Stages (~170–210 KB)**:
   - Read `README.md` (and `docs/final-report/final-report.md` if needed) for project scope and requirements traceability.
   - Read `radiative-cooling-platform/pack/docs_other.md` for all ADRs, physical model parameters, and environment assumptions.
   - Read only the latest 1–2 Stage folders directly in `radiative-cooling-platform/backend/docs/acceptance/` (e.g., `stage-36/`, `stage-37/`) instead of loading all ~931 KB of `pack/docs_acceptance.md`.

2. **Use Bundle Headers as an Index, Not Replacement Source Files**:
   - Every bundle starts with a `## Directory Structure` block listing all packed files in the first ~80–120 lines.
   - For large bundles (`03_services.md`, `tests_full.md`, `frontend_pages.md`), read **only lines 1–120** if you need an inventory, then read and edit the **live source files** under `backend/app/` or `frontend/src/` directly.

3. **Keep Packs Fresh Before External Export**:
   - If the user asks to export bundles for external review, always re-run both scripts first so `pack/*.md` and `frontend_*.md` reflect the latest working tree changes.
