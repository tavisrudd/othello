# Claim, proof, and novelty ledger

Status of this ledger: v1 draft (C1318). It is the single home of every
novelty statement for this paper (`notes/literature-audit-conventions.md`,
"Novelty text has one home"). The novelty rows N1 to N6 below are merged from
the accepted audit `notes/C1314/literature-audit-paper-a.md` (its proposed rows
A1 to A6, renamed here because this ledger already uses A-numbers for claims).
The manuscript quotes the "Permissible sentence" of each novelty row verbatim
and carries no other novelty text.

Review verdicts are those of the internal referee pass
`notes/C1311/report--fable-review.org` ("Correctness, theorem by theorem" and
the addendum): *verified*, *verified at reading level*, *plausible with
gaps*, *not reviewed*. The statements and proofs of record are those of
`notes/C1311/report--fable-followup.org`, section "Paper A statements and
proofs of record" (anchor `paper-a`, commit 092fc71cc). There has been no
external referee and no Lean formalization.

Version plan. In v1 a claim may rest on an existing certificate, cited as an
external verification artifact and labelled computer-assisted. In v2 every
proof of record is structural, and computations are cross-checks, worked
examples and sanity tests. "Depends on computation" says whether the claim
would be unproved today without the certificate.

## Summary

| ID  | Label                        | Claim in brief                                                          | Review verdict                      | Depends on computation | v1 manuscript location |
|-----|------------------------------|-------------------------------------------------------------------------|-------------------------------------|------------------------|------------------------|
| A1  | `thm:main`                   | Codimension and dimension two, three; all degrees to seven repeats      | verified                            | no                     | Sections 1 to 5        |
| A2  | `lem:class-formula`          | Projected class is transversal determinants over the covolume           | verified                            | no                     | Section 2              |
| A3  | `lem:balancing`              | Row scaling makes the projected class primitive                         | verified                            | no                     | Section 3              |
| A4  | `lem:free-row`               | One free row covers the four-slot space and a six-slot kernel           | verified (two cases)                | no                     | Section 4              |
| A5  | `lem:separation`             | Three probes per slot generate the six-slot lattice                     | verified, tested                    | no                     | Section 4              |
| A6  | `prop:kunneth-reduction`     | Reduction to singleton blocks of one isogeny class                      | verified given Imai                 | no                     | Section 2              |
| A7  | `lem:cm-slots`               | One CM class: divisor products generate, unequal conductors             | verified                            | no                     | Section 5              |
| A8  | `thm:three-leaf`             | Divisor products generate locally iff the hull has at most three leaves | verified at reading level           | no                     | Section 7              |
| A9  | `prop:four-branch`           | Four branches: quotient of order p to the least depth                   | verified at reading level           | no                     | Section 7              |
| A10 | `thm:depth-gap`              | Depth gaps give an algebraic basis at one prime, every dimension        | verified                            | no                     | Section 7              |
| A11 | `cor:unbounded-order`        | Cyclic quotient of order at least p^e at a fixed prime                  | verified                            | no                     | Section 7              |
| A12 | `prop:eightfold-families`    | Two binary octet families: quotient of order 2^max(0,N-2)               | verified as computer-assisted       | yes                    | Appendix A             |
| A13 | `prop:eight-separation`      | Eight slots: contraction kernels separate for p at least five           | verified at reading level           | no                     | Appendix A             |
| A14 | `lem:correspondence-closure` | Correspondences in the divisor ring preserve the divisor ring           | verified (pushforward case)         | no                     | Section 8              |
| A15 | `cor:kernels`                | Graphs, projectors, Fourier, divided powers lie in the divisor ring     | not reviewed line by line           | no                     | Section 8              |
| A16 | `rem:cubic-bridge`           | Six-axis pencil: powers of J(X) and of X (demoted to a closing remark)  | internal read only                  | no                     | Coda                   |
| A18 | `thm:four-curve-powers`      | All powers of a product of four curves; exponent D^min(n_i)             | proved; Section 6 cold read       | no                     | Sections 1 and 6       |
| O1  | `prob:eight-slots`           | Eight singleton slots in one non-CM class                               | open                                | n/a                    | Section 10             |
| O2  | `conj:association`           | Integral association conjecture                                         | open                                | n/a                    | Section 10             |
| O4  | `prob:piecewise-linear`      | Elementary divisors piecewise linear in the hull's edge lengths         | open                                | n/a                    | Section 10             |

Section numbers are those of the v1 build and are not stable identifiers; the
labels are.

## Changes made by the v1 draft (C1318)

- **Title.** "The Integral Hodge Conjecture in Codimensions Two and Three for
  Products of Elliptic Curves" (user decision).
- **A4, A5 written in the compressed form.** `lem:free-row` is stated for
  arbitrary fixed rows and an arbitrary free slot; `lem:separation` uses all
  six free slots, and its contradiction is the statement that a multilinear
  map of rank at most one in each variable has image in a line (proved in the
  text by a density argument). The count 3645 is dropped.
- **A2 in intrinsic form.** The manuscript states the class formula as
  `pi[Y] = ± alpha(v) / covol N(v)` with `N(v) = sum v_i ⊗ L_i`, the
  determinant and covolume taken in one basis; the Hodge lattice is described
  as the lattice of invariant multilinear forms integral on the test lattices.
  All coordinates in the manuscript are values of forms at words. The source
  reports use tensor coordinates; the two differ by the slotwise unimodular
  pairing, which exchanges the letters x and y. Consequence: in
  `prop:apartment` the slots are ordered by *increasing* a_i - b_i, and in the
  tripod the letter x is the deep vector. `ex:trivalent` is stated in form
  coordinates: H = <F/2, F/4 + G/2>, P = <F/2, G>, pi[Y] = ±(-F/4 + G/2); this
  is the report's <32U, 16U+32V>, <32U, 64V>, -16U+32V divided by 64.
- **A7.** `lem:leading-words` is stated as two parts (triangularity; leading
  words multiply) and shared by A7 and A8; the ballot count is a displayed
  formula, not a lemma.
- **A10.** The selector count uses only an injection, written without the
  greedy completeness argument: the data (c_j, sigma_j) give distinct
  selectors and are counted by plane trees.
- **A11.** Stated with the lower bound p^e only; the exact exponent is not
  claimed (unreviewed addition in the source).
- **A12, A13** moved to an examples appendix; nothing in the main chain cites
  them. A12 is the only computer-assisted statement of v1.
- **A14, A15.** One lemma and one corollary; Pontryagin product is handled by
  the addition map directly.
- **A16, A17 demoted.** `thm:six-axis-powers`, `prop:cubic-transfer` and
  `cor:six-axis-cubic-powers` are replaced by the single remark
  `rem:cubic-bridge` in an unnumbered coda, stated with its two hypotheses and
  the two imported results of the companion paper, with no priority sentence.
  `sections/08-six-axis-bridge.tex` is deleted.
- **A18 added** (statement supplied by the C1311 owner during drafting; see
  the row).
- **Round 2 (cold referee report).** Minor comments addressed: right
  multiplication in `rem:row-scaling`; the contraction of `thm:depth-gap`
  Step 1 written in coordinates with the case r = 1; groupings, merge maps
  and the proved kernel inclusions defined before the outline of
  `prop:four-type-smith`; the verification material described as an archived
  supplement; the introduction's account of earlier work made
  self-contained (hypotheses of each prior result and the scope of the
  search stated in the text; the novelty sentences are still rows N1 to N7
  verbatim, and the manuscript no longer mentions the ledger); the coda
  split into the conditional `rem:cubic-bridge` and the application
  `rem:cubic-application`. `lem:class-formula` now states its hypotheses;
  `lem:free-row`(2) states the equality of the two descriptions of W.
- **CM abelian varieties** (C1 to C8, O3): moved to a separate note; see the
  last section of this file. `sections/09-cm-abelian-varieties.tex` is left
  in place and is no longer an input of the manuscript.
- **Dropped.** The scaffold's `prob:glued-sources` is replaced by
  `rem:glued-sources` and one scope sentence in the introduction.

## Reconciliation with the canonical table (`report--fable-followup.org#paper-a`)

| Canonical row                             | Manuscript                                                                   | Discrepancy                                                                                                                                    |
|-------------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| Codimensions and dimensions two and three | `thm:main`(1)                                                                | none                                                                                                                                           |
| All degrees through seven factors         | `thm:main`(2), with unrestricted CM multiplicities and the eight-slot caveat | none                                                                                                                                           |
| Three-leaf criterion                      | `thm:three-leaf`, stated for lattices over Z_p; `rem:unramified`             | the "locally split slots" generality over an unramified extension is a remark, used only in the coda                                           |
| Fixed-prime cyclic quotients              | `thm:depth-gap`, `cor:unbounded-order`                                       | lower bound only; the sharper eventual exponent is not stated                                                                                  |
| Kernels in the divisor ring               | `lem:correspondence-closure`, `cor:kernels`                                  | the reformulation by arbitrary isogenous sources appears only as `rem:glued-sources` for [Y] itself                                            |
| Six-axis pencil                           | `rem:cubic-bridge`                                                           | a remark with hypotheses, not a theorem; the degree-five axis route to the minimal class is not mentioned                                      |
| Four-curve all-powers theorem             | `thm:four-curve-powers`, `prop:four-type-smith`                              | included (canonical table: optional); proved in full with `lem:merge-kernel`; the formula for v_p(D) by pendant length is not stated |

## Novelty rows (merged from the C1314 audit)

Search depth for all rows: `notes/C1314/literature-audit-paper-a.md`, run
2026-12-02: two full texts (the later Liu record; rStation 136 v2), partial
reads of the refereed neighbours, three-graph forward closure on Beckmann–de
Gaay Fortman, proxy closure on Grabowski, arXiv and zbMATH Open queries, the
rStation list screen. MathSciNet and Google Scholar NOT COVERED. Liu is cited
by the Zenodo creation dates (2026-08-03 and 2026-09-05).

Wording note: the audit's sentences for rows A2 to A4 refer to "row A1";
below that cross-reference is replaced by "the same search" or dropped, so
that the sentence can be quoted in a manuscript. No other word is changed.

### N1 (audit row A1) — `thm:main`(1)

- Verdict: partially anticipated; the general statement not found within
  audited scope.
- Permissible sentence: "To our knowledge, and within a literature search
  recorded on 2 December 2026 that did not cover MathSciNet, the integral
  Hodge conjecture in codimension two and three was previously known on
  products of elliptic curves only for at most three factors [Grabowski;
  Beckmann–de Gaay Fortman], and, in the unrefereed preprints [Liu] and
  [rStation 136], for self-powers and for products whose isogenous factors
  share an endomorphism ring (CM) or are isomorphic (non-CM). The general
  question is posed as Question 5.3 of [rStation 136]; the dimension-two and
  dimension-three statements follow from the codimension statements by the
  integral Fourier duality of [Beckmann–de Gaay Fortman]."

### N2 (audit row A2) — `thm:main`(2), at most seven factors

- Verdict: partially anticipated.
- Permissible sentence: "For at most three factors this is known [Grabowski;
  Beckmann–de Gaay Fortman]. For four to seven factors we are not aware,
  within the same search, of an earlier proof outside the special products
  treated in [Liu] and [rStation 136]."

### N3 (audit row A3) — `thm:three-leaf`

- Verdict: not found within audited scope; two data points anticipated.
- Permissible sentence: "We did not find a criterion of this kind in the
  sources searched. The one-vertex case is Theorem 3.1 of [rStation 136] and,
  for self-powers, [Liu]; a four-leaf failure at the prime three is
  Proposition 5.1 of [rStation 136]."

### N4 (audit row A4) — `cor:unbounded-order`

- Verdict: not found within audited scope.
- Permissible sentence: "The only earlier instance known to us of an
  algebraic integral Hodge class on an elliptic product lying outside the
  divisor ring is the index-three class of [rStation 136, Propositions
  5.1–5.2]; we found no statement about indecomposable classes of higher
  degree or of unbounded order in the sources searched."

### N5 (audit row A5) — `lem:correspondence-closure`

- Verdict: not found as stated; partially anticipated with other
  coefficients or for a larger ring. No novelty sentence.
- Permissible sentence: "The rational analogue for abelian varieties is due
  to Milne [Corollary 5.5]; for the ring of all algebraic classes on products
  of Jacobians, closure under divided powers is [Beckmann–de Gaay Fortman,
  Theorem 1.1]. We include a proof of the integral divisor-ring statement,
  for which we did not locate a reference."

### N6 (audit row A6) — `rem:cubic-bridge`

- Verdict: not found within audited scope; thinnest scope of the audit. No
  priority sentence in v1.
- Permissible sentence (positioning only): "For a very general cubic
  threefold the minimal curve class on the intermediate Jacobian is not
  algebraic [Engel–de Gaay Fortman–Schreieder, Theorem 1.3]; the pencil
  studied here lies in the opposite regime."

### N7 — scope relative to Question 5.3 (from `report--fable-followup.org#paper-a`)

- Not a novelty claim; a scope sentence that must not be strengthened.
- Permissible sentence: "Question 5.3 of [rStation 136] asks about every
  codimension and allows as sources all abelian varieties isogenous to the
  target. Theorem [main], Theorem [four curves] and Corollary [no split
  source] each address a specified part of that question, and the question as
  a whole remains open."

### N8 — arbitrary multiplicities in a quartet (A18)

Liu's Theorem 1.1 covers self-powers of one curve. Theorem 3.1 of rStation
136 covers products under its common-order and within-class isomorphism
hypotheses, and its Propositions 5.1–5.2 treat one index-three quartet.
Theorem 1.2 allows any separate multiplicities of four arbitrary curves and
computes the divisor-quotient exponent in the non-CM isogenous case.

Source and coverage: the Theorem 1.2 addendum in the C1314 audit. This is
a comparison of theorem statements; no priority claim is licensed.

### Claims with no novelty row

The manuscript makes no separate novelty statement about `lem:balancing`,
`lem:principal-minors` and `lem:cm-slots` taken separately.

### Surfaces carrying this text

| Surface                                                     | State after C1318                                              |
|-------------------------------------------------------------|----------------------------------------------------------------|
| `sections/01-introduction.tex` ("Relation to earlier work") | quotes N1 to N4 and N7                                         |
| `sections/07-correspondence-closure.tex` (`rem:milne`)      | quotes N5                                                      |
| `sections/11-open-problems.tex` (`rem:cubic-bridge`)        | quotes N6                                                      |
| `README.md`                                                 | carries no novelty sentence; points here                       |
| `literature-audit.md`                                       | points to the C1314 audit                                      |
| `papers/papers-index.md`, `papers/papers-planning.md`       | not inspected, not edited (outside the allowed paths of C1318) |
| `notes/C1311/report--fable-review.org` ("Looks new")        | not edited (Codex-owned); looser than N1 to N4                 |

## Rows

The "Novelty" entries inside the rows below record the internal referee's
spot check made before the C1314 audit. The novelty rows N1 to N7 above
supersede them and are the only text the manuscript may quote.

Paths are relative to the repository root. SHA-256 values are those recorded
in the adjacent `.sha256` manifests on 2026-12-02.

### A1 `thm:main`

- Statement. On a product of complex elliptic curves every integral Hodge
  class of codimension two or three, and of dimension two or three, is
  algebraic; all degrees when no non-CM isogeny class occurs more than seven
  times.
- Proof source. `notes/C1311/report--free-row-generation.org` (codimension
  three and assembly); `notes/C1311/report--grassmannian-normalization.org`
  `#four` (codimension two).
- Review. Codimension three: verified step by step. Codimension two and its
  inputs: verified. Consolidated manuscript proof: written in v1 (Sections 2
  to 5); it awaits the manuscript referee.
- v1 proof route. Structural: rows A2 to A7 in sequence.
- v2 target route. Same four-lemma chain, with all six free slots in A5.
  Lean target: A3 first (pure linear algebra over a valuation ring).
- Computational supplement. None load-bearing. Worked examples:
  `notes/C1311/free-row-generation.gp` with
  `notes/C1311/free-row-generation.json`
  (`b44482a52173bff8767c418215a012bbebc66df23824d1f4607d21b1be2d8395`),
  three sextets, six binary rank jobs; `notes/C1311/quartet-transfer.gp` with
  `notes/C1311/quartet-transfer.json`
  (`9680712d89980e258c6d32d24a69a9759581136fffbb44693c4f89eb87ea90c7`).
- Novelty. Referee spot check: "looks new" for codimension two on arbitrary
  elliptic products, for codimension three, and for all degrees through seven
  non-CM repeats. Known parts: divisors (Lefschetz); one-cycles and the
  exchange of codimension and dimension (Beckmann–de Gaay Fortman); abelian
  threefolds (Grabowski). Claimed earlier in unrefereed preprints: self-powers
  and isomorphic factors (Liu; rStation 136). Formally new part, if the audit
  confirms: codimension two and three with at least four factors, and the
  middle degrees on six and seven factors. The Fourier audit found no proof
  in its sources or screened citing titles and "does not establish absolute
  priority".
- Open gaps. External referee; MathSciNet pass (audit coverage statement).

### A2 `lem:class-formula`

- Statement. The multilinear component of the class of the connected image of
  a multiplicity plane is the vector of transversal determinants divided by
  the covolume of the full column lattice.
- Proof source. `notes/C1311/report--grassmannian-normalization.org`
  `#balancing`; `notes/C1311/report--free-row-generation.org` `#realization`;
  `notes/C1311/report--quartet-surface-transfer.org` `#surface`.
- Review. Verified. Largest residual risk named by the referee: every machine
  check of this normalization shared one code lineage.
- v1 proof route. Structural.
- v2 target route. Same; state once which of H^1 and H_1 carries the rows.
- Computational supplement. Independent Plücker-vector replay
  `notes/C1311/balancing-independent.gp` with
  `notes/C1311/balancing-independent.json`
  (`203698439c6731d4dead6aae3ac97cddca2ce5d2aea621ee4913486a1d82f2a2`),
  recorded in `notes/C1311/report--fable-followup.org` `#normalization`. It
  postdates the referee pass and has not been reviewed.
- Novelty. Not claimed separately.
- Open gaps. Independent review of the Plücker replay.

### A3 `lem:balancing` and `lem:principal-minors`

- Statement. Independent rational row scalings make the projected class
  primitive on the fixed product; a matrix with integral principal minors is
  diagonally conjugate to an integral matrix.
- Proof source. `notes/C1311/report--grassmannian-normalization.org`
  `#balancing`.
- Review. Verified.
- v1 proof route. Structural (minimum-mean-cycle argument).
- v2 target route. Same; no compression found by the referee.
- Computational supplement. The examples of A1 exercise it.
- Novelty. Referee: "new in this setting"; kin to weight splitting in valuated
  matroid intersection (Murota, abstract read only). Not audited.
- Open gaps. Literature check on the matrix lemma.

### A4 `lem:free-row`

- Statement. With all rows but one fixed, the class is linear in the free row;
  every primitive vector of the saturated image is algebraic; onto the
  four-slot space for rows (1,0), (0,1), (1,1); onto the rank-three kernel for
  five Veronese rows.
- Proof source. `notes/C1311/report--grassmannian-normalization.org` `#four`;
  `notes/C1311/report--free-row-generation.org` `#realization`. Unified form:
  `notes/C1311/report--fable-review.org` `#compress-main`.
- Review. Both cases verified. The unified statement (the referee's
  proposal) is written out in v1 and has not been reviewed in that form.
- v1 proof route. Structural, two cases as in the reports.
- v2 target route. One statement for arbitrary fixed rows; Veronese rows only
  to identify the image with an evaluation kernel.
- Computational supplement. As A1.
- Novelty. Part of A1.
- Open gaps. Manuscript referee read of the unified statement.

### A5 `lem:separation` and `thm:six-slots`

- Statement. Kernels from three probe directions per slot span the rank-five
  six-slot lattice at every prime; hence every class there is algebraic.
- Proof source. `notes/C1311/report--free-row-generation.org` `#separation`.
- Review. Verified, and tested independently on nine random sextets (index
  one each time; scratch only, not committed).
- v1 proof route. Structural, with all six free slots (the v2 target route
  below, reached in v1); the final contradiction is a new written argument
  (rank at most one in each variable implies image in a line).
- v2 target route. All six free slots: constant ratios, one-line
  contradiction.
- Computational supplement. Three sextets in
  `notes/C1311/free-row-generation.json`, final index one in each.
- Novelty. Part of A1.
- Open gaps. Manuscript referee read of Step 3 of the separation proof. The
  two distinctness hypotheses are stated separately after `thm:six-slots`.

### A6 `prop:kunneth-reduction`

- Statement. Blocks have at most 2 min(r, n-r) singletons; Hodge groups and
  integral invariants factor over isogeny classes.
- Proof source. `notes/C1311/report--free-row-generation.org` `#products`.
- Review. Verified given Imai's product theorem, which was read in part.
- v1 and v2 proof route. Structural, with the citation.
- Computational supplement. None.
- Novelty. Standard.
- Open gaps. Full bibliographic data and a full read of Imai.

### A7 `lem:cm-slots` and `lem:leading-words`

- Statement. For one CM isogeny class divisor products generate in every
  degree, including unequal conductors and ramified primes.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org` `#cm`.
- Review. Verified.
- v1 proof route. Structural, as in the report.
- v2 target route. The shared unit-leading-word and ballot-parse lemma
  (`report--fable-review.org` `#compress-leading`), one page serving A7, A8
  and the split case of C4.
- Computational supplement. None.
- Novelty. Referee: unequal CM conductors "looks new"; equal CM orders claimed
  earlier by Liu and rStation 136.
- Open gaps. None; the shared lemma is `lem:leading-words` in v1.

### A8 `thm:three-leaf` with `prop:apartment`

- Statement. Under a local direct sum of slots, divisor products generate in
  every degree on every power exactly when the hull in the Bruhat–Tits tree
  has at most three leaves.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#apartment`, `#tree`.
- Review. Verified at reading level; necessity argument checked.
- v1 proof route. Structural.
- v2 target route. Shared leading-word lemma.
- Computational supplement. `notes/C1311/quartet-transfer.json` for the
  trivalent example.
- Novelty. Referee: "looks new". Self-power case (one vertex) claimed earlier
  by Liu and rStation 136.
- Open gaps. Audit.

### A9 `prop:four-branch`, `ex:trivalent`

- Statement. Four distinct first edges at depths d_i give quotient
  O/p^(min d_i); explicit example at two with quotient of order two.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#four-branches`.
- Review. Verified at reading level (as the exact distinct-branch quotient).
- v1 and v2 proof route. Structural.
- Computational supplement. `notes/C1311/quartet-transfer.json`.
- Novelty. An index-three four-curve example and its algebraicity are in
  rStation 136, Propositions 5.1–5.2.
- Open gaps. None beyond the audit.

### A10 `thm:depth-gap`, A11 `cor:unbounded-order`

- Statement. Depth gaps exceeding the total contact give a basis of algebraic
  classes at one prime on every support; the middle quotient by lower-degree
  products is cyclic of order at least p^e.
- Proof source. `notes/C1311/report--octet-depth.org` `#gaps`.
- Review. Verified, including the cyclic quotient. The exact exponent
  ("eventually s + a_2") is plausible with gaps and is not claimed; the report
  has since added a row expansion that no reviewer has checked.
- v1 proof route. Structural.
- v2 target route. Selector count by an injection from plane trees only
  (`report--fable-review.org` `#compress-selectors`).
- Computational supplement. Ten-factor control inside
  `notes/C1311/octet-depth.json`; selector count against Catalan numbers
  through twelve slots (referee scratch, not committed).
- Novelty. Referee: "looks new; the phenomenon has no counterpart in the
  sources checked".
- Open gaps. Exact exponent; audit.

### A12 `prop:eightfold-families`

- Statement. For two explicit families of eight lattices at depth N at the
  prime two, every integral Hodge class is algebraic and the middle quotient
  is cyclic of order 2^max(0,N-2).
- Proof source. `notes/C1311/report--octet-depth.org` `#theorem`,
  `#mechanism`.
- Review. Verified as a computer-assisted statement. The congruence
  neighbourhoods are plausible with gaps and are not claimed.
- v1 proof route. Certificate-backed: `notes/C1311/octet-depth.gp` with
  `notes/C1311/octet-depth.json`
  (`1d48e5f12b3f054e104a2221a51abe50e19aa19a3869b014dda7db3786469f6d`),
  manifest `notes/C1311/octet-depth.sha256`. Size: fourteen generators per
  family, all 379 even partitions of eight slots, 262 binary rank jobs.
- v2 target route. Split the certificate: algebraicity needs only the
  full-support ranks (smaller supports fall under A1). The slope in N is
  structural (order of vanishing). The intercept N-2 has no derivation;
  candidate: a piecewise-linear function of the hull's edge lengths.
- Depends on computation. Yes.
- Novelty. Not claimed separately.
- Open gaps. Derive the intercept. The statement is in the examples appendix
  in v1.

### A13 `prop:eight-separation`

- Statement. For p at least five the two-free-slot contraction kernels span
  the reduction of the rank-fourteen lattice.
- Proof source. `notes/C1311/report--octet-depth.org` `#separation`.
- Review. Verified at reading level.
- v1 and v2 proof route. Structural (Sauer's lemma, interpolation at five
  marks).
- Computational supplement. None.
- Open gaps. Primes two and three; realization of the kernels by cycles.

### A14 `lem:correspondence-closure`, A15 `cor:kernels`, `cor:no-split-source`

- Statement. Any class in the divisor ring of a product of two products of
  curves acts on divisor rings; graphs, Künneth projectors and, on elliptic
  products, Fourier transforms and divided powers are such classes.
- Proof source. `notes/C1311/report--fable-research.org` `#octets`;
  `notes/C1311/report--fourier-priority-audit.org` `#operations`; unified
  form `notes/C1311/report--fable-review.org` `#compress-closure`.
- Review. Pushforward lemma: verified. Divided-power and Fourier deductions:
  read by the referee, not checked line by line. One reformulation ("every
  projected class is a sum of glued-source pushforwards") is plausible with
  gaps and is not claimed.
- v1 proof route. Structural.
- v2 target route. One lemma and one table of kernels.
- Computational supplement. The quartet example (covering degree four).
- Novelty. Referee: "I know of no reference for the integral lemma; it is
  short enough to be folklore. I ran no search for it." Present as a lemma
  with the comparison to Milne's rational theorem.
- Open gaps. Search for the lemma; verify the Milne statement.

### A16 `rem:cubic-bridge` (formerly `thm:six-axis-powers`, A17 `prop:cubic-transfer`, `cor:six-axis-cubic-powers`)

- Statement. On the six-axis pencil divisor products generate the integral
  Hodge ring of every power of J(X); given an algebraic minimal class and
  algebraicity on powers of J, every integral Hodge class on every power of a
  smooth cubic threefold is algebraic.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#six-axis`, `#cubic-powers`; `notes/C1311/report--fourier-priority-audit.org`
  `#bridge`.
- Review. **Not reviewed** by the internal referee beyond the replay of the
  control. The Fourier audit records an excerpt-based internal read and a
  check of Voisin's Theorems 1.6–1.7 against the primary source (partial).
- v1 proof route. Structural, flagged unreviewed; imports the gluing packet
  and minimal-class theorem of the six-axis companion and Voisin's theorems.
- v2 target route. Same, after an independent review.
- Computational supplement. Degree-four control on J(X):
  `notes/C1311/hodge-lattice.gp` with `notes/C1311/hodge-lattice.json`
  (`1bafafb4bb19220ecd4ddc5a44daa70f9aa0c73bce1b16d18cd129522ebcce53`); fifty
  unit Smith factors. Smaller equivalent: ranks modulo two and three only.
- Novelty. Not assessed.
- v1 disposition. Demoted to the closing remark `rem:cubic-bridge`, with
  hypotheses (algebraic minimal class; algebraicity on all powers of J) and
  the two imported results of the companion paper stated; no theorem, no
  priority sentence (novelty row N6).
- Open gaps. Independent external review.

### A18 `thm:four-curve-powers`, `prop:four-type-smith`, `rem:four-types-local`

- Statement. For four complex elliptic curves and all multiplicities n_i,
  every integral Hodge class on the product of the E_i^{n_i} is algebraic and
  is an integral combination of classes of abelian subvarieties; divisors
  generate unless the four curves form one non-CM isogeny class; in that case
  one abelian surface Y in E_1 x ... x E_4 together with divisors generates,
  H_4/P_4 is cyclic of order D, and the quotient by the divisor subring has
  exponent exactly D^{min n_i}. Local proposition: for at most four homothety
  types of slot lattices, the Smith factors of matching products in the
  saturated invariants are 1, delta, ..., delta^h with multiplicity
  prod d(n_c, k_c) over admissible tuples.
- Proof source. `notes/C1311/report--four-type-powers.org` (commit
  0b7f2cf8e).
- Proof source. Also `notes/C1311/report--four-type-powers.org` at commit
  b42d88f19 (normalized exchange formula, tree-adapted noncrossing basis,
  merge bijection, simultaneous-basis induction) and the independent review
  `notes/C1320/report--four-five-type-review.org`, sections "The kernel
  equality on bracket products" and "The passage from symmetric variables
  back to labelled slots".
- Review. **Proved; independently reviewed at report level** (C1320 verdict:
  verified, at every prime, with exhaustive small-case checks at p = 2, 3).
  The cold referee's item 6 (`notes/C1318/cold-referee-report.md`), the
  missing equality `ker(mu | P_g) = [u,z] P_{g^-}`, is closed by
  `lem:merge-kernel`. The manuscript-level referee read of the rewritten
  section and the literature audit are open.
- v1 proof route. Structural and complete in the manuscript:
  `lem:straightening` (Plücker exchange between primitive brackets with
  coefficients p^e, e >= 0, from the four-point condition for an order
  adapted to the tree; noncrossing matching products are a basis of P);
  `lem:merge-kernel` (kernel of the merge map on H by polynomial
  divisibility, on P by the basis of noncrossing matchings with no pair
  inside a group, on which the merge is a coordinate projection);
  `prop:four-type-smith` in three steps (one group per type by the
  cross-ratio pencil; induction separating one slot, carrying simultaneous
  bases of H_g and P_g with the exponent delta^j; ballot-path count); then
  the deduction of `thm:four-curve-powers`.
- v2 target route. Same.
- Fallback. `sections/05a-four-curve-powers-fallback.tex` (proposition for
  proved and computed cases plus conjectures) is kept, not an input, and is
  no longer needed.
- Computational supplement. `notes/C1311/four-type-powers.gp` with
  `notes/C1311/four-type-powers.json` (cross-check on a duplicated binary
  quartet and a duplicated ternary star).
  Further cross-checks, not cited by the manuscript: the C1320 bundle
  `notes/C1320/merge-kernel-equality.gp` (kernel equality on small cases at
  p = 2, 3) and its independent Smith calculations for several
  multiplicities.
- Depends on computation. No.
- Main-chain dependence. None: `thm:main` does not use it. It uses
  `cor:four-slots`, `lem:cm-slots`, `thm:three-leaf` and
  `prop:kunneth-reduction`.
- Novelty. Not audited; no sentence authorized.
- Open gaps. Manuscript-level referee read; audit; the formula for v_p(D) by shortest
  pendant length (quartet report, anchor `local`) is not reproduced.

### O1, O2, O4

- O1 `prob:eight-slots`: first open block; primes two and three open for
  separation.
- O2 `conj:association`: `notes/C1311/report--fable-review.org`
  `#why-programme`; stated in the manuscript in its first form only (the
  "equivalently, modulo p" clause of the source is omitted because the
  equivalence is not proved in the reports); holds for m at most three;
  implies all degrees.
- O4 `prob:piecewise-linear`: same source; consistent with A9, A11, A12 and
  A18.

## Moved to a separate note (not part of Paper A)

By user decision the content-threshold material for abelian varieties with
complex multiplication (C1313, `sections/09-cm-abelian-varieties.tex`) becomes
a separate note. The section file is left in place, untouched, and is not an
input of the manuscript. Its ledger rows are kept below only so that the
record moves intact; they authorize nothing in Paper A. Paper A keeps the
elliptic CM lemma with unequal conductors (`lem:cm-slots`, row A7).

Rows moved: C1 `prop:permanent-point`, C2 `prop:local-content`, C3
`rem:content-not-factorial`, C4 `thm:quartic-cm`, C5 `thm:sextic-cm`, C6
`lem:unramified-real`, C7 `prop:sextic-powers`, C8 `cor:zeta7`, O3
`conj:cm-threshold`.

#### C1 `prop:permanent-point`, C2 `prop:local-content`, C3 `rem:content-not-factorial`

- Statement. Products of g divisors span the content of the permanent form of
  the real field; p divides the content exactly when some ramification index
  above p is at least p; the content divides the product of the e! and equals
  the stated bound when every e is below 2p.
- **Correction recorded by C1313.** The conjectured exact formula
  "content = product of (p-part of e!)^f" is **false** for e at least 2p
  (x^5 + 2 at p = 2: valuation two against three). Only the statement above
  is proved.
- Proof source. `notes/C1313/report--trace-ideal-threshold.org` `#derivation`,
  `#real-multiplication`, `#local-content`.
- Review. Not reviewed by any independent pass.
- v1 proof route. Structural (hand derivation; the Pfaffian normalization is
  marked routine in the source).
- v2 target route. The local content lemma as written.
- Computational supplement. `notes/C1313/trace-ideal.gp` with
  `notes/C1313/trace-ideal.json`
  (`b171cc53965b88de08d6175365be8bfafa37556f9d072c3eabd79820553dcca7`);
  `notes/C1313/closeout.gp` with `notes/C1313/closeout.json`
  (`bc45a571c6f9530a7b232f72a573b5c592e878ed79298efcfa8ad332d193997c`);
  `notes/C1313/rm-fourfold.gp` with `notes/C1313/rm-fourfold.json`
  (`aa0b5387f410ae4cc103a14f8199f772cc549e6fda27552d11709b325600c38c`).
  Fourteen sextic fields, a list of quartic fields, Eisenstein models.
- Novelty. Quick check only (delegated; partial reads): the quadratic
  intersection form is known (Bauer–Bornträger; Birkenhake–Lange through
  it); no predecessor located for the content of the permanent form "at this
  depth". MathSciNet not covered. No claim authorized.
- Open gaps. Exact valuation for e at least 2p; independent review; audit.

#### C4 `thm:quartic-cm`, `ex:zeta5`

- Statement. Simple CM abelian surfaces with maximal order: divisor products
  generate codimension two and three on all powers after inverting two, and
  integrally when the real discriminant is odd; exactly twice the point class
  when it is even.
- Proof source. `notes/C1311/report--quartic-cm-surfaces.org`.
- Review. Not covered by the verified part of the referee pass.
- v1 proof route. Certificate-backed in one step (totally ramified quartic
  completions): `notes/C1311/cyclotomic-surface.gp` with
  `notes/C1311/cyclotomic-surface.json`
  (`a8a3285482b4712c4646b5c3df2d842a055da7f0f877c905befdbc2b108134f2`). Size:
  two graded integer Smith calculations, matrices 256 by 48 and 4096 by 960,
  ranks 36 and 400, eleven binary rank jobs. All other steps structural.
- v2 target route. Dimension of the matching ideal in k[u_i]/(u_i^4), or a
  Gröbner basis over Z with leading coefficients ±1. The referee's naive
  leading-term attempt fails (28 of 36 monomials); open for all r.
- Depends on computation. Yes.
- Novelty. The Fourier audit "makes no priority judgment" for this theorem.
- Open gaps. Structural proof of the rank; real ramified two in higher
  Künneth blocks; audit.

#### C5 `thm:sextic-cm`, C6 `lem:unramified-real`

- Statement. Hodge group, point class and codimension-two index on a simple
  sextic CM threefold; divisor generation in all degrees at primes unramified
  in the real cubic field.
- Proof source. `notes/C1313/report--trace-ideal-threshold.org`
  `#hodge-group`, `#derivation`, `#all-powers`.
- Review. Not reviewed. C6 imports the quadratic-slot lemma (A7) and was not
  re-derived in the source.
- v1 proof route. Structural, flagged unreviewed.
- v2 target route. Same, with C6 written out.
- Computational supplement. As C1 to C3.
- Open gaps. Item 4 of the theorem (divided powers) needs a precise
  statement; independent review.

#### C7 `prop:sextic-powers`, C8 `cor:zeta7`

- Statement. Computed cokernels on powers for fourteen sextic fields; for the
  Jacobian of y^2 = x^7 - 1 divisor products generate codimension two and
  three on all powers, and the integral Hodge conjecture holds in every
  degree on J and J x J.
- Proof source. `notes/C1313/report--trace-ideal-threshold.org` `#results`,
  `#all-powers`, `#zeta7`.
- Review. Not reviewed.
- v1 proof route. Certificate-backed: `notes/C1313/trace-ideal.json`,
  `notes/C1313/trace-ideal-four-factor.json`
  (`606aeba7c0f2d0d8ca825f05461db649c1cce665557bc7edeae812d9da649619`),
  `notes/C1313/modular-ranks.gp` with `notes/C1313/modular-ranks.json`
  (`3c6a3c9ac1181ea434942333c7ff39ea6abf30d803cdb5a67ab2c851072662b1`),
  manifest `notes/C1313/trace-ideal.sha256`. Size: exact Smith forms on
  fourteen Künneth profiles per field; ranks modulo primes for two profiles
  of Hodge rank 846 and 1860 on three fields.
- v2 target route. Residue-algebra matching bases at odd ramified primes; the
  local Hermitian-module computation at two; an explanation of min(t,2).
- Depends on computation. Yes. No second implementation of the
  exterior-algebra code exists.
- Open gaps. As listed; `notes/C1313/modular-ranks.*` were untracked in git
  when this ledger was written and must be committed by their owning task
  before v1 cites them.

#### O3 `conj:cm-threshold`

- `notes/C1313/report--trace-ideal-threshold.org` `#all-g`; proved in top
  degree.
