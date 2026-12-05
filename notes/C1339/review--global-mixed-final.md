# Referee report: Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

**Version reviewed:** December 2026 draft, 97 pages. PDF SHA-256: `0e9ad5ca8b21a4b4cd81c8757a49f36a601937db8ed031f1d602c22fc7f31d2c` (verified).

**Recommendation:** Major revision. The finite-height calculation and the exceptional-divisor calculation have substantial, coherent arguments. I do not recommend presenting the complete mixed archimedean identification as proved until the global single-valuedness issue described below is resolved explicitly. This is separate from the expressly conditional diagonal hypothesis G3.

## Summary and significance

The paper studies two explicitly constructed codimension-three cycles on the fifth power of the elliptic curve 176c2. It reduces their height pairing to normalized logarithmic means of rational functions, computes the finite contribution, transports normal functions to obtain archimedean values, and compares the resulting determinant with the central second derivative of the symmetric-fifth L-function. The sole nonzero finite entry is claimed to be `(496/45) log 11` in the second diagonal. The proposed regulator gives exceptionally close numerical agreement with the rational factor `1/(2^13 11^3)`.

The arithmetic discussion is considerably more informative than a numerical recognition exercise alone. It keeps the primal and dual lattices distinct, obtains the cycle-index divisibility by 180 independently of the real comparison, computes the eleven-adic factor, and isolates the remaining dyadic volume and global arithmetic unknowns. Exact rationality and exact equality with the recognized value are correctly left open.

A successful version would be a significant explicit calculation in higher-codimension height theory. The argument combines difficult geometry, arithmetic specialization, tropical intersection, and certified analysis. Its significance warrants careful review of the entire comparison, rather than accepting a high-precision agreement as evidence for the unproved geometric identifications.

## Scope of this review

I read the entire PDF, including the references. I did not read the manuscript source, companion papers, computational supplement, previous reports, or other reviewers' work, and I did not replay any certificates. Consequently, assertions depending on large exact matrices, retained enumeration tables, interval programs, or the precise hypotheses of external theorems remain subject to independent verification. The assessment below distinguishes arguments visible in the PDF from computations and imported results that the PDF describes.

## Principal issue: the global mixed potential

The required additional statement is an exact vanishing of the **real additive holonomy of the corrected mixed Chen potential**, or equivalently a proof that it descends from the universal cover to a single-valued real function on the punctured parameter line.

The precise location is Proposition 5.18, especially its last paragraph on page 58, continued on page 59, together with the monodromy discussion on pages 77–79. The proof there calls the two potentials single-valued before applying harmonic removability and constancy on the compact parameter line. The Haar mean of the rational function F0 is single-valued. For the expression assembled from the endpoint term L_AB, the iterated integral J_AB, and logarithmic corrections, this is a further assertion.

The exact compatibility established in equation (19) concerns the affine monodromy of the normal-function primitives. It does not, by itself, compute the central additive constants of their iterated integral. Likewise, invariance of potential differences under changing an initial primitive by a real flat vector does not by itself prove that continuation around a closed loop returns the potential to its original value. The remaining quantity is the imaginary part of the total endpoint change plus the closed-loop Chen integral and the correction increments. Its exact vanishing needs to be shown.

This matters to the final harmonic argument. Equality of curvature gives a locally harmonic difference. Sublogarithmic bounds on branches near punctures do not alone make that difference removable on the punctured disk: a branch of `arg t` is harmonic and bounded on a sector but has nonzero additive monodromy. Thus those bounds can be used in the stated removable-singularity argument only after descent is established, or after an exact local calculation excludes the angular terms as well as the radial logarithms.

The paper contains ingredients that may close this issue. In particular it describes regular gauges at the good points, real branch increments for the displayed type-II logarithms, and integrable estimates at the Tate cusps. It should turn these into a separate lemma proving that the full corrected potential has zero additive period around every puncture. Alternatively it could calculate the exact central monodromy on a generating set of based loops. A second numerical path and the deck check mentioned on page 79 are useful controls but do not supply that exact assertion.

I regard this as a proof gap in the stated global identification, not as a demonstrated numerical error or a counterexample to the intended theorem. If the intended reading of the endpoint estimates is that they already imply trivial central holonomy, that implication must be supplied. Until then the missing condition should be stated explicitly alongside G2. In particular, G3 alone is not an adequate hypothesis for every conclusion downstream of Proposition 5.18.

## Detailed audit of G2

### Ordinary classes, local arithmetic intersections, and the boundary

Proposition 5.2 (pages 36–37) identifies the ordinary rigid Leray classes by specialization of the actual horizontal cycles, with the markings and proper pushforward multiplicities retained. This is the appropriate starting point. The argument does not merely identify a differential equation and declare it geometric. Its dependence on the specialization theorem and the filtered source calculation is explicit.

Proposition 5.3 (pages 37–38) gives a credible way to make the probe intersection finite and separable in characteristic eleven. The four-coordinate degrees 4320, 7776, and 8928 are all prime to eleven. The extra parameter direction is supplied by the variable coefficients of the probe. This is materially stronger than counting reduced equations without justifying lengths. The final étale argument explains why each geometric branch contributes length one. The large smoothness minors themselves were not checked in this review.

Proposition 5.4 (pages 39–41) addresses all four removed points. At the potentially good points it needs fixed supports on every incident trait, not merely a description of the characteristic-zero central fiber. The text supplies separate arguments: chordal secant lifting and degree exhaustion at 5, and an extended polarized quotient together with the product-support lemma at −27. At the Tate points it invokes the common logarithmic charts and the identity-torus support bound. The table on page 41 also accounts for the otherwise dangerous fixed parameter factors introduced by the abscissa chart. The deck-stability argument for their signed cancellation is relevant and should be retained.

The intersection calculation of the lifted exceptional curve is adequately explained: its square is −6 on the sixth-root cover, the generic exceptional valuation is unchanged, and descent divides by six. This avoids silently confusing a cover degree with an exceptional multiplicity.

Proposition 5.5 (pages 41–43) does not infer the vanishing of a closure restriction solely from the ordinary class on the open. It tests the actual refined restriction on each toric component against products of toric divisor classes, using the complete weighted tropicalization. The component-detection argument then excludes a residual algebraic class in the lower-weight part of the cohomology of the union. This is the right kind of boundary argument. Its external delta-form and rigid-descent inputs deserve checking in the journal verification, particularly that they apply to all mixed model tests used here.

### The common proper model

Lemma 5.6 and Propositions 5.7–5.8 (pages 43–48) contain substantial mathematical work; this part should not be summarized merely as choosing a semistable model.

The fan is chosen before the generic probe, contains the marked polygons as subcomplexes, and is made regular after finite ramification. The reflection construction addresses symmetry, the convex support function addresses projectivity, and the embedded vertex stars address distinct global components. Translation is only asserted for tropical value zero, which is the condition needed for the selected boundary point sheets.

The orbitwise dimension bound in Proposition 5.7 is the key to boundary disjointness. A k-cell has source image of dimension at most `2 − k`, while the target orbit has dimension `5 − k`. Consequently two such pieces miss after a generic identity-torus translation. The scheme-theoretic formulation via closure ideals and saturation also explains why nonreduced pieces cannot leave a hidden intersection length once the supports are disjoint.

Proposition 5.8 supplies a global construction, rather than applying intersection theory to unrelated completed local models. It explicitly corrects the possible Picard-zero discrepancy between a local ample line bundle and a power of the product polarization by symmetrization. Gluing the modules of sections, taking the closure in their projective bundle, and using flat contraction to recover the prescribed completions is a plausible complete construction. I found no additional missing global-model hypothesis in this argument as written, subject to checking the cited gluing and algebraization theorems.

### Compact support, the cup, and the arithmetic degree

Lemmas 5.9–5.11 (pages 48–49) clearly separate three issues: existence and uniqueness of the Frobenius eigenlift, comparison with closure intersections, and detection on components. The outer local weights in the compact-support sequence exclude the weight-six eigenvalue; this is what prevents an arbitrary compact lift from affecting the answer. The boundary-comparison lemma allows the vanishing source to change from fiber to fiber, as required here.

Proposition 5.12 (pages 50–52) explains why the generic probe degree can be realized over a finite field before applying the Frobenius argument. It shrinks the coefficient space for all effective signed summands, preserves the total lengths, and only then specializes. The projector, the inversion sign, the sign from commuting a base form past relative degree five, the 32 abscissa sheets, and the auxiliary-cover normalization are individually accounted for. The resulting identity `m = 32 N c+` is therefore supported by an actual comparison chain, not just by a numerical coincidence.

The residue computation gives a congruence, not initially an equality. Lemma 5.13 supplies an independent horizontal degree bound, and the modulus is sufficiently larger than that bound to isolate the integer m. That separation is logically appropriate. I did not regenerate the residue coefficients or the degree circuit, so I cannot certify their machine values. I found no independent conceptual obstruction to the proposed values `c+ = 144` and `m = 17,694,720` in this portion of the PDF.

### Primitive rational frame and its curvature

Lemma 5.14 and Proposition 5.15 (pages 53–54) deal with a real normalization ambiguity. The exceptional order alone would not determine the scalar of an arbitrary family frame. The text first excludes horizontal incidence at the target section, then normalizes the smooth parameter orders and imposes deck norm one. The omitted rational closed points are deck-stable, so the remaining base ratio has trivial divisor and is a sign. The positivity test fixes the sign in the abscissa norm. These arguments justify the algebraic identities `Nm_a(F0) = G^2` and `v11(λ0) = m/16`, independently of identifying F0's Haar mean with the continued potential.

Lemma 5.17 (pages 55–57) gives more than a qualitative assertion about growth. The duplication-map approximation controls the discrepancy by a geometric tail times `1 + |log |t||`, while every fixed norm approximation has zero order at the deck-stable puncture. The order of limits is suitable for proving sublogarithmic growth of the actual rational Haar mean.

The smooth-base curvature calculation in Proposition 5.18 (pages 57–58) is detailed and internally consistent. It uses the canonical rigidified metric, probability Haar measure, the signed projection, and the two swept-surface contractions. In particular the two source factors `(2πi)^−3` and the fifth tensor cup factor `(2πi)^5` are not interchangeable. The PDF explains their origin. My principal reservation concerns the subsequent global descent and uniqueness step, not this local normalization calculation.

### Prime support, including the dyadic recentering

Proposition 5.16 (pages 54–55) separates the generic prime-support argument from the three exceptional content tests. Smoothness of the marked cubics and extension of the actual maps over the arithmetic surface are needed to rule out horizontal incidence at the generic closed fivefold. The dimension-four versus dimension-five comparison is valid only with that extension, and the text supplies a degree-one Picard argument for it. The integer maximal-minor assertions remain computational inputs.

At three, Lemma 5.19 (pages 59–60) uses transformed smooth cubic models and includes the cubic itself in the characteristic-three singular ideal. This is an important detail. At seven, Lemma 5.20 (pages 60–61) treats the reciprocal chordal degeneration rather than assuming a smooth Fano model there. Its normalized secant equations are stated over the two-dimensional base before restriction to a trait, which is necessary for arbitrary contact with the chordal divisor. Degree exhaustion then supplies fixed supports.

Lemma 5.21 (pages 62–66) is especially delicate. The recentering `h*(v) = h0 + q0^2` removes the residual fourth-power term before division by `2v`; using a constant square-root center would not justify the same integral cover. The unit linear coefficient gives a regular cover on which the good elliptic model can be used. The argument then identifies the actual generic kernels before extending them as finite flat group schemes. Its interpolation estimates concern the whole two-torsion scheme, and the quotient comparison uses both the two-primary and three-primary parts. This is substantially stronger than comparing geometric points in characteristic two.

The final boundary argument also has the correct structure: fixed supports make the Gauss order constant on each strict disk; the common abscissa coordinates permit comparison of the polynomial norm at the shared positive-radius Berkovich boundary; and deck norm one makes the two equal constants opposite. I found no separate decisive defect in this recentering or boundary argument from the PDF. The finite orbit-span checks, polynomial identities, and interpolation estimates still need independent reproduction.

Accordingly, the arithmetic assertion in Proposition 5.22 that `|λ0| = 11^1,105,920` has a substantial proof independent of the final archimedean identification. Its identification with the correction to the particular continued height also uses Proposition 5.18 and inherits the global-potential issue above.

## Other parts of the paper

The finite-place argument in Section 2 (pages 4–16) carefully distinguishes rational traces, inversion, and abscissa sheets. The fixed-radius degree lemma explains the scheme-theoretic multiplicities, including inseparable lengths. The local line charts and the marked plane example make the wall calculation inspectable. The cancellation of the two entries involving the first cycle is geometric; the second diagonal still relies on a large exact enumeration. The stated conversion from the one-marking valuation sum to the rational log-mean and then to `(496/45) log 11` is consistent with the displayed factors. This review does not certify the enumeration itself.

Section 3 is correctly presented as a possible independent diagonal route with outstanding theta-scale identification and elliptic correction. Its residue-field rank tests do not, by themselves, evaluate the complex Haar means. The longer admissibility argument in Lemma 3.3 and Proposition 3.2 should receive a specialist check of its arithmetic intersection and limiting-model assertions. None of that section is needed to repair the mixed global comparison.

Comparison 1 and Proposition 5.1 (pages 26–36) give geometric branch data before the polynomial isolation. The distinction among a Leray class, its filtered representative, and a primitive modulo a flat section is essential and is mostly maintained. Pages 77–79 correctly state that a small rectangular residual is not a proof of exact compatibility. The geometric existence argument and the denominator lattice are what allow the interval fit to isolate the forcing polynomial.

G3 (pages 25, 66–76) remains a genuine separate hypothesis. It quantifies over all appropriate traits in the dyadic disk and through the ternary node, as well as the specified anchor and transport comparisons. Endpoint agreement does not establish the midpoint or disk assertions. The completed mixed calculation cannot discharge those diagonal conditions. The report therefore does not endorse an unconditional determinant, even if the mixed descent issue is repaired.

Section 6 specifies the analytic approximation and four error sources with enough detail to support a computational audit. Its first enclosure does not require central vanishing; its sharper enclosure does. Both still use the imported Euler factors and analytic continuation. Sections 7–8 keep the determinant-line criterion conditional and explicitly distinguish finite recognition from exact equality. The handling of parity at two and five and the restriction of the coverage probability to a stated logarithmic null model are appropriate. Section 9 labels the other-fiber central-value experiments as uncertified and does not turn them into vanishing theorems.

## Required revision and publication assessment

1. Prove exact single-valuedness of the full corrected mixed potential, including the central additive part of the Chen monodromy. State the local-to-global argument explicitly, or add this as a mathematical hypothesis and propagate it through Table 1, G2, Proposition 5.22, Proposition 5.27, and the numerical comparison.
2. Preserve the separation between the arithmetic scalar calculation and the archimedean identification. A failure to justify the latter does not erase the former, but the former cannot substitute for it.
3. Keep the diagonal conclusions conditional on the full G3 quantifiers. The mixed dyadic argument concerns two strict disks and does not establish the larger diagonal disk-and-anchor statement.
4. Before acceptance, independently regenerate the principal exact certificates and the interval enclosures, and verify the external theorem hypotheses used in the global model, rigid compact-support comparison, and logarithmic extension arguments. A PDF-only referee cannot replace that step.

The manuscript presents a serious and potentially important calculation, with unusually explicit treatment of several normalization and boundary problems. My verdict is nevertheless **major revision**, rather than acceptance of the assertion that all of G2 is already proved. The precise obstacle identified here is the missing exact global descent argument for the continued mixed potential; the conditional diagonal geometry and the remaining leading-term arithmetic are additional, explicitly separate limitations.
