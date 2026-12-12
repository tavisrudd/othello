# C1445 · Normal sample skewness after the preprint · 2026-12-11

Positive search only. **0 full text** reads. The strongest direct result is an exact one-step integral recursion for the signed density at every sample size starting from three. A second exact route integrates a joint discriminant density. The six-observation fits below are numerical. The ODE and the open problem located concern two different observables. No priority verdict, citation closure or change to the preprint.

## What the results give

Write $S_n=m_3/m_2^{3/2}$ with divisor $n$ in both moments. All observations are iid Gaussian. Use the signed convention even when the symbol is $\sqrt{b_1}$.

1. **Direct recursion.** Nakagawa, Hashiguchi & Ono (A), §4 (6), credit Geary (B). My specialization, with $f_5$ zero outside $[-3/2,3/2]$, is
   \[
   f_6(s)=\frac34\sqrt{\frac56}\int_{-1}^1
   f_5\!\left(\frac{\sqrt5\,s-3z+7z^3}{\sqrt6(1-z^2)^{3/2}}\right)
   \frac{dz}{\sqrt{1-z^2}}.
   \]
   Here $B(1/2,2)=4/3$. This gives the whole law as a density a.e. Three applications of (6) to the arcsine seed in D suffice. The substitution $z=\sin\theta$ removes the explicit weight for six. D gives a useful precedent for splitting the domain at the real roots of the support equation. An independent check on any proposed expression is (7) in A, the even-moment recursion from sample size $n$ to $n+1$ attributed to C. This is different from a fixed-$n$ linear recurrence in the moment index.
2. **Transform consequence, my inference from (6).** With $\phi_n(t)=E e^{it S_n}$, change variables inside the integral. For $n\ge4$,
   \[
   \phi_n(t)=\int_{-1}^1 \frac{(1-z^2)^{(n-4)/2}}{B(1/2,(n-2)/2)}
   \cos\!\left(t\frac{3z-(n+1)z^3}{\sqrt{n-1}}\right)
   \phi_{n-1}\!\left(t\sqrt{\frac n{n-1}}(1-z^2)^{3/2}\right)dz.
   \]
   Pair $z,-z$ for the cosine. The kernel integrates to one at $t=0$. This is an exact characteristic function recursion with rescaled argument. It does not establish a scalar ODE.
3. **Geometric route.** In F the joint density $h_n$ of signed skewness and raw kurtosis is a discriminant integral. My consequence is $f_6(s)=\int h_6(s,k)\,dk$ over feasible kurtosis. At six this leaves integrations over kurtosis and the fifth power sum outside the genus-two innermost period. F's elliptic result at five is for the joint law. Its open ODE problem asks about the Jarque–Bera density. G supplies a worked ODE construction for a third object, the sum of uncentered cubes without self-normalization. Neither result can be transferred by changing scale alone.

## Evidence by source

- **A · partial.** [Nakagawa, Hashiguchi & Ono, Fourier cosine series, v2](https://arxiv.org/pdf/2103.11712v2). Shared cache key `arXiv:2103.11712`, SHA-256 `56e93baf83b952111c1752db9c8e06cc841c92e8a2c9731eedffcf6c447341f2` rechecked locally. Extracted text §4 definition p. 5, support and (6)–(7) p. 7 (layout also checked), approximation setup and Figure 1 callout p. 8, references [4], [7], [8] pp. 13–14. The displayed six-sample density and CDF use truncation parameters (12,50). I use the recurrence independently of the smoothness assertion preceding it.
- **B · secondary only** for the formulas. [R. C. Geary (1947)](https://academic.oup.com/biomet/article-abstract/34/1-2/68/210256), via A p. 7 (6) and D curves 12–14 for the three six-sample approximations attributed to (8.8)–(8.10). Oxford title and [PubMed metadata](https://pubmed.ncbi.nlm.nih.gov/20287822/) via Q12. Original coefficients unchecked.
- **C · abstract/metadata only.** [H. P. Mulholland (1977)](https://doi.org/10.1093/biomet/64.2.401), Oxford published summary indexed in Q16. Leading singular terms, corrections fitted by moments and approximate CDF tables for sizes 4 through 12, including six. It explicitly traces the moment recurrence to the density recursion. For the formula itself see A (7). [Mulholland on smoothness and singularities](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/volume/388B65C4C7344CB18DB0198B7E3DF9C4?pageNum=3) · **partial**, published Cambridge volume 61 introduction extract, opening three paragraphs. Mentions interior skewness singularities. No coefficient taken from it.
- **D · partial.** [Martin Skitmore & Roy Thomas, Percentage points of √b1 for small normal samples](https://www.academia.edu/2812096/Percentage_points_of_rootb1_skewness_statistic_for_small_normal_samples), Salford 1993, indexed HTML transcription. Title, contents, opening definition, curve 1, pp. 9–10 (1)–(4) and Table 3, curves 12–14 pp. 11–13. For six, 104 splines and reported half-mass 0.499999870. They flag a coefficient discrepancy for curve 12. Use as numerical precedent only, transcription unchecked against page images.
- **E · abstract/metadata only.** [Nakagawa, Hashiguchi & Niki (2016)](https://www.tandfonline.com/doi/abs/10.1080/03610926.2013.859704), published abstract excerpt Q3 and A reference [8]. Joint density and product moments both recur in sample size.
- **F · partial.** [Steve Lawford, Exact finite-sample geometry of the Jarque–Bera statistic](https://arxiv.org/pdf/2609.29976v1), v1, web-indexed PDF text. Abstract, §3 pp. 5–6 Theorem 2 statement and Jacobian opening, Theorem 3 opening and genus discussion, p. 8 skewness marginal remark, p. 12 synthesis and Open problem 1 plus opening of 2. Theorem 2 gives the joint density for almost every pair for $n\ge4$. Open problem 1 explicitly suggests guessing a moment recurrence and asks how ODE order varies with sample size.
- **G · partial.** [Marumo, Oaku & Takemura, Powers of functions satisfying second-order linear differential equations](https://arxiv.org/pdf/1405.4451v1), v1, indexed PDF text §3.2 pp. 14–15 opening, (18), Proposition 3.5 statement. For a single standard Gaussian cube, $(27t^3D^2+(81t^2+1)D+15t)\phi=0$. Taking powers and Fourier transforming gives their order-$3n$ density equation for the sum. No minimality inference.
- **H · abstract/metadata only.** [Nakagawa, Hashiguchi & Ono, Geary-type expectation identities](https://arxiv.org/abs/2611.33832), arXiv abstract indexed Q19, 25 November 2026. Arbitrary-dimensional Mardia moments by polynomial expectation ratios. Distinct target from a signed univariate density.

## Access and reproducible query log

Shared cache list and get checked. A was local. Misses for arXiv:2609.29976, arXiv:1405.4451, arXiv:2611.33832, 10.1093/biomet/34.1-2.68, 10.1093/biomet/64.2.401 and 10.1080/03610926.2013.859704. Used web-indexed excerpts only for uncached material, with no PDF files downloaded or cache writes under the single-file instruction. Oxford B/C and Taylor & Francis E direct opens returned inaccessible via web. Their articles remain gaps. No institutional search, MathSciNet, zbMATH, Google Scholar or citing-set enumeration. Search scope was positive leads in English, no date filter. Stopped at direct recurrences, six-sample comparators and adjacent geometric and differential results.

Web search, short responses. Counts below are citation-bearing result blocks returned per query, duplicates across queries retained. Inspected selected titles and snippets for the same statistic, exact recursive integration, singularities or a nearby ODE. These are retrieval counts, not exhaustive screens. Followed Q20 to the transcription and front matter, Q29 to the volume extract, Q11 to arXiv PDF text search `skewness`, Q36 to arXiv PDF text searches `Picard`, `n = 6`, `marginal`, `differential` and §3. URLs above identify the retained sources.

```text
Q0  17  "sample skewness" "exact distribution" normal n=6 recursion
Q1  18  "distribution of skewness" normal samples exact density recursive Geary
Q2  17  "sample skewness" "differential equation" normal distribution moments characteristic function
Q3  20  "exact" "distribution of sample skewness" normal recursive density small samples
Q4  9  "sample skewness" "holonomic" differential equations normal cubes Geary
Q5  10  "sample skewness" "Mulholland" density Geary "differential" normal Nakagawa
Q6  18  "skewness" "Mulholland" exact distribution sample size six Geary integral
Q7  10  "sample skewness" "Picard-Fuchs" Segre cubic normal geometry density
Q8  6  "METR 2014–13" holonomic sum cubes normal differential equation arxiv
Q9  14  "sample skewness" "holonomic" Nakagawa sample distribution skewness equations differential Nakagawa sample skewness density
Q10  10  "sample skewness" "Geary" "Mulholland" exact distribution  skewness hypersphere density  Pearson 1930 pdf
Q11  19  Marumo Oaku Takemura powers functions differential equations arxiv
Q12  15  "The Frequency Distribution" Geary "b1" samples of all sizes pdf integral equation
Q13  15  "On the null distribution" "Mulholland" skewness 25 n=6 exact pdf
Q14  7  "skewness" "sample skewness" differential equations Nakagawa skewness density "holonomic" site:ac.jp
Q15  20  "sample skewness" "differential equations" distribution skewness Nakagawa exact finite sample skewness holonomic gradient method sample skewness
Q16  14  "distribution of √b1" "singularities" Mulholland derivative skewness normal distribution
Q17  18  "sample skewness" "characteristic function" exact distribution under normality spherical sample skewness normal integral moments geometric
Q18  12  "distribution of" "skewness" "Geary" sample n=6 density elliptic integrals coefficients exact singularities normal samples
Q19  19  "Geary-type" "sample skewness" Nakagawa arxiv
Q20  14  "Percentage points" "small normal samples" skewness spline paper integral Geary density
Q21  4  "sample skewness" "exact" Nakagawa site:arxiv.org recurrence normal distribution skewness characteristic functions
Q22  18  "skewness" "hypersphere" "distribution" sample skewness geometric level sets Geary normal skewness density sphere
Q23  11  "Segre cubic" "Picard-Fuchs" "quadric" symmetric pencil threefold sum cubes sphere
Q24  19  "sample skewness" "cubic" distribution geometry spheres "normal" skewness statistic n=6
Q25  6  "sample skewness" "singularities" density "Geary" distribution numerical spline exact percentage points normal sampled
Q26  14  "small normal samples" "percentage points" skewness algorithm Royston Pearson D’Agostino eprints pdf
Q27  12  "Geary" "skewness" "splines" √b1 sample normal Pearson numerical integration percentage points skewness
Q28  2  "skewness" "sample" "Geary" "holonomic" "sum of cubes" sample skewness normal equations 2026 arxiv density
Q29  17  "On the degree of smoothness" Mulholland singularities skewness Cambridge
Q30  13  "distribution of sample skewness" "Nakagawa" Geary 2026 exact distribution differential equation PDF sample skewness normal approximations site:ac.jp
Q31  6  "sample skewness" "Geary" "exact" normal distribution "Mulholland" 2026 Fourier series 2025 recursion
Q32  15  "sample skewness" "density" "normal" "arcsine" exact solution skewness n=4 elliptic McKay sample size five integral distribution
Q33  0  "sample skewness" "holonomic" characteristic function saddlepoint cubic ordinary differential equations "skewness" n=6 site:arxiv.org
Q34  6  site:arxiv.org Lawford "sample skewness" "Gaussian" skewness distribution exact sphere 2026
Q35  20  Lawford "sample skewness" "n=6" density geometry sample exact skewness distribution normal sample size six
Q36  19  "Lawford" "Jarque-Bera" geometry arxiv elliptic Gaussian 2026
Q37  12  "cubic-quartic polynomial image" arxiv Lawford
Q38  18  "Lawford" exact distribution sample skewness preprint "skewness" geometry Picard-Fuchs
```

Supplement, same date. A further combined web search used `"skewness" "differential equation" sample skewness exact density normal samples Geary recurrence Mulholland differential equations b1` and `"sample skewness" "recurrence" exact moments distribution density skewness normal six Nakagawa Geary D-finite`. The opening excerpts led back to E and the [technical report for G](https://www.keisu.t.u-tokyo.ac.jp/data/2014/METR14-13.pdf#page=16) and a [Wiley secondary excerpt](https://catalogimages.wiley.com/images/db/pdf/0471743917.01.pdf#page=194) attributing spline formulas to Geary. Snippets only, no new mathematical input. Verify what is approximated in the original. The algebraic comparison for five was also checked in the [Brandhorst–Hashimoto published PDF](https://numdam.org/item/10.5802/ahl.88.pdf#page=15) via the web PDF index, search `70a`, §6.4 p. 799, table and Mukai model. Partial only. The real twist is essential for the statistical cycle.
