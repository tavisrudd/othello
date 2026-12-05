# Referee report: Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

Manuscript: Tavis Rudd, December 2026, 87 pages.

PDF SHA-256 supplied for this review: `9f4835fbd7dddca5bf54894f827b7fe98a292d80639f629f18cf682111963c18`.

Scope: I read the entire PDF, including its references, using text extracted from that PDF alone. I did not inspect the source, supplement, repository documentation, previous reports, or external references, and did not consult another reviewer. The hash identifies the supplied review object; I did not independently hash the file. This is a mathematical and editorial reading, not a replay of the computer-assisted certificates.

## Recommendation

**Major revision.** The manuscript contains substantial, potentially publishable work. I found no decisive counterexample to the exceptional compactification or primitive mixed-frame arguments. In particular, several tempting objections to those arguments are already answered in the text. Nevertheless, the exact arithmetic conclusions depend on quantitative and normalization steps that are not yet presented at a sufficiently auditable level in the paper itself. I would invite resubmission after those steps are expanded and the dependency structure is made easier to verify. This is not a recommendation to prove the leading-term conjecture or to remove every explicitly stated geometric hypothesis before publication.

## Summary and relevance

The paper studies two codimension-three cycles on the fifth power of the elliptic curve 176c2, projected to the symmetric fifth-power motive. Its principal unconditional claim is the normalized finite height matrix: the only nonzero finite contribution is `(496/45) log 11` in the second diagonal. A second, explicitly conditional result transports the archimedean heights by normal functions and obtains a determinant whose quotient with a certified central analytic coefficient is extraordinarily close to `1/(2^13 11^3)`. The paper also analyzes integral cycle indices, local factors, and the primal–dual discrepancy, and gives two further fibres with independent seven-adic cycle classes.

The combination is important. Explicit higher-codimension cycle heights, especially a rank-two determinant for a motive beyond the usual abelian-variety setting, would be a worthwhile contribution. The precision is interesting only after the geometric frame has been identified; the paper understands this distinction. The abstract, Table 1, Proposition 5.23, Proposition 7.3, and Problem 8.1 consistently leave rationality and exact equality open. The unknown dyadic volume and global indices are not silently absorbed into the numerical match.

## Mathematical assessment of the principal arguments

### Finite heights and the source calculation

Sections 1–2 give a reasonably explicit normalization chain. Proposition 2.1 retains the projector denominator, the inversion factor, the polarization degree, and the absolute field-degree convention. Lemma 2.4 addresses the genuinely relevant dyadic integrality question rather than merely rescaling by an unspecified local constant. The fixed-radius degree lemma counts inseparable lengths, and Sections 2.3–2.5 explain chart coverage, local degrees, offsets, and the conversion from the abscissa norm to the original function. The numerical conversion at the end of Proposition 2.7 is internally consistent: `253952/(3*7680) = 496/45`.

The wall counters are not independent checks of their common geometric input, and the manuscript correctly says so. I did not verify the retained finite data. The theorem should continue to be described as computer-assisted with imported marked-map and polarization inputs.

Section 3 is useful but is not an independent numerical validation of the transported determinant: the complex theta fit has not been identified in a common algebraic scale, and the elliptic correction remains unevaluated. The text explicitly acknowledges both limitations. The admissibility argument in Lemma 3.3 and Proposition 3.2 is a substantial auxiliary result; it deserves clearer separation from the main transport theorem because it is not used there.

### Exceptional global compactification and compact cup

The argument in Propositions 5.3–5.12 has an intelligible global structure. Local incidence is first identified on the exceptional open. Boundary avoidance is then treated separately at good and Tate fibres. The compactification is chosen before the eventual point probe, and only afterward are generic translations specialized over a finite field. This order matters and is correctly retained.

I do not regard Proposition 5.8 as merely an appeal to gluing incompatible local models. Pages 47–48 explicitly repair the distinction between equality of Néron–Severi classes and an isomorphism of generic line bundles: inversion symmetrizes the local ample bundle, rigidification identifies the generic restriction with a power of the product polarization, and one common power supplies the section modules used for formal gluing. The closure construction and the graph argument then address the prescribed generic identifications and automorphisms. Those are necessary parts of the proof, and should be preserved.

Likewise, the Tate boundary argument is stronger than a dimension count on generic surfaces. Proposition 5.7 establishes the orbitwise bound `2-k` on a `k`-cell orbit and uses the inequality `4-2k < 5-k` after a generic identity-torus translation. The source subdivisions and the treatment of the proper image carry the mapping multiplicities. Lemma 5.6 provides an adapted regular projective model with embedded vertex stars, rather than assuming such a model without construction.

The cohomological bridge also has the right ingredients. Proposition 5.5 tests actual restrictions of horizontal closures; Lemma 5.11 removes the possible lower-weight kernel of component restriction; Lemma 5.9 singles out the Frobenius eigenlift; and Lemma 5.10 allows the vanishing member of the pair to change from one boundary fibre to another. A pointwise vanishing statement on components alone would not suffice, but the paper supplies the extra weight argument.

The factors in equation (18) are plausible and explicitly motivated: 32 abscissa sheets, one surviving factor of `N=3840` after self-adjointness and idempotence, and two cancelling signs from inversion and the base/relative cohomology interchange. The resulting `m=32N*144=17694720` and `m/16=1105920` agree with the later frame correction. My concern is the auditability of the final identification and exact reconstruction, detailed below, not a demonstrated factor-of-two error.

### Primitive family frame, boundary means, and curvature

Proposition 5.15 makes a real improvement over the weaker statement that an arbitrary deck norm-one function can be chosen. Zero vertical orders on the smooth parameter open, together with the fact that the omitted rational closed points are deck-stable, remove the nonconstant base-function ambiguity. The sign in the abscissa norm is checked by conjugate sheet pairs. The conclusion `Nm(F0)=G^2` is therefore not simply assumed from equality of horizontal divisors.

Lemma 5.17 does not claim that all individual local primitives are bounded without proof. Its duplication argument obtains a uniform error of order `4^{-k}(1+|log|t||)`, uses the deck-stable rational places to control the fixed finite-stage norms, and then takes limits in the appropriate order. This supplies the sublogarithmic estimate needed by the harmonic uniqueness argument. The rational-closed-point formulation is essential here; invariance of a set of complex punctures alone would not imply zero order at each member.

Proposition 5.18 compares the continued potential with the particular primitive rational frame, not with an arbitrary logarithm. Its logic is sound in outline: match curvature, establish sublogarithmic boundary growth on both sides, extend the harmonic difference across the punctures, and fix its constant at the conjugation anchor. The gauge corrections at the type-II punctures and the mixed logarithm are addressed explicitly. The largest remaining presentation burden is the precise conversion from the algebraic source normalization to the real cup normalization.

### Prime support and conditional arithmetic conclusions

Proposition 5.16 supplies an all-prime support argument, rather than extrapolating from a list of small primes. The gcd of selected maximal minors reduces smoothness failure to finitely many candidate primes; the extra rank tests remove 5 and 37; proper extension and dimension then exclude horizontal support near both target sections. The three residual content identities at 2, 3, and 7 are explicitly hypotheses. Their weighted dyadic minimum is explained using the good model, and the factor 16 in the scalar-content formula follows from the degree-32 norm and its square.

The diagonal argument remains conditional on much more than endpoint agreement. Pages 25 and 66 quantify G3 over all relevant traits in the dyadic disk and ternary node and require the marked quotients, translations, and transports to specialize as asserted. This is mathematically appropriate. Lemma 5.20 explains what uniform support would imply; it does not establish all those support inputs by itself.

Sections 6–8 keep the analytic enclosure, conditional regulator enclosure, and arithmetic criterion distinct. The integral saturation analysis and the local-factor computation are substantial additional claims. In particular, the ordinary argument at 3 and 5 uses rank-one determinant factors, rather than pretending that an unrestricted Fontaine–Laffaille argument applies at 3. The recognition search includes arbitrary two- and five-adic parity, and its coverage probability is stated under a logarithmic-uniform null rather than as a probability of the conjecture. Section 9 appropriately labels its new central-value experiments as uncertified and leaves exact rank open.

## Major revisions requested

1. **Make the exact reconstruction bounds independently auditable in the mathematical text.** In Lemma 5.13, pages 51–52, the bound `165787` for the five graph equations is the indispensable bridge between a residue modulo `11^90` and an exact integer. The proof describes the incidence circuit but does not show a degree ledger sufficient to recover that number. The analogous step in Comparison 3, pages 61–62, passes from circuit degree and coefficient bounds to `Dinc <= 2^153`, a coefficient bound below `2^180`, and `|v_p(c)| < 2^184`, followed by an integer-lattice exclusion. These are not merely performance estimates: a missing denominator, chart, or multiplicity could invalidate the exact conclusions. Supply a compact ledger listing the operations, input degrees/heights, denominator clearing, graph variables, chart coverage, and projection multiplicities. State the precise arithmetic Bézout inequality used and its normalization. A finite machine check can accompany this, but the reader should be able to identify exactly what mathematical bound the check verifies.

2. **Turn the intersection-to-cup and source-to-curvature normalizations into an explicit commuting calculation.** Proposition 5.12, page 50, and Proposition 5.18, page 56, are central to the paper's numerical meaning. The explanations of `32N` and of the two signs are good, but the argument still compresses several distinct pairings and pushforwards into prose. Display the intermediate cycle pairing before projection, the projected pairing on the relative symmetric-power local system, the compact residue pairing in the unit elliptic frame, and the degree-normalized pullback/trace on the chosen cover. Separately display the map from the algebraic frame with elliptic trace 4 to the Betti evaluation basis with integrated cup `8*pi*i`, including the two swept-surface contractions. This would resolve the present jump from those factors to the assertion that there is no further scaling in the real curvature. I do not assert that the displayed factors are wrong; I cannot regard their current compressed derivation as a sufficiently transparent final audit for a 45-digit arithmetic comparison.

3. **Give the conditional diagonal identification a proposition with an exact input/output statement.** Comparison 3 spans pages 57–67 and mixes proved geometric arguments, proposed arithmetic arguments covered by G3, a coefficient bound, a numerical exclusion, and frame consequences. Table 1 is useful but does not replace a local statement that says precisely which clauses of G3 imply which orders and which constant. For example, distinguish the proved eleven-adic chordal order and common Tate-profile comparison from the still assumed dyadic and ternary specialization assertions. State the rational-tensor meaning of the reciprocal frame in the same proposition. The reader should not have to reconstruct this separation from the final numbered qualifications on page 66.

These requests are not demands for an unconditional computation of the global height. A carefully delimited conditional theorem is publishable. They are demands that the exact conclusions actually claimed be checkable without reconstructing the logical architecture of a very long calculation.

## Over-claim assessment

I found no statement asserting that numerical proximity proves rationality or exact equality, and no basis in this reading for declaring Theorem 1.1 false. Proposition 5.23 correctly includes G2.3 and G3. Proposition 7.3 is a criterion under named realization and finiteness hypotheses, not a proof of the leading-term formula. The abstract's prediction at five is likewise qualified.

The exact assertions most exposed by the presentation gaps are `c_+=144` in Proposition 5.12 and the extracted diagonal cusp constant in Comparison 3: their proofs require the quantitative ledgers requested above. I would not call the residue congruence or the small logarithmic discrepancy, standing alone, a proof of those exact assertions. The paper does not expressly make that mistake, but it currently makes the required independent bounds harder to verify than the numerical computations they justify.

The highest-risk possible misreading is to treat G3 as a routine finite list of reduction checks. It is a uniform assertion over traits and includes the arithmetic frame identification. The current text recognizes this; the revision should foreground it wherever the precision of the final determinant is advertised.

## Minor and editorial points

- Page 55, Proposition 5.18 refers to “Comparison 5.1”; the relevant heading is Comparison 1. Use a stable, unambiguous cross-reference.
- Pages 36–50 contain a long chain of forward references. A one-page dependency diagram or table would materially improve readability, particularly the dependence of Proposition 5.4 on the later chordal and support arguments.
- Pages 19–22: explain exactly which arithmetic Chern-class or functional object is denoted by the hatted class in Lemma 3.3 and what the forgetful map means for its adelic limit. The numerical convergence assertion is more general than the immediate application and should have a precise ambient category.
- Pages 68–71: give a compact table of base coordinates, local covers, differential rescalings, primitive initial conditions, and logarithmic corrections. The current exposition forces the reader to reconcile several different local parameters manually.
- The novelty claims on page 2 are cautiously phrased, but should be checked in normal editorial review against the cited literature. I have not performed that external comparison.
- Keep the unreplayed theta-integration pilots clearly separated from validation of the final determinant. They are useful context, not a second certified height calculation.
- Consider moving the lengthy unused source-diagonal development into a companion treatment or appendix. The present 87-page organization obscures the main finite-height theorem and the conditional nature of the archimedean extension.

## Final editorial judgment

This is a serious manuscript with a coherent approach to difficult normalization and specialization problems. The global compactification, compact-support bridge, primitive mixed frame, and all-prime support arguments contain substantive mathematical work; I would not reject the paper on the ground that those objects are merely postulated. The unresolved geometric inputs are also substantially better specified than a generic appeal to good reduction. My recommendation remains major revision because the exact reconstruction bounds and the decisive normalization maps need a more explicit, independently readable proof presentation. A revised paper meeting those requests could merit publication as an unconditional finite-height theorem together with a precisely conditional high-precision leading-term comparison.
