# C1381 repairs: the red team's defects written as complete proofs

Worker claude-c1381-r, 2026-12-06. Inputs: `notes/C1381/report.md` (the argument),
`notes/C1381/redteam-fable.md` (binding: blocking defects 1–2, non-blocking items 1–10, its
section 5 statement of Theorem C), the bundle `notes/C1381/bundle/`, and the C1377 imports
(`notes/C1377/redteam.md`, `astra-claims.md`, `compute/`). Paper labels refer to
`papers/sym5-griffiths-density/` (read only).

Status labels, used for every statement below:
- **proved**: the argument is written in this file (or in report.md where cited, as accepted by
  the red team);
- **imported**: cited, not re-proved; the source and the status the source gives it are named;
- **computed**: an exact computation in the bundle, replayed byte for byte by `replay.sh`;
- **checked**: a consistency check only, never evidence for an exact statement.

Notation as in report.md. `A = Sym^5 F_7^2 ⊗ det^{-2}`; on geometric monodromy `det = 1`, so the
twist is invisible there and `A = V` of C1377. `J_3(t) = (t+27)(t+3)^3/t`. `N = 7^6`.

## 0. Red-team items and their resolution

| Red-team item                                      | Resolution                                                                                   | Where |
|----------------------------------------------------|----------------------------------------------------------------------------------------------|-------|
| Blocking 1: reducibility of the section curve      | Faltings applied to each geometrically irreducible component (Lemma 1.2)                     | §1    |
| Blocking 1: equidistribution                       | `W` projects onto `A` in every factor (Lemma 1.3, proved; crude 7-part bound suffices)       | §1    |
| Blocking 1: wrong fraction at `j = ∞`              | cycle count via the `w = 0` coordinate (Prop. 1.5); `2g−2 ≥ (22362/117649)·D`                | §1    |
| Blocking 2: local classes on the `j`-line          | even order of `D`, `H^1(⟨x⟩, M_sib) = 0` by hand (Prop. 2.4–2.5); GAP check `localclasses.g` | §2    |
| Blocking 2: `N_geom = M_sib`                       | single sibling flip at each `j_e` plus transitivity (Prop. 2.6)                              | §2    |
| Non-blocking 1: finite set Σ                       | full list `Σ_1 … Σ_8`                                                                        | §3.1  |
| Non-blocking 2: imports                            | exact list with C1377's own status labels                                                    | §3.2  |
| Non-blocking 3: derived fractions                  | derived from the linear parts; `rh.py` recomputes them; cross-check 19625                    | §3.3  |
| Non-blocking 4: level-7 exceptional `S_4`          | hand argument (all order-4 elements of `PGL_2(F_7)` lie in `PSL_2(F_7)`)                     | §3.4  |
| Non-blocking 5: transitive rows                    | only the rows of order 648 and 128 are used                                                  | §3.5  |
| Non-blocking 6: scope of "exceptional"             | "own-parameter, depth-0 route"; the Tao remark is about the method                           | §3.6  |
| Non-blocking 7: Cartan paragraph                   | scoped to the full normalizer as image; outside Theorem C                                    | §3.7  |
| Non-blocking 8: unverifiable references            | `Z_3` genus from the octic; C1379 replaced by def:good-residue, lem:return                   | §3.8  |
| Non-blocking 9: exhaustiveness of the avoider list | completeness of the pruned descent proved                                                    | §3.9  |
| Non-blocking 10: replay time                       | 2 to 3.5 minutes (2m14s, 3m15s measured); `replay.sh` comment corrected                      | §3.10 |
| Claim 1 wording slip                               | corrected statement                                                                          | §3.11 |
| Claim 2 missing hypotheses                         | Theorem A restated with the four hypotheses                                                  | §3.12 |
| Claim 3 minor overstatement (§0.3)                 | corrected                                                                                    | §3.13 |

Nothing in the red team's repair sketches failed. Two small improvements over the sketches:
the equidistribution lemma needs only the crude bound `|Λ|_7 ≤ 7^4` on the linear-and-permutation
quotient, and the cycle count at `j = ∞` gives `D(6/7)(1 − 7^{-5})`, slightly better than
`D(6/7 − 7^{-5})`.

## 1. Blocking defect 1: torsor vanishing for quartic `w` (transitive case)

### 1.1 Setting

Imported from C1377 (statuses in §3.2): the torsor `T → U`, `U = P^1_Q − {0, ∞, 5, −27}` in the
coordinate `t`, finite étale of degree `N = 7^6`, defined over `Q`, with geometric affine monodromy
`G_7 = V ⋊ SL_2(F_7)`, `V` irreducible; for a number field `K` and admissible `t ∈ U(K)` the fibre
`T_t` is the `V_t`-torsor of class `t^*c = cl(X_t) mod 7`, so `T_t(K) ≠ ∅` iff `b_t = 0`.
Local classes (C1377 §2–3): the linear parts at `t = 0, ∞, −27, 5` are the images of
`g_0 = [[1,1],[0,1]]`, `g_∞ = [[1,0],[−3,1]]`, `g_{−27} = [[−1,1],[−3,2]]`, `g_5 = −1`.

Let `B ⊂ P^1_j` be a finite set containing `0, 1728, ∞, J_3(5) = 16384/5` and every branch point of
the cover `Sec → P^1_j` defined next. For `j_0 ∉ B` the four roots `w_1, …, w_4` of
`P_{j_0}(X) = (X+27)(X+3)^3 − j_0 X` are distinct and lie in `U` (they avoid `0, ∞` since
`j_0 ≠ ∞`, `−27` since `j_0 ≠ 0`, and `5` since `j_0 ≠ J_3(5)`).

**Definition (curve of sections).** `Sec → P^1_j − B` is the finite étale cover whose fibre over
`j_0` is `F = ∏_{i=1}^{4} T_{w_i}`, the set of sections of `T` over the fibre `J_3^{-1}(j_0)`
(the Weil restriction of `T` along the finite étale map `J_3`). It has degree `N^4 = 7^{24}`, is
defined over `Q` (both `T` and `J_3` are), and `Sec` also denotes its smooth completion
(normalization of `P^1_j` in each component's function field).

**Monodromy.** Let `Π` be the geometric monodromy group of `Sec` (image of
`π_1(P^1_{Q̄} − B, j_0)` in `Sym(F)`). A loop `γ` acts by `(γs)(w_{σ(i)}) = τ_γ(s(w_i))`, where
`σ = σ_γ` is the monodromy of `J_3` on `{w_i}` and `τ_γ: T_{w_i} → T_{w_{σ(i)}}` is transport
along the lift of `γ` starting at `w_i`. In particular:
- (M1) `Π` permutes the four coordinates through the geometric monodromy of `X_0(3) → X(1)`, which is
  `PSL_2(F_3) ≅ A_4` on `P^1(F_3)`: transitive (imported, classical).
- (M2) The stabilizer `Π_1` of `w_1` is the image of `π_1(P^1_t − J_3^{-1}(B), w_1)`, and its action on
  the coordinate `T_{w_1}` is the monodromy of `T` restricted to that open set. Removing points
  from a smooth curve gives a surjection on `π_1`, so this action has image all of `G_7` (proved,
  from the import).
- (M3) Local action. Let `x_b` be a local generator at `b ∈ B`. If `t_* ∈ J_3^{-1}(b)` has
  ramification index `e` and `w_i` is a coordinate near `t_*`, then `σ` has a cycle of length `e`
  through `i`, and `x_b^e` acts on `T_{w_i}` as the local monodromy of `T` at `t_*` (trivial when
  `t_* ∈ U`). When `e = 1` the projection `p_i: F → T_{w_i}` is equivariant:
  `p_i(x_b s) = u(p_i(s))` with `u` the local monodromy of `T` at `t_*` (proved: a small loop
  around `b` lifts to `e`-fold loops around the points `t_*`).

Ramification of `J_3` (proved, from `P_j`):
- over `j = ∞`: `t = 0` with `e = 1` (`j ~ 729/t`) and `t = ∞` with `e = 3` (`j ~ t^3`);
- over `j = 0`: `t = −27` with `e = 1` and `t = −3` with `e = 3`; `−3 ∈ U` (C1377: smooth member);
- over `j = 16384/5`: `t = 5` and three other simple roots `t'`, all in `U` (`J_3(t') ≠ ∞, 0`, and
  `t' ≠ 5` because `5` is a simple root, `J_3` being unramified outside `0, 1728, ∞`);
- over `j = 1728`: two points with `e = 2`, `J_3(x) − 1728 = (x^2+18x−27)^2/x`.

### 1.2 Components and rational points

**Lemma 1.2 (proved).** Let `j ∈ Q − B` and suppose all four `w_i` are conjugate over `Q`
(transitive case), `K = Q(w_1)`. Then `T_{w_1}(K) ≠ ∅` iff the fibre `Sec_j` has a `Q`-point, and
such a point lies on a geometrically irreducible component of `Sec` defined over `Q`.

*Proof.* `Sec_j(Q̄) = F` with its `G_Q`-action. A `G_Q`-fixed tuple `(τ_i)` has `τ_1` fixed by the
stabilizer `G_K` of `w_1`. Conversely, for `τ_1 ∈ T_{w_1}(K)` set `τ_i = ρ(τ_1)` for any `ρ ∈ G_Q`
with `ρ(w_1) = w_i`; this is well defined because `τ_1` is `G_K`-fixed, and the tuple is `G_Q`-fixed.
Since `j ∉ B`, `Sec` is étale over `j`, so a `Q`-point `P` over `j` is a smooth point and lies on a
unique geometric component `Sec_0`. For `ρ ∈ G_Q`, `ρ(Sec_0)` is a geometric component through
`ρ(P) = P`, hence equals `Sec_0`; so `Sec_0` is defined over `Q` and geometrically irreducible. ∎

Geometric components of `Sec` correspond to `Π`-orbits `O ⊂ F`; write `D = |O|` for the degree of
the component over `P^1_j`.

### 1.3 Equidistribution

Let `ρ: Π → Λ` be the map to the linear-and-permutation quotient: `x ↦ (σ_x; linear parts of
τ_x on the four coordinates)`. Its kernel `W` consists of the elements that fix every `w_i` and act
on every coordinate by a translation; so `W ⊂ A_1 ⊕ A_2 ⊕ A_3 ⊕ A_4` (with `A_i = V_{w_i}`), and
`W` is normal in `Π`. Write `p_i(W) ⊂ A_i` for its projections.

**Lemma 1.3 (proved).**
1. `|Λ|_7 ≤ 7^4`.
2. `p_i(W) = A_i` for every `i`.
3. `W` acts freely on `F`; every orbit `O` is a union of `W`-orbits, so `7^6 ≤ |W|` divides `D`.
4. For every `i` and every `τ ∈ T_{w_i}`, `|O ∩ p_i^{-1}(τ)| = D/7^6`.

*Proof.*
1. The permutation part of `Λ` lies in `S_4`, of order prime to 7. The kernel `Λ_0` (elements fixing
   all `w_i`) consists of tuples `(Sym^5 h_1, …, Sym^5 h_4)` where `h_i` is the geometric monodromy
   of `R_t[7]` at `w_i`, an element of `SL_2(F_7)` (Weil pairing; geometric). So `|Λ_0|` divides
   `336^4` and `|Λ|_7 ≤ 7^4`. (The red team's sharper `|Λ|_7 = 7` uses that the four `R_{w_i}` are
   quadratic twists of one curve; it is not needed.)
2. By (M2), `Π_1 → Aff(T_{w_1})` has image `G_7`, of order `7^6 · 336`, whose 7-part is `7^7`. `W`
   is normal in `Π_1`, so its image `p_1(W)` (a group of translations) is normal in `G_7`, hence an
   `SL_2(F_7)`-stable subspace of the irreducible `V`: `0` or `A_1`. If it were `0`, the map
   `Π_1 → G_7` would factor through `Π_1/W ≅ ρ(Π_1) ⊂ Λ`, so `7^7` would divide `|Λ|`, contradicting
   part 1. So `p_1(W) = A_1`. For general `i`, pick `π ∈ Π` with `σ_π(1) = i` (M1); conjugation
   by `π` preserves `W` and carries `p_1(W)` to `p_i(W)` through the linear isomorphism
   `A_1 → A_i` of `π`. So `p_i(W) = A_i`.
3. A nonzero element of `W` translates some coordinate by a nonzero vector, so it fixes no tuple.
   `O` is `Π`-stable, so `W`-stable, and `W`-orbits have size `|W| ≥ |p_1(W)| = 7^6`.
4. For `a ∈ A_i` pick `ω ∈ W` with `p_i(ω) = a` (part 2). Then `ω` maps `O ∩ p_i^{-1}(τ)` bijectively
   onto `O ∩ p_i^{-1}(τ + a)`. `A_i` acts simply transitively on `T_{w_i}`, so all fibres have the
   same size, `D/7^6`. ∎

### 1.4 Local fixed-point data (derived from the linear parts)

**Lemma 1.4 (proved; computed in `rh.py`).** For the local monodromy `u` of `T` at each point,
let `n` be its order and `f` the fraction of points of `T_t` (a `V`-torsor, `7^6` points) not in a
`u`-orbit of length `n`:

| Point     | Linear part on `V`                       | `n` | Points not in an orbit of length `n` | `f`      |
|-----------|------------------------------------------|-----|--------------------------------------|----------|
| `t = 0`   | one Jordan block of size 6, eigenvalue 1 | 7   | `Fix(u)`: 7 or 0                     | `≤ 7^-5` |
| `t = ∞`   | one Jordan block of size 6, eigenvalue 1 | 7   | `Fix(u)`: 7 or 0                     | `≤ 7^-5` |
| `t = −27` | eigenvalues `3, 5, 6` (each twice)       | 6   | `Fix(u^2)`: 49                       | `7^-4`   |
| `t = 5`   | `−1`                                     | 2   | `Fix(u)`: 1                          | `7^-6`   |

*Proof.*
- `t = 0, ∞`: `g` is unipotent and regular, so `Sym^5 g` is one Jordan block of size 6 (C1377 §3);
  `(u)^7` is translation by `(g−1)^6 v = 0`, so `u` has order 7 and orbits of length 1 or 7. `Fix(u)`
  is empty or a coset of `ker(g−1)`, which has dimension 1: at most 7 points.
- `t = −27`: `g_{−27}` has trace 1 and determinant 1, so its eigenvalues are the roots of
  `x^2 − x + 1` in `F_7`, namely `3` and `5 = 3^{-1}`, with `3` of order 6. On `Sym^5` the eigenvalues
  are `3^{5−2i}`, `i = 0..5`: `{5, 6, 3, 5, 6, 3}`. No eigenvalue is 1, so `u` has a unique fixed
  point `p` and is conjugate to `g`. `g^2` has eigenvalues `{4, 1, 2, 4, 1, 2}`: kernel of `g^2 − 1`
  of dimension 2, so `Fix(u^2) = p + ker(g^2−1)` has 49 points. `g^3 = −1` (all eigenvalues `−1`),
  so `Fix(u^3) = {p}`. Orbits: 1 of length 1, `48/2 = 24` of length 2, none of length 3,
  `(7^6 − 49)/6 = 19600` of length 6. Points not in a length-6 orbit: 49.
- `t = 5`: `Sym^5(−1) = −1`: unique fixed point, all other orbits of length 2.

Cross-check against the C1377 orbit table (computed there, by Burnside, direct enumeration and
Ergodis): `16813 = (7^6 + 6·7)/7`, `16807 = 7^6/7`, `58825 = (7^6 + 1)/2`, and
`19625 = (7^6 + 1 + 49 + 1 + 49 + 1)/6 = 1 + 24 + 19600`. `rh.py` enumerates all `7^6` points for
each local element (both translation classes at `t = 0, ∞`) and reproduces every number. ∎

### 1.5 Cycle counts and the Riemann–Hurwitz bound

**Proposition 1.5 (proved).** For every `Π`-orbit `O` of size `D`, with `c_b` the number of cycles of
`x_b` on `O`:
- `j = ∞`: `D − c_∞ ≥ (6/7)(1 − 7^{-5}) D`;
- `j = 0`: `D − c_0 ≥ (5/6)(1 − 7^{-4}) D`;
- `j = 16384/5`: `D − c_5 = (1/2)(1 − 7^{-6}) D`;
- every other `b ∈ B`: `D − c_b ≥ 0`.

*Proof.* Common step. Let `i` be a coordinate with `e = 1` at `b` and `u` the local monodromy of `T`
there (M3). For a cycle `Z` of `x_b` on `O` of length `ℓ`, `p_i(Z)` is a single `u`-orbit and its
length divides `ℓ` (if `x_b^ℓ` fixes `s`, `u^ℓ` fixes `p_i(s)`). Let `n` be the order of `u` and
`F_short ⊂ T_{w_i}` the points not in a `u`-orbit of length `n`. All points of one cycle have their
`i`-th coordinates in one `u`-orbit, so each cycle lies entirely inside or entirely outside
`p_i^{-1}(F_short)`. Cycles outside have length divisible by `n`. With
`φ = |O ∩ p_i^{-1}(F_short)| = |F_short| · D/7^6` (Lemma 1.3.4), `c_b ≤ (D − φ)/n + φ`, so
`D − c_b ≥ (1 − 1/n)(D − φ) = (1 − 1/n)(1 − f) D`.
- `j = ∞`: `i` is the coordinate `w = 0` (`e = 1`), `u` the class at `t = 0`, `n = 7`, `f ≤ 7^{-5}`.
  This is the repair of the red team's third point: `x_∞` has order 21 on sections (order 7 on the
  `w = 0` coordinate, a 3-cycle of the other three coordinates with `x_∞^3` of order 7 on each), and
  `x_∞^7`, `x_∞^{14}` act trivially on the `w = 0` coordinate, so a per-element fixed-point bound
  fails; the cycle count above does not use one.
- `j = 0`: `i` is the coordinate `w = −27`, `n = 6`, `f = 7^{-4}`.
- `j = 16384/5`: `i` is the coordinate `w = 5`, `n = 2`, `f = 7^{-6}`; here the fixed points give
  cycles of length 1 and all other cycles have length exactly 2 (`x_5` fixes all four coordinates
  and acts trivially on the three others), so equality holds.
- Other `b`: `D − c_b ≥ 0` always. ∎

**Theorem 1.6 (proved).** Every geometric component of `Sec` has genus `g` with
`2g − 2 ≥ (22362/117649) D > 0.190 D`, and `D ≥ 7^6`; hence `g ≥ 11182`, in particular `g ≥ 2`.

*Proof.* Riemann–Hurwitz for the component of degree `D` over `P^1_j`:
`2g − 2 = −2D + Σ_{b ∈ B} (D − c_b)`. By Proposition 1.5,

    2g − 2 ≥ D · [ −2 + (6/7)(1 − 7^-5) + (5/6)(1 − 7^-4) + (1/2)(1 − 7^-6) ]
           = D · [ −2 + 100836/117649 + 98000/117649 + 58824/117649 ]
           = D · (257660 − 235298)/117649 = (22362/117649) D ≈ 0.190074 D.

(Without the corrections: `6/7 + 5/6 + 1/2 − 2 = 4/21 ≈ 0.190476`; the corrections total
`(6/7)7^{-5} + (5/6)7^{-4} + (1/2)7^{-6} ≈ 4.02·10^{-4}`.) With `D ≥ 7^6 = 117649`,
`2g − 2 ≥ 22362`, so `g ≥ 11182`. Any `D ≥ 1` already gives `2g − 2 > 0`, hence `g ≥ 2`. `rh.py`
recomputes `β = 22362/117649` exactly. ∎

**Corollary 1.7 (proved, given the imports).** Only finitely many `j ∈ Q` in the transitive case
have `b_w = 0` for their roots `w` (all conjugate): such `j` lie in `B`, or `w` is inadmissible, or
`j` is the image of a `Q`-point of one of the finitely many geometrically irreducible components of
`Sec` defined over `Q` (Lemma 1.2), each of genus `≥ 2` (Theorem 1.6), so with finitely many
`Q`-points by Faltings. Not effective.

## 2. Blocking defect 2: the local classes on the `j`-line

Setting (report §6). `Y → X_0(9) → P^1_j`, where `X_0(9) = P^1_h` parametrizes the twelve cyclic
subgroups `C_9`, and `Y: z^2 = D(h)`; the 24 points over `j_0` are (C_9, sheet). Over a line
`L ⊂ E[3]` (a root `w`) lie three `C_9` (the `h` with `y(h) = w`), and the norm of `D` from `Q(h)`
to `Q(w)` is a square `r(w)^2`, `r ∈ Q(w)` (computed, `sheets.gp`).
`M_sib ⊂ (Z/2)^{12}` is the set of sheet flips meeting every line in an even number of `C_9`:
`M_sib = ⊕_L M_L`, `M_L` the sum-zero plane of `F_2^3` on the three `C_9` over `L`, dimension 8,
spanned by the twelve sibling flips.

**Lemma 2.1 (proved; the "oriented labelling" of report §6).** Label the two sheets over each `C_9`
by `0, 1` so that over each line the product of the three label-0 values of `z` is `+r(w_L)`. Then
the Galois group of `Y` over `Q(j)` lies in `Γ = M_sib ⋊ PGL_2(Z/9)`, where `g ∈ PGL_2(Z/9)` acts by
moving `C_9` and keeping labels (`matperm` in the GAP scripts).

*Proof.* `ρ ∈ Gal` maps `(C_9, z)` to `(g C_9, ρz)` with `g` its image in `PGL_2(Z/9)`. Applied to
the label-0 sheets over `L`, the product `z_1 z_2 z_3 = r(w_L)` becomes `ρ(r(w_L)) = r(w_{gL})`, so
the image triple over `gL` has an even number of label-1 sheets. Hence `ρ = m · matperm(g)` with
`m ∈ M_sib`. `matperm` is a homomorphism normalizing `M_sib`, so these elements form the group `Γ`. ∎

In the same way, any element acting trivially on the twelve `C_9` fixes each `w_L`, hence `r(w_L)`,
and so flips an even number of sheets over each line: the kernel of the action on the `C_9` lies
in `M_sib`.

**Lemma 2.2 (proved).** `D` has even order at every point of `X_0(9)` over `j ∈ {0, 1728, ∞}`.
Hence `Y → X_0(9)` is unramified there.

*Proof.* `D = P_8 · (square in Q(h))` (computed), so `div D ≡ div P_8 (mod 2)`. `P_8` is squarefree of
degree 8 (computed), so `div P_8` is the eight simple roots minus `8·(h = ∞)`, even at `h = ∞`. The
roots of `P_8` lie over the four `j_e` (roots of `F4`), and `P_8` is prime to the cusps and to
`j = 0`, `1728` (computed, `sheets.out`), so no root lies over `{0, 1728, ∞}`. In characteristic 0,
`z^2 = u π^{2k}` with `u` a unit is unramified over the point. ∎

**Lemma 2.3 (proved; computed in `localclasses.g`, L2–L3).** Let `x ∈ Γ` have image `x̄` of order
`n` in `PGL_2(Z/9)` and order `n` itself. Then the elements of order `n` in the coset `M_sib x` form a
single `M_sib`-conjugacy class iff `H^1(⟨x̄⟩, M_sib) = 0`. This holds for `x̄ = S, ST, T` and for
`x̄ = diag(1, −1)`.

*Proof.* For `m ∈ M_sib`, `(mx)^n = N(m) x^n = N(m)` with `N = 1 + x + … + x^{n−1}` acting on
`M_sib` (additively), so `mx` has order `n` iff `m ∈ ker N`. Conjugation by `a ∈ M_sib` sends `mx` to
`(m + a − x·a) x`. So the order-`n` lifts modulo `M_sib`-conjugacy are `ker N / (1 − x)M_sib =
H^1(⟨x̄⟩, M_sib)` (cyclic group cohomology).
- `ST` (order 3) and `T` (order 9): the order is odd and `M_sib` is a 2-group, so `H^1 = 0`.
- `S`: `S` acts on `P^1(F_3)` by `[a:b] ↦ [−b:a]`, with no fixed point (`−1` is not a square mod 3).
  So the four lines form two `S`-orbits `{L, SL}` and `M_L ⊕ M_{SL} ≅ M_L ⊗ F_2[C_2]` is free;
  `M_sib` is free of rank 4 and `H^1 = 0`.
- `c = diag(1, −1)`: on `P^1(F_3)` it fixes `[1:0]`, `[0:1]` and swaps `[1:1]`, `[1:−1]`. Over a fixed
  line, say `⟨e_1⟩ mod 3`, the three `C_9` are `⟨e_1 + 3k e_2⟩`, `k ∈ F_3`, and `c` sends `k ↦ −k`:
  a transposition (likewise over `⟨e_2⟩`). The sum-zero plane of `F_2^3` under a transposition is
  the regular representation of `C_2`. So `M_sib` is free of rank 4 and `H^1 = 0`. ∎

GAP (L2–L3) confirms: the order-`n` lifts number 16, 64, 64, 16 and form one `M_sib`-orbit, and
`ker(1 + x)` on `M_sib` has order 16 for `S` and `c` (freeness, since for
`M ≅ F_2[C_2]^a ⊕ F_2^b` with `2a + b = 8`, `|ker(1+x)| = 2^{a+b}`).

**Proposition 2.4 (proved; local classes).** Let `x_*` be a local generator of the geometric monodromy
of `Y → P^1_j` at `j_* ∈ {1728, 0, ∞}`. Then `x_*` is conjugate in `Geo` to the model element `xS`,
`xST` or `xT` respectively, or to its inverse.

*Proof.* The image of `x_*` in `PGL_2(Z/9)` is the local monodromy of `X_0(9) → X(1)`: the image of
the stabilizer in `PSL_2(Z)` of `i`, `ρ`, `i∞`, generated by `S`, `ST`, `T` up to conjugacy and
inversion (imported, classical). Its order `n` is 2, 3, 9. Over a point of `X_0(9)` with
ramification `e`, `Y` is unramified (Lemma 2.2), so both sheets over it have ramification `e` over
`j_*`: `x_*^e` fixes those sheets. Hence `x_*^n = 1` on all 24 sheets and `x_*` has order `n`.
Conjugating by an element of `Geo` (which maps onto the `PSL_2(Z/9)`-image), `x_*` lands in the coset
`M_sib · xS` (resp. `xST`, `xT`, or their inverses) with order `n`; by Lemma 2.3 it is
`M_sib`-conjugate to the model element. ∎

Riemann–Hurwitz uses only the cycle type of each local generator on cosets, which is the same for
an element and its inverse. So the genera in `jline2.out` and `jline.out` are proved, given the
model and the branch data.

**Proposition 2.5 (proved; complex conjugation).** The image of complex conjugation in `Γ` is
`Γ`-conjugate to `xC = matperm(diag(1, −1))`. The `Γ`-class has 864 elements (computed, L4).

*Proof.* On `E[9]` complex conjugation is an involution of determinant `−1`; since 9 is odd,
`E[9] = E[9]^+ ⊕ E[9]^−`, each free of rank 1 over `Z/9`, so its image in `GL_2(Z/9)` is conjugate to
`diag(1, −1)`. Its image in `Γ` has order 2 (it is an involution with nontrivial image). Conjugate it
into the coset `M_sib · xC`; Lemma 2.3 gives `M_sib`-conjugacy to `xC`. Count: the class of
`diag(1, −1)` in `PGL_2(Z/9)` has `648/12 = 54` elements (its centralizer is the diagonal and antidiagonal matrices modulo scalars, `6 + 6 = 12`), each with 16 order-2 lifts, all conjugate:
`54 · 16 = 864`. ∎

This justifies the pruning in `jline2.g`: the image of `G_Q` contains an element of order 2 over
the class of `diag(1, −1)`, which is all that `hasc` tests.

**Proposition 2.6 (proved; `N_geom = M_sib`).** The geometric monodromy group of `Y → P^1_j` is the
full preimage `Geo` of the `PSL_2(Z/9)`-image, of order `2^8 · 324`.

*Proof.* Its image on the twelve `C_9` is the geometric monodromy of `X_0(9) → X(1)`, the image of
`SL_2(Z/9)` (order 324; imported, classical). Its kernel `N_geom` lies in `M_sib` (remark after
Lemma 2.1). At each `j_e` (root of `F4`, not in `{0, 1728, ∞}`), `X_0(9)` is unramified, so the local
generator fixes every `C_9`; it flips exactly the sheets over the `C_9` where `D` has odd order, the
two simple roots of `P_8` over `j_e` (computed: each `j_e` carries exactly two). It is therefore a
single flip, in `M_sib`, so the two `C_9` are siblings, and it lies in `N_geom`. Conjugation by any
lift of `γ ∈ PSL_2(Z/9)` sends the flip of `{a, b}` to the flip of `{γa, γb}`. The `PSL_2(Z/9)`-image
is transitive on the twelve sibling pairs: `PSL_2(F_3) ≅ A_4` is transitive on the four lines, and
the line stabilizer contains `[[1,0],[3,1]]`, which acts on the three `C_9` over `⟨e_1⟩` by
`k ↦ k + 1`, transitive on the three pairs. So `N_geom` contains all twelve flips, which span
`M_sib`. ∎ (GAP L1: `M_sib` has order 256 and is generated by the twelve flips; jline2.g: they form
one class in `Geo`.)

**GAP check added to the bundle (computed): `localclasses.g` → `localclasses.out`.**
L1 `M_sib` = kernel of the action on the `C_9`, order 256, generated by the twelve sibling flips,
inside `Geo`; `Geo` maps onto a group of order 324. L2 for `S`, `ST`, `T` and complex conjugation the
model element has the same order on sheets and on `C_9`, and its order-`n` lifts form one
`M_sib`-orbit. L3 freeness for `S` and `c`. L4 one `Geo`-class each of order-2 lifts of `S`, order-3
lifts of `ST`, order-9 lifts of `T`; one `Γ`-class of 864 involutions over complex conjugation,
containing `xC`. This reproduces the red team's `chk.g` class counts; the random-avoider test of
`chk.g` is not included (it is a check, not a proof, and the search completeness is proved in §3.9).

## 3. Non-blocking items, claim 1 and claim 2

### 3.1 The finite set Σ (item 1)

Σ ⊂ Q is the union of:
- `Σ_1 = {0, 1728}` (Theorem A, hypothesis (d); both CM).
- `Σ_2 = {16384/5, −12288000}`: `J_3(5)` (a root `w = 5` leaves `U`; branch point of `Sec`) and the CM
  value over the sheet branch point `w = −243`.
- `Σ_3 = {J_3(w) ∈ Q : w inadmissible}`: finitely many `w` (C1377 §1: `t = 1, −3` and the finitely
  many `t` with `Φ_s` inseparable or the incidence open empty; the conditions of the paper's
  definition of admissible are Zariski-open and nonempty).
- `Σ_4 = {J_3(w) ∈ Q : J_1(w) ∈ {0, 1728, J_1(5)}}`: `J_1` is nonconstant, so finitely many `w`.
- `Σ_5 = {j(h) ∈ Q : D(h) ∈ {0, ∞}}`: the zeros and poles of `D` on `X_0(9)` (this contains the
  rational `j_e`, i.e. `−12288000`).
- `Σ_6`: the rational points of the branch loci of the covers used: `Sec → P^1_j` (the set `B`), the
  Galois closure of `Y → P^1_j` (over `0, 1728, ∞` and the roots of `F4`), `T → P^1_t` and the
  `w`-line covers (letters, `Z_3`; over `w ∈ {−27, ∞}` and the roots of `Q_4`), pushed to `j` by `J_3`.
  Outside them, "the image lies in a conjugate of `H`" is equivalent to "`j` (or `w`) lifts to a
  rational point of `X_H`".
- `Σ_7` (transitive case): the `j`-images of `X_H(Q)` for the two transitive avoiders (orders 648 and
  128, genera 257 and 892), and of the `Q`-points of the `Q`-rational geometric components of `Sec`
  (genus `≥ 11182`).
- `Σ_8` (Borel case): `J_3` of the rational points of `T` (genus `≥ 61612`, C1377), of the letter
  cover `X_{S_3}` and of `Z_3` (genus 3 each).

Each piece is finite (Faltings for `Σ_7`, `Σ_8`); none is effective. Not in Σ: CM `j` (excluded by
hypothesis; `R_w` is a twist of `E`, so non-CM `E` gives non-CM `R_w`), and the primes with `a_p = 0`
(a density-zero set of primes, not of `j`).

### 3.2 Imports (item 2), with the source's own status labels

From C1377 (`notes/C1377/redteam.md`; its labels are quoted):

| Import                                                                       | Used for              | C1377 status                                                                                                         |
|------------------------------------------------------------------------------|-----------------------|----------------------------------------------------------------------------------------------------------------------|
| Base `U = P^1 − {0, ∞, 5, −27}`, Kodaira types, discriminant locus           | §1.1                  | "certified by computation" (valuations, Kodaira types, discriminant locus)                                           |
| Torsor `T → U` over `Q`, family cycle class `c`                              | §1, Theorem C         | "proved in the text above, not machine-checked"                                                                      |
| Edge-map recipe defined at the generic point of `W`                          | existence of `c`      | "imported" from the companion; "not checked here"                                                                    |
| Specialization at admissible points of number fields, `t^*c = cl(X_t) mod 7` | Lemma 1.2, Borel case | "proved in the text above, not machine-checked"                                                                      |
| Geometric affine monodromy `V ⋊ SL_2(F_7)`, `V` irreducible                  | Lemma 1.3             | "proved; the finite facts are in genus.py"; depends on the certificate at 23                                         |
| Local classes at `t = 0, ∞, 5, −27` (the tuple)                              | Lemma 1.4, Prop. 1.5  | identification with Kodaira types "proved in the text, not machine-checked"; orbit counts "certified by computation" |
| Genus of `T` `≥ 61612`; `T(K)` finite for every number field `K`             | Borel case            | "Certified: g ≥ 61612"; finiteness "Theorem (provable now)"                                                          |
| Certificate at 23 (`c ≠ 0`)                                                  | via the monodromy     | "imported" (paper prop:certificate-23)                                                                               |

Not used: specialization at closed points, the explicit `N_0`, the torsion-locus upgrade, the
residues `k` at the cusps. Each import is used within what C1377 states (red team, item 2).

From the paper (proved in the manuscript; imported here): def:certificate, def:good-residue,
lem:moduli, lem:spread, lem:frobenius-criterion, lem:return, prop:tower-at-p, prop:sibling-sign,
prop:chebotarev (as the template of Theorem A), prop:certificate-23, thm:certificate, rem:crater,
setup:global (Serre's open image, as imported there).

Standard (imported): Faltings; Chebotarev; Serre's open image theorem for non-CM curves; Dickson's
classification of subgroups of `PGL_2(F_p)`; Riemann–Hurwitz; Goursat; Sah's lemma; Shapiro's lemma;
the monodromy of `X_0(N) → X(1)` (local generators `S`, `ST`, `T`; geometric image of `SL_2(Z/N)`);
the moduli interpretation of `X_H(Q)` for `−1 ∈ H` and `j ∉ {0, 1728}`; the CM facts of report §5.

From the bundle (computed): `groups.py` (G1–G6), `sheets.gp` (`P_8`, norm relation, branch data),
`level7.g`, `jline2.g` (and the independent `jline.g`), and for these repairs `rh.py` and
`localclasses.g`.

### 3.3 Derived fractions (item 3)

The fractions `7^{-5}`, `7^{-4}`, `7^{-6}` are not entries of the C1377 table; Lemma 1.4 derives them
from the linear parts, and `rh.py` recomputes them by enumerating all `7^6` points. Cross-check:
`19625 = (7^6 + 1 + 49 + 1 + 49 + 1)/6` (Burnside for `⟨u⟩` at `t = −27`, fixed-point counts of
`u^0, …, u^5`), matching the C1377 table.

### 3.4 Level 7: the exceptional subgroups (item 4; proved)

`level7.g` does not see the exceptional `S_4` (not maximal in `GL_2(F_7)`); the exclusion is by hand.
`|PGL_2(F_7)/PSL_2(F_7)| = 2`, so every element of odd order lies in `PSL_2(F_7)`. Elements of order 4
lie in a non-split torus `F_49^×/F_7^×`, cyclic of order 8; an element of order 4 there is the square
`γ^2` of a generator, of determinant `N(γ)^2`, a square, so it lies in `PSL_2(F_7)`. `A_4` is
generated by its elements of order 3 and `S_4` by `A_4` and one element of order 4, so every
`A_4` or `S_4` in `PGL_2(F_7)` lies in `PSL_2(F_7)`. (`A_5` does not occur: `60 ∤ 336`.) An element of
`GL_2(F_7)` with image in `PSL_2(F_7)` is `λh` with `h ∈ SL_2(F_7)`, of determinant `λ^2`. So an
exceptional image has only square determinants and is never the mod-7 image of an `E/Q`
(determinant = cyclotomic character, surjective onto `F_7^×`). With Dickson, a non-surjective mod-7
image over `Q` lies in a Borel or in the normalizer of a split or non-split Cartan.

### 3.5 Transitive rows (item 5)

In the transitive case the image of `G_Q` on the four lines is transitive, so any `H` containing it
is transitive on lines. Of the eight maximal avoiders only the rows of order 648 (genus 257) and 128
(genus 892) have orbit `[4]`; the transitive case uses only these two. The other six rows are not
used by Theorem C (the Borel case goes through the `w`-line).

### 3.6 Scope (item 6)

Replace "curves no certificate reaches" by: curves that the **own-parameter, depth-0 route** does
not reach, that is, no certificate `(p, w mod v)` at a degree-one place of `Q(w)` for a root `w` of
`P_{j(E)}`, through the mod-7 form of condition (4). This bounds failures of that route, not of
thm:certificate in general (other parameters, depth `m ≥ 1`, or condition (4) without the mod-7
class may still reach a curve). Likewise, "the cofinite statement is expected to fail over fields
with no real place" (report §8) is a statement about this method: there the ninth, genus-0 avoider is
no longer excluded by complex conjugation.

### 3.7 Cartan paragraph (item 7)

Report §5 "full normalizer of a split or non-split Cartan" applies only when the mod-7 image is the
full normalizer; proper subgroups of a normalizer with surjective determinant are not covered.
This is outside Theorem C, whose hypothesis is a surjective mod-7 image, and it enters only the
unfinished cofinite question (b).

### 3.8 References that could not be verified (item 8)

- `Z_3: z^2 = P_8(h)` with `P_8` squarefree of degree 8 (computed) is hyperelliptic of genus 3
  (proved); `jline2.out` and `groups.py` G6 compute the same genus (computed). The phrase "agreeing
  with C1377" is dropped.
- The C1379 reference for conjugate markings is replaced by the paper: def:good-residue defines
  rational and conjugate markings, and lem:return holds for every good residue.

### 3.9 Exhaustiveness of the avoider list (item 9; proved, given GAP's primitives)

The search descends from `Γ` through `MaximalSubgroupClassReps`, deduplicating up to
`Γ`-conjugacy, stopping at avoiders and at pruned nodes. Completeness: let `K` be a maximal avoider
not inside `Geo` and containing a complex-conjugation-type involution. Take a chain
`Γ = H_0 > H_1 > … > H_r = K` with each step maximal. Every `H_i`, `i < r`, contains `K`, so it is not
inside `Geo`, contains the involution (pruning is monotone), and is not an avoider (`K` is maximal).
By induction a `Γ`-conjugate `H_i'` of each `H_i` is visited: `γ H_{i+1} γ^{-1}` is maximal in
`H_i' = γ H_i γ^{-1}`, hence `H_i'`-conjugate to a class representative, which is enqueued. So a
conjugate of `K` is found, and the filter by conjugate containment keeps it. The unpruned `jline.g`
(an independent route, replayed by the original worker; `LONG=1`) finds the same eight and a ninth
with no complex-conjugation-type involution. Trust boundary: GAP's `MaximalSubgroupClassReps`,
`IsConjugate` and conjugacy classes.

### 3.10 Replay time (item 10)

The default replay takes 2 to 3.5 minutes: 2m14s on 2026-12-06 after these additions (the red team
measured 3m15s). `replay.sh` now says so; `LONG=1` adds about 15 minutes.

### 3.11 Claim 1, corrected wording (proved)

`f` is injective on `T_p` unconditionally (prop:tower-at-p, last sentence). Injectivity alone does
not put a residue on a cycle. For a residue `w̄` whose trace satisfies (T), which is condition (3) of
def:certificate, prop:tower-at-p applied to a lift of `w̄` gives the `Q_p`-rational path and a period
`ν` with `t̄_{m+ν} = t̄_m`, so `w̄` lies on its cycle and has a predecessor; this is the sentence after
def:certificate. So the cycle condition adds nothing beyond condition (3). The predecessor as the
Frobenius-fixed order-9 subgroup is already in the proof of prop:chebotarev and in C1377 §5.

### 3.12 Claim 2: Theorem A with its hypotheses (proved, as in report §2 with these hypotheses)

**Theorem A.** Let `K` be a number field and `w ∈ K` admissible with `J_3(w) = j`, such that
(a) `R_w` has no complex multiplication; (b) `J_1(w) ∉ {0, 1728, J_1(5)}`; (c) `D(h_i) ∉ {0, ∞}` for
the three `h_i` with `y(h_i) = w`; (d) `j ∉ {0, 1728}`. Then there is a finite set `S` of places of
`K` such that for every degree-one place `v ∉ S`, `v | p`, with Frobenius `g` in `Gal(M_w/K)`, the pair
`(p, w mod v)` is a certificate whenever (i) `χ_3(g) = −1`, (ii) `g` has distinct eigenvalues `α ≠ β`
in `F_7` on `R_w[7]` with some `α^{3−i}β^{i−2} = 1` and no fixed point on the `A_w`-torsor of `b_w`,
(iii) `g` acts as a 4-cycle on the `S_4`, and (iv) `a_p ≠ 0`.

Role of the hypotheses: (a) Serre's open image for the density-zero exclusion `a_p = 0` and for
thm:certificate; (b) otherwise prop:sibling-sign applies at no prime and `D` vanishes identically at
two of the three `h`; (c) so that `(D(h_0)/p)` is a character at all but finitely many `v`; (d) for
the `j = 1728` clause and for the moduli interpretation. Each of (b)–(d) excludes finitely many `w`
(`Σ_1`, `Σ_4`, `Σ_5`); (a) holds whenever `E` is non-CM.

### 3.13 Claim 3, §0.3 wording (proved)

Conditions (1), (3) and (5) are not exactly "a 4-cycle": the part `3 | a` and the predecessor are
the 4-cycle condition (with (1)), the `j = 1728` clause of (T) comes from the mod-7 part (distinct
eigenvalues in `F_7`), and `a ≠ 0` is a density-zero exclusion. The table in report §3 has it right.

## 4. Theorem C as it now stands

**Theorem C** (proved, modulo the imports of §3.2). There is a finite set `Σ ⊂ Q`, not effective
(§3.1), with the following property. Let `E/Q` be an elliptic curve without complex multiplication,
with `j(E) ∉ Σ`, such that:
- its mod-7 representation is surjective, and
- `E` has a rational 3-isogeny, or `G_Q` acts transitively on the four subgroups of order 3
  (equivalently, the mod-3 image is not in the normalizer of a split Cartan unless it is in a Borel).

Then there are a root `w` of `(X+27)(X+3)^3 − jX` and a set of primes `p` of positive density, each
with a degree-one place `v | p` of `Q(w)`, such that `(p, w mod v)` is a certificate. Hence
`Π Griff^3(E'^5_k)_Q` is infinite-dimensional for `k = Q̄, C` and every `E'` with `j(E') = j(E)`.

**Conditions** (what the proof rests on, with status):
- The C1377 torsor: construction over `P^1 − {0, ∞, 5, −27}`, specialization at admissible points
  of number fields, geometric monodromy `V ⋊ SL_2(F_7)`, and local classes at `t = 0, ∞, 5, −27`
  (imported; C1377 statuses in §3.2).
- Through C1377: the certificate at 23 and the companion's edge-map construction (imported; C1377
  "imported", "not checked here").
- The GAP enumeration of avoiding subgroups (computed, `jline2.g`, independent route `jline.g`;
  completeness of the descent proved in §3.9).
- The two repairs of the red team's section 2: written out in §1 and §2 above (proved; checked by
  `rh.py` and `localclasses.g`, computed).

**Proof assembly** (proved, citing the pieces). Fix `E` as in the statement, `j = j(E) ∉ Σ`.
- *Borel case.* A rational 3-isogeny gives a rational root `w_1`, `K = Q`. Theorem A applies (its
  hypotheses by `j ∉ Σ_1 ∪ Σ_3 ∪ Σ_4 ∪ Σ_5` and `E` non-CM). The image of `G_Q` on `R_{w_1}[7]` contains
  `SL_2(F_7)` (report §4: surjective mod-7 image, twisting by `ψ_{w_1}`). `b_{w_1} ≠ 0` since
  `w_1 ∉ T(Q)`-image (`Σ_8`). If the `S_4`-image had no 4-cycle it would lie in `A_4` (impossible:
  `√−3 ∉ Q`), a point stabilizer `S_3` or a non-normal Klein group (report §5, groups.py G5), making
  `w_1` the image of a rational point of `X_{S_3}` or `Z_3` (excluded by `Σ_8`, `Σ_6`). Theorem B gives
  an element of `C` in the image; Chebotarev in `M_{w_1}/Q` gives positive density, minus the
  density-zero `a_p = 0` and the finite `S`.
- *Transitive case.* The four roots are conjugate; `K = Q(w)` is quartic. If the `{2,3}`-image avoided
  `C`, it would lie in a maximal avoider not inside `Geo` (its determinant mod 9 is surjective)
  containing a complex-conjugation-type involution (Prop. 2.5), transitive on lines: the 648 or 128
  row (§3.5), so `j ∈ Σ_7` or `Σ_6`. So some element of the image fixes a line `L = L_w` and lies in
  `C`; it lies in the image of `G_{Q(w)}`, whose `S_4`-image therefore has a 4-cycle. `b_w ≠ 0` by
  Corollary 1.7 (`j ∉ Σ_6 ∪ Σ_7`, `w` admissible). Theorem B at `w` and Chebotarev over the Galois
  closure of `M_w/K` give a positive density of degree-one places of `K`, hence of primes `p`.
- In both cases thm:certificate with `t = w` (and `R_w` non-CM) gives the infinite dimension. The
  conclusion depends only on `E_{Q̄} = E'_{Q̄}`, hence holds for every `E'` with `j(E') = j(E)`.

**Consequence (a)** (proved, given Theorem C and the imports). The non-CM rational `j` not reached by
the own-parameter, depth-0 route lie in a finite set together with the `j`-images of
`X_s^+(3)(Q)`, `X_0(7)(Q)`, `X_s^+(7)(Q)` and `X_ns^+(7)(Q)`.

*Proof.* Let `E/Q` be non-CM with `j(E) ∉ Σ` and not reached. Then a hypothesis of Theorem C fails.
- Mod 7 not surjective: the determinant is surjective, so the image does not contain `SL_2(F_7)`; by
  Dickson and §3.4 it lies in a Borel or the normalizer of a split or non-split Cartan, so `j(E)` is
  the image of a rational point of `X_0(7)`, `X_s^+(7)` or `X_ns^+(7)` (each group contains `−1`).
- Mod 3 neither Borel nor transitive: complex conjugation acts on the four lines as a transposition
  (determinant `−1`, eigenvalues `±1`), so the projective image is a subgroup of `S_4` containing a
  transposition: `S_4` or `D_4` (transitive), `S_3` or `C_2` (fixing a line: Borel), or the non-normal
  Klein group `⟨(12),(34)⟩`, which is exactly the image of `N_s(3)`. So `j(E) ∈ j(X_s^+(3)(Q))`.

The four curves have genus 0 and a rational point (report §5, `level7.g`; CM points standard), so each
has infinitely many rational `j`; inside them the method is only partly settled (report §7 (b)). ∎

## 5. Bundle additions

Directory `notes/C1381/bundle/`. Replay from the repository root:
`nix shell nixpkgs#pari nixpkgs#gap nixpkgs#python3 -c bash notes/C1381/bundle/replay.sh`
(passed 2026-12-06, 2m14s; PARI/GP 2.17.3, GAP 4.15.1, Python 3 standard library). `SHA256SUMS`
now lists every bundle file, all git-tracked.

| File               | Bytes | SHA-256 (prefix)   | Role                                                            |
|--------------------|-------|--------------------|-----------------------------------------------------------------|
| `rh.py`            | 7279  | `1abf7d2075f10206` | fractions from the linear parts; exact bound `β = 22362/117649` |
| `rh.out`           | 1388  | `8eba6b11420f5f7e` | its output                                                      |
| `localclasses.g`   | 5386  | `3681ea596d40068d` | L1–L4: `M_sib`, lift orders, `H^1 = 0`, class counts            |
| `localclasses.out` | 1011  | `7e2d2f58788d9e01` | its output                                                      |
| `replay.sh`        | 1511  | `d576a31fec1487e2` | adds the two new routes; replay time corrected                  |

Tool choice: as recorded in report §9 (Ergodis has no subgroup-lattice or class computations; GAP
through nix). `rh.py` is plain Python (standard library); C1377 already cross-checked the same orbit
counts in Ergodis.

Independent cross-checks: `rh.py` recomputes the C1377 orbit table by direct enumeration (C1377
computed it by Burnside, by direct cycle enumeration and in Ergodis); `localclasses.g` reproduces the
red team's independent `chk.g` class counts; Lemma 2.3 and Lemma 1.4 are proved by hand.

Trust boundary. Computed: the fixed-point data and `β` (`rh.py`); the class counts and
`H^1`-vanishing in the model `Γ` (`localclasses.g`). Proved by hand: Lemmas 1.2–1.4, Prop. 1.5,
Theorem 1.6, Lemmas 2.1–2.3, Props. 2.4–2.6. Imported: §3.2. Not done: the explicit rational points
of any of the curves in Σ; the branch set `B` of `Sec` beyond `0, 1728, ∞, 16384/5` is not computed
(only its finiteness is used).

## Errata (repair check, 2026-12-06)

- §3.9 induction: the visited group is a Γ-conjugate of H_{i+1}, either the enqueued representative or the earlier group it was deduplicated against.
- §4, transitive case: read "the cyclotomic character mod 3 is surjective" for "its determinant mod 9 is surjective".
- §4, Chebotarev step: M_w is already Galois over K; "Galois closure" is redundant.
