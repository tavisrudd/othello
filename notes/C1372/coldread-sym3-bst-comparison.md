# Referee report: "A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles"

Cold read, 5 December 2026. Material read: `sym3-bst-comparison.tex` (complete, including both
appendices, the disclosure and `refs.bib`), `README.md`, `height-calculation.md`,
`claim-proof-novelty-ledger.md`, `literature-audit.md`, `verification/README.md`,
`verification/stage2f/candidates.org`, the head of `verification/claim-map.json`, the top-level
fields of `verification/stage2f/comparison.json`, and `verification/stage2d/criterion/local.out`.
Nothing under `notes/` was read. I ran `bash verification/replay.sh --check` (passes) and an
independent 70-digit mpmath recomputation of every number printed in the paper that can be
derived from other printed numbers.

## 1. Summary and contribution

The paper takes the curve E: y² + xy = x³ + x² + x (discriminant −39) and the two cycles on E³
that Buhler, Schoen and Top construct at t = 5/2 (one directly, one through a degree-four
isogeny from the reciprocal quartic). It projects both to the Sym³ part with an explicit
idempotent of the group {±1}³ ⋊ S₃, takes half-differences, and reports:

- an enclosure of the determinant R of their Beilinson–Bloch height matrix,
  R = 28850.695038413… ± 2.9·10⁻³⁴, obtained from three "transported complex potentials"
  plus corrections that are integer combinations of log 2, log 3, log 7, log 13;
- an enclosure of the period Ω = u₊u₋³/(2π) to 10⁻³⁸;
- a ball-arithmetic enclosure of L''(Sym³E, 2) of relative width about 6.5·10⁻¹⁴;
- the consequence that q = L''(2)/(2ΩR) lies in an interval of width 1.0·10⁻¹⁹ around
  1/638976 = 1/(2¹⁴·3·13), which is the only rational of height ≤ 10⁸ in that interval;
- a separate uncertified PARI value of L''(2) that puts q within 1.5·10⁻³⁸ (relative) of
  the same rational;
- a "square-class criterion" at the prime 13 derived from a conjectural rank-two Bloch–Kato
  formula, which the rational satisfies.

The paper is explicit that exact equality, central vanishing L(2) = 0, and the leading-term
formula itself are not proved. The new content is the absolute height determinant. Its
novelty lies in the claim that the finite-place contributions (the integer coefficients of
the logarithms of primes) are pinned down by limits at degenerate fibres, without reference
to the L-value.

## 2. Significance and scope

A numerical test of a rank-two Beilinson–Bloch/Bloch–Kato leading-term prediction for a
non-CM motive of weight three, with absolute heights rather than a
regulator known up to a rational multiple, is rare. If the height computation stands, a
38-digit agreement with a rational whose denominator is supported on {2, 3, 13} (the bad
primes of E together with 2) is a striking data point, and I would like to see it in the
literature. The appearance of exactly one factor of 13, matching the Dummigan–Watkins
Tamagawa exponent, is an attractive feature.

Positioning. The related-work paragraph is broad and, as far as I can judge, accurate in
what it attributes: Buhler–Schoen–Top for the cycles, independence and an approximate
L''(2); Dummigan–Watkins for the rank-zero formula, period and Tamagawa exponents;
Gross–Kudla, Gross–Schoen, Zhang and Yuan–Zhang–Zhang for the rank-one triple-product
theory; Gu, Künnemann, de Jong, Gao–Zhang, Bloch–de Jong–Sertöz and Burgos Gil–Gubler–
Künnemann for height machinery. The paper makes no priority claim, which is appropriate
given that its own `literature-audit.md` states that none of the cited works was read in
full and that no forward-citation closure was established. Two remarks:

- The paragraph is a list. It does not say which of the cited height methods could have
  been applied here and why they were not (for instance, why the Bloch–de Jong–Sertöz
  limit-mixed-Hodge-structure method, which determines heights up to logs of primes, is
  not simply the archimedean half of the present computation). One or two sentences of
  actual comparison would serve the reader better than several of the citations.
- The paper leans on two unrefereed sources for its core: Gu's 2026 arXiv preprint for the
  constant −1/24, and the author's own companion preprint on E⁵ for the tropical and
  logarithmic-Picard inputs. Neither is stated precisely in the text (see 3.2).

Scope. This is a single example. That is acceptable for an experimental note, but then the
standard for the example must be that every step is either proved, precisely imported, or
reproducibly certified. At present the central quantity R is none of these (Major 1).

## 3. Correctness

### 3.1 What I rechecked numerically (all confirmed)

From the printed numbers only, at 70 digits:

| Printed claim                                                          | Recomputed                                              | Verdict   |
|------------------------------------------------------------------------|---------------------------------------------------------|-----------|
| t = 5/2 gives (a, a') = (10/3, −19/3); E_a ≅ E via X=(8/3)²x etc.      | 2a(a−2) = 80/9, e² = 4096/81, reduces to x³+(5/4)x²+x   | correct   |
| Δ_E = −39; a₃ = −1, a₁₃ = +1; torsion                                  | PARI: −39; −1, +1; Z/2                                  | correct   |
| 0 < Ω − 50.33566216074022234078618286433780697784 < 10⁻³⁸              | difference 9.66·10⁻³⁹                                   | correct   |
| (H_AA, H_AB, H_BB) rounded values                                      | 14.66211669838, −83.60195153814, 2444.39340353592       | correct   |
| abs(R − 28850.69503841322385966038480655407716724) < 2.9·10⁻³⁴         | centre off by 1.4·10⁻³⁷; propagated radius 2.86·10⁻³⁴   | correct   |
| 1.5650040064102056 ≤ 10⁶q ≤ 1.5650040064103066                         | 1.56500400641020566 … 1.56500400641030657               | correct   |
| 1/638976 inside; 638976 = 2¹⁴·3·13                                     | 10⁶/638976 = 1.5650040064102564…                        | correct   |
| interval width < 1.1·10⁻¹⁹; relative error < 3.3·10⁻¹⁴                 | 1.01·10⁻¹⁹; −3.243·10⁻¹⁴ and +3.205·10⁻¹⁴               | correct   |
| PARI-based interval within 2.3·10⁻⁴⁴, relative 1.5·10⁻³⁸               | centre offset 6.5·10⁻⁴⁵ + half-width 1.6·10⁻⁴⁴          | correct   |
| D at the two targets (Appendix A assembly)                             | agree to 10⁻⁶⁸                                          | correct   |
| corrections of Table 2 from −D, 96 log 3, −24 log 13, d_A/24, m/24     | reproduces all three rows                               | correct   |
| c₀+2c₁+4c₂ = 108 and ratios 17/2, 29/4 for (34, 29, 4)                 | exact                                                   | correct   |
| (2H+3072)·abs(sα−p) < 0.00947; gcd(s,p) = 1; s > 2H+3072               | 0.009462; 1; true                                       | correct   |
| abs(J − 3072 log 7) < 6.2·10⁻³⁷; second term < 5.2·10⁻²¹               | 1.24·10⁻³⁷ + 4.89·10⁻³⁷ = 6.13·10⁻³⁷; 5.12·10⁻²¹        | correct   |
| 9590 good primes below 10⁵                                             | π(10⁵) − 2 = 9590                                       | correct   |
| abs(L(2)) < 4.2·10⁻¹⁴ from rounding 3.3·10⁻¹⁶ and γ(2)                 | γ(2) = 1/(2π³); 2·3.3·10⁻¹⁶/γ(2) = 4.1·10⁻¹⁴            | consistent|

The Diophantine separation at the mixed cusp is logically sound as written: the integer
sn + (k−3072)p is bounded by the displayed quantity, hence zero, and coprimality with
s > 2H+3072 ≥ |k−3072| forces (n, k) = (0, 3072).

The uniqueness argument is correct but far from sharp. Any rational n/d ≠ 1/638976 in the
interval satisfies d ≥ 1/(638976 · 1.01·10⁻¹⁹) ≈ 1.5·10¹³. The theorem could state this
instead of the arbitrary bound 10⁸ at no cost (Major 5).

### 3.2 What is proved in the paper

- The arithmetic deduction of the q-interval from the three enclosures, uniqueness at
  bounded height, and "if L(2) = 0 then the order is exactly two" (the gamma factor
  Γ_R(s−1)Γ_R(s)²Γ_R(s+1) is finite and nonzero at 2; evenness plus L''(2) > 0). Correct.
- The product-rule conversion and the central identity of Appendix B. I rederived
  L''(2) = 4S₂/γ(2) + ((log g)'² − (log g)'')L(2) and L(2) = 2S₀/γ(2) from the contour
  shift; both are right. The kernel bound 0 ≤ K_{v,j}(y) ≤ y^{−σ}γ(v+σ)/σ^j follows from
  positivity of φ and (σt)^j/j! ≤ e^{σt}; correct.
- The period: u₊ = 2K(3/16), u₋ = 2K(13/16). The two-isogeny argument is right and
  agrees with PARI's lattice in `local.out`.
- The root number +1 is consistent with ε_∞ = −1, ε₃ = +1 (non-split), ε₁₃ = −1 (split),
  although the paper only cites PARI for it.
- Proposition 2, given its inputs, is a determinant evaluation. The factor 4³ for the
  pushforward and the division by four are plausible; "the mixed transport already
  includes the isogeny" is asserted, not shown.
- Section 2 (cycle normalisation, P_*Ξ = 6C) is labelled "proved" in Table 1 but is a
  ten-line sketch. The projector Π does cut out Sym³H¹ ⊂ H³(E³) (sign character of S₃
  because of the Koszul sign, product character of {±1}³). The step from the
  Buhler–Schoen–Top correspondence P to 3Π is asserted in three sentences about isotypic
  parts and needs a real computation (Major 6).

### 3.3 What is imported, and whether it is stated exactly

- Künnemann (existence of the pairing): cited without statement; fine.
- Gu, Theorem 1.3 and Proposition 5.3: the paper never states the theorem. It says the
  identity "gives the height in projected Ξ units as −1/24 times the adelic mean of
  log|F|" and accounts for the constant by "the signed projector contributes 1/48,
  symmetrization of the divisor contributes 1/2, and replacing the two half-differences by
  full differences contributes four", and separately "Gu's coefficient is −1/(6[K:Q]) …
  the Haar volume convention absorbs 3!". The reader cannot check that
  −1/6 · (stated factors) = −1/24 or −1/96 without Gu's exact normalisations. Since every
  entry of the height matrix scales with this constant and q scales with its inverse
  square, it must be imported verbatim, with hypotheses. (A factor-of-two error here would
  move q by a power of two, which the square-class test at 13 cannot detect.)
- Dummigan–Watkins, Proposition 3.3(2) (period) and Proposition 4.2 (v_p(c_p) =
  v_p(v_p(Δ)) − l(l+1)/2 for multiplicative p > n+1): quoted as formulas; I could not
  compare with the source. Conjecture 2.3 is for a nonzero value; the "rank-two analogue"
  displayed in Section 5 is the author's formulation and should be labelled as such
  (Major 4).
- Automorphy (Kim–Shahidi, Newton–Thorne): gives entirety and the functional equation for
  the automorphic L-function. The paper correctly notes that one must still know that the
  Euler factors, conductor and root number used are those of the automorphic
  representation, and then takes them "as an input" from PARI. For Sym³ of a semistable
  curve this is a known consequence of local–global compatibility and should be proved or
  cited, not assumed; it would remove one hypothesis from the theorem.
- The author's companion preprint on E⁵: invoked for "product polarization, tropical
  pushforward with lattice multiplicities, the principal-divisor slope formula and the
  extension of a source morphism to the logarithmic Picard group". It treats a different
  variety and different cycles. This is not an import of a theorem; it is a pointer to
  analogous arguments.

### 3.4 What is only computed or checked for consistency

- The three potentials P_A, P_{B'}, P_{AB} (radii 10⁻⁴²…10⁻³⁶): produced by scripts whose
  output is retained; a second contour "agrees within these radii". The default replay
  does not recompute them. The claim that they are rigorous enclosures of the stated
  integrals depends on error analyses given in one-sentence form in Appendix A (the
  constants 12, 60δ, 16000K³δ, 50, exp(150/8), 3/j are stated without derivation).
- The cusp enclosures |d_A + 3072| < 1.6·10⁻⁵, |d_B| < 3·10⁻⁶ and J: same status.
- L''(2): "a trusted execution" of a closed, unbundled executable identified by a SHA-256
  hash. The portable checker "decodes the certificate and checks its coverage and
  endpoints; it does not recompute the trace proofs or kernel cells". This is a recorded
  output, not an independently checkable certificate (Major 3).
- The geometric identifications (Inputs A.1–A.5) are "stated inputs, argued". The
  "Argument" paragraphs are outlines. Representative assertions that I could not verify
  and that a reader is given no means to verify: the form 4π²(a−2)g = c₀+c₁a+c₂a² of the
  normal-function derivative; the residue 108 ("the twelve local residues of the cup
  integral are each two, and the period conversion gives…"); integrality 1536c_i ∈ Z; the
  horizontal logarithm D(a) with coefficients 288, −216, −72; the mean order −576 at the
  four-line cusp; the product-formula statement A.3 including the passage across walls;
  the dimension count that the horizontal images miss the neutral point; the claim
  d_A, d_B ∈ ½Z; the degree bound 676 and the Bézout bound H; the 3-adic 96 log 3 and
  13-adic −24 log 13 contributions (which appear only in the assembly paragraph, with no
  input statement of their own).

  I note one mitigating fact for A.1: the enclosed line together with the exact linear
  condition c₀+2c₁+4c₂ = 108 already determines the point to 10⁻⁷⁵, so the integrality
  argument is needed only to pass from "within 10⁻⁷⁵ of (34, 29, 4)" to equality, and a
  denominator bound far weaker than 1536 would do. The weight of A.1 therefore rests on
  the degree bound and on the residue 108.

Net assessment of correctness: every arithmetic statement that I could test is right, and
the pipeline is internally consistent. The value of R is not established to the standard
of a theorem. The strongest evidence that R is right is the 38-digit agreement itself,
which is circular as support for a paper whose point is the agreement.

## 4. Exposition and organization

Abstract and README lede. They are word-for-word identical, so they agree. Checked against
the four requirements:

- Object: stated (E, the two cycles at t = 5/2, L'', Ω, R).
- Result: stated (agreement with 1/638976 to about thirteen digits, uniqueness at height
  ≤ 10⁸).
- Mechanism: one sentence ("Limits at degenerating fibres fix the finite-place height
  corrections independently of the L-value"). Adequate.
- Boundary: stated ("conditional on two stated inputs"; "Exact equality remains open").

Three problems. First, "We prove that … agrees … to about thirteen significant digits" in
the opening sentence against "The theorem is conditional on two stated inputs" four lines
later: the opening sentence should carry the condition. Second, "two stated inputs"
undercounts: the theorem also uses the local data and root number as an input, Gu's
identity, and (per Appendix A) five separate input statements. Third, the abstract does
not mention that central vanishing is unproved, although q is only a leading-term ratio
if L(2) = 0; the body says so but the boundary sentence in the abstract does not. The
abstract also omits the 38-digit numerical agreement, which is the paper's most
persuasive fact.

Organization. The architecture (comparison, cycles, frames, derivative, criterion, two
appendices) is reasonable, and Table 1 is a good device. But Section 3 and Appendix A
cover the same ground twice at two levels of compression, neither of which is a proof,
and `height-calculation.md` is a third near-verbatim copy of Appendix A. I would merge
Section 3 into a single self-contained section with full statements and proofs or clearly
labelled hypotheses, and drop the duplicate.

Readability. Section 3 is extremely dense and written in an imperative, telegraphic
register ("Fold the I₄ period only after…", "Take the norm of F down to three elliptic
abscissae"). Many terms are used without definition: "family frame", "target
normalization", "neutral vertex", "good double cover", "horizontal logarithm", "vertical
order", "unscaled divisor units", "projected full-difference units", "thickness-one
units", "word pairing", "canonical gauge", "period cube", "folded radius", "good
Gauss point". A reader who is expert in heights but has not read the companion paper
cannot follow Section 3 at present.

Notation collisions. J is the cusp logarithm (Section 3) and a lattice index (Section 5);
H is a height entry, the Bézout bound and a matrix H(z); K is an elliptic integral, a
growth constant and a kernel; R is the regulator and (R₀) a residue; N is the conductor,
a norm polynomial and a truncation order; g is the normal-function coefficient, a group
element, the completed factor and a genus; T is a divisor, p^{−s}, torsion order and a
radius; s is the L-variable, a cover coordinate (s² = a−2), a convergent denominator and
a 7-adic coordinate; p is a prime and a convergent numerator; m is addition, a modulus
and a 7-adic order; q is the ratio and (q_T) the Tate parameter; w is the weight, 1/a and
a dyadic coordinate.

## 5. Major comments

1. **The height determinant is not established.** Theorem 1 is hypothesised on "the
   geometric height identities and transport enclosures of Proposition 2", and
   Proposition 2 on "the family-frame identifications" and "full transport enclosures of
   Appendix A". Appendix A consists of five "Input" statements, each followed by an
   "Argument" that is an outline. As it stands the paper proves: *if* three real numbers
   and several integers have the stated values, *then* a quotient lies in an interval.
   Either (a) supply complete proofs of Inputs A.1–A.5 and of the 3-adic and 13-adic
   contributions, with definitions of every frame and normalisation, in which case this
   becomes a substantially longer and different paper; or (b) restate the theorem
   as a computation under an explicit numbered list of hypotheses
   (H1)–(Hn), each a precise mathematical statement, call the result what it is (a
   conditional numerical comparison), and remove "We prove" from the first sentence of the
   abstract. In either case the reliance on the E⁵ companion must be replaced by
   statements that apply to E³ and to these cycles.

2. **State the imported constants exactly.** Quote Gu's Theorem 1.3 and Proposition 5.3
   with their normalisations and hypotheses and derive −1/24 (and −1/96) in a displayed
   computation; the present two accounts of the constant (Section 3 and Input A.2) are
   not obviously the same bookkeeping. Likewise quote Dummigan–Watkins Proposition 3.3(2)
   and 4.2. Prove or cite local–global compatibility for the Euler factors, conductor and
   root number of Sym³ at 3 and 13 so that these are no longer "taken as an input" from a
   software package.

3. **The certified precision of L''(2) is an artefact, and the certificate is not
   independently checkable.** The tails are below 10⁻¹⁰³ and the heights are known to
   10⁻³⁴, yet the certified L''(2) has relative width 6.5·10⁻¹⁴. The loss is entirely the
   fixed-point summation error (3.3·10⁻¹⁶ in S₀, divided by γ(2) = 1/(2π³), gives the
   stated |L(2)| < 4.2·10⁻¹⁴, which then enters L''(2) through the (log g) term). Rerunning
   at higher working precision would lift the certified agreement from thirteen digits to
   roughly thirty and would also sharpen |L(2)| by twenty orders of magnitude, which
   matters since central vanishing is the unproved premise. Separately, a result
   advertised as "computer-certified" should not rest on "a trusted execution" of an
   unbundled closed executable whose certificate the public checker can only decode. The
   supplement already depends on python-flint; an open ball-arithmetic implementation of
   the three sums S₀, S₁, S₂ from the identity of Appendix B is a modest amount of code
   and should replace or accompany the native run.

4. **The square-class criterion needs repair and reconciliation.**
   (a) The supplement carries three different versions. `stage2f/comparison.json` has
   `conditional_square_class: false`; `verification/README.md` explains that this field
   uses the factor 12/39² "whose exponent at 13 is −2"; `stage2f/candidates.org` uses
   12/(3²·13); the paper uses exponent −1 and reports that the criterion holds. A reader
   who opens the retained record sees a failed test and a published test that differs
   from it in exactly the way needed to pass. The paper must say which local factor is
   correct and why, and the records must agree with the paper.
   (b) The derivation omits the ℓ-parts of the bad Tamagawa numbers for ℓ ≠ p (that is,
   v_ℓ(c₃) and v_ℓ(c₁₃) for ℓ ≥ 5, ℓ ≠ p, including v₁₃(c₃)), and any archimedean factor.
   For v_p(Δ) = 1 these are presumably supported on {2, 3}, but this must be said and
   justified; as written the conclusion "13q has even valuation at every p ≥ 5" does not
   follow from the listed assumptions.
   (c) "J is the index of that lattice in its dual under the cup product" has the wrong
   antecedent (it reads as the Selmer lattice); "diagonal (1,3,3,1)" should be the
   binomial weights of an alternating, anti-diagonal form.
   (d) The displayed formula is not in the literature; present it as a conjecture
   formulated here, with the definition of every term.
   (e) Be candid about weight: the criterion tests the parity of one valuation. It is a
   consistency remark, not corroboration, and "the square-class condition" should not
   appear in the abstract with the same standing as the main comparison.

5. **Quantify the evidence and demonstrate the claimed independence from the L-value.**
   (a) Replace the arbitrary height bound 10⁸ by the sharp statement that any other
   rational in the certified interval has denominator above 1.5·10¹³ (and, with the PARI
   value, give the corresponding uncertified figure). Add the obvious heuristic: the
   chance that a random real number in this range lies within relative 3·10⁻¹⁴ (or
   10⁻³⁸) of a rational of height below 10⁶.
   (b) The paper insists that "no height input uses L''(2)". The correction terms involve
   a number of integers (d_A, d_B, m, the 3-adic 2304, the 13-adic −24·24, the horizontal
   coefficients 288, 192, the factors 64 and 1/4, the constant −1/24). A table showing
   the value of q under the nearest admissible alternative for each (e.g. d_A ± ½,
   m ± 1, constant ×2) would let the reader see that the match is destroyed by any
   single change and would make the independence claim concrete.
   (c) State in the theorem, not only in the surrounding prose, that L(2) = 0 is not
   proved and that q is the quadratic Taylor ratio regardless.

6. **Section 2 is too thin for a normalisation on which a factor 6⁴ depends.** Define the
   Buhler–Schoen–Top cycles and correspondence P precisely, and prove P_*Ξ = 3ΠΞ: the
   decomposition of the odd part of h(E³), which summands "removing the coordinate-origin
   factors" kills (the text says it *retains* terms of type (1,0,0)), why the standard
   isotypic component of (h¹)^{⊗3} is annihilated, and why the statement survives the
   isogeny pushforward. Also say why Ce is applied at all, given that Π already
   anti-commutes with [−1]_* so that ΠCe(V) = ΠV. Table 1 should not mark this row
   "proved" in its present form.

## 6. Minor comments

1. Abstract, Section 1 and supplement: the curve [1,1,0,1,0] with Δ = −39 and torsion Z/2
   is called "39a1". In Cremona's tables 39a1 is, to my recollection, [1,1,0,−4,−5] with
   full two-torsion, and the present curve is 39a4. I could not consult the database in
   this read; please verify and give the LMFDB label as well. The L-function is
   isogeny-invariant, but Ω and the heights are not, so the label matters.
2. Theorem 1: "Use the geometric height identities…" is an instruction, not a hypothesis.
   Rewrite as "Assume (H1)…".
3. Section 1, definition of q: "The factor two takes the quadratic Taylor coefficient,
   whether or not the constant term vanishes" is clear only on second reading; write
   q = (L''(2)/2!)/(ΩR).
4. Section 1: "A leading-term formula would relate…" — state the expected formula (it is
   only written out in Section 5).
5. Section 1, paragraph after the theorem: seven consecutive short declarative sentences
   describing the method without any defined term; move after the definitions or expand.
6. Table 1: "Primitive period: proved; normalization imported" and "Interval for q…:
   proved from the above" are fine; "Cycle normalization: proved" and "Determinant
   enclosure: proved from the rows above" overstate (see Major 1, 6).
7. Section 2: "Use the image cycles with proper pushforward multiplicities" — state the
   degrees of D_a → V_a.
8. Section 2: the sign of ψ is fixed by "the dual pulls back dX/Y with multiplier
   −2/t = −4/5"; say on which curve dX/Y lives and why the multiplier of a degree-four
   isogeny between these models is 2/t.
9. Section 3, "Geometric inputs": "The odd projector kills the even cohomology of the
   curve class, so T is algebraically trivial as a divisor" — homologically trivial is
   what the argument gives; on an abelian variety that suffices for divisors, but say so.
   "(use Galois descent)" is not an argument for the existence of F over Q.
10. Section 3: "At a finite prime v_p(p) = 1." is a stray sentence inside an unrelated
    paragraph.
11. Section 3, "Real transport": "Real monodromy encloses c₀/c₂ and c₁/c₂ within 3·10⁻⁷⁶"
    — monodromy of what, computed how, to what working precision? No record is pointed to.
12. Section 3: "(n, m) = (0, −3072)" while Input A.5 and the supplement use
    (n, k) = (0, 3072); keep one variable.
13. Section 3, Table 2 caption: "Each displayed potential has error below 10⁻²⁰" is a
    statement about truncation of the display, not the enclosure; say so.
14. Proposition 2, proof: "The three entries are approximately … (rounded)" — give them
    as enclosures; and state the formula for the propagated radius (I get 2.86·10⁻³⁴,
    dominated by 2|H_AB|·rad(P_AB)/4).
15. Section 4: "Machin's formula for π with an alternating-series remainder" and "the
    first 700 terms" are implementation detail; a sentence and a pointer suffice.
16. Section 4: state Deligne's bound in the form used (|a_n| ≤ d₄(n)n^{3/2}) and the
    resulting tail sum; "minimized over trial values of σ" should give the σ used.
17. Section 4: "The portable calculation takes the validated derivative enclosure as an
    input" — "portable calculation" is undefined in the paper.
18. Section 5: "The certified comparison gives relative error below 3.3·10⁻¹⁴" — it is
    the relative distance from 1/638976 of every point of the interval, not an error.
19. Section 5: p > n+1 excludes p = 3 for n = 3; say explicitly that c₃ is not controlled
    and that this is why 3 is excluded from the test.
20. Appendix A, Input A.5: the statement mixes a structural claim, a degree bound and a
    numerical enclosure; split it.
21. Appendix A, assembly: "at three the infinity chart has mean 2304", "at thirteen the
    reciprocal four-line mean contributes −24 log 13", "the good source and target at 5
    and 29 contribute zero" — these are inputs with no statement or argument; 5 and 29
    appear nowhere else in the paper.
22. Appendix B: "Ergodis" is never defined or cited. A SHA-256 of an executable is not
    useful to a reader who cannot obtain the executable.
23. Appendix B: "192 sample points and explicit bounds on each cell" — state the
    interpolation scheme and the cell bound.
24. Bibliography: Martin–Watkins appeared in ANTS VII (LNCS 4076, 2006); cite the
    published version. Wang is dated 2026 with a 2020 arXiv number; give the journal
    reference if it exists. `heightcalc` cites a Markdown file that duplicates Appendix A;
    cite the archive DOI only. Several entries carry a DOI both as a field and in a note.
25. Bibliography: Beilinson's and Bloch's papers are cited for the conjecture on ranks;
    the usual reference for the rank conjecture is Bloch's "Algebraic cycles and values of
    L-functions" together with Beilinson §5.
26. `README.md` and `verification/README.md` give different default commands
    (`make release-check` / `replay.sh --check` versus bare `replay.sh`); align them.
27. `README.md`: "which confirms the published file rather than the mathematics" is a
    candid and useful sentence; keep it.
28. The invisible macros `\uses`, `\coverage`, `\evidence`, `\imports` in theorem
    statements are harmless in the PDF but should be removed from a journal submission.

## 7. Recommendation

**Major revision.**

Reasons. The computation is interesting, the arithmetic I could test is correct in every
instance, the paper is scrupulous about not claiming equality, vanishing or priority, and
the 38-digit agreement with a rational supported on {2, 3, 13} is hard to dismiss. But a
journal paper whose only theorem is conditional must make its conditions precise, and
here the central quantity R rests on input statements argued in outline, on constants
imported without quotation from an unrefereed preprint, and on arguments "developed" for
a different variety in the author's own companion preprint. The L-value certificate is
weaker than it should be on two counts that are cheap to fix (precision and independent
checkability). The square-class section contradicts a retained record in the supplement
and has a gap in its derivation. None of this suggests the number is wrong; it means the
paper does not yet let a reader verify that it is right. With complete proofs or an
explicit hypothesis list, exact imports, a higher-precision open certificate and a
repaired Section 5, I would expect to recommend acceptance as an experimental note.

## Addendum: companion statements checked against the public repositories

Read-only access to `~/src/math-papers/` was added after the first pass. The manuscript
imports from one companion only, the heights note on E⁵ (`sym5-fano-heights`, cited as
[HeightsNote]); the Selmer paper is cited in related work for context and nothing is
imported from it. The other companions (`sym5-fano-family`, `sym5-fano-second-fibre`,
`sym5-griffiths-tower`) are not cited and were not opened.

Checked against the exact companion text (`sym5-fano-heights/sections/`):

1. **Height constant.** The companion's Proposition "gu-reduction" (`finite.tex`) is a
   stated and proved reduction: h(C_i, C_j) = −(1/(2N)) Σ_v ∫ log|f_ij|_v dμ_v with
   μ_v = c₁(L)^g/g! of mass one and N the order of the signed-permutation group, derived
   from Gu's Theorem 1.3 (coefficient 1/(g![k:Q]) on the arithmetic degree of Q^g),
   Proposition 5.3 and Remark 1.5. Transposed to g = 3, N = 48 this gives −1/96 for the
   half-difference cycles and −1/24 for full differences, which is exactly what the
   present paper asserts, and the sign parity (curve sign (−1)¹ times codimension sign
   (−1)²) is consistent. So the constant in Major 2 is corroborated by the companion's
   bookkeeping. It is still not derived for E³ anywhere: the companion proof uses
   g = 5, q = 3, surfaces, and "all five biextension factors occur once". The request in
   Major 2 stands, but the fix is short: restate that proposition for g = 3 with curves.
2. **Integral triviality of T_ij.** Companion Lemma "integral-picard" proves it for E⁵
   by a Hodge-group argument (no map Sym⁵ → sum of standard representations of SL₂, using
   that j is not integral) and Hilbert 90. The present paper's "use Galois descent" and
   "algebraically trivial" (Minor 9) are the E³ analogue and the same argument works
   (j = 12167/39 is not integral), but it is not written.
3. **Product polarization and Haar measures.** Stated in the same proposition with a
   reference to Gubler for the skeleton measure. Matches the usage here.
4. **Tropical pushforward with lattice multiplicities; principal-divisor slope formula.**
   The companion's subsection "The mean on the Tate skeleton" and its fixed-radius degree
   lemma state the wall weights (gcd of maximal minors) and slope jumps for five-slot
   sums of surfaces. The present paper's "gcd of the slope cross product" for pairs of
   edges is the three-slot, curve-times-curve analogue. Analogous, not the same
   statement.
5. **Extension to the logarithmic Picard group; identity-vertex avoidance.** The
   companion Lemma "diagonal-identity-vertex" is stated for proper relative surfaces over
   R[[s]] with R finite unramified over Z₁₁, node thickness 2 or 6, and target E⁵. The
   present paper applies the idea to curves, target E³, over 2 (after a wild change of
   model), 3, 7 and 13, with a different dimension count. The companion lemma's
   hypotheses do not cover this case; the paper needs its own statement.
6. **Complex Haar slope.** Companion Lemma "diagonal-haar-slope" proves
   ∫ log|f| dν_t = b log|t| + o(|log t|) for a function of constant skeleton valuation on
   the fifth power. Input A.3 of the present paper needs more: the constant term, not
   only the slope, and its equality with a sum of finite constants. I did not find that
   stronger statement in the parts of the companion I read.

Not checked in the companion: the proofs of the items above beyond their statements and
opening steps; the Green-transport and continuation error analysis (`green.tex`,
`green-continuation.tex`), which would be the model for the constants 12, 60δ, 16000K³δ,
50 and exp(150/8) in Appendix A; the mixed-frame sections; everything on the Sym⁵
arithmetic.

Consequence for Major 1. The first-pass wording "a pointer to analogous arguments" is
confirmed and can be made precise: the companion contains genuine stated lemmas with
proofs, so the method is not unsupported, but each is formulated for five slots,
surfaces and the prime 11, and none can be cited verbatim for E³. The companion's public
PDF is also marked "Draft" on its title page. The paper should restate the lemmas it
needs in the generality it needs (or in a form covering both papers) instead of citing
the companion for "corresponding arguments".

Replayability.

- `sym5-fano-heights`: `python3 verification/check.py` runs in well under a minute and
  exits 0. I did not run its full `make release-check` (PDF rebuild and Green replay).
  Nothing numerical is imported from it into the present paper, so this bears only on
  the companion's own standing.
- `sym3-bst-comparison` public mirror: `bash verification/replay.sh --check` passes there
  as it does in the source tree. The mirror's manuscript differs from the version
  reviewed (it predates the input statements of Appendix A), so the public copy is
  behind the reviewed text.
- Neither replay recomputes the transport potentials or the native L''(2) run; the
  judgement in 3.4 and Major 3 is unchanged.

## Separate list: process detail and AI disclosure

Scope note: the public mirror ships `PROVENANCE.md` and `export-manifest.json` and does
**not** ship `literature-audit.md` or `claim-proof-novelty-ledger.md`. Items 7 and 8
below therefore concern files in the source directory only, not the public supplement.
`PROVENANCE.md` is export metadata; its sentence "Private source-authority and
exporter-registry identifiers are deliberately not part of this public provenance
record" is process narrative. The cited companion's public PDF carries the word "Draft"
under its title.

AI assistance disclosure: **present**, as an unnumbered final section of the manuscript
and as a section of `README.md`; the two texts are identical.

Process detail found:

1. Manuscript (`sym3-bst-comparison.tex`): no mention of reviewers, referees, drafts,
   forecasts, registration timing, correction history or task identifiers. Borderline
   items: "a trusted execution of the Ergodis tool" with an executable hash, and "a second
   run reproduced it byte for byte" (Appendix B) are provenance narrative rather than
   mathematics.
2. `README.md`: none.
3. `height-calculation.md`: none.
4. `verification/README.md`:
   - "The native receipt uses a relative certificate filename and public script
     descriptions identify the mathematics" reads as a note about a past clean-up, not as
     documentation.
   - The passage explaining that `conditional_square_class` "evaluates the shape with the
     factor 12/39² … The paper uses the Dummigan–Watkins exponent −1" is residue of a
     changed criterion (and the field's value is `false`); see Major 4(a).
   - Internal pipeline names `stage2a` … `stage2f`.
5. `verification/stage2f/candidates.org`: registration-style language ("fixes the rational
   candidate domain and comparison convention"; "Every match is enumerated; if none
   exists, the minimum denominator … is reported"; "The criterion changes neither the
   candidate set nor the matching interval"). Its local factor 12/(3²·13) disagrees with
   the 12/39² in `comparison.json`.
6. `verification/check-claims.py`: contains a literal list
   `PROCESS_WORDS = ("regist", "prospective", "fixed before", "provisional", "draft",
   "forecast", "frozen")`, which itself advertises the process history it screens for.
7. `literature-audit.md` (in the paper directory): internal task identifiers `C1339` and
   `C1367`, paths under `notes/`, a local cache path `/tmp/persistent/tavis/lit-search`,
   "the auditor", and read-depth bookkeeping. If this file ships with the article it is
   process detail throughout; it also records that no cited source was read in full,
   which bears on Major 2.
8. `claim-proof-novelty-ledger.md`: no identifiers or history; the filename is internal
   vocabulary.
