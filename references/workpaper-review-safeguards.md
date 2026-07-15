# Workpaper Review Safeguards

The complete set of review controls this Skill applies when reviewing a provision — whether one it prepared itself or one supplied by the user. Work through each category in order and record findings by risk level (High / Medium / Low) in the review report.

## Completeness controls

- Entity list agrees with legal-entity records; filing jurisdictions agree with the compliance/filing calendar.
- Every tax-paying component identified in Phase 1 scoping appears in **every** schedule where it should logically appear — the entity-jurisdiction matrix, deferred-tax inventory, book-to-tax adjustments, and journal entries. Cross-check the Phase 1 entity list against each of these individually rather than assuming agreement in one schedule implies agreement in the others; an entity silently dropped from one schedule (even a disregarded entity with no separate federal liability) can still have state-level attributes that get excluded from the provision entirely.
- Trial-balance version used is documented (date, source system, whether pre- or post-adjustment).
- Top-side entries and consolidation eliminations are included in the pretax income reconciliation.
- Material subsequent events (through the report date) have been considered.
- Missing documents are tracked in the completeness assessment (see `data-request-checklist.md`) and carried into the open-items list.
- Every material workpaper balance identifies a source document.

## Current-tax controls

- Pretax income ties to the trial balance and draft financial statements, by entity and jurisdiction where data permits.
- Book-to-tax adjustments (permanent and temporary) tie to underlying schedules, not just summary totals.
- Permanent vs. temporary classification is correct for each adjustment.
- Rates and credits have documented, dated sources — never a rate embedded in code or assumed from memory.
- Tax payments (estimates, extensions, withholding) reduce the **payable/receivable**, not the **tax expense**.
- Return-to-provision adjustments agree with the final filed return (see `return-to-provision-analysis.md`).

## Deferred-tax controls

- Beginning deferred-tax balances tie to the prior period's final (audited, if applicable) provision.
- Book carrying amounts tie to the current final trial balance; tax bases agree with the return or supporting schedules.
- Temporary-difference signs are correct — verify by reference to how the item will affect future taxable income, not a memorized shortcut.
- Character (ordinary/capital) and expected reversal pattern are documented for each item.
- Enacted rates applied match the rate expected at reversal, not simply the current rate, if a rate change is already enacted.
- Deferred taxes are not discounted.
- Different jurisdictions and tax-paying components are not improperly netted together.
- Non-P&L deferred tax movements (OCI, equity, business combinations, discontinued operations, CTA) are removed from the P&L deferred tax expense calculation — see `intraperiod-tax-allocation.md`.
- Ending balances tie to the footnote and general ledger.

## Valuation-allowance controls

- Analysis performed by jurisdiction and character (ordinary vs. capital), not on a blended basis.
- Both positive and negative evidence are documented, per `valuation-allowance-analysis.md`.
- Historical results used are supported by actual financial statements, not estimates.
- Forecasts agree with approved budgets/forecasts used elsewhere in the financial statements (impairment testing, going-concern analysis, etc.) — flag any inconsistency.
- Carryforward expirations and character/usage limitations are incorporated into the realization analysis.
- Any relied-upon tax-planning strategy is feasible, within management's control, and would result in the recognition of tax benefits — not merely asserted.
- Sensitivity analysis on key assumptions is documented.
- Changes in the valuation-allowance conclusion from the prior period are explained.

## Uncertain-tax-position controls

- Open years and jurisdictions inventoried are complete against the statute-of-limitations schedule.
- Material positions have a written technical analysis: relevant facts, authority (with verification status), recognition step, and measurement step, kept as separate analyses.
- Interest and penalty calculations are applied consistently across positions.
- Settlements and statute expirations during the period are supported by correspondence or documentation.
- The unrecognized tax benefit rollforward reconciles (beginning + additions − settlements − statute lapses = ending).
- Effective-tax-rate and disclosure effects of UTP changes are identified separately from other ETR reconciliation items.

## Spreadsheet / workpaper controls

- Inputs, formulas, and outputs are structurally or visually separated.
- No formula cell has been silently replaced with a hardcoded value without an explained reason.
- Formula ranges are complete (no truncated SUM ranges, no rows added below a formula's range).
- Signs are consistent throughout a schedule (e.g., DTAs positive, DTLs negative, applied consistently).
- All rollforwards reconcile (beginning + activity = ending).
- Every material balance has a source reference.
- Version and review status (preparer, reviewer, date) are recorded.
- Any change made after review sign-off is logged with a reason.
- Independent recalculation is performed for material schedules (current tax, deferred tax rollforward, ETR reconciliation) using `scripts/provision_math_checks.py` wherever the data is available in structured form.

## Final sign-off controls (the ultimate tie-out)

```text
Provision workpaper = journal entry = general ledger = financial statements = income-tax footnote
```

- Confirm each equality explicitly; list any unexplained difference, however small, in the open-items list.
- All review notes are resolved or explicitly carried forward as open items.
- All assumptions are identified and approved by the appropriate reviewer/management.
- All unverified citations are disclosed per `authority-and-citation-policy.md`.
- Preparer and reviewer sign-offs are recorded in `templates/preparer-reviewer-signoff.md`.
