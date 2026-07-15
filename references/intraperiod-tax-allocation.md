# Intraperiod Tax Allocation

Covers Phase 9 of the core workflow.

## Purpose

Total income tax expense or benefit for the period must be allocated across the financial-statement categories that gave rise to it, not booked entirely to continuing operations.

## Categories typically requiring allocation

- Continuing operations
- Discontinued operations
- Other comprehensive income (OCI)
- Equity (e.g., certain stock-compensation or other equity-classified items)
- Other separately presented categories, as applicable

## Method

1. Identify the pretax amount and character of each item within each category for the period.
2. Determine the tax effect attributable to each category, generally starting with continuing operations and then allocating the incremental effect of other categories (the specific sequencing and any "with-and-without" or backwards-tracing mechanics should follow verified authority — flag the exact citation as requiring verification if not confirmed).
3. Build a **separate intraperiod allocation schedule** showing the tax effect by category, reconciling to total tax expense/benefit for the period.

## Critical rule

**Do not calculate deferred tax expense solely as the total change in balance-sheet deferred taxes** without first removing movements that didn't run through the income statement — OCI, equity, business combinations, discontinued operations, and foreign-currency translation movements must be identified and excluded (see `deferred-tax-analysis.md`, Phase 5 rules) before what remains is attributed across categories here.

## Documentation

For the intraperiod allocation schedule, document for each category:
- Pretax amount
- Current tax effect
- Deferred tax effect
- Total tax effect
- Source/derivation of the allocation (not just the result)
- Reviewer conclusion

Use `templates/intraperiod-allocation.csv`.

## Review checkpoints

- Does the schedule reconcile to total tax expense/benefit for the period?
- Have non-P&L deferred movements actually been excluded before allocation, not just asserted to be excluded?
- Is the allocation to discontinued operations (if any) consistent with how those operations are presented elsewhere in the financial statements?
- Is there a documented method for allocating incremental effects across categories, rather than an unexplained plug?
