# Cold referee report: chordal-conference-reconstruction

Manuscript: *Chordal and Conference Cubics: Reconstruction and a Residual C₂-Torsor*
(T. Rudd, December 2026), `papers/chordal-conference-reconstruction/chordal_conference_reconstruction.tex`,
21 pages, with README.md, verification/README.md and the programs under verification/evidence/.

Referee persona: a classical algebraic geometer (Segre cubic, nodal cubic threefolds, invariant
theory). Independent cold read; no earlier review, plan or note was consulted.

Recommendation in one line: **accept after a moderate revision**. I found no mathematical error
in any theorem; the revision concerns framing, classical context, one resolvable "open problem",
one dangling lemma, one characteristic-free citation gap and the end matter.

---

## 1. Summary and contribution

Let G ≅ A₅ act transitively on six points Ω, let A be the five-dimensional sum-zero module over
a field of characteristic ≠ 2, 3, 5, and let S be a G-invariant (up to switching) conference
matrix on Ω, S² = 5I. The paper studies the pencil Π of G-invariant cubics on A.

1. `thm:pencil` (Theorem 1.1). Π = ⟨s, c_S⟩, where s = Σx³ is the Segre cubic and c_S is the
   "triangle cubic" Σ σ_S(T) x_T of the two-graph; the outer coset N∖G (N ≅ S₅) fixes s and
   negates c_S; the chordal members (secant varieties of rational normal quartics) are exactly
   5s ± 3√5 c_S; s has ten nodes and c_S has exactly six nodes, the frame points
   p_ω = [1 − 6e_ω].
2. `thm:frame-determinant` (Theorem 1.2). With P_r = (I + S/r)/2, r² = 5, W_r = im P_r and
   v_ω = P_r e_ω (the six icosahedral axes): det Σ x_ω v_ω⊗v_ω = (5s + 3r c_S)/300 on A, the
   singular quartic is R_r = {[w_ω²] : w ∈ W_r isotropic}, and the determinant of the "cross
   frame" W_{−r} → W_r is a multiple of ĉ_S. Hence s and c_S are the sum and difference of the
   two chordal determinants.
3. `thm:reconstruction` (Theorem 1.3). Aut of the conference cubic is S₅ (all characteristics
   ≥ 7), so it recovers Ω, G, Π; Aut of a chordal cubic is PGL₂ and recovers neither; the
   stabilizer of both chordal cubics is G, of their union N.
4. `prop:torsors`, `cor:chordal-conference`. The pair of chordal members is the contracted
   product of {±√5} and {[S], [−S]}.
5. `lem:sextic`, `prop:twelve-points`. Σw⁴ and Σw⁶ on W_r; the pencil cuts on R_r the twelve
   points fixed by the Sylow 5-subgroups; over 𝔽_q these are all rational points iff q = 11.
6. `lem:aligned-four-sets`. Σ m(αβ)² = 16a + n(n−1)(n−2)(6−n)/6 for any Seidel matrix; at n = 6
   "no aligned four-set" ⇔ conference.
7. `prop:conference-saturation`, `prop:commutator-heart`, `prop:extension-line`,
   `prop:global-negation-frobenius`. For a symmetric conference matrix of order n the least
   (I+S)/2-stable lattice containing ℤⁿ is D_n^∨; D₆^∨/2D₆^∨ is the nonsplit extension of the
   trivial 𝔽₄-line by a natural SL₂(𝔽₄)-module, and S ↦ −S acts on End(H) = 𝔽₄ by Frobenius.

The real contribution is items 2 and the six-node exactness in item 1: an explicit, pleasant
linear-algebra model in which the two Pinardin–Zhang chordal cubics, the Cheltsov–Tschinkel–Zhang
S₅-invariant six-nodal cubic and the Segre cubic are all produced by one 6×6 matrix, with proofs
that are computation-free and uniform in characteristic ≥ 7. The proof of
`prop:conference-nodes` (rank stratification of the cross frame, ending in a fifth divided
difference that contradicts the independence of the six tensors v′⊗v′) is the best page of the
paper.

## 2. Significance and scope; novelty against the classical literature

**What is known.**

- The pencil of A₅-invariant cubics on the non-standard five-dimensional representation and its
  two chordal members: Pinardin–Zhang, arXiv:2508.11496, §6.2, (6.3)–(6.4), over ℂ. I checked the
  source. They write "the pencil consisting of G-invariant cubics" and "there are two G-invariant
  chordal cubics", so both the dimension and "exactly two" are asserted there (without proof).
  The 5A₂ members are their §3.2 and (7.1).
- Aut = S₅ for the six-nodal member: Cheltsov–Tschinkel–Zhang, Prop. 7.3(8) with equation (7.5),
  characteristic zero, by enumeration. Checked.
- Chordal cubic, Aut = PGL₂: Cheltsov–Marquand–Tschinkel–Zhang, arXiv:2505.03986, §5. Checked.
- Determinantal form of six-nodal cubics, nodes = rank-one points: C. Segre, as in Dolgachev,
  arXiv:1501.06432, §3 around (3.1). Checked.
- Ten nodes of the Segre cubic: classical.

**What I verified is new or at least newly made explicit.**

- The basis (s, c_S), i.e. the τ-eigenbasis of Π. I checked by exact computation that in
  Pinardin–Zhang's coordinates (x₆ = −Σxᵢ) one has s = −3(f₁+f₂) identically and
  f₁ − f₂ = −c_S for the Paley matrix in the natural labelling, so `rem:five-cusps` is right
  ("for a suitable sign of S" is needed), and the manuscript's chordal and 5A₂ parameters
  ((3 ± √5)/2 and (8 − 3ζ₆) : 7) agree with (6.4) and (7.1).
- The determinantal identities of `thm:frame-determinant` in the frame of the six axes, and the
  description R_r = {[w_ω²]}.
- The statements and proofs in characteristic p ≥ 7, including a three-line proof of Aut = S₅
  that replaces the subgroup enumeration.

**Assessment.** The pencil, its special members and both automorphism groups are known; the
paper says so plainly and early. The attributions I could check are accurate, and the tone is
generous. The novelty is therefore one of *model and mechanism*, not of classification. That is
a legitimate contribution for a specialised journal (the equiangular-lines/conference-matrix
description of the Cheltsov–Tschinkel–Zhang cubic and of both chordal cubics is, to my
knowledge, not in Coble, Hunt, Dolgachev's *Classical Algebraic Geometry*, Finkelnberg–Werner,
or the Cheltsov school papers), but the title and abstract over-weight the two thinnest
components, "reconstruction" and "residual C₂-torsor" (see Major 1).

**Missing classical context** (these would strengthen the paper and should be cited or remarked):

- *SL₂ plethysm.* A ≅ Sym⁴U for a faithful two-dimensional representation U of the binary
  icosahedral group, and Sym³(Sym⁴U) = Sym¹² ⊕ Sym⁸ ⊕ Sym⁶ ⊕ Sym⁴ ⊕ Sym⁰. The invariants are the
  catalecticant J (Sym⁰) and the image of Klein's degree-twelve vertex form f ∈ Sym¹²U. This is
  the classical reason that dim Π = 2, that one member is chordal, and that every other member
  cuts R_r exactly in the twelve vertices: restriction of a cubic to the Veronese curve is the
  projection onto Sym¹². `prop:twelve-points`(i) and the closing sentence about
  λ¹¹μ − λμ¹¹ are this statement. Similarly Sym²W_r = 1 ⊕ A is Sym²(Sym²U) = Sym⁰ ⊕ Sym⁴, so
  `thm:frame-determinant`(2)–(3) is the classical identification "J = det on traceless symmetric
  3×3 matrices" written in the six-axis frame; and W_r ⊗ W_{−r} = 4 ⊕ 5, so the cross-frame
  space L of `prop:conference-nodes` is the five-dimensional summand of Hom(W_{−r}, W_r) and
  c_S is det restricted to it. None of this is said. A short remark (characteristic zero or
  p > 12) costs half a page and gives the reader the structural reason for each identity.
- *Klein's invariants.* `lem:sextic` is the statement that the six axes form a projective
  2-design (the icosahedron is a spherical 5-design) and that the degree-six invariant of the
  reflection group H₃ = {±g̃} is, modulo q³, the product of the six axis forms (invariant degrees
  2, 6, 10). The proof given is fine and works in characteristic p; the classical identification
  should be stated and Klein cited.
- *Equiangular lines.* The link "conference matrix of order six ↔ six diagonals of the
  icosahedron" is van Lint–Seidel (1966) and Lemmens–Seidel (1973), not Goethals–Seidel (1967)
  alone. The frame-operator language (Gram matrix P_r, tight frame, triple products determining
  the switching class) has a literature in finite frame theory that deserves one sentence.
- *Segre-cubic sources.* Coble, Hunt (*The Geometry of Some Special Arithmetic Quotients*, ch. 3),
  Dolgachev (*Classical Algebraic Geometry*, §9.4) for the ten nodes; Finkelnberg–Werner for
  nodal cubic threefolds; "classical" with no reference is thin for `thm:pencil`(c).
- *The invariant quadric.* `prop:twelve-points`(i) shows R_r ⊂ {Σx_ω² = 0}. That quadric is the
  unique G-invariant quadric, i.e. Pinardin–Zhang's threefold X, and R_r, R_{−r} are their C₄,
  C₄′. Say so; it ties the paper to its main source.

## 3. Correctness

I read every proof line by line and recomputed every constant by hand or by exact machine
arithmetic. Verdicts follow.

**`lem:conference-pair`.** Correct. (i) det −1 = 2² in 𝔽₅ ✓. (ii) I rechecked the switching
D for z ↦ −1/z entry by entry ✓. The proof should say that the three displayed maps generate
PSL₂(5). (iii) pentagon count and orbit–stabilizer ✓.

**`lem:aligned-four-sets` (six-point identity and general n).** Correct. Each four-set
contributes 6 (aligned) or −2 (two negative triples) to the cross term;
n(n−1)(n−2)/2 + 16a − 4·C(n,4) = 16a + n(n−1)(n−2)(6−n)/6 ✓. Equality case ✓. The identity
tr S⁴ = n(n−1)² + 2Σm² ✓.

**`lem:triangle-cubic`.** Correct.

**`thm:frame-determinant` (golden frame determinants).**
(1) Correct: det P_T = (5 + rσ)/100 ✓ (uses 2σ/r³ = 2σ/(5r)); Gram matrix I/5 + J/20 with
eigenvalues 1/5, 1/2 ✓; rank ≡ trace mod p with p ≥ 7 ✓.
(2) Correct: principal-minor expansion and e₃ = s/3 on A ✓.
(3) Correct, with one citation gap: "the secant variety of a rational normal quartic is itself a
cubic hypersurface" is cited to a characteristic-zero preprint but used in characteristic p. No
citation is needed: the cubic det = 0 in the traceless hyperplane is irreducible because its
singular locus, just computed, is a curve; the secant variety of a non-degenerate curve is
irreducible of dimension three and lies in it. (Minor 3.)
Transport to ℙ(A): Σ_ω x_ω P_{ωα}² = x_α/5 on A ✓, so x = 5w².
(4) Correct. θ is a well-defined character because both spaces are odd-dimensional ✓;
d/dt e₃(x + t1) = 4e₂ ✓. The constant can be made explicit: in orthonormal bases
κ_T² = det P_T · det P′_T = (25 − 5)/10⁴ = 1/500, so det M = ± ĉ_S/(10r). (Minor 4.)

**`rem:twisted-form`.** Correct.

**`lem:hankel-singular-locus`.** Correct (I rechecked the five partials, a + 3b, both syzygy
identities and the covering). But it is announced "for later use" and is never used. (Major 3.)

**`thm:pencil` (pencil identification).**
(a) Correct: character values (35, 3, 2, 0, 0), dim 2; the Reynolds-idempotent argument over
ℤ[1/60] ✓.
(b) Correct. "At most two" via Sym⁴U and Schur is sound. Two small silences: the preimage of G
in SL₂ is the binary icosahedral group because −1 is the only involution of SL₂ in odd
characteristic; and the passage from projective to linear equivariance uses that G is perfect.
(c), Segre half: correct; k ≡ 3 mod p with p ≥ 7 forces k = 3 ✓.

**`prop:conference-nodes` (six-node exactness).** Correct and complete. I checked: injectivity
of M on K^Ω/K1; tr(adj M(x)·M(e_ω)) = a_ω b_ω; the support count; the two-equal-values case; the
distinct-values case (D_x is injective on C because a nonzero vector of W′ has at least four
nonzero coordinates, a point the proof uses silently when it calls D_xC a plane); the divided
difference of order five of a polynomial of degree ≤ 4 ✓; the node Hessian
(S°)² = 5I − J, S°1 = 0 ✓. Independently, the bundled Gröbner cross-check over 𝔽₁₁ passes, and my
own Singular run over ℚ (below) is consistent.

**`rem:five-cusps`.** The claim is imported (Pinardin–Zhang, Cheltsov–Marquand–Tschinkel–Zhang II
Lemma 8.3) through the identification s = −3(f₁+f₂), c_S = ±(f₁−f₂), which I verified but which
no bundled program replays. My Singular computation over ℚ gives critical scheme of length 2 at
each of five points of each member, consistent with A₂.

**`prop:torsors`, `cor:chordal-conference` (torsor statements).** Correct; all assertions are
immediate from h_r = 5s + 3r c_S, τs = s, τc_S = −c_S and the integrality of s, c_S.

**`thm:reconstruction` (automorphisms and stabilizers, all characteristics ∉ {2, 3, 5}).**
(a) Correct. Six nodes form a projective frame, so Aut ↪ S₆, and
`lem:triangle-cubic`(ii) + `lem:conference-pair`(iii) give N. Valid for p ≥ 7 with no change.
(b) Correct. Restriction of χ₅ to D₁₀ contains 1 once ✓; X_r(1 − 6e_ω) has eigenvalues 1, 1, −2,
so h_{±r}(p_ω) = −600 ≠ 0 ✓.
(c) Correct. ker θ acts by a scalar on Π, so it preserves X_c and X_r, hence lies in N and then
in G; N_{PGL(A)}(G) = N by Schur ✓; order count for the union ✓.

**`lem:sextic` (twelve-point sextic identity).** Correct. I recomputed u² = 6/5 + 2η/r,
u³ = (8/5)(1 + 2η/r), Σw⁴ = u⁴/8 + 2/25 = (3/10)u², Σw⁶ = u⁶/32 + 2/125 = u³/10, and the
evaluation 13/800 − 1/80 = 3/800 = μρ/(1600r), μ = 6rρ ✓. The invariant-monomial argument on the
plane (i ≡ j mod 5, i + j ∈ {4, 6}) ✓. u ≠ 0 since r ≠ ±1.

**`prop:twelve-points`.** Correct, including (iii): ζ + ζ⁻¹ ∈ K(r), eigenlines rational iff
ζ ∈ K; q + 1 = 12 and 11 ≡ 1 mod 5, √5 = ±4 ∈ 𝔽₁₁ ✓.

**`prop:conference-saturation` (lattice proposition).** Correct. φ² − φ = (S² − I)/4 = m ✓; row
parities ✓ (uses n ≡ 2 mod 4, which should be cited: Belevitch; Goethals–Seidel); coordinate
sum of φ(e_i + e_j) ✓ (the case i = j, needed for the generator 2e_i, is covered by the same
formula but not mentioned); faithfulness in the split case ✓.

**`prop:commutator-heart`, `prop:extension-line`, `prop:global-negation-frobenius`.** Correct.
I checked the generators a, b (b has trace 1, det 1; ab has trace ω, hence order five), the
ranks 1, 0, 0, dim Z¹ = 3, dim B¹ = 2, and the M^G = 0 argument via the homomorphism ε.

**Open problem 1 / `rem:five-cusps`: resolvable.** The manuscript says it does not determine
whether the six listed members exhaust the singular members. A ten-second Singular computation
over ℚ (Jacobian ideal of s + t·c_S in the Paley model, saturated at the irrelevant ideal,
x eliminated) returns the generator

    t (3t² + 1)(5t² − 9),

so in characteristic zero the singular members are exactly s, c_S (t = ∞), the two 5A₂ members
and the two chordal members. Further, the isolated part of the critical scheme has length
10 (t = 0), 20 (3t² + 1 = 0, i.e. 10 per member), and 6 at t = ∞, and none of these points lies
in the base locus; so the degree-80 discriminant vanishes on the pencil to orders 10, 6, 10, 10
at the four members with isolated singularities and therefore to order 22 at each chordal
member, which is the number the manuscript offers conditionally. I ran this as a referee's
check, not as a certificate; the author should replay it, record it under the reproducibility
conventions, and convert the remark and the first open problem into a statement with a clear
trust boundary (and keep "each characteristic p ≥ 7" as the open part). (Major 2.)

**Attributions: sources obtained and checked.** Pinardin–Zhang (§3.2, §6.2 (6.3)–(6.5), §7 (7.1));
Cheltsov–Tschinkel–Zhang Prop. 7.3(8); Cheltsov–Marquand–Tschinkel–Zhang chordal §5;
Dolgachev §3; Rauschning–Slodowy (Δ² = 5·Id commuting with G, outer automorphism: present; page
numbers not checked against the journal pagination); Gillespie §2.2 (quotes Taylor
Prop. 3.1) and the coherent/incoherent vocabulary; Huck Remark 3.1; Baake–Grimm §4.5;
Hartlieb (Klein cubic and A₅: present; I did not verify "§6.3").

**Not obtained (unverified by me).** Taylor 1977 (seen only through Gillespie);
Iranmanesh–Askari Farsangi Theorem 2.4; Bleher §3.3; Chapman; Haemers–Parsaei Majd;
Howard–Millson–Snowden–Vakil §§1.1–1.6; Goethals–Seidel; Bussemaker–Mathon–Seidel (in cache,
not opened); Cheltsov–Marquand–Tschinkel–Zhang II Lemma 8.3 (seen only as quoted by
Pinardin–Zhang); Marvel–Strogatz–Kleinberg. On the last: in the six-point conference two-graph
every edge lies in two balanced and two unbalanced triangles (m(αβ) = 0), so a single sign flip
leaves the energy unchanged. Whether this is a "jammed state" depends on whether that paper's
definition is strict; the author should check the definition against the source or delete the
aside (Minor 8).

**Trust boundary.** `make check`'s four evidence programs pass here
(FRAME_DETERMINANTS_REPLAYED, EXACTLY_SIX_REDUCED_NODES, PLACEMENT_REPLAYED, export PASS), and
verification/sparse_shadow_export.sha256 verifies from the paper directory. The appendix's
claim "No proof uses a computation" is accurate for the numbered sections. Two statements do
rest on something other than a proof in the text: the characteristic-zero 5A₂ claim of
`rem:five-cusps` (citation plus an unreplayed change of basis) and the coda's placement
paragraph (trusted execution of a companion's stored code, correctly labelled as such).

## 4. Exposition and organization

Strong points: the three main theorems are stated on pages 1–3 with all hypotheses; the
paragraph after `thm:frame-determinant` gives the picture (frame operator, cross frame, sum);
proofs are short, exact about where each hypothesis on the characteristic enters, and free of
filenames; "Earlier work" separates known object from new statement cleanly.

Weak points:

- The paper is three papers of unequal weight under one title: the cubic pencil (Sections 2–6),
  a counting lemma on Seidel matrices (`lem:aligned-four-sets`), and a lattice/modular-
  representation section (Section 7). The link between the third and the first is only that
  both involve S; `prop:global-negation-frobenius` is then used to put "three two-element sets
  on one footing", which is rhetoric, not mathematics: the 𝔽₄ statement constrains nothing about
  the cubics.
- The introduction has no strategy paragraph saying where the difficulty lies. It lies in
  `prop:conference-nodes` (exactness of six nodes) and in the "at most two" half of
  `thm:pencil`(b); everything else is linear algebra. The README "Method" section does this job
  better than the manuscript.
- The end matter runs: conclusion, programme coda with a five-line verse and a map, verification
  appendix, disclosure. The last mathematical impression is a file list.

## 5. Comments

### Major

1. **Title, abstract and Section 5 over-weight the torsor.** `prop:torsors` says that
   [5s + 3r c_S] depends on (r, [S]) up to simultaneous sign. That is the formula for h_r read
   aloud; calling it "the residual C₂-torsor of the title" promises more than is delivered, and
   `cor:chordal-conference`(i)–(iii) are restatements of τs = s, τc_S = −c_S. Likewise
   "reconstruction" in `thm:reconstruction`(a) is the remark that a variety determines its
   singular set and its automorphism group. I recommend: retitle around the actual content
   (e.g. the icosahedral cubic pencil and golden frame determinants of the conference matrix);
   demote Section 5 to a remark of ten lines after `thm:pencil`; keep `thm:reconstruction` but
   present (a) as "Aut(X_c) = S₅ in every characteristic ≥ 7" with the recovery statements as a
   corollary.

2. **`rem:five-cusps` and Open Problem 1 (Section 8) are decidable by a routine elimination**,
   and I obtained t(3t² + 1)(5t² − 9) over ℚ (Section 3 above). State the list of singular
   members in characteristic zero as a result with its trust boundary, state the discriminant
   multiplicities 10, 6, 10, 10, 22, 22, and restrict the open problem to positive
   characteristic. As written, the paper leaves open the first question any reader of
   `thm:pencil` asks.

3. **`lem:hankel-singular-locus` is unused.** "For later use we record…" is followed by no use;
   no later statement mentions the Jacobian scheme of a chordal cubic. Either use it (for
   instance to state in `thm:pencil`(b) that the singular scheme of X_r is the reduced curve
   R_r, in characteristic ≠ 2, 3) or delete the lemma and the paragraph introducing H.

4. **Supply the classical frame (Section 2 above):** Sym³(Sym⁴U), Klein's f₁₂ and the
   degree-six H₃ invariant, Sym²W = 1 ⊕ A, W ⊗ W′ = 4 ⊕ 5, and the identification of
   {Σx² = 0} with Pinardin–Zhang's quadric. Without it the determinant identities look like
   coincidences of constants; with it, "the constants have one source" becomes a theorem the
   reader understands. Add the references listed there (van Lint–Seidel, Lemmens–Seidel, Klein,
   Hunt or Dolgachev's book for the Segre cubic).

5. **Cohesion of Section 7.** Either make the mod-2 module do work for the geometry (I do not
   see how) or present Section 7 as an appendix-like complement and remove the claims of
   unification in the abstract's last sentence, in the paragraph after
   `prop:global-negation-frobenius`, and in the conclusion ("the same operator, halved and
   shifted…"). `prop:conference-saturation` for general n is elementary (row-sum parity); it is
   fine as a proposition but should not be advertised in the abstract at the level of the
   cubic theorems.

6. **Coda.** (i) The placement paragraph asserts a fact over 𝔽₁₁ about another paper's object on
   the strength of a "trusted execution"; a reader of this paper cannot assess it. Move it to
   the companion, or state it as a remark there and cite it. (ii) The verse will not survive a
   journal's copy-editing and adds no mathematics; I would remove it. (iii) The figure caption
   states "Paper II [produces] a chordal cubic" as fact; its only support is (i).

### Minor

1. `thm:pencil`(b), proof: say why the lift is the binary icosahedral group (−1 is the unique
   involution of SL₂) and that projective equivalence of Sym⁴U and A is linear because G is
   perfect. Cite a source for the two faithful degree-two characters.
2. `lem:conference-pair`(ii), proof: add "these generate PSL₂(5)".
3. `thm:frame-determinant`(3), proof: replace the citation for "the secant variety is a cubic"
   by the irreducibility argument (Section 3 above); the cited preprint works in characteristic
   zero.
4. `thm:frame-determinant`(4): give the constant, det M = ± ĉ_S/(10r) in orthonormal bases,
   from κ_T² = det P_T · det P′_T = 1/500.
5. `prop:conference-nodes`, distinct-values case: state that D_x is injective on C.
6. `prop:conference-nodes`: note the converse of `lem:triangle-cubic`(i): a square-free cubic
   Σ ε_T x_T with ε_T = σ_S(T) is translation-invariant, i.e. singular at all six frame points,
   iff m ≡ 0 iff S is a conference matrix. So the twelve conference two-graphs give exactly the
   six-nodal cubics of this sign shape on the frame, six up to sign, one for each of Sylvester's
   synthematic totals. This is the natural bridge to Cheltsov–Tschinkel–Zhang's
   five-parameter family (7.4).
7. `thm:reconstruction`(b): "classical" for Aut(X_r) = PGL₂ in characteristic p; the proof given
   is self-contained, so say that it is and drop the dependence.
8. Paragraph after `lem:conference-pair` (social balance): tangential; verify the definition of
   "jammed" (strict or not) or delete.
9. `prop:conference-saturation`: cite the source for n ≡ 2 (mod 4); mention i = j in the D_n
   step.
10. `prop:extension-line`: H¹(SL₂(4), natural) = 𝔽₄ is classical; cite it alongside the direct
    computation.
11. `lem:sextic`: name the statement (2-design; Klein's degree-six invariant).
12. Section 2 conventions: "as |G| is invertible, A is absolutely irreducible" deserves the
    half-line reason (reduction of an ordinary irreducible in coprime characteristic).
13. Open Problem 2 (Klein's cubic): the member is a smooth, hence generic-looking, point of the
    pencil over ℚ(√−11); say whether its parameter is known in Pinardin–Zhang's or Hartlieb's
    coordinates. As posed, "locate it" is again a finite computation.
14. Bibliography: Dolgachev's paper appeared in *From Classical to Modern Algebraic Geometry*
    (Birkhäuser, 2016); the key says 2016, the entry 2015 arXiv only. Taylor 1977 has no DOI.
15. "The constants have one source." (after `thm:pencil`) and "One operator governs the
    configuration." (Section 8) are slogans; the mathematics that follows each says it better.
16. Abstract: "found by Pinardin and Zhang" should carry "over ℂ" as the README does.

## 6. Conformance with papers/style-guide.md

Excluded from this check, as instructed: wording of the AI assistance disclosure, the README
"AI assistance" section, and the License/Citation blocks.

Each entry gives the style-guide item, then the verdict for the manuscript and abstract (M) and
for the README and verification guide (R).

1. **Stylistic model (idea early, calm tone).** M: conforms; no self-advertisement, no hedged
   claims. R: conforms.
2. **Governing principles (hierarchy, natural strength).** M: partial; the torsor and 𝔽₄
   material receive headline weight above their content (Major 1, 5). R: same weighting in the
   lede.
3. **Layered exposition, first-use glosses.** M: conforms (Seidel matrix, two-graph, switching,
   chordal cubic, signed lift are glossed); "contracted product" is not. R: conforms.
4. **Two-track architecture.** M: partial; no conceptual overview or strategy paragraph, though
   the model case (icosahedral axes) follows `thm:frame-determinant` well. R: the README
   "Method" section supplies the overview the manuscript lacks.
5. **Abstract diagnostic.** M: partial; object and theorem are clear, but the mechanism sentence
   carries formulas and proof detail, and the last third reads as a contents list of Sections 2
   and 7.
6. **"We prove"; README lede identical in substance to the abstract.** M and R: conform. The
   README says "over ℂ" for Pinardin–Zhang where the abstract does not (Minor 16).
7. **Default opening sequence.** M: steps 1–3 and 5 present; step 4 (strategy of proof, where
   the difficulty lives) is missing.
8. **Programme papers.** M: conforms; no banner or ordinals in the front matter or numbered
   sections, ordinals confined to the unnumbered coda and its map; companions are named by
   title there. R: conforms (programme list in its own section).
9. **README math.** R: conforms; Unicode in running text, inline math only for D_n^∨, braced.
10. **README DOI and citation hygiene.** R: conforms; single concept badge, "Originally
    published" with the v1 DOI, no version badge, no pre-deposit disclaimer.
11. **Theorem and proof architecture.** M: mostly conforms; semantic labels throughout, no
    `\tag`, no typed equation numbers, no filenames or hashes inside proofs. Lapses: classical
    inputs enter mid-proof unannounced in `thm:pencil`(b) (binary icosahedral characters) and
    `thm:frame-determinant`(3) (secant cubic); `thm:pencil`(b) lacks an orienting sentence;
    the unused `lem:hankel-singular-locus` (Major 3) and the social-balance aside (Minor 8) are
    secondary branches. `prop:conference-nodes` has clear stage headings and is a model of the
    guide's "separate conceptual reduction from finite exclusion".
12. **Computational and formal evidence.** M and R: conform on categories; proved, cited,
    replayed, cross-check and trusted execution are distinguished once, in the appendix and in
    the README table. Partial on particulars: entry point, expected terminal lines and the
    fixed pseudorandom sequence are given; Python version, run time and archival version are
    not, and the Makefile takes python3 from the unpinned registry `nixpkgs` while TeX is
    flake-pinned. R: icosahedral_stabilizer_tower.py and its JSON "certify no claim in this
    manuscript"; remove them from the package or say why they ship.
13. **No process details.** M and R: conform; a grep for the guide's process words finds only
    the disclosure.
14. **Literature, novelty, tone.** M: conforms on accuracy and generosity for what is cited;
    classical references are missing (Major 4); novelty is stated once and neutrally. Minor
    lapse: the Segre/Dolgachev determinantal attribution is repeated after
    `prop:conference-nodes`. R: conforms.
15. **Terminology and notation.** M: conforms, with two reuses: H is the Hankel cubic in
    Section 3 and the binary module in Section 7; M is the cross-frame map and D₆^∨/2D₆^∨.
16. **Title case and date.** M: conforms ("C₂-Torsor"; "December 2026" with no qualifier).
    R: byline conforms.
17. **Figures and tables.** M: the only figure is the programme map; its caption defines the
    arrows; acceptable in a coda. R: table columns are aligned.
18. **Sentence and paragraph discipline.** M: good; no banned phrase, no cluster of the flagged
    vocabulary. Two slogans (Minor 15); "on one footing" is a metaphor standing in for a
    logical relation. R: conforms.
19. **Conclusions and open problems.** M: partial. The conclusion restates the bridge and gives
    four concrete problems, but Problem 1 is not open in characteristic zero (Major 2), and the
    document then ends administratively: coda, verification appendix, disclosure. Place the
    verification material before the conclusion or before the coda.
20. **Revision protocol, clean build.** M: the log shows no overfull or underfull boxes and no
    warnings. R: the four evidence programs pass and the hash list verifies from the paper
    directory.

## 7. Editorial recommendation

**Accept after moderate revision.**

Reasons for acceptance: every statement I tested is correct, including all constants; the
proofs are complete, short and uniform in characteristic ≥ 7; the six-node argument and the
frame-determinant identities are attractive and, as far as I can determine, not in the
literature; credit to Pinardin–Zhang, Cheltsov–Tschinkel–Zhang, Segre/Dolgachev and
Rauschning–Slodowy is accurate and prominent; the computational material is clearly fenced off
and replays.

Reasons the revision is more than cosmetic: (i) the paper's stated headline (reconstruction and
a residual torsor) is its least substantial part, and the title, abstract and Section 5 should
be rebalanced toward the determinantal model; (ii) the list of singular members in
characteristic zero should be settled, not posed, since an elimination gives
t(3t² + 1)(5t² − 9); (iii) the classical SL₂ and Klein-invariant explanation of the pencil and
of the twelve points is missing and belongs in the paper; (iv) the unused Hankel lemma, the
characteristic-zero citation used in characteristic p, and the coda's placement paragraph and
verse need to be dealt with; (v) Section 7 should be presented as a complement, without the
claim that it unifies anything.

None of these requires new mathematics beyond one recorded computation. I would be glad to see
the revised version and do not need to referee it again unless the theorem statements change.
