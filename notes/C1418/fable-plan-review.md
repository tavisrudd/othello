# C1418: independent review of the major-revision plan for chordal-conference-reconstruction

Lane: `clebsch`. Date: 2026-12-09. Reviewer: fresh Fable agent, persona classical invariant
theory / A₅- and S₅-invariant cubics. Read: the manuscript and its README, the referee report
(`notes/C1414/cold-referee-report.md`), the plan (`notes/C1418/revision-plan.md`) and its checks,
`papers/style-guide.md`. No other notes read. No literature fetched: every literature statement
below is from memory and is an audit target, not a finding.

Plan line numbers are those of `revision-plan.md`. "Verified" means re-derived by hand here;
"replayed" means I ran a script.

Review scripts added in `notes/C1418/checks/` (planning evidence only; uncommitted):

| Script                   | SHA-256 prefix   | Replay                                                                 | Outcome                                                                                                              |
| ------------------------ | ---------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `review_base_locus.py`   | cb877d476f66cc4a | `python3 -I review_base_locus.py 11 19 29 31`                          | the singular quartic of each chordal member meets V(s) and V(c) in 12 F_p-points at p = 11, 31; 0 at 19, 29          |
| `review_nodal_system.py` | 8966cbe9b1b5d9f5 | `uv run --no-project --with sympy python -I review_nodal_system.py`    | cubics on A singular at the six frame points: dimension 5, spanned by the six conference cubics, one signed relation |
| `review_klein_member.py` | 65e2dbb230952913 | `uv run --no-project --with numpy python -I review_klein_member.py 23` | Klein's cubic has the affine point count of exactly the members t = ±2, ±4 of s + t·c over F₂₃                       |

---

## 1. The repairs: mathematics, closure, residual dependence

### 1.1 Identities verified

1. **Golden Gram determinant and pencil formula (R4(2), plan l.293–296, l.308–311).** Verified by
   hand. Diagonal 1/2, off-diagonal ±1/(2r): det = 1/8 − 3/40 + σ_T/(20r) = 1/20 + σ_T r/100.
   On A, e₃ = s/3, so Σ_T det(P_r)_T x_T = s/60 + r c/100 = (5s + 3r c)/300 = r(r s + 3c)/300.
   Correct in every characteristic outside {2, 3, 5}.
2. **Cross frame (R4(4)).** det(P_r)_T·det(P_{−r})_T = (1/400)(1 − 1/5) = 1/500: verified. The
   "two-line sign argument" the plan still owes (l.319) is Jacobi's complementary-minor identity:
   the stacked 6 × 6 matrix of orthonormal coordinates of W_r and W_{−r} is orthogonal, so
   det V_T = ±det V'_{Tᶜ} with a sign depending only on T, and σ(Tᶜ) = −σ(T) for the order-six
   conference two-graph (replayed in `review_base_locus.py`, first line).
3. **s = (h_r + h_{−r})/10, c = (h_r − h_{−r})/(6r).** Verified.
4. **General-n six-point identity (U8).** Verified by hand: Σ_pairs m² = n(n−1)(n−2)/2 +
   2[6a − 2(C(n,4) − a)] = 16a + n(n−1)(n−2)(6−n)/6, using that a four-set has 0, 2 or 4 negative
   triples. Since m(xy) = S_xy (S²)_xy, the bound a ≥ n(n−1)(n−2)(n−6)/96 with equality iff
   S² = (n−1)I is correct, and tr S⁴ = n(n−1)² + 2Σm² makes it the fourth-moment bound. Present as
   a reformulation, as the plan says.
5. **Automorphism groups (R6(a), (b)).** Verified. Restriction of squarefree cubics to A is
   injective (e₁·q is squarefree only for q = 0), so a permutation π has πc_S ∝ c_S iff
   π[S] = [±S]; the stabilizer has order 120. Aut(X_h) = PGL₂ because the singular quartic spans
   ℙ⁴ and is embedded by a complete linear system. Both are characteristic-free, but (a) rests on
   "exactly six singular points" (see 1.3).
6. **Why 11 (R6(c)).** Correct, with one missing hypothesis: over F_q the quartic R_r is defined
   only when 5 is a square in F_q. State "let q be a prime power with 5 ∈ F_q^{×2}".
7. **Quadratic-order recasting (R7 item 2, plan l.184–188, abstract l.586–589).** Correct only when
   n − 1 is not a perfect square. **Error:** symmetric conference matrices exist with n − 1 an odd
   square (n = 10 from Paley q = 9; n = 26; n = 50). There Z[φ_B] ≅ Z[x]/(x² − x − (n−2)/4) is an
   order in ℚ × ℚ, not in a field, and "2 inert or split in ℚ(√(n−1))" is meaningless. The mod-2
   statement is still right (n − 1 ≡ 1 mod 8, so F₂ × F₂). Fix: state the ring as
   Z[x]/(x² − x − (n−2)/4), discriminant n − 1, and the dichotomy as x² + x + m̄ irreducible or
   split over F₂ (m = (n−2)/4), adding "the ring of integers of ℚ(√(n−1)) when n − 1 is
   squarefree". The abstract draft must change accordingly.

### 1.2 Repair by repair

| Repair | Mathematics                    | Closes its referee comment?        | Residual dependence or defect                                                                                                       |
| ------ | ------------------------------ | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| R1     | right                          | yes (M4, minor 6, 17)              | none                                                                                                                                |
| R2     | right (char ≠ 2, 3)            | yes                                | none                                                                                                                                |
| R3     | (a), (c) right; (b) overstated | M1 yes                             | (b) says "singular along a curve"; the cited proof only bounds *chordal* members. See 1.3 item 1                                    |
| R4     | right                          | M1 "explain the 8": yes            | remark naming "the old `prop:outer-pencil-action`" is version history; delete (style guide, no process details)                     |
| R5     | right but thin                 | M2 only partly                     | still a four-part theorem for two lines of linear algebra; (c) misworded; "dictionary to the previous version" is process narration |
| R6     | right                          | M3 yes                             | (a) depends on node exactness; (c) needs 5 ∈ F_q^{×2}                                                                               |
| R7     | right except the square case   | M7 yes after the fix in 1.1 item 7 | quasilattice audit still open                                                                                                       |
| R8     | n/a                            | M4 yes                             | Appendix A then certifies only a coda remark: say so in its first sentence                                                          |
| R9     | n/a                            | yes                                | s is now the Segre cubic: rename the generators s, t of `prop:extension-line`                                                       |

### 1.3 Defects in the repairs

1. **R3(b) overreach (plan l.257–259, l.271–272).** "f defines a cubic singular along a curve iff
   5b² = 9a²" needs every member with non-isolated singularities to be chordal. The at-most-two
   argument of `lem:two-chordal-lines` assumes a G-stable rational normal quartic. Either state
   (b) for "chordal cubic (secant variety of a rational normal quartic)", which is what is proved,
   or add the classification step (the plan defers it to U3, l.492–494, without noticing that
   Theorem A already uses it). Recommended: state (b) for chordal members; put "no other member
   has non-isolated singularities" in the census remark with its own proof or citation.
2. **Node exactness is not yet in-paper, and the plan's shortcut is incomplete (l.173–180).** The
   plan says the rank-one points of the cross-frame image L are the six frame points "because
   every three v_ω are independent". That does not follow in one step. Both halves have short
   structural proofs, which remove the Gröbner dependence and the mystery-ledger entry:
   - *L^⊥ has no rank-one tensor.* For a ∈ W_r, b ∈ W_{−r}, ⟨a ⊗ b, v_ω ⊗ v'_ω⟩ = a_ω b_ω. So
     a ⊗ b ∈ L^⊥ iff a_ω b_ω = κ for all ω. Summing, 6κ = a·b = 0, so a and b have disjoint
     supports. A nonzero vector of W_{±r} has at most two zero coordinates (three independent
     v_ω), so each support has at least four elements: contradiction. Characteristic-free.
   - *Rank-one points of L.* M(x) = P_r D_x P_{−r} has rank ≤ 1 iff C = {c ∈ W_r : D_x c ∈ W_r}
     has dimension ≥ 2 (x modulo constants). If x repeats a value λ at α, β: take ω ∉ {α, β} and
     c ∈ C with c_ω = 0; then (D_x − λ)c ∈ W_r has three zeros, so vanishes, so x = λ on at least
     four coordinates; shifting, x∘c = 0 for all c ∈ C, and a generic c ∈ C has at most one zero,
     so x is a frame point. If x has six distinct values: C ∩ (D_x − λ)C ≠ 0 gives c₀ with
     W_r = {p(x)∘c₀ : deg p ≤ 2}; c₀ has no zero (else a nonzero vector with three zeros), so the
     six points [v_ω] ∈ ℙ(W_r) lie on a conic, contradicting Theorem B(2) (the six v_ω ⊗ v_ω span
     Sym²W_r). I checked each step by hand, not by machine; have the revision task write it out
     and keep the existing certificate as a cross-check.
   Geometrically: ℙ(L) is a ℙ⁴ meeting the Segre variety ℙ² × ℙ² ⊂ ℙ⁸ (degree six) in six reduced
   points, the classical determinantal picture of six-nodal cubic threefolds (C. Segre), and
   W_{−r} = W_r^⊥ is the Gale transform (Coble association) of the six points [v_ω]. Cite, do not
   claim.
3. **Theorem C is still dressed up (M2 only half closed).** After Theorems A and B, parts (a), (b),
   (d) are linear algebra in the basis (s, c_S). Demote to a corollary of a few lines. Part (c):
   "Galois acts on chordal forms as τ" is true for the normalized forms h_r and for the chordal
   *members*, false for λh_r with λ ∉ K; "up to the scalar λ … K-rational" is not a statement.
4. **The true-strength form of the old headline is a three-torsor statement, which the plan does
   not state.** Let T_ch = the two chordal members, T₅ = {r : r² = 5}, T_conf = {[S], [−S]}. Since
   P_r(S) = P_{−r}(−S), the chordal member [5s + 3r c_S] depends only on the class of (r, S) under
   simultaneous sign, so T_ch = T₅ ∧ T_conf canonically. N/G acts on T_ch and T_conf and trivially
   on T₅; Gal acts on T_ch and T₅ and trivially on T_conf. This one proposition is the exact
   content of "residual C₂-torsor distinct from the global-negation torsor", extends to the
   lattice section (T_conf ≅ {ω, ω²} ⊂ F₄), and identifies T_ch with the golden idempotents
   {P} and eigenspaces {W}. It keeps the paper's title true.
5. **Klein question answered too quickly (plan l.109–111).** The 5-dimensional irreducible
   character of PSL₂(11) restricts to A₅ as (5, 1, −1, 0, 0) = χ₅. So Klein's cubic threefold *is*
   a member of Π in A₅-adapted coordinates over ℚ̄ (presumably over ℚ(√−11)); replay at p = 23
   finds exactly four members s + t·c, t = ±2, ±4, with Klein's point count. `klein.py` tested the
   monomial model Σz_i²z_{i+1}, whose lattice has reducible reduction mod 11, so its single
   singular point says nothing about the A₅-stable lattice. In that lattice PSL₂(11) acts on
   A ⊗ F₁₁ irreducibly (so as Sym⁴), the invariant cubic line is one-dimensional (`checkE`: the
   other chordal member has stabilizer G), and the reduction of Klein's cubic is therefore
   expected to be the chordal cubic. Status: the membership is a character computation; the
   reduction statement is a conjecture with a clear proof route (find t_K; check t_K² ≡ 9/5 mod
   the prime over 11). Do not record "settled negative". Likely known (Adler; Edge, "Klein's
   encounter with the simple group of order 660"; possibly Pinardin–Zhang §6): audit.

### 1.4 Companion dependence after the plan

Clean except: (i) Theorem A(c) and R6(a) rest on node exactness, whose current proof imports a
Hessian from `clebsch-rigidity` (`prop:nodes-mod-eleven`); item 2 above removes this. (ii) The
two "old version" remarks (R4 l.323–324, R5 l.363–366) are not companion dependence but are
history; drop or move to the README. (iii) U8's seven-point sharpness is companion context; the
plan correctly sends it to the coda. (iv) The appendix still executes pinned companion code; fine
if the first sentence says it supports no numbered statement.

---

## 2. The upgrades

| ID  | Verdict                                                                                  | Likely prior art (from memory; audit before any claim)                                                                                                              |
| --- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| U1  | adopt; this is the main gain                                                             | Pinardin–Zhang for ℂ                                                                                                                                                |
| U2  | adopt as mechanism; claim only "we observe"                                              | Sym⁴U ≅ Sym²₀(Sym²U) with catalecticant = det is classical; icosahedral ETF Gram (I + S/√5)/2: Lemmens–Seidel, Waldron's frames book; Rauschning–Slodowy for W_{±r} |
| U3  | remark only, char 0, after reading Pinardin–Zhang §6 in full                             | Pinardin–Zhang; Cheltsov–Tschinkel–Zhang on singular cubic threefolds (5- and 6-nodal with group actions); Cheltsov–Marquand–Tschinkel–Zhang                        |
| U4  | adopt in all characteristics, with the proof below                                       | light audit: Pinardin–Zhang, Cheltsov–Tschinkel–Zhang                                                                                                               |
| U5  | adopt, in the three-torsor form (1.3 item 4)                                             | none expected                                                                                                                                                       |
| U6  | adopt, with Klein's form (3.1)                                                           | Klein's f = zw(z¹⁰ + 11z⁵w⁵ − w¹⁰) is classical                                                                                                                     |
| U7  | adopt the ring statement after the square-case fix; n = 6 priority sentence: expect none | Elser; Rokhsar–Mermin–Wright; Levitov–Rhyner; Moody–Patera; Conway–Sloane (icosians); Baake–Grimm; Chapman forward citations                                        |
| U8  | adopt as a remark                                                                        | Taylor (coherent quadruples); Iranmanesh–Askari Farsangi; Greaves et al. on Seidel spectra                                                                          |
| U9  | drop or one sentence                                                                     | Klein; Meyer                                                                                                                                                        |
| U10 | adopt, with better problems (3.4)                                                        | n/a                                                                                                                                                                 |
| U11 | see Q1                                                                                   | n/a                                                                                                                                                                 |

Where each named source is likely to bite:

- **Pinardin–Zhang §6.** Read at `partial` depth only. They list the short orbits precisely to
  find the singular members, so expect the Segre member, the six-nodal member, the five-nodal
  members and perhaps the Klein member to be there. Theorem A(a), (c) and all of U3 must be
  attributed after a `full` read of §6. This is the first audit and gates the abstract.
- **Cheltsov–Tschinkel–Zhang** (singular cubic threefolds; Segre cubic and Burkhardt quartic).
  Automorphism groups of six-nodal cubics in general position and the non-standard S₅ ⊂ S₆ on the
  Segre cubic: R6(a) (Aut X_c = S₅) is probably a line in their tables.
- **Dolgachev, Classical Algebraic Geometry (Segre cubic primal; determinantal cubics);
  Dolgachev–Ortland; Coble; Eisenbud–Popescu on the Gale transform.** For the determinantal
  six-nodal picture and association. Attribution only.
- **Hunt.** Segre cubic, its ten nodes and fifteen planes, S₆ and the outer automorphism. Cite for
  Theorem A(c) Segre half and Aut V(s) = S₆.
- **Howard–Millson–Snowden–Vakil.** Already cited for the outer dictionaries; check whether their
  matching coordinates give the five-space of 3.2.
- **Cheltsov–Shramov; Cheltsov–Kuznetsova–Shramov (Coble fourfold, S₆-invariant quartics).** The
  quartic analogue of this pencil; cite as the neighbouring object, check for the cubic pencil.
- **Collino; Allcock–Carlson–Toledo.** Chordal degeneration ↔ hyperelliptic genus-5 curves
  branched at twelve points (3.3).
- **Frame theory and quasicrystals.** P_r Z⁶ is the standard icosahedral cut-and-project module;
  "the six v ⊗ v form a basis of Sym²" is the maximal-ETF/2-design property. U2's frame language
  and U7's n = 6 case are known objects; the paper's contribution is the link to the cubic pencil.

Risk ranking: U3 (known + incomplete proof) > U7 n = 6 sentence > U2 novelty wording > U4.

---

## 3. What the plan misses

### 3.1 Why 11, structurally

Replayed: R_r ∩ V(s) = R_r ∩ V(c) = Z₅ (twelve rational points at p = 11, 31; none at 19, 29).
Reason: a point of R_r is x_ω = (v_ω·w)² with w isotropic, so s|_{R_r} = Σ_ω (v_ω·w)⁶ is a
degree-12 icosahedral invariant binary form, i.e. Klein's vertex form
f = zw(z¹⁰ + 11z⁵w⁵ − w¹⁰) up to scalar (nonzero because the six axes are not a 6-design; the
replay confirms). Hence:

1. Z₅ is the base locus of the pencil on each singular quartic: an intrinsic description using no
   group theory.
2. f ≡ zw¹¹·(−1) + z¹¹w (mod 11) is the product of all F₁₁-rational linear forms. This is "why
   11": Klein's coefficient 11. U6's counting statement becomes a corollary, and over F₁₁ every
   rational point of R_r lies on every member of the pencil.
3. A₅ ⊂ PSL₂(11) of index 11 (Galois) and the Klein member (1.3 item 5) are the same phenomenon.

### 3.2 The outer five-space

Replayed: the cubics on A singular at the six frame points form a 5-dimensional space, spanned by
the six conference cubics (one per transitive A₅, up to sign) subject to one signed linear
relation. So this space is the outer-twisted S₆-module, ℙ of it is the classical 4-parameter
family of six-nodal determinantal cubics, and the six [c_S] are *its* frame points. This is the
structural reason X_c is the member with S₅ symmetry and explains the appearance of the outer
automorphism without groupoids. One proposition, proof by the replayed linear algebra plus the
character of S₆; expect it in Coble/Dolgachev/HMSV in other words.

### 3.3 The five-nodal members and the multiplicity 27

- V₅ = Ind_{A₄}^{A₅} ω: the orbit Σ₅ is a coordinate simplex in a monomial basis over K(√−3), and
  the member singular there is a squarefree cubic in those coordinates. That is the proof of U3's
  linear-condition step and a "five-point picture" dual to the six-point one.
- 27 is not a mystery if the census holds: deg disc = 80, τ-symmetry, and multiplicity = number
  of nodes at nodal members whose nodes avoid the base locus (true at s and c: c(Segre point) ≠ 0,
  s(p_ω) ≠ 0; check at the five-nodal members). Then 80 = 10 + 6 + 5 + 5 + 2m. Note the base
  surface V(s) ∩ V(c) is singular at the 24 points Z₅ ∪ Z'₅, so no Euler-characteristic shortcut.
- Door: by Collino and Allcock–Carlson–Toledo, the limit of intermediate Jacobians at a chordal
  member is the Jacobian of the hyperelliptic curve branched over R ∩ (pencil direction) = Z₅,
  i.e. y² = f, the genus-5 icosahedral curve; over F₁₁ it is y² = x¹¹ − x. Open-problem material
  only.

### 3.4 Simpler or stronger statements in reach

1. **U4 without Dickson or closed-subgroup classification, any characteristic ∉ {2, 3, 5}.** Let H
   be the projective stabilizer of both chordal members. H acts on Π diagonally in (h_r, h_{−r});
   the ratio of eigenvalues is a character χ of H. ker χ fixes every member, so lies in
   Aut(X_c) = N and fixes [h_r], so ker χ = G. Thus G ⊲ H, and N_{PGL(A)}(G) = N because the
   projective centralizer of G is trivial (G perfect, A absolutely irreducible) and Aut(G) = S₅.
   So H ⊂ N, H = G; the unordered pair has stabilizer N. Depends only on R6(a). This replaces plan
   l.143–148 and l.499–506 and removes risk 3 for U4.
2. **The twisted form in R4's remark is explicit.** The G-invariant form on W_r is unique up to
   scalar, so R_r is the conic x² + y² + z² = 0 over K(√5): the conic of the icosian (Hamilton)
   quaternion algebra, unramified at every finite place of ℚ(√5). It has a K(√5)-point iff −1 is a
   sum of two squares there. One sentence; ties U2 to the icosian literature of U7.
3. **Lattice ↔ cubics.** P_r Z⁶ ⊂ W_r is the icosahedral Z[τ]-module; "the eigenspaces of φ_S are
   W_{±r}" (R7 item 6) should say this and cite the quasicrystal literature rather than present
   n = 6 as new.
4. **Better open problems for U10:** (i) the Klein member: its parameter t_K and the reduction to
   the chordal member at 11; (ii) the chordal multiplicity 27 and the limit curve y² = f; (iii)
   Paley analogues on q + 1 points; (iv) characteristic 5, where r = 0 and the two chordal members
   collide with the Segre member.

### 3.5 Framing

Lead with one sentence that carries everything: "the six axes of the icosahedron give a basis
v_ω ⊗ v_ω of Sym²W; in that basis det is 5s + 3√5·c." Theorem order B → A → D, with the present
Theorem C as a corollary plus the three-torsor proposition. Theorem D (with U4) is the
reconstruction theorem: the conference cubic, or the chordal pair, reconstructs the icosahedral
configuration; one chordal cubic does not; the obstruction is T₅.

### 3.6 Risks to the paper's identity in the series

1. The paper is released under a concept DOI with companions citing its title and its "marked
   six-axis carrier" result. A retitle to "The Icosahedral Cubic Pencil …" detaches it from the
   coda verse line ("two shadows, a hidden twist between") and from companion citations, which
   are foreign-lane text.
2. With the F₁₁ placement in the coda, nothing in the body says why this paper belongs to a series
   on reconstruction from sparse invariants. Theorem D and the torsor proposition keep that theme
   in neutral language; without them the paper reads as a note on the Pinardin–Zhang pencil whose
   headline facts may all be attributed elsewhere after the audit. This is the main strategic
   risk: after attribution, the paper's own contributions are the frame-determinant mechanism,
   Theorem D/U4, the torsor statement, the six-point identity and the mod-2 lattice module.
   The plan should say so and size the abstract to it.
3. The lattice sections become about half of the shortened paper. Acceptable only if tied to the
   cubics through the golden operator (3.4 item 3); otherwise consider whether they belong here.
4. Appendix A after the coda now verifies a coda remark; a reader will not expect an appendix to
   support nothing in the body. State its scope in its title or first sentence.

---

## 4. Open questions Q1–Q7

- **Q1 (title).** Keep "Chordal and Conference Cubics" as the head. Keep the present subtitle if
  Theorem D and the three-torsor proposition go in (they make it accurate); otherwise option 2.
  Not option 1.
- **Q2 (companion placement).** Keep: one coda remark plus the appendix replay, checker renamed,
  terminal token renamed, scope stated. It is the only link to `clebsch-factorization`.
- **Q3 (rank of the lattice result).** Proposition for general n. The n = 6 module structure
  (non-split extension, Frobenius) may keep Theorem rank only if the quasilattice audit leaves it
  standing.
- **Q4 (verse).** Author's text; the style guide permits programme epigraphs in the coda. Keep the
  verse, cut the closing aphorism paragraph that repeats the abstract. Author decides.
- **Q5 (U3).** Remark, characteristic 0, with attribution after the full Pinardin–Zhang read. Not
  in Theorem A. Theorem A(b) restricted to chordal members (1.3 item 1).
- **Q6 (U4).** Include, in every characteristic outside {2, 3, 5}, with the normalizer proof of
  3.4 item 1. Keep `checkE` as replay evidence only.
- **Q7 (notation).** S throughout, including the lattice section; reserve s for the Segre cubic
  and rename the group generators in `prop:extension-line`.

---

## 5. Verdict

**Adopt with listed changes.** The diagnosis is right, the core identities are correct, and the
frame-determinant mechanism is the right centre. The plan has one mathematical error (square
n − 1), one overstatement (R3(b)), one wrong closure (Klein), one unfinished dependency with a
short fix (node exactness), and it under-uses what it found (torsors, U4, Z₅ as base locus).

Changes in priority order:

1. Read Pinardin–Zhang §6 in full and Cheltsov–Tschinkel–Zhang on six-nodal and Segre cubics
   before fixing the abstract; attribute Theorem A(a), (c), R6(a) and U3 accordingly.
2. Fix R7 and the abstract for square n − 1 (1.1 item 7).
3. Restrict Theorem A(b) to chordal members; move "no other non-isolated member" to the census
   remark (1.3 item 1).
4. Put the structural node-exactness proof in the body (1.3 item 2); remove the imported Hessian.
5. Replace Theorem C by a short corollary plus the three-torsor proposition (1.3 items 3–4).
6. Prove U4 by the normalizer argument in all characteristics and make Theorem D the
   reconstruction theorem (3.4 item 1).
7. Add Z₅ = R_r ∩ V(s), s|_{R_r} = Klein's form, and f ≡ z¹¹w − zw¹¹ mod 11 as the explanation of
   11 (3.1); add 5 ∈ F_q^{×2} to R6(c).
8. Withdraw "Klein: settled negative"; record the Klein member as a remark or open problem after
   an audit (1.3 item 5).
9. Add the outer five-space proposition if the audit leaves room (3.2); otherwise cite.
10. Delete all "old version" remarks from the body; fix Theorem C(c) wording; rename s, t
    generators; state the appendix's scope.
11. Keep the title head and the coda; run the quasilattice audit before any n = 6 sentence.
12. Mystery ledger: mark "no rank-one tensor in L^⊥" settled (proof above, to be written out),
    "27" reduced to the census, "Klein" reopened.
