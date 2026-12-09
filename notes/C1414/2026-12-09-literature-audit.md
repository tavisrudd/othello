# C1414 literature audit: reciprocal self-intersections and rank strata of conference eigenspaces

**Lane**: `conference-networks` · **Card**: C1414 · **Date**: 2026-12-09
**Conventions**: `notes/literature-audit-conventions.md` (binding). This is a bounded audit of the
claims in the untrusted packet `notes/C1414/packet/conference-math-first-packet/`
(`MATH_FIRST_LITERATURE.md` §§1-4 and `notes/05-reciprocal-rank-strata.md`). It is not a novelty
clearance. Every "not located" verdict below carries "to our knowledge" and the coverage caveat of
the Coverage section (MathSciNet NOT COVERED).

## Opening summary

Read depth: **0 sources read at full text cover-to-cover.** Six sources were read `partial` from
cached full-text PDFs, with the sections listed in the sources table: Kummer-Vinzant preprint,
Clarke et al. 2025 preprint, Bocci-Carlini-Kileel preprint, Tropp preprint, Farber-Schütz
preprint, and the Laurent-Poljak CWI report (title/abstract/introduction page only, from page
images, because its text layer is font-garbled). All other sources are `abstract/metadata only`
or `secondary only`.

- **Q1 (Kummer-Vinzant priority).** Confirmed. In arXiv:1610.04584v1 §5, Definition 5.1 (Bi-Chow
  form on Gr(d,n) x Gr(n-d,n)), Theorem 5.2 and Lemma 5.3 (equation of L⋆M for generic L, M) are
  as the packet says. The proof of Lemma 5.3 states verbatim that L^{-1} ∩ M ∩ (C*)^n is nonempty
  iff the all-ones vector lies in L⋆M. With L = M = E and d = n/2 this is the packet's fiber
  identity, as a nonemptiness criterion. So the reciprocal formulation and the fiber identity are
  **pre-empted**. Kummer-Vinzant say nothing about the self-paired case L = M, about special
  (non-generic) pairs, or about excess-dimensional fibers or their components. The packet's
  component classification of the special conference fiber is **not pre-empted** by this source.
- **Q2 (forward citations of Kummer-Vinzant).** The three graphs give different counts: OpenAlex
  16, Semantic Scholar 15, Crossref `is-referenced-by-count` 7. The screened union of the
  OpenAlex and Semantic Scholar lists has 17 records. One citing work is close and was promoted:
  Clarke, Dewar, Gallet, Grasegger, Green Tripp, Smith et al., *Counting fibres of the Hadamard
  product using Bergman fans*, arXiv:2511.22646 (2025). It counts the **generic** fibre of the
  Hadamard map U x V → C^E (Theorem 1.3, generic λ, dim U + dim V = |E|+1). It does not treat
  special fibres, U = V, or positive-dimensional fibres. Nothing in the set treats conference
  matrices, equiangular tight frames, phase retrieval, or unit-modulus points of z, 1/z ∈ L.
  Clarke et al. is a **must-cite** neighbour that the packet does not know about.
- **Q3 (order-10 and order-26 completeness).** Targeted arXiv, zbMATH Open, OpenAlex and Crossref
  queries located no classification of unit-modulus or rank-2 points in conference or Paley
  eigenspaces, no Kuramoto or XY ground-state classification for conference couplings, and no
  polygon-space components of such varieties. All three are **not located, to our knowledge**.
  Tropp (arXiv:1801.00749) has no conference, equiangular-tight-frame or order-10 example. His
  quoted Laurent-Poljak dimension bound for simplicial faces implies, by our own inference, that
  the 5-dimensional order-10 face is not simplicial. That agrees with the packet. Bocci-Carlini-Kileel
  (the arXiv id is **1504.04301**, not 1502.xxxxx) treat images, degrees and generic
  multiplicities of Hadamard products. They make no statement about special fibres over [1]; their
  Example 6.3 notes the singular locus of a Hadamard square. The Paley-26 two-graph source
  (Gyürki-Klin-Ziv-Av 2020, DOI 10.1007/978-3-030-32808-5_4) is **closed access and could not be
  read**. Whether it classifies the 130 ±1 eigenvectors' support partitions is therefore an
  **open gap**. Our only evidence on its §25 is the untrusted C1415 intake packet.
- **Q4 (polygon spaces).** Farber-Schütz (arXiv:math/0609140) explicitly cover the equilateral
  planar n-gon with n even (Example 4, the non-generic length vector), so the real equilateral
  hexagon space is **standard**. No source was located that states irreducibility of the
  complexified equilateral planar hexagon variety {Σu_i = 1, Σu_i^{-1} = 1} in a torus. That is
  **not located, to our knowledge**. The packet's own irreducibility proof should be presented
  as a lemma, not a headline claim. Kapovich-Millson 1995 (JDG) could not be accessed beyond its
  abstract and remains a gap for real singularities.

## Sources

Read-depth vocabulary per conventions. "KV" is Kummer-Vinzant, "BCK" is Bocci-Carlini-Kileel.
All bibliographic detail comes from the consulted source named in the row.

| #  | Source                                                                                                                                                                                                | Read depth               | Access / version / sections relied on                                                                                                                                                                                                                                        | Cache key / SHA-256                                                                                 |
|----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| S1 | M. Kummer, C. Vinzant, *The Chow form of a reciprocal linear space*, arXiv:1610.04584v1 (2016)                                                                                                        | `partial`                | arXiv PDF v1. Read: abstract, introduction, §5 in full (Def 5.1, Thm 5.2, Lemma 5.3 + proof, proof of Thm 5.2, Ex 5.4); statements of Thm 3.1, Thm 4.1, Thm 4.5; keyword greps over the whole text for "special", "fiber", "self", "excess", "L = M" (no relevant hits)      | `arXiv:1610.04584` / `90d2f761f3e10645c68e432947d33ba01c32fadb698d60ed146b25a69f318e80`             |
| S2 | Same, journal version: Michigan Math. J. 68(4) (2019) 831-858, DOI 10.1307/mmj/1571731287                                                                                                              | `abstract/metadata only` | Crossref record (title, venue, vol/issue/pages, date 2019-11-01); OpenAlex W2539094703; zbMATH Zbl 1470.14096 (review text unavailable: "contents unavailable due to conflicting licenses"). Journal numbering NOT reconciled with preprint; S1 verdicts are about the preprint | not cached                                                                                          |
| S3 | O. Clarke, S. Dewar, M. Gallet, G. Grasegger, D. Green Tripp, B. Smith et al., *Counting fibres of the Hadamard product using Bergman fans*, arXiv:2511.22646v1 (2025)                                | `partial`                | arXiv PDF v1. Read: abstract, §1 through Problem 1.1, Def 1.2, Thm 1.3, Thm 1.4, Rem 1.5; Cor 4.3 and Rem 4.4; greps for "U = V", "non-generic", "special fib", "excess", "conference", "self" (no relevant hits). Author list from arXiv API, truncated in our record after six | `arXiv:2511.22646` / `d6c4be42caca0378bb35bfeaa95c78b2d10347290455c217fd8fe778f5a5494c`             |
| S4 | C. Bocci, E. Carlini, J. Kileel, *Hadamard products of linear spaces*, arXiv:1504.04301v2; J. Algebra 448 (2016) 595-617, DOI 10.1016/j.jalgebra.2015.10.008                                         | `partial`                | arXiv PDF v2 (journal ref per arXiv: J. Algebra 448 (2016) 595-617; Crossref agrees). Read: abstract, statement list, §6.1 (Ex 6.1, Rem 6.2, Ex 6.3), Prop 6.4, Thm 6.8 + proof, Rem 6.9, start of Cor 6.10; greps for "fib", "reciprocal", "inverse". Journal version not read           | `arXiv:1504.04301` / `c1f867a090ee70d1a2b9fbf2b2345bdcac7d9234cbb9f622042e55b2340ca3fb`             |
| S5 | J. A. Tropp, *Simplicial faces of the set of correlation matrices*, arXiv:1801.00749v1; Discrete Comput. Geom. 60(2) (2018) 512-529, DOI 10.1007/s00454-017-9961-0                                    | `partial`                | arXiv PDF v1. Read: table of headings, §2.1-2.2 (Facts 2.5-2.8), §2.7 (Fact 2.12), start of §3; greps for "equiangular", "conference", "Paley", "tight frame", "example" (no conference/ETF/order-10 example). Journal version metadata from Crossref                           | `arXiv:1801.00749` / `298b870cf6cebd2eee3028c99b71e355715829dc0e27e7cb9b476f126b335b3d`             |
| S6 | M. Laurent, S. Poljak, *On the facial structure of the set of correlation matrices*, SIAM J. Matrix Anal. Appl. 17(3) (1996) 530-547, DOI 10.1137/0617031                                             | `partial`                | Green OA copy found by OpenAlex: CWI Report BS-R9501 (1995), the preprint version, not the journal version. Text layer is font-garbled, so only title page and the page with abstract + §1 opening were read as page images. Body (dimension formula, examples) NOT read       | `10.1137/0617031` (CWI report bytes) / `bc8f1567fb3d2b23f24f36c0979fd47caca56646c6804d8d8850665fc39d0da1` |
| S7 | M. Farber, D. Schütz, *Homology of planar polygon spaces*, arXiv:math/0609140v1; Geom. Dedicata 125(1) (2007) 75-92, DOI 10.1007/s10711-007-9139-7                                                     | `partial`                | arXiv PDF v1. Read: abstract, §1 definition of M_ℓ, Example 4 (equilateral, n even, non-generic), Theorem 3 vicinity; greps "equilateral", "hexagon", "complex", "irreducib". Journal metadata from Crossref                                                                    | `arXiv:math/0609140` / `d66aeac661cde2228b35d9b4ef93efc019dbdcffd924d123b361375fefab3843`           |
| S8 | D. Antolini, S. Dewar, S. Tanigawa, *Dilworth truncations and Hadamard products of linear spaces*, arXiv:2508.04798v1; SIAM J. Discrete Math. 40(3) (2026) 1304-1323 per arXiv journal ref          | `abstract/metadata only` | arXiv API abstract. PDF fetched and cached but not read                                                                                                                                                                                                                      | `arXiv:2508.04798` / `33136d3052c1c524344d779987210600569843340bc055400c929cae4bb2f6ad`             |
| S9 | Š. Gyürki, M. Klin, M. Ziv-Av, *The Paulus-Rozenfeld-Thompson graph on 26 vertices revisited and related combinatorial structures*, in *Isomorphisms, Symmetry and Computations in Algebraic Graph Theory*, Springer Proc. Math. Stat. (2020) 73-154, DOI 10.1007/978-3-030-32808-5_4 | `abstract/metadata only` (metadata only; no abstract obtainable) | Crossref record (authors, venue, pages); zbMATH Zbl 1442.05248 (listing); OpenAlex `oa_status: closed`; Semantic Scholar abstract elided by publisher; Springer landing page returned a JavaScript challenge. Content claims about its §25 are `secondary only` via the untrusted C1415 intake packet (`notes/C1415/intake/LITERATURE_AUDIT.md`, line 11, its own read depth unstated), which also gives the first author as "Gábor", whereas Crossref gives "Štefan" | not cached (closed)                                                                                 |
| S10 | M. Kapovich, J. J. Millson, *On the moduli space of polygons in the Euclidean plane*, J. Differential Geom. 42 (1995): Crossref/OpenAlex list two records, 10.4310/jdg/1214457034 (42(1) 133-164) and 10.4310/jdg/1214457237 (42(2) 430-464) | `abstract/metadata only` | OpenAlex abstracts. Project Euclid PDF request returned HTML, recorded in the cache as `not-a-pdf`. The double record was not resolved                                                                                                                                           | `10.4310/jdg/1214457237` recorded `not-a-pdf`; nothing cached                                       |
| S11 | Y. Kamiyama, *On the middle dimensional homology classes of equilateral polygon spaces*, arXiv:1507.03161 (2015; zbMATH Zbl 1337.55019)                                                                | `abstract/metadata only` | arXiv API abstract (planar equilateral n-gons, n odd, homology)                                                                                                                                                                                                             | not cached                                                                                          |
| S12 | J.-C. Hausmann, A. Knutson, *The cohomology ring of polygon spaces*, arXiv:dg-ga/9706003                                                                                                              | `abstract/metadata only` | arXiv API abstract (planar polygon spaces via spatial ones; equilateral case)                                                                                                                                                                                                | not cached                                                                                          |
| S13 | N. Daundkar, P. Deshpande, *Building planar polygon spaces from the projective braid arrangement*, arXiv:2204.10278                                                                                   | `abstract/metadata only` | arXiv API abstract (generic side lengths; real compactification)                                                                                                                                                                                                            | not cached                                                                                          |
| S14 | *Principal Matroid Determinants* (authors not retrieved; S15's abstract attributes the notion to Matsubara-Heo and Telen), arXiv:2604.24667                                                                                                     | `abstract/metadata only` | OpenAlex abstract (KV citing set)                                                                                                                                                                                                                                            | not cached                                                                                          |
| S15 | *Splitting the Matroid Determinant*, arXiv:2609.34382                                                                                                                                                 | `abstract/metadata only` | OpenAlex abstract (KV citing set; factorization of principal matroid determinant)                                                                                                                                                                                            | not cached                                                                                          |
| S16 | *From MHV Gravity Amplitudes and Hodges map to Pentad Varieties*, arXiv:2611.00864                                                                                                                    | `abstract/metadata only` | OpenAlex abstract (KV citing set; "Hadamard ratio" of two varieties)                                                                                                                                                                                                         | not cached                                                                                          |
| S17 | *Coordinate-wise powers of algebraic varieties*, DOI 10.1007/s13366-019-00481-8                                                                                       | `abstract/metadata only` | OpenAlex/S2 abstract (KV citing set)                                                                                                                                                                                                                                         | not cached                                                                                          |
| S18 | K. Fallon, J. W. Iverson, *Conference signals: Applications, existence, and constructions*, arXiv:2610.09169 (2026)                                                                                  | `abstract/metadata only` | arXiv API abstract (DFT-eigen flat functions; not the conference-eigenspace object)                                                                                                                                                                                         | not cached                                                                                          |
| S19 | A. S. Bandeira, D. Kunisky, *A Gramian description of the degree 4 generalized elliptope*, arXiv:1812.11583                                                                                          | `abstract/metadata only` | arXiv API abstract (only hit for elliptope + equiangular; degree-4 SOS, not our face)                                                                                                                                                                                        | not cached                                                                                          |
| S20 | M. Nisse, *Real surfaces with amoebas of maximal volume*, arXiv:2612.08825 (2026)                                                                                                                     | `abstract/metadata only` | arXiv API abstract (fibres of the amoeba map, not of Hadamard fibres over [1])                                                                                                                                                                                              | not cached                                                                                          |

The rest of the Kummer-Vinzant and Bocci-Carlini-Kileel citing sets are covered by the set
records below, not by individual rows.

## Q1 detail: what Kummer-Vinzant §5 states (preprint v1)

- **Definition 5.1.** The Bi-Chow form P(L, M) lives in the coordinate ring of Gr(d,n) x Gr(n-d,n).
  It is a sum over spanning forests F of the (d-1)-skeleton of the complete simplicial complex
  K_n, with c_F = |H_{d-2}(F,R)|^2 taken from Theorem 4.5. The preceding paragraph says that the
  condition L^{-1} ∩ M ∩ (C*)^n ≠ ∅ is symmetric in (L, M) and "defines a locus of codimension-one"
  on which P vanishes. Specialising either argument to a specific (generic) space gives the
  Chow form of the reciprocal space.
- **Theorem 5.2.** For generic L ∈ Gr(d,n) and M ∈ Gr(n-d,n), L⋆M is a hypersurface cut out by the
  cleared-denominator form of P(x^{-1}⋆L, M), of degree binom(n-2, d-1). This matches the BCK
  degree [BCK Thm 6.8].
- **Lemma 5.3.** For generic L and M, L⋆M ∩ (C*)^n is the hypersurface P(x^{-1}⋆L, M) = 0. The proof
  includes the claim that L^{-1} ∩ M ∩ (C*)^n is nonempty iff 1 ∈ L⋆M.
- **Hypotheses.** Theorem 5.2 and Lemma 5.3 assume generic L and M. Theorem 4.5, which supplies the
  c_F formula, assumes that all Plücker coordinates of L are nonzero. Theorem 3.1 (Chow form of
  L^{-1} for any real L not in a coordinate hyperplane) has no genericity hypothesis but concerns a
  single reciprocal space.
- **Silences.** The text does not discuss L = M, special or non-generic pairs, the dimension or
  components of L^{-1} ∩ M when it is positive-dimensional, or vanishing Plücker coordinates in
  §5. Full-text greps for "special", "self", "excess" and "fiber" found only unrelated uses.

**Auditor's inference.** The self-pair (E, E) with dim E = n/2 is a point of Gr(m,2m) x Gr(m,2m).
X_E is nonempty iff that point lies on the Bi-Chow locus, so KV supply the incidence formulation and
a nonemptiness test for generic data. They do not supply a component theory. Whether conference
eigenspaces have all Plücker coordinates nonzero was not checked. This matters before any use of
the Theorem 4.5 formula at (E, E).

## Q2 citation-graph record

**Seed.** DOI `10.1307/mmj/1571731287` = arXiv `1610.04584` = OpenAlex `W2539094703` = Semantic
Scholar `0d34aa6bc5e2e455330c2a357d8c5e4d75ab0ef8` (its externalIds list the same DOI and arXiv
id). All lookups used the pinned DOI, never a title search.

| Graph            | Count | Query (verbatim)                                                                                                                        | Empty-vs-error handling                                                        |
|------------------|-------|-----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| OpenAlex         | 16    | `https://api.openalex.org/works/doi:10.1307/mmj/1571731287` (cited_by_count); list `https://api.openalex.org/works?filter=cites:W2539094703&per-page=100` (meta.count 16, 16 returned) | HTTP 200 with a parsed `meta.count`; a nonzero count is not ambiguous          |
| Crossref         | 7     | `https://api.crossref.org/works/10.1307/mmj/1571731287` field `is-referenced-by-count`                                                  | HTTP 200 with a parsed message. The citing list is not public (needs membership), so the count only |
| Semantic Scholar | 15    | `https://api.semanticscholar.org/graph/v1/paper/DOI:10.1307/mmj/1571731287?fields=title,citationCount,externalIds`; list `.../DOI:10.1307/mmj/1571731287/citations?fields=title,abstract,externalIds,year&limit=100` (15 returned) | One arXiv-id call returned HTTP 429, recorded as an error and not as zero; the DOI call succeeded |

The counts disagree: Crossref has fewer than half the OpenAlex count. This is a reportable
indexing gap, not a finding about the literature.

**Set screened.** The union of the OpenAlex and Semantic Scholar lists has 17 records after
normalised-title de-duplication. One Semantic Scholar stub titled "COMPACTIFICATIONS OF" (author
Colin Crowley, no year, no abstract) is probably the same work as OpenAlex's *Hyperplane
Arrangements and Compactifications of Vector Groups* (IMRN 2026). That identification is the
auditor's inference. Screening ran over title plus abstract: the OpenAlex inverted-index
abstract, falling back to the Semantic Scholar abstract. 16 of the 17 records had an abstract.
The mechanical discriminator was this case-insensitive regex:

    hadamard|reciprocal|fib(?:er|re)|conference|equiangular|tight frame|phase retrieval|unit[- ]modulus|self-reciprocal|inverse

All 17 titles were then read by eye. Regex hits: Clarke et al. (fibre, hadamard), *Coordinate-wise
powers* (reciprocal), *Principal Matroid Determinants* (reciprocal), *Splitting the Matroid
Determinant* (reciprocal), *Pentad Varieties* (hadamard), *Real fibered morphisms and Ulrich
sheaves* ("fiber" in the sense of real fibered morphisms). The promoted members are S3, S14-S17.
Only S3 is close: it addresses the generic fibre count of the Hadamard map. No member treats a
special or self-paired fibre, conference matrices, equiangular tight frames, phase retrieval, or
unit-modulus intersections.

**Side screen, BCK citing set.** This is not required by the brief and is recorded for
completeness. Seed DOI `10.1016/j.jalgebra.2015.10.008` = OpenAlex `W2151535529`. Counts: OpenAlex
`cited_by_count` 55 (52 returned by `filter=cites:W2151535529`), Crossref 34, Semantic Scholar list
47. The union of 58 records was screened with the regex
`fib(?:er|re)|reciprocal|self|conference|equiangular|phase retrieval|unit[- ]modulus|inverse`.
The only new fibre-related hit was S20, which is unrelated. S3 recurs in this set. No
conference, equiangular-tight-frame or special-fibre work was found.

zbMATH Open citing queries (`rf:1470.14096`, `rf:1387.14151`) returned the API's "No results
found" 404. This syntax is probably unsupported by the API (auditor's inference), so zbMATH gives
no citing count. That is recorded as not obtained, not as zero.

## Q3/Q4 search record (load-bearing queries, verbatim)

**Status semantics.**
- arXiv API: HTTP 200 with a parsed `opensearch:totalResults` is a real result. A positive
  control `abs:"conference matrix"` returned 8.
- zbMATH Open API (`/v1/document/_search?search_string=...`): HTTP 404 with
  `internal_code: "successful access. No results found."` means empty. HTTP 502 means error;
  three such responses were retried until a 200 or 404 arrived.
- OpenAlex and Crossref: HTTP 200 with a parsed total. Crossref relevance ranking is
  loose, so only the top 5 results were screened. One Crossref HTTP 429 was retried.

| Service  | Query                                                                         | Total | Relevant hits                    |
|----------|-------------------------------------------------------------------------------|-------|----------------------------------|
| arXiv    | `abs:"conference matrix" AND abs:Kuramoto`                                    | 0     | -                                |
| arXiv    | `abs:"conference matrices" AND abs:Kuramoto`                                  | 0     | -                                |
| arXiv    | `abs:"conference matrix" AND abs:"ground state"`                              | 0     | -                                |
| arXiv    | `abs:"conference matrices" AND abs:"ground state"`                            | 0     | -                                |
| arXiv    | `abs:"conference matri*" AND abs:eigenspace AND abs:"unimodular"`             | 0     | -                                |
| arXiv    | `abs:Paley AND abs:"XY model"`                                                | 0     | -                                |
| arXiv    | `abs:"Paley" AND abs:Kuramoto`                                                | 2     | none (Cayley-graph twisted states) |
| arXiv    | `abs:Kuramoto AND abs:"two-graph"`                                            | 2     | none                             |
| arXiv    | `abs:elliptope AND abs:"equiangular"`                                         | 1     | none (S19)                       |
| arXiv    | `abs:"reciprocal linear space" AND abs:"Hadamard"`                            | 0     | -                                |
| arXiv    | `abs:"reciprocal linear space"`                                               | 9     | S1, S14, S15; others not close   |
| arXiv    | `abs:"Hadamard product" AND abs:"linear spaces" AND abs:fiber`                | 0     | -                                |
| arXiv    | `abs:"Hadamard product" AND abs:fibre`                                        | 3     | S3 (S20 and a physics paper not close) |
| arXiv    | `abs:"Hadamard products" AND abs:"linear spaces"`                             | 5     | S3, S4, S8                       |
| arXiv    | `abs:"equilateral hexagon"`                                                   | 6     | none                             |
| arXiv    | `abs:"equilateral polygon" AND abs:"complex"`                                 | 1     | S11 (topology only)              |
| arXiv    | `abs:"polygon spaces" AND abs:irreducible`                                    | 0     | -                                |
| arXiv    | `abs:"polygon space" AND abs:complexification`                                | 0     | -                                |
| arXiv    | `abs:"planar polygon" AND abs:"complex algebraic"`                            | 0     | -                                |
| arXiv    | `abs:"planar polygon spaces"`                                                 | 6     | S12, S13 (topology)              |
| arXiv    | `abs:Paulus AND abs:Rozenfeld`; `au:Klin AND au:Ziv`; `au:"Ziv-Av"`           | 0 each | no arXiv version of S9 located (`au:Klin` alone returns 27, a positive control) |
| zbMATH   | `any:"conference matrix" & any:eigenvector`                                   | 0     | -                                |
| zbMATH   | `any:"conference matrices" & any:"ground state"`                              | 0     | -                                |
| zbMATH   | `any:Kuramoto & any:"conference matrix"`                                      | 0     | -                                |
| zbMATH   | `any:elliptope & any:"conference matrix"`                                     | 0     | -                                |
| zbMATH   | `any:elliptope & any:"tight frame"`                                           | 0 (after one 502) | -                    |
| zbMATH   | `any:elliptope & any:equiangular`                                             | 1     | S19                              |
| zbMATH   | `any:"Hadamard product" & any:fiber & any:"linear space"`                     | 0     | -                                |
| zbMATH   | `any:"reciprocal linear space"`                                               | 5     | S1, S14 (others not close)       |
| zbMATH   | `any:"polygon space" & any:equilateral & any:complex`                         | 1     | S11                              |
| zbMATH   | `any:"polygon space" & any:irreducible`                                       | 2     | S13 (and a quantization paper), not close |
| zbMATH   | `any:Paulus & any:Rozenfeld`                                                  | 2     | S9 and its proceedings volume    |
| OpenAlex | `conference matrix Kuramoto`                                                  | 5917  | top 5: none                      |
| OpenAlex | `conference matrix XY model ground states`                                    | 29619 | top 5: none                      |
| OpenAlex | `Paley conference matrix eigenspace unimodular vectors`                       | 23    | top 5: S18 only, not close       |
| OpenAlex | `reciprocal linear space self-intersection Hadamard fiber`                    | 192   | top 5: none                      |
| OpenAlex | `complex equilateral hexagon space irreducible variety`                       | 313   | top 5: none                      |
| OpenAlex | `elliptope face equiangular tight frame low rank`                             | 2     | S19 and a related paper, not close |
| OpenAlex | `complexified configuration space planar equilateral polygon linkage algebraic variety` | 1 | none                          |
| Crossref | `conference matrix eigenspace unimodular vectors Kuramoto ground states`      | top 5 | none                             |
| Crossref | `reciprocal linear space Hadamard product fiber special`                      | top 5 | none                             |
| Crossref | `equilateral hexagon space complex irreducible component`                     | top 5 | none (after one 429)             |

Several OpenAlex top-5 lists contained unreviewed 2026 Zenodo deposits with titles unrelated to the
object. These were screened out by title.

## Coverage statement

- **NOT COVERED: MathSciNet.** It needs institutional authentication and was not attempted. Every
  "not located" verdict keeps "to our knowledge".
- **NOT COVERED: Google Scholar.** It blocks automated access, so its citing counts were not used.
- **Could not access (open gaps; these license nothing):**
  - S9, the Gyürki-Klin-Ziv-Av PRT chapter. It is closed access, the abstract is elided, and
    Springer returned a JavaScript challenge. Whether it classifies the 130 ±1 eigenvector
    support partitions, block tori, or anything beyond pair orbitals and cuts is unknown. This
    gap gates the packet claim that the 1950/1170/325 torus counts are new as combinatorics.
  - S10, Kapovich-Millson 1995. The Project Euclid PDF returned HTML. This gates statements on
    real singularities and algebraic structure of planar polygon spaces.
  - S2, the KV journal version. Not fetched, so theorem numbering is not reconciled.
  - S6, the Laurent-Poljak body. The CWI text layer is garbled and only the abstract page was read
    as an image. The face-dimension formula and the examples were not verified against it. The
    packet's dimension formula is attributed to Laurent-Poljak only via Tropp's Facts 2.5-2.7
    (S5, partial) and the packet itself.
  - A zbMATH citing-set count was not obtained (see Q2).
- **Searched and found nothing** (within the queries above): conference or Paley eigenspace
  unit-modulus or rank-2 classifications; Kuramoto or XY ground states with conference coupling;
  polygon-space components of reciprocal or Hadamard fibers; elliptope faces cut out by conference
  or equiangular-tight-frame eigenspaces; special or self-paired Hadamard fibers over [1];
  irreducibility of complexified equilateral planar polygon varieties.
- **Not searched:** Schur-product and coding-theory decomposability (packet §2, Randriambololona),
  Raja-Ganesh and the physics literature (packet §5), Gram spectrahedra, Scholten-Vinzant and
  Briand-Kayser-Weigert beyond what appeared in the citing sets. These are outside this brief.

## Claim-level verdicts

| Packet claim                                                                                                     | Verdict                                       | Basis                                                                                                                                         |
|------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| Reciprocal formulation X_E = L ∩ inv(L ∩ T) ∩ T; bi-Chow incidence for complementary dimensions                 | Pre-empted                                    | S1 §5 Def 5.1 and the paragraph before it                                                                                                     |
| Fiber identity: X_E = fiber of (L∩T)x(L∩T) → T over [1]                                                          | Pre-empted (as a nonemptiness equivalence)    | S1 Lemma 5.3 proof. Describing the fiber's points is immediate from it (auditor's inference)                                                  |
| Generic fibre cardinality / degree of Hadamard products of linear spaces                                         | Pre-empted, not claimed by the packet          | S3 Thm 1.3, Cor 4.3; S4 Thm 6.8; S1 Thm 5.2. **S3 is new to the packet and must be cited**                                                    |
| Expected dimension -1; nonempty X_E is an exceptional section                                                    | Standard (immediate count)                    | Auditor's inference from the dimension counts in S1/S3                                                                                        |
| dim F_E = m(m-3)/2 (elliptope face dimension)                                                                   | Standard                                      | Laurent-Poljak via S5 §2.2 (`secondary only` for the formula; S6 body not read)                                                                |
| Order-10 face is not a simplex; low-rank strata are simplicial skeleta                                           | Consistent with standard bounds; specific statement not located (to our knowledge) | S5 Fact 2.7: simplicial dim k needs k(k+1) ≤ 2(n-1) = 18, so k ≤ 3 < 5 (auditor's inference). No order-10 conference example in S5 |
| Order-10: D_1, D_2, D_3 = 6 points, 15 lines, 20 planes with squarefree monomial ideals; X_E = 15 punctured lines | Not located (to our knowledge)                | No hit in the Q3 searches; S5 has no such example; S6 body unread (gap)                                                                       |
| Order-26: ≥ 2353 components (1950 one-dimensional tori, 325 three-dimensional tori, 78 hexagon components)      | Not located (to our knowledge); combinatorial-input overlap with S9 is an open gap | Q3 searches; S1/S3/S4 are generic only; S9 not accessible                                                       |
| 1170 maximal 2-tori through binary points lie in the hexagon components                                          | Not located (to our knowledge)                | As above                                                                                                                                      |
| 130 binary points and their pair orbits at order 26                                                              | Prior art per packet; not verified here       | S9 `metadata only`; content only via the untrusted C1415 intake                                                                               |
| Equilateral planar hexagon space (real) and its topology                                                         | Standard                                      | S7 Example 4 (n even, equilateral); S11, S12 abstracts                                                                                        |
| Irreducibility of the complex variety {Σu_i = 1, Σu_i^{-1} = 1}, dimension 3                                     | Not located (to our knowledge); likely folklore-adjacent (auditor's judgement) | Q4 searches; S10 not accessible. Present the packet's own proof as a lemma, not a crown                                  |
| Matroid does not determine X_E (U_{2,4} example)                                                                 | Not located as stated; consistent with S3      | S3 Theorem 1.3 depends on generic λ, and the special λ = [1] is not matroidal (auditor's inference)                                           |

## Notes for the owning lane (not applied)

1. Add Clarke et al. (arXiv:2511.22646) to the packet's §1/§2 reference list. It is the closest
   modern work on Hadamard fibres and makes the generic-versus-special boundary explicit.
2. Correct the BCK arXiv id to 1504.04301.
3. Check the S9 first author: Crossref gives Štefan Gyürki, the C1415 intake gives Gábor.
4. Obtaining S9 is the single most valuable access step. It decides whether the
   support-partition and block-torus counts are combinatorially known.
