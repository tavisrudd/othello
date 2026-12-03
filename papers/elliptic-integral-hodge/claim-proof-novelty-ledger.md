# Claim, proof, and novelty ledger

Status of this ledger: v1 draft (C1318), updated for v2 (C1324). It is the single home of every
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

| ID  | Label                        | Claim in brief                                                          | Review verdict                     | Depends on computation | v1 manuscript location |
|-----|------------------------------|-------------------------------------------------------------------------|------------------------------------|------------------------|------------------------|
| A1  | `thm:main`                   | Codimension and dimension at most four; all degrees to nine repeats     | verified (to 3); A25 for four      | no                     | Sections 1, 5 and 8    |
| A2  | `lem:class-formula`          | Projected class is transversal determinants over the covolume           | verified                           | no                     | Section 2              |
| A3  | `lem:balancing`              | Row scaling makes the projected class primitive                         | verified                           | no                     | Section 3              |
| A4  | `lem:free-row`               | One free row covers the four-slot space and a six-slot kernel           | verified (two cases)               | no                     | Section 4              |
| A5  | `lem:separation`             | Three probes per slot generate the six-slot lattice                     | verified, tested                   | no                     | Section 4              |
| A6  | `prop:kunneth-reduction`     | Reduction to singleton blocks of one isogeny class                      | verified given Imai                | no                     | Section 2              |
| A7  | `lem:cm-slots`               | One CM class: divisor products generate, unequal conductors             | verified                           | no                     | Section 5              |
| A8  | `thm:three-leaf`             | Divisor products generate locally iff the hull has at most three leaves | verified at reading level          | no                     | Section 7              |
| A9  | `prop:four-branch` (v1)      | Four branches: quotient of order p to the least depth (v2: in A20)      | verified at reading level          | no                     | Section 7              |
| A10 | `thm:depth-gap`              | Depth gaps give an algebraic basis at one prime, every dimension        | verified                           | no                     | Section 7              |
| A11 | `cor:unbounded-order`        | Cyclic quotient of order at least p^e at a fixed prime                  | verified                           | no                     | Section 7              |
| A12 | `prop:eightfold-families`    | Two binary octet families: quotient of order 2^max(0,N-2)               | verified as computer-assisted      | yes                    | Appendix A             |
| A13 | `prop:eight-separation`      | Eight slots: contraction kernels separate for p at least five           | verified at reading level          | no                     | Appendix A             |
| A14 | `lem:correspondence-closure` | Correspondences in the divisor ring preserve the divisor ring           | verified (pushforward case)        | no                     | Section 8              |
| A15 | `cor:kernels`                | Graphs, projectors, Fourier, divided powers lie in the divisor ring     | not reviewed line by line          | no                     | Section 8              |
| A16 | `rem:cubic-bridge`           | Six-axis pencil: powers of J(X) and of X (demoted to a closing remark)  | internal read only                 | no                     | Coda                   |
| A18 | `thm:four-curve-powers`      | All powers of a product of four curves; exponent D^min(n_i)             | proved; Section 6 cold read        | no                     | Sections 1 and 6       |
| A19 | `prop:abelian-generation`    | Covered classes are integral combinations of abelian-subvariety classes | proved; not yet cold-read          | no                     | Sections 5 and 8       |
| A20 | `prop:four-index`            | Four-slot quotient is p to the least distance from a vertex to the hull | proved; checked; not yet cold-read | no                     | Sections 1, 6 and 7    |
| A21 | `rem:alpha-expansion`        | Permanent expansion of alpha; alpha(v) in P for integral v              | proved; checked k=2,3,4            | no                     | Section 8              |
| A23 | `prop:mixed-local`           | Local conditions mixed prime by prime give IHC and abelian generation   | proved; not yet cold-read          | no                     | Section 7              |
| A24 | `prop:exact-order`           | Exact order p^(d_1-a) of the fixed-prime cyclic quotient                | proved; checked; not yet cold-read | no                     | Section 7              |
| A25 | `thm:eight-slots`            | Eight slots: H = Pi + A; codimension four                               | established; exposition gaps       | no                     | Section 8              |
| A26 | `lem:veronese-values`        | Twisted-cubic forms: Vandermonde values, content at least min W         | established; exposition gaps       | no                     | Section 8              |
| A27 | `lem:five-pin`               | Five-pin evaluation: rank 8, kernel 6 is one linear family              | established; exposition gaps       | no                     | Section 8              |
| A28 | `lem:tree-inequality`        | Four-sets cost at least triples; exchange and swap lemmas               | established; exposition gaps       | no                     | Section 8              |
| A29 | `prop:pinned-generation`     | Exact pins give A_p = H_p; demand at most p+1; all p at least 5         | established; exposition gaps       | no                     | Section 8              |
| A30 | `lem:four-equal`             | Four equal lattices: 2H in Pi                                           | established; exposition gaps       | no                     | Section 8              |
| A31 | `lem:triple-hub`             | Three equal lattices and two separated slots: Pi = H, p not 3           | established; exposition gaps       | no                     | Section 8              |
| A32 | `lem:double-fork`            | Double fork at two: Pi = H by a rank-twelve evaluation                  | established; exposition gaps       | no                     | Section 8              |
| A33 | `prop:octet-local`           | Local generation at every prime; case analysis at two and three         | established; exposition gaps       | no                     | Section 8              |
| O1  | `prob:eight-slots` (v1, v2)  | Eight singleton slots in one non-CM class (solved: A25)                 | solved                             | n/a                    | removed                |
| O5  | `prob:ten-slots`             | Ten singleton slots in one non-CM class; codimension five               | open                               | n/a                    | Section 11             |
| O2  | `conj:association`           | Integral association conjecture                                         | open                               | n/a                    | Section 10             |
| O4  | `prob:piecewise-linear`      | Elementary divisors piecewise linear in the hull's edge lengths         | open                               | n/a                    | Section 10             |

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
- **CM abelian varieties** (C1 to C8, O3): transferred to the [ramification note and its claim ledger](../cm-divisor-threshold/claim-proof-novelty-ledger.md). The elliptic CM lemma remains here.
- **Dropped.** The scaffold's `prob:glued-sources` is replaced by
  `rem:glued-sources` and one scope sentence in the introduction.

## Changes made by v1.1 (C1318, exposition only)

Source record: `notes/C1318/report--ej-tt-source-check.org`; findings from
`notes/C1318/report--ej-tt-paper-a.org` (A1, A2, A3, B8). No theorem
statement and no novelty or scope sentence changed; N1 to N8 stand.

- **O2, naming of `conj:association` (A1).** The incorrect sentence pairing
  rows with test vectors in P^1 is replaced by the definition of association
  (Dolgachev–Ortland, Ch. III §1) and a proof in the text that associated
  configurations give the same line, alpha(v') = (-1)^m c^2 alpha(v)
  (Laplace expansion plus Cauchy–Binet).
- **New `rem:six-points` (A2).** For m = 3, alpha(v) = l(t(v)) with l a
  rational isomorphism (proved from `rem:balanced-words` and
  `thm:six-slots`); the quotient is the double cover t5^2 = F4 of P^4
  (Dolgachev–Ortland, Ch. I Ex. 3 and Ch. III Ex. 4, read at full text); the
  lines form a family of dimension exactly four, and a rational point with
  F4 < 0, e.g. (-2,-2,-2,1,1), gives a rational line that does not arise.
  The introduction and `rem:why-two-three` now say "exactly" for m = 2, 3;
  m >= 4 keeps "at most" (no proof of generic finiteness).
- **`ex:trivalent` (A3, row A9).** The sixteen word coordinates of F, G and
  alpha(v) are printed, with the integrality condition giving H and the
  primitive brackets giving P. The example is now proved in the text; the
  "Trusted execution" row of the evidence table lists only the binary ranks.
- **`lem:principal-minors` (B8, row A3).** One sentence places the potentials
  as a max-plus subeigenvector for the maximum cycle mean, citing Butkovič's
  book (content read in the author's January 2010 draft; published text not
  read, so no theorem numbers). Karp and Cuninghame-Green are not cited (not
  accessed).
- **Skipped.** A4 (the formula for D) is v2.

## Changes made by v2 (C1324)

Sources: `notes/C1324/report--v2-preparation.org` (B1, B2, B3, B6),
`notes/C1324/report--canonical-proofs.org` (proposals P1 and P3), and
`notes/C1323/report--exact-depth-gap-order.org` (exact order). N1 to N8 are
unchanged; N7 stands verbatim. The only new manuscript scope sentence is
N9.

- **A19 (B2).** New `subsec:abelian-generation` with `lem:abelian-span` and
  `prop:abelian-generation`; new `rem:question-five-three` after
  `rem:glued-sources` (quotes N9); one pointer sentence in the
  introduction ("Further results"), with no novelty wording.
- **A20 (B1 with P1).** `prop:four-branch` is replaced by
  `prop:four-index` (any four lattices; the star is the special case), proved
  by the new `lem:pruning` (P is a function of the tree metric; leaf
  retraction; the surjection of H/P onto (Z/p^r)^(rank H - 1)) instead of the
  coordinate computation of v1 and the two normal forms of the B1 draft.
  New `rem:four-index-degrees`; `thm:four-curve-powers`(3) states D
  explicitly; one proof sentence in Section 6 and a sentence on delta.
- **A8 (P3 and P1).** `thm:three-leaf`: (3) implies (1) now shows that the
  products over noncrossing matchings in the tripod order have distinct unit
  leading words (no ballot count, no Clebsch–Gordan rule); (2) implies (3) is
  `lem:pruning`(3) with r = 1. The statement is unchanged.
- **A21 (B3).** New `rem:alpha-expansion` after `ex:closure-sharp`.
- **A23 (B6).** New subsection with `prop:mixed-local`; the sentence after
  `prob:eight-slots` now cites it.
- **A24 (exact order).** New `prop:exact-order` after `rem:why-depth`; the
  last sentences of `rem:why-depth` and the comment after
  `prob:piecewise-linear` are updated. The general pendant-length law is
  false (C1323, six-leaf sextet) and is not stated.
- **Not adopted.** Canonical proposals P2 (balancing in general form; the
  block version is not written out or cold-read) and P4 (the duality
  picture; the classical names are not consulted) are not used, nor are P5
  to P8. The thin-set sentence of B4 is not added (Serre not consulted).
- **Verification.** New self-contained checks
  `verification/checks/four-lattice-index.gp`, `exact-order.gp`,
  `alpha-expansion.gp` with outputs and SHA-256 entries; documented in
  `verification/README.md` and in the cross-check table of Section 9.

## Changes made by the codimension-four merge (C1324, 2026-12-03)

Author decision and steer: `notes/C1324/index.org` ("Merge plan", "Author
steer"). The codimension-four theorem of C1320 is written into this paper as
one linear proof; restructuring and a companion split are deferred.

- **Title.** "The Integral Hodge Conjecture in Codimension at Most Four for
  Products of Elliptic Curves" (was "in Codimensions Two and Three").
- **A1.** `thm:main`(1) is now codimension and dimension at most four, (2)
  at most nine repetitions. The cases up to six singleton slots keep their
  proof and verdict; the eight-slot case is A25.
- **A25 to A33.** New `sections/06a-eight-slots.tex` (Section 8,
  `sec:eight-slots`): `thm:eight-slots`, `lem:eight-local`,
  `lem:veronese-values`, `lem:five-pin`, `lem:tree-inequality`,
  `lem:exchange`, `prop:pinned-generation`, `lem:demand`,
  `cor:large-primes`, `lem:singleton-swap`, `lem:four-equal`,
  `lem:triple-hub`, `lem:double-fork`, `prop:octet-local`,
  `rem:eight-fourfolds`, `rem:ten-slots`.
- **A19.** `prop:abelian-generation` extended to codimension and dimension
  at most four and to nine repetitions: property (G) for eight slots is
  `thm:eight-slots`. N9 is quoted unchanged in `rem:question-five-three`.
- **A23.** `prop:mixed-local` now concerns classes occurring at least ten
  times.
- **A12.** `prop:eightfold-families`: algebraicity is now a case of
  `thm:main`(2); the quotient by lower products remains computer-assisted.
- **O1, O2, O5.** `prob:eight-slots` is solved and removed;
  `conj:association` holds for m at most 4; new `prob:ten-slots`.
- **Cold-read fixes** (`notes/C1324/cold-referee-report.md`):
  `lem:pruning`(3) is stated for even n (odd n: both lattices are zero);
  the opening of Section 7 no longer says that every class there is
  algebraic; Section 10 names the certificate of Proposition A.1
  (`verification/octet/octet-depth.json`) and the all-versions DOI
  10.5281/zenodo.24770027.
- **Verification.** New `verification/eight-slots/` (program, replay script,
  certificate, SHA-256 manifest), a renamed copy of the independent review
  checks `notes/C1320/review-codim4/`; documented in
  `verification/README.md` and in Section 10. Cross-checks only.
- **Novelty.** N10 to N12 added from
  `notes/C1324/audit-codim4-ledger-draft.md`; N1 and N2 are superseded. The
  introduction quotes N10 and N11 in place of N1 and N2; N12 has no
  manuscript surface because its claim is not stated in the paper.
- **Not carried over from C1320.** The deep-ray theorems (independent
  depths, six deep slots), the exponent-two bound, the cyclic-quotient
  bound and the rank-eleven criterion are superseded intermediate results
  and are not in the manuscript. The five-class statement over Z[1/2]
  (review, ej item 2) is not stated.

## Changes made by the second cold-referee revision (C1324, 2026-12-03)

Source: `notes/C1324/cold-referee-report-2.md` (accept after minor
revision); responses in `notes/C1324/response-to-cold-referee-2.md`. No
theorem statement changes. Changed statements:

- **A26 `lem:veronese-values`.** The closing sentence on signs and units is
  corrected: in (2) the unit is a sign times products of `det(y_i, z)` or
  `det(z, y_i)`, so it depends on the y_i. Part (1), used in
  `prop:pinned-generation`, is unchanged.
- **A19 / N9 `rem:question-five-three`.** The last sentence now reads
  "codimension at most four, and of dimension at most four", matching
  `prop:abelian-generation`; N9 below is updated to the same words.
- **`rem:ten-slots`, O5 `prob:ten-slots`.** The rank count for 2m slots
  and m + 1 pins (kernel dimension C_m - 2^(m-1), 26 for m = 5) is now
  stated as proved, by the contraction of `thm:depth-gap` Step 1 with
  r = m and the argument of `lem:five-pin`(1); it was labelled heuristic.
  What stays open is integral: generation of that kernel and the crowded
  configurations at small primes.
- **Proof-only changes (no statement changed).** `prop:pinned-generation`
  Step 3 adds Nakayama and renames the scalar Vandermonde factor to Omega;
  `lem:double-fork` spells out the saturation step; `prop:exact-order` sets
  u_j = 0 when v_p(j - 1) < a and notes that I_S is the only selector of
  size m - 1; `prop:octet-local` gains a case table and `lem:double-fork` a
  figure. The introduction drops the search-provenance paragraph (N10 and
  N11 are still quoted verbatim) and adds one comparison sentence with
  Theorem 3.1 of rStation 136.

## Reconciliation with the canonical table (`report--fable-followup.org#paper-a`)

| Canonical row                             | Manuscript                                                                   | Discrepancy                                                                                                                      |
|-------------------------------------------|------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Codimensions and dimensions two and three | `thm:main`(1)                                                                | none                                                                                                                             |
| All degrees through seven factors         | `thm:main`(2), with unrestricted CM multiplicities and the eight-slot caveat | none                                                                                                                             |
| Three-leaf criterion                      | `thm:three-leaf`, stated for lattices over Z_p; `rem:unramified`             | the "locally split slots" generality over an unramified extension is a remark, used only in the coda                             |
| Fixed-prime cyclic quotients              | `thm:depth-gap`, `cor:unbounded-order`                                       | lower bound in the corollary; v2 adds the exact order on its family (`prop:exact-order`)                                         |
| Kernels in the divisor ring               | `lem:correspondence-closure`, `cor:kernels`                                  | the reformulation by arbitrary isogenous sources appears only as `rem:glued-sources` for [Y] itself                              |
| Six-axis pencil                           | `rem:cubic-bridge`                                                           | a remark with hypotheses, not a theorem; the degree-five axis route to the minimal class is not mentioned                        |
| Four-curve all-powers theorem             | `thm:four-curve-powers`, `prop:four-type-smith`                              | included (canonical table: optional); proved in full with `lem:merge-kernel`; v2 states D by isogeny degrees (`prop:four-index`) |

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

- Superseded by N10 since the codimension-four merge; no longer quoted in
  the manuscript.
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

- Superseded by N11 since the codimension-four merge; no longer quoted in
  the manuscript.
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

### N9 — refined form of Question 5.3 for the covered classes (A19)

- Not a priority claim and not an absence claim; a scope statement relative
  to Question 5.3 of [rStation 136], read at full text (v2, §5, cache file
  `rstation-hodge-136-v2.md`, SHA-256
  `1e594344ea202a50f8f5b591d4a2932606960529309425b77e1e38dd5547469c`,
  re-read 2026-12-03 in C1324). N7 stands unchanged and remains accurate.
- Permissible sentence: "Question 5.3 of [rStation 136] asks, more
  precisely, whether the integral Hodge classes on a product of elliptic
  curves are generated by pushforwards of products of divisors from abelian
  varieties isogenous to the product. For the classes covered by
  Proposition [abelian generation], Theorem [four curves](1) and
  Proposition [mixed local], Remark [glued sources] gives a positive answer:
  each such class is an integral combination of pushforwards, along
  isogenies onto A, of products of divisor classes. This includes every
  integral Hodge class of codimension at most four, and of dimension at
  most four, on every product of complex elliptic curves." (Second
  cold-referee revision: "two or three" replaced by "at most four" in both
  places, following `prop:abelian-generation`; no other word changed.)
- Surfaces: `sections/07-correspondence-closure.tex`
  (`rem:question-five-three`) quotes it. The introduction quotes N7 only.

### N10 to N12 — codimension four and the nine-repetition theorem

Copied verbatim from `notes/C1324/audit-codim4-ledger-draft.md` (rows
drafted there as provisional N10 to N12; verdicts from
`notes/C1314/literature-audit-paper-a.md`, "Addendum (C1324, 2026-12-03):
codimension four and the nine-repetition theorem", commit `4b7784993`).

**Search depth for all three rows**: the C1314 audit of 2026-12-02 (two full texts, partial reads of
the refereed neighbours, three-graph forward closure on Beckmann–de Gaay Fortman, proxy closure on
Grabowski, arXiv and zbMATH Open queries, rStation list screen) plus the C1324 addendum of
2026-12-03 (three-graph recount on Beckmann–de Gaay Fortman, OpenAlex recount and screen of the
Engel–de Gaay Fortman–Schreieder and Totaro citing sets, Liu forward closure, OpenAlex, DataCite,
Zenodo and zbMATH Open queries restricted to 2025–2026, partial read of Engel–de Gaay
Fortman–Schreieder v4, rStation `hodge_conjecture` re-screen through paper 213). The arXiv search
interface and API refused automated access (HTTP 429) on 2026-12-03 and were replaced by OpenAlex
and DataCite. MathSciNet and Google Scholar NOT COVERED.

#### N10 (draft) — codimension and dimension four on arbitrary elliptic products

- Claim: on every product of complex elliptic curves, every integral Hodge class of codimension at
  most four, and of dimension at most four, is algebraic.
- Evidence: `notes/C1320/report--dyadic-octet.org` and the reports it depends on; review
  `notes/C1320/review--codimension-four-fable.org` (commit `9f204c547`); Codex linear proof (merge
  plan step 1, pending).
- Verdict: partially anticipated (special products, and the general question in print); the general
  statement not found within the stated coverage.
- Permissible sentence: "To our knowledge, and within literature searches recorded on 2 and 3
  December 2026 that did not cover MathSciNet, the integral Hodge conjecture in codimension at most
  four was previously known on products of elliptic curves only for at most three factors
  [Grabowski; Beckmann–de Gaay Fortman] and, in the unrefereed preprints [Liu] and [rStation 136],
  for self-powers and for products whose isogenous factors share an endomorphism ring (CM) or are
  isomorphic (non-CM); for codimension two and three on arbitrary products see also [Paper A
  v1.1]. The general question is posed as Question 5.3 of [rStation 136]."
- Wording notes: drop the "[Paper A v1.1]" clause if the merged paper replaces v1.1 under the same
  concept DOI rather than citing it. Do not attribute the dimension-four half to Fourier duality
  unless the merged proof uses it: the C1320 review derives it from the slot count directly.

#### N11 (draft) — every degree under the nine-repetition hypothesis

- Claim: the integral Hodge conjecture holds in every degree on every product of complex elliptic
  curves in which no non-CM isogeny class occurs more than nine times; in particular on every
  product of at most nine elliptic curves.
- Evidence: as N10 (C1320 review, (T2)).
- Verdict: partially anticipated; not found within the stated coverage beyond the cases below.
- Permissible sentence: "For at most three factors this is known [Grabowski; Beckmann–de Gaay
  Fortman]. For four to nine factors, and for products with more factors under the stated
  hypothesis on non-CM isogeny classes, we are not aware, within the same searches, of an earlier
  proof outside the special products treated in [Liu] and [rStation 136]."

#### N12 (draft) — five-class products over Z[1/2]

- Claim: on products E1^a × E2^b × E3^c × E4 × E5 of complex elliptic curves, every integral Hodge
  class becomes algebraic after inverting 2, in every degree.
- Evidence: `notes/C1311/report--five-type-restitution.org` (statement 2: the `Z[1/2]` statement is
  equivalent to algebraicity of the octet block on E1^2 E2^2 E3^2 E4 E5), reviewed in
  `notes/C1320/report--four-five-type-review.org`; the octet block is supplied by the
  codimension-four theorem (`notes/C1320/review--codimension-four-fable.org`, ej item 2, which takes
  the C1311 statement as written).
- Verdict: not found within the stated coverage. No located source states an integral or
  `Z[1/2]` result for products of elliptic curves with five or more distinct isogeny or
  isomorphism types outside the hypotheses of [rStation 136, Theorem 3.1] and [Liu].
- Permissible sentence: "We did not find a statement of this kind, with integral or `Z[1/2]`
  coefficients, in the sources searched; for four curves with arbitrary multiplicities see Theorem
  [four curves], and for products under common-endomorphism or isomorphism hypotheses [rStation
  136, Theorem 3.1]."
- Wording note: the closest `Z[1/2]` statements located are on powers of abelian surfaces and a
  Kummer surface (rStation 169 and 170, abstract/metadata only in C1314); do not cite them as
  anticipation.

Use in the manuscript: the introduction quotes N10 without the "[Paper A
v1.1]" clause, as its wording note directs (the merged paper replaces v1.1
under the same concept DOI), and N11 verbatim. The dimension-four half is
derived from the slot count, not from Fourier duality. N12 is not quoted:
the paper does not state its claim.

### Claims with no novelty row

The manuscript makes no separate novelty statement about `lem:balancing`,
`lem:principal-minors` and `lem:cm-slots` taken separately.

### Surfaces carrying this text

| Surface                                                              | State after C1318                                              |
|----------------------------------------------------------------------|----------------------------------------------------------------|
| `sections/01-introduction.tex` ("Relation to earlier work")          | quotes N10, N11, N3, N4 and N7 (since the merge)               |
| `sections/07-correspondence-closure.tex` (`rem:milne`)               | quotes N5                                                      |
| `sections/07-correspondence-closure.tex` (`rem:question-five-three`) | quotes N9 (v2)                                                 |
| `sections/11-open-problems.tex` (`rem:cubic-bridge`)                 | quotes N6                                                      |
| `README.md`                                                          | carries no novelty sentence; points here                       |
| `literature-audit.md`                                                | points to the C1314 audit                                      |
| `papers/papers-index.md`, `papers/papers-planning.md`                | not inspected, not edited (outside the allowed paths of C1318) |
| `notes/C1311/report--fable-review.org` ("Looks new")                 | not edited (Codex-owned); looser than N1 to N4                 |

## Rows

The "Novelty" entries inside the rows below record the internal referee's
spot check made before the C1314 audit. The novelty rows N1 to N9 above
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
- v1.1. Max-plus pointer added after the proof (Butkovič; see "Changes made
  by v1.1"). Placement only; not a novelty statement and not an input.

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
- v2 proof route (C1324). (3) implies (1): the noncrossing matching products
  in the tripod order have pairwise distinct unit leading words, so they are
  a basis of H (`notes/C1324/report--canonical-proofs.org`, P3, re-derived
  and checked in C1324 against the word-reading argument in the text);
  `prop:apartment` keeps its own proof. (2) implies (3): `lem:pruning`(3)
  with r = 1 (P1). Statement unchanged; changed proof not yet cold-read.
- Open gaps. Audit; cold read of the v2 proof.

### A9 `prop:four-branch`, `ex:trivalent`

- Statement. Four distinct first edges at depths d_i give quotient
  O/p^(min d_i); explicit example at two with quotient of order two.
- Proof source. `notes/C1311/report--integral-hodge-matchings.org`
  `#four-branches`.
- Review. Verified at reading level (as the exact distinct-branch quotient).
- v1 and v2 proof route. Structural.
- Computational supplement. `notes/C1311/quartet-transfer.json`.
- v1.1. `ex:trivalent` prints its sixteen coordinates and derives H and P in
  the text; no longer trusted execution. Coordinates recomputed in PARI/GP
  2.17.3 and consistent with `verification/octet/quartet-transfer.gp`.
- Novelty. An index-three four-curve example and its algebraicity are in
  rStation 136, Propositions 5.1–5.2.
- v2. `prop:four-branch` is removed; its statement is the star case of
  `prop:four-index` (row A20), proved there by `lem:pruning`. `ex:trivalent`
  is unchanged.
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
- v2. The exact exponent on the family of the corollary is now
  `prop:exact-order` (row A24); `cor:unbounded-order` itself is unchanged.
- Open gaps. Audit.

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
- v2. Item (3) states D explicitly from the isogeny degrees (row A20).
- Open gaps. Manuscript-level referee read; audit.

### A19 `prop:abelian-generation`, `lem:abelian-span`, `rem:question-five-three`

- Statement. Every integral Hodge class of codimension or dimension two or
  three on a product A of complex elliptic curves, and every integral Hodge
  class when each non-CM isogeny class occurs at most seven times, is an
  integral combination of classes of abelian subvarieties of A. With
  `rem:glued-sources`, each such class is an integral combination of
  pushforwards along isogenies onto A of products of divisor classes.
- Proof source. `notes/C1318/report--ej-tt-paper-a.org` item B2 (sketch);
  complete proof and step check in `notes/C1324/report--v2-preparation.org`
  section "B2".
- Proof route. Induction on the number of singleton slots:
  pi[Y] = [Y] minus block components on fewer slots; pair components are
  graph classes minus point classes; all products are exterior products on
  disjoint factors. Uses `cor:four-slots`, `thm:six-slots`, `lem:cm-slots`,
  `prop:kunneth-reduction`.
- Review. Internal step check (C1324). Cold read open.
- Depends on computation. No.
- Main-chain dependence. None; `thm:main` does not use it.
- Novelty. See N9 (scope relative to Question 5.3; not a priority claim).

### A20 `prop:four-index`, `lem:pruning`, `rem:four-index-degrees`

- Statement. For four lattices in V_p, H/P is cyclic of order p^rho with
  rho the least distance from a vertex to the hull of the other three. For
  four mutually isogenous non-CM curves, D = prod_p p^(rho_p) with
  rho_p = min_i min_{j,k} v_p(N_ij N_ik / N_jk)/2, N_ij the degree of a
  generator of Hom(E_i, E_j). `lem:pruning`: P is spanned by
  p^((d(M)-c)/2)[M]; retracting a leaf toward the hull of the others keeps P;
  if every slot is at distance at least r >= 1 from the hull of the others,
  H/P maps onto (Z_p/p^r)^(rank H - 1).
- Proof source. B1: `notes/C1311/report--quartet-surface-transfer.org`
  (anchor `local`) and `notes/C1324/report--v2-preparation.org` section
  "B1"; proof route of record: `notes/C1324/report--canonical-proofs.org`
  section "P1" (Lemmas A to C), written out in full in the manuscript.
- Proof route. Lower bound by `lem:pruning`(3); upper bound by retracting
  the nearest leaf onto the hull of the others, where `thm:three-leaf`
  gives P = H, and p^rho H inside the retracted H. No case split between
  the star and the binary hull.
- Review. Internal checks (C1324). Cold read open.
- Computational supplement. `verification/checks/four-lattice-index.gp`
  with `four-lattice-index.json` (SHA-256 in `verification/checks/SHA256SUMS`):
  the trivalent quartet (rho = 1 at 2), the four quotients of order three
  (rho = 1 at 3, index of rStation 136 Proposition 5.1), the ternary star
  (rho = 2 at 3), 3,000 random quartets at 2, 3, 5 with zero mismatches,
  and `lem:pruning`(3) on the 44 random all-leaf sextets at 5 and the
  six-branch star at 5 (Smith factors 25,5,5,5 and 625,25,25,25). Earlier
  cross-check bundle: `notes/C1324/b1/` and `notes/C1324/replay/delta.py`.
- Depends on computation. No.
- Main-chain dependence. None for `thm:main`; `thm:four-curve-powers`(3)
  uses it for the value of D.
- Novelty. None claimed.

### A21 `rem:alpha-expansion`

- Statement. alpha(v)(w) = sum over perfect matchings M of
  sgn(M) per(v_aj v_bj) prod det(w_a, w_b); for integral v, alpha(v) lies in
  the span of matching products of primitive brackets, and
  psi_*(1) = covol N(v) [Y] has multilinear component +-alpha(v).
- Proof source. `notes/C1324/report--v2-preparation.org` section "B3".
- Computational supplement. `verification/checks/alpha-expansion.gp` (60
  random cases, k = 2, 3, 4); earlier `notes/C1324/b34/alpha-identities.gp`.
- Depends on computation. No. Novelty. None claimed.

### A23 `prop:mixed-local`

- Statement. If, for every non-CM isogeny class occurring at least eight
  times and every prime p, the slot lattices satisfy at p one of: at most
  three leaves; at most four homothety classes; the depth-gap hypotheses,
  then every integral Hodge class is algebraic and an integral combination
  of classes of abelian subvarieties.
- Proof source. `notes/C1324/report--v2-preparation.org` section "B6".
- Proof route. Condition (G) checked prime by prime via `thm:three-leaf`,
  `prop:four-type-smith` with `cor:four-slots`, `thm:depth-gap`; then
  `lem:abelian-span`(3).
- Review. Internal step check (C1324). Cold read open.
- Depends on computation. No. Novelty. None claimed.

### A24 `prop:exact-order`

- Statement. For the products of `cor:unbounded-order` (rays (1, i-1),
  depths d_i = i(T+1)+e, e >= 0, 2m >= 4 slots), H/Pi is cyclic of order
  exactly p^(d_1 - a) with a = floor(log_p(2m-1)).
- Proof source. `notes/C1323/report--exact-depth-gap-order.org` sections
  "Exact cyclic order" to "A two-block product realizes the sharp bound"
  (fresh `gpt-6-astra` check recorded there); written out in full and
  re-derived in C1324 (shortened-depth basis with the single tie at slot 1,
  content comparison, two-block witness with distinct residues).
- Computational supplement. `verification/checks/exact-order.gp`
  (2m = 4, 6, 8; 23 cases; zero mismatches); the C1323 certificate
  `notes/C1323/pendant-test.json` is not cited by the manuscript.
- Scope. The general pendant-length law is false (C1323 six-leaf sextet at
  3: order 81 against 27) and is not stated anywhere in the manuscript.
- Depends on computation. No. Novelty. None claimed.

### A25 to A33: the eight-slot theorem (Section 8)

Common to all nine rows.

- Review. Independent Fable review
  `notes/C1320/review--codimension-four-fable.org` (commit `9f204c547`):
  "Established, with fixable gaps of exposition and citation"; no
  mathematical error and no missing case found; each local step re-derived
  by hand, each rank count and the completeness of the case split re-run by
  independent exact computation. The verdict is relative to this paper's
  earlier statements and concerns the C1320 reports, not the manuscript
  text. The manuscript section is a new consolidated write-up that closes
  the review's gaps G1 to G7; it has not yet had a cold read. Two
  manuscript arguments differ from the reviewed reports and are covered by
  the review only in their conclusions: the spanning step of
  `prop:pinned-generation` (a reduction argument in place of an unramified
  choice of continuations and faithful flatness), and the use of
  `lem:triple-hub` for all hub shapes by two successive separated slots (in
  place of the shape-by-shape manipulations of the dyadic report).
- Depends on computation. No. `verification/eight-slots/` holds cross-checks
  on bounded regions of the tree (see `verification/README.md`).
- Novelty. N10 and N11 only.
- Open gaps. Cold read of Section 8 by a fresh reader; external referee.
  The Codex linear-proof report
  (`notes/C1320/report--codimension-four-linear-proof.org`) did not exist
  when the section was written and was not used as a cross-check.

Per row.

- **A25 `thm:eight-slots`, `lem:eight-local`.** Statement: H = Pi + A for
  eight mutually isogenous non-CM curves; every class algebraic. Proof
  source: `notes/C1320/report--dyadic-octet.org` with
  `report--octet-parity-bound.org`, `report--octet-contact-partition.org`
  and `report--five-pin-kernel.org`; review steps 1 to 6 (global reduction).
- **A26 `lem:veronese-values`.** Proof source:
  `notes/C1320/report--independent-octet-depths.org` (contraction, kernel
  coordinates) and `report--octet-contact-partition.org` ("Only two orders
  of a determinant need to be tested"); review step (c). Reuses Step 1 of
  the proof of `thm:depth-gap`.
- **A27 `lem:five-pin`.** Proof source:
  `notes/C1320/report--five-pin-kernel.org`; review step (a). The manuscript
  proves surjectivity of evaluation from `lem:veronese-values`(1) instead of
  the channel count 4+2+2, and uses rational pins only (no approximation
  argument).
- **A28 `lem:tree-inequality`, `lem:exchange`, `lem:singleton-swap`.** Proof
  source: `report--octet-contact-partition.org` ("Partition the tree before
  choosing rational rays") and `report--octet-parity-bound.org` ("Optimal
  exchanges and the prime three", "Dyadic bound and residual
  configuration"); review steps (b), (f), (g).
- **A29 `prop:pinned-generation`, `lem:demand`, `cor:large-primes`.** Proof
  source: `report--octet-parity-bound.org` ("Coefficients of a determinant
  replace free-slot interpolation"); review steps (d), (e). Only the
  zero-excess case is stated.
- **A30 `lem:four-equal`.** Proof source:
  `notes/C1311/report--five-type-restitution.org` (paragraph "A different
  dyadic bound holds universally"); review gap G2, closed by including the
  proof.
- **A31 `lem:triple-hub`.** Proof source: `report--dyadic-octet.org`
  ("Integral operations at a repeated vertex", "The cases with at most one
  free mark away from the hub"); review step (h) and gap G5 (integrality of
  c, stability of Pi under permuting equal slots), closed.
- **A32 `lem:double-fork`.** Proof source: `report--dyadic-octet.org` ("Four
  leaves joined in pairs at two repeated vertices"); review step (i) and gap
  G4 (factorization of every bracket between the two sides), closed. The
  decisive count 9 + 4 - 1 = 12 is written out in the text.
- **A33 `prop:octet-local`.** Proof source: `report--octet-parity-bound.org`
  and `report--dyadic-octet.org` ("A balanced exchange when two red marks
  lie in the same arm"); review steps (e) to (i) and gap G3 (demand five at
  x cannot occur; the lemmas apply to the new optimum; the three placements
  of the two old pins), closed.

### O1, O2, O4, O5

- O1 `prob:eight-slots`: solved by A25 and removed from the manuscript.
- O5 `prob:ten-slots`: first open block since the merge; the six-pin kernel
  has dimension 26 (proved in `rem:ten-slots` by the argument of
  `lem:five-pin`(1)) and is not one linear family; its integral generation
  and crowded vertices at two and three are open.
- O2 since the merge: holds for m at most four (A25).
- O2 `conj:association`: `notes/C1311/report--fable-review.org`
  `#why-programme`; stated in the manuscript in its first form only (the
  "equivalently, modulo p" clause of the source is omitted because the
  equivalence is not proved in the reports); holds for m at most three;
  implies all degrees. v1.1: the naming sentence is corrected (association
  is a duality between configurations of 2m points of P^(m-1)); association
  invariance of the line is proved in the text; `rem:six-points` treats m = 3.
- O4 `prob:piecewise-linear`: same source; consistent with A9, A11, A12 and
  A18.
