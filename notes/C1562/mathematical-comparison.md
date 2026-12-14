# Independent comparative referee report

## 1. Inferred reader, question, result and mechanism

**Intended readership.** Specialists in arithmetic geometry, automorphic representations, algebraic cycles and the Bloch–Kato conjecture. The arithmetic argument is accessible to a considerably wider readership than the unitary-group argument.

**Question.** Can one exhibit a symmetric fifth power whose central order and Selmer rank are both two, with explicit geometric generators of the integral Selmer lattice?

**Principal result.** For the elliptic curve \(E:y^2=x^3-x^2-77x+289\), both manuscripts give a computer-assisted basis theorem for
\[
T=\operatorname{Sym}^5T_7(E)(-2),\qquad V=T[1/7].
\]
Two Fano cycles generate the full inverse image of \(H_f^1(\mathbf Q,V)\) in integral cohomology. The analytic conclusions differ substantially. A proves that the central order is zero or two, and establishes two under either of two explicit assumptions. B asserts two unconditionally.

**Mechanism.** Frobenius correspondences detect the cycles independently modulo seven. A separate residual descent supplies the upper bound. A further specialization at 29 feeds a unitary-period and reciprocity argument for central vanishing.

**Boundaries.** This is a result for one curve and specified lattices and local conditions. Neither manuscript establishes the general rank-two conjecture or the complete conjectural leading-term formula. The distinction between a numerical enclosure and an exact central zero is decisive.

## 2. Summary, contribution and significance

The arithmetic theorem is substantial enough to merit publication independently. The particularly attractive feature is the combination of explicit higher cycles, an integral independence calculation and a descent whose class-group obstruction is eliminated without a Riemann hypothesis. The two special members of the icosahedral pencil yield a remarkably concrete realization of a difficult motivic prediction.

The integral conclusion adds considerable value. The argument also gives vanishing of the seven-primary Bloch–Kato Shafarevich–Tate group for the propagated local conditions (A §6.10, B §6.8). The qualifications concerning those conditions and the conjectural leading term should be retained.

My assessment rests on the manuscripts, rendered passages, selected computational evidence and targeted checks against the supplied sources. I have not independently rerun the complete computational certification.

## 3. Correctness and major comments

### 1. Central vanishing and the fixed-prime theorem

Both manuscripts’ Lemma 6.3 and Table 5, p. 41, support
\[
40.146611<L''(3)<40.146971,\qquad |L(3)|<8\cdot10^{-6}.
\]
I checked the conversion from the even completed function, including the correction involving \(L(3)\). The positive functional-equation sign and these bounds allow order zero. B’s abstract and Theorem 1.2 therefore depend essentially on the subsequent automorphic argument.

A §6.5, pp. 43–45, correctly distinguishes Peng’s fixed-prime implication from Corollary 5.1.9, whose cofinite assertion cannot select 29. Peng’s Proposition 3.2.4 refers important comparison inputs to further work, particularly relevant to the almost cuspidal odd transfer. There is also the normalization discrepancy between Theorem B and the displayed twist in Theorem 5.1.8. A’s assumption (P) honestly incorporates these issues.

The admissibility verification is useful. At 13 the squared residual roots \(24,7,25,23,20,1\) give the required simple root and exclusion. The unsquared sign on the distinguished line is positive, essential for the later pairing. The integral scalar lift on p. 44 fills a gap in B’s residual scalar check (Table 6, p. 49). The split-prime test at 23 and the rigidity calculations are convincing. The three companion twist enclosures support descent of the conditional zero to the rational factor.

### 2. The definite period

B, pp. 43–44, “Globalization and the fixed level,” especially `06b-packet-comparison`, lines 76–97, contains a serious gap. Peng’s Theorem 4.4.4, p. 37, invoked in the cited construction, requires
\[
\dim W=\dim V+1-[F_1:F].
\]
In the unitary case this gives a difference of one. It does not supply the equal-rank nonvanishing needed here. Prescribing local partners and adjusting the inner form at 11 also requires a global coherence argument.

B’s Lemma 6.5 needs a more precise treatment of conjugation in the seesaw (Peng, Lemma 5.1.4). Peng’s Lemma 3.9.1 starts with a Rankin–Selberg nonvanishing hypothesis whose availability at that stage requires explanation.

A §6.6 provides a materially better argument. The doubling construction at zero, extraction of a coherent summand and use of the anisotropic Siegel–Weil identity fit the supplied Gan–Qiu–Takeda and Yamana results. The denominator begins with \(L(1,\eta)\). The negative real additive character, lowest types \((3,-3)\), \((4,-3)\), and conjugated auxiliary lift are consistent with the cited Ichino conventions. The additional split supercuspidal place also gives useful control of cuspidality.

A should nevertheless enumerate precisely which assertions remain assumed under (D), including the classification and local transfer inputs.

### 3. Cohomological comparisons

B’s Theorem 6.7, pp. 46–49, claims too much from the cited results. In particular, the appeal to Varma’s Theorem 1 at `06b-packet-comparison`, lines 397–402, requires regular algebraic normalization. The six-dimensional constituent of the rank-seven parameter has the wrong infinity parity for that direct application. The necessary character twist is missing. The generic multiplicity formula alone cannot supply the asserted Galois comparison. I could not verify the cited version of Lee’s theorem from the closed sources.

A §6.7 is more persuasive. The parity-correcting twist, exclusion of Arthur strings, and separation of spectral containment from multiplicity are important. DHKZ II, §5.5.9 and Theorem 5.5.10, provide only the relevant subquotient control. A’s Lemma 6.7 and Hodge-line count supply additional reasoning. The geometric Frobenius normalization \(P^{d/2}\alpha_i^{-1}\) matters here.

Restricting the odd comparison to the fixed eigencharacter is particularly effective. The seven scalar translates and transitive wild characters explain why the averaging operator projects onto trivial summands. Integrality of that averaging polynomial alone would not imply global equivariance.

### 4. The period functional and supported boundary

There is a concrete duality error in B, pp. 55–56, `06c-integral-reciprocity`, lines 496–518. With the bilinear counting pairing, the proposed functional satisfies
\[
\ell_f(Tx)=\phi(T^*)\ell_f(x).
\]
At split primes the transpose is the inverse double coset. Descent through the stated eigenideal \(J\) consequently lacks justification. The odd scalar inertia character makes the distinction substantive even residually. A §6.8.1, p. 58, correctly conjugates the algebraic vector before embedding at 29. Agreement of valuations for the two incidence conventions cannot repair an incorrect eigencharacter.

B’s diagram (24), p. 54, also relies on substantial integral comparison assertions. LTXZZ, Assumption 7.1.1 and Theorem 7.2.8, require residual irreducibility unavailable on the odd side. Peng’s Lemma 3.7.6 carries comparison hypotheses. The first-page freeness and resulting identification need independent justification.

A’s Lemmas 6.12–6.13, pp. 64–70, constitute a genuine improvement. I checked the excess-degree calculation giving the factor \(p^3+1\), the sign in \(\phi_0(g)=-p^9\prod x_i\), and the matching-vertex calculation for the strict transform. The supported-cone argument \(Nb_1j=uD_C\), followed by elimination of the vertex and triple ambiguities, addresses the necessary specialization directly.

I request one complete diagram showing the supported lift, generic complement, cone signs and coefficient transitions. The apparent discrepancies with the printed coefficients in LTXZZ, Propositions 5.8.8 and B.3.5, deserve explicit identification.

### 5. The integral global coordinate

A §6.8.5, pp. 70–71, is an important contribution. The tame twist selects the correct residual-one quotient. I obtain the stated factor \(p^{-42}\phi_0(g)\). The extension to \(K/\mathcal O\) need not be equivariant because the fixed annihilator controls the differences. Reducing precision before imposing the eigencharacter, allowing \(S/J=A_j\) with \(j<m\), and using cyclic injections preserve the claimed exponent. The distinction between the local detecting functional and the eventual global coefficient map is essential.

The additive-character argument in §6.8.6 also supports exact orthogonality at 29 over \(\mathbf Z_{29}\). This is stronger than a bounded loss. The level hypotheses warrant a final audit, particularly the shrinking at the auxiliary split place against Peng’s Setup 3.7.2. Specify exactly which model results survive the changed level.

## 4. Independent arithmetic checks and minor comments

- Proposition 2.6 has the correct Koszul cancellation. In §3.2 the arithmetic diagonal argument handles the Hochschild–Serre ambiguity, and the oriented graph calculation gives \((p-1)^2/10\). A supplies valuable additional justification of the four residual transversals. The three rows in Proposition 3.9 have nonzero pairwise minors modulo seven.
- At 71 the two-trace calculation gives \(-8(81+63)\equiv8\bmod29\). The separate invariant calculation at 5 is essential for rational nonvanishing.
- In §4 the moment sequence and valuation-restricted Kummer space are convincing. B, `04-selmer-upper-bound`, lines 413–454, loses a minus sign after correctly obtaining \(6e_\theta=-e_\theta\). A consistently retains it. The rank calculation survives. The class-number enclosure separates the normalized rational from 1 by the requisite denominator bound.
- A §6.4, opening paragraph, should qualify the period roadmap by (D). Table 1 should distinguish the proved local conductor calculation from computational controls.

## 5. Exposition and editorial recommendation

A’s 86 pages are largely justified by the mathematics. The 17-page difference buys substantial clarification precisely where the strongest claims are vulnerable. Moving the detailed conditional reciprocity proof into a clearly signposted technical part would improve accessibility. A compact dependency table for (P) and (D) would further help readers assess the exact theorem.

**I recommend A for major revision and decline B in its submitted form.** The arithmetic core is strong, original in its combination of methods, and independently publishable. A gives the more defensible analytic statement and substantial progress toward the required comparisons. Publication should preserve its explicit conditional boundary unless the outstanding external inputs are fully established.
