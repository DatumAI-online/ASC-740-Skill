# Fictional Example — Apex Fictional Manufacturing, Inc.

```text
FICTIONAL TRAINING DATA. NOT TAX ADVICE. NOT BASED ON AN ACTUAL TAXPAYER.
```

This folder contains a complete, self-contained worked example of an annual ASC 740 provision for a fictional calendar-year U.S. manufacturer, **Apex Fictional Manufacturing, Inc.** It exists to demonstrate this Skill's workflow and review procedures, including how the Skill should catch a set of intentionally planted errors.

## Files

- `assumptions.json` — illustrative tax rates and entity facts (labeled as assumptions, not current law)
- `trial-balance-summary.csv` — summarized trial balance pretax income
- `book-to-tax-adjustments.csv` — permanent and temporary differences
- `deferred-tax-inventory.csv` — deferred tax asset/liability detail, including a beginning balance that does not tie to the "prior year" figure on purpose
- `carryforwards.csv` — NOL detail, including one entry with a missing expiration date
- `payments.csv` — estimated payments record
- `expected-review-findings.md` — the answer key: every intentionally planted issue and why it's wrong
- `example-output.md` — a worked review report showing how the Skill should identify and explain each issue

## Intentionally planted issues (see `expected-review-findings.md` for full detail)

1. Estimated payments incorrectly reducing tax expense instead of only the payable
2. One temporary difference with the wrong sign
3. Beginning deferred-tax balance that does not tie to the prior year
4. An unexplained hardcoded formula result
5. A carryforward with a missing expiration date
6. A material ETR item classified as "other" without disaggregation
7. A non-P&L deferred movement incorrectly included in tax expense
8. An unverified ASC citation placeholder
9. An entity missing from the jurisdiction matrix
10. Journal-entry debits and credits that initially do not balance

Use this example to sanity-check that the Skill (or a person applying its workflow) actually catches each planted issue rather than glossing over it.
