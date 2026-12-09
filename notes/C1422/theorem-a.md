# C1422 gate 2: Theorem A, equivariant Pfaffian presentations of the A₅ pencil

Date: 2026-12-09. Lane `clebsch`. Card C1422, gate 2. No manuscript was edited.
Bundle: notes/C1422/theorem-a/ (`theorem_a.py`, `theorem_a.json`, `check_modp.py`,
`check_modp.json`, `SHA256SUMS`).

**Gate result: PASS.** Theorem A is true, for every member including the six singular ones, in
characteristic 0 and in every characteristic p ≥ 7, with a closed formula. Gate 3 is answered here
as a by-product: **no**, the three Pfaffian sheets are not the three rational gluing sheets (§5).

Vibe: great. The map is t = 3ρ(ρ² + 3)/(5 − 9ρ²), it branches exactly at the two chordal and the
two five-A₂ members, and its quadratic resolvent is exactly the character of a 3-isogeny kernel of
the root curve of the `sym5-*` papers, which points to a level-three explanation of "degree three".

## 1. Statement

Notation. Ω = ℙ¹(𝔽₅), x_ω the six coordinates with Σx_ω = 0, s = Σx_ω³, c = Σ_{i<j<k}
S_ij S_jk S_ki x_i x_j x_k for the Paley conference matrix S; members s + t·c, with h = 3/t
(h·s + 3c) and z = h². U is the two-dimensional representation of 2.A₅ ⊂ SL₂, W = Sym⁴U (the
sum-zero module), V = Sym⁵U. k is an algebraically closed field of characteristic 0 or p ≥ 7.

**Theorem A.**

1. Hom_{2.A₅}(W, ∧²V) has dimension two. It has a basis N₀, N_∞ (explicit integer matrices, §2)
   such that, for all (a : b),

   Pf(a·N₀ + b·N_∞) = −(8/15)·[ 5a(a² − 9b²)·s + 3√5·b(3a² + 5b²)·c ].

2. Put ρ = √5·b/a. The Pfaffian map ℙ(Hom) = ℙ¹_ρ → pencil = ℙ¹_t is

   **t = 3ρ(ρ² + 3)/(5 − 9ρ²)**, that is h = (5 − 9ρ²)/(ρ(ρ² + 3)).

   Numerator and denominator are coprime (resultant 2¹⁰·3²·5), so the map has degree three and is
   onto: every member of the pencil, singular or not, is the Pfaffian of a 2.A₅-equivariant skew
   6×6 matrix of linear forms. The Pfaffian vanishes identically for no (a : b).
3. The map commutes with (ρ, t) ↦ (−ρ, −t). Its ramification points are the roots of
   (3ρ² + 1)(ρ² − 5); the fibre cubic 3ρ³ + 9tρ² + 9ρ − 5t has discriminant
   972(3t² + 1)(5t² − 9). So there are exactly four branch values, all simple: the chordal pair
   t² = 9/5 and the five-A₂ pair t² = −1/3. Each of these four members has exactly two equivariant
   presentations (one counted twice); every other member, including the Segre cubic, the conference
   cubic and every smooth member, has exactly three.
4. The monodromy group of the cover is S₃; its Galois closure has genus one.

Fibres at the special members (all exact, `theorem_a.json` key `fibres`):

| Member                     | t              | Presentations ρ                                                    |
|----------------------------|----------------|--------------------------------------------------------------------|
| Segre cubic s              | 0              | 0, ±√−3 (three simple)                                             |
| conference cubic c         | ∞              | ∞, ±√5/3 (three simple)                                            |
| chordal pair               | ±3/√5          | ∓√5 double; ±1/√5 simple (the SL₂-equivariant presentation)        |
| five-A₂ pair               | t² = −1/3      | ρ = t double; ρ = −5t simple                                       |
| Fermat cubic               | t² = −3        | three simple, roots of a cyclic cubic over ℚ(√−3) (discriminant 432²) |
| Klein's cubic              | (4 ± √−11)/9   | (−2 ± √−11)/3 rational over ℚ(√−11); two more, conjugate over a quadratic extension |
| z = 27 member              | t² = 1/3       | three simple, irreducible cubic over ℚ(√3), discriminant −2⁴·3⁴·11 |

The points ρ = 0 and ρ = ∞ are the fixed points of ρ ↦ −ρ. That involution is induced by the outer
automorphism of A₅ (S ↔ −S, √5 ↔ −√5), so these two are the presentations that extend to the
Schur cover of S₅, in agreement with Tschinkel–Zhang §7 (A = V₅′ Segre, A = V₅ six-nodal). The
rational point of the Klein fibre is expected to be the SL₂(𝔽₁₁)-equivariant presentation of
Tschinkel–Zhang §4 (the Weil representation restricts to Sym⁵U: its character is 1 on elements of
order five and 0 on elements of order three); this identification was not computed.

In the frame-determinant coordinate of notes/C1422/transfer-study.md, μ = (5t − 3√5)/(5t + 3√5)
(member det X₊ = μ·det X₋; this is the statement that the two chordal cubics span the pencil,
300·det X_± = 5s ± 3√5·c, C1421 check 1):

μ = (ρ + √5)²(√5ρ − 1) / ((ρ − √5)²(√5ρ + 1)).

## 2. Proof

All identities below are polynomial identities checked exactly by `theorem_a.py`.

**Model.** 2.A₅ = ⟨g_S, g_T⟩ ⊂ SL₂(ℚ(ζ₅)), g_S = diag(ζ³, ζ²), g_T as in the script. Klein's form
f = uv(u¹⁰ + 11u⁵v⁵ − v¹⁰) is invariant (checked for both generators). W has coordinates x₀..x₄,
X = Σ x_k·C(4,k)·u^{4−k}v^k; V has basis e_i = u^{5−i}v^i. (p, q)_k is the k-th transvectant.

**Step 1: dimension.** As SL₂-modules ∧²Sym⁵U = Sym⁸U ⊕ Sym⁴U ⊕ Sym⁰U. The character of Sym⁸U
on A₅ is (9, 1, 0, −1, −1) = W₄ + W₅, so W occurs twice in ∧²V. The script recomputes
⟨χ_W, χ_{∧²V}⟩ = 2 on the nine classes of 2.A₅, and that the invariant cubics on W form a pencil.

**Step 2: basis.** Two equivariant skew forms on V, linear in x:

- M₁(x)_{ij} = ((e_i, e_j)₃, X)₄, which is SL₂-equivariant (the summand Sym⁴U);
- M₂(x)_{ij} = ((e_i, e_j)₁·X, f)₁₂, which is 2.A₅-equivariant because f is invariant (the summand
  Sym⁸U, through the invariant of Sym⁴U ⊗ Sym⁸U lying in Sym¹²U).

Divided by their contents they are the integer matrices

```
M1 =                                          M2 =
   0     0     0    5x4  -20x3   50x2            0    28x1   14x0   3x4   16x3   30x2
   0     0   -3x4   4x3    2x2  -20x1         -28x1    0      x4    8x3   18x2   16x1
   0    3x4    0   -4x2    4x1    5x0         -14x0   -x4     0     6x2    8x1    3x0
 -5x4  -4x3   4x2    0    -3x0     0           -3x4  -8x3   -6x2    0      x0   -14x4
 20x3  -2x2  -4x1   3x0     0      0          -16x3 -18x2   -8x1   -x0     0    -28x3
-50x2  20x1  -5x0    0      0      0          -30x2 -16x1   -3x0  14x4   28x3     0
```

They are linearly independent, so they are a basis. N₀ = (5M₁ + M₂)/7 and N_∞ = (3M₁ − 5M₂)/7 are
again integer matrices (M₂ ≡ 2M₁ modulo 7).

**Step 3: the Pfaffian in the binary model.** With J the catalecticant of X (the SL₂-invariant
cubic) and K the primitive multiple of (X³, f)₁₂:

Pf(αM₁ + βM₂) = 80(5α³ − 18αβ² − 45β³)·J − 20β(3α − β)²·K.

The shape is forced: the α³ term is SL₂-invariant, the α²β term is linear in f, hence a multiple
of K. The two binary cubics have no common root.

**Step 4: the six-point coordinates.** The twelve roots of f are six antipodal pairs, the roots of
q_∞ = uv and q_k = (ζ^{−k}u² + uv − ζ^k v²)/√5 (discriminant one;
uv·Π_k(ζ^{−k}u² + uv − ζ^k v²) = f), with √5 = 1 + 2(ζ + ζ⁴). Replacing ζ by ζ² changes the sign of
√5 and of c together, so the formula in ρ does not depend on the choice. The six linear forms ℓ_ω(x) = (q_ω², X)₄ sum to zero, five of them are a basis of
W* (determinant of norm 2⁸·5¹⁰), and with x_ω = ℓ_ω

s = 30(K − 10J)/7,  c = −10√5(K + 18J)/7,  so  J = −s/120 − √5c/200,  K = 3s/20 − √5c/20.

Since c lies in the span of the invariants J, K, the labelling is a PSL₂(5)-labelling. J is the
chordal cubic 5s + 3√5c, as it must be. Substituting gives item 1 of the theorem; the script also
checks the final identity directly over ℚ(ζ₅). Items 2–4 are then calculus on one rational
function: the Wronskian is −9(3ρ² + 1)(ρ² − 5); four simple branch points of a degree-three map
give monodromy generated by transpositions and transitive, hence S₃; Riemann–Hurwitz for the
degree-six closure gives 2g − 2 = −12 + 4·3 = 0. ∎

**Characteristic.** N₀, N_∞, the ℓ_ω and the generators are defined over ℤ[ζ₅, 1/5]; the constants
entering (−8/15, the resultant 2¹⁰·3²·5, the norm 2⁸·5¹⁰, the denominators 7 cancelled by the choice
of N₀, N_∞) are units away from 2, 3, 5. So the identity and the degree hold over ℤ[ζ₅, 1/30], and
Theorem A holds in characteristic p ≥ 7 (the dimension count is ordinary character theory since
p ∤ 120). Characteristics 2, 3, 5 are not claimed: in characteristic 3 the formula degenerates
(t ≡ 0), in characteristic 5 the numerator and denominator acquire the common root ρ = 0.

**Fields of definition.** The cover has no deck transformations, so ρ is a rational coordinate for
the ℚ-structure of the six-point model: for t ∈ ℚ the three presentations are defined over the
cubic algebra ℚ[ρ]/(3ρ³ + 9tρ² + 9ρ − 5t) (the matrices themselves need the field of the
representation, for example ℚ(ζ₅)). Over a non-closed field a member need not have a rational
presentation.

## 3. The coordinator's four numerical claims (notes/C1422/transfer-study.md)

1. Four simple branch values, the chordal and five-A₂ pairs, none at the cusps: **proved**
   (Theorem A item 3).
2. Branch data differ from the three rational gluing sheets: **proved**, §5.
3. Every member is det X₊ = μ·det X₋: **true and elementary** (the chordal pair spans the pencil);
   μ = (5t − 3√5)/(5t + 3√5) and the map in μ is displayed in §1 (checked exactly).
4. The discriminant curve y² = (5t² − 9)(3t² + 1) has j = 71³/2160: **proved** (exact). Structural
   reading, proved: the Galois closure is an unramified cyclic triple cover of this genus-one
   curve, so the curve carries a rational 3-isogeny and is a point of X₀(3). Indeed its Jacobian
   y² = x³ + 30672x − 6348672 has the kernel x = −12, and j_root(−80/3) = j_quot(−2187/80) = j, a
   Fricke pair. For the resolvent curve proper, y² = 3(5t² − 9)(3t² + 1), the kernel is μ₃, dual to
   the constant deck group ℤ/3 of the closure. Nothing was found that makes the member z = −80/3
   of the pencil itself special.

## 4. Conceptual reason

### 4.1 What is proved

**(a) Classification.** Let V′ be any six-dimensional representation of 2.A₅ on which the centre
acts by a scalar, with Hom(W, ∧²V′) ≠ 0 and generically non-zero Pfaffian. Then V′ is one of:
Sym⁵U (Theorem A); U ⊕ Sym³U or U′ ⊕ Sym³U (every map is SL₂-equivariant for U resp. U′, so the
Pfaffian is a chordal cubic); 3 ⊕ 3 or 3′ ⊕ 3′ (determinant of a traceless symmetric 3×3 matrix:
chordal); 3 ⊕ 3′ (the cross-frame determinant, one singular member, c by `golden-operator`; not
rechecked here). Proof: run through the partitions of 6 into dimensions (2, 2, 4, 6) and
(1, 3, 3, 4, 5) and decompose ∧²; 5 ⊕ 1 has a rank-two map only. Hence **a smooth member has
exactly three 2.A₅-equivariant Pfaffian presentations, all with V = Sym⁵U.**

**(b) No invariant quintic.** A section of the cokernel bundle whose zero locus is an A₅-invariant
elliptic quintic would span an invariant line in V = Sym⁵U, which is irreducible. So the three
presentations do **not** come from three A₅-invariant elliptic quintics; the candidate mechanism
"collision of invariant quintics" has to be read as collision of invariant bundles.

**(c) Why smooth members are never branch values** (argument; uses Beauville's correspondence at
the depth of gate 1, partial read). For smooth X the Pfaffian presentations up to equivalence are
the points of the smooth five-dimensional moduli space M_X of rank-two arithmetically
Cohen–Macaulay bundles (instantons twisted by 𝒪(1)); a stable bundle whose class is A₅-fixed is
2.A₅-linearizable (Schur multiplier ℤ/2, A₅ perfect) and its resolution is then equivariant. The
fixed locus of a finite group on a smooth family is smooth over the base, so the fixed points form
an étale cover of the smooth locus of the pencil. By (a) that cover is ℙ¹_ρ. Hence branch values are
singular members.

**(d) Why not the cusps** (proved from the symmetry and one coefficient). The involution ρ ↦ −ρ
covers t ↦ −t and fixes exactly one point of each of the fibres over t = 0 and t = ∞. If t = 0 were
a branch value its fibre 2p + q or 3p would consist of fixed points, so it would be 3·(ρ = 0), and
likewise at ∞: the map would be t = const·ρ³. It is not (the a²b coefficient is non-zero). Since
the branch divisor has degree four, is stable under t ↦ −t, and by (c) lies in the four remaining
singular members, **it is exactly the chordal pair plus the five-A₂ pair, each simple.** So given
(c), the branch locus is forced by symmetry; only the exclusion of the cyclic case uses the formula.

### 4.2 Conjecture: the three presentations are a torsor under a 3-isogeny kernel

**Exact evidence.** The root curve of `sym5-fano-family`, R_z: y² = x³ − 27d²(z+3)(z+27)x +
54d³(z+27)(z²+18z−27), d = z − 5, has the rational 3-isogeny kernel x₀ = 3d(z + 27),
y₀² = 108²·d³(z + 27): the kernel character is (z − 5)(z + 27). The fibre cubic of Theorem A has
discriminant 972(3t² + 1)(5t² − 9) = −3(z − 5)(z + 27)·(54/z)² with z = 9/t². So

**quadratic resolvent of the Pfaffian triple = −3 · (kernel character of R_z → E) = the character
of the kernel of the dual isogeny**, exactly over ℚ(h), not only up to constants.

**Conjecture P.** For a smooth member X_h, the group J(X_h)^{A₅} of A₅-fixed points of the
intermediate Jacobian contains a subgroup scheme G₃ of order three, isomorphic to the kernel of the
3-isogeny dual to R_z → E, and the Abel–Jacobi (second Chern class) map makes the three
A₅-invariant instanton bundles a torsor under G₃. Its class is non-trivial over ℚ(t) (the fibre
cubic is irreducible).

Consequences, each matching Theorem A: three presentations; monodromy inside the affine group
of ℤ/3, which is S₃; the sign of the monodromy is the character through which it acts on G₃, so
branching happens exactly where that character ramifies: at z = 5 (the chordal members, where the
canonical model is the quadratic twist by d = z − 5) and at z = −27 (the five-A₂ members, j = 0,
local monodromy of order six containing −1), and not at the cusps, where the local monodromy is
unipotent, so its action on a group of order three cannot be −1. This is the asymmetry
between the nodal members and the other four. It also explains §3 item 4: over the resolvent curve
G₃ becomes constant and the torsor becomes an unramified ℤ/3-cover, that is a 3-isogeny.

**Supporting lattice computation (sketch, not certified).** For any principally polarized A₅-abelian
variety with H₁ ⊗ ℚ ≅ W₅², the fixed points are H¹(A₅, H₁). Over ℤ₃ the A₅-lattices in W₅ are, up
to scaling, the sum-zero lattice Λ and its dual Λ′ = ℤ^Ω/ℤ𝟙 (reduction 1 + 4, Brauer tree
1 — 5 — 4), with H¹(A₅, Λ) ⊗ ℤ₃ = ℤ/3 and H¹(A₅, Λ′) = 0; a self-dual lattice in W₅² is Λ ⊕ Λ′ (this
uses that the image of ℤ₃A₅ is a hereditary order; not checked). So the 3-part of J^{A₅} is exactly
ℤ/3. The 2-part is at most the image of H¹(A₅, 𝔽₄²) = 𝔽₄ and was not determined.

## 5. Gate 3: the Pfaffian sheets are not the rational gluing sheets

`cubic-gluing-resolvent` `thm:main` (5), (6) and the Kummer normal form: over the signed line the
rational triple is a cyclic cover with group C₃, totally ramified exactly at t² = −1/3 and unramified
at the chordal points. The Pfaffian triple has group S₃ and simple branching at t² = −1/3 and
t² = 9/5. A transposition at a five-A₂ member cannot come from E[2]: there the monodromy acts on
E[2] with order three. **Verdict: no.** The correct comparison is level three, not level two
(Conjecture P): the gluing packet is the 2-primary discriminant, the Pfaffian triple is 3-primary.

## 6. Certificates

Working directory notes/C1422/theorem-a/. SymPy was used as directed by the task brief (exact
arithmetic over ℚ and ℚ(ζ₅)); Ergodis was not used. Singular was not needed.

| File              | Role                                          | Replay                                                                                                   |
|-------------------|-----------------------------------------------|----------------------------------------------------------------------------------------------------------|
| `theorem_a.py`    | exact generator and prover (sympy 1.14.0)     | `taskset -c 0-2,4-14,16-23 uv run --no-project --with sympy==1.14.0 python -I theorem_a.py > theorem_a.json` |
| `theorem_a.json`  | certificate: tensors M₁, M₂, N₀, N_∞, J, K, ℓ_ω, the identity, the map, fibres, resolvent data | `... python -I theorem_a.py --check` regenerates and compares, tree unchanged |
| `check_modp.py`   | independent check, pure Python, primes 11, 31, 41, 61, 71, 101, 131, seed 20261209 | `taskset -c 0-2,4-14,16-23 uv run --no-project python -I check_modp.py > check_modp.json` |
| `check_modp.json` | its certificate (verdict PASS)                |                                                                                                          |
| `SHA256SUMS`      | hashes of the four files                      | `sha256sum -c SHA256SUMS`                                                                                |

`theorem_a.py` certifies: invariance of f; skewness and integrality of the tensors; dim Hom = 2
and the pencil of invariant cubics by characters; Step 3; Step 4 (sum zero, basis, s and c in terms
of J, K); the identity of Theorem A item 1 over ℚ(ζ₅); resultant, Wronskian, discriminant; the
fibres (factorizations multiplied back); the μ-formula; j = 71³/2160, the 3-isogeny of the
discriminant curve and its X₀(3) coordinates; the kernel of R_z and the resolvent identity. It does
not certify: irreducibility claims beyond SymPy's factorization over the stated field; anything in
§4.1(c), §4.2 or the lattice sketch; the identification of the Klein point with the
SL₂(𝔽₁₁)-presentation.

`check_modp.py` uses a different method: the group as 120 explicit matrices over 𝔽_p; the Hom space
by Gaussian elimination on the equivariance equations (nullity 2); equivariance of the tracked
tensors under all 120 elements; the six linear forms as a group orbit labelled by powers of g_S;
Pfaffians evaluated at random points and fitted to s, c; the closed formula for sampled (a : b);
fibre counts over 𝔽_p and the branch values. It shares only the integer tensors with the exact
script. Trusted boundary: Python integers, SymPy polynomial arithmetic.

## 7. What remains open

1. Conjecture P (the torsor statement) and the lattice sketch; the 2-part of J(X_h)^{A₅}.
2. A full-text check of the Beauville / Markushevich–Tikhomirov / Druel statements used in §4.1(c).
3. That ρ = (−2 ± √−11)/3 is the SL₂(𝔽₁₁)-equivariant presentation of Klein's cubic, and that
   ρ = 0, ∞ are the presentations of Tschinkel–Zhang §7 (both expected, by uniqueness arguments).
4. That the 3 ⊕ 3′ determinant is c (cited from `golden-operator`, not rechecked).
5. Characteristics 2, 3, 5.

## 8. Mystery ledger (after the ej + tt pass)

| #  | Feature                                                                                         | Status                                                                                                   |
|----|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
| A1 | Why degree three                                                                                | conjecturally settled: torsor under a 3-isogeny kernel (§4.2); exact resolvent identity is the evidence; proof open |
| A2 | Why the nodal members are not branch values while the chordal and five-A₂ members are            | settled given §4.1(c): forced by t ↦ −t and one coefficient (§4.1(d)); the twist reading is in §4.2       |
| A3 | j = 71³/2160 and z = −80/3                                                                      | settled as far as it is structural: the discriminant curve has a rational 3-isogeny, kernel μ₃ on the resolvent twist (§3 item 4); no meaning found for the member z = −80/3 |
| A4 | Fermat fibre is a cyclic cubic (discriminant 432²)                                              | computed, not explained: the resolvent −3(z−5)(z+27) equals 24² at z = −3; under Conjecture P the dual kernel is then constant at the Fermat member |
| A5 | Klein fibre has a rational point over ℚ(√−11)                                                   | expected: the PSL₂(11)-equivariant presentation; identification not computed (open item 3)               |
| A6 | The z = 27 fibre has discriminant −2⁴·3⁴·11: the prime 11 again (compare C1421 M8)               | unexplained; possibly incidental                                                                          |
| A7 | Segre's two non-S₅ presentations are at ρ = ±√−3, the conference cubic's at ±√5/3                | unexplained                                                                                              |
| A8 | M₂ ≡ 2M₁ modulo 7, K ≡ 10J modulo 7 in the binary model                                         | explained: the binary ℤ-form is not saturated at 7; N₀, N_∞ are; no geometric content                      |
| A9 | Whether the pair (ρ, t) ↦ (−ρ, −t) plus the Fricke involution t ↦ 1/(3t) lifts to the ρ-line     | settled: it does not lift; the branch set t² ∈ {9/5, −1/3} is not Fricke-stable (t² = 9/5 goes to 5/81, which is not a branch value) |

SymPy pitfall met and fixed: `factor(expr, extension=…)` silently left the Klein fibre unfactored;
the script uses `Poly(…, extension=…).factor_list()` and multiplies back.

Discovery track: everything above was looked for; no entry.

## 9. Next step

Gate 3 is answered (no) and can be recorded from §5. Gate 4 (X₀(3)/CM) now has a sharper target:
Conjecture P ties Theorem A to the 3-isogeny of the pair (R_z, E).

`go C1422 clebsch gate 4: X0(3)/CM description; test Conjecture P (Pfaffian triple = torsor under the dual 3-isogeny kernel)`
