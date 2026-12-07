# Literature record: infinite-dimensional symmetric-fifth Griffiths groups for almost all elliptic curves

**Scope, December 2026.** This file records the read depth of every source the manuscript cites and
the novelty audit behind `claim-ledger.md`, following the read-depth vocabulary `full text`,
`partial`, `review only`, `secondary only`, `abstract/metadata only`. Cache keys and SHA-256 values
refer to the author's literature cache, which stores the bytes that were read. The manuscript
contains no novelty or priority sentence; the ledger rows N1–N4 carry the verdicts.

Of the **36 external works** cited, **one was read at full text**; 27 are `partial`, 4 `review
only`, 4 `secondary only`. The two companion manuscripts are internal.

## Novelty audit (December 2026)

Questions: is the symmetric-fifth summand of `Griff^3(E^5_Qbar)_Q` known to be infinite-dimensional
(a) for some non-CM curve, (b) for a positive proportion of `E/Q`, (c) for a density-one set of
`E/Q`; (d) is a density statement known for any odd `Sym^r`?

| Q    | Verdict                                                                                                            |
|------|--------------------------------------------------------------------------------------------------------------------|
| (a)  | No external predecessor located; the only predecessor is the tower paper (176c2).                                  |
| (b)  | No predecessor located.                                                                                            |
| (c)  | No predecessor located.                                                                                            |
| (d)  | Not located for all `E/Q`. At `r = 3` Shnidman–Sweeting are close (density-zero family; a number-field remark).     |

Searches, all on 6 December 2026, with verbatim queries and counts kept in the audit working
record: zbMATH Open (`"Griffiths group"` 64 records, `"Griffiths groups"` 20, and combined queries
with `symmetric power`, `elliptic`, `infinite`, `density`, `positive proportion`, `isogeny`,
`Chebotarev`; empty results distinguished by the service's "No results found" response); arXiv
abstract queries (`abs:"Griffiths group"` 33 and fourteen combined queries); forward citations of
Shnidman–Sweeting arXiv:2612.00336 and 2612.00332 and of Ellenberg–Logan–Srinivasan in OpenAlex and
Semantic Scholar (Crossref holds no record of these arXiv seeds). Screened sets were filtered on
title, authors and year with the discriminator: does the work assert infinite rank or dimension of
a Griffiths group of a power of an elliptic curve, a symmetric-power summand, or a proportion of
elliptic curves? Nothing of type (a)–(d) was found beyond the two Shnidman–Sweeting preprints.

Caveat limiting every novelty sentence: Shnidman–Sweeting prove infinite dimension of
`Gr_1(E^3_Qbar) ⊗ Q` for 100% of `t` in the family `y^2 = x(x−1)(x−1+t)` and remark that a similar
argument works over suitable number fields; a density statement for `E^3` over all `E/Q` is not
claimed by them but is a visible next step of their method (auditor's inference). Priority wording
is therefore confined to the `Sym^5` summand of `E^5`.

**Coverage. NOT COVERED** (licenses nothing): MathSciNet (institutional sign-in), Google Scholar,
Crossref forward citations of the arXiv seeds, Brumer 1992 Lemma 4.3, the Chebotarev and Euler-system
literature on transporting Selmer classes between congruent curves, forward citations of Nori 1989,
Schoen 1986/1995 and Lilienfeldt, and §§3–11 of arXiv:2612.00336 beyond a mechanical screen.
**Searched and found nothing:** the zbMATH, arXiv and forward-citation searches above.

## Sources cited, with read depth

Full text:

- **Shnidman–Sweeting, *Griffiths non-vanishing in families of triple products of curves*,
  arXiv:2612.00332v1** (`ShnidmanSweetingFamilies`). `full text`, all sections; cache
  `arXiv:2612.00332`, SHA-256 `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`. Used: Corollary C (rank at least one in a
  one-parameter family).

Partial:

- **Shnidman–Sweeting, arXiv:2612.00336v1** (`ShnidmanSweeting`). Abstract, §§1–2, §3 to
  Proposition 3.4, §§12–14, references; cache `arXiv:2612.00336`, SHA-256 `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7`.
  Theorem 13.2, Remark 13.6 and the sentence before Theorem 13.2 are quoted; Lemmas 13.4–13.5.
- **Ellenberg–Logan–Srinivasan, arXiv:2412.02015v1.** Abstract, §1, §2 through Proposition 2.10,
  Propositions 3.1–3.3, §3.2 with Theorem 3.7; cache `arXiv:2412.02015`, SHA-256 `7e78879685aa8e02a7b9cceca6613522a91eee5898db76f29f75cbd75fe41433`.
  Chebotarev is used there to show that Frobenius certificates exist for non-torsion classes with
  large image (Theorem 3.7), not to prove non-torsion; the manuscript sentence says this.
- **Buhler–Schoen–Top, J. Reine Angew. Math. 492 (1997).** §4 opening and Theorem 4.8 with the
  start of its proof, pp. 105–107, OCR of the GDZ scan checked against the page images; cache
  `10.1515/crll.1997.492.93`, SHA-256 `b8ee5a5780eea0122373dc1e64adee5315f22fb79f3c86f85d75fcf23e7e1609`. The rest of the paper: zbMATH review only.
- **Clemens, Publ. Math. IHÉS 58 (1983)** (`Clemens83`). §0, first page (Theorem (0.2),
  Corollary (0.3)); cache `10.1007/BF02953771`, SHA-256 `ee74ae40d69ad2ff052ff23a7d15faf0a1b34011661f4ad52f9562aff43d83af`. Page ranges conflict
  between Numdam (19–38) and zbMATH (231–250); the entry cites the DOI without pages.
- **Gross–Schoen, Ann. Inst. Fourier 45 (1995).** §0, pp. 649–650 (Numdam text layer); cache
  `10.5802/aif.1469`, SHA-256 `67cba80de772e8f6b679eefcbc1fab25d3a0c2733cb162d028a8c20f0149d810`.
- **Bertolini–Darmon–Prasanna, J. Reine Angew. Math. 731 (2017)** (`BDP17`). Abstract, §0 through
  Theorem 1, §1 opening, pp. 21–27, author-hosted copy with the published header; cache
  `10.1515/crelle-2014-0150`, SHA-256 `c6346dc8eff7ad1e01f3146e971bc7efd4dd73c6b149a51fba0a1a32aa63383c`. They claim non-torsion of individual
  classes in the pages read, which is what the manuscript says.
- **Gao–Zhang, arXiv:2407.01304v4** (`GaoZhang`). §§1.1–1.2 through Remark 1.3; cache
  `arXiv:2407.01304`, SHA-256 `520f869f4125bf21265039eafcfb24e04183a8b6994d753b996e2ebe72b911fe`.
- **Hain, Forum Math. Sigma 13 (2025)** (`Hain25`). Read as arXiv:2408.07809v4: §1 through
  Theorem 1; cache `arXiv:2408.07809`, SHA-256 `54272438ee7860f91fb07d223f4fcadfe4e870db3d1b859fb2ddfb4e6ef72efc`. Published version not read.
- **Kerr–Tayou, J. Inst. Math. Jussieu 25 (2026)** (`KerrTayou`). Read as arXiv:2406.19366v2:
  abstract, §1 through Remark 1.2; cache `arXiv:2406.19366`, SHA-256 `d667b8eae40709dfd690d89dbb2b56765d6dd0a7f1e7a5124ccb9b73a5835516`. Journal
  data from the arXiv record; published version not read.
- **Sutherland, *Isogeny volcanoes*, ANTS X (2013)** (`SutherlandVolcanoes`). Read as
  arXiv:1208.5370v3: Definition 1, §§2.9–2.12 (Theorem 7, attributed there to Kohel, and Remark 8);
  cache `arXiv:1208.5370`, SHA-256 `42d6a0fd8caacc147a9659cd3237b65290bb3d017007ae80a8880323452a2878`. The depth-zero reading of Theorem 7(iv) for
  a discriminant prime to 3 is the author's inference.
- **Jannsen, Math. Ann. 280 (1988).** (3.2)–(3.25), pp. 213–221, and (6.14)–(6.15), pp. 243–244,
  OCR checked against page images at pp. 221 and 244; cache `10.1007/BF01456052`, SHA-256
  `1123432fd3fb8dff8296949ebcb86dcac884374bc4507c368a7a6074be84bad1`. (3.23) is the continuous cycle class; Remark (6.15)(c) the Abel–Jacobi map;
  (3.25)(b) pushforward along closed immersions.
- **Altman–Kleiman, Compositio Math. 34 (1977).** (1.0)–(1.4), (3.3), (4.2) with the opening of its
  proof; cache `numdam:CM_1977__34_1_3_0`, SHA-256 `cf773415d1e2d3da0339e5b00d610b889a77a8630f889afd2638d0610fd06448`. Projectivity comes from
  (3.3), smoothness from (4.2); both are cited.
- **Bosch–Lütkebohmert–Raynaud, *Néron Models*.** §1.2, pp. 12–15, Proposition 8 checked against
  the page image; cache `10.1007/978-3-642-51438-8`, SHA-256 `32baed54631829b55af3c9e883db41cbde8820fcd1e75cfaccd75584be7149b6`.
- **SGA 4½, Cycle.** Table of contents and §2.3, Cycle pp. 16–23 (Définition 2.3.2, Théorème 2.3.8
  checked against the page image); cache `book:SGA4half-leiden-scan`, SHA-256 `8ce1bc1c2c3532dd37585699abfe1dd7b4df3f3db0b95ce11a54b6f141d38969`.
  No numbered proper-pushforward statement was found in §2.3; the manuscript uses Définition 2.3.2
  with Jannsen (3.25)(b).
- **Clemens–Griffiths, Ann. of Math. 95 (1972).** §3 through (3.7) and Lemma 3.4 (the
  intermediate Jacobian of a threefold with `h^{3,0} = 0` is principally polarized by the
  intersection form), §4 opening (the Abel–Jacobi map from the family of lines), Lemma 10.2 (the
  Fano surface lies in no hyperplane of the Plücker space), Theorem 11.19 and Proposition 13.1 (on
  `J(V)`, transported to `Alb(S)` in the manuscript); §12 opening, (12.2)–(12.5), and the
  statement of Theorem 12.37 (the tangent bundle theorem), from the OCR text of the cached scan; cache `10.2307/1970801`, SHA-256
  `6cfe96ecb81179ce2756cb114414d3db1eab46274665c96c582d7f42c7a60a60`.
- **Roulleau, *Elliptic curve configurations on Fano surfaces*, arXiv:0804.1861v2 (2010).**
  Partial: §2.2–2.4 (Theorem 7, Lemma 8, Proposition 12); preprint version only, the published
  version was not read. Proposition 12 (automorphisms of the cubic act on `P(H^0(Ω_S)^*)` through
  the tangent bundle theorem; its proof is omitted there) is cited in Lemma `lem:fano-h1` as a
  pointer only: the manuscript proves the equivariance directly (Gauss map, Clemens–Griffiths
  Lemma 10.2). Cache `arXiv:0804.1861`, SHA-256
  `afc1e45e608aaad153251dd22f4f19f7d23aa082f0afb35a592d28a8ba2803b3`.
- **Milne, *Abelian Varieties*, course notes version 2.0 (March 16, 2008).** Partial: Chapter I §3,
  Theorem 3.1, Theorem 3.2 (a rational map from a nonsingular variety to an abelian variety is
  defined everywhere) and the surrounding proof; Chapter I §5, Theorem 5.16 (the seesaw theorem,
  used in Lemma `lem:sign`) with its proof. Cache `author:Milne-AV-2008`, SHA-256
  `f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef`.
- **Beauville, *On the second lower quotient of the fundamental group* (Springer PROMS 71, 2014)**
  (`BeauvillePi1`). §3 complete (Proposition 2; Collino's torsion-freeness in the proof of Corollary 3); cache `web:beauville-Pi1`, SHA-256 `1b1d714c712fc917495fd3ceb568c53c065ccc78936a08d5b1a08f4765c6cbf4`.
- **Serre, Invent. Math. 15 (1972).** p. 259, statement (1), from the page image; cache
  `10.1007/BF01405076`, SHA-256 `93970ed93730194af8bed0f1f59d29cbed061d20f34f4bcffc079ad8aedf01d5` (the cache key's DOI is mis-keyed; the BibTeX
  DOI is `10.1007/BF01405086`).
- **Serre, Publ. Math. IHÉS 54 (1981)** (`SerreChebotarev`). §2.1, Théorème 1; cache
  `numdam:PMIHES_1981__54__123_0`, SHA-256 `bfcda9821742b02801e4f1264750aebeb656141fbd53fb61b8662333e1491830`.
- **Cremona–Sadek** (read as arXiv:2003.08454v3, published version not read), **Cho–Jeong**
  (arXiv:2003.09102v2), **Schoen, Ann. Sci. ÉNS 28 (1995)** (`SchoenFiniteField`, §0),
  **Lilienfeldt** (read as arXiv:2107.06731v3): partial, sections as recorded in the novelty audit.
- **Bloch 1984** (pp. 94–95), **Serre, *Linear Representations*** (§7.4, §8.1), **Serre–Tate**
  (Theorem 1, Russian translation; English original not read): partial, as recorded in the tower
  paper's literature record.

Review only (zbMATH Open):

- **Ceresa, Ann. of Math. 117 (1983)**, Zbl 0538.14024; also `secondary only` through BDP §1
  (partial), which states the very-general genus-`g ≥ 3` result used in the manuscript sentence.
- **Voisin, Duke Math. J. 102 (2000)**, Zbl 0995.14013 (reviewer's summary of the main result).
- **Nori 1989** and **Zelinsky 1991**, as in the tower paper's record.

Secondary only:

- **Collino** (torsion-freeness of `H_1` of the Fano surface): through Beauville §3 (partial). The
  manuscript's trust paragraph states that this input and the Silverman list below are cited
  without a pinpoint checked against the original.
- **Griffiths 1969** and **Schoen 1986**: as in the tower paper's record.
- **Silverman, *Advanced Topics*:** through *Selmer Rank in a Symmetric Fifth-Power Family*
  (proof of its CM lemma), which cites Chapter II and Appendix A for the thirteen rational CM
  `j`-invariants.

## Consulted and not cited

- **Mumford, *Abelian Varieties*:** bibliographic record only; no longer cited, the seesaw theorem
  being cited from Milne, Theorem 5.16, read at the source.

- **Schoen 2000** (Asian J. Math.) and **Schoen 2002** (J. Algebraic Geom.): metadata and a zbMATH
  review only; a reviewer's attribution of a `Griff^2(E^3_C)` result for transcendental `j` to the
  2002 paper is unverified and conflicts with Totaro's description (arXiv:1502.02071v1,
  introduction), so no statement about `E^3` is attributed to Schoen.
- **Fulton, *Intersection Theory*, §20.3:** not reached (publisher page blocked, no cached copy);
  the manuscript cites no specialization result from it.
- **Kohel's thesis** (Proposition 23, partial) and **Fouquet–Morain** (metadata only): the volcano
  statement is cited to Sutherland, who attributes it to Kohel.
- **Brumer 1992** and **Rouse–Sutherland–Zureick-Brown**: not cited (Brumer unread; the RSZB lemma
  does not bound every 3-adic image). The density statement is proved in the manuscript.
