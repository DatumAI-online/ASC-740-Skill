# Citation Registry

This registry tracks every authority citation actually used within this Skill's own reference files and templates. It exists so that:

1. `scripts/validate_citations.py` can check that every citation ID referenced in the Skill's content is registered here.
2. A human reviewer can see, at a glance, which citations have been verified against a primary source and which still require verification.

**No entry in this registry should be treated as a substitute for verifying the applicable Codification, ASU, SEC, PCAOB, or IRS text yourself for a specific engagement.** Topic-level references (e.g., "ASC 740") are common knowledge about which Codification topic governs income tax accounting, not a claim about specific paragraph content.

## Fields

| Field | Description |
|---|---|
| Citation ID | Unique key referenced from Skill content, e.g. `ASC-740-TOPIC` |
| Authority level | 1 (FASB ASC) – 7 (secondary/nonauthoritative), per `authority-and-citation-policy.md` |
| Issuing organization | FASB, SEC, PCAOB, IRS/Treasury, court, or secondary publisher |
| Document title | Full title of the source document |
| Topic | Short description of the subject matter |
| Exact section or paragraph, if verified | Leave blank if not verified against the primary text |
| Source location | Where the source can be located (e.g., FASB Codification, IRS.gov) |
| Date issued | Original issuance/effective date of the source, if known |
| Date accessed | Date this Skill's authors last confirmed the reference existed and was current |
| Superseded status | Current / Superseded / Unknown — requires verification |
| Short supported proposition | The general proposition this citation supports (paraphrased, not quoted) |
| Verification status | Verified / Requires verification |
| Reviewer | Who last reviewed this entry |
| Notes | Any caveats |

## Registry

| Citation ID | Authority level | Issuing organization | Document title | Topic | Exact section/paragraph | Source location | Date issued | Date accessed | Superseded status | Short supported proposition | Verification status | Reviewer | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASC-740-TOPIC | 1 | FASB | Accounting Standards Codification, Topic 740, Income Taxes | Overall framework for income tax accounting | Not specified — topic-level reference only | FASB Codification (subscription required) | N/A | Not independently re-verified by this Skill | Unknown — requires verification | ASC 740 is the Codification topic governing accounting for income taxes under U.S. GAAP | Requires verification | — | This Skill does not have licensed access to quote specific paragraph text; any paragraph-level citation must be supplied or verified by the user |
| SFAS-109-HISTORY | 7 | Secondary / historical reference | Pre-Codification standard historically known as SFAS 109 | Historical predecessor standard to ASC 740 | N/A | N/A | 1992 (original issuance, per general knowledge) | Not independently re-verified by this Skill | Superseded (codified into ASC 740) | SFAS 109 was the original pronouncement later codified as ASC 740 | Requires verification | — | Provided only as historical context; do not cite as current authority |
| IRC-GENERAL | 5 | IRS / Treasury | Internal Revenue Code and Treasury Regulations | U.S. federal income tax law generally | Not specified — depends on the specific provision at issue | IRS.gov, Treasury.gov, or Cornell LII | Varies by section | Not independently re-verified by this Skill | Varies by section | Federal tax liability is computed under the Internal Revenue Code and related Treasury regulations | Requires verification | — | Cite the specific IRC section/regulation actually relevant to the engagement; do not cite "the Code" generically as support for a specific numeric conclusion |

## Adding a new entry

Before adding a citation used anywhere in this Skill's content:

1. Confirm whether the exact paragraph or section has actually been reviewed (by a human, from a primary or licensed source) — if not, leave "Exact section or paragraph" blank and set Verification status to "Requires verification."
2. Never mark Verification status "Verified" without a named reviewer and a specific source location that was actually reviewed.
3. Run `scripts/validate_citations.py` after any edit to confirm the registry and content stay in sync.
