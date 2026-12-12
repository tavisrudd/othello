# C1460 · Polynomial forcing from the physical threshold

12 December 2026. Private. Use the normalizations $I,S,G_0,L$ of `../C1455/2026-12-12-uncut-affine.md`, including $G_0=\mathbb E(1/(s-H))$ with probability measure on the angular torus. Write $p=n-1$, $a=(\sum m_i)^2$. This applies to all positive masses and $n\ge2$.

**Claim.** Let $P=\sum_{j=0}^d p_j(s)\partial_s^j$ be any polynomial clearing of the monic minimal closed operator ($P=p_d L$). Set
\[
 q=\max_j(\deg p_j-j),\qquad
 A(X)=\sum_j [s^{q+j}]p_j(s)\,X(X-1)\cdots(X-j+1)
\]
with the empty product one and negative coefficient indices zero. Then
\[
       R=PI\in\mathbb C[s]\setminus\{0\},\qquad q\ge1,\qquad
       \deg R\le q-1,\qquad [s^{q-1}]R=-n A^{(p)}(-1).
\]
In particular $A$ vanishes to order at least $p$ at $-1$. If $q=1$ the source is exactly the displayed constant. All coefficients below refer to one fixed mass list.

## The threshold cancellation

At every finite point except $a$, some local branch of $I$ is holomorphic. This is immediate off the slit. At an interior point integrate the analytic coarea density on a short interval, subtracting its value at $s$. The logarithms from the constant term have local branches there. The remainder and the rest of the integral are regular. Thus the rational function $PI$ from C1455 can have a finite pole only at $a$.

There is a precise local relation at $s=a+z$. For $\operatorname{Im}z>0$ the germ
\[
                  I(a+z)+(-2\pi i)^p G_0(a+z)
\]
extends holomorphically through $z=0$. Below the axis use $(2\pi i)^p$ in place of $(-2\pi i)^p$. The closed branch is the angular integral on that side. This is a local assertion about the chosen branches.

Indeed $S(x)-a=x^t B(x)x$ with $B(x)$ even, real analytic and symmetric and $B(0)$ positive definite. Take the integral Taylor remainder with the Hessian along the segment from zero, using $S(-x)=S(x)$. The positive matrix square root is analytic near $B(0)$, for instance by invertibility of the Sylvester derivative. Thus $y=B(x)^{1/2}x$ is a real analytic odd change with positive determinant and $S-a=\sum y_j^2$. It extends holomorphically. Substitution $x=i\theta$ gives $S(i\theta)=H(\theta)$, $y=i v$ with $v$ real for real small $\theta$. The two real Jacobians of the inverse changes are $J(y)$ and $J(iv)$ for the same analytic function $J$. The aligned point is the unique extremum at level $a$ on either slice, with the last coordinate fixed. Outside small coordinate balls the integrals are therefore holomorphic near $a$ by compactness or by properness and integrability of $1/S$.

Put $F(r)=\int_{S^{p-1}}J(r\omega)\,d\omega$, even and holomorphic in a small disk. The local contributions are
\[
 \int_0^b \frac{r^{p-1} F(r)}{r^2-z}\,dr,\qquad
 (2\pi)^{-p}\int_0^b\frac{v^{p-1} F(iv)}{v^2+z}\,dv.
\]
For $z$ in the upper half-disk rotate the first segment to $r=-iv$. Neither root of $r^2=z$ lies in the swept quadrant. The connecting arc is holomorphic for $|z|<b^2$. The radial differential and denominator give $-(-i)^p$, and $F(-iv)=F(iv)$. This proves the relation, including the normalization. Rotating the other way proves the lower formula. The same calculation works with the two points of $S^0$.

Since $P G_0=0$ and $P$ has no coefficient poles, $PI$ is regular at $a$ as well. Rationality and the extra logarithm in C1455 prove the polynomial and nonzero assertions.

## The coefficient at infinity

Write $\theta=s\partial_s$. The largest Euler power in $P$ is $s^q A(\theta)$ and $A\ne0$ by triangularity of falling factorials. On a sector about the negative axis the regular singular expansion in C1455 gives
\[
 I=s^{-1}D(\log(-s))+O(s^{-2}(1+|\log(-s)|)^p),\qquad
 D(X)=-n X^p+\text{lower powers}.
\]
It can be differentiated termwise on a smaller sector. Thus the term at $s^{q-1}$ in $PI$ is $A(-1+\partial_X)D(X)$. It must be constant, possibly zero. Comparing the descending powers of $X$ gives the asserted vanishing orders and coefficient. Nonzero polynomiality forces $q\ge1$.

In particular if $d=p$ (equal masses), $A$ must be a nonzero multiple of $(X+1)^p$ and the degree bound is sharp. This explains the factorial for a monic top Euler polynomial. As a sign check, for two edges $P=((s-a)(s-(m_1-m_2)^2))\partial_s+s-m_1^2-m_2^2$ gives $PI=-2$, also immediate from the elementary logarithm in `2026-12-12-joint-order.md`.

## A finite prescription

Set $b_k=\int dx/S^{k+1}$ for $k\ge0$. These converge and give the Taylor coefficients of the uncut integral at zero by geometric expansion. For $0\le l<q$,
\[
       [s^l]R=\sum_{j=0}^d\sum_{k=0}^l
           [s^k]p_j(s)\,\frac{(l-k+j)!}{(l-k)!}\, b_{l-k+j}.
\]
This uses only $b_0,\ldots,b_{d+q-1}$, with the last coefficient of $R$ already known from $A$. It does not evaluate the remaining vacuum integrals in elementary mass data. Apparent factors of $P$ are allowed. Multiplying $P$ by another polynomial changes the source accordingly.
