# C1445 · Sharp moment recurrences and the five-observation equation

11 December 2026 · Private research in cubic-threefolds. Read against the C1446 report at `1e6d7a7d1`. The results below settle the recurrence and differential-equation questions in its §3.3 and Mystery 5. They leave Conjecture 3 open. No edits to Opus's card or the public release.

## 1. Sharp order for all sample sizes

Let $T$ be signed unadjusted skewness for $n\ge3$ independent observations from one nondegenerate normal law, with divisor $n$ in both moments. Write $a_k=E[T^{2k}]$, $r=\lfloor(n-1)/2\rfloor$ and $b_i=(n-2i)^2/[i(n-i)]$ for $1\le i\le r$.

**Theorem.** The least shift width of a nonzero homogeneous linear recurrence over $\mathbf C(k)$ valid for all sufficiently large integers $k$ is $r$. The least number of nonzero terms is $r+1$, even allowing gaps. A recurrence attaining width $r$ exists over $\mathbf Q[k]$ with degrees at most $n-2$. For any width-$r$ recurrence written after shifting and clearing denominators as
\[
 \sum_{j=0}^r P_j(k)a_{k+j}=0,\qquad d=\max_j\deg P_j,
\]
there is a nonzero scalar $c$ such that
\[
 \sum_{j=0}^r [k^d]P_j(k)\,w^j = c\prod_{i=1}^r(w-b_i).
\]
Thus every coefficient polynomial has degree $d$. Normalize $c$ to one and the leading coefficients alternate strictly. This theorem concerns shift width and sparsity. It does not assert that the degree bound is sharp, or that every initial moment is determined at a singular starting index.

**Upper bound.** Use §6.5 of `2026-12-11-full-distribution.md`, obtained by pairing (4) of `skewness-distribution` with $t^m$. Put $\mu_s=E[T^s]$ and $H_j(m)=\langle Q_j,t^m\rangle$. We need only large $m$. Explicitly
\[
\begin{aligned}
 H_3(m)&=n\mu_{m+1}/3,\\
 12 H_4(m)&=n(n+3m)\mu_{m+1}
          -\tfrac32 n(n-2)m\mu_{m-1},\\
 3(j+1)H_{j+1}(m)
   &=j(n-2j+6+3m) H_j(m)\\
   &\quad +m(m-1)(n-j+1)
   \{(n-j+2) H_{j-2}(m-2)-3 H_{j-1}(m-2)\}.
\end{aligned}
\]
Use the last line for $4\le j\le n$ with $m(m-1)H_2(m-2)=nm\mu_{m-1}/2$ at $j=4$. Formally expanding the right sides gives only moments $\mu_{m+1-2i}$ with $0\le i\le\lfloor(j-2)/2\rfloor$ in $H_j(m)$, and coefficient degrees at most $j-3$. Indeed each shifted term increases $i$ by one while coming from at least two rows before the output row, and costs at most two degrees. The exceptional $H_2$ term has $i=1$ and degree one. The coefficient of $\mu_{m+1}$ for $H_{n+1}$ is
\[
 \frac{n}{(n+1)3^{n-2}}\prod_{j=3}^n(n-2j+6+3m)
\]
by following the unshifted term. Since $H_{n+1}=0$, choosing $m=2k+2r-1$ gives a nonzero recurrence of width at most $r$. For this particular normalization the leading coefficient of $a_{k+r}$ is $n2^{n-2}/(n+1)$ in degree $n-2$.

**Lower bound.** Let $\rho$ be the compactly supported law of $w=T^2$. At every $b_i$ the distribution $\rho$ fails to be analytic. Indeed its density on $w>0$ is $f(\sqrt w)/\sqrt w$ by symmetry. At the interior positive knots apply Corollary 3.2 of `skewness-distribution`, whose nonzero singular term survives both the coordinate change and this analytic unit. At the largest knot the one-sided shell is nonzero and the other side vanishes. No claim at $w=0$ is needed.

For any recurrence of width $s$ use the same normalization as above with $s$ in place of $r$. Let $\theta=w\,d/dw$, $\theta^*=-\partial_w\circ w$ its formal transpose. The compactly supported distribution
\[
 U=\sum_{j=0}^s P_j(\theta^*)\big(w^j\rho\big)
\]
pairs with $w^k$ to give exactly the recurrence. Thus $w^N U$ annihilates all polynomials for some nonnegative $N$. Its Fourier transform is entire with zero Taylor series at zero, so $w^N U=0$. On the positive axis $\rho$ solves the homogeneous equation $U=0$. The coefficient of its highest derivative there is
\[
 (-w)^d A(w),\qquad A(w)=\sum_{j=0}^s [k^d]P_j(k)w^j\ne0.
\]
Away from its zeros all distributional solutions are analytic. For positive order reduce to a companion system and multiply by an inverse analytic fundamental matrix to get a constant distribution. At order zero the solution vanishes there. Hence $A$ must vanish at all $r$ distinct positive $b_i$. This forces $s\ge r$ and gives the claimed polynomial at equality.

Even at larger width $A$ must have at least $r+1$ terms. Take a nonzero real or imaginary part and use the positive-root bound for a sparse real polynomial, obtained by dividing by the lowest monomial and applying Rolle's theorem inductively. This proves the sparsity assertion. In particular no eventually hypergeometric moment sequence occurs for $n\ge5$, with no restriction on the numerator or denominator degrees of the rational ratio.

## 2. C1446's equation with its own normalization

For five observations let $X=p_3(U)=T/\sqrt5$ on the centered unit sphere, $p$ its density, so $p(x)=\sqrt5 f_5(\sqrt5 x)$ and $p(0)=\sqrt5\,d_5$. In this section $m_k=E[X^{2k}]$. In §7 of `2026-12-11-full-distribution.md` the third-order equation is distributional on the whole line since the elimination only differentiates and combines the weighted densities. Substitution of $t=\sqrt5x$ and division by a constant give
\[
 Lp=0,\qquad L=B D^3+\tfrac32B'D^2+
 (59x^2/9-8/15)D+5x/9,\quad D=\partial_x,
 \quad B=(x^2-9/20)(x^2-1/30).
\]
It is the symmetric square of
\[
 B y''+\tfrac12 B'y'+(5x^2/36-1/80)y=0.
\]
Indeed for $R=5x^2/36-1/80$ the two lower coefficients for a product of solutions are $B''/2+4R$ and $2R'$. In $w=x^2$, substituting $p(x)=P(w)$ and multiplying the operator by $-x^3/8$ gives exactly the three Euler polynomials in C1446 §3.3. This $P$ is the density evaluated at a square root. The density of the square is $P(w)/\sqrt w$.

The coordinate in C1445 §7.1 is $z=9/(10w)$, with the center, single-outlier endpoint and interior positive knot going to $\infty,2,27$. The reduced equation agrees with the discriminant-ten Shimura equation, including the accessory parameter. See the partial read of Yang in `sampling-literature.md`, rechecked [p. 24, after (32)](https://arxiv.org/pdf/1110.6284#page=24) by searching the PDF for `discriminant 10`. This identifies the projective differential equation. A geometric identification of integral cycles or a comparison of their differential scales requires additional work.

## 3. Exact recurrence and the missing point mass

The operator $L$ is formally skew-adjoint by the two coefficient identities above. In particular $E[(L\phi)(X)]=0$ for smooth $\phi$, using a cutoff equal to one near the support. For powers one has
\[
 Lx^\lambda=(\lambda+1)(\lambda+1/3)(\lambda+5/3)x^{\lambda+1}
 -\lambda(29\lambda^2+3)x^{\lambda-1}/60
 +3\lambda(\lambda-1)(\lambda-2)x^{\lambda-3}/200.
\]
Use odd positive integer $\lambda=2k+3$ and divide by eight. This proves the exact C1446 recurrence for all $k\ge0$,
\[
 \frac{(k+2)(3k+5)(3k+7)}9m_{k+2}
 -\frac{(2k+3)(29k^2+87k+66)}{120}m_{k+1}
 +\frac{3(k+1)(2k+1)(2k+3)}{800}m_k=0 .
\]
Its minimal width is two by §1, since geometric rescaling of a sequence preserves shift width. The starting values $m_0=1$, $m_1=3/40$ follow from mass and testing $L$ on $x$. At $k=0$ this gives $m_2=81/5600$.

For the absolute moments take $\phi=x|x|$. Then $\phi'=2|x|$, $\phi''=2\operatorname{sgn}x$, and $\phi'''=4\delta_0$. This use of a nonsmooth test is justified by local mollification at zero, where $p$ is analytic, with a cutoff outside the support. Away from zero the power formula with exponent two applies on the positive side and the result is even. Including $4B(0)\delta_0$ and dividing by eight gives
\[
 \boxed{\frac3{400}p(0)=\frac{119}{240}E|X|-\frac{77}{24}E|X|^3.}
\]
This proves the identity without assuming Mellin continuation or evaluating either absolute moment. In particular the left side uses $p(0)=\sqrt5\,d_5$. The point mass explains why naive substitution into just the polynomial coefficients would fail.

## 4. Mystery ledger and checks · ej + tt

1. **Settled.** The full-width recurrence above actually starts at $k=0$ with no exceptional forward steps. At the output row choose $m=2k+2r-1$. In the expansion for row $j$ the sufficient lower bound on its own exponent is $2\lfloor(j-2)/2\rfloor-1$, or zero if that bound is negative. A shift by two units down in exponent goes to a row at least two smaller, so the bound persists. If a shift from exponent one would pass below zero, its factor $m(m-1)$ kills it, apart from the explicitly substituted $H_2$ term. At the top the smallest factor $6-n+3m$ is at least $2n-3>0$. Hence $a_0,\ldots,a_{r-1}$ suffice. The exceptional indices of §6.5 of the earlier report can only affect attempts to generate those seeds from fewer values.
2. **Settled.** Any two width-$r$ recurrences agree up to rational multiple after aligning the shifts. Cancel their highest shifts over $\mathbf C(k)$ and use minimality on the difference. Thus the monic coefficients have finite limits as $k\to\infty$, fixed by the critical squares. The common asymptotic polynomial is intrinsic even if an elimination initially produces superfluous polynomial factors. At three and four there is just one positive knot. At five and six there are two. At six their sum and product are $37/10,8/5$, agreeing with (7) of `skewness-distribution`. At five in $X$ units the values are $29/60,3/200$, agreeing with §3 here.
3. **Settled.** The two independent narrow checks covered the general width argument including the $H_2$ convention, and the $n=5$ rescaling, skew adjointness, initial moment and distributional point mass. The sparsity and uniqueness deductions follow separately as above. No finite search, code or numerical evidence is needed for these assertions. No novelty audit on the new general-order statement.
4. **Open.** Minimal shift width differs from minimal scalar differential order. The latter remains open in general. C1446 Conjecture 3 still requires a comparison with absolute scale. Neither a CM identification nor agreement of real numbers to finite precision excludes a twist or proves a rational period multiplier. The preceding results remove the proposed separate recurrence and symmetric-square proof task. They do not remove the need for a comparison of the normalized cycles and differentials.
