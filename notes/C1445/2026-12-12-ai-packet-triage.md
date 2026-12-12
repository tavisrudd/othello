# C1445 · Attention and predictive memory

12 December 2026. Private intake of ChatGPT's third packet. One supplied research report read in full, zero external papers read for this intake. This is mathematical triage, with no literature clearance, priority verdict, or benchmark validation. Three companion notes give deductions beyond the packet. All stay private. Keep the existing `skewness-distribution` release separate and the weighted algorithms on their coordinated Ergodis schedule.

## Decisions

1. **First AI research target — recovering colliding tied keys.** The packet gives the lower bound. The matching upper bound now has a proof, including arbitrary fixed query dimension and a query region away from the origin. Audit this alongside recent finite-mixture estimation, moment inversion and permutation-invariant recovery before choosing a paper. The statistical model and loss must match for a direct comparison.
2. **Strongest algebraic result — order and degree.** The packet solves the tied order and generic scalar order, plus one-dimensional degree. The new proof treats every scalar value pattern and gives generic tied degree in arbitrary rank. Check existing results about logarithmic derivatives, torus projections and sparse elimination before making any novelty judgment.
3. **Strongest numerical warning — predictive memory.** Short prefixes can require exceptional precision. Test the noise bound against actual spectral estimation conditions before proposing an Ergodis kernel. The result applies to an adversarial oracle. It gives neither training performance nor sample complexity for a trajectory.
4. **Closest to an existing paper — the arithmetic attention model.** The construction passes the normalization check below. Treat it as a controlled experiment for singular learning, independent of the first two results. It can be explained without altering `skewness-k3`.
5. The packet's other nine directions are proposals. For KV compression, first measure intrinsic query dimension, token budget, residual and end-to-end latency on held-out queries under equal memory. The moment method in §2.7 needs a certified region, positive weights and potentially expensive feature elimination. The support bound $(d_v+1)\binom{h+p}{p}$ can exceed the original cache size. The small synthetic example provides no deployment evidence.

**Publication sequence.** Keep the planned public mathematics separate. Among the private overnight results I would still check the sunset order theorem first. Within this intake prioritize the statistical theorem for broad impact and the order-degree theorem for a compact algebraic result. No new release, paper alias, software project or DOI decision follows from this intake.

## What changed in the mathematics

### Colliding tied keys

Read `2026-12-12-tied-attention-recovery.md`. For equal masses and values equal to keys, bounded random queries with density positive and bounded below on a ball, Gaussian output errors, and fixed key count and dimension, the sharp expected matching error on a small fixed neighborhood is
\[
 M^{-1/(2k)}
\]
up to constants, with $k$ the largest reference multiplicity. At an exactly collapsed truth the same procedure attains $O(M^{-1/4})$ for split clusters. With four coincident keys the two exponents are $1/8$ and $1/4$. The difference comes from comparing two different splits versus comparing a split to its center. The proof uses Newton sums as coordinates, a uniform lower bound on the response difference, and a single direction separating all candidate pair differences. There is no noiseless differentiation assumption.

This strengthens the packet's §3.6. Its Fisher rank $ds$ and local learning coefficient $d(n+s)/4$ follow from the first two cluster moments against the reference. Higher moments are controlled by the second for small displacements. For each cluster its positive semidefinite second matrix has norm comparable to its trace, which controls all the centered displacements. Thus one gets $ds$ quadratic and $d(n-s)$ quartic coordinates in the loss. Fixing the overall mean removes $d$ quadratic coordinates. A separate targeted read of the additional proof found no substantive gap and prompted removal of a known-query-box assumption in the estimator.

### Scalar differential equations

Read `2026-12-12-attention-order-degree.md`. The exact order is the rank of the support differences **after Laurent cancellation**. Every nonconstant scalar output fails to be D-finite. For tied values the generic highest-derivative degree is the normalized volume in the intrinsic gap lattice. That volume is always an upper bound. The packet's three-token degree explosion is the rank-one example. A separate targeted read checked the kernel argument, expansion at negative infinity and volume proof.

Two cautions for the summary of §2. Distinct keys can have identical projections. Also the untied jet system assumes known exponents and values. A whole factor can disappear from a response. Generic recovery of the gap exponentials in a differential field does not prove inverse identification of unknown untied caches.

### Linear predictive memory

Read `2026-12-12-noisy-correlation-prefix.md`. For a probability spectrum on $[0,1]$, horizon $T$ and absolute error $\epsilon$, put $L=\log(1/\epsilon)$. The exact prefix needed is of order $\sqrt{TL}$ for $\log 10\le L\le T$. In the range $4\sqrt{TL}\le p<T$, the precision needed per prefix entry under uniform worst-case error is of order $TL/p$ bits. The upper bound uses a different spacing of observed powers for different prefix budgets. The lower bound uses two spectra with well-separated final moments and exponentially close prefix entries.

The extreme Fourier coefficient in §4.3 and the highest homogeneous class in §4.4 each give infinite Hankel rank for the specified coupled diffusions. The lower bound in §4.7 concerns the entire class of spectral measures. The final description in §4.9 should say **prefix length**. If the spectral measure is available, quantile atoms already give $O(1/\epsilon)$ modes uniformly at every lag. The proof excludes an exact finite linear realization of those autocorrelations. It places no such restriction on nonlinear predictors.

## Arithmetic normalization and its boundary

For §3.1 let $A$ be the unsigned incidence matrix of the complete graph, $L_0=\binom m2$, $\Pi$ the orthogonal projection off its column space, and $b(x)_{ij}=x_i x_j$. On centered vectors write $p_a=\sum x_i^a$. Since $A^\top b=-(x_i^2)_i$ and $A^\top A=(m-2)I+J$, direct projection gives
\[
 3\|\Pi b\|^2
 =3\left[\frac{p_2^2-p_4}{2}
 -\frac{p_4}{m-2}+\frac{p_2^2}{2(m-1)(m-2)}\right].
\]
For $m=5$ this is $(13p_2^2-20p_4)/8$. For query $u$, center $z_i=e^{u_i}$ to obtain $x$ and put $v=x\sqrt{L_0/\sum_{i<j}z_i z_j}$. The difference $b(z)-b(x)$ is in the incidence image, so the model output is exactly $\sqrt6\Pi b(v)$ in a chart tangent to the identity. The fixed projected values and Gaussian observation model are essential.

With Euclidean density $\pi_0$ of the prior at zero, the five-vertex population integral is asymptotic to $\pi_0 I/M$, where the local paper gives
\[
 I=4\pi^2 f_{G_6}(0)/\sqrt5=\pi^2 P^{1/4}/(10\sqrt2)
\]
with $P$ the Gamma product in `skewness-k3`. The coefficient uses $M$ independent observations of this head. The six samples in the expression for $I$ refer to the separate skewness law.

At a unit null ray the transverse quadratic coefficient is $c_m=3m(m-3)/((m-1)(m-2))$. Projecting the derivative leaves the incident star with squared norm multiplied by $1-1/(m-2)$. With $m=5$ the two signs of the five lines give ten rays. In the chart $rv_i+y/r$ their transverse volume scales as $r^{-3}$. Integrating from $R$ to infinity gives the normalized zero-score tail constant $5(\pi/c_5)^{3/2}/I$ multiplying $R^{-2}$. The logarithmic second moment coefficient after truncation at order $M^{1/4}$ is half this constant. For a realized Gaussian score the transverse Gaussian integrals and normalizer both change, exactly as in §3.3. Averaging the finite-sample likelihood ratio under truth gives one for a probability prior. Substituting the deterministic period for that expectation would be incorrect.

## Source record

- **Full text** of the supplied Markdown `ai_research_packet/research_report.md`, §§1–6 and executive summary, accessed inside `~/Downloads/ai_research_packet.zip`. Archive SHA-256 `77fb048e368a5881e86bbca00f7fa47760a3844280c7ac1eaee84eb8e31f634b`. Markdown SHA-256 `0bce75a844e453a5a86db844a5787ffab3e7021ca52b299928e19191cad477b7`. The PDF and TeX are alternate formats. The packet's verification log is supplied evidence only. Its code was not run and none of the three additional proofs uses an experiment.
- **Partial**, local `papers/skewness-k3/main.tex` lines 64–78 and `real.tex` lines 9–18 and 142–154 for the stated Gamma product, quartic and conversion of measures. This imports the paper's evaluation. No independent reevaluation of that period was attempted.

## Mystery ledger · ej + tt

Settled in the companion proofs are the missing multivariate statistical upper bound, exceptional scalar cancellations, the generic degree beyond rank one, the accuracy dependence of prefix length and the leading order of necessary precision in the indicated range. Open here are the exact degree loss at special higher-rank masses, usable constants in growing dimension, realistic sampling noise and competitive KV compression. The most useful next check is a theorem-level comparison of the tied-key rate with existing equal-weight finite-atom recovery results. Those papers could already supply much of the inverse estimate.
