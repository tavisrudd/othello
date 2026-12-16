# Literature audit

**Date**: 2026-12-03 (C1322 phase 4; analytic-input addendum the same day, records 34–41; third-referee
addendum the same day, records 42–44 and the updates marked "third referee"; order-two
proof addendum, records 45–56)
**Lane**: `cubic-threefolds`
**Governing conventions**: `notes/literature-audit-conventions.md`
**Scope**: positioning and priority for the v1 draft of "Fano Surfaces of Cubic Threefolds and a
Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve" (commits 370c9fec0,
51c8b7bf4), and theorem-level verification of every imported citation. This audit does not referee
the proofs.

## Opening summary

The revision of 14 December 2026 replaces part of the conditional
argument in B18–B19. The new checks below are partial, with zero
additional full-text reads and no change to any priority verdict.
The older numbered records describe the earlier version, including
the potential map and rational regulator which the new proof omits.
For the additions see the dated source checks below.

The reading for the preceding order-two addendum is listed in records
45–56. In particular, JPSS §§5.1–5.2 supplies the local factor comparison,
and the primary Yang–Zhu read applies to generic-fibre concentration.

The dated v1 audit and third-referee revision recorded the following.

- **Read depth.** No source was read cover to cover. Every source that supports a positioning
  sentence or an imported statement was read at `partial` depth from a full-text file, at the
  sections named in § Source records; the rest are `abstract/metadata only`, `review only` or
  `secondary only`, as marked. Full-text count: **0** read in full; **32** read at `partial` depth
  from full text (25 in phase 4, 5 in the analytic-input addendum, 2 in the third-referee addendum:
  Bosch–Lütkebohmert–Raynaud and the Stacks project).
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
  imported fact is held only at secondary depth (Collino, torsion-freeness of H_1). The BLR locator is
  now verified (§1.2, Proposition 8). The Bloch–Kato dimension formula is cited without a locator, in
  the form of Dainobu Proposition 5.2, because Bloch–Kato could not be accessed. The two Hartshorne
  locators, never recorded here, were replaced by verified Stacks project tags (record 42). The
  analytic input of B14 (functional equation, entireness, boundedness in vertical strips, local
  factors at 2, 11, ∞) now has a cited chain, records 16 and 34–41; two links stay below full
  strength: Gelbart–Shahidi is held at metadata depth (boundedness for GL_6 × GL_1 is taken from
  Cogdell's Theorem 9.1, which attributes it to them), and the identity of Godement–Jacquet and
  JPSS local factors for Π × 1 was not checked in a consulted source. Details in § Citation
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
    through Beauville §3 (partial, above). Third referee: Crossref metadata (query
    `query.bibliographic=Collino fundamental group of the Fano surface`) confirms two chapters,
    Part I pp. 209–218 (DOI 10.1007/BFb0093589) and Part II pp. 219–220 (DOI 10.1007/BFb0093590), in
    *Algebraic Threefolds*, LNM; the text was not reached (publisher page). The manuscript cites the
    result through Beauville §3, and the printed entry carries no status note.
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
    Third referee: `partial`, published 1990 edition, image scan of the front matter and Chapter 1
    (`neron1.pdf`, course page of B. Cais), key `10.1007/978-3-642-51438-8`, SHA-256
    `32baed54631829b55af3c9e883db41cbde8820fcd1e75cfaccd75584be7149b6`, fetched 2026-09-11 and present
    in the cache although this audit first recorded it as inaccessible. Read from the page images
    (no OCR): table of contents and §1.2, pp. 12–15 (Definition 1, Propositions 2–4, 6, 8, Criterion
    9). Proposition 8 (p. 15): an abelian scheme over a Dedekind scheme S is a Néron model of its
    generic fibre. Supports the use in Step 1 and Lemma `lem:smoothness`.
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

Analytic-input addendum (ledger B14, B12). Each record names the sections read and how the text
was reached; numbering continues.

34. **Tate**, *Number theoretic background*, Proc. Sympos. Pure Math. 33 part 2 (1979) 3–26 (the
    scan's first page). `partial`: §3.1–3.5 (scan pages 11–14: (3.1.1)–(3.1.3), (3.2.1)–(3.2.6.3),
    (3.3), (3.4.1)–(3.4.8), (3.5.1)–(3.5.5)) and §4.1–4.4 (pages 18–22: (4.1.1)–(4.1.7), (4.2),
    (4.2.1), (4.3), (4.4)). Image scan posted on a course page (UCSD, `Tate_Weil.pdf`); key
    `web:tate-corvallis-ntb`, SHA-256
    `a79bd2822b480cde931069ed3f4ada23067a800883dbb4cae2739a3372601f41`. Read from a local
    tesseract OCR; the passages the paper relies on, (3.2.1), (3.2.4), (3.2.5), (3.2.6.1), (3.4.2)–(3.4.8),
    (4.1.4)–(4.1.6), (4.2), were checked against the page images. Used: (3.2.4) ε(x^{-N}ω_s) = i^N
    over R and (3.2.5) ε(z^{-N}ω_s) = i^N over C for the standard ψ; (3.4.4) ε(V, ψ_a) =
    det V(a)‖a‖^{−dim V} ε(V, ψ); (3.4.7) ε(V, ψ, dx) ε(V*ω_1, ψ(−x), dx') = 1; (3.4.8)
    inductivity in degree 0; (4.1.6) a(V) = a(ρ) + dim V^I − dim V_N^I, ε(V) = ε(ρ) det(−Φ | V^I/
    V_N^I); (4.2) Frobenius conjugation raises tame inertia to the power ‖w‖; (4.3) potential good
    reduction ⟺ N = 0; (4.4) W_C acts on H^{p,q} by z^{−p} z̄^{−q}; (3.5.3)–(3.5.5) Hecke's
    functional equation and entireness (used for B12).
35. **Goldfeld–Jacquet**, *Automorphic representations and L-functions for GL(n)*, in *The Genesis
    of the Langlands Program* (Cambridge University Press, 2021) 215–274, DOI
    10.1017/9781108591218.019 (Crossref). `partial`: contents, §2.2 (Theorem 2.1, local zeta
    integrals), §3 Theorem 3.5 and the paragraph after it, §9 Theorem 9.1 with the first paragraph
    of its proof. Authors' posted version (Columbia, `LanglandsBookChapter.pdf`), not compared with
    the published chapter; key `web:goldfeld-jacquet-glN`, SHA-256
    `e01fa45bea33d5fa23e62bf163c611e106cfb7acb9b0f79a05db9a84e42508bf`. Theorem 9.1: for π in the
    cuspidal spectrum, L(s, π) = ∏_v L(s, π_v) "can be analytically continued as an entire function
    of s bounded at infinity in vertical strips" and satisfies L(1 − s, π̃) = ε(s, π) L(s, π).
36. **Henniart**, *Une caractérisation de la correspondance de Langlands locale pour GL(n)*, Bull.
    Soc. Math. France 130 (2002) 587–602 (first page; DOI 10.24033/bsmf.2431 from Crossref).
    `partial`: résumé, abstract, §1.1–1.4 (Théorème 1.3). Numdam; key `10.24033/bsmf.2431`, SHA-256
    `40c0ed7c7bfb05f1415fd66642d0b1984052f0af7cb5f3061b328216e2d24306`. Théorème 1.3 (proved by
    Harris–Taylor and Henniart, as §1.1 states): maps π_n^0 with π^0(σ^∨) = π^0(σ)^∨ and ε(s,
    π^0(σ) × π^0(σ'), ψ) = ε(s, σ ⊗ σ', ψ); the abstract states L and ε of pairs for the extension
    to all Weil–Deligne representations. The pair factors are those of JPSS or Shahidi (§1.2).
37. **Carayol**, *Sur les représentations l-adiques associées aux formes modulaires de Hilbert*, Ann.
    Sci. ÉNS (4) 19 (1986) 409–468 (Numdam cover page). `partial`: §0.5–0.8 (Théorème (A),
    Corollaire 0.8). Numdam; key `numdam:ASENS_1986_4_19_3_409_0`, SHA-256
    `d4a5fb6b1cd76f944f8948e06df1c7ad5656ae5ee14b9189178ee1e8f2b0dab8`. Théorème (A): the λ-adic
    system restricted to W_p is σ(π_p) for every finite p and λ of residue characteristic ≠ p (in
    the Hecke normalization of §0.5); Corollaire 0.8 applies it to E_f for a rational weight-two
    newform.
38. **Cogdell**, *Lectures on L-functions, Converse Theorems, and Functoriality for GL_n* (posted
    lecture notes; no publication data in the file). `partial`: Lecture 6 (local functional
    equation, conductor f(π), Theorem 6.3 statement), Lecture 8 §§2–4 (archimedean factors defined
    through the Langlands parameter: L(s, π × π') = L(s, τ ⊗ τ'), ε likewise; Theorem 8.2 and the
    remarks after it), Lecture 9 (Definition 9.1, the boundedness discussion, Theorem 9.1, Theorem
    9.3 statement), reference list of Lecture 9. OSU page `fields-www.pdf`; key
    `web:cogdell-fields-lectures`, SHA-256
    `2c5ec050a6db216dcd2104b7fe266ddc03e4db7c7d300239e60d6ee9c40618a7`. Theorem 9.1: for unitary
    cuspidal π on GL_n and π' on GL_m with m < n, L(s, π × π') (product over all places) is entire,
    bounded in vertical strips of finite width, and L(s, π × π') = ε(s, π × π') L(1 − s, π̃ × π̃').
    The text says that for m < n − 1 boundedness rests on Gelbart–Shahidi.
39. **Gelbart–Shahidi**, *Boundedness of automorphic L-functions in vertical strips*, J. Amer. Math.
    Soc. 14 (2001) 79–107 (volume, pages and year from Cogdell's reference list; issue and DOI
    10.1090/S0894-0347-00-00351-9 from Crossref). `abstract/metadata only`: Crossref abstract
    (boundedness for the L-functions in constant terms of Eisenstein series, under an assumption on
    normalized intertwining operators). The AMS page returned HTTP 403. Cited for attribution only.
40. **Breuil–Conrad–Diamond–Taylor**, J. Amer. Math. Soc. 14 (2001) 843–939. `secondary only`,
    through Newton–Thorne II (record 16): the sentence before Corollary B and its reference list.
41. **Newton–Thorne II**, extension of record 16: §1 first paragraph (Sym^n π characterized by
    the Langlands parameter at every place v) and §1 notation (rec_K, rec^T_K, WD(r_{π,ι}|G_v)^{F−ss}
    ≅ rec^T(ι^{−1}π_v) for cuspidal regular algebraic polarizable π, citing Caraiani).

Third-referee addendum (records 42–44).

42. **The Stacks project** (`stacks.math.columbia.edu`, web pages read 2026-12-03; not cached, HTML).
    `partial`: Section 33.45 "Numerical intersections" (Tag 0BEL) at statement level — Lemma 33.45.1
    (Tag 0BEM, Euler characteristic of twists is a numerical polynomial of total degree at most the
    dimension of the support), Definition 33.45.3 (Tag 0BEP, intersection number as the coefficient of
    n_1⋯n_d), Lemma 33.45.8 (Tag 0BEU, reduction to an effective Cartier divisor), Lemma 33.45.12
    (Tag 0BEY, degree on a curve); Lemma 36.32.2 (Tag 0B9T: for f proper of finite presentation and F
    of finite presentation and flat over S, s ↦ χ(X_s, F_s) is locally constant). Statements read
    through a fetch tool's quotation of the pages, not proofs. Replaces the Hartshorne citations
    (V, Exercise 1.1; III, Theorem 9.9), which were never consulted; the four-term formula for the
    intersection number is the second mixed difference of a polynomial of total degree at most two
    (auditor's elementary step, stated in the text).
43. **Peng**, extension of record 10: Theorem A and Remarks 1.1.1–1.1.2 (§1), Proposition 3.2.4 and
    its proof, read in the cached arXiv v1 text. Theorem A: for a modular elliptic curve over
    F⁺ ≠ Q (when r > 1) without CM over F, L(r, Sym^{2r−1} A_F) ≠ 0 implies vanishing of the
    Bloch–Kato Selmer group over F for all but finitely many ℓ. Proposition 3.2.4: Hypothesis 3.2.3
    holds if N ≤ 3 or F⁺ ≠ Q; the case N ≥ 3, F⁺ ≠ Q "will be established in a sequel to [KSZ21]".
    Used for the rewritten `rem:conditional-order`; KMSW, LTXZZ and Yang–Zhu are no longer cited there.
44. **Rudd**, *The Integral Hodge Conjecture in Codimension at Most Four for Products of Elliptic
    Curves*, Zenodo, concept DOI 10.5281/zenodo.24770027, version v0.4.0 (author's own work; data
    supplied by the author). `partial`: the README's main results and the closing remarks
    `rem:cubic-bridge`, `rem:cubic-application` of the monorepo source. Cited for context only in
    `rem:paper-a`, which now describes its main theorem and its conditional remark on cubic threefolds;
    the earlier claim that it proves algebraicity of integral Künneth projectors of an intermediate
    Jacobian does not match its content and was removed. BCDT (record 40): DOI
    10.1090/S0894-0347-01-00370-8 from Crossref (title, volume 14, pages 843–939 agree).

### Order-two proof addendum (C1331)

This addendum records the passages actually consulted in the predecessor
reports. It does not infer full-text coverage from the cache. The claim
ledger records the proofs supplied in the manuscript and separates them
from the imported results. The predecessor survey
`notes/C1331/report--priority-of-integral-basis.org` records its eight
partial reads and their individual access details. It makes no priority
verdict for the exact order-two theorem.

45. **Peng, v1** (extends records 10 and 43), `partial`, cached PDF text
    and arXiv HTML. Read Proposition 2.1.1 and the normalization in
    §3.1, §3.2 and §3.4, including Definition 3.4.4 and Lemma 3.4.6;
    Definitions 3.1.1 and 3.2.5 and Setup 3.4.1; Propositions 3.5.2,
    3.6.3 and Setups 3.7.1–2, Lemma 3.7.6 and Propositions 3.7.7–8;
    Lemma 3.9.1 and Theorem 3.9.2, especially (3.6)–(3.10).
    For the globalization, read Theorems 4.2.1 and 4.3.2–3,
    Proposition 4.3.1, Lemma 5.1.4, Proposition 5.1.5 and the
    construction in Theorem 5.1.8, and Appendix A.1 through
    Lemma A.1.3. The local types, theta lift and period are imported;
    the application checks the additional place, spherical refinement,
    residual contributors and comparison for the fixed residual
    systems. The manuscript uses these passages with its own proofs
    for those systems. Key `arXiv:2509.18615`, SHA-256
    `795c10380efbcf926b6e421ad49dfd02b0af91d744dca9c4b8f8cadabe64c664`.
    See the two-place, spherical-level, localized-cohomology and
    integral-boundary reports in `notes/C1331/`.
46. **Lee**, extension of record 25, `partial`, undated author-page
    text. The localized-cohomology report read the introduction
    (Theorems 1.0.1 and 1.0.4), Theorem 2.0.1 and §2.11 through
    (2.11.3). The manuscript uses the Eichler–Shimura relation, with
    the compact-factor partial Frobenius equal to the identity. The
    stronger semisimplicity theorem has different hypotheses.
    Key `web:siyinglee-semi`, SHA-256
    `5f5a02dd1b512f32639a5b88e576f303e696db0ff15988d2ccfd95fe04956d7a`.
47. **Kaletha–Mínguez–Shin–White**, extension of record 26, `partial`,
    cached arXiv v3. Theorem 1.6.1(1), (5), the global character
    definition, Theorem 1.7.1 and its caveat, and Remark 1.7.2.
    The nonarchimedean packet bijection is used for a bounded
    relevant parameter on a fixed pure inner form. The global
    multiplicity calculation uses generic parameters and pure inner
    twists, within the scope stated in the preprint. Key
    `arXiv:1409.3731`, SHA-256
    `a8458c8eb2147e96514c9fa04be42c1af52f7fd043c8e50f6187ccaee6ad1fbc`.
48. **Chen–Zou**, `partial`, cached arXiv v3 (21 October 2024).
    Introduction, Theorem 2.6 and Remark 2.7, and Corollary 7.6,
    for the spectrum theorem in relative rank zero. The C1331
    localized-cohomology read did not audit the trace-formula proof.
    Key `arXiv:2103.07956`, SHA-256
    `e7499385e839dd17d3d60fa9cc16e3db0898c078e8fdb74ba1cb6865e5ac7fe5`.
49. **Atobe**, `partial`, accessible author PDF, arXiv:1610.07794,
    Theorem A.4 for the real discrete-series sign formula. The one
    versus six count and its combination with the finite packet
    swap are the manuscript's argument; see the C1331 congruent-packet
    report.
50. **Patrikis–Taylor**, `partial`, cached arXiv preprint,
    introduction and Theorem D, for a positive-density set of
    irreducible companion realizations. Key `arXiv:1307.1640`,
    SHA-256
    `518b7b1c5dd353eceb645066d9749f25aa638536537ea776d94876501ead1f0a`.
    **Varma**, `partial`, published online version at
    [DOI 10.1017/fms.2024.7](https://doi.org/10.1017/fms.2024.7),
    abstract and Theorem 1. The Weil–Deligne comparison up to
    semisimplification is used at the prescribed ramified place,
    away from the coefficient prime. This suffices for the finite
    inertia spectrum. See the C1331 congruent-packet report.
51. **Yang–Zhu**, extends record 27, `partial`, arXiv v2. The
    fixed-Hecke and even-extraction report consulted Example 1.3,
    Conjecture 1.4 and Theorem 1.5 (Theorem 4.61). The genericity
    criterion at a split place gives concentration on the proper
    generic fibre. Key `arXiv:2505.04329`, SHA-256
    `16020a25c17633ba2b8e880b9c8bd8d7fffe090755a5095d585fcdabf023e5ea`.
52. **Liu–Tian–Xiao–Zhang–Zhu, reciprocity paper**, `partial`,
    cached arXiv:1912.11942v3 PDF text, with theorem locators in that
    version. Consulted §3.2 and Proposition 3.2.11 for the rank-one
    orientation; Definitions 2.1.1–2 and 2.4.2 and Lemmas 2.1.3–5,
    2.2.3, 2.2.7 and 2.4.3 for the local conventions; Lemmas 5.6.2,
    5.9.3, 5.11.2–3 and 7.2.5, Theorem 5.11.5 and Construction 5.11.7
    for the strata, product model and potential functional; §6.4,
    Proposition 6.4.1 and Lemma 6.4.2 for the rank comparison;
    Proposition 7.2.7 with footnote 29, Theorem 7.2.8 and Corollary
    7.2.9 for specialization and evaluation; Lemma 8.1.7,
    Propositions B.4.3 and D.2.3, Definition D.2.1 and Lemma D.2.2
    for integral transport and transfer. The C1331 reports on the
    integral boundary, nearby cycles, product filtration, potential
    functional and moving even comparison record the selected proofs
    consulted. The complete geometric proof of Theorem 7.2.8 and the
    full patching proof were not audited. Key `arXiv:1912.11942`,
    SHA-256
    `84dc7c8369298314bd4e7ece5a45e5e096f39bd376f08c4c489950873c46fe86`.
53. **Liu–Tian–Xiao–Zhang–Zhu, deformation paper**, `partial`,
    cached arXiv:2108.06998v1 PDF text. Assumption 3.2.1, Definitions
    3.2.4–5, 3.5.1, 3.6.1, Proposition 3.5.2, Theorem 3.6.3,
    Remark 3.6.4, and the inequalities in the proof of Proposition
    4.1.1 (rigidity). The moving-even report checks the actual
    fixed and varying levels against D0–D4. Key `arXiv:2108.06998`,
    SHA-256
    `fce1c9ae227dc1fcbc2fa712ae0034f7454b77595f63b927a7bdc7237f81292a`.
54. **Liu**, `partial`, arXiv:1511.08268v2 HTML, Definition 2.15
    and Theorems 2.16 and 2.18 (arithmetic potential map and
    specialization). Primary reading in the C1331 nearby-cycle and
    filtered-product reports supersedes the secondary reading through
    LTXZZ Proposition 7.2.7 in the earlier integral-boundary report.
    The shared cache lookup returned absent. That earlier argument checked
    the three local conditions on its actual localized product.
55. **Nekovář–Nizioł**, `partial`, published PDF from Algebra &
    Number Theory, the regulator map and diagram immediately before
    Theorem 5.9 and Remark 5.10. The C1331 fixed-Hecke report cites
    this for the de Rham rational Abel–Jacobi extension. Integral
    Fontaine–Laffaille reduction and coefficient pushout use LTXZZ
    as in record 52. For **Bloch–Kato**, record 28 remains the access
    record for the earlier dimension formula. The C1331 proof uses
    Corollary 3.8.4 for the difference between the de Rham and
    finite conditions, with the dual crystalline fixed space zero. The C1331 reports give the formula and its application
    without recording a primary read of the original chapter.
56. **Jacquet–Piatetski-Shapiro–Shalika**, `partial`, §§5.1–5.2,
    printed pp. 420–421 of the
    [author-hosted scan](https://www.math.columbia.edu/~hj/Rankin%20Selberg%20convolutions.pdf).
    Inherited from the primary read recorded in
    `notes/C1331/report--order-two-proof-and-dependencies.org` at
    `c0766d8ca`. The two passages identify the rank-one
    Rankin–Selberg and matrix-coefficient fractional ideals with
    the standard shift, including at ramified places. The manuscript
    uses this identity with Goldfeld–Jacquet Theorem 9.1 (record 35)
    for boundedness in strips.

## 14 December 2026 · B18 and B19

Directed source checks for the in-place conditional proof. Each
entry is **partial**. No priority search or change to a priority
claim. The deductions involving the determinant, frame, integral
lift, denominator and ordinary quotient are the manuscript's own.
The records under `notes/C1554/` include the comparison arguments
and limits of the source checks.

- **Milne**, *Introduction to Shimura varieties*, Clay volume 4,
  (51)–(54), (56), 12.2, 12.4(b), 13.6–8. Geometric Artin
  convention and functoriality. See `split-orientation.org`,
  [Clay PDF](https://www.claymath.org/library/proceedings/cmip04.pdf),
  SHA-256 `88ba9a23fa62e2f62f14af7a5a2a8ffb062be29fc4590bf39c60c173add0a8a7`.
- **Chen–Zou**, local §2.2, Theorem 2.5.1, arXiv:2008.01771v2,
  SHA-256 `540624007ac68bd7bbd036bc01ed36c41b25408749d69d02867cad96cbd98274`.
  Compare global (2.3) and §3.4 as recorded in
  `notes/C1564/contact.org`, including the version-specific wording
  and hashes. Use the component group of the indicated sign.
  **Ramakrishnan**, arXiv:1806.08429v1, pp. 1–2, Theorem A,
  SHA-256 `0f060fb77aefe19622c07dad86e4bf73f17b1906b8463357e4b441caca50c9d1`.
  See `packet-forcing.org` for the argument from split places
  and the distinction between the two definite types.
- **Liu–Tian–Xiao–Zhang–Zhu**, record 52, v3. In addition
  see `fermat-lift.org`, `packet-forcing.org` and
  `translated-row.org` for §§3.1, 3.5, 4.4, 5.2–5.4, 5.6,
  5.8–5.11 and C.2 at the specific locators recorded there.
  The ordinary intersection calculation only uses the stated
  geometry. The exact Frobenius eigenvalues use descent in the
  returned frame. Record 53, v1, Notation 2.3.1 and Proposition
  2.3.3(2b,c) supply the crystalline and trace conditions.
- **Newton–Thorne**, arXiv:1912.11265v2, introduction, §1,
  Definition 2.27 and Theorem 5.2, SHA-256
  `8a495edca1791edcbdf94783e799616b837d6f88c77847f3ab93f8bf541d53c5`.
  **Breuil**, Bull. Soc. Math. France 127 (1999), pp. 461, 465,
  §2 and Proposition 6, DOI 10.24033/bsmf.2357, SHA-256
  `ccc0c9fd501377f07217ff149ff3bddda817c9df6f76f825c5ec48c01f67cfdd`.
  See `fixed-inputs.org` and `uniform-traces.org` for the
  adjoint and the limit of crystalline lattice quotients.
- **Nekovář–Nizioł**, arXiv:1309.7620v5, §2 definition of
  variety and Theorem 4.3, third comparison on PDF p. 44,
  SHA-256 `97f319e286aa4cf5be1b9c8d100efd1ac779e985d91d8cd6b70e2a3d0870ebd0`.
  See `open-complement.org` for the smooth open. Use record 52
  §2.2, Definitions 2.2.4–5, Lemmas 2.2.6–7 for the integral
  condition and final pushout, as in `edge-to-reciprocity.org`.

## Citation verification

The table records citation checks on the v1 draft and its third-referee
revision. The order-two proof uses the updated checks in records 45–56.

| Manuscript use                                         | Locator before → after                     | Finding                                                                                                                                                                                 |
|--------------------------------------------------------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fano scheme smooth, dim 2, geom. connected (§2.1)      | none → (1.4), (1.12), (1.16)(i)            | supports, over any field                                                                                                                                                                |
| Fano scheme smooth projective over O_v (Step 1)        | none → (4.2)                               | supports by base change of the universal family Z/H (auditor's inference)                                                                                                               |
| H^1(S) ≅ W ⊗ U (eq. W-isotypic)                        | Prop 5.7 → proof of Prop 5.7 and Rem 5.8   | Prop 5.7 does not state it; the text's own argument proves it; Hartlieb cited for comparison only                                                                                       |
| pencil = Hartlieb's family                             | Prop 5.7, Rem 5.8 (kept)                   | supports: M_{H1}, A_5 acting by χ5, two invariant cubics, J ~ E^5                                                                                                                       |
| continuous cycle class; Hochschild–Serre               | none → (3.23); (3.4)                       | supports                                                                                                                                                                                |
| Néron mapping property                                 | §1.2 → §1.2, Proposition 8                 | supports (record 29, third referee)                                                                                                                                                     |
| class θ^3/3! of S in J                                 | Roulleau → Clemens–Griffiths Prop 13.1     | CG 13.1 is the primary statement over C; Roulleau §2 restates it in char ≠ 2 citing Beauville (LNM 947)                                                                                 |
| H_1(S, Z) torsion-free                                 | Beauville Cor 3 → Collino via Beauville §3 | **mismatch fixed**: Beauville Cor 3 is about D/(D,G); torsion-freeness is Collino's, quoted in its proof                                                                                |
| ∧²H^1 → H^2 has index two                              | Prop 2, Cor 3 → Prop 2 and Remark 4        | supports (Remark 4 gives 0 → ∧²H^1 → H^2 → Z/2 → 0)                                                                                                                                     |
| specialization of AJ classes (Step 7)                  | none → BST Prop 3.1                        | supports for torsion-free H^{2r−1}, ℓ ≠ p; closes ledger B4 gap                                                                                                                         |
| H^1_f dimension formula (Prop local-conditions (2))    | none (kept)                                | UNVERIFIED locator; formula confirmed at secondary depth (Dainobu Prop 5.2)                                                                                                             |
| AJ classes at good reduction lie in H^1_f              | Thm 3.2 (kept)                             | supports                                                                                                                                                                                |
| trapezoidal error with (M_2 + M_4)                     | none → Thm 5.1 and its proof               | Thm 5.1 states 2M with M a bound on all lines of the strip; the split bound is read off the residue proof                                                                               |
| cuspidality of Sym^5                                   | none → Thm A and Cor B                     | supports; the DOI is paper II, needed because paper I excludes supercuspidal local factors                                                                                              |
| entire, Φ(−z) = Φ(z), bounded in strips                | Newton–Thorne → `lem:sym5-analytic` chain  | **closed with two weak links**: BCDT via NT II; Carayol (A), Cor 0.8; NT II Thm A and §1; Henniart 1.3; Cogdell L8 §3, Thm 9.1; GS metadata only; GJ↔JPSS factor identity not consulted |
| conductor 2^12·11^5, sign +1, gamma factor             | PARI → `lem:sym5-local` with Tate          | supports: (3.2.4), (3.2.5), (3.4.4), (3.4.7), (3.4.8), (4.1.6), (4.2), (4.3), (4.4) as used                                                                                             |
| Hecke L-function entire with functional equation (B12) | none → Tate (3.5.3)–(3.5.5)                | supports (abelian case, Hecke)                                                                                                                                                          |
| Peng Thm A, Prop 3.2.4, Hyp 3.2.3, Thm 5.1.8; Lee      | rewritten remark (third referee)           | Thm A and Prop 3.2.4 read (record 43); remark states a strategy only; KMSW, LTXZZ, Yang–Zhu dropped there                                                                               |
| intersection number via χ; χ constant in family        | Hartshorne V Ex 1.1, III 9.9 → Stacks      | supports: Tags 0BEM, 0BEP, 0BEU, 0BEY, 0B9T (record 42); Hartshorne never consulted, removed                                                                                            |
| companion paper (rem:paper-a)                          | repository path → Zenodo v0.4.0            | **mismatch fixed**: remark now states the companion's actual results (record 44); context only                                                                                          |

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

**Access limits recorded in the earlier audit** (see record 56 for the later JPSS read):

- MathSciNet: NOT COVERED (institutional authentication). Google Scholar: NOT COVERED.
- Bloch–Kato (1990), Schaefer–Stoll: publisher pages returned HTML. (Bosch–Lütkebohmert–Raynaud was
  reached through the cache in the third-referee addendum, record 29.) Collino LNM 947: Crossref
  metadata only; text not reached.
- Analytic-input addendum: AMS pages (Proc. Sympos. Pure Math. 33, JAMS) returned HTTP 403, so
  Tate and Goldfeld–Jacquet were read from posted copies and Gelbart–Shahidi only through Crossref
  and Cogdell. Not reachable or not sought: Harris–Taylor (book, no free copy found; held through
  Henniart §1.1), Godement–Jacquet LNM 260, JPSS (Amer. J. Math. 1983; the identity of their
  factors for Π × 1 with Godement–Jacquet's was then the open link in B14),
  Rohrlich's Weil–Deligne survey (the local computations use Tate only).
  Record 56 supplies the later primary read of the relevant JPSS passages.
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

Third-referee addendum. The manuscript sentence quoting N1 and N2 changed from the dated search
qualifier to "To our knowledge, ..." (MathSciNet still NOT COVERED, so the qualifier stays).

| Surface                                             | State after the third-referee revision                        |
|-----------------------------------------------------|---------------------------------------------------------------|
| `claim-proof-novelty-ledger.md` N1, N2              | permissible sentences updated to the new wording              |
| manuscript introduction, Related work               | updated (quotes N1 and N2)                                    |
| `README.md` (this paper)                            | no novelty sentence; not edited                               |
| `papers/summary/ABSTRACTS.md` (Paper B entry)       | **stale**: quotes the old dated sentence; not an allowed path |
| `notes/cubic-threefolds/findings.org`               | not inspected, not edited                                     |


## December 4 revision. Discrete local conditions and the normalized leading coefficient

This is a source check for B21 and the fixed coefficient prime in B18–B19. No new priority search or novelty assertion enters the revision. Full-text reads added in this round: zero. The following were consulted in part in the published editions, from the cached PDFs.

| Source | Passages and use | DOI and SHA-256 |
|---|---|---|
| Bloch and Kato, *L-functions and Tamagawa numbers of motives* | Theorem 4.1(iii), §§5.5–5.15 and pp. 382–383. Integral exponential and the positive-rank, weight −1 formula with the height pairing. | `10.1007/978-0-8176-4574-8_9`, `ec89c6436c7e16580791eddd562c8c04a12442d8a8484f8ac75c5ea8dc04f5e5` |
| Dummigan and Watkins, *Critical values of symmetric power L-functions* | §§2–4, pp. 133–142. Image condition for the discrete quotient, period and local measures. On p. 140 the displayed definition immediately before Lemma 3.4 gives order one on three interchanged monomial pairs. The reversal concerns the symmetric fifth at this twist. The authors' central-value formula assumes analytic rank zero. | `10.4310/PAMQ.2009.v5.n1.a4`, `21b3629bafcf1b9814a94126ef563254c7dc9bf3bb07de106f792c07927f490c` |
| Künnemann, *Height pairings for algebraic cycles on abelian varieties* | §§1.2–1.4 and Corollary 1.7. Height and its normalization under finite extension. | `10.1016/S0012-9593(01)01068-0`, `0b03cc6d1896d4f530978c16e0577b31ac6be3e94e33827713fd63e6436c2f55` |
| Burns and Flach, *Tamagawa numbers for motives with (non-commutative) coefficients* | §§3.2, 3.4 and 4.3. Height trivialization and the integral determinant-line formulation of the conjecture. | `10.4171/dm/113`, `d9caa72585d3ae77f34fd1798289345ca2d7a0f4284933c1c0945cb0f0994e5b` |

Peng (arXiv:2509.18615v1, partial, cached PDF and author’s arXiv HTML, SHA-256 `795c10380efbcf926b6e421ad49dfd02b0af91d744dca9c4b8f8cadabe64c664`), Lemma 2.3.4, Definitions 3.2.5, 3.6.1 and 5.1.6, Hypothesis 3.2.3, Proposition 3.2.4, Lemma 5.1.7 and Theorem 5.1.8. The cofinite statement and the theorem at an admissible place have distinct quantifiers. Paper B supplies its own inert witness at 13 and its own localized packet and integral arguments. The residual scalar alternative in (Λ4-1) concerns the image modulo 29. The square convention for the inert witness is that of Liu–Tian–Xiao–Zhang–Zhu, *On the Beilinson–Bloch–Kato conjecture for Rankin–Selberg motives*, Notation 2.6.2 (partial, see record 52 for archived source details).

**Second presentation revision (December 2026, targeted source reads).**
Peng, v1, Proposition 5.1.5 and the archimedean choices in the proof of
Theorem 5.1.8 prescribe finite compact-induction and real lowest-weight
data. The extra condition at the split prime 29 is hyperspecial invariance.
LTXZZ, v3, §6.4, Proposition 6.4.1 and Lemma 6.4.2 supply the integral
comparison and its characteristic-zero rank count; Lemmas 7.2.5 and
8.1.7 identify the product bidegrees and the two odd levels. Source
versions and PDF hashes are in the existing records. Dospinescu,
Paškūnas and Schraen, §5, equations (35)–(36) and the paragraphs between
them, identify the common cocharacter at a fixed embedding for a
group-valued Hodge–Tate representation. The manuscript inverts their
grading to give the cyclotomic character weight −1. This is a partial
read of the published text. [Infinitesimal characters in arithmetic families](https://doi.org/10.1007/s00029-025-01045-6).

### Fixed-place comparison, 16 December 2026

Partial reads of Peng, arXiv:2509.18615v1, Theorems A and B,
Definition 5.1.6 and Lemma 5.1.7, and Corato-Zanarella,
arXiv:2602.09831v1, Theorem 1.1.2 and conditions (L5)–(L6) before
Remark 7.2.2. Both fixed-place formulations require admissibility.
The conditions include rigidity and cohomological genericity. The
cofinite qualification in Peng's elliptic application leaves open
any specified prime. The comparison concerns the inputs needed at 29.
No claim of priority follows from these readings.
