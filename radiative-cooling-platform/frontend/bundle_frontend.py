import os
from pathlib import Path

# ========== 輸出檔名 ==========
OUT_CORE = "frontend_core.md"
OUT_PAGES = "frontend_pages.md"

# 固定的設定與根檔案（放入 core）
INCLUDE_FILES = [
    "package.json", "tsconfig.json", "next.config.ts", "eslint.config.mjs",
    "AGENTS.md", "CLAUDE.md", "README.md"
]

for f in [".env.example", ".env.local.example"]:
    if os.path.isfile(f):
        INCLUDE_FILES.append(f)

# ========== 排除規則 ==========
EXCLUDE_DIRS = {
    'node_modules', '.next', '.git',
    '__tests__', 'tests', 'test', '__mocks__', 'mocks',
    'stories', '.storybook', 'fixtures', 'coverage',
    'generated',
}

EXCLUDE_EXTS = {
    '.snap', '.png', '.jpg', '.jpeg', '.gif', '.svg', '.ico',
    '.woff', '.woff2', '.ttf', '.eot',
    '.map',
    '.log',
}

EXCLUDE_FILE_PATTERNS = (
    '.test.', '.spec.', '.stories.',
    'mock', 'fixture', 'dummy',
)

MAX_FILE_SIZE = 120 * 1024  # 120 KB，不想限制可改成 None


def should_exclude_file(filename: str) -> bool:
    ext = os.path.splitext(filename)[1].lower()
    if ext in EXCLUDE_EXTS:
        return True
    lower_name = filename.lower()
    return any(p in lower_name for p in EXCLUDE_FILE_PATTERNS)


def collect_src_files():
    """收集 src/ 底下所有符合條件的檔案"""
    src_files = []
    if not os.path.isdir("src"):
        return src_files

    for root, dirs, files in os.walk("src"):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith('.')]
        if any(ex in root.split(os.sep) for ex in EXCLUDE_DIRS):
            continue

        for file in files:
            if should_exclude_file(file):
                continue

            full_path = Path(root) / file

            if MAX_FILE_SIZE is not None:
                try:
                    if full_path.stat().st_size > MAX_FILE_SIZE:
                        print(f"  ⏭ 跳過過大檔案: {full_path.as_posix()} "
                              f"({full_path.stat().st_size / 1024:.1f} KB)")
                        continue
                except OSError:
                    continue

            src_files.append(full_path.as_posix())

    return sorted(src_files)


def is_core_file(rel_path: str) -> bool:
    """判斷是否屬於 core（設定、types、lib、共用元件）"""
    # 根目錄設定檔
    if rel_path in INCLUDE_FILES:
        return True

    # types / lib / config / locales
    if rel_path.startswith("src/types/") or \
       rel_path.startswith("src/lib/") or \
       rel_path.startswith("src/config/") or \
       rel_path.startswith("src/locales/"):
        return True

    # 共用元件
    core_components = (
        "src/components/forms/",
        "src/components/layout/",
        "src/components/charts/",
        "src/components/simulation/",
        "src/components/materials/",
    )
    if any(rel_path.startswith(p) for p in core_components):
        return True

    return False


def lang_for(filename: str) -> str:
    if filename.endswith('.ts'):
        return 'typescript'
    elif filename.endswith('.tsx'):
        return 'tsx'
    elif filename.endswith(('.js', '.mjs', '.cjs')):
        return 'javascript'
    elif filename.endswith('.json'):
        return 'json'
    elif filename.endswith('.md'):
        return 'markdown'
    elif filename.endswith('.css'):
        return 'css'
    else:
        return 'text'


def write_bundle(output_path: str, title: str, file_list: list[str], public_files: list[str] | None = None):
    """寫入單一 markdown bundle"""
    with open(output_path, 'w', encoding='utf-8') as out:
        out.write(f"# {title}\n\n")
        out.write("## Directory Structure\n")
        out.write("```text\n")

        for f in file_list:
            out.write(f"frontend/{f}\n")

        if public_files is not None:
            out.write("\n# public/ (names only)\n")
            for f in public_files:
                out.write(f"frontend/{f}\n")

        out.write("```\n\n---\n\n## Source Code Files\n\n")

        count = 0
        for f in file_list:
            if not os.path.isfile(f):
                continue
            out.write(f"### File: `frontend/{f}`\n")
            out.write(f"```{lang_for(f)}\n")
            try:
                with open(f, 'r', encoding='utf-8', errors='ignore') as infile:
                    out.write(infile.read())
            except Exception as e:
                out.write(f"// Unable to read file: {e}\n")
            out.write("\n```\n\n")
            count += 1

    size = os.path.getsize(output_path)
    print(f"✅ wrote {output_path} ({size:,} bytes, {count} files)")


def main():
    src_files = collect_src_files()

    # 分成兩組
    core_files = [f for f in INCLUDE_FILES if os.path.isfile(f)]
    core_files += [f for f in src_files if is_core_file(f)]

    pages_files = [f for f in src_files if not is_core_file(f)]

    # public 只放在 core（可選）
    public_files = []
    if os.path.isdir("public"):
        for root, dirs, files in os.walk("public"):
            for file in files:
                public_files.append(Path(root, file).as_posix())
        public_files.sort()

    # 寫入兩個檔案
    write_bundle(
        OUT_CORE,
        "Frontend Core (`frontend/` - config, types, lib, shared components)",
        core_files,
        public_files=public_files,
    )

    write_bundle(
        OUT_PAGES,
        "Frontend Pages (`frontend/` - app pages + feature components)",
        pages_files,
        public_files=None,
    )


if __name__ == "__main__":
    main()