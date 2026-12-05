# Referee report

**Manuscript:** Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, December 2026 draft, 120 pages.

**Inspected PDF:** `/home/tavis/src/othello/papers/sym5-fano-heights/sym5_fano_heights.pdf`

**SHA-256:** `66c622bcd57eca68faa212718c0acd35734da03135080e6e6b1bbb5fe7c89c28`

**Scope:** This is a fresh review using the PDF as its sole mathematical source. I have not consulted the companion manuscript [46], the computational supplement, source files, previous reviews, or the web. Small exact and finite-field calculations below were reconstructed from equations printed in the PDF. References to numbered results and pages refer to this PDF. I distinguish an argument that is coherent given its cited inputs from independent verification of those inputs.

## Recommendation and principal assessment

My recommendation is **minor revision for the incorporated reciprocal-family result, Proposition 9.3**. I recommend retaining it. I find no fatal mathematical defect in its progression argument or its density argument. In particular, the density conclusion is supported by an additional finite-cover argument; it is not inferred merely from the existence of one congruence class. The proof also addresses good reduction at seven for rational parameters with denominators divisible by seven, an essential point that would otherwise leave a serious gap.

For the manuscript as a whole, this is a **favorable but qualified report**. The mathematical architecture is substantial and potentially important. Acceptance of its computer-assisted height theorems should also require independent examination of the cited geometric inputs and the archived certificates. That examination is outside this PDF-only assignment. This limitation is not a demonstrated error in the manuscript, and I do not regard the mere use of a supplement or companion paper as a defect. The present report should not be represented as a completed verification of the 45-digit height comparison.

The main revisions I request concern the uniform scope of local hypotheses, the precise open parameter scheme and specialization argument in Proposition 9.3, and the presentation of the manuscript's several independent conclusions. These are specified and ranked below. No counterexample to a stated result was found.

## Contribution, significance, and organization

The manuscript studies two explicit codimension-three cycles on the fifth power of the elliptic curve 176c2. Its principal computational claim is that the normalized finite height matrix has only one nonzero entry, namely `(496/45) log 11` in the second diagonal position. A much larger argument transports normal functions and identifies their arithmetic frames, giving an enclosure of the full determinant

`R = 128422088.586074980635318793783315941915482021260578917411262 ± 3.89 × 10^-52`.

An independently constructed analytic enclosure then places the ratio `L''(3)/(2ΩR)` within the stated relative error of `1/(2^13 11^3)`. The paper also computes the dual lattice index at five in rational rank two, proves a conditional square-order result at five, gives an explicit conditional leading-term criterion, and extends the cycle construction to a density-one set of rational parameters.

These are distinguishable contributions. The finite height calculation, the absolute archimedean comparison, and the arithmetic criterion each have their own dependencies. The opening status table and the supplement table are useful precisely because they acknowledge this distinction. Section 3's unevaluated alternative diagonal construction is explicitly separated from the calculation that produces Proposition 5.44. Likewise, the text correctly keeps rationality of the real quotient, equality with the proposed rational value, the remaining dyadic volume, and the remaining global indices open.

The novelty claims on page 2 would be significant if confirmed, but this restricted review cannot establish priority. The manuscript is considerably broader than its title suggests: Section 5 alone occupies most of the paper, and the density theorem is a substantial arithmetic conclusion appearing only at the end. The introduction should mention Proposition 9.3 and explain its independence from the numerical height comparison. This would make the mathematical contribution much easier to assess.

## Detailed examination of Proposition 9.3

### The family and normalization

Section 9 defines

`z = (5u² − 729)/(u² − 5)`, `w = 729/z`, and `E_u = E_z`.

The two cycles use the two markings of each Fano source, the direct degree-three isogeny on the first source, and the reciprocal transport with scale `3u/z` on the second. The half-trace convention agrees with projecting the full trace: since `Π[-1]_* = -Π`, the factor two from `Y - [-1]_*Y` cancels the displayed half. This is consistent with the normalization used earlier in the paper.

All projector and trace denominators used here are prime to seven. Consequently the use of integral seven-adic classes and their reductions is plausible and internally consistent. The exact comparison with the named integral Abel–Jacobi classes is imported from [46, Proposition 2.6]; I have not independently verified that reference. The manuscript should retain a precise statement that it is these same normalized classes, rather than arbitrary nonzero multiples, that are specialized.

### The progression

The product of the three primes is exactly

`5 × 23 × 97 = 11155`.

Thus `u = 7 + 11155n`, for integer `n`, satisfies all three congruences. The exclusion of points outside the smooth open removes only finitely many parameters. The nonconstant rational function `j(E_u)` then gives infinitely many distinct geometric elliptic isomorphism classes along this progression: a nonconstant rational function has finite fibres. This conclusion does not assert any density in a height ordering of elliptic curves themselves.

The roles of the three primes are different and should be stated prominently. Primes 23 and 97 give the two independent graph evaluations. Prime five kills global invariants in the residual representation and hence integral cohomological torsion. It is not a third graph row.

For the seed, the rows printed in the PDF are `(0,1)` and `(3,0)`. Their determinant is `-3 = 4 mod 7`, as claimed. At the two graph primes the imposed congruences preserve the reductions of `z`, `w`, and the reciprocal scale, with invertible relevant denominators. Provided the cited smooth models and graph-specialization theorem apply, the transport of these evaluations is a valid argument. Equality of elliptic traces alone would not suffice, but the manuscript explicitly asserts equality of the marked geometric data, including the maps and transports.

I independently counted the seed elliptic curve over the field of five elements from the displayed equations. It has nine points, so its trace is `-3`. Forming the fifth symmetric power of the Frobenius matrix and twisting by `5^-2` gives

`det(1 − F_5 | Sym^5 E[7](-2)) = 1 mod 7`.

This verifies the small arithmetic input used to eliminate invariants, independently of [46]. Since a nonzero invariant in `V_u/T_u` has an invariant multiple of order seven, vanishing of `M_u^{G_Q}` implies `(V_u/T_u)^{G_Q}=0`. The exact coefficient sequence therefore injects integral cohomology into rational cohomology. A rational relation can be scaled to integral coefficients with at least one coefficient a unit; reduction contradicts the two graph rows. This part of the argument is correct.

### The finite local conditions

The seven-adic calculation is a strong and necessary part of the proposition. For a reduced fraction `u=a/b`, set

`D=a²−5b²`, `N=5a²−729b²`, `P=a²−27b²`.

If `b` is a seven-adic unit, their vanishing modulo seven would require respectively the nonsquares `5`, `3`, and `6` to be squares. If seven divides `b`, coprimality makes `a` a unit and again all three expressions are units. Thus the printed claims that `z=N/D`, `z+27=32P/D`, and `d=-704/D` are units are correct.

The change of variables gives the displayed integral short equation with discriminant

`2^12 3^12 z³(z+27)²d^6`.

I checked this discriminant identity directly from `-16(4A³+27B²)`. It is a seven-adic unit, even when seven divides the denominator of `u`. Therefore there is no hidden restriction to seven-integral parameters, and no need to impose `u ≡ 7 mod 7`.

The passage from cycles on the smooth proper fifth power to the rational finite condition uses the good-reduction regulator theorem [44]. This is an imported theorem, not an elementary consequence of good reduction alone. The argument as printed states the relevant smooth proper model, codimension, and projector. It is appropriately aimed at rational finite local conditions; it does not claim residual Selmer conditions without propagation.

The assertion `H¹(Q_p,V_u)=0` for every finite `p≠7` is compressed into a reference to [46, Proposition 4.1(1)]. Because the present proposition ranges over every rational parameter, the scope of that reference matters. A result proved only for the particular curve 176c2 would not by itself justify the family-wide assertion. The assertion is consistent with the standard argument for this odd symmetric power: after a finite extension, potentially good reduction gives vanishing of the relevant invariants by weights; in the split multiplicative case the invariant line of the twisted fifth power has Frobenius eigenvalue `p³`, and the dual representation gives the corresponding vanishing for degree two. The local Euler characteristic then gives degree-one vanishing, and restriction to a finite extension is injective with rational coefficients. I request that the paper state this uniform argument, or explicitly quote a version of [46] that already has that scope. This is a short repair, not a counterexample.

At the real place the order of the Galois group is invertible in the coefficient field, so there is no further degree-one obstruction. Subject to the cited regulator theorem and the stated uniform local vanishing, the progression establishes independence in the rational Bloch–Kato Selmer group, not merely in global cohomology.

### Density one

The density assertion has a logically separate proof. Its essential steps are present:

1. Spread the actual two cycles over an open parameter scheme containing the seed.
2. Use the relative projector to leave only the degree-five geometric row. The degree-six cycle classes then give two classes in `H¹(U,M)`, compatible with fibre specialization.
3. Package two representing cocycles and the linear action into the finite image `G` inside `(M_* ⊕ M_*) ⋊ GL(M_*)`.
4. Use seed independence to show that the two classes on `G` are independent. Use the seed Frobenius at five to show that the linear fixed space is zero.
5. At every rational specialization whose image is all of `G`, inject these classes into the specialized Galois cohomology and repeat the integral-to-rational argument.
6. Apply quantitative Hilbert irreducibility to bound the specializations with smaller image.

I find this mechanism sound. In particular, a coboundary relation on `G` would pull back to a relation at the seed. Inflation in degree one is injective for the surjection from the specialized absolute Galois group onto `G`. Full image also preserves the absence of linear invariants, so the proof does not lose the integral-to-rational step when it leaves the three-prime congruence neighbourhood.

There is no apparent requirement that the finite cover be geometrically connected. The arithmetic image and its constants are already included in `G`. Taking a primitive element of the finite **Galois** extension is a convenient way to translate full image into irreducibility: the generic permutation action on its conjugates is regular, and a subgroup is transitive in this action only when it is the whole group. This elementary explanation should be added. For a general non-Galois cover, irreducibility of a specialization would not by itself establish equality with a prescribed larger group.

The stated exceptional bound is `O(H^(3/2) log H)` among a set of rational parameters of cardinality comparable to `H²`. Their quotient tends to zero. The complement of a nonempty Zariski open contributes only finitely many rational points. Thus the conclusion is density one for the explicitly defined parameter height. The theorem cited for the quantitative estimate is [64, §1.1, Theorem 1.2]; I have not checked its original statement or its precise conventions. The rate remains an imported input in this review.

The proof need not exhibit equations for the potentially enormous cover merely to obtain an asymptotic theorem with a cover-dependent constant. It does not supply an effective threshold for the density statement or a practical decision procedure for every parameter, and should not be advertised as doing so. Nor does it prove that every rational parameter works, that the Selmer dimension is exactly two, that the two cycles form a saturated basis, or that the corresponding central value vanishes analytically.

### Relationship with the named examples

Neither named example in Proposition 9.1 is a consequence of the displayed three-prime hypothesis of Proposition 9.3. This is not a contradiction: Proposition 9.1 gives separate certificates.

| Parameter | Reduction at 5 | Reduction at 23 | Reduction at 97 | Relation to Proposition 9.3 |
|---|---:|---:|---:|---|
| `7` | `2` | `7` | `7` | Seed |
| `3/2` | `4` | `13` | `50` | Fails the displayed congruences |
| `78/25` | Nonintegral | `-7` | `7` | Fails the condition at five and uses the opposite sign at 23 |

For `u=3/2`, substitution gives `z=261` and `w=81/29`. Direct point counting from the printed elliptic equation gives 168 and 231 points at 167 and 223. Each order is divisible by seven exactly once. The stated graph rows have determinant `20 = 6 mod 7`. I verified the elliptic point counts, but not the graph rows themselves: those require the cited geometric graph formula and its evaluations.

For `u=78/25`, the congruences `u=-7 mod 23` and `u=7 mod 97` are correct. Changing the sign of `u` leaves `z,w` fixed and changes the sign of the reciprocal transport. Since the projector is odd, this changes the second cycle's graph evaluation by a minus sign. Thus the displayed rows `(0,-1)` and `(3,0)` have determinant `3 mod 7`, consistent with the argument.

I also reconstructed good models at eleven from the family equation. The Frobenius traces are respectively `0` and `-6`, and the twisted fifth-power determinants `det(1-F_11)` modulo seven are respectively `6` and `4`, agreeing with Proposition 9.1. Thus the independent invariant-killing step for these two examples is arithmetically confirmed.

The density-one theorem by itself does not certify a specified exceptional candidate. The separate examples remain useful. Proposition 9.2 supplies only an interval containing zero; the explicit statement that exact central vanishing remains open is correct. Its conductor, bad Euler factors, coefficient generation, and certified tail were not independently checked here.

## Assessment of the main height and arithmetic arguments

Several features make the main argument more credible and better delimited than a numerical fit alone would be.

First, the paper fixes the scalar of a rational function at its finite places before attaching numerical local means to it. It retains mapping multiplicities and distinguishes full traces from single markings. The conversion of the wall sum to the finite height is arithmetically consistent: the printed sum `329121792`, division by `4×243`, the subsequent factor `-1/4`, and multiplication by `-1/7680` give `496/45` with the stated sign. This confirms the scalar accounting conditional on the enumerated wall sum and geometric coverage; it does not independently verify all 11,520 rows.

Second, Section 5 distinguishes an exact geometric source from a numerical monodromy fit. The integral denominator and branch values precede coefficient isolation. On pages 93–94 the paper explicitly explains why an arbitrarily small residual in an overdetermined system would not establish compatibility, and supplies a geometric existence argument before using the interval solve. That distinction is mathematically essential. The analogous isolation of the type-II exponent uses a stated prime-support and size bound before a lattice exclusion. The numerical conclusions therefore rest on substantial geometric hypotheses and arithmetic separation, not just agreement of decimal expansions.

Third, the harmonic comparisons identify curvature, additive periods, boundary behaviour, and an absolute anchor. Matching derivatives or a zero arc alone would leave an undetermined additive term; the manuscript recognizes and addresses that issue. The mixed arithmetic scalar and the two diagonal scalar corrections are central to the claimed absolute heights. The arguments concerning finite flat kernels and based translations at two and three are not routine numerical details: they are among the most technically consequential parts of the paper and deserve specialist scrutiny.

Fourth, Proposition 6.1 separates the analytic enclosure that does not use central vanishing from the sharper enclosure that does. Section 8 correctly states that an interval containing the proposed rational number proves neither rationality nor equality without an independent denominator bound. Its logarithmic coverage calculation is explicitly conditional on a model for accidental proximity, not a probability that the conjecture is true. The distinction between the original search through height 1000 and the refined minimum height 2025 is also explicitly recorded.

Finally, the index calculation at five has a separate specialization at 181. The printed fixed-point residues give `1/(-1) + (-1)/(-4) = 3 mod 5` for each marking, so their sum is nonzero. The proof does not simply infer the index from the real quotient. Given the imported Selmer and duality inputs, the passage from a one-dimensional kernel and a nonzero class to `[S:S']=5^(r-1)` is coherent. The square-order assertion requires the finiteness assumptions actually stated in Theorem 7.2. The leading-term criterion of Proposition 7.9 keeps additional realization and finiteness assumptions separate, and substitution of `I=180N`, `J=5·2^j2`, and `q=q0` does give `N²/s=2^(10+k2+j2)`.

These observations support the architecture, not blanket certification of all intermediate claims. In particular I have not independently verified the external geometric identifications, the finite flat specialization arguments in all characteristics, the ordinary local determinant formulas at three and five, or the high-precision interval certificates. The absolute determinant enclosure cannot be recovered from the rounded entries printed in Proposition 5.44; the manuscript correctly says that it uses the unrounded balls in the supplement.

## Ranked essential revisions and acceptance checks

**No fatal mathematical defect was established in this review.** The following list distinguishes matters needed to complete the verification from limited revisions to the exposition; it should not be read as a list of disproved claims.

1. **Independent verification of the main computer-assisted theorem — acceptance check, highest priority.** The exact source and frame comparisons are mathematically upstream of the numerical work. The cited supplement must be checked at the digest printed on page 112, with both input generation and interval propagation examined. Reaggregating retained tables is not equivalent to independently establishing their marked geometry. Table 3 already recognizes this; the editor should obtain an audit matched to those dependencies. This PDF-only report cannot supply it.

2. **Uniform local vanishing in Proposition 9.3 — short essential clarification.** State why the assertion for every `p≠7` holds throughout the family, including bad-reduction fibres, rather than relying on an unexplained extension of a result cited from the single-curve companion. The brief potentially good / potentially multiplicative argument above would suffice, with conventions made explicit.

3. **Fix the open and the spread once — short essential clarification.** Specify a nonempty Zariski open `U` containing seven on which the elliptic scheme, marking covers, proper smooth Fano sources, transported maps, and projected relative cycles are available. Make explicit that any necessary shrinking retains the seed. Explain that specialization of the projected Leray edge is the reduction of the same named integral cycle class. Most of this is already in the proof, but collecting it into a precise setup would remove avoidable ambiguity. An enormous list of bad parameters is unnecessary.

4. **Make the Hilbert specialization criterion explicit — short essential clarification.** Add the regular-action explanation for the primitive element of the Galois extension, and state the quantitative theorem in the exact rational-height form used. Separate the finite set of poles and discriminant zeros from the quantitative exceptional set. This would make the density assertion checkable without reconstructing unstated conventions.

5. **State the relation between examples and the family theorem — explanatory revision.** Add one sentence that Proposition 9.1 certifies two points outside the displayed congruence neighbourhood. Write `n∈Z` in the progression. Do not suggest that density one alone verifies these named examples or gives exact Selmer rank.

## Editorial remarks

- The title and abstract should acknowledge the absolute height comparison and the family Selmer lower bound, or the introduction should explain why a paper advertised as a finite-height computation contains these additional major results.
- Section 5 would benefit from numbered subsections corresponding to the three comparisons and a compact dependency diagram. The existing status tables are helpful, but many important lemmas are buried in a very long section with only two numbered subsections.
- Replace the malformed reference on page 114, `[46, §3, Proposition The three rows]`, by a stable numbered citation. Check other references that cite an unnamed paragraph as though it were a theorem.
- Define the open in Proposition 9.3 directly rather than solely by referring to a smooth open introduced many pages earlier. Keep the coefficient prime seven separate from the three congruence primes in the wording.
- Section 3's fitted theta integration and the old sampling precision figures are explicitly not used in the determinant proof. Consider shortening this material or moving it to an appendix so that it does not obscure the successful method.
- The closed dyadic disk and the two strict dyadic discs play different roles. A short reminder at the beginning of each relevant comparison would help readers follow which support statement is being used.
- The phrase “with every geometric input ... proved” in the abstract should be read together with the imported-input table. Consider “using the cited geometric inputs and the comparisons proved here,” which states the dependency more directly without diminishing the result.
- Preserve the careful distinction between an observed rational candidate and an exact arithmetic identification. The unresolved volume and lattice factors are material mathematical limitations, not merely details awaiting more numerical precision.

## Final recommendation on the incorporated result

Proposition 9.3 is a worthwhile addition and, on the evidence available in the PDF, its proof is mathematically coherent. The arithmetic progression, the removal of seven-adic denominator restrictions, the finite cocycle cover, and the density normalization all withstand the checks above. The named examples are consistent with the theorem and are independently certified within the manuscript's stated framework. I recommend retaining the proposition after the short clarifications requested, while keeping its conclusion exactly at the stated level: two independent rational seven-adic Selmer classes for the specified congruence neighbourhood and for density one by rational parameter height. No conclusion of exact rank, saturation, central vanishing, or an exact leading-term identity follows from it alone.
