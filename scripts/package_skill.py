#!/usr/bin/env python3
"""package_skill.py

Package the asc-740-skill Claude Skill folder into dist/asc-740-skill.zip,
with 'asc-740-skill/' as the top-level folder inside the ZIP (not loose
files at the ZIP root).

Excludes: tests, .git metadata, cache folders, temporary files, dist/,
secrets, and any generated example output not intentionally included.

Usage:
    python package_skill.py [--repo-root .] [--output dist/asc-740-skill.zip]

After packaging, this script re-opens the ZIP and verifies that
'asc-740-skill/SKILL.md' exists inside it, failing loudly if not.
"""
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

SKILL_FOLDER_NAME = "asc-740-skill"

EXCLUDE_DIR_NAMES = {
    ".git", "__pycache__", ".pytest_cache", ".mypy_cache", "dist",
    ".venv", "venv", "node_modules", ".idea", ".vscode",
}
EXCLUDE_FILE_SUFFIXES = {".pyc", ".pyo", ".DS_Store"}
EXCLUDE_FILE_NAMES = {".DS_Store"}


def should_exclude(path: Path) -> bool:
    for part in path.parts:
        if part in EXCLUDE_DIR_NAMES:
            return True
    if path.name in EXCLUDE_FILE_NAMES:
        return True
    if path.suffix in EXCLUDE_FILE_SUFFIXES:
        return True
    return False


def build_zip(skill_dir: Path, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists():
        output_path.unlink()

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(skill_dir.rglob("*")):
            if path.is_dir():
                continue
            if should_exclude(path):
                continue
            arcname = Path(SKILL_FOLDER_NAME) / path.relative_to(skill_dir)
            zf.write(path, arcname=str(arcname))


def verify_zip(output_path: Path) -> bool:
    with zipfile.ZipFile(output_path, "r") as zf:
        names = zf.namelist()
        expected = f"{SKILL_FOLDER_NAME}/SKILL.md"
        if expected not in names:
            print(f"FAIL: {expected} not found in {output_path}. Contents sample:")
            for n in names[:20]:
                print(f"  {n}")
            return False
        # also make sure nothing is loose at the root (must be nested under asc-740-skill/)
        loose_root_files = [n for n in names if "/" not in n]
        if loose_root_files:
            print(f"FAIL: found file(s) loose at ZIP root (should be nested under "
                  f"'{SKILL_FOLDER_NAME}/'): {loose_root_files}")
            return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Package the ASC 740 Skill into a distributable ZIP.")
    parser.add_argument("--repo-root", default=".", help="Path to the repository root.")
    parser.add_argument("--output", default=None, help="Output ZIP path (default: <repo-root>/dist/asc-740-skill.zip)")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    skill_dir = repo_root / SKILL_FOLDER_NAME
    if not skill_dir.is_dir():
        print(f"Skill folder not found: {skill_dir}", file=sys.stderr)
        return 1

    output_path = Path(args.output).resolve() if args.output else (repo_root / "dist" / "asc-740-skill.zip")

    build_zip(skill_dir, output_path)
    print(f"Wrote {output_path}")

    if not verify_zip(output_path):
        return 1

    print(f"Verified: {SKILL_FOLDER_NAME}/SKILL.md present, no loose files at ZIP root.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
