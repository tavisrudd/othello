# C1375 literature additions 1: related work and background pinpoints for sym5-griffiths-density

**Date:** 6 December 2026. **Card:** C1375. Conventions: `notes/literature-audit-conventions.md`.
Extends `notes/C1375/literature-audit.md` (the "audit"); items it already settled are not redone.
Cache keys refer to `/tmp/persistent/tavis/lit-search`. "OCR" means the auditor ran `tesseract`
on the cached page images; every OCR passage marked "image-checked" was compared with the rendered
page image.

## Opening summary

This report names **21 sources**. **None was read at full text.** Fifteen are `partial`, three
`review only`, three `abstract/metadata only`; none rests on `secondary only` as its primary depth
(Ceresa also carries a secondary chain). Newly cached: `arXiv:2406.19366`, `arXiv:2408.07809`,
`arXiv:1208.5370`, `10.5802/aif.1469`, `10.1007/BF02953771`, `10.1515/crelle-2014-0150`,
`thesis:kohel-1996`, `arXiv:1502.02071`.

Findings that change manuscript text:

1. **Jannsen (3.23) is only the continuous cycle class.** The ℓ-adic Abel–Jacobi map via
   Hochschild–Serre is Remark (6.15)(c), pp. 243–244, using the spectral sequence (3.5)(b). Cite both.
2. **SGA 4½ [Cycle] §2 has no numbered proper-pushforward statement** in the pages read. Théorème
   2.3.8 gives base change/pullback (ii) and products (iii). The trace characterisation Définition
   2.3.2 is the nearest thing. For pushforward along a closed immersion, Jannsen (3.25)(b) states it
   in continuous cohomology.
3. **The Schoen 2002 attribution remains unverified and looks wrong.** Totaro (secondary) describes
   Schoen 2002's example as the cube of the Fermat cubic, a CM curve. That does not fit Hazama's
   "transcendental `j`". Neither Schoen paper was reachable. Do not cite Schoen for a `Griff(E^3)` statement.
4. **ELS use Chebotarev in the converse direction.** Frobenius shadows certify non-torsion
   (Prop. 2.7, Prop. 3.3). Chebotarev shows that, *if* the class is non-torsion and the image is big,
   primes with arbitrarily ℓ-divisible shadows exist (Thm 3.7). Reword accordingly (§ B4).
5. **Buhler–Schoen–Top Theorem 4.8 is now read** (partial, image-checked). It is a Frobenius-at-`p`
   detector for `Griff^2(E_a^3)` with the `Sym^3` Galois cohomology target.
6. **Fulton §20.3 was not reached.** Crossref gives only chapter metadata.

## A. Related work

### A1. Ceresa 1983
- Bib: author = {Ceresa, G.}; title = {{$C$} is not algebraically equivalent to {$C^-$} in its
  {J}acobian}; journal = {Ann. of Math. (2)}; volume = {117}; year = {1983}; pages = {285--291};
  doi = {10.2307/2007078} (zbMATH Zbl 0538.14024).
- Depth: `review only` (zbMATH Open review, document 3855282). Also `secondary only` through BDP §1
  (A6, partial; p. 27) and Kerr–Tayou §1 (A9, partial). JSTOR text not reachable.
- Quote (zbMATH review): "The paper under review shows that for 1≤r≤g−2 on a generic Jacobian variety
  the cycles W_r and W^-_r are algebraically independent." BDP p. 27, §1: "Ceresa [8], who proved that
  for C the very general curve of genus g ≥ 3, the Ceresa cycle … is homologically trivial and
  nontorsion in Gr^{g−1}(X)".
- Suggested: "Ceresa showed that for a very general curve of genus `g ≥ 3` the cycle `C − C^-` is
  not algebraically trivial in its Jacobian (as summarised by [BDP, §1])."

### A2. Clemens 1983
- Bib: author = {Clemens, Herbert}; title = {Homological equivalence, modulo algebraic equivalence,
  is not finitely generated}; journal = {Publ. Math. IHÉS}; volume = {58}; year = {1983};
  doi = {10.1007/BF02953771}. **Pages conflict:** the Numdam cover page and metadata give 19–38, and
  the running head of the second page is "20". zbMATH (Zbl 0529.14002) gives 231–250, and the first
  article page bears folio "231" (image-checked). Prefer the DOI and flag the pages for the editor.
- Depth: `partial`: Numdam cover page and §0 Introduction, first page (text layer, image-checked).
  Cache `10.1007/BF02953771`, SHA-256 `ee74ae40d69ad2ff052ff23a7d15faf0a1b34011661f4ad52f9562aff43d83af`.
- Quote (§0, first page): "Theorem (0.2). — If V is a generic quintic threefold, then the vector space
  Φ(𝒢_a(V)) ⊗_Z Q is not finite dimensional." and "Corollary (0.3). — If V is a generic quintic
  threefold, the abelian group 𝒢_h(V)/𝒢_a(V) is not finitely generated."
- Suggested: "Clemens proved that the Griffiths group of one-cycles on a generic quintic threefold is
  not finitely generated, the image of its Abel–Jacobi map being infinite-dimensional after `⊗Q`."

### A3. Voisin 2000
- Bib: author = {Voisin, Claire}; title = {The {G}riffiths group of a general {C}alabi--{Y}au threefold
  is not finitely generated}; journal = {Duke Math. J.}; volume = {102}; number = {1}; year = {2000};
  pages = {151--186}; doi = {10.1215/S0012-7094-00-10216-5} (zbMATH Zbl 0995.14013).
- Depth: `review only` (zbMATH, reviewer Taras E. Panov). No open text was found.
- Quote (review): "The main result is that the image of the Abel-Jacobi map for a general deformation
  X_t of a Calabi-Yau threefold X with h^1(T_X) ≠ 0 is an infinite-dimensional Q-vector space (after
  tensoring with rationals)."
- Suggested: "Voisin extended Clemens's theorem to general Calabi–Yau threefolds (per the zbMATH review)."

### A4. Gross–Schoen 1995
- Bib: author = {Gross, Benedict H. and Schoen, Chad}; title = {The modified diagonal cycle on the
  triple product of a pointed curve}; journal = {Ann. Inst. Fourier (Grenoble)}; volume = {45};
  number = {3}; year = {1995}; pages = {649--679}; doi = {10.5802/aif.1469} (Numdam, zbMATH).
- Depth: `partial`: §0, pp. 649–650 (Numdam text layer, not image-checked). Cache `10.5802/aif.1469`,
  SHA-256 `67cba80de772e8f6b679eefcbc1fab25d3a0c2733cb162d028a8c20f0149d810`.
- Quote (p. 650): "We call Δe the modified diagonal cycle, and show it is homologous to zero on Y. …
  the class of Δe in the Griffiths group [Gr(Y); superscript garbled in text layer] is independent of
  the choice of e."
- Suggested: "Gross and Schoen introduced the modified diagonal cycle on `X^3`, which is
  null-homologous with a class in the Griffiths group independent of the base point."

### A5. Schoen on `E^3`
- **Schoen 2002.** Bib: J. Algebraic Geom. 11 (2002), no. 1, 41–100, doi 10.1090/S1056-3911-01-00291-0
  (zbMATH Zbl 1059.14010). Depth: `review only` (reviewer L. Bădescu: "The examples in question are
  threefolds which are obtained by desingularizing self-fiber-products of elliptic surfaces.").
  Also `secondary only` through Totaro arXiv:1502.02071v1 (partial: introduction and references;
  cache `arXiv:1502.02071`, SHA-256 `0616b83fa519c7099a475e8d8f55596f015cd8a6cbfa2faaea0b6adbbc12db07`).
  Totaro, Introduction, p. 1: "he showed that this occurs for all prime numbers l with l ≡ 1 (mod 3),
  with X the product of three copies of the Fermat cubic curve". AMS PDF returned HTTP 403; not on arXiv.
- **Schoen 2000.** Bib: title "The Chow group modulo l for the triple product of a general elliptic
  curve", Asian J. Math. 4 (2000), no. 4, 987–996, doi 10.4310/AJM.2000.v4.n4.a15 (Zbl 1108.14006).
  Depth: `abstract/metadata only` (zbMATH record; summary withheld; publisher DOI returned 403).
- **Hazama's attribution** (Zbl 1126.14006 review of Rosenschon–Srinivas): "for a complex elliptic
  curve E_C with transcendental j-invariant, … the Griffiths group Griff^2(E^3_C)⊗Q is not finitely
  generated". It is **unverified**. The Bădescu review and Totaro both describe Schoen 2002 through
  mod-`n` Chow groups, and Totaro names a CM example. Auditor's inference: the transcendental-`j`
  statement more plausibly belongs to the 2000 "general elliptic curve" paper, but that is not
  confirmed. Suggested: do not attribute a `Griff(E^3)` result to Schoen in the manuscript; if
  needed, write "Schoen studied Chow groups modulo `ℓ` of `E^3` [Sch00, Sch02]" only.

### A6. Bertolini–Darmon–Prasanna 2017
- Bib: author = {Bertolini, Massimo and Darmon, Henri and Prasanna, Kartik}; note = {With an appendix
  by Brian Conrad}; title = {$p$-adic {$L$}-functions and the coniveau filtration on {C}how groups};
  journal = {J. Reine Angew. Math.}; volume = {731}; year = {2017}; pages = {21--86};
  doi = {10.1515/crelle-2014-0150}.
- Depth: `partial`: abstract, §0 through Theorem 1 and its gloss, the summary of miscellaneous results,
  §1 opening history (pp. 21–27). The file is the author-hosted PDF bearing the published Crelle header.
  Cache `10.1515/crelle-2014-0150`, SHA-256 `c6346dc8eff7ad1e01f3146e971bc7efd4dd73c6b149a51fba0a1a32aa63383c`.
- Quote (abstract): "we obtain new explicit examples of cycles on varieties over number fields that
  are nontorsion in the Griffiths group." Theorem 1 (p. 23): "In particular, these cycles are nonzero
  in Gr^{r+1}(X_{2r−1,1}/K) ⊗ Q", where X_{2r−1,1} = W_{2r−1} × A, a Kuga–Sato variety times a CM curve.
- Suggested: "Bertolini, Darmon and Prasanna produce, for infinitely many `r`, generalized Heegner
  cycles over number fields that are non-torsion in the Griffiths group of `W_{2r−1} × A` (`A` with CM)."
  In the pages read they claim non-triviality of individual classes, not infinite-dimensionality.

### A7. Gao–Zhang
- Bib: author = {Gao, Ziyang and Zhang, Shou-Wu}; title = {Heights of {C}eresa and {G}ross--{S}choen
  cycles}; eprint = {2407.01304} (v4, 17 Jan 2026); no journal version in arXiv or zbMATH metadata.
- Depth: `partial`: §§1.1–1.2 through Remark 1.3. Cache `arXiv:2407.01304` (v4), SHA-256
  `520f869f4125bf21265039eafcfb24e04183a8b6994d753b996e2ebe72b911fe`. Theorem numbers differ from
  earlier versions: Hain and Kerr–Tayou cite "Thm 1.3".
- Quote (Remark 1.3): "In particular GS(s) and Ce(s) are non-torsion for every non-[Q̄] point s in
  M_g^amp." (The overbar is lost in extraction.) Theorem 1.1 is a lower bound and the Northcott
  property for Beilinson–Bloch heights over a Zariski open dense U ⊂ M_g, g ≥ 3.
- Suggested: "Gao and Zhang prove a height lower bound and Northcott property for Ceresa and
  Gross–Schoen cycles over a dense open subset of `M_g` (`g ≥ 3`), and deduce non-torsion away from
  `Q̄`-points of that open."

### A8. Hain
- Bib: author = {Hain, Richard}; title = {The rank of the normal functions of the {C}eresa and
  {G}ross--{S}choen cycles}; journal = {Forum Math. Sigma}; volume = {13}; year = {2025};
  pages = {Paper No. e141}; doi = {10.1017/fms.2025.10089} (zbMATH Zbl 1575.14067); eprint = {2408.07809}.
- Depth: `partial`: contents, §1 Introduction through Theorem 1 and the following two paragraphs.
  Version read: arXiv v4 (21 Jul 2025); cache `arXiv:2408.07809`, SHA-256
  `54272438ee7860f91fb07d223f4fcadfe4e870db3d1b859fb2ddfb4e6ef72efc`. Published version not read.
- Quote (§1): "Theorem 1. For all g ≥ 3, the normal function ν of the Ceresa cycle has the maximum
  possible rank, namely dim M_g."
- Suggested: "Hain shows the Ceresa normal function has maximal rank on `M_g` for `g ≥ 3`."

### A9. Kerr–Tayou
- Bib: author = {Kerr, Matt and Tayou, Salim}; title = {On the torsion locus of the {C}eresa normal
  function}; journal = {J. Inst. Math. Jussieu}; volume = {25}; year = {2026}; pages = {1977--1995};
  doi = {10.1017/S1474748026101728}. Journal data are from the arXiv `journal_ref`/`doi` fields
  only; eprint = {2406.19366}.
- Depth: `partial`: abstract, §1 through Remark 1.2. Version read: arXiv v2; cache `arXiv:2406.19366`,
  SHA-256 `d667b8eae40709dfd690d89dbb2b56765d6dd0a7f1e7a5124ccb9b73a5835516`. Published version not read.
- Quote (abstract): "We prove that the positive-dimensional part of the torsion locus of the Ceresa
  normal function in M_g is not Zariski dense when g≥3."
- Suggested: "Kerr and Tayou show the positive-dimensional torsion locus of the Ceresa normal function
  is not Zariski dense in `M_g` (`g ≥ 3`)."

## B. Background pinpoints

### B1. Fulton, Intersection Theory, §20.3 — NOT REACHED
- Bib: author = {Fulton, William}; title = {Intersection Theory}; edition = {Second};
  series = {Ergeb. Math. Grenzgeb. (3)}; volume = {2}; publisher = {Springer}; year = {1998}
  (zbMATH Zbl 0885.14002); doi = {10.1007/978-1-4612-1700-8} (Crossref chapter records).
- Depth: `abstract/metadata only` (zbMATH records of the 1984 and 1998 editions; Crossref).
  Crossref: chapter DOI `…_20` "Algebraic, Homological, and Numerical Equivalence", pp. 370–392, and
  `…_21` "Generalizations", pp. 393–405. Which of these is Chapter 20 was not confirmed, because the
  chapter DOI index may be offset. The content of §20.3 was **not confirmed**: SpringerLink returned
  a 3 kB block page, the zbMATH reviews do not mention specialization, and no cached copy exists.
- Repo: bounded `rg` over `papers/*/literature-audit.md` and `papers/*/refs.bib` finds Fulton only in
  `papers/sym5-fano-heights/refs.bib` and `papers/sym5-fano-family/refs.bib` (2nd ed. 1998), with no
  read-depth record in any `literature-audit.md`.
- Suggested: keep the §20.3 locator flagged "unverified" until a copy is consulted.

### B2. Isogeny volcanoes
- **Sutherland.** Bib: author = {Sutherland, Andrew V.}; title = {Isogeny volcanoes}; booktitle =
  {ANTS X: Proceedings of the Tenth Algorithmic Number Theory Symposium}; series = {Open Book Ser.};
  volume = {1}; publisher = {Math. Sci. Publ.}; year = {2013}; pages = {507--530};
  doi = {10.2140/obs.2013.1.507} (zbMATH Zbl 1345.11044; arXiv metadata). Depth: `partial`:
  Definition 1, §§2.9–2.12 (Theorem 7, Remark 8). Version read: arXiv v3; cache `arXiv:1208.5370`,
  SHA-256 `42d6a0fd8caacc147a9659cd3237b65290bb3d017007ae80a8880323452a2878`.
  - Pinpoint, Theorem 7 (Kohel), §2.12: "Let V be an ordinary component of G_ℓ(F_q) that does not
    contain 0 or 1728. Then V is an ℓ-volcano …: (iii) If (D_0/ℓ) ≥ 0, then |V_0| is the order of [l]
    in cl(O_0); otherwise |V_0| = 1. (iv) The depth of V is d = ν_ℓ(((t²−4q)/D_0))/2". Remark 8
    extends (i)–(v) to components containing 0 or 1728.
  - §2.9: "In the split case we have (ℓ) = l·l̄, and the l-orbits partition Ell_O(k) into cycles
    corresponding to the cosets of ⟨[l]⟩ in cl(O)."
  - Definition 1: when d = 0 the volcano is "a single vertex with up to two self-loops, two vertices
    connected by one or two edges, or a simple cycle on three or more vertices".
  - Auditor's inference: if ℓ ∤ [O_K : Z[π]] then d = 0 by (iv), so the component is its crater, of
    length ord_{cl(O)}[l] when ℓ splits.
- **Kohel 1996.** Bib: author = {Kohel, David}; title = {Endomorphism rings of elliptic curves over
  finite fields}; school = {University of California, Berkeley}; year = {1996} (title page, "Fall 1996").
  Depth: `partial`: title page, Proposition 23 and the paragraph after it (Ch. 4, §4.2 "Probing the
  depths", pp. 45–46). Version: author-hosted PDF; cache `thesis:kohel-1996`, SHA-256
  `e27a0e1b565ed3d901ee184b15d71a5b7ac0b675ba7a81d68cd285e593372fe5`.
  Quote, Prop. 23: "1. If O_l is maximal then there are (D/l) + 1 isogenies of degree l to curves with
  endomorphism ring isomorphic to O." The class-group cycle length is not stated there;
  Sutherland attributes Theorem 7 to Kohel.
- **Fouquet–Morain.** Bib: "Isogeny volcanoes and the SEA algorithm", ANTS-V, LNCS 2369, Springer
  2002, pp. 276–291, doi 10.1007/3-540-45455-1_23 (Zbl 1058.11041). Depth: `abstract/metadata only`
  (zbMATH; summary withheld; no open copy located; HAL search returned 0).
- Suggested: cite "[Sutherland, Thm 7(iii)–(iv) and Remark 8], due to Kohel".

### B3. Pinpoint checks
- **Jannsen.** Bib: Math. Ann. 280 (1988), no. 2, 207–245, doi 10.1007/BF01456052 (Zbl 0649.14011).
  Depth: `partial`: OCR of pp. 213–221 ((3.2)–(3.25)) and pp. 243–244 ((6.14)–(6.15)); pp. 221 and
  244 image-checked. Cache `10.1007/BF01456052`, SHA-256
  `1123432fd3fb8dff8296949ebcb86dcac884374bc4507c368a7a6074be84bad1`. The cache entry has no text
  layer (164 words).
  - (3.23) Theorem, p. 221: "for Z irreducible and reduced there is a canonical cycle class (with
    support) … which is the 'limit' of the cycle classes … defined in [SGA 4½, (cycle) 2.2.10]." This
    is the continuous cycle class only.
  - Remark (6.15)(c), p. 244: the map "induced by the Hochschild-Serre spectral sequence (3.5b) defines
    an 'Abel-Jacobi map' cl_0^X : CH^i(X)_0 → H^1_cont(G_k, H^{2i−1}(X̄, Z_ℓ(i)))".
  - (3.25) Proposition b), p. 221: "If f is a closed immersion and W is a cycle on Y, then
    cl^X(W) = f_* cl^Y(W), where f_* is the Gysin map."
  - Suggested: cite "Jannsen (3.23) and Remark (6.15)(c)" for the cycle class and Abel–Jacobi map.
- **Altman–Kleiman.** Bib: Compositio Math. 34 (1977), no. 1, 3–47 (Numdam; Zbl 0414.14024).
  Depth: `partial`: (1.0)–(1.4), (3.3), and (4.2) with the opening of its proof (text layer; (4.2)
  image-checked, journal p. 32). Cache `numdam:CM_1977__34_1_3_0` (already present; identical bytes),
  SHA-256 `cf773415d1e2d3da0339e5b00d610b889a77a8630f889afd2638d0610fd06448`.
  - (4.2) Theorem: "For d = 1, 2, or 3 and r = 1, if X⊗k(ℓ) is smooth along L, then W/H is smooth along
    the image of L and Z/H is smooth at ℓ with relative dimension (r+1)(m−1) − (d+r choose r)." Here
    Z/H is the universal family of Fano schemes over the Hilbert scheme H of hypersurfaces.
  - (3.3)(i): the pairs are "the T-points of a closed subscheme Z of H × G" (G a Grassmannian).
  - Auditor's inference: base change to a smooth cubic over S gives a smooth projective Fano scheme
    of lines over S (relative dimension 2 for m = 4). That deduction is not a quoted statement;
    cite "(3.3) and (4.2)", not "(4.2)" alone.
- **Bosch–Lütkebohmert–Raynaud.** Bib: Néron Models, Ergeb. Math. Grenzgeb. (3) 21, Springer 1990,
  doi 10.1007/978-3-642-51438-8 (Zbl 0705.14001). Depth: `partial`: §1.2, pp. 12–15 (OCR; Proposition 8
  image-checked). Cache `10.1007/978-3-642-51438-8` (neron1 scan, no text layer), SHA-256
  `32baed54631829b55af3c9e883db41cbde8820fcd1e75cfaccd75584be7149b6`.
  - §1.2 standing hypothesis: "let S be a Dedekind scheme with ring of rational functions K."
    Proposition 8, p. 15: "Let X be an abelian scheme over S. Then X is a Néron model of its generic
    fibre X_K." Locator §1.2 Prop. 8 confirmed.
- **SGA 4½ [Cycle].** Cache `book:SGA4half-leiden-scan`, SHA-256
  `8ce1bc1c2c3532dd37585699abfe1dd7b4df3f3db0b95ce11a54b6f141d38969`. Depth: `partial`: the exposé
  table of contents and §2.3, Cycle pp. 16–23 (OCR; Théorème 2.3.8 image-checked, Cycle p. 20 / book
  p. 148). Bibliographic data were not consulted beyond the scan.
  - Théorème 2.3.8: (i) cl(Y,x) depends only on Y and the multiplicities; (ii) "cl(u^{-1}(Y), Lu*x) =
    u*cl(Y,x)" for X′/S′ → X/S; (iii) "cl(Y ∩ Y′, x ⊗^L x′) = cl(Y,x) ∪ cl(Y′,x′)".
  - Définition 2.3.2 (Cycle p. 17): "Tr_Y(u) = Tr_X(cl(Y) ∪ u)", followed by "pour X sur S propre …
    Tr_Y(i*v) = Tr_X(cl(Y) ∪ v)".
  - **No numbered proper-pushforward compatibility was found in §2.3.** §§2.1–2.2 were not read in
    full; a statement there is not excluded. Suggested: replace the citation with Jannsen (3.25)(b) for
    closed immersions, or cite a source for general proper pushforward once one is consulted.

### B4. Ellenberg–Logan–Srinivasan (arXiv:2412.02015v1; P2 of the audit, same cache entry)
- Depth: `partial` (as in the audit); additionally read Propositions 3.1–3.3 and the §3.2 preamble.
- §1, p. 2: "our approach is to reduce C modulo many primes p; in each such reduction, the graph of
  Frobenius at p provides a correspondence we can pair with the Ceresa cycle … if the order of this
  point in Jac(C)(F_p) is large enough, the Ceresa cycle of C must be non-torsion."
- Prop. 2.7: "the order of (2g−2)X(F_q) − |X(F_q)|K_X in Pic^0(X) divides the order of the b-pointed
  modified diagonal cycle of X." Prop. 3.3 links this to ν(X,b) over K at a prime of good reduction.
- §3.2: "we prove the following theorem, which shows that generic curves with nontorsion ν(X,b) have
  reductions mod p whose ℓ-adic classes … have unbounded orders. The main tool is the Chebotarev
  density theorem". Theorem 3.7 assumes big image and that ν_ℓ(X,b) is non-torsion.
- Suggested: "ELS certify non-triviality of Ceresa classes by pairing with Frobenius at primes of good
  reduction, and use Chebotarev to show such certificates exist for curves with big Galois image and
  non-torsion class." Do not say they use Chebotarev "to find primes" that prove non-torsion.

### B5. Buhler–Schoen–Top 1997
- Bib: J. Reine Angew. Math. 492 (1997), 93–133 (Zbl 0914.11039); doi 10.1515/crll.1997.492.93.
- Depth: `partial` (upgraded from `review only`): §4 opening and Theorem 4.8 with the start of its
  proof, pp. 105–107 (OCR of the GDZ scan; pp. 106–107 image-checked). Cache
  `10.1515/crll.1997.492.93`, SHA-256 `b8ee5a5780eea0122373dc1e64adee5315f22fb79f3c86f85d75fcf23e7e1609`.
  The rest of the paper remains `review only`.
- §4, p. 105: "Our main result, Theorem 4.8, is a criterion for when such a cycle has infinite order in
  the Griffiths group in terms of the rational equivalence class of a divisor on the curve reduced
  modulo a prime of good reduction." Theorem 4.8, pp. 106–107: (1) if α_l(Γ_*ϱ(C_{a,F_p})) ≠ 0 then
  "cl_0(P_*Ξ_a) ∈ H^1(G_Q, P_*H^3(W_{a,Q̄}, Z_l(2))) ≅ H^1(G_Q, Sym^3 H^1(E_{a,Q̄}, Z_l)(2)) is not zero";
  (2) torsion-freeness of that H^1 when l ∤ (q−a_q+1)(q²+q−a_q³−3a_q q) at a good prime q ≠ l,p;
  (3) "If a ∉ {±2,−1,0,−3,−3/2} and the hypotheses in (1) and (2) are satisfied, then the class of
  P_*Ξ_a in Griff²(W_{aQ̄}) is of infinite order." Here W_a = E_a³ and Ξ_a comes from a genus-3 curve.
- Suggested: "Buhler, Schoen and Top detect infinite order of a `Sym^3`-projected cycle in
  `Griff^2(E_a^3)` by a Frobenius computation at one good prime (their Theorem 4.8)."

## Not reached
1. Fulton, Intersection Theory §20.3: SpringerLink blocked; no cached copy (B1).
2. Ceresa 1983 full text (JSTOR); Voisin 2000 full text (Duke); Fouquet–Morain 2002 full text.
3. Schoen 2002 (AMS PDF HTTP 403) and Schoen 2000 (intlpress HTTP 403); the Hazama attribution stays unverified.
4. Published versions of Hain (Forum Math. Sigma) and Kerr–Tayou (J. Inst. Math. Jussieu).
5. SGA 4½ [Cycle] §§2.1–2.2 in full, for a possible pushforward statement.
6. MathSciNet and Google Scholar: not attempted (unreachable per conventions).
