# C1447 — Bhowmik–Goryainov DDG forward citations

**2026-12-12.** **0 full-text reads** across the two seeds and six citing works. Six were read at
`partial` depth from PDFs, and two at `abstract/metadata only` depth. OpenAlex and
Semantic Scholar each enumerated the same six distinct citing works across the two
seed versions. One citing preprint reports small-case isomorphisms from $Y$ to an
affine-design construction and identifies $X$ as a partial complement of $Y$.
The accessible citing passages yielded no explicit $C(H,u)$ partition for general
$e,K$. One citing work was accessible only at abstract/metadata depth, and the
citing versions of record were outside the full-text coverage.

## Seed identity and scope

- **Preprint** — Anwita Bhowmik and Sergey Goryainov, *Divisible design graphs from
  symplectic graphs over rings with precisely three ideals*. **`partial`**, arXiv
  **2412.04962v1**, posted 2024-12-06, the sole version in the submission history.
  Read Theorems 1–2 in §1, the definition of $H$ and Corollary 1 in §3.2, and
  Problem 1 in §4. The latter asks for an explicit choice of the $H_i,u_i$ realizing
  the partition whose existence Corollary 1 proves. Cache key `arXiv:2412.04962`,
  SHA-256 `5812a6326390ee53e1d125d8a1ddebde522a63bb997e85110501afe0077985f4`.
  [arXiv v1](https://arxiv.org/abs/2412.04962v1),
  [DataCite DOI record](https://api.datacite.org/dois/10.48550/arXiv.2412.04962).
- **Version of record** — same authors, *Divisible design graphs from symplectic graphs
  over rings with a unique non-trivial ideal*, DOI **10.1007/s10623-026-01816-y**,
  published 2026-02-26. **`abstract/metadata only`** from Springer’s subscription
  preview and Crossref. The publisher's PDF URL returned HTML. The DOI and changed title
  agree across the publisher, Crossref, OpenAlex and Semantic Scholar. The author pair
  and abstract describe the same two-family construction with equivalent ring
  conditions. The preprint DOI **10.48550/arXiv.2412.04962** is a separate DataCite
  registration, whose API says version 1 and supplies no related identifier. Crossref's
  journal record supplies no version relation either. The journal's Problem 1 wording
  and main text remain unverified. [Publisher](https://link.springer.com/article/10.1007/s10623-026-01816-y),
  [Crossref record](https://api.crossref.org/works/10.1007/s10623-026-01816-y).

The screen looked for an explicit seed partition and for isomorphisms involving
$X(2e,K)$ or $Y(2e,K)$, including identifications with other constructions and
comparisons across rings. For fixed $e,K$, the degree formulas in preprint
Theorems 1–2 give $k_X-k_Y=q^{4e-2}>0$, so the two graphs are nonisomorphic.

## Index queries and coverage

All queries used pinned identifiers and checked the returned identity wherever
seed metadata was available. The counts below distinguish returned rows, reported
counts and unavailability.

| Index | arXiv seed | Journal seed |
|---|---|---|
| OpenAlex | `W4405173915`, metadata count 4, 4 rows | `W7131677956`, metadata count 4, 4 rows |
| Crossref | REST 404, DataCite registration. Count unavailable | REST 200, `is-referenced-by-count=3`. Forward list unavailable |
| Semantic Scholar | 4 rows from the pinned arXiv citations endpoint. Separate seed metadata count unavailable (429 by arXiv ID, 404 by DataCite DOI) | `deb9e5e5188f8c88229b10a78d1b45c640fdc196`, metadata count 4, 4 rows |

OpenAlex responses were HTTP 200 with `meta.count=4` and `next_cursor=null`
for each version. Semantic Scholar's successful HTTP 200 responses had offset 0
and four rows with no next page. Its arXiv limit-1000 query succeeded once and
then returned 429, so the independent HTTP 200 limit-100 retrieval supplied the
screened list. The 404s, 429s and Crossref Cited-by 401s supply no zero counts.

Exact GET queries used for identity, counts and citing sets:

```text
https://arxiv.org/abs/2412.04962v1
https://api.datacite.org/dois/10.48550/arXiv.2412.04962
https://link.springer.com/article/10.1007/s10623-026-01816-y
https://link.springer.com/content/pdf/10.1007/s10623-026-01816-y.pdf
https://api.openalex.org/works/doi:10.48550/arXiv.2412.04962?select=id,doi,ids,title,authorships,locations,cited_by_count
https://api.openalex.org/works/doi:10.1007/s10623-026-01816-y?select=id,doi,ids,title,authorships,locations,cited_by_count
https://api.openalex.org/works?filter=cites:W4405173915&per_page=200&cursor=*&select=id,doi,ids,title,authorships,publication_year,abstract_inverted_index,open_access,locations
https://api.openalex.org/works?filter=cites:W7131677956&per_page=200&cursor=*&select=id,doi,ids,title,authorships,publication_year,abstract_inverted_index,open_access,locations
https://api.crossref.org/works/10.48550/arXiv.2412.04962
https://api.crossref.org/works/10.1007/s10623-026-01816-y
https://doi.crossref.org/servlet/getForwardLinks?doi=10.48550/arXiv.2412.04962&include_postedcontent=true
https://doi.crossref.org/servlet/getForwardLinks?doi=10.1007/s10623-026-01816-y&include_postedcontent=true
https://api.semanticscholar.org/graph/v1/paper/DOI:10.48550/arXiv.2412.04962?fields=title,authors,externalIds,citationCount,url
https://api.semanticscholar.org/graph/v1/paper/ARXIV:2412.04962?fields=title,authors,externalIds,citationCount,url
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s10623-026-01816-y?fields=title,authors,externalIds,citationCount,url
https://api.semanticscholar.org/graph/v1/paper/ARXIV:2412.04962/citations?limit=1000&offset=0&fields=title,abstract,authors,year,externalIds,url,openAccessPdf,contexts
https://api.semanticscholar.org/graph/v1/paper/ARXIV:2412.04962/citations?limit=100&fields=title,abstract,authors,year,externalIds,url,openAccessPdf,contexts
https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s10623-026-01816-y/citations?limit=1000&offset=0&fields=title,abstract,authors,year,externalIds,url,openAccessPdf,contexts
```

Crossref's HTTPS forward endpoint returned 401 `No login info in request` for
both seeds. The service documentation was consulted at **`partial`** depth (public
HTML as served on the search date, “Retrieve citation matches using HTTPS POST”).
[Crossref Cited-by documentation](https://www.crossref.org/documentation/cited-by/retrieve-citations/).

For a check on the already enumerated works, the following exact Crossref GETs
were screened on deposited `reference` fields for the two seed identifiers or
titles. The first three each deposited one matching journal DOI. The fourth
and fifth had 12 and 17 reference rows, respectively, with no matching seed field.
The fifth initially returned 429 and succeeded on retry.
The three confirmed deposits corroborate the journal count of 3. Membership of
Crossref's authenticated forward list remains unverified.

```text
https://api.crossref.org/works/10.1007/s10623-026-01922-x
https://api.crossref.org/works/10.1007/s10623-026-01973-0
https://api.crossref.org/works/10.1002/jcd.70040
https://api.crossref.org/works/10.1016/j.disc.2025.114824
https://api.crossref.org/works/10.1016/j.disc.2025.114717
```

Each enumerable index supplied a four-work list for each version, with two works
on both lists. The unions agreed after DOI/arXiv deduplication. The six rows below
are the entire largest available union. Screened titles and abstracts, plus
returned in-text contexts. OpenAlex supplied abstracts for 0/4 preprint-side
and 2/4 journal-side rows. Semantic Scholar supplied abstracts for 4/4 of each,
and contexts for 2/4 and 1/4, respectively. All six unique works had an abstract.
For the five available citing PDFs, the extracted text was screened line by line
with this case-insensitive pattern, and the matching bibliography and actual
in-text citations and relevant sections were inspected.

```text
2412\.04962|01816-y|Bhowmik|symplectic\s+graphs?\s+over\s+rings|(?<!\w)[XY]\s*\(\s*2e\s*,|C\s*\(\s*H\s*,|canonical\s+partition|partial\s+complement|isomorph\w*
```

In both screens, a positive required a passage applying a partition or isomorphism
claim to the **seed graphs**. Parameter matches were recorded separately.

## Citing works and read depths

Here **arXiv**, **journal** and **both** describe the index lists on which a
citing work appeared. The cited version in a bibliography may differ from the
index assignment.

| Citing work and index list | Depth, version, access and sections | Finding |
|---|---|---|
| Kabanov, *Construction of divisible design graphs using affine designs*, arXiv | **`partial`**, arXiv **2502.12503v2**, PDF cache key `arXiv:2502.12503`, SHA-256 `4c666341dafbd40b67e748f831307cb08d0a06b3c43fe438221fa48274bbdbc3`. Read §5, §7 and seed-citing passages in §§1 and 6, ref. [1]. Journal DOI `10.1016/j.disc.2025.114717`, **`abstract/metadata only`** via index abstract and Crossref reference metadata. | §5 identifies $X$ as the partial complement of $Y$ and reports computational checks identifying $Y(4,K)$ with examples of Construction 1 for $K=\mathbb Z/p^2\mathbb Z$ and $K=\mathbb F_p[x]/(x^2)$, $p=2,3$. The section gives a general parameter match and leaves the choice of suitable bijections for a general identification. §7 asks whether any seed graph can be obtained from the constructions by suitable choices. The seed partition and mutual isomorphism of the two ring cases remain open in these passages. |
| De Bruyn, Goryainov, Ma and Xie, *Divisible design graphs obtained by plugging a difference set into a construction for antipodal distance-regular graphs of diameter 3*, both | **`partial`**, arXiv **2607.05043v1**, PDF cache key `arXiv:2607.05043`, SHA-256 `7107612e8b7b752e066ba616a0b40115a181469cc349d2da46454288cd5da87b`. Read §1 citation, §4 theorem passage and ref. [3]. Published DOI `10.1007/s10623-026-01922-x`, **`abstract/metadata only`** via index abstract and Crossref reference metadata. | Preprint §1 cites the seed in a list. §4's Cayley graph isomorphisms concern the authors’ own family. The published deposit points to the seed journal DOI. |
| Ryabov, *Divisible design graphs from Higmanian association schemes*, both | **`partial`**, arXiv **2601.18370v1**, PDF cache key `arXiv:2601.18370`, SHA-256 `7ace40d810359f1807481375e5dd13ab60306a4bef0ba069dcb25f35d05e2785`. Read §1 citation, §7 opening and ref. [2]. Published DOI `10.1007/s10623-026-01973-0`, **`abstract/metadata only`** via index abstract and Crossref reference metadata. | The preprint cites the seed among constructions. Its screened discussion concerns fusions of scheme relations. The published deposit points to the seed journal DOI. |
| Bhowmik, De Bruyn and Goryainov, *Divisible design graphs with selfloops*, arXiv | **`partial`**, arXiv **2505.03276v1**, PDF cache key `arXiv:2505.03276`, SHA-256 `f163e9a2471db69f42661b55694aaaf7fe0abfc5fbaf8660b20400f695bd4bfe`. Read §1 citation, §3.3 opening and ref. [2]. Journal DOI `10.1016/j.disc.2025.114824`, **`abstract/metadata only`** via index abstract and Crossref reference metadata. | The §1 citation lists related proper DDGs. §3.3 studies switching of loop-allowed DDGs. |
| De Bruyn, Goryainov, Ma and Xie, *Divisible design graphs from a construction of antipodal distance-regular graphs based on Ree groups and Suzuki groups*, journal | **`partial`**, arXiv **2611.23077v1**, PDF cache key `arXiv:2611.23077`, SHA-256 `ff7dd3401dc7c62ef42d0a211c5392693e718a9db5c99613d0bc4f5b09ab3690`. Read §1 citation, §3 opening and ref. [2]. | The preprint cites the journal seed in a DDG literature list and constructs its own coset-graph family. |
| Kabanov, *Divisible Design Graphs Derived From Collections of Affine Designs*, journal | **`abstract/metadata only`**, published DOI `10.1002/jcd.70040`. Read Crossref abstract and reference metadata and Semantic Scholar abstract. Wiley full HTML, PDF and full XML returned 403. Existing cache key `10.1002/jcd.70040`, SHA-256 `37fef9a9721e92a27872f58d04839e63b9c782b50f441c16ce225e8f10ba2c24`, is a rejected HTML capture. | The abstract describes two affine-design constructions. The reference deposit confirms the seed journal DOI. The role of the citation and any further partition or isomorphism results are unresolved. |

Four additional citing-version-of-record metadata views are noted inside the five
preprint rows. The opening count uses the eight primary records audited (two seed
versions and six citing works with their best accessible version), with those four
additional metadata views used only to corroborate identifiers and citations.
The failed Wiley access queries were
`https://onlinelibrary.wiley.com/doi/full/10.1002/jcd.70040`,
`https://onlinelibrary.wiley.com/doi/pdf/10.1002/jcd.70040` and
`https://onlinelibrary.wiley.com/doi/full-xml/10.1002/jcd.70040`.
The five inspected citing PDFs and the seed PDF were hash-checked against the
cache. The bounded result applies to the enumerated works at the recorded depth.
The inaccessible Crossref list, unavailable journal text and citations absent
from the queried graphs leave forward-citation closure open.
