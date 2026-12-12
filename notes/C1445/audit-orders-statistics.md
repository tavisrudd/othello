# C1445 · Statistics and moment order · 11 December 2026

**3 new full texts** (two articles and one conference report). Earlier reads excluded. Exact even moments at arbitrary fixed sample size, their Gaussian reduction and computation by changing sample size are established antecedents. At three and four even the optimal recurrences follow immediately from earlier laws. In the texts checked here I found no general fixed-size optimality result. This is bounded evidence only.

**Test.** For iid normal observations write $T=m_3/m_2^{3/2}$ (divisor $n$), $a_k(n)=E[T^{2k}]$. Compare the least shift width $\lfloor(n-1)/2\rfloor$ in $k$, one more nonzero term than that width, and least coefficient degree $\lceil n/3\rceil+\lceil n/2\rceil-2$ even allowing more shifts. The last is also the target linear density order on each regular interval. Internal targets **partial**, 51f48c5ec, 2026-12-11-minimal-differential-order.md §§1,9 and 2026-12-11-moment-order-and-five.md §1 opening theorem. Translations, specializations and implications below are mine.

## Direct reads

All three cache misses before download. Keys below with SHA-256 rechecked against shared PDFs.

1. **F · full text**. R. A. Fisher, [1930 paper, Adelaide reprint 83](https://digital.library.adelaide.edu.au/items/469a4a37-cc78-4b92-be35-0e03c4a309d7), author’s note and pp. 16–28, all 14 page images. Royal Society PDF 403. `10.1098/rspa.1930.0185` `77e67df255bf40548b4a52af82a65172db12ee79752e86db760fc854d1ea2ef5`.
   * §§1–2 give $\gamma_n=\sqrt{n(n-1)}T/(n-2)$. In (1) p. 18 the multiplier of $\gamma_{n-1}$ is $n(n-3)\sin^3\theta/[\sqrt{n-1}(n-2)^{3/2}]$. Thus raising to $2k$ retains the same power at size $n-1$ for $n>3$. Section 4 pp. 20–22 works out powers two, four and six. Rescaling gives $a_1=6(n-2)/[(n+1)(n+3)]$ and $a_2=108(n-2)(n^2+27n-70)/\prod_{i=0}^4(n+1+2i)$.
   * §5 pp. 26–28 already gives the general fixed-$n$ conversion. Take $r=3k$ in the multiplier on p. 26 and undo the sample cumulant scaling. For standard normals this gives $a_k=n^{3k}E[m_3^{2k}]/\prod_{i=0}^{3k-1}(n-1+2i)$. The differential symbols on pp. 27–28 act on a joint transform. They give no least scalar order for the density or its characteristic function.
   * §3 p. 20 (3) and the general even moment give $a_k(3)=2^{-k}(1/2)_k/k!$, hence $2(k+1)a_{k+1}=(k+1/2)a_k$. The arcsine density already implies order one.
2. **B · full text**. K. O. Bowman and L. R. Shenton, [1992 published article](https://www.ism.ac.jp/editsec/aism/pdf/044_4_0781.pdf), pp. 781–798 including appendix, Poppler extraction with noisy mathematical OCR, (5.2) checked on p. 791 image. `10.1007/bf00053406` `f5ac2fba590d9d0e8c2a31df5dc74e13635ca4d5a90f4ebdaa3d7719042e5dbf`. Sections 1, 5–6 explicitly recognize normal independence. With $D_j=\partial_{t_j}$, (5.2) computes F’s numerator moment by applying $(D_3-3D_2D_1+2D_1^3)^{2k}$ to $(E\exp(\sum_{j=1}^3 t_j X^j/n))^n$ at zero, interpreted formally. The operator power grows with $k$. The numerical recursion on p. 788 concerns the inverse-sample-size expansion (4.2) for uniform sampling.
3. **J · full text**. 中川重和, 橋口博樹, 仁木直人, [2013 JFSSA report 10035](https://www.jfssa.jp/taikai/2013/table/pdf_01/1-50/10035.pdf), single page read as image. `JFSSA:2013-10035` `39c3a5f14798535c104fdeadf81233297c08bddf16c60a62c88621c5a3d2abad`. In §2 their $s_n=T$, their $T_n$ is Jarque–Bera. In the recurrence **below** Theorem 1 (1) take $s=0,r=k$. The $i=0$ term alone gives
   \[
   \left(\frac n{n-1}\right)^k
   \frac{B(1/2,3k+(n-2)/2)}{B(1/2,(n-2)/2)}a_k(n-1).
   \]
   This positive coefficient also follows from F (1)–(2) after rescaling. The last display gives exactly F’s three-sample seed. Thus both algorithms move in $n$.

## Earlier coverage and remaining gaps

* Internal **partial** reads at 51f48c5ec of 2026-12-11-distribution-audit.md opening and additional primary reads, audit-modern-statistics.md opening, signed marginal and open problems. These already cover size recursion and Gaussian reduction. The joint test’s order question is separate.
* **L · partial here**. [S. Lawford, preprint v1](https://arxiv.org/pdf/2609.29976v1), historical lines 66–74, p. 8 Corollary 2 (12) and proof, bibliography entry for the bivariate model. Shared `arXiv:2609.29976` `23469c802029574a20cd16b40a9853a3cdaf3278a8b26e94b9cb362aa75ec63a`. **McKay 1933 · secondary only** for published (36) through L p. 8, [JSTOR record](https://www.jstor.org/stable/2332278) Q28 metadata, original behind access screen. In (12) put $x=3t^2/4$. Integrating the hypergeometric series against $x^{k-1/2}$ on $[0,1]$ and summing at one gives $a_k(4)\propto (4/3)^k\Gamma(k+1/2)^2/[\Gamma(k+5/6)\Gamma(k+7/6)]$ with constant independent of $k$. Hence the ratio is $(4/3)(k+1/2)^2/[(k+5/6)(k+7/6)]$. The Gauss equation gives order at most two and the logarithm at zero excludes rational logarithmic derivative. I infer these consequences directly from the formula.
* **abstract/metadata only, each**. Published summaries from indexed publisher snippets, no PDF or hash. [Shenton and Bowman 1971](https://doi.org/10.1111/j.2517-6161.1971.tb01531.x) Q29 Oxford summary and keywords describe computerized moments of moments. [Shenton and Bowman 1977](https://doi.org/10.1080/01621459.1977.10479940) Q22 abstract specifies an approximate skewness marginal. [Joint recurrence article](https://doi.org/10.1080/03610926.2013.859704) Q1 abstract explicitly says sample size. Last two publisher PDFs returned 403. Oxford access limited here to indexing. [Williams 1935](https://eurekamag.com/research/025/094/025094202.php) Q27 published record, database Summary mentions exact moments for table checking, article unverified.
* **partial**. Bowman and Shenton, Moment techniques, chapter 7, [indexed scan](https://www.hep.uniovi.es/sscruz/Goodness-of-Fit-Techniques.pdf#page=317), edition unverified. Only Q2 pp. 279–280, 288 and Q8 p. 289 (7.6b) snippets. Two-index coefficient recursion visible, scope unresolved. PDF 404. **abstract/metadata only** for J’s [2012 predecessor](https://www.jfssa.jp/taikai/2012/program/program.html), exact title row 標本歪度尖度分布の同時モーメント and J ref. [2] p. 288 citation. Report link id 00173 failed DNS. No hashes for either.
* No separate relevant author identified under literal “Ron” in the screened prefixes. MathSciNet, Google Scholar and zbMATH NOT COVERED. No inference about inaccessible texts, later versions or unexamined search tails.

## Search record

Web search, 11 December local, one query each, medium response. Screened 333/582 returned blocks including duplicates, first ten or all if fewer, first 92 characters of title/header, then selected snippets. Retained normal sample skewness laws, exact or recursive (including joint) moments, symbolic algorithms and possible order claims. Excluded unrelated statistics, generic normality tests and simulations without a relevant formula signal. Counts are screened/returned citation blocks, Q32 explicit empty response. Q1 diagnostic exceeded the output bound printing string indices, discarded and replaced by bounded fields from the saved response.

```text
Q1 10/24 "moments of" "sample skewness" recurrence Shenton Bowman exact moments normal distribution Ron
Q2 10/21 "Shenton" "Bowman" "moments" power sums distribution b1 skewness normal sampling pdf
Q3 10/17 "Ron" "sample skewness" moments exact normal recursive algorithm skewness
Q4 10/19 "sample skewness" "symbolic" exact moments algorithm recurrence computer algebra
Q5 10/20 "sample skewness" "differential equation" holonomic exact distribution order normal density
Q6 10/22 "sample skewness" "recurrence" polynomial moments fixed order normal Nakagawa Fisher
Q7 10/10 "Bowman" 1992 "781" shenton moments doi 44 781
Q8 10/18 "Moment" "Techniques" "Bowman" Shenton goodness fit DOI 279 1986
Q9 10/18 "Ron" "skewness" moments normal sampling exact distribution b1 Ron Shenton Fisher
Q10 10/22 "moments of" "skewness" Fisher random sampling normal higher powers Thiele Pearson 1930 b1 coefficients
Q11 10/20 "moments" "skewness" "recursion" exact moment generating function normal samples symbolic Maple Mathematica cumulants skewness statistics
Q12 10/19 "the moments of the distributions for normal samples" Fisher PDF adelaide
Q13 10/19 "sample skewness" "Ron" skewness sample coefficient distribution Ron moments Nakagawa Ron
Q14 2/2 "skewness" "Shenton" normal sampling "moments" exact moments √b1 algorithm distribution b1 site:osti.gov
Q15 10/18 "exact moments" "sample skewness" moments normal skewness symbolic computation formula "moments" skewness and kurtosis
Q16 10/12 "sample skewness" "holonomic" recurrence generating function minimal order skewness distribution moments "differential" sample
Q17 4/4 "The moments of the distribution for normal samples of measures" Fisher site:adelaide.edu.au OR site:archive.org OR site:royalsocietypublishing.org
Q18 10/21 "The moments of the distribution for normal samples" pdf Fisher full text 1930 0185
Q19 10/19 "Shenton" "Bowman" skewness "joint" sampling 1977 normal b1 pdf
Q20 10/12 "sample skewness" "even moments" normal distribution recursive relations moments skewness Fisher "b1"
Q21 4/4 "sample skewness" "recurrence" "differential order" "moment" Jarque Bera 2026 recurrence polynomial
Q22 10/19 "A bivariate model" "Shenton" "Bowman" moments 1977 DOI b1 b2 normal sample moments pdf
Q23 10/13 "sample skewness" "recurrence" symbolic "moments" Nakagawa "algorithm" Hashiguchi product moments PDF exact expression
Q24 10/19 "skewness" "moments" "normal samples" exact sample moments "b1" higher moments Geary algorithm distribution kurtosis skewness recurrence Fisher moment coefficients
Q25 10/22 "skewness" "distribution" "normal samples" "moments" Fisher Pearson 1931 McKay four samples distribution b1 exact density pdf
Q26 10/15 "Ron" "sample skewness" distribution exact density skewness polynomial "normal" skewness author Ron sample kurtosis
Q27 10/19 "Note on the sampling distribution" "where the population is Normal" skewness beta recurrence
Q28 10/18 "The distribution" "samples of four from a normal universe" McKay pdf beta hypergeometric
Q29 10/18 "Sampling Moments of Moments Associated" Shenton pdf Bowman recursion 1971 moments of moments abstract
Q30 10/19 "moments" "distribution of skewness" exact expression recurrence "symbolic" coefficients normal model Fisher b1 b2 sample Maple
Q31 10/18 "sample skewness" "P-recursive" OR "D-finite" OR "holonomic gradient" OR "Picard-Fuchs" normal skewness moments polynomial recurrence
Q32 0/0 "Shenton" "Bowman" "moments of" skewness "b1" "recurrence" numerical higher moments "normal sampling" polynomial higher pdf n sample skewness
Q33 10/10 "skewness" "normal samples" "exact moments" sampling "b1" "algorithm" recurrence exact symbolic small samples Mathematica Maple REDUCE
Q34 10/15 "標本歪度" "モーメント" 漸化式 正規分布 高次モーメント 微分方程式 中川
Q35 10/12 "skewness" "moments" normal skewness "Ron" "Shenton" sampling distributions of measures of skewness Ronald Fisher exact moments recurrence
Q36 10/21 "moments of sample skewness" "normal" exact power cumulants recurrence "skewness" exact formula Jarque-Bera theorem moments
Q37 3/3 "標本歪度尖度分布の同時モーメント" site:jfssa.jp 2012
```

Crossref DOI lookup only, title and DOI fields, first matching record. `/works?query.bibliographic=Some exact expressions for the mean and higher moments of functions of sample moments Bowman Shenton 1992&rows=2` and `/works?query.bibliographic=The moments of the distributions for normal samples of the departures from normality Fisher&rows=2` each returned two. Direct access by links above. No search negative based on lookup failures.
