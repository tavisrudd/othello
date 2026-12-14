## Verdict

**The shorter conditional implication survives the audit under the supplied inputs.** I found no counterexample to the claimed exponent, no remaining odd denominator, and no need for the former product calculation or for identifying an entire inertia summand with its Frobenius-fixed vectors.

The strongest objection concerns the wording of the localization argument. It admits an invalid interpretation, but the constructions already supplied give the necessary repair.

### 1. From the odd lift to a global functional

`odd-contraction.org:35–49,71–90,134–164` and `fermat-lift.org:145–186`.

The pure-test extraction is valid. The simultaneous eigenlattices are saturated over the DVR, and splitting their inclusions justifies the tensor intersection. At least one pure term has period valuation \(a'\le a\). The choice precedes the moving prime.

The odd Gysin cancellation uses the correct bullet restrictions and the relative coefficient \(u^2\). Perfect complementary pairings on the intersection suffice. The fixed-lift argument subsequently uses arithmetic Frobenius eigenvalue \(-p\) after twist three, so \(\Phi-1\) is invertible on the connecting image, including its torsion. Uniqueness transfers the adjoint eigenrelations integrally. This avoids the older degree-five vanishing assumption.

The passage from local to global invariance works. The exact-character projector \(e_1\) is rational, but \(e_1B\) is a stable image lattice. The formula defining \(\ell'\) is well-defined because \(\ell_K=\ell_Ke_1\). The granted odd decomposition and complementary spectral exclusion at a Frobenius lift force \(\ell'=\ell'e\). Triviality of the image of \(e\) proves global equivariance.

**Simplification.** Omit \(B'\) and \(\ell'\) entirely. Over \(K\), the functional vanishes outside the exact character and on its complementary odd block by Frobenius invariance. Thus it is globally invariant rationally. Since the original cup-and-trace functional already takes values in \(\mathcal O\), global invariance descends immediately. The cost is genuinely \(h_1=0\).

### 2. Arithmetic edge and localization

`edge-to-reciprocity.org:18–88`, `odd-contraction.org:196–224`.

Concentration and freeness justify finite-coefficient Künneth and leave only the localized \((1,11)\) term in global degree twelve. The global inverse limit requires finiteness of \(H^0\), without requiring finite global \(H^1\). Over the strict henselian fraction field the finite-level groups used in the local argument are finite.

The contraction has degree and twist
\[
(12,6)+(6,3)-(12,6)=(6,3).
\]
Moving the odd projector across the arithmetic cup product and trace by inverse-double-coset adjunction is legitimate. The doubly localized graph is in filtration one, and any filtration-one correction to the odd lift contributes in filtration two, which vanishes over inertia. The even geometric degree-six vanishing then identifies the arithmetic class itself. Evaluation at one torsor index introduces no degree factor.

**Strongest objection and minimal repair.** At `edge-to-reciprocity.org:68–74`, “localize the whole restriction diagram” must exclude treating \(m^*\) as equivariant for independent Hecke actions. Take the actual integral fixed lift on the odd model, pull it back by the actual morphism, then project the resulting even class using the simultaneous finite away image on the even restriction diagram. The fixed lift and finite-image decompositions already permit this. No extension of a generic projector to the model is required.

### 3. Testing every split translate

`translated-row.org:24–88,96–162`.

The quantifier over abstract integral split operators is justified by finite étale pullback and trace on the even model, including compositions and linear combinations. The graph need never be translated independently. If \(H_Sd=0\), localization gives vertical support, and the obstruction group is indeed intersection degree three.

The row multiplication gives \((0,0,IG)\) after precomposing the last column. Independently,
\[
(I,u^2)M_0=(0,uID),\qquad \det M_0=u^2ID.
\]
The rational spanning argument needs the granted *definite primitive* multiplicity comparison. With that input, equality of the two functionals descends to integral values because their target is torsion-free. No integral exact-character projector is implicit.

The derivative and sign check also passes. For \(z=-p\),
\[
F'(s)=\frac{7z^{-2}}{(z-1)^2(z+1)},\qquad D/I=-z^{-3}.
\]
The period evaluation carries the outer \(u\) and inner \(u^2\) of 5.11.5(3). Consequently the divisibility implication holds for **every** permitted \(H\), including a level-dependent representative of the denominator operator.

### 4. Precision through the direct coordinate

`direct-coordinate.org:16–96`, `uniform-traces.org:198–225`.

Split density, closedness and residual absolute irreducibility justify trace comparison over \(S/J\), even with nilpotents. Thus \(x\in J\). Tensoring with \(P_m\) requires no flatness and no map \(S/J\to A_m\). The target extends from \(\mathbf Q\), and the perfect symmetric-fifth pairing supplies the integral dual convention.

The determinant normalization is exact. Each reciprocal pair contributes
\[
(p^2-p\alpha)(p^2-p\alpha^{-1})
=-p^3(\mu-p-p^{-1}),
\]
so the target determinant is precisely \(G\).

Only the detected \(d\) must be fixed. The intersection proof is sound: \(Z^2v\in xU\) implies \(Z^3v=0\), hence \(Zv=0\) by rational reducedness and integral torsion-freeness. The granted simultaneous identity gives \(sJC=0\). Therefore death of \(\varpi^kd\) implies
\[
\varpi^{k+L-m}sd=0,\qquad k\ge m-a'-h_0.
\]
Choosing a cyclic coordinate attaining this exponent and embedding it into \(A_m\) preserves the exponent on unramified-target inertia. One global coefficient map suffices thereafter.

### 5. Torsion pushout and reciprocity

`edge-to-reciprocity.org:96–186`.

The pushout argument passes LTXZZ 2.2.4–7. After forgetting coefficients, every \(29^n\)-reduction of its middle term is a quotient of a sum of crystalline lattice subquotients in \([-3,2]\). This works for ramified \(\mathcal O\) and requires no crystalline lift of the coefficient map. Applying the same argument after each additive-character evaluation permits orthogonality over \(\mathbf Z_{29}\), eliminating the different.

At good places one can shorten lines 112–122 further. Purity directly gives \((A(-1))^\Phi=0\), so the integral inertia restriction vanishes without the rational Euler-characteristic argument.

At \(w\), the tame twist cancels the dual Tate twist. The simple fixed line gives free rank-one paired modules, and valuation \(c\) costs exactly \(c\) in the positive-exponent range.

All fixed costs precede the choice of \(m,w\). For every \(m>a'+h_0+c\), the resulting sole potentially nonzero pairing has exponent at least **\(m-a'-h_0-c>0\)**, contradicting reciprocity.

This verdict concerns the integrated implication only. It depends on the stipulated packet, geometric, comparison and uniformity inputs and does not independently certify them.
