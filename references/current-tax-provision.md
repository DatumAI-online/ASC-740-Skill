# Current Tax Provision

Covers Phase 4 of the core workflow.

## Conceptual formula

```text
Pretax book income
+/- permanent differences
+/- temporary book-to-tax adjustments
+/- tax-only adjustments
= estimated taxable income

Estimated taxable income
x applicable enacted current tax rate
= gross current tax

Gross current tax
+/- credits, special taxes, true-ups, and other supported adjustments
= current tax expense or benefit
```

Keep this **separate** from the tax payable/receivable calculation below — they answer different questions (expense for the income statement vs. liability/asset for the balance sheet).

## Tax payable or receivable (separate calculation)

```text
Current tax liability
- estimated payments
- extension payments
- withholding
- refundable credits
= tax payable or receivable
```

**Never reduce current tax expense merely because estimated payments or withholding were made.** Payments only affect the payable/receivable balance, not the expense. This is one of the most common — and most consequential — errors this Skill should catch on review (see the fictional example's Finding #1).

## Working through the calculation

1. Start from the reconciled pretax income by entity/jurisdiction (`calculation-methodology.md`).
2. Classify each book-to-tax adjustment as **permanent** (never reverses — e.g., certain nondeductible expenses, certain tax-exempt income) or **temporary** (reverses in a future period and also drives a deferred tax entry — e.g., depreciation timing, accrued liabilities not yet deductible).
3. Apply tax-only adjustments (items that exist only for tax purposes, with no book counterpart).
4. Apply the **enacted, current** tax rate for the applicable jurisdiction and period. Never assume a rate — obtain it from the user or verify it against a current, authoritative source, and label it as an assumption if unverified.
5. Apply credits and other supported adjustments with documented sources (do not include a credit without a basis for the amount).
6. Separately compute the payable/receivable using actual payment records.

## Documentation requirements

For each entity/jurisdiction, document:
- Source-document reference for every adjustment
- Whether each adjustment is permanent or temporary (temporary adjustments must flow into the deferred tax schedule too — see `deferred-tax-analysis.md`)
- Rate source and effective date
- Credit calculation support
- Preparer and reviewer

## Review checkpoints

- Do payments appear only in the payable/receivable calculation, never in the expense calculation?
- Does every temporary adjustment used here also appear in the deferred tax inventory with a consistent amount and sign?
- Is the rate source documented and current for the applicable period?
- Do credit amounts tie to a credit calculation workpaper?
- Does the sum of entity/jurisdiction-level current tax tie to the consolidated current tax provision summary?
