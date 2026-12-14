## Referee report

### Reader, question and contribution

The primary reader is an arithmetic geometer working with Galois representations who needs a local parameter satisfying residual genericity conditions. The question is which finite sets \(C\) of Frobenius ratios can be excluded while retaining the freedom to exclude **every prescribed finite set \(B\) of eigenvalues**, with the representation and arithmetic lift chosen accordingly.

For an unramified quadratic extension, odd residue characteristic, even dimension and \(\ell\ne p\), Theorem 1.1 gives the exact criterion \(C\cap R_\ell(H_f)=\varnothing\) for some \(f\mid m\). Arbitrary simultaneous exclusions are possible precisely when \(2n_{p'}\mid q^2-1\). Conjugate duality forces a cycle carrying the requisite ratios. An explicit induction realizes the complementary bound, and variation of the lift moves paired cycle products independently. The necessity argument accommodates either Weil sign. The construction achieves positive sign, finite image and absolutely irreducible reduction.

The quantifier on \(B\) is essential. The theorem does not classify solvability for each individual pair \((B,C)\).

### Significance and scope

The strongest contribution is the passage from permutation order to a **single cycle** supporting all the relevant prime powers. This makes simultaneous exclusions genuinely interesting. The distinction between choosing among representations prepared in advance and using prescribed summands together is also mathematically useful. The common-lift result gives the supercuspidal application considerably more substance.

A better delineates the contribution relative to earlier work. Its introduction (p. 2, lines 151–180 of the main source) specifies exactly when Peng’s ordinary construction already suffices, identifies the separate Weil and supercuspidal conclusions, and states the hypotheses of the cited oddness results. B’s “already gives a useful case by restriction” leaves the reader unable to assess the extent of that case.

### Correctness

I found no substantive defect in the internal arguments examined. The principal proofs are identical in the two versions.

* In Proposition 2.2 (pp. 3–4), the odd invariant fibre rules out excessive divisibility of the affine translation. The subsequent Chinese remainder argument selects one index simultaneously at the odd primes. This convincingly establishes the stronger cycle assertion. The final triangularization also accounts correctly for residual multiplicities.
* Lemma 3.2 and Proposition 3.3 (pp. 5–6) are particularly effective. The disjoint normal-basis supports explain independence, the trace lattice supplies the required diagonal subgroup even after restricting inertia, and the two equations for \(z^2\) justify the exclusion count because the varying group has odd order.
* The common-lift proof (p. 8) addresses two genuine compatibility issues. Changing uniformizers realizes the prescribed translations, and choosing the depth *after* intersecting earlier kernels preserves previous spectra. Both directions of cross ratios are excluded.

The imported correspondence and sign results remain external dependencies. My assessment concerns their deployment within the packet.

### Major comments on exposition and organization

**1. The opening promise.** A’s README and abstract begin “We determine which finite sets of residual Frobenius ratios can be avoided for every finite list of forbidden eigenvalues”. Its introductory question repeats the decisive qualification. B’s “We prove a criterion for avoiding a prescribed finite set of ratios” and “What changes if we also prescribe a list of forbidden ratios?” are smoother but invite a stronger reading than the theorem delivers.

The distinction has mathematical content. In the degree-eight example with \(q=3,\ell=5\), take the induction of Lemma 3.2 with \(f=1,L=2\) and a lift projecting to \(\phi\). Its square lies in \(W_X\), so the diagonal eigenvalues have \(3\)-power order and avoid ratio \(-1\) when \(B\) is empty. Yet \(-1\) is forced for \(B_*\). A sets the correct expectation immediately.

**2. The mechanism and example.** A’s “Avoiding \(B_*\) forces the cycles of \(A\) to be even. Frobenius acts by \(A^2\)” (p. 2) resolves B’s ambiguous “forces its cycles to be even”. A’s “products of the scalars” also eliminates the possible inner-product reading of B’s “scalar products”.

There is a regression in placement. B’s dimension-ten example immediately rewards the reader for deciphering (3). A embeds it in “Relation to earlier work”, where “The other choice” requires reconstruction. Retain A’s connection to restriction and its precise “nonidentity fifth roots”, but restore the example directly after Corollary 1.2 and explicitly identify \(f=5\) and \(f=1\). B’s “must allow the fifth roots” inadvertently includes \(1\), which need not be allowed.

**3. The application.** A’s numbered equivalence in Theorem 4.3 visibly scopes “For every finite \(B\)” over the existence assertion. B’s continuous sentence admits a misleading pointwise reading. This matters when invoking necessity with \(B_*\).

A’s added opening to §5.2, “Peng’s definition requires symmetry on the general linear group. The sign in (1) concerns the Weil parameter”, is excellent orientation. Corollary 5.1 is usable, especially alongside the degree-eight collision example. I would restate \(e_\ell(1)=\ell\) there and identify the fallback partition \(2+(n-2)\) explicitly. These details currently require returning to §4.

### Minor comments

* Both abstracts and READMEs should say “at most two irreducible summands”, following Corollary 4.4.
* The shared README example would benefit from naming \(B_*\) or describing the requisite eigenvalue exclusions.
* In the rendered PDF, A’s added sign explanation pushes the concluding sentence of §5.2 across pp. 9–10. B keeps the discussion together. A slight condensation would recover that advantage.

### Editorial recommendation

**Accept after minor revision, using A as the base.** Its improvements in quantifier precision, attribution, proof orientation and application outweigh B’s more immediate example and slightly cleaner pagination. The mathematical case for publication is shared. A makes it appreciably easier to understand exactly what has been proved and to invoke it correctly.
