# C1445 · Geometric antecedents of the all-size reconstruction · 2026-12-11

**0 full text reads, 7 partial reads of primary preprints.** Positive comparisons only. The simplex cubic, its complete real critical spectrum and Morse indices, the local singularity types with analytic multipliers, and the determinant form of a period system all have substantive precedents. The comparison to make at the level of the reconstruction is much narrower. It concerns the explicit $n-2$ weighted densities, the simple critical factors, and how one normalized vector per orbit determines the entire real restart from that same system. No priority verdict or change to a ledger.

Local comparison inputs, separate from the literature count, are sampling-literature.md (whole note, Git blob 9938d8ac57af392e23fceba65033181e997feeee) and 2026-12-11-full-distribution.md (partial, §2, §4 through the central slope, §6 through §6.5, blob 0a6946e9a41cf4474ee4178d373813874f22fcf4). No inherited source reads. Write $p_j=\sum y_i^j$, $p_1=0$, $p_2=1$, $T=\sqrt n\,p_3$. Translations and deductions below are mine.

## 1. The identical cubic and its critical data

- **F · partial** · [D. J. F. Fox, Harmonic cubic homogeneous polynomials](https://arxiv.org/pdf/1905.00071v5), arXiv:1905.00071v5, §10 pp. 42–43 Example 10.2 and Definition 10.4 (10.6–8), p. 45 Lemma 10.8 statement and proof opening. His simplicial frame in dimension $n-1$ has vectors opposite to $w_i=\sqrt{n/(n-1)}(e_i-\mathbf1/n)$, here $e_i$ denotes a coordinate vector. The harmonic projection terms sum to zero by centering. In the sign convention with $w_i$, the sum of the cubes of the inner products is $nT/(n-1)^{3/2}$. This identifies the type A harmonic up to scale and sign, independently of the normalization of the frame polynomial.
- **C · partial** · [Czapliński, Raasch & Steinberg, Real eigenstructure of regular simplex tensors](https://arxiv.org/pdf/2203.01865v2), arXiv:2203.01865v2, p. 1 opening abstract, p. 17 Theorem 10(ii) (30–31). Set their dimension to $n-1$ and degree to 3. Every eigenvector is a normalized sum over a nonempty proper subset of the frame. The eigenvalue is $n(n-2k)/((n-1)^{3/2}\sqrt{k(n-k)})$. Rescale as in F to get exactly $t_k$, including the balanced zero. Subset choice gives $\binom nk$ signed-sphere points. Complementation gives the antipode, so projectivizing pairs opposite signs.
- **W · partial** · [Lei Wang, Regular simplex tensors](https://arxiv.org/pdf/2609.34197v1), arXiv:2609.34197v1, p. 14 (28–29), p. 19 Lemma 24(1) (45), §5.3 p. 22 Lemma 28, §5.5.2 pp. 25–26 (69–70), (72–77) and sign conclusion. Model (29) at $m=3$ is exactly our constrained $p_3$. His two entries $a,b$ are $r/\sqrt n,s/\sqrt n$. The projected blocks have eigenvalues $2a-\alpha,2b-\alpha$ with multiplicities $k-1,n-k-1$ apart from the two normals. Since $\alpha=p_3=a+b$, multiplying by $3\sqrt n$ gives $\pm 2c_k$. Thus even the Hessian scale in §4 is accessible from this optimization calculation.
- **B · partial** · [Basu & Riener, Vandermonde varieties, mirrored spaces, and the cohomology of symmetric semi-algebraic sets](https://arxiv.org/pdf/1812.10994v4), arXiv:1812.10994v4, §1.2.5 pp. 11–13 definition, Remark 3, opening of Theorem 5 and sphere discussion (1.12). The level is their degree-three Vandermonde variety with target $(0,1,t/\sqrt n)$ inside their degree-two sphere. Remark 3 explains the elementary symmetric coordinates. The topology of a chamber quotient alone does not supply the coarea weight.

## 2. Two different discriminants

**P · partial** · [Perminov & Shakirov, Discriminants of Symmetric Polynomials](https://arxiv.org/pdf/0910.5757v1), arXiv:0910.5757v1, pp. 10–12 cubic setup and derivatives, (45–50), especially the product (50).

Here is a way to read off the critical factors directly from (50). For unrestricted $x$, write $z=\sum x_i/n$, $y=x-z\mathbf1$. Introduce the auxiliary homogeneous cubic
\[
 F=p_3(y)+A z p_2(y)+nB z^3.
\]
Its coefficients in P's order are $1,(A-3)/n,(B+2-A)/n^2$. The bracket indexed by $m$ in (50) becomes
\[
 \frac{B(n-2m)^2+(4A^3/27)m(n-m)}{n^2}.
\]
For example set $A=-3t/2,\ B=t/2$. For $t\ne0$ the $z$ derivative forces $p_2(y)=nz^2$, and in the chart $z=1$ the equation forces $p_3(y)=nt$. These are the radius-$\sqrt n$ coordinates of §2. There is no extra projective singular point at $z=0$, since stationarity there would give all $y_i^2$ equal with sum zero. For $0<m<n$ the bracket is now
\[
 \frac{t\,m(n-m)}{2n^2}(t_m^2-t^2).
\]
Discard the common parameter factor **before** taking the union of roots. The pencil degenerates at zero because it loses $z$, while the balanced factor still detects the true zero for even $n$. The endpoint indices $m=0,n$ give just $B$. Pair $m$ with $n-m$ and take distinct roots to recover §6.1's finite set. P's powers $\binom nm/2$ per index and the extraneous factor make the full discriminant quite different from $\det\mathcal B$. This is an auxiliary singular-cubic test, not an identification of periods of the projective cubic with the law.

## 3. A period system that really applies to the sphere

**T · partial** · [Susumu Tanabé, Transformée de Mellin des intégrales-fibres](https://arxiv.org/pdf/math/0011024v2), arXiv:math/0011024v2, §1 pp. 6–8 (1.8.1), Theorem 1.4 (1.10.1–3) and proof through the concluding matrix remark.

On the complex hyperplane $\sum X_i=0$ take the map $(p_2,p_3)$ of degrees 2 and 3. For $n\ge4$ the zero fibre is an isolated complete intersection singularity. Indeed the quadric is irreducible and does not divide the cubic (evaluate on $(1,\omega,\omega^2,0,\ldots)$ for a primitive cube root). Dependence of the two differentials off zero implies at most two coordinate values, impossible with both sum and sum of squares zero. The real sphere slice is $(n,nt)$, up to weighted dilation into a local family. On regular compact real fibres the residue integral (1.8.1) has the coarea interpretation with compatible orientation, up to constant normalization since the first gradient has constant length on the sphere.

T gives the form $d(AI)=\text{matrix-valued one-form}\cdot I$ and critical set $\det A=0$. This is a close structural precedent for $(\mathcal BY)'=\mathcal CY$. Restriction to the slice alone does not exhibit the particular $n-2$ densities, prove that they form a basis of any full period space, or select the physical real cycle after a crossing. In comparing symmetry sectors remember that a permutation acts by its sign on the ambient volume form even for symmetric numerators. No minimal-rank inference. The $n=3$ arc law can be treated directly.

## 4. The real crossing has a strong local antecedent

**K · partial** · [Kastner, Schnetz & Schreiber, Nonanalyticities of the entropy induced by saddle points of the potential energy landscape](https://arxiv.org/pdf/0803.1550v2), arXiv:0803.1550v2, §3 p. 4 (5–7), pp. 7–8 Proposition 1 and Theorem 1 (26–32) including convergence discussion and addition over saddles, Appendix A pp. 21–23 index split and end of (A.14) through (A.15).

K separates an analytic multiple of each universal singularity from an analytic background. Put $N=n-2$, negative index $q=n-k-1$, positive index $p=k-1$, $x=Nv=t-t_k$. Equation (5) uses $\delta(V-Nv)$, so evaluate at $v=x/N$ without another Jacobian. In (26) the powers of $N$ then cancel, and $|\det(H/2)|^{1/2}=c_k^{N/2}$. Summing over the orbit and dividing by sphere area gives exactly $K_k$. An analytic weight supplies its value at the point in the leading term, hence $E_k$ componentwise.

| K (27) in these coordinates | Comparison to §6.4 |
|---|---|
| $q$ even, $(-1)^{q/2}x_+^\nu$ | Right term if $N$ odd. For even $N$ subtract the analytic polynomial $(-1)^{q/2}x^\nu$ to get the left term with sign $(-1)^{p/2}$. |
| $N,q$ odd, $(-1)^{(N-q)/2}(-x)_+^\nu$ | Left term directly. |
| $N$ even, $q$ odd, $(-1)^{(q+1)/2}x^\nu\log|x|/\pi$ | Same sign as $(-1)^{k/2+\nu}$. Rescaling the logarithm adds only an analytic term. |

Here powers with exponent zero denote sided indicators. The table also explains the **complex** phase. Physical left minus upper continuation of a right power contributes $-(-1)^{q/2}e^{i\pi\nu}=i^p$. A left power contributes $(-1)^{p/2}=i^p$. In the log case the multiplier is $-i(-1)^{\nu+(q+1)/2}=i^p$. Analytic multipliers continue unchanged. Thus (4)'s phase follows from the local shapes, even before using the differential system.

Keep the independent proof in §6.2–3. K uses an analytic Jacobian in the convergence argument, and Morse nondegeneracy alone would not guarantee an analytic background. Also check (30–31) before importing higher coefficients. For $N,q$ odd its displayed sign uses the positive block $I_2$ with powers of **signed** $v$. For a pure negative-block quadratic weight, on $x=-h$ the negative squared radius is $h$ times a positive beta variable in the correction integral. That gives a positive ratio to the unweighted singular term, whereas a literal $v$ with $I_2=0$ gives a negative ratio. This is a possible sign discrepancy in the indexed v2 formula, not a reliance on it. The table uses (26–27) only. The practical distinction is that (30) asks for chart coefficients, whereas §6.3 computes the whole multiplier from the rank-one residue and $E_k$, including the nilpotent case.

## Retrieval record

English web search, short responses, no date restriction, 11 December 2026 Vancouver. 192 citation-bearing result blocks across 14 queries, retaining duplicates. Counts are retrieval sizes. Inspected titles of the first seven blocks or all if fewer, extending to all titles for Q0–3, and selected snippets for identification. Manual selection favored an identical constrained power sum, explicit spectrum or Hessian, parameterized symmetric discriminant, residue system for complete intersections, or signed real density formula with analytic coefficient. No exhaustive metadata or full-body screen. Q0 → K, Q1 → C,W, Q3 → B, Q9 → T, Q11 → F, Q12 → P. Other queries supplied no evidence used here.

~~~text
Q0  19  Kastner Schnetz Schreiber nonanalytic density of states Morse saddle analytic Jacobian universal arxiv
Q1  19  regular simplex tensor eigenvectors critical points Hessian third order simplex cubic sphere arxiv
Q2  20  Gauss Manin connection affine sphere complete intersection polynomial restricted to quadric Picard Fuchs equations Tanabe
Q3  20  Vandermonde varieties power sums sphere Morse function third power sum Arnold symmetric polynomials arxiv
Q4  18  "Gauss-Manin" "sphere" polynomial integrals Gelfand Leray functions sphere Petrov module quadrics
Q5  13  "Gauss-Manin" "power sums" symmetric polynomials periods discriminant type A Coxeter cubic Picard Fuchs
Q6  13  "Picard-Fuchs" "sum of cubes" sphere cubic symmetric periods discriminant hyperplane arrangement
Q7  18  "Picard-Lefschetz" real cycles Morse "density of states" analytic continuation vanishing cycle real locus
Q8  10  site:arxiv.org sphere diffusion elementary symmetric polynomials roots generator Brownian motion Bakry discriminant symmetric group
Q9  10  site:arxiv.org "Gauss-Manin" quasihomogeneous complete intersections Tanabe discriminant integrals fibre
Q10  10  site:arxiv.org Picard Fuchs systems homogeneous complete intersection singularities Gauss Manin Greuel Gelfand Leray
Q11  6  site:arxiv.org Fox simplicial harmonic cubic polynomials regular simplex critical points idempotents
Q12  10  site:arxiv.org type A symmetric polynomials sphere quotient spherical Laplacian discriminant Dyson diffusion elementary symmetric functions
Q13  6  site:arxiv.org "real" "vanishing cycle" analytic continuation Morse oscillatory integral Picard Lefschetz real level sets Vassiliev
~~~

All seven links pin the version visible in the web PDF index. Shared litcache.py get on each listed arXiv key without the version suffix returned not cached. Indexed extracts only, no PDF downloads, cache writes or local hashes. Direct index opens used https://arxiv.org/pdf/ followed by the unversioned identifier, line 1 for all seven. Additional open lines and literal index find strings follow.

| Source | Lines requested beyond 1 | Find strings |
|---|---|---|
| K | 785, 530, 1900 | none |
| W | 1580, 850 | odd, Proof of Lemma 28 |
| C | none | odd, Theorem 10 |
| B | 668 | Morse |
| F | 4970 | simplex |
| P | none | r = 3, C111 |
| T | 408 | discriminant |

No promoted source failed indexed access. PDF layout, later versions and published counterparts were not verified. MathSciNet, zbMATH, Google Scholar, non-English query variants and citation graphs were not covered. No empty-set inference. Stopped at the positive comparisons above within the timebox. A remaining comparison would be an explicit reduction of T's period matrices to this symmetry sector and a check for the same real-cycle prescription in that basis. No claim of absence follows from this audit.
