# Literature record: infinite-dimensional symmetric-fifth Griffiths groups for almost all elliptic curves

**Scope, December 2026.** This file records the read depth of every source the manuscript cites and
the novelty audit behind `claim-ledger.md`, following the read-depth vocabulary `full text`,
`partial`, `review only`, `secondary only`, `abstract/metadata only`. Cache keys and SHA-256 values
refer to the author's literature cache, which stores the bytes that were read. The manuscript
contains no novelty or priority sentence; the ledger rows N1–N4 carry the verdicts.

Of the **41 external works** cited, **one was read at full text**; 27 are `partial`, 10 `review
only`, 3 `secondary only`. The two companion manuscripts are internal. The load-bearing pinpoints
were checked against the cached sources on 6 December 2026; the results are in § "Pinpoint check".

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
  `10.1515/crll.1997.492.93`, SHA-256 `b8ee5a5780eea0122373dc1e64adee5315f22fb79f3c86f85d75fcf23e7e1609`. The rest of the paper: zbMATH review only
  (Zbl 0914.11039, which reproduces the authors' summary: "This article investigates a conjecture
  of Beilinson and Bloch which relates the rank of the Griffiths group of a smooth projective
  variety over a number field to the order of vanishing of an L-function"); the manuscript's
  sentence on the conjecture rests on that summary.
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
- **Bloch, *Algebraic cycles and values of L-functions*, J. Reine Angew. Math. 350 (1984)**
  (`Bloch84`). Partial: pp. 94–95, from an OCR of the cached scan (cache
  `10.1515/crll.1984.350.94`, SHA-256 `9eb338771cda7e4e33f638e69dffda0afc092f9f2e0268e92f3d1b18359707a0`).
  The statement cited in the manuscript's paragraph on the conjectures of Beilinson and Bloch is on
  p. 94, where Bloch calls it a "Recurring Fantasy": "rk A^m(X) = order of vanishing of
  L(H^{2m−1},s) at s=m", with A^m the kernel of the cycle class map to ℓ-adic cohomology; a
  footnote says Beilinson formulated a similar conjecture independently.
- **Serre, *Linear Representations*** (§7.4, §8.1), **Serre–Tate** (Theorem 1, Russian
  translation; English original not read): partial, as recorded in the tower paper's literature
  record.

Review only (zbMATH Open):

- **Ceresa, Ann. of Math. 117 (1983)**, Zbl 0538.14024; also `secondary only` through BDP §1
  (partial), which states the very-general genus-`g ≥ 3` result used in the manuscript sentence.
- **Bardelli, *Curves of genus three on a general abelian threefold and the non-finite generation
  of the Griffiths group*, Lecture Notes in Math. 1399 (1989), 10–26** (`Bardelli89`),
  Zbl 0703.14004, DOI 10.1007/bfb0095965; publisher from the volume record Zbl 0675.00006. The
  review: on a general principally polarized abelian threefold, isogenies give infinitely many
  genus-three curves C, "the 1-cycles C−[−1]C are not algebraically equivalent to 0", and "there
  are no relations of algebraic equivalence among these 1-cycles". Whether the independence is
  integral or rational was not checked against the paper; the manuscript says only "not finitely
  generated", which is the title's claim.
- **Fakhruddin, *Algebraic cycles on generic abelian varieties*, Compositio Math. 100 (1996),
  101–119** (`Fakhruddin96`), Zbl 0871.14005. The review describes conjectures on the Chow groups
  of generic abelian varieties, proofs of part of them in two cases, and "interesting results about
  Griffiths groups" without stating them. The manuscript says only that Fakhruddin studied cycles,
  and Griffiths groups in particular, on generic abelian varieties; it does not attribute an
  isogeny construction to him.
- **Collino–Pirola, *The Griffiths infinitesimal invariant for a curve in its Jacobian*, Duke
  Math. J. 78 (1995), 59–88** (`CollinoPirola95`), Zbl 0846.14016, DOI
  10.1215/S0012-7094-95-07804-1. The review: the infinitesimal invariant of the normal function of
  C⁺ − C⁻ is computed, and "Ceresa's result that C⁺−C⁻ is not algebraically equivalent zero for a
  general curve C can be derived".
- **Schoen, *Complex multiplication cycles and a conjecture of Beilinson and Bloch*, Trans. Amer.
  Math. Soc. 339 (1993), 87–115** (`Schoen93`), Zbl 0811.14003, DOI 10.2307/2154210. The review:
  for quadratic fields F with sign +1, the rank of a group of CM cycles in CH² of a desingularized
  fibre square of the Hesse pencil equals ord_{s=2} L_F(H³, s) in the cases verified, "a fact which
  supports a conjecture of Bloch and Beilinson". The manuscript's sentence states this at that
  level.
- **Beilinson, *Height pairing between algebraic cycles*, Contemp. Math. 67 (1987), 1–24**
  (`Beilinson87`), Zbl 0624.14005 (no DOI in zbMATH; volume record Zbl 0615.00004). The review
  lists among the paper's conjectures that the rank of the group of homologically trivial cycles
  equals the order of vanishing of L(H^{2i−1}(X), s) (the review's index typography is garbled). The
  same title in Lecture Notes in Math. 1289 (1987), 1–26, Zbl 0651.14002, has a review that does
  not state the conjecture; the manuscript cites the Contemp. Math. version, which the review
  attests. Neither text was read.
- **Schoen, *Complex multiplication cycles on elliptic modular threefolds*, Duke Math. J. 53
  (1986)** (`Schoen86`), Zbl 0623.14018: "The main result is that the Q-vector space
  B₁(W̃(N))⊗Q of one-cycles, modulo algebraic equivalence, of W̃(N) is infinite dimensional when
  N≥3", through cycles on fibres with complex multiplication; that the field is Q̄ is from
  Lilienfeldt arXiv:2107.06731v3 §1 (partial; cache SHA-256
  `4ca132e983f26d261da63f2601093fe2d99b0ee69c6f3846f17a98661fb1c306`). The full text is behind
  Project Euclid's bot wall; no theorem number was verified, so the manuscript gives none.
- **Voisin, Duke Math. J. 102 (2000)**, Zbl 0995.14013 (reviewer's summary of the main result).
- **Nori 1989** and **Zelinsky 1991**, as in the tower paper's record.

Secondary only:

- **Collino** (torsion-freeness of `H_1` of the Fano surface): through Beauville §3 (partial). The
  manuscript's trust paragraph states that this input and the Silverman list below are cited
  without a pinpoint checked against the original.
- **Griffiths 1969**: as in the tower paper's record.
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
- **Schoen's later work, screened for results on Griffiths groups over Q̄ (6 December 2026).**
  Candidates and read depth: *Some examples of torsion in the Griffiths group*, Math. Ann. 293
  (1992), Zbl 0790.14006 (review only: torsion in Griffiths groups over C, Q̄ and F̄_p for special
  varieties); *Varieties dominated by product varieties*, Internat. J. Math. 7 (1996),
  Zbl 0907.14002 (review only: no Griffiths-group statement); *The Chow group modulo l for the
  triple product of a general elliptic curve*, Asian J. Math. 4 (2000), Zbl 1108.14006 (partial,
  first page and §0; cache `10.4310/AJM.2000.v4.n4.a15`, SHA-256
  `bb30f877742d799abf55d016b32dcb5faf89cb01fcd984c9abab76e3dff82f45`: Theorem (0.1),
  CH²(E³)/l infinite for E with transcendental j over an algebraically closed field of positive
  transcendence degree, l ∈ {5, 7, 11, 13, 17}); *On certain exterior product maps of Chow groups*,
  Math. Res. Lett. 7 (2000), Zbl 1017.14002 (partial, §0; cache `10.4310/MRL.2000.v7.n2.a4`,
  SHA-256 `bb6aba1d21fd89d901a4e1ed93d6fc56702ae82d85d4489a9fc8fad60791fc07`; transcendental j);
  *Complex varieties for which the Chow group mod n is not finite*, J. Algebraic Geom. 11 (2002),
  Zbl 1059.14010 (review only). None is about Griffiths groups over Q̄ and the conjecture of
  Beilinson and Bloch; the 1993 Trans. Amer. Math. Soc. paper (cited) and Buhler–Schoen–Top
  (cited) are the ones connected to that conjecture, and only they are cited for it.
- **Fulton, *Intersection Theory*, §20.3:** not reached (publisher page blocked, no cached copy);
  the manuscript cites no specialization result from it.
- **Kohel's thesis** (Proposition 23, partial) and **Fouquet–Morain** (metadata only): the volcano
  statement is cited to Sutherland, who attributes it to Kohel.
- **Brumer 1992** and **Rouse–Sutherland–Zureick-Brown**: not cited (Brumer unread; the RSZB lemma
  does not bound every 3-adic image). The density statement is proved in the manuscript.

## Pinpoint check (6 December 2026)

Each load-bearing pinpoint of the manuscript was compared with the cached source text; for scans
without a text layer an OCR was made and the formula checked against the page image where stated.
Status: VERIFIED (statement found and it supports the use), or the qualification given.

| Pinpoint                                                         | Where in source                  | Status and fit                                                                                                                                                                                                                       |
|------------------------------------------------------------------|----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Altman–Kleiman (1.4)                                             | p. 6                             | VERIFIED: pure dimension 2(m−3), so two for a cubic threefold; over a field, applied fibrewise                                                                                                                                       |
| Altman–Kleiman (1.12)                                            | p. 11                            | VERIFIED: X smooth implies its Fano scheme smooth; over a field                                                                                                                                                                      |
| Altman–Kleiman (1.16)(i)                                         | p. 12                            | VERIFIED: dim X = 3 implies F geometrically connected, no restriction on the characteristic; applied fibrewise, so it covers residue fields of characteristic 23 and 47                                                              |
| Altman–Kleiman (3.3), (4.2)                                      | pp. 29–32; introduction p. 5     | VERIFIED: §§3–4 are over an arbitrary locally noetherian base, so they apply over Z_p, Z_{p²} and the curve of admissible markings; (4.2) gives smoothness of relative dimension two, (3.3) the closed embedding giving projectivity |
| Clemens–Griffiths (3.7), Lemma 3.4                               | pp. 292–293                      | VERIFIED: (3.7) states the principal polarization; Lemma 3.4 is the positivity statement behind it                                                                                                                                   |
| Clemens–Griffiths Lemma 10.2                                     | p. 324                           | VERIFIED                                                                                                                                                                                                                             |
| Clemens–Griffiths Theorem 11.19                                  | p. 334                           | VERIFIED: φ: Alb(S) → J(V) is an isomorphism                                                                                                                                                                                         |
| Clemens–Griffiths (12.2)–(12.4), Theorem 12.37                   | pp. 337–338, 346                 | VERIFIED                                                                                                                                                                                                                             |
| Clemens–Griffiths Proposition 13.1                               | p. 347 (page image)              | VERIFIED: the Poincaré dual of the image of S in J(V) is Ω_V³/3!, Ω_V the polarizing class of the principal polarization, as used in `lem:cert-degree`                                                                               |
| Beauville §3 Proposition 2                                       | p. 44                            | VERIFIED as used: stated for a*: H²(A,Z) → H²(F,Z), injective with image of index two; the manuscript uses it with H²(A,Z) = ∧²H¹(F,Z), as it says                                                                                   |
| Beauville §3, proof of Corollary 3 (Collino)                     | p. 45                            | VERIFIED: "H_1(F,Z) is torsion free [3]", [3] = Collino, LNM 947 (1982), 209–220; Collino's paper itself not read                                                                                                                    |
| BLR §1.2 Proposition 8                                           | p. 15; §1.1 pp. 6–7, §1.2 p. 12  | VERIFIED: an abelian scheme over a Dedekind scheme S (local or global) is the Néron model of its generic fibre                                                                                                                       |
| Jannsen (3.23), (6.15)(c)                                        | pp. 221, 243–244 (OCR)           | VERIFIED                                                                                                                                                                                                                             |
| Jannsen (3.25)(b)                                                | p. 221 (OCR)                     | VERIFIED as used: compatibility of the cycle class with Gysin pushforward along a closed immersion, which is how `lem:transport` uses it                                                                                             |
| SGA 4½ Cycle Définition 2.3.2, Théorème 2.3.8(ii)                | Cycle pp. 17, 20 (page images)   | VERIFIED: 2.3.8(ii) needs X′ smooth over the base and the preimage of fibrewise codimension ≥ c; the fixed schemes are finite, of codimension two                                                                                    |
| Shnidman–Sweeting arXiv:2612.00336 Remark 13.6                   | p. 46                            | VERIFIED: quotation exact                                                                                                                                                                                                            |
| Shnidman–Sweeting, sentence before Theorem 13.2                  | p. 45                            | VERIFIED: the quoted fragment is part of "For simplicity we assume K = Q, though a similar argument works over any number field …"                                                                                                   |
| Shnidman–Sweeting Theorem 13.2, Lemmas 13.4–13.5                 | pp. 45–46                        | VERIFIED; Nori's eigenspace lemma is their Lemma 13.3, which the manuscript does not cite by number; Lemmas 13.4–13.5 are the prime and Legendre-symbol steps cited in §3.3                                                          |
| Shnidman–Sweeting arXiv:2612.00332 Corollary C                   | p. 2                             | VERIFIED                                                                                                                                                                                                                             |
| Clemens Theorem (0.2), Corollary (0.3)                           | first page (page image)          | VERIFIED; the printed page number 231 conflicts with the range 19–38 of Numdam, so the bibliography gives the DOI without pages                                                                                                      |
| Buhler–Schoen–Top Theorem 4.8                                    | pp. 106–107 (OCR and page image) | VERIFIED                                                                                                                                                                                                                             |
| Ellenberg–Logan–Srinivasan Prop. 2.7, 3.3, Thm 3.7               | pp. 5, 8–9                       | VERIFIED                                                                                                                                                                                                                             |
| Gao–Zhang Theorem 1.1, Remark 1.3; Hain Theorem 1; BDP Theorem 1 | pp. 3–4; introduction; p. 23     | VERIFIED                                                                                                                                                                                                                             |
| Bloch 1984, p. 94                                                | p. 94 (OCR)                      | VERIFIED: the rank statement, called a "Recurring Fantasy" there                                                                                                                                                                     |
| Milne Theorems 3.2, 5.16                                         | Chapter I §§3, 5                 | VERIFIED                                                                                                                                                                                                                             |
| Serre 1981 §2.1 Théorème 1                                       | §2.1                             | VERIFIED: Chebotarev's density theorem as stated there                                                                                                                                                                               |
| Serre 1972, p. 259, statement (1)                                | p. 259 (OCR)                     | VERIFIED: bounded index for curves without complex multiplication, as used in Setup `setup:global`                                                                                                                                   |
| Sutherland Theorem 7(iii)–(iv), Remark 8                         | §2.12                            | VERIFIED: Theorem 7 is attributed to Kohel there                                                                                                                                                                                     |

Not verified against an original: Collino's theorem (through Beauville only), the list of rational
CM j-invariants (Silverman, through the Selmer paper's CM lemma), and a theorem number for Schoen
1986 (review and Lilienfeldt only; the manuscript gives none).
