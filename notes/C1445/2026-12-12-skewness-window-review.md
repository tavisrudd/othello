# C1445 · The critical window and the widths of the two peaks

12 December 2026 · Private. Read §§1–2 of `2026-12-12-flajolet-packet-triage.md` first.

## Review disposition

Read all five pages of `~/Downloads/C-skewness-referee-report.pdf`, SHA-256 `98099782e0d4be4209ef40de01662b4d5ccac6860f18e2656ff8f52c0a2d33bd`. Also read the parallel Markdown report in full, SHA-256 `2654c2b248b1599fa5e8a93fd8363ecf8d942d2ed90100ea045a3a397a44335d`. It is the same review, with clearer formulas. Its run-together TeX commands for the limit and floor have their ordinary meanings as shown in the PDF. The single packet input and its source both match the dispatch digests. The input agrees with the text at `0a2fadbfb4e7` through the sample moment-bias calculation. Minor revision. Retain the sharp prefactors, the logarithmic displacement and the two-point distribution. The review was confined to the supplied calculation. It does not establish priority or review the extension below.

1. Pages 1–2. Specified the finite abelian group and formal log, labelled slots and the graph and sample probabilities. A uniformly chosen cubic pairing is connected with probability tending to one. The intermediate probability belongs to the flow-weighted law. As a normalization check, $b_2(3)=180$ gives $\mathbb E G_3^4=3/32$.
2. Pages 3–4. Explicit cutoff, intermediate-size bound and merging loss. Estimate $L$ with its own relative error even on the side where it vanishes. Center the large graph component at $mt_+(c)$, since replacing it by $mt_*$ need not work outside the shifted window. A strictly subcritical limiting ratio differs from simply having $c<c_*$ at each $n$.
3. Page 5. Added phase attainability, fixed shifts and the four-moment concentration argument. The referee's independent Hermite recurrence and numerical table were not replayed here. Exclude the table from any release until independently reproduced. No ordinary-tail, unequal-weight or sampling claim.

## Conditional normal limits for the statistic

This is a new consequence of the uniform expansion, separate from the graph component limit. Under the sample law tilted by $|G_n|^{2m}$, put $Y=\sqrt n\,G_n^2$, $a=12c_*$, $b=a/(1-t_*)$. Fix any $a<d<b$. Along $h_n\to h$ finite, the low and high sides have probabilities tending to $1-w$ and $w$. Moreover,
\[
\begin{aligned}
 \sqrt m\,\log(Y/a)\mid Y\le d &\ \Longrightarrow\ N(0,1),\\
 \sqrt m\,\log(Y/b)\mid Y>d &\ \Longrightarrow\
 N\!\left(0,1+\frac{2t_*}{2t_*-1}\right).
\end{aligned}
\]
The same statements hold replacing each logarithm by the ratio minus one. Here width means the scale in the conditional weak limit. Each peak has relative width of order $m^{-1/2}$, or $n^{-1/4}$ in the window. The upper one has larger relative width. These are distributional statements, without a claim of pointwise density convergence.

**Proof.** Denote tilted expectation by $E_m$. Fix $B>0$. We use integer shifts $|k|\le B\sqrt m$ of either sign. For $k<0$ the tilt cancels the reciprocal power as long as $m+k\ge0$, which holds throughout this range for all sufficiently large $m$. The sample has $G_n\ne0$ almost surely for $n\ge3$, since its centered cubic is a nonzero polynomial of the Gaussian observations. The exact moment identity gives
\[
 E_m(Y/a)^k=
 \frac{(\sqrt n\,\mathbb E G_n^2)^k}{a^k}
 \frac{(2m+2k-1)!!}{(2m-1)!!}
 \frac{Q_{n,m+k}}{Q_{n,m}} .
\]
For $k=-j<0$ the double-factorial ratio is $\prod_{i=1}^j(2m-(2i-1))^{-1}$. For $k>0$ it is $\prod_{i=1}^k(2m+(2i-1))$. Since $2m\sqrt n\,\mathbb E G_n^2/a=1+O(\log n/m)$, both signs give the same logarithm for the first two factors up to the stated error,
\[
 \frac{k^2}{2m}+O_B\!\left(\frac{|k|\log n}{m}+\frac{(1+|k|)^3}{m^2}\right)
 =\frac{k^2}{2m}+o(1).
\]

A bounded phase covers fixed shifts. Shifts of order $\sqrt m$ can leave that window, but $(m+k)/\sqrt n$ stays in the fixed neighborhood of $c_*$ uniformly for $|k|\le B\sqrt m$. We use the relative two-term estimate for $Q$ on that whole neighborhood. At fixed $n$ write $\Phi(x)=x F_{x/\sqrt n}(t_+(x/\sqrt n))$. At $t=t_+(x/\sqrt n)$,
\[
 \Phi'(x)=-\log(1-t),\qquad
 x\Phi''(x)=\frac{2t}{2t-1}.
\]
These follow from stationarity and $18x^2t(1-t)=n$. Taylor expansion gives
\[
 \Phi(m+k)-\Phi(m)
 =k\log(b/a)+\frac{k^2}{2m}\frac{2t_*}{2t_*-1}+o(1).
\]
The error in the linear coefficient is $O(\log n/m)$ and the third derivative is $O(m^{-2})$ here. The ratios of the smooth prefactors, including the radial factor, tend to one.

Take $\ell=\lfloor u\sqrt m\rfloor$ for fixed $u>0$. At $k=-\ell$ the shifted large summand disappears. At $k=\ell$ it dominates and replacing $a$ by $b$ cancels its linear exponent. Consequently
\[
 E_m(Y/a)^{-\ell}\to(1-w)e^{u^2/2},\qquad
 E_m(Y/b)^\ell\to w\exp\!\left[\frac{u^2}2\left(1+\frac{2t_*}{2t_*-1}\right)\right].
\]
The wrong sides cost at most $(a/d)^\ell$ and $(d/b)^\ell$ respectively. Restriction followed by division by the side probabilities gives one-sided transforms of the two conditional variables, reversing the sign on the low side.

On the corresponding conditional spaces put $X_m=\sqrt m\log(a/Y)$ on the low side and $X_m=\sqrt m\log(Y/b)$ on the high side. Write $s_m(u)=\lfloor u\sqrt m\rfloor/\sqrt m$. For every fixed $u>0$ and all sufficiently large $m$,
\[
 e^{2s_m(u)X_m}\le 1+e^{s_m(2u)X_m},\qquad
 e^{s_m(u)X_m}\mathbf1_{\{X_m<-K\}}\le e^{-uK/2}\quad(K>0).
\]
Indeed $s_m(2u)\ge 2s_m(u)$ and $s_m(u)\ge u/2$. The transform bound at $2u$ thus gives uniform integrability and excludes escape to $+\infty$. The second inequality controls the negative tail.

Take any subsequential weak limit on the compactified line. On bounded sets the varying exponential functions converge uniformly. By the tail bounds the finite part of the limit has transform $\exp(\sigma^2u^2/2)$ for every $u>0$, with the stated variance on each side. Let $u\downarrow0$. The majorant $1+e^{u_0x}$ for $0<u\le u_0$ shows that the finite part has mass one. Exponential tilting at $u_0>0$ now gives uniqueness by the ordinary moment generating function on a neighborhood of zero. Undoing the tilt identifies the normal law. Reversing the low-side sign preserves it. Taylor expansion gives the relative-error version.

## Mystery ledger · ej + tt

* Fixed shifts give the two atom weights. Shifts of order $\sqrt m$ recover both conditional widths without any sample-to-graph coupling. The extra variance is the curvature of the large contribution. A separate hand check agreed on both variances and the one-sided transform argument.
* Open. Does the upper peak typically come from a single extreme observation? The graph calculation does not identify a sample coordinate. The independent-sum comparison and primary-source check are recorded in §4 of the returned comparison, `2026-12-12-skewness-window-comparison.md` and `2026-12-12-bm-input.md`. They address the total moment. The graph argument also gives relative control when the large component is rare. Do not infer novelty from the returned report. A future assembled manuscript needs its own fresh cold referee.
