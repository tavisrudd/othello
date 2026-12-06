# C1377 red team: residual normal function of the Fano family (claims 1–4, with 2–3 assessed)

Date: 2026-12-06. Input: notes/C1377/astra-claims.md. Bundle: notes/C1377/compute/.
Notation of papers/sym5-griffiths-density: marking `s`, `t = s^2`, `theta = 6/(s-1)`,
root model `R_t`, `V = Sym^5 R_t[7](-2)`, `N = 7^6`.

## Verdicts

| Item                                   | Verdict           | One-line reason                                                                                   |
|----------------------------------------|-------------------|---------------------------------------------------------------------------------------------------|
| 1 torsor, base, specialization         | holds with repair | base is `P^1_t` minus `{0, inf, 5, -27}`; `t = -27` was missing; `s = 1`, `s^2 = -3` are not removed |
| 2 monodromy `V x| SL_2(F_7)`           | holds             | every step checks; one nonzero specialization suffices                                            |
| 3 genus                                | fails as computed, conclusion survives | a fourth branch point (order 6 at `t = -27`); `g >= 61612`, not `12600`      |
| 4 finiteness of vanishing              | holds             | the cover is the torsor itself, over `Q`, for every number field                                  |
| 5a thin set (claim 2)                  | holds with repair | needs the Galois closure over `Q(j)`; `a != 0` needs a congruence surrogate                       |
| 5b cofinite route (claim 3)            | gap               | at depth 0 on the `t`-line there is a genus-0 avoiding family, `t = -u^2`                         |

## 1. Torsor: base, existence, specialization

Singular members of the pencil (pencil.py, pencil.out; Singular elimination in the chart
`x_0 = 1`, enough because `A_5` is transitive on the six coordinates, then the singular
locus over each root):

| `theta`                 | `s`             | `t`    | singular locus of the cubic            | fibre of `R_t` |
|-------------------------|-----------------|--------|----------------------------------------|----------------|
| `0`                     | `inf`           | `inf`  | dimension 0, degree 10 (Segre cubic)   | `I_3`          |
| `-6`                    | `0`             | `0`    | dimension 0, degree 6                  | `I_1`          |
| `theta^2-3theta-9 = 0`  | `+-sqrt 5`      | `5`    | a curve of degree 4                    | `I_0^*`        |
| `7theta^2+3theta+9 = 0` | `+-3 sqrt(-3)`  | `-27`  | dimension 0, Jacobian degree 10        | `II`           |
| `inf`, `-3`             | `1`, `-1`       | `1`    | smooth                                 | good           |
| `theta^2+3theta+9 = 0`  | `+-sqrt(-3)`    | `-3`   | smooth                                 | good           |

No other member is singular. So the exclusions `s != 1`, `s^2 != -3` (`mu != 0`) in the
definition of admissible are artefacts of the chart in which the recipe is written, and the
factor `t-5` of the models is geometric: the member at `s^2 = 5` is singular along a quartic
curve (the chordal cubic of a rational normal quartic is the expected identification; only
the dimension and degree are computed here), which is why the family is a quadratic twist
by `t-5`. The member at `s^2 = -27` is singular too, and `R_t` has a fibre of type `II`
there (valuations `(1,1,2)` of `(c_4,c_6,Delta)`): local monodromy of order 6. Astra's list
of branch points omits it.

Statement that is provable (hypotheses explicit).

- Base. `U = P^1_Q - {0, inf, 5, -27}` in the coordinate `t`; `W -> U` the marking double
  cover `s^2 = t`, etale over `U`. Over `W` the cubics are smooth, the Fano scheme
  `S -> W` is smooth projective, `R` is an elliptic curve over `U`.
- Family of cycles. The edge maps are defined at the generic point of `W`; a rational map
  from a smooth scheme over a normal base to an abelian scheme that is defined in
  codimension one extends (BLR 4.4, Theorem 1), so `f^flat: S -> R^5_W` is a morphism over
  `W`, and `Z = Pi(f^flat_*[S] - [-1]_* f^flat_*[S])` is a relative cycle with coefficients
  in `Z_(7)`.
- Class. `Pi` is a relative correspondence, an idempotent on `R pi_* Z/7(3)` with image
  `V[-5]` (the projector needs `1/120`, a unit modulo 7, and `5 < 7`). Hence
  `Pi H^6_et(R^5_W, Z/7(3)) = H^1_et(W, V)`: no separate fibrewise argument is needed. Put
  `c = (1/2) cores_{W/U} cl(Z)` in `H^1_et(U, V)`; `H^1(U,V) = H^1(W,V)^{+-}`. The same
  holds with `Z_7` coefficients (continuous cohomology).
- Specialization at points. For a number field `K` and admissible `t` in `U(K)`,
  `t^* c = cl(X_t) mod 7` in `H^1(K, T_{R_t}/7)`: the Gysin pullback of `[S]` to a fibre is
  the class of the fibre (`S -> W` is smooth), and it commutes with proper pushforward and
  with `Pi`. At the inadmissible points of `U` (`t = 1`, `t = -3`, the finitely many `t`
  where `Phi_s` is inseparable or the incidence open is empty) the paper does not define
  `X_t`; `t^* c` is the class of the cycle built from the extended edge maps.
- Specialization at closed points. The construction spreads over the open subscheme
  `U_int` of `P^1` over `Z[1/N_0]` on which the cubic is smooth and `R` is elliptic
  (`2, 3, 5, 7 | N_0`; the remaining primes of `N_0` are not computed here, and are not
  needed pointwise). For a closed point `x = (p, tbar)` of `U_int` whose markings are
  rational, the Frobenius of `x` in the affine group is `(v, g)` with class
  `[v] in V/(g-1)V = H^1(F_p, V)` equal to the class of the reduced cycle. This is
  Lemma lem:return read in the family; it equals `cl(Xbar_tbar) mod 7` of the paper when
  `tbar` is a good residue (the incidence open is what identifies the reduction of the
  extended maps with the reduced recipe).
- Local criterion. `H^1(F_p, V) = V/(g-1)V`, and `x -> gx + v` has a fixed point exactly
  when `v` is in `(g-1)V`. Correct as claimed.

Repair to the claim: the base, and "specializations are `cl(X_t) mod 7`" only at admissible
`t`. Not checked here: the proof that the edge-map recipe is defined at the generic point
(imported from the companion), and an explicit `N_0`.

## 2. Monodromy

All of the following are proved; the finite facts are in genus.py.

- Geometric linear monodromy is `SL_2(F_7)`. Two proofs. (a) The projective monodromy of
  `R_t` over `U` is the image of the orbifold group of `Y_0(3)`, a conjugate of
  `P Gamma_0(3)`, which maps onto `PSL_2(F_7)`; the central extension `SL_2(F_7)` has no
  proper subgroup mapping onto `PSL_2(F_7)`. (b) The specialization at `t = w` has image
  `GL_2(F_7)` (companion, Proposition "Image modulo seven", for `176c2 = R_w`), so the arithmetic image is `GL_2(F_7)` and the
  geometric image, normal with abelian quotient, contains `SL_2(F_7)`. The twist by `t-5`
  changes nothing: `-1` lies in `SL_2`. The explicit tuple
  `g_0 = [[1,1],[0,1]]`, `g_inf = [[1,0],[-3,1]]`, `g_-27 = [[-1,1],[-3,2]]`, `g_5 = -1`
  has product one in `SL_2(Z)`, the Kodaira classes `I_1, I_3, II, I_0^*` (Euler numbers
  sum to 12) and generates a group of order 336 modulo 7.
- `V = Sym^5` is irreducible with no invariants (the `g_0`-stable subspaces form one chain
  and `g_inf` preserves none of the proper ones); `-1` acts by `-1`, so
  `H^i(SL_2(F_7), V) = 0` (Sah).
- `H^1(pi_1(U_Q), V) -> H^1(pi_1(U_Qbar), V)` is injective: the kernel is
  `H^1(Q, V^geom) = 0`.
- `c != 0`: specialization at the rational point `w` is a homomorphism and
  `w^* c = cl(X_w) mod 7`, which is nonzero because `cl(B) mod 7` is (certificate at 23;
  only global nonvanishing is used). One nonzero specialization is enough.
- Hence `c_geom != 0`, its restriction to the kernel of the linear representation is a
  nonzero equivariant map onto a submodule of the irreducible `V`, and the geometric affine
  monodromy is `V x| SL_2(F_7)` (order `7^6 * 336`); the arithmetic one is
  `V x| GL_2(F_7)`. No gap. Dependence: the certificate at 23 and item 1 at the one point
  `w`.
- For the record: `dim H^1(pi_1(U_Qbar), V) = 12`, and the classes trivial at all four
  punctures form a subspace of dimension 10.

## 3. Genus

Local monodromy of the degree-`N` torsor cover of `P^1_t` (genus.py by Burnside and by
direct cycle enumeration; orbits.rs by the Ergodis orbit compiler; tables agree byte for
byte). For every translation part, up to conjugacy:

| Point    | Linear part            | Translation class       | Order | Orbits  | `N` − orbits |
|----------|------------------------|-------------------------|-------|---------|--------------|
| `t=0`    | regular unipotent      | in `(g-1)V`             | 7     | 16813   | 100836       |
| `t=0`    | regular unipotent      | not in `(g-1)V`         | 7     | 16807   | 100842       |
| `t=inf`  | regular unipotent      | in `(g-1)V`             | 7     | 16813   | 100836       |
| `t=inf`  | regular unipotent      | not in `(g-1)V`         | 7     | 16807   | 100842       |
| `t=5`    | `-1`                   | any (one class)         | 2     | 58825   | 58824        |
| `t=-27`  | order 6, no eigenvalue 1 | any (one class)       | 6     | 19625   | 98024        |

Corrections to the claim.

- Order 49 does not occur: `(v,u)^7` is translation by `(u-1)^6 v`, and `(u-1)^6 = 0` on
  `Sym^5` (one Jordan block of size 6). The two unipotent types differ by 6.
- At `t = inf` the fibre is `I_3`, not `I_3^*`: no central sign.
- `t = -27` is a branch point with contribution 98024; Astra's sum omits it. With three
  points the script reproduces Astra's `12600`.
- Riemann–Hurwitz: `2g-2 = -2N + r_0 + r_inf + 58824 + 98024`, so
  `g = 61612 + 3k`, where `k in {0,1,2}` is the number of cusps at which `c` is ramified
  (nonzero residue in `V/(u-1)V`). **Certified: `g >= 61612`.**
- The bound does not depend on the exact base: at any further removed point the linear
  monodromy is trivial, the local element is a translation, and its contribution is `>= 0`.
- Open: `k`. Nothing topological forces it (the parabolic subspace has codimension 2).
  It is the residue of the normal function at the two cusps of `X_0(3)`.

## 4. Finiteness

- The right cover is the torsor `T -> U` of class `c` itself (degree `7^6`, not its Galois
  closure, not a quotient by the linear part). It is defined over `Q`, and geometrically
  connected because the geometric monodromy contains all translations.
- For a field `K` and `t in U(K)`: the fibre `T_t` is the `V_t`-torsor of class `t^* c`,
  so `T_t(K)` is nonempty exactly when `t^* c = 0`. Correct as claimed.
- **Theorem (provable now).** Assume the certificate at 23 (or any admissible `t_0` over a
  number field with `cl(X_{t_0})` not divisible by 7). For every number field `K` there are
  only finitely many admissible `t in K` with `cl(X_t) in 7 H^1(K, T_{R_t})`. Proof: items
  1–3 and Faltings for `T`. Not effective.
- Upgrade (new, genus.py `torsion_locus`). The class can be nonzero modulo 7 and still
  torsion only if `H^0(K, T_{R_t}/7) != 0`. The stabilizers in `GL_2(F_7)` of nonzero
  vectors of `Sym^5 (x) det^{-2}` are computed exhaustively; the corresponding covers of
  `U` (with the twist by `t-5`) have genus 21, 59 or 177. So for all but finitely many
  `t in K`, `H^1(K, T_{R_t})` is torsion-free, the rational class of `X_t` is nonzero, and
  by Lemma lem:aj (non-CM, which excludes finitely many `t in K`)
  **`Pi Griff^3(R^5_{t,Qbar})_Q != 0` for all but finitely many `t in K`.**
- What this does not give: infinite dimension (that needs the tower and the sibling sign);
  anything uniform in `K`; the classes at the tower parameters `t_m`, whose fields grow
  with `m`; and rational `j` not of the form `J_3(t)` with `t` rational (those need points
  of degree at most 4 on `T`, a different curve problem, not done).

## 5. Claims 2 and 3

Encodability of the certificate conditions for `(p, t mod p)` in one finite Galois cover of
the `t`-line, uniformly in `p`:

- (1) `p = 11 mod 12`: constants `Q(zeta_12)`. Fine.
- (2) good residue: holds for all but finitely many `p` for fixed admissible `t`, **plus**
  `t` a square modulo `p`: the character of `Q(t)(sqrt t)`.
- (3) `3 | a`: Frobenius on the 3-torsion. `a != 0` is **not** a Frobenius condition in a
  finite cover; replace it by a sufficient congruence (`a != 0 mod 7`, true at 23).
- (4) local class: the affine condition of item 1. Fine, given item 1 at closed points.
- (5) sibling sign: fine, **because of Proposition prop:sibling-sign**. The predecessor is
  the Frobenius-fixed root of the cubic `Q_{J_1(t)}(X)/(X-t)`, so no walk around the cycle
  is needed, and the sign is a quadratic character at that root.
- The period of the cycle is not needed at depth 0; it is not encodable in general.

Claim 2 (thin set): holds on the `t`-line (Hilbert irreducibility for the cover over
`Q(t)`, arithmetic group; `C` nonempty by 23 at `t = w`). On the `j`-line it needs repair:
`J_3(Q)` is itself thin, so one must take the Galois closure over `Q(j)` and use
Theorem thm:certificate for the quartic field `Q(t)` at a degree-one place; the condition
"some `F_p`-point `t` over `j` carries a certificate" is a Frobenius condition there. With
that, the set of rational `j` with finite-dimensional summand is thin (stronger than
density one). Not written out; no step looks obstructed.

Claim 3 (cofinite): gap, with a concrete obstruction. The subgroups must be those maximal
among subgroups disjoint from `C`, not maximal subgroups. At depth 0 on the `t`-line one of
them has a genus-0 quotient: for `t = -u^2` and `p = 3 mod 4`, `t` is never a square modulo
`p`, so `(p, t mod p)` is never a certificate. Theorem thm:certificate allows any residue on
the cycle of a certificate, so these `t` may be rescued at depth `m >= 1` (level `3^{m+1}`),
but then `G` grows with the depth and the genus claim is open at every depth.

Sizes. Depth 0 on the `t`-line: `|V x| GL_2(F_7)| = 237180384`, times the mod-3 Borel (12),
`Q(i)`, `sqrt t`, and up to three sign characters at the roots of the cubic: about
`10^11`. On the `j`-line the closure is at most `V^4 x| (GL_2(F_7) x` level-9 and
2-groups`)`, up to about `10^31`; the true `V`-part depends on the relations among the four
classes over one `j`, unknown. Brute-force subgroup enumeration is out; the structure is
tractable: subgroups surjecting onto the linear quotient meet `V^k` in a submodule (a
subspace of `F_7^k`), complements are unique up to conjugacy by Sah when `-1` lies in the linear part, and the rest reduces
to the subgroup lattice of the linear quotient (order about `10^6` at depth 0 on the
`t`-line, within reach of GAP) and Goursat on the `j`-line. Genera then need the branch
cycles of every character and the residues `k` of item 3.

## Mystery ledger

- Settled: why the models carry `t-5` (the member at `s^2 = 5` is singular along a curve).
- Settled: order 49 cannot occur; no sign at infinity.
- Open: the residues of `c` at the cusps (`k`). Gate: a local computation at the Segre
  member and at `theta = -6`.
- Open: relations among the four classes over one `j`. Gate for the `j`-line group.
- Open: whether the depth-0 obstruction `t = -u^2` persists at depth 1.

## Computation bundle (notes/C1377/compute/)

Replay, from the repository root: `bash notes/C1377/compute/replay.sh`; with
`SINGULAR=<path to Singular 4.4.1>` and, inside `nix develop ~/src/ergodis/nix`,
`ERGODIS_RLIB=<libergodis rlib>` for the two optional routes. All four routes were replayed
on 2026-12-06 (Singular 4.4.1, rustc 1.95.0, Ergodis at 17785ddd9e50).

| File         | Role                                                                                              |
|--------------|---------------------------------------------------------------------------------------------------|
| genus.py     | Kodaira types from the model, the tuple, group order, irreducibility, Burnside counts, genus, torsion locus; standard library, exact |
| genus.json   | its output                                                                                        |
| orbits.txt   | orbit table (`point i lambda order orbits`; `group i lambda orbits`), written by `genus.py --table --direct` |
| orbits.rs    | Ergodis route to the same table (independent `Sym^5`, explicit orbit compilation on `7^6` points) |
| pencil.py    | generates the Singular program                                                                    |
| pencil.out   | Singular output: discriminant locus and singular loci                                             |
| SHA256SUMS   | hashes of the above; replay.sh checks them first                                                  |

Ergodis first: orbit counts were done in Ergodis (`group_action::compile_permutation_orbits`)
and cross-checked in Python. The pencil computation is a Groebner elimination over `Q` and
over quadratic fields, which Ergodis does not express; Singular was used. The cross-check
caught one error of mine: a cocycle supported at `t = 0` with value in `(g_0-1)V` is locally
trivial but not a coboundary, and the group is still transitive.

Trust boundary. Certified by computation: the valuations and Kodaira types, the orbit
counts for every translation class, the group order, the stabilizer genera, the discriminant
locus in the chart `x_0 = 1`. Proved in the text above, not machine-checked: the
identification of local monodromy classes with Kodaira types, the family cycle class and its
specialization, the reduction of all translations to class representatives (conjugation by a
translation). Imported: the edge-map construction and the certificate at 23. Negative
statements are bounded as stated: "no other singular member" is for the pencil over
characteristic zero.
