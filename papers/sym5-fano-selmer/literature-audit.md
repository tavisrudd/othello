# Literature audit

**Date**: 2026-12-03 (C1322 phase 4)
**Lane**: `cubic-threefolds`
**Governing conventions**: `notes/literature-audit-conventions.md`
**Scope**: positioning and priority for the v1 draft of "Fano Surfaces of Cubic Threefolds and a
Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve" (commits 370c9fec0,
51c8b7bf4), and theorem-level verification of every imported citation. This audit does not referee
the proofs.

## Opening summary

- **Read depth.** No source was read cover to cover. Every source that supports a positioning
  sentence or an imported statement was read at `partial` depth from a full-text file, at the
  sections named in § Source records; the rest are `abstract/metadata only`, `review only` or
  `secondary only`, as marked. Full-text count: **0** read in full; **25** read at `partial` depth
  from full text.
- **Pre-emption.** None found for the two claims the paper could advertise: a cycle basis of a
  Bloch–Kato Selmer group of rank greater than one for a symmetric power of an elliptic curve
  (ledger N2), and Fano surfaces as a source of cycles on powers of an elliptic curve (ledger N1).
- **Closest prior work.** Buhler–Schoen–Top (1997): one-cycles on E^3 for the Sym^3 motive, detected
  by reduction modulo p and pairing with a correspondence over the finite field, an isogeny giving a
  second cycle, Griffiths rank at least two for infinitely many curves, compared with empirical
  L-orders. Same architecture as the lower bound of this paper, one symmetric power lower, without a
  Selmer upper bound. The method of the lower bound is partially anticipated (ledger N3) by
  Buhler–Schoen–Top, Ellenberg–Logan–Srinivasan (Frobenius graphs against Ceresa cycles) and Schoen
  (1995).
- **Citation checks.** Two locators did not support their use and were replaced (Beauville
  "Corollary 3"; Roulleau for the class of the Fano surface, now Clemens–Griffiths 13.1). One
  imported fact is held only at secondary depth (Collino, torsion-freeness of H_1). Two locators stay
  UNVERIFIED because the sources could not be accessed (Bloch–Kato dimension formula; BLR §1.2). The
  functional equation of L(Sym^5 E, s) is used without a cited source (B14). Details in § Citation
  verification.
- **Gates still open.** MathSciNet and Google Scholar NOT COVERED; every priority sentence keeps the
  search qualifier.

## Verdicts

Vocabulary: *pre-empted* / *partially anticipated* / *not found within audited scope*.

1. **N1, Fano cycles on powers of an elliptic curve.** Not found within audited scope.
   Collino–Naranjo–Pirola study the Fano cycle F − F⁻ in the intermediate Jacobian of a general
   cubic and its normal function (Theorem 1.1); Fassina proves maximal rank of that normal function
   (Theorem 1.1); Hartlieb identifies the pencil and the isogeny J ~ E^5 (Proposition 5.7, Remark
   5.8). None evaluates the Fano cycle of a specific arithmetic member, or pushes it to E^5.
2. **N2, cycle basis of a rank-two Selmer group of a symmetric power.** Not found within audited
   scope. Lower-bound half partially anticipated for Sym^3 by Buhler–Schoen–Top (Griffiths rank ≥ 2,
   no upper bound). Rank-zero vanishing results (Peng Theorem A for odd symmetric powers over CM
   fields with F⁺ ≠ Q; Loeffler–Zerbes for Sym^3 at level one), rank-one results from diagonal
   cycles (LTXZZ), a conditional rank-one construction (Mundy, Sym^3), Griffiths rank ≥ 1 in a Sym^3
   family (Shnidman–Sweeting), and numerical Sym^5 double zeros (Martin–Watkins Table 6: 569 of 46105
   non-CM classes tested) are neighbours, not predecessors.
3. **N3, method of the lower bound.** Partially anticipated (see summary). No source located
   evaluates such a functional through an idempotent-cut diagonal and fixed points of twisted
   Frobenius maps; this was searched only through the queries below.
4. **Upper bound (no ledger novelty row).** Dainobu relates Bloch–Kato groups of Sym^j V_p E,
   j ≤ p − 2, to class groups of Q(E[p]) (Theorem 1.1, opposite direction: large Sha gives a
   class-group quotient). Schaefer–Stoll (descent through étale algebras) could not be accessed. No
   priority sentence is proposed for the descent.

## Source records

Cache keys refer to `/tmp/persistent/tavis/lit-search` (`litcache.py get <key>`); SHA-256 in full.
Bibliographic fields in `refs.bib` come from the first page or title page of the file read, the arXiv
API, Crossref metadata (`api.crossref.org/works/<doi>`), or a named reference list, as stated.

### Positioning sources

1. **Buhler–Schoen–Top**, J. reine angew. Math. 492 (1997) 93–133 (first page of the scan; Crossref
   10.1515/crll.1997.492.93 gives pages 93–134, the scan's header 93–133 is used). `partial`:
   abstract and §0 (pp. 93–97), §3 opening with Proposition 3.1 and start of its proof (pp. 103–104),
   §6 opening with Theorem 6.1 (pp. 113–114), §7 opening (p. 118). Published version, GDZ scan
   `PPN243919689_0492/LOG_0008`. Key `10.1515/crll.1997.492.93`, SHA-256
   `b8ee5a5780eea0122373dc1e64adee5315f22fb79f3c86f85d75fcf23e7e1609`. The PDF is an image scan;
   the text was read from a local tesseract OCR (300 dpi) kept in the session scratchpad, not cached;
   quoted passages were not checked against the page images.
2. **Collino–Naranjo–Pirola**, *The Fano normal function*, J. Math. Pures Appl. 98 (2012) 346–366
   (Crossref). `partial`, arXiv v3 text: abstract, §1 through Theorem 1.2 and the following
   paragraphs. Published version not read. Key `10.1016/j.matpur.2012.01.006`, SHA-256
   `f54c8aa55ee4ef83200b05333295fd1692465cf672755278c82922aa57698452`.
3. **Fassina**, arXiv:2611.12276v1. `partial`: abstract, §1 through Theorem 1.2. SHA-256
   `08cafb8f754064e9e7313a3f159c5ca6f2fed6bf082814a8b28b3fd65bdaebb1`. Unrefereed.
4. **Hartlieb**, Math. Z. 310 (2025), no. 3, paper 52 (Crossref, article-number 52). `partial`,
   arXiv v2: abstract, Remark 3.6, §5 from the paragraph before Lemma 5.6 through Remark 5.8 and its
   footnote. Published version not read. Key `arXiv:2304.03214`, SHA-256
   `3e6e55c0277b44fadbcbea8cd9f1d4501d307caaab6d6fd5314af36c0b49ab01`.
5. **Ellenberg–Logan–Srinivasan**, arXiv:2412.02015v1. `partial`: abstract, §1 to the end of the
   description of the algorithm. SHA-256
   `7e78879685aa8e02a7b9cceca6613522a91eee5898db76f29f75cbd75fe41433`. Their §1 names [BST97] as
   the origin of the pairing idea.
6. **Schoen**, Ann. Sci. ÉNS (4) 28 (1995) 1–50 (first page). `partial`: abstract, §0 through the
   description of the arithmetic cycle class (0.2). Numdam `ASENS_1995_4_28_1_1_0`. Key
   `10.24033/asens.1708`, SHA-256
   `b32f63e3dc92f35bc0c5294b26eff71dd591637ff81e8b47cb06d73c4447d493`.
7. **Gross–Schoen**, Ann. Inst. Fourier 45 (1995) 649–679 (first page). `partial`: §0 (definition
   of the modified diagonal). Key `numdam:AIF_1995__45_3_649_0`, SHA-256
   `67cba80de772e8f6b679eefcbc1fab25d3a0c2733cb162d028a8c20f0149d810`.
8. **Shnidman–Sweeting**, arXiv:2612.00332v1 (30 Nov 2026). `partial`: abstract, §1 through
   Corollary C and the following sentence. SHA-256
   `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`. Unrefereed, three days old.
9. **Liu–Tian–Xiao–Zhang–Zhu**, Invent. Math. 228 (2022) 107–375 (Crossref). `partial`, arXiv v3:
   abstract. Key `arXiv:1912.11942`, SHA-256
   `84dc7c8369298314bd4e7ece5a45e5e096f39bd376f08c4c489950873c46fe86`. The related-work sentence
   uses only the abstract's statements; it is therefore marked `abstract/metadata only` for that
   sentence.
10. **Peng**, arXiv:2509.18615v1. `partial`: abstract, §1 through Theorem A and Remarks 1.1.1–1.1.2;
    statements of Hypothesis 3.2.3, Theorem 4.2.1 and Theorem 5.1.8 located. SHA-256
    `795c10380efbcf926b6e421ad49dfd02b0af91d744dca9c4b8f8cadabe64c664`. Unrefereed. A web search
    surfaced a May 2026 MIT thesis of the same author on the same topic (`abstract/metadata only`,
    search snippet); not consulted.
11. **Loeffler–Zerbes, symmetric cube**, arXiv:2005.04786v2. `partial`: abstract, §1 and Remark 1.1.
    SHA-256 `8378bb3f0532e11ace72dd4b5be7ae641a3218dfcf85017a40321651f1b1244e`.
12. **Mundy**, arXiv:2202.03585v2. `partial`: abstract. SHA-256
    `798858acdd56312f351b8f7a3eab56c360a499ae5122c99a6a947f623a452d2c`. Used for one clause that
    repeats the abstract; `abstract/metadata only` for that clause.
13. **Martin–Watkins**, arXiv:math/0604095v2. `partial`: abstract, §1 opening, the factorisation
    passage for CM curves, the Results section with Tables 6 and 7. SHA-256
    `516f84e2eb35a29e2ece61922986a17ee50894f24e9763af0df230df98391c87`. Table 7 lists isogeny
    classes only for triple and higher Sym^5 zeros; 176c is not listed (as expected for a double
    zero). Their Sym^7 triple-zero list contains 176a (a different isogeny class).
14. **Dainobu**, arXiv:2204.07759v1. `partial`: abstract, §1 (Theorem of Prasad–Shekhar, Theorem
    1.1, Remarks 1.2–1.3), §2 opening, Proposition 5.2, reference list. SHA-256
    `0b5285a8c202ff1b6ded426da0354503eaa7394c2cc1fc37bfd4cc76128d269c`.
15. **Broe**, arXiv:2509.03602v3. `partial`: abstract, §1 opening. SHA-256
    `1a650ac11af6083d6fc4bc7d257b38c3536bed351f30cbae1740f3e342806831`. Beilinson–Bloch for some
    cubic threefolds over global function fields. Dismissed: function fields; not cited.

### Imported statements

16. **Newton–Thorne II**, Publ. Math. IHÉS 134 (2021) 117–152 (Crossref for the DOI in the source
    notes). `partial`, arXiv:2009.07180v2: abstract, §1 (Theorem A, Corollary B), and the sentence
    recalling paper I's hypothesis. SHA-256
    `0f08214ebe03344c2e2851be76c49213dc4adf7928ff561610b674c423a2a6bf`. Paper I (arXiv:1912.11261v3,
    SHA-256 `6d50b558a6182a8d1515a6715529a33079807bf405c8db775e4ed252f5a2f379`) is
    `secondary only`, through paper II's description: it excludes π supercuspidal at some prime.
17. **Nizioł**, Invent. Math. 127 (1997) 375–400 (first page). `partial`: §1 opening, statement of
    Theorem 3.2. Author's posted file. Key `web:niziol-imagereg`, SHA-256
    `f1a8c7e8585c36e071cb6bd349598a7a0ed7b6c58ae90428d20dbcbeb5ede846`.
18. **Altman–Kleiman**, Compositio Math. 34 (1977) 3–47 (Numdam cover page). `partial`: blanket
    notation, (1.0)–(1.4), (1.10)–(1.12), (1.16), (1.21), (4.2), (4.3). Key
    `numdam:CM_1977__34_1_3_0`, SHA-256
    `cf773415d1e2d3da0339e5b00d610b889a77a8630f889afd2638d0610fd06448`.
19. **Clemens–Griffiths**, Ann. of Math. 95 (1972) 281–356 (data from Beauville's reference list).
    `partial`: statement of Proposition 13.1. Key `10.2307/1970801`, SHA-256
    `6cfe96ecb81179ce2756cb114414d3db1eab46274665c96c582d7f42c7a60a60`.
20. **Beauville**, *On the second lower quotient of the fundamental group*, Springer Proc. Math.
    Stat. 71 (2014) 41–45 (Crossref; the file shows the DOI). `partial`: abstract, §1, §3 complete
    (Proposition 2, Corollary 3, Remarks 3–4), references. Author's posted file. Key
    `web:beauville-Pi1`, SHA-256
    `1b1d714c712fc917495fd3ceb568c53c065ccc78936a08d5b1a08f4765c6cbf4`.
21. **Collino**, LNM 947 (1982) 209–220 (data from Beauville's reference list). `secondary only`,
    through Beauville §3 (partial, above).
22. **Roulleau**, J. Number Theory 133 (2013) 2320–2323 (Crossref). `partial`, arXiv v2: abstract,
    §1, §2 paragraph stating the class of S. Key `arXiv:1203.2913`, SHA-256
    `0309810cc709acafb1efbd93730356a49e245f9438b583c71887bb7d74fa1377`. No longer cited (see
    § Citation verification).
23. **Jannsen**, Math. Ann. 280 (1988) 207–245 (Crossref). `partial`: introduction, (3.3), (3.4),
    (3.23). GDZ scan `PPN235181684_0280/LOG_0022`. Key `10.1007/BF01456052`, SHA-256
    `1123432fd3fb8dff8296949ebcb86dcac884374bc4507c368a7a6074be84bad1`. Image scan; read from a
    local tesseract OCR, not checked against the page images.
24. **Trefethen–Weideman**, SIAM Rev. 56 (2014) 385–458 (Crossref). `partial`: §5 Theorem 5.1 and
    its proof by residue calculus. Author's posted file. Key `web:trefethen-2014_149`, SHA-256
    `378ed15ee9b822bc222dac0e90cacf689d56cc21be7710bbce715dd1e6d2324b`.
25. **Lee**, arXiv:2206.07283 (arXiv API). `partial`: abstract, §1 opening, statement of Theorem
    2.0.1, in the undated author-page file. Key `web:siyinglee-semi`, SHA-256
    `5f5a02dd1b512f32639a5b88e576f303e696db0ff15988d2ccfd95fe04956d7a`. Not compared with arXiv.
26. **Kaletha–Mínguez–Shin–White**, arXiv:1409.3731v3. `partial`: title page, the passages naming
    Theorems 1.6.1 and 1.7.1. Theorem 1.7.1 is said to be completed in part in a sequel [KMSb].
    SHA-256 `a8458c8eb2147e96514c9fa04be42c1af52f7fd043c8e50f6187ccaee6ad1fbc`.
27. **Yang–Zhu**, arXiv:2505.04329v2. `secondary only` (as recorded by the source tasks); cited only
    in the conditional remark. SHA-256
    `16020a25c17633ba2b8e880b9c8bd8d7fffe090755a5095d585fcdabf023e5ea`.
28. **Bloch–Kato** (Grothendieck Festschrift I, Progr. Math. 86, 1990, 333–400, per Dainobu's
    reference list). Could not access (Springer chapter page returned HTML). The dimension formula is
    `secondary only`, through Dainobu Proposition 5.2, which attributes it to Nguyen Quang Do.
29. **Bosch–Lütkebohmert–Raynaud**, *Néron Models* (Crossref, DOI 10.1007/978-3-642-51438-8).
    Could not access. `abstract/metadata only`.
30. **Dąbrowski**, *On the symmetric power of an elliptic curve* (zbMATH 936428). `review only`
    (zbMATH review): extends Coates–Schmidt to higher symmetric powers, p-adic L-functions.
    Dismissed.
31. **Dummigan–Watkins**, *Critical values of symmetric power L-functions* (2009). `review only`
    (zbMATH review): Deligne periods and Tamagawa factors for critical values. Dismissed (critical
    values, no cycles). **Dummigan–Martin–Watkins**, PAMQ 5 (2009) 1311–1341: `secondary only`,
    through the reference list of Newton–Thorne II; the source cited there for the completed
    Sym^n L-function. Candidate citation for the conductor and sign (ledger B14); not consulted.
32. **Schaefer–Stoll**, Trans. AMS 356 (2004) (Crossref). Could not access (AMS URL refused by the
    cache as not a PDF). Not cited.
33. **van Geemen–Yamauchi**, arXiv:1506.05346. `secondary only`, through Hartlieb's footnote to
    Remark 5.8. Not cited.

## Citation verification

Each `\cite` of the v1 draft was checked against the part of the source named above.

| Manuscript use                                          | Locator before → after                     | Finding                                                                                                     |
|---------------------------------------------------------|--------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Fano scheme smooth, dim 2, geom. connected (§2.1)       | none → (1.4), (1.12), (1.16)(i)             | supports, over any field                                                                                    |
| Fano scheme smooth projective over O_v (Step 1)         | none → (4.2)                                | supports by base change of the universal family Z/H (auditor's inference)                                   |
| H^1(S) ≅ W ⊗ U (eq. W-isotypic)                         | Prop 5.7 → proof of Prop 5.7 and Rem 5.8    | Prop 5.7 does not state it; the text's own argument proves it; Hartlieb cited for comparison only          |
| pencil = Hartlieb's family                              | Prop 5.7, Rem 5.8 (kept)                    | supports: M_{H1}, A_5 acting by χ5, two invariant cubics, J ~ E^5                                           |
| continuous cycle class; Hochschild–Serre                | none → (3.23); (3.4)                        | supports                                                                                                    |
| Néron mapping property                                  | §1.2 (kept)                                 | UNVERIFIED (source not accessible)                                                                          |
| class θ^3/3! of S in J                                  | Roulleau → Clemens–Griffiths Prop 13.1      | CG 13.1 is the primary statement over C; Roulleau §2 restates it in char ≠ 2 citing Beauville (LNM 947)     |
| H_1(S, Z) torsion-free                                  | Beauville Cor 3 → Collino via Beauville §3  | **mismatch fixed**: Beauville Cor 3 is about D/(D,G); torsion-freeness is Collino's, quoted in its proof   |
| ∧²H^1 → H^2 has index two                               | Prop 2, Cor 3 → Prop 2 and Remark 4         | supports (Remark 4 gives 0 → ∧²H^1 → H^2 → Z/2 → 0)                                                         |
| specialization of AJ classes (Step 7)                   | none → BST Prop 3.1                         | supports for torsion-free H^{2r−1}, ℓ ≠ p; closes ledger B4 gap                                             |
| H^1_f dimension formula (Prop local-conditions (2))     | none (kept)                                 | UNVERIFIED locator; formula confirmed at secondary depth (Dainobu Prop 5.2)                                 |
| AJ classes at good reduction lie in H^1_f               | Thm 3.2 (kept)                              | supports                                                                                                    |
| trapezoidal error with (M_2 + M_4)                      | none → Thm 5.1 and its proof                | Thm 5.1 states 2M with M a bound on all lines of the strip; the split bound is read off the residue proof  |
| cuspidality of Sym^5                                    | none → Thm A and Cor B                      | supports; the DOI is paper II, needed because paper I excludes supercuspidal local factors                  |
| entire, Φ(−z) = Φ(z), bounded in strips                 | Newton–Thorne                               | **gap**: Cor B gives continuation only; functional equation and strip bounds need GL_6 theory, uncited     |
| Peng Hyp 3.2.3, Thm 5.1.8; Lee Thm 2.0.1; KMSW          | kept                                        | numbered statements exist; conditional remark only; KMSW 1.7.1 partly deferred to a sequel                  |

## Screened sets

Discriminator applied to every set (titles, and abstracts where the service returned them): *the
title suggests algebraic cycles on powers of an elliptic curve or on intermediate Jacobians of cubic
threefolds detected arithmetically, Bloch–Kato or Beilinson–Bloch results for symmetric powers of
elliptic curves, or arithmetic of the Fano cycle.* A hit is promoted to § Source records.

| Set                                    | Provenance                                  | Size              | Fields | Promoted                       |
|----------------------------------------|---------------------------------------------|-------------------|--------|--------------------------------|
| Works citing Buhler–Schoen–Top         | Semantic Scholar citations endpoint         | 28                | title  | records 5, 8, 13               |
| Works citing Buhler–Schoen–Top         | OpenAlex `cites:W1958130529`                | 23 (4 not in S2)  | title  | record 5                       |
| Works citing Collino–Naranjo–Pirola    | Semantic Scholar citations endpoint         | 16                | title  | record 3                       |
| Works citing Collino–Naranjo–Pirola    | OpenAlex `cites:W2035856966`                | 12                | title  | record 3                       |
| Works citing Hartlieb                  | Crossref, OpenAlex, Semantic Scholar        | 0                 | n/a    | none                           |
| arXiv API results, 21 queries          | `export.arxiv.org/api/query`                | 22 distinct hits  | title  | records 2, 8, 10–15, 22        |
| zbMATH Open results, 6 queries         | `api.zbmath.org/v1/document/_search`        | 23 hits           | title  | records 2, 13, 14, 30, 31      |

Unpromoted titles in the Buhler–Schoen–Top union included "Non-vanishing of symmetric cube
L-functions" (2021) and "Computing with Hecke Grössencharacters" (2011); both
`abstract/metadata only` (title), dismissed: no cycles on higher symmetric powers.

## Forward-citation closure

Seeds pinned by DOI; titles checked against the seed.

| Seed                    | Pinned identifier                                  | Crossref | OpenAlex (record / `cites:`) | Semantic Scholar |
|-------------------------|----------------------------------------------------|----------|------------------------------|------------------|
| Buhler–Schoen–Top       | 10.1515/crll.1997.492.93; W1958130529              | 5        | 24 / 23                      | 28               |
| Collino–Naranjo–Pirola  | 10.1016/j.matpur.2012.01.006; W2035856966          | 7        | 14 / 12                      | 16               |
| Hartlieb                | 10.1007/s00209-025-03745-3; W4410242858; arXiv     | 0        | 0 / 0                        | 0 (arXiv id too) |

The graphs disagree by up to a factor of five on Buhler–Schoen–Top; the union of the Semantic
Scholar and OpenAlex lists was screened. Queries, verbatim:

```text
https://api.crossref.org/works/<doi>                                   (is-referenced-by-count)
https://api.openalex.org/works/https://doi.org/<doi>?select=id,title,cited_by_count
https://api.openalex.org/works?filter=cites:<W-id>&per_page=200&select=id,title,publication_year,doi
https://api.semanticscholar.org/graph/v1/paper/DOI:<doi>?fields=paperId,citationCount,title
https://api.semanticscholar.org/graph/v1/paper/DOI:<doi>/citations?fields=title,year&limit=200
https://api.semanticscholar.org/graph/v1/paper/arXiv:2304.03214?fields=citationCount,title
```

Empty versus error: Crossref and OpenAlex return HTTP 200 with a count field, so the Hartlieb zeros
are successful empty results; Semantic Scholar returned HTTP 200 with `citationCount: 0`.

## Search log

All run 2026-12-03. arXiv API (`search_query=`, relevance order; totals as returned):

| Query                                                                                    | Total |
|------------------------------------------------------------------------------------------|-------|
| `abs:"Fano surface" AND abs:"Abel-Jacobi"`                                               | 3     |
| `abs:"Fano surface" AND abs:Selmer`                                                      | 0     |
| `abs:"symmetric power" AND abs:Selmer AND abs:cycles`                                    | 0     |
| `abs:"Bloch-Kato" AND abs:"symmetric cube"`                                              | 5     |
| `abs:"Bloch-Kato" AND abs:"symmetric power"`                                             | 3     |
| `abs:"Selmer" AND abs:"symmetric power" AND abs:"elliptic curve"`                        | 0     |
| `abs:"cubic threefold" AND abs:"Selmer"`                                                 | 0     |
| `abs:"algebraic cycles" AND abs:"Selmer group" AND abs:"rank"`                           | 1     |
| `abs:"Fano surface" AND abs:"cycle" AND abs:"elliptic"`                                  | 0     |
| `abs:"Selmer" AND abs:"symmetric" AND abs:"elliptic curve" AND abs:"class group"`        | 2     |
| `abs:"Abel-Jacobi" AND abs:"symmetric power" AND abs:"elliptic"`                         | 0     |
| `abs:"Gross-Schoen" AND abs:"Selmer"`                                                    | 0     |
| `abs:"cycle class" AND abs:"finite field" AND abs:"null-homologous"`                     | 0     |
| `abs:"Beilinson-Bloch" AND abs:"elliptic curves" AND abs:"cycles" AND abs:"rank"`        | 1     |
| `abs:"intermediate Jacobian" AND abs:"isogenous" AND abs:"elliptic curve" AND abs:"cubic threefold"` | 1 |
| `abs:"Gross-Kudla-Schoen" AND abs:"Selmer"`                                              | 1     |
| `abs:"diagonal cycle" AND abs:"Selmer group"`                                            | 3     |
| `abs:"Fano surfaces" AND abs:"normal function"`                                          | 1     |
| `abs:"Griffiths group" AND abs:"cubic threefold"`                                        | 0     |
| `abs:"fifth symmetric power"` / `abs:"symmetric fifth power"`                            | 0 / 3 |
| `abs:"Fano surface" AND abs:"finite field"`                                              | 1     |
| `abs:"Abel-Jacobi" AND abs:"Frobenius" AND abs:"reduction" AND abs:"cycle"`              | 0     |

zbMATH Open (`search_string=`): `any:"Fano surface" & any:"Abel-Jacobi"` 12;
`any:"Fano surface" & any:"Selmer"` empty (HTTP 404 "No …"); `any:"symmetric power" & any:"Selmer
group" & any:"elliptic curve"` 3; `any:"Bloch-Kato" & any:"symmetric power"` 6; `any:"cubic
threefold" & any:"algebraic cycles" & any:"elliptic curve"` 2; `any:"Griffiths group" &
any:"symmetric cube"` empty.

Web discovery (general search tool, ten links per page, titles and snippets only):
W1 `Fano surface cubic threefold algebraic cycle Bloch-Kato Selmer group symmetric power elliptic
curve` (surfaced Broe, record 15); W2 `"symmetric fifth power" OR "Sym^5" elliptic curve Selmer rank
two algebraic cycles Abel-Jacobi 2026` (surfaced Peng's thesis, record 10). No other result met the
discriminator.

## Coverage statement

**Searched and found nothing** (licenses the scoped negatives N1, N2): the arXiv and zbMATH Open
queries above; the forward-citation sets of Buhler–Schoen–Top, Collino–Naranjo–Pirola and Hartlieb;
two web queries.

**Could not access** (licenses nothing; open gaps):

- MathSciNet: NOT COVERED (institutional authentication). Google Scholar: NOT COVERED.
- Bloch–Kato (1990), Bosch–Lütkebohmert–Raynaud, Schaefer–Stoll: publisher pages returned HTML.
- Collino (LNM 947): not sought; secondary only.
- Not searched: agent-preprint venues (rStation and similar), Zenodo, theses. The Paper A audit
  (`notes/C1314/literature-audit-paper-a.md`) found its closest sources there; a release-day screen
  of those venues for "symmetric power" Selmer or cycle results is recommended.
- Terminology gap: sources phrasing the result as "Beilinson–Bloch for Sym^5", "Chow group of
  E^5" or "Griffiths group of E^5" were reached only through the queries above.

## Closing checklist: surfaces carrying novelty text

Verdicts N1–N3 are new (no earlier verdict existed). Surfaces:

| Surface                                             | State after this audit                                  |
|-----------------------------------------------------|---------------------------------------------------------|
| `claim-proof-novelty-ledger.md`                     | rows N1–N3 added; B1, B2, B4, B5, B8, B14 updated        |
| manuscript introduction, Related work               | written; quotes N1 and N2 once                          |
| `README.md` (this paper)                            | stale sentence "No novelty statement exists" replaced by a pointer to N1–N3 |
| `papers/papers-index.md`, `papers/papers-planning.md` | not inspected, not edited (outside the allowed paths) |
| `notes/C1308/2026-12-01-research-summary.md`        | not inspected, not edited                               |
| `notes/cubic-threefolds/findings.org`               | not inspected, not edited                               |
