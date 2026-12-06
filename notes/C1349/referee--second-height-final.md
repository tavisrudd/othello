# Independent referee report: the second-fibre height comparison

**Manuscript:** *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 125-page PDF.

**Version reviewed:** SHA256 `6cdb6cfc9fe108ba3bcce8f8156f041846068d5a6b409ccd1a9c4c1c7477b7ff`.

**Scope:** A fresh, independent PDF-only assessment focused on Proposition 9.4, printed pages 116–121, including its normalization, hypotheses, computed inputs and deductions. I followed the relevant dependencies in Sections 2, 4, 5, 6 and 7 and the preceding propositions of Section 9. I did not consult the supplement, implementation, earlier reports, project notes or external references. The arithmetic checks below were performed independently from numbers and formulas printed in the PDF. This is a targeted referee report, not a claim to have independently reproved every result in the 125-page manuscript.

## Overall assessment and recommendation

Proposition 9.4 supplies a substantial second example: an absolute height pairing for two specified Fano cycles, a nonzero determinant, a primitive period, and an enclosure of the ordinary second derivative of the symmetric-fifth L-function. The presentation appropriately leaves exact central vanishing, the exact Selmer dimension, rationality of the quotient, and its rational identification open.

I found no demonstrable mathematical contradiction or missing normalization factor in the proposition. The displayed local coefficients, determinant, period, derivative enclosure and quotient are mutually consistent. The proof addresses the principal conceptual danger in transporting a relative local calculation: the absolute scalar at the multiplicative place. It does not merely reuse a tropical wall count and assume its constant is zero.

My recommendation is **favorable, with minor expository revisions and a separate computational verification before unconditional acceptance of the numerical theorem**. The latter qualification is a limitation of this PDF-only assignment. It is not evidence that the certificates fail, and it should not be converted into a demand that every finite computation be printed in the article. I would not recommend rejection or a mathematical major revision on the basis of the material checked here. Equally, this report alone cannot certify the unexecuted numerical and finite-field computations.

## 1. Mathematical content and hypotheses

The definition at the start of Section 9 resolves the apparent half-trace/full-trace ambiguity. Since the signed projector satisfies Pi composed with inversion equals minus Pi, projecting the half-traces of the odd differences gives the full projected traces used in Proposition 9.4. This matters quadratically for the height matrix and quartically for its determinant. I found no extra factor of two in passing to the proposition.

The analytic part is explicitly stated with the local inputs of Proposition 9.2. These include the conductor, root number, gamma shifts and bad Euler factors. Automorphy is invoked for analytic continuation and the functional equation; the conductor and local factors are supplied by a named PARI/GP version. These are different kinds of input, and the conditional wording should be retained.

The statement does not assert that a small enclosure of the central value proves vanishing. Its final assertion, “If L(3) = 0, its order at three is exactly two,” follows from evenness of the completed function, its nonzero gamma factor at the center, and the strictly positive enclosure of L''(3). It does not require exact vanishing to compute the ordinary second derivative: the scalar correction involving L(3) is included.

The square-class paragraph is separately conditional on realization, rank, finite-index and finiteness hypotheses and on the leading-term conjecture. Proposition 9.1 establishes two independent classes, not exact rank two. The manuscript preserves this distinction. Likewise, a nondegenerate height on their span does not establish saturation or the size of a Bloch–Kato group.

## 2. Absolute normalization and the finite places

### Height denominator and reciprocal norm

Proposition 2.1 uses the absolute pairing, probability Haar measure, and the denominator 2|G| = 7680. The proof reduces the two projectors to one by self-adjointness and idempotence and accounts for symmetrization separately. Consequently, a local mean valuation contributes its mean order times log(p)/7680. This matches Proposition 9.4.

The reciprocal factor 243 is the degree of the fifth power of the three-isogeny. The discussion following Proposition 5.26 explicitly permits rational tensor frames, with orders obtained by clearing the tensor power and dividing back. The norm multiplies the mean by the full degree, including when the special-fibre isogeny is inseparable. The same convention is used for the reciprocal real height. I found no justified basis for replacing 243 by 3, 9 or its square.

### Additive places

Direct substitution gives z = 261 and w = 81/29. The valuations required by the dyadic and ternary comparisons check as follows:

| Place | Argument | v(t) | v(t + 27) | v(t + 243) | v(j(t)) |
| --- | --- | ---: | ---: | ---: | ---: |
| 2 | z | 0 | 5 | 3 | 14 |
| 2 | w | 0 | 5 | 3 | 14 |
| 3 | z | 2 | 2 | 2 | 2 |
| 3 | w | 4 | 3 | 4 | 3 |

Here j(t) = (t + 27)(t + 243)^3/t^3. Thus the two dyadic arguments lie in the closed disk of Proposition 5.40, while both ternary arguments lie in the supersingular region used in Proposition 5.37.

The ternary direct orders are compatible with the earlier value v3(c) = 537477120 and the formula v3(c)v3(t)/3. Their conversions are exactly

- 358318080/7680 = 46656;
- 716636160/(243 · 7680) = 384.

The mixed vanishing argument needs more than a calculation at one parameter: it needs uniform support control throughout the valuation circles, including parameters depending on the independent probe variables. The proof expressly addresses this by using the finite lists over the constant residue field from Propositions 5.36 and 5.39. This is an essential feature of the argument. Once that support statement is granted, the rational norm has no zero or pole on the circle, its valuation is constant there, and deck reflection forces that constant to vanish. I found no new logical gap in that deduction.

### Eleven and the good places

The exceptional-sheet calculation is numerically consistent: (u^2 - 5)/11 = -1/4 and u reduces to 7 modulo 11. The norm relation gives

32 nu11(F0) = 2 · 17694720,

so nu11(F0) = 1105920 and its height coefficient is 144. This uses the primitive mixed frame, not the normalization in which every good-place contribution is assigned zero. A nonzero displayed contribution at the good prime eleven therefore is not a contradiction.

The good-place argument checks the marked sources as well as the target elliptic curve. Its treatment of five is useful: smoothness of the target alone would not justify the dimension-four support argument for the source images. The displayed binary discriminant and kernel-vector evaluations identify the relevant excluded primes. This closes an otherwise plausible omission at five.

### The split multiplicative place 29

This is the most delicate new local passage. The proof supplies a mixed-characteristic transfer argument for the geometric square count: node and smoothing tests, secant charts, characteristic generators, based offsets, saturated image degrees and wrap indices. The formal statement of Lemma 5.42 names an unramified extension of Z11, but the mechanism used in its proof depends on the stated logarithmic charts and node thicknesses, not specifically on eleven. Proposition 9.4 explains why the corresponding charts exist at 29. I therefore do not regard this use as an unsupported substitution of primes. A more general formulation of that lemma would make this point easier to audit.

The absolute constant is addressed independently of the relative wall mean. In particular, the relative reciprocal mean 253952/3 alone would not prove the coefficient in the theorem. The geometric slope and norm give

-7680 · 82080/243 = -7782400/3.

Subtracting the relative mean gives the identity order -2678784. Dividing the total mean by 7680 gives -3040/9, as stated. The computations also check the transport value w/(3u/z) = 162 and the tangent congruence 27d/96 = -4 modulo 29 when d = 18 modulo 29.

The finite matrix is therefore consistent with the stated normalization at every listed place. The high-dimensional finite-field tests underlying the transfer remain computational inputs that I have not replayed.

## 3. Independent checks of the real matrix, period and quotient

Using the three printed archimedean intervals, then adding the exact displayed finite terms with high-precision logarithms, gives approximately

| Entry | Global value |
| --- | ---: |
| HAA | -292588.569397103762449 |
| HAB | 185.852346932212515350 |
| HBB | -790.610008827592295660 |

The sign of the mixed global entry changes after adding 144 log(11); this is consistent with the use of the primitive mixed frame for the real computation.

Monotone interval arithmetic applied to those printed intervals gives determinant endpoints approximately

[231288910.339036595154535944,
 231288910.339036595154829695].

This interval is inside the proposition's displayed determinant interval. Thus the displayed precision of the final determinant is supported even by the shortened real intervals in the PDF; access to hidden additional digits is not needed for this consistency check. The positive determinant and negative first diagonal imply negative definiteness.

I independently solved the cubic and evaluated the printed arithmetic-geometric mean formula. The roots are approximately

58.88823160553064, -8.87393997026363, -50.01429163526701.

The resulting positive period magnitudes are

U = 0.3377678281654468450134902161...,
V = 0.3783833763788638958706102261....

The formula 8U^6 V^3/(2 pi)^3 gives

Omega = 0.00000259451517164063688053216533695...,

which lies in the stated interval. This independently verifies the numerical evaluation of the stated period formula, not the external determinant-line theorem cited to identify that formula. The factor eight also has a local explanation in the PDF: the binomial-coefficient determinant at indices 0, 2 and 4 is 8. The discriminant of the displayed short equation is 2^10 · 3^10 · 29^3, consistent with its asserted minimal differential convention; no integral minimalization can lower those discriminant valuations by twelve.

Dividing the stated derivative endpoints by twice the period and determinant intervals gives approximately

[0.0165996662656953503338682451,
 0.0166120275306880101874143591].

These endpoints round outward to the displayed quotient interval. Both suggested rationals, 289/17400 and 405/29^3, lie strictly inside it. Their square classes are respectively 6 · 29 and 5 · 29. The interval cannot identify either one uniquely, as the text correctly says.

These independent high-precision calculations are consistency checks, not replacements for the authors' certified outward-rounding implementation.

## 4. The derivative enclosure

The de-completion identity on page 120 is consistent with differentiation of the even completed function. Writing b = (log g)'(3), evenness gives L'(3) = -bL(3), and hence

L''(3) = 4S2/gamma(3) + (b^2 - b')L(3).

The sign of the scalar correction is correct. From the stated conductor and gamma shifts I obtain b approximately 15.4043474494 and b' = pi^2/2 - 9/4 approximately 2.6848022005. Thus the claimed crude bound of 250 for the absolute scalar multiplier is safe, as is the resulting bound below 1.07 × 10^-7 when multiplied by the central-value enclosure.

The stated finite-sum interval has radius 8.37672 × 10^-9. Adding the stated tail bound 0.007417771492 gives

[19.92234134902357, 19.93717690876101],

which is contained in the proposition's slightly wider interval. There is no omitted scalar correction visible in the displayed bookkeeping.

The positive inverse Mellin density provides the stated moment majorant, and the coefficient estimate by n^(5/2)d6(n) is compatible with the six good reciprocal roots and the listed bad factors. The paper describes the cutoff, logarithmic moments, shift search and absolute de-completion weights. What I cannot check from the PDF is that the actual evaluated finite sum and optimized tail bounds have the claimed endpoints. Neither agreement of two evaluations nor a quoted binary certificate would by itself establish that; the advertised evaluator and its bounds must be inspected or replayed.

## 5. Computational inputs and the limits of this review

I independently verified the small finite-field facts that can be checked directly from the printed curve: the elliptic point counts at 167 and 223 are 168 and 231; at eleven the count is 12, and the determinant of 1 minus Frobenius on the indicated twisted symmetric fifth power is 6 modulo seven. At 29 the point count of the singular cubic gives split multiplicative trace +1. I did not independently derive the Fano graph rows.

The following materially affect Proposition 9.4 but cannot be accepted as independently verified merely from this report:

1. The exact source identification and its computational isolation in Section 5, including the earlier type-II exponent and compact-cup certificates.
2. The 29-adic node, Jacobian minor, secant, corner and wrap witnesses referred to on pages 118–119.
3. The initial real states, continuation enclosures and rounding control for each of the two contours.
4. The asserted symmetric-fifth conductor exponents and local data supplied by PARI/GP.
5. The central-value and derivative evaluations, including the large coefficient ranges, kernel enclosures and optimized tail bound.

These are identifiable, bounded verification tasks, not unspecified appeals to computation. The final replay table usefully distinguishes compact checks, native tests and fresh transport. Before final acceptance, a computational referee should establish which commands recompute the mathematical quantities and which only validate stored endpoints, fingerprints or margins. The manuscript itself already notes that the derivative checker is narrower than the full evaluation.

## 6. Essential and optional corrections

### Essential mathematical corrections

**None identified in the portion assessed.** In particular, I do not find grounds to demand a different finite matrix, a replacement of the reciprocal degree 243, removal of the period factor eight, or an extra hypothesis of central vanishing for the ordinary derivative enclosure.

An unconditional editorial acceptance of the certified numerical conclusions should nevertheless await the independent computational verification described above. This is a remaining verification requirement, not a demonstrated defect in the proof. No claim that the supplements were replayed should be inferred from this PDF-only report.

### Optional improvements

1. Label Proposition 9.4 explicitly “computer-assisted,” as is already done for Theorem 1.1, and give a one-sentence list of its three classes of computed input: finite specialization, real transport and analytic evaluation.
2. State the prime-independent version of Lemma 5.42, or add a short sentence recording precisely why its proof applies over the unramified coefficient trait at 29.
3. Clarify “both direct parameters remain transcendental modulo 29” on page 119 to mean at the generic arithmetic component, before restriction to the section s^2 = 9 · 29. Taken as a statement about the final arithmetic section, the sentence would be misleading.
4. Add the short table of global matrix entries, or one equivalent line, so that the negative-definiteness assertion and the distinction between primitive real and global mixed entries are immediately visible.
5. Explicitly call L''(3)/2 a quadratic Taylor coefficient whose identification as the leading coefficient remains conditional on central vanishing. The present statement is logically careful already; this would help readers of the numerical comparison alone.
6. Separate the fresh derivative-evaluation command from the compact certificate checker in the replay table, including its expected resource scale. This would make the outstanding computational audit easier to assign without changing the mathematical argument.

The second-fibre result is a valuable addition. Its strength is an independently normalized numerical comparison with explicit unresolved arithmetic questions, not a claimed proof of rationality or of the leading-term conjecture. Subject to verification of the named computations, the proposition appears suitable for publication after the modest clarifications above.
