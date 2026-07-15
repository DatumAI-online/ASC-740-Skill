# Uncertain Tax Positions

Covers Phase 8 of the core workflow.

## Documentation required for every material position

- Relevant facts
- Tax year
- Jurisdiction
- Tax-return position taken (or expected to be taken)
- Applicable authority supplied or verified (never fabricated — see `authority-and-citation-policy.md`)
- Recognition analysis
- Measurement analysis
- Interest
- Penalties
- Statute status
- Expected settlement path
- Change from the prior period
- Financial-statement impact
- Required disclosure considerations

## Two-step framework (general description — verify exact citation before presenting as an ASC requirement)

1. **Recognition**: assess whether the position is more likely than not to be sustained on its technical merits, assuming examination by the relevant taxing authority with full knowledge of the relevant facts.
2. **Measurement**: for positions meeting the recognition threshold, measure the largest amount of benefit that is more than 50% likely to be realized upon ultimate settlement.

Apply this framework **only after verifying the applicable authority** actually supplied or retrieved — do not apply the framework's conclusion language ("more likely than not," specific percentage thresholds) as though it were independently confirmed without a citation, and flag the underlying ASC 740 citation as requiring verification if it has not been confirmed in this conversation.

## Do not confuse these concepts

- **An uncertain tax position** (recognition/measurement framework above) vs.
- **A valuation allowance** (realizability of a recognized deferred tax asset — see `valuation-allowance-analysis.md`)
- **A general tax contingency** (may not meet the specific recognition/measurement framework criteria — do not apply UTP mechanics to a contingency without confirming it is in fact a tax position subject to that framework)
- **A return-to-provision adjustment** (a true-up between an estimate and the actual filed return — see `return-to-provision-analysis.md`)
- **A tax-law change** (a change in the law itself, recognized in the period of enactment, not a judgment call about an existing position)

Mixing these up is a common and consequential review finding — flag it explicitly if you see UTP mechanics applied to what is actually a return-to-provision true-up, or vice versa.

## Rollforward

Every uncertain tax position needs an aggregate rollforward:

```text
Beginning unrecognized tax benefit
+ additions for current-period positions
+ additions for prior-period positions
- reductions for prior-period positions
- reductions for settlements
- reductions for statute expirations
= ending unrecognized tax benefit
```

## Review checkpoints

- Are open years and jurisdictions complete relative to the entity's actual filing history and statute status?
- Does every material position have a written technical analysis, not just a conclusion?
- Are recognition and measurement documented as separate, sequential steps (not blended into one judgment call)?
- Are interest and penalties calculated on a consistent basis period over period?
- Do settlements and statute expirations in the rollforward tie to actual correspondence or statute calculations?
- Does the rollforward reconcile beginning to ending with no unexplained differences?
- Are the effective-tax-rate and disclosure effects of period-over-period changes identified and explained?

## Escalation

Material uncertain tax positions are a standing escalation trigger — see `issue-escalation-guide.md`. This Skill should surface the analysis and open questions, not deliver a final unilateral conclusion on a material or contested position.
