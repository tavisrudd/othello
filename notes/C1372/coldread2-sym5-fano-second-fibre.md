# Referee report (cold read): "A Second Leading-Term Comparison for a Symmetric Fifth Power"

Manuscript read: `papers/sym5-fano-second-fibre/sym5_fano_second_fibre.tex` (single file, no
`\input`), the built PDF (current with the source), `README.md`, `verification/README.md`,
`verification/height-inputs.md`, and the small index/output files under `verification/`.
Companions consulted read-only: `~/src/math-papers/sym5-fano-heights`, `sym5-fano-family`,
`sym5-fano-selmer`. The paper does not cite `sym5-griffiths-tower` or `sym3-bst-comparison`, so
those were not needed. Nothing under `notes/` was read. Date of read: 2026-12-06.

## 1. Summary and contribution

For the elliptic curve `E: y^2 = x^3 - 3024x - 26136` (conductor `2^6 3^4 29`, positive
discriminant, split multiplicative at 29 with `v_29(Delta) = 3`), the fibre `u = 3/2` of the
author's Fano family, the paper compares

    q = L''(Sym^5 E, 3) / (2 Omega R)

with the fraction `q_* = 405/29^3`, where `R` is the absolute height determinant of two named
Fano cycles `A, B` on `E^5` and `Omega = 8 U^6 V^3/(2 pi)^3` is a Deligne period.

- Theorem 1 (direct comparison): from retained enclosures of the real height entries, a fixed
  table of finite height coefficients, enclosures of smoothed Dirichlet sums through
  `M = 1.46e10`, and the assumed functional equation, `q` lies in an interval of relative
  half-width `1.125e-6` about `q_*`.
- Corollary 2: adding a retained enclosure `|L(3)| < 4.26e-10` narrows this to `8.1e-9`.
- Proposition 4 and Corollary 5: under Bloch--Kato in the Burns--Flach normalization, central
  vanishing, a rank-two motivic hypothesis, finiteness and nondegeneracy, `q I^2` equals an
  explicit product; consequently `q` lies in `29 a (Q^x)^2` with `a` in eight classes, with
  denominator prime to seven.
- A complete bounded search (height `10^6`, coarse interval) finds 31 fractions of the allowed
  shape, of which only `q_*` lies in the direct interval. `q_* = c_29/8`, where
  `c_29 = 3240/29^3` is the local factor at 29 computed in the paper.

The paper is explicit that exact equality, rationality of `q`, and `L(3) = 0` are open, and
that the uncertified agreement of interval midpoints with `q_*` (about `8e-15`) is evidence,
not proof.

## 2. Significance and scope; literature positioning

A numerical test of a Bloch--Kato leading-term formula in analytic rank two, for a degree-six
motive, with an actual Beilinson--Bloch height determinant of explicit codimension-three
cycles, is rare, and a second independent data point (different multiplicative prime,
different discriminant sign, different additive primes) is a legitimate and useful
contribution. The paper is a companion note: nearly all the geometry and the height method
are imported. Its own content is (i) the specialization of the local-factor computation to
this curve, in particular the factor at 29, (ii) the square-class restriction and the search,
and (iii) the numerical comparison. That scope is stated accurately.

The related-work paragraph is appropriate and well chosen (Gross--Zagier, Zhang, Yuan--Zhang--
Zhang, Golyshev, Golyshev--Kerr, A'Campo--Bekki--Horawa, Bloch--de Jong--Sertoz,
Buhler--Schoen--Top, Martin--Watkins, Dummigan--Watkins, Gu, Burgos Gil--Gubler--Kunnemann).
Two gaps: (a) no reference for local--global compatibility of the Newton--Thorne
representation at the bad primes (see major comment 3), which is what would turn hypothesis
(H3) from an assumption into a finite local computation; (b) no reference for conductor
exponents / local root numbers of symmetric powers at 2 and 3 beyond the software citation
(Martin--Watkins is cited only in the survey sentence). I could not check any external
reference against its text in this read; arXiv identifiers and pinpoints (Dummigan--Watkins
Props. 3.3(1), 4.2; Bloch--Kato Thm. 4.1(iii), Prop. 3.8; Flach Thms. 1, 2; Newton--Thorne
Thm. A; Gu Thm. 1.3) are unverified by me.

## 3. Correctness

### 3.1 What I rechecked independently (all agree with the paper)

Done with PARI/GP 2.17 and standalone Python, not with the paper's scripts unless noted.

| Item                                                                                  | Result                                              |
|---------------------------------------------------------------------------------------|-----------------------------------------------------|
| Minimal model, conductor `2^6 3^4 29`, `Delta = 2^10 3^10 29^3 > 0`, no CM            | confirmed (`j = 50577408/24389`)                    |
| Split multiplicative at 29, `v_29(Delta) = 3`, `a_29 = 1`, `a_5 = -3`, `a_11 = 0`     | confirmed                                           |
| `N = 2^18 3^10 29^5 = 317499070821433344`, shifts, sign `+1`, bad factors `1,1,1-T`   | reproduced from `lfunsympow` (same software)        |
| `U`, `V` by AGM formulas vs `E.omega`; `10^6 Omega = 2.5945151716406368805...`        | confirmed to all printed digits                     |
| Factor 8 in `Omega` (Legendre relation + Vandermonde on exponents 0,2,4)              | rederived by hand; formula confirmed                |
| Global heights of Table 2 from eq. (2) + real entries; `R` in eq. (3)                 | confirmed (`R = 231288910.33903659515...`)          |
| `2 Omega R` in eq. (4)                                                                | confirmed                                           |
| `q` interval, `1.125e-6`, refined `8.08e-9`, bands for `q_*` and `q_2`                | confirmed                                           |
| Midpoint deviations `7.7e-15`, `7.6e-15`                                              | confirmed from the printed endpoints                |
| Eq. (5): `L'' = 4 S_2/gamma(3) + (l'^2 - l'') L(3)`                                   | rederived; correct                                  |
| `(log g)'(3)`, `(log g)''(3)`, `C = 234.609...`, `gamma(3) = 1/(4 pi^6)`              | confirmed symbolically and numerically              |
| `gamma(19)/gamma(3) = 16! 17! 18!/(2^49 pi^48)`                                       | confirmed                                           |
| Kernel bound `K_j(y) <= y^-sigma gamma(3+sigma)/sigma^j`                              | rederived (positive density, `t^j/j! <= e^{sigma t}/sigma^j`) |
| Second-moment tail `9.453e-10` at `sigma = 16`                                        | order of magnitude confirmed by hand (`~8e-10` leading term) |
| Error-budget table sums and products                                                  | confirmed                                           |
| Inertia matrix determinant `3^5 5! = 29160`; minor gcd `3240` (and `1620` at 11)      | confirmed by exhaustive minors                      |
| Cube argument for the Frobenius lift at `l = 3`                                       | correct                                             |
| `prod c_v / 4 = 2^{8+k_2} 3^{4+k_3} 5/29^3`; eq. (6)                                  | arithmetic confirmed                                |
| Valuation demands for `q_*` and `q_2`; square classes `a = 5` and `a = 6`             | confirmed                                           |
| Bounded search: 31 candidates, unique survivor, smallest two denominators             | confirmed by an independent brute-force enumeration |
| Calibration: 11357 unrestricted fractions; expected `0.094`                           | confirmed by the same brute force                   |
| Local mod-2 images: order two over `Q_2`, `S_3` over `Q_3` and over `Q`               | confirmed (`factorpadic`, discriminant class)       |
| Invariants of `GL_2(F_2)` on quintic forms: dimension one                             | confirmed (Dickson invariants)                      |
| `det(1 - F_11 | M) = 6 mod 7`; `#E(F_167) = 168`, `#E(F_223) = 231`, `p != 1 mod 7`   | confirmed                                           |
| `verification/replay.sh` of this paper                                                | PASS, about three seconds                           |

### 3.2 Status of each ingredient

Proved in the paper (I checked the argument):
- eq. (5) and the conditional "order exactly two if `L(3)=0`";
- the interval arithmetic of Theorem 1 and Corollary 2 given their inputs;
- the factor `c_29` for `l != 29` (coinvariant computation; the `t = 0` normalization);
- the dual index bound, the parity statement (modulo the cited Flach and Bloch--Kato
  statements), saturation at seven (modulo the imported family statements);
- Corollary 5 and completeness of the bounded search.

Imported, with exactness of the import:
- family Prop. 7.1 (independence at `u = 3/2`, graph rows `(4,3)`, `(0,5)` on half-traces,
  determinant `20 = 6 mod 7`) and Lemma 3.3 (no invariants + independent reductions imply
  rational independence): the paper's use matches the companion text exactly, including the
  half-trace caveat and `M^{G_Q} = 0` via `F_11`. The companion's own proof is a finite
  computation; its documented replay (`verification/replay.sh --check` and
  `verification/family-graphs/replay.sh`) ran here with exit status 0 in seconds and
  reassembles the retained rows; I did not run the optional full line enumeration.
- heights Prop. 7.9: the companion statement is for 176c2 only (`q I^2 = (810/1331) 2^{k_2} J s`,
  negative discriminant, `c_infty = 1`, `c_2 = 2^{1+k_2}`). The present Proposition 4 is not a
  specialization of that statement but a re-run of its proof on another curve; the paper says
  "follow the proof", which is accurate, but the introduction's phrase "the conditional
  leading-term formula of [heights, Prop. 7.9] ... confines" reads as if the formula were
  imported. The sentences about 176c2 (`1620/11^3`, `180 | I`, `j_5 = 1`, candidate
  `1/(2^13 11^3)`, `(I/180)^2/s` a power of two) match the companion.
- heights Prop. 7.8: matches as the template for the inertia computation (same matrix,
  determinant, method). Note the companion uses the Frobenius lift `(11x, y + x)`; the minor
  gcd is `1620` with either lift.
- heights Props. 2.1 and 5.15: 2.1 is the principal-divisor height formula and 5.15 is the
  primitive mixed frame. The direct (chordal) and reciprocal (norm-normalized) frames are not
  in these two statements; the pinpoint is incomplete (minor comment 4).
- Newton--Thorne, Dummigan--Watkins, Bloch--Kato, Flach, Burns--Flach, Gu: not checked
  against source text.

Computation-only / retained (not reproducible by the supplement, by its own statement):
- the real height entries (validated ball transport; regenerable from a pinned commit of the
  heights repository; not rerun by me);
- the finite coefficients (2) on this fibre (derived in proof notes at that pinned commit; I
  read only the head of the note for 29 and the summary in `height-inputs.md`);
- all Dirichlet sums, their tails as produced by the evaluator, and the prime traces
  (closed-source evaluator; certificates and receipts only);
- the local factors at 2, 3 and infinity in Proposition 4 (stated as inputs with reasons, not
  proved). The reasons given are consistent with what I could check (local mod-2 images,
  Kodaira types `I_0^*` at 2 and `IV^*` at 3, invariant dimensions).

Not checked: the Green integration, the finite-place geometry, the `L`-series summation, the
scalar certificate, the element acting by `-1` on `E[4]` over `Q_2`, the Frobenius eigenvalue
claim modulo 3, and every external citation.

I found no error in any statement I could check.

## 4. Exposition and organization

The paper is compact and well organized: quotient and theorem, dependency table, what the
fibre tests, heights and period, analytic part, criterion and search, numerical appendix. The
dependency table and the two closing appendix paragraphs ("what can be regenerated", "what the
supplement checks") are a model of clarity about the trust boundary.

Abstract and README lede: the two agree verbatim. Both state the object (curve, `Sym^5`,
cycles), the result (agreement with `405/29^3` to `1.13e-6`), the mechanism (certified
enclosures plus functional equation; conditional square-class restriction plus bounded
search) and the boundary (assumed local factors and functional equation; equality and central
vanishing open). Three weaknesses:

1. "We prove from certified enclosures and the functional equation" omits the finite height
   coefficients, which are an unproved, unrecomputed input to `R` (the paper says so itself in
   the Dependencies paragraph). The abstract's list of "certified inputs" names only the real
   heights and the sums.
2. "Then a rational ratio lies in one of eight square classes" is awkward and logically
   redundant (major comment 4).
3. Nothing in the abstract says why `405/29^3` is the natural target; one clause
   ("one eighth of the local factor at 29") would do it. The sharper `8.1e-9` figure appears
   in the README but not in the abstract.

The README otherwise matches the manuscript in every number I compared.

## 5. Major comments

1. **The height determinant rests on finite coefficients that are not proved in any
   manuscript.** `R` is described as "the absolute determinant of their Beilinson--Bloch
   height pairing", but on this fibre the finite terms (2) -- which are large: `46656 log 3`
   in `AA`, `-(3040/9) log 29` in `BB` -- are hypothesis (H1). They are derived only in
   proof notes inside `verification/family-heights/` at one pinned commit of the heights
   repository. At the current head of that repository the directory has been removed (the
   removing commit says the material belongs to the family paper), and the family repository
   does not contain it. So the derivation is public only through a historical commit of a
   different paper and is covered by neither companion's text. The paper acknowledges that
   agreement of `q` with `q_*` "is also the only check" on these coefficients. As written,
   Theorem 1 is therefore a statement about a number computed from (H1), and the title
   comparison tests the coefficients and the conjecture jointly. Requested: either include
   the derivation of (2) at `u = 3/2` as an appendix or a stated proposition with proof
   (the note for 29 already exists), or move the supporting directory into this paper's own
   archived supplement and state in the abstract that the finite coefficients are a
   computed, unrefereed input. The abstract's "We prove" should be qualified accordingly.

2. **The `L`-series numbers cannot be regenerated by a reader.** The evaluator is not
   released; the supplement checks only that certificates and receipts are mutually
   consistent. The two evaluations (direct and scalar) share coefficient routines and local
   data, as the paper says. Every headline number depends on this. Requested, in decreasing
   order of value: release the evaluator (or a container); or supply an independent
   evaluation by a public implementation at lower precision (even four or five digits of
   `L''(3)` from PARI's `lfun` or Dokchitser's ComputeL at reduced cutoff would be a real
   cross-check of conductor, sign, coefficients and normalization); at minimum add a
   functional-equation test away from the centre. The present functional-equation check is
   weak as described: the two enclosures of `L(3)` at smoothings `1` and `5/4` are both
   symmetric about zero (`checked.txt`: `[-4.251e-10, 4.251e-10]`, `[-1.204e-08, 1.204e-08]`),
   so "overlap" is automatic. Report the two computed midpoints and their difference instead.

3. **Hypothesis (H3) is stronger than necessary and can probably be removed.** The paper
   assumes `L(Pi, s) = L(s)` with the listed conductor, sign and bad factors. For a regular
   algebraic, essentially self-dual cuspidal representation of `GL_n` over `Q`, local--global
   compatibility at all finite places is a theorem (Harris--Taylor, Taylor--Yoshida,
   Caraiani), so the local components of `Pi` at 2 and 3 correspond to the Weil--Deligne
   representations of `Sym^5 rho_E`. The assumption then reduces to a finite local
   statement: conductor exponents 18 and 10, trivial Euler factors, and the local root
   numbers at 2 and 3 for this curve. The trivial Euler factors already follow from `-1` in
   inertia; the exponents and signs can be computed from the inertia images (Kodaira types
   `I_0^*` and `IV^*`, exponents 6 and 4) or cited from Martin--Watkins / Dummigan--Martin--
   Watkins. Doing this would make Theorem 1 conditional only on computations. If the author
   prefers to keep (H3), the text should at least say that the gap is this local computation
   and not automorphy.

4. **Corollary 5 and the abstract: "if `q` is rational" is vacuous under the hypotheses.**
   Under Proposition 4, eq. (6) expresses `q` as a rational number (`I`, `s_f`, `J` finite,
   `k_p` integers), so `q` is rational automatically. The corollary should read "then `q` is
   rational, `q = 29 a t^2` ...", and the abstract sentence "Then a rational ratio lies in
   one of eight square classes" should be rewritten the same way. The closing remark "There
   is no proved height bound or rationality theorem for `q`" is correct unconditionally but
   should be distinguished from the conditional statement, where the only missing item is a
   height bound.

5. **Weight of the search versus the uncertified agreement.** By the paper's own calibration,
   about `0.09` shape-allowed fractions of height `10^6` are expected in the direct
   interval, so finding exactly one has modest force by itself (roughly one in ten). The
   persuasive evidence is that the midpoints agree with `q_*` to `8e-15`, which the paper
   correctly labels uncertified. The certified radius is six to nine orders of magnitude
   looser than the apparent accuracy. Requested: (a) state the expected count in the
   refined interval of Corollary 2 as well (about `7e-4` by the same density); (b) explain
   in one sentence why the certified radius is so pessimistic (the a priori floating-point
   kernel bound and the crude coefficient bound) and, if feasible, run the derivative sums
   at the scalar cutoff `2e10` with ball kernels so that the theorem itself, without the
   corollary, reaches `1e-8` or better; (c) replace `|C| < 330` by the available `C < 235`,
   which costs nothing and shrinks the corollary's dominant term by thirty percent.

## 6. Minor comments

1. Sec. 2, Period convention: "divided by `(2 pi)^3` for the twist" is loose. In the
   homological description used, the determinant of the untwisted period matrix is
   `8 U^6 V^3 (2 pi)^3` (three Legendre factors), and the twist `(-2)` contributes
   `(2 pi)^{-6}` over three classes. The final formula is right; the sentence is not.
2. Sec. 1, "The discriminant is positive, which contributes a factor eight to `Omega`": true
   at the level of the two displayed formulas only because the companion's `u_-` for negative
   discriminant is the imaginary part of the non-real basis period (half of the primitive
   purely imaginary lattice element). A reader comparing lattices directly finds a covolume
   ratio 64 in terms of primitive real and imaginary lattice vectors. One clarifying clause
   would prevent confusion; only powers of two are affected.
3. Table 1: the criterion uses inputs that are not rows of the table (local factors at 2, 3,
   infinity; the rank-two motivic, finiteness and nondegeneracy hypotheses). Conversely
   Theorem 1 does not use the residual independence at seven in row one. The sentence
   "Theorem 1 uses the first eight rows ... the criterion adds the tenth" should be adjusted.
4. Sec. 2: "[heights, Propositions 2.1 and 5.15]" is cited for three frames; these two
   statements give the height formula and the mixed frame only. Add the pinpoints for the
   direct and reciprocal diagonal frames.
5. Sec. 2, eq. (2): `-3040/9 = 496/45 - 1744/5`, where `496/45` is the wall term and
   `1744/5 = 2678784/7680` the family-frame identity order, the same two rationals that
   occur at 11 on 176c2. `height-inputs.md` says this; the paper should too, since it tells
   the reader how much of the finite input at 29 is new on this fibre and how much is
   structurally shared with the first comparison (both Tate parameters have valuation
   three). Similarly say in one clause why the good prime 11 appears (`11 | u^2 - 5` at
   `u = 3/2`).
6. Sec. 4, table of local factors, good `p`: at `p = 5` add the check that makes the
   ordinary flag argument apply here (`alpha = 2 mod 5`, so `alpha^{5-2j}` is never `1`
   modulo 5); it is one line and currently left to the reader.
7. Sec. 4, factor at 29: say explicitly that `c_{29,l}` is the order of the Frobenius-fixed
   part of `H^1(I, T_l)_tors` (it is said as "the off-diagonal factor is ...", but the
   definition of `c_{p,l}` is only in the companion). State that the gcd, an integer, gives
   all `l`-parts simultaneously because the cleared factor `29^3` is a unit for `l != 29`.
8. Sec. 4, Parity: for `l = 3` and `l = 29` the Flach pairing needs the local condition at
   `l` to be its own exact annihilator integrally; the text cites Bloch--Kato Prop. 3.8
   (rational statement) and passes to the lattices without comment. The companion gives the
   inverse-image/image argument; a pointer suffices.
9. Sec. 3: `|a_n| <= n^{5/2} d_6(n)` is stated for all `n`; note that it holds at the bad
   primes because the bad factors are `1, 1, 1 - T`.
10. Sec. 3: the tail parameter `sigma` used for the central-value tail `9.553e-8` in Theorem 1
    is not stated (only `sigma = 16` for the second-moment tail in the corollary).
11. Theorem 1 is labelled a theorem with hypotheses (H1)--(H3) that are computed data. A
    label such as "Theorem (computer-assisted, conditional on (H3))" or a sentence directly
    after it would match the abstract's "we prove" to the dependency table.
12. Sec. 4, "The two smallest candidates": "Both fractions satisfy the known arithmetic
    constraints, but only `q_2` requires these extra divisibilities" -- "known" should be
    "conditional" or "the constraints of Corollary 5".
13. Calibration paragraph: "at the density of shape-allowed fractions in the coarse
    enclosure" -- give the two counts (31 of about `3.76e6`) so the figure `0.09` can be
    recomputed from the text.
14. Appendix, "A second run regenerated the certificate byte for byte, which shows only that
    the computation is deterministic" -- fine, but the following sentence attributes the
    trace proofs and kernel samples to "that run"; make clear these are checks performed by
    the same closed evaluator.
15. Bibliography: `Rudd` is used as the key and in-text name for the first paper while the
    others are `heights` and `family`; in the text the three self-citations are
    indistinguishable by number alone. Consider naming the first paper in the introduction
    as is done for the other two. The Yuan--Zhang--Zhang entry is a dated manuscript; the
    Gu and A'Campo--Bekki--Horawa entries are preprints -- pin versions (done) and recheck
    theorem numbers before submission.
16. README: "Without the shape condition about `1.1e4` fractions of the same height" --
    "height at most `10^6`" is clearer.

## 7. Recommendation

**Major revision** (small in labour, substantive in kind).

Everything I could recheck is correct, the conditional statements are carefully delimited,
and the supplement does what it says. The recommendation is driven by publication readiness
of the central quantity and not by any error: (i) the finite height coefficients that
determine `R` are proved nowhere a reader of the three papers can find them without checking
out a superseded commit (major 1); (ii) the analytic side cannot be regenerated or
cross-checked by a public implementation (major 2); (iii) the one analytic hypothesis can
likely be discharged by a citation plus a local computation (major 3); (iv) the main
corollary and the abstract carry a logically vacuous rationality hypothesis (major 4); and
(v) the certified statement is far weaker than the evidence the paper actually has, and the
significance of the search should be stated quantitatively (major 5). With (1), (3) and (4)
addressed and at least a low-precision independent evaluation under (2), I would expect to
recommend acceptance in a journal that publishes computational arithmetic geometry.

## Separate list: process detail and AI disclosure

- AI assistance disclosure: **present** in the manuscript (unnumbered final section) and in
  `README.md` (identical text, naming OpenAI Codex and Anthropic Claude).
- Manuscript, Appendix A: "A second run regenerated the certificate byte for byte"; the
  non-release of the evaluator; pinned python-flint and FLINT versions. These are
  reproducibility statements and appropriate, not drafting narrative.
- `verification/README.md`: wall-clock times (54 minutes; 2 hours 10 minutes), thread count,
  peak memory, executable SHA-256, and the name of the private evaluator (`ergodis-tools`).
  Appropriate for a verification guide; the tool name appears only there.
- `verification/height-inputs.md`: pins commit `6293ccab...` of the heights repository and
  names its `proof/*.org` notes. Observation: that directory no longer exists at the head of
  the heights repository, and the family repository does not carry it (see major 1).
- No drafting history, reviewer responses, task identifiers or internal lane names were
  found in the manuscript, README or verification READMEs.
- The local public mirror `~/src/math-papers/sym5-fano-second-fibre` holds an older text of
  the manuscript than the authoritative source reviewed here (different file hash); it will
  need a forward synchronization before release.

## Companion statements: checked / not checked

| Companion statement                                   | Checked against companion text | Notes                                                         |
|-------------------------------------------------------|--------------------------------|---------------------------------------------------------------|
| family Prop. 7.1 (independence at `u = 3/2`)          | yes                            | rows, primes, half-traces, determinant, `F_11` all match      |
| family Lemma 3.3                                      | yes                            | used exactly as stated                                        |
| family replay (`--check`, `family-graphs`)            | run, exit 0                    | fast replay only; full line enumeration not run               |
| heights Prop. 2.1                                     | yes (statement)                | height formula; proof not rechecked                           |
| heights Prop. 5.15                                    | yes (statement)                | mixed frame only; `v_11(lambda_0)` consistent with `144`      |
| heights Prop. 7.8                                     | yes                            | template for `c_29`; minors recomputed for 11 and 29          |
| heights Prop. 7.9                                     | yes                            | 176c2 only; present Prop. 4 re-runs the proof                 |
| heights: `180 | I`, `j_5 = 1`, candidate `1/(2^13 11^3)` | yes (statements located)     | proofs not rechecked                                          |
| heights pinned supplement `family-heights/proof/*`    | header of the note for 29 only | derivations of eq. (2) not verified                           |
| heights replay                                        | not run                        | not needed for an imported statement; Green replay is long    |
| selmer: central order two at 176c2                    | statement located only         | not rechecked                                                 |
| griffiths-tower, sym3-bst-comparison                  | not applicable                 | not cited by the paper                                        |
