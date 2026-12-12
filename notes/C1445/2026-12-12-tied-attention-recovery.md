# C1445 · How accurately do attention responses locate colliding keys?

12 December 2026. Private proof for the question left open in §3.6 of the supplied `ai_research_packet.zip`. The source and review scope are recorded in `2026-12-12-ai-packet-triage.md`. The packet supplies the two-point lower bound and the expansion at the truth. The two-cache estimate and statistical upper bound below are additional deductions. No priority claim.

## Result

Fix $n,d$ and a compact ball of allowed keys. A cache $X$ is an unordered list of $n$ points with repetitions. Observe $M$ independent pairs
\[
 Q\sim\mu,\qquad Y=A_X(Q)+\sigma\xi,\qquad
 A_X(q)=\nabla\log Z_X(q),\quad
 Z_X(q)=n^{-1}\sum_{x\in X}\exp(q\cdot x),
\]
with independent standard Gaussian noise in $\mathbb R^d$, $\sigma>0$. Queries are bounded with density bounded below on some open ball. The ball can miss zero. Distance is minimum over bijections of the maximum Euclidean discrepancy. For fixed $n$ the sum and Euclidean versions are equivalent.

Fix an interior reference cache of $s$ distinct centers $c_j$ with multiplicities $n_j$. Take a sufficiently small closed neighborhood $U$ with those counts in disjoint balls. Splits inside each ball are free. Put $k=\max n_j$. Then
\[
 \inf_{\widehat X}\sup_{X\in U}\mathbb E_X\,d_{\rm match}(\widehat X,X)
 \asymp M^{-1/(2k)}.
\]
One estimator on the whole key ball achieves these local upper bounds simultaneously, without knowing the centers, multiplicities or query density. It is an existence result at fixed dimension. The proof gives no practical bound on the number of features or optimization time. All constants may depend on the fixed setup and neighborhood.

## Two nearby caches

In the $j$th cluster form the homogeneous polynomials
\[
 P_{jr}(q)=\sum_{x\in X_j}\big(q\cdot(x-c_j)\big)^r,\quad 1\le r\le n_j.
\]
Write $P$ for all coefficients, in a fixed Euclidean norm. For every $X,X'\in U$,
\[
 \|A_X-A_{X'}\|_{L^2(\mu)}\asymp |P-P'|,
 \qquad \|A_X-A_{X'}\|_{C^1(B)}\le C|P-P'|
 \tag{1}
\]
on any fixed closed query ball $B$ containing the support and the origin.

To prove this, extend the map to **independent** polynomial coefficients around $P=0$. In cluster $j$ use Newton identities on $P_{j1}(q),\dots,P_{jn_j}(q)$ to make the monic polynomial of the projected displacements. Let $C_j(q)$ be its companion matrix. The function
\[
 Z(P,q)=n^{-1}\sum_j e^{q\cdot c_j}\operatorname{tr}\exp C_j(q)
\]
is analytic and agrees with $Z_X$, even at a multiple root by triangularization over $\mathbb C$. It is uniformly positive for real coefficients near zero on $B$. In the trace series, traces of powers $1$ through $n_j$ recover exactly the specified sums. Every higher trace is weighted homogeneous of weight equal to the power, with weight $r$ assigned to $P_{jr}$. This follows by the characteristic recurrence. Hence higher traces have no linear terms. The series and its needed derivatives converge locally uniformly by the matrix exponential series.

The differential of $A=\nabla_q\log Z$ at zero is therefore
\[
 H\longmapsto\nabla_q\left(
 \frac{\sum_j e^{q\cdot c_j}\sum_{r=1}^{n_j} H_{jr}(q)/r!}
 {\sum_j n_j e^{q\cdot c_j}}\right).
\]
If it vanishes in $L^2(\mu)$, the ratio is constant on an open ball and by real analyticity everywhere. It vanishes at zero. On generic lines through zero the exponents are distinct, so the polynomial multiplying each exponential is zero by successively removing the largest exponent at positive infinity. Varying the lines and separating homogeneous degrees gives $H=0$. The differential has strictly positive minimum gain on the coefficient unit sphere. On a small convex coefficient ball its operator norm variation is less than half this gain. Integrating the differential along a chord and comparing to the fixed differential proves the lower estimate even for two almost identical splits. Bounded derivatives give the upper estimates. A one-point Taylor remainder relative to the unsplit cache would not suffice here.

## From projected moments to matching

Choose a single unit direction $v$ for this pair of caches such that $|v\cdot w|\ge b\|w\|$ for every nonzero cross-cache difference $w$. A fixed $b=b(n,d)>0$ works. At most $n^2$ unit vectors need avoiding, and the union of their width-$b$ equatorial bands has measure less than one for small enough $b$. In dimension one use $v=1$.

For a cluster of size $l$, the two projected monic polynomials have coefficient differences $O(|P-P'|)$ by Newton identities on a bounded set. Along the coefficient segment all roots stay bounded by the monic root bound. At every such root $z$ the first polynomial has modulus at most $C|P-P'|$. Therefore $z$ lies within $\rho=(C|P-P'|)^{1/l}$ of a first root. The components of the union of closed radius-$\rho$ disks have diameter at most $2l\rho$. Each retains its root count throughout the segment by separation of the components and continuity of roots as multisets. Pair within each component, including multiplicities. For zero discrepancy use equality of the polynomials. Returning through $v$ costs only $1/b$.

Consequently cluster $j$ has matching error at most $C_j |P-P'|^{1/n_j}$. The common direction prevents inconsistent coordinate-wise permutations. Equation (1) gives the asserted local inverse exponent $1/k$.

## A single statistical estimator

Here are details to avoid both a noiseless-jet assumption and an oracle for $\mu$. Normalize all nonzero response differences on the full compact parameter space by their $L^2(\mu)$ norms. This family has compact closure in $C(B)$. Indeed, two sequences of caches have convergent subsequences. For distinct limits the denominator stays positive by injectivity. Equality of responses forces proportional partition functions, equality at zero fixes the ratio, and generic lines distinguish finite atomic measures. For identical limits apply (1) there. The normalized functions are bounded and equicontinuous, so compactness follows. The closure still consists of unit $L^2(\mu)$ functions.

Take all vector polynomials with rational coefficients, composed on the output side with Euclidean projection onto the closed unit ball. This countable list of globally bounded continuous tests is dense in the continuous sup-norm unit ball on any compact query box by polynomial approximation and nonexpansiveness of projection. The estimator needs no box size. For the proof fix any such box containing the support and enlarge $B$ as needed. Define
\[
 \|g\|_*=\sum_{a\ge1}2^{-a}|\mathbb E_\mu\,\phi_a(Q)\cdot g(Q)|.
\]
This continuous seminorm is positive on the compact normalized closure by density, hence has minimum $b_*>0$ there. Thus $\|g\|_*\ge b_*\|g\|_2$ for every response difference. The same conclusion holds with half the gain after dropping a sufficiently small geometric tail.

Minimize over the full compact cache space the criterion
\[
 \sum_{a=1}^{M}2^{-a}\left|M^{-1}\sum_{i=1}^M
 \phi_a(Q_i)\cdot (Y_i-A_{X'}(Q_i))\right|
\]
to additive $1/M$, using a countable dense search or a deterministic fine mesh. For the latter, uniform boundedness of the parameter derivative makes mesh $O(1/M)$ sufficient up to a fixed constant. At truth the expected criterion is $O(M^{-1/2})$ by conditional variance and summability. The triangle inequality controls the empirical seminorm of the estimated response difference by twice the noise criterion plus optimization tolerance.

To transfer to population, the expected supremum of the centered empirical averages of $\phi_a\cdot A_{X'}$ is $O(M^{-1/2})$ uniformly in $a$. Indeed the ordered compact parameter ball has $2^{-j}$ nets of size at most $C2^{jnd}$. Connect each net point to a nearest parent. Uniform parameter Lipschitzness and bounded tests give centered increments with sub-Gaussian scale $C2^{-j}/\sqrt M$ by Hoeffding. The expected maximum at level $j$ is bounded by $C2^{-j}\sqrt{1+jnd}/\sqrt M$ by the union bound and integration. Sum levels including the bounded initial net. The geometric test weights sum to at most one and the omitted tail is $O(2^{-M})$. It follows that
\[
 \sup_X\mathbb E\|A_{\widehat X}-A_X\|_2=O(M^{-1/2}).
\]
Choose $U$ strictly inside a larger neighborhood where (1) holds. Estimates outside that larger neighborhood have response discrepancy bounded below uniformly by compactness and injectivity, hence probability $O(M^{-1/2})$. Inside, use the matching bound and Jensen's inequality. This proves the uniform upper bound. In fact each cluster gets its own exponent.

## Sharpness and the collision itself

For $k\ge2$ take two distinct centered lists of $k$ simple real roots of monic polynomials differing only in the constant coefficient, obtained by a sufficiently small fixed perturbation. They match the first $k-1$ powers. Place the lists at scale $\delta$ along a common line at a largest cluster, leaving other clusters alone. Matching distance is $\asymp\delta$, while (1) bounds the response difference by $O(\delta^k)$. The $M$-sample divergence is at most $CM\delta^{2k}$. With $\delta=c M^{-1/(2k)}$ and $c$ sufficiently small the two laws have total variation bounded away from one by Pinsker's inequality. Testing by the nearer cache gives the lower bound. For $k=1$ move one simple key by $c/\sqrt M$. Under a fixed mean the split construction still works, and for all-simple caches move two keys oppositely if $n\ge2$. One fixed key leaves no parameter.

**ej + tt · Mystery ledger.** The loss sees a split against a collapsed truth at second order, yet two different splits can agree to order $k-1$. Equation (1) settles the distinction. At the exact reference the second power polynomial is positive semidefinite and controls squared displacement in each repeated cluster by its trace. Thus the same estimator has expected error $O(M^{-1/4})$ there, and $O(M^{-1/2})$ on simple clusters. The sharper pointwise upper bound is compatible with the neighborhood minimax lower bound. The result concerns known equal masses, tied values and fixed counts. Uniform dependence on growing dimension, algorithms with practical conditioning, free masses and untied heads remain open here. No neural benchmark was run.
