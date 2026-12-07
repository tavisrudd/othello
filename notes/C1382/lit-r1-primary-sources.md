# C1382 literature pass 1: primary sources behind the sym5-griffiths-density citations

Date: 6 December 2026. Scope: the citation checks listed in the C1382 dispatch (Collino; the
thirteen rational CM j-invariants; Clemens–Griffiths 11.19, 12.37, 13.1 and Beauville §3
Proposition 2; the works previously recorded as zbMATH-review-only; SGA 4 Exposé XVIII).
Manuscript: `papers/sym5-griffiths-density/sym5_griffiths_density.tex`; prior record:
`papers/sym5-griffiths-density/literature-audit.md`. Conventions:
`notes/literature-audit-conventions.md`. No manuscript or audit file was edited.

## Opening summary

Sources named in this record, by read depth in this pass:

- **full text: 1** (the LMFDB knowl on complex multiplication, a short web page).
- **partial: 7** (Collino arXiv:1211.2621v2; Beauville PROMS 71; Clemens–Griffiths; Fakhruddin
  1996; Zelinsky 1991; Voisin 2000; SGA 4 Exposé XVIII).
- **review only: 6**, carried forward from `literature-audit.md` and not re-read in this pass,
  because the full text was not reached (Ceresa 1983; Bardelli 1989; Collino–Pirola 1995;
  Schoen 1986; Schoen 1993; Beilinson 1987).
- **secondary only: 2** (Nori 1989, through Voisin §1 and Fakhruddin §1; Silverman, *Advanced
  Topics*, unchanged from the prior record).
- **abstract/metadata only: 1** (Collino, LNM 947, Parts I and II: zbMATH Open and Crossref
  records; zbMATH holds no review for either part).

Not covered in this pass (could not access, licenses nothing): Collino LNM 947 original;
Silverman *Advanced Topics* Appendix A; Nori 1989; Ceresa 1983; Bardelli 1989; Collino–Pirola
1995; Schoen 1986; Schoen 1993; Beilinson 1987. Routes tried are listed per item.

Headline findings:

1. Collino's original is not reachable (Springer bot wall; no zbMATH review; no open scan
   located). Collino's own later preprint arXiv:1211.2621v2 §4.1 restates "H1(F, Z) = H1(A, Z) ≃
   Z^10" for the smooth cubic threefold, citing Clemens–Griffiths Corollary 9.5; that corollary,
   as printed, states only `H^1(S) ≈ Z^10` in integral cohomology, which does not by itself give
   torsion-freeness of `H_1` (auditor's inference). The manuscript's present wording ("cited
   without a pinpoint checked against the original ... in the form recalled in Beauville §3") stays
   accurate.
2. The thirteen rational CM j-invariants are stated at an openly reachable reviewed source (LMFDB);
   the manuscript's claim (vii) that none is congruent to 12, 15 or 21 modulo 23 checks out against
   that list. Silverman's Appendix A itself was not reached.
3. Clemens–Griffiths Theorem 11.19 (p. 334), Theorem 12.37 (p. 346), Proposition 13.1 (p. 347) and
   Beauville Proposition 2 (p. 44) and the Collino sentence (p. 45) re-confirmed in the cached
   copies.
4. **Mismatch, Zelinsky 1991:** over a number field his result is conditional on the Purity
   Conjecture for étale cohomology (Theorem 2, p. 317; introduction p. 315); it is unconditional
   only over function fields. The manuscript's sentence ("Zelinsky gave abelian threefolds over
   global fields with a Griffiths class of infinite order detected through reduction at a prime")
   omits the condition.
5. **Precision, Voisin 2000:** Theorem 4 (p. 153) needs `h^1(T_X) ≠ 0` (the general deformation of
   a non-rigid Calabi–Yau threefold). The manuscript's "general Calabi–Yau threefolds" matches the
   title; "non-rigid" would match the theorem.
6. Fakhruddin 1996 is now read in part and supports the manuscript sentence; Theorem 1.2 (p. 102)
   is a citable pinpoint (Griffiths groups of codimension 3 and 4 of the generic abelian
   fivefold have infinite rank).
7. SGA 4 XVIII Théorème 2.9 with (Var 2) and Théorème 3.2.5 located. The cache holds no copy of
   SGA 4 Exposé XII or XVI.

## Item 1. Collino, *The fundamental group of the Fano surface I, II*

Bib key `Collino`: LNM 947 (1982), pp. 209–220. Consulted records split this as two chapters:
Crossref `10.1007/bfb0093589` (Part I, pp. 209–218) and `10.1007/bfb0093590` (Part II,
pp. 219–220); zbMATH Open Zbl 0492.14031 (Part I, "Lect. Notes Math. 947, 209-218 (1982)") and
Zbl 0492.14032 (Part II, "219-220"). The bib's 209–220 is the union; consistent.

Routes tried for the original:

| Route                                         | Result                                                     |
|-----------------------------------------------|------------------------------------------------------------|
| Springer PDF `link.springer.com/content/pdf/` | HTML "Client Challenge" JavaScript wall, not a PDF         |
| Springer chapter page (WebFetch)              | 303 redirect to `idp.springer.com/authorize`; not followed |
| zbMATH Open API, records 0492.14031/14032     | `editorial_contributions: []`: no review text exists       |
| zbMATH web page                               | 403 / JavaScript wall                                      |
| Web search for an open scan                   | none found (search summary: IRIS Torino record, no files) |

Read depth of the original: `abstract/metadata only` (zbMATH API records: title, source, MSC
14J30, 14F35, 14K30, 14H40; keywords "Fano surface", "cubic threefold", "intermediate Jacobian",
"fundamental group", "hyperelliptic curve"). **Could not access**; the statement number and page
for torsion-freeness are not determined. No review-only fallback exists, since zbMATH has no review.

Secondary sources reached:

- **Beauville, PROMS 71 (2014), author copy** (`BeauvillePi1`). `partial`, §3. Cache
  `web:beauville-Pi1`, SHA-256
  `1b1d714c712fc917495fd3ceb568c53c065ccc78936a08d5b1a08f4765c6cbf4`. p. 45: "Indeed H1 .F; Z/ is
  torsion free [3], hence the result follows from Corollary 2." [3] = "A. Collino, The fundamental
  group of the Fano surface I, II, in Algebraic Threefolds (Varenna, 1981). Lecture Notes in
  Mathematics, vol. 947 (Springer, Berlin/New York, 1982), pp. 209–220". Setting: F the Fano
  surface of lines of a smooth cubic threefold V (§3 opening). Beauville cites [3] without a
  statement number.
- **Collino, *Remarks on the topology of the Fano surface*, arXiv:1211.2621v2 (19 Apr 2014)**,
  new in this pass. `partial`: abstract, §1 opening, §4 opening and §4.1 (p. 10), references.
  Cache `arXiv:1211.2621`, SHA-256
  `590556dafd64ea8029403987294ac28cf27c38f52cdb551365dec73baacef450`. Preprint version; no
  published version consulted. §4.1, p. 10: "We have H1 (F, Z) = H1 (A, Z) ≃ Z10 , [3] Corollary
  9.5." with [3] = Clemens–Griffiths; then "One has, see [7], (4.2) H2 (A, Z)/H2 (F, Z)) ≃ Z/2Z"
  with [7] = the LNM 947 paper, listed there as "209–218, 219–220". Hypotheses: X a smooth cubic
  threefold, F = F(X) its Fano surface (p. 1: "If X is smooth then F (X) is a non singular
  surface"; p. 8: "X being the smooth cubic 3-fold"). Remark 4.1 adds that the LNM 947 paper used
  without proof a fact on hyperelliptic symmetric squares, proved later in Collino's [9].
- **Clemens–Griffiths Corollary 9.5** (cache `10.2307/1970801`, SHA-256 below), checked against
  the page image of p. 321: "COROLLARY 9.5. H¹(S) ≈ Z¹⁰, H¹(S₀) ≈ Z⁹", with p. 320: "In the
  remainder of the chapter let Hq( ) denote q-th integral cohomology". **Auditor's inference:**
  `H^1(S, Z)` is torsion-free for every space, and torsion in `H_1(S, Z)` would appear in
  `H^2(S, Z)`, so Corollary 9.5 as printed does not by itself prove that `H_1(F, Z)` is
  torsion-free. Collino's 2014 citation of it for "H1(F, Z) = H1(A, Z) ≃ Z^10" therefore does not
  replace the LNM 947 citation. Lemmas 9.3–9.4 (exact "for all q") may yield more, but Clemens and
  Griffiths do not state an `H^2` or `H_1` torsion result there; not pursued.

Status: **not reached at source.** Manuscript use matches the secondary chain (smooth cubic
threefold over C; `H_1(F, Z)` torsion-free). The manuscript's trust paragraph is
accurate as written. Optional strengthening: add arXiv:1211.2621 §4.1 as a second secondary
statement by Collino himself.

## Item 2. The thirteen rational CM j-invariants (`SilvermanAdvanced`, Appendix A)

- **Silverman, *Advanced Topics*, Appendix A:** not reached. No open copy was sought beyond the
  observation that it is a Springer GTM volume (Springer hosts are bot-walled, as in Item 1).
  Depth unchanged: `secondary only`, through the Selmer-family paper's CM lemma.
- **LMFDB knowl `ec.complex_multiplication`**, https://www.lmfdb.org/knowledge/show/ec.complex_multiplication,
  fetched 6 December 2026 with curl; `full text` (the whole knowl). HTML snapshot (not cacheable in
  the PDF-only literature cache) at
  /tmp/claude-1000/s/870373334841/scratchpad/lit/lmfdb/cm-knowl.html, 63752 bytes, SHA-256
  `61cc88a1cba6479d02c3b9ae8c4962bb0a3f7da8b5adc4ee7f55141921dfe3a4` (scratchpad, not durable).
  Page metadata: "Review status: reviewed. Last edited by Bjorn Poonen on 2022-03-26"; authors
  listed Mocanu, Cremona, Poonen, Sutherland, Voight, Jones, Sijsling. Verbatim: "There are
  precisely 13 CM $j$-invariants in $\Q$ (all integers), associated to the 13 imaginary quadratic
  orders of class number $1$".

The list as the source gives it (from the raw HTML, not a summary):

| j                   | CM discriminant | j mod 23 |
|---------------------|-----------------|----------|
| -12288000           | -27             | 3        |
| 54000               | -12             | 19       |
| 0                   | -3              | 0        |
| 287496              | -16             | 19       |
| 1728                | -4              | 3        |
| 16581375            | -28             | 8        |
| -3375               | -7              | 6        |
| 8000                | -8              | 19       |
| -32768              | -11             | 7        |
| -884736             | -19             | 5        |
| -884736000          | -43             | 9        |
| -147197952000       | -67             | 11       |
| -262537412640768000 | -163            | 0        |

The residue column is the auditor's computation (`python3 -I`, Python integer `%`). None is 12, 15
or 21, so the manuscript's certificate claim (vii) (the replay-program description) holds against this list.

Status: **list verified at an openly reachable reviewed source; Silverman Appendix A pinpoint not
verified.** Option for the manuscript: cite the LMFDB knowl alongside or instead of Silverman, or
keep Silverman and leave the trust-paragraph caveat.

## Item 3. Clemens–Griffiths and Beauville re-confirmation

Clemens–Griffiths, Ann. of Math. 95 (1972) 281–356: cache `10.2307/1970801`, SHA-256
`6cfe96ecb81179ce2756cb114414d3db1eab46274665c96c582d7f42c7a60a60` (JSTOR-stamped scan with
text layer, 77 PDF pages, PDF page 2 = p. 281; printed page numbers read from the text layer
headers). Beauville: cache `web:beauville-Pi1`, SHA-256 above; PDF pages 1–5 = pp. 41–45.

All five are **VERIFIED** at the cached source:

1. CG Theorem 11.19, p. 334: "THEOREM 11.19. φ: Alb(S) → J(V) is an isomorphism." (text layer:
   "THEOREM11.19. q': Alb(S) ... J(V) is an isomorphism.")
2. CG Theorem 12.37, p. 346: "THEOREM 12.37. For proper choice of isomorphism (12.2), the
   following diagram is commutative:" (text layer; the diagram itself is garbled in the layer and
   was not re-checked against the page image in this pass).
3. CG Proposition 13.1, p. 347, checked against the page image: "PROPOSITION 13.1. (φ∘α_s)_*({S})
   has as its Poincaré dual on J(V) the class (Ω_V³/3!)", with Ω_V "the polarizing class of the
   principally polarized abelian variety J(V)" (§13 opening, same page).
4. Beauville §3 Proposition 2, p. 44: "The maps a* : H²(A, Z) → H²(F, Z) and a_* : H₂(F, Z) →
   H₂(A, Z) are injective and their images have index 2." (text layer, glyphs normalized).
5. Beauville, proof of Corollary 3, p. 45: "Indeed H1(F, Z) is torsion free [3]".

These agree with the prior record's VERIFIED rows; no change.

## Item 4. Works previously recorded as zbMATH review only

| Work                      | Route tried (one each)                   | Outcome                          | Depth now             |
|---------------------------|------------------------------------------|----------------------------------|-----------------------|
| Ceresa 1983, Ann. Math.   | JSTOR `stable/pdf/2007078.pdf`           | HTML, no PDF (paywall)           | review only (carried) |
| Bardelli 1989, LNM 1399   | Springer PDF `10.1007/BFb0095965`        | HTML JavaScript wall             | review only (carried) |
| Fakhruddin 1996, Compos.  | Numdam `CM_1996__100_1_101_0`            | PDF reached                      | partial               |
| Collino–Pirola 1995, Duke | Project Euclid PDF URL                   | Incapsula "Request unsuccessful" | review only (carried) |
| Voisin 2000, Duke         | author page, `griffithsgroup.pdf`        | PDF reached (published typeset)  | partial               |
| Schoen 1986, Duke         | Project Euclid PDF URL                   | HTML, no PDF                     | review only (carried) |
| Schoen 1993, TAMS         | ams.org journal PDF and landing page     | 403 (curl and WebFetch)          | review only (carried) |
| Beilinson 1987, Contemp.  | ams.org `books/conm/067/`                | 403                              | review only (carried) |
| Nori 1989, Proc. Indian   | ias.ac.in fulltext `pmsc/099/03/0191`    | 403 (curl and WebFetch)          | secondary only        |
| Zelinsky 1991, Compos.    | Numdam `CM_1991__78_3_315_0`             | PDF reached                      | partial               |

Voisin's author page: `https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/griffithsgroup.pdf`.
Nori's Springer DOI per Crossref is `10.1007/bf02864390`; Springer hosts are bot-walled (Item 1).

Details for the reached texts:

- **Fakhruddin, *Algebraic cycles on generic abelian varieties*, Compositio Math. 100 (1996)
  101–119** (Numdam header). `partial`: abstract, §1 (pp. 101–103), §2.2 opening (p. 104), §4.4
  statement of Theorem 4.4 and the end of its proof (pp. 115–116). Cache
  `numdam:CM_1996__100_1_101_0`, SHA-256
  `0c0d3b9efbee7002cb641a59a8e4d708bacbc8a20fdb491ccd97d747007b96ff`. Abstract: "We formulate a
  conjecture about the Chow groups of generic Abelian varieties and prove it in a few cases."
  Theorem 1.2, p. 102: "The Griffiths groups of codimensions 3 and 4 of the generic abelian
  variety of dimension 5 are of infinite rank." Theorem 1.3 (generic Prym varieties of dimension
  g ≥ 5, codimension 3 ≤ i ≤ g−1: non-torsion), Theorem 1.4 (Ceresa's theorem for generic curves
  of genus g ≥ 3 in every positive characteristic). The infinite-rank step uses "an argument due
  to Nori" (p. 116). Manuscript sentence (Fakhruddin "studied cycles, and Griffiths groups in
  particular, on generic abelian varieties of higher dimension"): **supported**; Theorem 1.2 is an
  available pinpoint.
- **Zelinsky, *Some abelian threefolds with nontrivial Griffiths group*, Compositio Math. 78 (1991)
  315–355** (Numdam header). `partial`: §0 introduction and statements of Theorems 1–2,
  pp. 315–317. Cache `numdam:CM_1991__78_3_315_0`, SHA-256
  `052324c0aa9cfd908f0b81d04e97297bd0a240dde8f560647c9e184fba968594`. p. 315: "Let E1, E2 and E3
  be elliptic curves defined over a global field K. ... I give an easily computible sufficient
  condition for C − iC to have infinite order modulo algebraic equivalence. ... If K is a number
  field, however, the result hinges on the Purity Conjecture for étale cohomology." Theorem 2,
  p. 317: "Assume that the Purity Conjecture for étale cohomology holds for a regular model, X, of
  E1 × E2 × E3 over Rp. ... Then C − iC has infinite order modulo algebraic equivalence." Setting:
  E2, E3 with multiplicative reduction at a prime p, E1 good there (p. 316); Frobenius conditions
  at auxiliary good primes q, r. Purity is known in the function-field case (p. 316). **Mismatch:**
  the manuscript ("Related work." paragraph) omits that the number-field case is conditional on Purity.
  Suggested wording: "Zelinsky gave abelian threefolds over global function fields, and, assuming
  the purity conjecture for étale cohomology, over number fields, with a Griffiths class of
  infinite order detected through reduction at a prime". Whether "infinite order" is over K or
  over its algebraic closure was not determined in the pages read.
- **Voisin, *The Griffiths group of a general Calabi–Yau threefold is not finitely generated*,
  Duke Math. J. 102 (2000), no. 1** (journal header in the author-hosted file; Crossref
  `10.1215/s0012-7094-00-10216-5`, pp. 151–186). `partial`: §1, pp. 151–153. Cache
  `10.1215/s0012-7094-00-10216-5`, SHA-256
  `f67c2371897d7b7ab5b805148f0d415ccac32c0825729944f94c7a049f052eed`. Version: the published
  typeset article as hosted by the author. Theorem 4, p. 153: "Let X be a Calabi-Yau threefold.
  If h1 (TX ) ≠ 0, the general deformation Xt of X has the property that the Abel-Jacobi map ...
  is such that Im Φ_Xt ⊗ Q is an infinite-dimensional Q–vector space. In particular, Griff(Xt ) ⊗ Q
  is an infinite-dimensional Q–vector space." Theorem 2 (p. 152) restates Clemens's quintic
  result in the form the manuscript cites. Manuscript ("Voisin extended this to general
  Calabi–Yau threefolds"): **supported**, with the non-rigidity hypothesis `h^1(T_X) ≠ 0`
  unstated in the manuscript.
- **Nori 1989:** not reached. `secondary only` through Voisin §1 (partial, p. 152): "Clemens's
  theorem has been extended ... to Abelian threefolds by Nori [14]. (In the last case, J(X)_tr is
  different from J(X), and one considers the Abel-Jacobi map with value in J(X)_tr.)"; and
  Fakhruddin §1 (partial, p. 101), which describes a different Nori paper ([18], on Abel–Jacobi
  images for g > 3). Whether Voisin's [14] is the cited Proc. Indian Acad. Sci. paper was not
  checked (her reference list not read). The manuscript's sentence ("the rational Griffiths group
  of the generic abelian threefold is infinite-dimensional") is consistent with Voisin's
  description, which is about the image of the Abel–Jacobi map in `J(X)_tr` tensored with Q.
- **Ceresa 1983:** not reached. Secondary statements met in this pass (both `partial` reads):
  Zelinsky p. 315–316 ("Harris and Ceresa proved independently that for C a sufficiently general
  curve of genus 3 over C ... the cycle C − iC has infinite order modulo algebraic equivalence")
  and Fakhruddin p. 101 (generic genus-3 case). Neither states the genus `g ≥ 3` form the
  manuscript uses; that rests on the zbMATH review and BDP §1 as before. Fakhruddin Theorem 1.4
  extends "Ceresa's theorem" to genus g ≥ 3 in positive characteristic (auditor's inference: this
  presupposes the g ≥ 3 characteristic-zero form).
- Bardelli, Collino–Pirola, Schoen 1986, Schoen 1993, Beilinson 1987: not reached; manuscript
  sentences rest on the zbMATH reviews recorded in `literature-audit.md`, unchanged.

## Item 5. SGA 4 Exposé XVIII (added by the dispatching agent)

Cache `url:www.normalesup.org/~forgogozo/SGA4/18/18.pdf`, SHA-256
`458851856ba253e0a6047adb15da13a9124c9fe2ac922b214f2ac8c27b7abbc5`; title in manifest "SGA 4,
Exposé XVIII: La formule de dualité globale (P. Deligne), retyped edition, version 71766d9
2024-07-30"; 79 pages. Version: the retyped edition, not the 1973 Springer printing; original
pagination appears as margin numbers in the text layer. Depth: `partial` (Théorème 2.9 with
(Var 1)–(Var 2), Théorème 3.2.5 statement).

- **Théorème 2.9**, retyped p. 54 (margin marks 553 before and 554 inside the statement, so
  original pp. 553–554): "Il est d’une et d’une seule façon possible d’associer à chaque triple
  (f, d, F) comme plus haut un morphisme trace Tr_f : R^{2d} f_! f^* F(d) ⟶ F". Hypothesis: f
  compactifiable, F torsion prime to the residue characteristics, condition (∗)_d (flat of finite
  presentation with fibres of dimension ≤ d on a dense open U, fibres of X − U of dimension < d).
  **(Var 2)**, same page: "(Compatibilité aux changements de base). Quel que soit le carré
  cartésien [X′ → X over Y′ → Y] avec Y′ quasi-compact quasi-séparé, le diagramme [Tr_{f′} versus
  g^*(Tr_f)] ... dans lequel l’isomorphisme horizontal est la flèche de changement de base XVII
  5.2.2.1, est commutatif."
- **Théorème 3.2.5 (Dualité de Poincaré)**, retyped p. 77 (margin mark 585 immediately before, so
  original p. 585): "Soient f : X → S un morphisme lisse compactifiable ..., d la fonction
  localement constante sur X « dimension relative de f », n ≥ 1 un entier inversible sur S, et 𝒜
  un faisceau d’anneaux sur S vérifiant n𝒜 = 0. Alors le foncteur Rf_! : D(X, f^*𝒜) ⟶ D(S, 𝒜)
  admet pour adjoint à droite le foncteur ... K ⟼ f^*K(d)[2d] avec le morphisme (2.13.2) Tr_f".
  So f^! K = f^*K(d)[2d], in particular f^! 𝒜 = 𝒜(d)[2d], for torsion coefficients (n𝒜 = 0, n
  invertible on S); an ℓ-adic form is not part of this statement.
- **Cache check:** `litcache.py list | rg -i 'sga|forgogozo'` returns only `book:SGA4half-leiden-scan`
  and the Exposé XVIII entry. **SGA 4 Exposé XII (proper base change) and Exposé XVI (smooth base
  change) are not in the cache**; not fetched in this pass.

## Coverage statement

Could not access (licenses nothing; open gaps): Collino LNM 947 (Springer wall, no zbMATH review,
no open scan found); Silverman *Advanced Topics* Appendix A; Nori 1989 (ias.ac.in 403, Springer
wall); Ceresa 1983 (JSTOR); Bardelli 1989 (Springer); Collino–Pirola 1995 and Schoen 1986
(Project Euclid); Schoen 1993 and Beilinson 1987 (ams.org 403); MathSciNet (not attempted,
institutional). No negative (absence) claim is made in this record.

New cache entries this pass: `arXiv:1211.2621`, `numdam:CM_1996__100_1_101_0`,
`numdam:CM_1991__78_3_315_0`, `10.1215/s0012-7094-00-10216-5` (hashes above).
