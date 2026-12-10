"""Write recorded acceptance results into the stage README tables.

    python scripts/acceptance_backlog/apply_results.py

Reads docs/acceptance/backlog-evidence/results.jsonl (latest entry per stage+row wins) and fills the
Observed column of the matching row (adding the column when a table has none). Stage 8 has no table,
so its entries go into a generated section delimited by markers.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ACCEPTANCE = ROOT / "docs" / "acceptance"
RESULTS = ACCEPTANCE / "backlog-evidence" / "results.jsonl"
STAGE_FILES = {
    "9": "stage-9-reliability/drills.md",
    "13": "stage-13-surrogate/README.md", "14": "stage-14/README.md", "15": "stage-15/README.md",
    "16": "stage-16/README.md", "17": "stage-17/README.md", "18": "stage-18/README.md",
    "19": "stage-19/README.md", "21": "stage-21/README.md", "22": "stage-22/README.md",
}
SPLIT = re.compile(r"(?<!\\)\|")
BEGIN, END = "<!-- backlog:begin -->", "<!-- backlog:end -->"


def clean(text: str) -> str:
    return " ".join(text.replace("|", "/").split())


def load() -> dict[tuple[str, str], dict]:
    latest: dict[tuple[str, str], dict] = {}
    if not RESULTS.exists():
        return latest
    for line in RESULTS.read_text(encoding="utf-8").splitlines():
        if line.strip():
            entry = json.loads(line)
            latest[(str(entry["stage"]), str(entry["row"]))] = entry
    return latest


def cells_of(line: str) -> list[str]:
    parts = SPLIT.split(line.strip())
    return [p.strip() for p in parts[1:-1]]


def fill_table(path: Path, stage: str, latest: dict) -> int:
    lines = path.read_text(encoding="utf-8").splitlines()
    out, changed, in_table, has_observed = [], 0, False, True
    for index, line in enumerate(lines):
        if line.startswith("|") and not in_table and re.match(r"^\|\s*#", line):
            header = cells_of(line)
            has_observed = "observed" in header[-1].lower()
            if not has_observed:
                line = line.rstrip() + " Observed |"
            in_table = True
            out.append(line)
            continue
        if in_table and line.startswith("|"):
            if re.match(r"^\|\s*-", line):
                out.append(line if has_observed else line.rstrip() + "---|")
                continue
            cells = cells_of(line)
            token = cells[0].split()[0] if cells and cells[0] else ""
            entry = latest.get((stage, token))
            if not has_observed:
                cells.append("")
            if entry is not None:
                cells[-1] = clean(f"{entry['status']}: {entry['observed']}")
                changed += 1
            out.append("| " + " | ".join(cells) + " |")
            continue
        if in_table and not line.startswith("|"):
            in_table = False
        out.append(line)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return changed


def fill_section(path: Path, stage: str, latest: dict, title: str) -> int:
    entries = sorted((e for (s, _), e in latest.items() if s == stage), key=lambda e: e["row"])
    if not entries:
        return 0
    block = [BEGIN, f"## {title}", "", "| # | Status | Observed |", "|---|---|---|"]
    block += [f"| {e['row']} | {e['status']} | {clean(e['observed'])} |" for e in entries]
    block.append(END)
    text = path.read_text(encoding="utf-8")
    if BEGIN in text:
        text = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _m: "\n".join(block), text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n" + "\n".join(block) + "\n"
    path.write_text(text, encoding="utf-8")
    return len(entries)


def main() -> None:
    latest = load()
    for stage, relative in STAGE_FILES.items():
        path = ACCEPTANCE / relative
        if path.exists() and any(s == stage for s, _ in latest):
            print(f"stage {stage}: {fill_table(path, stage, latest)} row(s) updated in {relative}")
    path = ACCEPTANCE / "stage-8-observability" / "README.md"
    count = fill_section(path, "8", latest, "Observed (acceptance backlog run)")
    if count:
        print(f"stage 8: {count} entries in the generated section")


if __name__ == "__main__":
    main()
