# C1445 · Geary on normal sample skewness · 11 December 2026

**1 full text** among five external works individually assessed. The published original resolves the Geary question. He gives an exact integral iteration in sample size, the general link locations and endpoint law, and **three approximate six-observation curves**. His smoothness claims at two of the six-sample links conflict with C1445. I found neither a closed fixed-size density ODE nor an exact recurrence in moment order at fixed size in his paper. This is a finding about one original, without a priority verdict or citation-graph search.

## Primary evidence

**G · full text.** R. C. Geary, *The frequency distribution of √b₁ for samples of all sizes drawn at random from a normal population*, Biometrika 34 (1–2), January 1947, 68–97, [Oxford record](https://doi.org/10.1093/biomet/34.1-2.68), [JSTOR record](https://www.jstor.org/stable/2332513). Read all 30 original printed pages, §§1–12 including figures, tables, conclusion and references, via the [public microfilm scan](https://archive.org/details/sim_biometrika_1947-01_34_part-i-ii/page/n79/mode/1up). Checked the passages below on page images. Equation numbers here use decimal points for the printed middle dots.

1. **Same variable and normalization.** §1 p. 68 (1.1) is signed central skewness with divisor n. (1.2) lists four even moments through order eight. The symmetry discussion on p. 69 explains the positive half of the plots. In §2 pp. 69–71 the orthogonal transformation and polar coordinates give the random-variable identity (2.8), independent last angle (2.9)–(2.11), Jacobian (2.12), and density integrals (2.13)–(2.15). §3 pp. 71–72 (3.6)–(3.7) supplies the three-observation arcsine seed.
2. **Exact six-observation consequence, my specialization of G.** Set \(z=\cos\phi_3\) in (2.13), or use (2.14)–(2.15) directly. Extend the previous density by zero off its support. Then
   \[
   f_6(t)=\frac34\sqrt{5/6}\int_{-1}^1
   f_5\!\left(\frac{\sqrt5\,t-3z+7z^3}{\sqrt6(1-z^2)^{3/2}}\right)
   \frac{dz}{\sqrt{1-z^2}}.
   \]
   The angle weight in (2.13) is constant at six. This confirms the specialization in sampling-literature.md directly. Iteration gives an exact integral representation even though G evaluates it approximately.
3. **Geometry and contact.** §3 (3.1)–(3.5), Fig. 1 and (3.8) give the links \((n-2k)/\sqrt{k(n-k)}\) and support limits. The [p. 73 table](https://archive.org/details/sim_biometrika_1947-01_34_part-i-ii/page/n84/mode/1up) following (3.9) assigns contact orders 1, 2, 2 respectively at \(b=4/\sqrt5, a=1/\sqrt2,0\) for six. G defines order 2 to require finite equal first derivatives. This matters for the fit.

| Point | G's actual assertion | Comparison with 2026-12-11-full-distribution.md §§1, 4 |
|---|---|---|
| 0 | §4 pp. 73–74 (4.1) claims zero right derivative for n > 4. §8 (8.2)(ii) imposes it. | At six the right derivative is −5/12 and the left is +5/12. Evenness allows a cusp. |
| a | §3 p. 73 and §8 (8.2)(iv) require a finite common slope. | The derivative has leading term \(5\log|t-a|/(9\pi)\). Matching finite parts after subtraction is different from finite contact. |
| b | §5 pp. 74–75 (5.1), (5.9)–(5.16), explicitly specialized in (8.2)(v) and (8.3), give \(5(b-t)/36\) to leading order. | Agrees, including normalization. Credit G for this coefficient. |

My reading of the gap in (4.1) is the passage on p. 74 from a moving integral to an odd limiting integrand. Oddness at the limiting parameter alone gives no justification for that exchange near singularities. The contradiction above uses the local calculations in the C1445 note, independently of the quality of the fitted curves.

## What was actually computed at six

[§8 pp. 83–85](https://archive.org/details/sim_biometrika_1947-01_34_part-i-ii/page/n94/mode/1up) starts with one-degree steps, graphical readings of the preceding fitted density and Gregory quadrature with two corrections. (8.1) reports **0.6889 at zero and 0.3247 at a**. Both are numerical inputs. (8.4) gives the mass and rounded exact moments of orders 2, 4, 6, 8 as 1, 0.380952, 0.409191, 0.642924, 1.219892.

| Formula | Construction | Centre | Reported positive 5% point, p. 85 |
|---|---|---:|---:|
| (8.8) p. 84 | Inner quintic and outer quartic, (8.2)–(8.7), splitting the moment equations with an approximate inner quadratic | 0.6889 | 1.0432 |
| (8.9) p. 85 | Cubic and quartic, contact and endpoint constraints, moments 0, 2, 4, 6 | 0.659844 | 1.0385 |
| (8.10) p. 85 | Single quintic, endpoint slope and same four moments | 0.669426 | 1.0384 |

G checks (8.8) against the fourth moment, reporting 0.4108 versus 0.4092. He selects (8.8) for the next iteration. (8.10) even leaves a reported endpoint residual of 0.0015. §12 pp. 91–93 recaps the procedure, Fig. 6 p. 94 plots the standardized curve, and pp. 96–97 explicitly qualify sizes 4–8 as approximations and discuss the difficulty of exact sectional solutions.

**Transcription check.** Enlarged [p. 84 (8.8)](https://archive.org/details/sim_biometrika_1947-01_34_part-i-ii/page/n95/mode/1up). With \(y=b-x\), the outer density prints
\[
 5y/36+0.047068y^2+0.024897y^3+0.064198y^4.
\]
Consequently the fitted CDF normalized at b has **negative** fifth-power coefficient \(-0.064198/5\). The indexed transcription S below shows a **plus** before 0.012840 in (6) and before 0.012838 in (6a). Do not use those signs without the original S pages. This flags a transcription or print issue, without attributing it to the authors. S reports −1.0453 before recalculation and −1.0432 afterwards. G's own positive point is unambiguous. I have not verified S's recalculated coefficients.

## Fixed-size discriminator

I checked the displayed mathematics throughout G for a closed relation among derivatives at the same n, a scalar annihilator, or a recurrence generating higher exact moments while holding n fixed. Compare the working note §§2–3 (1)–(3) and §6.5.

- §4 differentiates an integral still involving the previous size. §§5–7 give endpoint analysis, a four-observation algebraic integral (6.1)–(6.3), local expansions and fitted curves. Differentiation in (7.14)–(7.17) extracts a local term.
- §8 p. 84 actually tests an iteration in moment order as a **failed comparator**. It reports discrepancies of +10.7% and +26.7% in standardized sixth and eighth moments. The linear equations in §§8–10 fit polynomial coefficients.
- §11 p. 89 (11.1) really does display a differential operator. It acts on the **Gaussian** in a Gram–Charlier expansion. (11.2)–(11.9) concern approximate quantiles from size eight onward. §12 pp. 93–97 discusses error and moment limitations. None of these supplies the C1445 fixed-size equations.

## Other sources and limits

- **S · partial.** Martin Skitmore and Roy Thomas, *Percentage points of √b₁ for small normal samples*, Salford, first publication 1993. [Indexed HTML transcription](https://www.academia.edu/2812096/Percentage_points_of_rootb1_skewness_statistic_for_small_normal_samples), find `8.8`, lines 1–2, 4, 7–8, 29–32, especially curves 12–14 pp. 11–13 (5), (6), (5a), (6a). No S scan verification.
- **N · partial.** Nakagawa, Hashiguchi and Ono, [Approximation to probability density functions in sampling distributions based on Fourier cosine series](https://arxiv.org/abs/2103.11712v2), v2, 26 April 2021. Cache `arXiv:2103.11712`, PDF SHA-256 rechecked `56e93baf83b952111c1752db9c8e06cc841c92e8a2c9731eedffcf6c447341f2`. Read extracted title, §4 p. 7 (6) and transition to (7), lines 848–884. Credits G for density recursion. Its adjacent smoothness sentence is unsafe at six.
- **M · abstract/metadata only.** H. P. Mulholland, [On the null distribution of √b₁ for samples of size at most 25, with tables](https://academic.oup.com/biomet/article-abstract/64/2/401/384939), published Biometrika 64 (1977), 401–409, DOI 10.1093/biomet/64.2.401. Q7 indexed Oxford Summary explicitly reports leading singular terms, moment-fitted corrections and a moment recursion from G. Exact formulas and treatment of G's contact claims remain open. Cache miss. Archive issue restricted.
- **M0 · partial.** H. P. Mulholland, [On the degree of smoothness and on singularities in distributions of statistical functions](https://doi.org/10.1017/S0305004100039074), Cambridge published article, online 24 October 2008. Q5 indexed Introduction extract through the example of interior singularities and reference (4). Identifies skewness and cites G. No detailed correction inferred.

## Reproduction and coverage

Cache README and `litcache.py get` checked for both G DOIs, M and N. Both G keys missed. No new PDF fetched or files cached. Public indexed page images and OCR were read in memory. Direct web opens of the Oxford G abstract and both Archive details pages failed in the index, JSTOR stable/2332513 yielded only a tag. Archive's public catalogue and page service worked independently. No authentication, restricted files or citation sets used.

- Archive `https://archive.org/advancedsearch.php?q=title%3A%28biometrika%29+AND+year%3A1947&fl%5B%5D=identifier&rows=10&output=json` returned 4 identifiers. Kept January and annual volume, excluded contents and December. Checked `https://archive.org/metadata/{id}` for title, source, restrictions, file names and privacy. Guessed `sim_biometrika_1947-01_34_1-2` gave no metadata. Same query with 1977 returned 1 contents identifier only. Metadata for `sim_biometrika_1977-08_64_2` explicitly marks restricted access. Stopped there.
- G microfilm IA1591434-01, K = `sim_biometrika_1947-01_34_part-i-ii`. Under `https://archive.org/download/{K}/`, used `{K}_scandata.xml` and `page/n{p+11}/mode/1up.jpg` for printed p = 68 through 97. SHA-256 of original JPEG responses concatenated in that order `4d15ad2a7d8764d4581185c1e95d45df432e01b2178f5978c2511bfa38325dde`, p. 84 alone `5cf8c0342107839e2b27aab58aab36be977d3dae0a25bd3c4d2fb2bd64641d01`. Issue `{K}_djvu.txt` SHA-256 `398dd3de5ddd3896887af1fc83f3f7e953bb30f82e283452ff01dd93eeaebc78`. Navigation only, case-insensitive substring counts in decoded slice [203662:264038] for `differential equation recurr six derivative` separately 0, 12, 0, 6, 5. The page read controls.
- Second G witness **partial**, same publication, [Digital Library of India volume](https://archive.org/details/in.ernet.dli.2015.28433), `2015.28433.Biometrika-Vol-xxxiv1947_djvu.txt`, SHA-256 `1e677c5e70acaf0723d50be538e7169dee9606ddb89d83ce38299a551fd4a51b`. Contents and §8 OCR snippets only, search `(?i)SAMPLES OF 6|the two zonal|the gregory formula|the solutions of \\(8` in first 500000 characters, (8.8) at [226750:227160]. OCR corrupts (8.1). No independent mathematical weight.
- Crossref `/works?query.bibliographic=Biometrika%201947%2034%2068%20Geary%20frequency%20distribution&rows=3` inspected 3 DOI/link records, kept the two G identifiers matching Oxford and JSTOR. OpenAlex `/works/https://doi.org/10.1093/biomet/34.1-2.68?select=locations` inspected 3 landing/PDF pairs, none with a PDF URL. Access discovery only.

Web search, short responses, no date filter. Counts are returned citation blocks with duplicates, not unique papers. Inspected leading titles/URLs (first 7, 1, 1, 5, 4, 4, 4 respectively) and selected snippets for the exact article/issue, public copy, explicit §8 formulas or discussion of singularities. Q1 repeated after a result-format error, counted once. Q1 confirmed G, Q4 led to S, Q5 to M0 and Q7 to M. No exhaustive screening.

```text
Q1  18  "The frequency distribution" "Geary" "samples of all sizes" Biometrika 1947 68 PDF JSTOR
Q2  3  site:archive.org "Biometrika" 1947 January Vol 34 1-2
Q3  6  "Geary" "frequency distribution" normal population skewness 1947 site:ucd.ie OR site:tara.tcd.ie OR site:esri.ie
Q4  9  "Geary" "skewness" "8.8" √b1 samples 6 approximations Geary 1947
Q5  6  "Geary" "Mulholland" "singularities" sample √b1 erroneous smoothness skewness "1947"
Q6  15  "Geary" "incorrect" "skewness" Mulholland 1977 discontinuities Geary derivative b1 1947
Q7  9  "On the null distribution" "Mulholland" "singular" √b1 samples Geary 1977
```

No MathSciNet, zbMATH, Google Scholar, institutional access or broader priority search. The remaining substantive check is M's actual singular terms and recurrence. No ledger verdict changed.
