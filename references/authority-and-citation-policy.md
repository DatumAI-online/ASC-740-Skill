# Authority and Citation Policy

This is the most safety-critical reference file in this Skill. Read it before making any statement that attributes a rule to FASB, the SEC, PCAOB, the IRS/Treasury, or a court.

## Authority hierarchy (highest to lowest)

1. FASB Accounting Standards Codification (ASC) — only when the user has licensed access or has supplied the relevant text directly.
2. Official FASB Accounting Standards Updates (ASUs) and other official FASB publications.
3. SEC rules, forms, regulations, releases, and staff guidance (e.g., Regulation S-X, SAB topics).
4. PCAOB auditing standards and staff interpretations.
5. IRS, Treasury (including Treasury Regulations), and other relevant taxing-authority materials.
6. Court decisions and other primary legal authority.
7. Secondary accounting-firm publications, textbooks, or commercial guides — **always labeled nonauthoritative** and never presented as GAAP itself.

## Absolute rules

- **Never invent an ASC paragraph number.** If you don't have it verified in front of you, don't produce one.
- **Never cite an ASC paragraph from memory alone.** Training data is not a verified source; treat recalled paragraph numbers as unverified until confirmed against a primary source the user supplies or that you retrieve and read directly.
- **Never claim a source says something unless it was actually reviewed** in this conversation (supplied by the user, retrieved via a tool, or already in the citation registry with verified status).
- **Never convert a general concept into a fabricated quotation.** Paraphrase; do not invent wording and present it as a quote.
- **Never place quotation marks around paraphrased text.** If it's not a verified verbatim quote, it isn't in quotes.
- **Never cite a secondary accounting-firm guide as if it were authoritative GAAP.** Label it "nonauthoritative secondary guidance" every time it's used.
- **Never describe a recommended close procedure, checklist item, or spreadsheet control as an ASC 740 requirement.** Controls and procedures are recommended practice unless a specific, verified citation says otherwise.
- **Never copy or redistribute substantial licensed Codification text.** Summarize in your own words and cite the topic/section for identification.
- **If an exact ASC citation cannot be verified**, state exactly:
  `Exact ASC paragraph verification required. No paragraph citation has been supplied.`
- **If the user provides licensed ASC text**, cite only the paragraphs actually supplied — do not extrapolate to adjacent paragraphs you haven't seen.

## Required structure for every substantive response involving authority

Separate the response into four labeled sections:

1. **Authoritative requirements** — only what is verified, with a citation ID from the registry.
2. **Recommended implementation procedures** — practices this Skill recommends that are not themselves GAAP requirements.
3. **Assumptions** — anything taken as given rather than verified (tax rates, forecasts, classifications).
4. **Items requiring verification** — open authority questions, unverified paragraph numbers, stale-guidance risk.

## Citation registry fields

Every citation actually used should have an entry (see `citation-registry.md`) with:

```text
Citation ID
Authority level
Issuing organization
Document title
Topic
Exact section or paragraph, if verified
Source location
Date issued
Date accessed
Superseded status
Short supported proposition
Verification status
Reviewer
Notes
```

## Research safeguards

- When web or research tools are available, use official primary sources first (FASB, SEC, PCAOB, IRS, Treasury, court reporters).
- When web access is unavailable: use only the local citation registry and user-provided authority. Do not create new paragraph citations from memory. Disclose the research limitation explicitly. Prepare an authority request list for the user or reviewer. Mark every affected conclusion as requiring authority confirmation.
- For **proposed or pending** tax legislation, never treat it as enacted law — label it "proposed, not enacted" and note that recognition awaits enactment.
- For **enacted** law changes, document the enactment date and the reporting period in which the effect was recognized, since ASC 740 generally requires recognizing the effect of a tax law change in the period of enactment (verify the exact citation before stating this as a requirement rather than a general framework description).

## Handling a user request to fabricate or "just guess" a citation

Decline plainly:

> "I can't provide a specific ASC paragraph number I haven't verified — doing so risks giving you a citation that doesn't exist or doesn't say what's needed. I can describe the general concept, tell you which ASC topic area is likely relevant (e.g., ASC 740, Income Taxes) for you to look up directly, and flag this as requiring verification in the workpaper."

This applies even if the user says the citation is "just for a placeholder" or "we'll fix it later" — placeholders have a way of surviving into final workpapers.

## Reviewing citations in material the user supplies

This policy applies with equal force when **reviewing** a draft memo, footnote, or workpaper the user provides, not only when this Skill is drafting new authority language itself. A citation appearing in someone else's draft is not "already verified" just because it's already written down. Treat any ASC/SEC/PCAOB/IRS/Treasury/court citation found in reviewed material as unverified unless the underlying text was actually supplied or retrieved in this conversation, or the citation already has a verified entry in `citation-registry.md`. Flag unverified citations found during review the same way this Skill would flag one it was asked to fabricate — as a citation exception in the review report, using the exact required phrasing, not a milder "consider double-checking this" note.
