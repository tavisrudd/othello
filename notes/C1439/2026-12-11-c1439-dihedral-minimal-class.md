# Dihedral symmetry and the minimal curve class of a cubic threefold

**C1439 · cubic-threefolds · 11 December 2026**

## Result

Let $X$ be a smooth complex cubic threefold. Each of the following hypotheses suffices for the primitive class $\gamma =\theta ^4/4!$ on its intermediate Jacobian $J$ to be the class of an integral algebraic one-cycle:

1. $X$ has an automorphism of order five.
2. $S_3$ acts faithfully on $X$.

In both cases $X$ has universally trivial $CH_0$, or equivalently an integral Chow decomposition of the diagonal. The quantifier concerns each individual smooth complex member, including members with extra endomorphisms. Universal triviality means that the degree map is an isomorphism after every field extension of the complex ground field.

The first result applies on the two-dimensional order-five locus. The second applies, in particular, to the three-dimensional deformation locus selected by the normalizer of a three-cycle in the marked icosahedral pencil. Its three-parameter Segre monodromy diagram is formal at two. Below are independent proofs of the geometric conclusion and of this diagram calculation. The constructions concern cycle *classes*, with signed integral cycles allowed. Stable rationality, rational parametrizations of odd degree, descent of cycles to a number field, and priority for these conclusions are separate questions.

## 1. A dihedral splitting with controlled denominators

Write $D_p=\langle r,t : r^p=t^2=1, trt=r^{-1}\rangle$ for $p=3,5$. Let it act by origin-preserving automorphisms of a complex principally polarized abelian variety $J$. Put $R=\mathbb Z[1/p]$. The idempotent $e=(1+r+\cdots +r^{p-1})/p$ in $\mathrm{End}(J)\otimes R$ splits off $F=(J^{\langle r\rangle })^0$. Write $P=(1-e)J$ for the image of a denominator-cleared multiple. Images of these rational projectors are ordinary abelian subvarieties. Addition $F\times P\to J$ is an isogeny whose kernel is killed by $p$: $pe$ acts as $p$ on $F$ and zero on $P$. This splitting in the category with Hom groups tensored with $R$ is equivariant for the dihedral action.

On $P$, $1+r+\cdots +r^{p-1}=0$. Let $O=R[\zeta _p]$, $S=R[\zeta _p+\zeta _p^{-1}]$. Rotation gives the $O$-action and $t$ acts on the coefficients by complex conjugation. The appropriate block of the dihedral algebra is
$$
O\rtimes \langle t\rangle  \simeq \mathrm{End}_S(O)=M_2(S).
$$
Indeed $1,\zeta _p$ form an $S$-basis. An arbitrary $S$-linear operator is uniquely $z\mapsto a z+b\bar z$, $a,b\in O$: solve for $a,b$ by evaluation on $1,\zeta _p$. The determinant $\zeta _p^{-1}-\zeta _p$ is a unit in $O$, since $1-\zeta _p^2$ has norm $p$. This argument introduces no denominator at two.

Here is the useful choice of reflection. In the very same basis, $rt:z\mapsto \zeta _p\bar z$ sends $1\mapsto \zeta _p$ and $\zeta _p\mapsto 1$. Thus its matrix **exchanges the two factors exactly**. The two diagonal matrix units split $P$ into a square $B\times B$ over $R$, with that reflection acting by exchange. Explicitly, take the abelian subvariety $B$ given by the image of $p^k e_{11}$ for a denominator-clearing $k$; the reflection identifies it with the other image. Addition from the two copies is an isogeny. Its kernel is killed by $p^k$ since $p^k e_{11}$ is $p^k$ on one image and zero on the other. Consequently $F\times B\times B\to J$ is an isogeny of $p$-power degree. All transports of homology below use its pushforward isomorphism over $R$. No choice of product polarization is required.

## 2. The integral mixed-class calculation

Suppose first that $F$ is elliptic and $B$ is an abelian surface. Every $D_p$-invariant Hodge class of homological degree two and type $(-1,-1)$ on $J$ is algebraic over $R$.

Use the integral Künneth decomposition of $H_2(F\times B\times B,R)$. It is a decomposition of Hodge structures. The mixed term between $F$ and $P$ of an invariant class vanishes: rotation fixes $H_1(F)$, and $eH_1(P)=0$. The pure terms on $F$ and the two copies of $B$ are algebraic. On a surface this is integral Lefschetz $(1,1)$ under Poincaré duality, also valid after localizing coefficients.

Set $V=H_1(B,R)$. Exchange of factors acts on the remaining mixed term $V\otimes V$ by **negative transposition**, by the homological cross-product sign in degree one. Its fixed lattice is the image of
$$
a:\bigwedge^2 V \hookrightarrow  V\otimes V,\qquad x\wedge y\mapsto x\otimes y-y\otimes x .
$$
For a basis of $V$, an antisymmetric tensor has zero diagonal because $R$ is torsion-free, and is the sum of its upper-triangular coefficients times the displayed differences. This proves the image assertion integrally, without dividing by two. The map is a Hodge morphism injective over the rationals; the unique preimage of a Hodge tensor is a Hodge class in $\bigwedge^2 V=H_2(B,R)$. Represent it by a divisor cycle $D$ on $B$ over $R$. With $i_1,i_2$ the factor inclusions and $\Delta$ the diagonal embedding, the cycle
$$
\Delta _*D-(i_1)_*D-(i_2)_*D
$$
has precisely that mixed Künneth class and zero pure components. Push forward to $J$. This proves the assertion, including when $B$ has additional endomorphisms. Invariance of the homology class suffices.

**The other fivefold case.** The same argument works when $\dim F=3$ and $\dim B=1$. Here is the extra input for the pure $F$-term. The rotation average is Rosati self-adjoint. In the principal polarization of $J$, $P=F^{\perp}$: orthogonality follows from the self-adjoint projector, and the kernel of $J\to F^{\vee}$ is connected by duality of abelian varieties. Thus the restriction polarization on $F$ has kernel $F\cap P$, killed by $p$. Quotient $F$ by a maximal isotropic subgroup of this finite polarization kernel. The descended polarization is principal and the quotient map has $p$-power degree. Every principally polarized complex abelian threefold is a Jacobian or a product of Jacobians (Oort–Ueno). Such products satisfy the integral Hodge conjecture for one-cycles (Beckmann–de Gaay Fortman, Theorem 1.2). Transport along the quotient isogeny gives algebraicity of Hodge one-classes on $F$ over $R$; pushforward after flat pullback multiplies by the degree, and pullback after pushforward on cohomology is the sum of translations by kernel points. These translations are homotopic to the identity, so both composites multiply by the same invertible degree. For the elliptic $B$, its pure and antisymmetric preimage classes are multiples of its fundamental class. This proves the assertion in the second case.

## 3. Passage to integral cycles on cubics

Take the homology class Poincaré dual to $\gamma$. It is integral and preserved by every polarized automorphism. Sections 1–2 show that $p^k\gamma$ is algebraic integrally for some $k$. For every smooth complex cubic threefold, $2\gamma$ is algebraic by the Prym construction (Voisin, proof of Corollary 4.4 and discussion of Theorem 4.5). Since $p$ is odd, Bézout gives an integral cycle of class $\gamma$. For $p=5$ there is an independent check: $24\gamma =\theta ^4$ is algebraic, and $24$ is coprime to $5^k$. Voisin's Theorem 1.7 gives the asserted equivalence with universal triviality of $CH_0$.

*Order five.* Van Geemen–Yamauchi, §§1.2–1.4, give the dihedral extension and show that the fixed abelian subvariety of the rotation is elliptic (Proposition 1.5). Their two-parameter affine normal form omits one smooth isomorphism class, $X_0$ of Remark 1.3. In its equation
$$
x_0^3+x_1^2x_3+x_1x_2^2+x_2x_4^2+x_3^2x_4=0,
$$
the permutation $(1\,4)(2\,3)$ interchanges the indicated monomials and inverts the rotation with eigenvalues $1,\zeta ,\zeta ^2,\zeta ^3,\zeta ^4$. The invariant tangent dimension is again one. Thus the argument covers the full smooth locus. Sections 1–2 supply the denominator control and mixed-class calculation needed in addition to the rational isogeny decomposition.

*$S_3$.* Apply §1 to $D_3=S_3$ and its normal rotation subgroup. In $T_0J$ the primitive third-root eigenspaces have equal dimension $b$, since a reflection exchanges them, and the invariant subspace has dimension $5-2b$. Here $b>0$. Indeed the Griffiths residue description of $H^{2,1}$ for a cubic threefold is by linear forms times the residue volume factor, so its projectivized action detects any nonidentity linear automorphism of the cubic. Every automorphism acts linearly on its projective embedding. Equivalently, a rotation acting trivially on $J$ would act trivially on the reconstructed projective cubic tangent cone. Thus $b=1$ or $2$; both cases of §2 apply. This argument covers both rotation signatures in a faithful $S_3$ action. Voisin's order-three example following Corollary 4.4 has fixed tangent dimension three. The marked Segre family below has fixed dimension one.

*Consequences for other papers.* Beckmann–de Gaay Fortman's Theorem 1.1 and Corollary 4.1(ii) now give the integral Hodge conjecture for one-cycles on **every finite product** of the intermediate Jacobians covered above. The factors may be distinct and may have extra endomorphisms. Theorem 1.1 of cubic-stabilization-m1 gives irrationality of $X\times \mathbb P^1$ for these smooth cubics, alongside the universal triviality of $CH_0$. These implications use no isomorphism of principally polarized products.

## 4. The three-orbit test at the Segre cubic

Take $H=N_{A_5}(C_3)$ in the transitive six-point $A_5$ of the pencil. It is $S_3$. On the six coordinates the rotations have no fixed points and the involutions have two. Burnside's formula gives two orbits; they are two copies of the natural three-point action. Label corresponding coordinates $a_1,a_2,a_3$ and $b_1,b_2,b_3$. On their sum-zero five-space the representation is $\mathbf{1}\oplus 2\,\mathrm{Std}$. In particular the rotation has one invariant direction. The invariant cubic forms constitute an eight-dimensional space: the symmetric-cube character on the identity, a transposition and a three-cycle is $35,3,2$, giving $(35+3\cdot 3+2\cdot 2)/6=8$. The smooth invariant equations form an open in $\mathbb P^7$, nonempty because the smooth icosahedral pencil is included. The projective centralizer has dimension four ($\mathrm{GL}_1\times\mathrm{GL}_2$ modulo scalars). Smooth cubic stabilizers are finite. Forgetting the marking has finite fibers on the quotient, since each fixed cubic has finitely many embeddings of $H$ into its finite automorphism group. The resulting locus has dimension three. Each member satisfies §3.

**Clean intersection of the two positive families.** Keep the subgroup embeddings in the marked Segre chart. On the ten unordered pairs of the five-letter model of $A_5$, the pentagon $D_5$ has two orbits (edges and diagonals), while $A_5$ is transitive. Thus the $D_5$-, $S_3$- and $A_5$-fixed smooth germs have dimensions two, three and one. For this dimension count use the oriented permutation action on the smoothing lines, or the equivariant parameters described below. The chosen $D_5$ and $S_3$ generate $A_5$: the order of their subgroup is divisible by 30 and $A_5$ has no index-two subgroup. Their two fixed germs intersect in the $A_5$-fixed Clebsch pencil. This holds scheme-theoretically, since being fixed by the two subgroups on test points is equivalent to being fixed by all their products. Their tangent spaces intersect in the tangent to that pencil, by the same invariant-space identity. The statement is local with specified embeddings; forgetting the marking can identify other translates.

There is also a **direct** check of the proposed obstruction. Use the ten Segre node lines of balanced sign vectors, up to sign, in the sum-zero space. These give the rational realization of the vanishing rays in the C1439 marking: the six signed shell-zero linear forms send each ray to six signs, summing to zero, and give a rank-five coordinate map (C1439 marked-chart note §§1–2). In detail, put the six signed shell-zero row forms in a matrix $U$ as in segre_marked_chart_theorem.py. For a coordinate permutation $\pi$ the lift $M_\pi$ is defined by $u_jM_\pi=u_{\pi(j)}$ on the first five rows; the sixth follows from their unique relation $\sum_j u_j=0$. Hence $U(M_\pi v)$ is exactly the row-permutation of $Uv$ with $j$th entry $(Uv)_{\pi(j)}$. Changing the representative $v$ of a ray changes all six signs together. Thus the map on the ten unoriented lines intertwines the ray action with the action on unordered complementary triples (with the same permutation convention throughout). In the following expressions letters $a_i,b_i$ denote the corresponding coordinate unit vectors. Set
$$
u=\sum_i(a_i-b_i),\qquad v_{ij}=u-2a_i+2b_j .
$$
The three orbits are $A=\{u\}$, $B=\{v_{ii}\}$, $C=\{v_{ij}:i\ne j\}$. The earlier signed fixed vector of $A_5$ has all entries nonzero, so it orients the ten smoothing lines compatibly. In local equivariant coordinates the subgroup identifies the smoothings in each orbit. More explicitly, at a node its stabilizer acts trivially on the conormal line after this orientation. Averaging a local equation over that stabilizer gives a generator of the same prime ideal with the same first derivative; transport it to the other nodes. These ten equations form local parameters by normal crossings, and on the fixed germ they coincide orbit by orbit. Each of its three boundary loops sums the rank-one monodromy forms for the corresponding orbit.

For a nonempty collection of boundary coordinates the saturated image of their summed monodromy is the saturation of the span of their node vectors: the kernel of a sum of their positive semidefinite squares is the intersection of their kernels. Compute these spans over the rationals, *then* saturate in the integral vanishing lattice as required by EGFS Definition 1.10. This avoids reducing balanced sign representatives modulo two.

- The three vectors $v_{ii}$ are independent because their first triples are the columns of $J_3-2I_3$, and $\sum_i v_{ii}=u$.
- $v_{12}+v_{23}+v_{31}=u$ and $v_{ij}+v_{ji}=u-v_{kk}$ for distinct $i,j,k$. The six off-diagonal vectors therefore span the three diagonal vectors. Modulo the latter, $v_{12},v_{13}$ are independent: the three pair-sums $x_{a_i}+x_{b_i}$ vanish on the diagonals and give two independent differences on these off-diagonals. Thus the six already span rank five.

| Union of orbits | A | B | C | AB | AC | BC | ABC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Saturated rank | 1 | 3 | 5 | 3 | 5 | 5 | 5 |

The actual sublattices consequently lie in **one primitive flag** of ranks $1,3,5$. Choose an integral basis of the total vanishing lattice adapted to that flag. In EGFS's group-cochain description, to each ordered wedge of basis vectors at a vertex assign the ordered cup product of the corresponding degree-one cocycles on the dual lattice. Each inclusion is a coordinate inclusion in this basis, so pullback on the dual group cochains respects these choices. The resulting additive cochain map from exterior cohomology with zero differential is a quasi-isomorphism at every vertex, by the cohomology of a free abelian group. This proves diagram formality at two (EGFS Proposition 3.10 and Lemma 3.11); it requires no assertion of strict graded commutativity of the cup product. EGFS Theorem 1.11 independently predicts this outcome from §3 under its algebraic-family and SNC hypotheses. The direct flag proof shows precisely where the obstruction disappears.

## 5. Removing the reflection: two exact tests for the cyclic germ

Restrict to the order-three rotation of §4, of tangent signature $(1,2,2)$ on $J$. The Segre node orbits are now $A=\{u\}$ and three triples $B_d=\{v_{i,i+d}:i\in\mathbb Z/3\}$, indexed by $d=0,1,2$. Thus the fixed smoothing germ has dimension four. Each triple has rank three (its first three coordinates are the columns of $J_3-2I_3$) and sums to $u$. Two different triples span rank five. Indeed a linear form with coefficients $(a_i',b_i')$ that vanishes on both has $a_i'-b_{i+d}'=a_i'-b_{i+e}'$ for all $i$ and $d\ne e$. All $b_i'$ are equal, then all $a_i'$ are equal, and the remaining equation $3(a'-b')=2(a'-b')$ forces $a'=b'$. This linear form vanishes identically on the sum-zero space.

**Formality.** After saturation the cyclic diagram factors through the poset with bottom the primitive line $U$, three incomparable rank-three middle lattices, and top the full lattice $M$. Choose an integral retraction $M\to U$ and restrict it to all vertices. In the covariant group-cochain model of §4 this splits off the constant complex for $U$. The complementary complex vanishes at the bottom. It is extension by zero of a complex on the quiver with three arrows from the middle vertices to the top. Its cohomology is free at each vertex by EGFS Lemma 3.11 and the splitting. Any such representation over $\mathbb Z_\ell$ has projective dimension at most one: use the sum of the represented projectives tensored with the vertex modules surjecting onto it; the kernel is the sum, over arrows, of the projective at the head tensored with the tail module. Thus all higher Postnikov extensions between its cohomology diagrams vanish and the bounded-cohomology complex splits. The constant diagram at the cochains of the rank-one lattice splits by the cohomology of a circle. Extension by zero and pullback to the original index poset are exact. This proves formality at every prime. So even this next Segre corner cannot supply the proposed nonformality obstruction.

**What remains to decide geometrically.** Let $E=(J^{C_3})^0$ and $P=E^\perp$. The rotation average gives an addition isogeny $q:E\times P\to J$ of 3-power degree. The restriction polarization $\lambda_P$ has 3-primary kernel, by the same orthogonal-complement argument as in §2. Choose a maximal isotropic subgroup and write $\rho:P\to A$ for its quotient, with $\rho^*\theta_A=\lambda_P$ and $(A,\theta_A)$ a principally polarized fourfold. On $E$ the restriction is $a\eta$ for a power $a$ of three, where $\eta$ is the point class. In cohomology, with product pullbacks understood,
$$
 q^*\gamma_J=\rho^*(\theta_A^4/4!)+a\eta\,\rho^*(\theta_A^3/3!).
$$
The first summand is a zero-cycle class on the fourfold factor. Over $\mathbb Z_{(2)}$, the two isogeny degrees and $a$ are units. Pullback and pushforward along them show that algebraicity of $\gamma_A=\theta_A^3/3!$ over $\mathbb Z_{(2)}$ implies that of $\gamma_J$. Conversely apply $q^*$ to an algebraic representative of $\gamma_J$ and push to $A$ via projection off $E$ and $\rho$: the first summand integrates to zero and the second gives $a\deg(\rho)\gamma_A$. Using the algebraicity of $2\gamma_J$ gives the exact equivalence
$$
 X\text{ universally }CH_0\text{-trivial}\quad\Longleftrightarrow\quad
 \text{some odd multiple of }\theta_A^3/3!\text{ is algebraic on }A .
$$
This test holds for each allowed choice of the principal quotient. It locates the missing cycle in dimension four; the marked theta computation does not decide it.

## Evidence boundary and sources

This is a proof by integral algebra and Hodge theory. No shell enumeration, finite search, or numerical experiment is used to establish the new claims. Independent proof checks covered the dihedral factor exchange and the matched-triple flag. A fresh Astra referee read of the main argument recommended minor revision, in particular a justification of the equivariant identification of the ten rays with complementary triples; §4 now gives the intertwining formula. A separate check of the cyclic diagram used the same primitive-line splitting. This task report concerns theorem validity. The source comparisons used selected sections; zero external papers were read end to end for this report. A literature-priority verdict is open.

- [Van Geemen–Yamauchi, arXiv:1506.05346v3](https://arxiv.org/pdf/1506.05346v3), partial, §§1.2–1.4, Lemma 1.2, Remark 1.3 and Proposition 1.5. Cached PDF SHA-256 f263d78728391fc9c1ff836293a484e5caec66b3178ecab3aa1d54b14855baed.
- [Voisin, On the universal CH₀ group of cubic hypersurfaces](https://doi.org/10.4171/JEMS/702), partial, Theorem 1.7, Corollary 4.4 and discussion at Theorem 4.5, journal PDF SHA-256 238ece97986c61507ba65234e5a47c398c7fdf069226e92f27df5c7e1b5c37b7. This also supplies established positive families of codimension at most three in the ten-dimensional moduli space.
- [Oort–Ueno, Principally polarized abelian varieties of dimension two or three are Jacobian varieties](https://ir.cwi.nl/pub/27912), abstract/metadata only, CWI journal record. Used for the classification of complex principally polarized abelian threefolds.
- [Beckmann–de Gaay Fortman, Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties](https://arxiv.org/abs/2202.05230), partial, Theorems 1.1–1.2 and Corollary 4.1(ii). These are used for the pure threefold term and the product corollary. Cached PDF SHA-256 ab63a64cc5be9444c4eb36609f4831e662e0f95b19e9be07d5ddb5d7d82f9fbc.
- [Engel–de Gaay Fortman–Schreieder, arXiv:2507.15704v4](https://arxiv.org/pdf/2507.15704v4), partial, Definition 1.10, Theorem 1.11, Proposition 3.10, Lemma 3.11 and §9. Its nonformality theorem for the full Segre diagram is compatible with the formal three-orbit restriction. Cached v4 PDF SHA-256 0b22fe30fa822e27c5baaa1b6573ee2647fc453fc2cf412d3e512bc9b48eb478.
- Internal comparison: cubic-stabilization-m1, six-axis companion, §2 (paragraph following the odd-degree polarized isogeny restrictions). The isogeny used here can carry a mixed polarization. The exchange argument treats the mixed homology component directly. The common Clebsch pencil already has the positive conclusion in that companion. Individual examples such as Fermat also have older proofs.

## Mystery ledger and closeout

1. **Settled: the prime two in the mixed term.** The basis $1,\zeta _p$ makes rotation times reflection an exchange. Antisymmetric tensors have an integral exterior preimage; the factor of two from antisymmetrizing never enters.
2. **Settled: the proposed negative test.** Three independent loops can carry a formal diagram. Here all saturated images form a flag. Geometry goes further and gives a positive theorem throughout the smooth locus.
3. **Settled: exceptional fibers and products.** The argument uses subgroup invariance of the polarization and Lefschetz on the small factors, so endomorphism jumps create no gap. The order-five exceptional normal form carries the required involution. The product consequence follows from the cited integral Fourier theorem.
4. **Settled obstruction; open cycle question.** Removing the reflection gives the four-dimensional cyclic deformation germ of §5. Its actual Segre diagram is formal at two. The remaining question is whether an odd multiple of the minimal curve class of the associated principally polarized fourfold is algebraic. A different degeneration or a cycle construction on that fourfold is needed to decide it.
5. **Open: independent review and literature scope.** Compare any proposed manuscript theorem against existing symmetry loci and odd-degree cycle constructions, in particular for the $S_3$ assertion. This note makes no claim about novelty of each fiber or a change of stable-rationality behavior.
