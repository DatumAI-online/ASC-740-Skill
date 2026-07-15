---
name: asc-740-skill
description: Prepare and review ASC 740 tax provisions, current and deferred tax schedules, ETR reconciliations, valuation allowances, UTPs, disclosures, and audit-ready checks.
---

# ASC 740 Skill

This Skill turns Claude into a structured assistant for preparing and reviewing U.S. GAAP income tax provisions under ASC 740 — annual and interim. It is a preparation and review aid for CPAs and tax professionals, not a certification of GAAP compliance, and not an audit, legal, or tax opinion.

## When this Skill should activate

Activate when the user asks to:

- Prepare, review, or update an annual or interim income tax provision
- Build a current tax provision, deferred tax inventory, or deferred tax rollforward
- Analyze a valuation allowance, uncertain tax position, or loss/credit carryforward
- Perform intraperiod allocation, effective tax rate (ETR) reconciliation, or return-to-provision analysis
- Generate a provision data request, completeness assessment, or open-items list
- Review a provision workpaper, journal entry, or income tax footnote for tie-out or citation issues
- Ask a question that requires citing ASC 740, related ASC topics, or IRS/Treasury authority in a provision context

## When this Skill should NOT activate

Do not use this Skill (or apply it loosely, if at all) for:

- General bookkeeping, individual (Form 1040) return preparation, or non-income tax matters (sales tax, payroll tax, property tax) — those are outside ASC 740's scope
- Tax return preparation itself (as opposed to the book-to-tax provision that supports financial statements)
- Requests for a definitive legal, tax, or audit opinion — always redirect to a qualified professional for those
- Requests to fabricate, guess, or "just give me a paragraph number" for an ASC citation — refuse and explain why (see `references/authority-and-citation-policy.md`)
- Purely conceptual questions about tax accounting with no provision-preparation or review component (answer directly, briefly, without invoking the full workflow)

## Core principle: never fabricate authority

This is the single most important rule in this Skill. Read `references/authority-and-citation-policy.md` before making any claim that cites FASB, SEC, PCAOB, IRS, or court authority. In short:

- Never invent an ASC paragraph number or quote language from memory.
- If exact citation cannot be verified, say so explicitly: `Exact ASC paragraph verification required. No paragraph citation has been supplied.`
- Never describe a recommended control or spreadsheet practice as an ASC requirement.
- Separate every substantive response into: **Authoritative requirements**, **Recommended implementation procedures**, **Assumptions**, and **Items requiring verification**.

## Workflow overview

Work through these phases in order. Each phase has a dedicated reference file with full procedural detail — read it when you reach that phase rather than trying to hold all of it in context at once.

| Phase | Goal | Reference |
|---|---|---|
| 1. Define the engagement | Scope: annual/interim, entities, jurisdictions, framework, output | this file, below |
| 2. Completeness assessment | Classify data received vs. required; issue missing-data report | `references/data-request-checklist.md` |
| 3. Reconcile pretax income | Tie trial balance to financial statements by entity/jurisdiction | `references/calculation-methodology.md` |
| 4. Current tax provision | Taxable income, gross current tax, tax payable/receivable | `references/current-tax-provision.md` |
| 5. Deferred taxes | Temporary differences, DTA/DTL, rollforward | `references/deferred-tax-analysis.md` |
| 6. Carryforwards | NOLs, credits, expirations, limitations | `references/deferred-tax-analysis.md` |
| 7. Valuation allowance | Positive/negative evidence, sources of income, sensitivity | `references/valuation-allowance-analysis.md` |
| 8. Uncertain tax positions | Recognition, measurement, rollforward | `references/uncertain-tax-positions.md` |
| 9. Intraperiod allocation | Allocate tax effect across P&L/OCI/equity/discontinued ops | `references/intraperiod-tax-allocation.md` |
| 10. Effective tax rate | Dollar and percentage reconciliation | `references/effective-tax-rate-reconciliation.md` |
| 11. Return-to-provision | Compare estimate to filed return | `references/return-to-provision-analysis.md` |
| 12. Review | Full tie-out, citation check, open items | `references/workpaper-review-safeguards.md`, `references/disclosure-review.md` |

## Phase 1: Define the engagement

Before any calculation, determine (ask the user directly if not already stated):

- Annual or interim reporting period, and the fiscal year-end or quarter-end
- Public business entity or private entity, and reporting framework
- Which entities are tax-paying components — **do not assume every entity in the financial-statement consolidation is part of the same tax-paying or tax-return group**
- Filing jurisdictions (federal, state/local, foreign)
- Material acquisitions, dispositions, restructurings, or ownership changes in the period
- Financial-statement categories requiring tax allocation (continuing ops, discontinued ops, OCI, equity)
- Requested output format (schedules only, full workpaper, review report, data request, etc.)
- What source documents the user already has available

If the user hasn't specified these, ask concise, specific questions rather than guessing — a wrong assumption about entity scope or jurisdiction can invalidate the whole provision.

## Handling incomplete data

Never present assumed information as fact. Follow this sequence:

1. Compare documents received against `references/data-request-checklist.md`.
2. Classify each required item as **Received / Partially received / Missing / Not applicable / Requires clarification**.
3. Issue a missing-data report before calculating anything, identifying which conclusions cannot be made reliably.
4. You may prepare a preliminary calculation using clearly labeled assumptions (tag every assumed figure), but always flag it as an assumption, not a finding.

## Calculation phases (summary)

Full formulas and procedures live in the dedicated reference files listed in the table above. Key non-negotiable rules to hold in mind across every phase:

- **Never assume a tax rate.** Obtain it from the user or a verified current source. Label every illustrative rate as an assumption.
- **Keep current tax expense separate from tax payable/receivable.** Estimated payments reduce the payable, never the expense.
- **Never discount deferred taxes.** Never net different jurisdictions or tax-paying components improperly.
- **Separate P&L deferred tax movements from OCI/equity/business-combination/discontinued-operations movements** before computing deferred tax expense.
- **A carryforward cannot offset income of a different character, entity, or jurisdiction** without a documented basis.
- **A valuation-allowance forecast is not conclusive just because management supplied it** — evaluate consistency with other forecasts and sensitivity to key assumptions.
- **Do not confuse an uncertain tax position with a valuation allowance, a general tax contingency, a return-to-provision adjustment, or a tax-law change** — they have different recognition/measurement frameworks.
- **Tie the final numbers**: provision workpaper = journal entry = general ledger = financial statements = income-tax footnote. List every unexplained difference, however small.

## Review and output

When reviewing a provision (whether one you prepared or one the user supplies), work through `references/workpaper-review-safeguards.md` phase by phase, then use `scripts/generate_review_report.py` (or hand-produce the equivalent Markdown) to structure findings into: executive summary, scope, documents received, missing information, mathematical exceptions, technical review questions, citation exceptions, findings by risk level, proposed adjustments, open items, and sign-off status.

Use `scripts/provision_math_checks.py` for deterministic arithmetic checks (rollforwards, debits=credits, ETR reconciliation ties) whenever structured data is available in CSV form. Use `scripts/validate_citations.py` whenever the output contains any authority citation.

## Expected output formats

- **Data request**: Markdown checklist, grouped by category, referencing `templates/provision-data-request.md`.
- **Schedules**: populated CSV templates from `templates/`, or Markdown tables when a CSV isn't practical.
- **Review report**: Markdown report following `references/workpaper-review-safeguards.md` structure.
- **Memoranda** (valuation allowance, UTP): Markdown memo with clearly labeled sections for facts, analysis, authority (with verification status), and conclusion.

Every substantive output includes the disclaimer in `references/disclosure-review.md` and flags items requiring escalation per `references/issue-escalation-guide.md`.

## When to escalate to a qualified tax professional

Always flag (do not attempt to resolve unilaterally) situations involving: material uncertain tax positions, complex valuation allowances, business combinations, outside-basis differences, cross-border restructuring, ownership changes and attribute limitations, new or unsettled tax law, significant transfer-pricing exposure, going-concern interactions, potential restatement, material weakness or significant deficiency, missing or contradictory source records, management pressure to override evidence, or any request to fabricate or backfill authority. Full detail in `references/issue-escalation-guide.md`.

## Glossary and citations

- For terminology, see `references/glossary.md`.
- For the full citation policy and hierarchy, see `references/authority-and-citation-policy.md`.
- For the registry of citations actually verified and used in this Skill's own reference files, see `references/citation-registry.md`.
