# Literature audit: symmetric cube leading-term comparison

**Scope and result, 5 December 2026.** This audit situates *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles* and records every source its bibliography cites. Of the 27 external works named below, **zero were read in full text**: 20 were read in part, 3 at abstract or metadata level, and 4 through a named secondary source only. Three internal sources (the height supplement and two companion papers) are listed separately. No priority or novelty sentence is warranted or made: the manuscript states results, cites the predecessors at their strongest accurate level, and carries no "first" or "to our knowledge" claim. The claim–proof–novelty ledger therefore gains no novelty row. Bibliographic provenance of each BibTeX entry is in `notes/C1367/citations.md`; the earlier pinpoint checks for the imported theorems are in `notes/C1367/literature.org`.

## Verdict: closest predecessors and the relation to each

The statements in this section that a source does *not* contain are the auditor's inferences from the parts read, bounded by the coverage statement below; none rests on a full-text read.

1. **Buhler–Schoen–Top** construct the two cycles, prove their independence at t = 5/2, and report an approximate L''(2) ≈ 4.54546 with empirical order two (Table 9.3). The parts read (C1339 and C1367 records) contain no absolute Beilinson–Bloch height determinant and no leading-coefficient comparison. Relative to them, the paper adds the absolute height determinant R, the primitive period, certified enclosures of L''(2) and of the ratio, and the bounded rational isolation. Order two remains conditional on central vanishing, as in Buhler–Schoen–Top.
2. **Dummigan–Watkins** state the Bloch–Kato formula for symmetric powers at a nonzero critical value (Conjecture 2.3) and compute local Tamagawa exponents (Proposition 4.2). Conjecture 2.3(1) assumes a nonzero central value, so it contains no height determinant (C1339). The paper uses their period convention and the 13-adic exponent; the rank-two square-class test is the paper's own arithmetic under the conjectural leading-term formula.
3. **Numerical Beilinson–Bloch work.** Schoen (1993) computes Abel–Jacobi images of CM cycles and reports numerical support for a Beilinson–Bloch conjecture (abstract only). Martin–Watkins compute symmetric-power L-functions, higher-order central zeros and Bloch–Kato quotients, not cycle heights. Bloch–de Jong–Sertöz compute heights through limit mixed Hodge structures for a nodal quartic curve and a nodal cubic threefold, up to a span of logarithms of primes. A'Campo–Bekki–Horawa check a rank-two Beilinson regulator prediction to 100 digits, but for motivic cohomology at s = 1 of h²(A) of a genus-two Jacobian, not a central height pairing. None of the parts read gives a symmetric-cube height determinant compared with a second derivative.
4. **Rank-one theorems.** Gross–Kudla (Conjecture 13.2) and Yuan–Zhang–Zhang (Theorem 1.3.3: proved for unramified data, in general up to ∑ c_p log p over ramified primes) concern the first central derivative of triple-product L-functions and the height of the Gross–Kudla–Schoen diagonal cycle on Shimura curves. Their scope is the first derivative; the present comparison is a second derivative with a 2×2 determinant and is outside them. Wang, Mundy and Loeffler–Zerbes treat Selmer groups for the symmetric cube (rank one, conditional odd rank, rank zero at level one) and give no height values.
5. **Height machinery.** Gu (Fourier height of generalized Ceresa cycles), Künnemann (unconditional height pairing on abelian varieties), Zhang, de Jong and Gao–Zhang (Gross–Schoen heights), and Burgos Gil–Gubler–Künnemann (tropical local heights) supply the framework. The paper imports Gu's Theorem 1.3 and Proposition 5.3; the local values and transports are its own.
6. **Shnidman–Sweeting** prove nonvanishing of modified diagonal classes for 100% of the same quartic pencil (Theorem B) and infinite-dimensional Gr¹ for many E³ (Theorem 13.2). These are rank and nonvanishing results; they compute no height.
7. **Companions.** The heights note makes a comparison of the same kind for Sym⁵ of 176c2 with two Fano cycles; its own audit (`papers/sym5-fano-heights/literature-audit.md`) and the C1339 audit are reused here for Buhler–Schoen–Top, Martin–Watkins, Gu, Bloch–de Jong–Sertöz and Burgos Gil–Gubler–Künnemann.

**Priority sentence.** None. A sentence such as "the first certified symmetric-cube height/derivative comparison" would need a row in `claim-proof-novelty-ledger.md` backed by forward-citation closure and full-text reads of Buhler–Schoen–Top and the numerical works above, which this audit does not supply.

## Sources and read depth

Cache keys and SHA-256 refer to `/tmp/persistent/tavis/lit-search`.

| Source | Read depth | Access and version | Parts relied on |
|---|---|---|---|
| Buhler–Schoen–Top 1997 | partial | journal scan, key `10.1515/crll.1997.492.93`, SHA-256 `b8ee5a57…7e1609`; Groningen rendering (C1339) | pp. 93–95, 105–108, 113–114, 117, 127, 130–131 per C1339 and C1367 records; not reopened here |
| Dummigan–Watkins 2009 | partial | published, key `10.4310/PAMQ.2009.v5.n1.a4`, SHA-256 `21b3629b…7f490c` | §2 incl. Conjecture 2.3, Lemmas 3.1–3.2, Prop. 3.3(2), Prop. 4.2, reference list |
| Gu 2026 | partial | arXiv v2, key `arXiv:2609.33223`, SHA-256 `e0415711…2ca73` | §2.1, Theorem 1.3, Prop. 5.3, reference list |
| Beilinson 1987 | secondary only | via Gu §2.1 (partial) and the reference lists of Gu and Zhang | construction of the height pairing |
| Bloch 1984 (JPAA) | secondary only | via Gu §2.1 (partial); Crossref metadata for DOI | construction of the height pairing |
| Bloch–Kato 1990 | secondary only | via Dummigan–Watkins §2, Conjecture 2.3 (partial) | Tamagawa-number formula |
| Künnemann 2001 | partial | published, key `10.1016/S0012-9593(01)01068-0`, SHA-256 `0b03cc6d…0f2c55` | abstract; Theorem 1.6 as stated in Gu §2.1 |
| Schoen 1993 | abstract/metadata only | Crossref record and abstract for DOI `10.1090/S0002-9947-1993-1107030-6` | abstract |
| Martin–Watkins 2006 | partial | arXiv v2, key `arXiv:math/0604095`, SHA-256 `516f84e2…391c87` | abstract, introduction, §3 multiplicative Euler factors and conductors, functional-equation paragraph |
| Gross–Kudla 1992 | partial | Numdam, key `numdam:CM_1992__81_2_143_0`, SHA-256 `beb41584…74b2b0` | cover page, introduction opening, §13 opening and Conjecture 13.2 |
| Gross–Schoen 1995 | abstract/metadata only | Numdam cover page, key `numdam:AIF_1995__45_3_649_0`, SHA-256 `67cba80d…0d810`; Crossref | title page; height statement via de Jong's introduction |
| Zhang 2010 | partial | arXiv v1, key `arXiv:0812.0371`, SHA-256 `e01d3c31…2c4c` | table of contents (§2.5), reference list |
| Yuan–Zhang–Zhang 2023 | partial | authors' manuscript of 14 Nov 2023, key `princeton:YZZ-triple2023`, SHA-256 `89e8098b…aeedb` | title page, contents, Conjecture 1.3.1, Theorem 1.3.3, Remarks 1.3.1 |
| Wang (level raising II) | partial | arXiv v4, key `arXiv:2004.14916`, SHA-256 `4a861ef7…73317` | abstract |
| Loeffler–Zerbes 2023 | partial | arXiv v2, key `arXiv:2005.04786`, SHA-256 `8378bb3f…1244e`; journal ref from arXiv API | abstract, introduction |
| Mundy 2022 | partial | arXiv v2, key `arXiv:2202.03585`, SHA-256 `798858ac…52d2c` | abstract |
| de Jong 2018 | partial | arXiv v2, key `arXiv:1711.02990`, SHA-256 `7cef7dc0…d252b7`; journal ref from arXiv API | abstract, first paragraph of introduction |
| Gao–Zhang | partial | arXiv v4, key `arXiv:2407.01304`, SHA-256 `520f869f…11fe` | abstract |
| Bloch–de Jong–Sertöz 2024 | partial | arXiv v2, key `arXiv:2208.00017`, SHA-256 `6e9383aa…f1688f` | abstract (this audit); introduction and Theorem 5.1 per heights-note audit |
| Burgos Gil–Gubler–Künnemann | partial | arXiv v1, key `arXiv:2512.07431`, SHA-256 `5033155a…31b018` | abstract and introduction per heights-note audit; not reopened |
| Shnidman–Sweeting, *Griffiths non-vanishing* | partial | arXiv v1, key `arXiv:2612.00332`, SHA-256 `38ce5dd7…4c291` | abstract, introduction pp. 1–2 (Theorems A–B, Corollary C), reference list |
| Shnidman–Sweeting, *semistable reduction* | partial | arXiv v1, key `arXiv:2612.00336`, SHA-256 `422184f9…cef7ee7` | abstract, §13 (Theorems 13.1–13.2) |
| A'Campo–Bekki–Horawa | partial | arXiv v1, key `arxiv:2612.03407v1`, SHA-256 `a2ac2b0d…98d8c` | abstract, contents |
| Kim–Shahidi 2002 | secondary only | via Newton–Thorne I introduction (partial) and its reference list; Crossref metadata | automorphy of Sym³ |
| Newton–Thorne I 2021 | partial | arXiv v3, key `arXiv:1912.11261`, SHA-256 `6d50b558…f379`; Crossref | abstract, introduction pp. 1–2, reference list |
| Newton–Thorne II 2021 | partial | arXiv v2, key `arXiv:2009.07180`, SHA-256 `0f08214e…a6bf` | abstract |
| Dokchitser 2004 | abstract/metadata only | arXiv API record for `math/0207280` (abstract, journal ref); Crossref | abstract |
| PARI/GP 2.17.3 | software, not literature | version from `version()` in the paper's pinned Nix shell; `lfunsympow` used in `verification/stage2d/lvalue/lvalue.gp` | — |

Internal sources: the height supplement `height-calculation.md` (this paper's own); *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group* (partial: abstract) and *Finite Height Contributions of Two Fano Cycles* (partial: abstract), both companion papers by the author.

## Search record

All on 5 December 2026.

1. Literature cache: `manifest.json` filtered by the case-insensitive regular expression `Beilinson|Bloch|Gross|Kudla|Schoen|Dokchitser|Kim|Shahidi|symmetric|Height|Shnidman|Watkins|PARI|Burgos|Thorne|Ceresa|triple|Tamagawa|Gu, K|Kaiyuan|Sweeting|tropical` over title, authors and year, status `ok`. About ninety records matched; those not individually listed above were judged by title to concern other objects (codes, quantum information, unrelated geometry).
2. Web searches (standard mode), verbatim: `symmetric cube elliptic curve Beilinson-Bloch height regulator numerical verification second derivative cycles`; `"Buhler" "Schoen" "Top" cycles height pairing symmetric cube L-function leading term`; `Beilinson-Bloch conjecture rank two numerical evidence height of modified diagonal cycle E^3 symmetric cube`. Results promoted: Schoen 1993 (Trans. AMS). Leads seen but not promoted or cited: Hoffstein–Jung–Lee on nonvanishing of symmetric-cube L-functions, Zhang on height pairings for a curve times a surface, Samart on a symmetric-square L-value; each concerns a different question by its title or search snippet (abstract/metadata only).
3. Crossref `query.bibliographic` lookups (two rows each) for Bloch JPAA 1984, Kim–Shahidi, Dokchitser, Newton–Thorne, Gross–Kudla, Gross–Schoen; Crossref work record for `10.1090/S0002-9947-1993-1107030-6`.
4. arXiv API `id_list` lookups for `math/0207280`, `2005.04786`, `2202.03585`, `1711.02990`, `2407.01304`, `2612.00332`, `2612.00336`, `2612.03407`, `2004.14916`. Each returned its record; none was empty.
5. Forward citations: not re-run. The C1339 audit (`notes/C1339/literature-audit.org`, 4 December 2026) screened the citing works of Buhler–Schoen–Top through OpenAlex (24), Crossref (5) and Semantic Scholar (28 returned, 17 with abstracts), using the mechanical filter `height|symmetric|L.function|Ceresa|triple product`. Shnidman–Sweeting (2612.00332) is the strongest lead it promoted; it is read in part here. That screen did not establish forward closure.

## Coverage statement

- **Not covered:** MathSciNet (requires institutional authentication; not accessed), so any "to our knowledge" statement would have to keep that qualifier. zbMATH Open was not systematically screened. Google Scholar was not attempted. No forward-citation screen was run for Dummigan–Watkins, Gu or Yuan–Zhang–Zhang.
- **Could not access:** none of the cited works was attempted and refused; the gaps above are scope, not access failures.
- **Searched and found nothing:** within the cache filter and the three web queries, no work comparing a symmetric-cube central derivative with an absolute height determinant of cycles was found. This bounded negative does not license a priority sentence, and none is made.
