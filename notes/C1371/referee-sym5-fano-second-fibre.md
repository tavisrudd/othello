# Independent specialist referee report

**Manuscript:** Tavis Rudd, *A Second Leading-Term Comparison for a Symmetric Fifth Power*, December 2026, seven-page PDF, with accompanying README.

**Recommendation:** Major revision; potentially suitable as a focused experimental arithmetic-geometry paper, subject to a clearer account of the computational certification and the specialization of the conditional arithmetic formula.

**PDF SHA-256:** `463310dab4f5053504a883428642c9d3a5dff8608421dce6280550eaec1aa4e0`

This report is based exclusively on the supplied PDF and README. I read the entire manuscript, checked rendered mathematical displays where necessary, and performed independent arithmetic checks using its displayed data. I did not inspect the verification supplement, companion papers, cited literature, linked repositories, or other reports. Accordingly, statements below about dependencies identify what this submission establishes or leaves to those dependencies; they do not allege that an unexamined supplement or reference lacks the required material. Bibliographic accuracy beyond the information printed here has not been externally verified.

## 1. Summary and contribution

The paper studies the curve

\[
E:y^2=x^3-3024x-26136
\]

at the fibre \(u=3/2\) of a family carrying two projected Fano-cycle traces on \(E^5\). It compares the ordinary second derivative of \(L(\operatorname{Sym}^5E,s)\) at the motivic centre with the determinant \(R\) of the Beilinson–Bloch height pairing of these two specific cycles and a normalized period \(\Omega\). The principal numerical result is an enclosure for

\[
q=\frac{L''(3)}{2\Omega R}
\]

that contains \(q_*=405/29^3\) and proves a relative discrepancy below \(1.13\times10^{-6}\), conditional on the stated computational and analytic inputs. A scalar-assisted refinement reduces that bound to \(8.1\times10^{-9}\).

The arithmetic component specializes an imported conjectural leading-term formula. Under its additional hypotheses, it restricts the square classes of rational candidates and excludes denominators divisible by seven. A bounded search finds 31 candidates in a coarser interval and only \(q_*\) in the direct interval. The paper also contrasts the local divisibility demands of \(q_*\) with those of \(289/17400\).

This is a numerical comparison with a precise conditional arithmetic interpretation. It does not establish \(L(3)=0\), analytic rank two, rationality of \(q\), a height bound on a rational value, or exact equality with \(q_*\). The manuscript explicitly recognizes these limitations. Its positive second-derivative bound does establish exact order two if central vanishing is separately proved.

## 2. Significance, scope, and literature

A second fibre is useful because it tests whether the cycle construction, normalization, and arithmetic interpretation persist beyond a first example. The replacement of the split multiplicative prime 11 by 29, and the survival of a candidate tied to the corresponding local factor, provide a concrete reason to study this fibre. The contribution is more substantial than an unexplained numerical coincidence: the paper identifies the cycles used, fixes trace and period conventions, retains the central-value correction, and supplies a finite arithmetic selection criterion.

Nevertheless, the novelty is narrow. The cycle construction, independence result, height framework, and leading-term formula are imported from three companion works. This paper contributes their specialization and the associated numerical test. It needs a more explicit account of what the second fibre tests that the first did not. In particular, the comparison between \(c_{29}/8\) here and the quite different candidate quoted for 176c2 on page 2 should be explained in terms of known normalizations and unknown cycle indices. Merely observing that \(405=1620/4\) does not yet explain the arithmetic relationship.

The related-work paragraph on page 2 is unusually helpful for such a short paper. It distinguishes central height formulas from non-central regulator comparisons, mentions both symmetric-power computations and geometric height methods, and acknowledges existing rank-two computations at much greater numerical precision. This avoids claiming that a two-by-two determinant comparison is itself unprecedented. The discussion of [1] and [14] is especially valuable because it identifies the different evaluation points and the use of higher Chow groups.

The bibliography is broad enough in topic for the stated, limited contribution. From the supplied materials alone, I cannot certify that every summary accurately states the hypotheses and conclusions of its cited theorem. The author should make the precise point of novelty explicit rather than rely on the reader to infer it from the survey. Because essential results come from recent companion works, the status and exact versions of those dependencies also matter to an editor's assessment. The use of recent preprints is not intrinsically objectionable, but theorem-level dependencies should remain identifiable and stable. Reference [23], presently described only as an author's-web-page manuscript, needs an actual locator; [2] lacks the Lecture Notes in Mathematics volume number.

For a specialist experimental journal, the work could be publishable after revision and verification of the evidence package. The present manuscript does not make a persuasive case for the breadth normally expected of a general arithmetic-geometry journal.

## 3. Correctness and evidence boundaries

### Checks that support the mathematical argument

I found no demonstrated contradiction in the displayed numerical or algebraic claims. In particular:

- An independent exact-rational enumeration of the squarefree classes listed in Section 4, imposing coprimality, \(7\nmid n\), and \(\max(m,n)\leq10^6\), gives **31 candidates** in the printed coarse interval. Precisely one lies in the direct quotient interval: \(405/24389\). Thus the advertised finite-selection result is independently reproducible from the printed information.
- The endpoints in Theorem 1 give a maximum relative error of approximately \(1.1249716581\times10^{-6}\) from \(q_*\), consistent with the stated strict bound. Combining the scalar-assisted derivative endpoints with (3) gives approximately \(8.078086532\times10^{-9}\), consistent with the refined bound.
- The factor two in (1) correctly converts an ordinary second derivative into a quadratic Taylor coefficient. The text rightly avoids assuming that this coefficient is the leading term before central vanishing is known.
- Equation (4) retains the necessary central-value term. Writing \(a=(\log g)'(3)\), evenness of \(gL\) gives \(L'(3)=-aL(3)\); differentiating again yields the coefficient \(a^2-(\log g)''(3)\) appearing there. Dropping this term would be unjustified here, and the paper does not do so.
- The displayed gamma recurrence is consistent with
  \(\gamma(s)=8(2\pi)^{-(3s-3)}\Gamma(s-2)\Gamma(s-1)\Gamma(s)\).
  This gives both logarithmic derivatives on page 4 and the printed ratio \(\gamma(19)/\gamma(3)\). Numerically, the displayed data give \(C\approx234.6091\), so \(|C|<330\) is conservative.
- The local factors printed below (5), including the factor \(1/4\), multiply to its prefactor \(2^8 3^4 5/29^3\). The valuation calculations for \(q_2\) at 17, 29, and 5 are consistent with (5). The assertion that \(q_*\) permits trivial quotients at 17 and 29 is also consistent with that equation.
- The conditional conclusion about order two is sound: evenness, \(g(3)\neq0\), and \(L(3)=0\) give \(L'(3)=0\), while the positive lower bound for \(L''(3)\) rules out higher order.

These checks establish internal consistency of important parts of the argument. They do not validate the upstream real-height integrations, finite-place geometry, prime-trace proofs, local conductor calculation, or native summation implementation.

### What the theorem actually assumes

Theorem 1, pages 1–2, explicitly takes the height data and validated sums as computational inputs and assumes the local and analytic data. With those inputs granted, the interval division is straightforward and convincing. The substantial mathematical-computational content therefore lies in establishing that the supplied numbers really enclose the stated geometric heights and analytic sums.

Page 2 usefully distinguishes the portable rational checks from the retained outputs of the Green integrations, finite-place geometry, and native summation. The README makes a similar distinction. Neither a byte-for-byte second traversal nor agreement between execution records by itself establishes the correctness of the numerical method. Likewise, two overlapping contour enclosures are a consistency check; their status as enclosures requires a validated integration argument. The manuscript should explain those guarantees compactly rather than let reproducibility and certification blur together.

The printed rounded height intervals do not themselves imply the much tighter determinant interval (2); the author expressly says that unabridged intervals are used. That is not a numerical error. It means that a reader of the paper alone cannot reproduce that precision. Exact endpoints or a stable, precisely identified input table would close this presentation gap.

### Arithmetic interpretation

Section 4 admirably states several hypotheses before (5), including rank two, realization comparisons, nondegeneracy, finiteness, central vanishing, and the conjectural equality. Those are stronger assumptions than those of Theorem 1. The finite search is an unconditional elementary computation for the stated filter; identifying that filter as the necessary arithmetic shape of the actual quotient is conditional on this additional framework.

The proof of that identification is compressed. In particular, “finite Bloch–Kato quotients” does not specify the groups defining \(s_f\) sufficiently for a reader to check directly why Flach's alternating pairing forces their orders to have the required parity. The lattice comparisons and the specialization of the local factor at 29 likewise need a precise bridge to the cited general results. These are requests for justification, not exhibited counterexamples.

## 4. Exposition and organization

The manuscript is short, readable, and sensibly ordered: quotient, height and period, analytic derivative, then arithmetic interpretation. The theorem appears early, and the numerical conclusion is easy to locate. The best passages are the explanation of the factor two after (1), the retention of the central-value correction in (4), the explicit list of hypotheses before (5), and the closing statement that neither rationality nor a height bound is proved. These materially improve the reliability of the presentation.

The abstract is accurate about the outstanding exact equality and central vanishing, but its first sentence carries too many distinct claims: the fibre, normalization, numerical agreement, conjectural shape restriction, and bounded uniqueness. It should separate the certified numerical comparison from the conditional arithmetic interpretation. The same issue is more pronounced in the README's bold lede. A reader should not have to parse “the shape the Bloch–Kato formula allows” before learning that the paper supplies a second numerical test of an existing cycle construction.

A useful revision would first state the relative-error result, then say that a separately specified bounded search among candidates selected by a conditional Bloch–Kato criterion leaves only \(405/29^3\). The explicit sentence about what remains open should stay.

The period terminology also creates friction. On page 1 and in the README, “the primitive period in the Néron differential” can be read as an elliptic period, whereas Section 2 defines a symmetric-power period assembled from \(U\) and \(V\). Identify the relevant motivic period and convention at first use.

Section 4 introduces \(q_2=289/17400\) without explaining why this particular alternative deserves attention. Its local divisibility comparison is informative once its role is known, but its provenance or conceptual motivation should be given. Similarly, the scalar-assisted result is important enough to deserve a labelled corollary or proposition, with its extra certificate assumption stated explicitly.

## 5. Major comments requiring revision

1. **Make the certification boundary auditable in the paper.** Pages 2–4 should contain a compact input-and-validation statement covering the finite height coefficients, unabridged real enclosures, period computation, analytic local data, native sums, and scalar enclosure. For each, distinguish an imported theorem, a validated computation, and an assumed retained output. State the numerical validation method and what the portable checker does and does not establish. This need not reproduce large logs or all companion proofs. The present review has not examined the supplement, so this is a requirement for a clear manuscript-level account and a subsequent evidence audit, not a claim that the evidence files do not exist.

2. **Supply the missing specialization argument for (5) and its square-class consequence.** Define the finite groups contributing to \(s_f\), the integral finite lattices defining \(I,J\), and the exponents \(k_2,k_3\). Explain exactly how the cited pairing applies, including the exceptional primes, and why the imported modulo-seven rows prove saturation in the lattice used in (5). Give a precise reference or short derivation for the factor \(3240/29^3\). The inclusions \(10S_\ell\subseteq S'_\ell\subseteq S_\ell\) and the bound \(0\leq j_2,j_5\leq2\) are plausible and useful, but they do not on their own identify every other term in the specialized conjectural formula.

3. **Expose the error budget behind the native and scalar-assisted bounds.** Page 4 gives the essential analytic ideas, including a credible divisor-sum bound, but not enough numerical bookkeeping to reconstruct the reported intervals. Specify the contributions from tail truncation, kernel enclosures, fixed-point rounding, and any scalar uncertainty. State the cutoff used for each of \(D_M,L_M,R_2\), and give the enclosure for \(L(3)-L_M\) used in the refinement. The sentence about correlated interval subtraction is mathematically reasonable, but the refinement should show the actual enclosing inputs. Distinguish trace certification from simple agreement across two traversals.

4. **Explain the mathematical payoff of this second fibre.** Add a concise comparison with 176c2 stating which constructions and normalization choices are reused, which calculations are new, and which arithmetic possibilities the second example tests. The statement that the prime 29 takes the role of 11 needs more substance, especially because the quoted candidate-to-local-factor ratios differ. This clarification is necessary to judge the result as a separate research contribution rather than merely another run of an established computation.

None of these requests requires proving exact equality or central vanishing as a condition of publication. A numerical paper can be valuable without either, provided that its actual contribution and certification are sufficiently clear.

## 6. Minor comments

1. **Page 1, Theorem 1:** Separate the numerical-input hypotheses from the analytic hypotheses, preferably in a short enumerated list. The present references to “there” require the reader to reconstruct the dependency chain across two sections.
2. **Page 2, comparison with 176c2:** Explain how the earlier candidate \(1/(2^{13}11^3)\) relates to the earlier local factor \(1620/11^3\) before drawing the analogy with \(c_{29}/8\).
3. **Page 3, Table 1 and (2):** State how to obtain the exact unabridged endpoints used in the determinant, and specify their precision. Preserve the useful explanation that the table itself is rounded outward.
4. **Page 3, period paragraph:** Spell out “arithmetic–geometric mean” when AGM first appears in the formulas. The factor-eight explanation is helpful; an explicit indication of the relevant three-by-three period matrix would make it more accessible.
5. **Page 4, conductor:** The factorization \(N=2^{18}3^{10}29^5\) is more informative than the decimal integer alone and immediately connects it to the listed bad primes.
6. **Page 4, scalar-assisted comparison:** State whether the separate scalar computation shares prime traces or other inputs with the direct computation. Independence of evaluation methods and independence of all inputs are different claims; the paper need only claim what is established.
7. **Page 5, bounded search:** Include short pseudocode or precise summation limits for \(m=fi^2,n=gj^2\). The enumeration is readily reproducible and deserves an especially transparent presentation. Make explicit that the square-class filter supplies necessary conditions, not a sufficient realization criterion for a rational leading term.
8. **README, reproduction section:** The distinction between portable arithmetic replay and upstream native computations is valuable. Add a plain statement that the listed command consumes retained inputs for those upstream calculations, so readers know the scope of a successful replay before following the verification link.
9. **References:** Complete the locator for [23] and the series volume for [2], and identify stable versions for essential companion results. The bibliographic descriptions of [19]–[21] should use a consistent convention for date and publication status.

## 7. Editorial recommendation

I recommend **major revision**, with a subsequent review of the exact verification package and the essential companion results before acceptance. The internal arithmetic is coherent, the finite candidate count is independently reproducible, and the author has handled the unproved central vanishing more carefully than is common in numerical leading-term discussions. I have not identified a mathematical error that refutes the reported comparison.

My reservation is that the paper's strongest claim is a certified geometric-analytic comparison, while the current short exposition leaves too much of the meaning and validation of the crucial inputs outside the reader's immediate view. The conditional arithmetic specialization also needs a more explicit account of its groups, lattices, and local factors. Addressing these points, and explaining what the second fibre adds, could make this a useful specialist experimental paper. Until then, the supplied PDF and README establish a convincing conditional numerical comparison and a correct bounded arithmetic selection, but do not by themselves permit a full referee endorsement of the underlying certification.
