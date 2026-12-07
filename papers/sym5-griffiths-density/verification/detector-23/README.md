# Independent Evaluation of Λ₂₃(cl B)

This directory recomputes the detector value Λ₂₃(cl B) = (0,6) of the cited
Selmer paper (Rudd, *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer
Group*, v0.6.0, doi:10.5281/zenodo.24851864; below "the Selmer paper") from
its published formulas and those of the tower paper (Rudd, *Induced Galois
Representations in the Symmetric-Fifth Griffiths Group of an Elliptic Curve*;
the formulas of its §2.1 are those of version v0.4.0,
doi:10.5281/zenodo.24888529). Theorem, lemma and table numbers below refer to
the Selmer paper.

## Result

- Raw detector rows at the markings of the residue w: (3,3,5,5,6) at s = 3 and
  (0,3,2,2,6) at s = −3, equal to Table 2.
- The value of Theorem 3.2(3) is 4 in F₇ at both markings, computed from the
  printed detector vector 8·(5,5,2,0,1)·r and, independently, by evaluating
  the formulas of Theorem 3.2(3) over all 60 elements of A₅.
- The half trace is 4·T₁ on R₉ : y² = x³ + 21x + 12, and κ(T₁) = (4,12) on
  E : y² = x³ − x² − 77x + 289, so Λ₂₃(cl B) = (0,6), a point of order 7 in
  E(F₂₃), #E(F₂₃) = 21. This equals Proposition 3.9 and Table 3.
- The derived detector vector (4,2,6,4,1) equals the printed (5,5,2,0,1) plus
  6·(1,3,3,3,0), so the two agree modulo the relation vector, as Lemma 3.8
  allows.
- The full discrete logarithms modulo 21 of all sixteen non-identity class sums,
  and all sixteen fixed-line counts, equal the published rows
  (`comparison.json`).

## What is computed

For each marking s ∈ {3, −3} (source w, t = 9) and s ∈ {9, −9} (source z,
t = 12) modulo 23, put θ = 6/(s−1) and V_s = {p₃ + θg₃ = 0} ⊂ P(H) over F₂₃;
the class representatives are h ∈ {1, h₂, h₅, h₅′, h₃}, in one-line form
012345, 013254, 024153, 045231, 120534 on the labels (∞,0,1,4,2,3).

1. **Fixed lines.** The lines L with hF(L) = L are exactly the F₂₃-rational
   lines of the twist P(U_h ∩ H), where U_h = {v ∈ K⁶ : hF(v) = v},
   K = F_{23^{2n}} and n = ord h (Galois descent, since (hF)ⁿ = Fⁿ). The search
   runs over every point P of P⁴(F₂₃) (292,561 points) and, for P on the
   cubic, every direction Q in the tangent hyperplane modulo P (553
   directions), keeping those with T(P,Q,Q) = 0 and G(Q) = 0. Each line is
   stored once, keyed by its reduced row echelon form; each lifted line is
   checked to lie on V_s and to be fixed by hF.
2. **Completeness.** Since H¹(S̄) ≅ W ⊗ H¹(R̄) as an A₅ × Frobenius module,
   with H² = ∧²H¹ and H³ ≅ H¹(−1), the Lefschetz trace formula gives
   #Fix(hF) = 1 − aχ + (a²χ² − χ(h²)(a² − 2p))/2 − p·aχ + p², where
   χ = χ_W(h) and a = a₂₃(R) = 3: 375, 555, 588, 530, 530 for
   h = 1, h₂, h₃, h₅, h₅′. The enumeration finds exactly these counts at all
   four markings (20 of 20). The formula presumes smoothness, which
   `smoothness.py` certifies: a Gröbner basis over F₂₃ of the five partials
   is primary to the irrelevant ideal at all four values of θ.
3. **Edge maps.** f₄₅ follows the incidence recipe (tower paper §2.1,
   Selmer paper §2.3): project from ℓ₀, intersect with Q₀ over K, normalize
   L_w = 1, set D_k = (u, (w+uy)/λ), apply ρ_s and add; every point is checked
   to lie on D and on R_t. Then f_{i5} = f₄₅ ∘ g⁻¹ with g(4) = i, g(5) = 5; if
   both choices of g leave the incidence open, −f_{5i} or a triangle route
   f_{ij} + f_{j5} is used (t_{ij} = 0 because #R(F₂₃) is odd). Every f_{i5}
   on every fixed line is evaluated; the counts of alternative routes are in
   `results.json` under `edge_eval_stats`.
4. **Sums and logarithms.** σ_{h,i} = Σ_L f_{i5}(L) is checked to lie in
   R(F₂₃); log P = c where 15P = c·T₁, G_R is the lexicographically first
   point of order 21 and T₁ = 15·G_R.
5. **Detector.** Theorem 3.2(3) is evaluated over F₇ from its formulas: I₀,
   c_h, τ_g, the invariant space (dimension 3), the forms m_{g,i} (rank 2) and
   D. σ is extended to all 60 elements by
   σ_{khk⁻¹,i} = σ_{h,k⁻¹i} − σ_{h,k⁻¹5}, with no conflict over any
   conjugator. The value is computed as 8Σκb and through the ℓ_S system
   m_{g,i}(ℓ_S) = 4b_{g,i} (300 equations, consistent at all four markings);
   both agree with 8·(5,5,2,0,1)·r.
6. **Transport.** κ = κ₀ ∘ κ_w with c ≡ 19 (mod 23) and deg κ = 1; κ(T₁) is
   checked to lie on E.

`identities.py` checks symbolically over Q(θ) and Q(s) the cubic
decomposition, the leading coefficient of Φ_s, that ρ_s lands on R_t, the
conic Q₀, and that the orbit O of {∞,0,1} is the correct one of the two
triple orbits.

## Controls

Values are in `results.json` under `controls`.

| Control                                                        | Expected            | Obtained                          |
|----------------------------------------------------------------|---------------------|-----------------------------------|
| Repeated-label star (f₀₅,f₀₅,f₂₅,f₃₅,f₄₅)                      | 0                   | 0                                 |
| Swapped star (f₁₅,f₀₅,f₂₅,f₃₅,f₄₅)                             | −4 = 3              | 3                                 |
| [−1]∘f (sign of ρ flipped, full recomputation), s = ±3         | 3; symmetric sum 0  | 3 and 3; sums 0                   |
| Agreement at ±s                                                | equal               | w: 4, 4; z: 0, 0                  |
| Change of class representative (direct twisted enumeration)    | conjugation formula | all four classes match            |
| Random change of spanning vectors of lines (seed 1375)         | same f values       | 200 evaluations, 0 mismatches     |
| Weierstrass rescaling u = 5, T₁ transported                    | same logs, value 4  | same logs, value 4                |
| Generator change G → 2G                                        | value halved        | 2                                 |
| Every f_{i5} by a triangle route f_{ij} + f_{j5}                | same logs, value 4  | same logs, value 4                |
| Pointwise f_{ij} + f_{jk} + f_{ki} = O                         | O                   | 72 tests, 0 failures              |
| Λ₂₃(cl A) at the z-markings ±9 (rows (3,4,5,4,4), (1,4,3,2,4)) | 0                   | 0                                 |
| Identity class σ₁                                              | 0                   | 0 at all four markings            |
| Relation r₁ + 3r₂ + 3r₃ + 3r₄                                  | 0                   | 0 at all four markings            |

The two star controls and the generator change test the linear algebra only;
the sign flip, the representative and basis changes, the rescaling and the
triangle routes exercise the enumeration and the edge maps. In the triangle
control, 22 of 12,890 line-edge evaluations have no triangle route and use the
direct one.

## Shared and independent

Shared with the Selmer paper: the formulas (the cubic, Φ_s, ρ_s, f_{ij},
Theorem 3.2(3), the transport maps), the label order (∞,0,1,4,2,3), the basis
x_i ↔ e_i − e₅, the representatives h₂, h₅, h₅′, h₃, the normalization of G_R
and T₁, and the identity B = (κ^{×5})_* X_w. Theorem 3.2, Lemmas 3.3 and 3.4,
and the specialization of the edge maps are taken as stated.

Independent: all code, written from the published formulas, with its own
arithmetic in F_{23^N} (N ≤ 10, pure Python) and its own linear algebra over
F₇. The line enumeration runs over the F₂₃-form of the twist by a point and
tangent-direction search, rather than by the enumeration of the Selmer
paper's package. The detector vector is derived rather than imported, the
identity class is enumerated, and σ is computed for all 60 elements.
`compare.py` holds the published reference values, transcribed from the Selmer
paper's verification package (v0.6.0, commit 0fb7435d), with the SHA-256
identities of the source files in its header.

## Finite checks at 23 of the appendix "Local classes at good residues"

`certificate.py` prints `certificate.json` for the two markings s = ±3 of the
residue 9. It uses the same modules, labels and normalizations as `run.py` and
asserts that its logarithms of the class sums equal those of `results.json`.

- **Good residue.** Φ_s = 21v³ + 6v² + 12v + 2 (s = 3) and 8v³ + 2v² + v + 15
  (s = −3) over F₂₃, with discriminants 3 and 9 and nonzero constant terms;
  the scalars θ, m, s² + 3 and the discriminant of the root model are
  nonzero. Of the 375 lines over F₂₃, 328 and 312 lie in the incidence open:
  the recipe for f₄₅ is defined on them and neither incidence point has
  r = 0.
- **Linear algebra over F₇.** I₀ has rank 45; dim L = 3; the forms m_{g,i}
  have rank 2 on L and D lies in their span.
- **Routes.** For each fixed line L and each i, the value f_{i5}(L) is taken
  from the first defined expression among f₄₅(g⁻¹L) for the two g with
  g(4) = i, g(5) = 5, then −f₄₅(g⁻¹L) for the two g with g(4) = 5, g(5) = i,
  then a triangle f_{ij}(L) + f_{j5}(L). The recipe is undefined on a line
  that meets ℓ₀, whose projection from ℓ₀ is tangent to Q₀, or whose
  projection passes through the point of Q₀ with L_w = 0. The two residual
  lines over a point of Q₀ meet on ℓ₀, so a line through that node meets ℓ₀
  and falls under the first case; where the residual lines coincide (r = 0)
  the incidence point (u, 0) of D is still determined. At s = 3 the first
  expression is defined in 12,520 of the 12,890 cases and a triangle is used
  in 370 (235 for the identity class, 135 for h₂); at s = −3 the numbers are
  12,478 and 412 (315 and 97). In the triangle cases all four direct
  expressions are undefined. The file records the counts of each reason.
- **Agreement.** Wherever several of the four direct expressions are defined
  they agree: 39,921 comparisons at s = 3 and 39,924 at s = −3, no mismatch.
- **The value.** The 300 equations m_{g,i}(ℓ) = b_{g,i} have a solution in
  L, and N_s = Σ v_{g,i} b_{g,i} = 5 at both markings for a solution v of
  Σ v_{g,i} m_{g,i} = D on L. The table `theta` lists
  (c₃N₃ + c₋₃N₋₃)/10 mod 7 for c₃, c₋₃ ∈ {1, 2, 4}; every entry is
  nonzero, and the entry for (4, 4) is 4.

The markings s and −s are exchanged by a coordinate permutation outside A₅,
so the equality N₃ = N₋₃ is not an independent confirmation.

## What this certifies

By exhaustive finite computation: the fixed-line counts and sums and the raw
rows at the four markings, the F₇ linear algebra of Theorem 3.2(3), the
transport arithmetic, and smoothness of V_s at the four markings. It does not
certify Theorem 3.2(1) and (3) themselves, Lemma 3.4, the Néron
specialization of the edge maps, or that the incidence open in characteristic
0 specializes; these remain proved in the cited papers.

## Replay

From the paper root:

```sh
make detector-check
# equivalently:
nix develop "path:$PWD#detector" -c bash verification/replay.sh --detector
```

The `detector` shell of the paper flake supplies the pinned Python 3 with
NumPy and SymPy (Python 3.14.6, NumPy 2.5.1, SymPy 1.14.0 at the locked
nixpkgs revision). `replay.sh` checks `SHA256SUMS`, regenerates the five JSON
outputs in a temporary directory and compares them byte for byte with the
tracked files; it writes nothing here. It takes about six minutes on one
core and under 1 GiB of memory. Outputs are deterministic (sorted keys, no
timestamps or paths; the one random control uses seed 1375). NumPy is used
only for integer arrays and small determinants, SymPy only in
`identities.py` and `smoothness.py`.
