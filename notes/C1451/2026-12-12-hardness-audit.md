# C1451 — bounded external hardness comparison

12 December 2026. Private. **Full-text read count: 0 of 5 individually discussed sources**; four were opened in full-text versions and read in the specified portions, and one remains available only through a secondary source. This is a bounded comparison, not a novelty, priority, citation-closure, or proof-correctness verdict. In particular, the directly relevant unequal-step paper was not obtained. No search query contained private findings, constructions, numerical data, or fixed targets.

## Findings and exact scope

1. **Counting and the discrete-walk bridge are established.** Focke–Goldberg–Živný §5.2 states #P-completeness of counting subsets of a *set of positive integers* at a positive target, citing a textbook; it does not specify a parsimonious reduction there. Austrin–Kaski–Koivisto–Nederlof §1, including footnote 2, explicitly identify subset sum with a signed one-dimensional walk and treat preimage sizes. Thus the subset-count/signed-walk connection is prior art; the normalization from an endpoint probability to a count is an immediate arithmetic inference, not a new literature theorem. These statements do not themselves establish complexity of a continuous phasor-density singularity, its normalized stationary-phase coefficient, or recurrence width. The compendium §4.3.6 describes the familiar literal-pair, clause-digit and two slack-number construction; its relationship to the C1451 source reduction should be acknowledged, not claimed as an independently new gadget. Its §4.11.2 separately asserts a parsimonious exact-cover-to-subset-sum reduction. Do not infer the precise reduction type of every standard #SubsetSum claim merely from the word complete.

2. **Unequal-step Pearson walks are prior literature, with an open direct-comparison gate.** Weiss–Kiefer study the Pearson random walk with unequal step sizes according to the secondary account below, which describes a saddlepoint approximation to its projection. That concerns the same broad model family as unequal-length isotropic phasors; it is not evidence of the exact fixed-target hardness claims. The original paper must be obtained and checked for its precise formulas, singularities, collision handling, exact counting and computational statements before any manuscript positioning. “Anisotropic” directions and unequal *lengths* are distinct: neither the target note's uniform directions nor the cited discrete signed-walk model settles the anisotropic-direction literature.

3. **Width and density detection remain unresolved as literature questions.** Within the limited results actually checked here, no source was found proving or disproving the particular minimal eventual polynomial-recurrence **shift span** hardness, the promised smooth-density decision statements, or exact normalized phasor coefficient counting. This is only a statement about this small search and is not support for “first,” “novel,” or “to our knowledge.” A recurrence given expanded as input, algebraic differential-equation order, numerical detection and shift span from a compact weight list are different computational problems; do not transfer bounds without a representation-preserving reduction. Krapivsky–Redner discuss limiting one-dimensional geometric random walks, a different meaning of density singularity; their discussion does not decide a finite continuous phasor pushforward.

4. **Retain the note's logical dependencies.** The balanced count is complement-paired, so the factor two belongs in any comparison to parsimonious reductions. The width deficit and raw width have different reduction types; raw width uses a single oracle query plus polynomial-time subtraction. The fixed-target coefficient is an integer *defined via exact normalization*, not an encoded transcendental output. Distinct near-uniform weights and specified cardinalities are promises; arbitrary weighted skewness membership, global monodromy-group hardness, strong NP-hardness, and finite-precision detection are not established by the cited literature or this audit. The source's claims depend on its stated C1449/C1450 results and have not been independently verified here.

## Individually discussed sources and read depths

- **Austrin, Kaski, Koivisto, Nederlof**, “Subset Sum in the Absence of Concentration,” STACS 2015, DOI 10.4230/LIPIcs.STACS.2015.48. **partial**: published 14-page PDF, abstract and §1 including footnotes; remaining sections not read. The paper states the signed-walk model and subset-sum concentration link and gives a randomized algorithm under a bounded-concentration hypothesis; its displayed time bound is not an unrestricted counting-hardness result. Cache key `10.4230/LIPIcs.STACS.2015.48`; SHA-256 `37bc222604a3a28d2c8ddbecc1eb9af152a33f29c06df10a88e0fe73277db330`; https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2015.48.
- **Focke, Goldberg, Živný**, “The Complexity of Counting Surjective Homomorphisms and Compactions,” arXiv:1706.08786v5. **partial**: preprint PDF, title/abstract and §5.2 around Theorem 31, #SubsetSum definition, and Lemmas 32–33; no claim about published version. Cache key `arXiv:1706.08786`; SHA-256 `cd33d605e4b90ac71b8d86049bc4830f8eeec6fc13b7f707e3af4c8c9bf3dd1b`; https://arxiv.org/abs/1706.08786. Their textbook reference is not independently checked here; the #P-complete statement is attributed to these authors.
- **“A Compendium of Subset Search Problems and Reductions relating to the Parsimonious Property,”** arXiv:2506.12255v2, 1 October 2025. **partial**: preprint PDF, abstract, §§4.3.6 and 4.11.2 portions describing constructions and reduction claims; no independent check of its cited sources or full reduction proof. Cache key `arXiv:2506.12255`; SHA-256 `1ca7f19142baa4e967aa0bd667bb56c9ad61337497e8307e27f1ac8c1d465c0b`; https://arxiv.org/abs/2506.12255. The resemblances to the note are this auditor's comparison, not a claim made by the compendium.
- **Krapivsky and Redner**, “Random walk with shrinking steps,” arXiv:physics/0304036v2. **partial**: preprint PDF, abstract and §§I–II opening, only; no claim about a published version. It considers ± steps and an infinite-step geometric limit, unlike finite continuous-angle phasors. Cache key `arXiv:physics/0304036`; SHA-256 `6e96da9b1e11c3d8009e6fb7386f4c58d1fd4a44d98c1e7ad66013ca0da4f8f9`; https://arxiv.org/abs/physics/0304036.
- **Weiss and Kiefer**, “The Pearson random walk with unequal step sizes,” *Journal of Physics A* 16 (1983), 489–495. **secondary only**: bibliographic data from https://nvlpubs.nist.gov/nistpubs/jres/090/jresv90n6p507_A1b.pdf, reference 7; scope characterization from “Saddlepoint Approximations to the Distribution” https://boris-portal.unibe.ch/bitstreams/7ea0dfda-cfc9-4c66-86c0-b6f30f60ba61/download, **partial**, introduction p. 1 and references p. 23 (web-rendered PDF). Neither secondary PDF was cached; both were accessed as web-rendered passages, and the original was not obtained. Hence the saddlepoint attribution is unverified against the original and is an explicit gap.

## Search record and limits

Search date 2026-12-12. Web search queries, exactly as sent (ordinary public terminology):

```
computational complexity recurrence order width holonomic sequence minimal recurrence subset sum
computational complexity probability density singularity detection random variable critical values subset sum
weighted planar random walk exact return probability subset sum number phasors complexity
complexity counting knapsack subset sum parsimonious #P complete
"random walk" "unequal" "steps" density singularities elliptic integrals Bessel
"random walks" "unequal steps" singularities density planar Kluyver
"subset sum" "singularities" "density" random walks Bessel
"recurrence" "minimal order" "#P-hard" moments holonomic
"random walks" "unequal step lengths" "singularities" density
"random walk" "unequal steps" "singularities" density Bessel
"random walks" "complexity" "subset sum" characteristic function probability density
"random walk" "number partitioning" return probability #P complete
unequal step length planar random walk bessel functions density exact distribution singularities
site:arxiv.org random walks arbitrary step lengths bessel integral density
site:arxiv.org number partitioning "random walk" perfect partitions
site:arxiv.org "subset sum" "#P-complete" counting
"Weiss" "Kiefer" 1983 saddlepoint random walk unequal step sizes
"random walk" "unequal" "step lengths" "singularities" probability Bessel integral
"random walk" "subset sum" "#P" probability distribution
"The Pearson random walk with unequal step sizes" Weiss Kiefer 1983
"Subset Sum in the Absence of Concentration" authors 2015
"Pearson random walk with unequal step sizes" "doi"
"Weiss" "Kiefer" "Pearson" "1983" random walk
"random walk" "recurrence width" "complexity" moment bessel
```

Web results were used for lead discovery; their ranking, full result sets, pagination and duplicate counts were not retained and are **not** claimed as exhaustively screened sets. The one reproducibly counted set was the 25 records returned in the first page of the OpenAlex API query `https://api.openalex.org/works?search=minimal+recurrence+order+computational+complexity+holonomic+sequences&per-page=25&select=id%2Cdisplay_name%2Cpublication_year%2Cdoi%2Cabstract_inverted_index`: the API's reported total was 377; Python `len(results)` yielded 25. Screened manually over returned titles only, for an explicit computational-hardness/minimal-recurrence relation to the target; none of those titles alone established it. Abstracts and later pages were not screened. Three other OpenAlex queries, `random walk unequal step lengths probability density singularities`, `number partitioning random walk return probability`, and `subset sum counting complexity parsimonious reduction`, each returned HTTP 429; these are errors, not empty result sets. No citation-graph enumeration or closure was attempted. The full-text count above is based on actual reading, not the presence of downloaded PDFs.

Cache `get` was run before each downloaded paper; all four were cache misses and subsequently ingested. Targeted SHA values above were returned by ingest. Two initial concurrent cache additions overwrote manifest entries; those two were re-added serially, with the same hashes, and no cache presence is treated as evidence of reading. External PDFs are not repository artifacts.

Coverage gaps: the original Weiss–Kiefer article, the full texts beyond the cited portions, anisotropic-direction and collision/cancellation literature, comprehensive recurrence-complexity and singularity-complexity searches, citation graph closure, MathSciNet (not checked; institutional authentication may be required), zbMATH Open (not checked), and Google Scholar (not checked). No inference of absence follows from these gaps. Highest-value next step is to obtain and read Weiss–Kiefer and then run focused public queries for exact density/singularity complexity and compact-input minimal recurrence width, recording full result sets and read depths.

## Mystery ledger — ej + tt

- **Settled:** the direct signed-walk/subset-sum bridge predates the note; the continuous phasor problem and exact normalized output remain logically different.
- **Open:** whether unequal-step Pearson or crystallographic literature already treats precisely the singularity collisions or count extraction: original Weiss–Kiefer full text and focused reference tracing are the gate.
- **Open:** whether a compact-input minimal recurrence shift-span hardness theorem exists elsewhere: expanded-operator/order searches do not settle it. A larger, reproducibly recorded search is the gate.
- **Open:** directional anisotropy may change critical-point and cancellation structure; targeted anisotropic literature and a model match are needed before claiming transfer.
