# C1453 · What a moment prefix can certify over a finite time interval

12 December 2026 · Private research. Packet §3.4 proposes Gaussian quadrature for finite-time return. This note gives a norm-sensitive sharp bound, an exact minimax threshold for unrestricted input laws, and the effect of deterministic moment errors. The class in the lower bounds is all probability laws on a given compact interval. Those bounds are not asserted for a known parametric family of walks or spheres.

## 1. Information and approximation

For a probability law $\mu$ on $[0,1]$ let
\[
 A_\mu(t)=\int f_t(h)\,d\mu(h),\qquad
 f_t(h)=\cos(t\sqrt h),\qquad m_j=\int h^j\,d\mu(h).
\]
For positive weights summing to one the power $H=|\sum w_i e^{i\theta_i}|^2$ with independent uniform angles has such a law. With $n\ge3$ let $x$ be uniform on the unit sphere perpendicular to $\sqrt w$. The whitened cubic $T_w=\sum x_i^3/\sqrt{w_i}$ is symmetric and $|T_w|\le1/\sqrt{\min w_i}$ by the unit norm. Thus use $h=(T_w/B)^2$ and multiply times by $B$ for any certified bound $B\ge\|T_w\|_\infty$. The sharp $B=(1-2\min w_i)/\sqrt{(\min w_i)(1-\min w_i)}$ follows from C1452 §4, since the smallest positive subset mass is a singleton and the height is decreasing in mass. Throughout, a prefix of length $K$ includes $m_0=1$ and ends at $m_{K-1}$.

Given $2M$ moments with $M\ge1$, the $M$-node Gaussian rule returns an atomic law $\mu_M$ matching the prefix. If support has fewer points, it is recovered exactly. For a short proof in the other case use the monic polynomial $\pi_M$ orthogonal to degrees below $M$. Its coefficients solve the positive definite moment system of size $M$. If the law has exactly $M$ points the polynomial vanishes there. With more points there must be $M$ simple sign changes in the interior of the convex hull, since multiplication by the product of the sign-changing factors would otherwise contradict orthogonality. At the roots take weights by integrating the Lagrange polynomials. Division by $\pi_M$ gives exactness through $2M-1$, and testing squares of Lagrange polynomials proves strict positivity. An earlier singular moment matrix supplies an annihilating polynomial by the integral of a square and reduces the support problem to interpolation on its roots.

The resulting moments obey a constant-coefficient recurrence with characteristic polynomial $\pi_M$. Width is the span of shifts in a nonzero polynomial-coefficient recurrence. For the least **eventual** width only nonzero nodes count (width zero for the law concentrated at zero), as the zero atom affects just $m_0$. A shorter polynomial-coefficient recurrence on the other distinct positive nodes is impossible. Divide by the largest node to the moment power and use exponential decay of the other terms to force the polynomial coefficient at that node to vanish identically. Repeat, giving a root at every node in each coefficient polynomial in the shift.

## 2. Sharp quadrature bound

Put $d_M=\int\pi_M^2\,d\mu$ (zero if already exact). This equals the first missed moment $m_{2M}-\int h^{2M}\,d\mu_M$ by exactness on the lower terms. Then
\[
 \boxed{|A_\mu(t)-A_{\mu_M}(t)|
 \ \le\ d_M\frac{|t|^{4M}}{(4M)!}
 \ \le\ 2^{2-4M}\frac{|t|^{4M}}{(4M)!}.} \tag{1}
\]
For $d_M>0$ the first constant is exact as $t\to0$, since the signed error starts at $d_M t^{4M}/(4M)!$. Use one additional moment for its value, or use the second constant without that moment. Both bounds can be capped at two.

Indeed for $k\ge1$
\[
 f_t^{(k)}(h)=\frac{(-1)^k k!\,t^{2k}}{(2k)!}F_k(t\sqrt h),\qquad
 F_k(s)=\frac{\int_{-1}^1\cos(su)(1-u^2)^{k-1}\,du}
                 {\int_{-1}^1(1-u^2)^{k-1}\,du}.
\]
Expand the cosine and integrate powers, whose normalized even moments have ratio $(2j+1)/(2j+2k+1)$ from degree $2j$ to $2j+2$ by integration by parts. The resulting coefficients agree with differentiation at every $h$, including zero. Thus $|F_k|\le1$. Interpolate $f_t$ and its first derivative at the nodes by a polynomial of degree at most $2M-1$. The pointwise error is $\pi_M(h)^2 f_t^{(2M)}(\xi)/(2M)!$ by Rolle's theorem with repeated nodes. Integrate, and use the derivative formula. The small-time expansion proves sharpness at fixed law.

Among monic degree $M$ polynomials the orthogonal one has least square integral by Pythagoras. The monic shifted Chebyshev polynomial $2^{1-2M}\mathcal T_M(2h-1)$, where $\mathcal T_M(\cos\theta)=\cos M\theta$, has uniform norm $2^{1-2M}$. Its square proves the second inequality. That universal constant is sharp as well. Give the extrema $(1+\cos(j\pi/M))/2$, $0\le j\le M$, weights $1/M$ with half weights at both endpoints. The shifted Chebyshev polynomial is orthogonal to all lower degrees there by the cosine product formula and the finite geometric sum. Its square is constant on the support. For the continuous arcsine law the norm instead is $2^{1-4M}$ by averaging the squared cosine, as in the two-equal-step checks.

**A bracket with the same data.** For $K=2M$ and $|t|\le\sqrt{K(K-1)}+\pi/2$, $f_t^{(K)}\ge0$ on $[0,1]$. Indeed $y(s)=s^K F_K(s)$ satisfies
$y''+(1-K(K-1)/s^2)y=0$ by the series. It starts positive and increasing, hence stays so to $s_0=\sqrt{K(K-1)}$ by convexity. For the next $\pi/2$ use variation of constants from $s_0$, with forcing $K(K-1)y/s^2$ in $y''+y$. Before a first zero the sine kernel is nonnegative and the homogeneous combination is positive. This rules out a first zero there.

The Gaussian rule therefore gives the **least** amplitude for that prefix throughout this band. For the greatest one use the two endpoints and the $M-1$ Gaussian nodes for $h(1-h)\,d\mu$ (empty for $M=1$). All data for this weighted rule are in the prefix. Divide its weights by $h(1-h)$ at interior nodes, and choose endpoint weights to match constants and linear functions. Subtracting the linear interpolant at the endpoints proves exactness through degree $2M-1$. Apply this exactness to $(1-h)\prod(h-h_i)^2$ and $h\prod(h-h_i)^2$ to prove nonnegative endpoint weights. If the weighted rule detects smaller support, the prefix already determines the law on those interior nodes and endpoints. Indeed the square of its annihilating polynomial times $h(1-h)$ has integral zero for every compatible law. Finally the interpolation remainder now contains $h(h-1)\prod(h-h_i)^2$, giving the other sign. Thus the two attainable bounds have the same extremizing laws throughout the band. Their midpoint minimizes worst-case absolute error for that prefix there.

## 3. An exact information limit

Let $R_K(T)$ denote the smallest possible worst-case uniform error on $[-T,T]$ over all maps from an exact length-$K$ prefix to an approximating function. There is no restriction on evaluation cost. The deterministic error argument of §4 includes the exact identity
\[
 R_K(T)=\max_{|t|\le T}\inf_{\deg p<K}\|f_t-p\|_{\infty,[0,1]} .
\]
For $K\ge1$ and $T\ge0$,
\[
 \boxed{\quad
 \sin^{2K}\!\left(\min\{\tfrac{T}{2K},\tfrac{\pi}{2}\}\right)
 \ \le\ R_K(T)\ \le\
 \min\{1,\,2^{1-2K}T^{2K}/(2K)!\} .\quad} \tag{2}
\]
Moreover $R_K(T)=1$ **exactly when** $T\ge\pi K$.

For the lower bound put $h_j=((j-K)/K)^2$ for $0\le j\le2K$. Give even and odd indices separate probability laws with weights $\binom{2K}{j}/2^{2K-1}$ in the corresponding parity. The signed difference annihilates every polynomial in $j$ of degree below $2K$ by finite differences. Thus all the supplied moments agree. Yet the two amplitudes differ in absolute value by
\[
 2|\sin(t/(2K))|^{2K},
\]
by expanding $e^{-it}(1-e^{it/K})^{2K}$. Take $t=\min(T,\pi K)$. At the threshold the two answers are opposite unit values. The zero approximation gives the upper bound one.

For the other upper bound interpolate at the $K$ shifted Chebyshev zeros. The interpolation error is at most the monic uniform norm $2^{1-2K}$ times the $K$th derivative bound divided by $K!$. Its integral uses just the given prefix. For strictness below threshold, at every $|t|\le T<\pi K$ the set of points with $|f_t|=1$ contains at most $K$ points unless $t=0$ (where the constant polynomial one works on a neighborhood for strict slack). Interpolate their signs by a real polynomial of degree below $K$. Subtracting a small positive multiple of this polynomial from $f_t$ strictly decreases the uniform norm. This follows from agreement of signs on small neighborhoods and strict slack on the compact remainder. The same polynomial and multiplier still give strict slack in a neighborhood of $t$. Compactness yields a uniform upper bound strictly below one, by a finite choice of approximants.

Consequently, for $T>0$ and $0<\epsilon\le1/2$ the least prefix length for this whole class is
\[
 \boxed{\quad K_{\min}\asymp 1+T+
   \frac{\log(1/\epsilon)}
   {\log(2+\log(1/\epsilon)/T)}.\quad} \tag{3}
\]
To see necessity let $L=\log(1/\epsilon)$. Then $K>T/\pi$ and $L\le 2K\log(\pi K/T)$ by the chord bound for sine. For $K\le L$ use $\log(\pi K/T)\le C\log(2+L/T)$, and for $K>L$ the result is direct. For sufficiency the factorial bound $(2K)!\ge(2K/e)^{2K}$ gives error at most $2(eT/(4K))^{2K}$. For $x=L/T$ take $K\ge C(1+T+L/\log(2+x))$. With a large absolute $C$, $4K/(eT)\ge\sqrt{2+x}$ because $(1+x/\log(2+x))/\sqrt{2+x}$ is bounded away from zero on $[0,\infty)$. This proves the estimate, absorbing the initial factor two. The positive $M$-node Gaussian rule at $K=2M$ attains the same order by (1).

This is an information bound using **only** a prefix for arbitrary probability laws. It does not force linear-in-$T$ recurrence width if the law is known, if other measurements are available, or if a special model already identifies its parameters from finitely many moments.

## 4. Deterministic moment errors

Suppose $m_0=1$ is exact and the remaining measurements have absolute errors at most $\delta_j\ge0$. The exact minimax error at one time over all laws and admissible measurement errors is
\[
 \boxed{\quad
 \inf_{c_0,\ldots,c_{K-1}\in\mathbb R}
 \left\{\left\|f_t-\sum_{j<K}c_j h^j\right\|_\infty+
             \sum_{j=1}^{K-1}\delta_j |c_j|\right\}.\quad} \tag{4}
\]
Its supremum over the interval gives the corresponding unrestricted uniform error. A polynomial achieves its displayed upper bound by evaluation on the measured prefix. For the converse take the compact symmetric convex hull of
$\pm(1,h,\ldots,h^{K-1})$ augmented by the coordinate $\,\pm f_t(h)$ with the same sign (thus the augmented space is $\mathbb R^{K+1}$). These are precisely the moment and amplitude vectors of signed measures of total variation at most one. Add the box of moment errors in coordinates $1,\ldots,K-1$, leaving the constant and amplitude coordinates unchanged. The maximum last coordinate $r$ over zero first $K$ coordinates equals (4). Indeed a point $(0,r+\eta)$ is strictly separated from this compact convex set. The last coefficient in the separating functional is positive by comparison with $(0,r)$, so normalize it to one. Writing the other coefficients as $-c_j$ gives exactly the objective in (4) as support function. Let $\eta$ tend to zero. The reverse inequality follows by direct evaluation.

The extremizing signed measure has mass zero and positive and negative masses at most $1/2$. Double the two parts and add the same missing mass to each, obtaining probability laws. Their moment vectors have a common possible measured prefix (the midpoint) and the two amplitudes differ by $2r$. No nonlinear estimator can do better. Over a time interval take a pointwise midpoint of the compatible maximum and minimum amplitudes. These functions are continuous in time since every amplitude is uniformly Lipschitz. This proves the uniform statement. The same proof works in any supplied polynomial basis with errors measured in that basis, keeping mass known exactly as a separate constraint if needed.

The penalty is an exact statement about measurement uncertainty. It does not bound numerical roundoff in producing a particular polynomial or orthogonalization. At $\delta=0$ the answer is the ordinary best uniform polynomial error. The coefficient penalty explains why the location of moment errors in a chosen basis matters even when the exact approximation spaces coincide.

## 5. Checks and Mystery ledger · ej + tt

- For $K=1$ the exact answer is $\sin^2(\min(T,\pi)/2)$ by the range of the cosine. With no useful time information past $\pi K$, the lower and upper bounds in (2) are both one. The threshold is about unrestricted recovery from a fixed prefix, even allowing signed or nonlinear reconstructions.
- Sharpness in (1) follows by first missed moment, and the optimal interval for the two fixed Gaussian and Lobatto extremizers could be larger than the sufficient band given here. The sharp predictive threshold in (2) is a different question.
- In `jacobi/` at 63aaa314d the exact rational Jacobi and independent quotient-ring calculations agreed at $M=1,\ldots,8$ with 24 certified comparisons at $T=1,2,4$. Replayed the manifest and both programs. In that arcsine example subtracting $2^{-30}$ from moment 16 alone destroys positive semidefiniteness of the size-nine moment matrix while preserving the first eight rows and columns as a principal block. Indeed on the monic orthogonal degree-eight polynomial the old squared norm was $2^{-31}$ and the new one is negative. Thus a tiny absolute error in a raw moment can invalidate naive Jacobi reconstruction. Equation (4) addresses measurement uncertainty without assuming the measured vector itself represents a positive law.
- A fresh reader verified all analytic claims, including the normalizations of the finite difference obstruction and the noise penalty. No bound for general many-body dynamics or density reconstruction is inferred.

## 6. Two refinements after the comparison

**Sharp common band, over all input laws.** Let $z_K$ be the first positive zero of $F_K$ in §2 for $K=2M$. The largest interval $|t|\le T$ on which Gaussian always gives the minimum and Lobatto always the maximum is exactly $T=z_K$. Indeed §2 works up to that zero. The zero exists by the differential equation, since for large positive $s$ the coefficient of $y$ in the oscillator equation is at least $1/2$. A positive solution would then be strictly concave and its derivative would have to become negative (otherwise $y$ would stay bounded below by a positive constant), forcing a zero. It is simple by uniqueness. For any $t>z_K$ choose a closed subinterval of $(0,1)$ on which $t\sqrt h$ is just past this zero. The $K$th derivative is negative there. Place a law with $M+1$ distinct support points inside this interval. Its Gaussian nodes are inside it too. The Hermite remainder is strictly negative at each support point outside the Gaussian nodes, so the Gaussian answer exceeds the true one for this prefix. Thus simultaneous uniform bracketing fails immediately beyond the first zero. This does not determine the largest useful band for any one fixed prefix.

**Endpoint rule.** In the exact and raw-moment uncertainty models, the worst minimax error on the full interval equals the one-time worst error at $T$. For $T>0$ send $h$ to $(t/T)^2h$. This realizes the smaller-time response at the endpoint and only decreases each raw moment difference between two indistinguishable laws. Hence the two-law lower characterization in §4 is monotone in time. At $T=0$ the amplitude is known. This consequence need not apply to independent uncertainty boxes in a different basis.

The endpoint observation is from the companion `2026-12-12-approximation-audit.md`. That comparison records predecessors for the underlying uniform approximation duality, optimal recovery with noise, and quadrature facts. Treat the general tools as existing theory. The first-zero criterion here sharpens the sufficient elementary band in §2, settling the all-laws version of the question in §5.
