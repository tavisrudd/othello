# Referee report (cold read): A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles

Manuscript: `papers/sym3-bst-comparison/sym3-bst-comparison.tex` (17-page PDF), with `README.md`,
`height-calculation.md` and `verification/`. Read in full, including both appendices and the
bibliography. Companion repositories consulted read-only under `~/src/math-papers/`. No drafting
history, earlier review or response was read.

## 1. Summary and contribution

The paper studies the elliptic curve E = 39a4 and the two Buhler–Schoen–Top cycles on E^3 at the
family parameter t = 5/2, projected to the Sym^3 isotypic part (C_A, C_B). It defines

    q = (L''(Sym^3 E, 2)/2) / (Omega R),   Omega = u_+ u_-^3 / (2 pi),

with R the determinant of the Beilinson–Bloch height matrix of C_A, C_B, and asserts
(Theorem 1) that, under eight hypotheses (H1)–(H8), q lies in an interval of width about
1.0e-19 around 1/638976 = 1/(2^14 * 3 * 13), which excludes every other rational of denominator
up to 1.5e13. An uncertified PARI value of L''(2) improves the agreement to about 38 digits.

What is actually proved in the text:

- Lemma 2: the divisors D_ij are principal over Q.
- Proposition 3: given (H1) and two quoted results of Gu, the pairing <C_i, C_j> equals
  -1/96 times an adelic mean of log|F_ij|.
- Lemmas 4–6: integer separation of (c_0,c_1,c_2) = (34,29,4), d_A = -3072, d_B = 0,
  (n,k) = (0,3072) from numerical enclosures plus assumed integrality and size bounds.
- Lemma 8: conductor, gamma factor, bad Euler factors, root number +1.
- The period formula u_+ = 2K(3/16), u_- = 2K(13/16).
- The arithmetic of the final interval and the denominator bound.

What is hypothesized: the whole geometric content of the height evaluation ((H2)–(H5): normal
function source, archimedean frames, local orders, identity-vertex avoidance, Haar constant
term), the validity of the ball computations ((H6)), the analytic continuation and functional
equation ((H7)), and the validity of a closed-source L-value run ((H8)). (H1) is a known
theorem stated as a hypothesis.

A final section formulates a rank-two analogue of Dummigan–Watkins Conjecture 2.3 and observes
that 13q has even valuation at every prime >= 5, a one-bit consistency test.

## 2. Significance and scope; literature positioning

A numerical rank-two Beilinson–Bloch leading-term comparison with an absolute height determinant
for Chow-group cycles of codimension two is rare and of real interest; Buhler–Schoen–Top had
only the cycle independence and an approximate L''(2). The observed value 1/(2^14 * 3 * 13),
with only the primes 2, 3 and the bad primes of E, at 38 digits, is striking, and if the height
is right it is a valuable data point.

The scope is narrow (one curve, one parameter), and the paper is candid that it proves neither
L(2) = 0 nor any leading-term formula. The Related Work paragraph is broad and, as far as I can
judge without the sources, fair: BST, Schoen, Martin–Watkins, Gross–Kudla, Gross–Schoen, Zhang,
Yuan–Zhang–Zhang, Wang, Mundy, Loeffler–Zerbes, de Jong, Gao–Zhang, Gu, Bloch–de Jong–Sertoz,
Burgos Gil–Gubler–Kunnemann, Shnidman–Sweeting, A'Campo–Bekki–Horawa. It makes no priority
claim. Gaps in positioning:

- No source is cited for (H1) (Chambert-Loir, Chambert-Loir–Thuillier, Gubler's canonical
  measures on abelian varieties). This is the standard literature and should be cited so
  that (H1) becomes an imported theorem.
- (H7) is attributed to Kim–Shahidi and Newton–Thorne "together with the matching of local
  factors ... not proved here". For a semistable curve the local components at 3 and 13 are
  unramified twists of Steinberg, and Kim–Shahidi's symmetric cube is compatible with the local
  correspondence; this should be a cited theorem, not a hypothesis. The companion Selmer paper
  (sym5-fano-selmer, Theorem "Analytic order") states the Sym^5 analogue as a theorem, so the
  hypothesis status here looks inconsistent across the series.
- The main input, Gu (arXiv 2609.33223v2), is a very recent preprint; the dependence on a
  preprint for the central reduction should be said in the introduction.

The significance of the paper as written depends almost entirely on how much weight the reader
gives to (H2)–(H6). See major comment 1.

## 3. Correctness

### 3.1 Steps checked by hand and found correct

- Section 2: a(5/2) = 10/3, a' = -19/3; the map (X,Y) = (e r^2, e r v) does land on
  E_a (v^2 = e r^4 + 2a(a-2) r^2 + e from the quartic); X = (8/3)^2 x, Y = (8/3)^3 (y + x/2)
  carries E_a at a = 10/3 to y^2 + xy = x^3 + x^2 + x. chi([-1]) = -1, hence Pi[-1]_* = -Pi.
- Lemma 2: the parity argument on Kunneth components, torsion-freeness, Pic^0 and [-1]^*, and
  descent via a rational point are all correct.
- Proposition 3: g = 3, q = 2, d = 1; Beauville degree one; primitivity L.C_i = 0 (the slice
  argument is correct in rational Chow); Pi self-adjoint; the sign-sum argument that only
  6 P_1 P_2 P_3 survives in both Q^3 and (m^*L)^3; constants -1/(6*48) -> -1/288 -> -1/576 on
  D_ij -> -6/576 = -1/96; -1/24 for 2C_i. All correct, granted Gu's two statements and that
  Gu's Theorem 1.3 holds for reducible/non-effective V (needed for the polarization step; the
  paper should say whether Gu states it for cycles or for subvarieties).
- Proposition 7: isogeny factor 4^3 = 64 and the passage to half-differences
  (H_AA = (.)/4, H_BB = 16(.), H_AB = (.)/4) are consistent, given that the mixed potential
  "includes the isogeny".
- Lemma 8: Weil–Deligne type chi x sp(4), Euler factors, conductor exponent 3, N = 39^3 = 59319,
  local root numbers -a_p, epsilon_infinity = -1, global +1; gamma factor
  Gamma_C(s) Gamma_C(s-1). Correct.
- Period: completing the square, the 2-isogenous cubic with roots 13/4, 0, -3/4, moduli 3/16 and
  13/16, the index-two lattice <2r, r+ih>. Correct.
- Proof of Theorem 1: the denominator argument and "order exactly two if L(2) = 0" are correct.
- Appendix B identity: with Lambda'(2) = 0, L'' = Lambda''/g + ((log g)'^2 - (log g)'')L at 2.
  Correct. Deligne bound |a_n| <= d_4(n) n^{3/2} is the right one.

### 3.2 Numbers recomputed (mpmath, 60 digits; my own script)

| Printed quantity                                         | Recomputed                         | Verdict |
|----------------------------------------------------------|------------------------------------|---------|
| Omega = 50.33566216074022234078618286433780697784...     | ...6977849656                      | agrees  |
| D at a = 10/3 and a' = -19/3 (Appendix A)                | exact match                        | agrees  |
| corrections c_A, c_B' from -D, 96 log 3, -24 log 13, d   | exact match with Table 2           | agrees  |
| H_AA, H_AB, H_BB                                         | 14.662116698382, -83.601951538144, 2444.393403535922 | agrees |
| R = 28850.69503841322385966038480655407716724            | ...77167240                        | agrees  |
| q interval endpoints (1e6 q)                             | 1.56500400641020566, ...030657     | inside printed endpoints |
| relative distance of interval from 1/638976              | 3.24e-14                           | < 3.3e-14 |
| w < 1.011e-19, 1/(638976 w) > 1.5e13                     | 1.01e-19, 1.5495e13                | agrees  |
| PARI-based q - 1/638976                                  | 6.5e-45 at centres                 | consistent with 2.3e-44 |
| Lemma 6: 2H+3072 < s_0, gcd = 1, first term < 0.00947    | 5.94e13 < 5.79e15, 1, 0.009462     | agrees  |
| Lemma 6: lambda - 3072 log 7, second term                | -1.24e-37, 5.18e-21                | agrees  |
| 4/gamma(2) = 8 pi^3 ~ 248; coefficient ~ 0.483           | 248.0502, 0.48288                  | agrees  |
| half-width 1.47e-13 of L''(2)                            | 1.26e-13 + 2.0e-14                 | agrees  |

`bash verification/replay.sh --check` was run: PASS (well under a second). The slower modes
(`--comparison`, `--singular`, `--profile`, `--source`, `--regular`, `--pari`) were not run,
because they regenerate files inside the paper tree and I was restricted to read-only access.
An independent PARI run of `lfunsympow` (60 digits, with `lfuncheckfeq`) hit my 300-second
limit without output, so the L-value was not independently recomputed; the recorded `verification/data/lvalue/lvalue.out` (conductor 59319, Vga [-1,0,0,1],
root number 1, feq check -365 bits, L''(2) = 4.5454566010495298...) is consistent with the text.

### 3.3 Status by ingredient

- Proved in the paper: Lemma 2; Proposition 3 modulo imports; Lemmas 4–6 (pure arithmetic on
  hypotheses); Lemma 8; period; final interval arithmetic.
- Imported: Gu Theorem 1.3 and Proposition 5.3 (quoted; I could not check the quotes, the source
  is not among the materials I was allowed to read); Dummigan–Watkins Proposition 3.3(2),
  Proposition 4.2, Lemma 3.4, Section 4 equations (quoted; arithmetic from the quotes checked,
  quotes not checked against the source); BST Theorem 6.1, criterion 6.2, Table 9.3 (not checked);
  Kunnemann for unconditional existence of the pairing (not checked).
- Hypothesized: (H1) (should be imported), (H2)–(H5) (the substance), (H6) and (H8)
  (correctness of computations), (H7) (should be imported).
- Computation only: the three potential balls, the cusp enclosures, the c_i ratio enclosures,
  the L''(2) enclosure, the PARI value.

### 3.4 Companion statements

- sym5-fano-heights (public mirror): checked that its title, object (two Fano cycles on E^5,
  176c2, prime 11) and method description match what this paper says about it ("comparison of
  the same kind", "lemmas stated for five slots, surfaces and the prime 11"). The paper
  explicitly does not import any of its lemmas as proofs, so no statement-level import exists to
  check. I did not verify the supplement's sentence that the five-slot "integral source,
  identity torus and complex Haar measure" arguments are "developed" there beyond finding Haar
  mean material in `sections/finite.tex`, `green-continuation.tex`, `mixed-frame-means.tex`.
- sym5-fano-selmer: checked that "the cycles and the order of vanishing come from [Rudd]" matches
  its Theorem "Analytic order; computer-assisted" (order exactly two at s = 3).
- sym5-fano-family, sym5-fano-second-fibre, sym5-griffiths-tower: not cited by this paper; not
  checked. No companion replay was run (none is needed for any import here).

## 4. Exposition and organization

The paper is unusually explicit about status: the abstract, Table 1 and the "What is certified"
paragraph tell the reader what is assumed. The abstract and the README lede are word-for-word
the same and both state the object (39a4, BST cycles at t = 5/2), the result (interval around
1/638976, denominator bound), the mechanism (cusp limits fix finite-place corrections) and the
boundary (L(2) = 0 unproved, hypotheses, exact equality open). They agree with Theorem 1.

Weak points:

- The verb "We prove" opens the abstract, but what is proved is an arithmetic consequence of
  hypotheses that carry all the difficulty. See major comment 1.
- Section 3 and Appendix A are very hard to follow. The hypotheses use undefined or
  half-defined terms ("canonical gauge", "good double cover", "unscaled diagonal", "infinity
  chart", "reciprocal four-line mean", "vertical order", "horizontal order", "divisor units",
  "word pairing", "period cube", "folded radius"). Appendix A arguments are telegraphic lists of
  assertions; the paper itself calls them "outlines rather than proofs".
- Hypotheses (H2)–(H5) and Statements A.1–A.5 overlap but are not the same (see major
  comment 3).
- `height-calculation.md` is nearly a verbatim copy of Appendix A; it adds little.

## 5. Major comments

1. **The theorem is conditional on its own hard content.** (H2)–(H5) are not standard
   conjectures; they are the paper's claims about the normal function, the frames, the local
   orders, the avoidance of the neutral point and the Haar constant term, i.e. the entire
   determination of R. Appendix A supports them only by outlines. As it stands the paper
   establishes: "a number R produced by a described procedure satisfies L''(2)/(2 Omega R) ~
   1/638976". Whether R is the Beilinson–Bloch height determinant is not established. Either
   (a) prove (H2)–(H5) with full arguments (the appendix says the same method is carried out for
   five slots in the companion; then the three-slot statements should be written out and proved
   here, or deduced from general lemmas), or (b) present the paper as a computation with
   numerical evidence: replace "We prove" by a formulation that makes R a conditionally
   identified quantity, and call Theorem 1 a conditional/computer-assisted proposition. In case
   (b) the 38-digit agreement should be offered openly as a posteriori evidence for the
   hypotheses, while keeping the statement that the corrections were fixed before comparing.

2. **An independent test of the height hypotheses is needed.** (H2), (H3) and (H5) are
   statements about the whole family, and BST prove rank at least two in eleven cases. Running
   the same procedure at a second parameter and finding again a rational of small height would
   test the framework far better than a single match, and would address the natural worry about
   selection among candidate corrections. Short of that: a direct (low-precision) check of one
   height entry by a different method, or of positivity/symmetry relations not built in.

3. **Hypotheses versus Statements.** The theorem assumes (H2)–(H6); Appendix A says "the
   theorem assumes the statements". But Statement A.1 asserts (34,29,4), Statement A.4 asserts
   d_A = -3072, d_B = 0, and Statement A.5 contains a numerical enclosure, which are the
   conclusions of Lemmas 4–6 or part of (H6), not of (H2)–(H5). State one list. Make each
   hypothesis a self-contained mathematical assertion with all terms defined, so that a reader
   could in principle prove or refute it.

4. **(H1) and (H7) should be theorems.** Cite Chambert-Loir/Thuillier and Gubler for (H1), and
   Kim–Shahidi with local compatibility for (H7), and remove them from the hypothesis list, or
   explain precisely what is missing. As written the reader cannot tell conventional hypotheses
   from doubtful ones.

5. **(H8) rests on an undistributed executable.** The certified L''(2) is produced by a
   closed program identified only by a hash; the shipped checker only decodes the certificate.
   No reader can verify it. The 13-digit limit is an implementation artifact (fixed-point
   summation at about 1e-16 with tails below 1e-100). Provide an open ball-arithmetic
   implementation (python-flint is already a dependency of the slower replay modes) and raise
   the working precision; this would both remove (H8) as a trust assumption and bring the
   certified agreement near the 38 digits of the PARI comparison. Until then "certified" is too
   strong a word for the interval; the title of the theorem "Bounded rational comparison"
   depends on it.

6. **Derivation of the horizontal logarithm D and of the fixed corrections.** Statement A.2's
   argument gives coefficients 288, -216, -72 on log|a+1|, log|a+2|, log|a-2| and Haar slopes
   0, -576, yet D(a) = -288 log|(a+1)/3| + 192 log|(a+2)/4| with no a-2 term; the passage from
   one to the other, the normalizing constants 3 and 4, and the sign are not shown. Likewise
   "mean 2304 at three in the infinity chart", "-24 log 13", and "5 and 29 contribute zero"
   (why 5 and 29?) are asserted without derivation. The corrections are large compared with the
   potentials (128 log 7 ~ 249 against P_AB ~ 85), so R depends on every one of these integers.
   Each needs a derivation a reader can follow, or at least a table: cusp, prime, chart,
   quantity, value, where computed in `verification/`.

7. **The integrality and size inputs of Lemmas 5 and 6.** d_A, d_B in (1/2)Z "by the degree of
   the good cover", c in Q^* a {2,7}-unit, and |k| <= 2H with H = 96 * 6^2 * 2048^3 are part of
   (H4)(d). The Bezout sketch (degrees "at most 676", "below 2048") is not checkable as
   written. The conclusion is insensitive to H (s_0 exceeds 2H by a factor near 100, and the
   enclosure is at 1e-37), so the real risk is in integrality and in the claim that only 2 and 7
   occur; these deserve proofs. Also explain why 3072 appears both as -d_A and as k.

## 6. Minor comments

1. Abstract: "about thirteen significant digits" is the relative width 3.3e-14; say "relative
   error below 3.3e-14" as in Section 5.
2. Section 1, "Kunnemann constructs this pairing unconditionally": give the precise theorem
   and say which model/normalization; the same for "see [gu, 2.1]".
3. Section 1: "They prove independence for the case studied here [criterion 6.2 and Table 9.3]":
   say independent in which group (Griffiths group? Chow modulo what?) and whether after
   projection by Pi.
4. Remark 1 (BST normalization) is explicitly unproved and unused; either prove
   P_*(2 Ce V_i) = 6 C_i or shorten to one sentence. The reader does need to know whether
   C_A, C_B are nonzero multiples of the BST cycles, since the BST independence result is
   quoted for them.
5. Section 2: "Use the image cycles with proper pushforward multiplicities": state the degree of
   D_a -> V_a.
6. Section 2: "We choose its sign so that the dual pulls back dX/Y with multiplier -2/t": say
   that the determinant, hence q, does not depend on it (said) and where the sign enters
   Table 2.
7. Proposition 3: the symbol q is used both for the codimension and for the main ratio; L for
   the line bundle and the L-function; g for the genus/dimension, the group element, the normal
   function coefficient and (Appendix B) N^{s/2} gamma; Lambda for the completed L-function and
   Lambda_C for a lattice; H for heights, the Bezout bound and a Frobenius factor; K for the
   elliptic integral, a field, the kernel and a growth constant; R for the determinant and R_0
   for a residue; w for the weight, the width, the local parameter and w_v. Disambiguate.
8. Proposition 3, proof: "Signed permutations preserve L-bar, hence the pairing and F_L" – the
   pairing here does not involve L (g+1-2q = 0); say so, since this is also what makes the
   isogeny adjunction in Proposition 7 legitimate.
9. (H4)(a) holds by definition at good primes; the content is at 3 and 13. Say so. The
   "Target normalization" paragraph (trinodal quartics, loops, cancellation) is an outline of
   the same quality as Appendix A and should be labelled as such.
10. "The corrections" paragraph: the anchor of the mixed frame is t = 0 in (H3) but the zero
    of the mixed potential is at a = a' = -3/2 (t = +-i); explain the relation.
11. Table 2 caption "The reciprocal diagonal precedes the isogeny" is cryptic; say "the row
    B'B' is on E_{a'}^3, before applying psi".
12. Proposition 7: the half-width 1e-11 quoted for H_ij is far cruder than the balls; give the
    true radii or drop.
13. Section 4: "These data agree with those of PARI/GP ... to about 2^{-365}": a numerical
    functional-equation check is evidence for (H7)+(Lemma 8), worth saying in that form.
14. Section 4 says "both lower-order terms are retained" in L'' = (Lambda'' - 2G'L' - G''L)/G,
    while Appendix B uses Lambda'(2) = 0 to eliminate L' and keeps only an L(2) term. Both are
    correct; make them agree, and say what the enclosure of L'(2) is used for.
15. Appendix B: "sums truncated at n = 1e5", "192 sample points", "three arms": define the
    arms (orders 0, 1, 2) and the mesh variable; state the kernel cell bound used.
16. Section 5: the index I "in the integral Selmer lattice S" needs a definition (a global
    lattice, or prime by prime); as stated the conjecture is not precise enough to be tested
    beyond the square-class statement. Say so.
17. Section 5: the parity test has little power: 13 is a bad prime and q has only the primes
    2, 3, 13. The text concedes "a single parity bit"; the section title could too.
18. `refs.bib` contains an uncited entry (Kimura).
19. `.zenodo.json` description is stale relative to the paper: "isolates 1/638976 among the
    positive rationals of height at most 10^8" and "independent high-precision numerical
    comparison", against the paper's denominator bound 1.5e13.
20. The supplement says the five-slot arguments "are developed in" the companion, while the
    paper says they "are not cited here as proofs". Align the two sentences.
21. The 1e-38 enclosure for Omega "follows from the positive hypergeometric series": give the
    number of terms or point to the script.
22. Date/versions: Gu is cited as arXiv v2 of 2 October 2026; pin theorem numbers to that
    version in the text (done in the bib only).

## 7. Recommendation

**Major revision.** Everything I could check is correct: the algebraic reduction to adelic
means, the local L-data, the period, every printed number and bound, and the default replay.
The numerical phenomenon is striking and worth publishing. But the main theorem is conditional
on hypotheses (H2)–(H6) that constitute the height computation itself and are supported only by
outlines, and on a certified L-value that no reader can reproduce ((H8)); two further hypotheses
((H1), (H7)) are known theorems left uncited. The paper should either supply proofs of the
height inputs or be recast as a carefully documented computation with evidence (ideally with a
second parameter and an open certified L-value). With (H1), (H7), (H8) discharged and (H2)–(H5)
either proved or made precise and independently tested, I would expect to recommend acceptance
in a journal that publishes computational arithmetic geometry.

## Process detail and disclosure

- AI assistance disclosure: present, in the manuscript (unnumbered final section) and in
  `README.md`; same wording.
- Manuscript body: no drafting history, task IDs or review-round language found. The phrase
  "a second run reproduced it byte for byte" and the executable hash are reproducibility
  detail, acceptable.
- `README.md`: no process detail; "which confirms the published file rather than the
  mathematics" is fine.
- `verification/README.md`: no process detail found; mentions undistributed "Ergodis libraries
  and Evolve", which a reader cannot obtain.
- `claim-proof-novelty-ledger.md` (paper root): contains process language ("checked in this
  round", "was not checked in this round", literature-cache keys and a local SHA).
- `literature-audit.md` (paper root): contains internal task IDs (C1339, C1367), "the auditor",
  and the statement that none of the external works was read in full text. If either file ships
  with the public release it should be cleaned or excluded.
- `.zenodo.json`: stale description (minor comment 19).
