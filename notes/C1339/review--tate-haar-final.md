# Referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026, 105 pages.

**Document reviewed:** `sym5_fano_heights.pdf`, SHA-256 `eaa20e1aba93eb907662f889539f8a4df76551fa7c931c562379f7e8523efd93` (verified).

**Recommendation:** Minor revision, for publication as a conditional, computer-assisted height comparison. I found no concrete obstruction to the stated absolute first-diagonal Haar comparison or to its arithmetic normalization at eleven. This recommendation does not certify the external computational artifacts or the imported results. In particular, it is not a recommendation to present the numerical agreement as a proof of the leading-term conjecture.

## Scope of this review

I used only the identified PDF, extracting its text with `pdftotext`. I did not consult source files, supplements, earlier reports, external papers, or project notes, and did not run the computational certificates. Page numbers below are the manuscript's printed page numbers. My detailed proof scrutiny concentrates on the absolute Haar comparison and the two arithmetic Tate specializations, with checks of their source normalization and the resulting leading-term arithmetic. For the other lengthy geometric constructions and finite calculations, this report assesses the argument and its stated dependencies rather than claiming an exhaustive independent verification.

## Summary and significance

The paper studies two explicit homologically trivial codimension-three cycles on the fifth power of the elliptic curve (y^2=x^3-x^2-77x+289). A signed addition divisor converts their absolute height pairing to probability Haar means of rational functions. In the chosen rational normalization, the finite height matrix has only one nonzero entry, namely ((496/45)\log 11) in the second diagonal position. A substantial second calculation identifies the archimedean means with continued normal-function potentials, including the rational frame corrections needed to turn a differential calculation into an absolute height calculation.

Under the two remaining arithmetic support hypotheses G3(b),(c), the determinant is enclosed near (128422088.586074980635\ldots). Independently enclosed analytic data then give a relative discrepancy below (5.08\cdot10^{-45}) from (q_0=1/(2^{13}11^3)). The paper separately derives an arithmetic criterion involving the cycle index, primal–dual lattice comparison, local factors, and finite Bloch–Kato groups. It neither proves rationality of the real quotient nor determines all the arithmetic factors required for the exact leading-term formula.

This would be a substantial contribution: explicit higher-codimension cycles, a rank-two determinant, finite intersections, archimedean transport, and integral lattice information are brought into one calculation. The claimed precedence over earlier numerical comparisons is appropriately qualified on p. 2; I have not independently verified that historical claim. The finite-height computation and the conditional absolute regulator calculation are valuable even without exact recognition of the leading-term quotient.

## Principal strengths

1. **The levels of assertion are separated.** Table 1, the hypotheses on p. 25, Proposition 5.38, and Section 7 distinguish imported inputs, proved geometric comparisons, residual support assumptions, numerical enclosures, and the conditional arithmetic equality. In particular, G3(b),(c) are not silently promoted to proved statements merely because proposed arguments occur in a supplement.

2. **Normalization is treated as mathematics rather than numerical calibration.** The factor (2|G|=7680), full traces, arithmetic degree convention, probability measures, finite Gauss normalizations, and reciprocal degree 243 are stated and used. The mixed and diagonal rational frames are constructed before their target constants are compared.

3. **The absolute diagonal comparison has a global argument.** Proposition 5.33 does not infer equality of two functions from equality of curvature and one value alone. It addresses periods and every puncture, including both preimages of the pole of (z).

4. **Multiplicity and scalar ambiguity are separated at eleven.** The manuscript does not infer equality of functions from equal tropical walls. It first compares signed walls, then fixes the possible constant through the arithmetic order at the identity chart.

5. **The numerical source identification has an existence argument.** Comparison 1 supplies a bounded-denominator geometric source, and pp. 85–87 derive exact compatibility from its Betti class before using the interval fit. A small rectangular residual is explicitly not offered as a substitute for existence.

6. **The interpretation of the recognition experiment is restrained.** The finite search has a stated cutoff and null model, and the paper explicitly says that a real interval does not isolate a rational number without a denominator bound. The exploratory values in Section 9 are also distinguished from certified central vanishing.

## Detailed mathematical assessment

### 1. Finite height conventions and their consequences

Proposition 2.1 (pp. 4–5) explains the denominator through one surviving signed projector and the inversion symmetrization. Its probability measure convention is compatible with the principal product polarization. The rational scalar convention is essential: local contributions are not individually invariant under arbitrary rescaling of the principal function.

The dyadic argument on pp. 6–7 proves integrality of the good Gauss valuation, rather than simply assuming that a rational function on a potentially good variety has integral normalized valuation. The inversion cancellation and tame descent then allow that valuation to be set to zero. This distinction is important for Theorem 1.1.

The fixed-radius argument in Lemma 2.5 retains scheme-theoretic degree, including inseparable degree. The subsequent wall calculation explains why a lattice index can enter both through the number of radius preimages and through the degree at a fixed radius. This prevents a potentially serious multiplicity error in the full-period boxes. I have not independently recomputed the retained wall rows.

### 2. From a constant non-archimedean profile to a complex Haar slope

Lemma 5.32 (p. 76) is a substantive part of the absolute comparison, not merely a reference to an unspecified degeneration principle. Its method is sound on the stated assumptions:

- The norm along the abscissa map followed by multiplication by (2^k) has degree (d_k=32\,2^{10k}).
- Its pullback is a product over translations by torsion and inversions. Those operations preserve the Tate skeleton, so a constant valuation (b) gives total valuation (d_kb).
- At the neutral skeleton point, the residual abscissae in the five independent variables are nonconstant and algebraically independent. Thus this valuation is the coefficient Gauss valuation of the norm on the constant product of projective lines.
- For fixed (k), removing coefficient powers leaves nonzero limiting sections, and local (L^1) convergence supplies the leading logarithmic term of the Fubini–Study integral.
- The duplication-potential estimate of Lemma 5.17 bounds the difference from Haar by a constant times (4^{-k}(1+|\log|t||)).

The order of limits is appropriate: first approach the puncture with (k) fixed, then let (k) tend to infinity. No uniform bound in (k) on the fixed-degree (L^1) remainder is needed. I found no missing exchange of these limits. The conclusion is an asymptotic slope, not an equality of the whole complex mean with a tropical integral; the later argument uses exactly that weaker conclusion.

### 3. Absolute first-diagonal comparison on the entire parameter line

Proposition 5.33 (pp. 77–78) is convincing as a global comparison, subject to the source and curvature results established earlier in the paper.

The curvature calculation legitimately uses two labelled copies of the same source. The product and signed addition construction do not require the two surfaces to be distinct. The treatment of the real affine Betti jumps also matters: the endpoint change cancels the differential change of the Chen term, leaving a single-valued real differential. Lemma 5.18 supplies a local proof that the remaining additive periods vanish; this is stronger than merely establishing the invariance of curvature.

At the multiplicative ends, regular scalar sources and logarithmic period growth give integrable derivatives of the primitives. The real shifted constant terms lie in the invariant line of the fifth symmetric power, and the endpoint estimate is (O((\operatorname{Im}\tau)^{-5})). These estimates support boundedness of the raw potential at those ends. At the good ends, the polar gauges produce the displayed residues (-87480) and (-135000). The logarithmic supplement

\[
-14580\log|u^2-27|+82080\log|u^2-5|
\]

has the required coefficients: the first is (-6\cdot14580=-87480) in the sixth-root coordinate, and at (s=1/u=0) the coefficient is (2\cdot14580-2\cdot82080=-135000).

The decisive uniqueness step is correctly global. Since

\[
z=\frac{5u^2-729}{u^2-5},
\]

the two poles of (z) are (u=\pm\sqrt5), both simple. The only potentially nonzero logarithmic coefficients of the harmonic difference are at these two points. They are equal because the rational frame descends in (z), while the continued potential has coefficient (82080) at each. The sum of logarithmic coefficients of a single-valued harmonic function on the punctured projective line is zero. Equality of the two remaining coefficients therefore forces each to vanish. Sublogarithmic remainders do not leave an extra harmonic freedom: the harmonic Fourier expansion makes the singularities removable. Compactness and the chordal normalization then remove the constant.

This argument addresses the whole smooth parameter line. It is not confined to a real arc, and it does not require an unproved symmetry of an arbitrary harmonic correction. In particular, the argument does not use the undetermined absolute diagonal value at the CM fibre as an anchor.

### 4. The arithmetic Tate traits and the normalization at eleven

The relevant construction is the common two-dimensional base (S=\operatorname{Spec}R[[s]]), with (R/\mathbb Z_{11}) finite unramified after splitting and with log structure from (s=0). It must be distinguished from either of its one-dimensional traits. At the first cusp (s^2=z), and at the second (s^2=1/z). The geometric target thicknesses are respectively six and two in marking units.

For clarity, the arithmetic target traits implicit in Proposition 5.37 can be written as

\[
R[[s]]/(s^2+11),\qquad
R[[s]]/(729s^2+11),
\]

at (z=-11) and (z=-729/11), respectively. Both are Eisenstein traits. With (v_s(s)=1), both have (v_s(11)=2). The geometric (s)-trait has 11 invertible. Thus neither comparison identifies an arithmetic trait with the reduction modulo eleven of the geometric one. The shared logarithmic model is what relates them.

The claim of equal slopes and offsets in Lemma 5.35 is justified only for units and characteristic sections on that common chart; the fact that 11 is absent from the chosen log structure would not alone establish it for arbitrary rational coefficients. The application in Proposition 5.37 supplies the necessary additional geometry: the node charts are verified over the arithmetic base, the sources are smooth and proper after inverting (s), and the marked maps extend there. The subsequent logarithmic Picard argument compares the same characteristic sections. On that basis chart units remain units on both traits. The text also handles specialization of the actual divisor before applying the slope formula, retaining coincident images and their proper pushforward multiplicities.

Lemma 5.36 has an identifiable role beyond the wall comparison. Bounded characteristic coordinates allow only finitely many possible period multiples for an identity-component limit. Adjoining both signs of the corresponding differences and saturating preserves group rank; the resulting special images have dimension at most four. Properness and the trait argument then exclude a horizontal divisor through the generic five-dimensional identity torus. This is the support statement needed to write the local function as (11^{a_{11}}s^b) times a unit. Equal signed walls alone would not justify this factorization.

The constant is fixed separately. Proposition 5.31 and the chordal calculation on pp. 75–76 give (a_{11}=0) for the ordinary frame before the reciprocal norm. Consequently the two profiles agree in marking units, and division by two converts to (v_{11}(11)=1). I found no residual free power of eleven in this argument.

The final arithmetic in p. 84 is consistent. The second ordinary-frame mean is (-7680\cdot82080); the reciprocal norm divides it by 243, and the old target mean contributes (7680(496/45)). Hence

\[
-7680\left(\frac{82080}{243}+\frac{496}{45}\right)=-2678784.
\]

This checks the sign, reciprocal degree, and base-valuation convention in the displayed BB correction. The AA order remains zero. I did not find a concrete counterexample to the Tate comparison as formulated and applied.

### 5. Exact arithmetic versus numerical agreement

The arithmetic criterion on pp. 97–98 is logically separate from the real numerical enclosure. Its assumptions include rational finite realizations, the named primal and dual bases, nondegenerate height, finite index products, and finite total Bloch–Kato order. None follows merely from a small real discrepancy.

The factor calculation is internally consistent:

\[
qI^2=(810/1331)2^{k_2}Js.
\]

Substituting (q_0), (I=180N), and (J=2^{j_2}5^{j_5}) gives

\[
N^2/s=2^{10+k_2+j_2}5^{j_5-1}.
\]

Thus the cancellation of the powers of eleven and absorption of (3^4) by (180^2) are correct. If the five-primary order is square, the five-adic exponent on the left is even, so (0\le j_5\le2) forces (j_5=1). This last deduction requires all the additional equalities and finiteness assumptions stated in the manuscript; it is not an unconditional measurement of (J).

The search in Section 8 also does not require square order at two or five. Removing the dyadic part and writing the odd representative as (5^b(u/v)^2) gives the stated interval for (b); adding (j\in\{0,1,2\}) extends its upper endpoint by two. This is a coverage statement for a bounded list. The stated octave coverage is not a posterior probability for the conjecture.

## Scope and limits of the computational evidence

The paper contains several different computational claims that should remain distinct in publication:

- Exact finite algebra and integer/rational arithmetic: wall sums, matrix ranks, graph-degree bounds, residue recurrences, and lattice exclusions.
- Certified real or complex enclosures: period and Green continuation, determinant bounds, and analytic quadrature with explicit truncation and discretization errors.
- Geometric identification of those calculations with the named cycles and frames.
- Exploratory fitted theta data and uncertified analytic pilots, which are not acceptance evidence for the stated determinant enclosure.

Table 3 makes these distinctions useful. In particular, summing a retained wall table does not independently prove its coverage or geometric weights, and replaying ball recurrences does not establish G3(b),(c). Conversely, the inability of a PDF-only referee to replay an artifact is not evidence that its claimed exact identity is false. The supplied checksum and division between lightweight replay and regeneration are appropriate publication provisions. A journal may reasonably commission a separate computational audit; that is an external verification task, not a new mathematical hypothesis identified by this report.

## Issues requiring attention

### Major mathematical issues

I have not identified a major mathematical error in the portions examined in detail. The remaining dyadic and ternary support assumptions are genuine limitations, but they are stated limitations of the result, not concealed gaps in a claimed unconditional regulator theorem. Removing them would strengthen the paper; it is not necessary for the conditional result as presently formulated.

The breadth of the manuscript deserves emphasis. The proof chain includes deep imported comparison results and many exact computational assertions. This report should not be taken as an independent verification of every imported theorem's hypotheses or of every certificate. An editor seeking full certification of all components should arrange complementary expertise, especially for the compact rigid-cohomology intersection construction and the implementation of the interval computation.

### Minor revisions and expository requests

1. **Write the two arithmetic traits explicitly near Proposition 5.37.** The Eisenstein equations above would immediately disambiguate the unramified coefficient ring, the ramified marking traits, and the normalization (v_s=2v_{11}). It would also help to state at that point that the split Tate period has the form (s^n) times a chart unit. This is a clarification of data already used, not an allegation of a missing ramification factor.

2. **Give the harmonic uniqueness step a short standalone summary.** List the punctures (u=0,\infty,\pm\sqrt{27},\pm\sqrt5,\pm27/\sqrt5), their roles, and the two equal possibly nonzero residues. The proof on pp. 77–78 contains the ingredients, but a reader can easily mistake the crucial equal-pole argument for an unsupported choice of the order at infinity.

3. **Emphasize the distinction between profile equality modulo constants and absolute equality.** At the start of Proposition 5.37, identify the two inputs as “same signed walls” and “(a_{11}=0) from the chordal anchor.” The current proof establishes both, but its length obscures their logical independence.

4. **Repair the hypothesis display on p. 25.** In the text rendering the G3(b),(c) label is clipped at the left margin. Verify the page visually and keep the full label inside the text block. These are the principal remaining conditions and must be easy to locate.

5. **Keep the conditional status prominent in any shortened presentation.** The abstract and Table 1 presently do this. Titles, captions, summaries, or publicity derived from the paper should not turn the numerical proximity into an exact leading-term formula or describe the diagonal target scalar table as unconditional at two and three.

6. **Consider shortening the exploratory material in Section 3 or clearly signposting its independence.** The text says that it does not enter transport. Its substantial length and unfinished fitted-section comparison can otherwise make it harder to see which unresolved computations bear on Proposition 5.38. This is an editorial preference, not a correctness objection.

## Final recommendation

I recommend minor revision of the conditional computational result. The most sensitive arguments requested for scrutiny contain the necessary global and arithmetic normalization steps: the Haar comparison treats all punctures and eliminates the harmonic ambiguity, while the eleven comparison identifies the precise common logarithmic data and fixes its scalar through a separate chordal specialization. I found no concrete obstruction to those stated results. The paper's principal limitations remain the explicit support assumptions, the unreplayed computational artifacts in this review, and the open exact arithmetic identification of the real quotient.
