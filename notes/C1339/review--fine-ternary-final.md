Referee report on *Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve*, Tavis Rudd, December 2026

**Recommendation and scope.** My recommendation is favorable revision, followed by focused verification of the computational certificates before acceptance. I found no substantive mathematical gap in the fine ternary chart, the all-trait support argument, or the passage to the two ordinary target orders in Propositions 5.35–5.37. Those arguments contain the geometric ingredients needed for their conclusions. The paper presents a conditional height computation: the full dyadic disk hypothesis G3(b) remains necessary for the diagonal entries and determinant. A referee report confined to the PDF cannot certify the large computations whose decisive output resides in the supplement. This is a limitation of this review, rather than evidence that the computations are wrong.

I checked the supplied PDF's SHA-256 and obtained

`76f4fa8a74a5b84330292c235bff585380b4170a62d274e500e9aeba47b51e85`.

The report concerns that PDF alone. I consulted no source files, supplement, project notes, earlier reviews, drafting correspondence, or outside references. I read through the mathematical text using PDF text extraction, with especially close attention to Comparisons 1–3 and the ternary argument. I independently recomputed several finite calculations from equations printed in the PDF; these are identified below. I did not independently reconstruct every imported theorem, the complete wall enumeration, the interval continuation, or the analytic quadratures. This was not a visual typesetting audit. Page references below are the printed page numbers.

**Précis and contribution.** The paper studies the arithmetic height pairing of two projected Fano-surface cycles on the fifth power of the elliptic curve 176c2. It first converts their pairing into local Haar means of rational functions attached to signed addition divisors. The finite calculation gives a single nonzero entry, namely \((496/45)\log 11\) in the second diagonal position. The dyadic contribution of these normalized target functions is zero.

The principal numerical height calculation uses normal functions on a parameter line. The substantial work lies in identifying their algebraic sources, fixing absolute additive constants, and comparing rational frames at arithmetic targets. The mixed frame is determined using an exceptional-fibre compact cup and arithmetic intersection calculation. The diagonal frames are determined using chordal and type-II limits, Tate profiles, an exact identification of a rational cusp constant, and arithmetic comparisons at three and eleven. Under G3(b), the resulting determinant is approximately \(128422088.586074980635\), and its ratio with the independently enclosed analytic leading coefficient is extremely close to the proposed rational value \(1/(2^{13}11^3)\).

The arithmetic part gives a separate conditional leading-term criterion involving the cycle index, the difference between primal and dual integral lattices, the dyadic exponential volume, and Bloch–Kato group orders. It derives the divisibility \(180\mid I\) without using the numerical agreement. It leaves rationality of the real ratio, its exact proposed value, and the remaining arithmetic data open.

This is a substantial potential contribution to explicit higher-codimension height calculations. Its significance is the comparison of named algebraic cycles, precisely normalized local contributions, and an analytic leading coefficient in a rank-two example. I cannot independently establish the priority assertions in the introduction under the stipulated restriction against consulting the literature. The paper's qualified wording about those assertions is appropriate.

**Correctness of the finite-height and normalization framework.** The distinction between the finite theorem and the later absolute height comparison is essential and is maintained in Table 1. Lemma 2.4 concerns the actual target functions and their dyadic valuation; it does not prove the full parameter-disk support hypothesis used later. The finite theorem therefore does not become conditional merely because the archimedean transport has a remaining geometric hypothesis.

The calculation retains the four ordered marking pairs, simultaneous inversion, the 32-sheet abscissa norm, probability Haar normalization, and the denominator \(2|G|=7680\). These factors are easy to confuse. I independently checked that the five printed wall aggregates on page 15 give

\[
\sum_{k=1}^{5}2^k U_k=329121792,
\]

and that the conversions on page 16 give exactly \(496/45\). This checks the aggregation and normalization of the displayed output; it does not regenerate the individual wall rows or their marked offsets. The worked local calculations and the fixed-radius degree lemma explain why inseparable lengths and coincident images must be retained. The statement that the independent wall counters share the same geometric input is also appropriate.

Section 3 is clearly separated from the transport calculation. The fitted complex theta sections and the outstanding elliptic correction there do not provide a completed independent numerical confirmation of Section 5. The paper says so explicitly. They should retain that status in any condensed presentation of the results.

**The fine ternary chart.** Lemma 5.35, pages 79–80, gives a suitable local setting for the claimed interpolation. The important input is the fine modular chart with \(xy=3\), together with the two explicit invariant functions

\[
j_R=(z+3)^3(z+27)/z,\qquad
j_C=(z+243)^3(z+27)/z^3.
\]

The valuation analysis assigns the two ordinary generic branches the values \(v_3(z)=0\) and \(6\). Their residual invariant pairs are respectively \((\bar z^3,\bar z)\) and \((1/\bar h,1/\bar h^3)\), where \(h=z/729\). For an intermediate value \(0<v_3(z)<6\), both invariants have positive valuation. Cancellation in a numerator can increase these valuations and does not defeat this conclusion.

The assertion \(z=x^6U\), with \(U\) a unit, needs the additional exclusion of horizontal cusp divisors through the good modular point. The proof supplies that exclusion by regularity of the invariants on the good modular scheme. Thus the exponent six is justified by the branch orders and factorization on the regular local surface. It is not inferred solely from a numerical relation between valuations. The argument for lifting a good trait uses the finite flat closure of the cyclic subgroup and auxiliary level structure, which is the appropriate kind of extension here.

I have not checked the exact statements and hypotheses of the cited modular-curve theorems in reference [30]. My favorable assessment of this step accepts the local-model theorem as an imported input in the form specified by the paper.

**All-trait support and the type-II specialization.** Proposition 5.36 does considerably more than identify a convenient central fibre. Its proof addresses the possible variation of special supports and translations as a trait approaches the node. The following steps are necessary and are present.

First, it extends the actual generic kernel on each good trait, including the three-primary subgroup as a finite flat group scheme. On the supersingular closed elliptic curve, the uniqueness of the subgroup of length three identifies this with the Frobenius kernel. The matrix \(B\), or its conjugate, then identifies the polarized quotient with a product of five copies of \(E_0:Y^2=X^3-X\). The identities needed here are identities of homomorphisms and group schemes; checking geometric points of the connected three-primary subgroup would not suffice.

Second, the displayed ordinates of the raw base points control the based translations. Put \(t=v_3(z)\) and \(q=v_3(z+27)\). The two good-ordinate orders are

\[
(t-2q)/4\quad\hbox{and}\quad-(t+2q)/4.
\]

Both are negative for \(0<t<6\): one has \(q=t\) for \(t<3\), \(q=3\) for \(t>3\), and \(q\geq3\) at \(t=3\). Thus the two raw points reduce to the origin. Together with the two-torsion triangle constants and the finite fibres of the transported star, this puts the affine translations in a fixed finite set. This part of the proof is indispensable; the finite linear automorphism group by itself would not control translations.

Third, the effective specialization has degree one under every projection to a pair of principal factors. Lemma 5.27 consequently makes each component a multiplicity-one translate of a subgroup graph. The graph entries are zero or elliptic automorphisms. The affine group action and a component through the origin then bound all translations. This establishes a finite list over the algebraic constant residue field, which continues to control traits with transcendental residue extensions.

Finally, the Chow-form argument on the normalization splitting the marking and twist is what connects these trait limits to successive specialization along the type-II divisor. The finite list alone would not identify a particular successive limit. Here every closed point of the exceptional graph fibre is tested by a dominating trait; the finite list makes the graph quasi-finite, and properness and normality give extension of the Chow map. This supplies the required agreement for a fixed marking and centre. Taking proper pushforwards then bounds every signed addition support by a finite union of sets of dimension at most four.

I found no missing assumption in this chain that would require reinstating the ternary support statement as a separate conjecture. This assessment uses the generic kernel identification and imported minimal-class facts stated earlier in the PDF. It does not claim an independent reconstruction of those imported geometric facts.

**Ordinary targets and reciprocal orders.** The ordinary endpoints are not traits through the supersingular node. The paper correctly treats them separately on page 82, rather than claiming that the open-edge interpolation automatically proves their values. The first endpoint uses the smooth marked cubics near \(z=-11\). The second uses the transformed reciprocal cubics near \(h=-1/11\) and the good root model at \(Z=1/h\). These provide actual proper smooth sources, with their maps extended to the good target. Their addition images have special dimension at most four. That is enough to exclude a horizontal prime through the generic point of the closed fivefold.

I independently constructed the four sextic matrices from the printed cubic equations in Lemma 5.20, using the cubic times degree-three monomials and its five derivatives times degree-four monomials. Each has 385 rows, 210 columns, and rank 210 over \(\mathbf F_3\), as claimed. Including the cubic itself is essential in this characteristic. I also checked from the displayed matrices that \(J_D^2+J_D+I=0\), that the displayed restriction satisfies \(BJ_D=\zeta B\), and that its rank over \(\mathbf F_4\) is two. Interpreting the exponent matrix in \(\mathbf Z[\zeta]\), I checked \(B^\dagger B=6I-J\). These checks support the finite algebra used in the ternary proof.

Proposition 5.37 then applies factorization at the generic closed-fibre point to the inversion product of the function. After dividing its orders by two, the formula is

\[
\operatorname{ord}(F_A)=a+(b-a)v_3(z)/6.
\]

The chordal comparison gives \(a=0\). The good type-II specialization has \(v_3(z)=3\) and residue \(c\), hence \(b=2v_3(c)\). The ordinary support tests identify the endpoint values with these same component orders. This use of the type-II residue is valid because the preceding Chow-map argument includes successive specialization; a comparison at a characteristic-zero type-II point alone would not establish it.

With the exact cusp exponent asserted in Lemma 5.34, the ordinary second-branch order of \(F_A\) is \(1074954240\). The reciprocal frame divides that order by the full isogeny degree \(3^5=243\), giving

\[
1074954240/243=4423680.
\]

This division remains the required normalization when reduction is inseparable. Counting only geometric kernel points would give the wrong answer. I also checked the separate eleven-adic conversion

\[
-7680\left(82080/243+496/45\right)=-2678784.
\]

The signs and the distinction between a mean valuation and a scalar relative to the old target frame are consistent with the printed formulas.

**Computational evidence and remaining substantial verification.** The main item I cannot certify from the PDF is the transition from explicitly described algorithms to their large certified outputs. This affects several exact assertions, not just the number of displayed decimal places.

In particular, Lemma 5.34 identifies \(c\) using its rationality, prime support, a coarse exponent bound, an absolute Haar comparison, a very small continuation interval, and a lattice exclusion. The logic of this argument is sound. The tiny interval alone does not determine \(c\). The lattice integers, unimodular transformation, rational right inverse, and inequalities giving the exclusion are located in the supplement. I did not inspect them. Consequently my check of \(4423680\) verifies the conversion from the asserted exponent, rather than independently establishing that exponent.

The same limitation applies to the exact source-polynomial isolation, the complete eleven-adic residue recurrence, the full wall enumeration, and the outward-rounded continuation and analytic sums. The paper gives useful mathematical bounds and distinguishes exact compatibility from a small numerical residual. In particular, the Betti-class existence argument precedes the monodromy fit, and the fit is not presented as proving existence merely through a small residual. Those are important strengths of the proof structure.

A final acceptance decision should include a computational referee's verification of the identified artifacts and their mathematical inputs. The most important checks are the source denominator and isolation, the compact-cup recurrence and integer reconstruction, the cusp-exponent lattice exclusion, propagation of continuation errors, and the analytic quadrature error bounds. Reaggregating saved outputs alone would not address all of these. Table 3 already makes a useful distinction between replay, regeneration, and shared geometric input. The restriction of this review to the PDF prevents that further verification; it should not be described as having occurred.

**Conditional claims.** The following distinctions should remain explicit in the final version.

The finite-height formula of Theorem 1.1, the mixed-frame correction, and the ternary and eleven-adic diagonal orders are asserted as proved, with the stated imported and computational inputs. G3(b) concerns uniform arithmetic support throughout the full dyadic disk, including the anchor limits. The strict-disc mixed calculation in Lemma 5.22 does not settle that larger diagonal hypothesis. Proposition 5.41's diagonal entries and determinant, and the comparison of that determinant with \(\kappa\), retain G3(b).

The analytic enclosure of \(\kappa\) has no height hypothesis. Its sharper version additionally uses the imported central vanishing result. The exact arithmetic criterion of Proposition 7.3 has its own realization, nondegeneracy, finite-index, and finiteness assumptions. Substitution of \(q_0\) requires exact equality, which the real interval does not prove. The conclusion about \(j_5=1\) additionally requires square order at five. The unknown dyadic volume and global data remain unknown. None of these distinctions is removed by the numerical agreement.

I independently reproduced the recognition counts \((29,147,1591)\) for reduced fractions and \((13,29,491)\) for dyadic orbits at the three stated cutoffs. I also checked the printed determinant centre divided by \(2^{13}11^3\), which lies at the reported analytic value. These are consistency checks. The coverage calculation is a statement about the specified log-uniform model and bounded search; it supplies neither a denominator bound nor a probability that the conjectural equality is true. The paper appropriately acknowledges this.

**Revisions and minor issues.** I request the following clarifications. None is a demonstrated counterexample to the central ternary result.

1. In Lemma 5.35, specify the target of the assertion that auxiliary full level four is finite étale away from two. The natural statement is over the relevant modular stack. A forgetful map to a coarse modular curve is not generally étale at elliptic points. The intended fine-chart argument is understandable, but the current sentence leaves this distinction implicit precisely where the ramification underlying the exponent six matters.

2. In Proposition 5.37, write the inversion product explicitly as \(F_A\,[-1]^*F_A\). The phrase “simultaneous inverse pullback” can be read as the reciprocal of a function. State that the exponents in the factorization are divided by the degree-two product before assigning \(a,b\). This will make the factor-of-two calculation readily auditable.

3. Add a short endpoint table displaying \(z=-11\), \(w=-729/11\), \(h=w/729=-1/11\), the two ordinary \(F_A\)-orders, and the subsequent division by 243 for \(F_B\). The existing proof is correct on this point, but notation reuses the direct parameter on the reciprocal branch and spreads the normalization across several pages.

4. Give a compact dependency table for the exact integer \(v_3(c)=537477120\), including a directly identifiable certificate for the logarithm lattice exclusion and its input bound. It would be especially useful to print the short final rational inequalities or a small certificate summary in the article. This would help readers distinguish the independently specified geometric input, the interval computation, and the exact integer conclusion. The current reference to the external certificate is a limitation for a PDF-only audit, rather than a logical proof gap if that certificate is supplied and verified.

5. Keep the wording “conditional numerical comparison” prominent wherever the determinant or the proposed rational quotient is summarized. Table 1 and the abstract do this well. The residual dyadic hypothesis should remain stated with its universal quantifier over traits and anchor limits; shortening it to agreement on a few good fibres would materially weaken the assumption actually used.

The long series of propositions is mathematically motivated, but a reader must repeatedly distinguish the ordinary diagonal function, the reciprocal tensor frame, and the final target-normalized functions. A brief notation table containing their divisors, scalar normalizations, norm degrees, and current hypotheses would improve readability more than another narrative summary.

**Independent verdict.** The fine ternary part withstands this review. The printed proof supplies all-trait control, fixed translations, the type-II successive-specialization argument, separate ordinary endpoint models, and the full reciprocal degree. My independent finite checks agree with its numerical outputs. I found no precise mathematical error requiring those claims to be weakened to a new ternary hypothesis.

I support publication of the conditional results after the clarifications above and satisfactory computational verification. I do not regard the present report as a certification of the complete computer-assisted theorem, since the defining constraint of the review excluded the artifacts required for that certification. The full dyadic disk input and the exact leading-term equality remain open exactly where the manuscript says they do.
