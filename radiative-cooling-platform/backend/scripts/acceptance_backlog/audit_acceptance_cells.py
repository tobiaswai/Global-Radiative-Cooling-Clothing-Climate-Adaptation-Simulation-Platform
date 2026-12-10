"""Audit all acceptance markdown files under docs/acceptance/ for any remaining blank cells or placeholders."""

from __future__ import annotations

import re
from pathlib import Path

from common import ACCEPTANCE

PLACEHOLDERS = ("<fill>", "(record drill)", "NOT RUN:")
SPLIT = re.compile(r"(?<!\\)\|")


def cells(line: str) -> list[str]:
    parts = SPLIT.split(line.strip())
    return [p.strip() for p in parts[1:-1]]


def main() -> None:
    issues: list[str] = []
    checked_files = 0
    checked_rows = 0

    target_names = {"README.md", "drills.md", "golden-refresh.md"}
    for path in sorted(ACCEPTANCE.rglob("*.md")):
        if path.name not in target_names:
            continue
        checked_files += 1
        rel = path.relative_to(ACCEPTANCE).as_posix()
        text = path.read_text(encoding="utf-8")
        for ph in PLACEHOLDERS:
            if ph in text:
                issues.append(f"{rel}: still contains placeholder {ph!r}")

        lines = text.splitlines()
        in_table = False
        obs_idx = -1
        for line_no, line in enumerate(lines, start=1):
            if line.startswith("|") and not in_table and re.match(r"^\|\s*#", line):
                hdr = cells(line)
                in_table = True
                obs_idx = next((i for i, h in enumerate(hdr) if "observed" in h.lower()), -1)
                if obs_idx < 0:
                    issues.append(f"{rel}:{line_no}: table has no Observed column: {hdr}")
                continue
            if in_table and line.startswith("|"):
                if re.match(r"^\|\s*-", line):
                    continue
                row = cells(line)
                checked_rows += 1
                if 0 <= obs_idx < len(row):
                    if not row[obs_idx]:
                        issues.append(f"{rel}:{line_no}: empty Observed cell for row {row[0]!r}")
                else:
                    issues.append(f"{rel}:{line_no}: malformed row {row}")
                continue
            if in_table and not line.startswith("|"):
                in_table = False
                obs_idx = -1

    print(f"Audited {checked_files} acceptance markdown files ({checked_rows} checklist rows).")
    if issues:
        for issue in issues:
            print("ISSUE:", issue)
        raise SystemExit(1)
    print("ZERO blank Observed cells or placeholders remaining!")


if __name__ == "__main__":
    main()
