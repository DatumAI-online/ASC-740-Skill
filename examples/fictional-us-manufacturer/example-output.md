# Example Output — Provision Review Report — Apex Fictional Manufacturing, Inc. — FY2026

```text
FICTIONAL TRAINING DATA. NOT TAX ADVICE. NOT BASED ON AN ACTUAL TAXPAYER.
```

This is a worked example of the kind of review report this Skill should produce when applied to the data in this folder. It intentionally surfaces all ten planted issues described in `expected-review-findings.md`.

## Executive Summary

This review covers the fictional FY2026 annual provision for Apex Fictional Manufacturing, Inc. and its disregarded entity, Apex Fictional Distribution, LLC. Ten issues were identified, ranging from a mathematically unbalanced journal entry to an unverified citation placeholder. None of the conclusions below should be read as tax advice; all figures are illustrative.

## Scope

Annual provision, calendar year 2026, U.S. federal and one illustrative state jurisdiction. Reporting entity: Apex Fictional Manufacturing, Inc. (C-corporation, fictional public business entity) and its disregarded LLC.

## Documents Received

- Trial balance summary (fictional)
- Book-to-tax adjustments (fictional)
- Deferred tax inventory (fictional)
- Carryforward schedule (fictional)
- Payment record (fictional)

## Missing Information

- Full entity-jurisdiction matrix does not currently list Apex Fictional Distribution, LLC (see Finding #9).
- State expiration schedule needed to resolve the missing NOL expiration date (Finding #5).

## Mathematical Exceptions

- Draft journal entry (illustrative, not included as a populated file in this example) initially reflected debits of $1,946,700 against credits of $0 — does not balance. **Correction required before posting.** (Finding #10)
- Beginning deferred tax balance for fixed-asset temporary difference does not tie: prior-year provision showed ($235,000); current workpaper beginning balance shows ($210,000); $25,000 unexplained difference. (Finding #3)

## Technical Review Questions

- Confirm the warranty reserve's classification is a deferred tax asset (future deductible), and that current-year book-to-tax adjustment correctly increases estimated taxable income, not decreases it. (Finding #2)
- Confirm whether the disregarded LLC's income is properly included in the federal consolidated return group's taxable income calculation, and add it to the entity-jurisdiction matrix. (Finding #9)

## Citation Exceptions

- A draft technical memo (not included in this example's data files, described here for illustration) stated "ASC 740-XX-XX-XX requires recognition of this benefit" — this is a placeholder citation and must be replaced with either a verified paragraph citation or the statement: `Exact ASC paragraph verification required. No paragraph citation has been supplied.` (Finding #8)

## Findings by Risk Level

### High Risk
- Journal entry debits ≠ credits (Finding #10)
- Estimated payments incorrectly netted against current tax expense rather than only the payable (Finding #1)
- Unverified/placeholder ASC citation used in a technical memo (Finding #8)

### Medium Risk
- Beginning deferred tax balance does not tie to prior year (Finding #3)
- Non-P&L (CTA/OCI-related) deferred movement incorrectly included in P&L tax expense (Finding #7)
- Missing NOL expiration date (Finding #5)
- Entity missing from jurisdiction matrix (Finding #9)

### Low Risk
- ETR reconciliation "other" category disproportionately large and not disaggregated (Finding #6)
- Hardcoded formula result in a deferred tax computation cell, not independently re-derivable (Finding #4)
- Sign consistency question on warranty reserve across schedules (Finding #2)

## Proposed Adjustments

- Reclassify estimated payments out of current tax expense and into the tax payable/receivable calculation only.
- Correct the deferred tax beginning balance to tie to the prior-year final provision, and document the $25,000 difference (or correct the workpaper).
- Remove the CTA-related deferred movement from the P&L deferred tax expense total; reclassify to OCI in the intraperiod allocation schedule.
- Add Apex Fictional Distribution, LLC to the entity-jurisdiction matrix and confirm its income is included.
- Obtain the missing state NOL expiration date before finalizing the valuation-allowance analysis.
- Disaggregate the ETR "other" category into its actual components.
- Replace the placeholder ASC citation with either a verified citation or the required verification-needed statement.
- Correct the journal entry so debits equal credits before posting.

## Open Items

| Item | Owner | Due Date |
|---|---|---|
| Confirm state NOL expiration date | Preparer | Before VA finalization |
| Verify LLC inclusion in federal consolidated group | Preparer/Reviewer | Before sign-off |
| Verify or remove placeholder ASC citation | Reviewer | Before memo finalization |

## Preparer Response

Not yet provided in this fictional example.

## Reviewer Conclusion

Provision is **not** ready for sign-off. Ten issues identified above must be resolved, and citations verified or flagged, before the workpaper can be tied out per `references/workpaper-review-safeguards.md`.

## Sign-Off Status

Not signed off.

---

**Disclaimer:** This report is a preparation and review aid using fictional data for demonstration purposes only. It is not an audit opinion, legal opinion, or tax opinion, and none of its figures or conclusions should be relied upon as tax advice.
