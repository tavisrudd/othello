# C1378 audit of the conjugate-marking certificates

Date: 2026-12-06. Object under audit: notes/C1377/conjugate.md and its bundle
notes/C1377/conjugate/ (commit 8ed7b1472). Read-only inputs: papers/sym5-griffiths-density
(working tree of this date; appendix-certificate.tex, appendix-fano.tex, cycles.tex,
machinery.tex, certificates.tex), ~/src/math-papers/sym5-fano-selmer section 2, the audits
notes/C1375/redteam-appendix-certificate.md and redteam-detector-proof.md. Bundle of this
audit: notes/C1378/bundle/ (section 6). Notation of the paper and of conjugate.md:
`k = F_p`, `k2 = F_{p^2}`, `F` the `p`-power map on coordinates, `F_R` the Frobenius
endomorphism of `R = R_t` over `k`, `s^2 = t` with `t` a non-square of `k`, `Psi_g = g o Fr`
for `g` in the odd coset `PGL_2(F_5) \ A_5`, `Fr: S_s -> S_{-s}` the relative Frobenius.
"Appendix B" is appendix-certificate.tex; labels are the paper's.

Labels used: **proved** (argument written here, with any finite check named),
**computed** (exact computation, committed), **conjectured with evidence**, **refuted**.

## 0. Verdicts

| #  | Statement                                                                                                          | Label                                                                            |
|----|--------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| 1  | Swap relation `f_ab o gF = -F_R o f_{g^-1 a, g^-1 b}` in the generic family and at every good residue, no constant | proved (2.2); sign pinned by Theorem thm:cert23 or by one exact evaluation       |
| 2  | Triangle relation `f_ij + f_jl + f_li = O` at every admissible marking and every good residue, any `p`             | proved (2.3); replaces "`R(k)` has odd order"                                    |
| 3  | Each lemma of Appendix B over `k2` for a conjugate marking                                                         | holds, with the repairs of section 1                                             |
| 4  | `Theta([X_t]) = gamma_s^2 N / 10`, `N` from the odd coset, `chi` of `Tr_{k2/k}`                                    | proved under H2 and `p != 1 mod 7`                                               |
| 5  | Hypothesis `p != -1 mod 7` of conjugate.md (H3)                                                                    | not needed for the formula (1.6); refuted as a necessary hypothesis              |
| 6  | Return lemma for conjugate markings                                                                                | proved (section 3), by restriction, without corestriction                        |
| 7  | Good-residue conditions: `mu`, the cubic in `theta`, separability and constant term of `Phi_s` are redundant       | proved (3.1, identities over `Q(s)`)                                             |
| 8  | Smoothness of `V_s` is equivalent to `t(t-5)(t+27) != 0`                                                           | conjectured with evidence (3.1)                                                  |
| 9  | `(47, 40)`, `(53, 2)`, `(53, 35)` satisfy the five certificate conditions under the definition of section 3        | computed, independently of the C1377 code, on the theory 1-6                     |
| 10 | Rows `chi(Tr sigma)` and `N` of conjugate.md at `(47,29)`, `(47,40)`, `(53,2)`, `(53,35)`                          | reproduced up to the choice of `chi`                                             |
| 11 | "`X_29` at 47 is divisible by 7, it need not vanish 7-adically" (conjugate.md, section 2)                          | refuted: `H^1(F_47, T_R)` has order 7, so `cl(X_29) = 0` (4.3)                   |
| 12 | "`alpha` in `+-{1/4, 1/2, 1, 2, 4}`" (conjugate.md, B)                                                             | sharpened: `alpha = +-1` since `c_s = c_{-s}`                                    |
| 13 | Shape of the rows (`a a b b 0`, `c 0 c c 0`, `c 0 c 0 c`), listed as open in conjugate.md; in fact `b = 2a`        | proved (4.4): centralizer and swap                                               |
| 14 | `A_5` forms of Appendix B miss `D` for `p = 3, 5 mod 7`; odd coset has rank 3 with `D` for `p = 2..5`              | computed again, independent code; odd coset for `p = 6`: rank 2, `D` in the span |
| 15 | `l_S` lies in the `(-1)`-eigenplane of the outer involution on `L`                                                 | proved (4.5); all computed `l_S` do                                              |
| 16 | `r2 = kappa_p r4`, hence `N = u_p (r4 - r6)` (row parameters of 4.4)                                               | conjectured with evidence (40 of 40)                                             |

Bottom line: no error was found in the results of conjugate.md. Two statements of its text
are corrected (11, 12), one hypothesis is removed (5), and the three items it left open as
"not proved" (sign and constant of the swap relation, triangle constant, return lemma) are
proved here.

## 1. Appendix B transposed to a conjugate marking

Standing data: `p >= 5`, `p != 7`, `t` in `F_p` a non-square with
`t(t+27)(t-5)(t+3) != 0`, `s` in `k2` with `s^2 = t`, `V_s` smooth, incidence open
nonempty (the good-residue conditions of section 3). Hypotheses of the computation:

- H2: `7 | #R_t(F_p)`.
- H3': `p != 1 mod 7`.

### 1.1 Setting, twists, test class (subsection "Setting and the test class")

Holds, with `23` replaced by `p`. What is used about `p`: `H^1(k, F_7(1)) = 0`, that is H3',
for the uniqueness of the lift `y` and for `F_R^* y = p y`; H2 for the existence of `chi`
and hence of `x`; the eigenvalues `1, p` of `F_R` on `R[7]` are distinct by H3'. The
sentence "vanish unless `3 | r`" is specific to 23 and is not used beyond `r = 1`.
The classes `x, y` and `vartheta` are defined over `k`, not over `k2`; everything over `k2`
uses their restrictions. `F_R^* x = x`, `F_R^* y = p y`, additivity
`mu^* = pr_1^* + pr_2^*` and `[-1]^* = -1` hold over `k` and restrict.

Formula (eq:cert-restriction) is used in this form: for `Q` in `R(k')`, `k'` an extension of
`k2`, the corestriction to `k2` of `Q^*(x|k2)`, read in `H^1(k2, F_7) = F_7` by evaluation
at the Frobenius of `k2`, is `chi(Tr_{k'/k} Q)`. Proof: `cores_{k'/k} = cores_{k2/k} o
cores_{k'/k2}`, and `cores_{k2/k}` is the identity under evaluation at the two Frobenius
elements (the transfer of `phi` is `phi^2`). Proved.

### 1.2 Trace reduction

`X_t = (1/2) pi_* Z_s` for `pi: R^5_{k2} -> R^5_k` (this is the paper's definition of the
direct cycle over the marking algebra). Projection formula:
`Theta([X_t]) = (1/2) cores_{k2/k} Theta_2([Z_s]) = (1/2) Theta_2([Z_s])`,
`Theta_2(a) = int_{R^5_{k2}} a u vartheta|k2`. Proved. So only the one surface `S_s` over
`k2` enters, and the value is one term; the argument "`-1` is not a square modulo 7" of the
proof of Theorem thm:cert23 has no counterpart.

### 1.3 Edge maps (Lemma lem:cert-edge)

(1), (2): hold over `Z_{p^2} = W(k2)` with the units of section 3; the proof is the one of
Lemma lem:return, see section 3. (3): the first two relations hold as stated (for `g` in
`A_5`). The triangle relation needs a **repair**: the paper's argument is "`R(k)` has odd
order", and `R_t(k2)` contains `R[2]` here (and already `R_t(F_p)` has even order for every
non-square `t`). Repair: Proposition 2.3 below; the constant is zero in the generic family,
hence at every good residue, for every `p`. The same repair serves rational markings at
primes where `#R(F_p)` is even, which the paper's argument does not cover.

### 1.4 Degree lemma (Lemma lem:cert-degree) and the scale `gamma_s^2`

Holds unchanged: it is a statement about a complex admissible `s`, applied to a lift of
the marking in `Z_{p^2}` embedded in `C`. `gamma_s = c_s / 2` is a unit of `Z_7`, so
`gamma_s^2` is in `{1, 2, 4}`; only one marking enters (1.2), so nothing has to be compared.
For the record, `c_s` does not depend on `s`: the polarization form `E` and the maps
`f_45^*` on `H^1` are flat in the family over the admissible locus of the `s`-line over
`C`, which is connected, and `c_s` is an integer. In particular `c_s = c_{-s}`, with the
same sign. This is used in 2.2 and gives `gamma_s^2 = gamma_{-s}^2`, the statement of
Remark rem:cert-gamma. Proved (given the paper's lemma).

### 1.5 Cohomology of the Fano surface (Lemma lem:cert-cohomology) and the diagonal (Lemma lem:cert-diagonal)

(1) for `g` in `A_5`: holds over `k2` (uses 1.3 and additivity). The Frobenius statements
are replaced by: for `g` odd,

    Psi_g^* x_j = -(x_{g^-1 j} - x_{g^-1 5}),   Psi_g^* y_j = -p (y_{g^-1 j} - y_{g^-1 5}).

Proof: `f_j5 o Psi_g = [-1] o F_R o f_{g^-1 j, g^-1 5}` as `k2`-morphisms (Theorem 2.2;
`Psi_g` is `k2`-linear because `S_s^{(p)} = S_{-s}`), then 1.1 and the triangle relation.
(2), (3): geometric statements, hold by the lift over `Z_{p^2}`; Collino's theorem and the
rank 45 of `I_0` (recomputed, out/spans.json) are used as in the paper.

Arithmetic diagonal: holds verbatim over `k2`. The group `A_5` acts on `S_s` over `k2`,
the two idempotents commute with the Frobenius of `k2`, and the Schur argument does not
see the field. No hypothesis on `p` is used here (in particular not `p != -1 mod 7`).

### 1.6 Fixed lines (Lemma lem:cert-fixed) for the odd coset

Statement: for `g` odd and `0 <= i <= 4`,

    m_{g,i}(l_S) = gamma_s^2 b_{g,i},
    b_{g,i} = sum_{h in A_5} c_h chi(Tr_{k2/k} sigma_{hg,i}),
    sigma_{g,i} = sum_{L in S_s(kbar), gF(L) = L} f_i5(L) in R(k2),

with `tau_g = wedge^2(g^-1|W_x + p g^-1|W_y)` in the definition of `m_{g,i}`. **Holds.**
Line by line:

- `(1 x h) o (1, Psi_g) = (1, Psi_{hg})` and `{hg}` is the odd coset.
- Transversality: `Psi_g` factors through a Frobenius, its differential is zero, the graph
  is transversal to the diagonal, `Fix(Psi_g)` is finite and reduced; its geometric points
  are the lines with `gF(L) = L`. The set is stable under `F^2`, because
  `gF(F^2 L) = F^2(gF L)`, so `sigma` is in `R(k2)`.
- Left side: for a closed point `P` of `Fix` with residue field `k'` and a geometric point
  `L` over it, 1.1 gives `int x_i u [P] = chi(Tr_{k'/k} f_i5(L))`, and
  `Tr_{k'/k} f_i5(L) = sum over the F^2-orbit of L of (f_i5 + F_R f_i5)`. Summing over the
  closed points: `chi(sigma + F_R sigma) = chi(Tr_{k2/k} sigma)`.
- Right side: by 1.5 the two signs cancel in every `xi_beta` (types `xx`, `xy`, `yy`), so
  `Psi_g^*` acts by `tau_g`; the count of factors `y` is preserved.
- Value: `Theta_2([Z_s]) = (1/5) D(l_S)` (Lemma lem:cert-value over `k2`). The paper's
  proof uses `H^1(k, F_7(1)) = 0` to say that the base-point translation leaves the `y_i`
  unchanged; over `k2` this is `p^2 != 1 mod 7`, the origin of H3 in conjugate.md.
  **Repair, which removes the hypothesis:** the translation replaces `y_i` by
  `y_i - eps'_i` with `eps'_i` in `H^1(k2, F_7(1))`; a term with one `eps'` is `eps'` times
  a geometric integral `int x_a x_b x_c y_d = gamma^2 I_0(x_a ^ x_b, x_c ^ y_d)`, and every
  term of (eq:cert-I0) contains a factor `omega(x, x) = 0`. Terms with two classes from
  the base vanish. So the lemma holds for every `p != 1 mod 7`. Proved.
- Conclusion: with `v` such that `sum v m = D` on `L`, `Theta([X_t]) = gamma_s^2 N / 10`,
  `N = sum v b`. The existence of `v` is the linear algebra of out/spans.json: for the
  odd coset, `D` is in the span for `p = 2, ..., 6 mod 7` (rank 3 for `2..5`, rank 2 for 6).

Remark on a direct check of the swap relation at fixed lines: if `gF(L) = L` then
`F_R f_i5(L) = -f_{g(i), g(5)}(L)`, so `Tr sigma_{g,i} = sum_L (f_i5 - f_{g(i),g(5)})(L)`.
conjcert.gp tests the first identity at every fixed line with the right side evaluated by
the recipe: 0 failures in all runs (section 4).

### 1.7 Which coordinate

With eigenvalues `1, p` of `F_R` on `R[7]`, Frobenius acts on the six eigenlines of
`Sym^5 T_7(-2)/7` by `p^{i-2}`, `0 <= i <= 5`, and `H^1(F_p, T/7)` is the sum of those
with `p^{i-2} = 1`. `Theta` pairs with a class of type `x^3 y^2` and reads the line
`i = 2` (type `x^2 y^3` in the appendix's count of factors `x`), which is present for
every `p`. The class of `X_t` is by construction a class over `F_p` (it is
`(1/2) cores` of the class of `Z_s`), so no choice of a "Frobenius-fixed part" is made:
the swap is already inside the definition of `X_t`. At 47 (`p` of order 6 modulo 7) the
group `H^1(F_47, T/7)` is this line alone and `Theta` is injective on it; at 53 (order 3)
it is a plane (`i = 2, 5`) and `Theta` reads one coordinate; for `p = -1 mod 7` it has
dimension 3 (`i = 0, 2, 4`). Proved.

### 1.8 Are H2 and H3 the right hypotheses

- H3' (`p != 1 mod 7`) is needed by the construction of `y`. `p != -1 mod 7` is not needed
  (1.6). It is vacuous in practice at small primes: with (T) and H2, `p = -1 mod 7` forces
  `42 | a`, `a != 0`, so `p > 441`. The only tests at such primes below 110 are the
  supersingular residues at 41 and 83 (`a = 0`, not certificates): there the 300 equations
  (rank 2) are consistent in all 13 cases (out/summary.json, 4.5), which is the prediction of
  1.6 at `p = -1 mod 7` and would be unexplained if the formula failed there.
  Computed, in support of the proof.
- H2 is a hypothesis of this functional, not of condition (4): `x` exists only if `F_R`
  has the eigenvalue 1 on `R[7]`. With (T) and a non-square `t` it means `6 | a` and
  `a = p + 1 mod 7`. When `7` does not divide `#R_t(F_p)` the group `H^1(F_p, T/7)` can
  still be nonzero (eigenvalues `u, p/u`, `u != 1`, with `u^{5-2i} p^{i-2} = 1` for some
  `i`), and nothing here decides (4) for such residues. This limits the reach of the
  method and is recorded in section 5; it is not an error.

## 2. The swap relation

### 2.1 Reduction to a statement without Frobenius

The recipe, `rho_s` and the model `R_t` are defined over `Z[1/6][s]` localized at the
scalars of section 3, and `F(s) = -s`. So on points of `S_s` over `kbar`,
`f^{(-s)}_ab(F L) = F_R(f^{(s)}_ab(L))`. Hence the swap relation of conjugate.md is
equivalent to the following statement, in which no Frobenius occurs:

    (*)   f^{(s)}_ab o gamma = - f^{(-s)}_{gamma^-1 a, gamma^-1 b}   on S_{-s},

for `gamma` odd and labels `a != b`, where `gamma: S_{-s} -> S_s` is induced by the
coordinate permutation `e_i -> e_{gamma(i)}` (Lemma lem:fano-swap;
`F_s(gamma v) = (1 + theta/3) F_{-s}(v)` on `H`, checked for the 60 odd elements over
`Q(s)`, out/identities.txt).

### 2.2 Theorem (proved)

(*) holds over `Q(s)`, at every `s_0` in a field of characteristic zero such that `s_0`
and `-s_0` satisfy the conditions of admissibility, and at every good residue of section
3 (rational or conjugate marking, every `p >= 5`, `p != 7`).

Proof. Let `K = Q(s)`, `t = s^2`, embed `K` in `C`; `R_t` has no complex multiplication,
as `j(R_t)` is transcendental. Fix `gamma` and `(a, b)`, put `a' = gamma^-1 a`,
`b' = gamma^-1 b`, `phi = f^{(s)}_ab o gamma` and `psi = f^{(-s)}_{a'b'}`, morphisms
`S_{-s} -> R_t` over `K`.

Step 1, same isotypic line. For `h` in `A_5`, `phi o h = f^{(s)}_ab o (gamma h gamma^-1) o
gamma`. The pointwise stabilizer data of `(a, b)`: the three involutions of `A_5` that
preserve `{a, b}` act on `f^{(s)}_ab` by signs `-1, -1, +1` (Lemma lem:fano-signs,
transported by Proposition prop:fano-edge(1)); their conjugates by `gamma^-1` are the three
involutions preserving `{a', b'}`, with the same signs on `phi`. So `phi^*` and `psi^*`
both map `H^1(R_t, Q)` into `(e_{a'} - e_{b'}) (x) U`, the common eigenspace, and both are
injective (`gamma` is an isomorphism; Proposition prop:fano-edge(2)).

Step 2, rational multiplier. `psi^{*-1} phi^*` is an automorphism of the rational Hodge
structure `H^1(R_t, Q)`, so it is a rational number `alpha`.

Step 3, `alpha^2 = 1`. `gamma` is induced by an isomorphism of cubic threefolds, so
`gamma^*` carries the polarization form of `S_s` to that of `S_{-s}`. By Lemma
lem:cert-degree and the invariance of `E` under `A_5`,
`E(phi^* xi, phi^* eta) = c_s int xi eta` and `E(psi^* xi, psi^* eta) = c_{-s} int xi eta`.
So `alpha^2 = c_s / c_{-s} = 1` by 1.4.

Step 4, the constant. `phi - alpha psi` induces zero on `H^1`, so it is a constant
`c` in `R_t(K)`. An element `h` of `A_5` exchanging `a'` and `b'` changes the sign of
`psi`, and `gamma h gamma^-1` exchanges `a, b` and changes the sign of `phi`; so `c = -c`.
The cubic `x^3 + A x + B` of the model is monic in `Z[s][x]` and has no root modulo
`(23, s - 3)` (out/identities.txt; equivalently `#R_9(F_23) = 21` is odd), so it has no
root in `Z[s]`, hence none in `K`: `R_t(K)[2] = 0` and `c = O`.

So `phi = eps psi` over `K` with one sign `eps = eps(gamma, a, b)`.

Step 5, specialization. Let `O` be a discrete valuation ring, `s_1` in `O` such that the
conditions of a good residue (section 3; admissibility, if the residue field has
characteristic zero) hold for the images of `s_1` and `-s_1` in the residue field, and
suppose the identity `phi = eps psi` holds over the fraction field at `s_1`. Then the cubics, the Fano schemes and `R` are smooth over `O`, the edge maps extend
(N\'eron property), the extensions are given by the recipe on its domain in the special
fibre (proof of Lemma lem:return, paragraph "Edge maps", which uses only these units and
the nonempty incidence open), and two morphisms to a separated scheme that agree on the
generic fibre agree. Apply this twice: to `O = k_0[s]_{(s - s_0)}` for a field `k_0` of
characteristic zero and an admissible `s_0` in `k_0` (generic point `k_0(s)` contains
`K`), and to `O = Z_{p^2}` (or `Z_p`) with `s_1` a lift of the marking of a good residue,
which is admissible in `Q_{p^2}` by the first paragraph of the proof of section 3.

Step 6, the sign. `eps` is determined by any single instance of (*) at a good residue on
two lines `L, L'` with `2(psi(L) - psi(L')) != O`: if `eps = +1`, then `phi = psi` and the
observed `phi = -psi` give `2 psi(L) = O = 2 psi(L')`.

- Independent of all computations of C1377 and of this card. The sign is the same for
  all pairs and all odd `gamma` (last paragraph of this proof). With the triangle
  relation, (*) says that the stars satisfy `f^{(s)} o gamma = eps A f^{(-s)}` on
  `S_{-s}`, `A` the integral matrix of `gamma^-1` on `W` in the basis `e_i - e_5`. In the
  computation of Lemma lem:cert-value the alternating sum over the permutations of the
  factors turns the substitution `x_i -> sum A_ij x_j`, `y_i -> sum A_ij y_j` into the
  factor `det(eps A) = eps^5 det(A) = -eps` (`det(A) = -1`: every odd element is an odd
  permutation of the six labels), and the change of base point does not matter (same
  lemma). So `Theta([Z_s]) = -eps Theta([Z_{-s}])` at every good residue with rational
  markings. At `(23, +-3)`, Theorem thm:cert23 gives `Theta([Z_3]) = gamma_3^2` and
  `Theta([Z_{-3}]) = gamma_{-3}^2`, nonzero squares, and `-1` is not a square modulo 7;
  so `eps = -1`.
- By computation here: out/swap.json, rational markings, `F_p`-lines: 400,946 instances
  of (*) over all 42 primes `11 <= p <= 199`, six markings each, seven odd `gamma`
  (the three class representatives and four more), all ordered pairs `(a, b)`; every
  instance has sign `-1`, and each of the 252 pairs `(p, s)` has separating lines. The
  instance `(23, 3)` is a good residue by Proposition prop:cert-computation(1). In the
  conjugate setting: at every fixed line of every run of section 4, 0 failures in
  `F_R f_i5(L) = -f_{g(i),g(5)}(L)`.

To pass from "some `(a, b)`" to all: `eps(gamma, a, b)` is the same for all pairs, because
`A_5` is doubly transitive and (*) for `(a, b)` composed with `h` in `A_5` on the right is
(*) for `(gamma h^-1 gamma^-1 a, ...)` with the same sign; and
`eps(h gamma, ., .) = eps(gamma, ., .)` for `h` in `A_5` by Proposition prop:fano-edge(1).
So there is one sign for the whole odd coset, and it is `-1`. QED

What is not done: a direct elimination over `Q(s)` (generic line, both recipes, group law)
was not attempted; the proof above makes it unnecessary, and the statement proved is the
one the gate asks for. The exact committed check is out/swap.json and the identities of
out/identities.txt.

### 2.3 Proposition (triangle relation; proved)

For distinct labels `i, j, l`, `f_ij + f_jl + f_li = O` on `S_s`, over `Q(s)`, at every
admissible marking in characteristic zero, and at every good residue.

Proof. By Proposition prop:fano-edge(3) the sum is a constant in `R_t(Q(s))[2]`, which is
zero (step 4), and step 5 applies. Computed in addition: 0 failures in every run, on every
fixed line, for triples of both `A_5`-orbits (section 4).

## 3. Good residues and the return lemma for conjugate markings

### 3.1 The conditions

Identities over `Q(s)` (out/identities.txt), `theta = 6/(s-1)`:

    mu = 9 (t + 3) / (s - 1)^2,
    theta^3 + 3 theta^2 - 27 theta - 54 = -54 s (t - 5) / (s - 1)^3,
    Phi_s(0) = -alpha,   alpha = theta (theta^3 + 3 theta^2 - 27 theta - 54) / mu^3,
    disc Phi_s = -(4A^3 + 27B^2) / (k_s^12 alpha^2),
    k_s^12 alpha^2 = unit * t (t - 5)^2 (t + 3)^6 / (s - 1)^8.

So, for `p >= 5` and `s != 1`: the scalars `theta`, `mu`, the cubic in `theta`, the
leading coefficient and the constant term of `Phi_s` are units, and `Phi_s` is separable,
as soon as `t (t + 27)(t - 5)(t + 3) != 0`. Proved. For a conjugate marking `s != 1`
holds because `s` is not in `F_p`.

**Definition (good residue, extended).** `p >= 5`, `p != 7`. A residue `w` in `F_p` is
good if `w (w + 27)(w - 5)(w + 3) != 0` and, for each root `s` of `X^2 - w` in `F_{p^2}`:
`s != 1`, the cubic `V_s` over `F_p(s)` is smooth, and the incidence open of its Fano
surface is nonempty. For a good residue `X_w = (1/2) tr Z_s` over the marking algebra
`F_p[X]/(X^2 - w)`: `(1/2)(Z_s + Z_{-s})` if `w` is a square, `(1/2) pi_* Z_s` otherwise.
(The paper's list of scalar conditions is equivalent to this one for square `w`; for a
non-square `w` the two markings are conjugate and one of them has to be tested.)

Smoothness. out/smooth.txt (Singular, standard basis of the partial derivatives): for the
eleven primes `11 <= p <= 47` and every marking in `F_p` or in `F_{p^2}`, `V_s` is
singular exactly when `t` is `0`, `5` or `-27`. Conjectured with this evidence: smoothness
is implied by the first condition. Not proved; the definition keeps the condition.

Incidence open. Not implied by anything proved here; it stays a condition, certified by
exhibiting a line (over any extension) on which the recipe is defined with `r_1 r_2 != 0`.

### 3.2 Lemma (return, conjugate case; proved)

Let `p >= 5`, `p != 7`, `w` a good residue that is not a square, `K` a number field, `v`
a place with `K_v = Q_p`, `t` in `K` integral at `v` with residue `w`. Then `t` is
admissible, `R_t` has good reduction `R_w`, and
`loc_v cl(X_t) = inf cl(X_w)` in `H^1(Q_p, T_{R_t})`.

Proof. Let `O = Z_{p^2}`, the ring of integers of the unramified quadratic extension
`Q_{p^2}`, with residue field `k2`.

Markings and units. `X^2 - t` has the simple roots `+-s_bar` modulo `p` in `k2`, so by
Hensel's lemma it has roots `+-s` in `O`, not in `Z_p`; `t` is not a square in `K_v`,
hence not in `K`, and the marking algebra of `t` over `K_v` is `Q_{p^2}`. The nontrivial
automorphism of `O` exchanges `s` and `-s` and the two markings, so every condition below
for `-s` is the conjugate of the condition for `s`. Units of `O`: `2, 3` (`p >= 5`);
`s - 1` (its residue is not in `F_p`); `theta = 6/(s-1)`; `t + 3`, hence `mu` and
`k_s = 18(t+3)/(s-1)`; `t`, `t - 5`, `t + 27`, hence the cubic in `theta`, `alpha`, the
constant term and the discriminant of `Phi_s`, and the discriminant (eq:disc-model) of
`R_t` (3.1). So `Q_0` is smooth over `O`, `D_s` has good reduction, `R_t` is an abelian
scheme `R` over `Z_p` with special fibre `R_w`, and the recipe and `rho_s` have
coefficients in `O` and reduce to the recipe and `rho` of `s_bar`.

Fano scheme and edge maps: the paragraphs "The Fano scheme" and "Edge maps" of the proof
of Lemma lem:return, word for word with `O` in place of `Z_p` (`O` is a discrete valuation
ring; the cited results of Altman–Kleiman and the N\'eron property hold over it). They
use: `V_{s_bar}` smooth over `k2`; the incidence open nonempty over `k2`. Output:
`S_s` smooth projective over `O` with geometrically connected fibres, the edge maps
`f_ij: S_s -> R_O` extending those of the generic fibre and reducing to those of the good
residue, `l_0` a section, and the admissibility of `t` (its conditions are invariant under
extension of the base field). The same for `-s`, by conjugation.

Specialization over `O`. Apply Proposition prop:specialization with `O = Z_{p^2}`, the
surfaces `S_{+-s}`, the morphisms `f^flat_{+-s}` and `[-1] o f^flat_{+-s}`, coefficients
`+-1/2`: in `H^1(Q_{p^2}, T_R)`,

    cl((Z_s + Z_{-s})/2) = inf cl((Z_s_bar + Z_{-s_bar})/2),

the right side being the class over `k2`.

Descent to `Q_p`. `X_t` base-changed to `Q_{p^2}` is `(Z_s + Z_{-s})/2` (flat pullback of
a pushforward from the marking algebra, which splits over `Q_{p^2}`), and `X_w`
base-changed to `k2` is `(Z_s_bar + Z_{-s_bar})/2`. Cycle classes commute with extension of
the base field, and inflation commutes with restriction. So
`res(loc_v cl(X_t)) = res(inf cl(X_w))` in `H^1(Q_{p^2}, T_R)`, where `res` is restriction
from `Q_p`. By Lemma lem:local-h1 this restriction is injective. QED

Remarks. (a) conjugate.md proposed corestriction; the proof above does not need it, and
avoids the geometrically disconnected `Z_p`-scheme `S_s`, to which Proposition
prop:specialization does not apply as stated. (b) No condition on `#R` or on `p mod 7`
enters the return lemma. (c) In Theorem thm:certificate the marking enters only through
condition (2) and Lemma lem:return (checked by reading certificates.tex and the places
of machinery.tex that mention markings: only the proof of Lemma lem:return). With 3.1 and
3.2 the theorem and its proof stand unchanged for the extended definition.

### 3.3 Transport to the curve

For a certificate `(p, w)` and `t` as in Theorem thm:certificate the transport is the
paper's: Lemma lem:transport for the isogeny `psi` of degree `3^m`, prime to 7, and
restriction to `L_P` (Lemma lem:local-h1). Nothing in it refers to the marking. For a
fixed curve (the analogue of Corollary cor:loc23) the isomorphism `kappa` must have good
reduction at `p`, as there.

## 4. Re-verification

### 4.1 Method

conjcert.gp (PARI/GP) was written from appendix-fano.tex alone. It differs from
notes/C1377/conjugate/conj.py and from the paper's package in every component:

| Component                 | C1377 (conj.py with detector-23)                                   | Here                                                                                                  |
|---------------------------|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Field arithmetic          | gf.py (own tower), NumPy                                           | PARI `ffgen`, `F_{p^{2 ord g}}`                                                                       |
| Twisted form              | twisted_basis of geometry.py                                       | cycle by cycle from a primitive root; kernel of the trace                                             |
| Line enumeration          | every `F_p`-point of the twisted threefold, all tangent directions | points of one hyperplane section; conic and cubic in the tangent plane solved by gcd and root finding |
| Edge maps                 | EdgeEvaluator of geometry.py                                       | own recipe; all four expressions of `f_ab` compared when defined                                      |
| Group law, `chi`          | Curve of geometry.py, first point of full order                    | `elladd`, `ellmul`; first 7-torsion point by `x`                                                      |
| Linear algebra over `F_7` | detector_la.py                                                     | la.py (standard library), forms in a different basis of `L`                                           |
| Smoothness                | SymPy Gr\"obner basis                                              | Singular standard basis                                                                               |
| Conditions (1), (3), (5)  | sibling.py with depth1/scan.py                                     | conditions.gp                                                                                         |

Shared: the formulas of the paper, the labelling, and the three class representatives
`014532`, `104523`, `123450` (one-line forms; cycle types `411`, `222`, `6`).

### 4.2 The certificates

Fixed-line counts equal the Lefschetz numbers (odd coset: `a` replaced by `-a`) in all
132 runs. Rows are `chi(Tr sigma_{g,i})`, `i = 0..4`, with the `chi` of conjcert.gp; the
last column is the unit `u` with `u * (row of conjugate.md) = row here`.

| p, t   | `411`     | `222`     | `6`       | N here | N in C1377 | u |
|--------|-----------|-----------|-----------|--------|------------|---|
| 47, 29 | 2 2 4 4 0 | 2 0 2 2 0 | 2 0 2 0 2 | 0      | 0          | 5 |
| 47, 40 | 4 4 1 1 0 | 4 0 4 4 0 | 0 0 0 0 0 | 1      | 6          | 6 |
| 53, 2  | 6 6 5 5 0 | 5 0 5 5 0 | 3 0 3 0 3 | 6      | 6          | 1 |
| 53, 35 | 6 6 5 5 0 | 5 0 5 5 0 | 0 0 0 0 0 | 5      | 2          | 6 |

`N here = u * N in C1377` in each row, the 300 equations are consistent with rank 3, and
there is no conflict in the extension by conjugation. With the other root of `t` at
`(47, 40)` the rows and `N` are the same.

The five conditions at `(47, 40)`; the same table holds at `(53, 2)` and `(53, 35)` with
`a = 12`, traces with `j = 1728` equal to `+-4, +-14`, sibling count `2848`:

| Condition          | Fact                                                                                             | Output                    |
|--------------------|--------------------------------------------------------------------------------------------------|---------------------------|
| (1)                | `47 = 2 mod 3`                                                                                   | out/conditions-47-40.json |
| (2) scalars        | `40 * 67 * 35 * 43 != 0 mod 47`, `40` a non-square                                               | same                      |
| (2) smooth cubic   | standard basis over `F_47[a]/(a^2 - 40)`: dimension 0                                            | out/smooth.txt            |
| (2) incidence open | 6151 of the 6541 fixed lines of the three classes lie in it                                      | out/summary.json          |
| (3)                | `a = 6`, the only trace with `j = 1728` is 0                                                     | out/conditions-47-40.json |
| (4)                | `N = 1` for this `chi`, so `Theta([X_40]) = gamma^2 / 10 != 0`                                   | out/solve-47-40-0.json    |
| (5)                | cycle `40 33 43 29 31 23`, predecessor 23, both siblings have `2152 = p^2 + 1 + a^2 - 2p` points | out/conditions-47-40.json |

Label: computed; `(47, 40)`, `(53, 2)`, `(53, 35)` are certificates in the sense of
section 3, given sections 1-3.

### 4.3 `N = 0` at `(47, 29)`

- It is reproduced (row above), so it is not an artefact of the C1377 code.
- It means more than conjugate.md says. At 47 the eigenvalues of Frobenius on
  `Sym^5 T_7(-2)` are `lambda_i = u^{5-i} (p/u)^i p^-2` with `u` the unit root, `u = 1 mod
  7`; `1 - lambda_i` is a unit for `i != 2` (order 6), and `lambda_2 = u` with
  `v_7(1 - u) = v_7(#R) = 1`. So `H^1(F_47, T_R) = T/(Frob - 1)` has order 7 and equals
  `H^1(F_47, T/7)`, on which `Theta` is injective. Hence `cl(X_29) = 0` in
  `H^1(F_47, T_{R_29})`: the class vanishes, it is not merely divisible by 7, and
  `(47, 29)` fails condition (4) outright. Proved, given `N = 0`.
- No structural reason was found. In the table of 4.5 zero occurs in 5 of 27 ordinary
  cases, the rate expected of a random element of a group of order 7, and always in the
  form `r4 = r6`: the trace of the fixed-line sum of the 4-cycle class and that of the
  6-cycle class have the same `chi` (4.5, fact 3, conjectural as a general formula).
  Along the cycle `40 33 43 29 31 23` the six curves are linked by 3-isogenies up to
  twist, and no relation between the cycles `X_w` along such a chain is known or
  suggested by the data: on this cycle `N = 1, 4, 0, 5, 3` at `40, 43, 29, 31, 23`
  (`33` has trace `-6` and no `chi`). Label: unexplained; consistent with chance.

### 4.4 The shape of the rows (proved)

Two relations hold for the sums `s_i = sigma_{g,i}` in `R(k2)` (`s_5 = O`):

- centralizer: `s_i = s_{k^-1 i} - s_{k^-1 5}` for `k` in `A_5` commuting with `g`
  (the conjugation rule, which is the triangle relation applied to `L -> kL`);
- swap at fixed lines: `F_R s_i = -(s_{g i} - s_{g 5})`, so
  `Tr_{k2/k} s_i = s_i - s_{g i} + s_{g 5}`.

Solved over `F_7` (la.py, `row_shapes`; out/shapes.json), they leave one parameter per
class: the rows `(chi(Tr s_i))_i` are `r4 (1,1,2,2,0)`, `r2 (1,0,1,1,0)` and
`r6 (1,0,1,0,1)` for the representatives of types `411`, `222`, `6`. By hand for the
4-cycle `g = (2 4 3 5)`: its centralizer in `A_5` is generated by `g^2 = iota`, which gives
`2 s_4 = O` and `s_2 = s_3`; then `Tr s_0 = Tr s_1 = s_2`, `Tr s_2 = Tr s_3 = 2 s_2`,
`Tr s_4 = O` up to 2-torsion. All 40 computed residues have rows of these shapes
(out/check.json). So the three rows carry three numbers, and the all-zero row of the
class `6` at `(47, 40)` and `(53, 35)` is the case `r6 = 0`. This settles the third open
item of the ledger of conjugate.md.

### 4.5 All residues with `7 || #R_w(F_p)`, `w` a non-square, `p < 110`

out/candidates.txt lists the 40 residues; for each, the three classes were run
(out/summary.json).
`r4, r2, r6` are the parameters of the three rows: the rows are `r4 (1,1,2,2,0)`,
`r2 (1,0,1,1,0)`, `r6 (1,0,1,0,1)` (4.4). The residues at 41 and 83 are supersingular
(`a = 0`, condition (3) fails); they test the formula at `p = -1 mod 7`.

| p   | p mod 7 | t  | trace | `#R` | r4 | r2 | r6 | N | consistent |
|-----|---------|----|-------|------|----|----|----|---|------------|
| 41  | 6       | 3  | 0     | 42   | 0  | 0  | 0  | 0 | yes        |
| 41  | 6       | 12 | 0     | 42   | 1  | 0  | 5  | 3 | yes        |
| 41  | 6       | 15 | 0     | 42   | 2  | 0  | 4  | 5 | yes        |
| 41  | 6       | 24 | 0     | 42   | 5  | 0  | 2  | 3 | yes        |
| 41  | 6       | 27 | 0     | 42   | 4  | 0  | 3  | 1 | yes        |
| 41  | 6       | 30 | 0     | 42   | 3  | 0  | 6  | 4 | yes        |
| 47  | 5       | 10 | 6     | 42   | 0  | 0  | 4  | 6 | yes        |
| 47  | 5       | 23 | 6     | 42   | 1  | 1  | 3  | 3 | yes        |
| 47  | 5       | 29 | 6     | 42   | 2  | 2  | 2  | 0 | yes        |
| 47  | 5       | 30 | 6     | 42   | 3  | 3  | 4  | 5 | yes        |
| 47  | 5       | 31 | 6     | 42   | 6  | 6  | 0  | 5 | yes        |
| 47  | 5       | 40 | 6     | 42   | 4  | 4  | 0  | 1 | yes        |
| 47  | 5       | 43 | 6     | 42   | 6  | 6  | 4  | 4 | yes        |
| 53  | 4       | 2  | 12    | 42   | 6  | 5  | 3  | 6 | yes        |
| 53  | 4       | 14 | 12    | 42   | 5  | 3  | 5  | 0 | yes        |
| 53  | 4       | 20 | 12    | 42   | 4  | 1  | 5  | 5 | yes        |
| 53  | 4       | 35 | 12    | 42   | 6  | 5  | 0  | 5 | yes        |
| 83  | 6       | 2  | 0     | 84   | 0  | 0  | 5  | 2 | yes        |
| 83  | 6       | 6  | 0     | 84   | 4  | 0  | 6  | 5 | yes        |
| 83  | 6       | 20 | 0     | 84   | 3  | 0  | 5  | 5 | yes        |
| 83  | 6       | 24 | 0     | 84   | 4  | 0  | 4  | 0 | yes        |
| 83  | 6       | 46 | 0     | 84   | 5  | 0  | 2  | 3 | yes        |
| 83  | 6       | 74 | 0     | 84   | 1  | 0  | 1  | 0 | yes        |
| 83  | 6       | 79 | 0     | 84   | 2  | 0  | 1  | 1 | yes        |
| 89  | 5       | 6  | 6     | 84   | 3  | 3  | 5  | 3 | yes        |
| 89  | 5       | 19 | 6     | 84   | 1  | 1  | 6  | 4 | yes        |
| 89  | 5       | 37 | 6     | 84   | 4  | 4  | 3  | 2 | yes        |
| 89  | 5       | 56 | 6     | 84   | 0  | 0  | 5  | 4 | yes        |
| 89  | 5       | 61 | 6     | 84   | 3  | 3  | 0  | 6 | yes        |
| 89  | 5       | 63 | 6     | 84   | 0  | 0  | 3  | 1 | yes        |
| 89  | 5       | 74 | 6     | 84   | 5  | 5  | 3  | 4 | yes        |
| 101 | 3       | 7  | 18    | 84   | 1  | 1  | 3  | 5 | yes        |
| 101 | 3       | 50 | 18    | 84   | 2  | 2  | 2  | 0 | yes        |
| 101 | 3       | 90 | 18    | 84   | 1  | 1  | 4  | 4 | yes        |
| 101 | 3       | 99 | 18    | 84   | 3  | 3  | 5  | 5 | yes        |
| 107 | 2       | 6  | -18   | 126  | 6  | 5  | 5  | 4 | yes        |
| 107 | 2       | 21 | -18   | 126  | 3  | 6  | 2  | 4 | yes        |
| 107 | 2       | 32 | -18   | 126  | 3  | 6  | 3  | 0 | yes        |
| 107 | 2       | 59 | -18   | 126  | 1  | 2  | 1  | 0 | yes        |
| 107 | 2       | 63 | -18   | 126  | 3  | 6  | 2  | 4 | yes        |

Facts read off this table and out/shapes.json:

1. Proved: `l_S` lies in a plane `L^-` of `L`. The quotient `PGL_2(F_5)/A_5` acts on `L`
   through the involution `l -> l o wedge^5 rho(gamma^-1)`, `gamma` odd. For `gamma` odd,
   `gamma^* x_i = -(x'_{gamma^-1 i} - x'_{gamma^-1 5})` by (*), where `x'` are the classes
   on `S_{-s}`, and likewise for `y`; and base change by the Frobenius of `k2` carries
   `S_s`, `f^{(s)}`, `x|k2`, `y|k2` to `S_{-s}`, `f^{(-s)}`, `x|k2`, `y|k2` and fixes
   `H^1(k2, F_7)`, so `l_{S_{-s}} = l_{S_s}` as forms on the abstract space. Together:
   `l_S o wedge^5 rho(gamma^-1) = (-1)^5 l_S`. The `(-1)`-eigenspace `L^-` has dimension 2,
   and `D` vanishes on the `(+1)`-eigenspace (out/shapes.json). All 27 computed `l_S` lie
   in `L^-` (out/check.json). For rational markings the same argument gives
   `l_{S_{-s}} = -l_{S_s} o wedge^5 rho(gamma^-1)`, which is the relation between the raw
   rows at `+-s` that notes/C1375/redteam-detector-proof.md asked to have proved.
2. Computed: the map `(r4, r2, r6) -> (b_{g,i})` has rank 2 with kernel `(2, 1, 0)`, for
   every `p`; so `N = n_1 (r4 - 2 r2) + n_2 r6` with
   `(n_1, n_2) = (1,3), (6,6), (4,5), (5,5), (1,6)` for `p = 2, 3, 4, 5, 6 mod 7`. The
   class `222` and the class `411` enter only through `r4 - 2 r2`.
3. Conjectured with evidence (40 of 40): `r2 = kappa r4` with `kappa = 2, 1, 2, 1, 0` for
   `p = 2, 3, 4, 5, 6 mod 7`, and therefore `N = u (r4 - r6)` with
   `u = 4, 1, 2, 2, 1`. The system of 300 equations does not imply the relation (it
   cannot see the direction `(2, 1, 0)`); it concerns the component of the fixed-line
   sums that the idempotent `c` removes. Not needed for any certificate.
4. `N = 0` in 5 of the 27 ordinary cases (`(47,29)`, `(53,14)`, `(101,50)`, `(107,32)`,
   `(107,59)`), and in 3 of the 13 supersingular ones; in each, `r4 = r6`. One in seven
   is the rate of a uniformly distributed value.
5. At `p = -1 mod 7` (41, 83) the forms have rank 2 on `L`, the system is consistent in
   all 13 cases, and `N` is determined because `D` is in the span.

## 5. Can conjugate markings enter the paper

Yes, as an extension of Definition def:good-residue, Lemma lem:return and Appendix B, with
the following text to be written (all of it is in sections 1-3):

1. Definition def:good-residue as in 3.1; the redundancy of the scalar conditions is an
   optional simplification.
2. Lemma lem:return with the proof of 3.2 as a second case.
3. Appendix B for a general prime: `p != 1 mod 7`, `7 | #R(F_p)`; triangle relation by
   2.3; swap relation 2.2; Lemma lem:cert-fixed for the odd coset (1.6); the value lemma
   with the repair of 1.6; the linear algebra for the odd coset (out/spans.json).
4. A proposition with the finite facts at `(47, 40)` and a registered evidence bundle.

What remains before that:

- The paper is under revision by another agent; nothing was edited there. The text above
  needs the paper's formal-annotation layer and a cold read.
- Two enumerators now agree on the conjugate rows (C1377 and this card), but the paper's
  second enumerator (fixed-lines-23) does not cover the odd coset; conjcert.gp can serve.
- Open: smoothness as a consequence of the scalar conditions (3.1); a reason for the zero
  at `(47, 29)`; condition (4) at residues where `7` does not divide `#R_w(F_p)` (the
  functional does not exist there); whether every `t = -3u^2` has a prime with a conjugate
  certificate (family.json of C1377 is a cheap scan without condition (4); `u = 6`,
  `t = -108`, is reached at 47 by 4.2).
- For the claim of depth1.md, E: with the extended definition the family
  `j = 1728 - 3v^2` is reached; the theorem there holds for the printed definition only.

## 6. Bundle, replay, trust boundary

Replay, from the repository root:

    JOBS=16 nix shell nixpkgs#pari nixpkgs#singular nixpkgs#python3 -c bash notes/C1378/bundle/replay.sh

It checks SHA256SUMS, regenerates every output in a temporary directory, and compares
with out/ byte for byte. It was run on 2026-12-06 and passed: 14 minutes of wall time with
16 parallel processes (162 CPU-minutes; 132 runs of conjcert.gp, the longest 147 s and
35 MiB when run alone; the primes 83 to 107 dominate). Versions used: PARI/GP 2.17, Singular 4.4.1, Python 3 standard
library.

| File                      | Role                                                                                      |
|---------------------------|-------------------------------------------------------------------------------------------|
| conjcert.gp, run_class.sh | fixed lines of `gF`, sums, traces, `chi`, swap and triangle relations, for one class      |
| runs.txt, runall.sh       | the 44 runs (`p t neg`), three classes each                                               |
| la.py, solve_all.py       | linear algebra over `F_7`; `N`, `l_S`; out/summary.json, out/spans.json, out/shapes.json  |
| conditions.gp             | conditions (1), (2 scalars), (3), (5)                                                     |
| candidates.gp             | residues with 7 exactly dividing `#R_w`, `w` a non-square, `p < 110` (out/candidates.txt) |
| swap.gp                   | relation (*) at rational markings, `11 <= p <= 199` (out/swap.json)                       |
| identities.gp             | identities over `Q(s)` (out/identities.txt)                                               |
| smooth.sing               | smoothness (out/smooth.txt)                                                               |
| check.py                  | assertions and the comparison with notes/C1377/conjugate/summary.json (out/check.json)    |
| SHA256SUMS, replay.sh     | manifest and replay                                                                       |

Tool choice. Ergodis (native and Evolve) was examined first and not used: it is a solver
for discrete optimization, relational queries and SAT with a certificate checker; it has no
arithmetic in `F_{p^k}`, no elliptic-curve group law, no polynomial identities over `Q(s)`
and no standard bases, which is all this card computes; its finite-field rank cores are
compiled per domain adapter, and the one linear system here has three unknowns. PARI/GP,
Singular and Python were used; Sage was not.

Trust boundary. Certified by exact computation: every number in out/ (PARI finite fields
and elliptic curves, Singular standard bases over `F_p` and `F_{p^2}`, Python integers).
Completeness of the line enumeration: every `F_p`-line of the twisted form meets the
hyperplane `c_5 = 0` in one `F_p`-point or lies in it; all `F_p`-points of that section are
listed by root finding, and all lines through each point by solving the conic and the
cubic in the projectivized tangent space; the counts equal the Lefschetz numbers in all
132 runs. Proved in the text: sections 1-3, on the paper's lemmas as cited, which were
read for this audit but whose own inputs (Clemens–Griffiths, Collino, Beauville,
Altman–Kleiman, the specialization proposition of the tower paper) were taken as stated.
Not certified: the conjecture of 3.1; anything at residues outside out/candidates.txt.
Independent cross-checks: the rows of C1377 (different code, different enumeration); the
Lefschetz numbers; the swap relation at every fixed line; the consistency of 300 equations
in 3 unknowns per residue; the two roots at `(47, 40)`. Negative statements are bounded:
"no failure" refers to the instances counted in out/summary.json and out/swap.json.

## 7. Mystery ledger (after the closing pass)

- Settled: sign and constant of the swap relation; triangle constant; return lemma;
  whether `p != -1 mod 7` is needed (no); the shape of the rows; the meaning of `N = 0`
  at 47 (the class is zero).
- Settled by the closing pass: the scalar conditions of a good residue collapse to
  `w(w+27)(w-5)(w+3) != 0` (3.1); the odd coset at `p = 6 mod 7` has rank 2 and still
  contains `D`.
- Open, with evidence: smoothness of `V_s` from `t(t-5)(t+27) != 0` (11 primes, all
  markings). Gate: a discriminant computation of the pencil over `Z[1/30][s]`.
- Open: why `cl(X_29) = 0` at 47. Evidence gap: no second invariant of `X_w` is known at a
  prime where the local group has order 7; a relation along 3-isogeny cycles would need
  the correspondence between `S_s` at 3-isogenous parameters, which the paper does not
  have.
- New, unexplained (4.5, fact 3): `r2 = kappa r4` with `kappa` depending only on
  `p mod 7`, in 40 cases of 40; equivalently `N = u (r4 - r6)`. Evidence gap: a formula
  for the part of the fixed-line sums that lies in the `W`-isotypic components killed by
  `c` (a Lefschetz formula for Albanese sums of fixed points). An incidental finding;
  it belongs in the lane's discovery track, which is outside this card's write path.
- Settled by the closing pass (4.5, fact 1): `l_S` has two degrees of freedom, not three,
  because of the outer involution; this also proves the relation between the rows at
  `+-s` requested in notes/C1375/redteam-detector-proof.md.
- Open: condition (4) where `7` does not divide `#R_w(F_p)`.
- No other unexplained feature remains in the data of this card.
