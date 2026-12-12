# Private ChatGPT dispatch · 12 December 2026

**Historical dispatch.** Use local subagents by default. Only use the external packet instructions below on explicit request. The current preparation standard is `notes/editorial/checklist.md`.

Keep each ZIP private. Use one ZIP and one task per fresh conversation. Never upload to a public repository. For every new packet, put the complete common instruction, the one applicable prompt, the reading order, scope, privacy and return instructions together in `00-START-HERE.md` at the ZIP root. Include all necessary inputs and a source manifest. Check the extracted instructions against the actual filenames. No separate prompt should be needed. For a literature task include the search-record requirements below. Keep directed questions and prior feedback out of cold reads.

## Common instruction

> Read this file and all the relevant mathematical files in the attached private ZIP. Report which files and ranges you actually read. Keep the snapshot private. Use public bibliographic search terms only. Do not send unpublished text or files to external services. Identify your report by the packet letter and source commit. Use precise page, equation or section locators. Put the decision, most serious issue and smallest actionable repair on the first page. Distinguish proved statements, proposals, numerical evidence and claims not checked. Return one Markdown report, with exact scripts and small reproducible evidence separately if needed. Never mark an unexecuted test as passed.

## First pass · fresh mathematical reader

For each of A–D use the following in a new chat with no earlier discussion or reviewer feedback.

> Write a journal-style referee report on the target argument in this snapshot. Include summary and contribution, significance and scope, correctness, exposition and organization, major and minor comments and a reasoned editorial recommendation. Independently work through the hypotheses, normalizations and proof dependencies. Try to break the strongest statement. Distinguish an omitted justification from a false implication. Identify the strongest claim you would stand behind today and what to omit if one dependency fails. List any imported results you assumed. Do not rewrite the paper.

## Second pass · research or comparison

Use a different chat for each task below. These questions deliberately direct attention to particular issues. Do not include them in the first pass.

**A · Fixed-mass sunset arithmetic.** Compare with Candelas–de la Ossa–Kuusela–McGovern arXiv:2111.02440, Goto arXiv:1403.1654, Goto–Koike arXiv:1807.10890 and relevant successors. Separate full parameter space from one momentum variable, rational closure from integral index, and the five-edge equal-mass quotient from generic rank twelve. What exact conclusions follow from existing matrices alone? Give explicit comparison maps or identify the missing step.

**B · Finite geometry.** Test the all-field-size projective theorem and the embedded symplectic exception against earlier coordinatization and rigidity theorems for Klingenberg and Hjelmslev spaces. What extra hypotheses are required to deduce these particular exterior-check statements? Check what happens over the smallest fields. Distinguish isomorphism classification from a marked vector-space quotient. Give the strongest pre-existing result for each claim.

**C · High moments.** Independently derive or disprove the relative two-term asymptotic in the moving integer window. Compare with sharp results on high powers of divergent series, sparse random allocations and high moments of sums with stretched exponential tails. Start with Smith arXiv:2503.19581 and Brosset et al. arXiv:2007.08164. Can an existing independent-sum result for the cubic Hermite polynomial recover the prefactor and both tilted atoms for sample skewness? Identify all uniform estimates needed for this inference.

**D · Actual translations.** Assuming the closed group only where specified, reconstruct which loops fix the closed periods while shifting the positive-chain integral. Check the passage from congruences to actual elements, the two lattices in the five-edge index and whether the quartic describes the full claimed permutation action. Give a minimal proof or a precise failure. Defer seven edges.

**E · Five-sample research.** This is a research packet. Work from the latest explicit-fibrations note, especially §5. Find the elliptic fibration with the required torsion or a way to bypass it. Track the marked two-form through the maps, resolve the conjugate CM parameters, and isolate any unproved multiplicative constant. If blocked, return one testable rational map, obstruction or normalizing identity. Matching a decimal is insufficient.

For literature comparisons record exact searches, date, result counts when available, full citations and URLs, version, pages and read depth. Explicitly label inaccessible sources and metadata-only hits. Do not infer originality from an incomplete search.

## Return

Save each response as e.g. A-referee.md or A-comparison.md. Keep files for distinct responses separate. Give the local coordinator the path. If the proof changes, identify the revision you reviewed. No editorial votes are binding.
