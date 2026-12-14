# Referee report — *sym5-fano-selmer*

**Revision reviewed:** `003fbd078345a9aeb169b9221916424d34d95866`
**Recommendation:** Minor revision

## 1. Cold assessment of identity and contribution

**Community.** The natural readership comprises arithmetic geometers working on algebraic cycles, Bloch–Kato Selmer groups and symmetric-power motives, with substantial secondary audiences in computational number theory and automorphic cohomology. The title and abstract establish this identity on p. 1.

**Question.** Can explicit algebraic cycles account integrally for a Selmer group of rank greater than one? Can a cycle also force central vanishing when the functional-equation sign is positive? The first question emerges from the opening definitions and basis statement, the second explicitly on p. 2.

**Principal theorem.** For
\[
E:y^2=x^3-x^2-77x+289,\qquad T=\operatorname{Sym}^5T_7(E)(-2),
\]
two explicitly constructed Fano cycles have étale Abel–Jacobi classes forming a \(\mathbf Z_7\)-basis of the integral Selmer lattice defined in §1. In particular its rational dimension is two. Theorem 1.1 on p. 2 identifies the computational dependence and absence of a Riemann-hypothesis assumption.

**Mechanism.** The lower bound uses Frobenius graph contractions and an arithmetic diagonal calculation on Fano surfaces. The upper bound exploits \(5=7-2\) to convert residual cohomology into a Kummer eigenspace, eliminate its class-group contribution and impose two independent equations on four unit directions. Both mechanisms become visible on p. 2.

**Scope and evidence.** Theorem 1.2 on p. 3 establishes analytically that the central order is zero or two, with equality to two conditional on either of two further hypotheses. Table 1 separates the mathematical arguments from the computations. Section 6.5 specifies the conditional inputs and §7 describes computational dependence. The results concern this curve and lattice. The leading-term conjecture remains open.

## 2. Source and coverage

I read the assembled PDF through bounded `pdftotext` extracts, including pp. 1–4 and representative passages on pp. 29, 45–46, 49–50, 54, 64–65, 71–72 and 75. I checked the assembly against the TeX, read the central arguments of §§2–5, the complete analytic argument in §6 including its subsidiary files, and the computational and concluding sections. I consulted the verification inventory, selected programs and archived outputs, and relevant passages of the supplied primary sources.

I independently recomputed selected finite-field, linear-algebra, rational and numerical checks. I verified the stated digest of the verification manifest. I did not replay the full SageMath/PARI calculations, regenerate the prime stream, exhaustively rerun the lattice search or audit every archived file. The supplied literature is incomplete. No charter was available for a calibrated comparison.

## 3. Mathematical assessment

### The integral basis

The geometric argument is convincing. The signed permutation convention accounts for the odd cohomological degrees. The projected diagonal is determined arithmetically because the surviving representations exclude the relevant ambiguity in the Hochschild–Serre filtration. The calibration by intersection degree sixteen fixes the otherwise consequential cup-product scalar. I checked the cancellation involving translations of the star maps and the normalization of the two graph contractions.

The three reported residual rows
\[
(0,1),\quad(3,0),\quad(5,2)
\]
have minors \(4,2,6\) modulo seven. I independently counted \(21,105,651\) elliptic points at the respective primes. The fixed-line enumeration and its transport remain computational inputs.

For the upper bound, I checked the evaluation–moment sequence, character identification, ordinary quotient argument at seven and treatment of multiplicative inertia at eleven. The latter matters for the passage to the discrete Selmer group. The four faithful unit directions follow from the archimedean orbits. Recomputing the projections from the archived residues at \(65731\) gives the four moments \((0,4),(0,4),(0,1),(0,4)\), independent as an equation from the recorded ordinary row \((0,2,4,4)\).

The class-group calculation is unusually substantial. I checked the regulator and index argument locally, including the determinant of absolute value \(290709\), the conservative search-bound construction, the rational contour weights and the final separation argument. In particular,
\[
\left|\mathcal H/H_0-1\right|<8.4\cdot10^{-9}
<1/22776299
\]
forces equality given the proved denominator bound. I inspected the implementation of the finite search and moment calculation without independently establishing completeness of their executed outputs. The 21,336,326-prime computation and the directed-rounding search therefore remain trusted computational evidence.

The saturation argument and Nakayama step in §5 establish the advertised integral conclusion. Section 6.10 correctly revisits the propagated discrete local conditions before deducing vanishing of the seven-primary Bloch–Kato quotient. I found no dependence of these conclusions on central vanishing.

### Analytic argument

**Sections 6.1–6.4.** The local decomposition at two gives conductor exponent twelve and sign \(-1\), while eleven gives exponent five and sign \(-1\). The archimedean sign is positive. The resulting conductor and centre agree with the subsequent contour calculation. Symmetric-power automorphy and the analytic continuation inputs remain imported results.

The Taylor normalization is correct because \(G(0)=2\). In particular the correction \((\beta^2-\beta')L(3)\) is necessary before vanishing is established. I recomputed the stated error estimates. For \(k=1\) the coefficient tail is approximately \(1.3421\cdot10^{-5}\), and for \(k=3\) approximately \(6.85\cdot10^{-8}\). The discretization and truncation errors fit the displayed budget. The finite ball sums remain computational inputs.

At \(71\) I verified the group order \(87\), the contraction coefficient \(26\bmod29\), the trace combination \(8\bmod29\), and the exact order \(29\) of \((20,32)\). The determinant test at five and restriction–corestriction justify survival in rational global cohomology.

**Alternative (P), §6.5.** I compared the fixed-prime argument with Peng’s supplied Theorem B, Theorem 5.1.8 and admissibility definitions. The interpretation of the twist as three is supported by Theorem B and the proof. The comparison hypothesis is genuinely consequential and is explicitly retained. I checked the residual image argument, Fontaine–Laffaille width, local residue orders \(14,28,28\), the inert test at thirteen and the split genericity test at twenty-three. The order-seven refinement gives prime-to-29 index in rank six. The use of Yang–Zhu concentration is consistent with the supplied statement. The contrapositive is valid under the stated fixed-prime assumption.

**Alternative (D), §§6.6–6.8.** This is a substantial separate argument. I checked the prescribed wild characters at both places over thirteen, the conjugate sign, the distinct roles of the two Frobenius lifts, and the order-seven scalar twist. The globalization argument preserves the spherical requirement above 29. I compared the relevant theta and packet statements in the available Gan–Ichino, Ichino, Chen–Zou and Peng texts. The classification, doubling, Siegel–Weil and global period inputs were not independently established.

In §6.7 the supplied split Weil comparison gives spectral containment. The reconstruction lemma supplies the missing multiplicities through distinct Hodge–Tate weights, absolute irreducibility on open normal subgroups and the trace pairing. Its bounds \(n<\ell\) and \(\ell+1>n\) are used effectively. The determinant-character argument resolves the orientation ambiguity. The odd comparison appropriately requires the stronger finite-type information.

In §6.8 I checked the geometric reciprocity and incidence formulas against the relevant supplied LTXZZ passages. The adjustments to the printed component count and excess Chern degree have mathematical justification. The fixed-annihilator argument uses the adjoint vanishing theorem with an explicit spanning test for enormous image. The compactness argument after removing moving inertia explains why the denominator cost is uniform.

At the raising prime, \(\operatorname{ord}_{29}(p^2)=7>6\) confines monodromy to the indicated entry. The proof of \(C[Z]\cap ZC=0\) uses torsion-freeness correctly. The specialization inequality
\[
k+L-m+h_0\ge L-a
\]
leaves a pairing of exponent at least \(m-a-h_0-c>0\) for every \(m>a+h_0+c\). At 29 the interval \([-3,2]\) satisfies the required duality bound \(5\le(29-2)/2\). Passing to additive characters addresses the coefficient-ring issue. I found no missing precision factor. The comparison and geometric inputs listed in (D) remain hypotheses.

Finally, the three strict twist enclosures exclude vanishing in the companion factors, conditional on their trusted arithmetic and ball computations. Artin formalism and the derivative bound then give order exactly two under either alternative.

## 4. Prioritized findings

I found no blocking or substantive mathematical defect within the coverage described.

**M1 — Minor. Section 4.3, opening field data.** The text assigns verification of \(|\operatorname{disc}M|=2^{64}7^{49}11^{36}\) to `selmer_descent_fields`. That program records the octic discriminant and the absolute degree, signature and local data of \(M\). The discriminant check for \(M\) occurs in `selmer_relative_regulator.py`, lines 122–128, using the intermediate discriminants. I recovered the stated value from that identity. Correct the certificate locator so the claim can be checked directly.

**M2 — Minor. Section 7.1, “The descent.”** The assertion that the unit rows are checked for invariance under change of torsion basis overstates the recorded control. `selmer_descent_rows.py`, lines 223–249, rotates the basis on two elements with nonzero outside valuations and verifies moment equivariance \((x,y)\mapsto(y,-x)\). K2 separately checks rescaling on the graph-prime coordinates of kernel combinations. Neither is the stated test on all four unit rows. Replace the sentence with the precise scope of these controls. The intrinsic rank calculation is unaffected.

## 5. Significance, exposition and recommendation

The combination of explicit higher-dimensional cycles, an integral upper bound and a separate conditional analytic argument is significant. The comparisons with symmetric-cube cycle constructions and numerical symmetric-fifth examples are proportionate. I found no contrary priority evidence in the supplied material, although an exhaustive novelty assessment was unavailable.

The strongest organizational choices are the early separation of the two theorems, the explicit alternatives in §6.5, and the account of shared computational dependencies in §7.4. The precision bookkeeping in §6.8 makes a particularly difficult argument evaluable.

**Minor revision.** Correct M1 and M2. The mathematical conclusions appear supported at their stated levels of conditionality within my checks. The remaining limitations concern independent replication of the large computations and verification of imported results, especially those expressly retained under (D). Neither limitation supplies evidence of a defect in the unconditional basis argument.
