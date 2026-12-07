# C1386: change of regulator prime and the cofinite theorem

Worker claude-c1386, 2026-12-06. Card C1386 (lane cubic-threefolds). Inputs (read only):
`notes/C1383/torsor.md` (cited as **T**, with its section and statement numbers), C1383
`redteam-fable.md`, `repaircheck-fable.md`, `astra-routes.md`, `notes/C1381/report.md` and
`repairs.md` (cited as **R**), and papers/sym5-griffiths-density (cited by label; read only).
Bundle: `notes/C1386/bundle/` (section 9).

Named-expert routing: no entry of `notes/2026-07-07-named-expert-personas-context.md` applies
(as for C1383); no dossier was loaded.

## 0. Summary

Status labels: **proved** (argument written here); **imported** (non-author literature, exact
place, read depth in §8); **internal** (proved in C1381 or C1383, red-teamed and repair-checked
there, used unchanged); **self-import** (a labelled result of sym5-griffiths-density);
**computed** (exact computation in the bundle, replayed byte for byte); **checked** (consistency
check only, never evidence for an exact statement).

**Main theorem (Theorem 6.1; proved, modulo the imports of §8).** There is a finite set
`Σ ⊂ Q`, not effective, such that for every `j ∈ Q − Σ` and every elliptic curve `E'` over a
number field with `j(E') = j`, the group `Π Griff^3(E'^5_k)_Q` is infinite-dimensional for
`k = Q̄` and `k = C`. No hypothesis on `E'` remains: `Σ` contains the thirteen rational CM
`j`-invariants, and every other rational `j` outside a finite set is reached by the
own-parameter, depth-0 certificate route at a suitable regulator prime `ℓ`.

**The prime.** Any prime `ℓ` with

    ℓ ≡ 3 (mod 4),   ℓ ≥ 37,   ℓ ∉ P_η

works, where `P_η` is the finite set of primes `ℓ ∤ 30` dividing the topological class `η` of
§1 (equivalently, `ℓ ∉ P_η` iff the geometric mod-`ℓ` torsor class `b_ℓ` is nonzero). `P_η` is
finite and `7 ∉ P_η`, but `P_η` is not computed, so no explicit `ℓ` is produced. Such `ℓ` exist
(Dirichlet, or Euclid's argument for primes `≡ 3 mod 4`). Each condition is used once:
`ℓ ∤ 30` coefficients; `ℓ ≡ 3 mod 4` the `j = 1728` clause of (T) and, with `ℓ ≥ 7`, the coset
form of Theorem B; `ℓ ≥ 19` gonality `> 8`; `ℓ ≥ 37` every maximal non-surjective level-`ℓ` curve
of genus `≥ 2` by an elementary argument (`ℓ ≥ 17` via the deeper imports of Remark 5.4);
`ℓ ∉ P_η` the torsor class is nonzero.

| Gate item                                                       | Status                                                                                      | Where   |
|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------|---------|
| 1. Betti–étale comparison; `η` of infinite order; `b_ℓ ≠ 0`     | proved, with one imported comparison (rational compatibility of cycle classes, made integral here) | §1      |
| 2. affine monodromy `V_ℓ ⋊ SL_2(F_ℓ)`                           | proved for every `ℓ ∤ 30` with `b_ℓ ≠ 0` (linear part for every `ℓ ≥ 5`)                     | §2      |
| 3. certificate theorem at `ℓ` (towers, amplification, torsion, (T), determinants, Theorem B coset form) | proved; every row of T §7.4 accounted for (table 3.6)                  | §3      |
| 4. gonality `> 8`, all parameters of degree `≤ 4`               | proved for `ℓ ≥ 19` (Lemma T 7.7(1), constant 84); threshold computed                       | §4      |
| 5. finiteness of non-surjective mod-`ℓ` rational `j`           | proved for every prime `ℓ ≥ 37` (Serre's classification and Baran's genus formulas imported, verified; exceptional case proved; genera computed in two routes) | §5      |
| 6. the cofinite theorem                                          | proved; no residual hypothesis; exceptional set `Σ` described exactly                       | §6      |

What C1383 left open and what happens to it: gaps 2 and 3 (Borel and Cartan images at 7) and
the curve-of-sections bounds are not needed at all; the level-7 families `X_0(7)`, `X_s^+(7)`,
`X_ns^+(7)` disappear because at `ℓ ≥ 37` every level-`ℓ` obstruction is a curve of genus `≥ 2`,
and quartic parameters are covered by gonality.

Fable red team: not run by this worker (the supervisor's step, per the card).

## 1. Gate 1: the integral class `η` and the comparison

### 1.1 The class `c_ℓ`

Notation of T §1.1. For a prime `ℓ ∤ 30` put `Λ_ℓ = Z/ℓ`, `V_ℓ = Sym^5 R[ℓ] ⊗ μ_ℓ^{⊗−2}` on `U`.

**Proposition 1.1 (proved).** T Lemma 2.1 and T Theorem 2.2 hold with `7` replaced by `ℓ`:
there is `c_ℓ ∈ H^1(U, V_ℓ)` with `t_0^* c_ℓ = cl_ℓ(X_{t_0}) mod ℓ` at every admissible point
`t_0` of every characteristic-0 field, compatible with base change.

*Proof.* T Lemma 2.1 uses about `Λ` only that `5!` and `2` are units (the projector, `a_i = ±1/2`)
and that `Λ` is invertible on `B`; its imports (SGA 4 XVIII 2.9, 3.2.5; smooth and proper base
change; Fact (C); T Prop. 1.4) do not involve the prime. T Theorem 2.2 uses only Lemma 2.1 and
T Prop. 1.4. ∎

Write `c_{ℓ,geom}` for its restriction to `U_{Q̄}`, and **`b_ℓ := c_{ℓ,geom}`**. By SGA 4 XVI
Cor. 1.6 (imported, verified), `H^q(U_{Q̄}, F) → H^q(U_C, F)` is bijective for torsion sheaves
of order prime to the characteristic (all `q`) and for `q ≤ 1` with ind-finite groups; so `b_ℓ ≠ 0`
iff its pullback to `U_C` is nonzero, and the geometric monodromy of a finite étale cover of `U`
is the same over `Q̄` and over `C`.

### 1.2 Torsion-freeness

Over `C` put `X = R^5_U`, `g: X → U` (smooth proper of relative dimension 5), and
`Z = Σ_i a_i h_{i*}[S]`, the codimension-3 cycle on `X` with `Z[1/2]` coefficients of T §1.3
(`h_2 = [−1]∘h_1`, `a_1 = −a_2 = 1/2`).

**Lemma 1.2 (proved).** For every odd prime `ℓ`, `H^6(X(C), Z)` has no `ℓ`-torsion, and
`H^1(U(C), 𝕄)` has no `ℓ`-torsion for every local system `𝕄` of free `Z_(ℓ)`-modules of finite rank
on which the local monodromy `γ_5` at `t = 5` acts by `−1`.

*Proof.* `U(C)` is `P^1` minus four points, homotopy equivalent to a wedge of three circles, so
`H^a(U(C), −) = 0` for `a ≥ 2` and `H^1(U(C), 𝕄) = H^1(π_1, M)` (any local system: `H^1` is group
cohomology). From `0 → 𝕄 → 𝕄 → 𝕄/ℓ → 0`, `H^1(𝕄)[ℓ]` is a quotient of `H^0(U, 𝕄/ℓ)`, which is 0
because `γ_5` acts on `M/ℓ` by `−1 ≠ 1`. Leray for `g` has two columns, so
`0 → H^1(U, R^5g_*Z) → H^6(X(C), Z) → H^0(U, R^6g_*Z)`, the last group torsion-free (a subgroup of a
free stalk). `R^b g_*Z = Λ^b(R^1g_*Z)` and `R^1g_*Z = (R^1f_*Z)^{⊕5}`, so `R^5g_*Z` is a sum of tensor
products of an odd number of copies of `R^1f_*Z` (the multidegrees `(a_1,…,a_5)` with `Σa_i = 5`,
`Λ^0`, `Λ^2` trivial); `γ_5` acts on `R^1f_*Z` by `−1` (T Lemma 3.1: type `I_0^*`), hence on
`R^5g_*Z` by `−1`. Apply the first part to `𝕄 = R^5g_*Z_(ℓ)`. ∎

### 1.3 The projector as pullbacks

On each factor `R` let `F_i = [2]_i^*` (pullback by multiplication by 2 on the `i`-th factor, a
`U`-endomorphism of `X`). On `H^0, H^1, H^2` of a fibre it acts by `1, 2, 4`; put
`p_i = −(F_i − 1)(F_i − 4)/2`, the projector onto the degree-one part of the `i`-th factor, and

    P = A ∘ p_1 ∘ ⋯ ∘ p_5,   A = (1/120) Σ_{ϖ ∈ S_5} sgn(ϖ) ϖ^*,

an endomorphism of `Rg_*Λ(3)` built from pullbacks by `U`-morphisms, for `Λ = Z[1/30]` (Betti)
and `Λ = Z/ℓ^n`, `ℓ ∤ 30` (étale). Since `1, 2, 4` are distinct and `2 − 1`, `2 − 4` are units in
`Λ`, on every stalk `H^b(X_t, Λ)` the operator `∏p_i` is the projection onto multidegree
`(1,…,1)` and `P` is the projection `e_b` of T Lemma 2.1 (a correspondence `ϖ` acts on cohomology
by `ϖ_* = (ϖ^{-1})^*`, and the signed sum is over the whole group): `0` for `b ≠ 5`, and for `b = 5`
the idempotent with image `Sym^5 H^1(3)`. Put `𝕋 = P R^5g_*Z[1/30](3)`, a direct summand, hence a
local system of free `Z[1/30]`-modules of rank 6, with `𝕋/ℓ ≅ V_ℓ` under the comparison of §1.4.

**Lemma 1.3 (proved).** Let `x ∈ H^6(X, Λ(3))` be the class of `Z` (Betti for `Λ = Z[1/30]`, étale
for `Λ = Z/ℓ^n`). Then `x ∈ F^1` (Leray filtration), and the class of T Lemma 2.1 (base-changed to
`U_C`) is `c_{ℓ} = H^1(U, e_5)(x̄)`, `x̄` the image of `x` in `F^1/F^2 ⊂ H^1(U, R^5g_*Λ(3))`.

*Proof.* Étale: the stalk of the image of `x` in `H^0(U, R^6g_*)` at a geometric point `t̄` is the
restriction of `x` to `X_t̄` (proper base change), which by the base-change property of the Gysin
classes in T Lemma 2.1 is `Σ a_i (h_{i,t̄})_*(1)`. As `[−1]^{×5}` is an automorphism acting on
`H^6(X_t̄)` by `(−1)^6 = 1`, `(h_2)_*(1) = [−1]_*(h_1)_*(1) = (h_1)_*(1)`, and `a_1 + a_2 = 0`: the
stalk is 0, so `x ∈ F^1`. (Over `C`, T Lemma 2.1's `x = Σ a_i h_{i*}(1)` is the cycle class of `Z`:
the relative traces compose with the trace of `U_C → Spec C` (SGA 4 XVIII 2.9 (Var 3)) to the
absolute ones, and `h_*(1) = cl(h_*[S])` over a field, as in T Lemma 2.1.) An endomorphism `Φ` of
`Rg_*Λ(3)` preserves the filtration and acts on `F^1/F^2 = E_∞^{1,5} ⊂ E_2^{1,5}` through
`H^1(U, H^5(Φ))`. With `Φ = Π_B`, T (2.1) gives `c = e_5(gr^1(Π_B x)) = e_5 e_5 x̄ = e_5 x̄`.
Betti: `x ∈ F^1` follows from Proposition 1.4(2) below (the image of `x` in the free group
`H^0(U, R^6g_*Z[1/30](3))` reduces to 0 modulo every `ℓ ∤ 30`). ∎

**Definition.** `η := H^1(U, P)(x̄) ∈ H^1(U(C), 𝕋)`, with `x` the Betti class of `Z`.

### 1.4 The comparison

**Proposition 1.4 (proved; imports: SGA 4 XVI 4.1, the rational compatibility of cycle classes,
resolution of singularities).** Let `ℓ ∤ 30`.
1. Under Artin's comparison isomorphisms, the Leray spectral sequences of `g` in étale
   (`Z/ℓ^n` coefficients) and Betti cohomology correspond, compatibly with `P`, with the
   truncations, and with reduction of coefficients.
2. Under `H^6(X(C), Z_ℓ(3)) ≅ H^6_et(X, Z_ℓ(3))`, the Betti class of `Z` maps to the ℓ-adic étale
   class of `Z`; reducing, `x_B mod ℓ ↦ x_et` with `Z/ℓ` coefficients.
3. Hence `η mod ℓ ↦ c_ℓ|_{U_C}` under `H^1(U(C), 𝕋/ℓ) ≅ H^1(U_C, V_ℓ)`.

*Proof.* (1) SGA 4 XVI Thm 4.1 (imported, verified): for `f` of finite type between `C`-schemes
locally of finite type and `F` abelian torsion, `ε^*R^q f_{et*}F → R^q f_{cl*}ε^*F` is bijective
when `f` is proper or `F` is constructible. Apply it to `g` (proper) and to `U → Spec C` (with the
constructible `R^bg_*Z/ℓ^n`). The comparison maps are maps of complexes, `ε^*` is exact (so commutes
with `τ_{≤b}`), and they are natural, so they commute with pullback by the `U`-morphisms defining
`P` and with `Z/ℓ^{n+1} → Z/ℓ^n`. So the spectral sequences, filtrations and `gr^1` correspond.

(2) Choose a smooth projective compactification `X ⊂ X̄` over `C` (Hironaka) and let `Z̄` be the
closure of `Z`. Colliot-Thélène–Skorobogatov (§1.1, p. 6, arXiv:1106.6312v2; imported, see §8)
state that the Betti and ℓ-adic cycle class maps of a smooth projective complex variety are
compatible with the comparison isomorphism `H^{2i}_et(X̄, Q_ℓ(i)) ≅ H^{2i}(X̄(C), Q(i)) ⊗ Q_ℓ`.
Restriction to the open `X` commutes with both cycle classes and with the comparison, so the two
classes of `Z` agree in `H^6(X, Q_ℓ(3))`. Their difference lies in the torsion of
`H^6_et(X, Z_ℓ(3)) ≅ H^6(X(C), Z) ⊗ Z_ℓ` (finite-level comparison and the limit; `X(C)` has the
homotopy type of a finite complex), which is 0 by Lemma 1.2. The étale `Z/ℓ` class is the
reduction of the ℓ-adic one by definition ([Cycle], classes with `Z_ℓ` coefficients are limits of
the finite-level ones).

(3) Combine (1), (2) and Lemma 1.3. ∎

*Robustness.* If the compatibility in (2) held only up to a unit of `Z_ℓ` (for instance a sign
convention for `Z(1) = 2πi Z`), every statement below is unchanged: only `η mod ℓ ≠ 0 ⟺ b_ℓ ≠ 0`
is used.

### 1.5 Infinite order and `b_ℓ ≠ 0` for almost all `ℓ`

**Theorem 1.5 (gate item 1; proved).** `H^1(U(C), 𝕋)` is a free `Z[1/30]`-module of finite rank,
`η` is nonzero, hence of infinite order, and there is a finite set `P_η` of primes `ℓ ∤ 30`, with
`7 ∉ P_η`, such that `b_ℓ ≠ 0` for every prime `ℓ ∤ 30`, `ℓ ∉ P_η`.

*Proof.* `π_1(U(C))` is free of rank 3, so `H^1(π_1, 𝕋)` is a quotient of `𝕋_b^3` (cocycles are
determined by the three generators), finitely generated; it is torsion-free by Lemma 1.2 (`γ_5`
acts on `𝕋` by `−1`, every odd prime), hence free (`Z[1/30]` is a PID). By Proposition 1.4(3) at
`ℓ = 7` and SGA 4 XVI 1.6, `η mod 7` corresponds to `c_{7,geom} ≠ 0` (T Theorem 3.4(1)); so
`η ≠ 0`. Write `η = m η_0` with `η_0` primitive and `m ∈ Z[1/30]` nonzero; `7 ∤ m`. Let `P_η` be the
primes dividing `m`. For `ℓ ∉ P_η`, `η ∉ ℓH^1(𝕋)`, and `H^1(𝕋)/ℓ ↪ H^1(𝕋/ℓ)` (Bockstein sequence),
so `η mod ℓ ≠ 0`, and `b_ℓ ≠ 0` by Proposition 1.4(3) and SGA 4 XVI 1.6. ∎

Not effective: `m` is not computed.

## 2. Gate 2: monodromy at `ℓ`

**Lemma 2.1 (proved).** For every prime `ℓ ≥ 5`, the geometric monodromy group of `R[ℓ]` over
`U_{Q̄}` is `SL_2(F_ℓ)`.

*Proof.* T Lemma 3.2 verbatim mod `ℓ` (the topological monodromy of T Lemma 3.1 reduces mod `ℓ`;
étale versus topological as in T §3.1 with SGA 4 XVI 1.6 for `Q̄ ⊂ C`). `g_0`, `g_∞` are nontrivial
unipotent (`[[1,1],[0,1]]`, `[[1,3],[0,1]]`, `3 ≢ 0`), `g_5 = −1`, `g_{−27}` has characteristic
polynomial `x^2 − x + 1`. Distinct fixed lines: the two root groups of order `ℓ` generate
`SL_2(F_ℓ)`. Equal fixed lines: the eigenvalue `λ` of `g_{−27}` on the common line would be `−1`,
but `(−1)^2 − (−1) + 1 = 3 ≢ 0 mod ℓ`. ∎

**Lemma 2.2 (proved).** For `ℓ ≥ 7`, `V_ℓ = Sym^5 F_ℓ^2` is an absolutely irreducible, faithful
`SL_2(F_ℓ)`-module with `V_ℓ^{SL_2} = 0` and `H^1(H, V_ℓ) = 0` for every group `H` containing a central
element acting by a scalar `≠ 1`.

*Proof.* T Lemma 3.3 verbatim: it uses `5 < ℓ` (Jordan block of size 6 ≤ ℓ; `binom(5, i) ≢ 0`).
Faithful: the kernel of `Sym^5` consists of scalars `λ` with `λ^5 = 1`, and in `SL_2` the scalars
are `±1`; `−1` acts by `−1`. ∎

**Theorem 2.3 (gate item 2; proved).** Let `ℓ ∤ 30` with `b_ℓ ≠ 0` (Theorem 1.5: every
`ℓ ∉ P_η`). The `V_ℓ`-torsor `T_ℓ → U` of `c_ℓ` has geometric affine monodromy `V_ℓ ⋊ SL_2(F_ℓ)`
(so `T_ℓ` is geometrically connected) and arithmetic affine monodromy `A_ℓ ⋊ GL_2(F_ℓ)`.

*Proof.* T Theorem 3.4 (2), (3) with Lemmas 2.1, 2.2 in place of T 3.2, 3.3 and `b_ℓ ≠ 0` in place
of T 3.4(1). ∎

## 3. Gate 3: the certificate theorem at `ℓ`

Fix a prime `ℓ ∤ 30`. Write `T^{(ℓ)}_R = Sym^5 T_ℓ(R)(−2)`, `V^{(ℓ)}_R = T^{(ℓ)}_R ⊗ Q_ℓ`,
`cl_ℓ` for the continuous ℓ-adic Abel–Jacobi class (eq:aj with `ℓ` for 7), cycle groups with
`Z_(ℓ)` coefficients.

**Definition 3.1.** An **ℓ-certificate** is a pair `(p, w̄)` satisfying def:certificate with
condition (1) read as "`p ≥ 5`, `p ∉ {7, ℓ}`, `p ≡ 2 mod 3`" and condition (4) read as
"`cl_ℓ(X̄_w̄) ≠ 0` in `H^1(F_p, T^{(ℓ)}_{R_w̄})`". (Keeping `p ≠ 7` costs one prime and keeps
def:good-residue and lem:integral-model exactly as stated in the paper.)

**Theorem 3.2 (thm:certificate at `ℓ`; proved).** thm:certificate holds for ℓ-certificates, with
`Z_(ℓ)` coefficients and `T^{(ℓ)}` in place of `T`; in particular `Π Griff^3(E'^5_k)_Q` is
infinite-dimensional for `k = Q̄, C` and every `E'` over a number field with `j(E') = j(R_t)`.

*Proof.* The proof of thm:certificate, step by step, with the replacements of table 3.6. The
cycles `X_t`, `X̄_w̄`, `β` and every geometric or 3-adic step (lem:moduli, prop:tower-at-p,
setup:global, lem:regular, lem:separation, prop:sibling-sign, def:good-residue,
lem:integral-model, app:fano) do not involve the coefficient prime; the cohomological lemmas are
re-read at `ℓ`: lem:fano-projector needs `5!` a unit in `Z_ℓ` (`ℓ > 5`); lem:transport's
isomorphism needs `ℓ ∤ 3^m`; lem:sign is a statement in `CH ⊗ Z_(ℓ)`; lem:local-h1 is a weight
argument valid for every `ℓ ≠ p`; lem:aj uses the comparison theorem with `Q_ℓ`; lem:torsion gives
`dim_{F_ℓ} K_L[ℓ] ≤ 6` (the rank of `Sym^5`); lem:integral-amplification needs the characters `±1`
distinct in `F_ℓ^×` (`ℓ` odd) and `r = 3^n > 6`; prop:specialization and lem:return need the residue
characteristic `p ≠ ℓ` and `±1/2 ∈ Z_(ℓ)`; lem:amplification and lem:base-change are
coefficient-free. ∎

**Lemma 3.2a (Frobenius criterion at `ℓ`; proved).** lem:frobenius-criterion holds over a number
field `K` for `R/K`, `𝒜 = T^{(ℓ)}/ℓ`, `b ∈ H^1(K, 𝒜)` and places `v ∤ ℓ` unramified in `K_b`. If
`b = cl_ℓ(X_w) mod ℓ` and `v` is a degree-one place with `w ≡ w̄ mod v` good, then `loc_v b ≠ 0`
implies condition (4) of Definition 3.1.

*Proof.* The paper's proof uses only `p ≠ 7` for unramifiedness of `𝒜` (Serre–Tate) and is
prime-free otherwise. By lem:return at `ℓ`, `loc_v cl_ℓ(X_w) = inf cl_ℓ(X̄_w̄)`; reducing mod `ℓ`,
`loc_v b` is the inflation of `cl_ℓ(X̄_w̄) mod ℓ`, so `loc_v b ≠ 0` forces `cl_ℓ(X̄_w̄) ≠ 0`. ∎

**Theorem 3.3 (Theorem B at `ℓ`, coset form; proved).** Let `ℓ ≥ 7` be a prime with `ℓ ≡ 3 mod 4`.
Let `K` be a number field with `[K:Q] ≤ 4`, `w ∈ K` admissible, `𝒢 ⊂ (A ⋊ GL_2(F_ℓ)) × G_r` the image
of `G_K` in `Gal(M_w/K)`, where `A = Sym^5 F_ℓ^2 ⊗ det^{−2}`, the first factor is the affine action
cut out by `R_w[ℓ]` and `b_{ℓ,w} = cl_ℓ(X_w) mod ℓ ∈ H^1(K, A_w)`, and `G_r` is the image on the
level-9 and sheet data of R §3 (a `{2,3}`-group: `|GL_2(Z/9)| = 2^4·3^5` and the sheet field is a
2-extension). Suppose the image of `G_K` on `R_w[ℓ]` contains `SL_2(F_ℓ)` and `b_{ℓ,w} ≠ 0`. Then for
every `y` in the projection `Q_r` of `𝒢` to `G_r`, the fibre `{x : (x, y) ∈ 𝒢}` contains an element of

    C_ℓ = {(v, ρ) : ρ has distinct eigenvalues α ≠ β in F_ℓ with α^{3−i}β^{i−2} = 1 for some
           0 ≤ i ≤ 5, and v ∉ (ρ − 1)A}.

*Proof.* Let `P` be the projection of `𝒢` to the affine factor, `L` its linear part,
`N = P ∩ A`.
1. `N = A`. `N` is normal in `P`, so `L`-stable, so `0` or `A` (Lemma 2.2; `L ⊇ SL_2(F_ℓ)`,
   and the twist `det^{−2}` does not affect stability). If `N = 0`, `P` is a complement to `A` in
   `A ⋊ L`, and `b_{ℓ,w}` is inflated from `H^1(L, A) = 0` (Lemma 2.2: `−1 ∈ L` acts on `A` by
   `(−1)^5 (1)^{−2} = −1`), contradicting `b_{ℓ,w} ≠ 0`. So `P = A ⋊ L`.
2. Goursat. With `P_0 = {x : (x, 1) ∈ 𝒢}` and `Q_0` likewise, `P/P_0 ≅ Q_r/Q_0 =: Q` and `𝒢` is the
   fibre product over `Q`. `Q` is a `{2,3}`-group. `A ⋊ SL_2(F_ℓ)` is generated by elements of order
   `ℓ` (the translations, and the elementary matrices, which generate `SL_2(F_ℓ)`); an element of
   order `ℓ ≥ 7` maps to 1 in a `{2,3}`-group. So `P_0 ⊇ A ⋊ SL_2(F_ℓ)`.
3. Determinants. `L ⊇ SL_2(F_ℓ)` gives `L = det^{−1}(D_K)` with `D_K = det(L) = χ_ℓ(G_K)`, of index
   `[K ∩ Q(ζ_ℓ) : Q] ∈ {1, 2, 3, 4}` in `F_ℓ^×` (6-smooth). By step 2, `P_0 = A ⋊ det^{−1}(D_0)`
   with `D_0 ⊂ D_K` and `D_K/D_0 ≅ P/P_0` a `{2,3}`-group, so `D_0` contains the prime-to-6 part of
   `D_K`, which is that of `F_ℓ^×`.
4. The fibre over `y` is a coset `x_0P_0 = A ⋊ det^{−1}(dD_0)` for some `d ∈ D_K`. It suffices to
   find `ρ ∈ GL_2(F_ℓ)` with `det ρ ∈ dD_0` and the eigenvalue condition, and then `v ∉ (ρ − 1)A`
   (possible: the eigenvalue condition says `ρ` has eigenvalue 1 on `A`, the eigenvalues of `ρ` on
   `A` being `α^{5−i}β^i(αβ)^{−2} = α^{3−i}β^{i−2}`, so `(ρ − 1)A ≠ A`).
   - If some `d' ∈ dD_0` has `d' ≠ 1`, take `ρ = diag(1, d')` (`i = 2`: `α = 1`).
   - Otherwise `dD_0 = {1}`, so `D_0 = 1` and the prime-to-6 part of `F_ℓ^×` is trivial: `ℓ − 1` is
     6-smooth. For `ℓ ≡ 3 mod 4`, `ℓ − 1 = 2m` with `m` odd; if `ℓ ≡ 2 mod 3`, `m` is prime to 6 and
     6-smooth, so `m = 1`, `ℓ = 3`, excluded. So `ℓ ≡ 1 mod 3`: take `ρ = diag(ζ, ζ^{−1})`, `ζ` a
     primitive cube root of 1 (`α^{5−2i} = 1` at `i = 1`: `ζ^3 = 1`; `ζ ≠ ζ^{−1}`). ∎

Checked: `checks.json` B enumerates step 4 for `ℓ ∈ {7, 11, 19, 23, 31, 43, 47}` (no failure) and
`ℓ = 17` (`≡ 1 mod 4`, `ℓ − 1 = 2^4`): it fails for `D_0 = 1`, `d = 1`, so the congruence is needed;
`checks.json` Q confirms the congruence statement for primes `≡ 3 mod 4` below `10^5`.

**Theorem 3.4 (Theorem A at `ℓ`; proved).** Let `ℓ ≡ 3 mod 4`, `ℓ ∤ 30`. Under hypotheses (a)–(d) of
R §3.12 on `w ∈ K`, there is a finite set `S` of places of `K` such that for every degree-one place
`v ∉ S`, `v | p`, with Frobenius `g ∈ Gal(M_w/K)`, `(p, w mod v)` is an ℓ-certificate whenever
(i) `χ_3(g) = −1`, (ii) the affine component of `g` lies in `C_ℓ`, (iii) `g` acts as a 4-cycle on the
`S_4` of R §3, and (iv) `a_p ≠ 0`.

*Proof.* R §2 and §3.12 condition by condition. (1): `p ≡ 2 mod 3` from (i), and `p ∈ {2, 7, ℓ}`
excluded by `S`. (2): unchanged (lem:spread with both markings). (3): `3 | a` and the predecessor
from (iii) with (i) (R §2, level 9, prime-free); `a ≠ 0` from (iv); the `j = 1728` clause: by (ii)
Frobenius has distinct eigenvalues `α ≠ β` in `F_ℓ` on `R_w̄[ℓ]` with `αβ ≡ p`, so
`a^2 − 4p ≡ (α − β)^2` is a nonzero square mod `ℓ`. If a curve over `F_p` with `j = 1728` had trace
`a ≠ 0`, then `p ≡ 1 mod 4` (for `p ≡ 3 mod 4` such curves have trace 0, the paper's remark after
(T)), and its Frobenius `π ∈ Z[i]` gives `a^2 − 4p = (π − π̄)^2 = −4y^2`, a non-square or zero mod `ℓ`
since `−1` is a non-square mod `ℓ ≡ 3 mod 4`. Contradiction. (4): Lemma 3.2a with (ii). (5): from
(iii), R §2 (prime-free). ∎

**Corollary 3.5 (proved).** Let `ℓ ≡ 3 mod 4`, `ℓ ≥ 7`, `ℓ ∤ 30`. Let `E/Q` be non-CM with
surjective mod-`ℓ` representation, `j = j(E) ∉ {0, 1728}`, and `w` a root of `(X+27)(X+3)^3 − jX`
satisfying (a)–(d) of R §3.12 with `b_{ℓ,w} ≠ 0`, such that the image of `G_{Q(w)}` in `G_r` contains
a 4-cycle element. Then a set of primes of positive density carries degree-one places `v` of
`Q(w)` with `(p, w mod v)` an ℓ-certificate, and `Π Griff^3(E'^5_k)_Q` is infinite-dimensional for
`k = Q̄, C` and every `E'` with `j(E') = j`.

*Proof.* `G_K` (`K = Q(w)`, `[K:Q] ≤ 4`) has image of index `≤ 4` in `GL_2(F_ℓ)`; its intersection
with `SL_2(F_ℓ)` has index `≤ 4` in `SL_2(F_ℓ)`, whose image in the simple group `PSL_2(F_ℓ)` (order
`≥ 168 > 4!`) is then everything, so the intersection is `SL_2(F_ℓ)` (an index-`≤ 2` subgroup of the
perfect `SL_2(F_ℓ)` is everything). `R_w` is a quadratic twist of `E_K` (`j ∉ {0,1728}`), and twisting
by a character does not change commutators, so the image on `R_w[ℓ]` contains
`[SL_2, SL_2] = SL_2(F_ℓ)`. Theorem 3.3 with `y` a 4-cycle element gives `(x, y) ∈ 𝒢` with
`x ∈ C_ℓ`, and `y` has `χ_3 = −1` (4-cycles are odd). Chebotarev in `M_w/K` (degree-one places have
density 1), minus the density-zero set `a_p = 0` (R §2, Serre's open image) and `S`, and
Theorem 3.4 give the certificates; Theorem 3.2 with `t = w`, `m_0 = 0`, `R_w` non-CM. ∎

### 3.6 Every 7-dependent row of T §7.4

| Row of T §7.4                                     | At `ℓ`                                                         | Where            |
|---------------------------------------------------|----------------------------------------------------------------|------------------|
| projector `Π` (`1/120`)                           | `ℓ > 5`; also realized by pullbacks (§1.3)                     | Thm 3.2, §1.3    |
| lem:torsion `dim K_L[7] ≤ 6`                      | `dim K_L[ℓ] ≤ 6`                                               | Thm 3.2          |
| lem:integral-amplification                        | `ℓ` odd                                                        | Thm 3.2          |
| lem:local-h1, lem:frobenius-criterion, lem:return | `p ≠ ℓ` (and `p ≠ 7` kept)                                     | Thm 3.2, Lem 3.2a |
| condition (T), `j = 1728` clause                  | `ℓ ≡ 3 mod 4`                                                  | Thm 3.4          |
| `C7` meets determinant classes (Theorem B)        | coset form, `ℓ ≡ 3 mod 4`, `ℓ ≥ 7`                             | Thm 3.3          |
| `V` irreducible, Sah, perfectness                 | `ℓ ≥ 7`; perfectness replaced by generation by `ℓ`-elements    | Lem 2.2, Thm 3.3 |
| lem:fano-W over `F_7`                             | not used: its `F_7` case is cited nowhere in the chain (only its `Q` case, in app:fano) | —  |
| Appendix C (certificates at 23, 47; `c ≠ 0`)      | replaced by Theorem 1.5 (`b_ℓ ≠ 0`); `c_7 ≠ 0` still enters through `η` | Thm 1.5   |
| def:certificate (4), thm:certificate              | restated and re-proved                                          | Def 3.1, Thm 3.2 |
| genus bounds of T §5, §7.1                        | not needed: gonality covers every degree `≤ 4`                  | §4               |
| T §7.4 obligation 6 (level-3 inputs, Goursat)     | level-3 inputs unchanged; Goursat rechecked with `F_ℓ^×`        | Thm 3.3, §6      |

## 4. Gate 4: gonality

**Lemma 4.1 (proved, from T Lemma 7.7(1)).** For `ℓ ∤ 30` with `b_ℓ ≠ 0` and `ℓ ≥ 19`, the smooth
completion `T̄_ℓ` has `gon_C(T̄_ℓ) ≥ 10 > 8`.

*Proof.* T Lemma 7.7(1) applies with `k = C`, `G = V_ℓ ⋊ SL_2(F_ℓ)` (Theorem 2.3), `p = ℓ`, `r = 6`, `H`
faithful and irreducible (Lemma 2.2), `k(T_ℓ)` the fixed field of a point stabilizer (a complement,
conjugate to `H`). A function of degree `d` has `d ≥ ℓ^6` or `d^2 > |V|/(84|H|) = ℓ^5/(84(ℓ^2 − 1))`.
At `ℓ = 19` the right side is `2476099/30240 > 81`, so `d ≥ 10`, and `ℓ^5/(ℓ^2 − 1)` increases with
`ℓ`. (Computed, `checks.json` G: the least `d` is 3, 4, 6, 8 at `ℓ = 7, 11, 13, 17`, and 10 at 19.) ∎

**Corollary 4.2 (proved; Faltings–Frey imported).** Under Lemma 4.1's hypotheses the set
`W_ℓ = {w ∈ Q̄ : [Q(w):Q] ≤ 4, w admissible, b_{ℓ,w} = 0}` is finite.

*Proof.* As T Corollary 7.8: `b_{ℓ,w} = 0` gives a `Q(w)`-point of the fibre of `T_ℓ` over `w`, a point
of `T̄_ℓ` of degree `≤ 4`; distinct `w` give distinct points; `gon_C > 2·4` and Ellenberg–Hall–Kowalski
Theorem 9 (Frey, Prop. 2) give finitely many such points. ∎

## 5. Gate 5: non-surjective mod-`ℓ` images

**Proposition 5.1 (imported: Serre 1972, §2.4 Prop. 15, §2.5 Prop. 16, §2.6; verified on the page
images).** Let `ℓ ≥ 5` and `G ⊂ GL_2(F_ℓ)` with `det G = F_ℓ^×` and `G ≠ GL_2(F_ℓ)`. Then `G` lies in a
Borel subgroup, in the normalizer of a split or non-split Cartan subgroup, or its image in
`PGL_2(F_ℓ)` is `A_4`, `S_4` or `A_5`.

(If `ℓ | |G|`, Prop. 15: `G ⊇ SL_2` (then `G = GL_2`, as `det` is onto) or `G` is in a Borel. If not,
§2.6 i)–iii) from Prop. 16: Cartan, normalizer of Cartan, or `A_4, S_4, A_5`.)

**Proposition 5.2 (proved; genus formulas imported from Baran, computed cross-check).** For every
prime `ℓ ≥ 37`, each of the following curves has genus `≥ 2`: `X_0(ℓ)`, `X_sp^+(ℓ)`, `X_ns^+(ℓ)`, and
`X_M` for every `M ⊂ GL_2(F_ℓ)` containing the scalars with `det M = F_ℓ^×` and projective image in
`{A_4, S_4, A_5}`.

*Proof.* Baran (arXiv:1402.3498, Prop. 13 and the two formulas after it; imported, verified):
`g(X_0(ℓ)) = (ℓ − 6 − 3ε_{−1} − 4ε_{−3})/12`, `g(X_sp^+(ℓ)) = (ℓ^2 − 8ℓ + 11 − 4ε_{−3})/24`,
`g(X_ns^+(ℓ)) = (ℓ^2 − 10ℓ + 23 + 6ε_{−1} + 4ε_{−3})/24`, `ε_a = (a/ℓ)`. So `g ≥ (ℓ − 13)/12`,
`(ℓ − 1)(ℓ − 7)/24`, `(ℓ^2 − 10ℓ + 13)/24`, each `≥ 2` for `ℓ ≥ 37`.

Exceptional `M`. `X_M` is geometrically connected (`det` onto), of degree
`d = [PSL_2(F_ℓ) : Γ']` over `X(1)` with `Γ'` the image of `M ∩ SL_2` in `PSL_2(F_ℓ)`, `|Γ'| ≤ 60`, so
`d ≥ ℓ(ℓ^2 − 1)/120`. Riemann–Hurwitz over `X(1)` (Baran §3.6, imported):
`g = 1 + d/12 − e_2/4 − e_3/3 − e_∞/2`, with `e_2`, `e_3` the fixed points on `PSL_2/Γ'` of the elliptic
elements of orders 2 and 3 and `e_∞` the number of orbits of `T = [[1,1],[0,1]]`.
- The number of cosets fixed by `x` is `|C(x)| · |x^G ∩ Γ'| / |Γ'| ≤ |C(x)|`, `C(x)` the centralizer in
  `PSL_2(F_ℓ)`. For `x` the image of a semisimple non-central `X ∈ SL_2(F_ℓ)` (orders 4 and 6 are
  prime to `ℓ`), `{g ∈ SL_2 : gXg^{−1} = ±X}` is `F_ℓ[X]^× ∩ SL_2` (order `ℓ ± 1`; the centralizer of a
  non-scalar `2×2` matrix is `F_ℓ[X]^×`, and `F_ℓ[X]` is `F_ℓ^2` or `F_{ℓ^2}`) together with at most
  one coset of it; so `|C(x)| ≤ ℓ + 1`, and `e_2, e_3 ≤ ℓ + 1`.
- `ℓ ∤ |Γ'|`, so `T` (order `ℓ`) fixes no coset and every orbit has size `ℓ`: `e_∞ = d/ℓ`.
So `g ≥ 1 + d(ℓ − 6)/(12ℓ) − 7(ℓ + 1)/12 ≥ 1 + (ℓ^2 − 1)(ℓ − 6)/1440 − 7(ℓ + 1)/12`, which is `≥ 2` at
`ℓ = 37` (value `497/60`) and increasing for `ℓ ≥ 19`. ∎

Computed: `genera.out` recomputes `g(X_0)`, `g(X_sp^+)`, `g(X_ns^+)` for every prime `5 ≤ ℓ ≤ 61`
directly from the coset actions (`d`, `e_2`, `e_3`, `e_∞` counted), in two routes (Python;
Ergodis orbit compiler), and both agree with Baran's formulas in every case; e.g. `X_ns^+(11)`
has genus 1 and `X_0(13)` genus 0, which is why small `ℓ` are excluded. `checks.json` X evaluates
the four bounds for primes up to 997: all `≥ 2` from 37 on (fails at 31 only in the crude
exceptional bound).

**Corollary 5.3 (gate item 5; proved).** For every prime `ℓ ≥ 37` the set `N_ℓ` of non-CM `j ∈ Q`
for which some (equivalently every) `E/Q` with `j(E) = j` has non-surjective mod-`ℓ`
representation is finite.

*Proof.* `det ρ_{E,ℓ}` is the cyclotomic character, onto `F_ℓ^×`. By Proposition 5.1 the image lies
in one of the listed maximal groups `M`, each containing `−1` (exceptional case: multiply by the
scalars), so `j ∈ j(X_M(Q))` (moduli interpretation, imported standard; `j ∉ {0, 1728}` for non-CM
`j`). Each `X_M` has genus `≥ 2` (Proposition 5.2), hence finitely many rational points (Faltings).
Up to conjugacy there are finitely many `M`. Surjectivity does not depend on the twist within the
`j`-class (quadratic twists over `Q` change the image by scalars `±1`, and `SL_2 ⊂ image` is
twist-invariant; with `det` onto this is surjectivity). ∎

**Remark 5.4 (secondary).** Rouse–Sutherland–Zureick-Brown (arXiv:2106.11141, §4, first
paragraph; read) state, citing Mazur 1978, Serre 1981 §8.4 and Bilu–Parent 2011 (not read), that
for `ℓ ≥ 17` a non-surjective mod-`ℓ` image of a non-CM `E/Q` either has `ℓ ∈ {17, 37}` with `j` in
their Table 1, or lies in `N_ns(ℓ)`. With Baran's `g(X_ns^+(ℓ)) ≥ 2` for `ℓ ≥ 13` this lowers the
threshold of Corollary 5.3 to `ℓ ≥ 17`, hence the theorem's to `ℓ ≥ 19` (`19 ≡ 3 mod 4`). Not used:
the elementary route suffices because `ℓ` is non-effective anyway.

## 6. Gate 6: the cofinite theorem

**Proposition 6.0 (internal: C1381 report §6, repairs §2, §3.9; C1383 T §7.1 "Closing the case";
independent of `ℓ`).** There is a finite set `Σ^{(3)} ⊂ Q` such that for every non-CM `E/Q` with
`j = j(E) ∉ Σ^{(3)}` some root `w` of `P_j(X) = (X+27)(X+3)^3 − jX` satisfies hypotheses (a)–(d) of
R §3.12, is admissible, and the image of `G_{Q(w)}` in `G_r` contains a 4-cycle element.

*Proof (assembly of internal results).* `Σ^{(3)} = Σ_1 ∪ Σ_2 ∪ Σ_3 ∪ Σ_4 ∪ Σ_5 ∪ Σ_6 ∪ Σ_7'` with
`Σ_1 = {0, 1728}`, `Σ_2 = {16384/5, −12288000}`, `Σ_3 = {1792}` (T Cor. 1.3; `J_3(−3) = 0 ∈ Σ_1`),
`Σ_4`, `Σ_5` as in R §3.1, `Σ_6` the rational branch values of the Galois closure of the level-9
sheet cover `Y → P^1_j` (over `0, 1728, ∞` and the roots of `F4`), and `Σ_7'` the `j`-images of the
rational points of the eight maximal avoider curves of T §7.1 (genera 99 to 2965; finite by
Faltings). For `j ∉ Σ^{(3)}`, the `{2,3}`-image of `G_Q` lies in `Γ`, is not in `Γ_geom`, and contains
a complex-conjugation-type involution (R Prop. 2.5); if it avoided `C` it would lie in a maximal
avoider, one of the eight (R §3.9: completeness of the `jline2.g` descent, all line-orbit
structures), and `j ∈ Σ_7'`. So it meets `C`, at an element fixing a line `L_w`; that element lies in
the image of `G_{Q(w)}` and acts on the `S_4` at `w` as a 4-cycle (R §3, `groups.py` G5). Hypotheses
(a)–(d) hold at every root for `j ∉ Σ_1 ∪ Σ_4 ∪ Σ_5` and `E` non-CM; admissibility at every root for
`j ∉ Σ_2 ∪ Σ_3 ∪ {∞, 0}` (T Cor. 1.3). ∎

**Theorem 6.1 (gate item 6; the cofinite theorem; proved, modulo §8).** Fix a prime `ℓ` with
`ℓ ≡ 3 mod 4`, `ℓ ≥ 37` and `ℓ ∉ P_η` (such `ℓ` exist). Put

    Σ_ℓ = Σ_CM ∪ Σ^{(3)} ∪ N_ℓ ∪ (J_3(W_ℓ) ∩ Q),

with `Σ_CM` the thirteen rational CM `j`-invariants, `N_ℓ` of Corollary 5.3 and `W_ℓ` of
Corollary 4.2. `Σ_ℓ` is finite and not effective. For every `j ∈ Q − Σ_ℓ` and every elliptic curve
`E'` over a number field with `j(E') = j`, `Π Griff^3(E'^5_k)_Q` is infinite-dimensional for
`k = Q̄, C`; more precisely, for any `E/Q` with `j(E) = j` there are a root `w` of `P_j` and a set of
primes of positive density with degree-one places `v | p` of `Q(w)` such that `(p, w mod v)` is an
ℓ-certificate.

*Proof.* Finite: Proposition 6.0, Corollaries 4.2, 5.3 (with Theorem 1.5 for `b_ℓ ≠ 0` and Theorem 2.3
for the monodromy that Lemma 4.1 needs). Let `j ∉ Σ_ℓ`, `E/Q` with `j(E) = j`. `E` is non-CM; its
mod-`ℓ` representation is surjective (`j ∉ N_ℓ`); Proposition 6.0 gives `w`, of degree `≤ 4`,
admissible, with (a)–(d) and a 4-cycle element; `b_{ℓ,w} ≠ 0` because `j ∉ J_3(W_ℓ)`. Corollary 3.5. ∎

**Residual hypotheses.** None beyond the imports of §8 and the internal C1381/C1383 results named
in Proposition 6.0 and T (the torsor at 7 with `c_7 ≠ 0`, which rests on the self-import cor:loc23).

**Remark 6.2 (proved; the exceptional set does not depend on one `ℓ`).** For each `j ∉ Σ_CM ∪ Σ^{(3)}`
the conclusion holds as soon as one admissible `ℓ` has `j ∉ N_ℓ ∪ J_3(W_ℓ)`. By Serre's open image
theorem (imported, as in R §3.2) a non-CM `j` lies in `N_ℓ` for only finitely many `ℓ`. So the true
exceptional set is contained in `Σ_CM ∪ Σ^{(3)}` together with those `j` having a root `w` from
Proposition 6.0 with `b_{ℓ,w} = 0` for all but finitely many admissible `ℓ`.

## 7. What changed against C1383

- Gaps 2 and 3 of T §7.2–7.3 and Consequence (a′)'s three level-7 families: superseded, not closed
  at 7; at `ℓ` the analogous obstructions are curves of genus `≥ 2` (§5).
- T §7.4 Step 1 used a Betti class `η` without construction or comparison; §1 supplies both, with
  the pullback form of the projector so that only cycle classes (not correspondence actions) need
  comparing, and with an integral upgrade from the rational compatibility (Lemma 1.2).
- The congruence: `ℓ ≡ 3 mod 4`, `ℓ ≥ 7` suffices (T errata and N4), now with a written proof
  (Theorem 3.3) and the `ℓ = 17` example showing what fails without it.

## 8. Imports and sources

Literature-audit boundary: no deliverable here depends on the absence of prior work, so this
records sources only. Five external sources were consulted for this card, all partially (none at
full text): SGA 4 XVI, Colliot-Thélène–Skorobogatov, Serre 1972, Baran, Rouse–Sutherland–Zureick-Brown
(the last only for Remark 5.4, which is not used).

| Input                                                                  | Status    | Source, place, read depth |
|------------------------------------------------------------------------|-----------|---------------------------|
| Artin comparison `ε^*R^qf_*F ≅ R^qf_{cl*}ε^*F` (proper or constructible) | imported  | SGA 4 Exp. XVI Thm 4.1 (Artin); partial (§4), cache key `url:www.normalesup.org/~forgogozo/SGA4/16/16.pdf` (re-edition); verified |
| invariance under extension of separably closed fields                  | imported  | SGA 4 Exp. XVI Cor. 1.6; partial; same file; verified |
| rational compatibility of Betti and ℓ-adic cycle classes (smooth projective over `C`) | imported | Colliot-Thélène–Skorobogatov, *Sur le groupe de Brauer transcendant*, arXiv:1106.6312v2, §1.1, p. 6; partial (§1.1); cache key `arXiv:1106.6312`, sha256 `54839133…a49af3`. They give a sketch reference to Deligne, *Hodge cycles on abelian varieties* (LNM 900), p. 21, and Riou's uniqueness statement: both **not read** (secondary for the proof) |
| resolution of singularities (compactification)                         | imported  | Hironaka; standard; not read |
| Dickson-type classification of subgroups of `GL_2(F_ℓ)`                | imported  | Serre, *Propriétés galoisiennes…*, Invent. Math. 15 (1972), §2.4 Prop. 15, §2.5 Prop. 16, §2.6; partial (pp. 280–282 OCR'd from the cached scan, cache key `10.1007/BF01405076`, sha256 `93970ed9…01d5`, OCR checked against the page images) |
| genus formulas of `X_0(ℓ)`, `X_sp^+(ℓ)`, `X_ns^+(ℓ)`; Riemann–Hurwitz over `X(1)` | imported | Baran, *A moduli interpretation for the non-split Cartan modular curve*, arXiv:1402.3498, §3.6 (Prop. 13 and the following formulas, p. 10); partial; cache key `arXiv:1402.3498`, sha256 `10cee947…eaed`; cross-checked by `genera.out` for `ℓ ≤ 61` |
| moduli interpretation `ρ(G_Q) ⊂ M ⇒ j ∈ j(X_M(Q))` (`−1 ∈ M`)           | imported  | standard; as imported in R §3.2; not re-verified |
| `PSL_2(F_ℓ)` simple, `SL_2(F_ℓ)` perfect and generated by elementary matrices (`ℓ ≥ 5`) | imported | standard; not verified against a source |
| Faltings; Frey via Ellenberg–Hall–Kowalski Thm 9; Castelnuovo–Severi; Hurwitz | imported | as in T §6 (EHK Theorem 9 verified there and in the C1383 repair check) |
| Serre's open image; Chebotarev; Goursat; Sah                           | imported  | standard; as in R §3.2 |
| low-`ℓ` comparison of thresholds (Remark 5.4 only)                     | secondary | Rouse–Sutherland–Zureick-Brown, arXiv:2106.11141, §4 first paragraph and Def. 3.1.1; partial; cache key `arXiv:2106.11141`, sha256 `7b1ada85…927a`; the cited Mazur, Serre 1981, Bilu–Parent not read |
| paper lemmas re-read at `ℓ` (table 3.6)                                 | self-import | sym5-griffiths-density, labels as cited |
| torsor at 7, `c_7 ≠ 0`, Lemma 7.7, Cor. 1.3, Lemmas 2.1, 3.2–3.3        | internal  | C1383 `torsor.md` (red-teamed, repair-checked) |
| Theorem A, avoider classification, `Σ_1…Σ_6`, groups.py G5             | internal  | C1381 report and repairs (red-teamed, repair-checked) |

Trust note on the one new external import. The comparison of cycle classes is used only
rationally; the integral statement is proved here from torsion-freeness (Lemma 1.2). The cited
statement is for smooth projective varieties and is applied to a compactification; the reference
gives only a sketch pointer, so a referee may ask for a primary source (Mystery ledger, item 4).

## 9. Bundle

Directory `notes/C1386/bundle/`. Replay from the repository root:
`nix shell nixpkgs#python3 -c bash notes/C1386/bundle/replay.sh` (under one second). Optional Ergodis
route: inside `nix develop ~/src/ergodis/nix`, with Ergodis built by
`cargo build --release --lib -p ergodis` (Ergodis `471fbc20`, rustc 1.95.0), set
`ERGODIS_RLIB=~/.cache/ergodis/target/ergodis/release/libergodis.rlib`; `genera.rs` is linked with
`-C lto=thin` (the library is built with thin LTO). Both routes passed on 2026-12-06. `SHA256SUMS`
lists every bundle file; all are git-tracked, none is ignored.

| File          | Role                                                                                               |
|---------------|----------------------------------------------------------------------------------------------------|
| `genera.py`   | genera of `X_0`, `X_sp^+`, `X_ns^+` for primes `5..61` from the coset actions; comparison with Baran |
| `genera.rs`   | Ergodis route to the same output (orbits and fixed points by `compile_permutation_orbits`)         |
| `genera.out`  | common output of both routes (`all_agree: true`)                                                   |
| `checks.py`   | G gonality threshold; X genus bounds to 997; Q congruence to `10^5`; B Theorem 3.3 step 4 enumerated |
| `checks.json` | its output                                                                                         |
| `replay.sh`   | replay script                                                                                      |

Tool choice. Ergodis first: the coset-action fixed points and orbit counts are permutation-orbit
computations, which native Ergodis expresses (`group_action`); the Python route is the independent
replay. `checks.py` is exact rational arithmetic and small enumerations in `F_ℓ^×`, which Ergodis
does not express as such; Ergodis-Evolve was not tried (no search is involved). No GAP, PARI or Sage
was needed.

Trust boundary. Computed: the genera for `ℓ ≤ 61` (two routes), the thresholds and enumerations of
`checks.json`. Checked only: the congruence to `10^5`, the step-4 enumeration and the bounds to 997
(each proved by hand for all `ℓ`). Proved: everything labelled proved. Not computed: `P_η`, the sets
`N_ℓ`, `W_ℓ`, `Σ_7'`.

## 10. ej + tt closeout and mystery ledger

ej (taken):
- Remark 6.2: the exceptional set is essentially `ℓ`-independent; Serre's open image removes `N_ℓ`
  for each fixed `j` once `ℓ` varies, so only the level-3 set and points where the torsor class
  vanishes for almost all `ℓ` can remain.
- The linear monodromy is `SL_2(F_ℓ)` for every `ℓ ≥ 5` (Lemma 2.1), with no "`ℓ ≫ 0`".
- `H^1(U(C), 𝕋)` is free, so `P_η` is exactly the set of primes dividing the content of `η`; any
  single integral invariant of `η` that is a unit away from 30 (e.g. a primitive local residue)
  would make `P_η = ∅` and the theorem hold at every admissible `ℓ`, starting at 43 (or 19 with
  Remark 5.4).
- The pullback form of the projector (§1.3) removes the need to compare correspondence actions
  between étale and Betti cohomology; it also gives a projector-free description of the class
  (`e_5` of the Leray image of `cl(Z)`), which a paper card can use.

tt (what Terence Tao would ask):
- Effectivity: two independent sources of ineffectivity, Faltings and `P_η`. The second is cheap
  to attack: an ℓ-certificate at one explicit `ℓ` (a Frobenius computation as at 23 for 7) proves
  `b_ℓ ≠ 0` there and pins the prime.
- Uniformity in `ℓ`: Remark 6.2 asks whether `b_{ℓ,w} ≠ 0` for all large `ℓ` at a fixed `w`; this is
  an ℓ-independence question for the rational Abel–Jacobi class of a single cycle.
- Number fields: over fields without a real place the ninth (genus-0) avoider of R §6 returns; the
  regulator prime does not touch level 3.

Mystery ledger:
1. **Settled:** why the level-7 families were an artefact: at 7 the maximal non-surjective curves
   have genus 0, at `ℓ ≥ 37` genus `≥ 2` (§5); the coefficient prime never mattered to the cycles.
2. **Settled:** whether `ℓ ≡ 3 mod 4` is needed for Theorem B: for `ℓ ≡ 1 mod 4` with `ℓ − 1` a power
   of 2 (`ℓ = 17`) the coset form fails (`checks.json` B); the `j = 1728` clause needs it too.
3. **Open:** `P_η` (the primes dividing `η`). Gate: an explicit nonzero integral invariant of `η`
   (a local residue at a cusp, linked to the open residues `k` of T §10) or a certificate at one
   explicit `ℓ`. Owner: a follow-on card; not needed for the theorem.
4. **Open (trust):** the comparison of Betti and ℓ-adic cycle classes is imported from a statement
   with a sketch reference (CT–S §1.1); a primary source (Deligne LNM 900 p. 21, or Riou) was not
   read. Gate: read one primary source, or prove the compatibility for this `Z` directly (it is a
   pushforward of fundamental classes of a smooth family, so trace compatibility would do).
5. **Open (inherited):** the residues `k` of `c_7` at the cusps (T §10); unchanged.
6. **Not a mystery:** the thresholds 19 (gonality) and 37 (exceptional genus) are artefacts of crude
   constants (84, `|C(x)| ≤ ℓ + 1`); nothing depends on them beyond the existence of `ℓ`.
