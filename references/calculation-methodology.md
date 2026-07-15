# Calculation Methodology — Pretax Income Reconciliation

This reference covers Phase 3 of the core workflow: reconciling pretax book income to the amount actually used in the provision.

## Reconciliation structure

```text
Trial-balance pretax income
+/- consolidation entries
+/- top-side adjustments
+/- provision-only reclassifications
= pretax income used in the provision
```

Reconcile the total to the draft (or final) financial statements. Perform this reconciliation **by tax-paying entity and jurisdiction** whenever the data permits — a single consolidated number hides errors and makes jurisdictional current/deferred calculations unreliable.

## Step-by-step

1. **Start with each legal entity's trial-balance pretax income.** Confirm the trial-balance version/date used and document it (source-document field on the workpaper).
2. **Layer in consolidation entries** — intercompany eliminations, purchase-accounting adjustments, minority-interest adjustments — attributing each to the entity/jurisdiction it actually affects where possible.
3. **Layer in top-side adjustments** made outside the trial balance (e.g., manual JEs booked at the consolidated level). These need their own line so they're visible to reviewers, not buried inside a blended number.
4. **Layer in provision-only reclassifications** — items reclassified for tax-provision purposes only (e.g., regrouping certain income/expense lines) that do not change total consolidated pretax income but do change which entity/jurisdiction bucket an amount sits in.
5. **Tie the result to the financial statements.** Any unexplained difference is a review finding, however small — see `references/workpaper-review-safeguards.md`.

## Common errors to flag on review

- Pretax income reconciliation performed only at the consolidated level when entity-level data was available — flag as a completeness/quality gap, not an ASC requirement violation, unless a specific citation supports treating it as one.
- Top-side adjustments not separately visible (netted into a trial-balance line without a separate entry) — flag for transparency even if the total ties.
- A provision-only reclassification that inadvertently changes the consolidated total (it should not — reclassifications move amounts between buckets, they don't create or destroy pretax income).
- Using a draft trial balance in the final provision without confirming no further changes were made.

## Relationship to later phases

The entity/jurisdiction-level pretax income produced here feeds directly into:
- Current tax provision (`current-tax-provision.md`) — taxable income starts from this reconciled pretax income by entity/jurisdiction.
- Deferred tax analysis (`deferred-tax-analysis.md`) — temporary differences are identified and measured by tax-paying component.
- Valuation allowance (`valuation-allowance-analysis.md`) — historical results by jurisdiction depend on this reconciliation being accurate and consistently prepared period over period.
