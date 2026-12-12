# C1457 · Full middle rank and the odd-edge saturation index

12 December 2026 · Private. Inputs are the resolved pencil and top line of C1455, the group and semistable model of C1456, and the sphere lattice of C1457. The proof here does not require an arithmeticity statement. The small mass-loop argument is included explicitly. Use the global invariant cycle theorem and Wilson's integral diagonal form of subset incidence matrices (Theorem 2 of *A diagonal form for the incidence matrices of t-subsets vs. k-subsets*).

For odd $n\ge3$ and distinct positive masses the orbit index in the full free middle homology is the product of the $A_k$ in §3, also at additive collisions. Throughout, use Poincaré duality to identify the rational middle homology and cohomology.

## 1. The complement of the moving summand

Write $h=n-2$ and $n\ge3$. Fix first a list of positive masses with all subset sums distinct. In particular all masses are distinct. Let $T$ be the rational period summand in middle cohomology. For these masses every nonzero finite singular fibre is over one of the $2^{n-1}$ signed squares. Each has a single critical point in the projective torus and no singularity at the boundary. At the level of the complex torus this statement follows by logarithmic differentiation, and the boundary calculation is C1455 Proposition 5.1.

**Lemma.** Every such nonzero local variation has image in $T$.

At a large positive momentum square $s_0$ write $y_i=m_i^2$ and take loops of the squared masses in $\sum\sqrt{|y_i|}<\sqrt{s_0}$ with nonzero coordinates. The complement of signed-sum collisions admits representatives of every winding vector. Indeed on a finite cover choosing square roots one removes the signed-sum zero hyperplanes and the equality loci for two different squared signed sums (signs taken up to simultaneous reversal), all finite unions of proper complex hyperplanes, and in the original domain loops can be perturbed relative to the basepoint off their images. Over this complement the momentum planes punctured at zero and every nonzero threshold are a locally trivial bundle, with section $s=s_0$, by distinctness of the nonzero punctures. The family acts on the same cohomology at that section as the $q_i=y_i/s_0$ family of the sphere-lattice note. Dividing the chart equation by $s_0$ does not change the blowup ideals.

Winding any selected subset of $y_i$ once flips precisely those square roots. Thus every nonzero threshold is reached by moving the largest one along a mass loop. Such transport carries a small meridian of that puncture to a meridian of the target puncture up to conjugacy by a momentum loop. This follows by lifting the paths of a small circle and its access path in the bundle. The section loops preserve $T$ by the transport lemma of the sphere-lattice note, and the momentum loops preserve it by construction. At the largest threshold variation is on the real vanishing line by C1456. This proves the lemma.

It follows that $T^\perp$ has trivial monodromy at every nonzero finite point, since the middle pairing is nondegenerate on $T$ and the complement is invariant. On the momentum line with zero and infinity also deleted, the action on $T^\perp$ therefore factors through a cyclic group. Its generator can be taken at infinity. This action is unipotent by semistability there. It is semisimple as a representation by Deligne's theorem on the smooth projective family, so it is trivial.

The smooth projective total space over the whole momentum line $\mathbb P^1$ constructed in C1456 has Tate cohomology. Indeed the original permutohedral variety is built by coordinate blowups, hence has Tate cohomology. Each later blowup centre is smooth projective and lies over the toric boundary. The incidence stratification proved in C1456 applies at every intermediate step, so the centres have Tate cohomology by the same compact-support filtration. The blowup formula proves the assertion for the total space. The second round induces isomorphisms on smooth finite nonzero fibres because the centre ideals restrict to invertible ideals there. The total space is smooth even at the singular fibres since it is the resolved ambient variety with the pencil map.

By the global invariant cycle theorem, the invariant classes in middle cohomology of a smooth fibre are precisely the restrictions from this total space. Since $T$ is simple and nontrivial there are no invariants in $T$. Hence $T^\perp$ is Tate, and for **odd** $n$ it vanishes. In that case the full middle Betti number is therefore
\[
                     d=2^n-\binom{n+1}{\lfloor(n+1)/2\rfloor}.
\]
This Betti number holds for any positive masses when $n$ is odd. Indeed one may connect mass lists within the positive orthant at a common sufficiently large $s_0$, using compactness of a connecting path and smoothness of the relative boundary constructions. The fibres for any admissible momentum at a fixed mass list lie in a connected smooth family. Thus for odd $n$ and **any distinct positive masses** the rank of the distinguished summand is already the full middle rank by C1455, including at additive collisions. For repeated masses this rank equality is not asserted. For even $n$, the above argument for pairwise distinct subset sums identifies the complement as Tate. The same Tate conclusion extends to distinct masses as follows. Fix a common large $s_0$ near the target positive list and use the transport lemma there to trivialize the rational complement locally. At any smooth target momentum choose a compact access path from $s_0$, which still avoids the critical set for nearby masses. Continue the splitting along this path. For $h=2a$, the inclusion $T^\perp_{\mathbb C}\subset F^a$ holds for the dense lists without threshold collisions and is closed in the varying flag. Conjugation gives type $(a,a)$ also at the target.

## 2. Discriminant of the translate lattice

For all distinct masses, with either parity, let $L=\Lambda_{\rm orb}$. The calculation in the sphere-lattice note presents its Gram pairing on
\[
       A_{\mathbb Z}=\mathbb Z[u_1,\ldots,u_n]/(u_i^2),
       \qquad t_i=1+u_i,\qquad t=\prod t_i.
\]
Here $e^{x_i}=1+x_i$ in the rational squarefree presentation, so this change is integral. Apart from the overall sign, the pairing takes the coefficient of $\prod_i u_i$ in
\[
           \iota(a)b\,(t-2+t^{-1}),\qquad \iota(t_i)=t_i^{-1}.
\]
The ordinary coefficient pairing is unimodular, as are $\iota$ and multiplication by $t^{-1}$. The resulting matrix is therefore integrally equivalent by row and column operations to multiplication by $(t-1)^2$. By the triangular change in (3) of the sphere-lattice note it is integrally equivalent to multiplication by $(\sum v_i)^2$ in the squarefree ring. Its kernel is primitive, since the target is torsion free. Splitting a basis of the radical off the integral Gram matrix shows that the absolute determinant of the induced lattice pairing is the product of the nonzero entries in any integral diagonal form of the multiplication matrix. This uses integral equivalence of the matrices.

In degree $k$ multiplication connects $k$-subsets with their $(k+2)$-supersets, with coefficient two. Different source grades have disjoint target grades. The blocks in degrees $k$ and $h-k$ are transposes under complementation. For $0\le k\le\lfloor h/2\rfloor$, Wilson's integral diagonal form, applied with $k\le n-k-2$, gives the nonzero diagonal product
\[
              A_k=\prod_{i=0}^k
                \left((k+2-i)(k+1-i)\right)^{\binom ni-\binom n{i-1}} .
\]
Indeed Wilson's entries are $\binom{k+2-i}{k-i}$ before multiplying the block by two. Use $\binom n{-1}=0$. Thus
\[
              |\operatorname{disc} L|
                  =\prod_{k=0}^{h} A_{\min(k,h-k)} .             \tag{1}
\]
This formula concerns the lattice generated by actual analytic continuations of one compact cycle. It does not identify it with its saturation.

## 3. Odd-edge index theorem

If $n$ is odd and the masses are distinct, the saturated period lattice is the entire middle homology modulo torsion by §1. It is unimodular by integral Poincaré duality. The block products in (1) occur in equal pairs, so
\[
 \boxed{\displaystyle
          [\Lambda_T:L]=\prod_{k=0}^{(n-3)/2} A_k .}
\]
For three edges the index is $2$. For five edges it is $2\cdot(6\cdot2^4)=192$. The primitive torus line contributed only two in both cases. For four distinct edges the orbit discriminant is $2^2\cdot6\cdot2^3=192$. In even dimension the primitive middle pairing on $T$ need not be unimodular and the orbit discriminant alone does not give the index.

One can recover the Smith invariants of the alternating pairing in the odd case without finding any transport matrix. The two transpose grades give two copies of the listed elementary factors for each $k<h/2$, after taking their prime valuations and sorting separately at each prime. Thus the elementary factors of the finite group $L^\vee/L$ occur in pairs. This is a statement about the discriminant group. It does not choose the maximal isotropic subgroup corresponding to the ambient unimodular lattice.
