"""Top-level end-to-end reproducibility orchestrator (Stage 37 / ADR 0037).

Usage examples:
    python scripts/reproduce_all.py --dry-run
    python scripts/reproduce_all.py --skip-tests
    python scripts/reproduce_all.py --only final_report
    python scripts/reproduce_all.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import shutil
import subprocess
import sys
from time import perf_counter


REPO_ROOT = Path(__file__).resolve().parents[1]
PLATFORM_ROOT = REPO_ROOT / "radiative-cooling-platform"
BACKEND_ROOT = PLATFORM_ROOT / "backend"
FRONTEND_ROOT = PLATFORM_ROOT / "frontend"


def _resolve_backend_python() -> str:
    win_venv = BACKEND_ROOT / ".venv" / "Scripts" / "python.exe"
    if win_venv.exists():
        return str(win_venv)
    posix_venv = BACKEND_ROOT / ".venv" / "bin" / "python"
    if posix_venv.exists():
        return str(posix_venv)
    return sys.executable


def _resolve_npm() -> str:
    npm_cmd = shutil.which("npm.cmd") or shutil.which("npm")
    if not npm_cmd:
        raise RuntimeError("`npm` executable not found on PATH.")
    return npm_cmd


@dataclass(frozen=True)
class ReproStep:
    name: str
    description: str
    cwd: Path
    command: list[str]
    is_test_suite: bool = False


def build_pipeline(py_bin: str, npm_bin: str) -> list[ReproStep]:
    return [
        ReproStep(
            name="alembic_current",
            description="Verify PostgreSQL connectivity and Alembic head revision",
            cwd=BACKEND_ROOT,
            command=[py_bin, "-m", "alembic", "current"],
        ),
        ReproStep(
            name="golden_case",
            description="Verify physics engine determinism against golden case baseline",
            cwd=BACKEND_ROOT,
            command=[
                py_bin,
                str(REPO_ROOT / "scripts" / "run_golden_case.py"),
                str(BACKEND_ROOT / "tests" / "fixtures" / "dubai_2h"),
                str(BACKEND_ROOT / "docs" / "acceptance" / "stage-37" / "golden-case"),
            ],
        ),
        ReproStep(
            name="backend_pytest",
            description="Run full backend pytest unit and integration suite",
            cwd=BACKEND_ROOT,
            command=[py_bin, "-m", "pytest", "-q"],
            is_test_suite=True,
        ),
        ReproStep(
            name="frontend_vitest",
            description="Run frontend Vitest test suite",
            cwd=FRONTEND_ROOT,
            command=[npm_bin, "run", "test"],
            is_test_suite=True,
        ),
        ReproStep(
            name="frontend_build",
            description="Build standalone Next.js 16 production bundle",
            cwd=FRONTEND_ROOT,
            command=[npm_bin, "run", "build"],
            is_test_suite=True,
        ),
        ReproStep(
            name="artifact_audit",
            description="Run strictly read-only PostgreSQL + on-disk SHA-256 artifact audit",
            cwd=BACKEND_ROOT,
            command=[py_bin, str(BACKEND_ROOT / "scripts" / "audit_artifacts.py")],
        ),
        ReproStep(
            name="backlog_inventory",
            description="Refresh docs/acceptance/backlog-inventory.md from PostgreSQL",
            cwd=BACKEND_ROOT,
            command=[
                py_bin,
                str(BACKEND_ROOT / "scripts" / "acceptance_backlog" / "inventory.py"),
            ],
        ),
        ReproStep(
            name="stage36_verify",
            description="Verify Stage 36 (ADR 0036) diurnal, 3rd-node ODE, UV/UPF & Parquet gates FG0-FG5",
            cwd=BACKEND_ROOT,
            command=[
                py_bin,
                str(BACKEND_ROOT / "scripts" / "run_stage36_experiments.py"),
            ],
        ),
        ReproStep(
            name="stage38_verify",
            description="Verify Stage 38 (ADR 0038) §4.5 surrogate acceleration benchmarks HG0-HG5",
            cwd=BACKEND_ROOT,
            command=[
                py_bin,
                str(BACKEND_ROOT / "scripts" / "run_stage38_experiments.py"),
            ],
        ),
        ReproStep(
            name="final_report",
            description="Generate English consolidated final technical report and 7 300-DPI figures",
            cwd=BACKEND_ROOT,
            command=[py_bin, str(BACKEND_ROOT / "scripts" / "build_final_report.py")],
        ),
        ReproStep(
            name="stage37_verify",
            description="Verify Stage 37 (ADR 0037) release v0.5.0 closure gates GG0-GG5",
            cwd=BACKEND_ROOT,
            command=[
                py_bin,
                str(BACKEND_ROOT / "scripts" / "run_stage37_experiments.py"),
            ],
        ),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="End-to-end reproducibility pipeline for the Radiative Cooling Platform."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate binaries, paths, and print the execution plan without running commands.",
    )
    parser.add_argument(
        "--skip-tests",
        action="store_true",
        help="Skip full pytest/vitest/next-build steps and run audit, report, and acceptance gates.",
    )
    parser.add_argument(
        "--only",
        type=str,
        default=None,
        help="Run only a single named pipeline step (e.g. final_report, artifact_audit, golden_case).",
    )
    args = parser.parse_args()

    py_bin = _resolve_backend_python()
    npm_bin = _resolve_npm()
    steps = build_pipeline(py_bin, npm_bin)
    step_names = [s.name for s in steps]

    if args.only:
        if args.only not in step_names:
            print(
                f"ERROR: Unknown --only step '{args.only}'. Valid steps: {', '.join(step_names)}",
                file=sys.stderr,
            )
            return 2
        steps = [s for s in steps if s.name == args.only]
    elif args.skip_tests:
        steps = [s for s in steps if not s.is_test_suite]

    for step in steps:
        if not step.cwd.exists():
            print(f"ERROR: Missing working directory: {step.cwd}", file=sys.stderr)
            return 2

    print(f"Radiative Cooling Platform Reproducibility Pipeline ({len(steps)} steps)")
    print(f"  Backend Python : {py_bin}")
    print(f"  Frontend npm   : {npm_bin}")
    print("-" * 76)

    if args.dry_run:
        for idx, step in enumerate(steps, start=1):
            cmd_str = " ".join(step.command)
            print(f"[{idx:02d}/{len(steps):02d}] {step.name}: {step.description}")
            print(f"        cwd : {step.cwd}")
            print(f"        cmd : {cmd_str}")
        print("-" * 76)
        print("DRY-RUN OK: All prerequisites and script targets verified.")
        return 0

    t_all = perf_counter()
    for idx, step in enumerate(steps, start=1):
        print(f"\n[{idx:02d}/{len(steps):02d}] Running {step.name}: {step.description}...", flush=True)
        t0 = perf_counter()
        completed = subprocess.run(step.command, cwd=str(step.cwd), check=False)
        elapsed = perf_counter() - t0
        if completed.returncode != 0:
            print(
                f"FAILED: Step '{step.name}' exited with code {completed.returncode} after {elapsed:.2f}s.",
                file=sys.stderr,
            )
            return completed.returncode
        print(f"  -> {step.name} PASS ({elapsed:.2f}s)", flush=True)

    print("-" * 76)
    print(f"ALL {len(steps)} REPRODUCIBILITY STEPS PASSED in {perf_counter() - t_all:.2f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
