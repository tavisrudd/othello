# C1422 gate 4: X₀(3)/CM description of the A₅ pencil, and Conjecture P

Date: 2026-12-09. Lane `clebsch`. Card C1422, gate 4. No manuscript was edited.
Bundle: notes/C1422/gate4/ (`lattice.py`, `modular.py`, `fermat.py`, `pointcount.py`, their `.json`
outputs, `SHA256SUMS`).

**Gate result: PASS.** Every item of gate 4 is settled. Conjecture P of notes/C1422/theorem-a.md §4.2
is now a theorem, conditional on three cited inputs (§5.3). Two of the gate's sub-items were already in
print in our own papers; this report cites them and re-certifies them.

Vibe: great. The lattice computation gives J(X)^{A₅} ≅ ℤ/3 exactly when the 2-primary gluing sheet is
golden. Combined with the Abel–Jacobi open immersion, Theorem A's "three presentations" becomes "a
torsor under the dual 3-isogeny kernel".

## 1. Notation

The member is X_t = {s + t·c = 0} (Theorem A), or X_h = {(h − 1)Σx³ + 6Σ_O x_ix_jx_k = 0} (model of
`sym5-fano-family`), with h = 3/t and z = h² = 9/t². R_z is the root curve
y² = x³ − 27d²(z+3)(z+27)x + 54d³(z+27)(z²+18z−27), d = z − 5. φ: R_z → E_z is the 3-isogeny with
kernel x₀ = 3d(z+27), and φ̂ is its dual. j₁(z) = (z+27)(z+3)³/z and j₂(z) = (z+27)(z+243)³/z³.

## 2. X₀(3): Hauptmodul and Fricke (in print, re-certified)

**Statement.** j(R_z) = j₁(z) and j(E_z) = j₂(z). With z = (η(τ)/η(3τ))¹², these are j(3τ) and j(τ)
respectively. Because j₁ has degree 4 = [PSL₂ℤ : Γ₀(3)], the map z ↦ (R_z → E_z) identifies ℙ¹_z
with X₀(3), so z is a Hauptmodul for the (root, quotient) pair. The Fricke involution is z ↦ 729/z:
j₁(729/z) = j₂(z). It exchanges the cusp z = ∞ (width 1), which is the Segre cubic t = 0, with the
cusp z = 0 (width 3), which is the conference cubic t = ∞. Its fixed points are z = ±27. The signed
pencil line ℙ¹_t is the double cover z = 9/t², branched at the two cusps. This is the sign curve of
`cubic-gluing-resolvent` thm:main (4) (r = 9t, r² = T = 729/z).

**Status.** In print: `sym5-fano-family` §cycles (the η-quotient identities, checked through q³⁵, and
the Fricke involution) and `cubic-gluing-resolvent` thm:main (1) and (3). Re-certified in
`modular.py`:

- j(R_z) = j₁.
- Vélu quotient E_z: y² = x³ − 27d²(z+27)(z+243)x + 54d³(z+27)(z² − 486z − 19683), with j = j₂.
- Both q-identities through q⁴¹.
- The Fricke identity.
- The pole orders at the cusps.
- Discriminants: Δ(R_z) ∝ z(z−5)⁶(z+27)² and Δ(E_z) ∝ z³(z−5)⁶(z+27)².

Kernel characters: ker φ = ⟨(x₀, y₀)⟩ with y₀² = 108²d³(z+27). So ker φ ≅ ℤ/3 twisted by
(z−5)(z+27), and ker φ̂ ≅ Hom(ker φ, μ₃) is twisted by −3(z−5)(z+27).

## 3. CM members

`modular.py` computes every point of X₀(3) at which both curves have CM by an order of class number
one. It solves j₁(z) = j_{D₁} and j₂(z) = j_{D₂} for all pairs of the class-number-one
discriminants. The search domain is exactly those pairs; points of higher class number are not
listed. The complete list:

| z                | D(root) / D(quotient) | t² = 9/z             | Member                                        | Modular meaning                                   |
|------------------|-----------------------|----------------------|-----------------------------------------------|---------------------------------------------------|
| −27              | −3 / −3               | −1/3                 | five-A₂ pair (singular)                       | Heegner (3 ramified), Fricke-fixed, elliptic point of order 3 |
| 27               | −12 / −12             | 1/3                  | s ± c/√3 (smooth)                             | Fricke-fixed, 3-isogeny √−3 on ℤ[√−3]               |
| −3               | −3 / −27              | −3                   | **Fermat cubic** (exact, §3.1)                | descending 3-isogeny 𝒪_K → order of conductor 3   |
| −243             | −27 / −3              | −1/27                | smooth; Fricke image of Fermat                | ascending 3-isogeny                               |
| 5 ± 8√−11        | −11 / −11             | (5 ∓ 8√−11)/81       | Klein's cubic (C1421 evidence; gate 5)        | Heegner pair; Fricke = complex conjugation        |
| −23 ± 10√−2      | −8 / −8               | 81w² + 46w + 9 = 0, w = t² | smooth pair, **not on the card's list** | Heegner pair (3 splits in ℚ(√−2)); Fricke = complex conjugation |

The chordal members (z = 5) are not CM: j₁(5) = 2¹⁴/5 is not integral. They are the points where the
twist parameter d vanishes. For both Heegner pairs, 729/z equals the complex conjugate of z, because
the class number is one.

### 3.1 The Fermat member, exactly (`fermat.py`)

Take an A₄ < A₅ and let ℓ be its ω-eigenform on W*. The five A₅-translates ℓ₁, …, ℓ₅ are
independent on W (determinant 8√−3), and Σℓᵢ³ = 0 is exactly X_h with h = −√−3, so z = −3 and
t² = −3. This settles the Fermat half of gate 5.

**The Fermat cubic occurs only at z = −3.** Aut(Fermat) = μ₃⁵/μ₃ ⋊ S₅. An A₅ inside it acting
irreducibly is a complement in μ₃⁵/μ₃ ⋊ A₅, and the complements are classified by
H¹(A₅, 𝔽₃⁵/𝔽₃) ≅ H¹(A₄, 𝔽₃) = 𝔽₃. Class 0 is the permutation action, which is reducible (4 + 1).
The classes ±c are the monomial representation Ind_{A₄}^{A₅}ω ≅ W₅ and its conjugate. Complex
conjugation acts on μ₃ by inversion, so it exchanges ±c. One of them sits at z = −3, so the other
sits at z = −3 as well.

### 3.2 The z = 27 member

The z = 27 member X_{t = ±1/√3} has J ~ R₂₇⁵ with j(R₂₇) = 54000 (CM by ℤ[√−3]). So its
intermediate Jacobian is isogenous to that of the Fermat cubic, but it is not the Fermat cubic
(§3.1). By Torelli it therefore has a different principally polarized Jacobian. It is not Klein's
cubic, since the CM fields differ. It is not the C₃ × S₅ cubic Y₆ of Hartlieb Lemma 5.5: the unique
A₅ in C₃ × S₅ acts on ℂ⁵ as 4 + 1, whereas the pencil's A₅ acts irreducibly. (Wei–Yu Example
3.1(6) gives Y₆ as Σ₁⁶xᵢ³ = 0, x₁ + … + x₅ = 0, so the 4 + 1 action is confirmed; see gate4-lit.md.)
Whether Aut(X₂₇) = A₅ is **open**. Wei–Yu classify the maximal groups only up to abstract
isomorphism, so subgroups of C₃⁴ ⋊ S₅ that contain A₅ without normalizing it are not excluded by the
argument N_{PGL₅}(A₅) = S₅ (correction after the full-text read).

**Its A₅-equivariant endomorphism ring has discriminant −48 (`cm27.py`).** At z = 27 the norm axis has
CM by ℤ[√−3], and the 3-isogeny is √−3 itself, so K₃ = ker(√−3) ⊗ H₃. On the six-axis lattice, √−3
and 1 + √−3 do not preserve L, while 2√−3 does. The only orders between ℤ[2√−3] and the maximal order
are ℤ[√−3] and the maximal order, so End(J)^{A₅} = ℤ + 2ℤ[√−3], of discriminant −48. The reason is that
√−3 acts on E[2] unipotently and fixes only the F₂-rational line, so it never stabilizes a golden
sheet. The rational sheet (1:1) would give −12. This confirms transfer-study T7: J(X₂₇) is not an
ℤ[√−3]-lattice tensor E, unlike Fermat (−3) and Klein (−11).

In one line, the z = 27 member is the second Fricke-fixed point of X₀(3) (CM −12): a smooth member
with automorphism group A₅ whose intermediate Jacobian is isogenous to, but not isomorphic to, that
of the Fermat cubic. Gate-1 tension 5 is resolved: Y₆ is not a member, so Hartlieb's
M_{H₁} ∩ M_{H₂} ∋ Y₆ cannot refer to this pencil.

## 4. J(X_z) ~ R_z⁵ for every smooth member

**Proposition.** For every smooth member X_h over a field k of characteristic 0, J(X_h) is
k-isogenous to R_z⁵, z = h². Equivalently it is k-isogenous to E_z⁵, because φ is defined over k.

**Proof.** `sym5-fano-selmer` prop:edge-maps gives a k-isogeny Alb(S_h) → R_z⁵ through the five edge
maps, whenever f₄₅ is non-constant and D, R_z are nonsingular. Over the smooth locus U of the pencil,
the relative Albanese is an abelian scheme. R_z is an elliptic scheme over U, because Δ(R_z) vanishes
only at z ∈ {0, 5, −27}, and those are singular members. The edge maps are defined over the function
field. f₄₅ is non-constant at the calibrated member (lem:calibration, z = −11), and constancy is a
closed condition, so f₄₅ is non-constant at the generic point. A homomorphism of abelian schemes over
a normal base extends from the generic fibre (Faltings–Chai I.2.7), and its degree is constant. ∎
This sharpens Hartlieb's existence statement (Rem. 5.8) by naming the curve and its twist, over the
field of definition. The singular members have no abelian intermediate Jacobian:

- z = 0 and z = ∞: multiplicative degeneration.
- z = −27: finite local monodromy containing −1, j = 0.
- z = 5: the twist d = 0 degenerates.

**Independent check (`pointcount.py`).** The Lefschetz trace formula predicts
#X_h(𝔽_p) = 1 + p + p² + p³ − 5p·a_p(R_{h²}). This holds for every smooth member with z ∉ {0, 5, −27},
for p ∈ {7, 11, 13, 17, 19, 23}: 74 members, no failure. The twist by (z − 5) fails at each of these
primes, so the twist is pinned. The check is a brute-force count of 𝔽_p-points; it shares no code
with the edge-map proof.

## 5. Conjecture P

### 5.1 The fixed subgroup J^{A₅} (`lattice.py`)

By the six-axis companion (lem:relative-six-axis, prop:principal-gluing-packet), H₁(J, ℤ) is
T ⊗ Λ′ + K̃. Here T = H₁(E, ℤ), Λ′ = ℤ^Ω/ℤ𝟙 with form 6I − J, and K = K₂ + K₃. K₂ is one of the five
points of ℙ¹(𝔽₄) and K₃ = C ⊗ H₃ for a line C ⊂ E[3]. (E⊗Λ′ ⊗ ℝ)^{A₅} = 0, so
J^{A₅} = {x : (g − 1)x ∈ L for all g}/L, which the script reads off a Smith normal form. For all 20
choices of (K₂, K₃) it certifies that K is isotropic, that L is unimodular and A₅-stable, and the
group:

| K₂ sheet               | any K₃ line | J^{A₅} |
|------------------------|-------------|--------|
| (1:0), (0:1), (1:1)    | all four    | ℤ/6    |
| (1:φ), (1:φ²) (golden) | all four    | **ℤ/3** |

The source determinant is 6⁸. H¹(A₅, H₃) = 𝔽₃ and H¹(A₅, H₂) = 𝔽₄ (brute force), and End_{A₅}(H₂) = 𝔽₄.
sympy's Smith normal form and an own integer elimination agree.

The companion's actual kernel is golden, so **J(X)^{A₅} ≅ ℤ/3** for every smooth member, with no
2-part. Galois structure: (E⊗Λ′)^{A₅} = 0, and H¹(A₅, E⊗Λ′) is a 2-group (an extension of
H²(A₅, E) = (ℤ/2)² by Hom(D₅, E) = E[2]). Hence J^{A₅} ≅ H¹(A₅, C ⊗ H₃) = C ⊗ H¹(A₅, H₃) ≅ C as Galois
modules. Here C is a rational line in the 3-torsion of the norm axis 𝓔, and j(𝓔) = j₂(z).

C is the unique rational line. The mod-3 image over ℚ(z) at the generic point of X₀(3) is a Borel
subgroup, and its index-2 subgroup (over ℚ(t)) still contains the 3-Sylow. So **C = ker φ̂**.

### 5.2 Theorem P

**Theorem P.** Let X be a smooth member over a field k of characteristic 0 (the sources work over ℂ;
the statement transfers by the Lefschetz principle, because X, the A₅ action, M₀, J and c₂ are
defined over a finitely generated subfield and are compatible with extension of algebraically closed
fields). The three 2.A₅-equivariant
Pfaffian presentations of Theorem A are the three A₅-invariant instanton bundles. Their second Chern
classes are exactly the A₅-fixed points of the torsor J^{(2)} of Abel–Jacobi classes, which is a
torsor under J^{A₅} ≅ ker φ̂ (a finite étale group scheme of order three). Its Galois character is
−3(z−5)(z+27). The torsor class is non-trivial over ℚ(t).

**Proof.**

1. Over k̄, distinct ρ give non-isomorphic bundles. The linearization is unique up to scalars, so
   an isomorphism of resolutions can be taken equivariant, hence scalar on the irreducible V.
2. Every A₅-invariant instanton is 2.A₅-linearizable, and its resolution is equivariant with V of
   dimension six. By Theorem A §4.1(a), V = Sym⁵U, so the bundle lies in the ρ-line.
3. By steps 1 and 2, the locally free stable moduli M₀ has exactly three A₅-fixed points (Theorem A:
   no smooth member is a branch value).
4. c₂ : M₀ → J^{(2)} is an open immersion: Iliev–Markushevich Thm 3.2 with Cor 5.1 (degree one,
   every smooth cubic), Druel Cor 2.6, and independently Beauville "Vector bundles on the cubic
   threefold" Prop 5.2 (arXiv versions, read in part: notes/C1422/gate4-lit.md). Equivariance is
   not stated in the sources; it follows from the functoriality of c₂. So c₂ is injective on fixed
   points.
5. (J^{(2)})^{A₅} is non-empty by step 3, so it is a torsor under J^{A₅}, which has order 3 by §5.1.
   Three injective points in a set of three give a bijection.
6. Galois: J^{A₅} ≅ ker φ̂ (§5.1). The monodromy acts on the torsor affinely, with linear part the
   character of ker φ̂. The sign of an affine permutation of 𝔽₃ is its linear part, so the quadratic
   resolvent of the fibre cubic is that character. Gate 2 computed it, independently, as
   −3(z−5)(z+27): this is the kernel character of φ̂ for the twist of `sym5-fano-family`, which is
   also the twist pinned in §4.
7. Non-triviality: the fibre cubic is irreducible over ℚ(t) (gate 2). ∎

### 5.3 Inputs the proof rests on

1. The six-axis companion of `cubic-stabilization-m1`: lem:relative-six-axis and
   prop:principal-gluing-packet (own work; Lean coverage "fragment"). This includes the statement
   that the actual 2-primary kernel is golden.
2. The open immersion c₂ : M₀ → J (item 4 of the proof), read in the arXiv versions: confirmed over
   ℂ. Markushevich–Tikhomirov alone give only étaleness for a general cubic (their Thm 5.6).
3. Beauville's Pfaffian ↔ instanton correspondence: confirmed, but assembled from "Determinantal
   hypersurfaces" Thm B, Cor 2.4, Props 8.2 and 8.5, (8.6) and "Vector bundles" Prop 1.1, Cor 1.3.
   The uniqueness of the minimal resolution ((1.6) there) supports step 1.

**Second route to |J^{A₅}| = 3, independent of the lattice.** The closure M̄ of M₀ in the
semistable moduli maps to J^{(2)} as the blow-up along a surface F₂ ≅ F (Druel Thm 4.8, Beauville
Thm 6.3). The locally free stable locus maps onto J^{(2)} ∖ (F+F) (Beauville Cor 6.4). Let y be an
A₅-fixed point of J^{(2)}.

- If y ∈ F₂, it is an A₅-fixed line of X.
- If y ∉ F₂, its unique preimage in M̄ is fixed. If that preimage is a strictly semistable class
  I_ℓ ⊕ I_ℓ′, the pair {ℓ, ℓ′} is A₅-stable, so each line is fixed (A₅ has no subgroup of index two).

A fixed line is a 2-dimensional invariant subspace of the irreducible W₅, which is impossible. So
every A₅-fixed point of J^{(2)} is the class of an instanton, and Theorem A gives |J^{A₅}| = 3
directly. The argument is due to the auditor (gate4-lit.md) and was checked here. It also uses the
equivariance of the S-equivalence description.

Consequence: Theorem A's count **forces the golden 2-primary sheet**, since the rational sheets give
J^{A₅} = ℤ/6 (§5.1). This is an independent proof, through Pfaffians, of the six-axis companion's
exotic-sheet selection.

## 6. Certificates

Working directory notes/C1422/gate4/. Ergodis (~/src/ergodis) was checked and not used. Its kernels
are MILP/SAT/Datalog/Rel; it has no integer Smith form, polynomial algebra or elliptic-curve
arithmetic, and these computations are small. SymPy 1.14.0 and NumPy 2.5.4 were used instead.

| File            | Bytes | Certifies                                                     | Replay (prefix `taskset -c 0-2,4-14,16-23 uv run --no-project`) |
|-----------------|-------|---------------------------------------------------------------|------------------------------------------------------------------|
| `lattice.py`    | 15339 | J^{A₅} for all 20 kernels; unimodularity; H¹ of the hearts    | `--with sympy==1.14.0 python -I lattice.py > lattice.json`      |
| `lattice.json`  | 1227  | output                                                        |                                                                  |
| `modular.py`    | 7530  | §2 identities, q-checks, class-number-one CM points, named members | `--with sympy==1.14.0 python -I modular.py > modular.json`  |
| `modular.json`  | 3070  | output                                                        |                                                                  |
| `fermat.py`     | 4829  | Fermat at z = −3 exactly                                      | `--with sympy==1.14.0 python -I fermat.py > fermat.json`        |
| `fermat.json`   | 292   | output                                                        |                                                                  |
| `pointcount.py` | 4363  | #X_h(𝔽_p) = trace prediction from R_z⁵, p ≤ 23               | `--with numpy==2.5.4 python -I pointcount.py > pointcount.json` |
| `pointcount.json` | 15510 | output (verdict PASS)                                       |                                                                  |
| `cm27.py`       | 2951  | End(J)^{A₅} at z = 27 for each 2-primary sheet (imports `lattice.py`) | `--with sympy==1.14.0 python -I cm27.py > cm27.json` |
| `cm27.json`     | 1115  | output                                                        |                                                                  |
| `SHA256SUMS`    |       | hashes of the ten files                                     | `sha256sum -c SHA256SUMS`                                        |

**Independent checks.**

- `lattice.py`: two Smith-form routines must agree.
- `modular.py`: q-series against symbolic identities.
- `pointcount.py`: point counts check §4 independently of the edge-map proof.
- `lattice.py`, `modular.py` and `fermat.py` were replayed byte-identically.

**Not certified.**

- The cited inputs of §5.3.
- Wei–Yu.
- The Klein location: certified exactly in gate 5 (notes/C1422/gate5.md).
- Point counts are evidence for §4, not proof; the proof is the citation chain.

## 7. Literature gaps

1. Druel, Markushevich–Tikhomirov, Iliev–Markushevich, Beauville (both), Wei–Yu: read in part, in
   their arXiv versions (gate4-lit.md); the published versions are unread. All work over ℂ.
2. Aut(X₂₇) = A₅ is open (§3.2).
3. Faltings–Chai I.2.7, standard; cited from memory.
4. Hartlieb Lemma 5.5: the tension is resolved (§3.2), but the paper's own definition of M_{H₂} was
   not reread.

## 8. Mystery ledger (after the ej + tt pass)

| #  | Feature | Status |
|----|---------|--------|
| B1 | Why the Pfaffian map has degree three | **settled** (Theorem P, conditional on §5.3) |
| B2 | Why the gate-2 resolvent equals the kernel character of φ̂ exactly | **settled**: the sign of the affine monodromy is the character of J^{A₅} = ker φ̂ |
| B3 | Golden versus rational sheet | **settled**: the lattice gives ℤ/3 versus ℤ/6, and Theorem A's count forces golden through the Druel–Beauville image (§5.3) |
| B4 | The −8 Heegner pair z = −23 ± 10√−2 and the Fricke-Fermat member z = −243 | new special smooth members (J ~ E_{√−2}⁵ and E_{(−27)}⁵); geometric meaning unknown. Cheap test: Eckardt points or Hessian factorization |
| B5 | z = 27 fibre discriminant −2⁴3⁴11 (theorem-a A6) | still unexplained |
| B6 | Is the Pfaffian ρ-line a modular curve? | **settled: no**. It branches over z = 5, which is neither a cusp nor an elliptic point of X₀(3) |
| B7 | Is the torsor class a Kummer image δ(P) of a section P ∈ R_z(ℚ(h)) under φ̂? | open. Test: search for P with φ̂⁻¹(P) generating the ρ-cubic field |
| B8 | Hartlieb Lemma 5.5 and Y₆ | settled: Y₆ is not a member (§3.2) |
| B9 | Transfer-study T7: is End(J)^{A₅} at z = 27 the order of discriminant −48? | **settled: yes** (`cm27.py`, §3.2), in the six-axis model |

Discovery track: everything above was looked for; no entry.

## 9. Next

Gate 5 is half done: Fermat is exact (§3.1). What remains is the exact Klein certificate: the
PSL₂(11) presentation, and ρ = (−2 ± √−11)/3 as its rational point.

`go C1422 clebsch gate 5: exact Klein certificate (z = 5 ± 8√−11; PSL2(11)-equivariant presentation at ρ = (−2±√−11)/3)`
