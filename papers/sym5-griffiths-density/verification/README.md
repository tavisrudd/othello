# Exact Arithmetic Verification

From the paper root, run:

```sh
bash verification/replay.sh
```

The script works from any directory. It needs Bash and Python 3.9 or later,
uses only the Python standard library, and needs no network access or external
checkout. It checks the SHA-256 identities in `arithmetic/SHA256SUMS`,
`fixed-lines-23/SHA256SUMS`, `cross-check-23/SHA256SUMS`,
`detector-23/SHA256SUMS`, `conjugate-47/SHA256SUMS`,
`conjugate-53/SHA256SUMS`, `value-table/SHA256SUMS` and
`propagation-47/SHA256SUMS`, then regenerates the five arithmetic outputs, the
outputs of `fixed-lines-23/enumerate.py` and `cross-check-23/linalg.py`, the
outputs of the three standard-library programs of `conjugate-47/` and the three
of `conjugate-53/`, the output of `value-table/value_table.py` and the output of
`propagation-47/propagation47.py`, and compares them byte for byte. All
arithmetic is exact; the replay takes under a minute. The programs of
`detector-23/`, the Singular script of `cross-check-23/`, the remaining programs
of `conjugate-47/` and `conjugate-53/` and the PARI/GP script of
`propagation-47/` run only with `--detector` (see below).

## Certificates and Scope

`arithmetic/density23.py --check` regenerates `density23.json` in memory and
compares it with the tracked file. It establishes:

- the census of all 529 short Weierstrass pairs over the field of 23 elements
  (Euler's criterion): 506 nonsingular, 33 of trace +3 and 33 of trace −3,
  with j-invariants exactly 12, 15, 21 (11 pairs per value and sign), and
  trace ±3 for every nonsingular pair with j in {12, 15, 21};
- point counts 21 for 176c2 and 176c1 modulo 23, j(176c2) ≡ 12, w ≡ 9;
- the root-model traces 3, 3, −3 at t = 9, 1, 13 and −3, −3, 3 at 16, 3, 12;
- for t = 9, 1, 13, all roots of the quartic Q_{J_3(t)} in the field of 529
  elements (all 529 elements tested): Fricke point, the unique rational forward
  root (chain 9 → 1 → 13 → 9), and the sibling pairs 1 ± 7i, 9 ± 6i, 3 ± 7i
  with root-model counts 567, 493, 493;
- the Hensel data: roots {9, 16}, {1, 3}, {13, 12} of (X+27)(X+3)³ − jX for
  j = 12, 21, 15 and derivatives 18, 7, 2 at 9, 1, 13;
- the marking scalars at s = ±3; that −11 is a square modulo 23 and
  23 ≡ 11 (mod 12); that none of the thirteen rational CM j-invariants is
  congruent to 12, 15 or 21 modulo 23;
- the identities disc Q_J = −3³⁹J²(J−1728)², disc((X+27)(X+3)³ − JX) =
  −27J²(J−1728)², 4A³+27B² = −2⁸3¹²(t−5)⁶t(t+27)² for the root model, the
  Fricke identity J₁(729/t) = J₃(t), and the model identities of κ_w and
  κ₀, each checked at more points than its degree;
- the density 66·23⁸/(23¹⁰ − 1), printed as an unreduced fraction and to ten
  decimal places.

`arithmetic/independent.py` shares no code with the first program: it counts
points by tabulating square roots and builds the field of 529 elements as
F₂₃[r]/(r² − 5). Its output must equal `independent.out`; it reproduces the
census counts, the chain and the sibling counts, and #176c2(F₂₃) = 21.

`arithmetic/sibling.py --check` regenerates `sibling.json` and compares it
with the tracked file. It establishes:

- the identities behind the Proposition on the sibling sign: Q_J(−243) =
  3¹⁵J, Q_J(5) = −5³(J − J₁(5)), Q_J(r)Q_J(r′) = −3²⁷(J − 1728)² for the roots
  r, r′ = 243 ± 162√3 of X² − 486X − 19683, J₁(x) − 1728 =
  (x² − 486x − 19683)²/x³, J₁(5) = 2¹⁴31³/5³, and that δ(x) is the ratio B/A
  of the model E_x;
- the closed form a_{p²}(R_s) = (5J(J − J₁(5))/p)(δ(x₁)δ(x₂)/p)(a² − 2p) and the
  sign identity, against direct point counts of R_s over the field of p²
  elements, for every prime 7 ≤ p ≤ 199 and every J ∉ {0, 1728, J₁(5)} for
  which Q_J has exactly two roots in the prime field: 1019 cases, all in
  agreement, at the 22 primes p ≡ 2 (mod 3) of the range (at the other 21,
  p = 7 included, no J qualifies, as the hypothesis forces p ≡ 2 (mod 3));
- at 23, the factors of the sibling sign along the cycle 9, 1, 13 and
  h(−83) = 3;
- at 653, a₆₅₃(176c2) = 3, the residues 468 of w and 642 of −11, their cycles
  of period 20 with predecessors 204 and 590, sibling counts 427707 (the count
  of the target) against the twisted count 425113, so the sibling condition
  fails for both, and h(−2603) = 20;
- that the cubic Q_J/(X − w), J = J₁(w), has no root modulo 19;
- around both cycles of period 20 at 653, at every residue x with predecessor
  u: the trace of R_x, the two factors of the sibling sign, the sibling count
  over the field of p² elements (a faster count, checked against the plain one
  at the two recorded siblings, and against the closed form at every step),
  whether condition (5) holds, whether x is a square, and whether Frobenius has
  the eigenvalue 1 on Sym⁵T₇(−2) mod 7. Condition (5) holds at ten residues of
  each cycle; at 165, 296, 508, 539, 647 and 207, 230, 361 the trace is 3 and
  the eigenvalue 1 occurs. Conditions (2) and (4) of a certificate are not
  tested.

`arithmetic/velu.py --check` regenerates `velu.json` and compares it with the
tracked file. With x₀ = 3d(t+27), v = 6x₀² + 2A and u = 4(x₀³ + Ax₀ + B) for the
root model R_t: y² = x³ + Ax + B, it checks that the map

  φ_t(x, y) = (x + v/(x−x₀) + u/(x−x₀)², y(1 − v/(x−x₀)² − 2u/(x−x₀)³)),

given by Vélu's formulas for the subgroup {O, (x₀, ±y₀)}, carries R_t to E_t,
as a polynomial identity in x and t (degree at most 9 in x and 18 in t,
checked on a 13 × 40 grid of integers), and that j(R_t) = J₃(t),
j(E_t) = J₁(t) and the discriminant formulas of R_t and of E_t,
4A′³ + 27B′² = −2⁸3¹²(t−5)⁶t³(t+27)², hold (degree at most 16, checked at 40
integers). So φ_t is an isogeny of degree three with kernel the
origin and the points with x = x₀, and it pulls back dx/y to dx/y.

`arithmetic/coefficient.py --check` regenerates `coefficient.json` and compares
it with the tracked file. Frobenius acts on T_ℓ(R) with characteristic
polynomial X² − aX + p and on T_R = Sym⁵T_ℓ(R)(−2) with the eigenvalues
α³⁻ⁱβⁱ⁻², 0 ≤ i ≤ 5. It establishes:

- for each of the 42 pairs (a, p) modulo 7 with p ≢ 0, the dimension over the
  field of 7 elements of the cokernel of F − 1 on Sym⁵ ⊗ p⁻², for the companion
  matrix of X² − aX + p and, when the root is double, for the scalar matrix:
  zero for the 21 irreducible polynomials, and, among the 6 with a double
  root, nonzero only at (a, p) = (2, 1) (Lemma `lem:seven-split`); every
  matrix with that characteristic polynomial is conjugate to one of the two;
- the traces 3 of R₉ over 𝔽₂₃, 6 of R₄₀ over 𝔽₄₇ and 12 of R₂ over 𝔽₅₃, by
  point counts, and the integers N = ∏ᵢ(α⁵⁻ⁱβⁱ − p²), computed in
  ℤ[X]/(X² − aX + p) and again as det(p²I − Sym⁵C) for the companion matrix C
  (fraction-free elimination): N = 2²·3⁴·7²·11²·23⁹·61 at (23, 9),
  N = 2³·3⁴·7·13·37·47⁹·4597 at (47, 40), and N = 2³·3⁴·7²·13²·23·53⁹·199 at
  (53, 2), by trial division. The order of H¹(𝔽_p, T_R) is the ℓ-part of N for
  ℓ ≠ p (Remark `rem:coefficient-primes`).

The two routes for N share only the trace and the definition of Sym⁵; the
classification modulo 7 is an exhaustive enumeration of a finite domain and
is also proved in the manuscript. Nothing is computed about the ℓ-adic class
of any cycle for ℓ ≠ 7.

The sibling counts at 23 agree with those of the other two programs.
Searched domain and stop condition of the closed-form check: all primes
7 ≤ p ≤ 199 and all J in each prime field; nothing is claimed beyond it
computationally, since the closed form is proved in the manuscript.

The trust boundary is Python integer and rational arithmetic, these public
programs, and the manuscript's deductions from their finite outputs. No Lean
proof or numerical approximation is claimed.

## Second Enumeration of the Fixed Lines at 23

`fixed-lines-23/enumerate.py --check` regenerates `fixed-lines.json` and
compares it with the tracked file (standard library only, about 25 seconds).
It was written from the manuscript's formulas alone and shares no code with
`detector-23/`. It represents F_{23^n} (n = 1, 2, 3, 5) by discrete-logarithm
tables over a primitive trinomial (irreducibility and primitivity tested), builds
the F₂₃-form of each twisted cubic from the cycle decomposition of h, and finds
every hF-fixed line through its unique point on the hyperplane y₀ = 0 of the
twisted coordinates, or inside that hyperplane (deduplicated by reduced row
echelon form); every line found is checked at all 24 of its points. It
evaluates the recipe with the same routes as the appendix and compares every
defined direct route. It reproduces, at s = ±3: the counts 375, 555, 530, 530,
588 for h = 1, h₂, h₅, h₅′, h₃; the vectors (χ(σ_{h,i}))_i of the
Proposition on the finite computation; the use of a triangle route in 370 and
412 pairs; and the counts 328 and 312 of lines in the incidence open. With
`--lines` it writes the list of fixed lines with their edge values (section
"Published Fixed-Line Data"), which `--check` also regenerates. Its only
randomness is a generator with a fixed seed, used for spot checks of
identities and tables; the enumeration is exhaustive and the output does not
depend on the seed.

## Second Implementation of the Remaining Finite Statements at 23

`cross-check-23/linalg.py --check` (standard library, a few seconds) regenerates
`linalg.json`. It was written from the formulas of the appendix "Local
classes at good residues" and shares no code with `detector-23/` or `fixed-lines-23/`.
It builds A₅ from PSL₂(F₅) on the labels, the form I₀, the space L of invariant
forms as the image of the averaging operator, the forms m_{g,i} and D, and the
cubic Φ_s over F₂₃ from its defining formula. It reproduces: Φ_s =
21v³ + 6v² + 12v + 2 and 8v³ + 2v² + v + 15 with discriminants 3 and 9 and
constant term minus the leading coefficient; rank 45 of I₀, dim L = 3, rank 2
of the forms m_{g,i}, D in their span; and, taking the vectors (χ(σ_{h,i}))_i
of the Proposition on the finite computation as input, solvability of the 300
equations and N₃ = N₋₃ = 5.

It also records controls. The extension of σ to all of A₅ is well defined only
for vectors of the shapes (r₁,r₁,r₂,r₂,0), (r₃,0,0,0,0), (r₄,0,0,0,0),
(r₅,r₅,r₅,0,0) for h₂, h₅, h₅′, h₃; on these the system is solvable exactly
when r₁ + 3r₂ + 3r₃ + 3r₄ = 0 in F₇. Every change of a single entry of one of
the four vectors is detected (through the shapes or the relation), and so is
replacing the vector of h₂, h₅ or h₅′ by zero. Not detected by solvability:
replacing the vector of h₃ by zero (then N_s = 1), forming τ_g with g in place
of g⁻¹ or b_{g,i} with gh in place of hg (N_s = 5), and the scalar 4 in place of
2 in τ_g (N_s = 6).

`cross-check-23/smoothness.sing` checks the smoothness of the two reduced cubics
with Singular, independently of `detector-23/smoothness.py` (SymPy): the
standard basis of the five partial derivatives defines only the origin of the
affine cone (dimension 0, vector-space dimension 32 of the quotient) at
θ = 3 and θ = 10; the control θ = 0, the Segre cubic with ten nodes, gives
dimension 1. It runs with `--detector`, which also checks that the orbit of
triples written in the script is the one computed by `linalg.py`.

## The Certificate at 23

The manuscript proves the certificate at 23 in its appendix "Local classes
at good residues": the residue 9 is a good residue, and the class of the reduced cycle
is nonzero modulo 7. The finite statements of that proof are checked by the
programs below. The value Λ₂₃(cl B) = (0,6) of the cited Selmer paper, with
its calibration, is computed by that paper's own verification package
(SageMath); it is reproduced below as a corroboration and not used.

**Recomputation of Λ₂₃(cl B) (corroboration).** `detector-23/` recomputes the
value Λ₂₃(cl B) = (0,6) from the published formulas of the Selmer paper and
the tower paper, sharing no code with either package. It enumerates every
fixed line of hF on the reduced Fano surfaces at the markings s = ±3 (source
w) and s = ±9 (source z) over the F₂₃-form of the twist, by a search over all
points of P⁴(F₂₃) and their tangent directions; completeness is the agreement
of each count with the Lefschetz number 375, 555, 588, 530, 530 for the five
classes (20 of 20 cases), with smoothness certified by a Gröbner basis. It
then evaluates the edge maps, the class sums, Theorem 3.2(3) of the Selmer
paper over F₇ (from the formula and through the printed detector vector), and
the transport to E. The raw rows (3,3,5,5,6) and (0,3,2,2,6), the value 4 at
both markings, Λ₂₃(cl B) = (0,6), the fixed-line counts and the full
discrete logarithms of all class sums equal the published ones. Negative and
invariance controls (degenerate stars, the [−1] sign flip, changes of class
representative, line basis, Weierstrass model and generator, triangle routes,
and Λ₂₃(cl A) = 0 at the z-markings) all give their predicted values. Shared
with the Selmer paper are the formulas, the label order and basis, and the
identity B = (κ^{×5})_* X_w. This checks the finite computation, not
Theorem 3.2 itself, Lemma 3.4, or the specialization of the edge maps.
`detector-23/README.md` records the search domain, controls and conventions.

**Finite checks at 23 of the appendix "Local classes at good residues".** The appendix
proves that the residue 9 is a good residue at 23 and that the class of the
reduced cycle is nonzero modulo 7, without the detector theorem of the Selmer
paper. Its Proposition on the finite computation rests on `detector-23/`:
`smoothness.py` (smoothness of the two cubics at s = ±3), `run.py` (the
fixed lines and their sums) and `certificate.py`, which prints
`certificate.json`: the cubic Φ_s with its discriminant and constant term;
the number of F₂₃-lines in the incidence open (328 and 312 of 375); rank 45
of I₀, dim L = 3, rank 2 of the forms m_{g,i} and membership of D in their
span; for every fixed line and edge map the route by which the value was
obtained (the recipe at the first choice of g in all but 370 and 412 of
12,890 cases, a triangle f_{ij} + f_{j5} in those), the reasons the recipe
was undefined, and the agreement of all defined direct routes (39,921 and
39,924 comparisons, no mismatch); consistency of the 300 equations
m_{g,i}(ℓ) = b_{g,i}; and N₃ = N₋₃ = 5. The appendix deduces the
nonvanishing from N_s ≠ 0; the programs certify the numbers, not that
deduction.

The default replay only checks `detector-23/SHA256SUMS`. The full replay
regenerates all five outputs and the Singular output and compares them byte for
byte, and also replays `conjugate-47/` and `conjugate-53/` (following sections);
it needs the `detector` shell of the paper flake (Python 3 with NumPy and SymPy,
Singular and PARI/GP), takes about ten minutes on a machine with 24 threads and
under 1 GiB of memory per process:

```sh
make detector-check
# equivalently:
nix develop "path:$PWD#detector" -c bash verification/replay.sh --detector
```

## The Certificate (47, 40)

The appendix on local classes proves that 40 is a good residue at 47, with
markings ±s in the field of 47² elements (s² = 40, conjugate markings), and that
the class of the reduced cycle X₄₀ is nonzero modulo 7; the proposition on the
certificate (47, 40) adds conditions (1), (3) and (5). The finite statements are
in `conjugate-47/`:

- `arith47.py` (standard library; `--check` compares with `arith47.json`): 40 is
  a non-square, 40·67·35·43 ≡ 1 (mod 47), R₄₀ has trace 6 and 42 points, the
  only trace of a curve with j = 1728 is 0; the cycle 40, 33, 43, 29, 31, 23 of
  the forward map (exactly two roots of Q_{J₃(x)} in the prime field at each
  step), traces 6, −6, 6, 6, 6, 6, all residues non-squares, predecessor 23;
  the siblings 8 ± 2i (i² = −1) with 2152 = 47² + 1 + (6² − 94) points; the
  values 15, 24, 41, 19, 27, 12 of J₃ on the cycle and the Hensel data; the
  census over the field of 47 elements (2162 nonsingular pairs, 276 of trace
  ±6, exactly those with j among the six values) and the density
  276·47⁸/(47¹⁰ − 1); the rational CM j-invariants modulo 47 (none among the
  six values); the twelve classes v ≡ ±2, ±12, ±14, ±15, ±17, ±22 (mod 47) with
  1728 − 3v² among the six values; and the identities J₃(x) − 1728 =
  (x² + 18x − 27)²/x and J₁(x) − 1728 = (x² − 486x − 19683)²/x³.
- `conditions.gp` (PARI/GP): the cycle, traces, predecessor and sibling counts
  again, from the quartic Q_J and the forward map.
- `conjcert.gp` (PARI/GP), run for the three classes g₄, g₂, g₆ of the odd coset
  (one-line forms 014532, 104523, 123450) at both roots ±s: every line fixed by
  gF, found through its point on a fixed hyperplane of the twisted coordinates
  (or inside it), so the enumeration is complete; the counts 2545, 2085, 1911,
  equal to the Lefschetz numbers; the lines in the incidence open (2300, 1940,
  1911); the cubic Φ_s (separable, nonzero constant term); the points
  Tr σ_{g,i} of R₄₀(F₄₇), (P, P, Q, Q, O), (P, O, P, P, O), (O, O, O, O, O) with
  P = (44, 17), Q = (10, 4), and their values under χ (χ(Q′) = c when
  36Q′ = cQ); the swap relation F(f_{i5}(L)) = −f_{g(i)g(5)}(L) at every fixed
  line (32,657 instances, no failure) and the triangle relation on two triples
  of each orbit; outputs `fixed-47-40-<0|1>-<class>.json` and, with `LOUT` set,
  the list of fixed lines with their edge values (section "Published Fixed-Line
  Data").
- `la.py`, `solve47.py` (standard library; `--check` compares with
  `solve47.json`): rank 45 of I₀, dim L = 3, the forms m_{g,i} for g odd span
  the dual of L at p = 47, the 300 equations are consistent, N = 1, at both
  roots.
- `smooth47.sing` (Singular) and `smooth47.py` (SymPy): V_s is smooth, with the
  markings ±3 at 23 as positive and singular members as negative controls.
- `conj.py` with `la_odd.py` (NumPy; uses the modules `gf.py`, `a5.py`,
  `detector_la.py`, `geometry.py` of `detector-23/` and shares no code with
  `conjcert.gp` or `la.py`): a second enumeration and evaluation;
  `compare47.py` (`--check` compares with `comparison47.json`) confirms equal
  counts, equal traced points, and values and N equal up to the unit 6 that
  relates the two choices of χ.

The default replay checks `conjugate-47/SHA256SUMS` and reruns `arith47.py`,
`solve47.py` and `compare47.py` on the tracked outputs. The full replay,
`conjugate-47/replay47.sh`, regenerates every output and compares it byte for
byte; it runs with `--detector` (it needs PARI/GP, Singular, NumPy and SymPy, all
in the `detector` shell), in about four minutes of wall time, concurrently with
the programs of `detector-23/`. The programs certify the numbers, not the
lemmas of the appendix that turn them into the nonvanishing of the class.

## The Certificate (53, 2)

The appendix on local classes proves that 2 is a good residue at 53, with
markings ±s in the field of 53² elements (s² = 2, conjugate markings), and that
the class of the reduced cycle X₂ is nonzero modulo 7; the proposition on the
certificate (53, 2) adds conditions (1), (3) and (5). The finite statements are
in `conjugate-53/`, with the same two-program structure as `conjugate-47/`:

- `arith53.py` (standard library; `--check` compares with `arith53.json`): 2 is
  a non-square, 2·29·50·5 ≡ 31 (mod 53), R₂ has trace 12 and 42 points, the
  traces of curves with j = 1728 over F₅₃ are ±4 and ±14; the cycle 2, 23, 35,
  14 of the forward map (exactly two roots of Q_{J₃(x)} in the prime field at
  each step), traces 12, −12, 12, 12, all residues non-squares, predecessor 14;
  the siblings 5 ± 2α (α² = 2) with 2848 = 53² + 1 + (12² − 106) points; the
  values 37, 51, 18, 44 of J₃ on the cycle and the Hensel data; the census over
  F₅₃ (2756 nonsingular pairs, 208 of trace ±12, exactly those with j among the
  four values) and the density 208·53⁸/(53¹⁰ − 1); the rational CM j-invariants
  modulo 53 (none among the four values); and the eight classes v ≡ ±4, ±7,
  ±20, ±26 (mod 53) with 1728 − 3v² among the four values.
- `conditions.gp` (PARI/GP): the cycle, traces, predecessor and sibling counts
  again, from the quartic Q_J and the forward map.
- `conjcert.gp` (PARI/GP), run for g₄, g₂, g₆ at both roots ±s: every line
  fixed by gF; the counts 3511, 2139, 2253, equal to the Lefschetz numbers; the
  lines in the incidence open (3340, 1920, 2253); Φ_s (separable, nonzero
  constant term); the traced points Tr σ_{g,i} in R₂(F₅₃) and their values
  under χ (χ(Q′) = c when 36Q′ = c·(31,43)): (6,6,5,5,0), (5,0,5,5,0) and
  (3,0,3,0,3); the swap relation F(f_{i5}(L)) = −f_{g(i)g(5)}(L) at every fixed
  line (39,489 instances, no failure) and the triangle relation; outputs
  `fixed-53-2-<0|1>-<class>.json` and, with `LOUT` set,
  `fixed-lines-53-2-data.txt.gz`.
- `la.py`, `solve53.py` (standard library; `--check` compares with
  `solve53.json`): rank 45 of I₀, dim L = 3, rank 3 of the odd-coset forms at
  p = 53, solvability of the 300 equations and N = 6, at both roots.
- `smooth53.sing` (Singular) and `smooth53.py` (SymPy): V_s is smooth, with
  positive and negative controls.
- `conj.py` with `la_odd.py` (NumPy; shares no code with `conjcert.gp` or
  `la.py`): a second enumeration and evaluation; `compare53.py` (`--check`
  compares with `comparison53.json`) confirms equal counts, equal traced
  points, equal values and N = 6.

The default replay checks `conjugate-53/SHA256SUMS` and reruns `arith53.py`,
`solve53.py` and `compare53.py`; `conjugate-53/replay53.sh` regenerates every
output byte for byte and runs with `--detector`.

## Published Fixed-Line Data

The vectors (χ(σ_{h,i}))_i at 23 and the traced points at 47 and 53 are sums over fixed
lines. The lines themselves, with their five edge values, are published so that a
checker can verify membership, fixedness and the values line by line without
enumerating anything:

| File                                         | Content                                                                                                                         | Generated and checked by                                                                                                        |
|----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| `fixed-lines-23/fixed-lines-data.txt.gz`     | the 2578 lines fixed by hF (h = 1, h₂, h₅, h₅′, h₃) at each marking s = 3, −3 over F₂₃, with f_{i5}(L), 0 ≤ i ≤ 4               | `enumerate.py --lines`; `enumerate.py --check` (default replay) regenerates the text and compares it with the decompressed file |
| `conjugate-47/fixed-lines-47-40-data.txt.gz` | the 6541 lines fixed by gF (g = g₄, g₂, g₆) on S_s, s² = 40 in F_{47²} (the root of `conjcert.gp` with `NEG=0`), with f_{i5}(L) | `conjcert.gp` with `LOUT` set; `replay47.sh` (`--detector`) regenerates the text and compares it with the decompressed file     |
| `conjugate-53/fixed-lines-53-2-data.txt.gz`  | the 7903 lines fixed by gF (g = g₄, g₂, g₆) on S_s, s² = 2 in F_{53²} (the root of `conjcert.gp` with `NEG=0`), with f_{i5}(L)  | `conjcert.gp` with `LOUT` set; `replay53.sh` (`--detector`) regenerates the text and compares it with the decompressed file     |

All three are plain text, compressed with gzip (`gzip -dc` to read; about
0.44 MB, 1.1 MB and 1.4 MB uncompressed); the replays compare the decompressed
text, so the check does not depend on the compressor's version. Lines starting
with `#` are comments.

*Field elements.* A block names the field F_{p^m} = F_p[X]/(modulus), modulus
coefficients low to high, and an element c₀ + c₁X + … + c_{m−1}X^{m−1} is the
integer c₀ + c₁p + … + c_{m−1}p^{m−1}. At 23, m = n is the order of h and X is
primitive; at 47 and 53, m = 2n (`field_degree`) is twice the order of g, the
modulus is the one PARI/GP chose, and `s` is the marking in this field.

*Blocks.* A line `case …` opens the block of one class representative, given in
one-line form (images of the labels 0, …, 5; the labels are the points ∞, 0, 1, 4,
2, 3 of P¹(F₅)). The next five lines `basis …` give vectors b₀, …, b₄ of the
field to the sixth power (coordinates v₀, …, v₅): an F_p-basis of
{v : Σ v_i = 0, v_{h(i)} = v_i^p}. A point y of F_p⁵ stands for Σ y_k b_k, and the
F_p-lines of the cubic in these coordinates are exactly the lines of
V_s = {p₃ + θg₃ = 0} fixed by hF (or gF), by Galois descent. Each further line
of the block is one fixed line:

```text
P Q  f_05 f_15 f_25 f_35 f_45  routes
```

P and Q (comma-separated points of F_p⁵) span the line; each f_{i5} is `x,y`, a
point of the root curve (R₉: y² = x³ + 21x + 12 over F₂₃; R₄₀: y² = x³ + 41x + 16
over F₄₇; R₂: y² = x³ + 10x + 50 over F₅₃) with coordinates in the field of the
block, or `O`; `routes` has one letter per i. At 23: `d` is f₄₅(g⁻¹L) for the
first g ∈ A₅ with g(4) = i, g(5) = 5 at which the recipe is defined, `n` is
−f₄₅(g⁻¹L) with g(4) = 5, g(5) = i, and `c` is f_{ij}(L) + f_{j5}(L) for the
first label j at which both are defined. At 47 and 53: `d` is any defined
expression of either kind (all defined expressions agree, which the program
asserts), and `c` the triangle route. At 23 each block ends with `sigma`, the
five sums in R₉(F₂₃), and `chi`, their values under χ (χ(Q) = c when 15Q =
c·(5,14)); these are the vectors of the proposition on the finite computation at
23. At 47 and 53 the traces of the sums to F₄₇ and F₅₃ are those of the
corresponding propositions and are recorded in `fixed-47-40-0-<class>.json` and
`fixed-53-2-0-<class>.json`.

A checker needs the cubic, the recipe for f₄₅ and the map ρ_s of the
appendix on the Fano cycles. With them it can verify, for every record, that
the points lie on V_s, that the basis satisfies the descent condition (so the
line is fixed), that the records of a block are distinct, that their number is
the Lefschetz number of the proposition (which, with distinctness, gives
completeness), and that the values and their sums are as listed. These files
are outputs of the two first implementations; the second implementations
(`detector-23/`, `conj.py`) reproduce the counts and sums, not this listing.

## Third Implementation of the Value N, and the Two Markings at 23

`value-table/value_table.py --check` (standard library, about two seconds)
regenerates `value-table.json`. It was written from the formulas of the appendix
"Local classes at good residues" and shares no code with `detector-23/`,
`fixed-lines-23/`, `cross-check-23/`, `conjugate-47/` or `conjugate-53/`. Its
only inputs are the vectors (χ(σ_{h,i}))_i printed in the propositions on the
finite computations at 23, 47 and 53. It builds A₅ = PSL₂(F₅) and its odd coset in PGL₂(F₅) on the
labels, the form I₀ (rank 45), the idempotent c, the maps τ_g, and the basis
l_k(x_I ∧ y_J) = det(x_I ∧ C^k y_J), k = 0, 1, 2, of the space L of invariant
forms, where C is the sum of the twelve elements of A₅ conjugate to z ↦ z + 1
acting on the second exterior power of W; it checks that the three forms are
invariant and independent. In this basis it computes D = (3, 0, 5) and the forms
m_{g,i}, extends the printed vectors to all of A₅ (respectively the odd coset),
checking that the extension is well defined, forms b_{g,i}, solves the 300
equations, and chooses a vector v with few nonzero entries and Σ v_{g,i} m_{g,i}
= D. It reproduces N = 5 at s = 3 and s = −3 (p = 23, where the forms m_{g,i}
have rank 2, the solutions form a line with direction (3, 4, 1), and the values
b_{g,i} are the same at both markings), N = 1 (p = 47, rank 3, unique solution)
and N = 6 (p = 53, rank 3, unique solution); these are the entries of the
manuscript's table of the value. It also tests the relation that the swap
relation predicts between the tables at s = 3 and s = −3: for every odd γ and
every h in A₅, χ(σ⁽³⁾_{h,i}) = ε(χ(σ⁽⁻³⁾_{h′,γ⁻¹(i)}) − χ(σ⁽⁻³⁾_{h′,γ⁻¹(5)}))
with h′ = γ⁻¹hγ. The relation holds for ε = −1 and fails for ε = +1. This checks
the two enumerations at 23 against each other and determines the sign of the
swap relation from the fixed lines alone.

Finally it recomputes N for all three certificates under each of the eight
combinations of three conventions an implementation could get wrong: g or g⁻¹
in τ_g, p or p⁻¹ as the eigenvalue of Frobenius on y, and hg or gh in b_{g,i}.
The system stays solvable in every case; N is 5 (with p) or 6 (with p⁻¹) at both
markings at 23, 1 or 4 at 47, and 6 or 5 at 53; the other two choices do not
change it.
Reversing the sign of D multiplies N by −1. So none of these errors turns a
nonzero N into zero. This is a statement about these eight variants only.

At 23 solvability does not see the entry r of the vector (r, r, r, 0, 0) of h₃.
The program recomputes N with r replaced by each element of F₇: N = 1 + 3r at
both markings, so N is nonzero for the printed r = 6 and for r = 0, and zero
only for r = 2.

Ergodis (native and Evolve) was not used: it is a solver for discrete
optimization, relational queries and SAT, with no permutation-group or
exterior-algebra arithmetic over F₇, which is all this program does.

## The Lift of 40 and the Families j = 1728 − dv²

`propagation-47/propagation47.py --check` (standard library, under a second)
regenerates `propagation47.json` and compares it byte for byte. It supports the
propagation of the certificate (47, 40) from the lift t₀ = −1323 = −3·21² and the
theorem on the families j = 1728 − dv². It establishes:

- the identities t(J₃(t) − 1728) = (t² + 18t − 27)², y³(J₁(y) − 1728) =
  (y² − 486y − 19683)², and, at t = −3c², 9c²(1728 − J₃(t)) = 3(t² + 18t − 27)²,
  as identities of integer polynomials (compared coefficient by coefficient);
- t₀ = −1323, v₀ = 191832/7, J₃(t₀) = 1728 − 3v₀² = −2¹³3⁴5³11³/7²,
  J₁(t₀) = −2¹³3⁴5³/7⁶, the factorizations t₀ = −3³7², t₀ + 27 = −2⁴3⁴,
  t₀ − 5 = −2⁴·83, t₀ + 3 = −2³·3·5·11, the numerator −2¹³·11²·83·499·1399 of
  J₁(t₀) − J₁(5), and the discriminant ±2⁴⁰3²³7²83⁶ of the model R_{t₀};
- at 47: t₀ ≡ 40, v₀ ≡ 17, J₁(40) ≡ 12, J₁(5) ≡ 24, 1728 ≡ 36, the roots 40 and
  46 = 729/23 of Q_{J₁(40)}, trace 6 of R₄₀ with one root of its cubic, 40 and −3
  non-squares, 1728 − 3v² ≡ J₃(40) = 15 exactly for v ≡ 17, 30, the two factors
  (+1, −1) of the sibling sign and the sibling count (a₄₇² = 58);
- at 23: J₁(9) ≡ 15, J₁(5) ≡ 14, J₃(9) ≡ 12, trace 3 of R₉; at 53: J₁(2) ≡ 44,
  J₁(5) ≡ 13, J₃(2) ≡ 37, trace 12 of R₂, and 12² − 4·53 ≡ 2 (mod 7);
- for every unit d modulo 23 (with w̄ = 9), modulo 47 (with w̄ = 40), and modulo
  53 (with w̄ = 2), whether 1728 − dv² = J₃(w̄) has a simple root, and that this
  happens exactly when −d is a square modulo 23, a non-square modulo 47, or a
  non-square (equivalently 2d a square) modulo 53 (11, 23 and 26 values of d);
- the rational CM j-invariants of the form 1728 − 3v², v ∈ ℚ: 1728, 0 and
  −12288000, at v = 0, ±24, ±2024 (exact integer square roots);
- the discriminant −2⁴·11³ of the cubic of 176c2, with squarefree part −11.

`propagation-47/propagation47.gp` (PARI/GP, run by `--detector`, a few seconds)
shares no code with the Python program and recomputes the same facts with PARI's
polynomial algebra, `factor`, `ellap`, `ellcard`, `polrootsmod` and `kronecker`,
together with the bad primes 2, 3, 7, 83 and conductor 187491024 of R_{t₀}
(`ellglobalred`) and the squarefree parts of the discriminants of R_{t₀} (−3) and
of 176c2 (−11); its output must equal `propagation-47/propagation47-gp.txt`.

The programs certify these finite facts only. They do not certify any
Chebotarev class, any property of the field cut out by the reduced cycle class,
or condition (4) of a certificate at any prime other than 47; those are proved in
the manuscript. Ergodis (native and Evolve) was not used: it is a solver for
discrete optimization, relational queries and SAT, and these checks are rational
function identities, exact rational arithmetic, factorization and point counts
over finite fields.

## Manuscript and Claim Checks

`make check` runs the arithmetic replay and `verification/check-claims.py` in
the pinned Nix environment. `make manuscript` rebuilds the PDF with a fixed
source epoch; `make release-check` also requires byte equality with a clean
build.

Artifact byte counts (the checksum manifest supplies SHA-256 identities):

| Artifact | Bytes |
|---|---:|
| `coefficient.json` | 5642 |
| `coefficient.py` | 8461 |
| `density23.json` | 3672 |
| `density23.py` | 11593 |
| `independent.out` | 249 |
| `independent.py` | 3310 |
| `sibling.json` | 24482 |
| `sibling.py` | 15691 |
| `velu.json` | 247 |
| `velu.py` | 4197 |
| `fixed-lines-23/enumerate.py` | 38372 |
| `fixed-lines-23/fixed-lines-data.txt.gz` | 160916 |
| `fixed-lines-23/fixed-lines.json` | 8678 |
| `cross-check-23/linalg.json` | 4408 |
| `cross-check-23/linalg.py` | 21380 |
| `cross-check-23/smoothness.out` | 84 |
| `cross-check-23/smoothness.sing` | 1345 |
| `detector-23/a5.py` | 1678 |
| `detector-23/certificate.json` | 5579 |
| `detector-23/certificate.py` | 7524 |
| `detector-23/compare.py` | 4308 |
| `detector-23/comparison.json` | 5074 |
| `detector-23/detector_la.py` | 11561 |
| `detector-23/geometry.py` | 19303 |
| `detector-23/gf.py` | 6779 |
| `detector-23/identities.json` | 570 |
| `detector-23/identities.py` | 2883 |
| `detector-23/replay.sh` | 1307 |
| `detector-23/results.json` | 13422 |
| `detector-23/run.py` | 16744 |
| `detector-23/smoothness.json` | 279 |
| `detector-23/smoothness.py` | 1484 |
| `conjugate-47/arith47.json` | 2407 |
| `conjugate-47/arith47.py` | 7668 |
| `conjugate-47/compare47.py` | 2633 |
| `conjugate-47/comparison47.json` | 1070 |
| `conjugate-47/conditions-47-40.json` | 330 |
| `conjugate-47/conditions.gp` | 2063 |
| `conjugate-47/conj-47-40.json` | 2863 |
| `conjugate-47/conj.py` | 23558 |
| `conjugate-47/conjcert.gp` | 12844 |
| `conjugate-47/fixed-47-40-0-014532.json` | 483 |
| `conjugate-47/fixed-47-40-0-104523.json` | 480 |
| `conjugate-47/fixed-47-40-0-123450.json` | 460 |
| `conjugate-47/fixed-47-40-1-014532.json` | 483 |
| `conjugate-47/fixed-47-40-1-104523.json` | 480 |
| `conjugate-47/fixed-47-40-1-123450.json` | 460 |
| `conjugate-47/fixed-lines-47-40-data.txt.gz` | 458709 |
| `conjugate-47/la.py` | 16847 |
| `conjugate-47/la_odd.py` | 3709 |
| `conjugate-47/replay47.sh` | 2231 |
| `conjugate-47/smooth47.json` | 424 |
| `conjugate-47/smooth47.out` | 121 |
| `conjugate-47/smooth47.py` | 2230 |
| `conjugate-47/smooth47.sing` | 1450 |
| `conjugate-47/solve47.json` | 4932 |
| `conjugate-47/solve47.py` | 3081 |
| `conjugate-53/arith53.json` | 1939 |
| `conjugate-53/arith53.py` | 6452 |
| `conjugate-53/compare53.py` | 2354 |
| `conjugate-53/comparison53.json` | 1070 |
| `conjugate-53/conditions-53-2.json` | 324 |
| `conjugate-53/conditions.gp` | 2063 |
| `conjugate-53/conj-53-2.json` | 2924 |
| `conjugate-53/conjcert.gp` | 12843 |
| `conjugate-53/conj.py` | 23558 |
| `conjugate-53/fixed-53-2-0-014532.json` | 484 |
| `conjugate-53/fixed-53-2-0-104523.json` | 481 |
| `conjugate-53/fixed-53-2-0-123450.json` | 478 |
| `conjugate-53/fixed-53-2-1-014532.json` | 484 |
| `conjugate-53/fixed-53-2-1-104523.json` | 481 |
| `conjugate-53/fixed-53-2-1-123450.json` | 478 |
| `conjugate-53/fixed-lines-53-2-data.txt.gz` | 589223 |
| `conjugate-53/la_odd.py` | 3709 |
| `conjugate-53/la.py` | 16847 |
| `conjugate-53/replay53.sh` | 2078 |
| `conjugate-53/smooth53.json` | 422 |
| `conjugate-53/smooth53.out` | 120 |
| `conjugate-53/smooth53.py` | 1504 |
| `conjugate-53/smooth53.sing` | 1447 |
| `conjugate-53/solve53.json` | 5090 |
| `conjugate-53/solve53.py` | 2519 |
| `value-table/value-table.json` | 3278 |
| `value-table/value_table.py` | 19372 |
| `propagation-47/propagation47-gp.txt` | 1566 |
| `propagation-47/propagation47.gp` | 4220 |
| `propagation-47/propagation47.json` | 3292 |
| `propagation-47/propagation47.py` | 11108 |
