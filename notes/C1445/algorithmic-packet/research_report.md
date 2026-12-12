---
title: "Collective observables: exact complexity, singularities and certified algorithms"
subtitle: "Research packet II — follow-up to the ed9d71a handoff"
date: "12 December 2026"
geometry: margin=26mm
fontsize: 11pt
toc-depth: 1
colorlinks: true
linkcolor: blue!50!black
urlcolor: blue!60!black
---

# Executive summary

This packet consolidates the discussion **after** `skewness_agent_handoff_ed9d71a.md`. That earlier handoff already covers the integral K3 comparison, CM isogenies, bad-prime congruence images, information geometry, singular learning, quantum confinement, Witten-Laplacian reduction and Strogatz directions. Those are dependencies and companion projects, not repeated here. The new focus is algorithms, complexity theory and differential modules. The publication assessment and suggested venues from the intervening discussion are included at the end.

The principal new candidate results concern weighted phasors, planar walks and their bipartite tight-binding realization. Write the distinct positive weights as $a_j$ with multiplicities $n_j$, put $n=\sum_j n_j$, and define

$$
\begin{aligned}
\mathcal D&=\prod_j(n_j+1),\\
\lambda_{\mathbf k}&=\sum_j(n_j-2k_j)a_j,\qquad 0\le k_j\le n_j,\\
q_\lambda&=\#\{\mathbf k:\lambda_{\mathbf k}=\lambda\}.
\end{aligned}
$$

The proposed exact structural classification is

$$
\boxed{\begin{aligned}
\operatorname{ord}_{\min}\!\left(\prod_jJ_0(a_jt)^{n_j}\right)&=\mathcal D,\\
r_{\min}(\mathbb E[H^m])&=(\mathcal D-q_0)/2,\\
\operatorname{mult}_{-1}(M_\lambda)&=q_\lambda\quad(n\text{ odd}).
\end{aligned}}
$$

Here $H=|\sum_i w_i e^{i\theta_i}|^2$, the recurrence width counts shifts rather than coefficient degree, and $M_\lambda$ is local monodromy of the minimal scalar equation of the Cauchy transform of $\sum_i w_i\cos\theta_i$. These three formulas require the differential-Galois independence argument in §2 and, for the third, the scalar Fourier–Laplace argument in §5. They are proof candidates, not independently refereed results.

The central complexity separation is that exact moments, gradients and finite-time quantum amplitudes can be computed efficiently even though the minimal recurrence may have exponential width, its width may be #P-hard to compute, and extracting local singularity or monodromy data may be NP-hard or #P-hard.

| Result or task | Status in this packet |
|---|---|
| Fixed-target singularity hardness near equal weights | Explicit polynomial reduction and Morse calculation |
| Leading singularity cancellation | Exact phase polynomial; example checked |
| Bessel non-cancellation and finite cancellation bound | Proof candidate via irreducibility |
| All-weight minimal phasor recurrence width | Matching upper/lower proof candidates |
| Skewness cancellation decision | Algorithm using a computable annihilator; efficiency open |
| Certified clustered and atomic surrogates | Error bounds and optimization algorithm |
| Exact moments and gradients | Modular bit bound; exact small tests |
| Hardness of width and local monodromy | Corrected reductions; conditional on structural theorems |

**Verification status.** The attached standard-library Python script was run for this packet. It checks 64 small input instances across three exact subset-sum reductions, seven parity-rank examples, the explicit leading-order cancellation, and 24 modular moment comparisons. These are checks of finite algebra, not proofs of the general differential-Galois or Fourier–Laplace assertions. Neither priority nor every proof has been independently audited. The private weighted-skewness manuscript and fast inverse-factorial implementation have not been inspected. Keep the distinction between proven public skewness results, user-reported private results, and the new proposals herein.

# 1. Hardness of exact density singularities

## 1.1 Setup and complexity model

Normalize positive weights $w_i$ by $\sum w_i=1$. For weighted skewness use the residual sphere

$$
M_w=\{x\in\mathbb R^n:\|x\|=1,\ \langle x,\sqrt w\rangle=0\},\qquad T_w(x)=\sum_i x_i^3/\sqrt{w_i}.
$$

The sphere carries uniform surface probability. This is the Gaussian model in which the residual coordinates are isotropic after whitening; it is not an assertion about arbitrary weighting of iid unwhitened Gaussian observations.

For independent uniform phases let

$$X_w=\sum_i w_i\cos\theta_i,\qquad H_w=\left|\sum_iw_i e^{i\theta_i}\right|^2.$$

A bipartite Bloch Hamiltonian

$$\mathsf H_w(k)=\begin{pmatrix}0&\sum_iw_i e^{ik_i}\\\sum_iw_i e^{-ik_i}&0\end{pmatrix}$$

has bands $\pm\sqrt{H_w}$. With independent torus phases (or relative phases modulo rotation), its local even spectral moments are $\mathbb E[H_w^m]$. Only selected local spectral observables are considered, not general quantum simulation.

The inputs to hardness problems are binary-encoded positive rationals. A density singularity here means failure of $C^\infty$ regularity in an open neighbourhood of the specified value. Distinguish exact detection from numerical approximation and the number of critical configurations from the number of distinct singular values. All hardness is ordinary binary-encoded hardness, not strong NP-hardness.

## 1.2 Critical geometry and stationary phase

For a nonempty proper subset $S$ let $p=\sum_{i\in S}w_i$, $k=|S|$. Stationary points of $T_w$ have two levels of $x_i/\sqrt{w_i}$, respectively $\sqrt{(1-p)/p}$ and $-\sqrt{p/(1-p)}$. The critical value and tangent Hessian are

$$
 t_S=\frac{1-2p}{\sqrt{p(1-p)}},\qquad
 \operatorname{spec} \operatorname{Hess} T_w=
 \left\{\frac{3}{\sqrt{p(1-p)}}^{[k-1]},\;-\frac{3}{\sqrt{p(1-p)}}^{[n-k-1]}\right\}.
$$

To obtain this, the multiplier equation is $3x_i^2/\sqrt{w_i}=3T_w x_i+3\sqrt{w_i}$. The tangent space splits into the two cluster-internal weighted zero-sum spaces, giving the indicated scalar Hessians. In particular, all the critical points are Morse on $M_w$.

For $H_w$ at nonzero critical value, the phases lie in two antipodal clusters. Orient the sum positively and set $v_i=\sigma_i w_i$, $s=\sum_i v_i=1-2p>0$, with $S$ the negative cluster. Then $h_S=s^2$. The Hessian in phase coordinates is

$$2(vv^\top-s\operatorname{diag}v).$$

It has exactly one null direction, common rotation; on the quotient its inertia is $(k,n-k-1)$. In the chart fixing the last phase, its determinant has absolute value $(2s)^{n-1}\prod_i w_i/s$. Thus the magnitude of the leading contribution is independent of which subset at a given $s$ is selected, while the stationary-phase factor depends on cardinality through $i^k$. For skewness the analogous phase is $\exp(i\pi(2k-n)/4)$, with equal magnitude at fixed $p$. These calculations explain why cancellations are possible when equal subset sums have different cardinalities.

## 1.3 A parsimonious fixed-target reduction

Start from positive integers $u_1,\ldots,u_m$, target $T\in[0,A]$, $A=\sum_i u_i$. Choose $L>A$, and form the $2m$ entries

$$ b_{i,0}=L3^i,\quad b_{i,1}=L3^i+u_i,\quad T'=L\sum_i3^i+T.$$

A subset sums to $T'$ exactly when it chooses one member of each pair and the selected $u_i$ sum to $T$. Indeed the low digits total less than $L$, and the remaining base-three digits are 0, 1 or 2, with no carries. This construction preserves the exact count of solutions, including repeated original $u_i$ treated as distinct indices.

Append $c=4T'-\sum b_{i,j}$ and $2m-1$ zeros, so there are $4m$ entries totaling $4T'$. Since $c>T'$, it cannot participate in a subset of residual weight $T'$. Add an integer $B>4T'$ to every entry, then divide by $4mB+4T'$ to form the weights. A subset of weight $1/4$ must have cardinality $m$ (the residual totals are smaller than $B$) and residual sum $T'$. It therefore consists of exactly one member of every tagged pair. This gives a bijection with the original solutions. The weights are strictly positive, and

$$\max_i|4mw_i-1|\leq 4T'/B.$$

Choose $B$ large enough to make the relative perturbation as small as prescribed, with polynomial bit length whenever the precision request has polynomial length.

Every critical point at the target has the same cardinality and Hessian signature. The leading stationary-phase contributions therefore cannot cancel. Away from the finite critical set the pushforward density is smooth by the submersion theorem. Hence

$$\boxed{\begin{aligned}
f_{T_w}\text{ singular at }2/\sqrt3&\iff\text{SUBSET SUM is yes},\\
f_{H_w}\text{ singular at }1/4&\iff\text{SUBSET SUM is yes}.
\end{aligned}}$$

This proves NP-hardness even with arbitrarily near-uniform weights. On this constructed promise family the associated subset decision is in NP. For unrestricted weights, membership for skewness requires additional care about cancellations. The phasor non-cancellation theorem in §2, if validated, establishes unrestricted NP-completeness at this fixed nonzero target.

## 1.4 Counting hardness and normalized coefficients

Let a smooth cutoff be identically one near the specified critical value and supported away from the others. For the skewness construction, write $d=n-2$ and let $N_T$ count solutions of the original subset problem. The coefficient of $e^{it(2/\sqrt3)}t^{-d/2}$ in its localized characteristic function is

$$ C=\frac{(2\pi)^{d/2}}{\operatorname{vol}(S^d)(4\sqrt3)^{d/2}}e^{-i\pi m/2}N_T.$$

This follows from the Morse Hessian, the sphere probability normalization, and $n=4m,k=m$. The normalizing factor is known and nonzero. Exact recovery of the normalized coefficient is #P-hard, and on the promise family the normalized count is #P-complete. The same reasoning applies to the nonzero phasor critical value and the corresponding quantum density of states at $E=1/2$, with the phase-quotient determinant above and the energy change of variables.

In unrestricted instances the leading coefficient can be a signed or Gaussian-integer sum; do not call that quantity a #P function without a specified counting reduction. The hardness assertion is about exact normalized values, not the precision needed to observe a singularity in a noisy experiment.

# 2. Stationary-phase cancellation and minimal recurrences

## 2.1 Leading coefficients as a subset-sum polynomial

For rational weights $w_i=b_i/B$ with positive integer $b_i$ and $B=\sum_i b_i$, set

$$ P(z)=\prod_i(1+iz^{b_i}).$$

Its coefficient at $z^j$ equals $\sum_k i^kN_{j,k}$, where $N_{j,k}$ counts subsets of integer sum $j$ and size $k$. For $0<j<B/2$, the leading stationary-phase coefficient in either pushforward, after division by its common nonzero factor, is exactly $[z^j]P(z)$. Thus leading cancellation occurs precisely when the cardinality classes 0 and 2 modulo 4 have equal counts and classes 1 and 3 have equal counts. This computes the entire leading singularity structure with $\widetilde O(B)$ arithmetic operations using a product tree of fast polynomials (Gaussian-integer coefficients). Coefficient bit lengths are $O(n)$, so this is pseudo-polynomial, consistent with §1.

The example $(3,1,1,1,10)$ has $[z^3]P= i+i^3=0$. Do not infer a smooth density from this. The nonzero next-order coefficient below is an explicit counterexample to leading-order detection.

## 2.2 Higher Bessel coefficients by bivariate multiplication

The projected walk has characteristic function $\Phi_X(t)=\prod_i J_0(w_it)$. The Hankel asymptotic expansion [1] for positive real $t$ is

$$J_0(t)\sim\frac{e^{i(t-\pi/4)}A(1/t)+e^{-i(t-\pi/4)}\overline A(1/t)}{\sqrt{2\pi t}},\qquad A(u)=1-iu/8-9u^2/128+\cdots.$$

The truncated product

$$P_K(z,u)=\prod_i\big(A(u/w_i)+iz^{b_i}\overline A(u/w_i)\big)\pmod{u^K}$$

collects the coefficients at every signed frequency $1-2j/B$. After removal of the common factor $e^{-i\pi n/4}(2\pi t)^{-n/2}\prod_i w_i^{-1/2}$, $[z^ju^k]P_K$ is the asymptotic coefficient at order $k$. Arithmetic cost with fast bivariate multiplication is $\widetilde O(BK)$; this is not a bit bound independent of coefficient growth.

For the unnormalized example $(3,1,1,1,10)$ the $j=3$ contribution has first nonzero term $2/(3t)$ after removal of its common factor. The verification script uses rational arithmetic for this calculation. Equal-weight multiplicities can be exploited directly in the product.

## 2.3 Differential-Galois rank of the Bessel product

For the rest of this section, group the distinct weights $a_j>0$ with multiplicities $n_j$. Use the notation $\mathcal D,\lambda_{\mathbf k},q_\lambda$ defined in the summary.

**Theorem candidate A.** The minimal scalar differential order of $\prod_j J_0(a_j t)^{n_j}$ over $\mathbb C(t)$ is $\mathcal D$. Equivalently for $F(t)=\prod_j I_0(a_jt)^{n_j}$ after $t\mapsto it$.

The Bessel equation $y''+t^{-1}y'+a_j^2y=0$ has differential Galois group $\mathrm{SL}_2(\mathbb C)$ (the classical non-half-integral Bessel case). For distinct positive $a_j$, the connected Galois group of their direct sum is the full product: by the subdirect-product/Goursat argument a linkage between simple factors would induce an isomorphism of adjoint differential modules after a finite algebraic extension. Their adjoint exponential parts $0,\pm2ia_jt$ at infinity rule that out. Check this step with a differential-Galois specialist, including the passage to the identity component and possible central twists. The tensor product $\bigotimes_j\operatorname{Sym}^{n_j}(\mathbb C^2)$ is then irreducible, of dimension $\mathcal D$. The nonzero scalar output is cyclic and the product solution has that minimal order. This is the key dependency of B and C below; formal expansions by themselves do not establish global irreducibility.

For the modified Bessel system put $y_j=I_0(a_jt)$ and $z_j=y'_j/a_j$. Then $(y_j,z_j)'=(A_{0,j}+t^{-1}A_{1,j})(y_j,z_j)$, where

$$A_{0,j}=\begin{pmatrix}0&a_j\\a_j&0\end{pmatrix},\quad A_{1,j}=\operatorname{diag}(0,-1).$$

In the product symmetric-power basis $Y_{\mathbf k}=\prod_jy_j^{n_j-k_j}z_j^{k_j}$ the system is

$$Y'=(A_0+t^{-1}A_1)Y,\qquad A_1Y_{\mathbf k}=-|\mathbf k|Y_{\mathbf k},$$

with the obvious raising/lowering terms in $A_0$. In row notation those terms are $(n_j-k_j)a_jY_{\mathbf k+e_j}$ and $k_ja_jY_{\mathbf k-e_j}$. The eigenvalues of $A_0$ are precisely $\lambda_{\mathbf k}$, counted with multiplicity. It is similar to a real symmetric matrix after binomial rescaling.

## 2.4 Non-cancellation and a uniform finite bound

**Theorem candidate B.** Every nonzero signed sum produces a genuine singularity of $f_{H_w}$ at its square. At any fixed frequency, the first nonzero scalar Bessel asymptotic term occurs at an order at most $\mathcal D(\mathcal D-1)/2$ beyond the common leading power $t^{-n/2}$.

Use the ordinary Bessel version of the system above and the scalar output $cY$. Let $c_0=c$ and $c_{j+1}=c_j'+c_j(A_0+t^{-1}A_1)$, so the rows $c_0,\ldots,c_{\mathcal D-1}$ form the observability matrix $\mathcal O(t)$. By A, its determinant is nonzero. Each row is polynomial in $1/t$ of degree at most its index; hence

$$\deg_{1/t}\det\mathcal O\leq K_*:=\mathcal D(\mathcal D-1)/2.$$

The formal tensor-product solutions at a given frequency have independent leading vectors in the corresponding eigenspace of $A_0$, all with power $t^{-n/2}$. The stationary-phase combination has nonzero coefficients on those vectors, including the positive binomial multiplicities when weights repeat. Therefore its vector leading term is nonzero. If its scalar projection began only beyond order $K_*$, then all derivatives of the scalar projection would share this vanishing (derivatives of $e^{i\lambda t}$ do not lower that order). The inverse of $\mathcal O$ has pole order at infinity at most $K_*$, because its adjugate is polynomial in $1/t$. The vector solution would have zero leading term, a contradiction.

The resulting nonzero formal contribution shows that the localized Fourier transform of the projected law fails to decay rapidly. The passage from projection to radial law follows from the Abel transform for a rotationally invariant planar random walk:

$$ f_X(x)=\frac1\pi\int_{x^2}^{1}\frac{f_H(h)}{\sqrt{h-x^2}}\,dh.$$

If $f_H$ were smooth near a positive critical value, the local Abel integral would be smooth near the associated nonzero $x$ (split the integrand with a cutoff; the remote part has a smooth kernel). Thus $f_H$ is singular there. The zero-energy case is intentionally excluded from this claim. The projected law itself has a nonzero stationary-phase series also at frequency zero when a balanced sum exists; passing to $H$ at zero is a separate endpoint problem.

Subject to A and the formal/asymptotic justification, this settles arbitrary positive phasor weights, without genericity. It also turns §1.3 into unrestricted NP-completeness for the fixed nonzero phasor singularity question: the certificate is a subset with weight $1/4$.

## 2.5 Terminating cancellation test for weighted skewness

A complete non-cancellation theorem for weighted skewness has not been established. There is instead a general finite decision procedure for algebraic weights.

The characteristic function of $T_w$ is holonomic by integration of the exponential of a polynomial over the algebraic residual sphere. Compute a nonzero polynomial-coefficient annihilator $L(t,\partial_t)$ using holonomic integration or an equivalent moment-based algorithm. Effectivity of this step, including the real cycle, must be implemented; no useful uniform bound on its cost is claimed.

At a critical value $v$, conjugate the operator $L_v=e^{-ivt}Le^{ivt}=L(t,\partial_t+iv)$. Write $L_v=\sum_{j,k}a_{jk}t^k\partial_t^j$ in normal form and let $h=\max(k-j)$ over nonzero terms. Define

$$I_v(\alpha)=\sum_{k-j=h}a_{jk}\alpha^{\underline j}.$$

Here $\alpha^{\underline j}$ is the falling factorial. The polynomial is nonzero since its summands have distinct degrees for distinct $j$. A nonzero stationary-phase contribution at $v$ must start with $e^{ivt}t^{-(n-2)/2-K}$ for an integer $K\ge0$. Since it is a formal solution, its leading exponent must satisfy

$$I_v\big(-(n-2)/2-K\big)=0.$$

There are finitely many allowed $K$. Compute the stationary-phase coefficients up to the largest allowed index, or conclude immediately if there is none. For algebraic weights the critical points, derivatives and inverse Hessians are algebraic, and the universal Gaussian and sphere-volume factors can be removed before exact testing. Distinct exponential frequencies separate formally, so each frequency component of the full stationary-phase series is individually annihilated. The cutoff transform is rapidly decreasing if all allowed terms vanish, implying smoothness at $v$. For real densities negative-time asymptotics are conjugate to positive-time ones.

This is a **termination strategy**, conditional on an effective annihilator construction. It is not a proof that cancellation never occurs. A uniform sharp bound in $n$ and a more direct skewness analogue of A remain open.

## 2.6 Minimal recurrence width for all positive hopping weights

**Theorem candidate C.** For $a_m=\mathbb E[H_w^m]$, the minimum width of a nonzero polynomial-coefficient recurrence is

$$\boxed{r_{\min}=\frac{\mathcal D-q_0}{2}.}$$

The coefficient field is $\mathbb C$ with the weights fixed; the recurrence is required for all sufficiently large integers $m$ (finite exceptional indices can be absorbed by a polynomial factor). This is a width statement, not a minimum degree or term-count statement. Equal weights give $\lfloor(n+1)/2\rfloor$; distinct generic weights give $2^{n-1}$. Nonzero collisions do not lower the width; only actual weight multiplicities and zero signed sums do.

**Upper bound.** Use the modified Bessel product

$$F(t)=\prod_j I_0(a_jt)^{n_j}=\sum_{m\ge0}\frac{a_m}{4^m(m!)^2}t^{2m}.$$

Expand $Y(t)=\sum_{k\ge0}y_kt^k$. Then for $k>0$

$$(kI-A_1)y_k=A_0y_{k-1}.$$

The basis splits according to parity of $|\mathbf k|$. Coefficients $y_k$ live in the matching parity block, since $y_j(t)$ is even and $z_j(t)$ is odd. $A_0$ exchanges the two blocks; $A_1$ preserves them. The off-diagonal blocks $A_{oe},A_{eo}$ both have rank $r=(\mathcal D-q_0)/2$ by symmetric similarity and the spectrum of $A_0$. Take the compressed state $v_m=A_{oe}y_{2m}\in\operatorname{im} A_{oe}$, of dimension $r$. It obeys

$$v_{m+1}=A_{oe}( (2m+2)I-A_{1,e})^{-1}A_{eo}((2m+1)I-A_{1,o})^{-1}v_m.$$

The output $a_{m+1}/(4^{m+1}((m+1)!)^2)$ is a rational linear functional of $v_m$, as seen by solving the same two steps. Elimination in a rational difference system of rank $r$ gives a recurrence of width at most $r$; the hypergeometric factorial gauge leaves the width unchanged. This makes the compression in the earlier discussion explicit. Verrill [2] supplies the earlier recurrence context; compare with her construction before claiming priority.

**Lower bound.** Suppose $\sum_{j=0}^rP_j(m)a_{m+j}=0$. Put $d=\max_j\deg P_j$ and $p_j=[m^d]P_j(m)$. With $\Theta=t\partial_t$, an operator annihilating $F$ is obtained as

$$L=\sum_{j=0}^r t^{2(r-j)}P_j(\Theta/2-j)\prod_{\ell=0}^{j-1}(\Theta-2\ell)^2.$$

For an eventual recurrence first multiply all $P_j$ by a polynomial vanishing at the exceptional indices. The product factors handle negative-index terms. The maximal power of $t$ in normal form at infinity is $h_0=2r+d$ and the coefficient polynomial at that power is, up to the common factor $2^{-d}$,

$$\sigma(\lambda)=\lambda^d\sum_{j=0}^r p_j\lambda^{2j}.$$

By A, this scalar operator must annihilate the full irreducible Bessel-product solution space, not only the single physical combination. Fix a nonzero frequency $\lambda$ of multiplicity $q_\lambda$. Its independent formal scalar solutions can be echelonized to have distinct leading powers after the exponential factor $e^{\lambda t}$ is removed. If $\sigma$ has a zero of multiplicity $b$ at $\lambda$, conjugate by $e^{\lambda t}$. At the top coefficient power $t^{h_0}$, the first surviving derivative has order $b$; the highest value of coefficient degree minus derivative order is at least $h_0-b$. Any derivative of order greater than $b$ has strictly smaller degree-minus-order. Therefore the indicial polynomial for leading powers has degree at most $b$. It must vanish at all $q_\lambda$ distinct echelon leading powers. Hence $b\ge q_\lambda$.

At nonzero $\lambda$, the factor $\lambda^d$ is irrelevant and the map $\lambda\mapsto\lambda^2$ is locally invertible. Summing required multiplicities over the positive frequencies yields $r\ge\sum_{\lambda>0}q_\lambda=(\mathcal D-q_0)/2$. This matches the upper bound.

The proof uses formal multiplicities, not merely counting singular values. This is the crucial new point. For comparison, the elementary general moment lower bound follows from a recurrence $\sum_jP_j(m)\int x^{m+j}d\mu=0$: write $E=x\partial_x$ and deduce $\sum_jP_j(E^*)(x^j\mu)=0$ in compactly supported distributions, by testing monomials. Its leading differential coefficient is, up to sign, $x^d\sum_jp_jx^j$. Every nonzero density singularity is a root; distinct positive singularities also give a lower bound on the number of nonzero leading coefficients by Descartes' rule. The stronger Bessel proof accounts for multiplicities that this geometric argument cannot detect. Test the operator convention and scalar cyclicity carefully before presenting C as established.

| Unnormalized weights | $\mathcal D$ | $q_0$ | Predicted width | Distinct positive sums |
|---|---:|---:|---:|---:|
| $(1,1)$ | 3 | 1 | 1 | 1 |
| $(1,2)$ | 4 | 0 | 2 | 2 |
| $(1,2,3)$ | 8 | 2 | 3 | 3 |
| $(1,1,1,1)$ | 5 | 1 | 2 | 2 |
| $(3,1,1,1,10)$ | 16 | 0 | 8 | 7 |
| $(1,2,4,7)$ | 16 | 2 | 7 | 7 |
| $(1,1,2,2,4)$ | 18 | 2 | 8 | 5 |

All parity ranks in this table were checked exactly. The table is not itself a recurrence-minimality certificate. The last two collision examples are especially useful for testing scalar elimination or guessed operators. Do not transfer C to weighted skewness without a corresponding formal-module analysis.

# 3. Resolution-dependent complexity

Exact recurrences are often the wrong computational representation. This section separates **model-preserving approximation** (cluster weights) from **observable-preserving approximation** (replace the spectral measure). Both provide deterministic certificates.

## 3.1 Symmetry-restoring phasor surrogate

Let $A_w(t)=\mathbb E\cos(t\sqrt{H_w})$ be the local quantum return amplitude. Partition the weights into clusters and replace each cluster by its arithmetic mean $\bar w_i$. Write $\delta=w-\bar w$ so the within-cluster sums vanish. Then

$$\boxed{\sup_{|t|\le T}|A_w(t)-A_{\bar w}(t)|\le (T^2/2)\|\delta\|_2^2.}$$

The Bloch Hamiltonian is linear in the weights. Twice differentiating its propagator along $\bar w+s\delta$ by Duhamel gives norm bound $t^2\|\mathsf H_\delta(k)\|^2$. Averaging over independent phases yields $\mathbb E_k\|\mathsf H_\delta(k)\|^2=\|\delta\|_2^2$. The first derivative vanishes by permutation symmetry within each cluster. Taylor's formula gives the factor $1/2$. The local diagonal return amplitude is the averaged cosine; the same bound holds without needing eigenvalue differentiability at degeneracies.

Thus a sufficient certificate at resolution $(T,\epsilon)$ is $\sum_i(w_i-\bar w_i)^2\le 2\epsilon/T^2$. The exact complexity of the surrogate can drop exponentially under such a small perturbation.

## 3.2 Optimize recurrence complexity, not just number of clusters

For cluster sizes $n_1,\ldots,n_s$, the rank parameter is $\mathcal D=\prod_j(n_j+1)$. To minimize this product subject to the squared-error budget $E_*$, minimize the sum of logarithms of the factors. This differs from ordinary fixed-$k$ clustering.

After sorting the weights, an optimal partition for the product objective may be taken contiguous: order the means, and use the rearrangement/exchange argument at fixed cluster sizes to remove crossings without increasing squared error, then refit means. If means coincide, merge them, which only improves the product. For an interval of indices $[i,j]$, use prefix sums to compute

$$E_{ij}=\sum_{k=i}^j w_k^2-\frac{(\sum_{k=i}^j w_k)^2}{j-i+1},\qquad C_{ij}=\log(j-i+2).$$

For tolerance $\eta>0$ round each cost upward in increments $\Delta\le\log(1+\eta)/n$; use certified evaluations (or conservative rational upper bounds) for the logarithms. A DP over prefix length and rounded total cost stores the smallest exact squared error and its predecessor. Each transition adds one interval. The largest scaled cost is polynomial in $n,1/\eta$ since the sum of exact costs is at most $n\log2$. Choose the lowest cost satisfying $E_*$ and backtrack. At most $n\Delta$ additive rounding error is incurred, giving a multiplicative $(1+\eta)$ approximation of the minimum product. Feasibility is exact for rational weights/budgets. This is an FPTAS for the product objective (for rational input and a standard finite-precision log implementation), adapting optimal one-dimensional clustering [3].

Since fixing all but one count $k_j$ leaves at most one solution of $\lambda_{\mathbf k}=0$, $q_0\le\mathcal D/2$, and C gives $\mathcal D/4\le r_{\min}\le\mathcal D/2$. The DP therefore gives a $2(1+\eta)$ approximation of minimum **actual recurrence width** among cluster-mean surrogates satisfying this certificate, conditional on C. It does not optimize over all possible weights or all approximants satisfying the true amplitude error. Improving the factor by computing exact zero-sum deficits is obstructed by §5.

## 3.3 Corresponding skewness surrogate

For normalized positive weights $w=\bar w+\delta$ with zero within-cluster sums and $\min_i(w_i,\bar w_i)\ge\mu>0$, let $\Phi_w(t)=\mathbb E e^{itT_w}$. A direct bound is

$$\boxed{|\Phi_w(t)-\Phi_{\bar w}(t)|\le\left(\frac{9|t|}{8\mu^{5/2}}+\frac{2t^2}{\mu^3}\right)\|\delta\|_2^2.}$$

**Derivation.** Along the segment $w(s)=\bar w+s\delta$ put $a(s)=\sqrt{w(s)}$. Transport a uniform point of the residual sphere by $x'=-a(a'\cdot x)$. This is the restriction of the orthogonal transport generated by $a'a^\top-aa'^\top$ and preserves the norm, orthogonality and uniform measure. Put $b=a'\cdot x$. Then

$$T'=-\tfrac12\sum_i\delta_ix_i^3/w_i^{3/2}-3b,$$

$$T''=\tfrac34\sum_i\delta_i^2 x_i^3/w_i^{5/2}+\tfrac32 b\sum_i\delta_i x_i^2/w_i-3a''\cdot x.$$

Using $|b|\le\|\delta\|_2/(2\sqrt\mu)$ and $\|x\|=1$ gives $|T'|\le2\mu^{-3/2}\|\delta\|_2$ and $|T''|\le(9/4)\mu^{-5/2}\|\delta\|_2^2$ (use $\mu\le1$). Bound the second derivative of $e^{itT}$ by $|t||T''|+t^2|T'|^2$, average, and use symmetry to kill the first derivative at $s=0$. This gives the stated certificate. The boundary blow-up as weights approach zero is meaningful.

The same interval DP can optimize a product-based multiplicity surrogate subject to this stricter error certificate. For skewness, quantitative recurrence-width guarantees require the appropriate weighted theorem from the user's separate work; the phasor-specific factor-two result cannot simply be reused.

## 3.4 Dimension-independent atomic and Jacobi surrogates

For a probability measure $\mu$ on $[-1,1]$ with enough support points, construct its $M$-node Gaussian quadrature measure (or the equivalent $M\times M$ Jacobi matrix $J_M$) from moments through degree $2M-1$. If support has fewer points, exact recovery uses fewer nodes. The Jacobi model matches the moments and has positive weights and nodes in the support interval. With $A(t)=\int e^{-itx}d\mu(x)$,

$$A_M(t)=\langle e_1,e^{-itJ_M}e_1\rangle,\qquad |A(t)-A_M(t)|\le\frac{2|t|^{2M}}{(2M)!}.$$

The bound follows by polynomial exactness and the real-axis Taylor remainder. Jackson polynomial approximation and the dual characterization of $W_1$ give $W_1(\mu,\mu_M)\le C/M$ on the fixed interval. For $H\in[0,1]$, quadrature directly in $h$ matches $h^k$ through $2M-1$, and gives the stronger amplitude bound

$$\boxed{\sup_{|t|\le T}|\mathbb E\cos(t\sqrt H)-\sum_{j=1}^Mp_j\cos(t\sqrt{h_j})|\le\frac{2T^{4M}}{(4M)!}.}$$

The atomic $h$-moment sequence has a constant-coefficient recurrence of width at most $M$ (exactly $M$ for distinct nonzero nodes with positive masses). Thus width $O(T+\log(1/\epsilon))$ always suffices for finite-time absolute error, independently of $n$. For example, take the least $M$ with $2T^{4M}/(4M)!\le\epsilon$. This is a sufficient upper bound, not an optimal lower bound or evidence that every narrow recurrence gives efficient evaluation.

A practical implementation should prefer stable orthogonal/Chebyshev moments, high precision or exact moment arithmetic with verified quadrature bounds. Monomial Hankel matrices can be severely ill-conditioned, even though the approximation theorem is exact. The compression applies to skewness after normalizing its compact spectral support. It does not simulate arbitrary many-body observables.

# 4. Certified exact algorithms and differentiable inference

## 4.1 Factored forward moments and modular computation

For normalized rational weights $w_i=b_i/B$ let $A_m=B^{2m}\mathbb E[H_w^m]$. The combinatorial identity is

$$A_m=(m!)^2[z^m]\prod_i I_0(2b_i\sqrt z).$$

Equivalently the coefficient is the sum of squared multinomial terms times $\prod_i b_i^{2k_i}$. Hence $A_m$ is an integer with $0\le A_m\le B^{2m}$. The expansion of the logarithm of the factored series is

$$\log F(z)=\sum_{k\ge1}c_ks_kz^k,\qquad c_k=[z^k]\log I_0(2\sqrt z),\quad s_k=\sum_i b_i^{2k}.$$

Power sums come from $-zQ'(z)/Q(z)$ for $Q(z)=\prod_i(1-b_i^2z)$. Construct $Q$ by a product tree, compute logarithms, rational formal series and exponentials to order $M$. This uses $\widetilde O(n+M)$ field/ring operations under fast polynomial arithmetic. This does not enumerate an expanded recurrence. Standard methods and the relationship with earlier recurrence work [2] should be credited, not repackaged as new general computer algebra.

For an exact bit bound choose a prime $p>M$ (e.g. between $M$ and $2M$ for $M>1$), and $P=p^k>B^{2M}$. Every factorial and integer divisor used up to degree $M$ is a unit modulo $P$. Perform the same algorithms in $\mathbb Z/P\mathbb Z$, then recover the unique integer $A_m$ from the canonical residue. A prime power is enough; no CRT reconstruction is required. With soft-linear integer and polynomial multiplication, the bit bound is

$$\boxed{\widetilde O\big((n+M)(M\log B+\log M)\big).}$$

The input rationals can be put over a common denominator with polynomial bit length. This bound counts exact arithmetic output, not the bit complexity of evaluating special functions numerically. For small $M$ relative to $n$, refining the product-tree construction and input-processing costs may improve it.

In the worst case the total exact output length is $\Omega(M^2\log B)$. For two weights proportional to $1,B-1$, take $B$ prime larger than $2M$. Modulo $B$ the integer moment numerator equals $\sum_k\binom{m}{k}^2=\binom{2m}{m}$, nonzero. The reduced denominator is exactly $B^{2m}$. Thus the algorithm is soft-linear in worst-case output size when $M\ge n$. It remains polynomial in the input length and requested number of moments even for instances with exponentially wide recurrences.

The verification script implements a schoolbook version of the modular logarithm/exponential algorithm and compares it with exact multinomial convolutions. It is a correctness oracle, not a benchmark of asymptotic running time.

## 4.2 Fast reverse-mode derivatives

For arbitrary positive real weights, now use $F(z)=\sum_{m=0}^M b_mz^m$ with $b_m=a_m/(m!)^2$, $a_m=\mathbb E[H_w^m]$. Let $\ell_m=\partial\mathcal L/\partial b_m$ be an upstream scalar-loss adjoint (rescale if the loss uses raw moments). From $F=\exp(\sum_k c_k\sum_i w_i^{2k}z^k)$ define

$$q_k=c_k\sum_{m=k}^M\ell_m b_{m-k}.$$

Then

$$\boxed{\partial_{w_i}\mathcal L=2w_i\sum_{k=1}^M kq_k(w_i^2)^{k-1}.}$$

Compute the $q_k$ by a reversed convolution and evaluate the resulting polynomial at all $w_i^2$ by multipoint evaluation. This yields $\widetilde O(n+M)$ arithmetic complexity for the moment layer and its reverse pass, in agreement with the arithmetic differentiation principle of Baur–Strassen [4]. Chain through a normalization map if learning on the simplex. Rational linear losses permit exact modular gradient calculation after choosing a modulus and denominator bound that include the loss coefficients. No bit bound is claimed for arbitrary black-box differentiable losses.

Forward conditioning has a simple componentwise relative bound: if positive weights change by at most a relative $\eta<1$, every monomial of a raw moment has total degree $2m$ and nonnegative coefficient. Hence the ratio of new to old moment lies between $(1-\eta)^{2m}$ and $(1+\eta)^{2m}$. This does not establish relative stability of arbitrary floating-point log/exp implementations, nor of the inverse problem near multiple weights.

## 4.3 Weighted skewness: an independent polynomial bit bound

Use the Gaussian decomposition from the previous handoff: for iid standard normals $Z_i$ let $C=\sum_i w_i^{-1/2}Z_i^3$. With mutually independent $B_0\sim N(0,1)$, $R^2\sim\chi^2_{n-1}$ and $T_w$,

$$C=B_0^3+3B_0R^2+R^3T_w.$$

The even moments of $C$ come from

$$\sum_{m\ge0}\frac{\mathbb E[C^{2m}]}{(2m)!}z^m=\prod_i\sum_{k\ge0}\frac{(6k-1)!!}{(2k)!w_i^k}z^k,$$

with $(-1)!!=1$. The even moments of $T_w$ are recovered via the triangular transform $\mathbb E[C^{2m}]=\sum_{j=0}^m K_{mj}\mathbb E[T_w^{2j}]$, where

$$\begin{aligned}K_{mj}={}&\binom{2m}{2j}\sum_{\ell=0}^{2(m-j)}\binom{2(m-j)}\ell 3^\ell\\&\cdot\mathbb E[B_0^{6(m-j)-2\ell}]\mathbb E[R^{6j+2\ell}].\end{aligned}$$

The diagonal $\mathbb E[R^{6m}]$ is a positive integer. The direct construction takes $O(M^3)$ arithmetic operations for the triangular entries plus the factored series. All rational values have polynomial bit bounds: in residual Gaussian coordinates $Y_i=Z_i/\sqrt{w_i}-B_0$ the covariance is $K_{ij}=\delta_{ij}/w_i-1$. Wick expansion of $(\sum_iw_iY_i^3)^{2m}$ supplies a common denominator using powers of $B$ and $\prod_i b_i$, a numerator bounded using the number of Wick pairings and the largest inverse weight, and division by $\mathbb E[R^{6m}]$ gives the desired sphere moment. The triangular intermediate denominators can also be bounded by the product of the integer diagonal entries. This proves polynomial bit complexity; derivatives can be obtained by differentiating the finite rational transform, with polynomial cost and bit size.

The user reports a quasi-linear inverse-factorial transform for the weighted model. That would improve the direct algorithm materially. Its specific fast inversion and adjoint have not been reviewed here; do not claim the sharper skewness bit bound until modular divisibility, intermediate sizes and the transform's complexity have been verified. The earlier inverse-weight cumulant reconstruction and normalized hopping identifiability results are in the prior handoff.

## 4.4 ML and inverse-problem application

These are unusually explicit differentiable permutation-invariant layers. Exact forward/adjoint moment algorithms can serve as reference oracles for learned models, sparse or symmetry-restoring surrogates, scientific ML and inverse quantum hopping inference. Known parameter identifiability and the collision-dependent Fisher rank, RLCT and minimax rates from the earlier handoff make it possible to separate optimization failure, numerical conditioning and intrinsic statistical difficulty. The new modular implementation provides a deterministic check against Monte Carlo and floating-point automatic differentiation. An expanded annihilator is not required by any of these algorithms.

Suggested experiment: compare equal, near-equal and generic weights, hold physical perturbation and desired observable error fixed, and measure exact algebraic rank, approximate surrogate width, forward error, gradient accuracy and inverse uncertainty separately. Use actual timing only after implementing the fast algorithms; the attached script supplies finite correctness checks, not performance claims.

# 5. Hardness of recurrence width and monodromy

## 5.1 Computing the minimal width as an integer

Under C, pairwise distinct weights have

$$ r_{\min}=2^{n-1}-q_0/2,\qquad q_0=\#\{\sigma\in\{\pm1\}^n:\sum_i\sigma_iw_i=0\}.$$

The deficit $q_0/2$ counts sign pairs, so it is a #P function (choose the sign of the first index canonically). To establish hardness while retaining distinctness, use the tagged pair construction in §1.3, **before** quarter-target padding. Write $A'=\sum b_{i,j}$ and $T'=L\sum3^i+T$, after replacing $T$ with $A-T$ if necessary to ensure $T\ge A/2$. Then $c=2T'-A'=2T-A\ge0$.

If $c>0$, append the single entry $c$, which is smaller than $L$ and distinct from all the tagged entries. The new half-total is $T'$. Subsets not containing $c$ correspond to solutions at $T'$, and those containing it correspond to complements at $A'-T'$. Thus $q_0=2N_T$. If $c=0$, do not append an entry: $q_0=N_T$, and the factor of two is handled in the count reduction. This corrects the ambiguous use of the original versus tagged target in the earlier discussion. Under polynomial-time counting reductions, the deficit is #P-complete, computing the width is #P-hard, and deciding whether the width falls below $2^{n-1}$ is NP-complete. These claims are conditional on C; the balanced-subset counting hardness itself is independent.

**Near-uniform and distinct variant.** When $c>0$, instead append two entries $U,U+c$ with $U>A'$. Their half-total is $T'+U$. A balanced subset must contain exactly one padding entry, and it chooses exactly $m$ tagged entries, corresponding to a solution or its complement. Thus all balanced subsets have cardinality $m+1$, and there are $2N_T$ of them. If $c=0$, use just the tagged entries; all balanced subsets have size $m$. Now add a common $B$ larger than the residual total to each entry. A balanced sum necessarily has exactly half the number of entries, and the residual equation is unchanged. Distinctness is preserved, and normalization makes the weights arbitrarily near equal. The script verifies this construction on the same 64 instances.

This is hardness of computing even a single binary-encoded complexity invariant, not merely the exponential output size of a minimal explicit recurrence. The differential order $\mathcal D$ of the projected characteristic function, by contrast, is easy to compute from multiplicities if A holds. For generic weights an explicitly expanded width-$r$ recurrence may have exponential representation cost, but width alone does not imply an exponential number of nonzero terms (a separate sparsity bound is needed). Generic distinct positive frequencies do force at least $r+1$ leading-symbol terms by Descartes' rule; distinguish that regime from special cancellations or sparse high-shift operators.

## 5.2 An explicit Fuchsian Cauchy-transform system

Let $G(s)=\mathbb E[(s-X_w)^{-1}]$ for $s>1$. By the conditional arcsine distribution of a rotationally invariant planar walk,

$$G(s)=\mathbb E[(s^2-H_w)^{-1/2}].$$

The projected modified Bessel product is the moment generating function of $X_w$. Use the vector $Y$ from §2.3 and put $W(s)=\int_0^\infty e^{-st}Y(t)\,dt$. Its first component is $G$. Integration by parts on $tY'=(tA_0+A_1)Y$ gives

$$\boxed{W'=-(sI-A_0)^{-1}(I+A_1)W.}$$

The boundary term $t e^{-st}Y(t)$ vanishes at both endpoints. The system is Fuchsian, with poles among signed sums. For spectral projector $P_\lambda$ of $A_0$, the residue is $R_\lambda=-P_\lambda(I+A_1)$. In the eigenbasis of $A_0$, $A_1$ is diagonal $-n/2$ plus terms flipping one count $k_j$ by one. Each such flip changes the signed sum since $a_j>0$. Thus

$$P_\lambda A_1P_\lambda=-\tfrac n2 P_\lambda,\qquad R_\lambda^2=(n/2-1)R_\lambda.$$

For odd $n$ the nonzero residue eigenvalue $n/2-1$ has multiplicity $q_\lambda$, and the remaining eigenvalues are zero. They differ by a noninteger; the local monodromy of this **system** is semisimple with eigenvalues $-1$ of multiplicity $q_\lambda$ and $+1$ of multiplicity $\mathcal D-q_\lambda$. The calculation is exact, including collisions. Even $n$ is resonant and not covered by this conclusion.

## 5.3 Passage to the minimal scalar equation

**Theorem candidate D.** For odd $n$, the minimal scalar annihilator of $G(s)$ has local monodromy at every signed sum with $-1$-eigenspace dimension $q_\lambda$.

The upper bound is inherited from the regular-singular system, which annihilates the scalar projection. For the lower bound, let $L_G$ be a minimal scalar annihilator cleared of rational denominators. Inverse Fourier–Laplace transform in the Weyl algebra maps this into a nonzero differential operator annihilating the physical modified Bessel product on $t>0$: the Laplace transform is that of the distribution supported on $t\ge0$, and any endpoint terms are confined to $t=0$. By A the inverse-transformed operator annihilates all formal Bessel product solutions.

At the frequency $\lambda$, the $q_\lambda$ independent scalar formal solutions have the form $e^{\lambda t}t^{-n/2}\sum_{k\ge0}c_k t^{-k}$, possibly with initial coefficients zero after echelonization. Termwise formal Laplace transformation sends them to

$$\sum_{k\ge0}c_k\Gamma(1-n/2-k)(s-\lambda)^{n/2+k-1}.$$

All Gamma factors are finite and nonzero for odd $n$, preserving linear independence. This formal map intertwines the Weyl algebra actions (verify using the Gamma functional equation); hence these are fractional-power formal solutions of $L_G$. Regular singularity follows from the full Fuchsian system and passage to a scalar subquotient, so the fractional-power Frobenius solution space yields at least $q_\lambda$ independent $-1$ eigenvectors. This matches the upper bound.

Specialist audit should explicitly justify the distributional transform, possible punctual modules at $t=0$, regular singular subquotients, and the injectivity of formal scalarization. Odd parity is essential to the argument as given; do not claim an even-$n$ Jordan classification by replacing the fractional powers with integers.

## 5.4 Local monodromy counting reduction

Use the $2m$ tagged entries plus $c=4T'-\sum b_{i,j}$, without zeros or a common offset. All $2m+1$ entries are positive and distinct ($c>T'$), and after normalization their total is one. Since $n=2m+1$ is odd and every multiplicity is one, the signed sum $\lambda=1/2$ occurs exactly as often as there are subsets of weight $1/4$. These are bijective with the original SUBSET SUM solutions. Hence D implies

$$\boxed{\operatorname{mult}_{-1}(M_{1/2})=\#\operatorname{SUBSETSUM}(u,T).}$$

This is a #P-hardness result for a specified local invariant of the minimal scalar equation, given succinct weights. Nontriviality of that local monodromy at this fixed point is NP-complete on the constructed family. It does not establish computational hardness of the full algebraic/integral monodromy group, a presentation for it, or all local Jordan blocks.

# 6. What the new results imply

| Task or representation | Complexity / controlling invariant |
|---|---|
| First $M$ phasor moments | Polynomial bit cost; near output-optimal when $M\ge n$ |
| First $M$ weighted-skewness moments | Polynomial bit cost; faster reported transform pending audit |
| Forward and adjoint phasor moment layer | $\widetilde O(n+M)$ arithmetic operations |
| Leading singularities, integer weights | Pseudo-polynomial phase polynomial |
| Exact singularity detection | NP-hard; phasor NP-complete if B holds |
| Exact normalized singular coefficient | #P-hard, even near uniform weights |
| Projected characteristic-function order | Product of multiplicity factors, conditional on A |
| Minimal recurrence width | Formal frequency multiplicity, conditional on C; #P-hard |
| Specified local monodromy multiplicity | #P-hard in the odd phasor family, conditional on D |
| Finite-time return amplitude | Certified small atomic or Jacobi model |
| Weight-preserving approximate rank | Cluster DP with quadratic error bound |
| Statistical inverse recovery | Collision-dependent conditioning and sample complexity (prior handoff) |

There are two central conceptual advances beyond the earlier packet.

First, **a minimal differential or recurrence representation need not be an efficient computational representation**. Factored generating series, fast evaluation and approximation avoid extracting globally hard singularity data. Even a near-symmetric distribution can be hard to classify exactly while being easy to approximate or differentiate at finite resolution. This gives a concrete, binary-input complexity separation, not merely a counting argument about the size of an expanded expression.

Second, **the formal spectral multiplicities, not just the distinct critical values, can govern minimal recurrence width**. The tensor-product Galois group keeps independent formal solutions at a collided frequency; the scalar recurrence must accommodate their full multiplicity. The Cauchy transform then converts that multiplicity into local monodromy. This parallels the skewness programme's emphasis on full algebraic monodromy and sharp minimality rather than merely constructing annihilators. The hard part of the weighted-skewness analogue is identifying the relevant formal module and what survives collisions and centering.

The quantum interpretation is a natural independent example, since the weighted phasor law is a local tight-binding spectral measure. The information-geometry and learning results from the prior handoff explain a further separation: statistical estimation near symmetry can be hard even when forward computation and numerical approximation are easy. The present work is not a claim of hardness for arbitrary neural networks or quantum simulation.

# 7. Priorities, publication strategy and open problems

## 7.1 Ordered tasks for the working agent

1. **Audit A, C and D together.** Give a rigorous direct-product Galois proof, explicit cyclic scalar operator construction, indicial multiplicity lemma and formal Laplace proof. Use the examples in §2.6 to check the width formula by actual scalar elimination, including balanced sums and nonzero collisions. Establish precise coefficient fields, eventual recurrence conventions, and whether stronger degree/term-count results hold. An independent audit here has unusually high leverage: B, C, and the principal recurrence and monodromy hardness results depend on A.
2. **Formalize the reductions as complexity theorems.** Preserve the corrected tagged targets, normalization and distinct-near-uniform construction. Separate promise-family NP membership from unrestricted skewness, and #P-completeness of integer counts from normalized complex coefficients. Check whether an FPT or output-sensitive formulation is possible; strong hardness is not claimed.
3. **Resolve weighted-skewness cancellation.** Implement a certified holonomic annihilator and finite indicial test. Seek a uniform cancellation bound, an irreducible-module theorem analogous to A and a full weighted recurrence classification. Compare directly against the user's unpublished weighted results before duplicating them.
4. **Implement the efficient algorithms.** Fast truncated product/log/exp, modular exact moments, reverse differentiation, the centering-transform adjoint, stable quadrature, and clustering DP with rigorous rounding and error bounds. Benchmark against exact oracles. Extend bit bounds to weighted skewness using the reported fast transform. Analyze lower bounds on effective width, approximation in stronger density norms, and numerical root recovery/conditioning.
5. **Extend monodromy hardness.** Analyze resonant even $n$, possible unipotent/Jordan structures, exact minimal scalar rank of the Cauchy transform (only the $-1$ multiplicity is asserted here), and global algebraic/integral monodromy. Do not infer hardness of a full group from hardness of one local invariant without a specified extraction reduction.

These items are the follow-on work for the five directions pursued in this conversation, not instructions to add all of them to the already substantial skewness-distribution manuscript. The former handoff contains separate arithmetic and learning-theory priorities that remain relevant.

## 7.2 Assessment of the programme and venues

The intervening discussion ranked the arbitrary-sample reconstruction, sharp differential minimality, full algebraic monodromy and optimal moment recurrences as the strongest general mathematical contributions. The six-sample K3 period is the most striking single evaluation; its connection to independently motivated barrierless metastability is more substantive than simply constructing a new Bayesian or quantum model with the same integral. Weighted exponential width, efficient computation and inverse reconstruction may have the broadest applications. The present complexity and Galois candidates would make that assessment stronger if verified. It is premature to predict acceptance or assign a definitive novelty rank.

The earlier venue discussion is retained here as a **provisional fit shortlist**, not verified current submission-policy advice. Check current scope, editor fit, length rules and AI-assistance disclosure policies before submission. In particular, do not rely on prior speculative statements about publisher policies as current facts.

| Project | Plausible first target | Alternatives |
|---|---|---|
| General skewness reconstruction, minimality and monodromy | Proceedings of the London Mathematical Society | Duke Mathematical Journal, JEMS (ambitious); Compositio Mathematica |
| K3 periods and integral arithmetic | Algebra & Number Theory | Compositio Mathematica, IMRN, Journal of the LMS |
| Quartic-junction metastability | Annals of Applied Probability | CPAM (ambitious), SIAM Journal on Applied Dynamical Systems |
| Weighted recurrences and exact computational complexity | Foundations of Computational Mathematics | Journal of Symbolic Computation, SIAM Journal on Computing |
| Weighted quantum walks, monodromy and hardness | Foundations of Computational Mathematics or Journal of Symbolic Computation, depending on emphasis | Algebra & Number Theory for formal-module emphasis; theoretical CS venue if the complexity separation generalizes |
| Singular learning and inverse rates | Bernoulli or Annals of Statistics | JMLR with a substantive ML contribution |
| Quantum spectral/tunnelling | Communications in Mathematical Physics | Annales Henri Poincaré, Journal of Mathematical Physics |

PRL may be appropriate for a focused physical metastability account if distinct from the mathematical paper; coordinate overlapping publications carefully. Generalization beyond the particular observable is especially important for the most selective general mathematics journals. The algorithmic paper should not be presented as merely a fast reimplementation of standard series methods: the potentially new content is the sharp structural invariants and exact complexity reductions.

A plausible standalone title is *Differential-algebraic complexity of weighted quantum walks: minimal recurrences, monodromy and computational hardness*. A companion computational paper could integrate the weighted skewness algorithms and inverse geometry under *Exponential recurrence complexity and efficient computation of collective observables*. Decide after auditing overlap and the current private manuscript.

# 8. Dependencies, sources and reproducibility

**Source baseline.** This follow-up is based on the preceding conversation and the actual file `skewness_agent_handoff_ed9d71a.md` (read for scope). It does not claim that the new material is already in the public repositories. The pinned [skewness-distribution commit ed9d71a](https://github.com/tavisrudd/skewness-distribution/commit/ed9d71a14cefdfd0ae76ef615519b5edd5e6d5fb), [skewness K3](https://github.com/tavisrudd/skewness-k3), [conference metastability](https://github.com/tavisrudd/conference-noise-metastability) and [portfolio summary](https://github.com/tavisrudd/math-papers-summary) give the background; see the prior handoff for its detailed source register and proofs. This report does not repeat its quantum rotor or singular Bayesian derivations.

**Reference pointers for a real priority audit.** These are background references, not a claim that they prove the new theorems.

[1] NIST Digital Library of Mathematical Functions, §10.17, [Hankel expansions](https://dlmf.nist.gov/10.17). Coefficients and error bounds for ordinary Bessel functions.

[2] H. A. Verrill, *Sums of squares of binomial coefficients, with applications to Picard-Fuchs equations* (2004), [arXiv:math/0407327](https://arxiv.org/abs/math/0407327). Essential comparison for recurrence constructions and possible prior results. Also check the literature on multinomial sums, Bessel products, random-walk densities, lattice Green functions and anisotropic diamond lattices.

[3] H. Wang and M. Song, *Ckmeans.1d.dp: Optimal k-means Clustering in One Dimension by Dynamic Programming*, R Journal 3(2), 29–33 (2011), [doi:10.32614/RJ-2011-015](https://doi.org/10.32614/RJ-2011-015). Standard contiguous interval DP; the proposed product objective and recurrence guarantee are distinct.

[4] W. Baur and V. Strassen, *The complexity of partial derivatives*, Theoretical Computer Science 22, 317–330 (1983), [doi:10.1016/0304-3975(83)90110-X](https://doi.org/10.1016/0304-3975(83)90110-X). Arithmetic differentiation framework.

[5] M. van der Put and M. F. Singer, *Galois Theory of Linear Differential Equations*, Springer (2003). Standard reference to consult for the Bessel group, connected subdirect products and formal differential modules. Obtain precise theorem/section references for A. Also check the Fourier–Laplace D-module literature for the scalar multiplicity proof.

[6] Classical stationary phase, Karamata/Abel transforms, holonomic integration, Gaussian quadrature, Jackson approximation and fast polynomial arithmetic supply standard tools. The precise algorithmic bounds in this packet require the stated regularity and arithmetic hypotheses. A comprehensive literature review, including modern Chebyshev moment matching and subset-sum algorithms, is still needed.

**Reproduce the finite checks.** Run `python3 verify.py` with a standard Python 3 installation. No external dependencies. `verification.txt` records the actual output. The script does not test general asymptotics, construct the minimal scalar operators, implement fast FFT-based algorithms, or certify priority. It is intended as a seed for the agent's test suite.

**Corrections and limitations relative to the conversation.** The balanced-partition reduction is made explicit in §5.1, including a new two-padding distinct near-uniform variant. The width proof uses formal spectral multiplicity, not simply density singularities. Claims about phasor NP membership are conditional on B; unrestricted skewness is not classified. A large recurrence width alone is not a sparse-encoding lower bound. The FPTAS is for a sufficient squared-error certificate, the quadrature result is an upper bound, and modular timing is not benchmarked. No new claim about a journal's AI policy is made. The strongest structural formulas are proof candidates that merit independent review before dissemination as theorems.
