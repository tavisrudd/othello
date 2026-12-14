## Verdict

**Pass under the supplied inputs, with one quantifier clarification and a genuine simplification of the raised-support argument.** The uniform denominator proof avoids a universal deformation ring, reducedness of \(Q\), an assumed uniform bound, and polarized lifts at varying levels. It still uses the reduced generic fibre of \(S\), the torsion-freeness of \(U\), and the fixed arithmetic inputs.

References below abbreviate the three specified files as UT, FI and RS respectively.

### 1. Ring descent — passes

**UT 18–81.** Killing \(x\) before forming the trace algebra is essential. Unramifiedness at the other place above the moving prime is separately necessary and explicitly retained. Thus every resulting representation factors through the same \(G_{F,\Sigma}\).

The joint algebra \(D\) is finite over \(\mathcal O\), closed and local by the common residual character and completeness. The split-image identification uses density in the fixed-ramification quotient, Newton identities with \(6!\) invertible, and the normalized integral Satake dictionary. If only one orientation of each split prime is listed, the conjugate traces are recovered using trace symmetry and inverse Satake roots. No equality of characters on \(S\) is required.

The matrix-unit descent survives nilpotents. The chosen 36 matrices are bases over both factors by residual absolute irreducibility. Their invertible trace Gram matrix expresses every product in their \(D\)-span. This gives a free rank-36 algebra reducing to \(M_6(\kappa)\). Lifting a primitive idempotent and taking its column gives the required free rank-six representation, with both specializations correct. Continuity follows from the trace-coordinate formulas.

**UT 89–99.** The intersection-of-kernels argument works because the embedding is compact and the specialization kernel is open. The subsequent tensor product is a quotient of finitely many copies, so flatness is unnecessary.

Minimal clarification: specify *finite-cardinality local \(\mathcal O\)-algebra* here. If “finite” means module-finite over \(\mathcal O\), the kernel assertion fails already for \(\theta:D\to\mathcal O\). All applications use finite cardinality.

### 2. Uniformity and the tower of tests — passes

**UT 107–153.** The scalar section makes the displayed dual-number map multiplicative. Trace differences span \(I/I^2\), since products linearize modulo \(I^2\). Consequently the cocycle determines the functional, and a surjection has nonzero residual trace variation.

Hermite–Minkowski applies to the finite semidirect product with the **fixed** coefficient action. Bounded local discriminants in bounded degree supply the requisite discriminant bound. This uniformly bounds the number of generators at \(j=1\).

Unbounded exponent, including a free summand, produces surjections at arbitrarily high precision. Successive extraction stabilizes entire cocycle functions at each precision. Their inverse limit is continuous, and the stabilized residual trace variation remains nonzero. No compatibility between the varying rings is needed.

For every \(n\), precision \(j\ge n v_\varpi(29)\) supplies the required reduction modulo \(29^n\) of the rank-twelve extension. The crystalline ambient lattices may vary. This is the correct order of quantifiers for the quoted limit theorem.

A small simplification: once a common annihilating exponent \(e\) exists,
\[
|\kappa|^{\ell_{\mathcal O}(L_D)}
=|\operatorname{Hom}_{\mathcal O}(L_D,A_e)|
\le |Z^1(G,M/\varpi^eM)|.
\]
Thus the separate generator-count argument can be dropped.

### 3. Trace invariance and fixed arithmetic — passes

**FI 17–83, UT 161–181.** The alternating pairing and anti-symplectic involution give symmetric \(P=JC\). The multiplier is \(\varepsilon^{-5}\), whereas the automorphic character is trivial. Differentiating conjugate inverse transpose gives precisely \(-Bz(g^c)^tB^{-1}\), including the negative scalar action.

The transformed representation has the same trace by applying the symmetry at \(g^{-1}\). Absolute irreducibility gives conjugacy over the dual numbers, normalized to identity on reduction. Hence the rational class is invariant and descends uniquely by index-two restriction. This requires no varying polarized lift.

The cyclotomic kernel retains the perfect residual \(\mathrm{SL}_2\). The six torus weights are distinct modulo 28, and the two Vandermonde arguments indeed span all 36 endomorphisms by integral spectral projectors. This supplies the stated enormousness test.

**FI 99–138.** The completion at 29 is unramified quadratic downstairs and split upstairs. The interval \([0,5]\) fits the quoted crystalline-limit hypothesis. Away from 29, arithmetic Frobenius scales the Tate logarithm by \(q\), giving eigenvalues \(q,\ldots,q^6\) after twisting. Local duality and Euler characteristic therefore give the asserted finite condition. Restriction detects it downstairs.

Newton–Thorne vanishing now contradicts residual trace variation by cyclicity of trace, without any integral cohomology injectivity assumption.

### 4. Denominator and raised support — passes, with a stronger shortcut

**UT 192–218, RS 191–272.** Nakayama and the adjugate identity give the stated annihilator, including the empty determinant. Its exponent is fixed before choosing the prime. The operator itself may vary.

The arithmetic twist contributes \(q^3=p^6\). Pairing the target roots \(p\alpha_i^{\pm1}\) gives exactly the displayed determinant normalization. The original torsion-free-kernel argument is valid and preserves the order of \(sd\).

**Sharper simplification.** Even the exact ramified-branch identities \((a-1)x=(b-q)x=0\) can be avoided once the single inertia entry is granted. Put \(y=b-qa\). Tame conjugation gives \(xy=0\). On \(Q\), trace symmetry at the inert unramified specialization implies reciprocal pairing \(\lambda\leftrightarrow q/\lambda\) for the twisted roots, by Newton identities. Simplicity therefore gives \(ab=q\) in \(Q\), whence
\[
y=(1+a)(b-q)\pmod x.
\]
Since \(1+a\) is a unit, \(yC=Z_SC\) and \(yd=0\).

Take \(W=s(C/yC)\). The map \(C[y]\to C/yC\) is injective: if \(y^2v\in xU\), then \(y^3v=0\), hence \(yv=0\) by generic reducedness and torsion-freeness. Thus \(sd\) retains its exact order. The determinant kills \(W\), so the isolator gives \(\varpi^LW=0\). Global specialization proceeds unchanged, with surviving exponent at least \(m-a'-h_0\).

**Limit of the audit.** The external theorem formulations, transfer and Satake dictionary were assessed as supplied, without independent source verification. No numerical bound on \(h_0\) follows from this argument.
