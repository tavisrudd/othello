# C1445 · How many digits does a correlation prefix need?

12 December 2026. Private extension of §§4.6–4.7 of `ai_research_packet.zip`. See `2026-12-12-ai-packet-triage.md` for source scope. This treats deterministic additive errors, including adversarial ones. No claims about the sampling law of an empirical correlation sequence or about novelty.

## Three different costs

Let $c_j=\int_0^1 x^j\,d\nu(x)$ for an arbitrary probability measure. We know $c_0=1$ and observe $y_j$ with $|y_j-c_j|\le\delta$ for $1\le j\le p<T$. The goal is uniform absolute error $\epsilon$ through lag $T$. Put $L=\log(1/\epsilon)$ with $\log 10\le L\le T$.

1. Even with exact observations one needs $p>\sqrt{TL}/20$. A prefix of length $O(\sqrt{TL})$ suffices.
2. If $4\sqrt{TL}\le p<T$, the required number of precision bits per supplied moment, up to universal factors, is $TL/p$. In particular the shortest order of prefix at fixed accuracy costs order $\sqrt T$ bits **per moment**. A constant multiple of the horizon costs only constant precision at fixed accuracy.
3. For the output one can use $O(1/\epsilon)$ positive decay modes regardless of horizon once a suitable spectral law is available. Hence the square-root prefix barrier cannot serve as a growing lower bound on the number of output states at fixed absolute accuracy.

Bit precision means $\log_2(1/\delta)$ in a uniform error guarantee. This is neither total message complexity nor the working precision of any particular algorithm. The second assertion treats extrapolation beyond the supplied prefix. If $p=T$ one can simply return the observations. For $L$ proportional to $T$ the first assertion already requires a linear prefix and the indicated sufficient range for the second can be empty.

## Two elementary estimates

Write $E_d(g)$ for the best uniform approximation error on $[0,1]$ by degree at most $d$. For $x^j$, truncate the expansion in $T_i(2x-1)$ where $T_i(\cos t)=\cos(it)$. Substituting $x=\cos^2(t/2)$ and expanding the binomial gives nonnegative coefficients of total mass one. The discarded mass is the probability that a $\operatorname{Bin}(2j,1/2)$ variable lies farther than $d$ from $j$, at most $2e^{-(d+1)^2/j}$ for $j\ge1$. This is the packet's Chebyshev estimate. The monomial coefficient $\ell^1$ norm of the approximant is at most $7^d$. Indeed $T_0$ and $T_1(2x-1)$ have norms one and three, and the recurrence bounds the next norm by six times the current plus the preceding.

For the converse put $d=\lfloor\sqrt{TL}/20\rfloor$, $a=L/(2T)\le1/2$. If $P$ of degree at most $d$ approximates $x^T$ with error $E$, then on $[0,1-a]$ it has norm at most $E+e^{-L/2}$. Chebyshev extremality outside this interval gives
\[
 1-E\le (E+e^{-L/2}) T_d((1+a)/(1-a))
 \le (E+e^{-L/2})e^{0.11 L}.
\]
For the first inequality, a larger extrapolated value would let a rescaled polynomial agree with the Chebyshev polynomial at the exterior point while having smaller modulus at all its alternating extrema, forcing too many roots. Constants are immediate. For the second, $2\operatorname{arctanh}\sqrt a\le3\sqrt a$ on this range by the power series, and $3/(20\sqrt2)<0.11$. Taking $E\le e^{-L}$ is impossible since $e^{-0.89L}+e^{-0.39L}<0.9$ for $L\ge\log10$. Thus $E_d(x^T)>\epsilon$.

By the packet's duality argument there are probabilities matching through $d$ with lag-$T$ gap $2E_d(x^T)$. Indeed a norm-one signed measure attaining the quotient norm and annihilating polynomials through $d$ has positive and negative masses $1/2$ each. Double the two parts. This proves the first necessity. Sufficiency in exact arithmetic follows by using the truncated expansion through $\lceil\sqrt{T\log(2/\epsilon)}\rceil$. If this reaches $T$, use the prefix through $T-1$. Only $x^T$ then needs approximation and dropping its last Chebyshev term costs $2^{1-2T}<e^{-T}$ for $T\ge3$, which covers the stated range.

## Necessary precision

The same pair differs at every lag $1\le j\le p$ by at most
\[
 4e^{-(d+1)^2/j}\le 4e^{-TL/(400p)}.
\]
Subtract the common polynomial approximation before integrating. If $\delta\ge 2e^{-TL/(400p)}$, midpoint data hide the distinction even though the target gap exceeds $2\epsilon$. In addition $\delta>\epsilon$ is impossible by varying a mixture of point masses at zero and one, whose positive moments all equal the mixing weight. The two bounds imply $\log(1/\delta)=\Omega(TL/p)$, including when the first bound alone is vacuous. The lower bounds use only the unrestricted spectral class. Interior supports can also be used with strict slack by pushing both measures through the same affine contraction toward the middle. This preserves exact polynomial matching.

## Sufficient precision by using spaced powers

Assume $p\ge4\sqrt{TL}$ and set
\[
 h=\left\lfloor p^2/(16TL)\right\rfloor,\qquad
 b=\left\lfloor(p-h+1)/h\right\rfloor .
\]
Then $1\le h\le p/2$ and $b\le p/h\le32TL/p$. For each $p<t\le T$ write $t=h j+r$ with $0\le r<h$. Approximate $x^t=x^r(x^h)^j$ by $x^r$ times the degree-$b$ truncated Chebyshev expansion of $u^j$ in $u=x^h$. All required exponents $r+h i$ are at most $p$. The uniform error is bounded by
\[
 2e^{-(b+1)^2/j}
 \le 2e^{-p^2/(4hT)}
 \le 2e^{-4L}.
\]
Here $b+1\ge p/(2h)$. The monomial norm stays at most $7^b$ under this substitution. Consequently
\[
 \delta\le \epsilon\,7^{-32TL/p}/4
\]
suffices. Direct evaluation against the observed moments costs at most $2e^{-4L}+\epsilon/4$ absolute error. For lags through $p$ the data themselves suffice.

For a **single positive** output law choose any probability compatible with the error bars. It exists by hypothesis, and a finite supported choice is possible by convexity of the finite moment curve. Its discrepancy from the true law on all requested moments is at most $4e^{-4L}+2\delta 7^b<3\epsilon/4$ by the same approximants, including the immediate low-lag bound. This is an existence argument for feasible data, without a conditioning claim for the feasibility solver.

## Output size

Replace that law by $m=\lceil 2/\epsilon\rceil$ equal atoms at the midpoints in **probability** of its $m$ equal quantile intervals, using the generalized inverse. For every increasing function into $[0,1]$ the integration error is at most $1/(2m)$, by summing half the oscillation times interval length over the two halves of each interval. More explicitly the upper and lower errors on one interval are bounded by its length divided by two times the full oscillation there, and the oscillations sum to at most one. This applies simultaneously to every power. The resulting positive diagonal realization has total error below $\epsilon$ on the horizon. A node at one gives a static component. The parameters themselves may require high precision.

**ej + tt · Mystery ledger.** The packet's square-root lower bound was for prefix information. Quantiles settle the apparent state-count puzzle. Spacing the powers and using the same hard pair at early and late times give the matching precision scale, with absolute constants left unoptimized. The lower bound is for arbitrary spectral probabilities, with no fixed generator, mixing rate or stochastic error model. A statistical sample-size bound for a single noisy trajectory would require those extra hypotheses.
