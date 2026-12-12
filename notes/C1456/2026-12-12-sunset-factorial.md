# C1456 · The top integral monodromy coefficient is the factorial of the number of edges

12 December 2026 · Private research. Use the rational summand $T$, the group note §§2–3 and the semistable model and Hodge–Tate assertion of the Hodge note at dbaf95b54. The factorial is compared to an integral lattice, so both cycle normalization and possible divisibility must be checked. No arithmetic index or priority claim.

## 1. Statement

Let $n\ge3$, $p=n-1$, $h=n-2$, and take arbitrary positive masses $m_i$. Work over $s>(\sum m_i)^2$ on the resolved sunset hypersurface $X_s$, with local coordinate $t=1/s$ at infinity. Write $\Lambda=H_h(X_s,\mathbb Z)/{\rm tors}$, with the middle intersection pairing $(\, ,\, )$. Via Poincaré duality regard $T$ also as a rational subspace of middle homology. Write $U$ for transport on homology around a positive loop in $t$ about zero. Transport the local torus constructed below and the loop along the positive real interval to the chosen base point. Use complex orientation and put the first tangent frame first in the intersection convention.

**Theorem.** There are cycles $\delta,\gamma\in\Lambda\cap T$ represented by an $h$-sphere and an $h$-torus respectively, with $|(\delta,\gamma)|=1$, such that
\[
             (U-I)^h x=(-1)^{h(h+1)/2} n!\,(x,\gamma)\gamma,\qquad x\in\Lambda .
\]
In particular the unique nonzero Smith entry of $(U-I)^h$ is $n!$, both on full middle homology modulo torsion and on the saturated period lattice $\Lambda\cap T$. No choice of a basis of local series is involved. This is an invariant of one integral map, distinct from the index of the monodromy group.

We will also see that for the residue $\eta_s$ of $\omega_s$ from C1455, with the algebraic residue convention (coefficient of $df/f$),
\[
   \left|\int_\delta s\eta_s\right|\sim n(n-1)(\log s)^{n-2},
       \qquad
   \int_\gamma s\eta_s\longrightarrow\pm(2\pi i)^{n-2}.
\]
The first coefficient uses a single copy of the positive real locus. The second uses a torus traversed once in each angular variable.

## 2. The real sphere

Fix $y_n=1$ in the torus $y_i=m_i x_i$ and write $y_i=e^{r_i}$ with real $r_i$, $r_n=0$. Define
\[
 f(r)=\left(\sum_i m_i e^{r_i}\right)\left(\sum_i m_i e^{-r_i}\right),
 \qquad L(r)=\log f(r),\qquad w(r)=\max_i r_i-\min_i r_i .
\]
The Hessian of $L$ is the sum of two covariance matrices for the coordinate values of a tangent vector with positive probabilities. The only common null vectors before fixing $r_n$ are constant vectors. Thus $L$ is strictly convex, with unique minimum at zero, and $L=w+O(1)$ uniformly. Hence $\delta=\{L=\log s\}$ is a compact smooth sphere. As $s$ descends to the largest threshold this is the real vanishing sphere by the real Morse lemma, also a generator of the local complex middle homology. The complex Morse coordinates can be chosen real on the real slice by analytic Morse reduction with positive Hessian. By the excision argument and nonzero variation of the group note §3, its Poincaré dual spans the nonzero image of local variation. Thus $\delta$ belongs to $T$ upon transport along the real interval.

In log coordinates the form is $\pm dr_1\wedge\cdots\wedge dr_p/(f-s)$ after complexification. Taking the residue and using the ordinary volume in $r$ gives
\[
   \left|\int_\delta s\eta_s\right|
      = V'(\log s),\qquad V(R)=\operatorname{vol}\{L\le R\}.
\]
Indeed the local polar parameter is $f-s$, so taking the residue of the scaled form divides the ambient volume by $df/s=dL$ along $f=s$. Then the oriented area integral of $1/|\nabla L|$ is the derivative of sublevel volume. Its sign is fixed by orientation.

To differentiate the asymptotic, let $a(R,v)$ be the radius along a Euclidean unit direction $v$ at $L=R$. Then $a=(R+O(1))/w(v)$ uniformly, with $w(v)$ bounded away from zero. The radial derivative of $L$ at radius $a$ tends uniformly to $w(v)$ by bounding it between the secant slopes from $a/2$ and to $2a$. Thus $\partial_R a\to1/w(v)$ uniformly. Differentiating $\int a^p\,dv/p$ yields
\[
 V'(R)\sim p R^{p-1}\operatorname{vol}\{w\le1\}.
\]
This last polytope has volume $n$. Partition by the index of the minimum, ignoring ties. When $r_n$ is the minimum one gets a unit cube. For minimum $r_i$, $i\ne n$, one integrates $r_i$ over $[-1,0]$ and every other free coordinate over $[r_i,r_i+1]$. This proves the first asymptotic.

## 3. The small torus and its primitivity

In one permutation chart of the semistable model near a deepest crossing the coordinates are $t_1,\ldots,t_p$ and $t=P_0/(AB_0)$, $P_0=\prod t_i$. The two denominator factors are nonzero there and no final blowup meets this point. Put $z_1=t_1/(AB_0)$ and $z_i=t_i$ for $i>1$. These are local complex coordinates, real and positivity preserving near the positive chamber, and $t=\prod_i z_i$. For small real $t>0$ take
\[
               \gamma=\{|z_i|=t^{1/p}\ \text{for all }i,\ \prod z_i=t\}.
\]
The arguments of $z_2,\ldots,z_p$ are independent coordinates on this torus. Its intersection with the real positive sphere is exactly the single point with all $z_i=t^{1/p}$. Indeed ratios of positive projective coordinates are positive and conversely the local inverse near the crossing has positive first factor by the positive constant term of $AB_0$. The real logarithmic tangent directions and the angular directions are complementary. Thus $|(\delta,\gamma)|=1$. This proves primitivity of both in full integral homology.

Write $t'$ for the local function $\prod_i z_i$ before restricting to the fibre. Up to overall sign the ambient form $s\omega_s$ is
\[
 \frac{\bigwedge_i d\log t_i}{t/t'-1}.
\]
Replacing $t_i$ by $z_i$ changes the logarithmic volume by a holomorphic unit with value one at the crossing. Indeed the first differential changes by the addition of $d\log(AB_0)$, whose coefficients in the logarithmic basis vanish at that point. Write the new logarithmic volume as $d\log t'\wedge d\log z_2\wedge\cdots\wedge d\log z_p$. Taking the residue gives, up to sign, $\bigwedge_{i>1}d\log z_i$ times a unit tending uniformly to one on $\gamma$. This proves the second limit in §1.

## 4. Why the torus lies in the longest block

The fact that $\gamma$ is fixed by monodromy would not by itself single out the longest block. We show that $\operatorname{PD}(\gamma)$ belongs to $W_0$ by constructing its class on the total space. We work over a sufficiently small disk. We use the following standard inputs for a proper semistable model.

* The total space retracts onto the central fibre. In degree $h$, classes on that fibre coming from degree-$h$ incidence cochains of locally constant scalars on $(h+1)$-fold intersections lie in weight zero, by the spectral sequence of the closed components.
* Restriction from the total space to a nearby fibre preserves weights for the limit structure. In degree $h$ its weight-zero target is $\im(\log U)^h$ on cohomology, identifying homology and cohomology by the pairing when discussing the image line.

For precise references see §6. We give the topological realization of the incidence class, to specify which multiple of the torus occurs.

Let $D_i$ be the central components. Choose small neighbourhoods $O_i$ of them in the total space, with empty intersections whenever the corresponding components have empty intersection. This is possible by compactness, after shrinking the disk. The neighbourhoods cover that total space. The selected $p$ components through the crossing have unique common point, by the permutation charts and the fact that the blowups leave it alone. Take their simultaneous overlap inside this chart, away from all other components and their neighbourhoods. Fix a partition of unity $\rho_i$ subordinate to the cover. It maps the total space to the nerve, of dimension at most $h$. The cochain of value one on the chosen oriented maximal simplex and zero on the others defines the class of a point in its interior, extended by zero from the open simplex. Its pullback restricts on the central fibre to a weight-zero class. To verify this, compare the ordinary alternating cochain complex of the open cover to the alternating resolution by the closed components. Restrict on each intersection to the corresponding closed intersection. This commutes with the augmentations and takes the locally constant top cochain to the same incidence cochain. One may use singular cochains, triangulating the central fibre compatibly with its components for the closed resolution. The nerve pullback is the constant-cochain map of the open cover, as is seen by comparing with the open stars of the nerve under the partition of unity. No contractibility of the $O_i$ is required.

More precisely the maps are
\[
 H^h(|K|,\mathbb Q)\longrightarrow H^h(\mathcal X,\mathbb Q)
 \xrightarrow{\sim} H^h(X_0,\mathbb Q)
 \xrightarrow{\rm sp} H^h_{\lim}(\mathbb Q),
\]
where $K$ is the nerve, $\mathcal X$ the total space over the disk, $X_0$ its central fibre in the $t$ coordinate, and the middle arrow restriction. The last two maps compose to nearby-fibre restriction after marking the fibre. In $E_1^{h,0}$ of the closed-component resolution the incidence cochain is one on the selected point with the chosen ordering and zero elsewhere. At other intersections the constant-cochain comparison simply repeats a value over all connected components. We use weight compatibility only for specialization.

Choose the weights on the selected simultaneous overlap proportional to the same smooth decreasing cutoff of $|z_i|^2$, positive for $|z_i|<\epsilon$, strictly decreasing there and zero beyond. For example cut off smoothly by $\exp[-1/(\epsilon^2-u)]$ for $u<\epsilon^2$. Such a choice can be made by using Hermitian norms of defining divisor sections equal to $|z_i|$ in a smaller chart, with $\epsilon$ sufficiently small that the simultaneous overlap lies inside it and the supports are strictly inside the chosen open neighbourhoods. The inverse image of the barycentre on the smooth fibre is then exactly $\gamma$. In radial logarithmic coordinates with their sum fixed the derivative of the normalized weights at equal radii is an invertible scalar map onto the tangent space of the simplex. Hence this is a regular preimage with multiplicity one. By the Thom class description its Poincaré dual is the restriction of that nerve class up to orientation. This proves the required membership in $W_0$.

By the Hodge note §5 there is a unique longest block of size $h+1$ in the full cohomology and it is inside $T$. Thus the nonzero class just constructed generates its image line over the rationals. In particular $\gamma\in T$, with no need to project a primitive integral cycle into a possibly nonsaturated direct summand.

## 5. The coefficient

Put $N=\log U$. We have $N^h=(U-I)^h$, since $N^{h+1}=0$. Its image is the line of $\gamma$ and its kernel is $\gamma^\perp$, since the logarithm of a unipotent isometry is skew-adjoint. For example, the isometry identity for $\exp(aN)$ holds for all integral $a$ and hence for all complex $a$ by polynomiality. It suffices to evaluate $N^h$ on $\delta$.

For clarity about the period argument, the semistable cohomology connection is regular singular and $s\eta_s$ is algebraic, so on the chosen ray its periods are polynomials in $\log t$ of degree at most $h$ with coefficients meromorphic at $t=0$. This follows by writing flat sections in a meromorphic gauge with nilpotent logarithm and using the algebraic section in that gauge. On $\delta$ the growth in §2 excludes all polar terms, by taking the largest pole first. The top log coefficient at $t=0$ therefore has absolute value $n(n-1)$. The period of $(U-I)^h\delta$ is the $h$th forward difference under $\log t\mapsto\log t+2\pi i$. Its limiting absolute value is
\[
              h!(2\pi)^h n(n-1).
\]
Dividing by the limiting absolute period of $\gamma$ in §3 gives $h! n(n-1)=n!$. The unit intersection and primitivity give exactly the claimed Smith entry, also on $\Lambda\cap T$ since both witnessing cycles lie there. In particular the counts are $6$ and $24$ for three and four edges, including equal masses.

For the sign, orient the sphere at the intersection by increasing $\log|z_2|,\ldots,\log|z_p|$ in order and the torus by increasing the corresponding arguments. Then $(\delta,\gamma)=(-1)^{h(h-1)/2}$ from interleaving the two real frames. The leading residue periods in §§2–3 have the same orientation factor after removing $(2\pi i)^h$ on the torus, since the real residue has constant sign on the sphere and the same logarithmic coefficient at the intersection. The top term $(\log s)^h=(-\log t)^h$ supplies $(-1)^h$ in the $h$th forward difference. Thus $(U-I)^h\delta=(-1)^h n!\gamma$, yielding the indicated overall sign.

## 6. Source support

One additional source, partial, zero additional full reads. David R. Morrison, *The Clemens–Schmid exact sequence and applications*, Topics in Transcendental Algebraic Geometry (1984), chapter VI. DOI 10.1515/9781400881659-007. Author's reprint https://web.math.ucsb.edu/~drm/papers/clemens-schmid.pdf, cached SHA-256 `d101154449d1ebd8a54c3d45173fccfffbbd3f4e4f37eba4bef9321cda462ece`. Checked the page images, pp. 102–106, 109–110 and 116, especially the component spectral sequence, $W_0$, Corollary 1 on weights of the restriction and Clemens–Schmid II. We use the component complex with all connected components of intersections. The one deepest simplex used here has a single point. For the Hodge and semistable inputs see the Hodge note and its source register. The proof above uses no integral version of the weight spectral sequence. Rational membership and an explicit unit intersection suffice.
