# C1383: the mod-7 Abel–Jacobi torsor of the Fano family, with proofs

Worker claude-c1383, 2026-12-06. Card C1383 (lane cubic-threefolds). Inputs (read only):
`notes/C1377/` (redteam.md, astra-claims.md, compute/), `notes/C1381/` (report.md, repairs.md,
redteam-fable.md, repaircheck-fable.md, placement-fable.md, bundle/), `notes/C1383/astra-routes.md`,
and papers/sym5-griffiths-density (cited by label; it is being revised concurrently).
Bundle: `notes/C1383/bundle/` (section 9).

## 0. Summary

Status labels used for every statement:
- **proved**: the argument is written here;
- **imported**: non-author literature, with the exact place, verified against the source text
  unless marked otherwise;
- **self-import**: a labelled result of sym5-griffiths-density (the one author source allowed;
  the Fano-cycle construction is cited only to its Appendix B, `app:fano`);
- **computed**: exact computation in the bundle, replayed byte for byte by `replay.sh`;
- **checked**: a consistency check only, never evidence for an exact statement.

| Item                                                   | Status                                                                     | Where |
|--------------------------------------------------------|----------------------------------------------------------------------------|-------|
| 1. family class `c ∈ H^1(U, V)`                        | proved (generic edge maps proved here; relative cycle-class lemma)         | §1–2  |
| 2. specialization `t^*c = cl(X_t) mod 7`               | proved, at every admissible point of every field of characteristic 0      | §2    |
| 3. geometric monodromy `V ⋊ SL_2(F_7)`                 | proved (linear part by hand; tuple enumeration computed in two routes)     | §3    |
| 3'. arithmetic monodromy `A ⋊ GL_2(F_7)` over `Q`      | proved                                                                     | §3    |
| 4. local classes at `t = 0, ∞, 5, −27`, orbit data     | proved (Kodaira types computed; monodromy classes imported, Herfurtner)    | §4    |
| 5. genus of the torsor `T` and of the curve of sections | proved: `g(T) = 61612 + 3k`, `k ∈ {0,1,2}`; each component of `Sec` has `g ≥ 11182` | §5 |
| Gap 1: quadratic orbits over `X_s^+(3)`                | **closed** (proved; computed RH sum; avoider genera from C1381 `jline2.out`) | §7.1  |
| affine monodromy gonality bound: `gon(T) ≥ 6`          | proved (second route to gap 1; `b_w ≠ 0` for all but finitely many quadratic `w`) | §7.1 |
| Gap 2: Borel case at 7                                 | remaining, reduced to an explicit character condition (§7.2)               | §7.2  |
| Gap 3: Cartan couplings at 7                           | remaining; Prop. 7.6 proved only when `H ∩ C` separates the six weights    | §7.3  |

Consequence for Theorem C (§8): the hypothesis on the mod-3 image is dropped. Consequence (a) becomes:
the non-CM rational `j` not reached by the own-parameter, depth-0 route lie in a finite set together
with the `j`-images of `X_0(7)(Q)`, `X_s^+(7)(Q)` and `X_ns^+(7)(Q)`.

Revised after the Fable red team (`redteam-fable.md`); §11 lists each item and where it is fixed.

Two simplifications found on the way (proved, §1.2): in characteristic 0, a parameter `t` is
admissible exactly when `t ∉ {0, ∞, 5, −27, 1, −3}` (given the pencil computation of C1377); the
separability of `Φ_s` and the nonemptiness of the incidence open are automatic.

Literature read for this card (Herfurtner, SGA 4 XVIII, Bosch–Lütkebohmert–Raynaud §§1.2, 1.4,
Ellenberg–Hall–Kowalski for the Faltings–Frey theorem, astra-routes as an input): the list with read
depths is in §6.

Named-expert routing: no entry of `notes/2026-07-07-named-expert-personas-context.md` applies to
sym5-griffiths-density or to this torsor; no dossier was loaded.

## 1. Setting and the generic edge maps

### 1.1 Notation

- `U = P^1_Q − {0, ∞, 5, −27}` with coordinate `t`; `U = Spec Q[t, 1/(t(t−5)(t+27))]`.
- `W = Spec Q[s, 1/(s(s^2−5)(s^2+27))]`, and `q: W → U`, `s ↦ s^2`. Since `t` is a unit on `U`
  and 2 is invertible, `q` is finite étale of degree 2.
- `R → U` the elliptic curve `y^2 = x^3 + A(t)x + B(t)` of eq:root-model,
  `A = −27d^2(t+3)(t+27)`, `B = 54d^3(t+27)(t^2+18t−27)`, `d = t−5`. Its discriminant
  `4A^3 + 27B^2 = −2^8 3^12 (t−5)^6 t (t+27)^2` (computed, `model.json` K1) is a unit on `U`, so `R`
  is an abelian scheme over `U`.
- `Λ = Z/7`; `V = Sym^5 R[7] ⊗ μ_7^{⊗−2}`, a lisse `Λ`-sheaf of rank 6 on `U`. Over `Q̄` the twist
  is invisible and `V` is `Sym^5` of the standard representation of `SL_2(F_7)`. Over `Q`,
  `V ≅ A = Sym^5 F_7^2 ⊗ det^{−2}` as in C1381.
- The pencil: `𝒱 ⊂ P(H) × W` cut out by `(s−1) p_3 + 6 g_3 = 0` (app:fano, `p_3`, `g_3`, `P(H)`
  as there). For `s ≠ 1` this is `𝒱_s = {p_3 + θ g_3 = 0}`, `θ = 6/(s−1)`.
- `μ = θ^2 + 3θ + 9 = 9(s^2+3)/(s−1)^2` and
  `θ^3 + 3θ^2 − 27θ − 54 = 54 s (5 − t)/(s−1)^3` (computed, K5).

### 1.2 Admissibility in characteristic 0

**Lemma 1.1 (proved).** Let `k` be a field of characteristic 0, `s ∈ k`, `t = s^2`, with
`t(t−5)(t+27)(t+3) ≠ 0`, `s ≠ 1`. Then `θμ ≠ 0`, the leading coefficient `α` of `Φ_s` is nonzero,
and `Φ_s` is separable.

*Proof.* `θ = 6/(s−1) ≠ 0`; `μ = 9(t+3)/(s−1)^2 ≠ 0`. By app:fano,
`α = θ(θ^3+3θ^2−27θ−54)/μ^3 = 54θ s(5−t)/(μ^3(s−1)^3) ≠ 0`. Put `k_s = 18(t+3)/(s−1) ≠ 0` and let
`β` be the `v^2`-coefficient of `Φ_s`. The statement of app:fano that `ρ_s` maps `D_s` to `R_t`
(eq:fano-rho; the paper checks it as a polynomial identity) says that
`(k_s^3 α r)^2 = F_t(k_s^2(αv + β/3))` on `r^2 = Φ_s(v)`, with `F_t(x) = x^3 + A x + B`. Since `v` is
transcendental over `k` in the function field of that curve, this is the polynomial identity
`k_s^6 α^2 Φ_s(v) = F_t(k_s^2(αv + β/3))` (computed as an identity in `Q(s)[v]`, `identities.out`
I4; it specializes to every `s` at which the denominators `s − 1`, `μ` are units). The
substitution `v ↦ k_s^2(αv + β/3)` is affine and invertible, so `Φ_s` is separable iff `F_t` is,
iff `4A^3 + 27B^2 ≠ 0`, iff `t(t−5)(t+27) ≠ 0` (K1). ∎

**Lemma 1.2 (proved; the transversal argument of the proof of lem:cert-degree).** Let `k` be
algebraically closed of characteristic 0 and `s` as in Lemma 1.1 with `𝒱_s` smooth. Then the
incidence open of the Fano surface `S_s` is nonempty.

*Proof.* `D_s: r^2 = Φ_s(u^2)` is a smooth curve (Lemma 1.1; the constant term of `Φ_s` is `−α ≠ 0`,
computed as an identity in `Q(s)`, `identities.out` I3). Choose two
points `(u_1, r_1)`, `(u_2, r_2)` of `D_s` with `u_i ≠ ∞`, `r_i ≠ 0`, lying over distinct points
`q_1 ≠ q_2` of `Q_0` at which `L_w ≠ 0`, general in the sense below; let `M_1, M_2` be the
corresponding residual lines. They meet `ℓ_0` at the distinct points `[y:w] = [1:−u_i]`, so they are
skew, and span a hyperplane `H' ⊃ ℓ_0`; hyperplanes through `ℓ_0` correspond to lines of the plane
`P^2_{[a:b:x]}`, and `H'` corresponds to the line `q_1q_2`. As `(q_1, q_2)` vary, these lines fill an
open subset of the dual plane, so `H'` is a general hyperplane through `ℓ_0`. By Bertini, `H' ∩ 𝒱_s`
is smooth off the base locus `ℓ_0`; at `P ∈ ℓ_0` it is singular only if `H'` is the tangent
hyperplane `T_P 𝒱_s`, a one-parameter family, so for general `H'` the surface `H' ∩ 𝒱_s` is a smooth
cubic surface. On it the skew lines `M_1, M_2` have five common transversals, one of which is `ℓ_0`.
Let `L` be another. If `L` met `ℓ_0`, the three lines `ℓ_0, M_i, L` would be pairwise meeting, hence
coplanar, so `L = M_i'` (the other residual line over `q_i`) for `i = 1, 2`; but `M_1' ≠ M_2'`. So `L`
misses `ℓ_0`, projects isomorphically onto the line `q_1 q_2`, which meets `Q_0` in the two distinct
points `q_1, q_2` with `L_w ≠ 0`: `L` is in the domain of the recipe. The plane over `q_i` meets `L` in
one point, and `L ∩ M_i` lies in that plane, so `D_i(L) = (u_i, r_i)` with `r_i ≠ 0`. Hence `L` is in
the incidence open. ∎

**Corollary 1.3 (proved, given the computed pencil data).** In characteristic 0, `t` is admissible
iff `t ∉ {0, 5, −27, −3, 1}` (and `t ≠ ∞`).

*Proof.* Admissibility asks, for both square roots `±s`: `s ≠ 1` (for both: `t ≠ 1`), `μ ≠ 0`
(`t ≠ −3`), `t(t+27)(t−5) ≠ 0`, `𝒱_{±s}` smooth, `Φ_{±s}` separable, incidence open nonempty. The
cubic `𝒱_s` is smooth for every `s` with `s^2 ∉ {0, ∞, 5, −27}` (computed: C1377
`compute/pencil.out`, Singular elimination; the singular members of the pencil are exactly
`θ = 0, −6, θ^2−3θ−9 = 0, 7θ^2+3θ+9 = 0`, i.e. `t = ∞, 0, 5, −27`; replayed by this card's
`replay.sh` with `SINGULAR` set). Separability is Lemma 1.1; the incidence open is nonempty after
extension to `k̄` by Lemma 1.2, hence over `k`, since an open subscheme is empty iff its base change
is. ∎

This replaces `Σ_3` of C1381 repairs §3.1 by the explicit set `J_3({1, −3}) = {1792, 0}`; `0` is
already in `Σ_1`, so `Σ_3 = {1792}`.

### 1.3 The edge maps over `W`

Let `η = Spec Q(s)` be the generic point of `W`.

**Proposition 1.4 (proved).**
1. The indeterminate `s` is admissible in `Q(s)`. Hence (app:fano) the edge maps
   `f_ij: S_η → R_η` (`i ≠ j` labels), the cycle `Z_s` and `f^♭_s` are defined over `Q(s)`, with the
   properties of lem:fano-signs and prop:fano-edge.
2. `𝒱 → W` is smooth, and its relative Fano scheme `σ: S → W` is smooth and projective of relative
   dimension 2 with geometrically connected fibres; `ℓ_0` is a section.
3. Each `f_ij` extends uniquely to a `W`-morphism `f_ij: S → R_W`, and `f_{ij} = f_{45} ∘ g^{−1}`
   for `g ∈ A_5` with `g(4) = i`, `g(5) = j`.
4. Let `W'' = W − {s = ±1, s^2 = −3}`. For every point `x: Spec k → W''` (`k` a field), `s(x)` is
   admissible in `k`, and the restriction of `f_45` to `S_x` is the edge map `f_45` of app:fano at the
   marking `s(x)`.

*Proof.* (2) `𝒱` is smooth over `W` by the pencil computation (Corollary 1.3's input: no member
with `s^2 ∉ {0, ∞, 5, −27}` is singular; the member `s = 1` is `{g_3 = 0}`, smooth). The relative
Fano scheme of a smooth cubic threefold family is smooth projective of relative dimension 2 with
geometrically connected fibres (Altman–Kleiman, as cited in app:fano and lem:integral-model;
self-import of the citation, not re-verified here). `ℓ_0 ⊂ 𝒱_s` for every `s` (app:fano), so `ℓ_0`
is a section.

(1) In `Q(s)`, `t(t−5)(t+27)(t+3)(t−1) ≠ 0` and `𝒱_{±s}` is smooth by (2); apply Corollary 1.3.

(3) `W` is a connected Dedekind scheme with function field `Q(s)`, and `R_W` is an abelian scheme
over `W` (an elliptic curve whose discriminant is a unit, §1.1). By Bosch–Lütkebohmert–Raynaud,
*Néron Models*, §1.2, Proposition 8 (p. 15; imported; read on the page image), an abelian scheme
over a Dedekind scheme is a Néron model of its generic fibre; this is the citation the paper uses
for the same step. (§1.4, Proposition 2 there, cited in the first version, also gives it: a smooth
proper model of an abelian variety is an abelian scheme and a Néron model.) `S` is smooth over `W`,
so by the Néron mapping property each
`f_ij: S_η → R_η` extends uniquely to `S → R_W`. `A_5` acts on `S` over `W`, so the extension of
`f_45 ∘ g^{−1}` is `f_45 ∘ g^{−1}`.

(4) Over `W''` the scalars `2, 3, s−1, θ, μ, t, t+27, t−5, t+3, s, k_s, α` are units. The paragraph
"The incidence open over `O`" of the proof of lem:integral-model (self-import) uses only that these
are units in the base ring and that `Q_0` is smooth; it applies verbatim with `O` replaced by the
coordinate ring of `W''`. It gives an open `𝒰 ⊂ S_{W''}` (the relative domain of the recipe) and a
morphism `Tr φ: 𝒰 → R_{W''}` whose base change to any point `x` is the recipe of `S_x`. `Tr φ` and
`f_45` agree on the generic fibre of `𝒰`, which is schematically dense since `𝒰` is flat over `W''`
and reduced; as `R` is separated they agree on `𝒰`. For `x` as in (4), `s(x)` is admissible
(Corollary 1.3), `S_x` is integral, and `f_45|_{S_x}` is a morphism to `R_x` that agrees with the
recipe on the nonempty incidence open; by uniqueness of the extension of a rational map to an
abelian variety (the argument cited in app:fano) it is the edge map of app:fano. ∎

Put `f^♭ = (f_05, …, f_45) − (f_05, …, f_45)∘ℓ_0: S → R^5_W` (subtraction in the abelian scheme)
and `h_1 = (R^5_W → R^5_U) ∘ f^♭`, `h_2 = [−1] ∘ h_1`. Since `q` is finite étale, `S → W → U` is
smooth and projective of relative dimension 2, and `h_1, h_2: S → X := R^5_U` are `U`-morphisms.

## 2. Items 1 and 2: the family class and its specialization

### 2.1 The relative cycle-class lemma

**Lemma 2.1 (proved, given the imported formalism).** Let `B` be a noetherian `Z[1/7]`-scheme,
`R → B` an elliptic curve, `g: X = R^5 → B`, `σ: S → B` smooth projective of relative dimension 2,
`h_1, …, h_r: S → X` `B`-morphisms, `a_i ∈ Λ`. Put `V_B = Sym^5 R[7] ⊗ μ_7^{⊗−2}`. There is a class
`c_B ∈ H^1(B, V_B)` such that for every field `k` and point `x: Spec k → B`,

    x^* c_B = cl(Π Σ_i a_i (h_{i,x})_*[S_x]) mod 7   in H^1(k, V_x),

where the right side is the mod-7 class of eq:aj (the image of the 7-adic class in
`H^1(k, T/7T) = H^1(k, V_x)`, for any lift of the `a_i` to `Z_(7)`). The construction (2.1 below)
commutes with base change: for `φ: B' → B`, `c_{B'} = φ^* c_B`.

Fact (C), composition of correspondences (self-import of the citation; standard). For smooth
projective varieties `X, Y, Z` over a field `k` and correspondences `α` on `X × Y`, `β` on `Y × Z` with
`Z_(7)` coefficients, `β ∘ α = p_{13*}(p_{12}^*α · p_{23}^*β)` acts on `H^*(X, Λ(∗))`, on
`H^*(X_k̄, Λ(∗))` and on continuous cohomology `H^*_cont(X, Z_7(∗))` as `cl(β)_* ∘ cl(α)_*`. This
follows from the compatibility of the cycle class with pullback, proper pushforward and intersection
product; it is the sentence "Hence the cycle class commutes with correspondences" of the paper's proof
of lem:transport, with the citations made there. It is used only over fields.

*Proof.* This is the argument of the proof of prop:specialization (self-import; written there over a
henselian DVR), carried out over an arbitrary base and only with `Λ` coefficients.

*Gysin classes.* `σ` and `g` are smooth of relative dimensions 2 and 5, so `σ^! Λ = Λ(2)[4]` and
`g^! Λ = Λ(5)[10]` with the trace maps as counits (SGA 4, Exp. XVIII, Théorème 3.2.5, imported;
verified). As `σ = g ∘ h_i`, `h_i^! Λ_X(5)[10] = Λ_S(2)[4]`, and adjunction for the proper `h_i`
gives `h_{i*}: H^0(S, Λ) → H^6(X, Λ(3))`. These identifications are built from the trace morphisms,
which commute with base change (SGA 4, Exp. XVIII, Théorème 2.9, (Var 2), imported; verified) and
with composition ((Var 3)), so `h_{i*}` commutes with base change. Over a field, `h_*(1)` is the cycle
class of `h_*[S]`, multiplicity included (compatibility of the cycle class with proper pushforward,
as in the proof of lem:transport; self-import of the citation).

*The operator `Π_B`.* Write `K = Rg_*Λ(3)` and `Π = A ∘ π_1^{⊗5}` (eq:projector), with
`A = (1/120) Σ_ϖ sgn(ϖ) ϖ` and `π_1^{⊗5} = π_1^{(1)} ∘ ⋯ ∘ π_1^{(5)}`, where `π_1^{(i)} = Δ − e_0^{(i)} −
e_2^{(i)}` is `π_1` on the `i`-th factor and the diagonal on the others. Each of `Δ_X`, `e_0^{(i)}`,
`e_2^{(i)}` and the graphs of the permutations is a closed `B`-subscheme `Γ ⊂ X ×_B X`, smooth over
`B` of relative dimension 5, and acts on `K` by `pr_{2*}(pr_1^*(−) ∪ γ_*(1))`, `γ: Γ → X ×_B X` the
inclusion, a morphism of `D(B, Λ)` compatible with base change by the same two citations. Define
`Π_B ∈ End_{D(B)}(K)` as the corresponding `Λ`-linear combination of composites of these operators
(composites of operators, not operators of composite cycles). No idempotency of `Π_B` is claimed or
used: relatively, `π_1 ∘ π_1 = π_1 − p^*c_1(ω)·[R ×_B R]`, so `Π_B` need not be idempotent when
`c_1(ω) ≠ 0` in `H^2(B, μ_7)`.

*Stalks.* At a geometric point `x̄`, the stalk of `e_b := H^b(Π_B)` on `R^b g_*Λ(3)_x̄ = H^b(X_x̄, Λ(3))`
(smooth and proper base change, SGA 4 Exp. XVI and XII; imported, numbering not verified, source not
cached) is the composite of the fibre operators, which by Fact (C) is the action of the correspondence
`Π` over `k(x̄)`. By lem:fano-projector (1) (its proof uses only that `5!` is a unit, so it holds with
`Λ` coefficients) this is 0 for `b ≠ 5` and, for `b = 5`, an idempotent with image
`Sym^5 H^1(R_x̄, Λ)(3)`. A morphism of sheaves that vanishes on every geometric stalk is zero, so
`e_b = 0` for `b ≠ 5` and `e_5^2 = e_5`; hence `R^5 g_*Λ(3) = e_5 R^5 ⊕ (1 − e_5)R^5`. The cup-product map
`(R^1 f_*Λ)^{⊗5}(3) → R^5 g_*Λ(3)`, `x_1 ⊗ ⋯ ⊗ x_5 ↦ pr_1^*x_1 ∪ ⋯ ∪ pr_5^*x_5` (`f: R → B`), followed by
`e_5`, induces on stalks the identification of lem:fano-projector (1), so it induces an isomorphism
of lisse sheaves `Sym^5 R^1f_*Λ(3) ≅ e_5 R^5 g_*Λ(3)`. With `R^1 f_*Λ ≅ R[7](−1)` (Weil pairing) this is
`e_5 R^5 g_*Λ(3) ≅ V_B`.

*Leray, and the definition of `c_B`.* The Leray spectral sequence `E_2^{a,b} = H^a(B, R^b g_*Λ(3)) ⇒
H^{a+b}(X, Λ(3))` is the hypercohomology spectral sequence of the canonical filtration `τ_{≤b}K`; its
filtration is `F^a H^n = im(H^n(B, τ_{≤n−a}K) → H^n(B, K))` with `F^a/F^{a+1} = E_∞^{a,n−a}`. An
endomorphism of `K` acts on each `τ_{≤b}K` (functoriality of truncation), hence on the spectral
sequence, preserving `F`, and on `E_2^{a,b}` by `H^a(B, e_b)`. Put `x = Σ a_i h_{i*}(1)` and
`y = Π_B x` in `H^6(X, Λ(3))`. The image of `y` in `F^0/F^1 = E_∞^{0,6}` is `Π_B` applied to the image of
`x`, and `Π_B` acts on this subquotient of `E_2^{0,6} = H^0(B, R^6)` through `e_6 = 0`; so `y ∈ F^1H^6`.
No differential enters `E_r^{1,5}` (the source would have `a < 0`), so
`F^1/F^2 = E_∞^{1,5} ⊂ E_2^{1,5} = H^1(B, R^5 g_*Λ(3))`. Let `ȳ` be the image of `y` there and define

    c_B = e_5(ȳ) ∈ H^1(B, e_5 R^5 g_*Λ(3)) = H^1(B, V_B).                    (2.1)

This uses only `e_6 = 0` and the idempotency of `e_5` on the sheaf `R^5`, both checked on stalks; no
hypothesis on `B` beyond the lemma's and no exactness of a `Π`-part is needed.

*Base change.* For `φ: B' → B` and `X' = X ×_B B'`, the base-change morphism `φ^*K → K'` commutes with
the operators of the correspondences and with the Gysin maps ((Var 2)), and `φ^*` is exact on
sheaves, so `φ^*τ_{≤b} = τ_{≤b}φ^*`. Hence pullback `H^6(X) → H^6(X')` maps `F^a` into `F'^a`, sends
`x` to `x' = Σ a_i h'_{i*}(1)` and `y` to `y'`, and on `F^1/F^2` it is the composite
`H^1(B, R^5) → H^1(B', φ^*R^5) → H^1(B', R'^5)` of pullback and the base-change isomorphism, which
carries `e_5` to `e'_5`. So `c_{B'} = φ^*c_B`.

*Fields.* For `B = Spec k`, `K` is the complex of `G_k`-modules of `X_k̄` and Leray is the
Hochschild–Serre spectral sequence. Over `k`, `Π` is an idempotent correspondence
(lem:fano-projector (1)), and by Fact (C) `Π_k` acts on `H^6(X_k, Λ(3))` as the correspondence `Π`, so
`Π_k y = Π_k Π_k x = Π_k x = y` and therefore `e_5 ȳ = ȳ`: `c_k = ȳ` is the image of `Πx` under the
identification `ΠH^6(X_k, Λ(3)) = H^1(k, ΠH^5) = H^1(k, V_x)` of lem:fano-projector (2) (whose argument
holds with `Λ` coefficients). By Fact (C) and the compatibility of the cycle class with proper
pushforward (Gysin classes above), `Πx = cl(Π Σ a_i (h_{i,x})_*[S_x])` with `Λ` coefficients, and
this is the reduction mod 7 of the continuous class of eq:aj (the continuous Hochschild–Serre
spectral sequence of Jannsen maps to the finite-level one compatibly with `Π`; self-import of the
paper's convention eq:aj). ∎

### 2.2 The family class

**Theorem 2.2 (items 1 and 2; proved).** Let `c ∈ H^1(U, V)` be the class of Lemma 2.1 for
`B = U`, `S → U`, `h_1, h_2` as in §1.3 and `a_1 = 1/2`, `a_2 = −1/2`.
1. For every field `k` of characteristic 0 and every admissible `t_0 ∈ U(k)`,
   `t_0^* c = cl(X_{t_0}) mod 7` in `H^1(k, V_{t_0})`.
2. At the inadmissible points `t_0 ∈ {1, −3}` of `U(k)`, `t_0^* c` is the class of
   `½ Π tr_*(f^♭_*[S_s] − [−1]_* f^♭_*[S_s])` built from the extended maps of Proposition 1.4(3).
3. `c` is defined over `Q`, and its restriction `c_geom` to `U_{Q̄}` is the class of the same
   construction over `Q̄`.

*Proof.* (1) The fibre of `S → U` over `t_0` is `S ×_W W_{t_0}`, `W_{t_0} = Spec k[s]/(s^2−t_0)`,
viewed as a `k`-scheme. If `t_0` is not a square, it is the Fano surface `S_s` over `k(s)`, and
`(h_{1,t_0})_*[S_{t_0}] = tr_*(f^♭_s)_*[S_s]`, where `tr: R^5_{k(s)} → R^5_k`; if `t_0 = s_0^2`,
it is `S_{s_0} ⊔ S_{−s_0}` and the pushforward is the sum. By Proposition 1.4(4) the maps on the
fibres are those of app:fano, so `Π Σ a_i (h_{i,t_0})_*[S_{t_0}] = ½ Π tr_*(f^♭_*[S_s] − [−1]_* f^♭_*[S_s])
= ½ tr_* Z_s = X_{t_0}` (`Π` is defined over `k` and commutes with `tr_*`). Apply Lemma 2.1.
(2) Same computation with Proposition 1.4(3). (3) Base change in Lemma 2.1. ∎

Remarks. (a) No corestriction is needed: the trace from `W` to `U` is built into the fibre of
`S → U`. (b) The same lemma over `B = Spec O`, `O` a henselian DVR, reproves the mod-7 case of
prop:specialization (with proper base change, SGA 4 XII, as there); Theorem C does not use it.

## 3. Item 3: monodromy

### 3.1 Local linear monodromy

**Lemma 3.1 (computed + imported).** The Kodaira types of `R` are `I_1` at `t = 0`, `I_3` at `t = ∞`,
`I_0^*` at `t = 5` and `II` at `t = −27`; `R` has good reduction at every other point of `P^1`.
Over `C`, with `π_1(U(C), b) = ⟨γ_0, γ_∞, γ_5, γ_{−27}⟩` and generators chosen (in some order) with
product 1, the monodromy on `H_1(R_b, Z)` sends `γ_x` to a conjugate in `SL_2(Z)` of
`[[1,1],[0,1]]`, `[[1,3],[0,1]]`, `−1`, `[[1,1],[−1,0]]` respectively, and the four images have
product 1 in the same order.

*Proof.* Vanishing orders of `(A, B, Δ)` (as sections of `O(4), O(6), O(12)` on `P^1`):
`(0,0,1)` at 0, `(0,0,3)` at `∞`, `(2,3,6)` at 5, `(1,1,2)` at `−27`, with `min(3v(A), 2v(B)) < 12`
everywhere, so the model is minimal (computed, `model.json` K2; Euler numbers sum to 12). Herfurtner,
*Elliptic surfaces with four singular fibres* (MPIM preprint 1990/28, published Math. Ann. 1991),
Table I (p. 6 of the preprint) reads the type off these orders and gives the monodromy normal forms
`P^n = [[1,n],[0,1]]` (`I_n`), `−1` (`I_0^*`), `S = [[1,1],[−1,0]]` (`II`), up to `SL_2(Z)`-conjugacy;
§7 relation (1) there gives `A_1A_2A_3A_4 = 1` for standard generators of
`π_1(P^1 − {P_1, …, P_4})` (imported; read at full text of §§1, 7 and Table I in the cached preprint,
table verified on the page image). ∎

Étale versus topological: `R[7]` is a finite étale cover of `U`; its geometric monodromy group (the
Galois group of its Galois closure over `U_{Q̄}`) is unchanged by passing to `U_C` and equals the
image of `π_1^top(U(C))` (Riemann existence; standard, SGA 1 Exp. XII, numbering not verified). The
action on `R_b[7] = H_1(R_b, Z)/7` is the reduction of the action above. Write `g_x` for the image of
`γ_x` in `SL_2(F_7)` (determinant 1 by the Weil pairing over `Q̄`).

### 3.2 Linear part

**Lemma 3.2 (proved; computed cross-check).** The geometric monodromy group `G` of `R[7]` over `U_{Q̄}`
is `SL_2(F_7)`.

*Proof.* `g_0` and `g_∞` are nontrivial unipotent (conjugate to `[[1,1],[0,1]]` and `[[1,3],[0,1]]`,
`3 ≢ 0 mod 7`), `g_5 = −1`, and `g_{−27}` has characteristic polynomial `x^2 − x + 1`, with roots
`3, 5` in `F_7`. Let `ℓ_0, ℓ_∞` be the fixed lines of `g_0, g_∞`.
- If `ℓ_0 ≠ ℓ_∞`, choose a basis `e_1 ∈ ℓ_0`, `e_2 ∈ ℓ_∞`; then `g_0 = [[1,a],[0,1]]`,
  `g_∞ = [[1,0],[b,1]]` with `ab ≠ 0`. The groups `⟨g_0⟩`, `⟨g_∞⟩` are the full upper and lower root
  groups (order 7), which generate `SL_2(F_7)` (row reduction: every matrix of determinant 1 is a
  product of elementary matrices). So `G = SL_2(F_7)`.
- If `ℓ_0 = ℓ_∞ =: ℓ`, then `g_0, g_∞, g_5` preserve `ℓ`, hence so does `g_{−27}`, a product of the
  others' inverses. The character "eigenvalue on `ℓ`" of the Borel subgroup is a homomorphism to the
  abelian `F_7^×`, so the relation gives `1 · 1 · (−1) · λ = 1` with `λ` the eigenvalue of `g_{−27}`
  on `ℓ`, i.e. `λ = −1`; but `λ ∈ {3, 5}`. Contradiction. ∎

Computed cross-check (`tuples.out`, two independent routes: `tuples.py`, and `tuples.rs` through the
Ergodis orbit compiler): of the 48·48·2 candidate tuples `(u, u', −1, h)` with `u, u'` nontrivial
unipotent, `h = (uu'(−1))^{−1}` or `(u'u(−1))^{−1}` of trace 1, there are 672; none has `u, u'` with
a common fixed line, and all 672 generate `SL_2(F_7)`. This is a superset: `u` and `u'` range over all
48 nontrivial unipotents, not only the two classes that occur. With the true classes (`u` conjugate
in `SL_2(F_7)` to `[[1,1],[0,1]]`, `u'` to `[[1,3],[0,1]]`, two distinct classes of 24) there are 336
tuples, all generating (`checks.json` T, Python only). The hand proof above is complete without
either check.

**Lemma 3.3 (proved).** `V = Sym^5 F_7^2` is an absolutely irreducible `SL_2(F_7)`-module with
`V^{SL_2(F_7)} = 0`, and `H^1(H, M) = 0` for any group `H` with a central element `z` acting on the
`F_7[H]`-module `M` by a scalar `≠ 1`; in particular `H^1(SL_2(F_7), V) = 0`.

*Proof.* `u = [[1,1],[0,1]]` acts on the basis `x^{5−i}y^i` with `(u−1)x^{5−i}y^i ∈ i x^{6−i}y^{i−1} +`
(lower `y`-degree), `i ≤ 5 < 7`, so `u` is a single Jordan block and `ker(u−1) = ⟨x^5⟩`. A nonzero
invariant subspace (over `F̄_7`) contains a `u`-fixed vector, so `x^5`; applying `x ↦ x + by` for
the 7 values of `b` and a Vandermonde argument (`binom(5,i) ≢ 0 mod 7`) gives every monomial. So `V`
is irreducible and nontrivial, and `V^{SL_2} = 0`. Sah: for a cocycle `φ`,
`φ(zh) = φ(hz)` gives `(z−1)φ(h) = (h−1)φ(z)`, so `φ(h) = (h−1)(z−1)^{−1}φ(z)` is a coboundary; take
`z = −1`, acting on `Sym^5` by `−1`. ∎

### 3.3 Affine part

The class `c` defines a `V`-torsor `T → U`, finite étale of degree `N = 7^6`, defined over `Q`, and
an affine representation `π_1(U) → V ⋊ GL(V)` lifting the linear one; `c` is zero iff the affine
image is conjugate by a translation into the linear part.

**Theorem 3.4 (item 3; proved, with one self-import).**
1. `c ≠ 0` and `c_geom ≠ 0`.
2. The geometric affine monodromy of `T` is `V ⋊ SL_2(F_7)` (order `7^6·336`); `T` is geometrically
   connected.
3. The arithmetic affine monodromy over `Q` is `A ⋊ GL_2(F_7)`.

*Proof.* (1) At `w = −729/11` (admissible by Corollary 1.3), `w^*c = cl(X_w) mod 7`
(Theorem 2.2). By cor:loc23 (self-import: the certificate at 23, Appendix C of the paper),
`loc_23(cl(B) mod 7) ≠ 0` with `B = (κ^{×5})_*X_w`, `κ: R_w → E_0` an isomorphism over `Q`; by
lem:transport `cl(B) = κ_* cl(X_w)`, so `cl(X_w) mod 7 ≠ 0` and `c ≠ 0`. Inflation–restriction for
`1 → π_1(U_{Q̄}) → π_1(U) → G_Q → 1` gives `ker(H^1(U, V) → H^1(U_{Q̄}, V)) = H^1(G_Q, V^{π_1(U_{Q̄})})
= 0` by Lemmas 3.2–3.3. So `c_geom ≠ 0`.
(2) Let `Ĝ` be the geometric affine image; it maps onto `SL_2(F_7)`. Its translation subgroup
`Ĝ ∩ V` is normal in `Ĝ`, so `SL_2(F_7)`-stable: `0` or `V` (Lemma 3.3). If `0`, `Ĝ` is a complement
to `V` in `V ⋊ SL_2(F_7)`; complements are conjugate by translations since `H^1(SL_2(F_7), V) = 0`
(Lemma 3.3), so `c_geom = 0`, contradicting (1). So `Ĝ = V ⋊ SL_2(F_7)`, transitive on the fibre.
(3) The arithmetic linear image contains `SL_2(F_7)` and has determinant the cyclotomic character mod
7, surjective on `G_Q`; so it is `GL_2(F_7)`. The translation part contains `V` by (2). ∎

Imports used by Theorem 3.4: none from the companion (the C1377 route through "Image modulo seven" of
the companion is not used). The one self-import is cor:loc23; any single admissible point with
nonzero class would do.

## 4. Item 4: local classes and fixed-point data

Let `u_x = (v_x, g_x)` be the image in `V ⋊ SL_2(F_7)` of a local generator at `x`. As a cyclic
group acting on a finite module, the local group has `H^1(⟨γ_x⟩, V) = V/(g_x − 1)V` (here
`N = 1 + g + … + g^{n−1}` vanishes on `V` in every case below); the image of `c_geom` there is the
**local class** (residue) of `c` at `x`.

**Proposition 4.1 (proved; linear parts from Lemma 3.1).**

| Point     | `Sym^5 g_x` on `V`                         | local class group `V/(g_x−1)V` | local class | order of `u_x` |
|-----------|--------------------------------------------|--------------------------------|-------------|----------------|
| `t = 0`   | one Jordan block of size 6, eigenvalue 1   | `F_7`                          | open (`k`)  | 7              |
| `t = ∞`   | one Jordan block of size 6, eigenvalue 1   | `F_7`                          | open (`k`)  | 7              |
| `t = 5`   | `−1`                                       | 0                              | 0           | 2              |
| `t = −27` | eigenvalues `5, 6, 3, 5, 6, 3`, none 1     | 0                              | 0           | 6              |

*Proof.* `t = 0, ∞`: `Sym^5` of a nontrivial unipotent is one Jordan block (proof of Lemma 3.3;
`[[1,3],[0,1]]` is `[[1,1],[0,1]]` conjugated by `diag(3,1)` in `GL_2`, and `Sym^5` of a conjugate is a
conjugate). So `(g−1)V` has codimension 1. In characteristic 7, `1 + g + … + g^6 = (g−1)^6 = 0` on
`V`, so `u^7 = (Nv, g^7) = 1`: order 7 (not 49). `t = 5`: `Sym^5(−1) = −1`. `t = −27`: `g` has
eigenvalues `3, 3^{−1} = 5`, so `Sym^5 g` has `3^{5−2i}`, `i = 0..5`, i.e. `5, 6, 3, 5, 6, 3`
(computed, `gap1.json` G2: `dim ker(g−1) = 0`, `dim ker(g^2−1) = 2`, `dim ker(g^3−1) = 0`); `u^6 = 1`
since `g^6 = 1` and `g − 1` is invertible. Where `g − 1` is invertible the local class group is 0. ∎

**Lemma 4.2 (proved; computed in C1381 `rh.py`).** Fixed-point and orbit data of `u_x` on a fibre of
`T` (`N = 7^6` points), and of its powers used below:

| Element                    | order `n` | points not in an `n`-orbit | Fix                                    |
|----------------------------|-----------|----------------------------|----------------------------------------|
| `u_0^k`, `u_∞^k`, `7 ∤ k`  | 7         | `≤ 7`                      | 7 (local class 0) or 0 (class ≠ 0)     |
| `u_5`                      | 2         | 1                          | 1                                      |
| `u_{−27}`                  | 6         | 49                         | `Fix(u) = Fix(u^3) = 1`, `Fix(u^2) = 49` |
| `u_{−27}^2`                | 3         | 49                         | 49                                     |
| `u_{−27}^3`                | 2         | 1                          | 1                                      |

*Proof.* When `g − 1` is invertible, `u` is conjugate (by a translation) to `g`, with unique fixed
point `p`, and `Fix(u^m) = p + ker(g^m − 1)`. At the cusps `Fix(u)` is empty or a coset of
`ker(g−1)` (dimension 1), and `u^k` generates the same group as `u` for `7 ∤ k`. The orbit counts
`16813/16807, 58825, 19625` of C1377 follow by Burnside (C1381 repairs Lemma 1.4). ∎

## 5. Item 5: genera

**Theorem 5.1 (proved).** The smooth completion of `T` is a geometrically irreducible curve of genus
`g(T) = 61612 + 3k`, where `k ∈ {0, 1, 2}` is the number of cusps `t ∈ {0, ∞}` with nonzero local
class. For every number field `K`, `T(K)` is finite (Faltings), so only finitely many admissible
`t ∈ K` have `cl(X_t) ≡ 0 mod 7`.

*Proof.* Geometric irreducibility: Theorem 3.4(2). Riemann–Hurwitz (characteristic 0, tame):
`2g − 2 = −2N + Σ_x (N − #orbits of u_x)`, with contributions `100836` (class 0) or `100842` (class
`≠ 0`) at each cusp, `58824` at 5, `98024` at `−27` (Lemma 4.2), and 0 elsewhere since `T` is étale
over `U`. So `2g − 2 = −235298 + 201672 + 6k + 156848 = 123222 + 6k`. The last sentence: `T_t(K) ≠ ∅`
iff `t^*c = 0` (a torsor has a rational point iff its class vanishes), and Theorem 2.2. ∎

**Theorem 5.2 (the curve of sections; proved).** Let `Sec → P^1_j − B` be the curve of sections of
C1381 repairs §1.1 (fibre `∏_{i=1}^4 T_{w_i}` over the four roots of `(X+27)(X+3)^3 − jX`). Every
geometric component has degree `D ≥ 7^6` over `P^1_j` and genus `g` with
`2g − 2 ≥ (22362/117649) D`; hence `g ≥ 11182`.

*Proof.* This is C1381 repairs §1.1–1.5 and Theorem 1.6 (accepted by the repair check), whose inputs
are now all proved here: the torsor and its monodromy (Theorem 3.4), the local data (Lemma 4.2), and
the ramification of `J_3` (computed, `model.json` K4: `J_3(x) − 1728 = (x^2+18x−27)^2/x`, `5` a simple
root of `P_{16384/5}`). Two inputs of repairs §1 are replaced by simpler ones: (M1) transitivity of
the monodromy of `J_3` on the four roots holds because `P^1_t` is irreducible (no appeal to `A_4`);
Lemma 1.3 part 1 uses only that the geometric monodromy of each `R_{w_i}[7]` lies in `SL_2(F_7)`. ∎

## 6. Status of every input, and sources

| Input                                                   | Status        | Source / place                                                                 |
|---------------------------------------------------------|---------------|--------------------------------------------------------------------------------|
| Fano surfaces, recipe, edge maps at admissible markings | self-import   | app:fano (Appendix B): lem:fano-signs, prop:fano-edge, eq:fano-lines, eq:fano-rho |
| Altman–Kleiman (Fano scheme smooth, connected)           | self-import of citation | as cited in app:fano, lem:integral-model; not re-verified              |
| relative domain of the recipe                           | self-import   | proof of lem:integral-model, paragraph "The incidence open over O"             |
| cycle class with proper pushforward, `Π` on cohomology  | self-import   | proofs of lem:transport, lem:fano-projector                                    |
| nonvanishing `cl(B) mod 7 ≠ 0` at 23                     | self-import   | cor:loc23 (thm:cert23, Appendix C)                                             |
| singular members of the pencil                          | computed      | C1377 `compute/pencil.out` (Singular 4.4.1), replayed here                     |
| Néron property of abelian schemes over Dedekind bases   | imported      | BLR, *Néron Models* (1990), §1.2 Prop. 8 (p. 15), as in the paper; verified on the page image |
| composition of correspondences and the cycle class (Fact (C)) | self-import of citation | proof of lem:transport; standard                          |
| trace morphism, base change, composition                | imported      | SGA 4 Exp. XVIII Thm 2.9 (Var 2), (Var 3); verified in cached text             |
| Castelnuovo–Severi inequality                           | imported      | standard (e.g. Stichtenoth, *Algebraic Function Fields and Codes*, Thm. 3.11.3); location not verified |
| Hurwitz bound `|Aut| ≤ 84(g−1)`, Riemann's existence for `G`-covers of `P^1` | imported | standard; not verified against a source                 |
| points of bounded degree (Faltings, Frey)               | imported      | Frey, Israel J. Math. 85 (1994), Prop. 2, as stated in Ellenberg–Hall–Kowalski, arXiv:1008.3675, Theorem 9; Frey not read |
| Poincaré duality for smooth morphisms                   | imported      | SGA 4 Exp. XVIII Thm 3.2.5; verified in cached text                            |
| smooth and proper base change                           | imported      | SGA 4 Exp. XVI, XII; numbering not verified (not cached)                       |
| Kodaira monodromy classes; product relation             | imported      | Herfurtner 1990/91, Table I (p. 6) and §7 (1); verified                        |
| Riemann existence (étale vs topological monodromy)      | imported      | SGA 1 Exp. XII; numbering not verified                                         |
| Faltings, Riemann–Hurwitz, Chebotarev                   | imported      | standard; as in C1381                                                          |

Read depths (literature-audit conventions; no deliverable here depends on absence of prior work, so
this records sources only):
- Herfurtner, *Elliptic surfaces with four singular fibres*: partial (§§1, 7 opening, Table I),
  MPIM preprint 1990/28 (cache key `10.1007/BF01445211`, sha256 `31ca1ba9…dc814`); the published
  version (Math. Ann. 1991) was not read.
- SGA 4 Exp. XVIII (Deligne): partial (Thm 2.9, Thm 3.2.5), cache key
  `url:www.normalesup.org/~forgogozo/SGA4/18/18.pdf` (re-typeset edition).
- Bosch–Lütkebohmert–Raynaud, *Néron Models*: partial (§1.2 Def. 1 and Prop. 8 with its proof, pp. 12–15;
  §1.4 Props. 1–2, pp. 18–19; read on an OCR of the page images of the 1990 scan, cache key
  `10.1007/978-3-642-51438-8`, sha256 `32baed54…7149b6`). Both propositions are correct for the use;
  §1.2 Prop. 8 is the paper's citation and the one used.
- Ellenberg–Hall–Kowalski, *Expander graphs, gonality and variation of Galois representations*:
  partial (Theorem 9 and its sentence on Frey, and the definition of gonality as the geometric
  gonality over `C`), cache key `arXiv:1008.3675`, sha256 `0b752f0f…bd16bf`. Frey's paper itself is
  not cached and was not read.
- `notes/C1383/astra-routes.md`: full text (unverified chat input).

## 7. The three open gaps of Theorem C

Theorem C and its notation are those of C1381 repairs §4. `C` on the `j`-line is the set of
elements fixing a line `L` of `E[3]`, fixing one `C_9` over `L` and acting as a 4-cycle on the four
sheets over the other two (`jline2.g`, `InC`, a union over all four lines).

### 7.1 Gap 1, quadratic orbits over `X_s^+(3)`: closed

Setting. `E/Q` non-CM with mod-3 image in the normalizer of a split Cartan and not in a Borel.
Complex conjugation acts on the four lines as a transposition, so the image in `S_4` is the
non-normal Klein group `⟨(12), (34)⟩`: the lines form two Galois orbits of size 2, the Cartan pair
`{L_1, L_2}` and its complement, with different quadratic fields. `X_s^+(3) ≅ P^1` (genus 0, computed
G1) parametrizes `E` with a distinguished 2-subset of lines; its degree over `X(1)` is 6.

Let `Y → X_s^+(3)` be one of the two **pair covers**: the fibre over `x` is the distinguished
2-subset (resp. its complement). Both are copies of `X_s(3)` (ordered pairs of distinct lines,
genus 0, computed G1), geometrically connected, with `Y → X_0(3) = P^1_t` (forget all but the chosen
line) of degree 3. Let `Sec_Y → X_s^+(3) − B_Y` be the finite étale cover whose fibre over `x` is
`T_{w_1} × T_{w_2}`, `{y_1, y_2}` the fibre of `Y` and `w_i` the image of `y_i` in `P^1_t` (the Weil
restriction of `T ×_{P^1_t} Y` along `Y → X_s^+(3)`), `B_Y` finite containing `j^{−1}{0, 1728, ∞, 16384/5}`
and the branch points of `Y`.

**Lemma 7.1 (proved).** For `x ∈ X_s^+(3)(Q) − B_Y` whose pair is one Galois orbit `{w_1, w_2}`,
`K = Q(w_1)` quadratic: `T_{w_1}(K) ≠ ∅` iff `Sec_{Y,x}(Q) ≠ ∅`, and such a point lies on a
geometrically irreducible component of `Sec_Y` defined over `Q`.

*Proof.* C1381 repairs Lemma 1.2 with two coordinates instead of four. ∎

**Lemma 7.2 (proved; two routes).** Let `Π_Y` be the geometric monodromy of `Sec_Y`.
1. The stabilizer of `y_1` acts on `T_{w_1}` with image `G_7 = V ⋊ SL_2(F_7)`.
2. (Equidistribution route, as C1381 repairs Lemma 1.3.) The translation kernel `W ⊂ A_1 ⊕ A_2`
   projects onto each `A_i`; every orbit has size `D` divisible by `7^6`, and meets each
   `p_i^{−1}(τ)` in `D/7^6` points.
3. (Commutator route, Astra's §2, verified.) `W = A_1 ⊕ A_2`; so `Sec_Y` is geometrically irreducible
   of degree `D = 7^12` over `X_s^+(3)` (its fibre `T_{w_1} × T_{w_2}` has `7^12` points).

*Proof.* (1) The stabilizer is the image of `π_1` of an open of `Y`; its action on `T_{w_1}` is the
monodromy of `T` pulled back along `Y → P^1_t`, of degree 3, whose image has index `≤ 3` in `G_7`.
`G_7` is perfect (`SL_2(F_7)` is perfect and `V = (g−1)V` for `g = −1`), so it has no subgroup of
index 2 or 3 (the action on cosets would give a nontrivial map to `S_2` or `S_3`, whose image is
solvable). So the image is `G_7`.
(2) As in repairs Lemma 1.3: the linear-and-permutation quotient has 7-part `≤ 7^2` (two factors in
`SL_2(F_7)`, permutations in `S_2`), against `7^7 = |G_7|_7`.
(3) Choose `x_*` over `j_5 = 16384/5` whose pair contains the line of `t = 5` as `y_1`, the other line
mapping to `t' ∈ U` (three such points; `Y` is unramified there). The local generator acts by
`σ = ((a, −1), 1)`: the local monodromy of `T` at 5 on the first factor and the identity on the
second (`T` is étale at `t'`). For `v ∈ V` take, by (1), `τ ∈ Π_Y` fixing `y_1` with first component
`(v, 1)`; its second component is some `ρ`. Then `[σ, τ] = ([(a,−1),(v,1)], [1, ρ]) = ((−2v, 1), 1)`
(direct computation: `(a,−1)` is an involution, `(a,−1)(v,1)(a,−1)(−v,1) = (−2v,1)`). So `V × 0 ⊂ Π_Y`;
by the same argument at a point where `y_2` is the line of `t = 5`, `0 × V ⊂ Π_Y`. So the
translations act simply transitively on `F = T_{w_1} × T_{w_2}`. ∎

**Proposition 7.3 (proved; computed sum).** For each pair cover, every geometric component of
`Sec_Y` (degree `D` over `X_s^+(3) ≅ P^1`) has genus `g` with

    2g − 2 ≥ (12/7 − 2/7^5) D = (28810/16807) D,

hence (with `D ≥ 7^6`) `g ≥ 100836`.

*Proof.* As in C1381 repairs Prop. 1.5: at a point `P` of `X_s^+(3)` over which `Y` is unramified,
a coordinate `y` with `Y` unramified at `y` gives an equivariant projection, and if the local element
on that coordinate has order `n` with a fraction `f` of short points, `D − c_P ≥ (1 − 1/n)(1 − f)D`.
The local element on the coordinate of a line `L` at `P` (ramification `e_P` over `j`) is `u_t^{e_P/e_L}`,
where `t` is the image of `L` and `e_L` its ramification in `X_0(3) → X(1)`. The level-3 data
(computed, `gap1.json` G1, G3): over `j = ∞` the two points of `X_s^+(3)` have `e_P = 3`, `Y` is
unramified over both, and each carries a coordinate with element `u_0^3` or `u_∞` (order 7, at most
7 short points); over `j = 0` one point carries `u_{−27}^3` (order 2, one short point) and the other
only `t = −3 ∈ U`; over `j = 1728` all coordinates lie in `U`; over `j_5` exactly three of the six
points carry `u_5` (order 2, one short point). Summing with `−2D`:
`−2 + 2·(6/7)(1 − 7^{−5}) + 4·(1/2)(1 − 7^{−6}) = 12/7 − 2/7^5` (exact, `gap1.json` G3, both covers).
With `D ≥ 7^6`, `2g − 2 ≥ 12·7^5 − 14 = 201670`. ∎

The sum discards some ramification: at points over which `Y` is ramified (the swap points, e.g. over
`j = 1728`) no coordinate is used and the point contributes 0. Every discarded term is `≥ 0`, so the
bound stays a lower bound. The three points over
`j_5` and their coordinate `t = 5` are derived in `gap1.json` G4 (the four roots of
`(X+27)(X+3)^3 − j_5X` are distinct, one is 5, the other three lie in `U`).

**Corollary 7.4 (proved).** Only finitely many `x ∈ X_s^+(3)(Q)` have a root `w` in either pair with
`b_w = cl(X_w) mod 7 = 0` (`w` admissible). Not effective.

*Proof.* Lemma 7.1, Proposition 7.3, Faltings for the finitely many `Q`-rational geometric
components, for each of the two pair covers. ∎

**The eight avoider curves (B1).** C1381 `bundle/jline2.out` (GAP 4.15.1; tracked, sha256
`21c2745c…353a74`, pinned in this card's `replay.sh` and replayed byte for byte on 2026-12-06 with the
optional `GAP` route, 2m10s) gives the genus of every maximal avoider `X_H`:

| `|H|` | index | genus | image on the twelve `C_9` | orbits on lines | usable in the split-Cartan case |
|-------|-------|-------|---------------------------|-----------------|---------------------------------|
| 648   | 256   | 257   | order 648                 | [4]             | yes                             |
| 128   | 1296  | 892   | `D8`                      | [4]             | yes                             |
| 48    | 3456  | 2965  | `D12`                     | [2,2]           | yes                             |
| 864   | 192   | 99    | order 54                  | [1,2,1]         | no                              |
| 576   | 288   | 127   | `C3 × S3`                 | [1,2,1]         | no                              |
| 384   | 432   | 157   | `C6`                      | [1,2,1]         | no                              |
| 108   | 1536  | 1449  | `C9 : C6`                 | [1,3]           | no                              |
| 48    | 3456  | 2687  | `S3`                      | [1,3]           | no                              |

What the genus is (read from `jline2.g`, function `genus`): the genus, by Riemann–Hurwitz from the
branch data on the `j`-line, of the cover of `P^1_j` given by the action of `Geo = Γ_geom` on the
cosets of `H ∩ Geo`, with transitivity asserted. Each `H` contains a complex-conjugation-type element,
so `H ⊄ Geo` and `H·Geo = Γ`; hence `X_H` is geometrically connected over `Q` and the genus is that of
`X_H ⊗ Q̄`. Every row has genus `≥ 99 ≥ 2`, so `X_H(Q)` is finite for all eight (Faltings), not only
for the two transitive rows used in C1381. In the split-Cartan case the image of `G_Q` has line orbits
`[2,2]`, so a maximal avoider containing it has orbits `[2,2]` or `[4]`: the three rows marked "yes"
(genera 2965, 257, 892). No row has genus `≤ 1`; gap 1 and Theorem C′ stand as stated.

**Closing the case in Theorem C (proved, given Theorem C's other inputs).** Let `j ∈ j(X_s^+(3)(Q))`
avoid the finite set of `j`-images of rational points of all eight maximal avoiders of C1381 §6 (not
only the two transitive rows; finite by the table above), of the curves of Corollary 7.4, and `Σ` of
C1381. The `{2,3}`-image of
`G_Q` lies in `Γ`, contains a complex-conjugation-type involution and is not inside `Γ_geom`; the
search of `jline2.g` is over all subgroups with these properties, whatever their orbits on lines
(the row of order 48 with orbits `[2,2]` is the split-Cartan type), so the image meets `C`, at an
element fixing some line `L_w`. That element lies in the image of `G_K`, `K = Q(w)` quadratic, so the
`S_4`-image of `G_K` has a 4-cycle. The mod-7 image of `G_K` contains `SL_2(F_7)` (index `≤ 2` in
`GL_2(F_7)`, and twisting by `ψ_w` keeps the commutator subgroup), `b_w ≠ 0` by Corollary 7.4, so
Theorem B and Chebotarev over `K` give a positive density of degree-one places. Answer to the
supervisor's question: **yes**, the eight-subgroup classification covers every level-3 orbit
structure, including both quadratic orbits in the split-Cartan case; what was missing was only
`b_w ≠ 0` for quadratic `w`, which Corollary 7.4 supplies for both pairs (and Corollary 7.8 below,
independently, for every quadratic `w`).

**Second route: the affine monodromy gonality bound (Astra's route (b), as corrected by the red
team).** The first version of this card rejected this route, claiming that the Castelnuovo–Severi
bound grows with the number of generating translates. That was wrong: the induction below keeps the
bound at `([F:k(f)] − 1)^2`. The route gives more than Corollary 7.4 (all quadratic `w`, not only
those over `X_s^+(3)`); the Riemann–Hurwitz route above is kept as the first proof.

**Lemma 7.7 (affine monodromy gonality bound; proved, with Castelnuovo–Severi, Hurwitz and Riemann's
existence theorem imported).** Let `k` be an algebraically closed field of characteristic 0 and
`Y → P^1_k` a finite cover by a smooth projective connected curve, with Galois closure `Ỹ` and group
`G = Gal(k(Ỹ)/k(P^1))`. Suppose `G = V ⋊ H` with `V ≅ F_p^r` elementary abelian, `p` odd, `H` acting
faithfully and irreducibly on `V`, `k(Y) = k(Ỹ)^H`, and `r ≥ 3`, with `r ≥ 4` if `p = 3`. Let
`f ∈ k(Y)` be nonconstant of degree `d = [k(Y) : k(f)]`. Then
1. either `d ≥ |V|`, or `|G| ≤ 84((d|H| − 1)^2 − 1) < 84 (d|H|)^2`;
2. if no generating triple of `G` with product 1 has orders `(a, b, c)` with `1/a + 1/b + 1/c > 5/6`
   (and `< 1`), then 84 may be replaced by 12;
3. for `G = F_7^6 ⋊ SL_2(F_7)` (action on `Sym^5`), the hypothesis of (2) holds, and `d ≥ 6`.
   In particular `gon_C(T̄) ≥ 6` for the smooth completion `T̄` of the torsor `T` of §3.3.

*Proof.* Put `m = [k(Ỹ) : k(f)] = d|H|`. For `g ∈ G`, `g·f` also has degree `m` on `Ỹ`. Let
`f_1 = f, f_2, …, f_s` be the distinct translates `g·f` and `F = k(f_1, …, f_s) ⊂ k(Ỹ)`. `F` is
`G`-stable; let `N ⊲ G` be the kernel of `G → Aut(F)`.

*Normal subgroups.* `N ∩ V` is normal in `G`, so `H`-stable: `0` or `V`. If `N ∩ V = 0`, then
`[N, V] ⊂ N ∩ V = 0`, so `N` centralizes `V`; an element `(v, h)` centralizing `V` has `h` acting
trivially on `V`, so `h = 1` (faithfulness), and `N ⊂ V`, `N = 1`. So `N = 1` or `N ⊇ V`.

*Case `N ⊇ V`.* `f ∈ F` is fixed by `V` and (as `f ∈ k(Y)`) by `H`, so by `G`: `f ∈ k(P^1)`, and
`d = [k(Y) : k(P^1)][k(P^1) : k(f)] ≥ |G/H| = |V|`.

*Case `N = 1`.* `G` acts faithfully on `F`, the function field of a smooth projective curve `C_F`
(`k ⊊ F ⊂ k(Ỹ)`). Genus bound: put `F_i = k(f_1, …, f_i)`, `N_i = [F_i : k(f_1)]`, `g_i = g(F_i)`,
`n = [F_{i+1} : F_i]`. Since `[k(Ỹ) : k(f_j)] = m` for every `j`, `[F_{i+1} : k(f_{i+1})] =
m/[k(Ỹ) : F_{i+1}] = [F_{i+1} : k(f_1)] = nN_i`. `F_{i+1}` is the compositum of `F_i` and `k(f_{i+1})`,
so Castelnuovo–Severi (`g(F) ≤ n_1 g(F_1) + n_2 g(F_2) + (n_1 − 1)(n_2 − 1)` for `F = F_1F_2`,
`n_i = [F : F_i]`) gives `g_{i+1} ≤ n g_i + (n − 1)(nN_i − 1)`. By induction `g_i ≤ (N_i − 1)^2`: true for
`i = 1` (`g_1 = 0`, `N_1 = 1`), and if `g_i ≤ (N − 1)^2` with `N = N_i`, then
`(nN − 1)^2 − (n − 1)(nN − 1) = n(nN − 1)(N − 1) ≥ n(N − 1)^2 ≥ n g_i`, so `g_{i+1} ≤ (nN − 1)^2`. Hence
`g(F) ≤ ([F : k(f)] − 1)^2 ≤ (m − 1)^2`. Next, `g(F) ≥ 2`: a finite subgroup of `Aut(P^1_k) = PGL_2(k)` is
cyclic, dihedral, `A_4`, `S_4` or `A_5`, and none contains `F_p^2` for odd `p`; for `g = 1`, `Aut(C_F)` is
an extension of a cyclic group of order 2, 4 or 6 by the translations, so an elementary abelian
`p`-subgroup has rank `≤ 2` (`p ≥ 5`) or `≤ 3` (`p = 3`); both are excluded by the hypothesis on `r`.
Hurwitz: `|G| ≤ 84(g(F) − 1) ≤ 84((m − 1)^2 − 1) < 84m^2`. This is (1).

(2) Write `C_F → C_F/G` with signature `(h; m_1, …, m_s)`, so `2g(F) − 2 = |G|·μ`,
`μ = 2h − 2 + Σ(1 − 1/m_i) > 0`. If `h ≥ 1`, then `μ ≥ 1/2` (for `h = 1` some `m_i` exists, else
`g(F) = 1`). If `h = 0`: with `s ≥ 5`, `μ ≥ 1/2`; with `s = 4`, `μ ≥ 1/6` (the minimum positive value,
at `(2,2,2,3)`); with `s = 3`, `μ < 1/6` iff `1/a + 1/b + 1/c > 5/6`. So outside the excluded triangle
case `μ ≥ 1/6` and `|G| = (2g(F) − 2)/μ ≤ 12(g(F) − 1)`. In the triangle case, Riemann's existence
theorem gives generators of `G` of orders exactly `a, b, c` with product 1, which the hypothesis
excludes.

(3) The triangle signatures with `1/a + 1/b + 1/c ∈ (5/6, 1)`, `a ≤ b ≤ c`: if `a ≥ 4` the sum is
`≤ 3/4`; if `a = 3`, then `b = 3` and `c ∈ {4, 5}` (`b ≥ 4` forces `1/c > 1/4`, impossible for `c ≥ b`);
if `a = 2`, any `(2, b, c)` (`checks.json` H lists them to period 100: `(2,3,c ≥ 7)`, `(2,4,5..11)`,
`(2,5,5..7)`). For `G = V ⋊ SL_2(F_7)`:
- Periods 2 are impossible. An involution `(v, h)` has `h^2 = 1`; `h = 1` gives `2v = 0`, the identity,
  so `h = −1`, the only involution of `SL_2(F_7)` (`checks.json` H). If `x y z = 1` generate `G` and `x`
  is an involution, the images in `SL_2(F_7)` satisfy `x̄ = −1` (central) and `z̄ = −ȳ^{−1}`, so
  `SL_2(F_7) = ⟨−1, ȳ⟩` would be abelian. Contradiction.
- `(3, 3, 5)`: `5 ∤ |G| = 7^7·48`.
- `(3, 3, 4)`: an element of order 3 maps to an element of order 3 of `SL_2(F_7)` (an element with
  trivial linear part has order 1 or 7); an element of order 4 maps to `h` with `h^4 = 1`, `h ≠ ±1` (`h = 1`
  gives order 7 or 1, `h = −1` gives an involution), so `h` has order 4 and image of order 2 in
  `PSL_2(F_7)`. Then `PSL_2(F_7)` (order 168) would be generated by `x, y` with `x^3 = y^3 = (xy)^2 = 1`,
  a quotient of the triangle group `Δ(3,3,2) ≅ A_4` of order 12. Contradiction.
So (2) applies with 12. With `|G| = 7^6·336`, `|H| = 336`: `|G| < 12(336d)^2` gives
`d^2 > 7^6/(12·336) = 16807/576 ≈ 29.2`, so `d ≥ 6`; the other case gives `d ≥ 7^6`. With 84 one only
gets `d ≥ 3` (`checks.json` H). The torsor satisfies the hypotheses with `k = C`: `T̄ → P^1` has
geometric monodromy `V ⋊ SL_2(F_7)` with `T` the quotient by a point stabilizer (Theorem 3.4(2)), `V` is
faithful and irreducible (Lemma 3.3; `−1` acts by `−1`), `p = 7`, `r = 6`. ∎

**Corollary 7.8 (proved; Faltings–Frey imported).** Only finitely many `w ∈ Q̄` with `[Q(w) : Q] ≤ 2`,
`w ∈ U` admissible, have `b_w = cl(X_w) mod 7 = 0`. Consequently:
1. for all but finitely many `x ∈ X_s^+(3)(Q)`, `b_w ≠ 0` for every `w` in either pair (a second proof
   of Corollary 7.4);
2. the rational `w` with `b_w = 0` form a finite set (the `T`-part of `Σ_8` of C1381).

*Proof.* `T̄` is a smooth projective curve over `Q`, geometrically irreducible (Theorem 3.4(2)), with
`gon_C(T̄) ≥ 6 > 2·2` (Lemma 7.7(3)). By Faltings–Frey (Ellenberg–Hall–Kowalski, Theorem 9, citing
Frey, Prop. 2), `T̄` has only finitely many points of degree `≤ 2` over `Q`. If `b_w = 0`, the torsor
`T_w` has a `Q(w)`-point (proof of Theorem 5.1), which is a point of `T̄` of degree `≤ 2` lying over
`w`; distinct `w` give distinct points. ∎

Not reached: quartic `w` (it would need `gon ≥ 9`). Route (a) of Astra (the ordered-pair cover `Z/ι`)
is correct in its commutator step (Lemma 7.2(3)); its genus inequality `2g_Z − 2 ≥ 3N(2g_Y − 2)` is
not needed, since Proposition 7.3 gives the bound directly.

### 7.2 Gap 2, the Borel case at 7: remaining (reduced)

Setting: `E/Q` non-CM with a rational 7-isogeny; `w` a root with `K = Q(w)` (`[K:Q] ≤ 4`), `R_w`
the twist of `E` by `ψ_w`, `H ⊂ B(F_7)` the image of `G_K` on `R_w[7]`, `λ, μ: G_K → F_7^×` the
characters on the isogeny line and on the quotient. `A` has a unique `B`-stable line `ℓ_A` (spanned by
`e_1^5`, `e_1` in the isogeny line), on which `g` acts by `ω(g) = λ^3 μ^{−2}`.

**Proposition 7.5 (proved).** Suppose (i) `H` contains a nontrivial unipotent, (ii) `H` contains a
scalar `≠ 1`, (iii) `b_w ≠ 0`. If some `g ∈ G_K` has `{2,3}`-part in the certificate set of Theorem A
(conditions (i), (iii) there) and `λ(g) ≠ μ(g)`, `λ(g)^3 = μ(g)^2`, then the image of `G_K` meets `C`
and certificates at degree-one places of `K` have positive density.

*Proof.* By (ii) and Sah (Lemma 3.3), `H^1(H, A) = 0`, so by inflation–restriction (iii) forces the
translation part `N` of the 7-part image to be nonzero. `N` is `H`-stable; the unipotent of (i) has the
single fixed line `ℓ_A` (one Jordan block), so `N ⊇ ℓ_A`. For `g` as stated, `ρ(g)` is diagonalizable
with distinct eigenvalues and `ω(g) = 1`, so `ℓ_A ⊂ ker(ρ(g) − 1)`, which meets `(ρ(g)−1)A` in 0;
hence the coset `v_g + N ⊄ (ρ(g)−1)A`. The pure translations `N × 1` lie in the full image (Goursat:
the common quotient with the `{2,3}`-part is a `{2,3}`-group, killing 7-elements), so `g` can be
corrected by a translation in `N` to an element of `C`. Chebotarev over `K`. ∎

Exceptions to (i)–(iii), proved finite or not:
- (i) fails over `Q` iff the image lies in a split Cartan, i.e. two independent 7-isogenies,
  `j ∈ j(X_0(49)(Q))`: finite (`X_0(49)` has genus 1 and finitely many rational points; standard,
  not verified here). `[K:Q] ≤ 4 < 7` keeps the unipotent over `K`.
- (iii) fails for finitely many `j` once `T`-points of bounded degree are controlled: on `X_0(7)`,
  the pairs `(E, w)` are points of `X_0(21)` of degree `≤ 4` over `X_0(7)(Q)`; the curve-of-sections
  argument of §7.1 over the base `X_0(7)` (fibre: the four points of `X_0(21)`) applies verbatim, with
  the linear monodromy now `V ⋊ B_1`, `B_1 = B ∩ SL_2`. The translation part is not obtained by
  counting (the `B_1`-stable subspaces of `V` form a chain, so a count gives only `|p_1(W)| ≥ 7^3`), but
  by the commutator at `j_5` as in Lemma 7.2(3). Sketch: the stabilizer of a sheet acts on its torsor
  through the pullback of `T` along a map of degree 8 to `P^1_t` (`X_0(21) → X_0(3)`), so with image of
  index `≤ 8` in `V ⋊ SL_2(F_7)` and linear part in `B_1` (order 42); its order is then `≥ 7^6·42`, so it
  contains all of `V`. At a point over `j_5` one sheet is `t = 5` and the other three lie in `U`
  (`gap1.json` G4), so the commutator of the local element `((a, −1), 1, 1, 1)` with `((v, 1), ∗, ∗, ∗)`
  is `((−2v, 1), 1, 1, 1)`; transitivity on the four sheets (`X_0(21)` is irreducible) moves `V` to
  every coordinate, so `W = A^4` (`X_0(7) → X(1)` is unramified over `j_5 ∉ {0, 1728, ∞}`).
  **Not written out**: the local data of `X_0(21)` at the cusps for the genus bound. Expected
  to close by the same method; this is a follow-on item, not done. The gonality route (Corollary 7.8)
  covers `w` of degree `≤ 2` only; the Borel case also needs quartic `w`.
- (ii) fails when the diagonal image contains no nontrivial scalar, e.g. when a twist of `E` has a
  rational 7-torsion point (`X_1(7)`, genus 0, infinitely many `j`). Then `H^1(H, A)` may be nonzero
  and (iii) does not give `N ≠ 0`. **Remaining.**
- The coupling: no `g` with the `{2,3}`-condition and `(λ, μ)(g) ∈ Δ = {λ ≠ μ, λ^3 = μ^2}`. The pair
  `(λ, μ)` is abelian, so this is a fibre-product condition on the joint image of `G_K` in
  `(F_7^×)^2 × G_r` over a common abelian quotient. **Remaining**: the subfamily of `X_0(7)(Q)` on
  which, for every `w` passing the `{2,3}`-test, either (ii) fails or the joint image misses
  `Δ × C_r`. It is the set of `j`-images of rational points of finitely many modular curves of level
  dividing `7 · 9` (with sheet data); their list and genera are not computed. (Using all weights,
  not only `ℓ_A`, enlarges `Δ` to `{λ ≠ μ, some λ^{3−i}μ^{i−2} = 1}` when `N = A`.)

If closed: Consequence (a) loses `X_0(7)`.

### 7.3 Gap 3, couplings with the Cartan character at 7: remaining (reduced)

Setting: mod-7 image of `E/Q` the full normalizer `N_C` of a split or non-split Cartan `C` (C1381 §3.7
scope); `H ⊂ N_C` the image of `G_K` on `R_w[7]`, `K = Q(w)`, `[K:Q] ≤ 4`. Even with the image of `G_Q`
equal to `N_C`, `H` can be a proper subgroup (index up to 4). The six weights of `C` on `A` are
`a^{3−k}b^{k−2}` on `m_k = e_1^{5−k}e_2^k` for `diag(a, b)` (split), and `z^{6k−11}` for `z ∈ F_49^×`
(non-split); they are pairwise distinct on the full Cartan (`checks.json` C). On a subgroup `H ∩ C`
they are pairwise distinct iff `diag(a,b) ↦ a/b` maps `H ∩ C` onto `F_7^×` (split; the ratios are
`(b/a)^δ`, `1 ≤ δ ≤ 5`), resp. `z ↦ z^6` maps `H ∩ C` onto `μ_8` (non-split; ratios `z^{6δ}`).

**Proposition 7.6 (proved; restated after the red team).** Let `N ⊂ A` be the translation part of the
7-part of the image of `G_K`.
1. `|N_C| ∈ {72, 96}` is prime to 7, so `H^1(H, A) = 0` and `b_w ≠ 0` gives `N ≠ 0`. If `H ∩ C` separates
   the six weights, `N` is a sum of weight lines; if moreover `H ⊄ C`, `N` is a sum of some of the
   `M_k = ⟨m_k, m_{5−k}⟩` (split case; in the non-split case the analogous 2-dimensional summands).
   Both hold for `H = N_C`.
2. An element `ρ ∈ N_C − C` lies in `C7` iff it is a reflection (eigenvalues `1, −1`); then it has
   a fixed vector in every `M_k`. (Split case: `ρ = [[0,a],[b,0]]` acts on each `M_k` as a swap with
   `ρ^2 = ab`, eigenvalues `±√(ab)`; eigenvalue 1 iff `ab = 1`. Non-split: `ρ^2` is the scalar
   `−det ρ`; same conclusion.)
3. The image of `G_K` meets `C` if some `g ∈ G_K` has `{2,3}`-part in the certificate set, `ρ(g)` a
   reflection outside `C` or an element of `C ∩ C7`, and `N ∩ ker(ρ(g) − 1) ≠ 0`. Under the hypotheses of
   (1) with `H ⊄ C`, the last condition holds for every reflection, by (2).

*Proof of (3).* `ρ(g)` has order prime to 7, so `A = ker(ρ(g) − 1) ⊕ (ρ(g) − 1)A` and, `N` being
`ρ(g)`-stable, `N = (N ∩ ker) ⊕ (N ∩ (ρ(g) − 1)A)`. So `N ⊄ (ρ(g) − 1)A` iff `N ∩ ker(ρ(g) − 1) ≠ 0`, and
then the coset `v_g + N` is not contained in `(ρ(g) − 1)A`. The pure translations `N × 1` lie in the
full image (Goursat, as in Prop. 7.5), so `g` can be corrected to an element of `C`. ∎

**Remark (the red team's counterexample; computed, `checks.json` C).** In the split normalizer `N_s(7)`
(order 72) let `H = ⟨diag(a, b) with (a/b)^3 = 1, [[0,1],[1,0]]⟩`, of order 36 (index 2) with
surjective determinant. On `H ∩ C` the weights of `m_1` and `m_4` coincide (`a^2b^{−1}` and `a^{−1}b^2`
differ by `(a/b)^3 = 1`), and the line `N = ⟨m_1 − m_4⟩` is `H`-stable, not a sum of `M_k`. The six
reflections of `H` are `[[0,b],[b^{−1},0]]`; for `b ∈ {1, 2, 4}` (`b^3 = 1`) they act on `N` by `−1`, so
`N ∩ ker(ρ − 1) = 0` and (3) does not apply to them; for `b ∈ {3, 5, 6}` (`b^3 = −1`) they fix `N`. So the
first version of (1) and (3), stated for every `H`, was false.

In the non-split case complex conjugation is a reflection outside `C` (elements of `C_ns` with
eigenvalues in `F_7` are scalars), but its `{2,3}`-part is an involution, never a 4-cycle; so a
coupling can obstruct. Here `H` is itself a `{2,3}`-group, and the Goursat common quotient of the
7-part and the `{2,3}`-part can be nonabelian. **Remaining** (gap 3, now with the weight condition):
the `j ∈ X_s^+(7)(Q) ∪ X_ns^+(7)(Q)` for which some root `w` passes the `{2,3}`-test but no element of
the joint image of `G_K` in `N_C(7) × Γ` (a group of order `72·165888` or `96·165888`) lies in
`{ρ ∈ C7 (a reflection outside C, or in C ∩ C7) with N ∩ ker(ρ − 1) ≠ 0} × C`. Proposition 7.6 reduces
this to the couplings only when `H ∩ C` separates the weights and `H ⊄ C` (in particular `H = N_C`,
`w` rational); for the proper subgroups `H` of index 2 or 4 the translation part `N` is one more
unknown and the condition depends on it. Deciding it is a subgroup search of the `jline2.g` type in
the product, with the subgroups `H` of index `≤ 4` and their stable subspaces `N`, and genera; not run
(estimated well beyond this card's budget). Proper subgroups of `N_C` as mod-7 images over `Q` remain
outside this scope as in C1381.

If closed: Consequence (a) loses `X_s^+(7)` and `X_ns^+(7)`.

### 7.4 Astra's regulator-prime route (assessment only; not carried out)

Idea: replace the coefficient prime 7 by a large prime `ℓ`, where the mod-`ℓ` image of a non-CM
`E/Q` is surjective outside finitely many `j` for each fixed large `ℓ` (all maximal nonsurjective
level-`ℓ` curves then have genus `≥ 2`), so gaps 2 and 3 disappear.

Step 1 (nonvanishing for `ℓ ≫ 0`). The relative cycle `Π Σ a_i h_{i*}[S]` has coefficients in
`Z[1/30]`, not `Z`: `Π` carries `1/120 = 1/(2^3·3·5)` and `a_i = ±1/2`. Let
`η ∈ H^1(U(C), T_{Z[1/30]})` be its Betti class (the integral class of the normal function, with
`T_{Z[1/30]}` the `Z[1/30]`-local system `Π R^5 g_*Z[1/30](3)`). `H^1(U(C), T_{Z[1/30]})` is a finitely
generated `Z[1/30]`-module with no 7-torsion (`H^0(U(C), T/7) = 0`, Lemma 3.3). Given the comparison
`η mod 7 = c_geom` (obligation (1) below, needed at 7 as well as at `ℓ`), if `η` were torsion, of
order prime to 7, it would be divisible by 7, hence zero mod 7, contradicting `c_geom ≠ 0`; so `η` has
infinite order, and its reduction mod `ℓ` is nonzero for all but finitely many `ℓ ∤ 30`. The
supervisor's check is correct modulo that comparison. Missing: the comparison "étale class mod `ℓ` =
`η` mod `ℓ`" for every `ℓ ∤ 30`, including `ℓ = 7` (the relative cycle class of Lemma 2.1 with
`Z_ℓ` or `Λ` coefficients against the Betti class of the same relative cycle; standard, but not
written).

Where the certificate machinery uses the prime 7:

| Place                                                    | Dependence on 7                            | At a prime `ℓ`                                        |
|----------------------------------------------------------|--------------------------------------------|-------------------------------------------------------|
| projector `Π` (eq:projector)                             | `1/120` a unit                             | any `ℓ > 5`                                           |
| lem:torsion, `dim K_L[7] ≤ 6`                            | rank of `Sym^5`, not 7                     | `dim ≤ 6` for every `ℓ`                               |
| lem:integral-amplification (`r > 6` characters `±1`)      | `±1` distinct mod 7                        | any odd `ℓ`                                           |
| lem:local-h1, lem:frobenius-criterion, lem:return        | `p ≠ 7`                                    | `p ≠ ℓ`                                               |
| condition (T), `j = 1728` clause (C1381 Theorem A)       | `−1` a non-square mod 7                    | needs `ℓ ≡ 3 mod 4`, else keep (T) as a separate condition |
| `C7` meets every determinant class (Theorem B)            | primitive cube roots in `F_7`              | verbatim: `ℓ ≡ 1 mod 3` (or `ℓ ≡ 1 mod 5`); coset form below: `ℓ − 1` not 6-smooth suffices |
| `V` irreducible, Sah, perfectness (Theorems B, 3.4)       | `5 < 7`                                    | `ℓ > 5`                                               |
| lem:fano-W over `F_7`                                     | `|A_5|` a unit                             | `ℓ ∤ 60`                                              |
| Appendix C (certificates at 23, 47; `c ≠ 0`)              | computed mod 7 only                        | replaced by Step 1; no explicit certificate at `ℓ`    |
| def:certificate (4), thm:certificate                      | stated mod 7                               | must be restated and re-proved mod `ℓ`                |
| genus bounds of §5, §7.1                                  | `7^6`, local fractions                     | improve with `ℓ`                                      |

The congruence (red-team item N4, checked against C1381 Theorem B as stated in report §4 and used
in repairs §4). Theorem B's proof: by Goursat the image of `G_K` is a fibre product of its `ℓ`-part
and its `{2,3}`-part over a common quotient `Q`; `A ⋊ SL_2` is perfect, so it lies in the kernel of the
`ℓ`-part's map to `Q`, and over each element `γ` of the `{2,3}`-part the `ℓ`-part contains every affine
element whose determinant lies in a coset `d D_0` of the determinant image `D_0` of that kernel; step 4
then needs an element of `C_ℓ` with determinant in `d D_0`. The table's row asks for every single
determinant, which needs a primitive cube or fifth root of unity for determinant 1 (eigenvalues
`α, α^{−1}` with some `α^{5−2i} = 1`). The coset form needs less: `Q` is a quotient of the `{2,3}`-group
`Γ` and of the cyclic determinant image `D_K` (index `≤ 4` in `F_ℓ^×`, a power of 2), so `D_0` contains
the prime-to-6 part of `D_K`, which is that of `F_ℓ^×`. If `ℓ − 1` is not 6-smooth, `D_0 ≠ 1` and every
coset `d D_0` contains some `d' ≠ 1`; the element `diag(1, d')` (eigenvalues `1 ≠ d'`, weight
`α^{3−i}β^{i−2} = α = 1` at `i = 2`) with a translation outside `(ρ − 1)A` is in `C_ℓ` (`N = A` by step 1
of Theorem B). For `ℓ ≡ 3 mod 4`: if `ℓ ≡ 1 mod 3` a primitive cube root exists and the row holds as
stated; if `ℓ ≡ 2 mod 3`, then `ℓ − 1 = 2m` with `m` odd and prime to 3, so `ℓ − 1` is 6-smooth only for
`ℓ = 3`. Conclusion: **`ℓ ≡ 3 mod 4`, `ℓ ≥ 7` suffices** for Theorem B's step 4 and for the `j = 1728`
clause of (T); the red team's claim is confirmed, with the proviso that step 4 of Theorem B is used
in its coset form (the statement of Theorem B is unchanged, its proof uses one more line).
`ℓ ≡ 7 mod 12` is the sub-case in which the table's row holds verbatim. Infinitely many such `ℓ`
exist; choose one beyond the finitely many where `η` is divisible and beyond the genus thresholds.

Verdict: **viable**, with the obligations below and one loss. Obligations for a follow-on card:
1. the Betti–étale comparison for the relative class, with `Z[1/30]` coefficients, at 7 (to identify
   `η mod 7` with `c_geom`) and at `ℓ`;
2. restating def:certificate and re-proving thm:certificate at `ℓ` (the paper proves it at 7 only),
   with Theorem A and condition (T) at `ℓ`;
3. Theorem B at `ℓ` in the coset form above, and the monodromy of §3 at `ℓ` (Lemma 3.2's proof is
   independent of the prime; Lemma 3.3 needs `ℓ > 5`; Theorem 3.4 needs `c_ℓ ≠ 0`, which is Step 1);
4. the curve-of-sections bounds at `ℓ` (Theorem 5.2 and C1381 repairs §1 for the transitive case) and
   gap 1 at `ℓ` (Proposition 7.3 or Lemma 7.7 with `V = Sym^5 F_ℓ^2`), and the local data of `T_ℓ`;
5. the level-`ℓ` input that nonsurjective mod-`ℓ` images occur for finitely many `j` at the chosen `ℓ`:
   every maximal proper subgroup with surjective determinant (Borel, normalizers of split and
   non-split Cartans, exceptional) must give a curve of genus `≥ 2`, or one with finitely many
   rational points by another argument. Small primes fail this: for instance `X_ns^+(11)` is an
   elliptic curve of positive rank (standard; not verified here), so `ℓ = 11` is excluded even though
   `11 ≡ 3 mod 4`. The threshold and the genus formulas must be cited exactly;
6. the level-3 inputs (`jline2.g` avoider classification, the `{2,3}`-part `Γ`) do not change with `ℓ`;
   only the coupling statements of Goursat must be rechecked with `F_ℓ^×` in place of `F_7^×`.
A targeted search of the paper for further mod-7 dependence (red team, cycles, machinery,
certificates) found no missing row; it was not a full read. Loss: `ℓ` is not effective (it depends on
the divisibility of `η`), so no explicit certificate prime is produced, unlike the 7-adic route with
23. With gap 1 closed here, the route would give the cofinite statement: all but finitely many
rational `j`.

## 8. What Theorem C becomes

**Theorem C' (proved, modulo the imports of §6 and C1381's computed `j`-line classification, whose
avoider genera are tabulated in §7.1).**
There is a finite set `Σ' ⊂ Q`, not effective, such that every `E/Q` without complex multiplication,
with `j(E) ∉ Σ'` and surjective mod-7 representation, is reached by the own-parameter, depth-0 route:
some root `w` of `(X+27)(X+3)^3 − jX` and a positive density of primes `p` with a degree-one place
`v | p` of `Q(w)` give certificates `(p, w mod v)`; hence `Π Griff^3(E'^5_k)_Q` is
infinite-dimensional for `k = Q̄, C` and every `E'` with `j(E') = j(E)`.

`Σ'` is `Σ` of C1381 repairs §3.1, with `Σ_3 = {1792}` (Corollary 1.3) and `Σ_7` enlarged by the
`j`-images of rational points of all eight avoider curves (genera 99 to 2965, §7.1 table) and of the
`Q`-rational components of `Sec_Y` for both pair covers (§7.1). By Corollary 7.8 the last part can
be replaced by the finite set `J_3({w : [Q(w):Q] ≤ 2, b_w = 0})`; either choice gives a finite `Σ'`.

**Consequence (a') (proved).** The non-CM rational `j` not reached lie in a finite set together with
`j(X_0(7)(Q)) ∪ j(X_s^+(7)(Q)) ∪ j(X_ns^+(7)(Q))`. Gaps 2 and 3 would remove the last three; the
regulator-prime route (§7.4) would remove all three at once.

The torsor inputs of Theorem C (C1381 repairs §3.2, "C1377 torsor" and "companion's edge-map
construction") are now: proved here (Theorems 2.2, 3.4, 5.1, 5.2, Propositions 1.4, 4.1), with
self-imports app:fano, lem:integral-model (one paragraph of its proof), lem:transport,
lem:fano-projector, cor:loc23; no companion import remains.

## 9. Bundle

Directory `notes/C1383/bundle/`. Replay from the repository root:
`nix shell nixpkgs#python3 nixpkgs#pari -c bash notes/C1383/bundle/replay.sh` (about ten seconds;
PARI/GP 2.17.3). The default run also checks the pinned sha256 of C1381's `jline2.out`. Optional
routes: `ERGODIS_RLIB=<libergodis.rlib>` inside `nix develop ~/src/ergodis/nix` rebuilds `tuples.rs`
against Ergodis; `SINGULAR=<Singular 4.4.1>` replays C1377's `pencil.py | Singular` against
`pencil.out` (read only); `GAP=<gap>` replays C1381's `jline2.g` against `jline2.out` (read only,
about 2 minutes). The first version's full replay with the Ergodis and Singular routes passed on
2026-12-06 (Python 3 standard library, rustc 1.95.0, Ergodis at `471fbc20`; Singular 4.4.1 from
nixpkgs); `tuples.rs` and `tuples.out` are unchanged since. After the red-team repairs the default run
and the `GAP` route (GAP 4.15.1 from nixpkgs, about 2m15s in total) passed on 2026-12-06. `SHA256SUMS` lists every bundle
file; all are git-tracked and none is ignored.

| File          | Role                                                                                       |
|---------------|--------------------------------------------------------------------------------------------|
| `model.py`    | K1 discriminant identity, K2 vanishing orders and Kodaira types, K3 untwisted model at 5, K4 `J_3` facts, K5 `μ` and cubic identities (computed); C1 the `ρ_s` identity at 40 points (checked; superseded by `identities.gp` I4) |
| `model.json`  | its output                                                                                 |
| `tuples.py`   | enumeration of monodromy tuples in `SL_2(F_7)`; generation check                           |
| `tuples.rs`   | Ergodis route to the same output (orbit compiler on `SL_2(F_7)`)                            |
| `tuples.out`  | common output of both routes                                                               |
| `gap1.py`     | level-3 permutation data, genera, kernels on `Sym^5`, the RH sum of Prop. 7.3; G4 the fibre over `j_5` |
| `gap1.json`   | its output                                                                                 |
| `identities.gp` | PARI: I0–I8, the `ρ_s` identity, `α`, constant term `−α`, K1, `μ`, `j(R_t) = J_3(t)` as identities in `Q(s)[v]` (computed) |
| `identities.out` | its output                                                                              |
| `checks.py`   | T: Lemma 3.2 with the true classes (336 tuples); H: group facts and arithmetic of Lemma 7.7; C: the Prop. 7.6 counterexample and weight separation |
| `checks.json` | its output                                                                                 |
| `replay.sh`   | replay script                                                                              |

Tool choice. Ergodis first: the generation check of Lemma 3.2 runs through
`group_action::compile_permutation_orbits` (orbit of the identity under left multiplication).
Native Ergodis expresses permutation orbits but not polynomial identities over `Q(s)` or valuations
of polynomials, so `model.py` is plain Python with exact rationals; Ergodis-Evolve was not tried for
these (they are a few lines of exact arithmetic with no search). The symbolic identities of
`identities.gp` need rational-function arithmetic in two variables, which Ergodis does not provide,
so they use PARI/GP. `checks.py` is plain Python: its group computations are small enumerations in
`GL_2(F_7)` and 6×6 matrices over `F_7`, whose orbit part Ergodis could express but whose linear
algebra it could not; one script keeps them together. GAP and Singular appear only through the
read-only replays of C1381's and C1377's committed computations.

Trust boundary. Computed: K1–K5, I0–I8, the tuple counts and generation, the level-3 data, the
points over `j_5` and the exact RH sum, the finite group facts of `checks.json` H and C. Checked only:
C1 (superseded by I4), the triangle-signature list to period 100 and the Castelnuovo–Severi grid (both
proved by hand). Proved by hand: everything labelled proved. Imported: §6. From C1381 (computed
there, pinned and replayed here): the avoider genera of `jline2.out`. Not done: the follow-on items
named in §7.2–7.4.

## 10. ej + tt closeout and mystery ledger

ej (cheap upgrades taken):
- Admissibility collapses to `t ∉ {0, ∞, 5, −27, 1, −3}` (Corollary 1.3), shrinking `Σ_3` to `{1792}`
  and removing "separable" and "incidence open nonempty" from the definition in characteristic 0.
  Worth a remark in a later paper card (not edited here).
- The linear monodromy proof needs only the local types and the product relation (Lemma 3.2), not
  the projective monodromy of `X_0(3)` nor the companion's mod-7 image of 176c2.
- The commutator route gives geometric irreducibility of `Sec_Y` (Lemma 7.2(3)); the same commutator
  at `j_5` applies to the four-coordinate `Sec` of Theorem 5.2 (three of its four coordinates are in
  `U` at a point of `J_3^{−1}(j_5)` other than 5), giving `W = A^4` and `Sec` geometrically
  irreducible of degree `7^24`, which answers C1377's open question on the relations
  among the four classes over one `j`: there are none geometrically. (Proved by the same two-line
  computation; recorded here, not used.)

tt (what Terence Tao would ask):
- Effectivity: every finiteness here is Faltings, ineffective. The genera (`≥ 11182`, `≥ 100836`)
  are huge; Chabauty is hopeless at this size, so an effective version must come from elsewhere
  (e.g. local obstructions at a fixed prime).
- Uniformity in `K`: Theorem 5.1 is per number field, but Corollary 7.8 is uniform over all
  quadratic fields at once (gonality, not genus). Gap 1's method generalizes to any fixed degree
  of `w` over a genus-0 or genus-1 base, which is the mechanism behind every case here.
- The regulator-prime route converts three open modular families into a finite set at the cost of
  effectivity; it is the natural path to a cofinite theorem.

Mystery ledger:
- **Settled:** why the mod-7 linear image is everything without global information: the Borel
  obstruction at `t = −27` (eigenvalues `3, 5`, never `−1`) forces it.
- **Settled:** relations among the four classes over one `j` (C1377 open item): none geometrically
  (ej above).
- **Settled:** whether the classification covers split-Cartan level-3 structures: yes (§7.1).
- **Open:** the residues `k` of `c` at the cusps `t = 0, ∞` (C1377). Gate: a local computation of
  the normal function at the Segre member (`θ = 0`) and at `θ = −6`; it fixes `g(T)` exactly and does
  not affect any theorem here.
- **Open:** gap 2, the cases where the Borel image has no scalar (twists with a rational 7-torsion
  point), and the abelian coupling condition; owner: a follow-on card (curve of sections over
  `X_0(7)` plus a level-63 character analysis).
- **Open:** gap 3, the nonabelian Goursat couplings with `N_C(7)`, and (after the red team) the
  proper subgroups `H` of `N_C` of index 2 or 4 whose Cartan part does not separate the six weights,
  where the translation part `N` can be a line on which some reflections act by `−1`; owner: a
  follow-on GAP search in `N_C(7) × Γ` including the stable subspaces `N`, or the regulator-prime
  route.
- **Settled (after the red team):** Astra's gonality lemma holds (Lemma 7.7): the iterated
  Castelnuovo–Severi bound stays at `([F:k(f)] − 1)^2`, and the constant 12 holds for
  `F_7^6 ⋊ SL_2(F_7)`. It gives `gon(T) ≥ 6` and finiteness of `b_w = 0` over all quadratic `w`
  (Corollary 7.8), but not quartic `w`.
- **Open:** whether `gon(T)` reaches 9 (enough for quartic `w`, hence for the transitive and Borel
  cases without the curve of sections). Gate: a better constant than 12 or a direct lower bound for
  the gonality of `T`; not attempted.

## 11. Changes after red team

Red team: `notes/C1383/redteam-fable.md` (fresh Fable sub-agent, on `cd99ec07f`). Each item and where
it is fixed:

| Item | Resolution                                                                                                   | Where                    |
|------|--------------------------------------------------------------------------------------------------------------|--------------------------|
| B1   | genera of all eight avoiders from C1381 `jline2.out` (99 to 2965; split-Cartan rows 2965, 257, 892), what the genus measures, geometric connectedness; `jline2.out` hash pinned and `jline2.g` replayed (`GAP` route) | §7.1 table, §9           |
| B2   | Lemma 2.1 repaired by the red team's second route: `c_B` is `e_5` of the `gr^1` image of `Π_B x` (2.1); only `e_6 = 0` and `e_5^2 = e_5` on stalks are used, no idempotency of `Π_B` on `Rg_*Λ`, no condition on `B`; Fact (C) on composition of correspondences stated and used only over fields | §2.1                     |
| B3   | rejection withdrawn; Lemma 7.7 (affine monodromy gonality bound) with the iterated Castelnuovo–Severi bound, the `N = 1` or `N ⊇ V` dichotomy, rank `≥ 3` (`≥ 4` if `p = 3`), the signature analysis giving 12, `gon(T) ≥ 6`; Corollary 7.8 (Faltings–Frey): `b_w ≠ 0` for all but finitely many `w` of degree `≤ 2`; kept as the second route after Prop. 7.3 | §7.1, §6, §10            |
| B4   | Prop. 7.6 restated: (1) needs `H ∩ C` to separate the weights (and `H ⊄ C` for the `M_k` form), (3) needs `N ∩ ker(ρ(g) − 1) ≠ 0`, with proof; counterexample as a remark (`checks.json` C); gap 3 restated with the weight condition | §7.3, §0, §10            |
| N1   | §7.2 (iii): counting replaced by the commutator at `j_5` and transitivity on the sheets                     | §7.2                     |
| N2   | degrees stated exactly: `7^12` (Lemma 7.2(3)), `7^24` (§10)                                                   | §7.1, §10                |
| N3   | coefficients `Z[1/30]`; the comparison is needed at 7 as well as at `ℓ`                                      | §7.4 Step 1, obligation 1 |
| N4   | checked against C1381 Theorem B (report §4, repairs §4): `ℓ ≡ 3 mod 4`, `ℓ ≥ 7` suffices, using step 4 of Theorem B's proof in coset form; `ℓ ≡ 7 mod 12` is the verbatim sub-case | §7.4                     |
| N5   | obligations completed (six items), including Theorem B, curve-of-sections bounds and gap 1 at `ℓ`, and the low-genus exclusions such as `X_ns^+(11)` | §7.4                     |
| N6   | `identities.gp` (PARI): the `ρ_s` identity and constant term `−α` as identities in `Q(s)[v]`; Lemmas 1.1, 1.2 cite it | §1.2, §9                 |
| N7   | `tuples.py` superset documented; true classes give 336 tuples, all generating (`checks.json` T)              | §3.2                     |
| N8   | `gap1.py` cites Lemma 4.2; the three points over `j_5` derived in code (`gap1.json` G4)                       | §7.1, bundle             |
| N9   | BLR unified to §1.2 Prop. 8 (p. 15), the paper's citation; both it and §1.4 Prop. 2 read on the page image and correct for the use | §1.3, §6                 |
| N10  | note that the discarded swap points only weaken the lower bound                                              | §7.1 after Prop. 7.3     |

Not changed: items 1–5 and Lemmas 7.1–7.2, Prop. 7.3, Cor. 7.4, Prop. 7.5, which the red team found
correct. Theorem C′ and Consequence (a′) are unchanged in statement; their support now includes the
§7.1 genus table.

## Errata (repair check, 2026-12-06)

- §7.4, congruence paragraph: D_K has index ≤ 4 in F_ℓ^×, 6-smooth (index 3 occurs for cubic w), not "a power of 2"; the conclusion is unchanged.
- Fact (C): lem:transport gives compatibility of the cycle class with correspondences, not the composition law; the law is standard (projection formula and base change) and needs a one-line proof or direct reference in the paper.
- Stichtenoth theorem number (§6) to confirm before print.
