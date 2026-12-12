# C1453 · Approximation and recovery comparison

12 December 2026 · Private · **10 works, 0 full text, 10 partial, 0 review only, 0 secondary only, 0 abstract/metadata only.** All ten comparisons use passages in cached PDFs. 15 distinct web queries, 45 result entries inspected including repeats. No priority verdict or citation-graph claim.

Target is 2026-12-12-finite-time.md §§1–5, SHA-256
`06567cd488bac79bef3e0aac4af4ec89be987643001938b89c66b73599ea5f1a`.
Here $K$ counts the constant, $h\in[0,1]$, $f_t(h)=\cos(t\sqrt h)$ and the unknown ranges over **all** probability laws on that interval. The comparisons below are my deductions from the passages indexed A–J. Formula numbers in parentheses alone refer to the target.

## What follows from established results

1. **Exact radius and saturation (§3).** A, Lemma 5.5, gives the maximum difference of expectations at matched moments as twice the uniform approximation error. Take its $q=1$, upper exponent $K-1$ for $K\ge2$, and translate to $[1,2]$ to meet its exclusion of zero. Translation preserves the polynomial span and matching. For $K=1$ use half the range. The two indistinguishable laws force half the diameter as error. A midpoint on each data fibre achieves it. Taking these midpoints pointwise works simultaneously because all amplitude curves are 1-Lipschitz, as are their upper and lower envelopes. This last step uses unrestricted function output. A midpoint curve need not come from one prescribed quadrature rule.

   The threshold is a direct application of classical alternation (A, E). The zero polynomial is best of degree $<K$ exactly when the residual attains norm one at $K+1$ ordered alternating extrema. For $t\ne0$ those available are $h_j=(j\pi/|t|)^2$ for $0\le j\le\lfloor |t|/\pi\rfloor$. Thus saturation starts exactly at $\pi K$. At zero the function is constant. Distance to the polynomial space is continuous in $t$, so strictness persists on every compact interval below threshold. The explicit parity pair in (2) additionally quantifies the obstruction **below** saturation. Its sine power comes from a finite difference, whereas alternation alone only decides whether zero is best.

2. **Componentwise error (§4).** B, Theorem 4, supplies the general linear optimal recovery principle. In its notation take $V=0$, $\epsilon=\eta=1$, $p=\infty$, and $X$ the signed measures with total variation norm annihilating every exactly measured monomial, including 1. Use $Q(\sigma)=\int f_t\,d\sigma$ and observations $\ell_j(\sigma)=\int h^j\,d\sigma/\delta_j$ for $\delta_j>0$. With $a_j=\delta_j c_j$ the conjugate norm is $\sum\delta_j|c_j|$. The residual dual norm on $X$ is distance in uniform norm to the span of the exact coordinates (quotient duality). This restores all unpenalized coefficients, including the constant. With no noisy coordinates use A or the same distance formula directly.

   The transfer to probabilities matters. Every half-difference of two laws compatible with one observation belongs to this unit ball and satisfies $|\int h^j d\sigma|\le\delta_j$. Conversely, double the two Jordan parts of any such $\sigma$ and pad both with the same mass to reach one. The midpoint data work for both laws. This identifies the global radius in (4) with the symmetric problem, including zero tolerances. B states the normed-space theorem. The probability reduction and rescaling here are my specialization. A particular measured prefix can have a smaller conditional radius.

   F, Theorem 1, controls Wasserstein distance from weighted squared Chebyshev moment discrepancies. It illustrates a different noise model and objective. Under a basis change a raw error box usually becomes a parallelepiped. Its support function must transform too. Independent Chebyshev tolerances specify different information. None of these minimax arguments guarantees a positive measured Hankel matrix or bounds roundoff in generating Jacobi coefficients.

3. **Sign changes and extremal rules (§§1–2).** H, Proposition 12, brackets the integral of a $(2M-1)$-convex function by Gauss and Lobatto for a nonnegative weight density. Its Lobatto construction uses the endpoint-modified weight. C, Lemma 2.1, gives extrema over positive representing measures independent of the appended function when both ordered systems are Chebyshev systems. For monomials through degree $K-1$, the augmented determinant is a positive Vandermonde times the order-$K$ divided difference. Strict positivity follows from $f_t^{(K)}>0$. For a weak sign use $f_t+\eta h^K$ and pass to $\eta\downarrow0$ in the inequalities. At $K=2M$, the two principal rules are Gauss and endpoint Lobatto, with the target handling support collapse directly.

   **The test may cross zero.** Its sign affects neither moment duality nor polynomial exactness. The one-sided comparison uses the derivative sign. For example $K=2,t=2$ lies in the target's band although $f_t(0)>0>f_t(1)$. Changing sign of the derivative across the interval removes this sufficient argument and by itself proves no reversal. The band $\sqrt{K(K-1)}+\pi/2$ comes from the target's differential-equation estimate. The bracket theorem does not locate its optimal endpoint.

4. **Oscillatory return and the Jacobi matrix (§§1–3).** D, (19)–(20), (35)–(36), links recurrence coefficients, spectral quadrature and time evolution. J, §6, gives the quadratic-form identity. For a unit initial vector, the truncated Jacobi matrix $J_M$ gives $e_1^* f_t(J_M)e_1=\sum_i w_i\cos(t\sqrt{h_i})$ by spectral calculus. Equivalently symmetrize each atom at $\pm\sqrt{h_i}$ with half weights. This matches the symmetric law's moments through $4M-1$ by even exactness and odd cancellation. D's estimate $2(2N_b-1)/(b-a)$ uses small expansion tails for a linear spectral variable. It is a resolution estimate, with a remainder in (36). It gives no exact recovery time for arbitrary laws.

   In (1) the standard Hermite remainder integrated against a positive measure supplies $d_M\|f_t^{(2M)}\|_\infty/(2M)!$. The first missed moment follows by subtracting the monic square. The shifted monic Chebyshev competitor gives the norm bound by least squares. The target supplies the cosine derivative normalization, the discrete equality measure and small-time sharpness. These are deductions in the target, separate from the matrix identity in J. Even for one fixed law, vanishing leading error as $t\to0$ does not imply exact return on an interval.

5. **Degree versus time and accuracy (§3).** I, (39)–(40), gives the Chebyshev expansion for propagation. G, Lemmas 57 and 59, gives the cosine truncation and the degree scale. Substitute $x=\sqrt h$ and use $T_{2j}(x)=T_j(2h-1)$ to obtain
   \[
   f_t(h)=J_0(t)+2\sum_{j\ge1}(-1)^j J_{2j}(t)T_j(2h-1).
   \]
   Here $J_n(t)$ denotes a Bessel function. Truncation before $j=K$ costs at most $2\sum_{j\ge K}|J_{2j}(t)|$ uniformly in $h$. Conversely, symmetrizing any polynomial for $\cos(tx)$ on $[-1,1]$ cannot worsen its error. Thus the best error in $h$ equals that for degree $2K-1$ in $x$. The upper scale $1+T+L/\log(2+L/T)$ for $L=\log(1/\epsilon)$ is already available by even truncation and rounding (use smaller fixed tolerance outside G's range). G's estimate of its truncation parameter alone supplies no minimax necessity. The target's finite differences supply that direction for the stated input class.

   **Version caution.** In G v1, p. 50, the infinite cosine expansion has the correct signs. The next display through (53) prints a plus on the finite sum after subtracting $J_0$ and retains alternating signs in an absolute tail bound. I checked the PDF page image. Subtract the entire truncation and take absolute values termwise as above. The positive tail estimate in (56) then applies with $q=2K$ when $2K\ge |t|-1$. No conclusion about other versions.

## Passage and access register

Each entry records the arXiv PDF version visible in the downloaded file. Links identify versions. Fetches used https://arxiv.org/pdf/ followed by the bare identifier after a litcache get miss for each key. I read selected passages via local Poppler text extraction, plus the G page image noted above. The entries include title-page identification. No separate journal versions or cited predecessors were assessed.

**A · Han, Jiao and Mukherjee** · *On Estimation of Lr-Norms in Gaussian White Noise Models* · `partial` · [arXiv:1710.03863v6](https://arxiv.org/pdf/1710.03863v6) · §5.3.2, Lemma 5.5 (5.13) and discussion, §6.4 opening through the alternation argument on p. 39.
Cache `arXiv:1710.03863` · SHA-256 `0f3d2eb2b063a71aed8aa2c13f2768c89a1fc1ec9984cabd572b421637102ea9`.

**B · Ettehad and Foucart** · *Instances of Computational Optimal Recovery: Dealing with Observation Errors* · `partial` · [arXiv:2004.00192v1](https://arxiv.org/pdf/2004.00192v1) · Model (36), uncertainty (42), Theorem 4 (43)–(44), product-space proof through (48) and remarks (50)–(52).
Cache `arXiv:2004.00192` · SHA-256 `404e616d9f04ae024023e845b262ae525b77ba7ba50a16ad6c342f979715d284`.

**C · Dette and Schorning** · *Complete classes of designs for nonlinear regression models and principal representations of moment spaces* · `partial` · [arXiv:1306.4872v1](https://arxiv.org/pdf/1306.4872v1) · §2 principal representation definitions and counts immediately preceding Lemma 2.1 and its statement, pp. 3–4.
Cache `arXiv:1306.4872` · SHA-256 `fec2d188fb0d57baa12e170d7fd2fad4cea3c60d5180c28b45c8640190f29010`.

**D · de Vega, Schollwöck and Wolf** · *How to discretize a quantum bath for real-time evolution* · `partial` · [arXiv:1507.07468v2](https://arxiv.org/pdf/1507.07468v2) · Abstract opening, recurrence (19)–(20), chain discussion adjoining (24)–(25), argument after (34) through (35), (36) and accompanying Lanczos interpretation.
Cache `arXiv:1507.07468` · SHA-256 `48d171d9bf783dc95d0830205e9f6633fdc4f97f4d8478c72f26bd309496a8a4`.

**E · Dragnev, Legg and Orive** · *On the Best Uniform Polynomial Approximation to the Checkmark Function* · `partial` · [arXiv:2102.09502v2](https://arxiv.org/pdf/2102.09502v2) · Introduction, equioscillation characterization around (1.3).
Cache `arXiv:2102.09502` · SHA-256 `49c3328d502e9bd84106d53ddac5b773cc1be58424eae256c246a05829334b34`.

**F · C. Musco, C. Musco, Rosenblatt and Singh** · *Sharper Bounds for Chebyshev Moment Matching, with Applications* · `partial` · [arXiv:2408.12385v3](https://arxiv.org/pdf/2408.12385v3) · Theorem 1, (1)–(2).
Cache `arXiv:2408.12385` · SHA-256 `acbb219d6a4c928a89a2fef75c990bc2cb29b69f299795904faae6c5139eea8b`.

**G · Gilyén, Su, Low and Wiebe** · *Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics* · `partial` · [arXiv:1806.01838v1](https://arxiv.org/pdf/1806.01838v1) · Discussion following (52), Lemma 57 statement and proof through (56), pp. 49–50, and Lemma 59 statement.
Cache `arXiv:1806.01838` · SHA-256 `0326a3de56b10c9805074031a827b1ac4c5ee526c5ad362096adfbacc261c60d`.

**H · Wąsowicz** · *Support-type properties of convex functions of higher order and Hadamard-type inequalities* · `partial` · [arXiv:0807.4103v1](https://arxiv.org/pdf/0807.4103v1) · Weight assumptions, Gaussian construction and exactness, Lobatto node construction, Proposition 12 statement and opening lower-bound proof. Corrected manuscript as labelled on p. 1.
Cache `arXiv:0807.4103` · SHA-256 `6b94ae3d14373523b623b3e430735054276f12b261106e68ab19ce086195308e`.

**I · Alvermann and Fehske** · *Chebyshev approach to quantum systems coupled to a bath* · `partial` · [arXiv:0709.3583v2](https://arxiv.org/pdf/0709.3583v2) · Time evolution passage (39)–(40) through the truncation recommendation.
Cache `arXiv:0709.3583` · SHA-256 `ad3a091be9d6a7be407200e6b803f9dd7eafdf22f891379899629ee236fe673b`.

**J · Chen, Greenbaum, C. Musco and C. Musco** · *Error bounds for Lanczos-based matrix function approximation* · `partial` · [arXiv:2106.09806v2](https://arxiv.org/pdf/2106.09806v2) · Abstract opening, §6 opening and displayed quadratic form, p. 17.
Cache `arXiv:2106.09806` · SHA-256 `dafc48a9297b0d417541393b9f0ca08448f38e771699b05fa6e60e84dc5886ba`.

## Search record and boundary

web.run search_query, short response, 12 December 2026. Inspected the first three URL-bearing result headings per query except Q12 (one) and Q13 (five), including repeated page hits. Screening used heading fragments and URLs, retaining accessible mathematical statements or constructions about matched moments, bounded observation errors, oscillatory polynomial approximation, principal representations or spectral quadrature. Q12 targeted the identifier directly. The selected texts came from Q1 (A), Q2 (B), Q3 (H), Q4 (D, I), Q6 (E), Q7 (C), Q8 (F), Q12 (G) and Q15 (J). Other results served only for discovery. The initial result formatter failed before screening and the headings were recovered or queried again. Counts cover distinct query strings and the resulting screen once.

```text
Q1 site:arxiv.org moment matching best polynomial approximation duality Han Wu
Q2 site:arxiv.org optimal recovery bounded error linear functional Foucart inaccurate data
Q3 site:arxiv.org Gauss Lobatto quadrature higher order convex functions bounds
Q4 site:arxiv.org Gaussian quadrature quantum dynamics bath discretization time evolution Chebyshev
Q5 site:arxiv.org polynomial approximation cosine degree lower bound Hamiltonian simulation Jacobi Anger error
Q6 site:arxiv.org Chebyshev alternation theorem minimax polynomial approximation interval
Q7 site:arxiv.org principal representations moment space Chebyshev systems upper lower Dette
Q8 site:arxiv.org Chebyshev moment matching noisy moments duality polynomial approximation coefficients Wasserstein
Q9 site:arxiv.org Gilyen optimal polynomial approximations sine cosine Jacobi Anger logarithm
Q10 site:arxiv.org Gaussian quadrature error monic orthogonal polynomial Jacobi matrix survey quadrature rule
Q11 site:arxiv.org moment matching best polynomial approximation duality Wu Yang probability measures interval lemma
Q12 site:arxiv.org/abs/1806.01838 quantum singular value transformation
Q13 characteristic function bounds even moments cosine quadrature sharp upper lower discrete distribution
Q14 site:arxiv.org bounds characteristic functions moments cosine "support" extremal Klebanov
Q15 site:arxiv.org Gauss quadrature characteristic function Lanczos error bounds time dynamics matrix exponential Hermitian
```

Stopped at ten selected works. All ten were accessible and cached. No failed access was counted as an empty search. MathSciNet, zbMATH Open, Google Scholar, OpenAlex, Crossref and Semantic Scholar are **NOT COVERED** as independent databases. No forward enumeration, absence claim, priority finding or change to a novelty ledger. In particular this comparison does not settle the largest common extremizer band, classify precedents for the sharp constants, or assess the numerical replay in §5.

## Mystery ledger · ej + tt

The threshold and the sign issue have elementary explanations above. One further check separates uniform and pointwise recovery. On the exact moment model the pointwise radius is itself nondecreasing in $|t|$. For $0<s<t$, composing any approximant at $t$ with $h\mapsto(s/t)^2h$ gives one at $s$ of the same degree and no larger error. This also works in (4) for fixed raw tolerances because each penalized coefficient shrinks by $(s/t)^{2j}$. Hence the supremum is the endpoint value in both models. This deduction uses the dilation of the whole interval and may fail for a constrained family or a different error basis. The remaining band question requires control of the signs of the actual interpolation residuals beyond the derivative certificate. A change of derivative sign alone cannot settle it.
