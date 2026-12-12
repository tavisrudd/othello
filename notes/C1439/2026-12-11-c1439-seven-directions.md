# C1439 · Seven directions suffice for variational reconstruction

11 December 2026 · Proof report following the full read of Voisin v2

## Statement

For a family of smooth complex cubic threefolds let $V$ be the tangent space of the intermediate Jacobian at the origin, identified projectively with the five-dimensional ambient vector space by Griffiths residues. Let $D\subset\operatorname{Sym}^2 V$ be the image of the derivative of the period map along the family, in normalized periods. Define
\[
 K(D)=\{P\in\operatorname{Sym}^3 V^*:P(B,-)=0\ \forall B\in D\},\qquad
 E(D)=\{A\in\operatorname{End}(V):AB=BA^t\ \forall B\in D\}.
\]
We view $P$ as a symmetric trilinear form. Contraction uses the full symmetric matrix. Both tests are invariant under changing the frame.

**Criterion.** Suppose an irreducible complex algebraic family satisfies
$\dim K(D)=1$ at one smooth base point. Then for a very general member $X$ of this family, *every* smooth cubic threefold $Y$ with $J(Y)$ isogenous to $J(X)$ is projectively isomorphic to $X$. If $X$ also has no cohomological decomposition of the diagonal, the same conclusion holds for every smooth cubic threefold stably birational to $X$. For first stabilization alone, the Hodge conservation result of `cubic-stabilization-m1` supplies the rational Hodge isomorphism without a diagonal assumption.

**Realizability and sharpness for this test.** There are seven-dimensional algebraic families satisfying the criterion, given below by a condition on their first-order smoothing directions at the Segre cubic. Any extra family directions preserve the tests. Six directions always leave $\dim K(D)\ge 35-6\cdot5=5$. This is sharpness for the linear contraction method, with no claim that every seven-plane works or that six directions plus higher derivatives could never suffice.

## 1. From a single rank test to isogeny rigidity

The smooth Jacobian-ring multiplication formula puts the equation $F$ in $K(D)$, since each polar quadric lies in the period conormal. See `2026-12-11-c1439-nodal-reconstruction.md` §4.1 and Voisin §4. Thus the first test recovers the equation up to scale. The second always contains scalars. Both are open rank conditions on the smooth base, using the algebraic Hodge filtration, its second fundamental form and the polarization.

**Automatic polarization control.** If $K(D)=\mathbb C F$ with $F$ smooth then $E(D)=\mathbb C I$. Here is a simplification suggested by the independent review. Necessarily $\dim D\ge7$. If $A$ in $E(D)$ is nonscalar, all polynomials in $A$ also belong to $E(D)$.

If there is just one eigenvalue, a power of the nilpotent part gives $0\ne N$ with $N^2=0$. Take $\ell=N^t h\ne0$. Then $\ell^t B\ell=h^t N B N^t h=h^t B(N^t)^2h=0$ for every $B\in D$. Thus $\ell^3\in K(D)$, impossible for a smooth generator.

Otherwise a polynomial spectral projector splits $V=U\oplus W$ with $\dim U=1$ or 2 and forces every $B\in D$ to be block diagonal. Let $H$ be its annihilator, meaning the annihilator of $D$ within the block-diagonal quadrics. Projecting the five partials of $F$ to their pure blocks gives elements of $H$. Their restrictions to $W$ have no common projective zero by smoothness, so span at least $\dim W$ dimensions by the projective dimension theorem. For a $2+3$ split this contradicts $\dim H\le3+6-7=2$. For a $1+4$ split $\dim H\ge4$, hence at least three independent elements of $H$ are supported entirely on $W$. Multiplying each by the linear coordinate on $U$ gives a cubic in $K(D)$, since its partials are either that pure quadric or mixed quadrics. This too is impossible.

Here are the quantifiers in the isogeny argument. Work on local smooth parameter spaces with level or with equations, and use the algebraic intermediate-Jacobian families (equivalently the Albanese families of Fano surfaces). Graphs of isogenies with variable smooth cubic target lie in countably many algebraic parameter spaces of finite type by relative Hilbert schemes and the graph and homomorphism conditions. One may stratify them into smooth locally closed pieces mapping submersively onto smooth locally closed parts of the base by generic smoothness and Noetherian induction. Discard the closures of all nondominant images. At a remaining point **each** isogeny therefore spreads over a local analytic neighborhood, allowing the target cubic to vary, by taking a local section through its parameter. The same applies to endomorphisms of the source, including those arising from a rational projector after clearing denominators.

Transport the target polarization over such a neighborhood by the isogeny. Relative to the source polarization it is given by a flat rational self-adjoint endomorphism. Its action on the two Hodge graded pieces $V^*,V$ is $A^t,A$ by self-adjointness. Differentiating compatibility with the filtration gives $AB=BA^t$ for every $B\in D$. The preceding lemma makes $A$ scalar. Self-adjointness makes the scalar real, and rationality then makes it rational. It is positive for a polarization. The same argument excludes every proper positive-dimensional abelian subvariety of the very general source, by its rational orthogonal projector. Thus the source is simple.

The family isogeny now identifies the two polarized variations up to one scalar. If $S:V_X\to V_Y$ is its tangent isomorphism and the polarization multiplier is $\mu$, pullback on the Hodge pieces is $S^t$ and $\mu S^{-1}$. Compatibility gives $B_X S^t=\mu S^{-1} B_Y$, hence $B_Y=\mu^{-1} S B_X S^t$ on each base tangent vector. In particular the transported **target** equation also belongs to $K(D)$ by the target conormal formula, even though the target need not be general in its moduli space. The first test gives projective equivalence. For the stable assertion use Voisin Proposition 3.5, torsion-freeness of middle cohomology and simplicity. A nonzero homomorphism between these equal-dimensional abelian varieties with simple source is an isogeny. For the first-stabilization assertion a rational weight-one Hodge isomorphism gives an isogeny by clearing denominators.

## 2. Seven directions at the ten-node limit

Work cyclically modulo five in the $R_{10}$ integral frame of the marked chart. With $v_i=e_{i-1}-e_i+e_{i+1}$ and a primitive fifth root $\zeta$, take
\[
 D_0=\langle e_i e_i^t\ (i=0,\ldots,4),\ B(1), B(\zeta)\rangle,\qquad
 B(t)=\sum_i t^i v_i v_i^t .
\]
For $E(D_0)$ the axes force a diagonal matrix. All adjacent off-diagonal entries of $B(1)$ are $-2$, forcing it scalar.

For $K(D_0)$ the axes force $P$ square-free. Write $a_i$ for its coefficients on $\{i-1,i,i+1\}$ and $b_i$ on $\{i-2,i,i+2\}$. The $j$-th equation from $B(t)$ is the $j$-th component of $\sum_i t^i\nabla P(v_i)=0$. For a single $v_i$ the components at $i,i\pm1,i\pm2$ respectively are
\[
 a_i,\qquad -a_i,\qquad -a_{i\pm1}-b_{i\pm2}+b_{i\mp1}.
\]
On a mode $(a_i,b_i)=x^i(a,b)$ with $x^5=1$, remove the common output mode $(tx)^j$. The remaining row is
\[
 R_t(x)=
 \left(1-(t+t^2)x-(t^{-1}+t^{-2})x^{-1},
       t^{-2}(x^2-1)+t^2(x^{-2}-1)\right).
\]
Put $u=\zeta+\zeta^{-1}$, $v=\zeta^2+\zeta^{-2}=-1-u$, so $u^2=1-u$. Substitution gives the determinants of the two rows $R_1,R_\zeta$.

| $x$ | $1$ | $\zeta$ | $\zeta^2$ | $\zeta^{-2}$ | $\zeta^{-1}$ |
|---|---|---|---|---|---|
| determinant | $0$ | $4(2-v)$ | $2(2-u)$ | $6+2u$ | $u-7$ |

For example at $\zeta^{-1}$ the two rows are $(1-2u,v-2)$ and $(v,u-v)$, giving $u-7$. Only the constant mode survives, and there $R_1=(-3,0)$. The kernel is spanned by the sum of the five nonconsecutive triple monomials, exactly the Segre equation in this frame. Indeed the frame lemma in §2 of the nodal report sends these ten vectors to the ten nodes, so that equation lies in this kernel.

## 3. Actual families

Take the algebraic transverse slice at the Segre cubic. Its ten local analytic node parameters $t_i,t'_i$ correspond to the axes and $v_i$ respectively. Take any smooth seven-dimensional local subfamily with independent coordinates $r_i,h,k$ and
\[
 t_i=r_i+O(2),\qquad t'_i=h+\zeta^i k+O(2).
\]
Such algebraic families exist. In affine equation coordinates choose a linear subspace of the transverse slice with the prescribed tangent space via the invertible differential of the node parameters. Only this first jet is prescribed.

Along $r_i=h=\epsilon,\ k=0$, all ten parameters are $\epsilon+O(\epsilon^2)$. Thus the fibers are smooth for small nonzero $\epsilon$. Multiplying the seven period derivatives by $2\pi i\epsilon$ gives limits exactly the seven displayed matrices, since the derivative of the regular part is bounded. Both rank tests therefore hold near that arc at smooth points, proving the criterion applies. The argument also works on a nonempty Zariski open of such tangent seven-planes by fixing the radial vector in a local Grassmann chart via projection, keeping its ten entries nonzero, and dividing the tangent rows by those entries before the rank tests.

## Scope and mystery ledger

[Voisin, On the stable birational type of Fano threefolds](https://arxiv.org/abs/2611.14417v2), November 10, revised December 2, full read including §§3–4 on December 11, cache `arXiv:2611.14417v2`, SHA-256 `43e288fa3693e6c75f95e260134a486b9682c3070b5e1677f4d7b186b01bfbe5`. Theorem 4.1(a) gives isogeny rigidity for a very general cubic using the full variation. The test above uses a restricted variation and derives polarization control from the single cubic-kernel test. For the first-stabilization input see `papers/cubic-stabilization-m1/sections/07-torelli.tex` and its Hodge conservation theorem. For the Segre input see the integral and period references in the nodal report. No priority claim or computational evidence is used.

The extra-juice and Tao-style checks after obtaining the criterion were to minimize the number of directions and to test actual smoothings instead of arbitrary tensors.

1. **Settled.** Seven is attained by the Fourier calculation. The second test is automatic for smooth fibers by §1. The existence of algebraic slices requires no extra directions.
2. **Open.** The seven-direction test by itself says nothing about failure of the cohomological diagonal on a chosen slice. EGFS's full ten-parameter matroidal theorem cannot simply be invoked for the five intersecting divisors $h+\zeta^i k=0$. For unrestricted stable birational cancellation on such a slice the missing input is a valid obstruction there or a different route to an isogeny.
3. **Boundary.** This gives a sufficient, checkable criterion for a fixed family. It gives no blanket statement about all subfamilies of codimension three. The one-dimensional icosahedral pencil is below the dimension bound of the method.
