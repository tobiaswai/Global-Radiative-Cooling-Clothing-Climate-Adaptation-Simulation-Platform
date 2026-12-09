import os
from pathlib import Path

# ============================================================
# 設定區
# ============================================================

# 統一輸出目錄
OUTPUT_DIR = "pack"

# ---------- 後端主程式（分模組） ----------
BACKEND_GROUPS = {
    "01_models": [
        "backend/app/models",
    ],
    "02_schemas": [
        "backend/app/schemas",
    ],
    "03_services": [
        "backend/app/services",
    ],
    "04_api": [
        "backend/app/api",
    ],
    "05_core_config": [
        "backend/app/core",
        "backend/app/config",
    ],
    "06_workers": [
        "backend/app/worker",
    ],
    "07_misc": [
        "backend/app",
        "backend",
    ],
}

# ---------- 測試 & 文件 ----------
TESTS_DOCS_TARGETS = {
    "backend/tests": {
        "filename": "tests_full.md",
        "title": "Backend Tests",
        "allow_exts": {".py", ".json", ".md", ".txt", ".yaml", ".yml"},
    },
    "backend/docs/acceptance": {
        "filename": "docs_acceptance.md",
        "title": "Docs – Acceptance",
        # 先只打包文字說明，避免巨大 json/csv 把檔案撐爆
        "allow_exts": {".md", ".txt"},
    },
    "backend/docs": {
        "filename": "docs_other.md",
        "title": "Docs – Other (decisions + root docs)",
        "exclude_subdirs": {"acceptance"},
        "allow_exts": {".md", ".txt", ".rst"},
    },
}

# ---------- 共用忽略規則 ----------
IGNORE_DIRS = {
    "data", "__pycache__", ".numba_cache", ".pytest_cache",
    ".venv", "venv", "dist", "build", ".mypy_cache",
    ".coverage", "htmlcov", "node_modules",
    "tests", "docs", "alembic", "scripts", "logs",
    "_build", "site",
}

IGNORE_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf",
    ".pyc", ".pyo", ".pyd", ".zip", ".tar", ".gz",
    ".db", ".sqlite", ".sqlite3", ".so", ".dll", ".exe", ".csv",
    ".dat", ".dir", ".bak", ".log", ".tmp", ".cache",
    ".pkl", ".pickle", ".jsonl", ".parquet",
    # 注意：.md / .txt 不再放在這裡，改由 allow_exts 控制
}

IGNORE_FILES = {
    ".env", ".env.local", "poetry.lock", "Pipfile.lock",
    "requirements.txt.lock", "celerybeat-schedule.dat",
    "celerybeat-schedule.dir", "celerybeat-schedule.bak",
    "pyproject.toml", "requirements.txt", "run-tests.sh",
    ".coverage", "coverage.xml",
}

MAX_FILE_SIZE = 100 * 1024          # 主程式 100 KB
MAX_FILE_SIZE_DOCS = 200 * 1024     # 文件 / 測試 200 KB


# ============================================================
# 共用工具函式
# ============================================================

def should_ignore_file(filename: str) -> bool:
    if filename in IGNORE_FILES or filename.startswith("."):
        return True
    _, ext = os.path.splitext(filename)
    return ext.lower() in IGNORE_EXTS


def detect_lang(ext: str) -> str:
    mapping = {
        ".py": "python",
        ".json": "json",
        ".yml": "yaml",
        ".yaml": "yaml",
        ".toml": "toml",
        ".md": "markdown",
        ".txt": "text",
        ".rst": "rst",
        ".ini": "ini",
        ".cfg": "ini",
        ".sh": "bash",
        ".html": "html",
        ".css": "css",
    }
    return mapping.get(ext.lower(), "")


def collect_files(
    paths: list[str],
    max_size: int | None = MAX_FILE_SIZE,
    extra_ignore_dirs: set | None = None,
    exclude_subdirs: set | None = None,
    allow_exts: set | None = None,
    exclude_files: set[str] | None = None,
) -> list[str]:
    """從指定路徑收集可打包檔案"""
    files = []
    seen = set(exclude_files or ())
    ignore_dirs = IGNORE_DIRS | (extra_ignore_dirs or set())
    exclude_subdirs = exclude_subdirs or set()

    for base in paths:
        if not os.path.exists(base):
            continue

        if os.path.isfile(base):
            name = os.path.basename(base)
            ext = os.path.splitext(name)[1].lower()

            if allow_exts is not None:
                if ext not in allow_exts:
                    continue
            else:
                if should_ignore_file(name):
                    continue

            rel = os.path.relpath(base, ".").replace("\\", "/")
            if rel not in seen:
                files.append(rel)
                seen.add(rel)
            continue

        for root, dirs, filenames in os.walk(base):
            dirs[:] = [
                d for d in dirs
                if d not in ignore_dirs
                and d not in exclude_subdirs
                and not d.startswith(".")
            ]

            for name in filenames:
                ext = os.path.splitext(name)[1].lower()

                # 若有指定 allow_exts，則只收這些副檔名
                if allow_exts is not None:
                    if ext not in allow_exts:
                        continue
                else:
                    if should_ignore_file(name):
                        continue

                full = os.path.join(root, name)
                rel = os.path.relpath(full, ".").replace("\\", "/")
                if rel in seen:
                    continue

                if max_size is not None:
                    try:
                        size = os.path.getsize(full)
                        if size > max_size:
                            print(f"  ⏭ 跳過過大: {full} ({size/1024:.1f} KB)")
                            continue
                    except OSError:
                        continue

                files.append(rel)
                seen.add(rel)

    return sorted(files)


def write_markdown(
    output_path: str,
    title: str,
    file_list: list[str],
    source_note: str = "",
) -> int:
    """寫入 markdown 並回傳檔案大小（bytes）"""
    if not file_list:
        return 0

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as out:
        out.write(f"# {title}\n\n")
        if source_note:
            out.write(f"{source_note}\n\n")
        out.write("## Directory Structure\n```text\n")
        for f in file_list:
            out.write(f"{f}\n")
        out.write("```\n\n---\n\n## Source Code\n\n")

        for f in file_list:
            out.write(f"### File: `{f}`\n")
            ext = os.path.splitext(f)[1]
            lang = detect_lang(ext)
            out.write(f"```{lang}\n")
            try:
                with open(f, "r", encoding="utf-8", errors="ignore") as infile:
                    out.write(infile.read())
            except Exception as e:
                out.write(f"# Unable to read: {e}\n")
            out.write("\n```\n\n")

    return os.path.getsize(output_path)


# ============================================================
# 打包邏輯
# ============================================================

def pack_backend() -> list[tuple[str, int, int]]:
    """打包後端主程式，回傳 [(路徑, 檔案數, 大小bytes), ...]"""
    results = []
    packed_files: set[str] = set()
    print("=" * 60)
    print("📦 打包後端主程式（分模組）")
    print("=" * 60)

    for group_name, paths in BACKEND_GROUPS.items():
        print(f"\n▶ {group_name}")
        files = collect_files(
            paths,
            max_size=MAX_FILE_SIZE,
            exclude_files=packed_files,
        )
        output_path = os.path.join(OUTPUT_DIR, f"{group_name}.md")
        if not files:
            if os.path.exists(output_path):
                os.remove(output_path)
            print("  （無檔案）")
            continue

        packed_files.update(files)
        size = write_markdown(
            output_path,
            title=f"Backend – {group_name}",
            file_list=files,
        )
        print(f"  ✅ {output_path}  ({size/1024:.1f} KB, {len(files)} files)")
        results.append((output_path, len(files), size))

    return results


def pack_tests_docs() -> list[tuple[str, int, int]]:
    """打包測試與文件，回傳 [(路徑, 檔案數, 大小bytes), ...]"""
    results = []
    print("\n" + "=" * 60)
    print("📦 打包 Tests / Docs")
    print("=" * 60)

    for target, config in TESTS_DOCS_TARGETS.items():
        print(f"\n▶ {target}")
        exclude = config.get("exclude_subdirs", set())
        allow_exts = config.get("allow_exts")

        files = collect_files(
            [target],
            max_size=MAX_FILE_SIZE_DOCS,
            exclude_subdirs=exclude,
            allow_exts=allow_exts,
        )
        if not files:
            print("  （無檔案）")
            continue

        output_path = os.path.join(OUTPUT_DIR, config["filename"])
        size = write_markdown(
            output_path,
            title=config["title"],
            file_list=files,
            source_note=f"來源：`{target}/`",
        )
        print(f"  ✅ {output_path}  ({size/1024:.1f} KB, {len(files)} files)")
        results.append((output_path, len(files), size))

    return results


# ============================================================
# 主程式
# ============================================================

def main():
    # 確保輸出目錄存在
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    all_results = []

    all_results.extend(pack_backend())
    all_results.extend(pack_tests_docs())

    # ---------- 最終大小摘要 ----------
    print("\n" + "=" * 60)
    print("📊 打包結果摘要（檔案大小）")
    print("=" * 60)

    if not all_results:
        print("沒有產出任何檔案。")
        return

    total_size = 0
    total_files = 0

    max_path_len = max(len(p) for p, _, _ in all_results)

    print(f"\n{'檔案':<{max_path_len}}  {'檔案數':>6}  {'大小':>10}")
    print("-" * (max_path_len + 20))

    for path, count, size in all_results:
        print(f"{path:<{max_path_len}}  {count:>6}  {size/1024:>8.1f} KB")
        total_size += size
        total_files += count

    print("-" * (max_path_len + 20))
    print(f"{'合計':<{max_path_len}}  {total_files:>6}  {total_size/1024:>8.1f} KB")
    print(f"\n總共產出 {len(all_results)} 個 markdown 檔案，合計 {total_size/1024:.1f} KB")
    print(f"全部檔案位於：{OUTPUT_DIR}/")
    print("✅ 全部完成")


if __name__ == "__main__":
    main()