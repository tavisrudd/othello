# Cold referee report: symmetric cube comparison

**Recommendation: minor revision, suitable for publication as a short computational comparison under its explicitly stated inputs.** I found no mathematical obstruction to the bounded-rational conclusion on those inputs. The contribution is a carefully normalized numerical comparison, not a proof of exact rationality, central vanishing, or a complete leading-term conjecture.

Reviewed PDF: `/home/tavis/src/othello/papers/sym3-bst-comparison/sym3-bst-comparison.pdf`
SHA-256: `c13a2b01f87b78bc6ca09d32d27b600056b2d8075ff4abe33ac15f18178bea38`
Title: *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*
Author: Tavis Rudd
Manuscript date: December 2026; seven pages.

This is a cold reading of the PDF alone. I did not consult earlier discussion, cited papers, source code, interval records, or the mathematical supplement. Arithmetic spot checks below use only quantities printed in the PDF. Consequently this report assesses the mathematical deductions and the adequacy of the short article under its declared inputs; it does not independently certify those inputs or audit the accompanying implementation.

## Summary

The manuscript studies the symmetric cube L-function of the elliptic curve 39a1 and the heights of two projected Ceresa cycles associated with the Buhler–Schoen–Top parameter 5/2. It fixes the cycle projector, half-difference convention, reciprocal isogeny, primitive elliptic periods, and absolute height frames. The height construction is explained through transported real potentials and finite-place frame corrections. With the full geometric identifications and integration enclosures supplied as inputs, Proposition 2 gives a positive height determinant near 28850.6950384. A separate validated enclosure for the ordinary second derivative then places

`q = L''(2)/(2 Ω R)`

in an interval containing exactly one positive rational of height at most 10^8: `1/638976`. The manuscript correctly makes the implication about order two conditional on `L(2) = 0`.

A separate registered square-class prediction fails at 13. The paper reports that failure and explains a subsequent correction of the local Tamagawa exponent. It explicitly leaves exact rational equality, central vanishing, and the remaining integral and local indices open.

## Scope and significance

The strongest mathematical content is the absolute normalization of the height comparison. The rational reconstruction at the end is elementary once its inputs have been fixed, but the article explains why obtaining those inputs without calibrating against the derivative is substantive: a scalar in the rational function affects local heights, so complex transport alone does not fix the absolute pairing. The cusp calculations and integral restrictions address that problem. This is a meaningful computational contribution for readers interested in explicit height pairings and conjectural special-value formulas.

The manuscript is appropriately narrow. It does not establish a new exact leading-term identity or remove the analytic and geometric hypotheses of its comparison theorem. Its publication case rests on the usefulness and reliability of the height calculation and the transparent normalization, rather than on rational uniqueness in isolation. On the requested basis of accepting the explicitly stated inputs, that case is credible for a specialist journal or a short computational note. A journal seeking a new unconditional arithmetic theorem would reasonably regard the result as too limited; that is a question of scope, not a defect in the stated implication.

The registration is described with an important qualification: earlier unsuccessful calculations in provisional frames were known. The paper does not portray this as a wholly untouched numerical experiment. The failed square-class test is also kept separate from the successful interval-membership result. Those distinctions improve the evidential value of the account.

## Correctness

### Deductions checked from the PDF

1. **Cycle scaling.** The relation `P_* Ξ = 6 C_i` entails multiplication of every entry of the two-cycle pairing matrix by 36, and hence multiplication of its determinant by `36^2 = 6^4`. The two statements of this scaling agree. Passing from projected full differences to half differences divides the relevant entries by four. With the stated reciprocal-isogeny factor 64, this gives the factors in Proposition 2, including `16(-P_B′ + c_B′)` for the reciprocal diagonal.

2. **Height signs and determinant.** The printed corrections and potential values are consistent with the displayed signs and approximate entries. A negative mixed entry poses no positivity problem. Positivity of the first diagonal entry and of the determinant establishes positive definiteness of this symmetric two-by-two matrix. The extremely small determinant radius cannot be reconstructed from the rounded table alone, but the proposition expressly uses the full potential balls instead.

3. **Isolation of mixed local orders.** The integer argument is sound under the asserted norm bound and enclosure. Writing `k = -m`, the displayed inequality bounds the integer `s n + (k - 3072) p` by less than one in absolute value. Coprimality implies that `s` divides `k - 3072`; the strict bound on that difference forces it to vanish, and then `n = 0`. The printed value of `2H + 3072` is implicitly 59,373,627,902,976, smaller than the stated `s`. I have not verified the geometric derivation of `H` or the integral enclosure.

4. **Period normalization.** The quotient cubic and period-lattice argument form a coherent derivation of the two primitive eigenperiods. In particular the imaginary eigenperiod is twice the imaginary component of the nonrectangular lattice generator; using it is a consequential normalization choice that the text explains. The positive hypergeometric series supplies a plausible independently reproducible enclosure procedure. I did not independently reproduce its stated endpoints.

5. **Derivative conversion.** The product-rule formula retains both lower-order terms. This is essential because the article has not assumed or proved central vanishing. The stated conversion is algebraically correct and does not silently replace the second derivative of the ordinary L-function by that of its completion.

6. **Interval division and rational uniqueness.** Using the printed derivative, period, and determinant bounds gives approximately

   `1.56500400641020565885959 < 10^6 q < 1.56500400641030657340230`.

   These values fit inside the outward-rounded endpoints in Theorem 1. The target rational has `10^6/638976 = 1.565004006410256410...`, so it is contained. Distinct reduced fractions with denominators at most 10^8 are separated by at least 10^-16, whereas the stated q interval has width 1.01 × 10^-19. The height restriction also bounds the denominators, so the uniqueness argument is valid without enumerating numerators.

7. **Order of vanishing and square classes.** The nonzero second derivative, regular nonzero completion factor at 2, and even functional equation imply exact order two if the central value vanishes. They do not prove that antecedent, as the paper acknowledges. The two square-class ratios check exactly: the registered expression yields `13/65536`, while the corrected expression yields `1/65536`. The Tamagawa-exponent correction follows algebraically from the formula as quoted; its applicability as an external theorem has not been independently checked in this PDF-only review.

### Limits of the correctness assessment

The substantial geometric identifications, lattice restriction on normal-function coefficients, local charts, degree estimate, and singular-integration bounds are deferred to the supplement. The validated derivative also arrives as a computational input rather than as a reproducible calculation specified fully in the article. This is compatible with the theorem's explicitly conditional formulation. It would not justify claiming that this reading alone has verified an unconditional theorem about Beilinson–Bloch heights or certified the native computation. The paper generally respects that distinction.

## Exposition and organization

The order is effective: the comparison and theorem appear first, followed by cycle conventions, absolute heights, analytic normalization, and interpretation of the registered tests. Table 1 and Proposition 2 give the reader a manageable arithmetic interface to the harder geometry. The last section handles the failed prediction candidly and avoids converting the corrected expression into a successful advance prediction.

Section 3 is considerably denser than the rest. Its compact explanation is useful, but several sentences compress geometric claims that require substantial background. For this format I would not require the supplement's proofs to be imported into the article. A slightly sharper distinction between explanatory sketches of supplied identities and deductions actually proved in the article would help a reader understand what has been checked where.

## Major comments

I have no blocking major objection within the stated scope. Two substantive boundaries should remain explicit in any revision:

1. **Keep the theorem's input dependence prominent.** The geometric identifications and validated native derivative enclosure do most of the difficult work. The current three-part input list and conditional theorem statement are valuable. Acceptance of this short comparison must not be represented as independent validation of the unseen supplement or software. If the intended journal treats those materials as part of the mathematical submission, their verification is a separate editorial obligation; it is not a reason to demand a different theorem from this article.

2. **Preserve the distinction between numerical agreement and arithmetic explanation.** The 10^8 height cutoff is a declared choice, the 13-adic prediction failed, and the power of two is not yet explained by integral cycle indices. These limitations are accurately stated. The corrected Tamagawa expression is an interpretation after the test, not independent confirmation of the registered prediction. No new arithmetic result is needed to publish the bounded comparison, but the conclusion should continue to stay within those limits.

## Minor comments and requested revisions

1. Add one concise sentence near Theorem 1 identifying precisely what this article proves from the supplied inputs: height-matrix assembly, period normalization, interval division, and bounded-rational uniqueness. This would reduce the chance that the word “certified” is read as a claim that every certification is reproduced in the seven-page article.

2. Give stable identifiers for the full potential balls and the native derivative certificate if the released supplement supports them. “The last table of Assembly” is understandable but vulnerable to later reorganization. This is a reference improvement, not a request to duplicate records or source code in the paper.

3. Briefly explain the symbol `H` and the factors in `H = 96 · 6^2 · 2048^3`, or explicitly label it as the imported degree-bound constant. The local-order argument is checkable once this bound is accepted, but its abrupt introduction makes the otherwise clear argument harder to follow.

4. In Section 4, make explicit that the even functional equation belongs to the completed function. The text already says this, but a reader moving quickly from the theorem's order statement could benefit from a short reminder that the ordinary L-function need not itself be even about 2.

5. The high-precision agreement statement is carefully qualified as using an independent numerical derivative rather than the certified derivative. Retain that qualification immediately beside the claimed digits. Calling it “numerical agreement” consistently would avoid any suggestion that the theorem certifies 38 relative decimal places.

## Recommendation and rationale

**Minor revision.** The stated comparison is mathematically coherent under its declared geometric, numerical, and analytic inputs. The central interval arithmetic, rational separation, normalization factors, conditional order-of-vanishing statement, and reported square-class failure withstand the checks possible from the PDF. The article communicates an interesting absolute-height computation and is unusually explicit about the limits of the numerical conclusion.

The suggested changes concern reference stability and the visibility of the input boundary. I do not request a proof of exact equality, proof of central vanishing, a successful square-class prediction, or a complete integral-index calculation as conditions for publication of this short comparison. Those would be different and substantially stronger projects. My recommendation also does not certify materials I was instructed not to read.
