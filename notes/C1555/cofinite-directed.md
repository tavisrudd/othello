# Directed audit of `cofinite.org`

**Verdict: PASS under the supplied mathematical inputs, with two minor corrections.** I find no counterexample to the cofinite specialization theorem at seven, the full joint affine image, or the existence of arbitrarily large coefficient primes good for every rational fibre. The passage from density one to a finite exceptional set is justified. The conclusion concerns Selmer rank **at least** two.

References below use C for `cofinite.org`, F for `family/sym5_fano_family.tex`, and T, I, S for `exc/torsor.tex`, `exc/integral.tex`, `exc/setting.tex`.

## 1. Inputs and normalization — PASS

C14–18 correctly invokes I156–177. The nonvanishing input is geometric, holds at seven by T442–455, and extends outside a fixed finite set of coefficient primes. The exceptional set of rational parameters subsequently obtained may depend on the coefficient prime.

The two constructions agree. Compare F272–332 with S12–42,105–125 and T309–339. Both use the translated star, proper pushforward with multiplicity, inversion difference, signed projector divided by \(120\), and half-trace from the marking algebra, including split markings. The Koszul sign cancels the permutation sign. Covariant Tate modules give
\[
\operatorname{Sym}^5 H^1(\overline E,\mathbf Z_\ell)(3)
=\operatorname{Sym}^5T_\ell(E)(-2).
\]
All relevant denominators and transport degrees are units for \(\ell\ge7\).

F334–387 and S44–46 justify the common admissible open after shrinking. For general \(\ell\), use T223–307,309–333 explicitly. F733–777 is formulated only at seven. The former construction also avoids requiring idempotency of the relative projector on the entire derived complex.

**Normalization correction.** S18–19 and T43–44 give \(4A^3+27B^2\) as the discriminant of the root Weierstrass equation. Direct expansion gives the conventional elliptic discriminant
\[
\Delta_R=2^{12}3^{12}(t-5)^6t(t+27)^2.
\]
Multiply their expression by \(-16\), or name the convention. This changes none of the necessary characteristic-zero valuations or unit assertions here.

## 2. Four punctures and linear specialization — PASS

C38–54. The four points are \(u=\pm27/\sqrt5,\ \pm\sqrt5\). They are distinct, unramified over zero and infinity, and the reciprocal map interchanges those values. T342–392 supplies widths one and three and full geometric \(\mathrm{SL}_2\). The degree-three isogeny preserves residual linear systems. Restriction along the étale double cover has image of index at most two, hence full by perfectness. Shrinking preserves surjectivity.

C58–86. Fixing the pairing over \(K=\mathbf Q(\mu_\ell)\) is essential and correctly done. The frame cover is geometrically connected. A proper specialized image fixes a coset in its corresponding quotient, giving a \(K\)-point.

I tried both possible subgroup obstructions. An \(\ell\)-divisible proper subgroup must stabilize a line, since two transvections with different fixed lines generate both elementary subgroups over the **prime field**. The line quotient satisfies
\[
2g-2\ge2\ell-6.
\]
For an \(\ell\)-prime subgroup, inertia acts freely on cosets, giving \(2g-2\ge d(2-4/\ell)>0\). Both bounds suffice already at seven. Faltings applies to finitely many smooth projective compactifications over the fixed number field. Full cyclotomic determinant then gives full \(\mathrm{GL}_2\) over \(\mathbf Q\).

## 3. Geometric independence and affine specialization — PASS

C90–110. Each geometric pullback is injective by degree-two restriction/corestriction after shrinking. The transports are isomorphisms on residual coefficients. The deck involution fixes the direct class and negates the reciprocal class because \(c=3u/z\) changes sign. F871–893 proves precisely the required sign, and its calculation works relatively. The two nonzero classes therefore occupy distinct eigenspaces.

C112–135. T394–415 supplies absolute irreducibility and the central-element cohomology argument at seven itself. Every nonzero scalar combination consequently has full geometric translation subgroup.

The borderline affine inertia calculation survives scrutiny. Writing the augmented matrix as \(1+N\), one has \(N^7=0\), hence \((1+N)^7=1\) in characteristic seven. Its linear part is nonidentity, so the order is exactly seven. The fixed locus has either zero or \(\ell\) points. Thus the stated ramification lower bound
\[
-2\ell^6+4(\ell^6-\ell)(1-1/\ell)>0
\]
is valid without assuming a local section. A residual dependence gives a rational point on one of the \(\ell+1\) geometrically connected torsors. This is the decisive improvement over the Hilbert irreducibility estimate in F808–826.

**Genuine simplification at seven.** F691–707 already gives residual independence at \(u=7\), with determinant \(-3\). Hence the relative classes are arithmetically independent. Inflation–restriction and vanishing geometric invariants imply geometric independence directly. For the seven-only theorem one can omit the comparison across coefficient primes and the deck-sign argument.

## 4. Entire joint image — PASS

C137–143 correctly avoids assuming semisimplicity of the whole modular representation category. The particular module \(M\oplus M\) is semisimple since \(M\) is simple. A proper translation kernel is annihilated by a nonzero equivariant map to \(M\), necessarily a scalar pair by absolute simplicity. The resulting cocycle factors through \(\mathrm{GL}_2\), whose \(H^1\) vanishes because central \(-I\) acts by \(-1\). This contradicts residual independence.

Full translation kernel and full linear projection imply the entire semidirect product. In fact the suggested possible linear-action kernel is unnecessary here. Any element acting trivially preserves every pure-power line and hence every elliptic line, so is scalar. A scalar \(\lambda I\) acts by \(\lambda^{5-4}=\lambda\).

## 5. Integral conclusion and uniform good prime — PASS with wording repair

C147–162. Residual invariant vanishing implies \((V/T)^{G_{\mathbf Q}}=0\) by taking an order-\(\ell\) multiple. Thus integral cohomology injects into rational cohomology. Residual independence proves saturation by successive division. F424–519 supports the local argument, with the projected closure precaution of `class29-audit.org` 75–83. The multiplicative invariant line is indeed \(\mathbf Q_\ell(3)\), and \(V^\vee(1)=V\).

C164–174. Quadratic reciprocity gives both required nonsquares for \(\ell\equiv7\pmod{60}\). Primitivity handles \(\ell\mid b\). Independently substituting the scaling in `model.org` 114–118 gives
\[
\Delta=2^{58}3^{12}11^6N^3P^2D.
\]
Dirichlet supplies arbitrarily large such primes outside the fixed exceptional set. **One chosen prime works for every rational fibre for good reduction.** Independence still admits finitely many exceptions depending on that prime.

**Repair C174–177.** Replace “real completion” with “completion of \(\mathbf Q(\sqrt3)\) at the prime above \(\ell\).” There the unramified quadratic extension splits after base change. Literally at an archimedean real completion the assertion is false.

**Limits.** The verdict accepts the imported geometric, regulator and seed-certificate inputs as supplied. It gives neither effective exceptional parameters nor simultaneous independence uniformly in \(\ell\), nor a Selmer upper bound. The conditional analytic argument was excluded.
