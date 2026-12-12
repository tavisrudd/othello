# C1445 · Finite experiments for tied attention

12 December 2026. Private extension of `2026-12-12-tied-attention-recovery.md`. The statistical, smooth-multiset and projection precedents are recorded in `2026-12-12-attention-priority.md`. For the incidence idea also compare Amir et al. [6] there, Theorem 3.4, partial reading of the statement in the same cached arXiv:2306.06529v2. That finite witness principle motivates the count. Here it is essential to separate limiting normalized differences as well as actual pairs. No priority verdict for these extensions.

## The experiment and conclusions

A probability $\mu$ on a compact key ball in $\mathbb R^d$ has at most $n$ atoms. Write
\[
 Z_\mu(q)=\int e^{q\cdot x}d\mu(x),\qquad A_\mu=\nabla\log Z_\mu.
\]
Each query returns this vector. In model E take exactly $n$ slots of equal mass, repetitions allowed. In model W take arbitrary positive weights, retaining only the measure after merging repeated locations. Set $m=n$ in E and $m=2n-1$ in W. Write $\Delta_m$ for the Euclidean discrepancy of all raw moments of degrees 1 through $m$.

Call a finite query list good when there are constants depending on the fixed list and key ball, but independent of the pair, such that
\[
 c\Delta_m(\mu,\nu)\le\max_j|A_\mu(q_j)-A_\nu(q_j)|
 \le C\Delta_m(\mu,\nu),\qquad c>0.
 \tag{1}
\]
The upper bound holds uniformly on any bounded query region.

- **One dimension.** In W every $2n-1$ distinct queries are good. In E there exist good lists of $n$ queries. These numbers are minimal for a fixed design on a key interval with interior. For a quick example, two equal slots $c\pm a$, $a\ge0$, give $c+a\tanh(aq)$. Query zero for the center and any positive location for the split. With free weights a third scalar observation is necessary.
- **Any dimension.** Put $P=nd$ in E, $P=n(d+1)-1$ in W. Almost every list of $2P-d+1$ queries from any open ball is good. A constructive alternative uses the simplex grid of $\binom{d+m-1}{d}$ queries at sufficiently small scale about zero.
- **Sharp statistical consequence.** Repeat a good design approximately evenly for $M$ observations with independent fixed nondegenerate isotropic Gaussian noise. In E near a reference with largest multiplicity $k$, minimum worst expected matching error has order $M^{-1/(2k)}$. In W in a sufficiently small fixed $W_1$ ball about a reference with $s$ distinct positive atoms, minimum worst expected $W_1$ error has order $M^{-1/(4(n-s)+2)}$. Here $W_1$ is minimum mean Euclidean transport distance. Assume interior reference keys. A fit over the whole model attains the local bounds without knowing the reference. Neither lower bound can be improved by adaptive queries confined to a fixed bounded region.

For three slots at one point the exponents are $1/6$ with equal weights and $1/10$ with free weights. With free weights one cannot demand recovery of individual nearly weightless locations. The loss belongs to the measure.

## 1. A compact family of normalized differences

The indicated moments separate each model. In E use Newton identities for projections and a line separating the finite union. In W a signed difference on at most $2n$ locations integrates every polynomial of degree through $2n-1$ to zero if the moments agree. On a separating line use Lagrange interpolation.

For unequal measures let $\Delta=\Delta_m$, $u$ the unit direction of the moment difference, $H=(Z_\mu-Z_\nu)/\Delta$, and $D=Z_\mu+Z_\nu$. Include atom locations and weights of both lists (padded by zero weights in W), $\Delta$ and $u$ in a compact closure of these tuples. This is a semialgebraic closure. On it $H$ extends analytically in $q$ and locally analytically in the enlarged parameters, including at $\Delta=0$.

In W, let $p_j(q)$ be the normalized difference of projected powers of degree $j$, with $p_0=0$. The entries of $u$ give $p_1,\ldots,p_{2n-1}$ by multinomial expansion. Extend by the recurrence with characteristic polynomial
\[
 \prod_{i=1}^n(t-q\cdot x_i)(t-q\cdot y_i)
\]
using the two location lists. The normalized exponential difference is $\sum_{j\ge0}p_j(q)/j!$, a coordinate of a companion matrix exponential applied to the initial vector. The formula extends over collisions and zero weights. Each $p_j$ is homogeneous of degree $j$ in $q$.

In E form the characteristic polynomial for each individual list from its first $n$ projected power sums by Newton identities, multiplying the moments by $n$. If $C$ is the companion matrix then $Z=n^{-1}\operatorname{tr}\exp C$. As a function $\Phi$ of the multivariate moment coordinates and $q$ this extends analytically off the moment image. The difference quotient extends via
\[
 H=\int_0^1 D_{\rm mom}\Phi(\operatorname{mom}(\nu)+t\Delta u,q)[u]\,dt .
\]
For both models, the first nonzero Taylor term of $H$ has degree between 1 and $m$ because its coefficients through $m$ are the prescribed normalized moment differences divided by multi-index factorials. In particular $H(0)=0$. Now on the closure
\[
 F(q)=\frac{A_\mu(q)-A_\nu(q)}{\Delta}
 =\frac{D^2}{2Z_\mu Z_\nu}\nabla(H/D)
 \tag{2}
\]
where the right side defines the extension. Its first nonzero term has degree at most $m-1$, since $D(0)=2$. No member vanishes on an open ball. Compactness gives the uniform upper bound in (1). For the lower bound it suffices to miss the simultaneous zeros of every member of this compact family.

## 2. Finite designs

**Grid.** Use $q=\epsilon\alpha$ for $\alpha\in\mathbb N^d$, $|\alpha|\le m-1$, with nonnegative indices. The unscaled grid is unisolvent for total degree at most $m-1$ by the triangular evaluation matrix of products of binomial polynomials. The Taylor coefficient vector through that degree has norm uniformly bounded below by compactness. After scaling by $\epsilon\le1$ this remains at least a constant times $\epsilon^{m-1}$, while the remainder on the grid is uniformly $O(\epsilon^m)$. This proves the assertion for all sufficiently small positive scales. In particular it gives $n$ probes in dimension one for E.

**Generic.** Translating both measures by the same vector preserves their response difference and changes moment differences by an invertible triangular matrix with bounded inverse for bounded translations. Translate the first location of the first list to zero, allowing the doubled key ball. Now the parameter pair has dimension at most $2P-d$. Adjoining $\Delta,u$ on the locus of distinct measures is a semialgebraic graph and taking closure does not increase that dimension. Use the standard smooth stratification and dimension properties for semialgebraic sets.

For clarity, on each smooth parameter stratum consider the incidences $F(q_j)=0$ for all $N$ queries. At a zero choose a scalar component and a partial derivative in $q_j$ of least order which is nonzero there. It has positive order and exists by analyticity and (2). Decreasing its multi-index by one appropriate coordinate gives a vanishing derivative with nonzero partial in that coordinate. For each fixed choice of these witnesses, the incidences satisfying those choices lie locally in a smooth set of codimension $N$ by the implicit function theorem, since the $N$ query blocks are independent. Countably many charts and choices suffice. The projection to the tuple of queries has Lebesgue measure zero for $N>2P-d$ by dimension. Outside it compactness yields (1). This is a sufficiency count, with no claim of a sharp general multivariate design size.

**One-dimensional W, arbitrary distinct sites.** For any tuple in the closure, $H$ belongs to the real solution space $\mathcal E$ of the constant-coefficient equation with characteristic roots the $2n$ listed locations counted with multiplicity. Indeed $H^{(j)}(0)=p_j(1)$ obeys that recurrence. A root $a$ of multiplicity $l$ contributes $e^{aq},q e^{aq},\ldots,q^{l-1}e^{aq}$. The denominator $D$ is a positive combination of some pure exponentials in this space.

Here is the zero count, including a limiting tuple. Start a basis with $D$. Reserve a root $b$ of positive coefficient in $D$. Append the blocks for roots less than $b$ in increasing root order, then those greater than $b$ in decreasing order, within each block using increasing powers starting at zero. Finish with $q e^{bq},\ldots,q^{l_b-1}e^{bq}$.

Every leading Wronskian is nonzero on the real line. Before the last block, expand the first column in pure exponentials. Terms at roots already represented, including a partially filled block, vanish by repetition. For each remaining root $a$ the determinant is a nonzero exponential times the confluent Vandermonde determinant. Its sign is the same for all those $a$ because they lie between the two groups already removed. More explicitly, the only sign dependence on $a$ is the product of $(c-a)$ over appended columns at roots $c$, counted with their multiplicities. The reserved coefficient is positive. In the final block only the term at $b$ survives, giving another confluent Vandermonde. This determinant formula follows directly by differentiating the exponential columns in their root parameter and coalescing distinct roots.

Divide the basis by $D$ and differentiate the columns after the first. Their leading Wronskians of length $j$ equal the old length-$(j+1)$ Wronskians divided by $D^{j+1}$, by the product rule and expansion along the constant column. A system of $l$ functions with all leading Wronskians nonvanishing admits at most $l-1$ distinct zeros for each nonzero combination. Divide by its first function and use Rolle induction with exactly this Wronskian identity. Thus $(H/D)'$ has at most $2n-2$ zeros, since it is nonzero by (2). Any $2n-1$ distinct queries suffice simultaneously over the closure. The lower counts in dimension one follow from invariance of dimension on the open set of ordered distinct locations and, in W, independent weights.

## 3. Matching the noise exponents

**E.** Work in a small neighborhood with fixed counts around the reference clusters. Choose one unit direction preserving all pairwise distances among both supports and the reference centers up to a fixed lower factor depending only on $n,d$, by excluding thin equatorial bands. In projection, the coefficients of the full monic root polynomial differ by $O(\Delta)$ by Newton identities. At every root of a polynomial on the coefficient segment, the first polynomial is $O(\Delta)$ since the roots are bounded. For sufficiently small $\Delta$ this root lies close to one cluster by the product formula. Other clusters stay uniformly distant, so its distance to a first root of that cluster is $O(\Delta^{1/n_j})$. Counts within connected components of the corresponding root disks are preserved along the segment. Pair within components and lift using the chosen direction. Larger discrepancies are harmless by compactness. This gives the upper modulus $C\Delta^{1/k}$ for matching, and the stronger separate exponents within each cluster.

**W.** Put $r=2(n-s)+1$. Choose a direction as above. Use small fixed disjoint balls around the reference centers with uniformly separated projected intervals. Every nearby probability must have positive mass in each ball, since moving an entire reference mass out costs at least that mass times the radius. In any sufficiently short projected interval, at least $s-1$ occupied locations of each law must be outside. Therefore any string of $r+2$ distinct projected union nodes has span bounded below by a uniform positive constant. For $s=1$ this size exceeds the union size.

Rescale to an interval of length at most one. Across a consecutive gap $g$ interpolate the indicator of the left part on the distinct union nodes by its Newton polynomial of degree at most $2n-1$. Its coefficients are $O(g^{-r})$. Indeed a positive-order divided difference on a string confined to one side is zero. For crossing strings each recursion divides by at least $g$, and at orders above $r$ the span is bounded below independently of $g$. The Newton basis has bounded monomial coefficients. Thus the absolute cumulative mass difference across the gap is at most $\min(1,C\Delta g^{-r})$. In one dimension the cost of monotone transport is the sum of these differences times gap length. Each term is $O(\Delta^{1/r})$ by splitting at $g=\Delta^{1/r}$. Lift the coupling to the original supports by the chosen projection. This proves the upper modulus even for atoms far from all centers with vanishingly small masses.

**Noise.** At each fixed site take the empirical mean. Minimize maximum discrepancy from these means over the entire compact model. The true response is feasible at the maximum noise norm, of expectation $O(M^{-1/2})$ for fixed design. By (1), the expected moment error is of that order. Use the local moduli on a slightly larger neighborhood and Jensen's inequality. The probability of leaving the larger neighborhood is $O(M^{-1/2})$ by compactness, moment injectivity and Markov's inequality. No test optimization over a continuum of queries is required. Global parameter fitting can still be expensive.

**Lower pairs.** In E split one largest cluster at scale $\delta$ by two distinct real simple root lists agreeing through power $k-1$, as in the earlier recovery note. For $k=1$ move a simple atom. In W split a cluster of mass $w$ at $c$ using the even versus odd sites $c+j\delta v$, $0\le j\le r$, along a unit direction. Give each selected site mass $w\binom rj/2^{r-1}$. Each alternative has $n-s+1$ sites there. Their transport distance is $w\delta$ by the alternating partial binomial sums or projection along $v$ and the adjacent-site coupling. The partition difference is
\[
 w\,2^{1-r}e^{q\cdot c}(1-e^{\delta q\cdot v})^r.
\]
In either model the answer discrepancy is uniformly $O(\delta^l)$ on bounded queries for $l=k$ or $r$, by moment matching and (1)'s uniform upper bound. Even an adaptive protocol has total KL divergence $O(M\delta^{2l})$ by conditioning on the common history in the chain rule, with query choices governed by the same policy. Take $\delta$ a small constant times $M^{-1/(2l)}$ and apply two-point testing. This includes randomized policies. Unbounded query growth is outside the assertion.

## Mystery ledger · ej + tt + Feynman

- Finite measurements suffice because normalized differences still have a nonzero low-degree jet after a collision. Raw injectivity alone does not give this.
- The parameter count is exact in dimension one. In W even the spacing condition disappears for uniqueness and the exponent. The constants can still deteriorate severely as probes approach each other.
- A concrete experiment distinguishes moving keys from moving weights. In one dimension the even and odd binomial alternatives agree through degree $2n-2$ at a single cluster. Their responses can differ at order $2n-1$, even with a continuum of bounded queries. This is a statistical limit, not a runtime estimate.
- Open here are sharp multivariate query counts, efficient estimators with useful constants, growing query ranges and a priority comparison of the weighted and confluent zero-count statements. No claim about recovering untied values is intended.
