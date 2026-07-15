# Valuation Allowance Analysis

Covers Phase 7 of the core workflow.

## Framework

Assess deferred-tax-asset realization using both **positive and negative evidence**, organized around possible sources of taxable income:

1. Reversal of existing taxable temporary differences
2. Future taxable income (exclusive of reversing temporary differences and carryforwards)
3. Taxable income in available carryback periods
4. Qualifying tax-planning strategies

## Evidence to evaluate

- Recent cumulative losses (a well-known form of significant negative evidence)
- Historical profitability, and whether it is representative of go-forward operations
- Forecast reliability — does the forecast used here match the forecast used elsewhere (budgets, impairment testing, covenant compliance, other financial-statement estimates)?
- Carryforward expiration and character limitations
- Ownership-change limitations
- Taxable temporary-difference reversal patterns (timing and character match against deductible differences)
- Contracts, backlog, or other objectively verifiable support for future income
- Business-cycle effects that might explain a loss as non-representative
- One-time losses or gains that should be normalized out of the trend analysis
- Feasibility of tax-planning strategies (must be prudent and feasible, not merely theoretical)
- Consistency with budgets, impairment analyses, and other forecasts used elsewhere in the financial statements
- Contradictory evidence — actively look for it, don't just document evidence supporting a predetermined conclusion
- Sensitivity of the conclusion to significant assumptions (e.g., how much would the forecast have to be wrong before the conclusion flips?)

**Do not treat management's unsupported forecast as conclusive.** A forecast is one input; it needs to be tested against the entity's own track record of forecast accuracy and against other forecasts used in the same reporting period.

## Required outputs

1. **Evidence matrix** — positive vs. negative evidence, by jurisdiction/character, with source references (see `templates/valuation-allowance-evidence-matrix.csv`).
2. **Reversal-source analysis** — which of the four sources of income above supports realization of which deferred tax assets, and by how much.
3. **Forecast support analysis** — does the forecast reconcile to budgets/other forecasts, and what is its track record?
4. **Sensitivity analysis** — how the conclusion changes under reasonably possible variations in key assumptions.
5. **Preliminary conclusion** — clearly labeled as preliminary until reviewed.
6. **Open questions** — anything the analysis could not resolve with available data.
7. **Required human-review points** — flag explicitly; valuation-allowance conclusions are always an escalation trigger (see `issue-escalation-guide.md`).

## Common review findings to watch for

- A cumulative-loss position with a valuation-allowance release supported only by an unvalidated management forecast — flag as requiring stronger evidence or a smaller/no release.
- A material ETR item that should be broken out as a "valuation allowance change" but is instead buried in "other" — see `effective-tax-rate-reconciliation.md`.
- Analysis performed only at the consolidated level when jurisdiction/character-level analysis was needed because carryforwards or deferred tax assets don't offset across those boundaries.
- A sensitivity analysis that wasn't actually performed, or that doesn't identify which specific assumptions matter most.

## Output structure

Present the memo with the four-part authority/assumption structure from `authority-and-citation-policy.md`: authoritative requirements (with verification status), recommended implementation procedures (e.g., the evidence-matrix format itself is a recommended tool, not an ASC requirement), assumptions (forecast inputs, rate assumptions), and items requiring verification.
