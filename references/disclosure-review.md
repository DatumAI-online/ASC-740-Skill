# Disclosure Review

Guidance for reviewing the income-tax footnote and related disclosures for consistency with the underlying provision workpapers. This file does not assert specific disclosure requirements as GAAP citations unless verified — see `authority-and-citation-policy.md`.

## What to check

- **Tie-out**: every number in the tax footnote traces to a workpaper schedule, the general ledger, and the financial statements. Flag any footnote figure that cannot be traced.
- **Consistency of components**: current vs. deferred split, federal/state/foreign split, and continuing-operations vs. other-category splits in the footnote match the intraperiod allocation schedule.
- **Effective tax rate reconciliation**: the disclosed rate reconciliation items match `templates/effective-tax-rate-reconciliation.csv`, and any "other" line is immaterial or explained.
- **Deferred tax components table**: gross DTAs and DTLs by category tie to `templates/deferred-tax-inventory.csv`; valuation allowance shown separately, not netted into gross amounts without labeling.
- **Carryforwards**: NOL/credit carryforward amounts and expiration disclosures tie to `templates/carryforward-expiration-schedule.csv`.
- **Uncertain tax positions**: unrecognized tax benefit rollforward, interest/penalties policy, and reasonably possible changes in the next 12 months tie to `templates/uncertain-tax-benefit-rollforward.csv`.
- **Open tax years / statute status**: consistent with the UTP inventory's statute-of-limitations tracking.
- **Subsequent events**: material tax events between the balance-sheet date and issuance (enacted law changes, settlements, ownership changes) are reflected or disclosed as appropriate.
- **Consistency across periods**: current-period disclosure format and categories are comparable to the prior period, or the change is explained.

## Prohibited framing

- Do not describe a disclosure practice as "required by ASC 740" unless the specific requirement has been verified against the Codification or a supplied authoritative source. Where uncertain, use: `Exact ASC paragraph verification required. No paragraph citation has been supplied.`
- Do not draft footnote language that presents an unresolved review question as settled fact.
- Do not assert that a disclosure is materially compliant — that is an audit/assurance conclusion outside this Skill's role. Instead, report what ties out, what doesn't, and what requires professional judgment.

## Output

A disclosure review section within the review report (see `workpaper-review-safeguards.md` and `../scripts/generate_review_report.py`) listing: items that tie out cleanly, items that do not tie out (with the specific break), and items requiring professional judgment or additional verification before the footnote is finalized.
