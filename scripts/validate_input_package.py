#!/usr/bin/env python3
"""validate_input_package.py

Assess completeness of a set of provision source documents against the
required document list in references/data-request-checklist.md.

Accepts either:
  - a folder of files (matched heuristically by filename keywords), or
  - a JSON manifest describing what has been received.

This script never inspects file *contents* for taxpayer data and never
transmits anything outside the local environment - it only reports on
file names, modification times, and manifest entries supplied by the user.

Usage:
    python validate_input_package.py --folder /path/to/documents
    python validate_input_package.py --manifest manifest.json

Manifest JSON schema (list of objects):
[
  {"item": "Current trial balance by legal entity", "status": "received",
   "file": "TB_2026Q4.xlsx", "period": "2026-12-31"}
]

Valid status values: received, partial, missing, not_applicable, requires_clarification
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

REQUIRED_ITEMS = [
    "Current trial balance by legal entity",
    "General ledger detail",
    "Consolidation entries",
    "Top-side adjustments",
    "Draft financial statements",
    "Pretax income by jurisdiction",
    "Current-year forecast",
    "Board-approved budget",
    "Prior-year annual provision",
    "Most recent quarterly provision",
    "Current and deferred provision schedules",
    "Effective tax rate reconciliation",
    "Valuation allowance memorandum",
    "Uncertain tax position rollforward",
    "Intraperiod allocation schedule",
    "Journal entries",
    "Tax footnote",
    "Auditor review comments",
    "Prior-year open-items list",
    "Most recently filed federal returns",
    "State and local returns",
    "Foreign returns",
    "Final tax-return workpapers",
    "Book-to-tax schedules",
    "Credit calculations",
    "Elections",
    "Extensions",
    "Amended returns",
    "Return-to-provision analysis",
    "Estimated payments",
    "Extension payments",
    "Withholding",
    "Refunds",
    "Tax payment confirmations",
    "Tax-account transcripts",
    "Tax-basis balance sheet",
    "Tax depreciation / fixed-asset records",
    "Intangible amortization",
    "Lease schedules",
    "Compensation accruals",
    "Stock compensation",
    "Bad-debt reserves",
    "Inventory reserves",
    "Deferred revenue",
    "Capitalized costs",
    "Pension and postretirement amounts",
    "Loss and credit carryforwards",
    "Carryforward expiration schedules",
    "Limitation studies",
    "State apportionment",
    "Outside-basis differences",
    "Tax opinions",
    "Research memoranda",
    "Tax audit correspondence / notices",
    "Settlement agreements",
    "Statute-of-limitations schedule",
    "Acquisition and disposition documents",
    "Restructuring documents",
    "Transfer-pricing studies",
    "Intercompany agreements",
    "Tax-law-change analyses",
    "Forecast support",
    "Management representations",
]

# lightweight keyword hints for folder-scan heuristic matching only;
# this is NOT a substitute for a human classifying each item.
KEYWORD_HINTS = {
    "Current trial balance by legal entity": ["trial balance", "tb_", "trialbalance"],
    "Prior-year annual provision": ["prior year provision", "py provision", "prior-year-provision"],
    "Most recently filed federal returns": ["1120", "1065", "federal return", "form1120"],
    "Loss and credit carryforwards": ["carryforward", "nol"],
    "Tax footnote": ["footnote", "10-k tax note", "tax_footnote"],
}

STALE_DAYS_THRESHOLD = 400  # ~13 months; flag as potentially stale for an annual/interim cycle


def scan_folder(folder: Path) -> list[dict]:
    files = [p for p in folder.rglob("*") if p.is_file()]
    seen_names: dict[str, list[Path]] = {}
    for f in files:
        seen_names.setdefault(f.name.lower(), []).append(f)

    results = []
    now = time.time()
    matched_items = set()

    for item, keywords in KEYWORD_HINTS.items():
        hits = [f for f in files if any(k in f.name.lower() for k in keywords)]
        if hits:
            matched_items.add(item)
            for f in hits:
                age_days = (now - f.stat().st_mtime) / 86400
                results.append({
                    "item": item,
                    "status": "received",
                    "file": str(f),
                    "stale": age_days > STALE_DAYS_THRESHOLD,
                    "age_days": round(age_days, 1),
                })

    # duplicates by filename
    duplicates = {name: [str(p) for p in paths] for name, paths in seen_names.items() if len(paths) > 1}

    for item in REQUIRED_ITEMS:
        if item not in matched_items:
            results.append({"item": item, "status": "missing", "file": None})

    return results, duplicates


def load_manifest(manifest_path: Path) -> list[dict]:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Manifest JSON must be a list of objects.")
    valid_statuses = {"received", "partial", "missing", "not_applicable", "requires_clarification"}
    for entry in data:
        status = entry.get("status")
        if status not in valid_statuses:
            raise ValueError(f"Invalid status '{status}' for item '{entry.get('item')}'. "
                              f"Must be one of {sorted(valid_statuses)}.")
    return data


def report_from_manifest(manifest_items: list[dict]) -> str:
    by_item = {entry["item"]: entry for entry in manifest_items}
    lines = ["# Completeness Assessment (from manifest)\n"]
    counts = {"received": 0, "partial": 0, "missing": 0, "not_applicable": 0, "requires_clarification": 0}

    for item in REQUIRED_ITEMS:
        entry = by_item.get(item)
        status = entry["status"] if entry else "missing"
        counts[status] = counts.get(status, 0) + 1
        file_note = f" ({entry.get('file')})" if entry and entry.get("file") else ""
        lines.append(f"- [{status.upper()}] {item}{file_note}")

    # items in manifest not in the required list (extra/unexpected)
    extra = [e["item"] for e in manifest_items if e["item"] not in REQUIRED_ITEMS]
    if extra:
        lines.append("\n## Additional items supplied (not in standard checklist)")
        for item in extra:
            lines.append(f"- {item}")

    lines.append("\n## Summary")
    for status, count in counts.items():
        lines.append(f"- {status}: {count}")

    lines.append(
        "\n**A preliminary calculation may proceed only with clearly labeled assumptions "
        "for any 'missing' or 'requires_clarification' item. No such item may be presented as fact.**"
    )
    return "\n".join(lines)


def report_from_folder(results: list[dict], duplicates: dict) -> str:
    lines = ["# Completeness Assessment (folder scan - heuristic only)\n"]
    lines.append(
        "This is a heuristic filename scan, not a substitute for a human reviewing "
        "actual document content against the checklist in "
        "references/data-request-checklist.md.\n"
    )

    received = [r for r in results if r["status"] == "received"]
    missing = [r for r in results if r["status"] == "missing"]
    stale = [r for r in received if r.get("stale")]

    lines.append(f"## Received (heuristic match): {len(received)}")
    for r in received:
        stale_note = " [POSSIBLY STALE]" if r.get("stale") else ""
        lines.append(f"- {r['item']}: {r['file']}{stale_note}")

    lines.append(f"\n## Missing (no filename match found): {len(missing)}")
    for r in missing:
        lines.append(f"- {r['item']}")

    if duplicates:
        lines.append("\n## Duplicate filenames detected")
        for name, paths in duplicates.items():
            lines.append(f"- {name}: {', '.join(paths)}")

    if stale:
        lines.append(f"\n## Potentially stale files (older than {STALE_DAYS_THRESHOLD} days)")
        for r in stale:
            lines.append(f"- {r['file']} ({r['age_days']} days old)")

    lines.append(
        "\n**Every item not confirmed 'received' by a human must be treated as missing "
        "for purposes of issuing the missing-data report.**"
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Assess completeness of provision source documents.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--folder", type=str, help="Path to a folder of provided documents.")
    group.add_argument("--manifest", type=str, help="Path to a JSON manifest describing received documents.")
    args = parser.parse_args()

    if args.folder:
        folder = Path(args.folder).resolve()
        if not folder.is_dir():
            print(f"Not a directory: {folder}", file=sys.stderr)
            return 1
        results, duplicates = scan_folder(folder)
        print(report_from_folder(results, duplicates))
    else:
        manifest_path = Path(args.manifest).resolve()
        if not manifest_path.is_file():
            print(f"Not a file: {manifest_path}", file=sys.stderr)
            return 1
        try:
            manifest_items = load_manifest(manifest_path)
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Invalid manifest: {e}", file=sys.stderr)
            return 1
        print(report_from_manifest(manifest_items))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
