# C1445 · Flajolet packet triage and a finite-size crossover

12 December 2026 · Private research · cubic-threefolds

**Decision.** Pursue one probability paper candidate first. The interesting question is when high moments of ordinary Gaussian sample skewness stop looking Gaussian, and what an observation selected in proportion to its contribution to such a moment looks like. The packet gives the leading rate. The calculation below predicts the location to within one moment index, the relative masses and a two-point limit for the statistic itself. Keep the algorithms private for the coordinated Ergodis release. No change to `skewness-k3`, `skewness-distribution` or `sunset-order`.

| Priority | Packet | Judgment and next test |
|---|---|---|
| 1 | §§2, 4 | Positive counting for centered moments plus a sharp transition. The returned referee supports the uniform asymptotics below. Audit high powers of divergent series, high moments of stretched-exponential sums and sparse random allocations. |
| 2 | §3 | Best software lead. Conditional sampling with a shared coefficient series adds a useful operation to `2026-12-11-fast-weighted-moments.md`. Benchmark a rational implementation against dense dynamic programming, including memory and exact draw costs. |
| 3 | §7 | Short mathematical improvement below to the digit representation. Test the two constructions against each other before building a service. |
| 4 | §§5–6 | Keep the six- and seven-sample Borel equations as a focused period question. The quadrature has a stronger error estimate below. Check arithmetic structure and integral models before inferring an elliptic interpretation. |
| Park | §8 | Learned attention, rare-event importance sampling, correlated activations and inference on planted graphs need their own evidence. No measured training gain, logarithmic efficiency proof or general network theorem. |

## 1. What the graph counts

Use divisor $n$ for both central moments and signed skewness $G_n=m_3/m_2^{3/2}$, $n\ge3$, and independent standard normal $Z_i$. Write $X_i=\sqrt n(Z_i-\bar Z)$, $C_n=n^{-1}\sum X_i^3=R^3G_n$, where $R^2=\sum_i(Z_i-\bar Z)^2$ is independent of $G_n$ and has the chi-square law on $n-1$ degrees of freedom. Define

\[
 b_m=\mathbb E C_n^{2m}/(2m)!,\qquad
 c_j=[z^j]\log\sum_{m\ge0} b_m z^m,\qquad
 d_j=(6j-1)!!/(2j)! .
\]

Here $D_{n,m}=\mathbb E R^{6m}=\prod_{i=0}^{3m-1}(n-1+2i)$, so $(2m)!b_m=D_{n,m}\mathbb E G_n^{2m}$. The logarithm is formal. For $z>0$ the expectation of $\cosh(\sqrt z\,C_n)$ diverges along a cone on which the cubic is positive.

Pair the distinguishable slots at $2m$ labelled cubic vertices. For each pairing the Wick sum with propagator $n\delta_{ab}-1$ and vertex weights $1/n$ counts nowhere-zero flows over the finite abelian group $\mathbb Z/n\mathbb Z$. Indeed, choosing the delta terms on an edge set $S$ gives the sign $(-1)^{|E|-|S|}$ times $n^{|S|-|V|+k(S)}$, with isolated vertices counted. This is exclusion of the zero labels. Choose labels outside a spanning forest freely and solve from its leaves to get the unrestricted count. Write $\phi_n(P)$ for the nowhere-zero count of a pairing $P$.

Graph statements use $\Pr(P)=\phi_n(P)/[(2m)!b_m]$. Uniform pairing only estimates coefficients. Sample statements use the density $|G_n|^{2m}/\mathbb E|G_n|^{2m}$ relative to the ordinary Gaussian law. The two spaces have no assumed coupling.

The logarithm restricts to connected pairings. A cubic loop forces a bridge and hence zero contribution. This is the centered positive interpretation, distinct from using the uncentered product series for computation. For unequal weights the component factors involve $\sum_i w_i^{1-r}$ at cycle rank $r$. Signed exclusion alone gives no graphwise positivity there.

For the two-vertex component there are six loopless pairings. For four vertices the connected loopless types are the complete graph and a four-cycle with opposite edges doubled. After division by $4!$ the respective multiplicities are $54,81$. Their flow counts are $(n-1)(n-2)(n-3)$ and $(n-1)(n-2)^2$. Thus

\[
 b_1=3(n-1)(n-2),\quad c_2=27(n-1)(n-2)(5n-12),
 \quad 0\le c_j\le n^{j+1}d_j.
\]

The total needs division by $(6m-1)!!$ if reported as an average. The polynomial can be evaluated at $n=1$ without defining a one-observation skewness.

## 2. Where both contributions survive

**Uniform expansion.** Throughout $c=m/\sqrt n$ denotes the actual ratio, including integer rounding. Put

\[
 R_{n,m}=m!b_m/b_1^m,\quad Q_{n,m}=\frac{\mathbb E G_n^{2m}}{(2m-1)!!(\mathbb E G_n^2)^m},
 \quad F_c(t)=t\log(18c^2t)-2t-(1-t)\log(1-t).
\]

The upper stationary point $t=t_+(c)>1/2$ solves $18c^2t(1-t)=1$ near the transition. Define $t_*$ by $-\log(1-t_*)=2t_*$ in $(1/2,1)$, and $c_*=[18t_*(1-t_*)]^{-1/2}$. The exponential rate alone does not determine the relative weights.

**Connected constant.** For $j\ge\delta m$ up to $m$ with fixed $\delta>0$ and $c$ in a compact positive range,

\[
 c_j=(e^{-1}+o(1))n^{j+1}d_j.
\]

In a uniform pairing on $N=2j$ cubic vertices the factorial moments of the number of loops are $(N)_{\underline r}3^r/\prod_{i=1}^r(3N-2i+1)\to1$ for fixed $r$. This gives a Poisson limit of mean one. Parallel edges are allowed. To discard disconnections and bridges, count nonempty proper subsets of size $1\le k\le N/2$ with $\ell=0,1$ crossing edges. With $(-1)!!=1$, their expected number is

\[
 \binom Nk\binom{3k}\ell\binom{3(N-k)}\ell\ell!
 \frac{(3k-\ell-1)!!(3(N-k)-\ell-1)!!}{(3N-1)!!}
\]

when $k\equiv\ell\bmod2$. Omit $k=1,\ell=1$, which occurs precisely at a vertex with a loop. For fixed $k$ the remaining terms are $O(N^{(\ell-k)/2})$, starting at $k=2,3$ respectively. Dividing consecutive admissible terms gives a ratio bounded by $C(k+2)/N$ for $k\le N/4$ (the binomial ratio is $O((N/k)^2)$ and the double factorial ratio $O((k/N)^3)$). Sum geometrically up to a sufficiently small constant fraction, then use Stirling, with log bound $-NH(k/N)/2+O(\log N)$ for binary entropy $H$. Under the uniform pairing law the probability of any remaining cut is $O(1/j)$. A loopless pairing with none of these cuts is connected and bridgeless. On such a graph a cycle through any edge makes its label uniform under unrestricted flows. Losing at most $3j/n$ by the union bound proves the estimate. Using the probability of a *simple* graph here would give the wrong constant.

**Small blocks.** If $C$ bounds $c$ from above, choose a fixed $0<\delta<1/(18 C^2)$ sufficiently small, then put $K=\lfloor\delta m\rfloor$. A component on $2j$ vertices is large if $j>K$. In the exponential formula let $S(q)$ be the all-small contribution normalized by $b_1^q/q!$ with $0\le q\le m$ remaining pairs of vertices. For multiplicities $r_j$, $2\le j\le K$, its terms are $(q)_{\underline s}\prod_{j=2}^K\frac{(c_j/b_1^j)^{r_j}}{r_j!}$ with $s=\sum_{j=2}^K jr_j\le q$. Then uniformly

\[
 S(q)=\exp(15 q^2/n)+o(1).
\]

Indeed the majorants $n^{j+1}d_j(m/b_1)^j$ have successive ratio $(mn/b_1)(54j+15/(2j+2))$ below a fixed number less than one for $3\le j\le\delta m$ with $\delta$ small. Their sum is $O(n^{-1/2})$, since the first term is that small. Exponentiating the majorants, the total from profiles with at least one $3\le j\le K$ is bounded by $e^{O(1)}(e^{O(n^{-1/2})}-1)=o(1)$. For $j=2$ replace $(q)_{\underline{2r}}$ by $q^{2r}$ for fixed $r$ with uniform absolute error $o(1)$ after scaling, then dominate by a bounded exponential series. The four-vertex count is tight when $c\to c_0\in(0,c_*)$, with Poisson limit of mean $15c_0^2$ by marking those blocks. Indeed $\sup_{[\delta,1]}F_{c_0}<0$ by strict monotonicity in $c$ and the maximum calculation below. No fixed upper bound holds with probability tending to one.

**One large block.** The exact contribution to $R_{n,m}$ from profiles with one large block is $L=\sum_{j=K+1}^m (m)_{\underline j}(c_j/b_1^j)S(m-j)$. For $u=j/m$ in a compact interior interval, Stirling gives

\[
 (m)_{\underline j} c_j/b_1^j
 =(1+o(1))\frac{n e^{-1}}{\sqrt{2\pi m u(1-u)}}\,e^{m F_c(u)}.
\]

Here $d_j\sim (54j/e)^j/\sqrt{2\pi j}$ and replacing $b_1$ by $3n^2$ costs $1+o(1)$. Two or more large blocks with fractions $u_i$ and sum $u$ lose $m(u\log u-\sum u_i\log u_i)$ in the exponent compared with a single block. Merging just two costs at least $2m\delta\log 2$. There are at most $1/\delta$ large parts, so the profile count and all extra powers of $n$ are polynomial in $m$. Stirling with $O(\log m)$ errors covers endpoints. At $c_*$, $F_c'(u)=\log(18c^2u(1-u))$ and $F_c(t)=-\log(1-t)-2t=0$ show that $t$ is the unique maximizer on $[\delta,1]$, with both endpoints strictly below. After fixing $\delta$, choose a sufficiently small fixed $\varepsilon>0$. For $|c-c_*|\le\varepsilon$ the gap off a small neighborhood of $t$ stays uniformly positive relative to $F_c(t)$ even when this value is negative. Thus profiles with several large components contribute $o(L)$ on both sides. Since $F_c''(t)=-(2t-1)/(t(1-t))$, lattice Laplace summation on the $\sqrt m$ scale gives uniformly in this range

\[
 L=(1+o(1))\frac{n\,\exp(-1+mF_c(t)+15c^2(1-t)^2)}{\sqrt{2t-1}},
 \qquad R_{n,m}=S(m)+L+o(L).
\]

For example, on $|j-mt|\le m^{1/2+1/10}$ the cubic Taylor error tends uniformly to zero, and the quadratic upper bound controls the rest of the neighborhood. Let $J$ be the largest component size in vertex pairs. Conditional on $J>K$, the large component is unique with probability tending to one and $(J-mt_+(c))/\sqrt m$ tends to a centered normal with limiting variance $t_*(1-t_*)/(2t_*-1)$ when $c\to c_*$. Centering instead at $mt_*$ works for bounded $h_n$ below but need not work throughout $c\to c_*$. Finally $Q_{n,m}/R_{n,m}=D_{n,1}^m/D_{n,m}=\exp(-9c^2+o(1))$ uniformly for $|c-c_*|\le\varepsilon$, by expanding $D_{n,m}=\prod_{i=0}^{3m-1}(n-1+2i)$.

**Location and weights.** For the fixed $\varepsilon$ above, the following relative estimate holds as $n\to\infty$ uniformly over all positive integers $m$ with $|m/\sqrt n-c_*|\le\varepsilon$. Write $\Phi_n(x)=xF_{x/\sqrt n}(t_+(x/\sqrt n))$. Combining the estimates for $S(m)$, $L$ and the radial ratio gives

\[
 Q_{n,m}=(1+o(1))e^{6c^2}\bigl(1+n\mathcal A(c)e^{\Phi_n(m)}\bigr),
 \qquad \mathcal A(c)=\frac{\exp(-1+15c^2((1-t)^2-1))}{\sqrt{2t-1}}.
\]

Set $h_n=m-c_*\sqrt n+\log n/(2t_*)$ and $A=\mathcal A(c_*)$. For $t_x=t_+(x/\sqrt n)$, stationarity gives $\Phi_n'(x)=-\log(1-t_x)$ and implicit differentiation gives $x\Phi_n''(x)=2t_x/(2t_x-1)$. Thus the slope at $c_*\sqrt n$ is $2t_*$ and the second derivative is $O(1/\sqrt n)$ nearby. For bounded $h_n$ this yields

\[
 Q_{n,m}=e^{6c_*^2}\left(1+A e^{2t_*h_n}+o(1)\right).
\]

Along $h_n\to h$ the probability of a macroscopic component tends to $w=A e^{2t_* h}/(1+A e^{2t_*h})$. Equal mass is centered at $h=-\log A/(2t_*)$ in the continuous interpolation. Every fixed $h$ occurs subsequentially because $c_*\sqrt n-\log n/(2t_*)$ eventually increases to infinity in vanishing steps. Take its first crossing of each large integer minus $h$. Integer phases matter. For $m=c_*\sqrt n+O(1)$ the unexpanded two-term formula gives probability tending to one.

**Statistical consequence.** Sample from the original law reweighted by $|G_n|^{2m}/\mathbb E |G_n|^{2m}$. Then $Y=\sqrt n\,G_n^2$ tends along the same subsequences to

\[
 (1-w)\delta_{12c_*}+w\delta_{12c_* /(1-t_*)}.
\]

Indeed the $k$th tilted moment equals $(\sqrt n\,\mathbb E G_n^2)^k\prod_{i=1}^k(2m+2i-1)\,Q_{n,m+k}/Q_{n,m}$. Use $\mathbb E G_n^2=6(n-2)/((n+1)(n+3))$ and $e^{2t_*}=1/(1-t_*)$. Bounded shifts remain in the window. This gives all fixed moments of the stated compactly supported law. For its atoms $a<b$, the expectation of $(Y-a)^2(Y-b)^2$ tends to zero. The second moment ensures uniform integrability of $Y$, so the limiting mean determines the two weights. There is no assumed coupling of samples to graphs.

The ordinary probability tail in §4.4 is a different experiment. Substituting $H_3(Z)=Z^3-3Z$ in the independent-sum transition theorem gives cost $\inf_{0\le v\le x}((x-v)^2/12+v^{2/3}/2)$ after the packet's concentration sandwich. Its threshold $2^{7/4}$ concerns $n^{1/4}G_n$, without reweighting.

## 3. Private algorithms and checks

**Acceptance in §3.5.** Put $F(z)=\sum_j\mathbb E[H_3(Z)^{2j}]z^j/(2j)!$. Under the packet's occupancy proposal a loopless pairing with $k$ components has weight $n^k$. Giving it a uniform unrestricted flow cancels that weight since there are $n^{m+k}$ choices. Its final acceptance probability is exactly

\[
 \frac{b_m}{b_m^0},\qquad b_m^0=n^m[z^m]F(z)^n.
\]

The connected coefficients for $b^0$ count connected loopless pairings with unrestricted labels. They have $b_1^0=3n^2$, $c_2^0=135n^3$, the same majorant, and the same macroscopic equivalent by the cut count. Hence both normalized sums have the same leading equivalent and $(b_1/b_1^0)^m\to1$. Below the transition keep only the small term, above it only the saddle term, and near it retain both. For $m=o(\sqrt n)$ the full majorant for $j\ge2$ sums to $o(1)$. By subsequences this gives acceptance tending to one throughout $m=O(\sqrt n)$, including the window. Equivalently $\mathbb E C_n^{2m}\sim n^m\mathbb E(\sum_i H_3(Z_i))^{2m}$ in that range. This last comparison is a useful check against possible independent-sum precedents.

**Prefix and adaptive sampling.** Require $Z_M>0$ and nonnegative coefficients. At each level the sampled subtree totals sum to $M$ and the disjoint subtree input lengths sum to at most $n$. Thus the packet's prefix cost adds to soft-linear arithmetic given fast common-series prefixes. Equal arguments permit splitting by powers of $F$ and skipping empty branches. Count rational comparison, bit growth and random bits separately.

For the loopless prefix let $M_{k,r}=\mathbb E Z^r H_3(Z)^k$. Gaussian integration by parts and $Z^3=H_3+3Z$ give

\[
 M_{k,1}=3k(M_{k-1,2}-M_{k-1,0}),\quad
 M_{k,2}=(1+3k)M_{k,0}+6k M_{k-1,1},\quad
 M_{k+1,0}=(3k-1)M_{k,1}+6k M_{k-1,2}.
\]

Start with $(1,0,1)$ at $k=0$, omitting terms with zero multiplier. This provides the needed prefix in linear arithmetic.

**Smaller linear digit representation than §7.2.** The section-operator derivation checks under the stated Dwork hypotheses. Use $M=p-1$ for the field prefix of $p$ entries. There is a shorter route under the full constant-term hypothesis of Mellit–Vlasenko. Their Lemma 1 decomposes the coefficient at an integer into products of block weights over compositions of its base-$p$ expansion. A block of length $l$ has weight divisible by $p^{l-1}$, so modulo $p^r$ keep only lengths $1,\ldots,r$. Read least-significant digit first. A zero digit alone has weight one. A longer block ending with zero has weight zero because it is not canonical. The weights up to length $r$ can be recovered from the coefficient prefix by subtracting all proper first-block contributions in order of increasing length.

For a block of length $l$ store its first $a=\lfloor(l-1)/2\rfloor$ digits, use one transition on the middle digit with weight for the whole block, then verify the guessed remaining $b=l-1-a$ digits. Use one boundary coordinate, a shared prefix tree and a separate shared tree for unmatched suffixes. Empty prefix or suffix means the boundary. Prefix growth and suffix verification have unit weights. Allow a weighted transition only for the prescribed $(a,b)$ of a length $l\le r$. Sum over paths from boundary to boundary. Each valid decomposition contributes exactly once, as the input forces every guessed suffix. This gives at most

\[
 1+\sum_{i=1}^{\lfloor(r-1)/2\rfloor}p^i+
 \sum_{i=1}^{\lfloor r/2\rfloor}p^i
\]

ring coordinates instead of $p^{2r-2}$. This counts linear dimension. The middle transitions can still store order $p^r$ entries. It does not imply a corresponding wall-time gain. For example modulo $p^2$ a single coordinate plus $p$ pending digits suffices. Check minimality separately. Retain the packet's Cartier version when only the ratio congruence is available.

**Borel quadrature.** Section 5.4 supplies positivity for the underlying Stieltjes measure. The Euler operator acts afterwards. Its exact-arithmetic error bound can be sharpened by changing the approximation polynomial. In the packet's notation let $x=2Y/K_n-1$, $z=su e^h K_n$, $|h|\le\delta<\pi/2$, $v=\sqrt{1+z}$ on the principal branch and $q=(v-1)/(v+1)$. The resolvent is

\[
 \frac1{1+z(1+x)/2}=\frac1v\left(1+2\sum_{j\ge1}(-q)^j T_j(x)\right)
\]

by the Poisson kernel. With $\gamma=\cos(\delta/2)$, $|v|\ge1$ and $1-|q|^2=4\Re v/|v+1|^2\ge\gamma/|v|$. Matching through degree $2r-1$ bounds the difference by $4|q|^{2r}/(|v|(1-|q|))$. The same Cauchy estimate for the Euler polynomial and tail bound as in §5.4 now give

\[
 |\Psi_n(s)-\Psi_{n,r}(s)|
 \le C_P\left(\frac8\gamma\exp\left[-\frac{\gamma r}{\sqrt{1+e^\delta s U K_n}}\right]+2e^{-U}\right).
\]

Taking $U=r^{2/3}$ gives an exponential bound in $r^{2/3}$ at fixed parameters. Numerical certification still requires enclosures of the input, nodes, weights and final integral. No measured speed claim.

**Small samples.** At five observations the packet gives a useful positive sum and a Laurent realization of the known A274665. The existing `2026-12-11-moment-order-and-five.md` already handles the associated recurrence after normalization. At six and seven the claimed second-order operators concern $\sum_m b_m z^m/m!$. The order is distinct from recurrence width and from the density equation. The fixed-size logarithmic divergence excludes first order over rational functions if the displayed operators are independently derived. Gate on deriving them from the public rows and analyzing their local systems. Matching singular points or Airy parameters alone cannot identify the systems.

## 4. Mystery ledger · ej + tt

- **Settled at hand-derivation level.** The logarithmic displacement comes from the extra factor $n$ per large connected component. The factor $e^{-1}$ counts avoidance of loops. Adjacent moment ratios expose the two competing scales without any graph-to-sample coupling. Sol independently checked the cubic saddle constants and ratios given the candidate derivation. This was targeted review.
- **Cheap generalization for review.** For a fixed odd degree $d\ge5$ in §4.6 the cut bound has exponent $(\ell-(d-2)k)/2$ at fixed $k$, even for the singleton one-edge cut. Loops no longer force bridges, so the macroscopic constant should be one. With the packet's $a_d,K_d$, use $c=m/n^{1/(d-1)}$ and $F(t)=t\log(K_dc^{d-1}t^{d-2})-(d-1)t-(1-t)\log(1-t)$. Stirling leaves the same $1/\sqrt{2\pi j}$, small blocks vanish since $m^2/n\to0$, and $-t(1-t)F''(t)=(d-1)t-(d-2)$. This predicts the large term $n e^{mF(t)}/\sqrt{(d-1)t-(d-2)}$ against a background of one. Test the shift $-\log n/((d-1)t_*)$ in a separate uniform proof. Do not extrapolate to mixtures or correlated samples.
- **Still open.** Can sharp independent-sum asymptotics already give the whole statistical result via the Hermite comparison? Can the biased large atom be identified with one large observation conditionally? Is there a structural reason for the small Borel orders? Next work should attack the first question before a publication decision.

## 5. Evidence and attribution

Input `~/Downloads/flajolet_research_packet.zip`, SHA-256 `b6a56e94e70ea61b27ee1badee2be81ddc3074dcf874b27b2542634005123800`. Canonical `research_report.md` §§1–9, with targeted checks on §§2–7. The archive's logs are supplied evidence only. No execution of the incoming scripts, numerical certificate or paper-facing computational result. Sol and Terra carried out scoped hand checks. The refinements here are research candidates, without a cold referee read or a priority verdict.

Positive comparisons only, 12 December 2026. Partial reads via shared-cache PDF text, with locations in the cached extracts. Interpretations for skewness and the algorithmic improvements above are ours.

- [Lerner, Kuptsov and Mukhamedjanova](https://arxiv.org/abs/1609.01120), partial, `arXiv:1609.01120` v1, SHA-256 `2c5e9cfc285a43297c8d507e03a61fcd0ea0f5ee3d0a521665dc451307edb492`. Lines 249–275, 302–360, 421–465, Gaussian pairing discussion and Lemma 1. Summing their finite-field character identity over nonzero edge labels produces the same propagator. Treat the general graph-to-flow mechanism as prior machinery.
- [Brosset, Klein, Lagnoux and Petit](https://arxiv.org/abs/2007.08164), partial, `arXiv:2007.08164` v2, SHA-256 `a5dcdad32dad8d53632fd58b44e8146916a59849e2766cb77975a41df8491a80`. Lines 49–74 and 155–190, assumptions and Theorem 3. Use $\epsilon=1/3$, $q=1/2$, $\sigma^2=6$. The transfer to the sample ratio is in the packet.
- [Smith](https://arxiv.org/abs/2503.19581), partial, `arXiv:2503.19581` v2, SHA-256 `025d81093a629fd212342cf3c386dd909adbbc38cab998118f13c7aac0059347`. Lines 1–29 and 1348–1412, abstract and discussion around (54)–(57). Compares two contributions to the density of an independent sum and estimates a transition width. The effect of integrating these approximations against growing powers is a specific overlap question.
- [Mellit and Vlasenko](https://arxiv.org/abs/1306.5811), partial, `arXiv:1306.5811` v1, SHA-256 `dfc0f889e9d912f79a28eba4c56730b0688b7ecb876f873ef829cd5006a029d3`. Lines 15–65, 96–134, Theorem 1 and Lemma 1 statements. The latter already supplies the block expansion and divisibility.
- [OEIS A274665](https://oeis.org/A274665), partial, live web entry, definition, initial terms, comments, links and first formula. Confirms existing diagonal and differential equation. No inference here about which statistical identification appeared first.

Discovery searches, web search tool, same date. Counts are parsed result entries before deduplication, not counts of papers read. Looked at leading title/URL previews for direct graph identities, high-moment or condensation estimates, and the packet's named dependencies. No citation closure or negative conclusion.

| Entries | Query |
|---:|---|
| 18 | "condensation" "factorial" weights allocations superexponential random partitions critical window square root n component Gibbs 2026 |
| 24 | Gaussian sample skewness moments high moments asymptotic large deviations skewness phase transition semiexponential Hermite cubic cumulants flow polynomial |
| 14 | "A274665" moments sequence elliptic S5 Apéry constant term |
| 21 | "moments" transition random allocations factorial weight giant component factorially divergent power series high powers saddle point phase transition asymptotics |
| 18 | "high moments" "sums" independent heavy tailed variables Weibull asymptotic moments phase transition pairings |
| 18 | "0.796812" condensation partitions factorial weights random combinatorics threshold asymptotics |
| 18 | large powers divergent series coefficients factorial weights asymptotics phase transition random allocations "condensation" sublinear |
| 28 | normal sample skewness Wick pairing nowhere zero flows flow polynomial phi cubed Feynman diagrams cubic graph Potts model |
| 18 | Brosset semiexponential transition deviations arxiv Weibull |
| 21 | Mellit Vlasenko Dwork congruences Laurent polynomials arxiv indecomposable digit words |
| 17 | "factorial" "super-exponential" condensation zero range process sublinear density critical particles weights k! |
| 18 | factorial weights superexponential random allocations sparse "condensation" high powers of divergent power series square root asymptotic random graphs |
| 18 | "condensation" tails "critical" high moments gaussian cubic random variable semiexponential moments transition Nagaev 2026 arxiv |
| 19 | "flow polynomials as feynman amplitudes" Kuptsov Lerner Fourier |
| 19 | "Subleading-order theory" "condensation" stretched exponential arxiv |
| 18 | "condensation" "high moments" sums gaussian high moments diagrams Weibull high-moment phase transition independent gaussian polynomials -quantum |
