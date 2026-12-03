# Response to the cold referee report on Paper B

Report: `notes/C1322/cold-referee-report.md` (reviewed PDF at `51de1a25b`,
recommendation major revision). Manuscript: `papers/sym5-fano-selmer/`.
Labels below are LaTeX labels of the revised source; section files are under
`papers/sym5-fano-selmer/sections/`. The computational supplement is
`papers/sym5-fano-selmer/verification/` (file names there carry no task IDs).

Sources for the numbers added in the revision: the certificate files of the
supplement (copied from `notes/C1308`, `notes/C1307`, `notes/C1322/K1`–`K4`,
`notes/C1322/analytic` after rechecking every source manifest), the source
scripts, and the K1–K4 reports. Every printed number was checked against a
certificate file or recomputed by a program now in the supplement.

## Major comment 1: accessible and auditable computational record

> "the supplied PDF contains neither the underlying artifacts nor a stable
> retrieval identifier … provide an archived computational supplement and
> distinguish clearly between an output-producing program and a verifier of a
> mathematical certificate"; document models, embeddings, integral bases,
> units, characters; fixed-line completeness and exceptional cases;
> finite-field witnesses; certified inequalities.

Changes.

1. Supplement built in `verification/`: every program, compact output and
   input witness for each computer-assisted statement, the four controls,
   and the analytic checks; flat layout, `SHA256SUMS` over every file,
   `README.md` with role, kind, replay command and run time for each program.
   Large intermediates (octic prime stream and moment table; the PARI
   integral basis of M, about 2 MB) are regenerate-only and enter outputs by
   hash. Provenance and the only content changes (import paths, comments,
   the K3 schema label) are listed in its README.
2. DOI: the text says the supplement is "archived with this article"; the
   macro `\supplementdoi` in `sym5_fano_selmer.tex` (empty now) prints the DOI
   through `\supplementcite` once set. No DOI was invented.
3. Section 7 (`sec:computational-checks`) rewritten. It defines producer and
   verifier, exact and rigorous-bound computations, and Table
   `tab:certificates` classifies every program with its second route. All
   repository paths, manifest hashes and history were removed from the
   manuscript.
4. Fixed-line completeness (Section 7, "Fixed lines" and "Incidence"):
   echelon-basis enumeration, the polar test, the second enumerator, the
   Lefschetz count formula asserted per class (counts at 97 and 653 printed),
   handling of undefined edges (lines meeting the base line), tangencies,
   points at infinity, the connectivity and extra-edge checks, chord
   recomputation, and what the outputs record.
5. Descent models: new producer `verification/descent_models.py` (output
   `descent_models.json`) records h_l, the dual kernel polynomial, d, the
   absolute polynomial of M, images of the generators, and the hash of the
   PARI integral basis of the unit coordinates. Torsion basis and Weil
   pairing at q0 = 65731 are printed in Section 4.4 (`subsec:two-rows`);
   the generator sigma and theta(sigma) = 5 are fixed in Sections 4.2–4.3.
6. Finite-field witnesses: Table `tab:transport` (new) and its verifier
   `verification/transport_table.py`; the calibration witness in
   `lem:calibration`; the unit line-log matrices in `prop:unit-kernel` and
   `lem:index-prime`.
7. Certified inequalities: `lem:packing` and `prop:class-number` (major
   comment 4), Tables `tab:hecke-budget` and `tab:central-budget` (major
   comment 5).

What a replay proves is now stated: for producers, reproducibility only;
for verifiers, the checked property of the witness.

Replays: on 2026-12-03 the following were replayed from the supplement
folder and matched byte for byte: `reciprocal_pair`, `frobenius-intersection`,
`source_orbits`, `detector_rows`, `twist_target`, `twist_fixed_lines`,
`rational_pair_97` (and `rational_pair_chords` ran clean),
`selmer_descent_fields`, `selmer_descent_rows`, `selmer_unit_basis`,
`selmer_relative_regulator`, `hecke_value_estimate`, `hecke_ray_character`,
`central_derivative`, `cm_transfer`, `hecke_unit_separation`, K1 at 23 and
`k1_independence_row`, K2 (`k2_descent_rows`, marked sums at 23 and 97,
`k2_graph_rows`, `k2_compare`), the two analytic `.gp` checks, and the two
new programs (`transport_table`, `descent_models`, each run twice). Not
replayed (over 30 minutes): the octic value, K1 at 97 and 653, K3, K4; their
recorded replays are cited. Import paths of `k4_direct`, `k4_close`,
`hecke_value_integral` were smoke-tested after the path changes.

## Major comment 2: units versus their character projections

> "Proposition 4.9 says … images forming a basis of K_u … Lemma 4.12 … the
> unprojected classes cannot literally all belong to the theta-eigenspace …
> state [e_theta] explicitly … the local test … must be applied to a
> representative of the projected class."

Agreed; the certificates already project, the text did not say so.

- `eq:e-theta` defines e_vartheta; sigma fixed with theta(sigma) = 5
  (`subsec:residual`, `subsec:kummer`, with its action on sqrt d and x(Q)).
- K_u is defined as e_theta of the units; [u]_theta := e_theta[u]; on
  relative units e_theta = 4 sigma + 2 mod 7 (`subsec:kummer`).
- The loc_7 paragraph after `lem:ordinary` is rewritten: P is Delta-stable,
  the local target is the theta-part of M_P^x / 7th powers; the test is
  applied to u_theta = prod sigma^j(u)^{3^j}, which represents
  6 e_theta[u] = -[u]_theta; the seventh-power criterion modulo P^3 is
  justified (no mu_7, absolute ramification 2 < 6); the identification of the
  local line with F_7 is by the reference class z_theta, and only the kernel
  matters. The previous form z - z^2/2 was not what the certificate computes
  and was removed.
- Moment: torsion basis, Weil pairing value and place labelling stated, on
  the same representative.
- `prop:unit-kernel`: statement in terms of [u_j]_theta, rows evaluated on
  u_{j,theta} (sign convention stated; kernels unaffected), the 4x4 line-log
  matrix (det 3) printed, kernel basis [u1 u3^6 u4]_theta, [u2 u3^3]_theta
  with exponent vectors.
- `lem:index-prime`: theta^{-1} matrix (det 4) printed.
- `cor:cycles-units` (Section 5) uses the projected classes.

## Major comment 3: calibration and transport

> "omits the isomorphism and the lines at which the maps are evaluated …
> explain why … rationally proportional, and why the exhibited infinite-order
> difference determines the proportionality to be +1 or -1"; transport table
> including (deg phi)^2.

- `lem:calibration`: new paragraphs "The two maps are proportional" (Hom to a
  non-CM curve, pullbacks w (x) id_U, same image, hence b alpha' = a0 alpha)
  and "The witness" (D: r^2 = F(1-u^2), R': Y^2 = X^3+6X^2+3X-1,
  isomorphism (X,Y) -> (X+2,Y), lines L1, L2 with explicit spans, values
  f'(L1) = -f23(L1) = P = (15,-57), f'(L2) = -f23(L2) = -P, x(2P) = 1491/361
  so P has infinite order). Conclusion f' = -f23 exactly. Correction: the
  previous text called (15,∓57) "differences" and said "±"; they are values,
  and the sign is -1.
- Transport: Table `tab:transport` and the proof of `prop:independence` give,
  for each prime and source, the reduced root model, G_R, T_1, tau(T_1) on
  E, mu, and the factor 9 = (deg phi_z)^2 or 1. Verified by the new
  `verification/transport_table.py`, which also asserts agreement with the K1
  data and that phi_z lands on the model E_z.

## Major comment 4: regulator normalization and class-number isolation

> "display the logarithmic-coordinate conventions, real and complex place
> weights, and determinant calculation"; certification specification for
> `lem:packing`; "print a rigorous interval for P_0".

- `prop:class-number` proof: new paragraphs "Conventions", "Local factors",
  "What is computed". Weighted log charts (n_v = 1, 2), regulators as
  covolumes with an f-vector, compatible f-vectors, factorization over the
  five places of K: c_v = 12 n_v^2 per free orbit (explicit 6x6 determinant
  -12), c_v = 4 for the orbit of length three; product 4·12·48^3 =
  256·12^4. The certificate's exact determinant is the same number; the
  326-digit numerical comparison is described as such. |det Omega|^2 printed
  (`eq:regulator-constant`).
- `lem:packing` proof rewritten: Gram matrix in 2048-bit balls, scaled by
  2^20, rounded (< 0.51), minus 25 I (Gershgorin, 48·0.51 < 25); LLL with
  unimodular transform; exact LDL^T; conservative fixed-point Fincke–Pohst;
  41,368,797 vectors visited (a superset; the earlier text wrongly called
  them the elements of norm at most 707); agreement with PARI qfminim at
  radius 250 (31 vectors); the test u·sigma^3(u) ≡ 1 at four degree-one
  primes above 65731 with the positivity argument; volume with directed
  rounding: vol(B) ≥ 145541563595939920671/(2·10^15) = 72770.7817…
  Correction: the printed vol(B) > 72770 did not imply the bound (it gives
  22,776,543.8); the certified 72770.78… gives 22,776,299.11…
- `eq:P0`: certified interval 0.859331523172514 ≤ P_0 ≤ 0.859331523172515
  (from `hecke_unit_separation`). `cor:delta-zero` now derives
  -7.9453e-9 < P/P_0 - 1 < 7.9452e-9 from both enclosures.

## Major comment 5: contour scope and numerical error budgets

> "The displayed absolute-convergence and contour argument is available for
> c ≥ 7, not for arbitrary c ≥ 1"; tabulate the budgets, the complex L-value
> before squaring, and the budgets of §6.3.

- Agreed and corrected in `prop:hecke-value`: `eq:weight-decay`
  (|Gamma(w)^4 g_c(w)| ≍ |t|^{4x-2-4c}); the shift from Re w = 7 to -6 is
  stated for c ≥ 7, with the general condition 1 < x_0 < c + 1/2; the
  quadrature line Re w = 3 is noted to need c ≥ 7 as well. The certificate
  uses c = 10, 11. K3's use (Re w = 2, c = 6, 8) is valid by the general
  condition and is so stated in Section 7.
- Table `tab:hecke-budget`: Euler tail (3.681e-9, 4.718e-9), discretization
  (1.184e-12, 3e-15), node tail (≤ 1e-15), Taylor/binning/rounding inside the
  balls (≤ 5e-27 on each log), finite ball and final enclosure for c = 10 and
  11. The certificate now also records the real and imaginary parts of the
  finite-product value with their enclosures: the error sum (i)+(ii) bounds
  the modulus of the error, hence each part, and widens each ball. For c = 10,
  Re L_K(1,psi) in [0.926538261406, 0.926538268771] and Im L_K(1,psi) in
  [-0.029297896088, -0.029297888723] (c = 11 slightly wider); both rows are
  in the table. The rerun (about two minutes with twenty jobs, 0.4 GB)
  reproduced every earlier output field exactly; the |L|^2 enclosure is
  still taken from the disk, which is sharper than the rectangle of the two
  intervals (that would give [0.859331516133, 0.859331530212]). K3's value
  0.92653826509 - 0.02929789241 i lies in both enclosures, within 1e-11 of
  the ball in each part, with the same sign of Im, so both programs use psi
  and not its conjugate. Section 7, the supplement README (replay command,
  run time, provenance of the four new fields) and SHA256SUMS updated.
- Text of the budget corrected: the exact partial-fraction integral is on the
  integer line Re w = 7 only; M_2, M_4 are crude bounds keeping one weight
  factor; bin width < 1/128 stated.
- Section 6: Table `tab:central-budget` (three bounds for k = 1, 3, rounding,
  enclosures of Phi(0) and [z^2]Phi) and Q, beta, beta^2 - beta' printed.
  The stated L''(3) interval comes from unrounded balls in the certificate;
  the text now also gives the wider interval (40.146577, 40.147006) that
  follows from the rounded entries alone.

## Major comment 6: claims for control K2

> "this test cannot by itself detect an incorrect universal scale, a fixed
> half-trace factor, or a fixed transport multiplier … the probability 1/49
> requires a specified random model … present it as a heuristic."

Agreed. Section 7, paragraph K2, now says it tests compatibility across
primes, detects prime-dependent errors, and cannot detect errors common to
all primes (universal scale, fixed half-trace or transport factor, change of
cycle basis), since the fitted matrix absorbs any fixed invertible matrix;
1/49 is given as a heuristic with its model (the two residues at 653
independent and uniform). The paragraph after `cor:cycles-units` says the
same. The claim "tests the scale, the half-traces and the transport" was
removed.

K4 (referee: its incompleteness is not a gap). K4 is now complete
(`notes/C1322/K4/report--k4-direct-intersection.org`). Section 7, paragraph
K4, replaces the pending note: the exact reduction to graphs of i, the 60
cycles in 8 orbits, 48 points each with justified multiplicity one, direct
value 44 ≡ 5 mod 13 equal to the prediction, the fibre panel (8 of 9 pairs),
what is shared with the original verifiers and what is not, and that the
setting (coefficients mod 13, even group order) is analogous rather than
within the hypotheses of `thm:graph-functional`(3). The K4 bundle
(`k4_direct`, `k4_close`, `localmult`, `fastnf`, `degree_check` and the two
outputs) is in the supplement. `prob:other-residues` was updated.

## Minor comments

1. Domain of the models. Fixed in `subsec:curves`: discriminants
   2^12 3^12 z (z+27)^2 (z-5)^6 and 2^12 3^12 z^3 (z+27)^2 (z-5)^6; elliptic
   exactly when z(z+27)(z-5) ≠ 0 (and characteristic not 2, 3).
2. Residue class 4. `rem:prime-choice` rewritten: the conditions now include
   odd #E(F_p) (hypothesis of `thm:graph-functional`(3)); `lem:detector`
   covers residues 2 and 6; residue 4 has the same fixed-index set and the
   K1 prime scan (in `k1_independence_row.json`) finds the span condition at
   1453, but this is not part of the lemma. New finding: 1087 fails because
   #E(F_1087) = 1120 is even (the old remark listed it); the list is now
   23, 97, 653, 1409, 1453, with smoothness checked only at the first three.
3. Idempotents away from six. `lem:integrality` proof now splits
   Z_l[Delta] = Z_l[x]/(x^6-1) by the four comaximal factors; the faithful
   component is Z_l[x]/(x^2-x+1), which splits into the theta and
   theta^{-1} parts only for l = 7 (≡ 1 mod 3). No splitting of characters
   is assumed.
4. Geometric independence. `prop:griffiths` now states, and its proof uses,
   only `cor:independence` and `lem:torsion-free` (torsion-freeness from
   H^0(Q,T/7T) = 0); the upper bound and the octic value are not used.
5. External theorems. `cor:cycles-in-selmer` states the hypotheses and
   conclusion of Nizioł Theorem 3.2 (checked against the cached paper's
   introduction and statement) and how it is applied (abelian scheme over
   Z_7, i = 3, functoriality under Pi). `lem:sym5-analytic` is preceded by
   the hypotheses of the four results used (Newton–Thorne Thm A, Carayol,
   Henniart Thm 1.3, Cogdell Thm 9.1 with n ≥ 2).
6. Remark 6.3. `rem:conditional-order` lists the mod-29 computation as an
   explicit unproved input (0), not part of this paper's computations or
   supplement, alongside the three assumptions.
7. Editorial. The pending K4 note and the `\pending` macro are removed.
   Internal repository-history language is removed from the manuscript
   (paths, commit hashes, "internal review", "source notes"); Section 7 now
   refers only to the archived supplement. The distinction between analytic
   order "zero or two" and "exactly two" is unchanged.

   UNVERIFIED locators: partly resolved. The Bloch–Kato dimension formula is
   now also cited through Dainobu Proposition 5.2 (read). Not resolvable from
   the available sources: the BLR §1.2 locator (the cached book is an image
   scan without text; its note was reworded without internal-history
   language) and Collino's torsion-freeness (LNM 947, not accessible; used
   only as recalled in Beauville §3, which was read). These two notes remain
   in `refs.bib` and in the printed bibliography; they need a library check
   before submission.

## Corrections found during the revision (not raised by the referee)

- `lem:packing`: vol(B) > 72770 was too weak for the stated bound; corrected
  to the certified 72770.78…, and the enumeration count described correctly.
- `prop:unit-kernel` and the loc_7 paragraph: the log formula z - z^2/2 was
  not the certificate's computation; replaced.
- `lem:calibration`: values versus differences, sign -1.
- `rem:prime-choice`: 1087 excluded (even group order).
- The contour formula's range of c (also raised by the referee).
