# C1447: rigidity of the symplectic form-carry complex in every rank ≥ 3 and every finite field

**Lane**: `gem-mining` · Card C1447 · 2026-12-12 · Claude Opus 5.5

Status: **accepted after minor repairs** by a fresh adversarial referee (gpt-6.3-astra, high effort;
`2026-12-12-c1447-proof-review-codex-astra.md`). All required repairs are applied: §0 coordinates
and digit map, (C) citation chain, §6a proof of (K), corrected diagonal count, the interpolation
sentence in Step 4, and choice independence in §7. Conditional on C1444 Theorem C. The proof was
originally written by the main session from the route proposed in
`2026-12-12-c1447-reach-ceiling-codex-astra.md` §4. Every step below was rechecked here. Two
points the route left implicit are made explicit: the role of the diagonal convention in Step 5,
and the exact imported statements. The proof awaits a fresh adversarial review.

## 0. Setting and statement

Let k = F_q with q = p^e, let V = k^{2n} with n ≥ 3, and let ω be the standard alternating form
ω(x, y) = Σᵢ xᵢ y_{i+n} − x_{i+n} yᵢ. Coordinates are fixed as symplectic coordinates: this
matters for f_Sp, whose definition needs the lifted form to reduce to ω (referee 3.1). The digit
map pW₂(k) → k is p[a] ↦ a. Every point of PG(V) is a point of the polar space W(2n−1, q), and two points are collinear
in it exactly when they are orthogonal.

**Pair functions.** A pair function f assigns f(x, y) ∈ k to every ordered pair of orthogonal
points. It is extended to vectors x, y with ω(x, y) = 0 by separate homogeneity:
f(sx, ty) = st f(x, y), and f(x, y) = 0 when x and y are dependent or one of them is zero. In
particular, the **diagonal convention** f(x, sx) = 0 holds. Pair functions are required to be
antisymmetric: f(y, x) = −f(x, y).

**Line defects.** For independent x, y and t ∈ ⟨x, y⟩^⊥, put
G^f_{x,y}(t) = f(t, x + y) − f(t, x) − f(t, y).

**The complex.**
- Z = Z_emb is the set of antisymmetric pair functions f such that, for every TI line
  L = ⟨x, y⟩, the function t ↦ G^f_{x,y}(t) is linear on L^⊥.
  This is equivalent to the condition coded in `code/formcarry_h1.py`, which uses one canonical
  basis per line and normalized third points. By homogeneity, G for any basis of L is a
  combination of those G and a term linear in t.
- B = {Φ_h}, where Φ_h(x, y) = ω(x, h(y)) + ω(h(x), y) for heights h: points → V. Heights are
  extended homogeneously and are relevant only modulo the point.
- f_Sp(x, y) = p⁻¹ ω̂([x], [y]) mod p. Here ω̂ is the standard form over W₂(k), and [x] is the
  coordinatewise Teichmüller lift of the normalized vector x.
- For p = 2 only: fix a quadratic form Q polarizing to ω, put r = √Q (homogeneous of degree 1),
  and choose a bilinear form A with A(x, x) = Q(x), so A + Aᵀ = ω. Put
  R(x, y) = r(x) r(y) + A(x, y).

**Theorem.** For n ≥ 3 and every prime power q:

  Z = B ⊕ k f_Sp            (p odd),
  Z = B ⊕ k f_Sp ⊕ k R      (p = 2).

Moreover, for p = 2 the class of the parabolic-quadric model Q(2n, W₂(k)) satisfies
f_O ≡ f_Sp + R mod B (§7).

Imported results, from C1444 report `notes/C1444/2026-12-11-c1444-deformation-ceiling.md`:
- **(C)** Theorem C (all q, r ≥ 4): ker(ext_r) = C_r ⊕ F_q κ on PG(r − 1, q). The statement
  includes κ ∉ C_r. Its all-q proof is in C1444 §6.10: Lemma P, proved elementarily in
  `notes/C1444/2026-12-12-lemma-p-elementary-proof.md`, combined with C1444's Theorems B and H.
  C1444 §6.9 has an alternative proof via Lück.
- **(K)** ker δ = 𝔭𝔤𝔩_r for every r ≥ 3: a height h with δh = 0 on every line of PG(r − 1, q) has
  the form h(x) = Ax mod x. C1444 proves only the rank-3 case, via the proof of Lemma B. The
  general-rank reduction to rank 3 is proved in §6a below (supplied by the referee, checked here).
  It is also confirmed numerically for PG(5, 2) and PG(5, 3) (§8).

## 1. Membership of the generators

For each of Φ_h, f_Sp and R, the defining formula is valid on all orthogonal vector pairs,
including the diagonal:
- Φ_h(x, x) = ω(x, h(x)) + ω(h(x), x) = 0.
- p⁻¹ ω̂([x], [x]) = 0.
- R(x, x) = Q(x) + A(x, x) = 2Q(x) = 0.

So the diagonal convention imposes nothing extra on them. Their line defects are:
- G^{Φ_h}_{x,y}(t) = ω(t, h(x + y) − h(x) − h(y)), because ω(h(t), ·) is linear. This is linear in
  t for every line, TI or not.
- G^{f_Sp}_{x,y}(t) = p⁻¹ ω̂([t], [x + y] − [x] − [y]) mod p = ω(t, c(x, y)), where
  c(x, y) = p⁻¹([x + y] − [x] − [y]) mod p is the coordinatewise Witt carry vector. This is linear
  in t for every line.
- G^R_{x,y}(t) = r(t)·(r(x + y) − r(x) − r(y)) = r(t) √ω(x, y), because A is bilinear and, in
  characteristic 2, r(x + y) − r(x) − r(y) = √(Q(x + y) − Q(x) − Q(y)) = √ω(x, y). This vanishes
  on TI lines.

Hence Φ_h, f_Sp, R ∈ Z. For R, antisymmetry holds because
R(x, y) + R(y, x) = A(x, y) + A(y, x) = ω(x, y) = 0 on orthogonal pairs.

## 2. Scalar lemma

**Lemma 1.** Let U be a nondegenerate symplectic space of dimension 2m with m ≥ 2. Let g: U → k be
homogeneous of degree 1 and additive on orthogonal pairs. Then g is linear if p is odd. If p = 2,
then g = ℓ + C√Q_U for a linear form ℓ and a constant C, where Q_U is any quadratic form polarizing
to ω|_U.

*Proof.* Write U = H₁ ⊥ … ⊥ H_m with hyperbolic planes H_i. Orthogonal additivity gives
g(Σ h_i) = Σ g(h_i). For u, v ∈ H₁ put D(u, v) = g(u + v) − g(u) − g(v). Choose u', v' ∈ H₂ with
ω(u', v') = −ω(u, v). Then u + u' ⊥ v + v', and every H₁-vector is orthogonal to every H₂-vector,
so

  g(u)+g(u')+g(v)+g(v') = g(u+u') + g(v+v') = g(u+v+u'+v') = g(u+v) + g(u'+v').

Hence D(u, v) = −D(u', v'). So D on H₁ depends only on a = ω(u, v): D = δ₁(a), and
δ₁(a) = −δ₂(−a). If a = 0, then u and v are dependent in H₁ and D = 0 by homogeneity.
- **p odd.** D(−u, −v) = −D(u, v) by homogeneity, while ω(−u, −v) = ω(u, v), so δ₁ = 0. Then
  g|_{H₁} is additive and homogeneous, hence linear. The same holds for each H_i, so g is linear.
- **p = 2.** Homogeneity gives δ₁(s²a) = s δ₁(a). Because k is perfect, δ₁(a) = C₁√a. The relation
  δ₁(a) = δ₂(a) (characteristic 2) holds for every pair of planes, so C_i = C. The function
  r_U = √Q_U is homogeneous of degree 1 and orthogonally additive, with defect √ω(u, v). So
  g − C r_U is additive on each H_i and orthogonally additive, hence linear. ∎

## 3. Step 2: mixed differences extend additivity to every line

**Double-difference identity.** Let L = ⟨x, y⟩ and M = ⟨u, v⟩ be independent pairs with
M ⊆ L^⊥, so also L ⊆ M^⊥. Write Δ_{u,v}F = F(u + v) − F(u) − F(v). Antisymmetry gives

  Δ_{u,v} G^f_{x,y} = − Δ_{x,y} G^f_{u,v}.                                    (DD)

Expanding, both sides are the same signed sum of nine values f(a, b) with a ∈ {x, y, x + y} and
b ∈ {u, v, u + v}, read once as f(b, a) and once as f(a, b). All pairs are orthogonal, and none is
diagonal when L ∩ M = 0. That holds whenever L is nonsingular (L ∩ L^⊥ = 0).

**Lemma 2.** Let f ∈ Z, and let L = ⟨x, y⟩ be nonsingular. Then G^f_{x,y} is homogeneous of degree 1
and additive on orthogonal pairs of L^⊥.

*Proof.* Homogeneity in t comes from separate homogeneity. Let u, v ∈ L^⊥ be orthogonal. If they
are dependent, additivity follows from homogeneity. Otherwise M = ⟨u, v⟩ is a TI line in L^⊥, and
f ∈ Z makes G_{u,v} linear on M^⊥ ⊇ L. Hence Δ_{x,y}G_{u,v} = 0, and (DD) gives
Δ_{u,v}G_{x,y} = 0. ∎

L^⊥ is nondegenerate of dimension 2n − 2 ≥ 4. By Lemma 1:
- **p odd:** G_{x,y} is linear on L^⊥ for every nonsingular L, and for every TI L by definition.
- **p = 2:** G_{x,y} = ℓ_{x,y} + c_{x,y} r on L^⊥. Here r is the global √Q restricted to L^⊥, which
  is allowed because Q|_{L^⊥} polarizes to ω|_{L^⊥}. The scalar c_{x,y} is unique because r is not
  linear on L^⊥.

## 4. Step 3 (p = 2): one global constant

Let L = ⟨x, y⟩ and M = ⟨u, v⟩ be perpendicular nonsingular planes. Apply (DD) and Lemma 1's form:

  c_{x,y} √ω(u, v) = Δ_{u,v} G_{x,y} = Δ_{x,y} G_{u,v} = c_{u,v} √ω(x, y)

(signs are immaterial in characteristic 2). So γ(x, y) := c_{x,y}/√ω(x, y) satisfies
γ(x, y) = γ(u, v). Fix one nonsingular M ⊆ L^⊥; it exists because L^⊥ is nondegenerate of
dimension ≥ 4. Then γ is the same for all bases of L, so γ is a function γ(L) on nonsingular
planes, and it is constant along the relation L ~ M ⟺ M ⊆ L^⊥.

**Connectivity.** For a symplectic transvection τ = τ_v, the space L^⊥ ∩ v^⊥ is fixed pointwise by
τ and lies in (τL)^⊥. It has dimension ≥ 2n − 3 ≥ 3. It is either L^⊥ (if v ∈ L) or a hyperplane of
the nondegenerate L^⊥, with a radical of dimension ≤ 1. Either way it contains a nonsingular plane
M, and L ~ M ~ τL. So each component of the relation is closed under all transvections. These
generate Sp(V), which is transitive on nonsingular planes, so the relation is connected and γ is
constant.

R has c^R_{x,y} = √ω(x, y), so γ_R = 1. Put f' = f − γR. Then G^{f'}_{x,y} is linear on ⟨x, y⟩^⊥
for **every** independent pair: by Lemmas 1 and 2 when the plane is nonsingular, and because
f, R ∈ Z when it is TI. For p odd, put f' = f.

## 5. Step 4: projective completion and Theorem C

For each line L of PG(V), with canonical basis (x₀, y₀) and third points λz = x₀ + c y₀, the
function t ↦ G^{f'}_{x₀, c y₀}(t) = λ f'(t, z) − f'(t, x₀) − c f'(t, y₀) is linear on L^⊥. The map
D ↦ ω(·, D)|_{L^⊥} is an isomorphism V/L → (L^⊥)*: it is injective because (L^⊥)^⊥ = L, and both
spaces have dimension 2n − 2. So there is a unique d_{L,c} ∈ V/L with ω(t, d_{L,c}) = G^{f'}(t) on
L^⊥. Then d = (d_{L,c}) is a C1444 word on all lines of PG(2n − 1, q).

**Exterior checks.** Let P be a plane of PG(V) and a ∈ ann(P). Since ann(P) = ω(P^⊥, ·), write
a = ω(t, ·) with t ∈ P^⊥. For each line L ⊂ P we have t ∈ L^⊥, so
a(d_{L,c}) = λ f'(t, z) − f'(t, x₀) − c f'(t, y₀). This is the C1444 scalar coboundary δ₀ of the
point function g(w) = f'(t, w) on P, which is defined because t ⊥ P. (The coefficients λ, −1, −c
match `collapse_allq.py`.) Hence d ∈ ker(ext_{2n}).

By (C), with r = 2n ≥ 6, d = δh + aκ for a height h and a ∈ k.

**Derived words of the generators** (from §1): the derived word of Φ_h is δh, and that of f_Sp is
−κ, because [λ][z] − [x₀] − [c][y₀] = −pκ_{L,c}. Both hold on all lines. Derivation is linear.
Hence f'' := f' − Φ_h + a f_Sp has derived word 0. This means G^{f''}_{x,y} ≡ 0 for every
independent pair, not only for canonical bases. A zero canonical word makes w ↦ f''(t, w) agree on
each line with the linear interpolant of its values on the canonical basis, so the defect vanishes
for every basis (referee 3.6).

## 6. Step 5: zero word forces an alternating form

Fix a point t. For x, y ∈ t^⊥, G^{f''}_{x,y}(t) = 0 says that w ↦ f''(t, w) is additive on t^⊥.
Together with homogeneity, it is a linear form on t^⊥, and it vanishes at t by the diagonal
convention. The linear forms on t^⊥ are the ω(w, ·)|_{t^⊥} with w ∈ V/t, and vanishing at t means
w ∈ t^⊥. So there is h₀(t) ∈ t^⊥/t with

  f''(t, y) = ω(h₀(t), y)   for y ⊥ t,   and   ω(h₀(t), t) = 0.

Antisymmetry gives f''(t, x) = ω(t, h₀(x)). Then G^{f''}_{x,y} ≡ 0 gives
ω(t, h₀(x + y) − h₀(x) − h₀(y)) = 0 for all t ∈ ⟨x, y⟩^⊥, so
h₀(x + y) − h₀(x) − h₀(y) ∈ ⟨x, y⟩, that is δh₀ = 0 on every line. By (K), h₀(x) ≡ Ax mod x
for some A ∈ End V.

Put β(x, y) = ω(Ax, y). For orthogonal x, y: f''(x, y) = ω(h₀(x), y) = β(x, y), because ω(x, y) = 0.
Also β(x, x) = ω(Ax, x) = ω(h₀(x), x) = 0 for all x. **This is where the diagonal convention is
essential.** So β is alternating. Every alternating form is ω(A'x, y) + ω(x, A'y) for some A'
(take the bilinear part above the diagonal in a symplectic basis; this works in characteristic 2
too). So f'' = Φ_{A'} ∈ B, and

  f = Φ_h − a f_Sp + Φ_{A'} + γR ∈ B + k f_Sp (+ k R).

**Why the convention matters.** In characteristic 2, symmetric forms such as ℓ(x)ℓ(y), or
A₀(x, y) = a·d, are antisymmetric on orthogonal pairs, homogeneous and have zero defect off the
diagonal. Under the convention f(t, t) = 0, ℓ⊗ℓ fails linearity at t ∈ L for a TI line L with
ℓ|_L ≠ 0: its defect is nonzero at a point of L and zero off L, and the points off L span L^⊥. So
ℓ⊗ℓ is not in Z. If homogeneous diagonal values were allowed instead, the extra diagonals would be
exactly D = ℓ² + C·Q₀. This adds **2n + 1** dimensions, including at q = 2; the referee computed
the free-diagonal dim Z = 303 = 296 + 7 at W(5, 2) (referee 3.8). The convention is part of the
definition of Z and matches the code, where var(x, x) contributes nothing.

## 6a. Proof of (K) in every rank ≥ 3

**Lemma.** Let r ≥ 3. A homogeneous height h with δh = 0 on every line of PG(r − 1, q) satisfies
h(x) ≡ Ax mod x for an endomorphism A, which is unique modulo scalars.

*Proof (referee 3.7, checked here).* Subtract the linear height e_i ↦ h(e_i), so that h(e_i) ≡ 0.
Zero word means h(x + y) − h(x) − h(y) ∈ ⟨x, y⟩ for independent x, y. Write x = x' + x_i e_i. By
induction on support size, h(x) has a representative in span(supp x): we have
h(x) ≡ h(x') mod ⟨x', e_i⟩, and h(x') has a representative in span(supp x').

So on every coordinate three-space U = ⟨e_i, e_j, e_k⟩, h restricts to an internal height of
PG(U) with zero word. By the rank-3 case (C1444 Lemma B, ker δ = 𝔭𝔤𝔩₃), it is D_U x mod x, and
D_U is diagonal because the coordinate points have height 0. Subtract one global diagonal
endomorphism that matches h at e₁ + e_i for every i > 1. Then on each U = ⟨e₁, e_i, e_j⟩, D_U is
scalar, so h vanishes on U. Every vector of support at most 2 lies in such a U, so h vanishes on
it.

For support ≥ 3, assume h(x') = 0 for smaller supports. Then h(x) ∈ ⟨x, e_i⟩ mod x for every
i ∈ supp x, and the intersection of these spaces is ⟨x⟩, so h(x) ≡ 0. Uniqueness: an endomorphism
that preserves every one-dimensional subspace is a scalar. ∎

## 7. Independence, and the orthogonal model

**Detector (p = 2).** Choose perpendicular hyperbolic pairs with ω(u, v) = ω(s, t) = 1, and put
𝒟(f) = Δ_{u,v} G^f_{s,t}. Then:
- 𝒟(Φ_h) = 0 and 𝒟(f_Sp) = 0, because their G are linear on every line (§1).
- 𝒟(R) = r-defect(u, v) · √ω(s, t) = 1.

This uses nine pair values. It was checked numerically at q = 2:
𝒟(R) = 1, 𝒟(f_Sp) = 0, and 𝒟(Φ_h) = 0 for five random h.

**Independence.** If a f_Sp + γR ∈ B, then 𝒟 gives γ = 0. Comparing derived words on all lines
then gives −aκ ∈ C_{2n}, so a = 0 by κ ∉ C (C). Hence the sums in the theorem are direct. For p odd
the second step alone suffices.

**The orthogonal model (p = 2).** On V ⊕ k, take Q̂ = Σ x_i x_{i+n} + z² over W₂(k), whose
reduction is the parabolic quadric Q(2n, q) ≅ W(2n − 1, q). Lift each point x to a singular vector
X̂ = ([x] + 2h(x), [r(x)]). This is possible: the mod-2 condition Q(x) + r(x)² = 0 holds, and the
mod-4 correction is solved by h(x) because x ≠ 0 and ω is nondegenerate. The polar form b̂ of Q̂
and the symplectic ω̂ differ by 2(Σ X_{i+n}Y_i + Z_x Z_y). Dividing by 2 and reducing mod 2:

  f_O(x, y) = f_Sp(x, y) + Φ_h(x, y) + b·c + r(x) r(y)     (x = (a, b), y = (c, d)).

On orthogonal pairs, a·d = b·c in characteristic 2. Taking A(x, y) = a·d, which has
A(x, x) = a·b = Q(x), gives f_O = f_Sp + R + Φ_h.

**Independence of the choices (Q, A)** (referee 3.9). The computation above uses Q₀(a, b) = a·b and
A₀(x, y) = a·d. For any other admissible pair (Q, A), write r = r₀ + ℓ with ℓ = √(Q + Q₀), which is
linear. Then

  R + R₀ = r₀⊗ℓ + ℓ⊗r₀ + (A + A₀ + ℓ⊗ℓ).

Choose w with ω(·, w) = ℓ. The first two terms equal Φ_h for h(x) = r₀(x)w. The bracket is
alternating, since its diagonal is Q + Q₀ + ℓ² = 0, so it also lies in B. Hence the class of R,
and the congruence f_O ≡ f_Sp + R mod B, do not depend on the choice.

## 8. Numerical cross-checks

| Check                                                              | Result | Source                                 |
|--------------------------------------------------------------------|--------|----------------------------------------|
| Theorem at q = 2, n = 3: dim Z − dim B = 2                         | ✓      | `results/formcarry_q2.json` (exact)    |
| Theorem at q = 3, n = 3: dim Z − dim B = 1                         | ✓      | `results/formcarry_q3_emb*.json`       |
| f_O ≡ f_Sp + R mod B at q = 2                                      | ✓      | `results/formcarry_q2_classes.json`    |
| dim B = (2n − 1)N − n(2n + 1): 294 and 1799                        | ✓      | §9 below                               |
| 𝒟(R) = 1, 𝒟(f_Sp) = 𝒟(Φ_h) = 0 at q = 2                          | ✓      | `code/detector_q2.py` → `results/detector_q2.json`   |
| (K): dim ker δ on PG(5, q) = 35                                    | ✓ q=2 (`results/pg6_q2_kerdelta.json`); q=3 referee in-memory only | `code/polar_h1.py pg6 q` |

## 9. Corollary: the coboundary module

If Φ_h = 0, the argument of Step 5 with f'' = 0 gives δh = 0, so h = Ax mod x by (K). Then
ω(Ax, y) + ω(x, Ay) vanishes on orthogonal pairs. An alternating form that vanishes on all
orthogonal pairs is a scalar multiple μω, so A ∈ 𝔤𝔰𝔭(V). Hence ker Φ ≅ 𝔤𝔰𝔭(V)/kI = Lie(PGSp(V)),
of dimension n(2n + 1), and

  dim B = (2n − 1)N − n(2n + 1),   N = (q^{2n} − 1)/(q − 1).

This gives 294 for W(5, 2) and 1799 for W(5, 3), both as computed.

## 10. Points for the adversarial review

1. Lemma 1 at p = 2: the cross-plane identity δ₁(a) = δ₂(a), and the use of perfectness.
2. (DD): the nine-term identity and the absence of diagonal pairs.
3. Connectivity, via transvections, at n = 3.
4. Step 4: that the derived d satisfies C1444's exterior checks exactly in C1444's normalization.
5. (K) for general r: C1444 proves it only "by the proof of Lemma B".
6. Step 5: the use of the diagonal convention, and the claim that every alternating form is a Φ.
7. Whether the theorem should be stated for the vector-space-level complex or a quotient
   (heights modulo points).
