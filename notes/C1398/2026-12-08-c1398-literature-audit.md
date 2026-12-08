# C1398 Literature Audit — `optimal-selmer-fields`

**Date:** 2026-12-08
**Lane:** `cubic-threefolds`
**Card:** `notes/C1398/index.org`
**Paper:** `papers/optimal-selmer-fields/`

## 1. Opening Summary

- **Sources cited or discussed:** 4 total (2 read at `full text` from local workspace/cached PDF; 1 read at `partial` from the C1397 audit ledger; 1 read at `abstract/metadata only` from arXiv API).
- **Verdict:** No prior paper stating the exact closed formula $m_n(r) = 2^{r+1} 3^{n+s-1+\max(0,2s-n-1-\epsilon)}$ for the congruence-Borel $3$-adic path group $H_n$ or the signed-permutation coordinate-field optimality theorem in the Selmer/isogeny-tower setting was located in the searched arXiv and OpenAlex subsets. Because MathSciNet and zbMATH were not covered (see §4) and Theorem 1.1 (`thm:general`) uses elementary orbit-stabilizer arguments on $C_2 \wr_\Omega H$, **the manuscript makes no priority claim for the general permutation-group optimization** and states its contribution strictly as the exact theorem, the closed $3$-adic capacity formula, and its conditional arithmetic consequences.

## 2. Screened Query Log

| ID | Service | Query (verbatim) | Total hits | Screened | Promoted |
|---|---|---|---|---|---|
| AX1 | arXiv API | `all:"signed permutation" AND all:"pointwise stabilizer"` | 0 | 0 | 0 |
| AX2 | arXiv API | `all:"wreath product" AND all:"pointwise stabilizer" AND all:index` | 1 | 1 (title/metadata) | `2611.07497v2` (dismissed: Cayley graph distinguishing invariants) |
| AX3 | arXiv API | `all:"Selmer" AND all:"isogeny tower" AND all:degree` | 0 | 0 | 0 |
| AX4 | arXiv API | `all:"hyperoctahedral" AND all:"minimum index"` | 0 | 0 | 0 |
| AX5 | arXiv API | `all:"signed permutation" AND all:"invariant" AND all:"subgroup" AND all:index` | 0 | 0 | 0 |
| AX6 | arXiv API | `all:"base size" AND all:"PGL" AND all:"Z/p"` | 0 | 0 | 0 |
| AX7 | arXiv API | `all:"Selmer" AND all:"non-Galois" AND all:"rank" AND all:degree` | 0 | 0 | 0 |
| OA1 | OpenAlex API | `"signed permutation" "invariant" "minimum index" OR "minimal index"` | 3379 | top 3 (title/metadata; off-domain control/matrix hits) | 0 |
| OA2 | OpenAlex API | `"wreath product" "pointwise stabilizer" "minimal index" OR "minimum index"` | 5611 | top 3 (title/metadata; subfactors/cyclic quartic fields) | 0 |
| OA3 | OpenAlex API | `"Selmer" "wreath product" "minimum degree" OR "minimal degree"` | 26307 | top 3 (title/metadata; splines/classical permutation degree) | 0 |

Empty arXiv responses were verified by parsing `opensearch:totalResults = 0` from HTTP 200 XML responses (distinct from transport errors).

## 3. Source Ledger (with Read Depths)

| Source | Identifier | Read depth | Access & version | Role / disposition |
|---|---|---|---|---|
| T. Rudd, *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve* | DOI `10.5281/zenodo.24802771` | `full text` | Local workspace `papers/sym5-fano-selmer/` (Dec 2026) | Supplies the two rational Fano seed classes at $\ell=7$ on $176\mathrm{c}2$ used in the conditional Selmer corollary. |
| T. Rudd, *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over $\mathbf Q$* (and tower companion `sym5-griffiths-tower`) | Local workspace / GitHub `tavisrudd/sym5-griffiths-tower` | `full text` (companion `sym5-griffiths-exceptional` & `sym5-fano-selmer` in workspace; `sym5-griffiths-tower` inspected via C1397 audit ledger) | Local workspace `papers/` and `notes/C1397/intake/research_redteam_audit/SOURCE_LOG.tsv` | Supplies the $3$-isogeny tower, path group $H_n$, and conditional geometric realization hypotheses. |
| A. Shnidman and N. Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction* (preprint, Nov 2026) | `arXiv:2612.00336v1` | `partial` (via C1397 audit `REDTEAM.md` §Literature comparison, inspecting §13 / Theorem 13.2, pp. 45–46) | Secondary record in `notes/C1397/intake/research_redteam_audit/REDTEAM.md` | Closest arithmetic precedent for using isogeny towers and quadratic-twist squareclasses to build independent Griffiths classes; does not study the signed-permutation minimal-degree optimization problem. |
| *Distinguishing invariants of Cayley Graphs and group actions* | `arXiv:2611.07497v2` | `abstract/metadata only` | arXiv API XML metadata (2026-12-08) | Dismissed: concerns distinguishing numbers of Cayley graphs, not invariant subspace dimensions of signed-permutation representations. |

## 4. Coverage Statement

- **Searched and found nothing:** arXiv exact-phrase conjunctions AX1, AX3–AX7 (0 hits); AX2 (1 unrelated hit).
- **Could not access / NOT COVERED:**
  - **MathSciNet:** NOT COVERED (requires institutional authentication).
  - **zbMATH Open API:** NOT COVERED (`https://api.zbmath.org/v1/document/_search` returned HTTP 404).
  - **Crossref CR2:** Rate-limited (HTTP 429).
  - **Google Scholar:** NOT COVERED (blocks automated access).
- **Consequence for manuscript wording:** No unqualified novelty or priority claim is made in `papers/optimal-selmer-fields/manuscript.tex` or `papers/optimal-selmer-fields/README.md`.
