# C1416 literature audit: real-place obstruction and Sym^7 follow-up memo

Date: 2026-12-09. Auditor: Claude sub-agent (C1416). Bound by
`notes/literature-audit-conventions.md` because the deliverable is a pre-emption verdict per memo claim.

## Opening summary

Audited object: the external memo `notes/C1416/intake/followup/FOLLOWUP.md` ("The real-place
obstruction and a redesigned symmetric-seventh search", dated 8 December 2026), together with the
earlier targeted audit it relies on, `notes/C1416/intake/prior/audit/LITERATURE.md` (read in full).

Sources read at **full text: 0**. Sources read **partial** (named sections, from cached bytes): 10.
Sources at **abstract/metadata only**: 7 entries (S11–S17). Sources at **secondary only**: 3 entries (S18–S20, covering four works). Every verdict below rests on
partial reads of the located sections, not on cover-to-cover reading.

Headline findings (details and locators in the closing table):

1. The sign rule the memo uses ("a real algebraic class of codimension k satisfies
   F_inf z = (-1)^k z in untwisted Betti cohomology") is standard and pre-empted: Benoist–Wittenberg
   build the equivariant cycle class map into H^{2k}_G(X(C), Z(k)) with G acting on
   Z(k) = (sqrt(-1))^k Z, crediting Kahn and Krasnov; Deligne's period paper fixes the F_inf
   conventions on Hodge pieces.
2. The memo's *method* for the real trace — a Lefschetz fixed-point computation of tr(F_inf) on
   H^1(P^1, j_* R^1 pi_* Q) of a real elliptic surface, from the real structure of the singular
   fibres, with split versus non-split nodes deciding the sign — is pre-empted for m = 1 by
   Fakhruddin–Khare–Patrikis (arXiv:1908.07929v3, Appendix A). The extension to odd Sym^m on the
   sheaf level, the formula tr = -1 - sgn(a) for this family, and its use against Sym^7 cycles were
   not found in the searched domain. The auditor re-derived the m = 1 case of the memo's formula by
   the FKP route (below); it agrees.
3. A computation of the sign of complex conjugation on the middle Hodge piece of a symmetric-power
   middle cohomology already exists for Kloosterman moments (Fresán–Sabbah–Yu, Cor. 5.30), by a
   determinant argument rather than a fixed-point count.
4. Parabolic Hodge numbers: the tool (Dettweiler–Sabbah Prop. 2.3.3) is confirmed at the locator the
   memo cites; Zucker, Hollborn–Müller-Stach and Doran–Harder–Thompson cover neighbouring cases
   (m <= 3 with non-unipotent monodromy, or extreme Hodge numbers only). The value h^{k,k} = 2 for
   every odd m on this family: no prior found; it is a family-specific application.
5. Using elliptic-surface symmetries to build operators commuting with Frobenius and split the
   characteristic polynomial is an established technique (Atkin–Li–Long, noncongruence ASD work).
   The specific characteristic-11 3-isogeny correspondence over t -> 729/t, the exact polynomials at
   5 and 11, the conditional Q(sqrt(-6)) sieve and the redesigned branch: no prior found.
6. Modularity of M_m: no source settles it. Auditor's inference: M_m is *not* the Eichler–Shimura
   space of weight m+2 for any Fuchsian group, since those Hodge structures have only types
   (m+1, 0) and (0, m+1) (Zucker §12, Thm 12.4, after Shimura) while the memo's M_m has nonzero
   middle types. A decomposition into Tate-twisted lower-weight automorphic pieces is not excluded by
   Hodge data alone. No independent check of the Frobenius polynomials via LMFDB-type modular data
   is therefore available.
7. Q4 (Sym^m Griffiths / primitive Abel–Jacobi classes on E^m, non-CM, m >= 5): nothing closer to
   the memo's program than the prior audit's sources was found. The citing set of Shnidman–Sweeting
   could not be enumerated across three services (see Coverage), so this is not a closed negative.

## Search log

All web searches used the harness WebSearch tool (US web index); each returned a non-empty result
page (no tool errors), so every "nothing found" below is a searched-and-found-nothing outcome for that
query, judged over titles and returned snippets only. arXiv API queries used
`https://export.arxiv.org/api/query?search_query=<q>`; an empty result was distinguished from an
error by parsing `opensearch:totalResults` (a missing field would have printed `NO-FEED/ERROR`; none
did).

| #   | Service    | Query (verbatim)                                                                                                                                             | Outcome used                                                              |
|-----|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| W1  | WebSearch  | `integral Hodge conjecture for real varieties equivariant cohomology cycle class Benoist Wittenberg`                                                         | Located Benoist–Wittenberg I/II (arXiv:1801.00872, 1801.00873)            |
| W2  | WebSearch  | `Stiller "Automorphic forms and the Picard number of an elliptic surface" parabolic cohomology symmetric power Hodge`                                        | Title not confirmed; Stiller PJM 128 (1987) snippet only                  |
| W3  | WebSearch  | `real algebraic surface complex conjugation acts by -1 on class of real curve H^{1,1} Silhol Comessatti Picard number real`                                 | Background only; no locator                                               |
| W4  | WebSearch  | `Doran Kostiuk "Geometric variations of local systems and elliptic surfaces" Hodge numbers quadratic twist`                                                 | Located arXiv:1911.00402; Isr. J. Math. 258 (2023) 1–79 per search page  |
| W5  | WebSearch  | `Deligne "Valeurs de fonctions L et périodes d'intégrales" pdf`                                                                                             | Located English translation (TIFR host)                                   |
| W6  | WebSearch  | `Zucker "Hodge theory with degenerating coefficients" L2 cohomology elliptic modular surface symmetric power Hodge numbers parabolic`                        | Located Zucker PDF                                                        |
| W7  | WebSearch  | `Hodge numbers H^1(P^1, j_* Sym^k) elliptic surface non-modular symmetric power local system degree of Hodge bundle formula`                                | Located arXiv:1612.09439, 1302.3047; no closed Sym^k formula             |
| W8  | WebSearch  | `Fresán Sabbah Yu "Hodge theory of Kloosterman connections" symmetric power moments Hodge numbers`                                                          | Located arXiv:1810.06454                                                  |
| W9  | WebSearch  | `action of complex conjugation on parabolic cohomology Eichler-Shimura plus minus eigenspaces dimension real structure local system Lefschetz trace real points` | Only classical ± Eichler–Shimura material; no fixed-point trace        |
| W10 | WebSearch  | `Lefschetz fixed point formula antiholomorphic involution intersection cohomology constructible sheaf trace real locus`                                      | Nothing on sheaf-coefficient real traces                                  |
| W11 | WebSearch  | `Gamma factor symmetric power moments elliptic surface Legendre family F_infinity action middle Hodge (k,k) sign hypergeometric motive`                      | Nothing on F_inf middle sign for elliptic families                        |
| W12 | WebSearch  | `"trace of complex conjugation" cohomology local system curve real points Euler characteristic formula sign Hodge gamma factor`                             | Located arXiv:1908.07929 (FKP) and 1110.1717                              |
| W13 | WebSearch  | `Broadhurst Roberts symmetric power moments Bessel L-functions gamma factor sign complex conjugation middle Hodge number elliptic curves moments Sym^k`      | Kloosterman/Bessel literature only                                        |
| W14 | WebSearch  | `Scholl "Motives for modular forms" Kuga-Sato action of complex conjugation F_infinity`                                                                     | Scholl preprint location; snippet: Scholl reps have c-eigenvalues ±1 each mult. d |
| W15 | WebSearch (extended) | `nontrivial Griffiths group symmetric power elliptic curve E^n non-CM higher Chow cycle Abel-Jacobi Sym^n H^1(E) primitive cycle`                 | Nothing on primitive Sym^m classes on E^m, non-CM                         |
| W16 | WebSearch  | `algebraic cycles symmetric power L-function elliptic curve Beilinson-Bloch Sym^3 Sym^5 Sym^7 cycle construction 2025 2026 arXiv`                          | No Sym^5/Sym^7 cycle construction; Peng MIT thesis snippet                |
| W17 | WebSearch  | `Scholl l-adic representations attached to a certain noncongruence subgroup symmetric power elliptic surface Frobenius characteristic polynomial`           | Located ALL math/0512614, Scholl math/0402111                             |
| W18 | WebSearch  | `trace of Atkin-Lehner involution composed with Frobenius parabolic cohomology point counting isogeny correspondence elliptic surface Lefschetz trace`        | Nothing on isogeny-twisted Frobenius traces on elliptic surfaces          |
| W19 | WebSearch  | `Ihara "Hecke polynomials as congruence zeta functions" symmetric power point counts elliptic curves Eichler-Shimura trace formula moments Birch`           | Secondary snippets only                                                   |
| A1  | arXiv API  | `abs:"symmetric power" AND (abs:Griffiths OR abs:"Abel-Jacobi" OR abs:"Heegner cycle")` (10 newest)                                                          | 10 hits screened by title; none relevant                                  |
| A2  | arXiv API  | `abs:"Griffiths group" AND abs:"elliptic"` (newest 10)                                                                                                      | 5 hits: 2612.00336, 2612.00332, 2107.06731, 1212.2608, math/9910113       |
| A3  | arXiv API  | `abs:"real" AND abs:"parabolic cohomology"`                                                                                                                 | 0 hits (feed parsed; totalResults not printed in this first run)          |
| A4  | arXiv API  | `abs:"complex conjugation" AND abs:"parabolic cohomology"`                                                                                                  | totalResults 0                                                            |
| A5  | arXiv API  | `abs:"complex conjugation" AND abs:"elliptic surface"`                                                                                                      | totalResults 1 (alg-geom/9507007, diffeomorphism groups; irrelevant)      |
| A6  | arXiv API  | `abs:"symmetric power" AND abs:"elliptic surface" AND abs:"zeta"`                                                                                           | totalResults 0                                                            |
| A7  | arXiv API  | `abs:"noncongruence" AND abs:"symmetric power"`                                                                                                             | totalResults 0                                                            |
| A8  | arXiv API  | `abs:"Atkin-Lehner" AND abs:"elliptic surface"`                                                                                                             | totalResults 0                                                            |
| A9  | arXiv API  | `abs:"Hodge numbers" AND abs:"elliptic surface" AND abs:"local system"`                                                                                     | totalResults 1 (2004.07025, Enriques over Z; irrelevant)                  |
| A10 | arXiv API  | `ti:"Zeta functions of alternate mirror"`                                                                                                                   | 1612.09249v4 metadata + abstract                                          |
| C1  | OpenAlex   | `/works/doi:10.48550/arXiv.2612.00336`, `/works/doi:10.48550/arXiv.2612.00332`                                                                               | W7242030065 cited_by_count 0; W7242030260 cited_by_count 0                |
| C2  | Sem. Scholar | `/graph/v1/paper/arXiv:2612.00336?fields=title,citationCount` (and 00332), tried twice                                                                    | HTTP 429 both times: NOT REACHED                                          |
| C3  | Crossref   | `/works/10.48550/arXiv.2612.00336` (and 00332)                                                                                                              | HTTP 404 (arXiv DOIs are not Crossref-registered): NOT COVERED            |
| X1  | Crossref   | `/works?query.bibliographic=Hodge theory with degenerating coefficients L2 cohomology Poincare metric Zucker`                                                | 10.2307/1971221, Ann. Math. 109, p. 415                                   |
| X2  | Crossref   | `/works/10.4171/PRIMS/119`                                                                                                                                  | Publ. RIMS 49, 761–800 (2013) confirmed                                   |

Screened sets: A1 and A2 are arXiv-API result sets (sizes as listed), screened over title only, with
the discriminator "concerns algebraic cycles / Abel–Jacobi / Griffiths classes attached to symmetric
powers or self-products of a non-CM elliptic curve, or the real structure of parabolic cohomology".
WebSearch result pages W1–W19 were screened over title plus returned snippet with the discriminator
of the question each query served (Q1–Q5 below).

## Sources consulted, with read depth

Cache keys refer to `/tmp/persistent/tavis/lit-search` (manifest entry, SHA-256 prefix shown;
full hash in the manifest). All fetched 2026-12-09 unless stated.

| #   | Source                                                                                                                 | Depth                                                                                     | Access / version                                                         |
|-----|------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| S1  | O. Benoist, O. Wittenberg, "On the integral Hodge conjecture for real varieties, I"                                    | partial: Introduction around (0.2); §1.6.1 (equivariant cycle class, (1.54)–(1.55)); §2.2 (map (2.1), Def. 2.2) | `arXiv:1801.00872`, sha256 9fb55d1d…; arXiv v3 (11 Mar 2020); published version not read |
| S2  | P. Deligne, "Values of L-functions and periods of integrals" (English translation of "Valeurs de fonctions L et périodes d'intégrales", Proc. Symp. Pure Math. 33 per W5 page) | partial: §0.2.5 F_inf conventions (lines ~100–110 of extraction); §1 Def. 1.3 and criticality conditions; §7.6–Prop. 7.7 | `url:mathweb.tifr.res.in/~eghate/Deligne.pdf`, sha256 08fbc56b…; translation, French original not read |
| S3  | N. Fakhruddin, C. Khare, S. Patrikis, "Lifting G-irreducible but GL_n-reducible Galois representations"                 | partial: abstract; §5.2 Lemma 5.3; Appendix A, Lemmas A.1–A.5, Prop. A.6, and the decomposition H^2 = V ⊕ W with V = H^1(C, j_* E^1) | `arXiv:1908.07929`, sha256 01b6c864…; arXiv v3 (23 Jul 2020); journal version not read |
| S4  | M. Dettweiler, C. Sabbah, "Hodge theory of the middle convolution", Publ. RIMS 49 (2013) 761–800 (per Crossref X2)    | partial: §2.3, statement of Prop. 2.3.3 and formula (2.3.3*), Remark 2.3.4 (arXiv pp. 19–20) | `arXiv:1209.4185`, sha256 1a409cb7…; arXiv v4 (5 May 2017); published version and erratum not read |
| S5  | C. Doran, A. Harder, A. Thompson, "Hodge Numbers from Picard–Fuchs Equations"                                           | partial: Thm. 2.9, Prop. 2.10 and surrounding paragraph                                    | `arXiv:1612.09439`, sha256 31e813e8…; arXiv v2 (18 Jun 2017), SIGMA header present |
| S6  | S. Hollborn, S. Müller-Stach, "Hodge numbers for the cohomology of Calabi–Yau type local systems"                       | partial: introduction; §2 "Elliptic families", Thm. 2.1                                    | `arXiv:1302.3047`, sha256 cf528f73…; arXiv v4 (20 Aug 2013)             |
| S7  | C. Doran, J. Kostiuk, "Geometric variations of local systems and elliptic surfaces" (Isr. J. Math. 258 (2023) 1–79, per W4 page) | partial: keyword screen of the extraction for `Hodge number`, `Sym`, `real`, `complex conjugation`, `Dettweiler–Sabbah`; only the parabolic-pairing remark (lines 281–282) and twist-family framework were read | `arXiv:1911.00402`, sha256 895ea85b…; arXiv v1 (1 Nov 2019); published version not read |
| S8  | J. Fresán, C. Sabbah, J.-D. Yu, "Hodge theory of Kloosterman connections"                                              | partial: §5.2 (Serre's gamma-factor recipe), Cor. 5.30 and its proof                       | `arXiv:1810.06454`, sha256 835580aa…; arXiv v5 (13 Jun 2022)            |
| S9  | S. Zucker, "Hodge theory with degenerating coefficients: L2 cohomology in the Poincaré metric", Ann. Math. 109 (1979), DOI 10.2307/1971221 (Crossref X1) | partial: §12 "The Hodge structures of Shimura", (12.4)–(12.5)                              | `10.2307/1971221`, sha256 99d6bc6e…; published version (scan hosted at Stony Brook course page) |
| S10 | A.O.L. Atkin, W.-C. W. Li, L. Long, "On Atkin and Swinnerton-Dyer congruence relations (2)"                             | partial: abstract; §1 introduction (operators from elliptic-surface symmetries commuting with Frobenius); the symmetry passage around the A-symmetry trace identity | `arXiv:math/0512614`, sha256 19a32412…; arXiv v2 (10 Jan 2007)        |
| S11 | (author not recorded) "The discriminant and the determinant of a hypersurface of even dimension"                                  | abstract/metadata only: W12 snippet (trace of conjugation = Euler characteristic of real locus; determinant computed) | `arXiv:1110.1717` cached (sha256 0d9d77a5…), not read                   |
| S12 | C. Doran, T. Kelly, A. Salerno, S. Sperber, J. Voight, U. Whitcher, "Zeta functions of alternate mirror Calabi–Yau families" | abstract/metadata only: arXiv API A10 (v4 abstract)                                         | not cached                                                              |
| S13 | A. Shnidman, D. Sweeting, arXiv:2612.00336 and 2612.00332                                                               | abstract/metadata only in this audit (OpenAlex records C1; characterised in the prior audit) | cached by earlier sessions (sha256 422184f9…, 38ce5dd7…), not re-read |
| S14 | A. Lilienfeldt, "Heegner cycles in Griffiths groups of Kuga–Sato varieties"                                             | abstract/metadata only: arXiv API A2 title listing (2107.06731v3)                           | not cached                                                              |
| S15 | A. J. Scholl, "Motives for modular forms"; Scholl, math/0402111 (Galois image of noncongruence Scholl representations)  | abstract/metadata only: W14, W17 search snippets                                           | not cached                                                              |
| S16 | H. Peng, MIT thesis on Beilinson–Bloch–Kato in analytic rank zero (odd symmetric powers)                                | abstract/metadata only: W16 snippet                                                        | not cached                                                              |
| S17 | arXiv:alg-geom/9202011 ("The geometry and arithmetic of elliptic surfaces")                                             | abstract/metadata only: cache title; fetched but not opened                                | cached, sha256 1816c4d4…                                                |
| S18 | B. Kahn (1987), V. A. Krasnov (1994): topological constraints on real cycle classes                                      | secondary only: via S1 Introduction ([Kah87], [Kra94]), S1 read partial                    | —                                                                       |
| S19 | R. Silhol, "Real algebraic surfaces with rational or elliptic fiberings", Math. Z. 186 (1984) 465–499 (from S3 bibliography) | secondary only: via S3 Lemma A.5 proof (real structures of singular fibres, [Sil84, Thm. 4.1]), S3 read partial | —                                                                       |
| S20 | G. Shimura, Hodge structure on Eichler–Shimura cohomology                                                               | secondary only: via S9 Thm. (12.4) ([18] there), S9 read partial                           | —                                                                       |
| S21 | Prior audit `notes/C1416/intake/prior/audit/LITERATURE.md`                                                              | full text (repository file, 45 lines)                                                       | repository working tree, 2026-12-09                                     |

(S21 is an internal record, not literature; it is excluded from the opening-summary counts.)

## Findings by question

### Q1. Is the F_inf sign constraint on algebraic classes standard?

Yes. S1 §1.6.1 constructs `cl : CH^k(X) -> H^{2k}_G(X(C), Z(k))` for smooth X over R, with
G = Gal(C/R) acting on X(C) and on Z(k) = (sqrt(-1))^k Z (Introduction, around (0.2)); §2.2 then
defines real Hodge classes as those also satisfying the Hodge condition (map (2.1), Def. 2.2), and
attributes the further topological condition to Kahn and Krasnov (S18). The image of an equivariant
class in non-equivariant H^{2k}(X(C), Z(k)) is G-invariant; untwisting the coefficient gives the
memo's rule F_inf* z = (-1)^k z. S2 §0.2.5 fixes F_inf as the involution induced by complex
conjugation on X(C), exchanging H^{pq} and H^{qp}, and §1 uses the sign of F_inf on H^{pp} as part of
the criticality condition. S3 Appendix A (proof of Lemma A.5) states the k = 1 instance: F_inf acts by
-1 on the class of a component defined over R "since complex conjugation reverses orientation".

How much of claim 2 this pre-empts: the sign rule itself, and the principle that real-place data
can exclude algebraic classes, entirely. Not pre-empted within the searched domain: the trace value
for this family, the conclusion that both middle Hodge directions are anti-real for a > 0, and the
application to spread Sym^7 cycles (memo §2). Real Deligne cohomology (Beilinson; Nekovář; Schneider)
was not consulted; it is not needed for the verdict since S1 already carries the rule.

### Q2. Has the fixed-point trace of a real involution on parabolic cohomology been computed before?

For m = 1, yes, by exactly the memo's mechanism. S3 Appendix A: Lemma A.2 (tr F_inf on H*(X(C)) =
chi(X(R))), Lemma A.3 (chi(E(R)) is the sum over real singular fibres), Lemma A.5 (traces on fibre
component classes by Kodaira type and real form, from Silhol S19), and Prop. A.6, which tabulates
tr(F_inf | V) for V = H^1(C(C), j_* E^1) in five fibre configurations, the answer depending on split
versus non-split I_1/I_2 fibres. S3 §5.2 Lemma 5.3 uses this to pin the trace of complex conjugation
on H^1(P^1, j_* E[l]).

Auditor's independent check of the memo at m = 1 via S3's route (auditor's computation; the memo's
fibre types and tangent squareclasses are taken as given, outer I_0^* components real exactly for real
2-torsion, r' of them besides the identity component): real singular fibres are I_1 at 0 (split iff
a > 0), split I_3 at infinity, II at -27, I_0^* at a. Then chi(E(R)) = (-1 or +1) - 3 + 0 - (1 + r'),
and tr(F_inf | W) = -1 (section) - 1 (fibre) - 2 (I_3) - (1 + r') (I_0^*). Hence
tr(F_inf | V) = chi - 2 - tr(W) = -2 for a > 0 and 0 for a < 0, matching the memo's
tr(c | M_1) = -1 - sgn(a). This checks the m = 1 instance only; the memo's odd-m sheaf-level argument
(odd symmetric power of a smooth real fibre has trace 0; nodal stalk sign carried to odd weight) was
not checked against any source.

For symmetric-power coefficients: S8 Cor. 5.30 determines the sign of complex conjugation on the
one-dimensional middle Hodge piece of H^1_mid(G_m, Sym^k Kl_2) (nonzero exactly when k = 4r + 3) via
det sigma and the Frobenius determinants, to fix the gamma factor. This is the same object (F_inf on
the middle Hodge piece of Sym^k middle cohomology) by a different route. S2 Prop. 7.7 gives d^± of
Sym^n of a rank-two motive (fibre-level data). For classical modular forms the ± decomposition of
Eichler–Shimura cohomology into equal halves is classical (W9 snippets; S15 snippet "eigenvalues ±1,
each of multiplicity d"); no source found computes a nonzero trace on Sym^m parabolic cohomology of
a non-modular elliptic surface. Searches A3–A5, W9–W13 found no sheaf-coefficient real Lefschetz
computation of the memo's kind for m >= 3.

### Q3. Parabolic Hodge numbers of symmetric powers

S4 Prop. 2.3.3 (arXiv v4, §2.3, pp. 19–20) is the general formula h^p(H^1(P^1, j_* V)) in terms of
degrees delta^p, local Hodge data and the primitive unipotent part at the cusps; the memo's citation
is accurate as to statement and locator. The memo's remark about an erratum concerning Thm. 3.2.3 was
not verified (erratum not consulted). Neighbouring results: S9 §12 (Shimura's Hodge structure on
Eichler–Shimura cohomology: only types (m+1, 0), (0, m+1)); S6 §2 (Zucker's L2-Higgs complex for
elliptic families with non-unipotent monodromy; S6 treats (1,...,1)-type VHS of weight m in {1, 2, 3});
S5 Thm. 2.9 (h^{0,n+1} for (1,...,1)-type VHS of weight n, which includes Sym^n of a rank-two VHS) and
Prop. 2.10 (dimension). S8 computes Hodge numbers for Sym^k Kloosterman (all 0 or 1). Verdict: the
method is standard and the memo applies it; h^{k,k} = 2 for all odd m on this twisted Gamma_0(3)
family was not found and is a family-specific computation. The auditor did not re-derive the Hodge
vector. Dettweiler–Reiter and Stiller's 1980s Hodge/Picard-number work were not reached at text level
(W2 did not confirm the title).

### Q4. Sym^m higher Griffiths / primitive Abel–Jacobi classes on E^m, non-CM, m >= 5

Nothing closer to the memo's program than the prior audit's sources (S21 §A) was found. A2 returns
the two Shnidman–Sweeting preprints and Lilienfeldt's Kuga–Sato paper already in the prior audit;
W15, W16 found no Sym^5 or Sym^7 cycle construction; S16 is a Selmer-vanishing result in analytic rank
zero, not a cycle. Forward citations of Shnidman–Sweeting: OpenAlex 0 and 0 (C1); Semantic Scholar not
reached (HTTP 429); Crossref does not index arXiv DOIs (404). The three-service rule was therefore not
met; given the preprints are nine days old, a zero is expected but is not certified here.

### Q5. Exact Frobenius polynomials and correspondence tricks

S10 §1: for a noncongruence elliptic surface, operators built from symmetries of the surface commute
with Frobenius and split the Scholl representation into invariant subspaces, reducing a 7-term to
3-term congruences; this is the precedent for the memo's use of a self-correspondence commuting with
Frobenius (memo §3). S15 and S12 (abstract level) confirm the surrounding literature: Scholl's l-adic
representations for noncongruence families, and zeta-function factors for Calabi–Yau pencils via
Dwork cohomology. No source found computes Frobenius on Sym^m parabolic cohomology using an
isogeny-twisted Frobenius trace (A6–A8, W17–W19 empty for that). The specific polynomials at 5, 7, 11
are family-specific numerics; nothing to compare them against was found.

### Modularity of M_m

No source settles it. Auditor's inference, not a source claim: (i) the twisted local system has
monodromy -I at the ordinary point a, so it is not the uniformizing local system of a Fuchsian group;
(ii) by S9 (12.4)–(12.5), Eichler–Shimura parabolic cohomology of weight m+2 has Hodge types only
(m+1, 0), (0, m+1), whereas the memo's M_7 Hodge vector (2,2,1,1,2,1,1,2,2) has nonzero interior types,
so M_m is not S_{m+2}(Gamma_0(3), chi_{-3}) ⊕ its conjugate; (iii) the memo's trace -2 for a > 0 is also
incompatible with a sum of untwisted weight-(m+2) eigenform motives, each of which has F_inf trace 0
(S2 §7, S15 snippet). Pieces of lower weight with Tate twists are not excluded by these data. Hence no
modular cross-check of the Frobenius polynomials is available from the searched sources; an
untwisted-family comparison (S_t itself, whose M_m should be Eichler–Shimura for Gamma_0(3) with
nebentypus) would be the natural calibration of the point-count code, but is not a check of the
twisted numbers.

## Coverage statement

Searched and found nothing (licenses a negative within the recorded queries only): sheaf-level real
Lefschetz traces on Sym^m parabolic cohomology for m >= 3 (A3, A4, W9–W11); Hodge numbers of Sym^m
for twisted Gamma_0(3) families (A9, W7); isogeny/Atkin–Lehner Frobenius splitting on elliptic surfaces
(A8, W18); noncongruence Sym^m zeta computations (A6, A7); Sym^5/Sym^7 cycle constructions (A1, A2,
W15, W16).

Could not access (licenses nothing; open gaps):

- MathSciNet: NOT COVERED (no institutional authentication). zbMATH Open: not queried in this audit.
  Every negative above keeps "to our knowledge" and "within the recorded search domain".
- Semantic Scholar: HTTP 429 on both attempts; Crossref does not index arXiv DOIs. The
  Shnidman–Sweeting citing-set negative rests on OpenAlex alone.
- Google Scholar: not attempted (blocks automated access).
- Not reached at text level: Beilinson / Nekovář / Schneider on real Deligne cohomology; Kahn 1987 and
  Krasnov 1994 (secondary via S1 only); Silhol 1984 and Silhol's LNM 1392 (secondary via S3 only);
  Stiller's elliptic-surface Hodge/Picard work; Dettweiler–Reiter; Dettweiler–Wewers (cited by the
  memo); the Dettweiler–Sabbah erratum; Scholl "Motives for modular forms"; Hulek–Verrill; Long's
  noncongruence papers beyond S10; Kedlaya-style p-adic point-count papers; Benoist–Wittenberg II
  (arXiv:1801.00873, located in W1, not read).
- Journal versions of S1, S3, S4, S7 not read; verdicts concern the arXiv versions listed.

## Pre-emption table

| Memo claim                                                                                         | Verdict                                       | Source and exact locator                                                                                                                                  |
|----------------------------------------------------------------------------------------------------|-----------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1a. Parabolic Hodge numbers via Dettweiler–Sabbah formula (method)                                  | PARTLY STANDARD                               | S4 Prop. 2.3.3, formula (2.3.3*), arXiv v4 pp. 19–20; S9 §12 (12.4); S6 §2 Thm. 2.1; S5 Thm. 2.9, Prop. 2.10                                               |
| 1b. h^{k,k} = 2 for every odd m on this family; Hodge vector at m = 7                               | NO PRIOR FOUND (within recorded domain)        | Application of S4; not re-derived by the auditor                                                                                                          |
| 2a. Sign rule: real algebraic class satisfies F_inf z = (-1)^k z                                    | PRE-EMPTED                                    | S1 Intro (0.2), §1.6.1 (1.55), §2.2 (2.1)/Def. 2.2; S2 §0.2.5, §1 Def. 1.3; S3 App. A proof of Lemma A.5 (k = 1); Kahn, Krasnov via S1                     |
| 2b. Computing tr(F_inf) on parabolic cohomology of a real elliptic surface by Lefschetz on real singular fibres, sign from split/non-split nodes | PRE-EMPTED for m = 1; PARTLY STANDARD for odd m | S3 App. A Lemmas A.2, A.3, A.5, Prop. A.6, §5.2 Lemma 5.3 (V = H^1(C, j_* E^1)); S8 Cor. 5.30 (F_inf sign on middle Hodge piece of Sym^k Kl_2, by determinant) |
| 2c. tr(c | M_m) = -1 - sgn(a) for odd m, and anti-real middle piece for a > 0                       | NO PRIOR FOUND (within recorded domain)        | m = 1 case independently re-derived by the auditor via S3 App. A; agrees                                                                                  |
| 2d. No Sym^7 (m ≡ 3 mod 4) cycle class from a real-constant-field spread on this family             | NO PRIOR FOUND (within recorded domain)        | Uses 2a (pre-empted) + 2c (new); scope as in memo §2                                                                                                      |
| 3a. Exact Frobenius polynomials at 5 (collision limit) and 11                                       | NO PRIOR FOUND (within recorded domain)        | Family-specific numerics; method standard per prior audit S21 §D                                                                                          |
| 3b. Self-correspondence commuting with Frobenius to split the polynomial                            | PARTLY STANDARD                               | S10 §1 (operators from elliptic-surface symmetries commuting with Frobenius, splitting Scholl representations); the char-11 3-isogeny over t -> 729/t: no prior found |
| 3c. Conditional quadratic-character sieve selecting Q(sqrt(-6))                                     | NO PRIOR FOUND (within recorded domain)        | Conditional on the memo's unproved collision lemma at 5                                                                                                   |
| 4. Redesigned negative twist branch keeping root curve and witnesses                                | NO PRIOR FOUND (within recorded domain)        | S7 gives the general framework for varying a twist point (screen only)                                                                                    |
| Modularity of M_m (Gamma_0(3), chi_{-3}, weight m+2)                                                | NOT SETTLED BY ANY SOURCE                     | Auditor's inference from S9 (12.4) and the memo's Hodge vector: not Eichler–Shimura of weight m+2                                                         |

Every NO PRIOR FOUND is bounded by the Search log and Coverage statement and is not an unrestricted
novelty claim; MathSciNet was not covered.

## Closing checklist

- Ledger: no C1416 claim–proof–novelty ledger row exists yet; this audit creates no novelty sentence
  on any surface. If the memo's material enters a paper, the row must cite S1 and S3 for claim 2.
- Surfaces repeating the memo's novelty positioning: `notes/C1416/intake/followup/FOLLOWUP.md`
  § "References and literature positioning" (states "real parity calculation ... are the new
  material here"). Not updated: it is a frozen external intake. Recommended wording for any derived
  surface: the sign rule and the m = 1 fixed-point method are known (S1, S3); the odd-m trace formula
  for this family and its Sym^7 consequence are the family-specific contribution.
- Cache hygiene: one cache entry was mis-keyed during this audit (Zucker under DOI 10.2307/1971223,
  which Crossref resolves to a different paper); it was removed from the manifest and blobs, and the
  bytes re-added under 10.2307/1971221. `litcache.py verify`: 0 problems afterwards.
