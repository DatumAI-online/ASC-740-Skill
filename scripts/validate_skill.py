#!/usr/bin/env python3
"""validate_skill.py

Validate the structural integrity of the asc-740-skill Claude Skill folder.

Usage:
    python validate_skill.py <path-to-skill-folder>

Exits with code 0 if all checks pass, 1 if any check fails.
Does not require any API key, network access, or external dependency
beyond the Python standard library.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

EXPECTED_NAME = "asc-740-skill"
MAX_DESCRIPTION_CHARS = 1024  # conservative ceiling for Skill metadata description
SECRET_FILE_PATTERNS = (".env", "*.pem", "*.key", "id_rsa", "*.p12", "*credentials*")
FORBIDDEN_API_KEY_MARKERS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "api_key=", "apikey=")


class ValidationError(Exception):
    pass


def read_frontmatter(skill_md: Path) -> dict:
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValidationError("SKILL.md must begin with YAML frontmatter delimited by '---'.")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValidationError("SKILL.md frontmatter block is malformed (missing closing '---').")
    frontmatter_text = parts[1]
    fields: dict[str, str] = {}
    for line in frontmatter_text.strip().splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def find_local_markdown_links(text: str) -> list[str]:
    # Matches [label](path) where path does not start with http:// or https://
    links = re.findall(r"\]\(([^)]+)\)", text)
    return [
        link for link in links
        if not link.startswith(("http://", "https://", "#"))
    ]


def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"Missing required file: {skill_md}")
        return errors  # cannot continue without SKILL.md

    try:
        fields = read_frontmatter(skill_md)
    except ValidationError as e:
        errors.append(str(e))
        fields = {}

    name = fields.get("name", "")
    if name != EXPECTED_NAME:
        errors.append(f"SKILL.md 'name' must be '{EXPECTED_NAME}', found '{name}'.")

    description = fields.get("description", "")
    if not description:
        errors.append("SKILL.md is missing a required 'description' field.")
    elif len(description) > MAX_DESCRIPTION_CHARS:
        errors.append(
            f"SKILL.md description is {len(description)} chars, exceeds the "
            f"{MAX_DESCRIPTION_CHARS}-char guideline."
        )

    # Check for secret-like files anywhere in the skill folder
    for pattern in SECRET_FILE_PATTERNS:
        matches = list(skill_dir.rglob(pattern))
        if matches:
            errors.append(
                f"Found file(s) matching disallowed secret pattern '{pattern}': "
                + ", ".join(str(m) for m in matches)
            )

    # Check no file references a required API key. Python scripts are excluded from
    # this scan because this validator's own source necessarily names these markers
    # as constants to check for; scanning content files is what matters here.
    for path in skill_dir.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".json", ".csv"}:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            for marker in FORBIDDEN_API_KEY_MARKERS:
                if marker in content:
                    errors.append(
                        f"File {path} references '{marker}', which suggests a required "
                        "API key. This Skill must not require one."
                    )

    # Validate local markdown links resolve to real files, for every .md file
    for md_file in skill_dir.rglob("*.md"):
        text = md_file.read_text(encoding="utf-8", errors="ignore")
        for link in find_local_markdown_links(text):
            # strip any anchor fragment
            link_path = link.split("#", 1)[0].strip()
            if not link_path:
                continue
            resolved = (md_file.parent / link_path).resolve()
            if not resolved.exists():
                errors.append(f"Broken local link in {md_file}: '{link}' does not resolve to a file.")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_skill.py <path-to-skill-folder>", file=sys.stderr)
        return 1

    skill_dir = Path(sys.argv[1]).resolve()
    if not skill_dir.is_dir():
        print(f"Not a directory: {skill_dir}", file=sys.stderr)
        return 1

    errors = validate(skill_dir)

    if errors:
        print(f"validate_skill.py: {len(errors)} error(s) found:\n")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("validate_skill.py: all checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
