# Packet V · sunset operators and repeated integral queries

12 December 2026 · Private for Ergodis. No change to `sunset-monodromy`.

Input `~/Downloads/sunset_research_packet.zip`, SHA-256 `5263d644c5e90776b7c238c7042ec6fdc8d22b435600fa1d6f03379ffa96db84`, canonical `research_report.md` SHA-256 `21fd2ee276b5385c30619f91f6d15a16798f70faeb4bf59d35012b26f6c77bbf`. Review of §§2–4, including separate hand checks of the operator and quadrature arguments. Incoming scripts and logs are unaudited, with no code execution or benchmark claim here. This compares local work only.

## Disposition

1. The width formula $(D-q_0)/2$ including multiplicities at nonzero collisions is already in `notes/C1449/2026-12-12-oscillatory-rank.md`. The entire frontier for three steps is already in `notes/C1455/2026-12-12-three-step-frontier.md`. The pairs $(6,2),(5,3),(4,4)$ for $1,2,4$ are a useful regression test. The apparent quadratic is $s^2-14s-35$. Keep the collision theorem and the finite-order obstruction distinct.
2. The most useful symbolic addition is an algorithm for arbitrary explicit rational mass lists. In the notation of §3, the second transform gives $C=(sI-A)^{-1}K_S$, $Z'=CZ$ and output row $-eC$. The sign follows from the endpoint equation at $h=0$. For $C=C_*/\Delta$, rows for consecutive derivatives have numerator recursion $R_{j+1}=\Delta R'_j-(j+1)\Delta'R_j+R_jC_*$ and denominator $\Delta^{j+2}$, starting at $R_0=-eC_*$. A relation at the known order gives an exact operator witness. Minimality uses the rank theorem of `sunset-order` v0.2.0. In its minimal companion, reduce $s^j\Theta^i$ and test for constant dependencies after clearing denominators. A kernel certifies feasibility and full column rank excludes that box. This avoids fitting a finite prefix.
3. The minor-degree estimates give a plausible polynomial bit bound in tensor dimension $D$, number of edges and explicit input length using fraction-free arithmetic. With $k$ exceptional masses, $D\le(n-k+1)2^k$. This gives a fixed-parameter construction, with no speed claim about the prototype. For the full frontier make the common denominator bound in §2.3 explicit in the implementation and save rank witnesses for the excluded boxes. The $(1,1,2,3)$ row reports endpoints only despite the preceding prose. Start there.
4. The numerical evaluator is for the uncut positive chain. The logarithmic trapezoid and strip bounds are plausible. The reported 16-mass run is not independently certified here. Replay by directed balls, check the normalization on two edges, test loss of strip width near threshold, and compare multiple queries to the result below. Neither the proposed threshold subtraction nor a validated Gaussian node solver is implemented in the packet. Use the Ergodis route first.

## A sharper answer for exact moment data

Adapt the indistinguishable-law argument of `notes/C1453/2026-12-12-finite-time.md` to the kernel in §4.6. For threshold $a$, expansion point $s_0<a$, let $L=1/(a-s_0)$. Given moments of degrees $0,\ldots,2r-1$ of any nonzero finite positive measure on $[0,L]$, $r\ge1$, estimate
\[
 I(s)=\int (1-(s-s_0)v)^{-1}\,d\nu(v),\qquad s<a .
\]
For the packet's integral the moments are $I^{(j)}(s_0)/j!$. At $s=s_0$ just use the total mass. Otherwise write $x=2v/L-1$, $z=2/[L(s-s_0)]-1$ and let $T_j$ denote Chebyshev polynomials of the first kind. The optimal worst relative error over these measures, even for nonlinear estimators, is
\[
 \delta=\frac1{T_{2r}(z)}=\frac{2\rho^{2r}}{1+\rho^{4r}},
 \qquad
 \rho=\frac{|\sqrt{a-s}-\sqrt{a-s_0}|}{\sqrt{a-s}+\sqrt{a-s_0}} .
\]

**Upper bound.** Integrate the polynomial
\[
 P(v)=\frac{1-\delta T_{2r}(x)}{1-(s-s_0)v}.
\]
The numerator vanishes at the pole and the quotient has degree at most $2r-1$. Relative to the positive kernel its pointwise error is at most $\delta$, giving the same bound after integration. Thus the estimate $B$ supplies the enclosure $[B/(1+\delta),B/(1-\delta)]$ with exact moments. Interval data can bound the linear functional directly by interval evaluation, subject to conditioning.

**Sharpness.** At the $2r+1$ ordered extrema $v_i=L(1+\cos(i\pi/(2r)))/2$, the weights $1/\prod_{j\ne i}(v_i-v_j)$ have signs $(-1)^i$ and annihilate every polynomial of degree below $2r$ by interpolation. Their positive and negative parts are two positive measures with identical input. For the even and odd supports respectively the same answer satisfies $B=(1-\delta)I_+=(1+\delta)I_-$. Smaller relative errors would require disjoint answer intervals. The odd support has $r$ nodes, hence gives the Gaussian rule for the even support. Since Gaussian integration underestimates this kernel by the sign of the order-$2r$ Hermite remainder, its own sharp worst relative error is $2\delta/(1+\delta)$, by applying the enclosure to both measures with the same moments. Exact shorter supports are harmless.

**Choosing the expansion point.** On a compact interval $[s_-,s_+]$ below threshold, $\rho$ increases with the absolute log-distance between the two threshold gaps. Equalize the endpoint distances, giving $a-s_0=\sqrt{(a-s_-)(a-s_+)}$. The same moment list serves all queries. This optimizes the worst error for unrestricted laws. Physical sunset measures are a narrower family. No lower bound for that family, moment acquisition cost, stability guarantee, or literature priority claim follows.

## Mystery ledger · ej + tt

Settled by hand and separately cross-checked here are the relative-error optimum, the best anchor, and the gap to Gaussian quadrature. The latter still has the advantage of positive weights and a reusable rational function. Open are whether physical measures admit sharper bounds, which basis controls moment uncertainty, and whether the frontier computation scales. No claim of external novelty pending comparison with classical moment problems and Krylov error bounds.
