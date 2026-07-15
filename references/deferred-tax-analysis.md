# Deferred Tax Analysis

Covers Phases 5 and 6 of the core workflow: deferred taxes and loss/credit carryforwards.

## Phase 5: Deferred taxes

For each material account, identify and document:

- Financial-statement carrying amount
- Tax basis
- Temporary difference (carrying amount minus tax basis, sign-consistent)
- Taxable or deductible classification
- Character of the expected tax consequence (ordinary, capital, etc.)
- Expected reversal period
- Applicable enacted tax rate expected at reversal
- Gross deferred tax asset or liability
- Source document
- Reviewer conclusion

### General framework

```text
Temporary difference x enacted rate expected at reversal
= gross deferred tax asset or liability
```

**Do not use a sign-only shortcut** (e.g., "carrying amount higher than tax basis always means a liability") without actually analyzing how recovery of the asset or settlement of the liability will affect taxable income — this is a common source of sign errors on review (see the fictional example's Finding #2).

### Rules

- **Never discount deferred taxes** to present value.
- **Never improperly net different jurisdictions or different tax-paying components.** Confirm netting is appropriate for the specific balance-sheet presentation before combining any amounts.
- **Separately identify deferred-tax movements** recorded through: continuing operations, other comprehensive income, equity, business combinations, discontinued operations, foreign-currency translation, and other non-income-statement categories. This separation feeds directly into intraperiod allocation (`intraperiod-tax-allocation.md`) — deferred tax expense for the income statement should not simply be "total change in the balance sheet deferred tax balance" without removing non-P&L movements.

### Rollforward discipline

Every deferred tax rollforward should reconcile:

```text
Beginning gross DTA/DTL
+ current-period additions
- current-period reversals/utilizations
+/- rate changes
+/- other adjustments (acquisitions, FX, reclassifications)
= ending gross DTA/DTL
```

The beginning balance must tie to the prior-year (or prior-quarter) ending, audited/reviewed balance — an unexplained break here is a high-priority review finding (see the fictional example's Finding #3).

## Phase 6: Loss and credit carryforwards

For each carryforward, document:

- Jurisdiction
- Tax-paying component
- Type (NOL, capital loss, general business credit, foreign tax credit, etc.)
- Character
- Origin year
- Original amount
- Amount used
- Remaining amount
- Expiration year
- Applicable limitation (e.g., ownership-change limitations, annual usage caps)
- Applicable enacted rate
- Related deferred tax asset
- Valuation-allowance conclusion

**Do not assume a carryforward can offset income of a different character, entity, or jurisdiction.** Document the specific basis (statutory provision, consolidated return regulations, or other authority — with verification status per the citation policy) for any cross-entity or cross-character usage assumed in the model.

Every carryforward needs a documented expiration year (or "indefinite," where applicable and verified) — a missing expiration date is a completeness finding that blocks the valuation-allowance analysis from being reliable (see the fictional example's Finding #5).

## Review checkpoints

- Do tax bases tie to the filed return or a supporting schedule, not just an assumption?
- Are temporary-difference signs individually analyzed rather than shortcut-assumed?
- Is the enacted rate applied consistent with the expected reversal period (not just the current-year rate, if a rate change is already enacted for a future period)?
- Does the beginning balance of every rollforward tie to the prior period's reviewed ending balance?
- Is every carryforward's expiration date and limitation documented?
- Are non-P&L deferred movements excluded from the income-statement deferred tax expense?
