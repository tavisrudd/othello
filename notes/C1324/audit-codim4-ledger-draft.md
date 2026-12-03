# C1324 draft ledger rows — codimension four and the nine-repetition theorem

**Status**: draft only; not applied to
`papers/elliptic-integral-hodge/claim-proof-novelty-ledger.md`. Row labels N10 to N12 are
provisional; the coordinator assigns the final labels when merging (merge plan step 3).

**Source of the verdicts**: `notes/C1314/literature-audit-paper-a.md`, § "Addendum (C1324,
2026-12-03): codimension four and the nine-repetition theorem". That addendum extends the
2026-12-02 search recorded for N1 and N2; the sentences below rest on both.

**Search depth for all three rows**: the C1314 audit of 2026-12-02 (two full texts, partial reads of
the refereed neighbours, three-graph forward closure on Beckmann–de Gaay Fortman, proxy closure on
Grabowski, arXiv and zbMATH Open queries, rStation list screen) plus the C1324 addendum of
2026-12-03 (three-graph recount on Beckmann–de Gaay Fortman, OpenAlex recount and screen of the
Engel–de Gaay Fortman–Schreieder and Totaro citing sets, Liu forward closure, OpenAlex, DataCite,
Zenodo and zbMATH Open queries restricted to 2025–2026, partial read of Engel–de Gaay
Fortman–Schreieder v4, rStation `hodge_conjecture` re-screen through paper 213). The arXiv search
interface and API refused automated access (HTTP 429) on 2026-12-03 and were replaced by OpenAlex
and DataCite. MathSciNet and Google Scholar NOT COVERED.

## Consequences for existing rows

- N1 and N2 are superseded in scope, not contradicted. If the merged paper states the codimension-
  four and nine-repetition theorems, N1's sentence ("codimension two and three") and N2's sentence
  ("four to seven factors") become narrower than the paper's theorems and should be replaced by
  N10 and N11 rather than kept beside them.
- N7 stands verbatim: Question 5.3 of [rStation 136] as a whole remains open (codimension five and
  higher on products with a non-CM isogeny class repeated ten or more times).
- N9's last sentence ("codimension two or three, and of dimension two or three") must be widened to
  "at most four" only if C1320's (T3) generation-by-abelian-subvarieties statement is carried into
  the merged paper with proof; this audit makes no claim about that.

## N10 (draft) — codimension and dimension four on arbitrary elliptic products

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

## N11 (draft) — every degree under the nine-repetition hypothesis

- Claim: the integral Hodge conjecture holds in every degree on every product of complex elliptic
  curves in which no non-CM isogeny class occurs more than nine times; in particular on every
  product of at most nine elliptic curves.
- Evidence: as N10 (C1320 review, (T2)).
- Verdict: partially anticipated; not found within the stated coverage beyond the cases below.
- Permissible sentence: "For at most three factors this is known [Grabowski; Beckmann–de Gaay
  Fortman]. For four to nine factors, and for products with more factors under the stated
  hypothesis on non-CM isogeny classes, we are not aware, within the same searches, of an earlier
  proof outside the special products treated in [Liu] and [rStation 136]."

## N12 (draft) — five-class products over Z[1/2]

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

## Surfaces that will repeat these rows

| Surface                                                                 | Action at merge                                     |
|-------------------------------------------------------------------------|-----------------------------------------------------|
| `papers/elliptic-integral-hodge/claim-proof-novelty-ledger.md`          | add N10 to N12; mark N1 and N2 superseded           |
| manuscript introduction ("Relation to earlier work")                    | quote N10 and N11 in place of N1 and N2             |
| `papers/elliptic-integral-hodge/README.md`                              | carries no novelty sentence; check                  |
| public math-papers summary repository (states "at most seven" bound)    | stale after merge; update from N11 or flag to owner |
| Zenodo deposit metadata of Paper A (title says codimensions two, three) | update at next release                              |
| `papers/papers-index.md`, `papers/papers-planning.md`                   | not inspected                                       |
