# Directed audit of `minimal-bypass.org`

**Verdict — conditional pass, with qualifications on field variation.** Under the supplied inputs of (D), I find no surviving requirement of residual minimality at the old bad places. The fixed-field conclusion and the general implication in lines 23–48 survive the transfer. The proposed prime-discriminant construction works. Its extension to arbitrary squarefree discriminants requires some additional care, including a modification of the auxiliary local construction in exceptional cases.

I assume the cofinite and parity conclusions throughout.

### 1. Seed and residual image

Lines 56–100 pass. At 71 the trace is \(72-87=-15\), giving residual roots \(1,13\), with \(13^2\) of order seven. At 5 the discriminant \(-11\) is nonsquare modulo 29 and the trace is nonzero. The tame projective-group counting argument correctly forces a common invariant pair if 29 does not divide the image order. The split and nonsplit witnesses contradict this. The resulting two transvection groups and cyclotomic determinant give full image.

The specialization uses precisely the imported seed data in `seed.org` §§2–3 and `06a` lines 129–149. The order-29 Kummer value survives reduction since \(29^2\nmid87\). The determinant at 5 is \(14\bmod29\). The 25 good affine residues give the stated density \(25/(5\cdot71\cdot29)\). No condition at 11, 13 or 349 enters these tests.

### 2. Fields and splitting character

Lines 114–141 extend to squarefree fundamental discriminants \(d>1\), \(-D<0\), with \(d\equiv1\), \(D\equiv3\bmod4\), subject to coefficient unramifiedness and splitting upstairs. Coprimality with the conductor alone does **not** imply \(\ell\nmid dD\). Retain that exclusion separately. Inertness of \(\ell\) in the real field suffices. If both quadratic fields split at \(\ell\), retain both real-field spherical tests and all four coefficient completions.

For composite \(D>3\), use
\[
\mathcal O_k/(\sqrt{-D})\simeq\mathbf Z/D\mathbf Z,\qquad
(b)\longmapsto
\left(\frac{\bar b}{D}\right)_{\!J}\frac b{|b|}.
\]
The Jacobi symbol of \(-1\) is \(-1\), so units cancel. Extend this prescribed principal-ideal character to ideals prime to the different by choosing roots along the finite ideal-class quotient. The associated Hecke character has the prescribed ray modulus and infinity type, up to inversion. Reciprocity gives the correct rational restriction, including at 2. For every ideal prime to \(D\), its norm has Jacobi symbol \(+1\), proving conjugate inversion independently of the extension choices. Norm pullback therefore works. For \(D=3\) the extra units invalidate this formula. One may use the other imaginary quadratic subfield when its units are just \(\pm1\).

### 3. Auxiliary primes — the principal qualification

Lines 143–183 work for the stated distinct replacement primes. The determinant argument establishes the required cyclotomic disjointness. Nonzero residual trace implies ordinary reduction for sufficiently large \(q\).

For composite \(D\), replace “a nonsquare modulo \(D\)” by **Jacobi symbol \(-1\)**. For example, \(13\) is nonsquare modulo both 5 and 7 but has Jacobi symbol \(+1\) modulo 35.

There is a further obstruction to a verbatim extension. If \(d=21\), then \(q\equiv1\bmod6,\ q\equiv-1\bmod7\) forces \((21/q)=-1\), contrary to real splitting. Likewise an imaginary subfield \(\mathbf Q(\sqrt{-3})\) conflicts with \(q\equiv1\bmod6\). Prime-to-conductor squarefreeness alone does not exclude these configurations.

**Repair for unrestricted squarefree variation.** Replace seven in the scalar twist and averaging argument by a fresh prime \(r>6\) away from \(\ell dD\), imposing \(q\equiv-1\bmod r\). Drop the prescribed residue modulo six. Choose \(q>\max(21,\ell,r)\) with the desired field and elliptic Frobenius by Chebotarev.

For \(q\equiv-1\bmod6\), take \(\zeta_6\) in the unramified quadratic extension. The lift \(\tau^3c_0\) still inverts the trace character. After the same trace correction the six Frobenius-square exponents become
\[
\zeta^j+\zeta^{-j}=2,1,-1,-2,-1,1.
\]
All are nonzero. Repetitions are harmless for the moving-place tests. For the separate split test choose a wild coordinate avoiding the six zero and fifteen coincidence lines in \(\mathbf F_{q^2}\). In `06b-packets` lines 455–468 replace cyclicity by the observation that six proper linear kernels cannot cover this additive group. Spectral containment then forces every occurring wild character to be prescribed, and tame transitivity finishes the argument. The order-\(r\) average remains integral.

### 4. Removal of minimality

Lines 191–221 and 287–313 pass. The logarithm calculation gives the traceless Lie algebra, and the twisted determinant is \(\varepsilon_\ell^3\). Newton–Thorne 2.33(2) applies after the indicated coefficient enlargement. In excluding quadratic self-twists, density must include primes inert in the *next* quadratic step.

The decisive point is `06c-deformation` lines 143–229. Unrestricted local problems are allowed by LTXZZ Deformation 3.1.6–7. Generic characteristic-zero Weil–Deligne parameters give \(H^1=H_f^1\) on endomorphisms away from \(\ell\) by Newton–Thorne 1.1. The crystalline lattice test controls the coefficient tangent. Theorem 5.2 consequently kills the rational conormal space. The adjugate produces the fixed cost \(h_0=hs\). Additional torsion changes this cost only fibrewise.

At old bad places the initial class can be killed integrally by one multiplier. The potentially multiplicative invariant line has arithmetic eigenvalue \(Q^3\) over residue cardinality \(Q\). No corresponding restriction on the output class is needed.

### 5. Comparison, normalization and precision

The split tests, neat refinement and reconstruction survive since \(\ell-1>7\), \(5<\ell\), and \(\ell\nmid6!\). The odd denominator is fixed by finite support before choosing \(p\). Peng Setup 3.7.2 must indeed be bypassed at old levels. LTXZZ 3.1.11(3), 5.2.5–7 and 5.11.5 permit the paired levels. Explicitly include definite contributors in the assumed local identifications for Proposition 5.6.4.

The changing numerical checks pass:

- Even unsquared exponents are \(-2,\ldots,3\). Squaring preserves distinctness, gives simple \(1,a^2\), and excludes \(-1,-a\), since \((\ell-1)/2\ge8\).
- Arithmetic normalization before twist is \(p^{-5}\alpha,p^{-6}\beta\) in ranks six and seven. Twist three gives \(p\alpha,\beta\). Thus PI1–5 hold, including tensor simplicity.
- The monodromy arrow has roots \(p^{-6},p^{-4}\). The incidence scalar is \(-p^9\prod x_i\), and the determinant is precisely \(p^{-42}\) times it. The factors \(p+1,p^{10}-p^8\) and both odd \(p^{12}\)-products are units.
- Reduce \(L\) to \(m\) before imposing the character. The shorter quotient retains exponent at least \(m-a_{\rm period}-h_0-h_1\). Pairing costs exactly the further bound \(c\). The interval \([-3,2]\) is dual-twist stable and satisfies \(5\le(\ell-2)/2\). Additive-character duality avoids the coefficient different.

### 6. Genuine simplification and limits

`06c-integral-reciprocity` lines 73–93 can dispense with joint Lie-theoretic vanishing. The elliptic image over \(F\) contains \(-I\) by lifting its residual element and taking the prime-to-\(\ell\) part. It acts centrally by \(-1\) on the twisted fifth, killing rational \(H^1\) of the elliptic image. The cocycle therefore detects its kernel. Intersecting with the kernel of the **finite residual** odd action preserves detection. Those finite odd data suffice because the central odd root is identically one.

Finally, character projection and quadratic twisting in lines 410–423 correctly handle the unsquared sign. All denominator bounds are per datum, with \(m\) chosen afterwards. The argument supplies neither uniform family bounds nor a new nonzero class at another coefficient prime, nor identification of the vanishing rational factor. The verdict remains conditional on the stated classification, comparison, regulator and geometric inputs.
