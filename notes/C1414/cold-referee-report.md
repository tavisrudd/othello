# Referee report: "Chordal and Conference Cubics: Reconstruction and a Residual C_2-Torsor"

Manuscript: papers/chordal-conference-reconstruction/chordal_conference_reconstruction.tex
(December 2026 source; README.md and verification/README.md of the same directory). The
source was revised during the read; this report describes the current source, in which
"Verification and trust boundary" is Appendix A, placed after the unnumbered series coda and
before the AI assistance disclosure. Lines up to the Conclusion were unaffected.
Report date: 2026-12-09. Read cold, from the TeX source, in the persona of a referee in
classical algebraic geometry and invariant theory. Line numbers refer to the TeX source.

Independent checks I ran myself are marked **[checked]**; the scripts were throwaway exact
computations (Python, arithmetic mod p) and are described in Section 3.9 so they can be redone.

---

## 1. Summary and contribution

Let G = A_5 act transitively on a six-set Ω (its Sylow 5-subgroups), let A_0 be the
five-dimensional augmentation module over k = F_11 with the standard form Q_0, and let
Π = Sym^3(A_0^*)^G, a pencil. The manuscript studies three special lines of Π:

- the *conference line*, spanned by the "triangle cubic" c_B of the order-six conference
  two-graph fixed by G, with six ordinary nodes at the frame points [1 − 6e_a];
- two *chordal lines*, each spanned by the secant cubic of a G-stable rational normal quartic.

The claimed results are:

1. (Theorem `thm:intrinsic-companion-classification`.) An outer permutation τ ∈ N_{S_6}(G) ∖ G
   induces an involution q_Π of Π, with matrix [[−1, 8], [0, 1]] in the basis (c_B, h); the
   map h ↦ 8^{-1}(q_Π − 1)h carries a normalized chordal generator to a signed conference
   generator, is invertible once a chordal line L is chosen, and is two-to-one if L is
   forgotten. This is packaged as equivalences of three groupoids over every extension K/k,
   and an action-groupoid quotient by an involution "uq".
2. (Lemma `lem:hankel-singular-locus`, Proposition `prop:special-orbit`.) The Jacobian scheme
   of the Hankel cubic over F_11 is the rational normal quartic R; the twelve points of
   R(F_11) are the fixed points of the six Sylow 5-subgroups and form A_5/C_5 → A_5/D_10.
3. (Lemma `lem:two-chordal-lines`.) Exactly two reduced chordal points in P(Π) over the
   closure, extending Pinardin–Zhang's characteristic-zero statement to characteristic 11.
4. (Lemma `lem:six-point-alignment-recognition`.) For a two-graph on six points,
   16·#{aligned 4-sets} = Σ m(xy)^2; hence no aligned 4-set iff S^2 = 5I.
5. (Theorem `thm:conference-saturation`.) For a normalized symmetric conference matrix of
   order n ≡ 2 (mod 4), D_n^∨ is the least over-lattice of Z^n stable under (I+B)/2; the
   mod-2 coefficient algebra is F_4 or F_2 × F_2 according to n mod 8.
6. (Propositions `prop:commutator-heart`, `prop:extension-line`, Theorem
   `thm:global-negation-frobenius`.) At n = 6, D_6^∨/2D_6^∨ is the nonsplit extension of the
   trivial F_4-line by a natural F_4 SL_2(4)-module; B ↦ −B and the outer normalizer act on the
   commutant F_4 by Frobenius.
7. (Proposition `prop:paper-ii-placement`, Corollary `cor:source-by-source-return`.) A cubic
   tensor imported from a companion preprint lands on one chordal line, with printed
   coordinates; "returns" to three companion preprints are tabulated.

The mathematics I could check is correct, with the gaps and misstatements listed in Section 3.
My principal reservation is not correctness but content and presentation: once the definitions
are unwound, the main theorem is a statement about a set of four cubic forms and the group
N × {±1}, and the manuscript does not notice that the invariant pencil is spanned by the
**Segre cubic** and the conference cubic, with the two chordal cubics being the conjugate pair
√5·Σx_ω^3 ± 3·c_B. That one formula contains items 1 and 3 and removes the role of F_11.

---

## 2. Significance and scope

**What is of interest.** The pencil of A_5-invariant cubic threefolds in P(V_5) is a classical
and currently active object (Cheltsov–Tschinkel–Zhang, Pinardin–Zhang). A clean statement that
its special members are tied together by the outer automorphism, and that the six nodes of one
member are the six "axes" seen by the other two, is a pleasant observation. The six-point
counting identity (item 4) is neat: the cancellation in its proof uses n = 6 exactly (the
"−3" term cancels because n − 3 = 3), which explains why six is the boundary case. The proof of
the Ext computation by the (2,3,5) presentation is short and correct.

**What limits the significance.**

(a) *The main theorem is formally thin.* In Definition `def:three-groupoids` a morphism is a
pair (τ, F) with F orthogonal, twisted-equivariant, and carrying the six frame points according
to τ. Six points in general position in P^4 rigidify the projectivity, so F = ±P_τ (the
manuscript says this itself at lines 920–921). Objects of C_ch(K) are the normalized chordal
generators; by Lemma `lem:two-chordal-lines` there are exactly four of them, {±h, ±q_Π h}, all
k-rational. Hence, for every K,

- C_ch(K) is the action groupoid of N × {±1} (order 240) on a four-element set, transitive with
  stabilizer G: it is equivalent to the one-object groupoid BA_5;
- C_conf^L(K) is the same thing with ([B], c, L) in place of h;
- C_conf(K) is N × {±1} acting on the two-element set {±c}: equivalent to BS_5;
- G_met(K) is C_ch(K) with redundant decorations, by definition.

So Theorem `thm:intrinsic-companion-classification` asserts BA_5 ≃ BA_5 ≃ BA_5 and
BS_5 ≃ BA_5 // C_2, and the dependence on K is vacuous. The real content is the bijection
{±h, ±qh} → {±c} × {L, qL} and the matrix of q_Π. A reader should be told this in one
sentence; the groupoid language, the phrase "for every neutral scalar extension", and the
"Cartesian square of torsors" in Theorem `thm:global-negation-frobenius` (whose bottom row
consists of two singletons) dress a finite bijection in heavier clothing than it needs.

(b) *The pencil is not identified.* S_6 acts on A_0 and fixes s = Σ_ω x_ω^3, the Segre cubic.
It is G-invariant and N-invariant, so it spans Π^+ = ker(q_Π − 1). I verified **[checked]**
that over F_11, in the manuscript's own coordinates,

    h = 2·s + 7·c_B = −(5/3)·s − √5·c_B        (√5 = 4 in F_11),

and that for p = 11, 19, 29 the cubics √5·s ± 3·c_B have exactly p + 1 rational singular points
(a rational normal quartic), s has ten and c_B has six. Thus:

- Π = ⟨s⟩ ⊕ ⟨c_B⟩ is the eigen-decomposition of q_Π;
- the chordal lines are ⟨√5·s ± 3·c_B⟩, Galois-conjugate over Q(√5) in characteristic zero;
  this agrees with Pinardin–Zhang (6.4), whose coefficients are (3 ± √5)/2;
- the "scalar 8" of Proposition `prop:outer-pencil-action` is 2√5, and the normalization
  α^2 = 8^2 of Definition `def:metric-chordal-shadow` is α^2 = 20 in every characteristic
  outside {2, 3, 5} in which 5 is a square;
- "h and −q_Π h have the same conference companion" is the statement that they have the same
  c_B-component and opposite s-components.

With this, items 1 and 3 of Section 1 become two lines, the statement holds over
Z[1/30, √5]-algebras, and the reader sees the geometry: a pencil joining the ten-nodal Segre
cubic to a six-nodal cubic, meeting the chordal locus in a conjugate pair. That the Segre
cubic is never mentioned in a paper on this pencil is, to this referee, the largest omission.

(c) *What is special to F_11 is not isolated.* The only place 11 matters is that μ_5 ⊂ F_11
(so the fixed-point scheme Z_5 is split) and that 12 = 11 + 1 (so Z_5 = R(F_11)); 11 is the
least prime ≡ 1 mod 5. Over F_19, say, the pencil statement is unchanged but Z_5 is not split.
The manuscript should say which statements are characteristic-free, which need √5, and which
need μ_5.

(d) *The lattice theorem is elementary and has classical relatives that are not cited.* The
proof of Theorem `thm:conference-saturation` is the two identities φe_0 = h and
φh = h + m e_0. At n = 6 the statement "Z^6 is not stable under the golden multiplication but
D_6^∨ is" is, I believe, the familiar fact from the theory of icosahedral quasilattices that
the primitive six-dimensional lattice is only τ^3-invariant whereas the face- and
body-centred ones (D_6 and D_6^*) are Z[τ]-modules (Elser; Rokhsar–Mermin–Wright;
Levitov–Rhyner; Moody–Patera; cf. Conway–Sloane on icosians). I state this from memory and the
author should verify it, but a "to our knowledge" boundary for the n = 6 case needs this
literature. The mod-eight dichotomy is the splitting of 2 in Q(√(n−1)).

(e) *Dependence on unavailable companions.* Proposition `prop:paper-ii-placement`,
Theorem `thm:intrinsic-companion-classification`(iii) and Corollary
`cor:source-by-source-return` are statements about objects (W, μ_3, "bridge datum", "marking
datum 𝔪", "chart lift", "Petersen labels") defined only in four preprints by the same author
that carry no arXiv number, DOI or URL in the bibliography. A referee cannot evaluate them.
Part (iii) of the main theorem is not a mathematical assertion in the manuscript's own terms.

**Scope.** As a self-contained short note — "the A_5-invariant cubic pencil: Segre, conference
and chordal members and the outer involution", plus the six-point identity and the mod-2
lattice computation as two short sections — the material would be a reasonable contribution to
a journal that publishes classical geometry of small groups or algebraic combinatorics. In its
present form, as a 24-page paper whose headline is a groupoid classification, it is not.

---

## 3. Correctness

### 3.1 Section 2: placement (Proposition `prop:paper-ii-placement`)

- The printed coefficient vector, the matrix U and the identity U(h_M) = 8H are correct with the
  stated convention U(h)(z) = h(Uz), rows of U as the linear forms **[checked]**. The cubic
  h_M = 3^{-1}·h̃_M is invariant under a transitive A_5 ⊂ S_6 acting on the coordinates
  (x_0, …, x_4, −Σx_i) **[checked: stabilizer in S_6 has order 60]**.
- I cannot check that the vector is the image of the companion's μ_3 under the three stated
  operations; that is a trusted execution of the companion's code (see Section 3.8). The
  manuscript's phrase "Here is the complete finite calculation" (line 453) overstates: what is
  printed is the output, not the calculation.
- "the unique binary-quartic projectivity" (line 473–474) is false as stated. The Hankel cubic
  is PGL_2-invariant, so U is unique only up to composition with that three-dimensional group.
- "The direct comparison fails this test and the outer-twisted comparison passes it"
  (lines 429–430) is asserted, not proved, and "outer-twisted multiplicity-one identification"
  is never defined: twisted on which side, by which automorphism, and why is a twist needed if
  A_M ≅ e_5W as G-modules by Schur? I suspect the point is that the companion's G ⊂ PSL_2(11)
  acts on the binary-quartic model through the other class of projective representation; this
  should be said.
- The scalar 8 in U(h_M) = 8H and the scalar 8 in (q_Π − 1)h = 8c_B are different constants
  that happen to coincide; the sentence "the outer-difference coefficient is 8" inside this
  proposition (line 420) anticipates Proposition `prop:outer-pencil-action` and confuses the two.
- Line 396: the idempotent should carry χ_5(g^{-1}); harmless here since χ_5 is real.
- The last two sentences of the proof (lines 493–495) do not belong to this proof: that the
  conference cubic spans a different line is not part of the statement.

### 3.2 Section 3

- Lemma `lem:hankel-singular-locus`: correct. The partials and the two syzygy identities check;
  the cover by D(z_0), D(z_2), D(z_4) is justified. Minor: "the symmetric identity handles
  D(z_4)" is fine by the reversal z_i ↔ z_{4−i}. The 3 in A + 3B is a unit away from
  characteristic 3, so the lemma holds in every characteristic ≠ 2 (and, with care, ≠ 3); it is
  stated only over F_11 for no reason.
- Proposition `prop:nodes-mod-eleven`: the conclusion is correct **[checked: c_B has exactly
  six F_p-rational singular points, at the frame points, for p = 11, 19, 29; gradient vanishes
  at each p_a]**. But the proposition's *statement* contains its proof (lines 551–564), there is
  no proof environment, and the Hessian computation is imported from a companion preprint
  "stated there over Q". A node check at one point (the others follow by transitivity) is five
  lines and should be printed.
- Remark `rmk:node-count-complete`: says "Nothing below uses the exactness". This is not so:
  line 731 ("exactly six ordinary nodes") and the implication c ⇒ Sing(c) = Ω_0 in the
  dependency lattice (line 1036) use that there are no further singular points. Meanwhile
  verification/README.md says the count is "proved structurally" through a determinantal
  presentation that does not appear anywhere in the manuscript. The three documents disagree
  about the status of this claim (see major comment M5).
- Proposition `prop:special-orbit`: the argument is correct for a quartic R defined over
  F_11, but the statement is for "a metric chordal shadow", which Definition
  `def:metric-chordal-shadow` allows over any K. That R descends to k is Lemma
  `lem:two-chordal-lines`, proved later. Either restrict the statement or reorder. Also the
  parenthetical step "hence through PGL_2(11)" needs R ≅ P^1 over F_11 (true: a smooth genus-0
  curve over a finite field has a point), and the detour through PSL_2(11) and the Borel
  subgroup of order 55 is longer than needed: an element of order 5 in PGL_2(k̄), char ≠ 5, has
  exactly two fixed points; two distinct Sylow 5-subgroups generate G, which has no fixed point
  on P^1; that is the whole proof and it works over any field, with splitness iff μ_5 ⊂ K.
- A conceptual point on this proposition and on Theorem
  `thm:intrinsic-companion-classification`(i). Ω_0 was *defined* as Syl_5(G). Once the G-action
  is "retained", Ω_0 is known, and the map Z_5 → Ω_0 sends a fixed point of P to P. Likewise the
  six frame points in P(A_0) are the fixed points of the six subgroups N_G(P) ≅ D_10 (the
  trivial character of D_10 occurs once in A_0), with no reference to any cubic. So nothing is
  "recovered" from the chordal cubic that the G-module A_0 did not already contain. What would
  be a recovery statement is one from the *unmarked* chordal cubic (automorphism group PGL_2,
  as the manuscript cites), and there of course the six axes are not determined. The
  manuscript's Scope paragraph gestures at this but the abstract's "both nevertheless recover
  the same marked six-axis carrier" will be read as a stronger claim than is made.
- Lemma `lem:conference-pair`: correct. The proof is loose in its second half ("Identify it
  with the recovered G ... Two such identifications differ through N/G"); the clean argument is
  a count: S_6 permutes the twelve labelled conference two-graphs transitively with stabilizer
  a transitive A_5 of normalizer index 2, there are six such subgroups, so each fixes exactly
  two, and they are [B], [−B] because σ ↦ −σ commutes with S_6.
- Lemma `lem:six-point-alignment-recognition`: correct; I re-derived every step. The identity
  is equivalent to tr S^4 = 150 + 32·#aligned, i.e. to the equality case of the trivial bound
  tr S^4 ≥ n(n−1)^2; the "if and only if" is immediate from either form. For regular two-graphs
  the count of coherent 4-sets through a coherent triple is Taylor's b = (3a − n)/2 (quoted in
  Gillespie §2.2), which gives b = 0 at (n, a) = (6, 2); the lemma is the non-regular version
  at n = 6. This should be said so that the reader can place it.

### 3.3 Section 4

- The character computation of dim Π = 2 is correct **[checked]**.
- Proposition `prop:outer-pencil-action`: the conclusions are correct **[checked: with
  τ = (3 4 5 6) on labels 1..6 acting on coordinates, τ normalizes G, τ ∉ G, q_Π c_B = −c_B,
  [x_0^2 x_1] q_Π h = 9, (q_Π − 1)h = 8c_B]**. The proof has a small gap: "both sides lie in
  the one-dimensional anti-invariant line" needs ker(q_Π + 1) to be one-dimensional, i.e.
  q_Π ≠ −1. This follows from the printed coefficient 9 ≠ −1, or better from the invariant
  Segre cubic, but it is not stated. The three displayed coefficients are asserted without a
  computation the reader can follow; with h = −(5/3)s − √5 c_B the proposition needs none.
- Lemma `lem:two-chordal-lines`: the count "at most two" is correct (two classes of faithful
  projective representations of A_5 in PGL_2 when p ∤ 60·… , Sym^4 of either is V_5, Schur).
  The reducedness argument (lines 857–863) is a sketch: "a first-order chordal deformation
  carries its scheme-theoretic singular quartic with it" and the appeal to H^1(G, pgl_2) = 0
  are plausible but not proofs. A complete one-line argument exists: the tangent space to the
  PGL(A_0)-orbit at f is {X·f : X ∈ gl(A_0)} modulo f (this needs the orbit map to be
  separable, i.e. the infinitesimal stabilizer of the secant cubic to be sl_2, which should be
  checked or cited in characteristic 11); if X·f is G-invariant, replacing X by its Reynolds
  average X̄ ∈ End_G(A_0) = k̄ gives X·f = X̄·f ∈ k̄·f. Hence the orbit meets P(Π)
  transversally at [f].
- Corollary `cor:selected-line-bridge`: correct given the above.

### 3.4 Section 5

- Definition `def:three-groupoids` and Proposition `prop:strict-rigidity`: correct, and as
  explained in Section 2(a) nearly tautological. The "functors" are never defined on morphisms
  (they are the identity on (τ, F)); G_met is defined as the essential image, so its
  equivalence with C_ch has no content. In the full-faithfulness paragraph the role of
  "λ^2 = λ^3 = 1" is misdescribed: a morphism carries h to h', not to h, so only λ^2 = 1 comes
  from the metric and the sign is then fixed by h' = F_# h.
- The μ_3 remark after Definition `def:metric-chordal-shadow` is correct but moot over F_11
  itself (3 ∤ 10) and irrelevant once morphisms are required to respect the frame.
- The table of fibres is correct: K^×, C_2, C_2, C_2 × C_2.
- Statement (iv) of the main theorem is correct as an equivalence with the action groupoid
  (both sides are connected with automorphism group of order 120).

### 3.5 Section 6

- Corollary `cor:source-by-source-return` cannot be refereed: every noun in its table is defined
  elsewhere. Its proof consists of citations to named results of the companions and the
  observation that the constructed maps are invertible. "No inverse is asserted outside the
  declared retained output" makes the corollary true by construction.
- Corollary `cor:stabilizer-stratified-base-change`: correct and immediate (everything is
  defined over k and split there).

### 3.6 Sections 7–9: lattices and the mod-2 module

- Proposition `prop:common-heart`: correct, elementary.
- Theorem `thm:conference-saturation`: correct. I re-derived φe_0 = h, B·1 = (n−1, 1, …, 1),
  φh = h + m e_0, the quadratic relation, switching independence, and faithfulness of the split
  algebra. Remarks: "normalized" is used only to make e_0 special and can be dropped, since the
  lattice is switching-independent; and a conference matrix of order n ≡ 2 (mod 4) is
  automatically equivalent to a symmetric one (Delsarte–Goethals–Seidel), so "symmetric" is a
  normalization rather than a hypothesis.
- Proposition `prop:commutator-heart`: correct **[checked: with the pentagon conference
  matrix and the sixty signed permutations commuting with it, M^G = 0 and [G, M] is the
  sixteen-element space {a_0 = 0, Σa_i = 0}]**. One unstated point: the G-action on
  D_6^∨ is by *signed* permutations D_g P_g commuting with B, and the signs do matter on M
  (D h ≢ h mod 2D_6^∨ in general). The text says only "the stabilizer of the chosen class [B]
  commutes with B" (line 1313), which is literally false for the unsigned permutations. The
  existence of a lift G → {signed permutations} (rather than a nonsplit double cover) deserves
  one sentence: the centralizer is C_2 × A_5 because the binary icosahedral group has no
  faithful three-dimensional representation.
- The two generator "permutations" at line 1320 are in one-line notation on labels 0..5, whereas
  (3 4 5 6) at line 789 is cycle notation on labels 1..6. I did not match the printed formula for
  t(a) against a specific signed lift; the conclusions were verified independently as above.
- Proposition `prop:extension-line`: correct. s has order 2, t has trace 1 and determinant 1
  hence order 3, st has trace ω hence order 5; ranks of the three relation norms are 1, 0, 0;
  dim Z^1 = 3, dim B^1 = 2. One should add that the cocycle count uses the presentation
  ⟨s, t | s^2, t^3, (st)^5⟩ of A_5 (von Dyck), which is what makes "a cocycle is determined by
  a, b subject to the three relations" complete.
- Theorem `thm:global-negation-frobenius`: correct, and close to tautological: End(H) = F_4 is
  generated by φ̄_B, and φ_{−B} = 1 − φ_B. The outer-normalizer statement is correct (signs
  die on H). The "Cartesian square of principal C_2-torsors" has singletons in its bottom row;
  the content is the equivariant bijection {[B], [−B]} → {ω, ω^2}.
- Lemma `lem:frobenius-orbit-commutant`: standard and correct.
- Line 1532: "This completes the proof of Theorem `thm:normalization-residue-intro`" — but the
  first sentence of that theorem ("canonically distinguishes the rank-five augmentation lattice
  from the rank-six D-type lattice") is not a mathematical assertion one can prove.

### 3.7 Attributions checked against sources

Obtained from the literature cache and read at the cited place:

- **Rauschning–Slodowy 2002, §2, pp. 688–689.** Verified. They define F_Q as inversion-odd
  functions on a class C of twelve elements of order five, the operator Δ summing over the five
  g' with gg' of order three, state that Δ commutes with G and Δ^2 = 5·Id, realize the two
  three-dimensional representations in its eigenspaces, and say these are conjugate under the
  field automorphism "alternatively by an outer automorphism". They also give the basis
  C^+ = {g} ∪ N(g) with inverses read as negatives. The manuscript's description is accurate.
  The two further sentences (lines 147–152) — that Δ is a normalized conference matrix in that
  basis, and that transport by g ↦ g^2 gives −Δ — are the author's deductions, not statements
  of the source. I verified the sign **[checked: if gg' has order 3 then g^2 g'^2 has order 5
  and g^2 g'^{-2} has order 3]**. The concluding sentence "The unmarked exchange B ↔ −B of the
  two golden eigenspaces is therefore classical" is garbled (the exchange is of eigenspaces,
  induced by B ↦ −B) and "therefore classical" should read as "a direct consequence of".
- **Bleher 2002, §3.3.** Verified at the level claimed. §3.3 ("Case (III)") treats the
  principal 2-block of kA_5, names simple modules S_0, S_1, S_2 and the four uniserial modules
  of length two U_01, U_02, U_10, U_20. The middle module of the manuscript is U_01 or U_02 in
  Bleher's notation (trivial top, two-dimensional socle). Bleher works over an algebraically
  closed k and does not state dim Ext^1 = 1; "agrees with the characteristic-two block
  description recorded by Bleher" is accurate, and it would help to name U_01/U_02.
- **Marvel–Strogatz–Kleinberg 2009.** Verified (arXiv:0906.2893). They exhibit the zero-energy
  jammed state "on 6 nodes, consisting of a 5-cycle of positive edges and all other edges
  negative" and note the Paley structure. Note that this is "jammed" in their weak sense
  (no strict jammed states occur for n = 6); the manuscript's wording is compatible. The
  configuration is a representative of one of the two classes [±B]; "a representative of this
  class" is fine.
- **Goethals–Seidel 1967, §§1–3.** Verified in outline. §1–2 define the equivalence generated
  by simultaneous row/column negation and permutation and treat Paley matrices; §3 is
  "Symmetric C-matrices". They speak of "C-matrices" and "equivalence", not "conference" or
  "switching"; a clause noting the terminology would be courteous.
- **Pinardin–Zhang 2025, §6.2.** Verified. Equation (6.3) gives the pencil a_1 f_1 + a_2 f_2 and
  (6.4) the two chordal members with coefficients −ζ^3 − ζ^2 + 1 and ζ^3 + ζ^2 + 2, i.e.
  (3 ± √5)/2. The attribution is accurate and generous. The source states existence of the two
  chordal cubics; "exactly two" is the manuscript's addition.
- **Gillespie, §4.1.** The section exists and concerns regular two-graphs and 2-designs; the
  coherent 4-set count b with n = 3a − 2b is in §2.2, quoted from Taylor. A citation of Taylor's
  proposition would be the primary source.
- **Cheltsov–Marquand–Tschinkel–Zhang, §5.** Section 5 is "The chordal cubic"; PGL_2 as
  automorphism group is there. Spot-checked only.

Obtained only partially:

- **Iranmanesh–Askari Farsangi 2015, Theorem 2.4.** I could reach only the publisher's abstract
  page. Theorem 2.4 there is a bound on the power sum of Seidel eigenvalues "for all α ≥ 2,
  n ≥ 3", with "equality if and only if G is a conference graph"; the displayed inequality did
  not extract. The manuscript's "fourth-power equality criterion" is thus the case α = 4 of a
  statement for all α ≥ 2, and should be cited as such. I could not confirm the precise
  inequality or whether the equality clause is correct at α = 2 (where equality is automatic).

Not checked against the source: Bussemaker–Mathon–Seidel (page and table references),
Howard–Millson–Snowden–Vakil, Chapman, Haemers–Parsaei Majd, and the four companion preprints,
which are unobtainable from the bibliography as given.

### 3.8 Trust boundary and programs

- I ran the three checkers named in the Makefile's `evidence` target in check mode; they end
  `CHECK OK (NO_MATCH)`, `CHECK OK (EXACTLY_SIX_REDUCED_NODES)`,
  `CHECK OK (DETERMINANTAL_PRESENTATION_CONFIRMED)`.
- `paper_ii_chordal_axis.py` imports the companion's module from `verification/evidence/frozen/`
  and rebuilds the matching quotient. Its status is therefore "trusted execution of companion
  code, pinned by hash", not an independent proof of the coefficient vector. That is acceptable
  because nothing after Section 2 needs the provenance of the vector: G-invariance and
  U(h_M) = 8H can be verified from the printed data alone, as I did. The manuscript should say
  exactly this, in place of "independently reconstructs".
- The verdict token `NO_MATCH` in a passing line will confuse every reader; rename it.
- The manuscript's Appendix `sec:verification` says the replay is `make evidence`; both READMEs
  say `make check`. The verification guide says "from the repository root"; the manuscript says
  "from the paper directory". The guide gives the accepted line as `CHECK OK`; the manuscript as
  `CHECK OK (NO_MATCH)`.
- `make evidence` also runs `determinantal_presentation.py` and
  `generate_sparse_shadow_export.py --check`; the manuscript mentions neither, and the
  verification guide does not mention the export checker or describe the contents of `frozen/`
  (which holds many more files than the "both frozen inputs" of line 1649).
- The appendix opens "Every argument on which the theorems rest is printed in the body". That
  is not yet so: the Hessian evaluation in Proposition `prop:nodes-mod-eleven` is imported from
  a companion, the exactness of the node count is delegated (and used at lines 731, 1036), and
  the reducedness step of Lemma `lem:two-chordal-lines` is a sketch. The sentence will be true
  after M5 and M6.
- "An independent implementation reproduces the normalized coefficient vector" (line 1664) is
  a statement of what is certified and is acceptable; the reader should be told where that
  implementation is, since only its hash is cited. Two lines earlier (1644) the main checker
  is still said to "independently" reconstruct the quotient while importing the companion's
  module; the two uses of the word should not be confused.

### 3.9 Checks performed by the referee

All exact, modulo p, throwaway scripts:

1. Parsed the printed vector; verified S_6-stabilizer of h_M has order 60; verified
   U(h_M) = 8H.
2. Built the two G-orbits on triples, the triangle cubic c_B, verified the two-graph cocycle
   condition, G-invariance, q_Π c_B = −c_B, (q_Π − 1)h = 8c_B, [x_0^2x_1]q_Πh = 9, and
   h = 2s + 7c_B with s the Segre cubic.
3. Counted singular points over F_p (p = 11, 19, 29) of s, c_B, s + c_B and √5 s ± 3c_B:
   10, 6, 0, p + 1.
4. Verified M^G = 0 and [G, M] for D_6^∨/2D_6^∨ with the signed-permutation action.
5. Verified the sign in the Rauschning–Slodowy squaring remark inside A_5.

---

## 4. Exposition and organization

**The paper cannot be read on its own.** The conference cubic c_B — one of the two objects in
the title — is never written down. "Triangle cubic" first appears at line 639 without
definition; the reader must guess c_B = Σ_{x<y<z} σ(xyz) x_x x_y x_z restricted to Σx = 0. The
same holds for "H_3 matching" (line 292), "deep-hole", "matching sheets", "signed moment",
"bridge datum", "expanded metric carrier", "marking datum 𝔪", "chart lift", "outer/Petersen
labels", "orbit-scout data", "normalization leaf", "actual cubic", "neutral scalar extension",
"binary heart", "sheet". Several are companion-paper vocabulary; several ("actual", "literal",
"neutral", "retained") are private adjectives that a geometer will not recognize. "Actual
cubic" means a cubic form as opposed to its projective class; say "cubic form".

**The main theorem cannot be understood where it is stated.** It names three groupoids defined
four sections later, refers to "the derived expanded metric carriers", and its part (iii) is a
statement about other papers. A reader who stops after the introduction does not know what was
proved. Compare the statement I would have liked to read on page one:

> *Let s = Σ x_ω^3 and c the triangle cubic of the G-invariant conference two-graph. Then
> Π = ⟨s, c⟩; an outer permutation fixes s and negates c; the chordal members of the pencil are
> exactly √5 s ± 3c, exchanged by the outer permutation and by Gal(Q(√5)/Q); the conference
> member has exactly the six frame points as nodes. Consequently a chordal form determines the
> signed conference form, and a signed conference form determines the chordal form up to the
> involution h ↦ −q h.*

**Order of material.** The introduction places a long attribution paragraph (lines 121–157)
before any notation or theorem; then two theorems; then a block of companion set-up
(lines 292–320: the matching on P^1(F_11), W, μ_3, W_5, H_M) that belongs to Section 2; then a
diagram; then a list of companion titles; then a section roadmap; then a scope paragraph that
repeats lines 91–94 and 199–203. The Rauschning–Slodowy paragraph is welcome and correct but
is in the wrong place and three times longer than its role warrants.

**Statement and proof are mixed.** Proposition `prop:nodes-mod-eleven` has no proof
environment; its statement argues. The proof of Proposition `prop:paper-ii-placement` ends
with a remark about the conference cubic. Proposition `prop:special-orbit` is proved for a
case narrower than stated.

**Notation is overloaded** beyond what a careful reader can track:

- L: chordal line; the lattice Z^n; L^max.
- h: chordal generator; the vector 1/2.
- H: Hankel cubic; the heart module; H_M; H_Ω; "H_3".
- M: the matching; a 5×5 minor of B; D_6^∨/2D_6^∨; M(x) in the guide.
- B: conference matrix; the quadric z_1z_3 − z_2^2; B_0 the Gram matrix.
- A: the quadric z_0z_4 − z_1z_3; an abstract module; A(Δ); A_0; A_M; A_aug.
- Q: a four-set; the 5×5 matrix of τ; Q_0.
- Δ: a two-graph; Rauschning–Slodowy's operator.
- q: the involution q_Π and its lift; a prime power.
- u: −I; the deleted row of B; coordinates u_x.
- V: the abstract's five-dimensional module; V_4, V_5; a two-dimensional module; a simple module.
- **μ_3**: the cube roots of unity (line 201) and the companion's cubic moment (line 306).
- α: the normalization scalar; a sign in the alignment proof; a generator of F_8.
- s, t: Segre-free here, but used for group generators in two different groups, and σ, τ for
  triple signs, permutations and (in the cited source) the golden ratio.
- Labels of the six points are 1..6 at lines 168 and 789 and 0..5 at lines 455, 1320; the
  coordinates are x_0..x_4 in the basis "e_i − e_6".

**Things done well.** The proof of Lemma `lem:hankel-singular-locus` is a model of a
scheme-theoretic statement proved by hand in ten lines. The proof of the six-point identity is
clear and complete. The lattice proof is short and exact. The attribution to
Rauschning–Slodowy is accurate and does not underclaim their work. The Scope paragraph and the
sentence "We make no priority claim beyond this attribution boundary" are appropriately
modest. The verification appendix correctly insists that the computation supports only the
placement, and moving it out of the numbered body was the right decision.

---

## 5. Comments

### Major

**M1. Identify the pencil; state the theorem in classical terms.** (Abstract; Theorem
`thm:intrinsic-companion-classification`; Proposition `prop:outer-pencil-action`; Lemma
`lem:two-chordal-lines`.) Introduce the Segre cubic s, prove Π = ⟨s⟩ ⊕ ⟨c_B⟩ as the
q_Π-eigendecomposition, and prove that the chordal members are √5 s ± 3 c_B (I verified this
at p = 11, 19, 29; a characteristic-free proof should be possible by exhibiting the Veronese
curve, or by citing Pinardin–Zhang (6.4) after matching bases). State the range of validity:
which results hold over Z[1/30], which need √5, which need μ_5. Then "8" becomes 2√5 and
ceases to be an unexplained constant, and the coordinate-dependent normalization
"[x_0^2x_1]c_B = 1" becomes "c_B is the triangle cubic". Discuss the relation to the classical
geometry: the Segre cubic and its ten nodes under the transitive S_5; six-nodal cubic
threefolds and their determinantal structure (C. Segre; see the survey literature on nodal
cubic threefolds); and — a question — whether the F_11 chordal cubic, which is invariant under
all of PSL_2(11) ⊃ G acting on R(F_11) = P^1(F_11), is the reduction modulo 11 of Klein's cubic
threefold, as the companion's use of PSL_2(11) suggests.

**M2. Replace the groupoid formulation, or state plainly what it amounts to.** (Definitions
`def:metric-chordal-shadow`, `def:three-groupoids`; Proposition `prop:strict-rigidity`;
lines 1014–1028.) Morphisms are N × {±1}; objects are four forms; for every K the three
groupoids are equivalent to BA_5 and the unselected one to BS_5. If the author wishes to keep
the categorical statement, this description must accompany it, the functors must be defined,
and "for every extension K/k" should be replaced by the true statement that nothing depends on
K. The claim in the abstract of "mutually inverse reconstruction functors … over every neutral
scalar extension" should be rewritten as a bijection.

**M3. Say what "recover" means.** (Abstract; lines 89–94; Proposition `prop:special-orbit`;
Theorem `thm:intrinsic-companion-classification`(i).) With G and its action given, Ω_0 and
the six frame points are determined by representation theory alone (Section 3.2 above). The
manuscript should either prove a recovery statement from less data (for instance: from the
chordal cubic together with the *abstract* subgroup G ⊂ PGL_2 = Aut, or from the pair of
chordal cubics without G, whose common stabilizer one would have to compute), or describe the
result as a compatibility, not a reconstruction. A geometric description of where the six
nodes sit relative to R would add substance: each is the weight-zero point of a Sylow
5-subgroup, i.e. [0:0:1:0:0] in the binary-quartic coordinates adapted to its two fixed points,
and it does not lie on the chordal cubic.

**M4. Make the paper self-contained and separate the companion material.** (Lines 292–320;
Section 2; Theorem (iii); Section 6; coda.) Define c_B. Prove the node statement in the text.
Move everything about W, μ_3, T, pivots and "returns" into one clearly delimited section whose
results are not part of the main theorem, and give the companions' identifiers (arXiv number or
DOI) so they can be consulted. Part (iii) of the main theorem should be deleted from the
theorem.

**M5. Reconcile the status of "exactly six nodes" across manuscript, README and guide.**
(Remark `rmk:node-count-complete`; line 731; line 1036; README verification table; guide
paragraphs on the second and third checkers.) The manuscript says a step is delegated to a
Hilbert-series computation and that nothing depends on it; the text then uses it; the README
says "proved"; the guide says it is proved by a determinantal presentation and that the
Gröbner certificate is only a cross-check "now that the count is proved structurally". The
determinantal presentation is not in the manuscript. Put the determinantal proof in the paper
(it is short and classical in spirit, and is the right proof), cite the classical source, and
align the three documents.

**M6. Repair the proof gaps listed in Section 3.** In particular: the hypothesis mismatch in
Proposition `prop:special-orbit`; one-dimensionality of Π^- in Proposition
`prop:outer-pencil-action`; reducedness in Lemma `lem:two-chordal-lines` (use the averaging
argument and address separability of the orbit map in characteristic 11); the signed lift of
G in Proposition `prop:commutator-heart`; the false uniqueness of U; the undefined "outer
twist" in Proposition `prop:paper-ii-placement`.

**M7. Situate the lattice theorem.** (Section `sec:conference-saturation`; lines 1478–1487.)
Check the icosahedral quasilattice literature for the n = 6 statement (Section 2(d) above),
state the relation to the ring of integers of Q(√(n−1)) and the splitting of 2, and decide
whether "Theorem" is the right rank for a statement with a five-line proof. The first sentence
of Theorem `thm:normalization-residue-intro` must be replaced by a mathematical statement or
removed; as it stands that theorem duplicates Theorem `thm:conference-saturation` plus three
later results and is "proved" by a sentence at line 1532.

### Minor

1. Abstract, line 51: the opening sentence is a slogan; begin with the object. "V" in the
   abstract is "A_0" in the body; "Ω" is "Ω_0".
2. Line 56: "over \overline{F}_11 the conference cubic is projectively isomorphic to neither" —
   a six-nodal cubic is not isomorphic to one singular along a curve; this needs no emphasis in
   an abstract.
3. Line 108: remove the adjective before "metric groupoids"; it carries no mathematical meaning
   (and the following sentence does the work).
4. Lines 147–152: separate what Rauschning–Slodowy state from what is deduced here (Section 3.7).
5. Line 168: "Gram matrix I + J, of determinant 6" — say why the determinant is recorded
   (nondegenerate mod 11).
6. Line 175–179: c_B and q_Π are used before being defined; "literal outer permutation".
7. Line 193: "normalized when α^2 = 8^2" — write α = ±8, and after M1, α^2 = 20.
8. Lines 199–203: the μ_3 discussion is moot over F_11 and misplaced before the theorem.
9. Line 298: "acting transitively on the six pairs of M" — state that this is imported.
10. Line 376–386: the character table of W|_G is imported data; say from which result.
11. Line 396: χ_5(g^{-1}).
12. Line 432: "For completeness, we print the normalization leaf." Delete the phrase; "leaf" is
    undefined.
13. Line 453: "Here is the complete finite calculation" — it is the output; rephrase.
14. Line 474: "the unique binary-quartic projectivity" — not unique (Section 3.1).
15. Lines 491–492: "visible term by term, rather than inferred from a singular-point census" —
    polemic against an argument the reader has not seen; delete.
16. Lines 498–502: the paragraph repeats the trust statement of Appendix `sec:verification`.
17. Line 549: note that 1 − 6e_a has coordinate sum zero only as 6 − 6; fine, but say that this
    is the D_10-fixed point.
18. Lines 599–605: the PSL_2(11) detour can be cut (Section 3.2).
19. Line 723: "The theorem *Aligned-design faithfulness* of [..] proves … seven sharp" — an
    unverifiable import used only for colour; mark it as context.
20. Lines 733–735: "The point is causal: … not inserted among the recognition axioms" —
    defensive; delete.
21. Line 744 versus 379: class names "2A, 3A" versus "2, 3".
22. Line 755: "linear, not merely projective" — state the point directly.
23. Line 789: "(3 4 5 6)" — say that labels are 1..6 here and that membership in N ∖ G depends
    on the labelling fixed in Section 2; give G by generators.
24. Line 838: "11 ∤ 120" — the relevant group is the binary icosahedral group of order 120;
    fine, but then "the same character table as in characteristic zero" needs "Brauer
    characters coincide with ordinary characters".
25. Line 890: "The line L is not cosmetic." Delete.
26. Lines 963–968: a paragraph defending the definition against circularity; unnecessary after M2.
27. Line 1032: "The dependency lattice" is not a lattice in either sense used in this paper;
    with two later sections about integral lattices the word should be avoided here.
28. Line 1048–1050: "u is an automorphism only after the actual sign has been forgotten" —
    (1, −I) is a morphism h → −h in C_ch as defined; say that.
29. Line 1186: "Conflating the two lattices hides both the rank and the factor of two." Nobody
    has conflated them; delete.
30. Line 1227: "normalized" unnecessary; "symmetric" automatic up to equivalence (Section 3.6).
31. Line 1264: "The action is not a scalar quotient" — say "φ̄ is neither 0 nor 1".
32. Line 1284: "This normalization-before-reduction is essential" — the display says it; cut
    the sentence.
33. Line 1313: "commutes with B" — true for the signed lifts only.
34. Line 1320: specify notation for the two permutations (one-line, labels 0..5).
35. Line 1343: "For completeness" — delete the phrase.
36. Line 1357–1371: "its image lies in SL_2(F_4); both groups have order 60" — the F_4-structure
    used is the one given by φ̄; say so, since it is the point of the next theorem.
37. Line 1443: replace the "Cartesian square" by the bijection it encodes.
38. Lines 1516–1534: Section `sec:residual-markings` compares with a companion's C_3-marking by
    a standard lemma and concludes that "no map between their carriers is asserted". It can be a
    remark of four lines.
39. Lines 1644–1652 (Appendix A): schema strings and hash prefixes do not belong in running
    text, even in an appendix; the JSON holds them.
40. Line 1664: "An independent implementation reproduces the normalized coefficient vector" —
    say where it is. Line 1637: "Every argument on which the theorems rest is printed in the
    body" — true only after M5 and M6 (Section 3.8).
41. MSC: 14N15 is not apt; consider 14J30 or 14J70, 14L30, 05B20, 05C22, 20C20, 11H06.
42. Bibliography: the four companion entries have no locator. Gillespie and Pinardin–Zhang pin
    versions (good); Cheltsov et al. does not.
43. Coda (lines 1561–1629): the five-line verse and the phrases "The scattered shadows gather on
    one carrier" are out of register for a journal. The final paragraph of the coda repeats the
    first sentence of the abstract.
44. The reading-map diagram (lines 324–340) has an arrow "selected line and strict inverse" from
    conference back to chordal; with M1 the diagram is replaced by one formula.
45. No open problem is posed. Natural ones: the characteristic-zero statement over Z[√5, 1/30];
    twisted forms (explicitly excluded); the analogous pencils for PSL_2(q) acting on q + 1
    points with a Paley conference two-graph, where a "triangle cubic" still exists.

---

## 6. Conformance with papers/style-guide.md

The wording of the "AI assistance disclosure" section, the README "AI assistance" section, and
the Acknowledgments/License/Citation blocks was not reviewed, as instructed; only their
presence and position are noted. "MS" = manuscript, "AB" = abstract, "RM" = README.md,
"VG" = verification/README.md.

### Stylistic model

- *Central idea visible early.* MS: not met. The governing mechanism (pencil = Segre ⊕
  conference, chordal = conjugate pair) is absent; what is offered early is a slogan about
  "lossy invariants" and a four-step outline in private vocabulary. RM: the Method paragraph is
  clearer than the manuscript's introduction.
- *Severe skeleton; main theorem early at natural generality.* MS: not met. The theorem comes
  after a long attribution paragraph, depends on definitions four sections later, and is stated
  over F_11 when its natural generality is Z[1/30, √5].
- *Calm tone; no advertisement, no hedging.* MS: no "remarkable/surprising"; but there is a
  recurring defensive register (lines 491–492, 733–735, 890, 963–968, 1186) and one adjective
  at line 108 that asserts good faith instead of content. AB, RM, VG: calm.
- *Expand where understanding is won; compress the routine.* MS: inverted in places. The
  routine Section 5 and Section 6 are long; the one non-routine step (reducedness, line
  857–863) is a sketch; the node Hessian is outsourced.
- *Mark the exact trust boundary.* MS: Appendix `sec:verification` does so for the placement;
  the node-count boundary is inconsistent across MS, RM, VG (M5).

### Governing principles

1. *Lead with object, question, result.* MS: partially; attribution precedes notation. AB: the
   first sentence is not about the object. RM: met (bold lede).
2. *Make every word tell.* MS: many repetitions — the scope/"neutral" disclaimer appears at
   lines 91–94, 199–203, 315–318, 362–371, 1167–1169; the trust statement at 498–502 and
   1666–1672; "not an identification of the cubics" at least five times.
3. *Preserve hierarchy.* MS: not met; the coefficient vector, T, U and pivot scalars occupy the
   first technical section with the weight of a main result, and Theorem
   `thm:normalization-residue-intro` gives equal weight to a triviality and to the Ext
   computation.
4. *Natural strength; hypotheses and trust boundary visible.* MS: the main theorem is
   over-dressed relative to its content (M2); the lattice statement is at its natural
   strength; Proposition `prop:special-orbit` has a hidden hypothesis.

### Layered exposition

- *Gloss specialized terms at first use.* MS: not met for "triangle cubic", "H_3 matching",
  "deep-hole", "bridge datum", "marking datum", "binary heart", "neutral", "actual",
  "normalization leaf", "sheet", "alignment-invisible". "Aligned" is defined (line 676);
  "two-graph", "Seidel matrix", "switching" are glossed adequately. AB: "conference cubic",
  "chordal cubic", "six-axis carrier", "neutral scalar extension", "binary heart" unglossed.
- *State conventions where adjacent fields differ.* MS: the pullback convention for U and the
  covariant convention F_# are stated (good); labelled versus unlabelled two-graphs is
  addressed (good); index origin (0..5 versus 1..6) and permutation notation are inconsistent.
- *Roadmap before a change of language.* MS: present (four steps, diagram, section list) —
  three devices doing one job.
- *Optional background in skippable remarks.* MS: the Rauschning–Slodowy and social-balance
  material sits in the main line of the introduction.
- *Concrete example before a categorical construction.* MS: not met; Section 5 would be
  transparent if preceded by the list of the four objects.

### Two-track architecture

- *Four rhetorical levels distinguished.* MS: problem and mechanism are blurred; proof and
  verification are distinguished.
- *Conceptual overview before literature survey.* MS: the four-step paragraph precedes the
  literature paragraph, but both precede the theorem.
- *One model case.* MS: none. The n = 6 case is the only case of most results; the lattice
  theorem's model case (n = 6) follows rather than precedes it.
- *Separate unconditional structure from computational consequence.* MS: the placement
  (computational, companion-dependent) is Section 2, ahead of the structural results that do
  not need it; the theorem mixes both in part (iii).
- *Each navigational device one job.* MS: not met (overview, diagram, section list, scope
  paragraph, and again the Conclusion and the coda summarize the same chain).
- *First-pass skip guidance.* MS: lines 498–502 tell the reader the matrices can be skipped
  (good).
- *Results-and-mechanisms table.* MS: the fibre table (line 1054) is a good use; its symbols
  are defined before it.
- *Conceptual diagram.* MS: the reading map is a four-box cycle that restates the prose; no
  earlier example is identified as the diagram in miniature. It has no caption.
- *Density by replacement.* MS: not met; see principle 2.

### Introductions and abstracts

- *Abstract answers object / principal theorem / mechanism / consequences.* AB: object yes;
  principal theorem stated in jargon; mechanism ("the outer involution") in half a clause;
  boundaries yes ("distinct from the global-negation torsor"). The second paragraph lists two
  further results, which tends toward a table of contents but is acceptable for three results.
- *Exact counts only when distinguishing.* AB: "six", "two", "n ≡ 6 (mod 8)" are all
  distinguishing. Met.
- *"We prove", not "This paper proves".* AB: met. RM lede: met. RM Method paragraph: "This
  paper adds the reconstruction over F_11…" — acceptable in a non-lede paragraph but better as
  "We add".
- *README lede identical in substance to abstract.* RM: met in substance; the bold sentence
  reorders the abstract's first paragraph and drops only the slogan sentence. The README's
  Method paragraph contains claims not in the abstract (expected).
- *Nothing cut from an abstract may be lost.* Cannot be assessed without earlier abstracts.
- *Notation only as needed; theorem on page 1–2 before extended survey.* MS: not met (theorem
  on about page 3 after the survey paragraph).
- *Plain-language paragraph after the theorem: key idea, obstruction, scope.* MS: the "word
  neutral is deliberate" paragraph precedes the theorem; after the theorems comes companion
  set-up. Scope is given (lines 362–371); the key idea and obstruction are not.
- *Structural contrast worth remembering.* MS: stated ("does not identify the cubics") —
  repeatedly.
- *Authoritative novelty account, proportionate.* MS: lines 121–157 are thorough on
  two-graphs and Rauschning–Slodowy; they omit the Segre cubic, six-nodal cubics, and the
  quasilattice literature. "We make no priority claim beyond this attribution boundary" is a
  good sentence.
- *Distinguish conceptual proof from finite verification without repetition.* MS: distinguished;
  repeated.
- *Roadmap only if titles do not supply it.* MS: section titles are informative; the roadmap
  paragraph (lines 352–360) is redundant with the diagram.
- *No repeated novelty disclaimers.* MS: lines 1478–1487 repeat the attribution of the
  introduction; defensible since it is local to Theorem `thm:global-negation-frobenius`.

### Default opening sequence

1. Object and question — partially (line 84–94 in programme vocabulary).
2. Principal theorem with hypotheses and true generality — not met.
3. Key idea in plain terms — not met.
4. Short strategy — present (four steps).
5. Literature, then roadmap — literature is placed before the theorem.

### Programme papers

- *Standalone title-page identity; no programme banners or ordinals in front matter.* MS: met.
- *Cross-paper placement in an unnumbered coda after the conclusion.* MS: met structurally
  (unnumbered section after the Conclusion). However, companion placement also occupies part of
  the main theorem, lines 292–320, 342–350, Section 6 and Section 9 ("Residual Frobenius
  markings").
- *Name a companion by its own title at first mention and cite thereafter.* MS: met
  (lines 342–350), though citations at lines 235, 304 precede the naming.
- *No ordinal numbers as names in running text, tables or bibliography.* MS: body text met.
  Exceptions: the label `prop:paper-ii-placement`, the checker file name
  `paper_ii_chordal_axis.py` and the schema string `paper-v-chordal-axis-v2` printed at
  lines 1642–1644, and VG line 4. The coda uses "Paper I–V", which the guide permits there.
- *Refer to the current paper as "this paper".* MS: met in the body; the coda caption says
  "Paper V's" (permitted in the coda).

### README math

- *No `\operatorname` or custom macros.* RM: met (`\mathbb F_{11}^{\Omega}`, `D_n^{\vee}` only).
- *Brace multi-token sub/superscripts.* RM: met.
- *Prefer Unicode in running text.* RM: met (𝔽₁₁, A₅, ℙ(V), ℤⁿ, S² = 5I). VG: met.
- *Lede checker normalization.* Not assessable from the files I was given.

### README DOI and citation hygiene

- *Single concept-DOI badge with "Originally published" date and v1 DOI on the same line.* RM:
  met.
- *No version-DOI badge; no own version DOI in Citation or prose.* RM: met (Citation gives the
  concept DOI).
- *No pre-deposit disclaimer.* RM: met.

### Theorem and proof architecture

- *Lead with the form carrying the contribution.* MS: not met (M1, M2).
- *One theorem, one conceptual scale.* MS: Theorem `thm:intrinsic-companion-classification`
  mixes a classification, a recovery statement, a statement about companions and a quotient;
  Theorem `thm:normalization-residue-intro` mixes all n with n = 6.
- *Stable semantic identifiers.* MS: mostly met. Exceptions: `prop:paper-ii-placement`
  (programme ordinal), `cor:stabilizer-stratified-base-change` (does not match its title
  "Neutral base change"), `thm:normalization-residue-intro` (positional).
- *Labels and `\eqref` for cross-referenced displays; no `\tag`.* MS: no display is
  cross-referenced by number; no `\tag`. Met. Several displays are, however, repeated verbatim
  instead of referenced (lines 893 and 1023; 262 and 1236).
- *Identify classical dependencies and exhaustive finite steps before a proof.* MS: partially;
  the dependence of Lemma `lem:two-chordal-lines` on the classification of A_5 ⊂ PGL_2 and of
  Proposition `prop:extension-line` on the (2,3,5) presentation is implicit.
- *Strategy paragraph naming the bottleneck.* MS: the four-step paragraph does not say where
  the difficulty is; I would say it is nowhere, which is the significance problem.
- *Separate conceptual reduction from finite exclusion.* MS: met in Proposition
  `prop:commutator-heart` and Lemma `lem:two-chordal-lines`.
- *Expand bottlenecks, compress routine algebra.* See Stylistic model.
- *Avoid "clearly/obviously/it follows" at tested bridges.* MS: these words are absent. Met.
- *No checker filenames, hashes or novelty defenses inside proofs.* MS: the checker path is in
  Remark `rmk:node-count-complete` (a remark, beside the claim it certifies — permitted);
  none inside proof environments. The proof of Proposition `prop:paper-ii-placement` contains
  defensive commentary (lines 465–471, 491–495).

### Computational and formal evidence

- *Distinguish the five categories.* MS: categories 1, 2 and 5 are present; the placement vector
  is category 5 presented in the README as "proved; replayed". No formal proofs are claimed.
- *Search domain, completeness, acceptance criterion for each essential computation.* MS: the
  node-count computation is described adequately in the remark (ideal, order, Hilbert numerator,
  degree). The placement computation is described by its three operations. Acceptable.
- *Artifact, entry point, toolchain version, inputs, expected output, resources, archival
  version.* MS: entry point and expected output given; Python version, running time and
  archival version are not. RM/VG: "Python standard library and a Nix-pinned TeX environment";
  no interpreter version. The entry point differs between MS (`make evidence`) and RM/VG
  (`make check`).
- *Certificate-checked, independently reproduced, or trusted.* MS: "replay evidence"; says a
  separate replay reproduced the vector. VG: states the Hilbert function is computed two ways
  and that a Singular replay exists but is not run. Reasonably clear; the word "independently"
  at MS line 1644 is too strong for a program that imports the companion's module.
- *Filenames and hashes do not interrupt proofs.* MS: met, and better now that the material is
  an appendix; hash prefixes and schema names in its prose are still more than a reader needs.
- *Avoid repeating the verification note.* MS: repeated at 498–502.
- *AI disclosure present, unnumbered, immediately before the bibliography.* MS: present and so
  placed. RM: "AI assistance" section present immediately before Citation. Wording not reviewed.

### No process details

- MS: the appendix now says "An independent implementation reproduces the normalized
  coefficient vector" (line 1664), which states an outcome and conforms; "frozen" inputs and "orbit-scout data" are process vocabulary; "The scalar is fixed before the
  sheet is reversed" (468–469) reads as process but is a mathematical order of operations —
  acceptable if rephrased.
- VG: "now that the count is proved structurally" narrates history; the final paragraph about
  `icosahedral_stabilizer_tower.py` ("an optional successor theorem", "retained as research
  evidence") describes work that certifies nothing in this manuscript and should be removed
  from the released tree or from the guide.
- RM: the verification-table row "PDF builds without LaTeX warnings" is a build fact, not a
  claim of the paper; harmless but not "mathematics, evidence, and evidence boundaries".
- Process-word scan (reviewer, referee, red team, forecast, registered, fixed before, draft): no
  hits in MS, RM or VG outside the fixed disclosure text.

### Literature, novelty, and tone

- *Cite the source that proves the statement used, at theorem or page level.* MS: good practice
  throughout (section and page pins). Exceptions: Gillespie §4.1 for a count that is Taylor's
  and sits in Gillespie §2.2; Iranmanesh–Askari Farsangi for an "equality criterion" that is
  the α = 4 case of their theorem.
- *Verify citations used in a proof.* Verified by this referee for five sources (Section 3.7);
  all consistent with the manuscript's use.
- *Distinguish known object / classification / data / new consequence.* MS: done for the
  two-graph and icosahedral material; not done for the pencil (the Segre member) or the
  six-nodal cubic.
- *Generous, accurate related work.* MS: generous to Rauschning–Slodowy and Pinardin–Zhang.
  Missing: Segre cubic literature, six-nodal/determinantal cubic threefolds,
  Cheltsov–Tschinkel–Zhang on nodal cubics with group actions, icosahedral Z[τ]-lattices.
- *State priority boundaries once.* MS: twice (introduction, lines 1478–1487).
- *No lengthy description of neighbouring work studying a different object.* MS: the
  social-balance sentence is one sentence. Met.
- *No venue-directed prose or review-dialogue residue.* MS: lines 491–492, 733–735, 963–968 read
  as answers to objections.
- *No novelty claim without proportionate search.* MS: claims are modest; see M7.

### Terminology and notation

- *One notation, one role.* MS: not met (Section 4 list).
- *Avoid near-synonyms.* MS: not met — "shadow", "generator", "actual cubic", "cubic line",
  "companion", "source", "carrier", "package", "datum", "marking" overlap; "six-set", "six-axis
  carrier", "axes", "frame points", "Ω_0", "X_M", "Syl_5(G)" all denote one G-set or its image.
- *Give both discipline-specific terms once.* MS: "aligned" versus Gillespie's
  "coherent/incoherent" is not reconciled; "switching" versus Goethals–Seidel's "equivalence"
  is not reconciled.
- *Warn once about a likely ambiguity.* MS: the two C_2-torsors are distinguished (good); μ_3
  is not.
- *Define acronyms.* MS: none problematic.
- *Semantic over implementation notation.* MS: "reduced-pivot basis", "pivot 3", schema names.
- *Title case.* MS, RM: met.
- *Front-matter date month and year, no qualifier.* MS: "December 2026"; RM byline: "December
  2026". Met.
- *State domains, quantifiers, conventions before use; keep statements synchronized.* MS:
  index origins and permutation notation inconsistent; Proposition `prop:special-orbit` not
  synchronized with Definition `def:metric-chordal-shadow`; MS, RM and VG not synchronized on
  the node count (M5) or the replay command.

### Figures, tables, and exact data

- MS reading map: no caption, restates prose; replace or remove.
- MS programme map: captioned, legible, in the coda; acceptable.
- MS tables (lines 1054, 1093): lead sentences present; the second table's entries are
  undefined terms.
- RM table: columns are width-aligned; it lists a claim ("Determinantal presentation of the
  conference cubic") that the manuscript does not contain.
- Float placement: the build log reports no overfull/underfull boxes or warnings; I did not
  inspect the rendered PDF page by page.

### Sentence and paragraph discipline

- *"For completeness".* MS lines 432, 1343.
- *Corrective "not merely X but Y" and its variants.* MS line 755 ("linear, not merely
  projective"); the pattern "X, not Y" closes a large number of paragraphs (lines 92, 244, 494,
  735, 929, 1027, 1072, 1118, 1213, 1494, 1607, 1609, 1667). It is the manuscript's dominant
  tic and should be thinned.
- *Symmetric mini-slogans and generic closing claims.* MS lines 51, 84, 1627–1629.
- *Architectural metaphors for logical dependence.* MS: the appendix's opening no longer uses
  one ("Every argument on which the theorems rest" is close, but plain); "bridge"
  throughout (bridge datum, selected-line bridge, outer-difference bridge); "leaf"; "heart" is
  acceptable as a defined term but is never defined as one.
- *Chatbot-register vocabulary.* None of the listed words occurs.
- *Stage labels.* MS line 317–318 ("Section 2 proves that…"), 902–903, 1077 are acceptable;
  "We now define…", "We next state exactly…" are mild.
- *Parentheses.* Fine.
- *Lists reveal parallel structure.* The main theorem's enumerated list is not parallel: (i) a
  recovery, (ii) a formula, (iii) a statement about other papers, (iv) an equivalence.
- RM, VG: sentences are direct. VG's second paragraph is a single 200-word block that would
  read better as three sentences per checker.

### Conclusions and open problems

- *End mathematically.* MS: met in the current structure. The numbered body ends with the
  Conclusion; the unnumbered series coda follows; "Verification and trust boundary" is
  Appendix A after the coda; the AI assistance disclosure is still immediately before the
  bibliography, as required. Two remarks on this order. First, the coda now stands between the
  Conclusion and Appendix A, so in the table of sections an unnumbered programme section
  interrupts the paper proper and its appendix; the guide asks only that the coda come "after
  the mathematical conclusion", which holds, but Conclusion, Appendix A, coda would keep the
  paper's own material contiguous and leave the coda as the detachable last item. Second, the
  last substantive page a reader meets is now the verification appendix, which the guide warns
  against as a final impression; with the appendix before the coda this would not arise. The
  cross-reference at line 501 correctly reads "Appendix". The coda ends on an aphorism.
- *Restate the bridge rather than the abstract.* MS: the Conclusion repeats the abstract nearly
  clause for clause.
- *What the construction teaches; proved boundaries versus extensions; concrete open
  problems.* MS: none posed (minor comment 45).

### Revision and review protocol

Items 1–9 are author-side steps. From the reader's side: reading only theorem statements and
section openings (item 1) does *not* at present tell a coherent story, because the statements
depend on undefined terms; this is the single most useful test for the revision. The build is
clean of warnings (item 4).

---

## 7. Recommendation

**Major revision.**

The verifiable mathematics is correct apart from repairable gaps, the attributions I could
check are accurate, and the trust boundary for the one imported computation is essentially
sound. But the manuscript in its present form does not meet the standard of a research paper
in algebraic geometry on three counts.

1. Its headline theorem, once unwound, is a bijection between two four-element sets with a
   group of order 240 acting, expressed as an equivalence of groupoids over all extension
   fields. The geometric fact underneath — that the A_5-invariant pencil is spanned by the Segre
   cubic and a six-nodal "conference" cubic, that the outer involution is the reflection in
   this decomposition, and that the two chordal cubics are √5 s ± 3 c — is not stated, although
   it is simpler, characteristic-free, and more interesting than what is stated.
2. It is not self-contained: one of its two title objects is undefined, the node statement and
   the placement are imported from preprints that cannot be consulted, and part of the main
   theorem is about those preprints.
3. The exposition is burdened by private vocabulary, heavy notation overload and repeated
   scope disclaimers, to a degree that conceals how short the arguments are.

I would be glad to see a revised version organized around the pencil ⟨s, c_B⟩ in its natural
generality, with the F_11 specifics (split twelve-point orbit, companion placement) as an
application, the six-point identity and the mod-2 lattice computation as two short independent
sections with their classical context, and the groupoid statement either removed or reduced to
a remark. Such a paper would be perhaps half the present length and considerably stronger. I
do not recommend rejection, because the corrected core is a clean observation about a
classical configuration and the six-point identity is a nice lemma; I do not recommend minor
revision, because the main theorem has to be restated.
