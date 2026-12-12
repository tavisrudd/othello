# C1439 · The six-observation skewness density is an absolute CM period

11 December 2026 · Research proof. This settles the integration-class question in `2026-12-11-c1439-conference-segre.md` (CS) §§4–6 up to determining the precise integral vector. The subsequent `2026-12-11-c1439-skewness-cycle.md` determines that vector and reduces the remaining multiplier to two algebraic differential comparisons. This note proves an algebraic-multiple formula. The final evaluation $\alpha=1/\sqrt{640}$ is proved separately in `2026-12-11-c1439-skewness-odd-primes.md` and `2026-12-11-c1439-skewness-bound.md`. No historical or priority claim. No computation is used.

## Result

For the uncorrected $G=m_3/m_2^{3/2}$ of six independent standard normals and $d=f_G(0)$, put
\[
 \chi(a)=\left(\frac{-120}{a}\right),\qquad
 P=\prod_{a=1}^{119}\Gamma(a/120)^{\chi(a)}
\]
with Kronecker symbol. Then
\[
 \boxed{d=\alpha\,P^{1/4},\qquad \alpha\in\overline{\mathbf Q}\cap\mathbf R_{>0}.}
\]
In particular the dimensionless combination
$\sqrt\pi\,(2g/m_\star)P^{1/4}=5\sqrt2/(64\alpha)$
in `conference-noise-metastability` is algebraic, using CS's rate convention. The argument identifies where the factor of $\pi$ cancels. The missing scale lives in the comparison of an explicitly normalized K3 differential and cycle with CM elliptic periods.

## 1. Put the real cycle on a smooth threefold

Use $U=\{\sum_{i=1}^5 u_i=0\}$ with its Euclidean metric. Write $\Omega=\iota_{\rm Euler}\mathrm{vol}_U$ with a chosen orientation. Its coefficients are algebraic, since the Gram determinant in the frame $e_i-e_5$ is five. Put
\[
 Q=-\tfrac52\bigg(\sum u_i^4-\tfrac{13}{20}(\sum u_i^2)^2\bigg).
\]
The degree-zero horizontal form $\eta=\Omega/Q$ descends to projective space. CS gives $Q=3\|q(u)\|^2$ over the reals, where $q$ is the complete system through five frame points. The real zeros are exactly those five points. They are ordinary double points with positive definite tangent cone since the base differentials have full rank. There are no other complex singularities by the quartic identification in CS §6.

Blow up the five points of $\mathbf P(U_\mathbf C)$, obtaining $B$, and let $S$ be the strict transform of the quartic. Its real locus is empty, including on the exceptional planes. The key equality is
\[
 \operatorname{div}_B(\eta)=-S .
\]
Indeed the Jacobian of a point blowup in dimension three contributes order two, exactly the multiplicity of the quartic. Thus the exceptional planes impose **no additional pole or zero**. The form $\omega=\operatorname{Res}_S\eta$ is a nowhere vanishing algebraic two-form. The real locus $M=B(\mathbf R)$ is compact and oriented by the nonvanishing form $\eta$. Off the exceptional planes the blowdown preserves this orientation with the corresponding choice on $\mathbf{RP}^3$. The omitted real exceptional planes have measure zero. In particular there is no absolute-value ambiguity or chain boundary left after the blowup.

Let $I=\int_U e^{-Q(u)}du$. Radial integration in dimension four and the two sheets of the unit sphere give
\[
 \int_M\eta =\tfrac12\int_{S^3}Q^{-1}\,d\sigma
             =2I=\frac{8\pi^2}{\sqrt5}\,d .
\]
Here the last equality is CS §4. Near the original nodes inverse-square growth is integrable in three real dimensions. The projective form also proves finiteness directly.

## 2. The real class is a tube

The blowup formula gives $H_3(B,\mathbf Z)=0$. For example, replacing a ball about a point by a neighborhood retracting to $\mathbf P^2$ adds no third homology, by Mayer–Vietoris with common boundary $S^5$. The homology sequence and oriented Thom isomorphism give
\[
 H_4(B,\mathbf Z)\longrightarrow H_2(S,\mathbf Z)
 \xrightarrow{\ \mathrm{tube}\ } H_3(B\setminus S,\mathbf Z)
 \longrightarrow 0 .
\]
Consequently $[M]=\mathrm{tube}(\beta)$ for an **integral** two-cycle class on $S$. Equivalently, bound $M$ by a four-chain in $B$ and intersect transversely with $S$, choosing the tube orientation consistently. The ambiguity comes from intersections of ambient four-cycles with $S$, all algebraic here. Normal-circle integration gives
\[
 \frac{8\pi^2}{\sqrt5}d=2\pi i\int_\beta\omega,\qquad
 \boxed{d=\frac{i\sqrt5}{4\pi}\int_\beta\omega.}
\]
This expresses the complement period under consideration as a normal-circle factor times an absolute K3 period. The absence of $H_3(B)$ and cancellation at the exceptional planes do the work. High Picard rank alone would not justify this step.

There is an additional restriction on the class. The intersection functional $\beta|_{T(S)}\in T(S)^*=\operatorname{Hom}(T(S),\mathbf Z)$, given by pairing integrally against transcendental classes, is unambiguous. Complex conjugation fixes $M$ pointwise and reverses the normal circle. Hence this functional is anti-invariant. It is nonzero by positivity and the period formula. On $T(S)$ conjugation has one eigenvalue of each sign by conjugation of the holomorphic line. For $\operatorname{diag}(6,20)$ every integral isometry preserves the unique shortest pair, hence the two axes. The functional is therefore an integral multiple of **one** dual coordinate. In particular the integral ambiguity in the period is only a single integer after identifying the real structure. This does not determine the multiplier of the algebraic differential.

## 3. The CM calculation

Write $x\sim y$ for equality up to a nonzero algebraic factor. Hashimoto's lattice is $\operatorname{diag}(6,20)$, so the binary form is $[3,0,10]$ with fundamental discriminant $-120$. The Shioda–Mitani parameters are
\[
 \tau_1=i\sqrt{30}/3,\qquad \tau_2=i\sqrt{30}.
\]
By Shioda–Inose the K3 and $E_{\tau_1}\times E_{\tau_2}$ map dominantly to the same Kummer K3. These comparisons can be made over $\overline{\mathbf Q}$. Indeed take algebraic elliptic models using the CM $j$-values. Existence of a dominant rational map over $\mathbf C$ between the resulting algebraic models implies existence over $\overline{\mathbf Q}$ by spreading out its equations and retaining the nonzero generic Jacobian on an open set. Pullbacks of nonzero top forms on resolutions are nonzero, and on these surfaces the spaces of holomorphic two-forms have dimension one. Pullback by a generically finite morphism preserves the rational span of periods of a given form, by pushforward on cycles and rational degree transfer. Resolving points of indeterminacy does not change the period span.

For algebraic invariant differentials choose $\Omega_j$ such that the period lattice of $E_{\tau_j}$ is exactly $\Omega_j(\mathbf Z+\tau_j\mathbf Z)$. All periods on each elliptic curve lie in $\Omega_j\mathbf Q(\sqrt{-30})$. The product form has periods in $\Omega_1\Omega_2\mathbf Q(\sqrt{-30})$ by Künneth. It follows that
\[
 \int_\beta\omega\sim\Omega_1\Omega_2 .
\]

For clarity on conventions, the class number is four. The reduced primitive positive forms are $[a,0,30/a]$ for $a=1,2,3,5$. Indeed $a\le\sqrt{120/3}$, $b$ even with $|b|\le a$, and $4a$ must divide $120+b^2$, excluding nonzero $b$ in this range. The unit group has order two. The Chowla–Selberg formula gives the weight-one modular scale $\pi^{-1/2}P^{1/8}$ up to algebraic factors. The elliptic period for an algebraic differential has an extra factor of $\pi$. For example use the discriminant of the Weierstrass lattice $\Omega_j(\mathbf Z+\tau_j\mathbf Z)$, which is algebraic and proportional to $(2\pi/\Omega_j)^{12}\eta_{\rm Ded}(\tau_j)^{24}$. Thus
\[
 \Omega_j\sim \pi^{1/2}P^{1/8},\qquad
 d\sim \pi^{-1}\Omega_1\Omega_2\sim P^{1/4}.
\]
Equivalently the product version of Chowla–Selberg gives $\prod_{[\tau]}|\eta_{\rm Ded}(\tau)|^2\sim\pi^{-2} P^{1/2}$, and all four elliptic periods are algebraically proportional by isogeny. This checks the exponent independently of the name used for the CM period.

## 4. A separate local check on the statistical density

There is a cusp at the ordinate in question. In the normalization of CS,
\[
 f_G(x)=d-\frac5{12}|x|+O(x^2).
\]
Indeed $G=\sqrt6\sum y_i^3$ on the unit four-sphere in $\sum y_i=0$. At each balanced sign point $s/\sqrt6$ the tangent space splits into the two mean-zero triples. The quadratic Taylor term is $3(|z_+|^2-|z_-|^2)$ in orthonormal coordinates, since the ambient gradient projected to the hyperplane vanishes there. Use the Morse lemma with identity linear part for this quadratic form. After angular averaging the probability element in $u=3|z_+|^2$, $v=3|z_-|^2$ is a smooth weight on the quadrant with value $\pi^2/(9|S^4|)$ at its corner. This follows by angular symmetry of each Taylor expansion, or by averaging a smooth cutoff over the two circle actions. The density contribution is the integral of this weight along $u-v=x$ with measure $dv$ from $\max(0,-x)$ upwards. Its derivative has jump minus the corner weight, and the one-sided second derivatives are bounded. The rest is smooth near zero by coarea, since CS identifies all twenty critical points there. Thus the jump is $-20\pi^2/(9|S^4|)=-5/6$, and evenness gives the coefficient above.

In particular a globally smooth approximation cannot match both one-sided slopes at zero. [Nakagawa, Hashiguchi and Ono v2](https://arxiv.org/pdf/2103.11712v2), partial, introduction and §4 including the definition and paragraph before (6), `arXiv:2103.11712` SHA-256 `56e93baf83b952111c1752db9c8e06cc841c92e8a2c9731eedffcf6c447341f2`, use this normalization. Their smoothness statement immediately before (6), interpreted as differentiability throughout the interval, fails here. This observation does not dispute the use of cosine approximation. [Mulholland 1977](https://doi.org/10.1093/biomet/64.2.401), abstract/metadata only via the reader's browser, explicitly treats singular terms. No assertion of novelty for the cusp, no claim that the particular value at zero was a century-old open problem, and no deduction about full densities from a central value.

## Source boundaries

Zero complete external reads for this note. The given proof uses the normalization and geometry in CS. Additional references below are partial. Cache keys identify shared lit-search PDFs.

- [Hashimoto v1](https://arxiv.org/pdf/0904.0072v1), partial, §3 Proposition 3.1 and §4 Theorem 4.15, especially the $t_4$ entry. `arXiv:0904.0072` SHA-256 `8c31ee0b1eb968f0c5a30d5baf69054164922638df8976d3c6f0ac0d4f807c90`.
- [Schütt v2](https://arxiv.org/pdf/math/0612396v2), partial, §3 equation (4) and Theorems 5–7. `arXiv:math/0612396` SHA-256 `ed422971b56d28532c6e7de4ea8487b33d220e612498fb90a4045023a4047da1`. Shioda–Mitani and Shioda–Inose used via these statements, secondary only. Also [Schütt, sandwich theorems v2](https://arxiv.org/pdf/1109.5988v2), partial, §2 on the rational maps and lattice scaling. `arXiv:1109.5988` SHA-256 `9b910628506a0d5b593e7b00c5ae98a04344b17eec15e2be6fcd4a04a9bff114`.
- [Roy, The Chowla–Selberg Formula](https://www.math.mcgill.ca/darmon/courses/20-21/cm/subham.pdf), 18 November 2020 slides, partial, periods and weighted class number slides 4–9, especially (2) on slide 9. `ChowlaSelberg:subham` SHA-256 `a05da97f680201b52b1a5987a5ce05453667a55e45364e2cb7e9df9931b613d7`. Classical formula via this exposition, secondary only. We use the modular normalization and convert using the lattice discriminant above.

## Mystery ledger

An independent referee checked §§1–3 and the factors in CS and recommended minor clarifications, incorporated above. Section 4 is a subsequent local computation. The ej + tt pass asked whether an arbitrary relative class could contaminate the integral and which part of the period normalization the CM field controls. The blowup and tube settle the former and leave only one anti-invariant period coordinate. The exponent and cancellation of $\pi$ are fixed. The subsequent cycle calculation leaves the differential comparison as the outstanding step for determining $\alpha$ exactly. This is a result for the value at zero only. It gives no formula for the full skewness density.
