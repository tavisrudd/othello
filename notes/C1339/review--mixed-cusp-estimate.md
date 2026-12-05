# Referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026, 98 pages.

**Reviewed artifact:** `sym5_fano_heights.pdf`, SHA-256 `09e4ecb96ac00ff8b97a4ffb4f36136240c31438df9065047d7427a0fdeb373b`.

**Recommendation:** Major revision, with an invitation to resubmit. The paper contains substantial mathematics and a potentially important conditional numerical comparison. I found no demonstrated fatal mathematical error in this reading, and in particular no demonstrated missing step in the stated mixed compact-cup and primitive-frame argument. My recommendation concerns the presentation and reviewability of an unusually long computer-assisted argument, the need to isolate its conditional conclusions sharply, and the remaining independent verification of its computational inputs. It is not a recommendation to declare the mixed comparison conjectural merely because its proof is difficult.

## Scope of this report

This is an independent reading of the specified PDF alone. I have not consulted the source, supplement, companion papers, other reports, or online references, and I have not replayed computations. References below are to the manuscript's numbering and printed pages. I distinguish an argument supplied in the PDF from an externally cited theorem whose precise hypotheses I have not independently checked, and from a finite calculation whose claimed output I have not regenerated.

The review covers the whole paper, with particular attention to the global exceptional model, compact cup, mixed rational frame, continued potential, additive periods, multiplicative endpoints, and arithmetic prime support.

## 1. Contribution and status of the main conclusions

The central finite result is Theorem 1.1. With the specified rational functions, the only nonzero finite entry is the second diagonal contribution

\[
\frac{496}{45}\log 11.
\]

The paper then constructs and continues the two normal functions, identifies the mixed archimedean height, and, assuming G3, obtains the absolute determinant

\[
R=128422088.586074980635\ldots.
\]

Its comparison with the independently enclosed analytic quantity is exceptionally close to the proposed rational value. The further arithmetic analysis explains the factor at eleven, establishes a cycle-index divisibility result, and makes the remaining leading-term equality an explicit criterion involving global indices, Bloch–Kato groups, and an undetermined dyadic volume.

These are distinct contributions. The PDF generally distinguishes them correctly. In particular:

- The finite-height theorem is not conditional on G3.
- The mixed entry in Proposition 5.28 is asserted without G3, using Propositions 5.12, 5.19, and 5.23.
- The diagonal entries and determinant remain conditional on G3.
- The analytic enclosure is independent of the height comparison. Its sharper version uses the imported central-vanishing result.
- Numerical proximity does not establish rationality of the real ratio or exact equality with the proposed rational number.
- The leading-term criterion does not determine the missing dyadic volume or the remaining global arithmetic data.

The abstract, Table 1, Proposition 5.28, and Sections 7–8 substantially respect these distinctions. A journal version should make this hierarchy easier to see before the reader enters Section 5. The novelty claims are potentially significant, but I have not independently checked their priority against the literature.

## 2. Finite heights and the alternative source formula

Sections 2.1–2.2 give a serious normalization argument, not merely a numerical convention. The projector, inversion, absolute field normalization, and probability measures account for the factor \(-1/7680\). The scalar normalization matters because moving a rational constant changes individual local means. The dyadic argument addresses both the vanishing specialization and the integrality required to set the valuation to zero by a rational power of two.

The nonarchimedean calculation at eleven also contains the essential geometric structure. The fixed-radius degree lemma counts scheme-theoretic degrees, including inseparable lengths and coincident images. Sections 2.3 and 2.5 explain coverage by the smooth, one-node, and two-node charts, rather than treating a selected set of tropical squares as automatically exhaustive. The degree calibration, marked offsets, abscissa sheets, signed sums, and conversion from the marking valuation to the rational local mean are all separately identified. This is a strength.

The worked crossing and the second enumeration are useful computational controls. They do not independently establish the marked geometric input shared by both counters; the paper explicitly recognizes that limitation. I did not find a contradiction in the displayed conversion to the coefficient \(496/45\). I have not verified all offsets or the full signed enumeration.

Section 3 is a separate, substantial line of work. It constructs an algebraic section and develops a source-Jacobian height formula, but it does not supply an independent numerical determination of the final determinant. The complex fitted theta section still lacks a certified identification with that algebraic section in a common scale, and the elliptic correction remains unevaluated. The manuscript says so. These pilots should continue to be described as exploratory checks, not corroborating certified heights.

The admissibility and convergence argument around Lemma 3.3 and Proposition 3.2 deserves specialist scrutiny of the cited arithmetic intersection formalism. The PDF supplies a proposed argument with vertical test classes, nef approximations, and numerical restrictions; I have not established a counterexample or a missing implication there. Because Section 3 is not used in the principal transport calculation, its status should remain visibly separated from that calculation.

## 3. Source identification and exact monodromy compatibility

Proposition 5.1 and Comparison 1 supply more than a fit of a differential equation to numerical data. The two geometric branch contractions fix two values; the filtered source has a degree bound and an integral denominator bound; the geometric Betti class provides existence for the monodromy equations before the numerical system is solved. Section 5.2 then uses an interval enclosure and the denominator separation to isolate the polynomial.

This distinction is essential. A tiny residual in an overdetermined system would not prove exact compatibility. The manuscript explicitly avoids that inference on pages 79–80. Its argument instead proceeds from an existing geometric class to a bounded exact solution, and only then to coefficient identification. I regard that logical order as appropriate.

The treatment of the derivative through the singular fibres, pages 30–31, also addresses a real difficulty. The paper does not simply assume uniformly bounded nearby normal velocities. It uses stationary complex structures, bounded masses, cutoffs with primitives of suitable Hodge type, and then dominated convergence on the central components. The tangential cancellation at the chordal diagonal and the coordinate construction at the intersections of the cusp products are relevant details. These portions should be retained in a shortened journal presentation.

The two branch values, the integral filtered comparison, and the finite coefficient enclosure still involve imported results and calculations that this PDF-only review cannot independently validate. That is a limitation of the present verification, not evidence that the source-identification argument is circular.

## 4. Global exceptional gluing and the compact cup

### The global model is actually addressed

Proposition 5.8, pages 47–48, gives an explicit globalization strategy. The local Tate models are chosen after a common separable cover, and the proof identifies ample line bundles on their generic fibres with a common power of the product polarization. The symmetrization

\[
(L\otimes[-1]^*L)_\eta\simeq\Theta_\eta^{2a}
\]

removes the possible algebraically trivial discrepancy. This is stronger than an equality of Néron–Severi classes and is the right ingredient for gluing sections.

The proof then glues the finite modules of sections, takes the closure in the resulting projective bundle, and uses flat contraction of ideals to recover the prescribed completed models. It similarly treats the graphs of inversion and translation. Regularity is checked on the open and completed boundary charts, and the finite-field setting supplies smoothness of the total space. I do not see a demonstrated gap of the form “local compactifications were never placed on one global model.” The requisite construction is present.

Lemma 5.6 is technically demanding, but it also addresses projectivity and symmetry, rather than only existence of some subdivision. The compatible chamber construction, the convex lifting, and the polarization cocycle are important to Proposition 5.8. A reader must still check that the cited triangulation results provide exactly the refinement properties invoked; that is an external-reference check not completed here.

### Boundary contributions are not simply discarded

Propositions 5.4 and 5.7 give different necessary inputs. The former compares the arithmetic horizontal degree with the exceptional order, while the latter establishes disjointness of translated closures on the Tate boundary. The orbit bound

\[
\dim(V\cap O_\sigma)\leq 2-\dim\sigma
\]

leads to a proper difference locus in each orbit. The proof specifies that the models and orbit pieces are chosen before the generic probe. This prevents the translation argument from silently depending on a model adapted to the translating point.

Proposition 5.12 also addresses the passage from independent probe coefficients to a finite field, where the Frobenius-weight argument is available. It selects a nonempty open preserving the relevant finite degrees and boundary avoidance, chooses a closed point, and only then takes the required splitting cover. Thus the use of finite-field weights is not left resting on a transcendental probe field.

### The ordinary-to-compact comparison has its own proof

Lemma 5.9 uses the weight separation around weight six to obtain the unique \(q^3\)-eigenlift. Proposition 5.5 treats the restrictions of the actual horizontal closure classes. At the Tate fibres it uses tropical cancellation to test the refined restrictions against toric divisor products, then component detection to pass to the whole fibre. This is appreciably stronger than identifying ordinary classes on the open alone.

Lemma 5.10 explains why it suffices that one of the two restrictions vanish at each boundary fibre; the same source need not vanish at every fibre. Its support-module argument is the appropriate mechanism for eliminating the residual boundary pairing.

Finally, Proposition 5.12 tracks the projector, inversion, relative-degree sign, auxiliary-cover degree, and all 32 point sheets to obtain

\[
m=32N c_+.
\]

The recurrence gives a congruence, while the independent horizontal-degree bound turns that congruence into the exact assertion \(c_+=144\). The PDF does not confuse a high-precision residue with an exact rational identification.

**Assessment:** I found no demonstrated missing global-model or compact-support step in this chain. Acceptance still requires checking the applicable external results and replaying the residue and degree certificates. Those checks should not be replaced by confidence in the final numerical agreement.

## 5. Primitive mixed frame and continued potential

Proposition 5.15 removes a real ambiguity. A deck norm-one family function can still be multiplied by \(b(u)/b(-u)\). Requiring zero vertical order at every smooth parameter removes that freedom: the remaining omitted rational closed points are deck-stable, so the divisor of the ratio vanishes, and the constant is a sign. The proof then obtains the exact norm identity

\[
\operatorname{Nm}_a(F_0)=G^2.
\]

This is the appropriate rational frame to compare with the analytic continuation. The special value at a single fibre or the zero arc alone would not determine it.

Proposition 5.19 uses three logically separate facts: equality of curvature, single-valuedness of the continued potential, and sublogarithmic growth at every puncture. Only after these are supplied does the harmonic difference extend to the compact parameter line and become constant. The CM anchor removes that constant. The proof therefore does not infer equality merely from a differential equation and one point value.

The source-to-Betti normalization is spelled out on page 59: five elliptic cup factors and two swept-surface factors produce the stated power of \(2\pi i\). These factors are consequential and deserve a compact normalization table in the final version. I have not found an internal inconsistency in the displayed comparison, but the implementation of these conventions remains a computational audit item.

## 6. Additive periods and the multiplicative cusp endpoint

Lemma 5.18 is an important part of the identification, not a dispensable asymptotic aside.

First, the cancellation between the endpoint and Chen differential shows that the real differential is single-valued under the real affine Betti jumps. This alone would leave possible additive constants around loops. The proof then treats those constants locally. At good punctures it uses regular gauges; the type-II gauge residues are purely imaginary, so their complex circle integrals are real and do not contribute to the real potential's period.

At a multiplicative cusp, regular scalar source coefficients and logarithmic period growth give

\[
|dv_i|\leq C(1+|\log|t||)^5|dt|.
\]

The primitive therefore has a finite sectorial limit. Comparing the determinations through a full turn gives \(c_i=(I-M)b_i\). The real shift by \(\operatorname{Re} b_i\) removes the affine jump, and the remaining imaginary constant lies in the invariant line of the fifth symmetric power. The shrinking-circle Chen contribution tends to zero. Since the additive period is independent of the radius, it is zero. This is an actual period argument.

Second, bounded flat coordinates do not by themselves bound the Hodge endpoint near a degeneration. The manuscript addresses that issue explicitly. Writing the remaining constant as \(i d_i e^5\), with \(e\) invariant and the Hodge line generated by \(f+\tau e\), the expansion in the conjugate Hodge basis yields the factor \((\tau-\bar\tau)^{-5}\). Pairing with \(e^5\) leaves

\[
L_{AB}=O((\operatorname{Im}\tau)^{-5})
\]

in the shifted origins. The remainder is exponentially small in the cusp height times a polynomial, and hence is smaller than this bound. The proof does not assume boundedness of the Hodge projection matrices; it permits polynomial growth.

Together these arguments supply the descent and endpoint control needed by Proposition 5.19. Lemma 5.17 independently gives sublogarithmic growth for the rational Haar mean by duplication, norm, and potential estimates. The removable-singularity argument then applies to a single-valued harmonic difference.

**Assessment:** I do not identify a surviving additive-period or cusp-endpoint gap in the PDF. For readability, the authors should display the real flat shift and the endpoint bound together immediately before the harmonic uniqueness argument. The current forward references make a completed argument harder to locate than necessary.

## 7. Mixed arithmetic prime support

The proof of the correction \(+144\log 11\) requires the absence of other prime factors, not just the exceptional order at eleven. The PDF supplies separate arguments for this.

Proposition 5.16 excludes primes outside \(\{2,3,7,11\}\) using smooth models and proper images of dimension at most four inside a five-dimensional target. Its content equalities at the exceptional small primes are diagnostic identities, not by themselves proofs that the contents agree.

Lemma 5.20 supplies the ternary argument using transformed smooth cubics and a good target over a neighborhood of the arithmetic point. Extending the maps over that neighborhood is stronger than checking one special fibre and is necessary for the local-ring conclusion.

Lemma 5.21 handles the reciprocal chordal degeneration at seven. Its unit calculations, secant lifts, fixed based translations, and exhaustion of the full polarization degree are used to obtain a support bound on every incident trait. A residual rank computation alone would not give that conclusion; the additional geometry is present.

Lemma 5.22 is the most intricate local argument. It identifies the actual generic axis kernels, extends the two-primary action on the finite flat torsion scheme, identifies the polarized special quotient, and derives a finite list of possible supports independent of the trait. It does not identify a characteristic-two kernel merely by its geometric points. The two strict discs then have constant Gauss orders. The common-boundary argument uses the rational abscissa norm in common coordinates, with independent Gauss variables, to make their limits equal; deck inversion makes those equal orders opposite. This explains why both orders are zero without assuming that either whole disc is deck-stable.

Taken with the exceptional order, these arguments imply

\[
|\lambda_0|=11^{1105920},\qquad
\frac{\log|\lambda_0|}{7680}=144\log 11.
\]

I found no demonstrated missing prime-support implication in this reading. The group-module checks, division-polynomial tests, transformed equations, and finite flat identities remain substantial verification obligations. In particular, successful matrix replays alone should not be described as verifying the uniform trait-support argument.

## 8. Remaining assumptions and arithmetic conclusions

The remaining G3 requirements are mathematical inputs, not rounding errors. They concern the actual marked diagonal families, their multiplicities, polarized quotients, based translations, and transports on every specified good trait, especially the dyadic disk and ternary node. The manuscript explicitly warns that endpoint agreement would not suffice for the ternary interpolation. That distinction should be preserved.

Their unproved status prevents treating the determinant as an unconditional numerical evaluation of the named height pairing. It does not contradict the conditional statement in Proposition 5.28. Nor does it automatically weaken the separately proved mixed result: the mixed proofs have their own local support arguments. The later location of Lemma 5.24 and the chordal-at-eleven proof inside Comparison 3 should be reorganized to make that independence unmistakable.

Sections 7–8 correctly retain the difference between an arithmetic criterion and its verification. The index divisibility, dual-lattice correction, Tamagawa factors, and global torsion products lead to a specified equality, while the absolute dyadic exponential volume remains undetermined. The proposed five-primary conclusion requires the extra square-order and exact-equality assumptions stated in the text. The bounded recognition search avoids imposing unsupported parity at two or five.

I have not independently checked all imported local determinant formulas or the elliptic Selmer result used in the five-primary saturation argument. The PDF gives enough structure to identify these dependencies; a specialist arithmetic referee should verify their applicability to the precise integral and discrete local conditions used here.

Section 9 is appropriately more limited: the displayed residual rows support lower bounds under the imported cycle construction, while the small numerical central values are expressly uncertified. They should remain separate from the certified main-fibre comparison.

## 9. Computational verification needed before acceptance

A PDF review cannot establish the asserted outputs of the full finite and interval computations. The following need an independent supplement review:

1. Marked offsets, scheme multiplicities, wall tables, and the independent orbit enumeration.
2. The source-fit interval system, integral separation, reciprocal transport, and exact implementation of the branch values.
3. The exceptional residue recurrence, its valuation tail, and the separate graph-degree bound.
4. The ternary and septenary smoothness tests and the dyadic identities, kernel calculations, and coordinate changes.
5. Green continuation, gauge transitions, endpoint solves, arithmetic-frame conversions, and determinant enclosure using unrounded balls.
6. Dirichlet coefficients, period bounds, quadrature errors, and the two independent analytic precision settings.
7. The local arithmetic matrix calculations and the bounded recognition enumeration.

Table 3 is useful because it distinguishes retained-data checks from regeneration and identifies shared geometric inputs. The versioned digest is also useful. Neither substitutes for replay. Conversely, absence of replay in this report is not a demonstrated defect of the numerical outputs.

## 10. Requested revisions

The following are presentation and verification requests, except where they explicitly concern the unresolved G3 input.

1. **State the unconditional mixed result prominently.** Add a short theorem collecting the primitive frame, compact-cup order, complete prime support, and mixed height enclosure. Keep the conditional diagonal determinant in a separate statement.
2. **Reorganize Section 5 around dependencies.** Move the general support lemma and the unconditional chordal-at-eleven argument ahead of their uses. Present the global model, boundary comparison, compact cup, rational frame, analytic uniqueness, and prime-support argument as a visible chain.
3. **Separate proposed G3 arguments from established results.** The opening assumption and closing list are helpful, but the intervening declarative prose can obscure which individual implications are conditional. Label the remaining diagonal arithmetic statements accordingly. A conditional publication need not prove G3, but it must not imply that its unresolved geometry is already certified by the programs.
4. **Consolidate the normalization ledger.** Give one table recording full traces, the signed projector, inversion, the 32 abscissa sheets, cover degrees, elliptic cup conventions, and the conversion to arithmetic heights. Include the sign of the type-II correction and the distinction between the primitive and arithmetic frames.
5. **Make the numerical theorem independently readable.** State explicitly which errors are analytic enclosures, which inputs are exact finite computations, and which are geometric assumptions. Keep exploratory theta pilots out of the evidentiary chain for the determinant.
6. **Reduce competing scope.** Consider moving the alternative source formula and additional-fibre experiments to appendices or a separate paper. They are interesting, but the main argument already requires several specialties across nearly one hundred pages.
7. **Arrange independent computational and citation checks.** In particular, verify the precise logarithmic mapping, triangulation, rigid-weight, filtered-cycle, and local determinant results invoked. This request reflects the breadth of the paper and the limitations of a PDF-only report, not a claimed contradiction with those references.

The manuscript provides substantive answers to the global gluing, compact-support, additive-period, cusp-endpoint, and mixed prime-support questions. I would not list any of those as a demonstrated open gap on the basis of this reading. The declared diagonal hypotheses, exact arithmetic identification, and unreplayed computational assertions remain distinct limitations. A revised paper that makes this structure easier to audit, accompanied by successful independent verification of its finite and interval calculations, would merit serious consideration for publication.
