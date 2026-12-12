# C1453 · Certified clustering and approximation of actual recurrence width

12 December 2026 · Private research. Packet §§3.1–3.3 supply the Taylor estimates and the product surrogate. Here the comparisons use C1449 and C1452, the grid uses exact rational arithmetic, and a uniform concentration bound gives an approximation scheme for **actual** width. No numerical stability or priority claim.

## 1. What is being approximated?

**Theorem.** Given $n\ge3$ positive normalized rational weights, a nonnegative rational squared distortion budget (or rational time and error tolerances defining one of the tests below), and independently rational accuracy $0<\epsilon\le1$, return a partition feasible even with exact equality at the boundary. For either true width the returned objective can be guaranteed at most $1+\epsilon$ times optimum in time $2^{O(\epsilon^{-2}\log(2/\epsilon))}$ times a polynomial in total input bit length. This algorithm need not compute the output's width. For the product alone the time is polynomial also in $1/\epsilon$.

Let $w_i>0$ sum to one. Partition them arbitrarily, replace each block by its arithmetic mean $\bar w_i$ and put $\delta=w-\bar w$. The squared distortion is $E=\sum\delta_i^2$. We study the normalized phasor amplitude $\mathbb E\cos(t|\sum w_i e^{i\theta_i}|)$ for independent uniform phases and the characteristic function of the whitened cubic $T_w=\sum x_i^3/\sqrt{w_i}$ for the uniform unit vector $x\perp\sqrt w$. With $\mu=\min w_i$, the following are uniform absolute error certificates for $|t|\le T$.

| Observable | Bound |
|---|---|
| Planar return | $E T^2/2$ |
| Whitened sphere | $E(9T/(8\mu^{5/2})+2T^2/\mu^3)$ |

The constant $\mu$ also bounds each mean below. To certify an error at most $\tau$ use the corresponding test on $E$. At $T=0$ every partition qualifies. At positive rational $T,\tau,\mu,E$ even the second test needs no numerical root. Subtract $2ET^2/\mu^3$ from $\tau$, reject a negative remainder and compare the squares of nonnegative sides.

**Planar proof.** For $f(v)=\cos(t\|v\|)$ on $\mathbb R^2$, the radial and tangential Hessian eigenvalues are $-t^2\cos(t\|v\|)$ and $-t\sin(t\|v\|)/\|v\|$. Both have modulus at most $t^2$, with the continuous limit at zero by the power series. Along $w(s)=\bar w+s\delta$ the displacement derivative is $\sum\delta_i e^{i\theta_i}$ and its expected squared norm is $E$. The mean first derivative at zero vanishes by block permutations and $\sum_{\rm block}\delta_i=0$. Integrate the second derivative bound. This argument works through zero displacement without differentiating a norm there. The coefficient $1/2$ is optimal uniformly as $T\downarrow0$ since the mean squared displacement changes by exactly $E$.

**Sphere proof.** Put $a=\sqrt{w(s)}$ and transport $x$ by the orthogonal infinitesimal generator $a'a^t-aa'^t$, which takes $a$ to $a'$ infinitesimally and preserves uniformity. Thus $x'=-ab$ for $b=a'\cdot x$. Along this path
\[
 T_w'=-\tfrac12\sum_i\delta_i x_i^3/w_i^{3/2}-3b,\qquad
 T_w''=\tfrac34\sum_i\delta_i^2 x_i^3/w_i^{5/2}
   +\tfrac32 b\sum_i\delta_i x_i^2/w_i-3a''\cdot x.
\]
Here $w$ means $w(s)$ and $a'\cdot a=0$. Since $\|x\|_2=1$, $|b|\le\sqrt E/(2\sqrt\mu)$ and $\|a''\|\le E/(4\mu^{3/2})$, Cauchy–Schwarz gives $|T_w'|\le2\sqrt E/\mu^{3/2}$ and $|T_w''|\le9E/(4\mu^{5/2})$. The compact path permits differentiation inside expectation. Apply $|t||T_w''|+t^2 |T_w'|^2$ and the same symmetry argument.

A useful small-time alternative is $25E T^2/(8\mu^3)$. By symmetry use cosine, so the $T_w''$ term also gains a factor $|t T_w|$. The absolute cubic is at most $\mu^{-1/2}$ by $\sum|x_i|^3\le1$. Use the smaller certificate. No assertion about total variation, smoothness testing, long-time relative accuracy or approximating a density follows.

## 2. A fully rational product algorithm

Take $n\ge3$. Optimize among **all** mean-replacement partitions satisfying the specified squared error test, with exact comparison even on its boundary. Both tests above have this monotonicity in $E$. For any output vector group identical means, with multiplicities $n_j$, and put
\[
 D=\prod_j(n_j+1),\quad
 q=\#\{(k_j):0\le k_j\le n_j,\ \sum_j(n_j-2k_j)\bar w^{(j)}=0\}.
\]
Here $\bar w^{(j)}$ runs over the distinct means. By C1449 `2026-12-12-oscillatory-rank.md` §§1, 5 and C1452 `2026-12-12-airy-transfer.md` §§1, 2, 6 for all positive lengths including repetitions and arbitrary sum collisions, the true minimal moment recurrence widths are $r_H=(D-q)/2$ for phasor power and $r_T=r_H-1$ for the whitened cubic. The two width objectives have identical minimizers.

For $D$ alone, a contiguous optimum exists after sorting. With sizes fixed, order the centers and exchange each crossing assignment. The change in squared cost on replacing crossed assignments by ordered ones is $-2(y-x)(v-u)$ at $x\le y$, $u\le v$. Refit centers by averaging. Merge equal centers without changing their assignments' error. This decreases the product since $(a+1)(b+1)>a+b+1$ for positive sizes. The argument proves no such contiguity claim for the true widths.

For rational $0<\eta\le1$ set $\gamma=1+\eta/(2n)$. For an interval of length $a$ use integer cost
\[
 c_a=\min\{k\ge0:\gamma^k\ge a+1\}
\]
and exact squared error $\sum w_i^2-(\sum w_i)^2/a$. Prefix sums give all these errors. Compute the costs by integer comparisons of rational powers by repeated multiplication or binary search. Total cost is bounded by
\[
 n+\frac{n\log 2}{\log\gamma}\le n+4n^2/\eta
\]
since $a+1\le2^a$ and $\log(1+x)\ge x/2$ on $[0,1]$. Thus all comparisons use polynomial bit lengths in input size and $1/\eta$. With integral numerators on a common denominator $B$, all accumulated squared errors have a common denominator dividing $B^2 n!$. Use a prefix DP indexed by prefix length and total cost, storing the minimum error and one attaining predecessor. Start at empty prefix and cost zero. Try every final interval, adding its error and cost. Take the least feasible cost, backtrack and merge identical means. There are $O(n^3/\eta)$ states, with $O(n)$ choices per state. Rational tolerances above one can be capped at one.

Rounding up inflates any product by at most $\gamma^n\le e^{\eta/2}\le1+\eta$. Since merging cannot raise $D$, the returned product satisfies
\[
 D_{\rm out}\le(1+\eta)D_{\min}.
\]
This is a fully polynomial approximation scheme for $D$ on that exact feasible set. It requires no numerical logarithm and no calculation of $q$.

## 3. Width without counting balanced occupations

For $n=3$ simply test all five labelled partitions and return an exact minimizer of the requested objective. Henceforth assume $n\ge4$. If the global mean is feasible, return it. It minimizes $D$ and also both widths by the following bound. Indeed any partition with at least two distinct means has $D\ge2n$ (merge down to two blocks and use the extreme sizes). Fixing all but two occupations, their four possibilities on any adjacent $2\times2$ square have distinct masses. More generally the equation in a rectangle of size $(a+1)\times(b+1)$ has at most one solution per row and per column. We give the needed stronger bound next.

**Two-class bound.** For two distinct positive lengths $u,v$ the fraction on any line $ui+vj=c$ in that rectangle is at most $1/4$, except possibly on a $2\times3$ rectangle or its transpose. Assume $a\le b$. If $b\ge3$, at most $a+1$ choices occur. For $b=1$ there is at most one. For $b=2$ and $a=2$ three on a line would require equal lengths, giving at most $2/9$. The remaining $2\times3$ rectangle ($a=1,b=2$) **can** contain two solutions, a fraction $1/3$, when $u=2v$. If there are only two classes this exceptional size would give $n=3$. With three or more distinct lengths choose a pair whose ratio in either order is not two, which is always possible. Apply the bound conditionally on all the other classes.

Thus $q\le D/4$ for at least two classes and $n\ge4$. In particular $r_H\ge3D/8\ge3n/4$, while one class gives $\lfloor(n+1)/2\rfloor$ and the skewness width is one less throughout.

If one class is infeasible, take $D_*$ from any width minimizer, so $D_*\ge2n\ge8$. Apply §2 with grid tolerance $\eta/2$. Then
\[
 \frac{r_{H,\rm out}}{r_{H,*}}\le\frac43(1+\eta/2),\qquad
 \frac{r_{T,\rm out}}{r_{T,*}}\le
 \frac{(1+\eta/2)D_*/2-1}{3D_*/8-1}\le\frac32(1+\eta).
\]
The last inequality follows by checking $D_*=8$ and the nonnegative slope after cross multiplication. These bounds apply to the width of the returned weights. They do not supply the exact integer width as output.

**A size-sensitive bound.** For arbitrary positive lengths,
\[
 q/D\ \le\ 2^{-n}\binom n{\lfloor n/2\rfloor}\ \le\ (n+1)^{-1/2}. \tag{1}
\]
In fact this holds for every occupancy fiber. The fiber is an antichain in the product of chains, since increasing any coordinate strictly increases the mass. The product decomposes into chains symmetric about the middle rank. For two chains in a rectangle take the bottom row followed by the right edge, then repeat on the remaining rectangle, whose rank endpoints still sum to the original total. To adjoin another factor apply this construction to each old symmetric chain times the new factor. Each chain contains exactly one element on the lower middle level, so antichain size is bounded by the size of that level.

After division by $D$ the level size is the middle atom of a sum of independent uniforms on $\{0,\ldots,n_j\}$. Replacing each by a fair binomial of the same length can only increase the central mass. For clarity center each summand at its midpoint. A symmetric unimodal lattice distribution is a mixture of central consecutive uniforms, by subtracting its successive heights. Sums of two such uniforms are symmetric unimodal by counting pairs, hence so are the remaining sums at each replacement. Given one centered summand $x$, the probability that the total lies in the middle level (both middle levels for odd $n$) is a symmetric nonincreasing function of $|x|$, by summing the other symmetric unimodal law in that centered window shifted by $-x$. The fair binomial assigns at least the uniform mass to every central consecutive interval by the ordering of its coefficients. The replacement statement follows, and for odd $n$ divide the two-level probability by two. This proves the first inequality. The second follows from the successive central probability ratio $(2l+1)/(2l+2)$ between sizes $2l$ and $2l+2$, with the intermediate odd size giving the latter probability.

**Approximation scheme for actual width.** For $0<\epsilon\le1$, use grid tolerance $\eta=\epsilon/4$ when $n+1\ge(8/\epsilon)^2$. By (1) and $D_*\ge n+1$ the larger ratio bound needed for the two widths is at most
\[
 \frac{1+\epsilon/4}{1-1/\sqrt{n+1}-2/(n+1)}
 \ \le\ 1+\epsilon.
\]
Indeed the two subtracted terms in the denominator sum to at most $5\epsilon/32$. For smaller $n$ enumerate all set partitions, compare squared errors exactly and count balanced occupation vectors of each feasible output, merging equal means first. This takes $2^{O(\epsilon^{-2}\log(2/\epsilon))}$ times polynomial input cost, using the elementary bounds $n^n$ on partitions and $2^n$ on occupations. Thus an efficient polynomial-time approximation scheme in the parameterized sense (EPTAS) exists for **either exact width objective** on the certified feasible set. The exponent of input size is independent of $\epsilon$. The dependence on accuracy is exponential in this proof. No fully polynomial guarantee for the true widths is claimed.

## 4. Limits and Mystery ledger · ej + tt

- The grid targets $D$, and no tie rule among exact product minimizers always gives the optimal width. In `clustering/` at b8e9f995c the normalized vector $(1,1,2,2,3,3,4)/16$ with exact squared budget $1/192$ has product-optimal widths $(15,14)$ even after best tie-breaking. The partition $(1,1,2),(2,3,3),(4)$ in integer units has balance equation $i+2j+3k=6$ in the three selection counts. This feasible partition has $D=32$ instead of $30$, but four balanced occupations and widths $(14,13)$. The independent finite oracle checked all labelled partitions in the stated domain, including noncontiguous ones. Its 15,699 grid comparisons passed on replay. The example is a specific computational counterexample. The guarantees in §§1–3 are analytic.
- The product approximation is fully polynomial. The stronger asymptotic width guarantee comes from an antichain estimate, independently of any oracle for the #P-complete counts. This resolves why a near-optimum can be returned without evaluating the objective exactly.
- Settled by `2026-12-12-width-gap.md`. No contiguous optimum need exist for true width, and an FPTAS for it would imply P = NP. This note's independent cold reader verified the approximation and concentration arguments. The width decision for arbitrary weights and the optimization over output partitions are different problems. No claim about optimizing against the unknown true amplitude error instead of the stated certificate.
