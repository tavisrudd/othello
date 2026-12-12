# C1445 · Modern statistics audit · 11 December 2026

**2 external papers read at full text**, both v1 preprints, 28 pages in total. Lawford gives the same signed law at three and four and an exact route to the marginal at every larger size. Nakagawa, Hashiguchi and Ono give exactly the Gaussian ratio behind the even-moment seeds. Neither text supplies the fixed-size skewness system and real crossing rule, or the six-sample reduction. Neither of Lawford’s two open problems is solved by substituting the signed law. This is a comparison of specified texts only. No priority verdict, citation closure or change to any claim.

## Primary texts and versions

* **L · full text**. Steve Lawford, [Exact finite-sample geometry of the Jarque–Bera statistic](https://arxiv.org/pdf/2609.29976v1), arXiv:2609.29976v1, 24 September 2026. Shared key `arXiv:2609.29976`, SHA-256 `23469c802029574a20cd16b40a9853a3cdaf3278a8b26e94b9cb362aa75ec63a`. Read pp. 1–14, including §§1–6, tables, captions, appendices A–B and references. Rechecked layout of Theorem 3 and (12). No supplementary scripts or unpublished revision examined.
* **N · full text**. Shigekazu Nakagawa, Hiroki Hashiguchi and Yoko Ono, [Geary-type expectation identities for Mardia’s sample skewness and kurtosis](https://arxiv.org/pdf/2611.33832v1), arXiv:2611.33832v1, 25 November 2026. Shared key `arXiv:2611.33832`, SHA-256 `4a05a4a1ca1feac5f09c1e82b83a92cf8f266f2aa08c9c481819e0d581670081`. Read pp. 1–14, §§1–5, tables, captions and references.

Both were shared-cache misses by unversioned ID. Retrieved versioned arXiv PDFs through the shared cache workflow, read the Poppler extractions and rehashed the PDFs. Checked arXiv submission histories and PDF headers. No graphical measurements used.

Internal comparison only, excluded from the paper count. **sampling-literature.md · full text**, 11 December, especially A, F and H and access log. **2026-12-11-full-distribution.md · partial**, same date, §§1–4, §5 local basis and §5.1 substitution and finite part, §6 theorem, §6.1 determinant and order, end of §6.3, §§6.4–6.6 and §8 fourth moment. Below, D denotes that note. Equation references belong to the indicated text. Comparisons and checks below are mine.

## Direct overlap with the signed marginal

1. **Same normalization.** L §1 (1), §2 Lemma 1, Proposition 1 (2) and Lemma 2 (3), pp. 1–3. With unit centered residuals \(u\), write \(p_j=\sum u_i^j\). D uses \(X=\sqrt n\,u\), hence \(T=S_n=\sqrt n\,p_3\) with both moments divided by \(n\). Raw \(K_n=np_4\). L already gives the extreme directions and \(|T|\le(n-2)/\sqrt{n-1}\). L’s statistic \(J=n[T^2+(K_n-3)^2/4]/6\) also needs kurtosis. L §5 Proposition 6 (16), pp. 10–11, integrates the joint density around an ellipse. Marginalizing over kurtosis loses precisely that information.
2. **Low orders coincide.** L §4.1 Proposition 3 and following display, p. 7, give \(f_3(t)=1/(\pi\sqrt{1/2-t^2})\). L §4.2 Theorem 4 (10)–(11), Remark 2 and Corollary 2 (12), pp. 7–8, give
   \[
   f_4(t)=\frac{K((k_3-k_2)/(k_3-k_1))}{\pi\sqrt{k_3-k_1}}
   =\frac{{}_2F_1(1/3,2/3;1;1-3t^2/4)}{2\sqrt3}
   \]
   for \(0<|t|<2/\sqrt3\), with \(k_i\) the ordered roots of L’s cubic in kurtosis. This is D §6.6 with identical normalization. L specifies the endpoint limit and logarithm at the node. D’s finite part follows immediately from (12) since \(\log27-\log(3t^2/4)=2\log(6/|t|)\), giving \(\log(6/|t|)/(2\pi)\) to constant order. Credit the formula even when deriving it independently. **McKay (1933) · secondary only**, published paper as cited by L pp. 8, 14, specifically (36) via L’s proof of Corollary 2. Original unverified.
3. **All sizes by integration.** L §3 Lemma 3 (7), Theorems 2–3 (8)–(9), Remark 1, pp. 5–6. Write \(P\) for the monic polynomial with residual roots and power sums fixed by Newton identities. L’s \(f_n(a,b)\) is joint in \(p_3,p_4\). Its scaled version is \(h_n(t,k)=n^{-3/2}f_n(t/\sqrt n,k/n)\). My consequence for D’s scalar density, a.e. for \(n\ge4\), is
   \[
   f(t)=\int h_n(t,k)\,dk
   =\frac{\Gamma((n-1)/2)}{\pi^{(n-1)/2}}
   \int_{\substack{p_1=0,\ p_2=1,\ p_3=t/\sqrt n\\P\text{ has all roots real}}}
   \frac{dp_4\cdots dp_n}{\sqrt{\operatorname{Disc}P}}.
   \]
   The factor is \(1/(\sqrt n Z_n)\). At six it is \(3/(4\pi^2)\). Integrating \(p_6\) first gives generically a genus-two Lauricella period with **two** outer variables \(p_4,p_5\) for the marginal. L §6 p. 12 discusses **one** outer integral for the joint density at six. Its caution about preservation of hypergeometric form does not rule out D §5.1 (8), a Gauss function with parameters \(1/6,5/6;1\) for **minus the marginal derivative**, followed by one quadrature. L §4.3 Theorem 5 (15) and Fig. 1b concern the joint density and its collision curves.
4. **Differential structure.** L uses elementary symmetric functions to change coordinates. D (1) instead differentiates their weighted pushforwards at fixed \(n\). D §§6–6.5 give \(n-2\) components, scalar order at most \(n-2\), and real corrections (4) at \(t_k=(n-2k)/\sqrt{k(n-k)}\). Upper continuation needs the real correction multiplier \(\cos(\pi(k-1)/2)\) on the normalized local solution. D §6.4 distinguishes one-sided powers and logarithms, including their analytic factors. At six D §§1,3–5 reduce to \((Ag')'+Bg=0\) for \(g=f'\), \(A=t(t^2-1/2)(t^2-16/5)\), \(B=(35t^3-40t)/9\). The right slope at zero is \(-5/12\), the inner slope at \(4/\sqrt5\) is \(-5/36\), and \(g\) has log coefficient \(5/(9\pi)\) and a common finite part across \(1/\sqrt2\). L §2 Proposition 2 (5)–(6) has the same endpoint exponent \((n-4)/2\) from the sphere dimension, but counts both signs for \(J\) and uses its Hessian. L §4.2 Propositions 4–5, pp. 9–10, classify \(J_4\), including a log at a tangency and a step at the node. The signed marginal has its log at zero. **Mulholland (1970, 1977) · secondary only for each**, published papers listed L p. 14, via L pp. 2, 4–5, 10, 12, especially 1970 §§2–3 and the 1977 application to signed skewness. Earlier local singularity results remain a direct-comparison gap.

## Two qualifications to L v1

* **Theorem 3(iii), p. 6.** Distinct critical points need not give unique extremal heights. For six take \(R=z^2(z^2-1/4)^2\), compatible with \(p_1=0,p_2=1\). Its five simple critical points are \(0,\pm1/2,\pm1/\sqrt{12}\). The three minima equal zero, both maxima equal \(1/432\). Every strictly intermediate height cuts six real roots. The index set excluding both endpoint heights is empty here, although (9) expects three indices. By (ii) the integral diverges at the tied endpoints. Use (9) generically with unique active endpoints. This exception does not compromise (8) a.e.
* **Open problem 2, p. 12.** The claim of a positive-dimensional minimum set for every \(n\ge6\) fails at six. If \(p_3=0\), each \(|u_i|^3\le\sum_{j\ne i}|u_j|^3\le(1-u_i^2)^{3/2}\). Hence \(u_i^2\le1/2\) and \(p_4\le p_2/2=1/2\). At \(K_6=3\) equality forces each nonzero square to equal \(1/2\). Exactly 30 ordered placements of \(+1/\sqrt2,-1/\sqrt2\) occur. These isolated minima are degenerate since the Hessian of a sum of two squares at their common zero has rank at most two on a four-sphere. They have three distinct coordinates, so are regular for signed skewness. D’s 20 central critical directions instead have \(K_6=1\), hence \(J_6=1\). This separates the two classification problems even on the slice \(T=0\).

L §6 **Open problem 1** asks for deterministic evaluation, differential order in \(n\) and possible first-order moment recurrences for the **Jarque–Bera** law. Its proposed moment guessing overlaps in strategy with D (3), §6.5. L §5 Table 2 and discussion use Gaussian homogeneous moments, with simulated quantiles for \(n\ge6\) in Table 1. **Open problem 2** asks about \(J\) and \(h_n\). Neither asks for D’s scalar signed marginal.

## Exact moment overlap

N §1 (1) p. 2, §2 (2)–(13), Theorems 1–3 pp. 3–5. At dimension one \(b_{1,1}=T^2\), \(D_{\rm det}=m_2\), \(N_{1,1}=m_3^2\). Thus for standard centered Gaussian residuals \(Y\),
\[
 E[T^{2r}]=\frac{E[m_3^{2r}]}{E[m_2^{3r}]}
 =\frac{n^r E[(\sum Y_i^3)^{2r}]}{\prod_{j=0}^{3r-1}(n-1+2j)}.
\]
The second equality is my specialization using the chi-square radial moment, exactly D §6.5 including the seeds needed from \(n=9\). N (18) p. 7 gives \(6(n-2)/((n+1)(n+3))\) at dimension one, hence \(8/21\) at six. Symmetry and bounded support make all these moments sufficient for the signed law. Equivalently a density \(q\) of the square gives \(f(t)=|t|q(t^2)\) a.e. N does not propagate these moments in the index as D (3) does, or extract density germs. N §§3–4 (16)–(31) treat dimensions two and three and approximate calibration. N §5 p. 12 suggests general-dimensional variance and third central moment formulas. **Geary (1933) · secondary only**, published article via N (1) and p. 13. **Nakagawa, Hashiguchi and Niki (2016) · secondary only**, published article via L pp. 2, 11–12, 14 and N pp. 12, 14 for recurrences in sample size. Neither original checked.

## Additional leads and access

All lookups 11 December local time. Metadata below came from HTML or indexed snippets, without PDF downloads.

* **Lawford ENAC Papers · partial**, [live list](https://recherche.enac.fr/~steve.lawford/steve_site1_papers.html), Q6 indexed opening and direct HTML. TLS chain failed and web open failed. Unverified TLS copy for discovery only. Of 37 h4 elements, scanned first 16 in sequence and case-insensitive matches to `202[56]|jarque|skewness|kurtosis|2609.29976`. Six dated 2025–26 title/status pairs there, two Gaussian or normality leads. L listed under revision. **Lawford, Gaussian Boundary Inference in a Hypergeometric Heavy-Tailed Family · abstract/metadata only**, [arXiv:2609.20393v1](https://arxiv.org/abs/2609.20393v1), direct abstract and history. Gaussian boundary of a fitted heavy-tailed family, with an asymptotic fit statistic.
* **Nakagawa OUS researcher list · partial**, [live English HTML](https://mylog.pub.ous.ac.jp/gyoseki/english/researchersHtml/1752/1752_Researcher.html). Matched `REP_(RONBUN|KOEN_HAPPYO)/[^>]+>(202[56]/[^<]+)`, five articles and two talks. Read date, title, author and venue fields for skewness/kurtosis leads. Three education titles set aside. Four hits including N. **2026-10-23 Geary-type identities symposium talk · abstract/metadata only**, OUS presentation 19, title and meeting only. **2025-06-12 bivariate Mardia kurtosis normal approximation · abstract/metadata only**, OUS presentation 18 plus Q8 [indexed meeting report p. 7 of PDF](https://www.jstage.jst.go.jp/article/jscswabun/38/2/38_151/_pdf/-char/en#page=7), abstract excerpt concerns skewness of a kurtosis statistic. **Nakagawa, normalizing transformation of multivariate kurtosis · partial**, OUS paper 34 listed March 2025, Q8 [indexed bulletin p. 1](https://ous.repo.nii.ac.jp/record/2000333/files/60a01.pdf#page=1), title and opening §1, issue 60 A marked 2024. No inference about omitted sections.
* **De Bartolo et al., universal four-sample plane · abstract/metadata only**, Q11 [published abstract excerpt](https://www.sciencedirect.com/science/article/abs/pii/S096007792601057X), 2026 article 118916 and [SSRN 6778022 indexed abstract](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6778022), revision unspecified. Distribution-independent boundary. **De Michele and De Bartolo, small samples and power-law behavior · partial** for Q11 [published July 2026 excerpts](https://www.sciencedirect.com/science/article/abs/pii/S0960077926002079), opening and concluding summary on bounds for sizes 4–9, **abstract/metadata only** for [arXiv:2506.16906v1](https://arxiv.org/abs/2506.16906v1), indexed abstract and direct history. No full comparison of either article.
* **Q2 aiXiv listing · abstract/metadata only**, [indexed title and snippet](https://aixiv.online/abs/2611.03091) mislabels N. **arXiv:2611.03091v1 · abstract/metadata only**, [direct title and history](https://arxiv.org/abs/2611.03091v1) identify a robotics benchmark. Excluded as an ID mismatch.

## Search record and limits

Web search, single queries, medium responses, no date filter. Counts are returned citation-bearing blocks / mechanical flags, retaining duplicates. 182 blocks, 77 flags. Applied this case-insensitive dot-all expression to title, URL and returned text including dates, as a discovery aid only.

```
(?=.*(?:lawford|nakagawa|中川|De Bartolo))(?=.*(?:skewness|kurtosis|Jarque|歪度|尖度))(?=.*(?:202[56]|2[56](?:0[1-9]|1[012])\.\d{5}))
```

Also inspected title prefixes (first 80 characters, first 20 blocks per query and Q10 last separately) and selected snippets for exact Gaussian skewness, singularities, moment or differential recurrences, joint support and author lists. Dates in snippets can describe other works. Q4 explicitly returned empty. Initial response parsing failed before screening, so only the successfully parsed responses are counted.

```text
Q1  19/13  "Steve Lawford" "skewness" sample normal Jarque Bera exact distribution 2025 2026 arxiv
Q2  18/10  "Nakagawa" "skewness" "Hashiguchi" 2025 2026 exact normal sample skewness distribution arxiv
Q3  17/4  "sample skewness" "singularities" normal density exact recurrence 2025 2026 differential equation Jarque Bera
Q4  0/0  site:arxiv.org "Steve Lawford" finite sample distribution skewness kurtosis 2026 Gaussian
Q5  2/1  site:arxiv.org "Shigekazu Nakagawa" skewness moments normal 2025 2026
Q6  17/2  "Steve Lawford" distribution "Jarque" 2026 skewness -geometry working papers residuals site:enac.fr OR site:sites.google.com OR site:ideas.repec.org
Q7  6/2  "Shigekazu Nakagawa" "skewness" sample 2026 2025 statistics papers site:researchmap.jp OR site:ous.ac.jp OR site:jstage.jst.go.jp
Q8  18/2  "中川重和" "歪度" 2025 2026 標本 正規分布 尖度 橋口
Q9  18/10  "Lawford" "skewness" exact normal sample moments holonomic 2026 -Jarque
Q10  21/0  "skewness" "normal samples" density 2026 2025 exact Picard-Fuchs differential equation "skewness" marginal
Q11  18/16  "skewness-kurtosis" "De Bartolo" universal n = 4 samples 2026 geometry n 6 density normal
Q12  14/11  "Lawford" "Jarque" 2026 residual sphere skewness moments geometry skewness -site:arxiv.org 2026 November December "density"
Q13  14/6  "Mardia" "中川重和" 標本歪度 Geary 2026 期待値恒等式 2026 日本計算機統計学会
```

Stopped after both preprints, author lists and targeted adjacent checks. No citing-set enumeration or negative from any graph. MathSciNet, zbMATH, Google Scholar, subscription full texts and unpublished revisions NOT COVERED. The separately assigned Fourier-series comparison was excluded. Positive leads and text-specific comparisons only. No change to the novelty ledger or release surfaces.
