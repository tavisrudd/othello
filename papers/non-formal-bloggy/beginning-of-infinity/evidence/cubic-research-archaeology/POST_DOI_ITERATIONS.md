# Paper revisions after a first release

A DOI or initial GitHub export did not mean the research had stopped. The two focal papers have different available evidence, so the counts below deliberately use different, explicit baselines. A Git commit can contain several changes, and many commits can be one research iteration. A Git tag is a local version label, not proof of a Zenodo deposit or a GitHub push. Neither measure counts uncommitted conversations, reviews or drafts.

## `cubic-stabilization-m1`

The monorepo README records an original publication on **12 August 2026**, version DOI `10.5281/zenodo.21909944` (concept DOI `10.5281/zenodo.21909943`), and an archived version on 25 August [A41]. The earliest local mirror tag `v0.1.0` is dated 12 August. Its exact relationship to the first DOI deposit's bytes and timestamp has not been verified. It is a reproducible **local release-era proxy**, not an independently confirmed DOI-deposit boundary.

From that first tag, excluding the tagged commit, through the pinned local mirror commit of 8 December, the local Git ancestry contains **280 commits**. Of these, **94 touch at least one `.tex` or `.bib` file outside `companions/`**. This is a path-based count of source touches, including possible prose, proof, formatting or bibliography edits; it is not 94 verified substantive research rounds. There are **20 merged local tags**, `v0.1.0` through `v0.20.0`, including **19 later tag labels**. Local tags alone do not establish 20 public GitHub releases or 20 Zenodo versions [A38,A41].

The changes include substantive work, not only administration: local mirror commit subjects report closing cold-referee proof gaps on 14 August, exposing lattice comparisons and extending an index-two Fano application on 8 September, and integrating the Fano classification and rational Hodge conservation on 10 September. These are examples identified by Git subjects and corresponding project accounts, not a line-by-line classification of every edit [A05,A06,A16,A38]. `POST_DOI_CASE_A.md` states the exact commits, scope and caveats; `data/post_doi_case_a.tsv` lists the underlying history.

## `sym5-fano-selmer`

The monorepo README records first publication on **4 December 2026**, version DOI `10.5281/zenodo.24802772` (concept DOI `10.5281/zenodo.24802771`) [A39]. The exact deposit time is not recorded in the evidence inspected. A local commit adding the concept-DOI badge is dated 3 December, while the later README says 4 December; the discrepancy has not been independently reconciled.

The local mirror has **six tagged states**, `v0.1.0` through `v0.6.0`, dated 3–4 December: five labels after the initial local tag. Their histories record proof, verification and exposition changes, including fixed-prime comparisons and a conditional leading-term discussion [A40]. They demonstrate rapid local revision **around release**. Because the deposit time is unknown, the evidence does not establish which 4 December tags or substantive edits were after the DOI deposit. The later 5–8 December monorepo edits in the sampled path are README or release-metadata changes; treating them as mathematical revisions would overstate the result. The exact eight path-touching commits in that calendar window and their classifications are in `data/post_doi_case_b.tsv`; `POST_DOI_CASE_B.md` describes the local tag diffs.

## What the numbers do and do not show

The `cubic-stabilization-m1` record shows a long sequence of retained local revisions after an early release-era tag, together with at least one later archived DOI version. The `sym5-fano-selmer` record shows several closely spaced tagged iterations around its first recorded publication date, but cannot establish a post-deposit count of substantive revisions without the deposit timestamp or a verified correspondence between public DOI versions and commits.

These counts do not prove how many times a public GitHub repository was pushed, how many referee exchanges occurred, or how often Tavis was involved. They do not independently validate the mathematics. They are evidence that a DOI stamp and local export were embedded in a continuing process, with the boundaries stated above. The two reports pin both the monorepo and local mirrors; the second monorepo release-history check uses revision `6e0b5efd92d500398befab158b1ac5823cb60a0e`, later than the case-study snapshot. The underlying Git histories are not included in this public packet.
