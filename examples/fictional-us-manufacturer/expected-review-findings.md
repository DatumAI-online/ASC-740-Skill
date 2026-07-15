# Expected Review Findings — Apex Fictional Manufacturing, Inc.

```text
FICTIONAL TRAINING DATA. NOT TAX ADVICE. NOT BASED ON AN ACTUAL TAXPAYER.
```

This is the answer key. A correct application of this Skill's review workflow (`references/workpaper-review-safeguards.md`) should identify all ten issues below.

## 1. Estimated payments incorrectly reducing tax expense

`payments.csv` shows $1,600,000 of estimated payments for the year. If a draft current-tax-provision schedule nets these against **current tax expense** rather than only against the **tax payable/receivable**, that is an error. Estimated payments never reduce tax expense — only the payable balance. Correction: current tax expense stays based on estimated taxable income × rate; payments are subtracted only in the separate payable/receivable calculation.

## 2. One temporary difference with the wrong sign

The warranty reserve is a book accrual not yet deductible for tax purposes. That means **taxable income is higher than book income** for this item (a positive book-to-tax adjustment), and it creates a **deferred tax asset** (future deductible amount). `deferred-tax-inventory.csv` correctly shows a positive DTA (105,000), but a preparer who miscoded this as a deferred tax *liability*, or who applied a negative adjustment in the book-to-tax schedule, would have the sign backwards. Correction: confirm the reserve is a future deductible temporary difference — DTA, not DTL — and that the current-year book-to-tax adjustment increases (not decreases) estimated taxable income.

## 3. Beginning deferred-tax balance not tying to the prior year

`deferred-tax-inventory.csv` shows a beginning balance of -210,000 for the fixed-asset temporary difference, but the fictional "prior year final provision" figure was -235,000. This $25,000 unexplained difference must be investigated and resolved before the rollforward can be accepted — per `workpaper-review-safeguards.md`, beginning balances must tie to the prior period's final provision.

## 4. Unexplained hardcoded formula result

(Demonstrated conceptually in `example-output.md`.) A workpaper cell showing a deferred tax computation result with no visible formula — just a typed-in number — is a spreadsheet control failure per `workpaper-review-safeguards.md`, even if the number happens to be correct, because it cannot be independently recalculated or audited.

## 5. Carryforward with a missing expiration date

`carryforwards.csv` shows a state NOL carryforward with no expiration year populated. This must be resolved before the carryforward can be relied upon in the valuation-allowance analysis — an indefinite assumption cannot be made without confirming the actual state's carryforward rules.

## 6. Material ETR item classified as "other"

(Demonstrated in `example-output.md`.) A rate reconciliation with an "other" line that is large relative to total tax expense must be investigated and disaggregated into its actual components rather than left as an unexplained catch-all.

## 7. Non-P&L deferred movement incorrectly included in tax expense

`deferred-tax-inventory.csv` includes a foreign-currency-translation-related deferred item that belongs in OCI, not continuing operations. If this item's movement was included in the P&L deferred tax expense calculation, that overstates or understates tax expense in continuing operations and misstates the intraperiod allocation. Correction: remove non-P&L movements from the P&L deferred tax expense line per `intraperiod-tax-allocation.md`.

## 8. Unverified ASC citation placeholder

(Demonstrated in `example-output.md`.) Any draft memo language that states a specific ASC paragraph number without the preparer having actually verified it against a primary or licensed source must be flagged as `Exact ASC paragraph verification required. No paragraph citation has been supplied.` — not stated as if confirmed.

## 9. Entity missing from the jurisdiction matrix

`assumptions.json` lists two tax-paying components (`Apex Fictional Manufacturing, Inc.` and `Apex Fictional Distribution, LLC`), but if an entity-jurisdiction matrix omits the LLC, that is a completeness failure — every tax-paying component in scope must appear in the matrix, and its omission could mean its income and attributes are excluded from the provision entirely.

## 10. Journal entry debits and credits that initially do not balance

(Demonstrated in `example-output.md`, and detectable automatically via `scripts/provision_math_checks.py` on a populated `journal-entry-template.csv`.) A draft journal entry must be corrected so total debits equal total credits before it can be posted or accepted.
