# C1447 stage 2b report: the form-carry complex of W(5, q)

**Lane**: `gem-mining` · Card C1447 · 2026-12-12 · Claude Opus 5.5

This report follows `2026-12-12-c1447-stage2-report.md`. That report found that the first
intrinsic polar complex leaves out the form carry. This report redefines the complex, validates it
on the Sp₆(W₂) class, and computes H¹ at q = 2 and q = 3. A fresh Codex reviewer (gpt-6.3-astra,
medium effort) reviewed the full card in parallel and independently. Its report is
`2026-12-12-c1447-review-codex-astra.md`, and its brief is `2026-12-12-c1447-review-prompt.md`.

## 1. The complex

Fix the symplectic polar space W(5, q), q prime, with
ω(x, y) = Σᵢ xᵢ y_{i+3} − x_{i+3} yᵢ. Let R = W₂(F_q), and let ω̂ be the standard alternating
form over R. Choose a section x ↦ x̂ ∈ R⁶ of the points. For orthogonal distinct points x, y, put

  f(x, y) = p⁻¹ ω̂(x̂, ŷ) ∈ F_q   (antisymmetric, f(x, x) = 0).

For a totally isotropic (TI) line L = ⟨x₀, y₀⟩ with third points λz = x₀ + c y₀, the C1444 word
is d_{L,c} = p⁻¹(λ̂ ẑ − x̂₀ − ĉ ŷ₀) mod L ∈ V/L. Expanding ω̂(t̂, λ̂ẑ) by R-bilinearity gives,
for every t ∈ L^⊥:

  G_{L,c}(t) := λ f(t, z) − f(t, x₀) − c f(t, y₀) = ω(t, d_{L,c}).          (★)

No carry term appears, because the lifts ĉ and λ̂ are arbitrary and only R-bilinearity is used.
The Teichmüller carry enters only through the arithmetic representative.

The map ω(·, D) identifies V/L with the dual of L^⊥, so (★) determines d from f. The cocycle
space therefore reduces to functions f on orthogonal pairs:

- **Z_emb** (embedded): for every TI line L and every c, t ↦ G_{L,c}(t) is linear on L^⊥.
- **Z_TI** (polar-intrinsic): t ↦ G_{L,c}(t) is linear on each TI plane through L.

The lines of L^⊥ that are skew to L are not TI, so Z_TI uses only polar incidence, while Z_emb also
uses the vector-space structure of L^⊥. We have Z_emb ⊆ Z_TI.

Coboundaries (change of section x̂ ↦ x̂ + p h(x)) are Φ_h(x, y) = ω(x, h(y)) + ω(h(x), y), with
derived word δh. Alternating bilinear changes of ω̂ are already of the form Φ_h for linear h. The
arithmetic class is f_ar(x, y) = p⁻¹ ω̂([x], [y]), with Teichmüller lifts [a] = a^p mod p².

The exterior checks of C1444 on TI planes are implied by (★). In W(5, q) a TI plane P is
Lagrangian, so ann(P) = ω(P, ·), and (★) supplies the scalar primitive. The reviewer reached the
same conclusion independently.

The reviewer flagged a sign problem in the previous report's proposal (finding 3): its integrability
condition needs a minus sign. In the present convention, d is taken as λ̂ẑ − x̂₀ − ĉŷ₀ to match δh,
so the arithmetic word is −κ, and (★) agrees with the reviewer's corrected form
δ₀ f(·, t) = −ω(κ, t). Two code checks pin the signs: the d derived from Φ_h is exactly δh, and
the d derived from f_ar is exactly −κ (both pass at q = 2 and q = 3).

## 2. Results

Code: `code/formcarry_h1.py` (complex and certificates) and `code/formcarry_q2_classes.py`
(identification of the binary classes). Replay from `notes/C1447`:
`uv run --no-project --with python-flint==0.9.0 --with numpy python -I code/formcarry_h1.py <q> [seed] [--variant ti|emb|both]`.

| Complex         | q | unknowns (pairs) | dim B | rank of conditions | H¹   | Certificate                                  |
|-----------------|--:|-----------------:|------:|-------------------:|-----:|----------------------------------------------|
| Z_TI, W(5, 2)   | 2 |              945 |   294 |                587 |   64 | exact (numpy and FLINT agree)                |
| Z_emb, W(5, 2)  | 2 |              945 |   294 |                649 |    2 | exact (numpy and FLINT agree)                |
| Z_emb, W(5, 3)  | 3 |            21840 |  1799 |              20040 |    1 | exact upper bound = seeded projection rank   |

Validation, both q: f_ar ∈ Z_emb; f_ar ∉ B; every coboundary generator Φ_{e_j at a point} ∈ Z_emb;
derived d(f_ar) = −κ and derived d(Φ_h) = δh for a seeded random h. Results:
`results/formcarry_q2.json`, `results/formcarry_q2_classes.json`, `results/formcarry_q3_emb.json`.

The reviewer computed the binary Z_emb quotient independently, in memory and without repository
changes, and got the same numbers: 945 unknowns, rank 649, dim B 294, quotient 2.

## 3. The binary second class is the orthogonal W₂-model

The reviewer exhibited a second binary class R(x, y) = Q(x)Q(y) + a·d, where x = (a, b),
y = (c, d) and Q(x) = a·b. Its derived word is zero. Over F₂, W(5, 2) ≅ Q(6, 2) by projection from
the nucleus. Lift each point to a singular vector of Q̂ = x₀x₃ + x₁x₄ + x₂x₅ + x₆² over Z/4, and put
f_orth(x, y) = b̂(X̂, Ŷ)/2 mod 2, with b̂ the polar form of Q̂ over Z/4. Exact ranks
(`results/formcarry_q2_classes.json`) give:

- f_ar, R and f_orth all lie in Z_emb.
- rank(B + f_ar + R + f_orth) = 296 = dim Z_emb, so H¹ = ⟨f_ar, f_orth⟩.
- f_orth ≡ f_ar + R mod B.

So at q = 2 both classes are arithmetic. They are the first-order shadows of the two W₂-models,
Sp₆(Z/4) and the parabolic quadric Q(6, Z/4), which reduce to the same polar space through the
characteristic-2 special isogeny Sp₆ ↔ SO₇. The class R is their difference. Its word is zero:
the two models induce the same projective word class and differ only in the form carry.

**Revised conjecture.** Every first-order thickening of a rank ≥ 3 polar space comes from a W₂- or
F_q[ε]-model of one of the group schemes with that building. The dimension of H¹ counts these
models: 1 in odd characteristic, and 2 for W(2n−1, q) ≅ Q(2n, q) with q even. The q = 3 row tests
the odd half and confirms it: H¹ = F₃·f_ar exactly. The card's original "dimension 1 uniformly" claim is false at q = 2.

## 4. Review findings and their disposition

| Reviewer finding                                                    | Disposition                                                               |
|---------------------------------------------------------------------|---------------------------------------------------------------------------|
| 1. Second binary class in the pair complex (blocking)               | Reproduced exactly (§2); identified as the orthogonal W₂-model (§3)       |
| 2. dim H²(Sp₆(2), sp₆) ≥ 2 via the spin extension (blocking)        | Recorded, not re-derived here; consistent with §3; card claim revised     |
| 3. Sign of the integrability condition (blocking for the proposal)  | Fixed by construction; pinned by the derived-d checks (§1)                |
| 4. Original L^⊥/L condition stronger than isotropy                  | Agreed; superseded by (★)                                                 |
| 5. Stage-2 computations sound                                       | Noted; binary rows reproduced by the reviewer                             |
| 6. Certificate wording (arith column must exist)                    | Implemented: H1_certified_1 requires arith_outside_B                      |
| Stage 1: Ã₂ concerns Hjelmslev planes, C̃₂ quadrangles               | Correction accepted; the stage-2 report line is superseded by this note   |
| Stage 1: small-p adjoint H² literature missing                      | Open; see the gap list                                                    |

## 5. Gap list and next steps

1. Proof for the odd-q case: port Lemma P. The reviewer notes that the PG perspectivity step does
   not transfer, because no external point is orthogonal to a whole Lagrangian plane. The
   replacement must use the L^⊥ linear structure, which is exactly what separates Z_emb (rigid)
   from Z_TI (H¹ = 64 at q = 2).
2. Even q: confirm that dim H¹ = 2 at q = 4 needs a sparse or symmetry-reduced solver, since the
   dense method used here is out of reach beyond q = 3.
3. Bridge to group cohomology: the target module must be restated by isogeny type (sp₆, its scalar
   quotient, Lie(PSp₆), or the highest-root module). The reviewer's lower bound
   dim H²(Sp₆(2), sp₆) ≥ 2 shows the coefficient choice matters at p = 2.
4. Literature: the defining-characteristic H²(Sp_{2n}(q), adjoint) for small p, and Klingenberg
   polar spaces of rank ≥ 3 (only James 1995 is known).

## 5a. Card gate status and the proof route for odd q

The card's acceptance asked for a computed rank-3 table at q ∈ {2, 3} plus a proof sketch or a
counterexample. Both the table and a counterexample are in hand. dim H¹ = 2 at q = 2 contradicts
the card's "dimension 1 uniformly" headline, so the card's stop condition ("a counterexample
(dimension > 1)") is met. The counterexample is explained by a second arithmetic model, not by a
non-arithmetic thickening, so the rigidity idea survives in the revised form of §3.

Proof route for odd q (successor work, not attempted here):

1. Invariant step (analogue of Lemma P). Show that the Sp₆(q)-invariants of Z_emb/B are F_q·f_ar.
   This is a finite computation for each q, and the C1444 Lemma P proof suggests a uniform
   elementary argument through lifted root groups. Gap: the long-root and short-root subgroups of
   Sp₆ need separate carry lemmas.
2. Reduction to invariants (analogue of the PG perspectivity step). Show that every class in
   Z_emb/B is invariant under a root subgroup, and then under all of Sp₆(q). Gap: the PG argument
   uses a point outside a hyperplane, and a Lagrangian plane has no external point orthogonal to
   all of it (reviewer). A candidate replacement is a transvection t_v fixing v^⊥ pointwise,
   together with condition (★) on the lines of v^⊥.
3. Rank induction from W(5, q) to W(2n−1, q) through point residues x^⊥/x ≅ W(2n−3, q). Gap:
   rank 2 is not rigid (Hjelmslev quadrangles), so the induction must start at rank 3 and use
   residues of rank ≥ 3 only.

## 6. Closeout (`ej` + `tt`) and mystery ledger

What the closeout found:

- **Conceptual explanation (`tt`).** A split reductive group over F_q lifts to W₂ and to F_q[ε]
  uniquely up to isomorphism (Chevalley/SGA3 smoothness). So the arithmetic classes should be
  counted by the group schemes, up to central isogeny, whose F_q-points act on the same building.
  For type C_n with q odd that count is 1. For q even, the special isogeny SO_{2n+1} → Sp_{2n} is
  bijective on F_q-points and gives 2. This matches q = 2 and q = 3. It predicts extra classes for
  the other special isogenies: F₄ (q even) and G₂ (q = 3^k, rank 2, so outside the card's scope).
- **Cheap upgrade done (`ej`).** The reviewer's class R was promoted from an unexplained class to
  an identified model difference, using one exact rank script.

| Mystery                                                                              | Status                 | Evidence gap / owner                                                                                              |
|--------------------------------------------------------------------------------------|------------------------|-------------------------------------------------------------------------------------------------------------------|
| Second binary class                                                                  | Settled                | f_orth ≡ f_ar + R mod B (§3)                                                                                      |
| Is R itself (word zero) realized by an F₂[ε]-model?                                  | Open                   | Construct a quadratic form over F₂[ε] with non-reduced nucleus behaviour, or show R needs Baer sum; C1447 stage 3 |
| Z_TI has H¹ = 64 at q = 2 (62 beyond the models)                                     | Partly settled (§6a): excess = incidence image (56) + 6 | Is it a genuine non-embeddable first-order Klingenberg polar space or a missing intrinsic axiom? 64 = 2⁶ is suggestive. Needs a symmetry decomposition under Sp₆(2); C1447 stage 3 |
| dim B = 294 (q = 2), 1799 (q = 3)                                                    | Open, cheap            | Expected 6·#points − dim ker Φ; identify ker Φ as a module (reviewer: height kernel 41 at q = 2, not 21)          |
| Even-q prediction dim H¹ = 2 beyond q = 2                                            | Open                   | q = 4 needs a sparse or symmetry-reduced solver (232k unknowns)                                                   |
| Group-cohomology bridge                                                              | Open                   | Restate by isogeny type and coefficient module; reviewer's dim H²(Sp₆(2), sp₆) ≥ 2 is consistent with the two models |

## 6a. Structure of the plane-local excess at q = 2 (`code/ti_excess_q2.py`)

For f ∈ Z_TI, the obstruction to being an embedded class is one bit per TI line:
o_L(f) = G_L(u) + G_L(w) + G_L(u + w), with u and w in two different planes through L. The map
o: Z_TI → F₂^{TI lines} has kernel Z_emb. Exact ranks (`results/ti_excess_q2.json`):

| Space                                                                    | dim |
|--------------------------------------------------------------------------|----:|
| Z_TI                                                                     | 358 |
| O = image of o (= dim Z_TI − dim Z_emb)                                  |  62 |
| incidence image {L ↦ Σ_{v∈L} φ(v)} of point functions φ                  |  56 |
| O + incidence image                                                      |  62 |
| span of "L TI-singular for Q and Q anisotropic on L^⊥/L", over the 64 quadratic forms Q polarizing to ω |  21 |
| O + that span                                                            |  63 |

So O contains the full incidence image, with 6 more dimensions, the same count as V* and as the
affine space of quadratic forms polarizing to ω. At q = 2, each class in Z_TI behaves like a point
function plus a quadratic-form choice. That is a characteristic-2 signature again: on the residue
PG(1, 2) of a line, a function that is not linear is a quadratic form. Whether these classes are
realized by first-order Klingenberg polar spaces that cannot be embedded stays open. It is not
needed for the embedded theorem.

## 7. Reproducibility

| File                                | SHA-256                                                            |
|-------------------------------------|--------------------------------------------------------------------|
| code/formcarry_h1.py                | f35cf8a581eac9d1b3e06998ca3330f83cc237a26633f339e0e6e4e9885cc75a   |
| code/formcarry_q2_classes.py        | 798dc793d7888c7b403ab418c34d69296e2eab68553dfc0d9feb30353ce792d9   |
| results/formcarry_q2.json           | 3c5319c007af3a66b21207d778ea6507dc6db12d1ad24d013778464a1c434049   |
| results/formcarry_q2_classes.json   | a0328a82b08c0f8985fe91280c7c0cd61dec8734a828d48b2aa3e2c12ad1e736   |
| results/formcarry_q3_emb.json       | cfc487ae6ebe61ae522cc4291c0b67ad48b5e27345717914d36bb898f8fcaefc   |
| results/formcarry_q3_emb_seed2.json | aba0ee2cee0d200165311f0022fbc1e821ea8ea8916213038431067acac5f5b4   |
| code/ti_excess_q2.py                | 4566c8351fbac4d771f8ad14b2469c09605b587aba8e9aa68cce28430ff49343   |
| results/ti_excess_q2.json           | 482b21a806dab9ca29f397bbd0a8ac64f3f23e0f2f9de40fcf1fed9af9912d3a   |

Replay (from `notes/C1447`, prefix `uv run --no-project --with python-flint==0.9.0 --with numpy python -I`):
`code/formcarry_h1.py 2`, `code/formcarry_q2_classes.py`, and
`code/formcarry_h1.py 3 1 --variant emb` (10 min wall, 2.3 GB peak RSS; log in
`results/formcarry_q3_emb.log`). The q = 3 certificate is sound regardless of the seed: the rows
annihilate B + F·f_ar exactly, so rank ≤ 20040, and the projected rank 20040 is a lower bound.
Independent replay: the reviewer's in-memory binary elimination reproduced the q = 2 Z_emb numbers.
Seed replay: `code/formcarry_h1.py 3 2 --variant emb` (independent projection and random gauge h) gives the same certificate, H¹ = 1 (`results/formcarry_q3_emb_seed2.json`). An implementation-independent ternary replay is still missing.
FLINT and numpy are used because Ergodis exposes no general F_q rank kernel (C1444 precedent).
