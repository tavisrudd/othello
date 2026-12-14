## Verdict

**Pass under the supplied inputs, with a quantifier clarification.** The argument in `raised-support.org` establishes the stated branch dichotomy and exponent bound without moving-branch local classification at \(w\). The distinction between the residual-one summand and its fixed vectors is essential and correctly handled.

There is a further simplification. **The exponent bound can dispense with the entire wrong-form exclusion**, including the exact-character transfer argument, by changing the determinant and taking one additional quotient.

## Directed audit

**1. Place and geometric conventions, lines 19–44, 63–95.** The opening should explicitly retain the chosen Frobenius class of `06c-integral-reciprocity.tex:60–71,103–127`. Inertness and \(p\equiv13\bmod29\) alone do not specify the six residual eigenvalues. Retain also the prescribed quadratic reflex completion. LTXZZ §5.1 only asserts that \(\mathbf F_p^\Phi\) contains \(\mathbf F_{p^2}\). Exact eigenvalues for a power of Frobenius would otherwise leave a root-of-unity ambiguity.

The length-one dual quotient gives odd determinant valuation, excluding the split form in dimension six. The lattice convention agrees directly with the paragraph preceding LTXZZ C.2.4. No scaling or use of that lemma's representation-theoretic conclusion is necessary.

The torsor convention checks out. LTXZZ 3.5.4–7 gives the quotient group acting by \(\eta_0^p\mapsto\eta_0^p\circ a\), with the stated stabilizer. Definitions 4.2.2 and 5.2.1 transport this action to the models, and (5.2) places it on the auxiliary generic factor. Evaluation at one index is exact on these equivariant families, including when 29 divides the group order. Galois descent retains the whole family.

For \(N=6,r=3\), 5.9.1 and 5.9.3(1) give exactly the three indicated terms. The circle contribution in degree five vanishes by 5.6.2(1), since \(p+1\) is a unit. Crucially, 5.6.2(3) trivializes the Galois action on **\(H_T^4(X_\dagger)(2)\)**. The other outside term has one additional twist and arithmetic eigenvalue \(q\). Middle arithmetic modulus is \(p^{-5}p^6=p\). Passing to a power returning the auxiliary indices suffices for this modulus. The Saito filtration only needs to supply Frobenius-stable subquotients here. No degeneration or monodromy isomorphism is required.

**2. Inertia and integral descent, lines 97–138.** The orbit argument is sound. Actual residual unramifiedness puts inertia in the pro-29 kernel. Tame conjugation makes each eigenvalue periodic under \(q\)-powering, and reduction forces 29-power order. A nontrivial orbit has length at least seven, exceeding six.

The weight argument is indispensable to the presented proof. Residually, even \(24\mapsto25\) and \(7\mapsto23\) are possible. Rationally, the three moduli permit only \(1\mapsto q\), with both endpoints exact. Thus \(N^2=0\), \(X=N\), including on zero-monodromy factors. Faithfulness ensures every rational factor of \(S\) is seen in \(A\). The two simple residual roots give free Hensel lines, and reducedness plus flatness descends all four identities at lines 118–119.

The cokernel calculation correctly gives \(C\simeq U/xU\), with Frobenius \(b/q\). In general \(C^{\Phi=1}\) can be smaller. Invertibility on the complement suffices for \(d\in C\). No \(S\)-flatness of \(U\) enters.

**3. Exact-character exclusion and product, lines 146–196.** The fixed annihilator lemma (`06c-deformation.tex:116–140`) supplies precisely the simultaneous representative needed. On a rational zero-\(x\) factor, nonzero \(s\) forces equality for every abstract split operator. The transfer identification still uses global weak transfer, exclusion of long Arthur strings and the relative-degree-one multiplicity-one result invoked in `packet-forcing.org:32–56`. These are separate from local LLC. Given that identification, the six distinct normalized roots away from \(\pm1\) give three non-self-dual reciprocal pairs, connected centralizer and the unique fixed member on the quasi-split form. The nonsplit contributor is excluded.

Consequently \(sz_S=0\) in **\(S\)**. The order of operations is correct, particularly because \(S/(x)\) can retain nilpotents. For the conjugate orientation arithmetic Frobenius agrees modulo inertia, which suffices after specialization. Each reciprocal pair contributes
\[
(1-p\alpha_i)(1-p\alpha_i^{-1})=-p x_i.
\]
Hence the determinant is \(p^{-6}\phi_0(g)\), agreeing with the factor \(p^{36}\) relative to the earlier determinant. Here \(\phi_0(g)\) denotes the fixed inert Satake value. The universal annihilator identity gives the claimed precision without \(z_R\in\ker\psi\).

**4. Global exponent, lines 204–222.** The test applies to the chosen representative even when it varies with the level. It gives exponent at least \(L-a'-h_0\) on \(sd\). The map through \(W=sC\) is global and the two scalar specializations are justified. A cyclic coordinate attaining the maximum exponent embeds at precision \(L\) without loss on unramified inertia cohomology. Final reduction loses at most \(L-m\), giving \(m-a'-h_0\) for every requested \(m\le L\).

## Genuine simplification

Replace lines 154–196 for purposes of the exponent bound by
\[
Z_S=\det(q-V(\Phi)),\qquad Z_R=\det(q-p^6r_R(\Phi)).
\]
Then \(\theta(Z_R)=\phi_0(g)\) exactly. Moreover \(xZ_S=0\) by line 119, and \(Z_Sd=0\) because \((b-q)d=0\). The annihilator identity gives
\[
\varpi^Lsd=0,\qquad \varpi^LsC=Z_SsC.
\]

Now \(Z_SU\subset U[x]\). The map \(U[x]\to U/xU\) is injective because \(U[x]\cap xU=0\), checked on rational factors and descended using the granted \(\mathcal O\)-free lattice. Thus \(\varpi^LsC\) is torsion-free. Quotienting by it preserves the entire exponent of the torsion element \(sd\).

Take \(W=sC/\varpi^LsC\) and continue the same global argument. This removes the exact-transfer and fixed-packet dependencies **for the exponent bound alone**. It establishes neither the stronger product identity nor nonvanishing of monodromy on every branch.

The audit is conditional on the granted comparisons and detection test. The external multiplicity-one theorem was assessed through its stated packet application, without independent external verification.
