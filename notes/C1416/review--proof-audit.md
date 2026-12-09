# C1416 proof audit of the Sym7 follow-up memo

Target: `notes/C1416/intake/followup/FOLLOWUP.md` (with `CLAIMS.md`). Independent referee
read of the theoretical derivations only; the numerical tables are being replayed by a
separate worker and are not certified here.

Scratch scripts and outputs (not evidence of record; rerun to reproduce):
`/tmp/claude-1000/s/937732894361/scratchpad/review/check1.py` (SymPy: discriminant, j, 3-division
point, Vélu identity, D mod 11, Hodge vectors for all odd m below 40, the redesigned branch
residues, the Newton coefficients at 11) and
`/tmp/claude-1000/s/937732894361/scratchpad/review/check_mw.py` (m=1 Mordell–Weil reality test).
SymPy was used because these are one-off symbolic identities; all runs were pinned off cores 3/15.

Import check. `papers/sym5-fano-family/sym5_fano_family.tex:274` and
`papers/sym5-griffiths-tower/imported-geometry.tex:45` give
`R_t: y^2 = x^3 - 27 d^2 (t+3)(t+27) x + 54 d^3 (t+27)(t^2+18t-27)`, `d = t-5`; the all-depth
paper uses `w = -729/11` and the transport class `prod a(t_j) b(t_{j+1})` with a factor `(t-5)`
in each of `a`, `b`. So `S_t`, the branch `a=5` and the root match. The witness primes do
**not** fully match: the all-depth paper uses 17, 43, 107 **and 7057, 479533** (see F).

---

## A. §1 elliptic surface, dim M_m, Deligne degrees, Hodge numbers

**Verdict: CORRECT.**

1. Surface data, recomputed symbolically: `disc(S_t) = 2^12 3^12 t (t+27)^2`,
   `j = (t+3)^3 (t+27)/t`. Untwisted `S_t` has `I_1, II, I_3^*` (0, -27, ∞); the twist by
   `t-a` turns ∞ into `I_3` and creates `I_0^*` at `a`. Euler numbers 1+3+2+6 = 12: rational
   elliptic surface, `deg ω = 1`. Correct.
2. `dim M_m = 2m`: `χ(P^1, j_*L) = (2-4)(m+1) + 2` (one invariant line at each cusp, none at
   `II` since `ζ_6^{2p-m} ≠ 1` for odd `m`, none at `I_0^*`), and `H^0 = H^2 = 0`. Correct.
3. Hodge formula, derived independently. With `V^0` the Deligne lattice with residues in
   `[0,1)`, `j_*L ≃ [V^0 → Ω^1(log D) ⊗ V^0]'`, where the prime restricts the residue at each
   puncture to `⊕_{α∈(0,1)} gr^α ⊕ N·gr^0`. With Schmid/Saito's filtration this is a strict
   filtered complex, so `h^p(H^1) = -χ(Gr_F^p)`:

   `h^p = δ^{p-1} - δ^p + h^{p-1}(V)(#D - 1) - h^p(V) - Σ_x dim Gr_F^{p-1} coker(N_x | ψ_{x,1})`.

   This is term-for-term Dettweiler–Sabbah (2.3.3*) (arXiv:1209.4185v4, text lines 1652–1665
   of the cached extraction; `δ^p = deg gr_F^p V^0`, residues in `[0,1)` at line 1586–1589):
   for finite `x`, `h^{p-1} - dim Gr^{p-1}coker N = ν^{p-1}_{x,≠1} + μ^p_{x,1}`, and at ∞ only
   `-ν^{p-1}_{∞,1,prim}` remains. At a cusp `Sym^m` is one Jordan block and `coker N` is
   `Gr^W_{2m}`, of type `(m,m)`, so the correction occurs only at `p-1 = m`. Hence
   `h^{p,m+1-p} = 2 + d_{p-1} - d_p` (1 ≤ p ≤ m), `h^{0,m+1} = -1 - d_0`, `h^{m+1,0} = d_m + 1`.
   The memo's statement of the cusp condition is right.
4. Degrees, derived independently. In the `(-1,0]` lattice `F^1 = ω` (deg 1, generator
   `dx/y ~ z^{-1/6}` at `II`, `z^{-1/2}` at `I_0^*`) and `Gr^0` has degree 1 with exponents
   `-5/6`, `-1/2`. So `Gr^p Sym^m` has local exponents `-(5m-4p)/6`, `-m/2`, and moving to
   `[0,1)` gives `d_p = m - ⌈(5m-4p)/6⌉ - ⌈m/2⌉ = -m + ⌊m/2⌋ + ⌊(m+4p)/6⌋`. Identical to the
   memo. The `[0,1)` vs `(-1,0]` choice is the right one for this complex (no negative-integer
   residue eigenvalues); with `(-1,0]` one would have to use the dual form of the formula.
5. Convention anchors: (i) `m=1` gives `(0,2,0)`: `p_g = 0` and MW rank `10 - 8 = 2` for the
   trivial lattice `A_2 ⊕ D_4`. (ii) Independent edge count: `h^{m+1,0}` equals the number of
   L2 holomorphic sections of `ω^m ⊗ K`, i.e. `h^0(O(m - 2 - o_II - o_{I0*}))` with
   `o_II = ⌊m/6 - 1⌋ + 1`, `o_{I0*} = ⌊m/2 - 1⌋ + 1`; agrees with `d_m + 1` for every odd
   `m < 40` (script). (iii) For a modular surface with only `I_n` fibres the same formula gives
   interior Hodge numbers `#D - 2 - 2 deg ω = 0` (Beauville surfaces), as Eichler–Shimura demands.
6. `m=7`: `d = (-3,-3,-2,-1,-1,0,1,1)`, Hodge vector `(2,2,1,1,2,1,1,2,2)`, sum 14. Confirmed.
   `m=5`: `(2,1,1,2,1,1,2)`. `h^{k,k} = 2` for all odd `m` because `3m-2` and `3m+2` have the
   same floor mod 6. Confirmed; also sum, symmetry, non-negativity for odd `m < 40`.

Hypotheses actually used: `a ∉ {0,-27,∞}`, `m` odd. Nothing about rationality of `a`.

## B. §1.3 real-involution trace

**Verdict: CORRECT** (the cited "constructible fixed-point trace" should be replaced by the
elementary proof below; no general Lefschetz theorem is needed).

1. Repaired proof of the trace formula. `0 → j_!L → j_*L → ⊕_x (j_*L)_x → 0` is
   `c`-equivariant. `U(C) = U(R) ⊔ (U^+ ⊔ U^-)` with `c` swapping `U^±`, so the trace on
   `H_c^*(U(C) \ U(R), L)` is 0. `H_c^*(U(R), L) = ⊕_arcs H_c^1(arc, L) ≅ ⊕ L_t`, with trace
   `tr(c | Sym^m H^1(E_t)) = Σ_i (+1)^i (-1)^{m-i} = 0` for odd `m` (`c` has eigenvalues ±1 on
   `H^1` of any real elliptic curve). Conjugate pairs of punctures are swapped. Hence
   `-tr(c | M_m) = Σ_{x real} tr(c | (j_*L)_x)`, using `H^0 = H^2 = 0`.
2. Cusp stalks: `(j_*V)_x = H^1(E_x) = H^1(dual graph)` equivariantly (local invariant cycles,
   both rank one); `c = +1` for split, `-1` for nonsplit (the n-gon is fixed resp. reflected);
   on `Sym^m` the invariant line is `e^m`, sign `ε^m = ε`.
3. Squareclasses recomputed: at `t=0`, `S_0: y^2 = (x+27)^2(x-54)`, tangent slope² `-81`;
   after the twist by `d = -a` the double root is `27a` and slope² is `81a`. At ∞ the model
   `x/t^2, y/t^3` is an isomorphism over `R(t)` and gives `(X-3)^2(X+6)`, slope² 9. So
   `tr(c | M_m) = -1 - sgn(a)`. Confirmed.
4. `c` is C-linear and swaps `H^{p,q}`, `H^{q,p}`, so `tr(c|M_m) = tr(c|H^{k,k})`. With
   `h^{k,k} = 2` (this is where A is essential): `a>0` gives `c = -1` on `H^{k,k}`, `a<0` gives
   one `+` and one `-`.
5. Cycle sign: `F_∞` acts by `(-1)^n` on `H_B(Z(n))` (Deligne, *Valeurs de fonctions L*, §3.1),
   and cycle classes of cycles defined over R are `F_∞`-fixed in `H^{2k}(k)`; so `c z = (-1)^k z`
   untwisted. For `m ≡ 3 (mod 4)`, `k` even, need `+1`. The conclusion "for `a>0`, `m≡3 mod 4`
   the middle Hodge piece has no admissible direction" is valid.
6. Independent test of the sign bookkeeping at `m=1`: `M_1 = MW ⊗ Q`, and `c^* = -σ` on classes
   of sections. The six sections `x=(t-a)u, y=(t-a)^2 v` with `u,v` linear have `u_1` a root of a
   cubic and `v_1^2 = (u_1-3)^2(u_1+6)`. For `a = 1, 5` all three roots are real and `> -6`
   (all six sections real, `σ = id`, trace of `c` is `-2`); for `a = -1, -5` there is one real
   root `< -6` (a section with `σP = -P`) and a conjugate pair (so `σ` is a reflection, trace
   0). Matches `-1 - sgn(a)`. Caveat: this assumes those six sections span `MW ⊗ Q`, which is
   the expected hexagon of minimal vectors but was not proved.

Hypotheses: `a` real, `a ∉ {0,-27}`; `m` odd; `H^0 = H^2 = 0`; `h^{k,k} = 2`.

## C. §2 spread cycle to a class in M_m; Hochschild–Serre; integral consequence

**Verdict: CORRECT WITH GAP** (gaps are expository; the scope statement does not overclaim and
in two places underclaims).

1. Leray/weights: with the Kuga–Sato projector (defined over `Q(t)`, commutes with `c`), the
   projected class lies in `H^1(U', Sym^m V)(k)`, is a weight-0 Hodge class, hence lies in
   `W_{m+1} = M_m`. Boundary weights `m+2` (new smooth punctures) and `2m+2` (cusps) are right.
2. Shrinking the base is unnecessary: the closure of the generic cycle is a cycle on the smooth
   family over all of `U`, so `U' = U`, and specialization at any `t_0 ∈ U(Q)` (in particular
   the root `w`) is the Gysin pullback. The memo's caveat about "a spread on which the detector
   is defined" is therefore automatically satisfied for the root; say so.
3. Hochschild–Serre: `H^0(U_{Q̄}, Sym^m V) = 0` gives
   `H^1(U_Q, Sym^m V_ℓ(k)) ≅ H^1(U_{Q̄}, ·)^{G_Q}`, so vanishing of the geometric class kills the
   arithmetic class and every specialized ℓ-adic Abel–Jacobi class on the `Sym^m` component.
   Correct. Integral version: torsion-freeness follows from `H^0(U_{Q̄}, Sym^m V ⊗ F_ℓ) = 0`
   (`-I` in the image, `ℓ` odd); "projector integral" needs `ℓ > m`. Correct as hedged.
4. Underclaim: the same vanishing gives, by
   `0 → Ext^1_MHS(Q, H^0(U,L(k))) → ANF(U) ⊗ Q → Hom_MHS(Q, H^1(U,L(k)))` and `H^0 = 0`, that the
   **complex** normal function is torsion, so the complex Abel–Jacobi image at every fibre is
   torsion. The memo states only the étale consequence.
5. What is and is not killed must be stated once precisely: for `K ⊂ R` (a real embedding under
   which `a > 0`), `m ≡ 3 mod 4`, every cycle on the `Sym^m` component of `(R_t^{(a)})^m` over
   `K(t)` has zero class in `M_m`, torsion normal function, and zero rational ℓ-adic AJ class
   at every `K`-specialization. It does not show such cycles are rationally trivial, and says
   nothing for cycles over `C(t)` or over totally imaginary `K`. The memo's scope paragraph is
   consistent with this.

## D. §3 the p = 11 self-correspondence

**Verdict: CORRECT WITH GAP** (theory right; one justification missing; evidential value
overstated).

1. Verified symbolically: `r = 3(t-5)(t+27)` is a root of the 3-division polynomial of `R_t`;
   Vélu `A' = A - 5·2(3r^2+A)`, `B' = B - 7(10r^3+6Ar+4B)` (matches the memo); `A' = D^2 A(b)`,
   `B' = D^3 B(b)` with `D = t^2(t-5)/(9(5t-729))` in characteristic 0; `D ≡ t^2 (mod 11)`
   because `5t - 729 ≡ 5(t-5)` and `45 ≡ 1`. `b` is the Fricke involution `t ↦ 729/t`; mod 11
   it fixes `-27` and `5 ≡ 27` and swaps 0, ∞.
2. `[3]` not `[-3]`: Vélu is normalized, the rescaling pulls `dx/y` back to `t·dx/y`, so the
   composite acts on `ω` by `t·b(t) = 729 ≡ 3`; `End = Z` generically (transcendental `j`), and
   `3 ≢ -3 (mod 11)`. Correct, and independent of the sign chosen for `√D` provided the same
   function `t` is used at `t` and `b(t)`.
3. `W^2 = 3^7`, similitude `3^7`, hence `W` self-adjoint and the `±27√3` eigenspaces orthogonal
   and nondegenerate. Dimension 7 each: 3 is a nonresidue mod 17, so over `Q_17` the minimal
   polynomial `X^2 - 3^7` is irreducible. Correct (independence of ℓ via rational traces).
4. Trace formula for `W F^d` (gap): the memo uses a naive Lefschetz count on
   `t^{q+1} = 729`. Justification to add: `b ∘ Frob_q` is the Frobenius of the twisted
   `F_q`-form of `U`, and `φ^*: b^*V → V` is an isomorphism of `Q_ℓ`-sheaves, so `(V, φ^*)` is a
   Weil sheaf on that form and Grothendieck's formula applies. Local terms `h_7(b_t, 3q)`, the
   exclusion of `t = ±27` (zero stalks) and of the swapped cusps are right.
   `C_t^2 = [3]Frob_{q^2}` (uses `φ` defined over `F_11`), `b_t^2 = 3(a_{t,q^2} + 2q)`, and the
   sign test `[b_t]C_t P = [3(q+1)]P` are right.
5. Reconstruction: `c_1` to `c_3` of the plus sector recomputed from the table by Newton and
   agree with the memo. Reciprocity form and "ε = -1 iff normalized det = +1 per sector" are
   right; conjugate sectors share ε. Cyclotomic bound `n ≤ 392` is right.
6. Overreach. An element of `SO(7)` always has eigenvalue 1. So once ε is fixed, the
   normalized eigenvalue `+1` in each sector is **forced**; the only information in the whole
   p = 11 computation about Tate classes is the single bit ε (the alternative being a double
   `-1`). Likewise at 7 the reported "+1 and -1, each simple" on the rank-14 orthogonal space
   is forced by `det = -1`. The memo's "useful second prime" is one bit, not a 2-dimensional
   coincidence. A genuine screen is a prime with normalized `det = +1` and no `W`: there a
   rational Tate line forces `(X-1)^2` (the 13-dimensional complement lies in `SO(13)`).

## E. §4 collision at 5

**Verdict: CORRECT WITH GAP** (topology correct; the conditional statement is correctly
conditional; the missing lemma looks provable by a standard route).

1. Mayer–Vietoris: the annulus has monodromy `-T` with no invariants or coinvariants, so
   `M_7 = H^1(D_1, j_*L) ⊕ H^1(D_2, j_*L)`, ranks `8 - 1 = 7` each; the outer summand is the
   parabolic cohomology of the twist-by-`t` family (`I_1^*, II, I_3`, rank 7). Correct.
2. Braid action recomputed with cocycles: gauge `δ(γ_a) = 0`, `x = δ(γ_0) ∈ im(T-1)`; after the
   full twist `δ'(γ_0) = (1-2T)x`, `δ'(γ_a) = 2x`; re-gauging by `v = -x` gives `x ↦ -Tx`. On
   `im(T-1)` this is one Jordan block `J(-1,7)`. Correct.
3. Conditional part: given the comparison, weights `5^1,…,5^7` on the unipotent chain, so only
   the main block can carry potential Tate vectors, at most one dimension. The character
   sieve: squareclasses `±1, ±2, ±3, ±6` split at 5 and 11 only for `1` and `-6` (checked), and
   the real obstruction removes `1`. Note the real place says more: `c = -1` on `H^{4,4}`
   forces the character to be odd, consistent with `-6`. Also note `P_main` has rank 7, so its
   normalized root of unity is again forced up to sign.
4. The lemma. A cleaner route than the proposed blow-up: `M_7(a)` is lisse on
   `Spec Z_5[[a]][1/a]` (punctures stay distinct, `Sym^7 V` is tame at all punctures in
   characteristic 5, so `H^1(j_*)` commutes with base change), hence tame along `a=0` by
   Abhyankar; pulling back along `a = 5` (a uniformizer) makes `I_5` act through the
   topological local monodromy, and the inertia invariants are the main block with its
   Frobenius. This is a sketch, not a proof; the memo is right to keep the sieve conditional.
   The `ℓ = 17` remark in the memo is not needed.

## F. §5 redesigned branch

**Verdict: CORRECT WITH GAP** (identities right; the witness transfer is incomplete relative
to the imported paper; one mischaracterisation; "passes three screens" carries almost no
information).

1. `(w-a)/(w-5) = κ^2`, so the root curve is the same over Q. `κ = 2236297/3305019`,
   `a = -367470340996483/10923150590361 < 0`, `a ≡ 5` mod `17^2, 43^2, 107^2`, mod 7 and mod 11,
   `a ≡ 2 (mod 5)`: all recomputed.
2. Twist bookkeeping: with the paper's `Δ_v = prod a(t_j) b(t_{j+1})`, replacing 5 by `a`
   changes only the `(t_j - 5)` factors; old/new ratio is
   `(w-a)(t_n-a)/((w-5)(t_n-5))` mod squares, and `v(t_n - a) = v(t_n - 5)` whenever
   `v(t_n - 5) ≤ 1 < 2 ≤ v(a-5)`. Since the paper's states `A_p(n)` are taken mod `p^2`, the
   status-one/absent pattern at 17, 43, 107 is literally unchanged. Correct.
3. Gap: the all-depth paper also uses **7057 and 479533** (the triangular witnesses for its
   pair theorem). The new branch has `a ≡ 624 (mod 7057)`, `a ≡ 22034 (mod 479533)`, so those
   witnesses do not transfer; only the part of the argument using 17, 43, 107 does. Also
   `a ≡ 7 (mod 23)`, so the original 7-adic detector at `p = 23` sees a different reduced
   family. Either add congruences at those primes or state the loss.
4. The `t/w` alternative: the conclusion (inertia at 11 acts by `-1`, no Q-rational Tate
   class) is right, but "also changes the cusp signs" is wrong. Twisting by `t` turns
   `I_1, I_3` into `I_1^*, I_3^*` (a K3 surface, Euler number 24), removes both cusp invariant
   lines, and gives `dim M_7 = 16` with different Hodge numbers. It is a different motive, not
   a sign change.
5. "Passes three finite-prime screens": at 5 and 7 the factor `(X-1)(X+1)` is forced by
   `det = -1`, and at 11 the redesigned family is the original one (`a ≡ 5`), where the `+1`
   is forced up to the bit ε. No screen so far tests the redesigned branch. First real test: a
   good prime with `a ≢ 5` and normalized `det = +1`.

## G. Overall: what is publishable

**Verdict: no standalone result; one clean proposition suitable as a section of a Sym7 paper.**

1. Standard: the `F_∞` sign condition on Hodge/cycle classes is classical. Deligne, *Valeurs
   de fonctions L et périodes d'intégrales* (1979), §3.1: `F_∞` acts as `(-1)^n` on
   `H_B(Z(n))` (confirmed in the text of the English translation), with `F_∞` on `H^{pp}`
   entering the definition of critical values (§1). In real algebraic geometry the same fact
   is the `G`-equivariant cycle class in `H^{2k}_G(X(C), Z(k))`, `Z(k) = (√-1)^k Z`
   (Krasnov, van Hamel; Benoist–Wittenberg, arXiv:1801.00872, Introduction, confirmed). The
   parabolic Hodge-number formula is Dettweiler–Sabbah Prop. 2.3.3 (equivalently Zucker's L2
   complex).
2. Family-specific and correct: the Hodge vector, `tr(F_∞ | M_m) = -1 - sgn(a)`, the resulting
   no-go for cycles over real fields when `a > 0`, `m ≡ 3 mod 4` (with the torsion normal
   function strengthening of C.4), and the Fricke correspondence trick at 11. This is a
   useful negative lemma and a search-design principle, at the level of a proposition plus a
   remark. The general lemma of H is neat but an exercise.
3. Not results: the `Q(√-6)` sieve (conditional), the redesigned branch (a candidate with no
   discriminating test passed), all Frobenius polynomials (data).

## H. Generalization of §1.3 to arbitrary real elliptic surfaces

**Verdict: CORRECT WITH GAP** (true as proposed, but the reason additive fibres contribute 0
is not "zero stalk" in general, and the hypotheses need stating).

Lemma. Let `f: X → B` be an elliptic surface over R with nonconstant `j`, `B` a smooth
projective real curve, `m` odd, `L = Sym^m R^1 f_* Q`. Then

`tr(F_∞ | H^1(B(C), j_*L)) = - Σ_{v ∈ B(R) multiplicative} ε_v`, `ε_v = +1` split, `-1` nonsplit.

1. `H^0 = H^2 = 0`: nonconstant `j` makes the geometric monodromy of finite index in
   `SL_2(Z)`, hence Zariski dense, so `Sym^m` is irreducible and nontrivial; `H^2` is dual to
   coinvariants. This needs only nonconstant `j`. For isotrivial families it can fail and the
   formula acquires `H^0`, `H^2` terms.
2. Proof as in B.1 (works for any `B`; `B(R)` may be empty or several circles).
3. Additive fibres. `I_n^*`, `II`, `II^*`, `III`, `III^*` have no invariants in odd `Sym^m`.
   **`IV` and `IV^*` do**: eigenvalues `ω^{±1}`, and `e_1^p e_2^{m-p}` is invariant when
   `2p ≡ m (mod 3)` (e.g. `m = 3`, `p = 0, 3`). Their contribution is still 0: at a real
   puncture `c γ c^{-1} = γ^{-1}`, so `c` swaps the two eigenlines and sends
   `e_1^p e_2^{m-p}` to a multiple of `e_1^{m-p} e_2^p`, a different basis vector for odd `m`.
   So the statement stands but the proof must include this case.
4. The lemma is twist-sensitive (a real quadratic twist flips every `ε_v`), as it must be.
5. Criterion: a class of a real algebraic cycle in `M_m` lies in the `(-1)^k`-eigenspace of
   `F_∞` on `H^{k,k}`, `k = (m+1)/2`. The trace alone decides only when it is extremal:
   `tr = -h^{k,k}` kills `m ≡ 3 mod 4`, `tr = +h^{k,k}` kills `m ≡ 1 mod 4`. Otherwise both
   eigenspaces are nonzero and nothing follows. `h^{k,k}` must be computed per family
   (Prop. 2.3.3).
6. Consistency with Sym5: `a = 5`, `m = 5`, `k = 3`; the formula gives Hodge vector
   `(2,1,1,2,1,1,2)`, `h^{3,3} = 2`, trace `-2`, so `F_∞ = -1` on `H^{3,3}`; a real cycle class
   needs `c z = (-1)^3 z = -z`. The sign is the right one: the Sym5 cycles of the
   sym5-griffiths papers over `Q(t)` are unobstructed, and both middle directions are
   admissible at the real place. Had the sign come out the other way the Sym5 programme
   would contradict the lemma; it does not.

---

## Verdict table

| Target | Subject                                   | Verdict          |
|--------|-------------------------------------------|------------------|
| A      | Surface data, dim, degrees, Hodge numbers | CORRECT          |
| B      | Real trace and parity obstruction         | CORRECT          |
| C      | Spread cycle, Hochschild–Serre, integral  | CORRECT WITH GAP |
| D      | p = 11 correspondence (theory)            | CORRECT WITH GAP |
| E      | p = 5 nearby cycles, Q(√-6) sieve         | CORRECT WITH GAP |
| F      | Redesigned branch and witness transfer    | CORRECT WITH GAP |
| G      | Publishability                            | proposition only |
| H      | General real-trace lemma                  | CORRECT WITH GAP |

## Gaps to close before any of this appears in a paper

1. Replace the appeal to a "constructible fixed-point trace" by the elementary argument of
   B.1; state the hypotheses (`a` real, nonconstant `j`, odd `m`).
2. Write the Hodge computation with the filtered complex and the `[0,1)` convention made
   explicit, cite Dettweiler–Sabbah (2.3.3*), and include the two anchors of A.5.
3. In the general lemma, treat `IV`, `IV^*` (nonzero stalk, zero trace) and exclude or correct
   for isotrivial families.
4. State the no-go once, precisely (C.5), with `U' = U`; add the torsion normal function
   consequence; state `ℓ > m` for the integral version.
5. Justify the trace formula for `W F^d` via the twisted `F_q`-form (D.4).
6. Say explicitly which Frobenius eigenvalues are forced by determinant or by `SO(odd)`;
   withdraw "passes three screens" for the redesigned branch, and run a prime with `a ≢ 5`
   and normalized `det = +1`.
7. Prove the tame specialization lemma at 5 (E.4) before using the `Q(√-6)` sieve anywhere.
8. Witness transfer: account for 7057 and 479533 (and the `p = 23` detector), or restrict the
   claim to the 17/43/107 part of the imported argument.
9. Correct the description of the `t/w` twist (different motive, rank 16).
10. The m=1 Mordell–Weil check assumes the six listed sections span `MW ⊗ Q`; prove that or
    present the check as a plausibility test only.
