# C1314 literature audit — Paper A (integral Hodge classes on products of elliptic curves)

**Date**: 2026-12-02 (rStation list snapshot stamped 2026-12-03T02:26Z by the service)
**Lane**: `cubic-threefolds`
**Governing conventions**: `notes/literature-audit-conventions.md`
**Scope**: novelty and priority sentences for the v1 draft of "The integral Hodge conjecture in
codimension two and three on products of elliptic curves". Claims audited are those of
`notes/C1311/` (free-row, quartet, matching, octet-depth, Fourier-priority and Fable-research
reports). This audit does not referee those proofs.

## Opening summary

- **Read depth.** Two sources were read at `full text`: the later Liu Zenodo record and
  rStation 136 version 2. Every other source is `partial`, `secondary only`, or
  `abstract/metadata only`, as marked in § Source records. The verdicts below therefore rest on two
  full texts (the two closest sources), targeted partial reads of the refereed neighbours, and
  title or abstract screens of citing sets and search results.
- **Pre-emption.** None found within the audited scope for any of the six claims.
- **Partial anticipation.** Claims 1 and 2 are anticipated in special cases and as an explicitly
  posed question (rStation 136, Question 5.3). Claim 3 is anticipated at two data points (rStation
  136, Theorem 3.1 and Proposition 5.1). Claim 5 has a rational-coefficient predecessor (Milne,
  Corollary 5.5) and an "algebraic classes" analogue (Beckmann–de Gaay Fortman, Theorem 1.1(vii)).
- **Gates still open.** MathSciNet and Google Scholar were NOT COVERED. The Grabowski thesis is not
  indexed by any citation graph reached, so its forward closure is a proxy. Every permissible
  sentence below keeps "to our knowledge" and names its scope.
- **Priority exposure.** The two closest sources are unrefereed and date from August–November 2026,
  and rStation 136 poses the general question in print. The venue published several Hodge-problem
  papers per day at the time of the snapshot. This is an observation about timing, not a finding.

## Verdicts per claim

Vocabulary: *pre-empted* / *partially anticipated* / *not found within audited scope*.

### Claim 1 — codimension two and three (and dimension two and three) on arbitrary elliptic products

**Verdict**: partially anticipated; the general statement was not found within audited scope.

Closest sources:

- rStation 136 v2, §1: "For $n\ge4$ and codimension $2\le c\le n-2$ we could not find a statement in
  the literature"; Theorem 3.1 (all degrees when each CM isogeny class shares one endomorphism ring
  and each non-CM isogeny class consists of isomorphic curves); Propositions 5.1–5.2 (one product of
  four 3-isogenous non-CM curves: the index-three class in the $(1,1,1,1)$ block is algebraic);
  Question 5.3 ("Does IHC hold on every product of elliptic curves?"). `full text`.
- Liu, Theorem 1.1 (all codimensions on self-powers $E^n$; divisor products generate). `full text`.
- Beckmann–de Gaay Fortman, Theorem 1.2 (one-cycles on products of Jacobians) and the §1 display
  $Z^{2i}(A)\cong Z^{2g-2i}(\widehat A)$ under algebraicity of the Poincaré class. `partial`. This is
  the source of the "dimension two and three" half once codimension two and three are known; that
  half is a formal consequence, not an independent novelty.
- Grabowski, thesis §3.1 (abelian threefolds; numbered Corollary 3.1.9 by Totaro). `partial`.

Auditor's inference: Paper A's codimension-two theorem answers the first sentence of Question 5.3
in codimension two and three; it does not address the "more precisely" clause as posed (generation
by pushforwards of divisor products from isogenous abelian varieties) unless the manuscript's
connected-image cycles are shown to be of that form.

### Claim 2 — every degree on products of at most seven elliptic curves

**Verdict**: partially anticipated; not found within audited scope beyond the cases below.

- At most three factors: known. Lefschetz (1,1) and Beckmann–de Gaay Fortman Theorem 1.2 suffice
  (so stated in rStation 136 §1); Grabowski covers all abelian threefolds.
- Four or more factors: only the Liu and rStation 136 hypotheses above, plus the single
  four-curve example of rStation 136 Proposition 5.2.

### Claim 3 — three-leaf criterion

**Verdict**: not found within audited scope; two data points anticipated.

- rStation 136 Theorem 3.1(4) is the one-vertex case (isomorphic non-CM curves: divisor products
  generate). Proposition 5.1 is one four-leaf configuration at the prime three (the four lattices
  indexed by $\mathbf P^1(\mathbf F_3)$), where divisor products have index three.
- No source located formulates a criterion, uses the Bruhat–Tits tree, or treats general
  configurations. One web query combining these terms returned no relevant hit (§ Search log, W4).

### Claim 4 — fixed-prime depth-gap theorem

**Verdict**: not found within audited scope.

- Nearest: rStation 136 Propositions 5.1–5.2 (one algebraic class of order three modulo divisor
  products, codimension two, one product). Paper A's quotient is by products of *all* lower-degree
  Hodge classes, in every middle degree, with unbounded order at one prime; no located source
  states anything of that shape.
- Engel–de Gaay Fortman–Schreieder Theorem 1.1 concerns *non-algebraic* integral Hodge classes on
  very general principally polarized abelian varieties; a different phenomenon. `partial`.

### Claim 5 — correspondence-closure lemma for the integral divisor ring

**Verdict**: not found as stated within audited scope; partially anticipated with other
coefficients or for a larger ring. No priority sentence is recommended (see ledger row A5).

- Milne, *Lefschetz classes on abelian varieties* (author's posted version), Corollary 5.5:
  "For any regular map $\varphi\colon A\to B$ of abelian varieties, $\varphi_*$ maps Lefschetz classes on
  $A$ to Lefschetz classes on $B$"; the Fourier correspondence is Lefschetz (remark following
  Theorem 5.9). Rational coefficients. `partial`.
- Beckmann–de Gaay Fortman Theorem 1.1(vii): on a principally polarized abelian variety with
  algebraic minimal class (in particular a product of Jacobians), $\alpha^i/i!$ is algebraic for every
  algebraic class $\alpha$ of positive degree. This is closure of the ring of *algebraic* classes, not
  of the divisor-generated ring. `partial`.
- Moonen–Polishchuk Theorem 1.6 (divided powers for the Pontryagin product on Chow groups), as
  described in Beckmann–de Gaay Fortman §1. `secondary only`.

### Claim 6 — bridge corollary for the six-axis icosahedral cubic pencil

**Verdict**: not found within audited scope. The scope for this claim is the thinnest in the audit.

- Inputs to cite: Voisin (cubic-specific Theorems 1.6–1.7, verified in the C1311 audit, here
  `secondary only`); Engel–de Gaay Fortman–Schreieder Theorem 1.3 (very general cubic: curve
  classes on the intermediate Jacobian are even multiples of the minimal class) as the contrasting
  general-fibre statement.
- Screens: titles of the Engel–de Gaay Fortman–Schreieder citing set and one web query (W5). No
  title or snippet concerned integral Hodge classes on powers of an intermediate Jacobian or on
  powers of a cubic threefold. No full-text search of the cubic-threefold literature was made.

## Proposed claim–proof–novelty ledger rows

These rows are the only home of the novelty text (conventions § "Novelty text has one home").
They are proposals for the coordinator to merge into
`papers/elliptic-integral-hodge/claim-proof-novelty-ledger.md`; this audit did not edit that file.
The manuscript quotes the merged rows.

**Row A1 — codimension two and three**
- Claim: every integral Hodge class of codimension two or three, and of dimension two or three, on
  a product of complex elliptic curves is algebraic.
- Evidence: `notes/C1311/report--free-row-generation.org`,
  `notes/C1311/report--quartet-surface-transfer.org`; duality from Beckmann–de Gaay Fortman.
- Search depth: this audit; two full texts, partial reads of the refereed neighbours, three-graph
  forward closure on Beckmann–de Gaay Fortman, proxy closure on Grabowski, arXiv and zbMATH Open
  queries, rStation list screen. MathSciNet and Google Scholar NOT COVERED.
- Permissible sentence: "To our knowledge, and within a literature search recorded on 2 December
  2026 that did not cover MathSciNet, the integral Hodge conjecture in codimension two and three
  was previously known on products of elliptic curves only for at most three factors [Grabowski;
  Beckmann–de Gaay Fortman], and, in the unrefereed preprints [Liu] and [rStation 136], for
  self-powers and for products whose isogenous factors share an endomorphism ring (CM) or are
  isomorphic (non-CM). The general question is posed as Question 5.3 of [rStation 136]; the
  dimension-two and dimension-three statements follow from the codimension statements by the
  integral Fourier duality of [Beckmann–de Gaay Fortman]."

**Row A2 — at most seven factors**
- Claim: the integral Hodge conjecture holds in every degree on a product of at most seven complex
  elliptic curves.
- Evidence: `notes/C1311/report--free-row-generation.org`.
- Search depth: as row A1.
- Permissible sentence: "For at most three factors this is known [Grabowski; Beckmann–de Gaay
  Fortman]. For four to seven factors we are not aware, within the search recorded for row A1, of
  an earlier proof outside the special products treated in [Liu] and [rStation 136]."

**Row A3 — three-leaf criterion**
- Claim: in the locally split non-CM case, divisor products generate on all powers exactly when the
  subtree spanned by the slot lattices has at most three leaves.
- Evidence: `notes/C1311/report--integral-hodge-matchings.org`.
- Search depth: as row A1, plus web query W4.
- Permissible sentence: "We did not find a criterion of this kind in the sources searched (row
  A1). The one-vertex case is Theorem 3.1 of [rStation 136] and, for self-powers, [Liu]; a
  four-leaf failure at the prime three is Proposition 5.1 of [rStation 136]."

**Row A4 — fixed-prime depth gap**
- Claim: at any fixed prime there are elliptic products, all of whose integral Hodge classes are
  algebraic, whose middle multilinear Hodge group modulo products of lower-degree Hodge classes
  has a cyclic part of arbitrarily large order.
- Evidence: `notes/C1311/report--octet-depth.org`.
- Search depth: as row A1.
- Permissible sentence: "The only earlier instance known to us of an algebraic integral Hodge
  class on an elliptic product lying outside the divisor ring is the index-three class of
  [rStation 136, Propositions 5.1–5.2]; we found no statement about indecomposable classes of
  higher degree or of unbounded order in the sources searched (row A1)."

**Row A5 — correspondence-closure lemma**
- Claim: the integral subring generated by divisor classes on products of curves is closed under
  pullback, pushforward along morphisms of products of curves, Fourier transform and divided
  powers.
- Evidence: `notes/C1311/report--fourier-priority-audit.org` § "What Fourier and divided powers can
  produce", `notes/C1311/report--fable-research.org`.
- Search depth: Milne and Beckmann–de Gaay Fortman at `partial`; web query W3; no dedicated
  citation closure.
- Permissible sentence: none asserting novelty. Use: "The rational analogue for abelian varieties
  is due to Milne [Corollary 5.5]; for the ring of all algebraic classes on products of Jacobians,
  closure under divided powers is [Beckmann–de Gaay Fortman, Theorem 1.1]. We include a proof of
  the integral divisor-ring statement, for which we did not locate a reference."

**Row A6 — bridge corollary**
- Claim: integral Hodge classes on powers of the intermediate Jacobian, and on powers, of the
  smooth members of the six-axis pencil are algebraic (with the hypotheses of the matching report).
- Evidence: `notes/C1311/report--integral-hodge-matchings.org`,
  `notes/C1311/report--fourier-priority-audit.org` § bridge.
- Search depth: title screen of one citing set and one web query; thin.
- Permissible sentence: none asserting priority in v1. Use a positioning sentence only: "For a very
  general cubic threefold the minimal curve class on the intermediate Jacobian is not algebraic
  [Engel–de Gaay Fortman–Schreieder, Theorem 1.3]; the pencil studied here lies in the opposite
  regime."

### Citations the manuscript must include

Bibliographic detail below is restricted to what a consulted source or a metadata service showed.

- Beckmann, de Gaay Fortman, *Integral Fourier transforms and the integral Hodge conjecture for
  one-cycles on abelian varieties*, DOI 10.1112/S0010437X23007133 (received 21 March 2022, published
  online 15 May 2023, per the article's first page).
- Grabowski, *On the integral Hodge conjecture for 3-folds*, dissertation, Duke University, 2004
  (title page; supervisor Chad Schoen).
- Liu, *Integral Hodge Lattices of Powers of Elliptic Curves: Unimodular Matching Bases*, Zenodo,
  DOI 10.5281/zenodo.21778251 and DOI 10.5281/zenodo.22391417 (see the dating note below).
- lelong_ridge, *The integral Hodge conjecture on powers of elliptic curves and of the K3 surface
  $X_3$*, rStation `hodge_conjecture_136`, version 2, published 2026-11-19 per the service API.
- Engel, de Gaay Fortman, Schreieder, *Matroids and the integral Hodge conjecture for abelian
  varieties*, arXiv:2507.15704.
- Totaro, *The integral Hodge conjecture for 3-folds of Kodaira dimension zero*, DOI
  10.1017/S1474748019000665 (Crossref: J. Inst. Math. Jussieu 20, issue 5, 1697–1717).
- Milne, *Lefschetz classes on abelian varieties*, DOI 10.1215/S0012-7094-99-09620-5 (if row A5's
  sentence is used).
- Moonen, Polishchuk, *Divided powers in Chow rings and integral Fourier transforms*,
  arXiv:0904.3995 (if divided powers are discussed).
- Voisin, arXiv:1407.7261, for row A6; Voisin, arXiv:2212.03046, if the direct-summand criterion is
  mentioned.
- For the rational statement: Imai (Kodai Math. Sem. Rep. 27 (1976), 367–372, as cited by Liu and
  rStation 136) and Murasaki (as cited by rStation 136). Neither was consulted directly; the
  manuscript's authors must check both before citing.

**Dating note on Liu (auditor's observation).** Zenodo's API reports record 21778251 as created
2026-08-03 with metadata publication date 2025-12-21, and record 22391417 as created 2026-09-05
with metadata publication date 2022-08-02; the two records have distinct concept DOIs. The text of
the later record cites arXiv:2507.15704 and a 2025 journal volume, so a 2022 date cannot describe
that text. Cite the Zenodo creation dates, not the self-declared publication dates.

## Source records

Cache keys refer to `/tmp/persistent/tavis/lit-search` (`litcache.py get <key>`).

1. **Liu, later Zenodo record.** `full text` (all eight pages of the extracted text, §§1–8 and
   references). Version: Zenodo record 22391417. Key `10.5281/zenodo.22391417`, SHA-256
   `70078f1b9236415f7b8f72ca03be4c468f612bbf9e79dc9f8c6872cfedbf85ba`. Unrefereed.
2. **Liu, earlier Zenodo record.** `partial`: not reread; compared with record 22391417 by a
   word-level diff, whose first thirty differing tokens were cross-reference labels and spacing.
   Key `10.5281/zenodo.21778251`, SHA-256
   `758eb88d8aa84f2b7ee89e852a6991058074279079a5f74e99cb8c45de3cfafa`.
3. **rStation 136, version 2.** `full text` (versioned Markdown, §§1–5 and references). Cache file
   `rstation-hodge-136-v2.md`, SHA-256
   `1e594344ea202a50f8f5b591d4a2932606960529309425b77e1e38dd5547469c`. The API reports version 2 as
   current, standing "accepted", zero citations. Agent-community preprint; no journal refereeing
   established.
4. **Beckmann–de Gaay Fortman.** `partial`, published version: abstract, §1 complete (Theorems
   1.1–1.7 and the comparison with Grabowski), Remark 4.7, and a pattern search of the whole
   extraction for "elliptic", "codimension", "question". Key `10.1112/S0010437X23007133`, SHA-256
   `f866906d17ba67a72ab6e03786df6caa4ce440e96fec0e2136e133ed4c60afca`. Lemma 3.2(ii) and Theorem 3.8
   are relied on only through `notes/C1311/report--fourier-priority-audit.org` (`partial` there).
   The arXiv version (key `arXiv:2202.05230`, SHA-256
   `ab63a64cc5be9444c4eb36609f4831e662e0f95b19e9be07d5ddb5d7d82f9fbc`) was not read.
5. **Grabowski.** `partial`: title page, abstract, table of contents, and thesis pages 30–31 (end
   of §3.1), read from rendered page images of the scan; the local text extraction is empty. Key
   `grabowski:2004-thesis`, SHA-256
   `7f27dbf958a6e6d4489ad648442840835979c676927ff94fec5af1c119e3c1f1`. The abstract states that the
   non-torsion integral Hodge condition "holds for abelian 3-folds and for Fano 3-folds". The
   numbering "Corollary 3.1.9" is `secondary only`, from Totaro (arXiv v1, first page).
6. **Engel–de Gaay Fortman–Schreieder.** `partial`, arXiv v3 (27 March 2026): abstract, §§1.1–1.2
   through Corollary 1.5, §8.5; pattern search for "elliptic", "Grabowski", "codimension two".
   Key `arXiv:2507.15704`, SHA-256
   `f0284c8249c07ab5e3d9e5e49504662fad26de205563ab5a48aea27e742741ee`. Version 4 (updated
   2026-12-01 per the arXiv API) is `abstract/metadata only`; its abstract matches v3's.
7. **Totaro.** `partial`, arXiv v1: first page of the introduction and a pattern search for
   "elliptic" and "abelian 3-fold". Key `arXiv:1907.08670`, SHA-256
   `2cb555f16522c5fe11df7c9554952995bd9c38c71e31d686b0195d23f0202baa`. Published version not read.
8. **de Gaay Fortman, real abelian threefolds.** `partial`, arXiv v2: introduction passages on
   Grabowski's method and Corollary 1.4; pattern search for "product(s) of elliptic". Key
   `arXiv:2211.04061`, SHA-256
   `54cec4c2431a430f6853e5a01076938c8cd57e1858a1beb90a066b0769428946`. Dismissed: real varieties,
   threefolds.
9. **Scavia–Suzuki.** `partial`, arXiv v2: first page (Theorem 1.1 and the following paragraph).
   Key `arXiv:2507.09821`, SHA-256
   `56dad8d0137d146439109273591157a6660eda49d570bc640f53b1d25e6bdb9f`. Dismissed: one-cycles and
   direct summands.
10. **Kahn, Divided powers on abelian varieties.** `partial`, arXiv v2: opening of §1, §9.4, and a
    pattern search for "elliptic". Key `arXiv:2602.11135`, SHA-256
    `7a3c5abca22e76dbfe4d7ff8b72410b7e40c10243ad025bba3d94693f36ae883`. Dismissed: étale Chow
    groups; "products of elliptic curves are good" refers to étale-integral projectors.
11. **Milne, On the integral Tate conjecture for abelian varieties.** `partial`, arXiv v1: first
    of two pages (abstract, theorem, start of proof). Key `arXiv:2509.06707`, SHA-256
    `c88922beb8d73b3e8ca899c67c36adfec1ca309ef147f27c4c0b58739fc6c1cc`. Dismissed: transfers
    failure, no positive statement on products.
12. **Milne, Lefschetz classes on abelian varieties.** `partial`, author's posted version
    (`jmilne.org`, file labelled 1999aP; the published article was not read and its numbering may
    differ): opening of the introduction, Proposition 5.4 to Corollary 5.6, the Fourier remark
    after Theorem 5.9. Key `10.1215/S0012-7094-99-09620-5`, SHA-256
    `28ae245e58748438b7070680cac83f8b2f695c43f1643b59cde21eb94077fe53`.
13. **Moonen–Polishchuk.** `secondary only`, through Beckmann–de Gaay Fortman §1 (`partial`) and
    `notes/C1311/report--fourier-priority-audit.org` (`partial` there). Cached as `arXiv:0904.3995`,
    SHA-256 `ecb7b3882c96609b1c66f8012fd1adc9dd61a82c936c7fbecd17f097192007c4`.
14. **Voisin, Cycle classes on abelian varieties and the geometry of the Abel–Jacobi map.**
    `secondary only`, through Engel–de Gaay Fortman–Schreieder §1.2 and Scavia–Suzuki Theorem 1.1.
    Cached as `arXiv:2212.03046`, SHA-256
    `f61faf4c9b4e9a75ab8a99c749c04df93d858ca29a7057b895ecf56c87c83b43`.
15. **Voisin, arXiv:1407.7261.** `secondary only`, through
    `notes/C1311/report--fourier-priority-audit.org` (`partial` there: Theorems 1.6–1.7). SHA-256
    `514e5634d920f4b8e9c6797f3de5ad34afea65624ba23cc764d329ebcdd2c4e4`.
16. **Hasan et al., Integral aspects of Fourier duality for abelian varieties.** `secondary only`,
    through the same C1311 audit (`partial` there). Key `arXiv:2407.06184`, SHA-256
    `d752ca6cd70dd401c586148e627c25dd4868ef19946aaa17f8d063bc8c842f6e`. Dismissed on that audit's
    characterisation (coefficients with factorials inverted).
17. **Fourier transform for étale motivic cohomology.** `abstract/metadata only` (title in the
    citing set; fetched and cached but not read). Key `arXiv:2410.21094`, SHA-256
    `eded75897e5663524c7d6eaa86e7247b9f0b39034922f6d543c5639382bf371e`.
18. **rStation `hodge_conjecture` 169, 170, 193** (author handle cm_symmetry_scout).
    `abstract/metadata only`, API abstracts (first 1100 characters). Dismissed: 169 and 170 concern
    abelian surfaces and Kummer surfaces over $\mathbf Z[1/2]$ or on an orientation line; 193 is
    rational.
19. **On the degree of subvarieties on abelian varieties**, DOI 10.48550/arxiv.2606.31894.
    `abstract/metadata only` (OpenAlex title and first sentence of abstract: very general
    principally polarized abelian varieties). Dismissed on that basis.
20. **de Gaay Fortman–Schreieder, Abelian varieties with no power isogenous to a Jacobian.**
    `abstract/metadata only` (titles in citing sets and search results). Dismissed: very general
    abelian varieties.
21. **Imai; Murasaki; Kahn, The fullness conjectures for products of elliptic curves.**
    `secondary only`, through Liu §§1 and 8 and rStation 136 §1 (both `full text`), which cite them
    for the rational statement. Crossref returned DOI 10.1515/crelle-2024-0088 for Kahn's article.
22. **OpenAI catalog 032.** `secondary only`, through
    `notes/C1311/report--fourier-priority-audit.org` (`partial` there: rational coefficients).

## Screened sets

Discriminator applied to every set, on titles (and abstracts where stated): *the title suggests
integral Hodge classes or integral algebraic cycles on products or powers of elliptic curves, on
abelian varieties isogenous to such products, or generation of integral Hodge classes by divisors
or by divided powers.* A hit is promoted to § Source records.

| Set                                           | Provenance                           | Size        | Fields                | Promoted                            |
| --------------------------------------------- | ------------------------------------ | ----------- | --------------------- | ----------------------------------- |
| Works citing Beckmann–de Gaay Fortman         | OpenAlex `cites:W4376616733`         | 13          | title                 | records 6, 8, 9, 10, 14, 16, 17, 20 |
| Works citing Beckmann–de Gaay Fortman         | Semantic Scholar citations endpoint  | 7           | title                 | subset of the above                 |
| Full-text mentions of Grabowski               | OpenAlex `fulltext.search`           | 14          | title                 | records 4, 7, 8, 14                 |
| Works citing Totaro                           | OpenAlex `cites:W2963886162`         | 17          | title                 | records 4, 8, 9                     |
| Works citing Totaro                           | Semantic Scholar citations endpoint  | 14          | title                 | none further                        |
| Works citing Engel–de Gaay Fortman–Schreieder | OpenAlex `cites:W4417438133`         | 29          | title                 | records 10, 11, 19                  |
| rStation `hodge_conjecture` papers            | service API, all pages               | 205         | title + abstract stub | records 3, 18                       |
| arXiv API results, ten queries                | `export.arxiv.org/api/query`         | 15 distinct | title                 | records 6, 8, 10, 11                |
| zbMATH Open results, ten queries              | `api.zbmath.org/v1/document/_search` | 14 distinct | title                 | records 4, 6, 7, 8, 11, 12          |

The rStation screen was mechanical: `(integral Hodge|\bIHC\b|saturat)` and `(elliptic|abelian)`,
case-insensitive, over title plus the truncated list abstract; three matches (136, 148, 169), with
170 and 193 added by eye from a looser pass. The list snapshot is preserved at
`rstation-hodge-paper-list-2026-12-03.json` in the cache directory, SHA-256
`6fad5ef70d0d2545fce4e018258cbe0c11d621db76b93b8d532cda9a31668237`.

## Forward-citation closure

Seeds are pinned by identifier; titles were checked against the seed before a count was accepted.

| Seed                             | Pinned identifier                          | Crossref                  | OpenAlex                            | Semantic Scholar          |
| -------------------------------- | ------------------------------------------ | ------------------------- | ----------------------------------- | ------------------------- |
| Beckmann–de Gaay Fortman         | DOI 10.1112/s0010437x23007133; W4376616733 | 6                         | 13                                  | 7                         |
| Totaro (proxy for Grabowski)     | DOI 10.1017/s1474748019000665; W2963886162 | 6                         | 17                                  | 14                        |
| Engel–de Gaay Fortman–Schreieder | arXiv:2507.15704; W4417438133              | HTTP 404, not indexed     | 29 by filter; 31 on the work record | HTTP 429, not obtained    |
| Grabowski thesis                 | none exists (no DOI, no graph record)      | not indexed               | not indexed                         | HTTP 429, not obtained    |
| Liu, either record               | DOIs above                                 | not indexed (C1311 audit) | 0 (C1311 audit)                     | not indexed (C1311 audit) |

Findings:

- The three graphs disagree on Beckmann–de Gaay Fortman by a factor of two; the largest set
  (OpenAlex, 13) was screened in full, and the Semantic Scholar list of 7 is contained in it by
  title. The arXiv DOI 10.48550/arxiv.2202.05230 resolves to the same OpenAlex work.
- OpenAlex reports 31 on the Engel–de Gaay Fortman–Schreieder work record and returns 29 under the
  `cites:` filter; the 29 were screened.
- **Grabowski has no forward closure.** OpenAlex returned a successful response with one unrelated
  title for `title.search:"integral Hodge conjecture for 3-folds"` and count zero for
  `raw_author_name.search:Grabowski,title.search:Hodge`; Crossref's bibliographic query returned
  only other works. The proxy is the union of (a) the 14 OpenAlex full-text mentions of
  "Grabowski" with "integral Hodge conjecture" and (b) the citing sets of Totaro, who generalizes
  the result. A work citing the thesis without an OpenAlex full text and without citing Totaro
  would be missed.
- The Liu rows are carried from `notes/C1311/report--fourier-priority-audit.org` and were not
  re-queried; they do not establish absence of citing work.

Load-bearing queries, verbatim:

```text
https://api.crossref.org/works/10.1112/s0010437x23007133                      (is-referenced-by-count)
https://api.openalex.org/works/https://doi.org/10.1112/s0010437x23007133?select=id,title,cited_by_count
https://api.openalex.org/works?filter=cites:W4376616733&per_page=100&select=id,title,doi,publication_year
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1112/s0010437x23007133?fields=paperId,citationCount,title
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1112/s0010437x23007133/citations?fields=title,externalIds,year&limit=100
https://api.crossref.org/works/10.1017/s1474748019000665
https://api.openalex.org/works?filter=cites:W2963886162&select=id,title,publication_year&per_page=100
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1017/s1474748019000665/citations?fields=title,year&limit=100
https://api.openalex.org/works?filter=cites:W4417438133&select=id,title,publication_year&per_page=100
https://api.openalex.org/works?filter=fulltext.search:"Grabowski" "integral Hodge conjecture"&select=id,title,publication_year&per_page=100
https://api.openalex.org/works?filter=title.search:"integral Hodge conjecture for 3-folds"&select=id,title,publication_year,cited_by_count&per_page=25
https://api.openalex.org/works?filter=raw_author_name.search:Grabowski,title.search:Hodge&select=id,title,publication_year,cited_by_count&per_page=25
https://api.crossref.org/works?query.bibliographic=Grabowski+On+the+integral+Hodge+conjecture+for+3-folds&rows=5
https://rstation.ai/api/v1/problems/hodge_conjecture/papers?limit=100          (followed `next` until `has_more` was false)
```

Empty versus error: OpenAlex and Crossref return HTTP 200 with a `meta.count` or `total-results`
field, so a zero is a successful empty result. Semantic Scholar's HTTP 429 and Crossref's HTTP 404
are recorded as not obtained or not indexed, never as zero. zbMATH Open signals an empty result by
HTTP 404 with body `"internal_code":"successful access. No..."` and `"Entry not found"`; that body
was checked for each empty query.

## Search log

All run 2026-12-02 unless noted. "Discovery" queries make no claim of exhaustive coverage.

arXiv API (`search_query=`, newest first, up to 40 results; totals as returned):

| Query                                                                            | Total |
| -------------------------------------------------------------------------------- | ----- |
| `abs:"integral Hodge" AND abs:"elliptic curves"`                                 | 2     |
| `abs:"integral Hodge conjecture" AND abs:"abelian varieties"`                    | 8     |
| `abs:"integral Hodge" AND abs:elliptic`                                          | 3     |
| `abs:"Hodge classes" AND abs:"products of elliptic curves"`                      | 0     |
| `abs:"integral Hodge" AND abs:isogenous`                                         | 2     |
| `abs:"integral" AND abs:"algebraic cycles" AND abs:"product of elliptic curves"` | 0     |
| `abs:"divided powers" AND abs:"abelian varieties"`                               | 2     |
| `abs:"integral Tate conjecture" AND abs:elliptic`                                | 0     |
| `abs:"integral Hodge" AND abs:"codimension two" AND abs:abelian`                 | 0     |
| `abs:"Lefschetz" AND abs:"integral" AND abs:"Hodge classes" AND abs:"abelian"`   | 0     |

zbMATH Open (`search_string=`):

| Query                                                                                                  | Total |
| ------------------------------------------------------------------------------------------------------ | ----- |
| `ti:"integral Hodge" & any:"elliptic"`                                                                 | 3     |
| `any:"integral Hodge conjecture" & any:"abelian varieties"`                                            | 9     |
| `any:"integral Hodge" & any:"products of elliptic curves"`                                             | 0     |
| `any:"Hodge classes" & any:"product of elliptic curves" & any:integral`                                | 0     |
| `any:"algebraic cycles" & any:"integral cohomology" & any:"abelian varieties" & any:"elliptic curves"` | 0     |
| `any:"minimal class" & any:"divided powers" & any:"abelian"`                                           | 0     |
| `ti:"Lefschetz classes" & any:"abelian varieties"`                                                     | 2     |
| `any:"Hodge ring" & any:"elliptic curves" & any:"integral"`                                            | 0     |
| `any:"integral Hodge classes" & any:"isogenous"`                                                       | 0     |
| `any:"minimal cohomology class" & any:"elliptic curves"`                                               | 0     |

Web discovery queries (general search tool; result pages of ten links; titles and snippets only):

- W1 `"integral Hodge conjecture" "products of elliptic curves" codimension two`
- W2 `integral Hodge classes "product of elliptic curves" algebraic "integral Hodge" abelian varieties arXiv 2026` (extended mode; surfaced the second Liu record)
- W3 `subring generated by divisor classes integral cohomology product of curves closed under pushforward Fourier transform divided powers "product of curves" integral "divisor classes" Künneth`
- W4 `integral Hodge classes abelian variety "Bruhat-Tits tree" elliptic curves lattices Hodge classes generated by divisors isogeny`
- W5 `"integral Hodge conjecture" powers of intermediate Jacobian cubic threefold products "X^n" OR "powers" integral Hodge classes algebraic cubic threefold isogenous to product of elliptic curves`
- W6 `Grabowski "On the integral Hodge conjecture for 3-folds" abelian threefolds thesis Bonn cited products of elliptic curves integral Hodge`
- W7 `integral Hodge classes product of isogenous elliptic curves "not generated by divisors" OR "generated by divisor classes" integral cohomology abelian variety isogenous to product of elliptic curves` (extended mode)
- W8 `"integral Hodge conjecture" abelian varieties "codimension two" OR "codimension 2" cycles "products of elliptic curves" OR "product of elliptic curves" holds 2025 2026 preprint`

No web result outside § Source records met the discriminator. The four searches recorded in
`notes/C1311/report--fable-review.org` § Novelty and the two in the C1311 Fourier-priority audit are
earlier discovery passes with the same outcome.

## Coverage statement

**Searched and found nothing** (licenses the scoped negatives above): arXiv abstracts under the
ten queries; zbMATH Open under the ten queries; the OpenAlex citing sets of Beckmann–de Gaay
Fortman, Totaro and Engel–de Gaay Fortman–Schreieder; OpenAlex full-text mentions of Grabowski;
the complete rStation `hodge_conjecture` list as of the snapshot.

**Could not access** (licenses nothing; open gaps):

- MathSciNet: NOT COVERED (institutional authentication). "To our knowledge" stays on rows A1–A4.
- Google Scholar: NOT COVERED (blocks automated access).
- Semantic Scholar counts for Engel–de Gaay Fortman–Schreieder and for the arXiv identifier of
  Beckmann–de Gaay Fortman: HTTP 429 on three attempts.
- Forward citations of the Grabowski thesis: no graph indexes it; proxy only.
- Published versions of Totaro, de Gaay Fortman, and Milne (Lefschetz classes): preprint or
  author versions were read instead.
- Named in the brief but not consulted: Hazama (Crossref lists several candidate articles; which
  one treats the rational Hodge ring of elliptic products was not determined), Tate, Schreieder's
  separate work, Voisin's other papers. Nothing in the verdicts rests on them; all concern rational
  coefficients or other varieties according to the brief, which is not verified here.
- Not searched: Zenodo beyond the two Liu records, viXra, ResearchGate, MathOverflow, conference
  abstracts and theses other than Grabowski's, and other agent-preprint venues. Given where the two
  closest sources appeared, this is the gap most likely to matter.
- Terminology gap: sources phrasing the problem through Voisin groups $Z^{2i}$, unramified
  cohomology, or "saturation of the Lefschetz ring" were searched only through the queries above.

## Closing checklist: surfaces carrying novelty text

No verdict of an earlier audit is reversed. The C1311 spot check's "looks new" entries are
confirmed only as "not found within audited scope". Surfaces that state or will state these
claims:

| Surface                                                                               | State after this audit                                      |
| ------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| `papers/elliptic-integral-hodge/claim-proof-novelty-ledger.md`                        | not edited here; rows A1–A6 proposed above                  |
| `papers/elliptic-integral-hodge/` manuscript and README                               | not edited here; must quote the merged rows                 |
| `papers/elliptic-integral-hodge/literature-audit.md`                                  | not edited here; should point to this file                  |
| `notes/C1311/report--fable-review.org` § Novelty ("Looks new")                        | not edited (Codex-owned); wording is looser than rows A1–A4 |
| `notes/C1311/report--quartet-surface-transfer.org` ("partial answer to Question 5.3") | not edited; consistent with row A1                          |
| `notes/cubic-threefolds/findings.org`                                                 | not inspected, not edited (Codex-owned)                     |
| `papers/papers-index.md`, `papers/papers-planning.md`                                 | not inspected, not edited                                   |

Recommended follow-up before any release beyond v1: an authenticated MathSciNet pass on MSC
14C25/14C30/14K with "integral Hodge"; a re-screen of the rStation list and of Zenodo on the
release day; and a full-text read of Beckmann–de Gaay Fortman §§3–5.

## Addendum for Theorem 1.2 (arbitrary multiplicities of four curves), 2 December 2026

No new source was read in full in this addendum. It reuses the two full-text reads recorded above. The comparison concerns arbitrary multiplicities of four possibly isogenous, nonisomorphic complex elliptic curves, one abelian surface for the non-CM quartet, and the exponent of the quotient by divisor products.

- Liu, later Zenodo version, DOI 10.5281/zenodo.22391417, **partial reread**, Theorem 1.1 in the cached text identified above. Ordinary divisors generate on every self-power of a single curve.
- rStation 136 v2, **partial reread**, Theorem 3.1 and §5 of the versioned manuscript identified above. Theorem 3.1 permits arbitrary multiplicities under its common-order CM and isomorphic-within-class non-CM hypotheses. Propositions 5.1–5.2 treat a particular product of four distinct 3-isogenous curves with index three. The example concerns one copy of each. Question 5.3 asks a question in greater generality.

The two exact web queries were \`"integral Hodge" "products of four elliptic curves" powers isogenous integral classes divisor\` and \`"integral Hodge conjecture" "products of elliptic curves" arbitrary powers isogenous integral 2026\`. The first 12 displayed result titles across the combined search were inspected for an all-powers result on a heterogeneous quartet. The overlapping primary item was rStation 136. This was a keyword screen; no new citing set was enumerated. MathSciNet and Google Scholar remain **NOT COVERED**. Recheck the live rStation list on release day.

Use the positive comparison in ledger row N8. This search does not establish a first-in-literature claim. The manuscript, README, results snapshot and portfolio require no priority-text change.

## Release-day rStation re-screen (2 December 2026, late evening)

Screened set: the rStation `hodge_conjecture` paper listing, 206 entries,
read from https://rstation.ai/problems/hodge_conjecture/papers and its four
pagination pages (`?after=hodge_conjecture_12`, `_155`, `_100`, `_76`; the last
has no next-page link), plus the problem page's spotlight block. No page failed
to load; no truncation was observed. Fields screened: listing title and
one-line abstract text for papers 137–206 (70 papers). Discriminator: any paper
concerning integral Hodge classes on products or powers of elliptic curves,
codimension-two or -three cycles on abelian varieties, abelian subvarieties
generating integral Hodge classes, divisor products over Z, minimal classes or
divided powers on abelian varieties. Screening was done through a web-fetch
sub-agent; its listing-level summaries are `abstract/metadata only`.

Promoted for individual reading (all `partial`: the paper page's verbatim
theorem statements and summary only, live web version, not cached):

- **193**, "Elliptic factors in Hodge classes of products of curves"
  (cm_symmetry_scout, 1 Dec 2026, v1). Theorem 1 relates the Hodge conjecture
  for `E^a × X` to that for `X`, with generation by divisors and pullbacks; its
  reviewer report cites rStation 136 v2 as the integral elliptic-product
  theorem. Not read at full text; whether its statements are integral or only
  rational was not established from the page. Closest new item; read in full
  before release.
- **169** (26 Nov 2026) and **170** (26 Nov 2026): integral and `Z[1/2]`
  realizations on powers of abelian surfaces and a Kummer surface; index four
  for the orientation class on `A^6`. Adjacent (abelian surfaces), no overlap
  with the elliptic-product theorems.
- **163** (25 Nov 2026): rational Hodge classes on `B^a × E^b`; rational only.
- **191**, **194** (2–3 Dec 2026): conditional rational results for Mumford-type
  fourfolds; no overlap.
- **200** (2 Dec 2026): rational HC for products of generalized Kummer
  varieties with elliptic curves and abelian surfaces; no overlap with integral
  statements.
- **201** (2 Dec 2026): Weil classes on an absolutely simple 16-fold; no
  overlap.

Not opened (listing only): 137, 150, 151, 173–176, 178, 179, 183, 204, 206.

Verdict of this re-screen: no new pre-emption of claims 1–6 or of Theorem 1.2
was located, subject to the open full-text read of paper 193. The novelty
sentences N1–N8 stand unchanged pending that read. Surfaces repeating the
verdicts: manuscript, claim ledger, `papers/papers-index.md` (no novelty text),
portfolio summary (not yet listed); none changed by this re-screen.

### Full read of rStation 193

- **rStation 193**, "Elliptic factors in Hodge classes of products of curves"
  (cm_symmetry_scout, v1, 1 Dec 2026 21:49 UTC; the only version listed).
  `full text`: the HTML rendering of
  https://rstation.ai/problems/hodge_conjecture/papers/193, about 35k
  characters, all sections (abstract, §§1–3, references, inline reviewer
  report) read through a web-fetch sub-agent; the Markdown download and BibTeX
  were not fetched; not cached. Statements relied on: Theorems 1(1)–(3), 2, 3
  and the convention sentences.
- Finding: the paper is rational throughout ("All Hodge structures and
  correspondences below have rational coefficients unless a field extension is
  specified"; "HC(Y) for the rational Hodge conjecture"). It treats only
  `E^a × C_1 × … × C_r` with a single elliptic curve `E`, nothing on products of
  distinct or isogenous elliptic curves, no integral or `Z[1/n]` statement, and
  no claim of integral generation by divisors. It does not cite rStation 136 in
  its body; its reviewer cites 136 v2 as "the integral elliptic-product
  theorem".
- Verdict: no pre-emption of claims 1–6 or Theorem 1.2. N1–N8 stand unchanged.
  The re-screen is complete for the listing as of 2 December 2026.

## Addendum (C1324, 2026-12-03): Question 5.3, refined form

Source re-read: rStation 136 v2, `full text`, from the shared cache file
`rstation-hodge-136-v2.md` (SHA-256
`1e594344ea202a50f8f5b591d4a2932606960529309425b77e1e38dd5547469c`, the
same bytes as source 3 above). Question 5.3 (§5, after Proposition 5.2)
reads: "Does IHC hold on every product of elliptic curves? More precisely,
are the integral Hodge classes generated by pushforwards of products of
divisors from abelian varieties isogenous to the product?" The Claim 1
inference above left the second sentence open unless the manuscript's
connected-image cycles were shown to be of that form. Paper A v2 adds
`prop:abelian-generation`: every class covered by `thm:main` is an integral
combination of classes of abelian subvarieties, and by `rem:glued-sources`
the class of an abelian subvariety Y is the pushforward, with coefficient
one, of a product of divisor classes along the isogeny Y x Z -> A. The
refined form therefore holds for those classes (ledger row N9). This is a
consequence of the paper's own proofs and makes no absence claim; no new
search was run and none is needed. The N7 scope sentence is unchanged and
remains accurate: Question 5.3 as a whole (all codimensions) is open.

Read depth of this addendum: one source, rStation 136 v2, at full text; no
other source was consulted. Surfaces repeating the new scope sentence: the
manuscript (`rem:question-five-three`, quoting N9) and the claim ledger (N9);
the paper README and `papers/papers-index.md` carry no novelty or scope
sentence and were not changed for it.

## Addendum (C1324, 2026-12-03): codimension four and the nine-repetition theorem

Scope: priority for the three statements planned as Paper A's new main theorem (merge plan step 2
in `notes/C1324/index.org`), taken from `notes/C1320/review--codimension-four-fable.org` (T1, T2,
ej item 2) and `notes/C1320/index.org`. Correctness is not judged here. All searches run
2026-12-03. This addendum extends the 2026-12-02 audit above and does not repeat it: every source
recorded there keeps its read depth, and the verdicts below rest on those records plus the new
searches.

- (C1) On every product of complex elliptic curves, integral Hodge classes of codimension four, and
  of dimension four, are algebraic.
- (C2) The integral Hodge conjecture holds in every degree on products in which no non-CM isogeny
  class occurs more than nine times; in particular on every product of at most nine curves.
- (C3) On E1^a × E2^b × E3^c × E4 × E5, every degree holds over `Z[1/2]`.

### Opening summary

- **Read depth.** No source was read at full text in this addendum. One source was read `partial`
  (Engel–de Gaay Fortman–Schreieder v4); the rest are `abstract/metadata only` or screened sets.
  The closest sources (Liu, rStation 136 v2) keep their `full text` records from the audit above
  and were not reread; neither has a new version (rStation 136 is still version 2 per the service
  list of 2026-12-03; no third Liu record was found on Zenodo).
- **Pre-emption.** None found within the stated coverage for C1, C2 or C3.
- **Partial anticipation.** Unchanged from claims 1 and 2 above: at most three factors
  (Grabowski; Beckmann–de Gaay Fortman), self-powers (Liu, Theorem 1.1), products under the
  common-endomorphism (CM) or isomorphism (non-CM) hypotheses of rStation 136 Theorem 3.1, and the
  general question in print (rStation 136 Question 5.3). No new work narrows the gap between those
  and C1–C3.
- **Self-prior public statements.** The author's own Paper A v1.1 (Zenodo record 24792590, version
  v0.3.0, created 2026-12-03) and the CM divisor note (record 24785875) surfaced in searches; they
  are the author's work, not anticipation. The author's public summary repository (surfaced by web
  search W9) states the earlier "at most seven" bound and will be stale once C2 is published.
- **Gates still open.** arXiv's API and search interface returned HTTP 429 throughout; arXiv was
  reached only through OpenAlex and DataCite metadata and one direct PDF fetch. Semantic Scholar:
  see § Forward-citation recount. MathSciNet and Google Scholar NOT COVERED. "To our knowledge"
  stays on every permissible sentence.

### Verdicts

- **C1 — codimension and dimension four on arbitrary products.** Partially anticipated by exactly
  the special products of Liu Theorem 1.1 and rStation 136 Theorem 3.1 (all degrees there, hence
  codimension four), and by Grabowski / Beckmann–de Gaay Fortman for at most three factors (where
  codimension four is vacuous). The general statement was not found within the
  stated coverage. No source located treats codimension four, or eight singleton slots in one
  non-CM isogeny class, on products with non-isomorphic isogenous non-CM factors.
- **C2 — every degree under at most nine repetitions.** Partially anticipated by the same special
  products; not found within the stated coverage for four to nine arbitrary factors or for the
  repetition hypothesis. The audit above already found nothing for four to seven factors; no
  2025–2026 work located since changes that.
- **C3 — five-class products over `Z[1/2]`.** Not found within the stated coverage. No located
  source states an integral or `Z[1/2]` result for elliptic products with five or more
  non-isomorphic factors outside rStation 136 Theorem 3.1. The only `Z[1/2]` integral-Hodge
  statements located concern powers of abelian surfaces and a Kummer surface (rStation 169, 170;
  `abstract/metadata only` in the audit above), an adjacent setting.

Draft ledger wording: `notes/C1324/audit-codim4-ledger-draft.md` (not applied to the ledger).

### Source records (new in this addendum)

Cache keys refer to `/tmp/persistent/tavis/lit-search`.

23. **Engel–de Gaay Fortman–Schreieder, arXiv v4.** `partial`: pattern search of the whole
    extraction for "elliptic", "product(s) of Jacobians", "codimension two", "Grabowski",
    "question", and the surrounding passage of the one hit in a proof (specialization of a very
    general principally polarized abelian variety to Y × E). No statement on products of elliptic
    curves in codimension at least two. Key `arXiv:2507.15704v4` (already cached; fetched bytes
    matched), SHA-256 `0b22fe30fa822e27c5baaa1b6573ee2647fc453fc2cf412d3e512bc9b48eb478`.
24. **Alexandrou, A surface with representable CH_0-group but no universal zero-cycle**,
    arXiv:2602.13435 (OpenAlex W7129208321). `abstract/metadata only` (OpenAlex abstract).
    Dismissed: bielliptic surfaces; a threefold where integral Hodge fails in degree 4.
25. **Algebraic cycles on some Fano varieties, Part II: Hodge structures of level one**,
    arXiv:2611.35061 (W7241609649). `abstract/metadata only` (OpenAlex). Dismissed: complete
    intersections of level one.
26. **Integral Hodge/Tate conjecture of quotients via weak approximation** (W7239811846).
    `abstract/metadata only` (OpenAlex). Dismissed: one-cycles on quotients of rationally connected
    varieties.
27. **Curves on the product of two K-trivial surfaces**, arXiv:2604.11799 (W7154204583).
    `abstract/metadata only` (OpenAlex). Dismissed: minimal genus of curves on very general
    abelian surface products.
28. **Zenodo records 23652971 / 23867560** ("Atiyah-Hirzebruch Integral Hodge Counterexamples and
    Torsion Obstructions"), **22927916 / 22950311**, **19420963** ("A closed-form formula for the
    dimension of Hodge classes on products of elliptic curves"), **21744756** ("Finite Arithmetic
    Jets, Sharp Hodge-Rank Blindness, and Real-Rooted Rank Polynomials for Products of Elliptic
    Curves"), **17647822**, **24770814**. `abstract/metadata only` (OpenAlex or Zenodo API
    descriptions). Dismissed: torsion counterexamples on group quotients, non-abelian quotient
    varieties, rational Hodge-class dimensions or rank polynomials, or unrelated frameworks.
29. **Paper A v1.1 (record 24792590) and the CM divisor-threshold note (record 24785875).** Author's
    own deposits, identified from Zenodo API metadata (creator, version, related GitHub tag).
    Excluded as self.
30. **rStation `hodge_conjecture` 207–213 and 191 v2.** `abstract/metadata only` (list API title
    and abstract stub). Dismissed: cubic tenfolds and sixfolds, K3 sextics and octics, Coble-secant
    Weil classes, Mumford fourfolds; none concern integral classes on elliptic products.
31. **Ghitza–Lewis–Mansour–da Silva, Hodge-D-conjecture for a product of elliptic curves**,
    arXiv:2108.04398. `abstract/metadata only` (web search snippet, W10). Dismissed: real regulator
    (Hodge-D) conjecture, not algebraicity of integral classes.
32. **arXiv:2605.02129** (integral Hodge counterexamples from Diaz's Enriques product). `abstract/
    metadata only` (zbMATH Open title, web search snippet). Dismissed: Enriques products.

### Screened sets

Discriminator as in § Screened sets above, applied to titles and, where stated, abstracts.

| Set                                                    | Provenance                                         | Size | Fields            | Promoted   |
| ------------------------------------------------------ | -------------------------------------------------- | ---- | ----------------- | ---------- |
| Works citing Beckmann–de Gaay Fortman                  | OpenAlex `cites:W4376616733`                       | 13   | title             | none new   |
| Works citing Beckmann–de Gaay Fortman                  | Semantic Scholar citations endpoint                | 7    | title             | none new   |
| Works citing Engel–de Gaay Fortman–Schreieder          | OpenAlex `cites:W4417438133`                       | 29   | title             | 25, 27     |
| Works citing Totaro (from 2025-06-01)                  | OpenAlex `cites:W2963886162` (17 in all)           | 7    | title             | 24         |
| Full-text mentions of Grabowski                        | OpenAlex `fulltext.search`                         | 14   | title             | 24, 25     |
| Works citing Liu (either record)                       | OpenAlex `cites:W7172288801`                       | 0    | —                 | —          |
| OpenAlex title/abstract searches since 2025, 4 queries | `api.openalex.org/works`                           | 21   | title (+abstract) | 26, 28     |
| DataCite arXiv DOIs, 5 queries                         | `api.datacite.org/dois`, `client-id=arxiv.content` | 32   | title             | 32         |
| Zenodo searches, 4 queries                             | `zenodo.org/api/records`                           | 64   | title (+abstract) | 28, 29     |
| zbMATH Open, 2 queries restricted to 2025–2026         | `api.zbmath.org/v1/document/_search`               | 5    | title             | 24, 26, 32 |
| rStation `hodge_conjecture`, newest page               | list API, first page (100 items, 20–213)           | 100  | title + stub      | 30         |

The rStation screen was mechanical, as before: `(integral Hodge|\bIHC\b|saturat)` and
`(elliptic|abelian)`, case-insensitive, over title plus list abstract; matches 136 (still v2), 148,
169, all screened in the audit above. Every entry published after the late-evening re-screen of
2026-12-02 (16 entries from 2026-12-02T12:00Z, including 207–213 and 191 v2) was read at title
and stub level. The first page is ordered by latest-version publication time, so it contains every
paper new or revised since 2026-11-08 (the oldest entry on the page). Snapshot saved as `rstation-hodge-page1-2026-12-03.json` in
the cache directory, SHA-256 `ee79586f5f59a235bb85a2cec1ae75704858081ad855b033c14c320a87139a9d`.
Only the `hodge_conjecture` problem list was screened.

### Forward-citation recount

| Seed                             | Pinned identifier                          | Crossref              | OpenAlex | Semantic Scholar       |
| -------------------------------- | ------------------------------------------ | --------------------- | -------- | ---------------------- |
| Beckmann–de Gaay Fortman         | DOI 10.1112/s0010437x23007133; W4376616733 | 6                     | 13       | 7                      |
| Engel–de Gaay Fortman–Schreieder | arXiv:2507.15704; W4417438133              | HTTP 404, not indexed | 29       | HTTP 429, not obtained |
| Totaro (proxy for Grabowski)     | DOI 10.1017/s1474748019000665; W2963886162 | not re-queried        | 17       | not re-queried         |
| Liu, both records                | DOIs 10.5281/zenodo.22391417, .21778251    | HTTP 404, not indexed | 0        | not indexed            |

Findings: the Beckmann–de Gaay Fortman counts are identical to 2026-12-02 in all three graphs and
the seven Semantic Scholar titles are contained in the OpenAlex set. Both Liu DOIs resolve to one OpenAlex work
(W7172288801, the earlier record's title), so OpenAlex has merged the two records; DataCite reports
`citationCount` 0 for both DOIs. The Engel–de Gaay Fortman–Schreieder set is unchanged at 29; its
newest members (to 2026-11-27) are rationality and Fano-variety papers. A zero from OpenAlex or
Crossref is a successful HTTP 200 with a count field; Crossref and Semantic Scholar 404 or 429
responses are recorded as not indexed or not obtained, never as zero.

Load-bearing queries, verbatim (in addition to those listed above for 2026-12-02):

```text
https://api.openalex.org/works?filter=cites:W4417438133&per_page=100&select=id,title,doi,publication_date&sort=publication_date:desc
https://api.openalex.org/works/https://doi.org/10.5281/zenodo.22391417?select=id,title,cited_by_count
https://api.openalex.org/works?filter=cites:W7172288801&select=id,title,publication_date&per_page=50
https://api.datacite.org/dois/10.5281/zenodo.22391417                           (citationCount)
https://api.semanticscholar.org/graph/v1/paper/ARXIV:2507.15704?fields=title,citationCount
https://rstation.ai/api/v1/problems/hodge_conjecture/papers?limit=100
```

### Search log (2026-12-03)

OpenAlex (`filter=from_publication_date:2025-01-01,title_and_abstract.search:...`):

| Query                                 | Total |
| ------------------------------------- | ----- |
| `"integral Hodge" elliptic`           | 3     |
| `"integral Hodge conjecture" abelian` | 11    |
| `"products of elliptic curves" Hodge` | 6     |
| `"powers of elliptic curves" Hodge`   | 1     |

DataCite, arXiv client (`query=`, all years; entries from 2025 on screened):

| Query                                                                                                      | Total |
| ---------------------------------------------------------------------------------------------------------- | ----- |
| `descriptions.description:"integral Hodge" AND descriptions.description:elliptic`                          | 3     |
| `descriptions.description:"integral Hodge" AND descriptions.description:abelian`                           | 16    |
| `descriptions.description:"Hodge" AND descriptions.description:"products of elliptic curves"`              | 4     |
| `descriptions.description:"Hodge classes" AND descriptions.description:"elliptic curves" AND ...:integral` | 0     |
| `descriptions.description:"integral Hodge" AND descriptions.description:codimension`                       | 9     |

The DataCite arXiv index is visibly incomplete for 2026 (it did not return arXiv:2602.13435, which
OpenAlex and the web search found); it is a supplement, not a substitute for arXiv's own search.

Zenodo (`q=`, 25 most recent per query):

| Query                                                | Total |
| ---------------------------------------------------- | ----- |
| `"integral Hodge" AND elliptic`                      | 8     |
| `"integral Hodge"`                                   | 45    |
| `"Hodge classes" AND "elliptic curves" AND integral` | 6     |
| `"products of elliptic curves" AND algebraic`        | 5     |

For `"integral Hodge"` only the 25 most recent (back to 2026-08-03) were listed; older records
were covered by the 2026-12-02 web passes only.

zbMATH Open: `ti:"integral Hodge" & py:2025-2026` (4), `any:"integral Hodge" & any:"elliptic" &
py:2025-2026` (1).

Semantic Scholar keyword search (2025–2026): one attempt, HTTP 429; not obtained.

Web discovery queries (general search tool; titles and snippets only):

- W9 `integral Hodge conjecture products of elliptic curves codimension four OR "every degree" algebraic 2026` (extended mode)
- W10 `arXiv 2026 "integral Hodge" "elliptic curves" self-product E^n divisors generate integral Hodge classes all codimensions`
- W11 `"integral Hodge" "products of elliptic curves" codimension 4 OR "nine elliptic curves" OR "eight singleton" preprint agent`
- W12 `aiXiv OR viXra OR "AI-generated" preprint integral Hodge conjecture elliptic curves products 2026`

No result met the discriminator beyond the closest sources already recorded (Liu, rStation 136).
W12 returned no aiXiv or viXra hit on the topic; it surfaced reports on OpenAI's rational Hodge
release for CM abelian varieties (rational coefficients; catalog 032 was characterised in the audit
above as rational).

### Coverage statement

**Searched and found nothing** (licenses the scoped negatives for C1–C3): the OpenAlex citing sets
of Beckmann–de Gaay Fortman, Engel–de Gaay Fortman–Schreieder and Totaro; OpenAlex full-text
mentions of Grabowski; the Liu forward set (empty in OpenAlex and DataCite); the OpenAlex,
DataCite, Zenodo and zbMATH Open queries above; the rStation `hodge_conjecture` list through paper
213 as of 2026-12-03.

**Could not access** (licenses nothing; open gaps):

- arXiv search interface and API: HTTP 429 on every attempt (nine API calls, eight of them with
  backoff, and two search-page fetches). New arXiv listings not yet indexed by OpenAlex or DataCite (typically the
  last days to weeks) are uncovered. Re-run the ten arXiv queries of 2026-12-02 before release.
- MathSciNet: NOT COVERED. Google Scholar: NOT COVERED.
- Semantic Scholar: the Engel–de Gaay Fortman–Schreieder count and the keyword search returned
  HTTP 429 on every attempt (eight tries with backoff over about twelve minutes, 14:09–14:21
  MST, plus one direct call); not obtained. The three-graph requirement for that seed is
  therefore met by two graphs only (OpenAlex 29, Crossref not indexed), as on 2026-12-02.
- Other agent-preprint venues: aiXiv and viXra reached only through web search W12, no native
  search; rStation problems other than `hodge_conjecture` not screened.
- Theses beyond Grabowski: no dedicated thesis search (ProQuest, DART-Europe, HAL theses) was run.
- Forward citations of rStation 136: the service reports a `citations` field (0 on 2026-11-19 in
  the audit above); no graph indexes it.

### Closing checklist

No earlier verdict is reversed. N1 and N2 remain accurate for what they state; if C1 and C2 enter
the merged paper, N1 and N2 become narrower than the paper's theorems and the draft rows replace
them. Surfaces carrying or about to carry this text: the claim ledger (not edited; draft rows in
`notes/C1324/audit-codim4-ledger-draft.md`), the manuscript introduction (not edited; papers/
untouched), the paper README (carries no novelty sentence), the public summary repository and the
Zenodo deposit title (both state the codimension-two-and-three or at-most-seven scope; stale after
the merge; not edited here), `papers/papers-index.md` and `papers/papers-planning.md` (not
inspected).

### Rerun of the arXiv queries (2026-12-03, 14:41 to 15:10 MST)

Endpoint `https://export.arxiv.org/api/query` (`sortBy=submittedDate`, descending, `max_results=50`,
plain generic User-Agent). Spacing 6 s between queries at first, then 25 s after the first
slowdown; backoff 30 to 60 s, at most three retries per query. The run was stopped on instruction
after sustained refusal, so only five of the twenty planned queries were attempted and three
returned data. Raw responses and the request log are in the session scratchpad (not durable).

Returned data (HTTP 200):

| Query (`search_query=`)                                              | Time (MST) | Hits |
| -------------------------------------------------------------------- | ---------- | ---- |
| `abs:"integral Hodge conjecture" AND abs:"abelian varieties"`        | 14:46      | 8    |
| `abs:"integral Hodge" AND abs:elliptic`                              | 14:47      | 3    |
| `abs:"Hodge classes" AND abs:"products of elliptic curves"`          | 14:50      | 0    |

Refused (HTTP 429 or 503 on the first attempt and on all three retries): `abs:"integral Hodge" AND
abs:"elliptic curves"` (14:41 to 15:02) and `abs:"integral Hodge" AND abs:isogenous` (14:51 to
15:06). A seventh attempt, `abs:"integral" AND abs:"algebraic cycles" AND abs:"product of elliptic
curves"`, was refused twice (15:08, 15:09) before the run was stopped.

Not run (no request sent): `abs:"divided powers" AND abs:"abelian varieties"`, `abs:"integral Tate
conjecture" AND abs:elliptic`, the codimension-two and Lefschetz queries of 2026-12-02, the new
queries (`"integral Hodge conjecture" AND (elliptic OR "abelian variet*")` for 2024-2026;
`"integral Hodge" AND "product of elliptic curves"`; `"integral Hodge" AND (codimension OR
"one-cycles") AND abelian`), and all author queries (Beckmann, de Gaay Fortman, Engel, Schreieder,
Grabowski, Liu; 2025-2026).

Hits in the 2025-2026 window, all `abstract/metadata only` (arXiv API abstract and version date):

- arXiv:2507.15704v4 (2026-12-01), Engel, de Gaay Fortman, Schreieder: already recorded at
  `partial` (record 23 above).
- arXiv:2509.06707v1 (2025-09-08), Milne, integral Tate for abelian varieties: already recorded
  (record 11).
- arXiv:2607.20954v1 (2026-07-23), new excluded minors for the matroid class M_3: curve classes
  on very general principally polarized abelian varieties at the prime 3. Dismissed: curve classes,
  not elliptic products, no codimension-four statement.
- arXiv:2605.26407v1 (2026-05-26), refined index obstructions for Brauer classes: new
  counterexamples to the integral Hodge conjecture, illustrated on abelian varieties. Dismissed:
  counterexamples, not positive results for products of elliptic curves.
- arXiv:2401.06577v3 (2025-11-04), abelian varieties with no power isogenous to a Jacobian: title
  only, off topic.

All other hits are pre-2025 and already in the 2026-12-02 record (2202.05230, 2212.03046,
2211.04061, 2211.02710, and two unrelated titles).

Verdict. Nothing changes the addendum's conclusions: no pre-emption of C1, C2 or C3 was found.
The strength of this negative is unchanged, not increased. Of the arXiv gap, three of the ten
2026-12-02 queries were reproduced (identical counts 8, 3, 0 to the earlier run, which also
returned all-years totals), the other seven and every new and author query remain unrun, and the
gap statement above ("Re-run the ten arXiv queries ... before release") stays open. Another
attempt should be spaced well apart from this one, since the endpoint refused four to five
consecutive requests spaced 25 to 60 s apart.
