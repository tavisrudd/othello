# Cold referee on the pin kernels and their integral images

Independent gpt-6-astra report on the supplied proof packet. The packet supplied the quartet realization as a prior theorem. The higher-dimensional balancing argument and a focused review of that argument are recorded below.

The submission gives explicit determinant descriptions of evaluation kernels in eight and ten slots, together with an integral lifting argument across a sufficient depth gap. Its principal contribution is the separation of rational geometry from integral generation: the seven-pin problem reduces to a cubic flag family with specified fibre ranks, while the five-pin kernels admit linear determinant parameterizations. The scope is substantial but restricted: unrestricted eight-slot integral generation remains open in the argument.

The local linear algebra appears correct. The geometric conclusions require additional realization results beyond the permitted quartet theorem.

**Correctness.** The seven-pin classification handles both necessary cases. A rank-seven pinned configuration gives a rank-two bilinear annihilator; a dependent pinned configuration gives the displayed chart after Gale duality. The rank-one exclusion and complementary-minor argument are sound. The determinant has degree two in \(a\) and one in \(b\), and its invariance under \(b\mapsto b+\lambda a\) gives the stated flag interpretation.

The fibre ranks \(4,3,0\), for maximal collinearity \(k\le4,k=5,k=6\), respectively, follow from the complementary-minor equations. In particular, the arguments for \(k=3,4\) supply enough tests to force \(b\in\langle1,t,a\rangle\); the five-point stratum leaves both outsider values free. These are characteristic-zero statements, valid over \(\mathbf Q_2\), without an integral minor bound.

The finite-grid separation argument also works: quadratic interpolation at \(u,v,u+v\) remains valid in characteristic two, and saturation supplies the spanning assertion for reduced evaluations. This proves generation by the integral kernels, not by their association directions.

For five pins in eight slots, the cofactor relation space is exactly two-dimensional, so \(A_z\) has dimension three. The two shallow covariants separate the two parameter families, giving a linear map of rank six. For ten slots, the representation decomposition gives the simultaneous kernel as the tensor product of the two three-dimensional standard-channel kernels. The conic construction injects the auxiliary three-space into the right kernel, and expansion of the combined determinant realizes all nine dimensions.

**Major comments.**

1. **The higher-dimensional balancing theorem is an essential external dependence.** The permitted quartet theorem does not establish that every rational four-plane or five-plane association direction has its primitive projected generator realized on the fixed elliptic product. This is needed for the eight-slot and ten-slot algebraicity statements, and for the association lifts in the image theorem. State and prove the required theorem, or make these conclusions explicitly conditional. Row rescaling preserves the projective tensor direction; that alone does not prove the asserted primitive integral realization.

2. **The sufficient-depth lifting argument is otherwise convincing.** The supplied row-constrained syzygy construction supports the pencil completion. Pinned integrality follows from the row constraints, and finitely many transverse evaluations give a common depth threshold, including unequal depths. The off-diagonal lifts use the supplied pair-relation lemma and the permitted quartet realization. Once higher-dimensional balancing is available, approximation modulo \(p\), followed by Nakayama, proves image surjectivity. Together with kernel inclusion, this yields \(G=H\) for arbitrary shallow triples.

3. **Make the integral approximation step explicit.** Specify the ambient tensor lattice and precision sufficient to preserve content, integrality, and the normalized residue. Approximants need not remain in the evaluation kernel; closedness of the ambient submodule \(G\) correctly handles this. Likewise, perturbing a *nonzero* seven-pin determinant into the uniform chart preserves its normalized residue at sufficiently high precision. This does not establish saturation of the flag span.

4. Ancillary claims invoking integral contraction, six-slot generation, or the all-degree conclusion through nine factors require additional stated dependencies. They do not follow from the quartet theorem alone.

**Exposition and minor comments.** Distinguish consistently between local determinant directions, rational directions, and primitive geometric classes. Explain that the five-dimensional quotient is the underlying vector space, whereas its flag variety has dimension seven. Give the five-to-three evaluation-rank calculation directly to avoid an apparent circular cross-reference. Replace the “mystery ledger” sections with precise statements of proved results and remaining obligations.

**Recommendation: major revision.** The determinant classifications and rank calculations provide a coherent mathematical core. Publication requires a precise foundation for the higher-dimensional primitive realization claims and a consolidated integral lifting argument; with those supplied, the sufficient-depth corollary follows as claimed.
## Resolution in the research reports

The [five-pin report](report--five-pin-kernel.org) now gives the arbitrary-dimensional balancing argument, the required approximation precision, and a direct evaluation-rank calculation. The full [row-balancing proof](../C1311/report--grassmannian-normalization.org#balancing) works on the fixed elliptic product in every even number of slots. The branching-triple result uses these inputs together with the [five-to-three image theorem](report--five-pinned-associations.org). Its revised off-diagonal proof uses a pair and a quartet. The seven-pin flag report distinguishes its integral spanning test from rational spanning and records the dimension of the parameter variety.

## Focused cold review with the balancing proof supplied

**Recommendation: accept the argument, with minor clarifications.** Taking the linked five-ray image theorem and the stated representation-theoretic dimensions as dependencies, I find the balancing proof valid. It supplies the claimed passage from determinant directions to integral algebraic classes on the fixed product. For arbitrary \(p\)-adic pins, the conclusion is membership in the \(\mathbf Z_p\)-span of such classes; that distinction should remain explicit.

1. **The integer-potential argument is correct.**

   Nonzero multilinear projection guarantees an invertible transversal. Minimality of \(B\) therefore makes every principal minor of \(M\) integral, including the zero minors.

   The negative-cycle contradiction works. Choose a simple cycle of minimum mean cost and, among these, minimum length. After subtracting its mean and applying shortest-path potentials, every edge has nonnegative reduced cost and every selected-cycle edge has cost zero. Any additional zero-cost edge between selected vertices closes a shorter zero-cost cycle. Thus the selected cycle supplies the unique zero-cost permutation in the corresponding principal determinant. Its original valuation is negative, and cancellation is impossible. Loops cause no exception.

   The scaling sign is also correct:
   \[
   v_p\!\left(p^{-w_i}M_{ij}p^{w_j}\right)
   =v_p(M_{ij})+w_j-w_i\ge0.
   \]
   Consequently the scaled transversal generates the entire column lattice.

2. **The denominator is correct on the fixed product, but its geometric justification should be stated.**

   Let \(f:E^k\to A\) realize the rational row matrix after clearing denominators, and let \(B=f(E^k)\). The inclusion \(B\hookrightarrow A\) induces a saturated inclusion on integral homology, so restriction
   \[
   H^1(A,\mathbf Z_p)\longrightarrow H^1(B,\mathbf Z_p)
   \]
   is surjective. Thus the full column lattice in the source’s rational cohomology is exactly \(f^*H^1(B,\mathbf Z_p)\).

   This identifies its covolume with the denominator in the word integrals. Equivalently, determinants computed on the source must be divided by the isogeny degree to the connected image. The least valuation of **all** maximal minors gives precisely that covolume valuation.

   This argument uses the actual lattices \(L_i\), as your matrix does. It therefore accommodates distinct isogenous elliptic curves without an unstated integral identification of their markings.

   Once a transversal generates this lattice, its normalized word coefficient is a unit. Hence the multilinear projection is primitive in the ambient integral tensor lattice, and therefore in the stated saturated block.

3. **Signs and globalization introduce no obstruction.**

   With fixed ordering conventions, exterior and Poincaré-duality signs are fixed signs on the word coordinates. Row scaling multiplies every transversal determinant by \(\prod_i\lambda_i\); changing the image covolume contributes another common scalar. The projective multilinear class is consequently preserved.

   Outside finitely many primes, the columns are integral and a fixed nonzero transversal determinant is a unit. The finite product of local scaling factors therefore works globally. At another prime those factors are units and preserve the relevant lattice indices. The successful transversal may vary with the prime: primitivity requires gcd one among the coefficients, not one coefficient equal to \(\pm1\).

   Clearing a common denominator does not change the connected image. Finally, the elliptic projectors have integral algebraic correspondences, so their application produces an actual integral algebraic cycle class, rather than merely a rational Hodge class.

4. **The eight- and ten-slot determinant constructions support the claimed realization.**

   In eight slots, the cofactor relations leave three independent covariants, and the two shallow covariants separate their two copies. Laplace expansion gives, up to an overall sign and compatible bracket conventions,
   \[
   [s_2,s_3][s_1,A_x]-[s_1,s_3][s_2,A_y].
   \]
   Thus no parameter-dependent sign disrupts the rank-six argument.

   In ten slots, injectivity of \(b\mapsto R_b\) is correctly proved as a map to **polynomial covariants**, with the right variables free. The triple/pair specialization proves it, since distinct conic points have independent triples and the pair spans have zero common intersection. The final expansion is, up to a fixed sign,
   \[
   \sum_i\Delta_i\,R_{b_i}(w_i).
   \]
   Expressing \(b_i\) in a basis of \(P\) gives three independently variable left cofactor covariants. This realizes the nine-dimensional tensor product. Neither construction introduces a denominator problem; balancing subsequently removes the content of each rational association direction.

5. **Approximation for arbitrary pins is valid, with an explicit normalization.**

   Write \(H_p=H_{\mathbf Z}\otimes\mathbf Z_p\). For a primitive target \(h\in H_p\), choose a coordinate \(h_j\) that is a unit. Approximate its local realizing row matrix by rational matrices. Full rank and nonvanishing persist, and their determinant directions converge to that of \(h\).

   If \(g_m\) is the globally primitive balanced generator of the \(m\)-th rational direction, then eventually \((g_m)_j\) is a \(p\)-adic unit and
   \[
   h_j\,\frac{g_m}{(g_m)_j}\longrightarrow h.
   \]
   These approximants belong to \(G\). This avoids any need to control the balancing scalars themselves.

   Every \(\mathbf Z_p\)-submodule of finite free \(H_p\) is finitely generated and closed. Hence \(h\in G\), even though the approximating classes may leave the evaluation kernel. The same reasoning applies to the simultaneous ten-slot kernel. The displayed quotient identification then follows directly from \(\ker(\mathrm{ev}|_{H_p})\subseteq G\).

The requested edits are therefore expository: add the lattice–covolume justification in item 2; fix one compatible cofactor/bracket sign convention; insert the normalization formula in item 5; and distinguish \(\mathbf Q\)-rational data from \(K=\mathbf Q_p\) data. In particular, qualify “all algebraic” for arbitrary pins as “contained in the \(\mathbf Z_p\)-span of projected integral algebraic classes.” With these clarifications, the stated conclusions follow, including the deliberate limitation that the remaining evaluation-image quotient is not settled by the kernel constructions alone.

## Separate cold check of the seven-point degeneration

A fresh gpt-6-astra read verified the secant and vertex ranks, the six-point matroid-partition step, and the exact four Smith exponents \(s,s,s,r\) for an arc that follows a secant to order \(s\) and leaves it at order \(r>s\). Its unit check uses the coefficient on a triple avoiding both endpoints. After division by the transverse parameter that coefficient is a nonzero triple minor times the difference of two abscissae. The unit survives even when the coefficient of the second endpoint specializes to zero. The [flag report](report--seven-pin-flags.org) includes its qualifications for integral specialization: distinct residue abscissae, primitive transverse data, and two residue units at an interior secant.
