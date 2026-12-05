# Independent referee report

**Recommendation: minor revision, with a separate computational verification before final acceptance.** My mathematical assessment is favorable. In particular, I find no counterexample to the full closed-disk dyadic argument in Propositions 5.38–5.40. The manuscript supplies the additional ingredients needed to pass from algebraic kernel calculations to the actual marked cycles on arbitrary traits, and it includes both anchor limits. This recommendation does not certify the large retained computations: those were outside this review's permitted evidence.

## Evidence and scope

The sole mathematical source examined was *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026, 112 pages. Its SHA-256 was independently confirmed as

`7c425b5f767392ec5cfe9f1f192189a398a08324ed3852c95810db5ec26bd000`.

I read the PDF through text extracted with the specified Poppler executable. I did not read earlier reports, source TeX, supplements, notes, correspondence, or outside references. In particular, none of the supplement's commands was replayed. References to their outputs below mean claims made in the PDF. I performed a few small exact calculations independently from displayed formulas; these are identified explicitly and should not be confused with regeneration of the paper's computations.

The principal focus was the universal quantifier in the dyadic support assertion, including the boundary and successive specialization at the two anchors. I also examined the surrounding source, frame, height, analytic, and arithmetic arguments sufficiently to assess what that assertion establishes and what it does not establish.

## Précis and significance

The paper concerns two explicitly constructed codimension-three homologically trivial cycles on the fifth power of the elliptic curve 176c2. It expresses their absolute height pairing through normalized principal divisors obtained from signed addition of two marked Fano surfaces. The finite matrix has just one nonzero entry, the second diagonal contribution `(496/45) log 11`; the dyadic contribution vanishes in all three entries.

For the archimedean calculation the author transports the two normal functions along a parameter line. This requires more than integrating a differential equation: the source must be identified with the geometric cycle, its normalization must be fixed, the continued potential must equal the relevant Haar mean, and the arithmetic scalar at the target must be determined. Much of Section 5 addresses precisely these identifications. The resulting absolute determinant is approximately `128422088.586074980635`. An independently enclosed analytic quantity is extremely close to this determinant times `1/(2^13 11^3)`.

Section 7 states an arithmetic criterion with named realization, rank, nondegeneracy, index, and finiteness hypotheses. It does not establish rationality of the measured real quotient or its exact equality with the recognized rational number. Section 3 provides a possible independent source-Jacobian route whose remaining numerical identifications are expressly unfinished; it is not used as a completed second verification of the transport.

If the imported inputs and computational certificates are correct, this is a substantial explicit height calculation. The combination of actual algebraic cycles, a rank-two determinant, finite-place geometry, and a carefully qualified leading-term comparison is potentially important. I cannot independently substantiate the historical priority claims from the permitted material. The mathematics is significant without those claims.

## Correctness of the closed dyadic disk argument

### 1. A common good family, including the anchors

Lemma 5.38 works with `T=(z+27)/16`, on a finite normalization of `Spec Z_2[T,1/z]`. This is the appropriate closed disk: it includes `v_2(z+27)=4`, not just a strict neighborhood of one target. At a point of its special fiber, `z` is a unit.

The good equation is not merely asserted from integrality of the invariant. Starting from the short equation and adjoining the indicated roots, the proof uses

- `a^3 = j/(-48)^3`;
- `h^4 = -(1+64a^3)/27`;
- `z+3 = 8(2T-3)` and `z+243 = 8(2T+27)`.

For both elliptic curves these give `a^3` in `2 Z_2[T,1/z]`, and consequently `a/pi` integral for `pi^3=2`. The equation `Y^2+hY=X^3+aX` has discriminant one and reduction `Y^2+Y=X^3`. I checked these valuation implications. The proof correctly treats the normalized coefficients as functions on the finite normal cover; it does not attempt to use the singular short coordinate change as an invertible change on an anchor divisor. This distinction matters at `z=5` and `z=-27`, where the scaling variable vanishes.

Thus I see no missing boundary case in the good-model construction. The cover may be singular, but subsequent arguments explicitly use normality or a trait rather than silently assuming that it is a regular surface.

### 2. The nonreduced two-torsion and the three-line

A test on characteristic-two geometric points would be inadequate, since those points cannot distinguish the two-primary kernels. The PDF instead works with the full finite flat algebra, whose closed algebra is `k[t]/(t^4)`. The powers `1,t,t^2,t^3`, the nonzero-root cubic, and interpolation in the scaled roots are essential here.

The divisibility estimates for the interpolating rotation are sufficient to identify its reduction as an endomorphism of that algebra:

`p_1-zeta in (pi^5)`, `p_2 in (pi^4)`, `p_3 in (pi^3)`.

The group-law identities are then extended by flatness. This is a scheme-theoretic argument, not an inference from the reduced points. The correction coefficient in the scaled cubic remains divisible by `pi^5` on the boundary, so the same argument covers the full disk.

For the axis three-line the displayed sixth-power identity becomes `16 T^4/z^3`. Its positive dyadic valuation forces normalized abscissa zero on reduction. Since three-torsion is étale here, the three closed points identify the line `E_0[1-zeta]`. This also works at the chordal center; cancellation of the factors from the singular short equation is already built into the identity.

As small independent algebra checks, I reconstructed the displayed matrix from its exponent array and verified over the Eisenstein integers that `B^dagger B=6I-11^t`, and that its sixth column is the negative sum of its first five. I also checked the displayed residual polynomial tests: the root three-division quartic at 37 has the single root 9, while the cubic tests at 13 and 5 have no roots. These checks support parts of the generic-kernel identification. They do not replace the module classification, finite flat extension, or specialization arguments.

### 3. The quotient is the actual Jacobian, and the maps are the actual stars

The proof uses the generic kernel identification of Lemma 5.22 before constructing its flat extension. The two-primary rotation summand and the four sum-zero copies of the three-line have the required lengths. Their quotient therefore extends the actual generic axis presentation, rather than merely producing a polarized product with the right degree.

The extension of the polarization over the potentially singular normal cover receives a separate argument in Proposition 5.39: first descend the integral map `H`, then extend its generic lift through the finite dual isogeny by the finite-graph/normality argument. Fiberwise ampleness and degree give a principal polarization. This addresses a genuine issue that a bare appeal to extension over a regular base would not address.

The identity `d p=[6]` shows that the closed star remains an isogeny even in characteristic two. The proof retains inseparable degree. The root rows are obtained through the finite degree-three map and are uniquely determined once their transported rows are fixed. Thus the finite list concerns the actual root and transported stars, not arbitrary homomorphisms between isogenous products.

### 4. Translation control is supplied separately

The linear action alone would not give a finite list of translated surface supports. Proposition 5.39 does not make that inference. It calculates the two raw points at the based line and then uses the edge relations.

For a smooth generic point of the disk, write `q=v(z+27)` and `e=v(z-5)`. Both are at least four. The identities for the two short ordinates show that each has valuation nine: the terms of order seven inside the parentheses cannot cancel against the remaining terms, whose orders are at least eight. Also `v(s-3)=v(s+3)=1` follows from their product and difference. On the displayed good root model an affine integral point would require ordinate valuation at least

`v(Delta_R)/4-1 = 2+3e/2+q/2 >= 10`.

Both raw points therefore specialize to the origin. This reasoning applies to both signs of the marking. Ordered differences, the two-torsion triangle constants, and the finite star then bound the actual based orbit translations by the inverse image of `C[2]^5`. Nonreduced structure does not create an infinite set of geometric translation points.

The finite-graph argument extending these sections near a center is relevant: it prevents a new translation from appearing when one approaches that center along a different trait. I find this part of the proof coherent.

### 5. Effective cycles, arbitrary traits, and both anchor limits

The minimal class gives degree one onto every coordinate pair of the polarized product. Lemma 5.27 then has considerable force. Positivity ensures that every effective surface component dominates some pair; degree one forces both its multiplicity and its degree onto that pair to be one. The inverse rational map from the abelian surface extends, identifying the component as a translated subgroup graph. The other pair degrees bound each graph entry to zero or an elliptic automorphism. The finite affine group, transitive on pairs, relates all components to a component through zero.

This is a valid way to get a finite list, including in positive characteristic. It uses effectivity and every coordinate-pair degree; merely knowing a total degree would not suffice. Proper star pushforward then carries the full degree of each restricted map and adds coincident images. I found no step that silently replaces a proper image cycle by its reduced support for purposes of multiplicity.

The anchor argument is also more than a separate calculation at two isolated characteristic-zero parameters. The generic Chow point is considered over the normal surface cover. Each closed point of a possible graph fiber is tested by a dominating DVR with smooth generic parameter. The finite list forces that fiber to be finite; properness and normality then extend the Chow map. Its values on the horizontal anchor divisors are identified with the previously established good-cover cycles by uniqueness of specialization. Their subsequent dyadic limits are therefore governed by the same list.

This supplies the required link between arbitrary disk traits and successive specialization at both anchors. I did not find a circular use of the desired dyadic Gauss order in this argument. Its inputs are the polarized quotient, bounded translations, minimal class, and characteristic-zero anchor identifications.

### 6. The common probe and field norm

Proposition 5.40 needs a probe that remains valid when a parameter is itself algebraic over the probe field. The fixed finite supports over the algebraic constant residue field are what make this possible. Five independent residual abscissae avoid their abscissa images even in that situation. Independence merely over a separately chosen parameter residue field would not establish the assertion as written.

The field norm is taken after substituting `x_j=U xi_j` in the coordinate-inversion norm. The resulting rational function on the parameter line has no zero or pole anywhere over the closed disk, including the branch values and anchors. At the chordal anchor its value is one. Factoring that rational function over an algebraic closure proves that its valuation is constant on the disk, since every root and pole lies outside it. This is a sound closed-disk argument; equality of values at the two targets alone would not be one.

To extract an order on a specified trait the proof introduces fresh independent residual variables. Every conjugate evaluation then represents the good Gauss point, and the norm multiplies the original order by `32n`, with ramification multiplicities included. I see no missing norm factor. Both target parameters lie on the boundary: I independently checked `v_2(-11+27)=v_2(-729/11+27)=4`. Their inclusion therefore genuinely uses the closed-disk theorem.

The conclusion is the vanishing of the diagonal frame orders and the two dyadic target scalar orders. The mixed dyadic scalar uses the different strict-disk/common-boundary argument in Lemma 5.22; the finite target height at two already has its own normalization argument in Lemma 2.4. These are related but distinct assertions.

## The rest of the height argument

The paper gives an intelligible dependency chain for the numerical height assertion. The two local branch derivatives and the filtered source lattice constrain the forcing polynomial. The period fit is used only after a geometric existence argument for the monodromy equations. The PDF expressly notes that a small residual alone would not establish exact compatibility. This is an important distinction and is maintained in the proof.

For the mixed height, curvature, additive periods, boundary growth, and an anchor value are all needed. Propositions 5.15 and 5.19 and Lemmas 5.17–5.18 address these separately. The diagonal comparison likewise determines an absolute normalization rather than only a potential difference. The arithmetic corrections are then obtained through the finite-place comparisons. The dyadic theorem supplies an essential part of that last step; it does not independently prove the source identification or complex transport.

The wall-counting argument retains four ordered marking pairs, coordinate-inversion norm factors, the symmetrization, and fixed-radius degrees. I independently checked the scalar conversion `253952/(3*7680)=496/45`. I also checked the displayed arithmetic conversions `32*3840*144=17694720`, its division by 16, the ternary reciprocal exponent `2*537477120/243=4423680`, and the eleven-adic reciprocal exponent `-7680*(82080/243+496/45)=-2678784`. These are consistency checks on normalization, not a recount of the walls or a computation of the compact cup.

The enormous coefficient bounds and integer-lattice exclusions are legitimate kinds of ingredients for exact recognition, but their concrete numerical certificates have not been checked here. The PDF states how they enter. I cannot independently attest to the listed 133-digit cusp comparison, the separation certificate, the large smoothness ranks, the wall table, or the final continuation balls. The same limitation applies to the analytic quadrature output. The analytic error analysis describes distinct truncation, quadrature, grid-tail, and binning errors; it is not presented as a comparison of two numerical answers alone.

Section 3 is appropriately explicit about its unfinished fitted-theta identification and elliptic correction. Those pilot integrations do not supply an independent certified height determinant. Likewise the uncertified central-value estimates for the other fibers in Section 9 support numerical consistency only.

## Exact scope of the arithmetic conclusions

The principal arithmetic identity is conditional:

`q I^2 = (810/1331) 2^k2 J s`.

The hypotheses in Proposition 7.3 include rational motivic and realization identifications, a rank-two basis, height nondegeneracy, and finite global index and group-order products. The numerical height and analytic enclosures cannot discharge those hypotheses.

The separate saturation result gives `I=180N` under its stated assumptions. If one additionally assumes exact `q=q0`, substitution gives

`N^2/s = 2^(10+k2+j2) 5^(j5-1)`.

I checked the constant in this simplification: `810*2^13/180^2=2^10/5`. Thus the cancellation of the eleven factor and absorption of the three-primary factor are arithmetically consistent. A square five-primary group would force the indicated parity of `j5`, and the bound `0<=j5<=2` then forces `j5=1`. This remains conditional on exact equality and the leading-term formula. The paper does not compute the absolute dyadic volume or all the remaining global data.

The bounded search in Section 8 makes no denominator bound for the actual real ratio. Its coverage model is a model for accidental numerical coverage, not a probability that the leading-term conjecture is true. The statements leaving rationality and exact equality open are necessary and should remain prominent.

## Major issues and minor revisions

**No major mathematical error is established by this review.** In particular, I cannot support a rejection based on a missing dyadic boundary, a reduced-points treatment of two-torsion, uncontrolled base translations, reduced-image multiplicities, or failure to connect the anchors to the trait argument. The PDF contains substantive arguments for all of those points.

There are nevertheless publication matters to resolve:

1. **Computational verification must be assessed separately.** A journal should obtain a technical check of the supplied certificates and regeneration paths before describing the numerical bounds as independently verified. The PDF-only review performed here does not supply that check. The paper itself usefully distinguishes replay, regeneration, and shared geometric inputs in Table 3. A successful replay would still not prove the uniform support statements; those require the geometric reasoning discussed above.

2. **Clarify the logical status in the introduction.** The introduction calls the comparison conditional on the geometric identifications of Section 5, while the status table and the body mark those identifications as proved. Once the exact dependence on imported theorems and computer-assisted steps is stated, distinguish a theorem proved using those inputs from the genuinely open realization and arithmetic hypotheses of Proposition 7.3. The current wording can make an editorial dependency sound like an additional unproved geometric assumption.

3. **Make the closed-disk proof easier to audit.** A compact dependency summary adjacent to Proposition 5.39 should list: actual generic kernel; finite flat extension; polarization and star extension; based translation bound; minimal-class graph lemma; Chow extension at anchors; and finally the independent probe/norm. The material is present, but some indispensable inputs are separated by many pages. This is an organizational request, not a demand to replace the proof with finite tests.

Minor revisions:

- Specify consistently whether a finite list is defined over `F_2`, over a finite extension, or over its algebraic closure. The proofs use the algebraic constant residue field, which is sufficient; readers should not mistake this for rationality of every listed graph over the prime field.
- At the norm extraction in Proposition 5.40, add one explicit sentence stating the normalized valuation formula for the field norm, including ramified branches. The factor `32n` is reasonable as written but deserves a visibly stated convention.
- Keep the ordinary rational frame `F_A` and the rational-tensor reciprocal frame distinct whenever valuations or scalar rationality are invoked. Proposition 5.24 makes the distinction, but later shorthand can obscure it.
- State the precise interval used in each recognition claim and consistently distinguish it from shortened decimal entries. Proposition 5.44 already warns that the determinant uses unrounded balls; that is the right convention.
- Reduce repeated status and dependency prose, especially in Section 5, while retaining the actual trait arguments. The length is justified partly by necessary geometry, but repeated explanations make those arguments harder to locate.

## Verdict

The closed dyadic disk proof survives this independent PDF-only scrutiny. Its strength is the chain from a normalized good family and scheme-theoretic kernels to controlled actual maps, translations, effective cycles, both anchor specializations, and a common norm argument. None of the small algebraic checks alone would justify its universal assertions; the geometric steps are indispensable and are supplied.

I recommend revision for clarity and a separate computational verification, followed by acceptance if that verification supports the retained outputs and the imported inputs are accepted. I do not recommend claiming that the leading-term identity, rationality of `q`, or the remaining dyadic/global arithmetic data have been resolved. The paper's explicit finite-height and numerical-comparison results are substantial on their stated terms.
