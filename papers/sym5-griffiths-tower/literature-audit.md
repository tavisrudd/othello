# Literature audit: an infinite-dimensional Griffiths group on the fifth power of 176c2

**Scope and result, 5 December 2026.** This audit positions the paper's main theorem, that the
symmetric-fifth summand of the rational Griffiths group of codimension-three cycles on `E^5`,
`E = 176c2`, is infinite-dimensional over `Q-bar` and over `C`, and it records the read depth of
every source the manuscript cites. Of the **37 external works** named below (some items group
several works), **zero were read at full text**: 7 partial, 2 abstract/metadata only, 8 review only
(zbMATH Open), and 20 secondary only. The two companion manuscripts are internal sources. The verdict is that the
paper has close predecessors in method and in conclusion: a priority sentence is **not** warranted
and none appears in the manuscript. MathSciNet was not reached, so any future "to our knowledge"
sentence about this result would need that gap closed first.

## Verdict

Closest predecessors, and what this paper adds relative to each. "Adds" states a difference in the
statement or the method; it is not a claim that the addition is new in the literature.

1. **Griffiths 1969; Clemens 1983.** Homological and algebraic equivalence differ on the general quintic threefold; its rational Griffiths group is infinite-dimensional. Relative position: Transcendental, general member; this paper fixes one variety over `Q`.
2. **Voisin 2000.** Abel–Jacobi image infinite-dimensional for a general deformation of a Calabi–Yau threefold with `h^1(T) != 0`. Relative position: Same contrast.
3. **Ceresa 1983; Nori 1989; Bardelli 1989; Colombo–Pirola 1994.** Generic Jacobian / generic abelian threefold: `C - C^-` not algebraically trivial; rational Griffiths group infinite-dimensional; further cycles. Relative position: Generic abelian threefold over `C`; this paper: fixed `E^5`, codimension three, pure `Sym^5` summand.
4. **Fakhruddin 1996.** Cycles on generic abelian varieties of higher dimension (review level only). Relative position: Generic, not a fixed power of one curve.
5. **Bloch 1984; Zelinsky 1991.** One explicit non-torsion Griffiths class over a number field (Fermat quartic Ceresa cycle; `E1 x E2 x E3` over global fields via reduction at a prime). Relative position: One class each; this paper produces infinitely many independent classes; Zelinsky's local detection is a methodological neighbour.
6. **Schoen 1986; Lilienfeldt 2024 (with Bertolini–Darmon–Prasanna).** Heegner cycles span an infinite-dimensional subspace of the rational Griffiths group of Kuga–Sato varieties over `Q-bar`; also products with powers of a CM curve; cycles indexed by isogenies of the CM curve. Relative position: Earlier fixed varieties over `Q-bar` with infinite-dimensional Griffiths group, with an isogeny-indexed family; this paper: non-CM curve, `E^5` alone, odd-degree tower, local detection at 23.
7. **Shnidman–Sweeting 2612.00336, Theorem C = Theorem 13.2.** For `E_t: y^2 = x(x−1)(x−1+t)`, `t ∈ Q \ {0,1}`, with (a) a prime `q ≠ 2` with `v_q(t) > 0`, (b) a prime `p ≡ ±5 (mod 12)` with `v_p(t−1) > 0`, (c) 2-adic image `I + 2Mat_2(Z_2)`: `dim_Q Gr^2(E^3_{Q-bar}) ⊗ Q = ∞`. Remark 13.6: 100% of `t ∈ Q` by height satisfy (a)–(c). Classes are pulled-back Ceresa cycles along a 2-isogeny tower, separated by Nori's eigenspace lemma for quadratic twists (Lemma 13.3) and a norm non-square argument (Lemmas 13.4–13.5). Relative position: this is the direct model for the strategy and it already gives infinite-dimensional Griffiths groups of a fixed elliptic power over `Q-bar` for a density-one set of curves. This paper differs in: one specific curve 176c2 (not shown to lie in their family or to meet their conditions; not checked here); the variety `E^5` and codimension three; the pure `Sym^5` summand, which products of their `E^3` classes with divisors do not reach (Abel–Jacobi image zero there, argued in the introduction); a 3-isogeny tower whose classes are likewise separated by quadratic characters (the transport characters of the paths, shown distinct by a Frobenius element at 23), so that the classes of depth `n` span an irreducible induced representation of dimension `3^n`. The induced-representation structure and the Frobenius separation were not compared against further literature beyond the sources listed here.
8. **Gao–Zhang; Kerr–Tayou.** Non-vanishing of Ceresa / Gross–Schoen cycles generically on `M_g` (heights lower bound; torsion locus not Zariski dense). Relative position: Context for non-vanishing; not about fixed elliptic powers.

Two facts limit any priority sentence. First, infinite-dimensional rational Griffiths groups of
explicit varieties over `Q-bar` predate this paper (Schoen 1986, Lilienfeldt 2024, Shnidman–Sweeting
2026), and Shnidman–Sweeting's Theorem C already gives `dim Gr^2(E^3_{Q-bar}) ⊗ Q = ∞` for 100% of the curves in their Legendre family, via an isogeny tower of the fixed curve. What remains particular to this paper is the summand, the dimension and codimension, and the odd-degree detection mechanism; none of these is claimed as a priority in the manuscript.
Second, the distinguishing features (fifth power, codimension three, the pure `Sym^5` summand, an odd
tower) were checked only against the sources and searches recorded here; MathSciNet was not reached
and no forward-citation screen was run. The paper's own claim-proof-novelty ledger does not exist
and no row was created: the manuscript states the theorem and the comparison with Shnidman–Sweeting
neutrally, with no "first" or "to our knowledge" sentence.

## Sources

Depth vocabulary per `notes/literature-audit-conventions.md`. "Cache" gives the shared
literature-cache key and SHA-256.

### Read directly in this audit

1. **Shnidman–Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction*,
   arXiv:2612.00336v1** (`ShnidmanSweeting`). `partial`: abstract, §1 (1.1–1.4 opening), §13 in
   full (Theorems 13.1–13.2, Lemmas 13.3–13.5, proof of 13.2, Remark 13.6), reference list. Cache
   `arXiv:2612.00336`, SHA-256 `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7`.
   Cited in the introduction at `[§13]`.
2. **Shnidman–Sweeting, *Griffiths non-vanishing in families of triple products of curves*,
   arXiv:2612.00332v1** (`ShnidmanSweetingFamilies`). `partial`: abstract, §1, reference list.
   Cache `arXiv:2612.00332`, SHA-256 `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`.
   BibTeX verbatim from `sym5-fano-selmer/refs.bib` (key renamed).
3. **Lilienfeldt, *Heegner cycles in Griffiths groups of Kuga–Sato varieties*, arXiv:2107.06731v3;
   Math. Res. Lett. 31 (2024) 459–509** (`Lilienfeldt24`). `partial`: abstract, §§1.1–1.4 including
   Theorem 1.4, Remark 1.5 and the statement of Theorem 1.7, reference list. Fetched for this audit
   and cached as `arXiv:2107.06731`, SHA-256
   `4ca132e983f26d261da63f2601093fe2d99b0ee69c6f3846f17a98661fb1c306`. Journal data from Crossref
   (DOI 10.4310/MRL.241024234657). Published version not read; the citation characterises it from v3.
4. **Gao–Zhang, *Heights of Ceresa and Gross–Schoen cycles*, arXiv:2407.01304v4** (`GaoZhang`).
   `partial`: abstract, §1 through Remark 1.3 (Theorem 1.1, Corollary 1.2). Cache
   `arXiv:2407.01304`, SHA-256 `520f869f4125bf21265039eafcfb24e04183a8b6994d753b996e2ebe72b911fe`.
   Shnidman–Sweeting cite a later title, *Heights and periods of algebraic cycles in families*; the
   manuscript cites v4 under the title read.
5. **Bloch, *Algebraic cycles and values of L-functions*, J. Reine Angew. Math. 350 (1984) 94–108**
   (`Bloch84`). `partial`: pp. 94–95 (the "Recurring Fantasy" conjecture, the Fermat-quartic Ceresa
   cycle, the announcement of Theorem 4.1 that no multiple of it is algebraically trivial), read
   from the GDZ page images (the text layer is empty). Cache `10.1515/crll.1984.350.94`, SHA-256
   `9eb338771cda7e4e33f638e69dffda0afc092f9f2e0268e92f3d1b18359707a0`. Theorem 4.1 itself not read.
6. **Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math.
   15 (1972) 259–331** (`Serre`). `partial`: Introduction p. 259, statement (1) (for non-CM `E`
   the index of `φ_n(G)` in `GL_2(Z/n)` is bounded independently of `n`), from GDZ page images.
   Cache key `10.1007/BF01405076`, SHA-256
   `93970ed93730194af8bed0f1f59d29cbed061d20f34f4bcffc079ad8aedf01d5`. The cache key's DOI is
   mis-keyed: Crossref gives DOI `10.1007/BF01405086` for this article, matching the BibTeX
   (verbatim from `sym5-fano-heights/refs.bib`).
7. **The Stacks project, Tag 0H4M (Lemma 62.4.5)** (`Stacks`). `partial`: statement, read on the web
   page: specialization of cycles over a DVR commutes with proper pushforward. Not cached (web page).
8. **Rudd, *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group …*** and **Rudd, *Selmer
   Rank in a Symmetric Fifth-Power Family*** (`RuddSelmer`, `RuddFamily`). Internal companions;
   `partial`, pinpoints as recorded in `verification/imported-sources.json`. Not counted among
   external works. The `RuddSelmer` author field was corrected from a key-shaped string to
   `Rudd, Tavis`.
9. **Kerr–Tayou, *On the torsion locus of the Ceresa normal function*, J. Inst. Math. Jussieu 25
   (2026) 1977–1995** (`KerrTayou`). `abstract/metadata only`: arXiv API abstract of
   arXiv:2406.19366v2; journal data from Crossref (DOI 10.1017/S1474748026101728). The manuscript
   sentence restates the abstract.

### Review only (zbMATH Open, retrieved through the zbMATH API)

10. **Nori 1989** (`Nori89`), Zbl 0725.14006, reviewer N. Mihalache: `R^2(X) ⊗ Q` infinite-dimensional
    for the generic abelian threefold, from Ceresa's theorem. Also `secondary only` through
    Shnidman–Sweeting 2612.00336 §1.3 and Lemma 13.3 ("[18, Prop. 1]"). Data: Crossref.
11. **Ceresa 1983** (`Ceresa83`), Zbl 0538.14024: `W_r` and `W_r^-` not algebraically equivalent on a
    generic Jacobian for `1 ≤ r ≤ g−2`. Data: zbMATH and Crossref.
12. **Voisin 2000** (`Voisin00`), Zbl 0995.14013, reviewer T. Panov: image of the Abel–Jacobi map
    infinite-dimensional for a general deformation of a Calabi–Yau threefold with `h^1(T_X) ≠ 0`.
13. **Fakhruddin 1996** (`Fakhruddin96`), Zbl 0871.14005, reviewer N. Manolache: conjectures and cases
    `g = 4, 5` on cycles of generic abelian varieties, "interesting results about Griffiths groups".
    The manuscript sentence stays at this level. No DOI recorded by zbMATH or found.
14. **Bardelli 1989** (`Bardelli89`), Zbl 0703.14004, reviewer H. Maeda: infinitely many genus-three
    curves on a general ppav of dimension three, with `C − [−1]C` independent modulo algebraic
    equivalence.
15. **Colombo–Pirola 1994** (`ColomboPirola94`), Zbl 0817.14002, reviewer L. Barbieri-Viale: further
    1-cycles homologically but not algebraically trivial on the generic abelian threefold.
16. **Zelinsky 1991** (`Zelinsky91`), Zbl 0764.14017, reviewer L. Picco Botta: abelian threefolds
    `E1 × E2 × E3` over global fields with `C − iC` of infinite order modulo algebraic equivalence,
    under conditions on reduction modulo a prime.
17. **Kimura**, *A remark on the Griffiths groups of certain product varieties* (Banff proceedings),
    Zbl 0971.14039: products of a surface over `Q` and a curve. Screened, not cited.

### Secondary only

18. **Griffiths 1969** (`Griffiths69`): through Lilienfeldt §1.2 (item 3) and Shnidman–Sweeting
    2612.00332 §1 (item 2). Data: zbMATH Zbl 0215.08103 (pages 460–495, 496–541) and Crossref DOIs.
19. **Clemens 1983** (`Clemens83`): through Shnidman–Sweeting 2612.00332 §1, Lilienfeldt §1.2 and
    Bloch 1984 p. 95. Data: Crossref (pp. 19–38, DOI 10.1007/BF02953771), agreeing with both
    secondary reference lists. zbMATH lists pp. 231–250; this discrepancy is unresolved and the
    manuscript follows Crossref.
20. **Schoen 1986** (`Schoen86`): through Lilienfeldt §1.2 and abstract. Data: Crossref.
21. **Beilinson 1987** (`Beilinson87`): through Lilienfeldt §1.1 and Shnidman–Sweeting 2612.00332
    §1; the conjecture's statement as read is Bloch's (item 5). Data: zbMATH and Crossref.
22. **Gross–Schoen 1995** (`GrossSchoen`): through Shnidman–Sweeting 2612.00336 §1. BibTeX verbatim
    from `sym5-fano-selmer/refs.bib`.
23. **Collino–Naranjo–Pirola 2012** (`CNP`): through the `sym5-fano-heights` audit, item 4 (`partial`,
    introduction and Theorems 1.1–1.2). BibTeX verbatim from `sym5-fano-selmer/refs.bib`.
24. **Clemens–Griffiths 1972** (`ClemensGriffiths`): through the `sym5-fano-selmer` audit, item 19
    (`partial`). BibTeX verbatim.
25. **Jannsen 1988** (`Jannsen`): through the `sym5-fano-selmer` audit, item 23 (`partial`, (3.23)).
    BibTeX verbatim.
26. **Nizioł 1997** (`Niziol`): through the `sym5-fano-selmer` audit, item 17 (`partial`, Theorem 3.2
    and its hypotheses). BibTeX verbatim.
27. **Nekovář–Nizioł 2016** (`NekovarNiziol`): through the `sym5-fano-selmer` audit, item 55
    (`partial`). BibTeX verbatim.
28. **Bloch–Kato 1990** (`BlochKato`): through the `sym5-fano-selmer` audit, item 28, itself
    `secondary only` through Dainobu. BibTeX verbatim. Cited only for the name of the local condition.
29. **Altman–Kleiman 1977** (`AltmanKleiman`) and **Bosch–Lütkebohmert–Raynaud** (`BLR`): already
    cited; through the `sym5-fano-selmer` audit, items 18 and 29 (`partial`).
30. **Harris 1983**, **Besser 1995**, **Burungale**: through Lilienfeldt §§1.2–1.3. Not cited;
    Lilienfeldt is cited for this line of work. Bertolini–Darmon–Lilienfeldt–Prasanna 2021 is cited
    from the revision of 6 December 2026 (item 36).
31. **Totaro 2016**, **Schreieder 2025**, **Scavia 2024**: through Shnidman–Sweeting 2612.00336 §1.3
    ("large Griffiths groups" building on Nori; torsion and mod-`n` phenomena). Not cited: they concern
    torsion or Chow groups modulo `n`, not rational dimension.
### Abstract/metadata only (in addition to item 9)

32. **Rosenschon–Srinivas 2011**, *The Griffiths group of the generic abelian 3-fold*:
    `abstract/metadata only`, zbMATH metadata (review request failed with HTTP 502). Not cited.

### Added in the revision of 6 December 2026

The counts in the scope paragraph are those of 5 December; the items below were added in response
to the cold referee read of 6 December. Bibliographic data were taken from the source named in each
item, none from memory.

33. **Buhler–Schoen–Top, *Cycles, L-functions and triple products of elliptic curves*, J. Reine
    Angew. Math. 492 (1997) 93–133, DOI 10.1515/crll.1997.492.93** (`BuhlerSchoenTop`).
    `review only`: zbMATH Open document 1089027 ("For 11 of the cases considered, the rank of
    Griff^2(E^3_Q) is shown to be at least 2"). The manuscript states the result at that strength.
34. **Schoen, *On the computation of the cycle class map for nullhomologous cycles over the algebraic
    closure of a finite field*, Ann. Sci. ENS (4) 28 (1995) 1–50** (`SchoenFiniteField`).
    `abstract/metadata only`: first page and abstract of the cached copy, cache `10.24033/asens.1708`.
35. **Ellenberg–Logan–Srinivasan, *Certifying nontriviality of Ceresa classes of curves*,
    arXiv:2412.02015v1** (`EllenbergLoganSrinivasan`). `abstract/metadata only`: arXiv abs page (only
    v1, no journal reference) and abstract, cache `arXiv:2412.02015`, SHA-256
    `7e78879685aa8e02a7b9cceca6613522a91eee5898db76f29f75cbd75fe41433`.
36. **Bertolini–Darmon–Lilienfeldt–Prasanna, *Generalised Heegner cycles and the complex Abel–Jacobi
    map*, Math. Z. 298 (2021) 385–418, DOI 10.1007/s00209-020-02603-8** (`BDLP`). `abstract/metadata
    only`: first page of the authors' copy (McGill). The manuscript's sentence on Lilienfeldt 2024 was
    corrected against the arXiv v3 abstract of item 3.
37. **Serre, *Linear Representations of Finite Groups*, GTM 42, Springer 1977** (`SerreLinear`).
    `partial`: table of contents, §7.4 (Proposition 23) and §8.1 (Proposition 24) in a GTM copy.
38. **Nizioł 1997** (item 26) was read directly for this revision: Theorem 3.2 and the hypotheses of
    §1 (any complete discrete valuation ring of mixed characteristic with perfect residue field), cache
    `web:niziol-imagereg`, SHA-256 `f1a8c7e8585c36e071cb6bd349598a7a0ed7b6c58ae90428d20dbcbeb5ede846`.
    It is now used in a proof (Proposition selmer), not only cited.
39. **Pinpoints rechecked.** Serre–Tate Theorem 1 (`SerreTate`): verified in the Russian translation,
    Matematika 15:5 (1971), mathnet.ru `mat620`, §1 "the Néron–Ogg–Shafarevich criterion"; the English
    original was not read. Mumford's seesaw theorem (`Mumford`): no readable copy of the book was
    reached, so the manuscript cites it by name without a section number. Shnidman–Sweeting Theorem C
    is the introduction's statement of Theorem 13.2 (item 1); the manuscript quotes the hypotheses of
    Theorem 13.2.

## Search record

All on 5 December 2026.

- Shared literature cache, `litcache.py list` filtered by the regular expression
  `griffiths|ceresa|clemens|nori|voisin|fakhruddin|schoen|shnidman|sweeting|kerr|tayou|gao|bloch|serre|cycle|abel.jacobi|nekov|nizio|beilinson|collino|normal function|abelian threefold`
  (case-insensitive) and by `tayou|kerr|ceresa|gross-schoen|griffiths|nori|clemens|infinite`.
  Located items 1, 2, 4, 5, 6 and unrelated Ceresa-cycle papers (arXiv 2112.00520, 2312.12965,
  2412.02015, 2501.14060, 2604.01842), which concern individual curves and were not promoted.
- arXiv API, `search_query` verbatim, sorted by submission date, up to 25 results:
  `abs:"Griffiths group" AND abs:"elliptic curve"` (4 results: items 1, 2, 3, and
  arXiv:1212.2608 on Fano manifolds of Calabi–Yau type, abstract screened, not relevant);
  `abs:"Griffiths group" AND abs:"infinite"` (11 results; titles screened; promoted item 3);
  `abs:"Griffiths group" AND abs:isogeny` (0 results, HTTP 200 with `totalResults` 0);
  `abs:"Griffiths group" AND abs:"abelian"` (3 results: Kahn, Albanese kernels; Classes de cycles
  motiviques étales; Gordon–Joshi, supersingular abelian varieties; titles screened, none promoted);
  `abs:"algebraic equivalence" AND abs:"isogeny"` (0 results, HTTP 200). Two further queries,
  `abs:"algebraic equivalence" AND abs:"elliptic curve" AND abs:"Abel-Jacobi"` and
  `abs:"symmetric power" AND abs:"Griffiths"`, returned HTTP 429 (rate limit) and are **not
  covered**.
- zbMATH Open API: `ti:"Griffiths group"` (8 results; all titles screened; promoted items 12, 14,
  15, 16, 32), `ti:"Griffiths groups"` (11 results; titles screened; promoted items 3 and 17), and
  exact-title lookups for items 10–16, 18, 19, 21. Empty review fields and HTTP 502 errors were
  distinguished from absent records by re-querying by title.
- Crossref `works` API by DOI or bibliographic query for items 3, 9, 10, 11, 18–21 and the
  Bertolini–Darmon–Lilienfeldt–Prasanna article; one query hit HTTP 429 (Harris 1983), so Harris's
  data are not recorded and Harris is not cited.
- Reference lists of items 1, 2 and 3 were screened in full as citation-graph seeds (backward only).

## Coverage statement

- **Not covered:** MathSciNet (institutional authentication); Google Scholar (blocks automated
  access); forward citations of Shnidman–Sweeting, Schoen and Nori in OpenAlex, Crossref and Semantic
  Scholar (not run); the two rate-limited arXiv queries above. Any "to our knowledge" statement about
  this result stays gated on these.
- **Searched and found nothing:** no arXiv abstract matching the two isogeny queries; no zbMATH title
  with "Griffiths group(s)" treats powers of a fixed non-CM elliptic curve beyond item 16's products
  of three curves.
- Bibliographic data for every new entry came from Crossref, zbMATH Open, the arXiv API or a
  consulted reference list, as stated per item; none was supplied from memory.
