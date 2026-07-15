# Return-to-Provision Analysis

Compares the prior period's estimated provision with the tax position ultimately reflected on the **final filed** tax return (not a draft return).

## Procedure

1. Gather the prior-year provision workpapers (current tax, deferred tax, carryforwards) and the final filed federal, state, and foreign returns for that year, plus final return workpapers.
2. Recompute taxable income and tax liability as actually reported on the filed return, by jurisdiction and tax-paying component.
3. Compare to the amounts estimated in the prior-year provision.
4. For every difference, however small, identify:
   - Whether it changes **current tax**, **deferred tax**, **valuation allowance**, **uncertain tax benefits**, **tax payable/receivable**, the **effective tax rate**, or **disclosure**.
   - The root cause: a new fact, a corrected error, a change in estimate, a filing position change, or a data-entry difference between the provision and the return.
5. Classify each difference as a **current-period discrete item** versus a correction that should have been caught earlier (which may itself be a review-control finding, not just a return-to-provision item).
6. Record all differences in `templates/return-to-provision-analysis.csv`, tying each line to its source documents.

## Rules

- Tie return amounts to the **final filed** return and final return workpapers — never to a draft.
- Do not net large offsetting differences without disclosing them individually; a large "other" or net-zero return-to-provision category should be investigated and disaggregated.
- A return-to-provision adjustment is not the same as a correction of an uncertain tax position — if the difference relates to a position that was uncertain in the prior period, work it through `uncertain-tax-positions.md` instead (recognition/measurement change), not solely as a return-to-provision true-up.
- If the difference is due to a change in estimate rather than a new fact, say so explicitly; do not characterize an estimate change as an error unless there is a basis for that conclusion.
- Confirm the enacted tax rate used in the return and provision are consistent, or explain the difference (e.g., rate change enacted after provision).

## Output

A completed `return-to-provision-analysis.csv`, plus a short narrative summary identifying: total return-to-provision adjustment (current, deferred, and ETR effect), the largest individual differences and their causes, and any items requiring escalation (e.g., a recurring pattern of the same type of miss, suggesting a control gap under `workpaper-review-safeguards.md`).
