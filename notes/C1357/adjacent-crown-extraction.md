# C1357 — adjacent-crown extraction after the pre-emption of ledger row N1

Date: 2026-12-05. Lane: `cubic-threefolds`. Rule: `notes/novelty-extraction-conventions.md`
(one bounded pass). Inputs: `papers/sym5-fano-family/claim-proof-novelty-ledger.md` row N1 and
`papers/sym5-fano-family/literature-audit.md` round 3. Neither file nor the manuscript is edited
here; the N1 wording below is a proposal for Tavis.

## Opening summary

Zero sources were read at full text in this pass; two were read at `partial` depth (records
below). The pre-emption is confined to the plain Griffiths-group half of N1. Two candidate
replacements for N1 clear the cheap gate: a Selmer-only statement, and a combined statement that
keeps the Griffiths half by restricting it to classes defined over Q with Abel–Jacobi image in the
symmetric fifth power. One successor clears the cheap gate (the common Γ(2) ∩ Γ0(3) cover); it is
proposed, not allocated. MathSciNet and Google Scholar remain NOT COVERED (as in round 3), so every
proposed sentence keeps "to our knowledge".

## Source records (this pass)

1. **Shnidman–Sweeting**, *Nonvanishing of modified diagonal classes via semistable reduction*,
   arXiv:2612.00336v1. `partial`, cached pdftotext, key `arXiv:2612.00336`, SHA-256
   `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7`. Read: §1 Theorem C with
   the two following paragraphs (text lines 253–282); §13 opening through the statement of
   Theorem 13.2 (lines 4690–4712); proof of Theorem 13.2, first sentence (line 4811, fields
   L_n = K_n(√d_1, …, √d_n)); reference [23] (= arXiv:2612.00332). Whole-text term scans (counts
   only, not a read): "Selmer" 1 hit (reference [16], Liu, an upper-bound paper), "Bloch" 0,
   "symmetric power/cube"/"Sym" 0 in the mathematical sense (1 hit, a proceedings title), "E^5" or
   "fifth" 0, "question/future/we expect" 1 hit (line 387, a technical expectation about a model).
   Unrefereed.
2. **Shnidman–Sweeting**, *Griffiths non-vanishing in families of triple products of curves*,
   arXiv:2612.00332v1. `partial`, cached pdftotext, key `arXiv:2612.00332`, SHA-256
   `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`. Read in this pass: §1
   Corollary C and the paragraph after it (lines 50–58), Lemma 5.3 with its proof (lines 900–910),
   Example 6.4 (lines 1194–1200). Term scans: "Selmer" 1 hit (reference [20], Liu), "E^5"/"fifth"
   0. Unrefereed.
3. Our manuscript `papers/sym5-fano-family/sym5_fano_family.tex`: statements of
   `thm:family-griffiths` and `thm:generic-griffiths` (lines 118–140), the related-work paragraph
   (lines 184–191) and the projector passage (lines 232–240). Own work; read to fix what we prove.

## Pre-emption boundary

What Theorem C of record 1 proves: for t ∈ Q with (a) some prime q > 2 dividing the numerator of
t, (b) 2-adic image exactly Γ(2) = I + 2Mat_2(Z_2), (c) some prime p ≡ ±5 (mod 12) with
v_p(t − 1) > 0, the curve E: y² = x(x − 1)(x − 1 + t) has dim_Q Gr_1(E³ over Q-bar) ⊗ Q = ∞; the
paper states these conditions hold for 100% of t ∈ Q by height.

What it breaks in N1: the clause "rank at least two … for the Griffiths group … for density one of
the members of a one-parameter family". Read broadly (any power of E, any codimension), the
Griffiths half also falls for Griff³(E⁵): the map Z ↦ Z × {0} × E sends Gr_1(E³) into Griff³(E⁵)
injectively, since intersecting with E³ × E × {0} and pushing forward to E³ recovers Z, and both
operations preserve algebraic equivalence (auditor inference, not in the source).

What it does not touch, from the statements read:

- **Selmer groups.** Record 1 contains no Bloch–Kato Selmer statement; "Selmer" occurs only in a
  reference title (term scan, record 1).
- **Field of definition.** The classes for Theorem C are defined over the growing fields L_n, not
  over Q (line 4811); over Q, Theorem 13.1 gives one class of infinite order.
- **Motive.** The classes are pullbacks of Ceresa cycles of the plane quartics C_t of record 2
  (reference [23] of record 1), whose S4-invariant part of ∧³H¹(C_t) is Sym³H¹(E_t) (record 2,
  Lemma 5.3). Hence they lie in the Sym³h¹ part of h(E³) (auditor inference: the Ceresa cycle with
  the S4-invariant canonical base point is S4-invariant; the step from record 2's curves to record
  1's §13 curves rests on reference [23] being record 2). No product or correspondence from E³
  reaches the Sym⁵h¹ summand of h(E⁵), since Sym⁵H¹ does not occur in H^*(E³) (auditor inference:
  tensor degree at most three in H¹).

What we prove and survives: on the progression 7 + 11155Z, at u = 3/2, at u = 9/5, and for all but
O(H^{3/2} log H) rational u of height ≤ H, two cycles A_u, B_u defined over Q, cut out by the
symmetric fifth projector (manuscript lines 188–190, 232–240), have Abel–Jacobi classes
independent in H¹_f(Q, Sym⁵V_7(E_u)(−2)), and no nontrivial rational combination is algebraically
equivalent to zero on E_u⁵ over Q-bar (`thm:family-griffiths`).

## Adjacent gaps inspected (at most three)

1. Record 2, §1 (lines 53–56): Bloch's conjecture predicts L(Sym³E_u, 2) = 0 for 100% of u;
   no Selmer or rank-two statement is made. Gap: rank two, Selmer or Griffiths, over Q.
2. Record 1, §13 opening (line 4701): the argument extends to number fields with a prime above 3
   of odd residue degree. Gap: classes over Q rather than over the fields L_n.
3. Record 1, Theorem C: only Gr_1(E³), i.e. the Sym³ summand. Gap: higher symmetric powers.

## Candidates (at most six) and cheap discriminators

| #  | Candidate                                                                                      | Discriminator and result                                                                                                                             | Verdict                    |
|----|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|
| C1 | Selmer half: Bloch–Kato Selmer rank ≥ 2 over Q for Sym⁵, density one                            | Term scans of records 1 and 2: no Selmer statement; round 3 arXiv Selmer queries all 0                                                               | passes                     |
| C2 | Combined: two classes over Q, Sym⁵-projected, independent in H¹_f and modulo algebraic equivalence over Q-bar, density one | Record 1 classes live over L_n (line 4811) and in Sym³h¹ (record 2, Lemma 5.3, transferred by inference); Sym⁵H¹ absent from H^*(E³) | passes                     |
| C3 | Plain Griffiths rank ≥ 2 for some power of E, density one                                      | Theorem C plus the product map Z ↦ Z × {0} × E                                                                                                       | fails (pre-empted)         |
| C4 | Plain Griffiths rank ≥ 2 on E_u⁵ for our own family members, no isotypic clause                | Theorem C is stated for the Legendre family with t ∈ Q; line 4701 says the argument extends to other number fields, so it plausibly reaches our curves | rejected: fragile, method-reachable |
| C5 | `thm:zline`: Selmer rank ≥ 2 over Q(√δ(z)) on the X_0(3) line, density one                     | Same scans as C1; round 3 twist queries 0                                                                                                            | passes, but subsumed by C1  |
| C6 | Sym⁵ against Sym³: rank two for Sym³ at density one                                            | We prove nothing for Sym³; record 2 gives rank ≥ 1, Buhler–Schoen–Top rank 2 on a congruence family only                                            | not ours; see successors   |

Top two cheap-tested: C1 and C2. Both pass. C5 needs no priority sentence of its own (round 3 of
the audit reached the same conclusion).

## Proposed replacement for N1 (for Tavis's decision)

Option A (Selmer only; the round 3 audit's proposal, unchanged in substance):

> To our knowledge, no earlier result gives Bloch–Kato Selmer rank at least two over Q for a
> symmetric power of an elliptic curve, for density one of the members of a one-parameter family.
> For Griffiths groups, Shnidman and Sweeting prove that Gr_1(E³ over Q-bar) ⊗ Q is
> infinite-dimensional for 100% of the members of a one-parameter family (arXiv:2612.00336,
> Theorem C).

Option B (combined, correctly bounded; recommended, since it keeps the part of the Griffiths
statement that Theorem C does not reach):

> To our knowledge, no earlier result gives, for density one of the members of a one-parameter
> family of elliptic curves over Q, two cycles defined over Q whose Abel–Jacobi classes are
> independent in the Bloch–Kato Selmer group of a symmetric power of the curve. Here the two cycles
> lie in the symmetric fifth power summand of E⁵ and also remain independent modulo algebraic
> equivalence over Q-bar. Without these restrictions the Griffiths statement is not new:
> Shnidman and Sweeting prove that Gr_1(E³ over Q-bar) ⊗ Q is infinite-dimensional for 100% of
> the members of a one-parameter family (arXiv:2612.00336, Theorem C), and this gives rank at
> least two in Griff³(E⁵) by taking products.

Evidence and depth for either option: round 3 searches plus round 2; records 1 and 2 above at
`partial` depth. The claim that Sym⁵-summand classes are out of reach of Theorem C rests on auditor
inference (the Lemma 5.3 transfer and the representation-theory step), recorded above. MathSciNet
and Google Scholar NOT COVERED; hence "to our knowledge". Surfaces to update if adopted: ledger row
N1; the manuscript related-work paragraph (currently cites record 1, no N1 quotation); README and
portfolio summary (neither repeats N1 per the round 3 checklist).

## Successors (at most two; proposed, not allocated)

1. **Common-cover simultaneous statement** (passes the cheap gate). On the modular curve for
   Γ(2) ∩ Γ0(3), which is genus zero (it is conjugate to Γ0(12); auditor inference), members carry
   both the Legendre structure of Theorem C and our X_0(3) structure. Target: for density one of
   that cover's rational points, infinite-dimensional Gr_1(E³ over Q-bar) and Sym⁵ Selmer rank two
   at once. Open question for the gate: whether Theorem C's prime-divisor conditions (a), (c) and
   our thin-set complement both pull back to density-one sets along the cover. This is the open
   discovery-track lead of 2026-12-05 ("further directions from Astra's reading", item 1); if
   allocated, append its `graduated ->` pointer there. Modest value: an intersection of two
   theorems.
2. **Sym³ rank two over Q at density one** (gap 1, candidate C6): passes the novelty gate against
   the sources read, but no cheap feasibility test exists, since our mechanism produces Sym⁵
   classes from Fano surfaces and has no Sym³ analogue in hand. Not kept.

No allocation was made (the global C-ID maximum was not rechecked because nothing was allocated).
The pre-emption of N1's Griffiths half does not close C1357 itself: the paper's theorems stand,
only the priority row changes.

## Foreign note

C1365 (done) and the companion Griffiths-tower paper (`papers/sym5-griffiths-tower`) concern an
infinite-dimensional Griffiths group in the Sym⁵ summand of E⁵ for a single curve; the Sym³/Sym⁵
boundary above bears on that paper's positioning too. Raised for its owner; not acted on.
