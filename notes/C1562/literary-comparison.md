# Comparative referee report

## Inferred reader, question, result, mechanism and boundaries

**Reader.** An arithmetic geometer familiar with algebraic cycles, étale Abel–Jacobi maps and Bloch–Kato local conditions. The analytic argument additionally demands considerable expertise in automorphic representations, unitary Shimura varieties and integral nearby cycles.

**Question.** Can explicit algebraic cycles account for an entire Selmer group of rank greater than one for a symmetric power of an elliptic curve, and can one establish the predicted equality with the analytic order?

**Principal result.** For \(E=176\mathrm{c}2\), two explicitly constructed Fano cycles on \(E^5\) give a \(\mathbf Z_7\)-basis of the integral Selmer lattice of \(\operatorname{Sym}^5T_7(E)(-2)\). A claims analytic order exactly two unconditionally. B establishes order zero or two unconditionally and gives two conditional arguments for exact order two.

**Mechanism.** Frobenius graph intersections detect independence, an induced-representation descent and certified relative class-number calculation establish the upper bound, and a separate specialization at 29 supplies the obstruction to central nonvanishing over a biquadratic field.

**Boundaries.** This is a computer-assisted result for one curve and a specified lattice. The geometric independence statement is stronger than independence in rational Selmer cohomology. The discrete Selmer conclusion uses propagated local conditions. The real height determinant and the leading-term conjecture remain separate questions.

## Summary and contribution

The arithmetic result is substantial. The authors construct cycles from two arithmetic members of an icosahedral pencil of cubic threefolds, using incidence maps to elliptic curves, subtraction of the inverse surface, a signed projector and descent by half-trace. The resulting classes admit both a geometric detection method and an independent arithmetic upper bound.

The most attractive feature is how these arguments meet. The lower bound detects classes modulo seven, while the upper bound controls the reduction of the actual Selmer lattice. Consequently the short Nakayama argument on p. 36 of both manuscripts genuinely proves an integral basis. Proposition 5.3 also extracts an interesting geometric consequence using the Hodge structure of the symmetric fifth power.

## Significance and scope

The comparison with Buhler–Schoen–Top and the other related work on pp. 3–4 makes the significance intelligible. The combination of explicit higher cycles, rank two, saturation and an independently certified upper bound warrants serious journal consideration even without an unconditional analytic equality. I would retain the qualified priority claim on p. 4, subject to specialist bibliographical review.

The analytic result would considerably enlarge the contribution. Its logical status therefore matters greatly. B's distinction between the arithmetic theorem and the conditional analytic equality is a material advantage for both readers and editors.

## Correctness and major comments

### 1. The arithmetic argument is persuasive in the portions checked

Lemma 3.5 (both, p. 15) is particularly good. Equality of geometric diagonal classes could leave an arithmetic Hochschild–Serre ambiguity. The authors identify that ambiguity and eliminate it through the absence of \(W\) from \(cH^2\). This is precisely the inference I needed before trusting the fixed-line calculation.

B gives a better account of the degree-four map in the calibration argument (Lemma 3.3, p. 13). The general secant, Bertini argument, tangent hyperplanes along the base line and exclusion of the residual nodes explain why the four transversals recover the selected lifts. A compresses these points into assertions.

The descent is likewise convincing in outline and in the sampled local arguments. Proposition 4.7 distinguishes the valuation-restricted Kummer space from the full eigenspace. Lemma 4.8 explains why the ordinary condition kills evaluation on the distinguished line. The two rows of Proposition 4.9 have the stated nonzero minor. In Corollary 4.21 (p. 35), the bound \(8.4\cdot10^{-9}\) is comfortably below the separation \(1/22776299\). This last inference is elementary, decisive and well presented.

### 2. A's unconditional analytic claim is insufficiently supported

A's abstract, README lines 31–33, Theorem 1.2 (p. 2) and Table 1 (p. 3) all communicate an unconditional double zero. Yet §6.5 (p. 43) acknowledges Peng's Hypothesis 3.2.3 and the issue with its supporting comparison.

A undertakes a substantial replacement argument. I cannot certify that it removes the dependencies required for the unconditional conclusion. In particular, the paragraph beginning “Globalization and the fixed level” (pp. 43–44) moves from local repairs and a multiplicity formula to a prescribed global equal-rank theta lift with a very compressed nonvanishing justification. Theorem 6.7 (pp. 46–49) then requires packet identification, spectral containment and precise multiplicities for congruent contributors. The status and applicability of the classification inputs deserve explicit treatment.

B §6.6 (p. 45) identifies the outstanding classification dependency, including the twisted weighted fundamental lemma, and retains it as a hypothesis. This is a more defensible editorial position on the evidence supplied. I would not accept A's unconditional formulation.

### 3. B separates the two analytic arguments effectively, but should sharpen their hypotheses

B Theorem 1.2 and its explanation on p. 3 are particularly successful. The reader learns why the sign leaves a genuine question, why 29 matters, and why the reducible odd representation causes difficulty.

Route (P), pp. 43–45, correctly emphasizes that a cofinite assertion about coefficient primes cannot establish admissibility at the particular prime detecting the cycle. Table 6 and the accompanying arguments make the local tests inspectable. The distinction between a nonzero integral specialization at 71 and a nonzero rational global class is also much clearer in B (pp. 41–43). The determinant at 5 excludes global invariant torsion, while restriction and corestriction preserve nonvanishing over \(F\).

Nevertheless, (D) on p. 43 remains a collective reference to three long subsections. I recommend a numbered list of the exact imported assertions, identifying their use and the levels and coefficient rings concerned. For example, p. 52 explicitly assumes the cohomological inputs of Yang–Zhu and DvHKZ, whereas p. 45 applies Yang–Zhu in the admissibility argument. Clarify the common dependencies of the routes and which cited results are being accepted as established.

The opening of §6.4 (p. 41), “Nonzero central value over \(F\) would produce a unitary period”, should explicitly anticipate (D). Theorem 6.4 itself requires neither route.

### 4. The integral reciprocity argument merits the additional space

This is the strongest reason to prefer B beyond its more careful claims.

In A, pp. 55–56, the functional \(\ell_f([x])=\langle\nabla x,f\rangle\) is introduced directly on the specialized potential cokernel. The subsequent assertion that the odd eigenconditions hold on the period vector leaves a serious convention issue. In a bilinear trace pairing, moving a Hecke operator across the pairing introduces its transpose. At split places this can change the eigencharacter. B §6.8.1 (p. 58) explicitly constructs the conjugated vector and checks the transpose convention.

B also reduces the odd comparison to what the proof uses (Theorem 6.8, pp. 52–57). The argument with the central order-seven scalar, the six-dimensional bound and the transitive wild characters explains how spectral containment yields the required projection. The distinction between containment and multiplicities is essential.

The fixed annihilator in Lemma 6.11 (pp. 61–63) and the exponent argument on p. 71 deserve preservation. In particular, B explains why extending the boundary functional into \(K/\mathcal O\) need not preserve Hecke equivariance, how the operators recover the required character, and why a quotient of length \(j<m\) still suffices. These are valuable non-obvious inferences.

I request specialist verification of Lemma 6.13 (pp. 67–70), especially the equivariant supported-cone construction and passage to integral coefficients. On p. 64, specify the common finite étale torsor and justify the asserted free transitive action on its geometric components. That property needs the particular construction. The exactness of descent without division by the group order depends upon it.

## Exposition, organization and rendered evidence

B's 86 pages against A's 69 are largely justified. Its explicit local construction at 13 (pp. 47–48), split auxiliary test (p. 49), and six subdivisions of §6.8 make the difficult argument substantially more checkable. The instruction on p. 43 allowing readers following (P) to proceed to §6.9 is useful and works in the PDF.

A does have a useful advantage in its constants and comparison tables (pp. 51, 55). B would benefit from a compact replacement listing \(a,h_0,h_1,c,L,m,j\), their definitions and their dependence on the moving prime. This would be preferable to shortening the proofs.

The rendered computation tables are legible but dense. A Table 9 (p. 61) omits the two-trace computation. B Table 7 (p. 76) supplies a useful linked caption directing readers to §7.1 (p. 77), although the programs still deserve their own rows. The `cm_transfer` entry links to Theorem 1.2, where the twist intervals are absent. Link directly to §6.9, p. 73. Both PDFs target table captions near the foot of the page, which makes navigation less convenient at enlarged viewing scales.

The distinction between producers, verifiers and controls is excellent. I checked selected archived outputs and their manifest hashes, including the derivative, twist intervals, incidence records and Hecke enclosure. They agree with the printed evidence. I did not replay the producers or independently certify the external comparison theorems.

## Minor comments

- Both READMEs (A lines 64–68, B lines 65–69) incorrectly describe \(M\) as degree 48 **over** \(K\). It has absolute degree 48 and relative degree six. Both also assign the four-unit description to the unrestricted eigenspace. Use B's introduction, p. 2, which correctly imposes the valuation conditions.
- A p. 24 identifies the computed local logarithm with \(\mathrm{loc}_7([u]_\theta)\), despite \(u_\theta\) representing \(-[u]_\theta\). B corrects this and the corresponding moment convention. The kernel is unaffected.
- A p. 64 claims that the imaginary part confirms use of the same character, then identifies two different characters. B p. 79 correctly distinguishes the common \(L\)-value from its conjugate.
- B derives the conductor exponents at 2 explicitly on p. 38. Reconcile this with Table 1, the “only inputs that are computed” statement on p. 39, and the Tate-algorithm description on p. 78.

## Editorial recommendation

**Prefer B, with major revision and further specialist refereeing.** The arithmetic contribution merits publication consideration independently. B presents a substantially more credible account of the analytic dependencies and gives the adjacent reader a realistic opportunity to follow the integral argument. Acceptance should require a precise dependency statement, resolution of the identified evidence discrepancies, and specialist scrutiny of the conditional comparison and supported-boundary arguments. The additional length earns its place principally through those arguments.
