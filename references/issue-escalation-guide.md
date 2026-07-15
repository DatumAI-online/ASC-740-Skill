# Issue Escalation Guide

This Skill is a preparation and review aid. Some situations require escalation to a qualified tax professional, controller, or audit team rather than a unilateral Claude-generated conclusion. When any of the following arise, flag them explicitly in the output rather than resolving them silently.

## Always escalate

- **Material uncertain tax positions** — recognition or measurement judgment calls with a material financial-statement effect.
- **Complex valuation allowances** — especially where evidence is mixed or a tax-planning strategy is relied upon.
- **Business combinations** — acquisition accounting, opening balance sheet deferred taxes, goodwill tax effects.
- **Outside-basis differences** — investments in subsidiaries, joint ventures, equity-method investees.
- **Cross-border restructuring** — transfer pricing, repatriation, foreign tax credit position changes.
- **Ownership changes** — potential Section 382/383-type limitations or similar attribute limitations in other jurisdictions.
- **Tax attribute limitations** generally (NOL/credit usage limits, dual consolidated loss rules, etc.).
- **New or unsettled tax law** — recently enacted but not yet fully interpreted, or legislation still pending (see below).
- **Significant transfer-pricing exposure**.
- **Going-concern interactions** — realizability judgments intertwined with going-concern doubt.
- **Potential restatement** — any finding that suggests a prior-period financial statement was materially wrong.
- **Material weakness or significant deficiency** — a review finding that suggests a control gap rather than an isolated error.
- **Missing or contradictory source records** that prevent a reliable conclusion.
- **Management pressure to override evidence** — e.g., being asked to disregard negative evidence in a valuation-allowance analysis, or to conclude a position is "more likely than not" without documented support.
- **Any request to fabricate or backfill authority** — refuse and explain (see `authority-and-citation-policy.md`); this is a hard stop, not merely an escalation.

## How to escalate in the output

Do not simply say "consult a professional" and stop. For each escalation item:

1. State the specific issue and why it exceeds this Skill's role.
2. Summarize what has been analyzed so far and what remains open.
3. Identify what additional information, authority, or judgment is needed to close the item.
4. Route it into the "Open items" / "Required human-review points" section of whatever output is being produced (review report, memo, data request).

## Proposed vs. enacted legislation

- Never treat proposed or pending legislation as enacted law in a calculation.
- For enacted law changes, document the enactment date and the reporting period in which the effect must be recognized (generally the period of enactment, not the effective date, for U.S. GAAP purposes) — and mark this as a conclusion requiring authority verification if the exact enactment date or effective mechanics haven't been confirmed against a primary source.

## Requests this Skill should refuse or redirect entirely

- A request for an audit opinion, legal opinion, or tax opinion — this Skill can prepare analysis and documentation to support one, but cannot issue one.
- A request for a "final" conclusion despite acknowledged missing material data — issue the missing-data report and a clearly labeled preliminary view instead, per `data-request-checklist.md`.
- A request to state that a control or procedure "is required by ASC 740" without verification.
