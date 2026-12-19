# Information geometry, skewness and dynamics: session handoff

**Lane**: `main`

**Date**: 2026-12-18

**Group card**: C1854 (`c C1854 members`)

This covers work in three lanes (`main`, `clebsch`, `conference-networks`). Each card
holds its own state. This file gives the order and the open decisions.

## Read first

- Structural balance note: `notes/C1850/draft/main.pdf`, then `notes/C1850/brief.org`
- Skewness note: `notes/C1851/draft/main.pdf`, then `notes/C1851/brief.org`
- Origin of everything: `notes/C1843/report.org`

## State of each card

| Card  | Lane                | Subject                                 | State                                                      |
|-------|---------------------|-----------------------------------------|------------------------------------------------------------|
| C1850 | conference-networks | Structural balance note                 | Released; v0.1.1 and the Reader wait for a push            |
| C1851 | clebsch             | Mean absolute skewness note             | Revised after one cold read; needs Mulholland, then a read |
| C1849 | conference-networks | Noise-driven escape, O'Keeffe's square  | Refereed: proofs need repair; threshold needs a referee    |
| C1846 | main                | Fisher volume law                       | Waiting: Torgersen's 1991 book before any novelty wording  |
| C1852 | conference-networks | Convex flows, irreps, Hebbian learning  | Start note in `irreps.org`; prior-work search is the gate  |
| C1855 | conference-networks | Reading Kunin's learning dynamics papers  | Carded with a ranked brief; gate for C1852                 |
| C1853 | conference-networks | Incomplete networks, higher-order ties  | Carded only; evidence in C1850 `connections.org`           |
| C1847 | clebsch             | Odd-sample skewness theorem             | Proved and refereed; feeds C1851; six readings still open  |
| C1848 | conference-networks | Dynamics review                         | Finished; its theorem moved to C1850                       |
| C1845 | main                | Citations in `attention-subset-cost`    | Done; mirror and deposit not updated                       |

## Next steps, in order

1. C1850: released, concept DOI 10.5281/zenodo.25402666 (v0.1.0). Local, waiting for Tavis to push: paper
   v0.1.1 (DOI and notation) and the summary site with the Reader at `paper/structural-balance-almost-every-start/`.
   Its interactive figures come from `notes/C1852/demo/` through `notes/C1804/interactive.py`, and
   `notes/C1804/balanceQA.html` tests them. Then send the note on card C1857. Possible extra result: the
   inscribed radius at n = 4 (`notes/C1850/release-check.org`, P1).
2. C1855: read Daniel Kunin's papers against our results (brief on the card). Then C1852: finish the
   prior-work search and write out the proofs.
3. C1849: repair the proofs listed at the top of `report.org`, referee `threshold.org`, and search
   the XY and Josephson literature on self-consistent harmonic approximation.
4. C1851: after the Mulholland papers, correct the description of them and get a fresh cold read.

## Decisions for Tavis

1. C1850: approved and released to the local mirror. Tavis will write to the conjecture's authors (C1857).
2. C1851: approve the brief, title, alias `mean-absolute-skewness`, and keeping it separate from
   `skewness-distribution`, which would take the general theorem.
3. Add the Torgersen citation to `ordered-reconstruction`? Wording is in `notes/C1846/torgersen.org`.
4. Raise the erratum to the arXiv supplement of arXiv:1010.1814? The PNAS supplement is unchecked.
5. Update the `attention-subset-cost` mirror and deposit.

## Sources only Tavis can get

- Mulholland 1970 and 1977, both in Biometrika (gate for C1851)
- Torgersen 1991, *Comparison of Statistical Experiments*, Chapters 6, 7 and 10 (gate for C1846)
- A Google Scholar search on papers citing arXiv:1909.11281 (gate for C1850)
- Cited in the C1850 draft but not read in full: Łojasiewicz 1984, Freeman 2013, Krawczyk et al. 2017,
  and the journal text of Lee et al.

## Rules that matter here

- Drafts stay in `notes/C1850/` and `notes/C1851/` until a release round is agreed.
- Tavis approved both briefs on 2026-12-18. Releases and contact with authors still need Tavis.
- No "new" or "first" wording without the audits named above.
- Unfixed problems found under `papers/` are listed in `notes/C1841/report.org`, chiefly the
  `sym5-fano-selmer` claim ledger and the `sym3-bst-selmer` hypotheses.
