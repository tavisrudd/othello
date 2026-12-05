# Independent referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 112 pages.

**Recommendation:** Minor revision, with the journal's independent verification of the computational inputs and principal imported results still required. I found no major mathematical defect in the requested dyadic comparison or in the stated separation between the height enclosure and the conditional arithmetic criterion. My recommendation is not a certificate that the unreplayed computations or the cited results have been independently verified.

The reviewed PDF has SHA-256
`47c757bf01e320bede1b66bcdab15a6b971cab18731ccb5106d19104802a93e6`, which I checked and found to match. This report uses the PDF alone. I did not consult the TeX, supplement, other mathematical files, previous reports, or external references. I performed small independent algebra and rational-arithmetic checks using formulas printed in the PDF.

## Précis

The paper studies two explicitly specified, homologically trivial codimension-three Fano cycles on the fifth power of the elliptic curve 176c2. Its principal finite-place result expresses their absolute height matrix as the archimedean matrix plus a single nonzero finite entry, namely `(496/45) log 11` in the second diagonal position. The functions underlying the local means are fixed by explicit scalar conventions, so the finite contribution has a definite numerical meaning.

The archimedean calculation transports the two normal functions on a parameter line. This requires more than finding a differential equation: the paper identifies the geometric source, fixes its rational denominator, establishes exact monodromy compatibility, identifies the absolute Haar potentials, and computes the arithmetic changes of frame. The resulting determinant enclosure is combined with an independently obtained analytic enclosure to give

`|q/q0 - 1| < 5.08 × 10^-45`, where `q0 = 1/(2^13 11^3)`.

An explicitly stronger analytic input, central vanishing, improves the discrepancy bound to `3.21 × 10^-49`. The paper does not claim that either bound establishes rationality or exact equality.

The arithmetic discussion has a separate logical status. Under the realization, rank, nondegeneracy, index, and finiteness hypotheses of Proposition 7.3, the normalized leading-term formula is equivalent to

`q I^2 = (810/1331) 2^k2 J s`.

The independently derived divisibility `180 | I` simplifies the criterion if one additionally assumes `q = q0`. The dyadic exponential volume and the remaining global arithmetic data are left undetermined. Section 3 describes another route to the diagonal heights whose computational completion is expressly open; it is not used as support for the certified determinant.

## Significance

The proposed contribution is substantial. A numerical comparison involving explicit higher-codimension cycles, a rank-two height determinant, and a symmetric-fifth motive is considerably more informative than a numerical fit of an unidentified period or extension. The finite-place calculation and the arithmetic normalization of the transported potentials are central accomplishments: without them, even a highly precise continuation would not give the absolute heights of the named cycles.

The local methods also have interest beyond the displayed number. In particular, the argument that converts finite flat kernel data and minimal classes into uniform support bounds for actual based cycles is a useful structural part of the paper. The common-probe argument then turns that geometric information into a valuation statement without assuming that a singular normal surface is factorial.

I cannot independently certify the priority claims in the introduction under the PDF-only restriction. They are appropriately phrased as claims to the author's knowledge. The editor should assess novelty against the cited literature rather than infer it from this report.

## Correctness assessment

### 1. Finite heights and the role of normalization

The distinction between an absolute height and an individual local contribution is maintained. Proposition 2.1 tracks the projector, inversion, field-degree, and Haar-measure factors; equation (4) fixes the scalar ambiguity. Lemma 2.4 supplies the additional integrality needed to turn the dyadic normalization into valuation zero. The finite calculation then retains the four ordered marking pairs, the abscissa norm, and the proper pushforward degrees.

As a small independent check, the five printed values of `U_k` in Proposition 2.8 give the stated weighted sum `329121792`. The conversion of the final local mean is also exact:

`(253952/3)/7680 = 496/45`.

These checks validate the displayed arithmetic conversion, not the entire wall enumeration. The geometric atlas, marked offsets, and full table remain substantive inputs requiring the supplement for computational verification. The PDF distinguishes the shared geometric inputs from the two enumeration methods, which is appropriate.

### 2. G3(b): the entire closed dyadic disk

I specifically tested whether the proof covers only the two strict neighborhoods used for the mixed entry, or the full disk needed for the diagonal frames. It does address the latter.

Writing `T = (z+27)/16`, the disk is the integral `T`-disk. The type-II anchor is `T = 0`, the chordal anchor is `T = 2`, and the direct target `z = -11` is the boundary point `T = 1`. The reciprocal target has `T = -27/11`, also a boundary point. Lemma 5.38 is formulated over a finite normal cover of the whole indicated arithmetic surface, near its entire special fibre. Its proof does not impose positive valuation on `T`. Thus the strict-disc hypothesis of Lemma 5.22 is not silently carried into the diagonal argument.

The good-coordinate calculation is consistent. From the printed invariants and `z = 16T - 27`, both `a^3 = j/(-48)^3` belong to `2 Z_2[T,1/z]`. For example, the root expression is

`a_R^3 = -2 (2T-3)^3 T/(27z)`,

and the axis expression has `(2T+27)^3 T/z^3` in place of `(2T-3)^3 T/z`. Consequently `a/pi` is integral for `pi^3 = 2`, including at the disk boundary. The identity for `h^4` makes `h` a unit reducing to one. The normalized equation has good reduction even at a horizontal anchor where the generic scaling variable vanishes; the text explicitly distinguishes the normalized equation from its generic coordinate change. This avoids an otherwise serious potential ambiguity.

### 3. The nonreduced kernel

The proof does not identify the two-primary kernel merely by its geometric points. This distinction is essential on the supersingular characteristic-two fibre.

In Lemma 5.38 the parameter algebra is generated by `1,t,t^2,t^3`, with closed algebra `k[t]/(t^4)`. The displayed nonzero-root cubic follows directly from `t = -X/Y` and `Y = -h/2`. On writing `t = pi w`, its perturbation from `w^3 + 1/h` is divisible by `pi^5`. Interpolation therefore gives

`p1-zeta ∈ (pi^5)`, `p2 ∈ (pi^4)`, `p3 ∈ (pi^3)`.

These estimates are sufficient for an integral rotation on the full finite flat group. Equality of the group-law identities follows from flatness and their generic validity. The special rotation is consequently the restriction of the stated elliptic automorphism as a group scheme, including its infinitesimal structure.

The passage from the generic labeled kernel in Lemma 5.22 to the flat summand in Proposition 5.39 is compatible with this calculation. The three-primary part is étale at two. Its printed normalized abscissa identity reduces to `16 T^4/z^3`, so its reduction is the claimed distinguished three-line throughout the disk.

I independently checked the five-column matrix obtained from the exponent array: over `Z[zeta]`, with `zeta^2+zeta+1 = 0`, it satisfies `B†B = 6I - J`, where `J` is the all-ones matrix. I also checked that the printed five-by-four matrix over `F_4` has rank two and satisfies `B J_D = zeta B`. These checks support the kernel and polarization calculations. They are not substitutes for the finite flat extension argument, which the PDF supplies separately.

### 4. Actual based cycles, rather than just their classes

A polarized product limit alone would not control the special supports of the named cycles: uncontrolled translations could invalidate a common avoidance argument. Proposition 5.39 addresses this problem with the actual raw values of the marked base line.

The two rewritten ordinate formulas agree algebraically with those in Proposition 5.36. Put `q = v(z+27)` and `e = v(z-5)`. On the disk both are at least four. The equality `v(s-3) = v(s+3) = 1` follows from the product and difference of these two expressions. In each ordinate formula the displayed product has valuation at least eight, while the remaining term has valuation seven before multiplication by `108`. Thus the two short ordinates have valuation exactly nine, for either marking. An affine integral point in the good root model would have ordinate valuation at least `2 + 3e/2 + q/2`, which is at least ten. Both raw points must therefore reduce to the origin.

This is the necessary bridge to the actual based action. The edge triangle constants and the star isogeny put its orbit translations in a fixed finite inverse image of `C[2]^5`. Finiteness is enough; the argument does not need to assign an individual limiting translate before proving support avoidance.

Lemma 5.27 then supplies the remaining geometric step. Effectivity and coordinate-pair degree one force component multiplicity and dominant pair degree to be one. Extension of the resulting rational inverse makes each component an affine subgroup graph, with entries constrained to zero or elliptic automorphisms. Pair transitivity carries the component through zero to the other components. Once translations and star rows are in fixed finite lists, the specialized pushforward cycles are also in fixed finite lists, with inseparable degrees retained. Taking both markings before pairing, then signed permutations and inversion, yields the required finite union of supports of dimension at most four.

I found no substitution of a cohomology-class assertion for a support assertion in this chain.

### 5. Both good-cover anchor limits

The anchor step is substantive and is present. A result for traits with smooth generic source would not, by itself, identify a successive specialization first along an anchor divisor and then at two. Proposition 5.39 uses the Chow form of the actual generic based star on the normal surface cover to close this gap.

At height one, properness gives its projective limit. At a closed centre over two, every closed point of the graph fibre is reached by a trait with smooth generic parameter. The preceding finite list bounds the possible Chow values, so the graph is quasi-finite there. Properness and normality then extend the Chow map by the finite birational argument. Its characteristic-zero values on the two horizontal anchor divisors are identified with the weighted good-cover cycles of Propositions 5.29 and 5.30. Their later dyadic specializations are therefore values of the same extended map.

This argument includes multiplicities through the specialization interpretation of the Chow form. It does not assume that limits along different directions commute without a reason. In particular, the two anchors are not covered merely by saying that they lie in the closure of the smooth disk. I regard this part of the printed proof as sufficient, using the stated standard specialization results.

### 6. The common rational probe and ramified norm

Proposition 5.40 uses one rational probe over `K = Q_2(xi_1,...,xi_5)` equipped with the Gauss valuation. This is stronger than choosing unrelated generic points on individual fibres.

The finite union of special supports is defined over the algebraic constant residue field. Its image under the finite abscissa map still has dimension at most four. Five algebraically independent residual abscissae avoid it. This remains a valid test when the parameter depends on the probe variables: the forbidden sets do not acquire arbitrary coefficients from that dependence. At the two characteristic-zero anchors, the normalized residues of the function are the nonzero constants `1` and `c`. Only nonvanishing of `c` is needed at this stage; its dyadic valuation is the conclusion, not an assumed input.

The resulting norm `N(z)` has no zeros or poles over the closed disk and satisfies `N(5) = 1`. Factoring a rational function over an algebraic closure of the valued coefficient field shows that the distance to each root or pole outside that closed disk is constant on the disk. Thus its dyadic valuation is zero everywhere there. The use of fresh independent residues over a specified coefficient trait correctly makes the probe recover that trait's Gauss order.

At a branch value, the norm is not evaluated by counting distinct points. The determinant-of-multiplication argument gives

`v(N(z0)) = sum_P e_P v(g(P)) = 32 n v_G(F_A|z0)`, with `sum_P e_P = n`.

The lengths `e_P` account for ramification in the finite fibre. The common Gauss order for all branches follows after identifying good models over a common extension, with valuations normalized by `v(2) = 1`. This establishes the order extraction even at the anchors. The reciprocal map preserves the disk because `w+27 = 27(z+27)/z`; its degree-243 norm is used with its full degree. I found no missing ramification factor or unjustified use of an étale norm here.

### 7. Source identification, numerical enclosure, and arithmetic scope

The numerical source fit is not presented as a proof of geometric existence. Comparison 1 supplies the geometric source, degree bound, rational denominator, and branch values; Section 5.2 supplies exact compatibility from the Betti class before interval isolation. The small residual of the separate fixed-source solve is expressly described as insufficient on its own. Likewise, the type-II exponent is isolated only after a prime-support statement and an explicit exponent bound. These are the correct logical dependencies.

The absolute diagonal comparison is also more than a curvature calculation. Proposition 5.33 uses the good anchors, constant Tate profiles, and a global harmonic argument to fix the remaining constant and the slope at infinity. The arithmetic target scalars then enter before Proposition 5.44 is called an enclosure of the named height matrix.

I independently divided the printed determinant ball into each printed analytic interval using exact rational arithmetic. The resulting relative-discrepancy endpoints are approximately

- `[-5.07847677133 × 10^-45, 5.07847677000 × 10^-45]` without central vanishing;
- `[-3.20793425729 × 10^-49, 3.20792096016 × 10^-49]` with central vanishing.

Both contain zero and satisfy the stated strict bounds. This checks the final interval arithmetic on the printed inputs; it does not regenerate those inputs. The determinant uses unrounded entry balls, not the short decimal entries displayed in the proposition.

For Proposition 7.3, the regulator transformation `R/(II')`, with `I' = I/J`, and the product of local factors divided by the two torsion orders produce the printed scalar. Substitution of `q0` and `I = 180N` gives exactly

`N^2/s = 2^(10+k2+j2) 5^(j5-1)`.

The five-primary conclusion additionally needs square order at five and exact equality with `q0`, as stated. The seven-adic unit assertion concerns the arithmetic quantity; it does not assign a seven-adic valuation to an unidentified real number. Section 8 correctly treats the recognition search as bounded and its coverage measure as belonging to an explicit logarithmic null model. It establishes neither rationality nor a probability that the conjecture is true.

## Major issues and verification requests

I identified no major proof defect requiring a replacement of G3(b), no missing anchor in the closed-disk comparison, and no unwarranted upgrade from numerical proximity to the exact leading-term identity.

There remain two substantial verification tasks for publication. These are limits of this review, not demonstrated defects in the manuscript.

1. **Computational verification.** A referee or editor should verify the supplement against its printed manifest digest and run the checks relevant to the wall sums, source isolation, compact-cup recurrence, exponent separation, and height and analytic enclosures. Selected regeneration is more informative than reaggregation alone. Table 3 already distinguishes the scope of these operations and their shared inputs. My small algebra checks do not replace that work.

2. **Imported mathematical results.** The marked geometry and seven-primary input from [41], the precise height normalization imported from [21] and [33], the filtered comparison from [43], and the local arithmetic comparisons used in Section 7 should be checked in their cited versions. The PDF gives a serious account of how these inputs are used, but the present reading does not independently validate the source texts. No contrary result or misquotation has been established by this review.

Neither task should be described as a newly discovered gap in the dyadic proof. Conversely, the successful local checks in this report should not be represented as full external validation of the paper.

## Minor comments

1. **State the logical status consistently.** The introductory description of the numerical comparison as conditional on geometric identifications is followed by an explicit statement that those identifications are discharged in Section 5. Page 26 again refers to geometric hypotheses. Prefer one formulation throughout: the height enclosure uses comparisons proved in the paper, cited results, and specified computer-assisted steps; the additional arithmetic hypotheses belong to Proposition 7.3. The present text eventually makes this clear, but its alternating terminology briefly suggests an open geometric assumption.

2. **Consolidate the finite-list extension argument.** The normal-base Chow-graph argument appears in the type-II, ternary, and dyadic discussions. A short reusable lemma stating its hypotheses would reduce repetition and make clear that finite possible *weighted cycles*, rather than finite possible abstract polarized fibres, are required. This is an organizational suggestion; the current applications contain the needed steps.

3. **Make the closed-disk coordinates explicit.** One sentence listing `T = 0, 2, 1, -27/11` for the anchors and targets would make the scope of Lemma 5.38 and Proposition 5.40 immediately visible. It would also prevent readers from confusing this argument with the strict-disc construction for the mixed entry.

4. **Separate the two valuation roles in Proposition 5.40 typographically.** The proof correctly distinguishes being a unit for the horizontal parameter valuation from having dyadic valuation zero. Use distinct notation for these valuations in the paragraph preceding the norm specialization formula. In particular, `c` is initially a nonzero horizontal residue, not yet known there to be a dyadic unit.

5. **Keep the alternative calculation visibly separate.** Section 3 already states that its fitted complex section and elliptic correction are unfinished and do not enter Section 5. Retain this qualification if the exposition is shortened; the unreplayed pilots are not an independent check of the certified determinant.

## Editorial recommendation

I recommend minor revision rather than major mathematical revision on the basis of the PDF. The requested dyadic stress test is passed by the printed argument: it treats the whole closed disk, the full finite flat kernel, the based translation data, both successive anchor limits, and the ramified norm needed to read the Gauss order. The arithmetic and numerical conclusions are also stated with the necessary distinctions.

Final acceptance should follow the separate computational and source verification described above. The paper's considerable length is justified by genuine normalization and specialization obligations, but some repeated extension arguments and inconsistent status language can be streamlined without weakening the proof.
