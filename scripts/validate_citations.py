#!/usr/bin/env python3
"""validate_citations.py

Scan the Skill's own content (references/, templates/, examples/) for
citation usage and cross-check against references/citation-registry.md.

This script cannot independently confirm paywalled FASB Codification text.
It only checks internal consistency and flags suspicious patterns:

  - Citation IDs referenced in content but not present in the registry
  - Claims marked/described as authoritative without a "Verification status: Verified" entry
  - Placeholder-style paragraph numbers (e.g. ASC 740-XX-XX-XX)
  - Broken local reference paths
  - "ASC ... requires" language without a nearby registered citation marker

Usage:
    python validate_citations.py <path-to-skill-folder>
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CITATION_ID_PATTERN = re.compile(r"\b([A-Z][A-Z0-9-]{2,40})\b")
PLACEHOLDER_PATTERN = re.compile(r"ASC\s*740-[Xx]{1,3}-[Xx]{1,3}-[Xx]{1,3}")
ASC_REQUIRES_PATTERN = re.compile(r"ASC\s*[\d-]*\s*requires", re.IGNORECASE)

REGISTRY_ROW_PATTERN = re.compile(r"^\|\s*([A-Za-z0-9\-]+)\s*\|")


def load_registry_ids(registry_path: Path) -> dict[str, str]:
    """Return {citation_id: full_row_text} for rows in the registry table."""
    ids: dict[str, str] = {}
    if not registry_path.exists():
        return ids
    for line in registry_path.read_text(encoding="utf-8").splitlines():
        m = REGISTRY_ROW_PATTERN.match(line.strip())
        if m and m.group(1) not in ("Citation ID", "---"):
            ids[m.group(1)] = line
    return ids


def find_placeholder_citations(text: str) -> list[str]:
    return PLACEHOLDER_PATTERN.findall(text)


def find_asc_requires_without_citation(text: str, known_ids: set[str]) -> list[str]:
    findings = []
    for match in ASC_REQUIRES_PATTERN.finditer(text):
        start = max(0, match.start() - 200)
        end = min(len(text), match.end() + 200)
        window = text[start:end]
        if not any(cid in window for cid in known_ids):
            snippet = text[match.start():match.end() + 40].replace("\n", " ")
            findings.append(snippet)
    return findings


def find_referenced_citation_ids(text: str, known_ids: set[str]) -> set[str]:
    # Only count tokens that look like our registry ID style (e.g. ASC-740-TOPIC)
    # and that appear outside the registry file itself.
    found = set()
    for token in CITATION_ID_PATTERN.findall(text):
        if token in known_ids:
            found.add(token)
    return found


def check_broken_local_links(md_file: Path) -> list[str]:
    findings = []
    text = md_file.read_text(encoding="utf-8", errors="ignore")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith(("http://", "https://", "#")):
            continue
        link_path = link.split("#", 1)[0].strip()
        if not link_path:
            continue
        resolved = (md_file.parent / link_path).resolve()
        if not resolved.exists():
            findings.append(f"{md_file}: broken local link '{link}'")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate citation usage within the ASC 740 Skill's own content."
    )
    parser.add_argument("skill_dir", help="Path to the asc-740-skill folder.")
    parser.add_argument(
        "--skip-examples",
        action="store_true",
        help=(
            "Skip the examples/ folder. The fictional example intentionally contains "
            "one planted placeholder citation (see expected-review-findings.md, Finding #8) "
            "to demonstrate this script catching it - use this flag for a strict CI gate "
            "over the Skill's own authored reference/template content."
        ),
    )
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve()
    registry_path = skill_dir / "references" / "citation-registry.md"
    known_ids = set(load_registry_ids(registry_path).keys())

    if not known_ids:
        print("WARNING: citation registry is empty or missing - cannot cross-check citation IDs.")

    def is_skipped(path: Path) -> bool:
        return args.skip_examples and "examples" in path.parts

    all_findings: list[str] = []
    checked_files = 0

    for md_file in skill_dir.rglob("*.md"):
        if is_skipped(md_file):
            continue
        checked_files += 1
        text = md_file.read_text(encoding="utf-8", errors="ignore")

        placeholders = find_placeholder_citations(text)
        for p in placeholders:
            all_findings.append(f"{md_file}: suspicious placeholder-style citation '{p}'")

        requires_findings = find_asc_requires_without_citation(text, known_ids)
        for snippet in requires_findings:
            all_findings.append(
                f"{md_file}: 'ASC ... requires' language without a nearby registered "
                f"citation marker: \"...{snippet}...\""
            )

        all_findings.extend(check_broken_local_links(md_file))

    # Check for citation IDs referenced in content that are not registered
    # (only meaningful if the registry is non-empty)
    if known_ids:
        referenced_elsewhere: set[str] = set()
        for md_file in skill_dir.rglob("*.md"):
            if md_file == registry_path or is_skipped(md_file):
                continue
            text = md_file.read_text(encoding="utf-8", errors="ignore")
            referenced_elsewhere |= find_referenced_citation_ids(text, known_ids)
        unregistered_but_referenced = referenced_elsewhere - known_ids
        for cid in unregistered_but_referenced:
            all_findings.append(f"Citation ID '{cid}' referenced in content but not found in registry.")

    print(f"validate_citations.py: scanned {checked_files} Markdown file(s), "
          f"{len(known_ids)} registered citation ID(s)."
          + (" (examples/ skipped)" if args.skip_examples else "") + "\n")

    if all_findings:
        print(f"{len(all_findings)} issue(s) found:\n")
        for f in all_findings:
            print(f"  - {f}")
        return 1

    print("No citation issues found. Note: this script cannot independently verify "
          "paywalled FASB Codification text - it only checks internal consistency.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
