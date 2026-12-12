# C1015 · Private disposition of the pencil referee report

12 December 2026. Packet R reviewed revision
`dba4d55ce209eb9c98406208fd2b2fc88055c81d`.

## Decision

The concurrence implication for a given order-ten one-factorization checks
out over every field. Adopt the referee's one-pair proof in
`notes/2026-08-30-c1015-match9-global-obstruction.md`. The proof now uses
star interpolation, the two possible alternating cycle types and perfect
matching parity. The rooted classification and affine obstruction remain as
separate supporting arguments.

## Disposition of the proof comments

1. **Normalization and quantifiers.** The theorem now fixes the given
   factorization explicitly. The star points are distinct, each transversal
   is determined by its matching, and different matchings give different
   lines. Restricting the degree-nine products to each carrier determines its
   coefficient uniquely for fixed forms, also over finite fields. On a
   transversal the other terms vanish to order at least two at the chosen
   star point, giving (1) without dividing by two. The common point is the
   annihilator of the resulting two-dimensional space of forms over \(K\).
2. **The two cycle types.** In the quotient by the two chosen factor forms,
   the classes alternate within each cycle, and any zero-sum edge puts the
   entire factor in that space. A ten-cycle gives the odd \(5+5\) split.
   For \(4+6\) in characteristic two, every matching meets the six-cycle
   internally and its endpoint classes agree. In other characteristics an
   antipodal chord of the six-cycle puts its factor in the pencil. That
   factor must join the cycles, since the two remaining edges of the
   four-cycle are same-sign diagonals with nonzero sums. The joining edge
   aligns the signs and again gives an odd \(5+5\) split. Once all factors
   lie in the pencil, the three edge sums in any triangle show that its
   carrier forms lie there if two is invertible, contradicting independence.
3. **The earlier affine argument.** The source now identifies the parity
   triples using the complementary six-cycles. Their opposite parts are
   cosets of the affine line direction, and edge labels from one base to the
   other part run through exactly that line. A further collinear triple
   generates all nine labels by affine third points. At infinity the
   characteristic-two criterion gives twelve separate Steiner blocks.
   The frozen characteristic-two closure takes triples over all ten bases.
   The six equations in the earlier three-plane obstruction are counted
   after those incidences are known. The referee's one-plane observation
   also checks out. In odd characteristic the edge \(01\in M_2\) and the
   two lifts through infinity put \(u_\infty,u_0,u_1\) in the plane of
   \(t_0,t_1,t_2\). The three-plane calculation remains useful for its stated
   incidence lemma. Ziegler's field criterion is background for exact
   representations and has been dropped from the pencil proof section.
4. **The rooted argument.** The two Petersen actions in the reviewed
   exposition left the completeness of the \(-2\) eigenspace unstated.
   The rational row sums in (2a) give (2b) directly. The integrality and
   negative-entry arguments now give the quota patterns with an explicit
   lower bound on their sum. The representative counts fix the distinguished
   pair or two-part, since every permutation of the five root edges lifts.
   The exact-cover branching takes all available matchings of a required
   signature and only prunes impossible quotas. The cycle tests, quota
   stabilizers and common-vertex check support the separate rooted result.
   The direct pencil proof requires none of those counts or the uniqueness
   of \(\operatorname{STS}(9)\).

## Verification

Read `~/Downloads/C1015-referee.md` in full and matched its target to
`01-pencil.md` 93–98 and frozen source lines 176–181. The ZIP hash matched
the dispatch record. Its CRC, all five member digests and byte counts,
the recorded Git blob IDs and each source excerpt matched. The original
`sed -n '35,79p' 00-START-HERE.md | python3 -B` replay passed from a
temporary extraction, with the archived output and assertions. Sol checked
the replacement argument and Terra checked the disputed steps of the earlier
route. The packet and original report were preserved.

## Mystery ledger

- The closeout check resolved why the four-cycle can carry an apparently
  independent quotient value. The antipodal chord forces a joining edge
  when two is invertible, and the six-cycle alone forces the result in
  characteristic two. There is no remaining proof gap identified for the
  given ten-carrier implication.
- The directed comparison has returned as `~/Downloads/C1015-comparison.md`
  and awaits a separate disposition. It reports prior coverage in
  characteristic two via Giulietti–Montanucci and an odd-characteristic
  deduction from Blokhuis–Marino–Mazzocca, and advises against a stand-alone
  priority claim. Its counterexample targets the unrestricted ambient
  admissibility asserted in `02-regular.md` 16–23. The
  reported obstruction is failure of an \(\mathbf F_8\) automorphism to extend
  to an infinite imperfect ambient field, distinct from the order-ten
  concurrence implication. The regular application and the nine-point
  extension remain outside this disposition.
