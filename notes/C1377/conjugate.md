# C1377 conjugate-marking certificates

Date: 2026-12-06. Input: notes/C1377/depth1.md (findings E, F and the first open item of its
ledger). Bundle: notes/C1377/conjugate/. Notation of papers/sym5-griffiths-density
(read-only): marking `s`, `t = s^2`, `theta = 6/(s-1)`, cubic `V_s`, Fano surface `S_s`, edge
maps `f_ij`, root model `R_t`, cycles `Z_s` and `X_t = (1/2) tr Z_s`, functional `Theta`,
forms `m_{g,i}`, `D`, space `L`, constants `c_h`, `gamma_s` of the appendix "The certificate
at 23" (Appendix B below). The paper was read in its working-tree state of this date
(it is under revision by another agent; HEAD 22822e60c); the verification package files used
are pinned in INPUTS.sha256. `k = F_p`, `k2 = F_{p^2}`, `F` the `p`-power map on coordinates,
`F_R` the Frobenius endomorphism of `R` over `k`. "Odd coset": the coordinate permutations of
`PGL_2(F_5)` outside `A_5 = PSL_2(F_5)`.

## Verdicts

| # | Finding                                                                                                        | Label                                                                                                   |
|---|----------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| A | For `t` a non-square of `F_p`, `gF` (g odd) is the Frobenius of an `F_p`-form of `V_s`, and of `S_s`           | proved; confirmed by computation                                                                        |
| B | Swap relation `f_ab(gFL) = -F_R f_{g^-1 a, g^-1 b}(L)`: sign `-1`, no constant                                 | proved up to a multiplier and a constant; both fixed by exact computation at each prime used            |
| C | `Theta([X_t]) = gamma_s^2 N / 10`, `N` from the lines fixed by `gF`, g odd, with `chi` of the trace to `F_p`   | proved under H1–H3, given B; the lemmas of Appendix B are transposed to `k2` by reading, not re-audited |
| D | The odd-coset forms `m_{g,i}` have rank 3 and contain `D`, for `p = 2, 3, 4, 5 mod 7`                          | computed                                                                                                |
| E | Fixed-line counts of `gF`, g odd, equal the Lefschetz numbers with `a` replaced by `-a`                        | computed at 11, 17, 23, 47, 53                                                                          |
| F | `N = 6` at `(47, 40)`, `N = 6` at `(53, 2)`, `N = 2` at `(53, 35)`; `N = 0` at `(47, 29)`                      | computed                                                                                                |
| G | `(47, 40)`, `(53, 2)`, `(53, 35)` satisfy every certificate condition with "good residue" read as in section 3 | computed, on the theory C                                                                               |
| H | The obstruction `j = 1728 - 3v^2` of depth1.md (E, F) is an artefact of requiring a rational marking           | follows from G; conditional on C and on the return lemma for conjugate markings (section 3)             |
| I | No test is possible at 11, 17, 23, 29, 41 with this functional                                                 | computed (no eligible residue), see section 2                                                           |

Bottom line. Yes. A residue `t = -3u^2` gives a nonzero local class and a full certificate
at 47 (and at 53), once the good-residue definition admits a marking in `F_{p^2}`. The class
is computed over `F_p` from the lines fixed by `gF` for `g` in the odd coset; no enumeration
over `F_{p^2}` is needed, and the odd coset alone determines the whole form `l_S`, which the
`A_5` system of Appendix B does not.

## 1. Theory

Standing hypotheses for a residue `t` in `F_p`, `p >= 5`, `p != 7`:

- H1. `t` is a non-square, `t(t+27)(t-5) != 0`, `t != -3`, and for a root `s` in `k2` the
  scalars `theta`, `mu`, `theta^3+3theta^2-27theta-54` are nonzero, `V_s` is smooth over
  `k2`, `Phi_s` is separable with nonzero constant term, and the incidence open is nonempty.
  (The other root is `F(s) = -s`; the conditions for it are the conjugates.)
- H2. `7 | #R_t(F_p)`. This is what makes the coordinate read by `Theta` exist.
- H3. `p != 1, -1 mod 7`. `p != 1` is already used in Appendix B (`H^1(k, F_7(1)) = 0`,
  distinct eigenvalues `1, p` of `F_R` on `R[7]`); `p != -1` is new and is the same
  statement over `k2`.

**A. Descent (proved).** By Lemma 2.1 of the Selmer paper an odd `g` maps `V_{-s}` onto
`V_s`, and `F` maps `V_s` onto `V_{-s}`. So `gF` is a Frobenius-semilinear bijection of
`V_s(kbar)` with `(gF)^n = F^n` for `n` the order of `g`: it is the Frobenius of an
`F_p`-form of `V_s`, the cubic cut on `U_g = {v : gF(v) = v}`. On `U_g` the form
`p_3 + theta g_3` is multiplied by `1 + F(theta)/3` under `p`-th powers, so it is a scalar
times a form with coefficients in `F_p` (conj.py asserts this after dividing by a
coefficient). A line is fixed by `gF` exactly when it is an `F_p`-line of this twisted
cubic. As a morphism, `Psi_g = g o Fr` with `Fr: S_s -> S_{-s}` the relative Frobenius is a
`k2`-endomorphism of `S_s` with zero differential and `Psi_g^2 = g^2 F^2`.

**B. Swap relation.** For `g` odd and labels `a != b`, on `S_s`:

    f_ab o Psi_g = - F_R o f_{g^-1 a, g^-1 b}.

Structure (proved, in characteristic zero for a lift `s` in `Z_{p^2}` with `R_t` without
complex multiplication): the maps `m_ab = f^{(s)}_{g a, g b} o g` on `S_{-s}` are
`A_5`-equivariant in the same way as the `f^{(-s)}_ab`, so `m_45^*` and `f^{(-s)*}_45` both
map `H^1(R)` into `(e_4 - e_5) (x) U`, and `m_45 = alpha f^{(-s)}_45 + c` with `alpha`
rational and `c` a constant. `g` is an isomorphism of cubic threefolds, so it respects the
polarization, and Lemma lem:cert-degree (`c_s` in `+-{1,2,4,8,16}`) gives `alpha^2 = c_s / c_{-s}`, so
`alpha` is in `+-{1/4, 1/2, 1, 2, 4}`. The relation reduces modulo `p`, and `F` carries the
recipe at `s` to the recipe at `-s`.

Sign and constant (computed). In the reduction, the relation with `alpha = -1`, `c = O` is
verified on sampled lines for all ordered pairs. If `alpha = n_2/n_1` were not `-1`, two
verified lines `L, L'` would give `(n_1 + n_2)(f(L) - f(L')) = O` with `n_1 + n_2` a nonzero
divisor of 120; the outputs record pairs with `120 (f(L) - f(L')) != O` (`separating_pairs`)
in every run. Then `c = O` by one evaluation. So B holds over `k2` at each residue computed.
Not done: a symbolic proof in the generic family, which would make B independent of `p`.

Two consequences. (i) `Pi f^{(-s)}_*[S_{-s}] = (-1)^5 det(g|W) Pi f^{(s)}_*[S_s]` as classes,
and `det(g|W) = -1` (an odd `g` is an odd permutation of the six labels), so `[Z_{-s}] =
[Z_s]`: this is the equality `N_3 = N_{-3}` of Appendix B, and with the opposite sign the
half trace would vanish identically. (ii) `gF` acts on `H^1(S_s) = W (x) H^1(R)` by
`-g^{-1} (x) F_R^*`, so its Lefschetz number is the one of Appendix B with `a` replaced by
`-a` (finding E; an independent confirmation of the sign).

**Triangle relation.** Appendix B, Lemma lem:cert-edge(3) kills the constant `f_ij + f_jl + f_li` by
"`R(k)` has odd order". Here `R(k2)` contains `R[2]`, so that argument is not available. The
sum is still constant on `S_s` (it induces zero on `H^1`), so one evaluation per `A_5`-orbit
of triples decides it; conj.py evaluates it on sampled lines for triples of both orbits,
with no failure. Proved for each residue computed, by that evaluation.

**C. The formula.** Let `x, y` be the classes of Appendix B on `R` over `k` (H2, H3), and
`vartheta = x x x y y`.

1. Trace reduction (proved). `X_t = (1/2) pi_* Z_s` for `pi: R^5_{k2} -> R^5_k`, so by the
   projection formula `Theta([X_t]) = (1/2) Theta_2([Z_s])`, where `Theta_2` is the integral
   over `R^5_{k2}` against the restriction of `vartheta`, and `H^1(k2, F_7) = H^1(k, F_7)`
   by corestriction (evaluation at the respective Frobenius). For a point `Q` of `R` over
   an extension `k'` of `k2`, `cores_{k'/k2} Q^* x = chi(Tr_{k'/k} Q)`: the trace goes down
   to `k`.
2. Value (proved; Lemma lem:cert-value over `k2`, which needs `H^1(k2, F_7(1)) = 0`).
   `Theta_2([Z_s]) = (1/5) D(l_S)`, `l_S(a_1 ^ ... ^ a_5) = integral over S_s / k2`, with
   `x_i = f_i5^* x`, `y_i = f_i5^* y`.
3. Diagonal (proved; Lemma lem:cert-diagonal over `k2`, verbatim: it uses only the
   `A_5`-action on `S_s` and Lemma lem:cert-cohomology for the one marking `s`, a statement in characteristic zero over
   `Z_{p^2}`). Normalization: the same `gamma_s^2` in `{1, 2, 4}`; no new degree lemma.
4. Fixed lines (proved, given B). Pull the diagonal identity back along `(1, Psi_g)` for
   `g` odd, cup with `x_i`, integrate. Left side: `(1 x h) o (1, Psi_g) = (1, Psi_{hg})`,
   the intersections are transversal, so with

       sigma_{g,i} = sum over L in S_s(kbar), gF(L) = L, of f_i5(L)   in R(k2),
       b_{g,i}     = sum over h in A_5 of c_h chi(Tr_{k2/k} sigma_{hg,i}),

   the integral is `b_{g,i}`. Right side: by B, `Psi_g^* x_j = -(x_{g^-1 j} - x_{g^-1 5})`
   and `Psi_g^* y_j = -p (y_{g^-1 j} - y_{g^-1 5})`; the two signs cancel in the exterior
   square, so `Psi_g^*` acts on the classes `xi_beta` by the same
   `tau_g = wedge^2(g^-1|W_x + p g^-1|W_y)` as in Appendix B, now with `g` odd. Hence

       m_{g,i}(l_S) = gamma_s^2 b_{g,i}     for all odd g, 0 <= i <= 4.

5. Conclusion. With `v` such that `sum v_{g,i} m_{g,i} = D` on `L` (finding D) and
   `N = sum v_{g,i} b_{g,i}`:

       Theta([X_t]) = gamma_s^2 N / 10.

   One term, not a sum of two: nonvanishing is `N != 0`, and the argument "`-1` is not a
   square modulo 7" of Appendix B is not needed. The extension of `sigma` from class
   representatives is the same conjugation rule, for conjugation by `A_5`.

**Which coordinate.** With eigenvalues `1, p` of Frobenius on `R[7]`, the eigenvalues on
`Sym^5 T(-2)/7` are `p^{3-i}`, `0 <= i <= 5`. `Theta` reads the coordinate `i = 3` (type
`x^2 y^3`, test class of type `x^3 y^2`), as before. At 47 (`p = 5 mod 7`, of order 6) the
local group is a line and `Theta` is injective on it; at 53 (`p = 4 mod 7`, of order 3) it
is a plane and `Theta` reads one coordinate. The fixed-point set of the swap is not what
selects the coordinate: the class `[Z_s]` in `H^1(k2, T/7)` is invariant under
`Gal(k2/k)` by B(i), and `Theta` reads its `Frobenius = 1` part. The part on which Frobenius
is `-1` is read by the same formula with the anti-trace `sigma - F(sigma)` and a character
of the quadratic twist; it must vanish (control 4 below).

**Zero check on the formula's own terms.** If `7` divides `#R^tw(F_p)` instead, the
anti-trace version of step 4 computes the pairing of the invariant class `[Z_s]` with an
anti-invariant test class, which is zero. This is the form in which "zero where the group
read by the functional vanishes" can be tested: the coordinate `i = 3` of the local group of
`R_t` over `k` vanishes there.

## 2. Computation

Eligible residues (candidates.json, sibling.json; class `Prime` of depth1/scan.py). For
`p = 2 mod 3` every non-square is `-3u^2`. Required: H1 scalars, H2, condition (T), on a
cycle of `f`, sibling sign `-1` (closed form and direct count over `F_{p^2}`), H3.

| p  | p mod 7 | eligible non-square residues | note                                                             |
|----|---------|------------------------------|------------------------------------------------------------------|
| 11 | 4       | none                         | no non-square `t` with `7` dividing `#R_t` or `#R_t^tw`          |
| 17 | 3       | none                         | same                                                             |
| 23 | 2       | none                         | same                                                             |
| 29 | 1       | none                         | same; H3 fails as well                                           |
| 41 | 6       | none                         | only supersingular residues (`a = 0`); (T) and H3 fail           |
| 47 | 5       | 29, 40                       | one cycle `40 -> 33 -> 43 -> 29 -> 31 -> 23`, `a = 6`, `#R = 42` |
| 53 | 4       | 2, 35                        | one cycle `2 -> 23 -> 35 -> 14`, `a = 12`, `#R = 42`             |
| 59 | 3       | none                         |                                                                  |

So the primes named in the task carry no residue on which the functional is defined; the
geometry (A, B, E) was tested at 11, 17, 23, and the class at 47 and 53.

Evaluator: conj.py. From detector-23 it imports gf.py, a5.py, detector_la.py and the
prime-independent parts of geometry.py unmodified; `twisted_cubic`, `enumerate_lines` and
the edge evaluator are copies with the prime as a parameter and `theta` in `F_{p^2}`. For a
class representative `g` of order `n` the field is `F_{p^{2n}}`.

Controls.

1. Old route at 23 through the new code (rational mode, `s = 3, -3`): fixed-line counts,
   the five rows of `log sigma`, the incidence-open counts and `N_3 = N_{-3} = 5` equal
   the published results.json and certificate.json (check.py compares them).
2. Lefschetz numbers for `gF`, `g` odd, on all three classes (cycle types `411`, `222`, `6`
   on the six labels), in every run:

   | p, t   | a   | `411` | `222` | `6`  |
   |--------|-----|-------|-------|------|
   | 11, 2  | -6  | 61    | 177   | 219  |
   | 17, 3  | 6   | 415   | 195   | 201  |
   | 47, 40 | 6   | 2545  | 2085  | 1911 |
   | 53, 2  | 12  | 3511  | 2139  | 2253 |
   | 47, 22 | -6  | 1969  | 2661  | 2487 |
   | 53, 18 | -12 | 2215  | 3435  | 3549 |

   Each equals `1 + a c + (a^2 c^2 - c_2 (a^2 - 2p))/2 + p a c + p^2`, `c = #Fix(g) - 1`,
   `c_2 = #Fix(g^2) - 1`.
3. Swap relation with sign `-1` on every tested instance, separating pairs present, and
   triangle relation without failure, in every run (out/*.json, `swap_relation`,
   `triangle_relation`).
4. Predicted zero: at `(47, 22)` and `(53, 18)`, where `7 | #R^tw`, the anti-trace version
   gives a consistent system with nonzero right-hand side and nonzero `l`, and `N = 0`.
5. The system `m_{g,i}(l) = b_{g,i}` (all odd `g`, all `i`; rank 3) is consistent in every
   run, and there are no conflicts in the extension by conjugation.
6. Choice of the root: with `-s` in place of `s` in every field the traced points, `l` and
   `N` are unchanged (`conjugate-47-40-neg`, `twist-47-22-neg`).
7. Smoothness of `V_s` over the closure, by a Gröbner basis with `theta` as a variable
   (smoothness.py), with the two rational markings at 23 and two singular members as
   positive and negative controls.

Results (`log` = `chi` of the traced sums, `i = 0..4`; `chi` as in run.py).

| p, t   | `411`     | `222`     | `6`       | `l_S` on the basis of `L` | N | consistent |
|--------|-----------|-----------|-----------|---------------------------|---|------------|
| 47, 29 | 6 6 5 5 0 | 6 0 6 6 0 | 6 0 6 0 6 | 0 4 6                     | 0 | yes        |
| 47, 40 | 3 3 6 6 0 | 3 0 3 3 0 | 0 0 0 0 0 | 2 2 3                     | 6 | yes        |
| 53, 2  | 6 6 5 5 0 | 5 0 5 5 0 | 3 0 3 0 3 | 2 2 3                     | 6 | yes        |
| 53, 35 | 1 1 2 2 0 | 2 0 2 2 0 | 0 0 0 0 0 | 3 5 4                     | 2 | yes        |

So `Theta([X_40]) = 2 gamma^2` at 47, `2 gamma^2` at `(53, 2)` and `3 gamma^2` at
`(53, 35)`, all nonzero; at `(47, 29)` the value is zero, and since the local group at 47
is a line, the class of `X_29` is divisible by 7 there (it need not vanish 7-adically).

## 3. Decision

A `t = -3u^2` residue gives a nonzero local class and a certificate: `(47, 40)`.

| Condition          | Fact at `(47, 40)`                                                                 | Source                      |
|--------------------|------------------------------------------------------------------------------------|-----------------------------|
| (1)                | `47 = 2 mod 3`                                                                     |                             |
| (2) scalars        | H1 scalars nonzero for `s` in `F_{47^2}`; `Phi_s` separable, nonzero constant term | out/conjugate-47-40.json    |
| (2) smooth cubic   | Gröbner basis over `F_47[theta]/(mu)`                                              | smoothness.json             |
| (2) incidence open | nonempty: the recipe is defined with `r != 0` on fixed lines of each class         | out/conjugate-47-40.json    |
| (3)                | `a = 6`, `#R = 42`; the only trace with `j = 1728` is `0`                          | sibling.json                |
| (4)                | `N = 6`, so `Theta != 0`                                                           | out/conjugate-47-40.json    |
| (5)                | predecessor 23, siblings outside `F_47`, counts `2152 = p^2 + 1 + (a^2 - 2p)`      | sibling.json (direct count) |

The same table holds at `(53, 2)` and `(53, 35)` (`a = 12`, traces with `j = 1728` are
`+-4, +-14`).

What changes in the certificate definition, precisely:

1. Definition def:good-residue. Drop "`w = s^2` for some `s` in `F_p`". Require the listed
   conditions for the roots `s` of `X^2 - w` in `F_{p^2}`; `s^2 != -3` becomes the effective
   exclusion `w != -3`; smoothness of `V_s` is over `F_{p^2}`. Put
   `X_w = (1/2) tr Z_s` over the marking algebra `F_p[s]/(s^2 - w)`, which is the paper's
   own definition of `X_t` in characteristic zero (cycles.tex), and is
   `(1/2)(Z_s + Z_{-s})` when `w` is a square.
2. Lemma lem:return, for `w` a non-square: the markings of `t` lie in the unramified
   quadratic extension of `K_v = Q_p`; Proposition prop:specialization over `Z_{p^2}` gives
   `cl(Z_s) = inf cl(Z_s mod p)` over `Q_{p^2}`, and corestriction to `Q_p`, which commutes
   with inflation along an unramified extension, gives
   `loc_v cl(X_t) = inf cl(X_w)`. Sketch only; the corestriction step is standard but is
   not in the paper.
3. Definition def:certificate and Theorem thm:certificate: unchanged. In the proof the
   marking enters only through condition (2) and Lemma lem:return (the proof was read for
   this; the lemmas it cites were not re-read).
4. How (4) is certified at a conjugate residue: `N != 0` from the odd coset, under H2, H3.
   For rational markings Appendix B stays as it is.

Consequence for depth1.md. Theorem E there used "`w` is a square by condition (2)". With
item 1 that step is gone, and the family is reached: every `v`-integral `t` with residue in
`{40, 33, 43, 29, 31, 23}` modulo 47 and `R_t` without complex multiplication satisfies the
conclusion of Theorem thm:certificate. All six residues are non-squares, so these `t` are
of the form `-3u^2` locally, and they include the rational members `t = -3u^2` for
`u = +-6, +-8, +-10, +-14, +-16, +-21 mod 47`. Smallest: `t = -108` (`u = 6`),
`j = -3472875/4 = 1728 - 3 (1077/2)^2`, not integral, so no complex multiplication.
Likewise `u = +-13, +-15, +-18, +-21 mod 53`. Each member of the family still needs its own
prime (thin-set statement), but there is no longer a family that no certificate reaches for
the reason of E. The statement "the cofinite statement is false for the method" in depth1.md
holds for the definition as printed and not for the extended one.

Cheap scan of the family (family.json; all conditions except smoothness, `Phi_s` and
`N != 0`, for `p <= 600`, `p != +-1 mod 7`): every `u = 1..40` has a prime at which `-3u^2`
lies on the cycle of a cheap conjugate certificate, except `u = 1, 3, 9`, which are the
inadmissible `t = -3`, the singular `t = -27`, and `t = -243` with `j = -12288000` (complex
multiplication). Conjectured with this evidence: the family has no member that the extended
method misses for a structural reason.

Not decided here: whether some other family avoids all extended certificates. The new
method needs `7 | #R_w(F_p)` with `w` a non-square, which forces `a = 0 mod 6` (one rational
point of order 2, and (T)); no further obstruction was looked for.

## 4. Mystery ledger

- Settled: the correct formula uses fixed points of `gF`, `g` odd, over `F_p`, not of `F^2`;
  the trace to `F_p` enters through `chi(Tr sigma)`.
- Settled: normalization and degree lemma are unchanged (one marking over `Z_{p^2}`).
- Settled by computation: the sign in B is `-1`; with `+1` the half trace would be zero.
- Surprising, found without looking for it: for `p = 3, 5 mod 7` the `A_5` forms of
  Appendix B span a plane that does not contain `D` (la_odd.json), so the printed route
  cannot decide (4) for a rational marking at such primes (17, 47, 59, ...); the odd coset
  has rank 3 for every class of `p`. Not followed up; belongs in the lane's discovery track
  (outside this card's write path).
- Open: `N = 0` at `(47, 29)` and `N != 0` at `(47, 40)` on one cycle; no relation between
  the classes along a cycle is known (same open item as in depth1.md for 53).
- Open: `l_S = (2, 2, 3)` at both `(47, 40)` and `(53, 2)`, and the all-zero row of the
  6-cycle class at `(47, 40)` and `(53, 35)`; nothing is claimed from these.
- Open: a symbolic proof of B in the generic family; the case `p = -1 mod 7`.
- Gate for promotion to the paper: a line-by-line transposition of Appendix B to `k2` (the
  places where 23 or the odd order of `R(k)` is used are listed in section 1), the return
  lemma of section 3, and a cold read. No genuine mystery remains about the question asked.

## 5. Bundle (notes/C1377/conjugate/)

Replay, from the repository root, with a Python that has NumPy and SymPy (the `detector`
shell of the paper's flake):

    cd papers/sym5-griffiths-density && nix develop "path:$PWD#detector" -c \
        bash ../../notes/C1377/conjugate/replay.sh

It checks both manifests, regenerates every output in a temporary directory, compares byte
for byte, and reruns check.py. About six minutes of wall time on twelve cores; the largest
single run takes under six minutes and under 1 GiB.

| File                   | Role                                                                                   |
|------------------------|----------------------------------------------------------------------------------------|
| candidates.py, .json   | eligible non-square residues for `5 <= p <= 60`                                        |
| sibling.py, .json      | conditions (1), (3), (5) at the four candidates, sibling condition by direct count     |
| family.py, .json       | cheap conjugate certificates for `t = -3u^2`, `u = 1..40`, `p <= 600`                  |
| la_odd.py, la_odd.json | forms `m_{g,i}` for the odd coset; rank and `D` for each class of `p` modulo 7         |
| smoothness.py, .json   | smoothness of `V_s` over the closure of `F_p`, with controls                           |
| conj.py                | the evaluator (modes `conjugate`, `rational`, `geometry`; options `--twist`, `--neg`)  |
| runs.txt, runall.sh    | the list of runs and the parallel driver                                               |
| out/*.json             | one output per run                                                                     |
| check.py, summary.json | assertions over all outputs (controls 1–7) and the compact summary                     |
| INPUTS.sha256          | hashes of the read-only files of the paper package and of depth1/scan.py that are used |
| SHA256SUMS, replay.sh  | manifest of the bundle and the replay                                                  |

Tool choice. Ergodis was not used and was not tried: the computation is arithmetic in
`F_{p^4}`, `F_{p^8}`, `F_{p^12}`, elliptic-curve sums over those fields, and a rerun of the
paper's own Python pipeline so that the control against the published row at 23 is a
comparison of like with like; the card notes that Ergodis has no elliptic arithmetic over
`F_{p^2}`. This is a recorded deviation from the Ergodis-first rule. Sage and PARI were not
needed.

Trust boundary. Certified by exact computation (Python integers, NumPy integer arrays,
SymPy Gröbner bases over prime fields): everything in the outputs, including the
completeness of the line enumeration (every `F_p`-line of the twisted cubic has an
`F_p`-point, and all lines through each point are tried) and its agreement with the
Lefschetz numbers. Proved in the text: A, the structure part of B, C given B. Computed, not
proved in general: the sign and constant in B, and the triangle constant, each at the
residues run. Not certified: the transposition of the lemmas of Appendix B from `F_23` to
`F_{p^2}` beyond the reading in section 1; the return lemma for conjugate markings; that
`chi`'s normalization matters (it does not: `N` scales by a unit). Independent
cross-checks: controls 1, 2, 4, 5, 6. No independent implementation of the conjugate
evaluation exists; the nearest substitute would be the enumeration over `F_{p^2}` of the
lines fixed by `hF^2`, `h` in `A_5`, which is out of budget at 47. Negative statements are
bounded: "no eligible residue" is for the primes of the table and the stated conditions.
