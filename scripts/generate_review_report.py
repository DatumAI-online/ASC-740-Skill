#!/usr/bin/env python3
"""generate_review_report.py

Generate a structured Markdown provision review report from a JSON input
describing findings, open items, and sign-off status. This script does not
decide substantive tax conclusions - it only assembles a consistent,
audit-ready document structure from data supplied by the preparer/reviewer
(typically Claude, working through workpaper-review-safeguards.md).

Usage:
    python generate_review_report.py --input report_data.json --output review_report.md

Input JSON schema (all keys optional; missing keys render as "None noted."):
{
  "entity": "Example Corp",
  "period": "2026-12-31",
  "executive_summary": "...",
  "scope": "...",
  "documents_received": ["...", "..."],
  "missing_information": ["...", "..."],
  "mathematical_exceptions": ["...", "..."],
  "technical_review_questions": ["...", "..."],
  "citation_exceptions": ["...", "..."],
  "high_risk_findings": ["...", "..."],
  "medium_risk_findings": ["...", "..."],
  "low_risk_findings": ["...", "..."],
  "proposed_adjustments": ["...", "..."],
  "open_items": [{"item": "...", "owner": "...", "due_date": "..."}],
  "preparer_response": "...",
  "reviewer_conclusion": "...",
  "sign_off_status": "Not signed off / Preparer signed / Fully signed off"
}
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DISCLAIMER = (
    "**Disclaimer:** This report is a preparation and review aid. It is not an audit "
    "opinion, legal opinion, or tax opinion. Management remains responsible for the "
    "financial statements. A qualified tax professional must review material judgments. "
    "Exact Codification citations require verified access. Tax rates and tax laws must be "
    "confirmed for the applicable period and jurisdiction."
)


def render_list(items: list, empty_text: str = "None noted.") -> str:
    if not items:
        return empty_text
    return "\n".join(f"- {item}" for item in items)


def render_open_items(items: list) -> str:
    if not items:
        return "None noted."
    lines = ["| Item | Owner | Due Date |", "|---|---|---|"]
    for entry in items:
        lines.append(
            f"| {entry.get('item', '')} | {entry.get('owner', '')} | {entry.get('due_date', '')} |"
        )
    return "\n".join(lines)


def build_report(data: dict) -> str:
    entity = data.get("entity", "[Entity]")
    period = data.get("period", "[Period]")

    sections = [
        f"# Provision Review Report — {entity} — {period}",
        "",
        "## Executive Summary",
        data.get("executive_summary", "None noted."),
        "",
        "## Scope",
        data.get("scope", "None noted."),
        "",
        "## Documents Received",
        render_list(data.get("documents_received", [])),
        "",
        "## Missing Information",
        render_list(data.get("missing_information", [])),
        "",
        "## Mathematical Exceptions",
        render_list(data.get("mathematical_exceptions", [])),
        "",
        "## Technical Review Questions",
        render_list(data.get("technical_review_questions", [])),
        "",
        "## Citation Exceptions",
        render_list(data.get("citation_exceptions", [])),
        "",
        "## Findings by Risk Level",
        "### High Risk",
        render_list(data.get("high_risk_findings", [])),
        "### Medium Risk",
        render_list(data.get("medium_risk_findings", [])),
        "### Low Risk",
        render_list(data.get("low_risk_findings", [])),
        "",
        "## Proposed Adjustments",
        render_list(data.get("proposed_adjustments", [])),
        "",
        "## Open Items",
        render_open_items(data.get("open_items", [])),
        "",
        "## Preparer Response",
        data.get("preparer_response", "None noted."),
        "",
        "## Reviewer Conclusion",
        data.get("reviewer_conclusion", "None noted."),
        "",
        "## Sign-Off Status",
        data.get("sign_off_status", "Not signed off."),
        "",
        "---",
        "",
        DISCLAIMER,
        "",
    ]
    return "\n".join(sections)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a Markdown provision review report.")
    parser.add_argument("--input", required=True, help="Path to input JSON.")
    parser.add_argument("--output", required=True, help="Path to write the Markdown report.")
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    output_path = Path(args.output).resolve()

    if not input_path.is_file():
        print(f"Not a file: {input_path}")
        return 1

    data = json.loads(input_path.read_text(encoding="utf-8"))
    report = build_report(data)
    output_path.write_text(report, encoding="utf-8")
    print(f"Wrote review report to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
