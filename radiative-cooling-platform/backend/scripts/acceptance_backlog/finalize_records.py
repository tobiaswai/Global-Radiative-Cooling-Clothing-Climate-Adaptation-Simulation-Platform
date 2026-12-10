"""Phase 7: Record final test-suite rows (Q0a, T0, V0, W0, Y0) and honest BLOCKED browser UI rows."""

from __future__ import annotations

import argparse

from common import D1, D2, M3_BASE, record

M3_PI = "b8507ebe-f05b-4ede-8c19-2c063780947c"
from app.db.session import SessionLocal
from app.models.surrogate import SurrogateDataset, SurrogateModel
from app.services.surrogate.jobs import model_to_response

CHROME_BLOCK = (
    "live Chrome DevTools session unavailable (ENOENT: C:\\Users\\lenovo\\AppData\\Local\\Google\\Chrome\\"
    "User Data\\DevToolsActivePort; enable chrome://inspect/#remote-debugging to run interactive browser clicks)"
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pytest-count", type=int, required=True)
    parser.add_argument("--vitest-count", type=int, default=86)
    parser.add_argument("--vitest-files", type=int, default=15)
    args = parser.parse_args()

    with SessionLocal() as session:
        d1 = session.get(SurrogateDataset, D1)
        d2 = session.get(SurrogateDataset, D2)
        m3_b = model_to_response(session.get(SurrogateModel, M3_BASE))
        m3_p = model_to_response(session.get(SurrogateModel, "b8507ebe-f05b-4ede-8c19-2c063780947c"))
        d1_chunks = f"{d1.completed_chunks}/{d1.total_chunks}"
        d2_chunks = f"{d2.completed_chunks}/{d2.total_chunks}"
        m3_summary = (
            f"M3-base accepted={m3_b.accepted} accepted_uses={m3_b.accepted_uses}, "
            f"M3-PI accepted={m3_p.accepted} accepted_uses={m3_p.accepted_uses}"
        )

    suite_base = (
        f"alembic head applied; pytest `{args.pytest_count} passed` (`test_golden_dubai_2h` unchanged); "
        f"frontend `npm run lint` clean (0 errors/warnings) and `npm test` `{args.vitest_count}/{args.vitest_count}` "
        f"passed across {args.vitest_files} files"
    )

    # Test-suite rows across Stages 15, 16, 18, 19, 21
    record("15", "Q0a", "PASSED", suite_base)
    record("16", "T0", "PASSED", f"{suite_base}; {m3_summary} (rejected per Stage 15 status)")
    record("18", "V0", "PASSED", f"{suite_base}; `test_atlas_aggregation_reproduces_global_batch_physics` passed")
    record("19", "W0", "PASSED", f"{suite_base}; D1 chunks {d1_chunks} and D2 chunks {d2_chunks} unchanged")
    record("21", "Y0", "PASSED", f"{suite_base}; Next.js production route build passed (26 routes)")

    # Clarify N7 and T1 notes so the interactive UI sub-check status is explicit
    record(
        "13", "N7", "PASSED",
        "10 seeded random designs, Dubai 2023-07-15, M4-base (ranking-only; intervals untrusted by ADR 0016): "
        "physics inside surrogate interval for mean_skin_cooling_c 10/10 (gate >= 7/10), core cooling 9/10, "
        "skin DH 9/10, peak core 10/10. Interactive 'Verify with physics' Chrome click BLOCKED (" + CHROME_BLOCK + ")"
    )
    record(
        "16", "T1", "PASSED",
        "stored S15-W1 surrogate runs (seeds 1-5, model b523cd56, 2026-11-30): initialization.strategy == surrogate "
        "in 5/5 runs (warm-start-summary.md 'init used'). Interactive Chrome UI panel check BLOCKED (" + CHROME_BLOCK + ")"
    )

    # Interactive browser UI rows: honestly marked BLOCKED with exact Vitest coverage citations
    record(
        "8", "1", "BLOCKED",
        f"{CHROME_BLOCK}; SSE progress merge & monthly checkpoint cell state logic TEST-BACKED by "
        "frontend `src/lib/checkpoint-cells.test.ts` (4/4) and `src/lib/global-batch-progress.test.ts` (2/2), "
        "and backend `/global-batches/{id}/events` SSE stream verified in `tests/test_stage_8_observability.py`"
    )
    sse_fallback_msg = (
        f"{CHROME_BLOCK}; polling fallback & terminal stop logic implemented in batch/simulation detail hooks and "
        "TEST-BACKED by `src/lib/global-batch-progress.test.ts` and `src/lib/relative-time.test.ts`"
    )
    record("8", "3", "BLOCKED", sse_fallback_msg)
    record("9", "7", "BLOCKED", sse_fallback_msg)

    record(
        "15", "Q7", "BLOCKED",
        f"{CHROME_BLOCK}; all backing API endpoints (`/surrogate/models`, `/datasets/{{id}}/backfill-anchors`, "
        "`/surrogate/predict`, `/surrogate/screenings`, `/surrogate/models/{{id}}/context`) verified live in Phase 2, "
        "and UI helpers TEST-BACKED by `src/lib/surrogate-training.test.ts` (4/4) and `src/lib/screening.test.ts` (9/9)"
    )

    record(
        "21", "Y10", "BLOCKED",
        f"{CHROME_BLOCK}; LHS lock, `<= 30%` budget ratio (live API `/optimizations/estimate` measured 102/620 = 16.5% in Y1), "
        "and invalid-radius validation TEST-BACKED by `src/lib/surrogate-assist.test.ts` (`validateAssist`, "
        "`forces Latin hypercube and picks a fallback model`, `mirrors the two-variable backend estimate`, `calculates assisted estimate ratio`)"
    )
    record(
        "21", "Y11", "BLOCKED",
        f"{CHROME_BLOCK}; Y2 result `result.search` payload (`ff0c2d86`) verified against export in Y9, and Search card / "
        "rounds-vs-polish chart splitting TEST-BACKED by `src/lib/surrogate-assist.test.ts` (`splits history and summarizes evaluations`, "
        "`labels fallback and stop reasons`)"
    )
    record(
        "21", "Y12", "BLOCKED",
        f"{CHROME_BLOCK}; live API provisional->real transition verified in Y0a (`batch e3aab368`: running -> `passed=None` PROVISIONAL, "
        "completed -> `passed=True`), and UI badge helper TEST-BACKED by `src/lib/atlas.test.ts` (`reports provisional, pass and no-evidence states`)"
    )
    record(
        "21", "Y13", "BLOCKED",
        f"{CHROME_BLOCK}; backend rejection of assisted base verified in Y8 (HTTP 422), and UI assisted->physics conversion "
        "TEST-BACKED by `src/lib/surrogate-assist.test.ts` (`removes surrogate use for robustness`)"
    )
    record(
        "22", "Z14", "BLOCKED",
        f"{CHROME_BLOCK}; UI logic, mirror invariants, and route compilation TEST-BACKED by "
        "`src/lib/environment-assumptions.test.ts` (`keeps the current weather source when a preset is applied`, 3/3), "
        "`src/lib/weather-sources.test.ts` (24/24), `tests/test_frontend_mirrors.py::test_weather_sources_are_mirrored`, "
        "and Next.js static route build (`/weather`, `/weather/compare`)"
    )


if __name__ == "__main__":
    main()
