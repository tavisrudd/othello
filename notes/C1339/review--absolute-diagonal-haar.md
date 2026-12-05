# Referee report

**Submission:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 105 printed pages.

**Recommendation:** Major revision, followed by a focused mathematical and computational verification. The absolute first-diagonal comparison has a substantive argument; I do not find a demonstrated fatal gap in that argument from the PDF. The numerical height theorem nevertheless remains conditional, and several proof interfaces need a more readily checkable presentation before publication.

## Scope of this report

I used only the submitted PDF, whose SHA-256 is `e35d951d64ae70c3926fc186d445a5a7c5cf8ace5f466e00e424959b5ad2fa4f`. I did not inspect source files, supplements, project notes, other reports, or the papers cited in the bibliography. Page references below are printed page numbers. I checked selected displayed arithmetic independently, but did not replay the large finite calculations or interval integrations. Accordingly, requests for independent replay or fuller exposition below are not assertions that the computed answers are false.

My detailed examination concerns the transition from the geometric diagonal frame to an absolute Haar height, its Tate asymptotics, the arithmetic frame comparison at eleven, and the leading-term consequences. This is not a line-by-line certification of every geometric argument in the 105-page manuscript.

## Summary, significance, and originality

The paper studies two explicit homologically trivial Fano surface cycles on the fifth power of the elliptic curve 176c2. It first expresses their arithmetic height matrix through probability Haar means of signed addition functions and computes its finite part. The only nonzero finite entry is the second diagonal, `(496/45) log 11`; the dyadic contribution vanishes. It then constructs and continues normal functions to evaluate the archimedean matrix. Under the two remaining arithmetic support hypotheses G3(b),(c), it obtains an absolute determinant near `128422088.586074980635` and a striking agreement of the normalized central second derivative with `1/(2^13 11^3)` times that determinant.

The arithmetic section computes several local factors and saturation constraints while leaving the absolute dyadic volume and global indices undetermined. It gives a conditional equivalence for the leading-term formula, rather than claiming to prove that formula from the numerical match.

If the geometric inputs and calculations withstand further checking, this is a potentially important explicit rank-two example for a motive beyond the ordinary Birch–Swinnerton-Dyer setting. The proposed novelty is plausible on the manuscript's account of the literature, but I have not independently verified its priority claims. The strongest contribution is not the number of matching decimal places alone: it is the attempt to control the cycle normalization, local frames, integral lattices, and absolute constants that make those decimal places mathematically interpretable.

## Strengths

The manuscript distinguishes several notions that are often conflated in numerical height work: the full trace and a single marking, a divisor and its inversion norm, Haar probability and unnormalized measure, a relative potential and an absolute local mean, and a finite-index cycle frame and an integral motivic basis. Proposition 2.1 (pp. 4–5), Table 1 (p. 3), the hypotheses on p. 25, and Proposition 7.3 (p. 97) are useful safeguards.

The absolute diagonal argument does not simply identify two quantities because their curvatures agree. Proposition 5.33 also treats periods, boundary growth, the remaining logarithmic coefficients, and an anchor value. Similarly, Proposition 5.37 supplies an identity-vertex argument as well as equality of tropical walls. These are essential distinctions.

The analytic computation has separately described truncation, quadrature, tail, and binning errors (pp. 89–91). The manuscript explicitly separates a small monodromy residual from proof of exact compatibility (pp. 85–86), and distinguishes the source-diagonal integration pilots from the certified continuation. The warning that a narrow real interval does not establish rationality or equality is appropriate.

## Mathematical examination of the absolute normalization

### 1. Height convention and finite normalization

Proposition 2.1 gives the factor `-1/(2N)`, with `N = 3840`, by combining Gu's sign convention, projector self-adjointness, inversion symmetrization, and the mass-one polarization measure. The stated account explains why there is one projector denominator rather than two. The factor of four between full traces and single marked sources is separately addressed in Lemma 2.3 (pp. 5–6). I found no displayed-factor inconsistency in this chain.

The dyadic scalar convention is not merely an arbitrary fractional normalization: Lemma 2.4 and equation (4) (pp. 6–7) aim to show that its valuation is integral, so rational rescaling can set it to zero. This is an important ingredient in the assertion that the normalized rational functions are unique up to sign. The finite theorem uses geometric and computational inputs independent of G3(b),(c), although the full height determinant does not.

### 2. The Tate-slope lemma

Lemma 5.32 (p. 76) claims that a rational function with constant valuation `b` on the product Tate skeleton has complex Haar mean

`b log |t| + o(|log |t||)`.

The proof has a coherent mechanism. It forms the norm through the abscissa quotient and multiplication by `m = 2^k`, of total degree `32 m^10`. Every deck transformation preserves the skeleton, so the norm has coefficient Gauss valuation `32 m^10 b`. Algebraic independence of the five residual abscissae is what converts evaluation at the neutral skeleton point into coefficient valuation; this step is explicitly explained, rather than assumed from a picture of the skeleton.

For fixed `k`, the resulting norm can be integrated against fixed Fubini–Study measure using local L1 convergence of logarithms. The duplication estimate from Lemma 5.17 (pp. 56–57) controls the replacement of Haar measure by the normalized pullback measure with error of order `4^-k (1 + |log |t||)`. Dividing by `|log |t||`, taking the parameter limit first, and only then letting `k` increase is the correct order. In particular, no uniform bound on the fixed-`k` remainder is being silently required.

I do not see a factor-of-32 or factor-of-`m^10` error here. This is a proof of the leading logarithmic slope, not a claim that the finite remainder converges at a Tate degeneration. The later harmonic argument needs precisely the former.

### 3. Equality with the diagonal continuation

Proposition 5.33 (pp. 76–78) compares the rational-frame Haar mean `H_A` with the chordal-normalized continuation. Its structure is sound provided the preceding source and boundary results are accepted:

1. The curvature calculation of Proposition 5.19 applies to two labelled copies of the same source, giving the same curvature for the two diagonal quantities.
2. The affine Betti jumps cancel in the real differential. The local estimates show that the resulting additive periods vanish.
3. The good-end gauge residues produce the logarithmic correction
   `-14580 log |u^2 - 27| + 82080 log |u^2 - 5|`.
4. At the good ends the rational function has constant limiting restrictions, and the corrected continuation is bounded. At the Tate points Lemma 5.32 supplies logarithmic growth for the Haar mean.
5. The difference is single-valued harmonic. Its logarithmic coefficients vanish except possibly at the two poles of `z`; those two coefficients agree. Their sum must vanish on the compact parameter line. Thus both vanish, and the difference is constant. The chordal anchor removes that constant.

The last step genuinely fixes the absolute constant. It is not a numerical calibration. Equal curvature alone would leave harmonic logarithms available, but the proof addresses them. The argument also explains why the absolute valuation at infinity can be *deduced* as `-7680 × 82080` even though cancellation of the signed tropical divisor initially determines only a constant profile.

I independently checked the two displayed residue substitutions on p. 77:

`(1536/5)(2673/100)^2(-15625/39204) = -87480`,

`(1536/5)(-9/8)^2(-3125/9) = -135000`.

These agree with the coefficients obtained from the logarithmic correction in the respective cover coordinates. I found no arithmetic inconsistency in that normalization.

### 4. Arithmetic transfer at eleven

The distinction between a constant valuation profile and its absolute value is maintained in Proposition 5.26 (p. 70) and Lemma 5.35 (p. 80). Equal weighted walls make the difference of two periodic profiles constant; they do not make that constant zero. The identity-vertex factorization `11^a s^b × unit` supplies the missing constant, `2a` in marking units.

Proposition 5.37 (pp. 81–83) attempts to verify both parts through common nodal charts, proper specialization of the intrinsic signed divisor, logarithmic extension of the coordinate maps, and identity-vertex avoidance. The chordal comparison on pp. 75–76 separately gives `a_11 = 0`. Thus the paper is not inferring absolute arithmetic equality solely from the common tropical divisor.

I checked the final conversion:

`-7680(82080/243 + 496/45) = -2678784`.

This matches the asserted eleven-adic order of the reciprocal target scalar. The first diagonal has zero target order at eleven. The reciprocal norm degree 243 and the conversion from marking to base units are both essential; omitting either would change the answer substantially.

## Claims versus hypotheses and arithmetic consequences

The following distinctions should remain explicit in any revision:

- Theorem 1.1 and the analytic enclosure in Proposition 6.1 are presented as proved, with imported results and specified computer-assisted steps.
- Proposition 5.33 is presented as proved, not as a surviving part of G3. Its absolute Haar comparison concerns the geometric rational frame.
- The target arithmetic diagonal corrections, and therefore the stated determinant enclosure, still assume G3(b),(c). These are substantial uniform support statements over traits, not numerical error estimates.
- Proposition 7.3 assumes motivic and realization comparisons, finite indices, finite Bloch–Kato groups, and nondegenerate height. The exact value of the real ratio is an additional assumption for its specialized consequences.

The arithmetic reduction in Proposition 7.3 checks out algebraically. Substituting `q_0 = 1/(2^13 11^3)` into

`q I^2 = (810/1331) 2^k2 J s`

and writing `I = 180N`, `J = 2^j2 5^j5`, gives

`N^2/s = 2^(10+k2+j2) 5^(j5-1)`.

Indeed the fixed scalar after division by `180^2` is `1024/5`. Square order at five then forces `j5 - 1` even, hence `j5 = 1` when `0 ≤ j5 ≤ 2`. This implication is conditional on the exact ratio and leading-term identity as well as the square-order assumption; it is not a consequence of 45 matching digits. The manuscript generally observes this distinction.

The type-II identification is logically different from recognition of the global leading term. Lemma 5.34 (pp. 78–79) has a rational scalar, a proved finite prime support, bounded integral exponents, and a lattice exclusion. Those ingredients can establish an exact scalar from a numerical enclosure. No analogous denominator bound is given for `q`, and the paper correctly leaves its rationality and exact value open.

The displayed exponent checks are consistent: `7680 × 69984 = 537477120`, and `2 × 537477120 / 243 = 4423680`. I did not independently verify the exponent bounds or the lattice certificate establishing that this is the unique possible exponent vector.

## Major revision requests

### A. Make the diagonal normalization proof independently navigable

The pivotal proof is scattered across Comparison 3, Lemmas 5.17–5.18, Propositions 5.19 and 5.25–5.37, and Section 5.2. Add a short dependency statement immediately before Proposition 5.33, including a boundary table listing the coordinate, ramification index, frame order, corrected-potential slope, and status of the input. Explicitly identify why the two still-unknown coefficients at the poles of `z` agree for *both* terms of the harmonic difference. The formulas support this symmetry, but the compactness argument deserves an unambiguous statement of it.

This is a request for exposition and auditability, not an identified counterexample to Proposition 5.33.

### B. State the precise logarithmic extension input at the arithmetic Tate charts

Lemma 5.36 and Proposition 5.37 carry considerable responsibility. Give the exact version and hypotheses of the logarithmic Néron mapping property being used, the target logarithmic Picard object, and the treatment of its period quotient. Spell out why its characteristic sections on the common chart account for every trait needed in the identity-vertex argument, including the boundedness that leaves only finitely many period translates.

The PDF contains a serious dimension argument and a common-chart construction; it would be inaccurate to say that identity-vertex avoidance is simply omitted. My concern is that the applicability of a powerful imported theorem is currently compressed at precisely the point on which the absolute eleven-adic constant depends. Since I did not consult the cited sources, I cannot certify that applicability or label it an established failure.

### C. Expose the decisive finite certificates in compact form

For Lemma 5.34, print the dimensions and decisive numerical margins of the lattice exclusion, together with a concise derivation of the incidence degree and coefficient bounds. The present estimates are very generous, but their role is to turn a numerical observation into an exact statement. They merit a compact audit trail in the article itself. Likewise, distinguish the independently regenerated data from checks that only reaggregate retained data.

Before acceptance, I recommend independent replay of the weighted wall calculation, the source-polynomial isolation, the diagonal cusp lattice exclusion, and the interval continuation. Table 3 (p. 100) appropriately acknowledges shared geometric inputs. A replay validates the algorithms on those inputs; it does not discharge G3(b),(c). This report has not performed those replays.

### D. Present the main numerical result as a conditional theorem throughout

The abstract and Table 1 are largely careful, but the label “G3 (conditional)” includes an item already proved, while later shorthand says “under G3.” Replace that grouping with the two actual remaining hypotheses and a separate proved geometric comparison. State their content briefly near the determinant theorem. It is acceptable for a paper to establish a substantial conditional result; the unresolved geometric support assertions should not become easy to overlook within a long sequence of proved propositions.

I do not require the author to prove the entire Beilinson–Bloch formula as a condition of publishing a numerical investigation. I do require the conditional scope to be stable and immediately visible.

## Minor points

- Keep the ordinary rational frame `F_A`, the rational tensor-power reciprocal frame, and the target functions of equation (4) visibly distinct in notation and in statements about scalar orders.
- Give a one-line reminder of the sign convention when the negative diagonal entries and positive absolute determinant appear on pp. 88–89. Their signs alone are not evidence of an error in this convention.
- The source-Jacobian approach in Section 3 is valuable as a possible independent check, but its uncompleted numerical identification should remain clearly separated from the proof supporting Proposition 5.38.
- The simulated accidental-coverage percentage in Section 8 is a property of a specified log-uniform null model. It should not be described as a confidence level for the conjecture; the existing caution is appropriate.
- Several symbols have multiple roles. The introductory warning helps, but local reminders near the Tate and good-cover calculations would reduce avoidable reading errors.

## Overall assessment

The first-diagonal absolute Haar normalization is substantially better justified than a curvature-only or endpoint-fitting argument. Its two key mechanisms—the norm/duplication proof of the Tate slope and the global harmonic uniqueness argument—fit together coherently, and the printed scalar arithmetic is consistent. The arithmetic transfer at eleven also addresses the additive constant explicitly rather than identifying profiles merely up to a constant.

I have not established a fatal mathematical gap from the PDF. I also cannot recommend acceptance on the basis of the numerical agreement alone. The remaining support hypotheses are real limitations, and the decisive exact and interval certificates need independent verification. A revision that makes the boundary proof and logarithmic-extension interfaces easier to check, and presents the numerical conclusion uniformly as conditional, would make this a much stronger submission.
