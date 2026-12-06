# Independent referee report

**Manuscript:** *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, Tavis Rudd, December 2026 draft, 124 pages.

**Artifact reviewed:** `/home/tavis/src/othello/papers/sym5-fano-heights/sym5_fano_heights.pdf`.

**PDF SHA-256:** `46429fedadbf13bc3ebd04bc26d660a53d54b8740439336fcf230eb55915b9de`.

**Scope:** Fresh PDF-only review of the entire manuscript, with particular attention to Proposition 9.4 and its dependencies. I extracted text from this PDF, inspected the rendered pages 120–121, and independently checked calculations using formulas and numerical inputs printed in the PDF. I did not read manuscript source, earlier reports, project notes, supplemental files, or external references. Consequently, citations are assessed for their stated role rather than independently verified, and the large computer-assisted calculations are not certified by this report.

## Recommendation

**Minor revision on the mathematical exposition and presentation, with acceptance conditional on a separate successful review of the computational supplement.** I found no specific mathematical obstruction to Proposition 9.4 or its conditional square-class conclusion. Its finite contributions, period convention, determinant assembly, de-completion identity, quotient interval, and two rational examples are internally consistent. The main first-fibre comparison likewise passes the explicit arithmetic checks available in the paper.

This is not an unconditional endorsement of all computer-assisted theorems. The exhaustive wall counts, interval continuation, coefficient generation, and binary derivative certificate require the supplemental computations. That is a reproduction requirement, not evidence of a mathematical gap. The paper generally distinguishes these computations from the geometric statements that identify their inputs, and it appropriately does not claim that a narrow real interval proves rationality or an exact leading-term identity.

## Summary and significance

The paper computes the finite part of the absolute height matrix of two explicitly constructed Fano cycles in the symmetric-fifth summand of the fifth power of the elliptic curve 176c2. It then identifies and continues their normal functions, including arithmetic frame corrections, to obtain the global height determinant. An independently evaluated uncompleted central second derivative and primitive period give a quotient extraordinarily close to the proposed rational number. The manuscript separately analyzes integral realizations, saturation, dual lattices, torsion, and local factors, recording the remaining arithmetic unknowns rather than identifying a numerical coincidence with a theorem.

The additional fibre at `u = 3/2` is useful substantive evidence. It requires a different finite matrix, a positive-discriminant period convention, and a derivative computation for a much larger conductor. Its current analytic interval is deliberately broad enough to contain more than one rational number of the predicted square class. It therefore tests normalization and compatibility without pretending to identify an exact rational value.

The strength of the work is the detailed treatment of multiplicities and normalizations: full versus single marked traces, the signed projector, the 32 abscissa sheets, one-way isogeny norms, probability Haar measure, primitive eigencycles, and the distinction between completed and uncompleted derivatives. These are precisely the places where an otherwise impressive numerical comparison could acquire a spurious rational factor. The proposed novelty is potentially substantial, although the literature-priority statements cannot be independently assessed under this review's restriction against external reading.

## Proof audit

### Finite matrix and principal functions

Proposition 2.1 makes the sign and factor `1/(2N) = 1/7680` traceable to the primitive height convention, projector adjunction, and inversion symmetrization. Lemma 2.4 supplies an actual integrality argument for the dyadic valuation; this is more than an assertion that a convenient scaling exists. The normalization in equation (4) consequently fixes the finite scalar ambiguity.

The local-degree lemma counts scheme-theoretic degrees, including inseparable reductions. Its application to the formal tubes explains why the maximal-dimensional squares exhaust the contributions and why lower-dimensional strata do not contribute to a generic wall. The distinction between the lattice index of a sheet and the number of its wraps is maintained in the three-division calculation. Proposition 2.8 still depends on large finite enumerations, but its conversion from the printed table to the local height is independently checkable and correct.

### Source and transport comparisons

Section 5 contains the essential proof infrastructure, not merely a numerical continuation recipe. Proposition 5.1 identifies the branch derivatives of the geometric source. Comparison 1 supplies a degree bound and an integral coefficient lattice before using numerical coefficient isolation. Section 5.2 establishes existence of an exact monodromy-compatible geometric source before applying the interval linear solve. Thus the tiny residual of the fixed-source solve is correctly treated as a check rather than as a proof of an exact relation.

For the mixed entry, Propositions 5.2–5.12 connect the ordinary classes, compact lifts, actual horizontal intersections, and the exceptional order. The boundary arguments and the explicit common model are necessary: equality of an ordinary cohomology class by itself would not justify the compact cup or rule out a boundary correction. Propositions 5.15–5.23 then identify the primitive rational function, its complex potential, and its arithmetic scalar. In particular, curvature equality alone is not used to fix the height; single-valuedness, sublogarithmic boundary growth, and the CM anchor also enter.

For the diagonals, Proposition 5.33 uses the equality of the two remaining logarithmic coefficients and their zero total on the compact parameter line to fix the absolute slope at infinity. The finite-order-zero normalization and chordal anchor are both used. The dyadic and ternary sections address support uniformly on families of traits, including the anchor specializations. This is the relevant distinction between a calculation at one smooth parameter and a comparison that transports a rational frame across an arithmetic surface.

I did not find a circular use of the desired regulator in the source isolation or frame corrections. The large exact and interval inputs in these arguments remain subject to computational replay and verification of the cited external theorems. Section 3 is expressly an unfinished independent diagonal route and does not enter the proof of Proposition 5.44; its fitted theta coefficients and unevaluated elliptic correction must not be counted as an independent verification of that proposition.

### Analytic and arithmetic comparison at the first fibre

Section 6 keeps the quadratic Taylor coefficient, ordinary second derivative, period, and completed coefficient distinct. The displayed de-completion formula includes the central-value term. Its sharper enclosure uses the imported central vanishing theorem explicitly. The error decomposition gives a meaningful specification of what the analytic replay must establish.

Section 7 distinguishes the integral primal and dual lattices. The five-primary index is detected independently of the proposed leading-term equality. The argument for square order at five uses both finiteness and the induced isomorphism of the two finite quotients; the paper does not simply apply alternating duality to a non-unimodular lattice. Proposition 7.9 appropriately retains realization, finite-index, and finiteness hypotheses and leaves the dyadic volume and remaining arithmetic data undetermined.

The original recognition list in Section 8 is not silently replaced by the refined list after the index at five is known. The paper explicitly explains why the old height-1000 hit corresponds to minimum height 2025 in the refined list. This is an important and correct limitation of the recognition exercise.

### Proposition 9.4: finite heights

The local matrix is stated in the continued family frames, so its nonzero mixed contribution at the good elliptic prime 11 is not inconsistent with the finite normalization used at the first fibre. The height includes the logarithm of the scalar relating those frames.

At two, `v₂(z + 27) = v₂(w + 27) = 5`, so the closed-disk argument applies to both diagonal terms. At three, the valuations 2 and 4 give the displayed direct orders; the reciprocal order must then be divided by 243. The mixed argument on whole valuation circles explains why deck norm one forces zero after establishing uniform support avoidance. It is not merely an application of deck symmetry at one parameter.

At 11, the parameter lies on the smooth positive exceptional sheet. The compact-cup order gives the mixed coefficient 144. At 29, the proof supplies the extra node and component tests needed to use the geometric wall pattern on a new arithmetic trait. The resulting relative reciprocal mean does not determine the absolute mean by itself; the proof separately uses identity-torus avoidance and the known geometric slope of the direct frame at infinity. This produces `-82080/243 = -3040/9` in height units. Adding the earlier positive finite correction again would be a mistake, and the manuscript does not do so.

The smoothness discussion at the other primes includes five, and the paper gives algebraic tests rather than omitting this small prime. The modular minors, full corner list, and source-map evaluations at 29 are substantial supplemental inputs that I have not regenerated.

### Proposition 9.4: real heights, period, and derivative

The real continuation is tied to the absolute Haar comparisons of Propositions 5.19 and 5.33. The two contours supply useful checks, but interval enclosures along each contour, rather than their numerical agreement alone, are what justify the result. The displayed entry intervals suffice to verify negative definiteness and the stated determinant interval after finite addition.

The cubic has three real roots. The rectangular primitive period basis therefore differs from the tilted basis at 176c2. The factor 8 in `Ω = 8U⁶V³/(2π)³` is explicitly accounted for by the Betti determinant. Reusing the first-fibre period expression without this factor would change the quotient substantially. My independent evaluation confirms the printed period.

For the derivative, write `b = (log g)'(3)` and `b' = (log g)''(3)`. Evenness gives the correct identity

`L''(3) = 4S₂/γ(3) + (b² - b')L(3)`.

The scalar correction is necessary because exact central vanishing at this fibre remains open. The PDF retains it, estimates its possible size, and says that the derivative calculation carries both moments. This avoids assuming the rank conjecture to calculate the quantity intended to test it. The positive lower endpoint proves exact order two **if** `L(3) = 0`; positivity of the second derivative alone does not prove central vanishing, and the text correctly makes the assertion conditional.

### Conditional square-class shape

The proposed necessary shape

`q₃/₂ ∈ 29 · {1, 2, 3, 5, 6, 10, 15, 30} · (Q×)²`

is consistent with the stated conditional determinant-line comparison. The cycle index is squared; the primal-to-dual discrepancy is supported at two and five; alternating duality forces even valuations at the other coefficient primes; and the only remaining odd valuation outside two, three, and five is the split multiplicative diagonal contribution `29⁻³`. The first-fibre result `j₅ = 1` is not improperly transported to this fibre. The argument asserts a necessary square class, not a sufficient criterion or a rational recognition result.

The paragraph should retain its explicit dependence on the leading-term conjecture and the rank-two realization, finite-index, and finiteness hypotheses. Under those hypotheses the leading-term interpretation also supplies the central vanishing that remains unproved by the numerical enclosure. The current numerical quotient is an ordinary-derivative quotient whether or not that vanishing is known.

## Independently checked calculations

These are checks from printed data, not replays of the archived certificates. High-precision decimal computations below were used as consistency checks; they do not replace outward-rounded certificates.

* The wall-table aggregate is `329121792`; division by `4·243` gives `1015808/3`, and the trace, norm, and height factors give `496/45`. The worked crossing has the stated solution, signed maximal minors `(0, -64, -32, 32, 32)`, and index 32.
* At 181, direct point counting gives 195 points on the printed root curve. The four printed `Q → 2Q → [39](2Q)` rows agree with the elliptic group law; `H` has order five. These checks validate the displayed residue arithmetic, not the entire equivariant localization construction.
* Direct point counts on the second-fibre curve give 168 at 167 and 231 at 223, as in Proposition 9.1.
* Enumerating the stated original recognition filters gives respectively `(29,13)`, `(147,29)`, and `(1591,491)` for reduced fractions and octave centers at heights 10, 100, and 1000.
* The second-fibre Weierstrass discriminant is `2¹⁰·3¹⁰·29³`. The supplied symmetric-fifth conductor factors as `2¹⁸·3¹⁰·29⁵`. The latter factorization is not an independent conductor computation.
* For the second-fibre period, I obtain `U = 0.33776782816544684501349…`, `V = 0.37838337637886389587061…`, and `10⁶Ω = 2.594515171640636880532165…`, inside the printed enclosure.
* Adding finite contributions to the displayed archimedean intervals gives approximately `HAA = -292588.569397103762449`, `HAB = 185.852346932212515350`, and `HBB = -790.610008827592295660`. The determinant at the displayed lower entry endpoints is `231288910.339036595154829695…`. The entry widths allow determinant variation below `2.938·10⁻¹³`, consistent with the stated enclosing interval and negative definiteness.
* Dividing the derivative endpoints by the printed period and determinant gives `0.0165996662656953503339…` and `0.0166120275306880101873…`, agreeing with the outward quotient endpoints.
* The gamma formulas give `b = 15.4043474494…`, `b' = 2.6848022005…`, and `b²-b' = 234.6091181417…`; the bound by 250 is valid.
* Adding the displayed tail to the displayed finite-sum interval gives endpoints slightly inside the final derivative enclosure, with about `5.52·10⁻¹²` extra margin on each side.
* Both candidate fractions lie inside the quotient interval. Their square classes are exact: `289/17400 = (6·29)(17/1740)²` and `405/29³ = (5·29)(9/841)²`.
* The first-fibre determinant divided by `2¹³·11³` begins `11.77800487273092113792998774925051413663015696725057…`, consistent with both analytic enclosures.

## Essential corrections before publication

1. **Repair the literal replay commands on pages 120–121.** The rendered PDF has `bashreplay.sh--check`, `bashreplay.sh--native`, `bashreplay.sh--transport`, and `bash../family-central/replay.sh`. These are visible typesetting defects, not extraction artifacts. Print runnable commands with spaces, preferably in separate code displays, and make the working directory explicit. The same correction should be made wherever this macro or formatting pattern occurs.

2. **Correct the exceptional-cup reference on page 117.** The value `17694720` is attributed to “Proposition 5.16 and its exceptional cup calculation.” The compact-cup calculation is Proposition 5.12; Proposition 5.16 concerns prime support and content tests. Cite the actual calculation and any separate specialization statement needed there.

3. **Make the derivative certificate's proof and reproduction entry points unambiguous.** Reference [11] is described as a computational report without an author or an unambiguous locator for its mathematical text. Give the report's exact location within the identified archive, in addition to the binary certificate. In the page-120 description, explicitly identify whether the finite-sum interval already includes the truncated central-value correction and whether `0.007417771492` bounds the full de-completed tail. The present phrase “carries both moments” strongly suggests this and the numerical endpoints are consistent with it, but a reader should not have to infer the accounting. Also print the contour parameter or tail-bound parameters that produce this number, or point to an exact named report statement containing them. This is a documentation and reproducibility correction; I have not identified an erroneous derivative formula or an insufficient numerical bound.

4. **Complete computational verification before accepting the certified numerical conclusions.** In particular, verify the archival manifest, regenerate or independently audit the marked inputs used at 29, replay the two real continuations with their interval error propagation, and inspect the full derivative evaluation and its error bounds rather than only checking stored endpoints. The PDF expressly distinguishes these levels of checking. A successful compact checker alone cannot establish every geometric identification or every numerical enclosure.

## Optional improvements

* Give the global second-fibre matrix to a few decimal places next to the determinant. The reversal of sign in the mixed entry after the good-prime frame correction is informative and currently requires the reader to perform the addition.
* Put a small dependency table at Proposition 9.4 separating geometric height inputs, finite witness computations, period normalization, imported local analytic data, and the derivative certificate. The analogous tables earlier in the paper are helpful.
* State explicitly that the derivative-tail uncertainty dominates the second-fibre quotient interval. The height and period already have far more precision than needed for this comparison; further rational recognition requires a stronger analytic enclosure and ultimately arithmetic information.
* Replace the malformed prose citation “Proposition The three rows” in Proposition 9.1 with a stable proposition number or the exact titled result in [47].
* Consider moving some of the long local-model and coefficient-bound arguments into clearly identified appendices while retaining their hypotheses and conclusions in Section 5. This is an organizational suggestion, not a request to remove the geometric arguments that make the computer-assisted claims meaningful.

## Final assessment

The new second-fibre comparison is mathematically coherent at the level accessible from the PDF. I found no missing factor of two, 243, or 8 in its finite heights, reciprocal normalization, or period; no omission of the central-value term in the ordinary derivative; and no unjustified identification of a rational number from the final interval. The requested changes concern executable documentation, precise attribution, and auditable error accounting. The remaining unverified claims are the declared large computational inputs and imported results, not a demonstrated contradiction or proof obstruction in the manuscript.
