# Attention priority · retrieval and depth record

12 December 2026. **One full-text reading**, 14 partial and seven abstract/metadata readings. Companion to `2026-12-12-attention-priority.md`. Zero publication or ledger changes from this audit.

## Access

PDFs were checked with `litcache.py get` and missing PDFs ingested in `/tmp/persistent/tavis/lit-search`. For rows 1–21 the key is `arXiv:` followed by the unversioned number, access via the cache's Poppler text extraction, version from the PDF. The manifest records the original fetch URL. Links below pin the version consulted. These are readings of the identified arXiv files even where proceedings are named in a header. The final source is the journal scan. The Project Euclid endpoint returned HTML. The alternative J-STAGE PDF succeeded and all four pages were checked visually.

| ID | Source and version | Depth | Portion relied on | Cache SHA-256 |
|---|---|---|---|---|
| 1 | [arXiv:2410.02200v5](https://arxiv.org/pdf/2410.02200v5) | partial | §4.1 Theorem 4.1 and §4.2.1 through Theorem 4.2 and interpretation, abstract | `2db7b82ebdf16768625c565592b9b65f560665877d585ddc06f45899bd8f84ab` |
| 2 | [arXiv:2406.06984v3](https://arxiv.org/pdf/2406.06984v3) | partial | §3 Theorems 3.1 and 3.3, Appendix C proof of 3.3 and beginning of C.2 | `61c79dffa05eafc44f7572ab43f40de289e75eefb4533f85138f14b8f0538b4f` |
| 3 | [arXiv:1507.04313v1](https://arxiv.org/pdf/1507.04313v1) | partial | Introduction on the two rates, §3 Theorems 3.2 and 3.3 | `8ee054e7dc058451f3f1d0efa93f3202469f02652426c13ce9bd4c4b0359a794` |
| 4 | [arXiv:2002.05818v2](https://arxiv.org/pdf/2002.05818v2) | partial | §3 Lemma 3.1 and Appendix B first part of proof through (B.1) and direction selection | `7ed56964f69616e52c366937366052f07800aac763c906f2e3834f1d1854d9a4` |
| 5 | [arXiv:1807.07237v2](https://arxiv.org/pdf/1807.07237v2) | partial | Theorem 1, known and unknown variance displays | `5cdbd570a75f502971099f1d0a6f888448491f0f95cde8ad4d9909859a20acd7` |
| 6 | [arXiv:2306.06529v2](https://arxiv.org/pdf/2306.06529v2) | partial | Theorem 3.3, statement and feature map | `0203f7a2175563422d6bd16638ce3df6b1c691ef99e8117613eee27f55fe6aeb` |
| 7 | [arXiv:2601.11465v2](https://arxiv.org/pdf/2601.11465v2) | partial | §2 Definition 2.9, minimum distance construction and Theorem 2.12 statement | `2631d591a439415d264cf583875dae24b4e9324984781c2d82c2d626cabaed8b` |
| 8 | [arXiv:2503.03213v1](https://arxiv.org/pdf/2503.03213v1) | partial | Abstract and Theorem 1 with first rate interpretation | `e3e86af058bfc70086699a6852f394b23e9ca32e4a25b9b386678a90ccc86dee` |
| 9 | [arXiv:2601.16873v2](https://arxiv.org/pdf/2601.16873v2) | partial | Abstract and Theorem 4.1 statement | `e5221682c1da801dbae06aa21ab2d8469839d49cba2f623ae12b770fbe5a76f8` |
| 10 | [arXiv:2608.03294v3](https://arxiv.org/pdf/2608.03294v3) | partial | Theorem 5.1 statement and beginning of proof | `7d08f64a35f9d3b3268759a8ddd2199c32caaffd5195545dd920d57db25e5bc1` |
| 11 | [arXiv:2610.09620v1](https://arxiv.org/pdf/2610.09620v1) | abstract/metadata only | Abstract only | `e2b5947004d22bc60a757b0fde063d61a0d18cbcd69d403c2bc5d2ba754ebb11` |
| 12 | [arXiv:2406.06115v2](https://arxiv.org/pdf/2406.06115v2) | partial | Introduction including prior bounds and completion question, §2 definitions and §3 Theorem 1 and Corollaries 1–2 | `089255c1ac8a055ef9580cec7ef7f961bb0015f92f30298a5ad5f8284f8a0e04` |
| 13 | [arXiv:0712.4124v2](https://arxiv.org/pdf/0712.4124v2) | partial | §1.3 Theorem 1.3.9, Corollary 1.3.10, Proposition 1.3.33 and proof outline | `36dbff78cc7983f519f5e1186cd6738a84c68745df52e9f34692cd35c78a153f` |
| 14 | [arXiv:1703.02251v2](https://arxiv.org/pdf/1703.02251v2) | partial | Abstract, Theorem 2, §2.2 equations (2)–(4), Proposition 7 and Corollary 8, §3 Theorem 13 through face argument, §6 definition, (12) and Conjecture 28 | `98be9bbf7f2744a26e20d214b97783be24c42cabc961eb22d6427cbc1215d8c8` |
| 15 | [arXiv:2011.01717v1](https://arxiv.org/pdf/2011.01717v1) | partial | Abstract and tannakian proof passage at extraction lines 641–662 | `b0271caf51fc180461c0aea83e0f35861379318ed21ffc9c3a1d3a1a4478488f` |
| 16 | [arXiv:2404.12613v4](https://arxiv.org/pdf/2404.12613v4) | abstract/metadata only | Abstract opening, one-dimensional Gaussian model selection | `1bb751ee2af55fa1e0a1650220cef7ba7fd57104aafe31984438b761a443348a` |
| 17 | [arXiv:2612.02715v1](https://arxiv.org/pdf/2612.02715v1) | abstract/metadata only | Abstract opening, Fourier families | `9009dbff9c608d2f927515f8df7f1344a21f84eb4248dbadcbc85b09e2a4486a` |
| 18 | [arXiv:2611.30886v1](https://arxiv.org/pdf/2611.30886v1) | abstract/metadata only | Abstract opening, symbolic regression | `3c66fd10c851167e79f15008e31f4a7facd1b78d8c9ffff41010bc97d289308b` |
| 19 | [arXiv:2611.12647v1](https://arxiv.org/pdf/2611.12647v1) | abstract/metadata only | Abstract opening, dominant atoms | `f5cfb4b976c03217b93d1e9622cfd4155e88799b9e5da009067b35fa7a3fa94d` |
| 20 | [arXiv:2611.36146v1](https://arxiv.org/pdf/2611.36146v1) | abstract/metadata only | Abstract opening, common covariance | `68d16a3970025ec727107ed0fd3677f7504c1bb3660e430e48e3617ec2419ea6` |
| 21 | [arXiv:2510.01436v1](https://arxiv.org/pdf/2510.01436v1) | abstract/metadata only | Abstract opening, symmetric division | `2381af5e6be468ce8e9fc3f9b7dd54a094c7b3cac81d5954f680b7251a63553a` |
| 22 | [10.2748/tmj/1178244447](https://www.jstage.jst.go.jp/article/tmj1949/12/2/12_2_345/_pdf) | full text | Rahman, printed pp. 345–348, Theorems 1–2 and corollary. Journal PDF keyed by DOI. | `ad3ae204ad2424a53d68dbd0fd1725d17db03401fb70457a7623c105f035f866` |

## Search record

56 queries, 859 returned records before deduplication. Each query was sent singly. The web engine used short output for 1 and medium otherwise. Literature denotes the arXiv literature engine, medium. For each result with title, URL and word-limit header, the screen took the heading, URL and the remainder of that header line as available snippet. Literature results often had no text there. Searches and rewritten summaries located papers only. All named theorem comparisons use the sources above.

The following case-insensitive expression on heading plus that snippet, or the presence of any of the 21 arXiv identifiers above in the URL, gives a reproducible topical index into the returned sets. This is a retrospective filter after selecting the PDFs, not an independent sensitivity estimate. It flags 419 records including repeats. Counts are per response, including snippet records and mirrors. The table records the query string verbatim. A zero in the filter column is a filter miss. All search calls returned records. A failed call or blocked paper does not count as a negative.

`identifi|recover.{0,30}(key|prompt|token|atom|attention)|learning.{0,30}attention|prefix.tuning|softmax.{0,50}(estim|convergence)|local minimax|gaussian (location )?mixture|moment.{0,30}(match|injectiv)|multiset.{0,30}(neural|embedding)|h.lder.{0,20}(stabil|inverse)|rational rank|picard.ves|galois theory of linear|toric.{0,20}(projection|variet)|exponential polynomial|quotient of.{0,20}exponential|holonomic function|differential algebra|[Dd].finite|differential order|minimum order`

Selection was purposive. Prefer exact normalized attention inverse problems, then tied prompts, smooth finite multisets, moment and minimum-distance rates, and in algebra the rational rank bound, fixed-field criterion, quotient theorem and closest toric projection. Distinguish unknown parameter matrices from unknown key multisets, and local uniform from pointwise estimation. Duplicates, unrelated uses of the same words and purely engineering results do not supply negative evidence. The web record for the journal article is in set 10. No claim rests on exhaustive citation enumeration. No independent coverage of MathSciNet, zbMATH, Google Scholar or three-index forward citations. The populations are results returned on the audit date, not the contents of those databases. No general absence claim follows.

| Set | Engine | Returned | Filter | Exact query |
|---|---|---:|---:|---|
| 1 | web | 17 | 4 | tied attention keys parameter estimation minimax softmax attention inverse recovery repeated keys Gaussian regression rates |
| 2 | web | 27 | 17 | recovering unknown keys from attention queries softmax attention identifiability noise inversion tied key value transformer arxiv |
| 3 | web | 25 | 11 | parameter estimation attention softmax mixture experts rates prompt tuning over specified keys tied values RNN algebraic independence Nguyen |
| 4 | web | 23 | 21 | equal weights finite mixture rates local minimax equal weights gaussian mixtures moment matching n^{-1/2k} |
| 5 | web | 20 | 6 | moment inverse multiset Holder exponent projective slicing power sums best matching distance injective multisymmetric polynomials embeddings |
| 6 | web | 10 | 4 | site:arxiv.org attention gradient softmax recover tokens from queries inversion softmax attention kernel smoother identifiability estimation rates |
| 7 | web | 10 | 0 | site:arxiv.org sharp rates estimation symmetric polynomial shuffled linear regression permutation group orbit recovery repeated entries minimax equal weights |
| 8 | web | 13 | 0 | "softmax" "differential algebra" algebraic differential equation attention rational rank order exponential polynomial |
| 9 | web | 26 | 7 | differential algebra minimal order differential equation quotient exponential sums rational functions exponentials algebraic dependence Ostrowski |
| 10 | web | 27 | 20 | quotients exponential polynomials D-finite entire functions theorem division Ritt Rahman exponential polynomial D finite recurrence |
| 11 | web | 28 | 19 | generic degree moment map toric projection exponential families normalized volume ML degree toric statistical models scaling |
| 12 | web | 22 | 8 | "differential equations" exponential sums logarithmic derivative toric Wronski map normalized volume algebraic ODE order identifiability |
| 13 | web | 24 | 5 | minimal polynomial differential equation order for Dirichlet series Ostrowski rational rank exponents logarithm exponential functions |
| 14 | web | 9 | 2 | site:arxiv.org rational rank support generalized power series solutions differential order Cano |
| 15 | web | 8 | 2 | site:arxiv.org "Hölder" exponent multiset embeddings polynomial moments cardinality optimal inverse sharp matching |
| 16 | web | 7 | 2 | site:arxiv.org "equal weights" optimal finite Gaussian mixtures estimation uniform weights collision rates local minimax parameter |
| 17 | web | 10 | 0 | site:arxiv.org permutation invariant polynomial map Holder exponent multiset finite groups stability local degree matching distance |
| 18 | web | 8 | 8 | site:arxiv.org "attention" "identifiability" key value softmax functions algebraic geometry recover learn keys log partition inverse query output |
| 19 | web | 10 | 8 | site:arxiv.org estimation repeated key attention prefix tuning low rank adapters mixtures experts convergence rates prompt estimation |
| 20 | web | 18 | 11 | "multisets" "Hölder" injective moment embeddings Dym optimal distortion inverse Lipschitz smooth functions matching |
| 21 | web | 19 | 0 | "moment" "Hölder" permutation invariant functions multiset root exponent 1/n Taylor polynomial sharp bounds separation |
| 22 | web | 18 | 11 | "equal-weight" Gaussian mixtures sample complexity estimation moments parameters recovery univariate n distinguish rates no separation |
| 23 | web | 25 | 3 | "softmax" recover keys from attention output identifiability key value KV cache inversion inverse problems query decoding estimation KV stealing |
| 24 | web | 19 | 19 | "rational rank" series differential equations exponents support sharp order Ostrowski field Dirichlet series Cano |
| 25 | web | 18 | 17 | "the quotient of exponential" polynomials "Ritt" D-finite division entire function arxiv |
| 26 | web | 27 | 4 | "exponential sums" Wronskian toric variety differential Galois differential subfields sums exponential least order logarithmic derivative |
| 27 | literature | 12 | 9 | Multiset embedding Hölder invariant functions finite moments permutation exponent inverse matching distance stability |
| 28 | literature | 12 | 9 | equal-weight Gaussian location mixtures sharp local minimax rates finite atomic measures clustered points recovery known mixing weights moment matching |
| 29 | literature | 12 | 0 | attention recovering KV keys from noisy responses inverse softmax tied keys estimation query regression prefixes collisions parameter learning |
| 30 | literature | 12 | 3 | sharp inverse stability multisymmetric power sum map matching distance multivariate equal weights moment estimates permutation invariant Holder |
| 31 | literature | 12 | 2 | Differential Galois group exponential polynomial minimal order algebraic differential equations rational rank series exponent quotient differential field generated |
| 32 | literature | 12 | 6 | Hölder stability exponent finite multisets analytic neural embeddings inverse smooth sharp multisets Dym moments |
| 33 | literature | 12 | 2 | differential equations neural network softmax attention algebraic differential fields rational functions exponential rank minimal jet |
| 34 | web | 6 | 3 | "quotient" "D-finite" exponential polynomials Ritt theorem Harris Sibuya division holonomic functions site:arxiv.org |
| 35 | web | 18 | 14 | "exponential polynomials" "D-finite" quotients holonomic entire logarithmic derivatives Ritt van der Poorten holonomic exponential sums |
| 36 | web | 5 | 3 | site:arxiv.org "The rational rank of the support" Cano differential series order exponents 2026 |
| 37 | web | 27 | 21 | toric variety linear projection degree irreducible projective variety linear projection disjoint center normalized volume torus mixed volumes exponential map theorem generic principal determinant |
| 38 | web | 19 | 7 | "equal weights" "finite mixtures" Heinrich Kahn moments minimax mixture equal mixing weights permutation lower exact Doss Wu rates |
| 39 | web | 7 | 1 | site:arxiv.org inverse stability polynomial embeddings multisets optimal exponent injectivity degrees moment curve 2026 collision matching |
| 40 | literature | 12 | 6 | Galois correspondence rational exponential differential extension diagonalizable torus Picard Vessiot intermediate fields characters |
| 41 | literature | 12 | 3 | minimal annihilator exponential polynomials shifts differential algebra support logarithmic derivative functions D-finite ratio Ritt |
| 42 | literature | 12 | 5 | uniform weighted finite atomic measures sliced Wasserstein distance moments Doss Wu projection dimension minimax gaussian mixture unknown rates |
| 43 | literature | 12 | 7 | optimal exponent monomial features smooth injective map deep sets cardinality regularity lower Holder inverse stability multiset sharp moment matching |
| 44 | literature | 12 | 7 | estimating latent atoms by moments minimax known mixing proportions homogeneous mixture direction recovery rates cluster singularities Gaussian equal weights moments power sums |
| 45 | web | 9 | 8 | "Picard-Vessiot ring" "if and only if" linear differential equation finite orbit differential Galois theorem site:arxiv.org |
| 46 | web | 19 | 18 | "Picard-Vessiot ring" "D-finite" holonomic elements finite dimensional space criterion Singer van der Put arxiv |
| 47 | web | 10 | 10 | "Differential Galois" fundamental theorem Picard Vessiot intermediate differential fields fixed subgroup torus site:arxiv.org |
| 48 | web | 18 | 6 | "uniform" "multisets" "Hölder" moment map optimal exponent inverse Hölder multiset neural moments projective 2026 power sum recovery finite measure |
| 49 | web | 4 | 0 | "power sums" "Hölder" Wasserstein finite mixture equal weights recovery exponents moments root perturbation site:arxiv.org |
| 50 | web | 20 | 1 | "softmax" "key-value" attention regression minimax parameter estimation prefix tuning slow rates 2026 exact recovery colliding keys |
| 51 | web | 30 | 23 | Singer introduction differential Galois theory Corollary Picard Vessiot ring elements solution linear equations arxiv |
| 52 | web | 7 | 7 | site:arxiv.org Singer "Introduction to the Galois Theory of Linear Differential Equations" 2009 |
| 53 | literature | 12 | 7 | "equal weights" Gaussian mixtures uniform weights parameter estimation moment matching power sums root polynomial optimal rates when mixing weights known finite |
| 54 | literature | 12 | 10 | "softmax" "tied" keys prompts estimation exact query attention regression mixture learning statistical reparameterization convergence prompt tuning rates |
| 55 | literature | 12 | 7 | smooth sum aggregation Holder exponent bounds inverse multiset moment injective functions general compact manifolds permutation maximum multiplicity |
| 56 | literature | 12 | 5 | exponents support rational rank generalized power series Cano Fortuny Ayuso differential equations support derivative order |
