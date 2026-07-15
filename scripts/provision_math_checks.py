#!/usr/bin/env python3
"""provision_math_checks.py

Deterministic arithmetic and structural checks over provision schedules
supplied as CSV files (matching the templates/ schemas in this Skill).

This script intentionally contains NO substantive tax rates or tax-law
conclusions - it only checks that the numbers a preparer has already
entered are internally consistent (rollforwards tie, debits = credits,
etc.). It cannot tell you whether a number is *correct* from a tax-law
standpoint, only whether the arithmetic and structure are consistent.

Usage:
    python provision_math_checks.py --dir /path/to/csv/schedules [--threshold 1.00]

Looks for these files by name in --dir (any may be absent; absent files
are skipped and reported as "not provided"):
    deferred-tax-rollforward.csv
    effective-tax-rate-reconciliation.csv
    current-tax-provision.csv
    journal-entry-template.csv
    uncertain-tax-benefit-rollforward.csv

Also runs one cross-file check, when both files are present:
    current-tax-provision.csv's Gross Current Tax vs. journal-entry-template.csv's
    "Current tax expense" debit -- a mismatch is a signal that payments or
    another payable-only item may have been netted into tax expense.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def to_float(value: str) -> float | None:
    if value is None:
        return None
    value = value.strip().replace(",", "").replace("$", "")
    if value == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


def read_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check_rollforward(rows: list[dict], threshold: float) -> list[str]:
    findings = []
    activity_cols = [
        "P&L Activity", "OCI Activity", "Equity Activity",
        "Business Combination Activity", "Discontinued Ops Activity", "Other Activity",
    ]
    for i, row in enumerate(rows, start=2):  # row 1 is header
        beg = to_float(row.get("Beginning Balance", ""))
        end = to_float(row.get("Ending Balance", ""))
        if beg is None or end is None:
            findings.append(f"Row {i} ({row.get('Account/Item', '?')}): beginning or ending balance is not numeric.")
            continue
        activity_total = 0.0
        for col in activity_cols:
            v = to_float(row.get(col, ""))
            if v is not None:
                activity_total += v
        expected_end = beg + activity_total
        diff = round(expected_end - end, 2)
        if abs(diff) > threshold:
            findings.append(
                f"Row {i} ({row.get('Account/Item', '?')}): rollforward does not tie. "
                f"Beginning {beg} + activity {activity_total} = {expected_end}, "
                f"but Ending Balance is {end} (difference {diff})."
            )
    return findings


def check_journal_entry_balance(rows: list[dict], threshold: float) -> list[str]:
    findings = []
    total_debit = 0.0
    total_credit = 0.0
    for row in rows:
        d = to_float(row.get("Debit", "")) or 0.0
        c = to_float(row.get("Credit", "")) or 0.0
        total_debit += d
        total_credit += c
    diff = round(total_debit - total_credit, 2)
    if abs(diff) > threshold:
        findings.append(
            f"Journal entry does not balance: total debits {total_debit} != total credits "
            f"{total_credit} (difference {diff})."
        )
    return findings


def check_etr_reconciliation(rows: list[dict], threshold: float) -> list[str]:
    findings = []
    total_dollar = 0.0
    for row in rows:
        v = to_float(row.get("Dollar Amount", ""))
        if v is not None:
            total_dollar += v
    # We cannot independently know "total tax expense" without it being supplied
    # as a labeled row; check only that percentage column sums in a directionally
    # sane way if present.
    total_pct = 0.0
    pct_found = False
    for row in rows:
        raw = row.get("Percentage of Pretax Income", "")
        if raw and raw.strip().endswith("%"):
            try:
                total_pct += float(raw.strip().rstrip("%"))
                pct_found = True
            except ValueError:
                findings.append(f"Non-numeric percentage value in ETR reconciliation: '{raw}'")
    if pct_found and abs(total_pct) > 200:
        findings.append(
            f"ETR reconciliation percentage components sum to {total_pct}%, which is "
            "implausible for a typical reconciliation - review for sign or classification errors."
        )
    return findings


def check_current_tax_consistency(rows: list[dict], threshold: float) -> list[str]:
    findings = []
    for i, row in enumerate(rows, start=2):
        pretax = to_float(row.get("Pretax Book Income", ""))
        perm = to_float(row.get("Permanent Differences", ""))
        temp = to_float(row.get("Temporary Differences", ""))
        tax_only = to_float(row.get("Tax-Only Adjustments", ""))
        taxable = to_float(row.get("Estimated Taxable Income", ""))
        if None in (pretax, perm, temp, tax_only, taxable):
            continue
        expected_taxable = pretax + perm + temp + tax_only
        diff = round(expected_taxable - taxable, 2)
        if abs(diff) > threshold:
            findings.append(
                f"Row {i} ({row.get('Entity/Jurisdiction', '?')}): estimated taxable income does not "
                f"foot. Pretax {pretax} + permanent {perm} + temporary {temp} + tax-only {tax_only} "
                f"= {expected_taxable}, but Estimated Taxable Income is {taxable} (difference {diff})."
            )
    return findings


def check_uncertain_tax_benefit_rollforward(rows: list[dict], threshold: float) -> list[str]:
    findings = []
    for i, row in enumerate(rows, start=2):
        beg = to_float(row.get("Beginning UTB Balance", ""))
        end = to_float(row.get("Ending UTB Balance", ""))
        if beg is None or end is None:
            continue
        additions_current = to_float(row.get("Additions - Current Period Positions", "")) or 0.0
        additions_prior = to_float(row.get("Additions - Prior Period Positions", "")) or 0.0
        settlements = to_float(row.get("Reductions - Settlements", "")) or 0.0
        lapses = to_float(row.get("Reductions - Statute Lapses", "")) or 0.0
        reductions_prior = to_float(row.get("Reductions - Prior Period Positions", "")) or 0.0
        expected_end = beg + additions_current + additions_prior - settlements - lapses - reductions_prior
        diff = round(expected_end - end, 2)
        if abs(diff) > threshold:
            findings.append(
                f"Row {i} ({row.get('Position', '?')}): UTB rollforward does not tie "
                f"(expected {expected_end}, found {end}, difference {diff})."
            )
    return findings


def check_current_tax_to_journal_entry_consistency(base: Path, threshold: float) -> list[str]:
    """Cross-file check: the final Current Tax Expense/Benefit reported on
    current-tax-provision.csv should match the current tax expense debited
    in journal-entry-template.csv. A mismatch is a strong signal that
    estimated payments or another payable-only item was netted into the
    Current Tax Expense/Benefit figure (via "Credits/True-ups" or
    otherwise) instead of only reducing the payable -- this check cannot
    tell you *why* the numbers differ, only that they do. Compare the
    difference against any payments total available separately (e.g.
    payments.csv) as a first hypothesis.
    """
    findings: list[str] = []
    ctp_path = base / "current-tax-provision.csv"
    je_path = base / "journal-entry-template.csv"
    if not ctp_path.exists() or not je_path.exists():
        return findings

    ctp_rows = read_csv(ctp_path)
    je_rows = read_csv(je_path)

    # Final Current Tax Expense/Benefit per row -- this is the figure that
    # should flow through to the journal entry unchanged.
    ctp_current_tax_expense_total = 0.0
    any_gross = False
    for row in ctp_rows:
        gross = to_float(row.get("Current Tax Expense/Benefit", ""))
        if gross is not None:
            ctp_current_tax_expense_total += gross
            any_gross = True

    if not any_gross:
        return findings

    je_current_tax_debits = 0.0
    any_je_current_tax = False
    for row in je_rows:
        account = (row.get("Account") or "").strip().lower()
        if "current tax expense" in account:
            d = to_float(row.get("Debit", "")) or 0.0
            je_current_tax_debits += d
            any_je_current_tax = True

    if not any_je_current_tax:
        return findings

    diff = round(ctp_current_tax_expense_total - je_current_tax_debits, 2)
    if abs(diff) > threshold:
        findings.append(
            "current-tax-provision.csv Current Tax Expense/Benefit "
            f"({ctp_current_tax_expense_total}) does not match the 'Current tax expense' debit "
            f"posted in journal-entry-template.csv ({je_current_tax_debits}), "
            f"difference {diff}. If this difference equals or resembles a "
            "payments/credits amount, confirm current tax expense has not "
            "been netted against estimated payments or other payable-only "
            "items -- payments reduce only the payable, never tax expense."
        )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Run deterministic math checks over provision CSV schedules.")
    parser.add_argument("--dir", required=True, help="Directory containing populated CSV schedules.")
    parser.add_argument("--threshold", type=float, default=1.00,
                         help="Dollar tolerance for rounding differences before flagging (default 1.00).")
    args = parser.parse_args()

    base = Path(args.dir).resolve()
    if not base.is_dir():
        print(f"Not a directory: {base}")
        return 1

    checks = {
        "deferred-tax-rollforward.csv": check_rollforward,
        "journal-entry-template.csv": check_journal_entry_balance,
        "effective-tax-rate-reconciliation.csv": check_etr_reconciliation,
        "current-tax-provision.csv": check_current_tax_consistency,
        "uncertain-tax-benefit-rollforward.csv": check_uncertain_tax_benefit_rollforward,
    }

    total_findings = 0
    print("# Provision Math Check Report\n")
    for filename, check_fn in checks.items():
        path = base / filename
        if not path.exists():
            print(f"## {filename}: not provided (skipped)\n")
            continue
        rows = read_csv(path)
        findings = check_fn(rows, args.threshold)
        total_findings += len(findings)
        print(f"## {filename}: {len(findings)} finding(s)")
        for f in findings:
            print(f"- {f}")
        print()

    cross_file_findings = check_current_tax_to_journal_entry_consistency(base, args.threshold)
    total_findings += len(cross_file_findings)
    print(f"## cross-check: current-tax-provision.csv vs journal-entry-template.csv: {len(cross_file_findings)} finding(s)")
    for f in cross_file_findings:
        print(f"- {f}")
    print()

    print(f"Total findings: {total_findings}")
    return 1 if total_findings > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
