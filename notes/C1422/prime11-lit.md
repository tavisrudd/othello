# C1422: bounded priority check for Claim K11 (Klein's cubic at the prime √−11)

Date: 2026-12-09. Conventions: notes/literature-audit-conventions.md. Read-only audit; no other file
edited. Sources named: 14. Read at full text: 0. Partial: 8 (targeted sections plus keyword scans
of the full extraction). Review only: 2. Abstract/metadata only: 4. The verdicts below rest on
partial reads and zbMATH reviews; MathSciNet and the Adler primary papers were NOT COVERED, so
every negative keeps "to our knowledge".

## 1. Verdicts

**Overall: Claim K11 is not in print within the recorded coverage.** No consulted source puts the
Klein cubic in the A₅ pencil with a parameter, gives a model over ℤ[(1+√−11)/2], or identifies any
reduction of the Klein cubic with the chordal (secant) cubic of a rational normal quartic. Its
ingredients are separately in print or classical, as follows.

(a) **Bad reduction only at 11: in print. Singular-point type: in print but contradicted.**
- "It has good reduction at every prime p ≠ 11." and "In characteristic 11, X_{𝔽₁₁} has a unique
  singular point, (1, 3, 3², 3³, 3⁴), which has type A₂." — Debarre–Laface–Roulleau
  (arXiv:1510.05803v5) §4.5.2, the paragraph after equation (18).
- "Proposition 2.1. The variety X has a good reduction outside 11." — Okazaki–Yamauchi
  (arXiv:1008.2052v7) §2. The proof uses the dominant map from the degree-11 Fermat hypersurface.
- Roulleau (arXiv:1304.4076v2) §4.2: "It is easy to check that F (hence S) has good reduction at
  every prime p ≠ 11."
- **Auditor's own computation (not a source; not a committed bundle).** The ideal of partials of
  the standard model, in the chart x₀=1 over 𝔽₁₁, has length 11. Its Gröbner basis has 11
  standard monomials, and the point is the unique singular point, so the local length is 11. This
  agrees with C1421 check 6. The local Hessian at the point has corank 1, so the point is of type
  A_k. Restricted to the smooth critical curve of the three nondegenerate partials, f has t-adic
  order 11, with leading coefficient −4 mod 11. Hence the point is **A₁₀**, not A₂. Its Tjurina
  algebra (x,y,z,w¹¹) has length 11 because 11·w¹⁰ = 0 in characteristic 11. So DLR's "type A₂" is
  in error, or is a misprint for A₁₀. Sympy scripts: scratchpad k11.py and ak.py, not persisted. A
  paper-facing sentence needs a committed bundle under the reproducibility conventions, and it
  should cite DLR only for "unique singular point at (1,3,…,3⁴)", noting the type disagreement.
  This resolves gate1-priority.md §5 item 2.

(b) **Mod-11 degeneration to the PGL₂/SL₂-invariant chordal cubic: not found within coverage. Its
components are classical.**
- That the secant variety of the rational normal quartic is the cubic V(J), the 3×3 Hankel
  (catalecticant) determinant, is classical. Best modern citation: Ottaviani (arXiv:2603.03413v1),
  §2, Lemma 2.2 and the "Second proof of Proposition 2.1": "The determinantal expression of J
  allows us to interpret the hypersurface V(J) as the secant variety of the quartic rational normal
  curve C₄", and "V(J) is the union of three SL(2)-orbits, which are respectively C₄, the tangent
  variety to C₄ and the secant locus". This is stated over ℂ. Its validity over 𝔽₁₁ is the
  auditor's inference: Lemma 2.2 is field-independent.
- The reduction of the 5-dimensional representation of PSL₂(11) mod (√−11) is Sym⁴ of the natural
  representation. This is standard modular representation theory (the irreducible 𝔽̄_p-modules of
  SL₂(p) are Sym^k, 0 ≤ k ≤ p−1), but **no source was read** that states it for the (p−1)/2
  half-discrete-series representation. A citation for this step (Brauer–Nesbitt, Burkhardt's
  PSL₂ decomposition matrices, or Alperin's *Local representation theory*) is an open gap.
- Adler's cubic-invariant papers, as read through their reviews and his MSRI 35 survey, work over
  ℂ only. Wall's zbMATH review of Adler 1992 (Zbl 0754.20001) says "a unique tensor invariant of
  degree 3 for the Weil representation of SL₂(q)" and that the paper "corrects results of an
  earlier paper [J. Algebra 72, 146–165 (1981; Zbl 0479.20020)]". The MSRI 35 survey scan for
  `characteristic|reduc|modulo p|binary|Sym|catalecticant|secant|chordal` hits nothing on reduction
  mod p of the invariant.

(c) **Links to the conic in PG(2,11), deep holes of the [6,3,4]₁₁ code, or the A₅ ⊂ PSL₂(11)
matching: not found within coverage.** The only adjacent items are these:
- Mukai (*Cubic fourfolds with eleven cusps*), Lemma 7, in characteristic **3**: "The critical
  locus of Klein's cubic 3-fold (6) consists of the 11 points P_i … and the inseparable triple
  covering … has 11 simple singularities of type A₂ over them." This is a different prime and a
  different phenomenon. It may be the source of a confused "A₂" (auditor's speculation).
- Yang (arXiv:2409.02589v3) discusses PSL(2,𝔽₁₁) = A₅·C₁₁ and Klein's degree-11 and degree-12
  resolvents, in characteristic 0 only.

Also not found: Klein's parameter z = 5 ± 8√−11 on X₀(3) and its congruence to the chordal point.
gate1-priority.md (sources 1–8, B.1–B.5) already records that no consulted source gives a
pencil parameter for the Klein member. This audit found nothing to change that.

## 2. Sources

| Key                                        | Work                                                                 | Version             | sha256 (prefix)    | Depth                   |
|--------------------------------------------|----------------------------------------------------------------------|---------------------|--------------------|-------------------------|
| arXiv:1510.05803                           | Debarre–Laface–Roulleau, Lines on cubic hypersurfaces over finite fields | v5, 28 Jan 2021  | 2bf2448f0cbb8a6f   | partial: §4.5.2 to Lemma 4.15; scan (reused from gate1, re-read) |
| arXiv:1008.2052                            | Okazaki–Yamauchi, Endoscopic lifts … Klein's cubic threefold         | v7, 10 Nov 2012     | d6f6bca5e006538a   | partial: §2 opening, Prop. 2.1 and proof; scan |
| arXiv:1304.4076                            | Roulleau, Zeta functions of the Fano surfaces of cubic threefolds    | v2, 14 Mar 2015     | 77df11128ab14569   | partial: §4.2; scan     |
| arXiv:1001.4853                            | Roulleau, The Fano surface of the Klein cubic threefold              | v1, 27 Jan 2010     | 4e36a22bdeb3ac67   | partial: scan for `chordal|secant|characteristic 11|reduction` (no hit beyond title area) |
| arXiv:math/9902017                         | Gross–Popescu, (1,11)-polarized abelian surfaces unirational         | v1, 2 Feb 1999      | 39b25d5c12cd4876   | partial: Thm 0.1, Lemma 2.3, the Pfaffian-cubic/secant passage, refs; scan. Its "secant" is Sec Gr(2,6), char 0 |
| arXiv:math/9810153                         | Hulek–Sankaran, The geometry of Siegel modular varieties             | v2, 9 Feb 2000      | 9f253fffc4cce9e0   | partial: Klein-cubic passage (cites Adler for uniqueness of the cubic invariant); scan |
| arXiv:2409.02589                           | L. Yang, Geometric realizations of representations for PSL(2,𝔽_p)   | v3, 2 Sep 2026      | 3c546a5ce745f913   | partial: A₅·C₁₁ passage; scan for char-p reduction (none) |
| arXiv:2603.03413                           | Ottaviani, Some classical invariants …                               | v1, 3 Mar 2026      | 803f3bcb1a09655   | partial: §2, Lemma 2.2 through the V(J) secant passage |
| web:mukai-cubic-fourfolds-eleven-cusps     | Mukai, Cubic fourfolds with eleven cusps …                           | author's web PDF    | a066edf8ab4a0771   | partial: §2.1, Lemma 7  |
| web:adler-1999-msri35-invariants-sl2fq     | Adler, Invariants of SL₂(𝔽_q)·Aut(𝔽_q) acting on ℂⁿ (MSRI Publ. 35)  | SLMath library PDF  | 345cf7bddd62ec4f   | partial: keyword scan only |
| zbMATH 0754.20001                          | Adler, Cubic invariants for SL₂(F_q) (1992)                          | —                   | —                  | review only (zbMATH, G. E. Wall) |
| zbMATH 0863.14024                          | Adler–Ramanan, Moduli of abelian varieties, LNM 1644                 | —                   | —                  | review only (zbMATH, W. Kleinert): appendices on Γ(11) and the Hessian of a cubic threefold; no reduction mentioned |
| zbMATH 0405.14019, 0479.20017, 0479.20020  | Adler 1978 (Amer. J. Math.); Adler 1981 (two J. Algebra papers)      | —                   | —                  | abstract/metadata only (zbMATH record, no review text) |
| Adler, Invariants of PSL₂(𝔽₁₁) acting on ℂ⁵, Comm. Algebra 20 (1992) | as cited in Gross–Popescu's references                  | —                   | —                  | abstract/metadata only (citation in arXiv:math/9902017) |

Klein 1879 (*Ueber die Transformation elfter Ordnung*) and Vélu on X(11) were not consulted. See §4.

## 3. Queries

- Web search (standard): "Klein cubic threefold reduction mod 11 chordal cubic secant variety
  rational normal quartic"; "Adler "Klein cubic threefold" characteristic 11 PSL(2,11) invariant
  cubic"; "Gross Popescu (1,11) polarized abelian surfaces Klein cubic arXiv"; "PSL(2,11)
  five-dimensional representation reduction modulo 11 symmetric power binary quartics invariant
  cubic catalecticant"; ""Klein cubic" "characteristic 11" singular"; "Klein cubic threefold model
  over Z[(1+sqrt(-11))/2] A5-invariant cubic pencil Segre cubic Klein member sqrt(-11)"; "SL(2,p)
  half discrete series … reduction mod p Sym^{(p-3)/2} decomposition matrix Burkhardt"; "Adler
  "Invariants of PSL2(F11) acting on C5" Communications in Algebra 1992"; "Klein cubic threefold
  PSL(2,11) conic PG(2,11) twelve points hexacode deep holes A5 matching reduction"; ""secant
  variety" "rational normal quartic" cubic "PSL(2,11)" OR "PSL_2(11)" characteristic 11". None
  surfaced a source for K11 or sub-claims (b)–(c).
- zbMATH Open API (`api.zbmath.org/v1/document/_search`): `ti:"Klein cubic"` gave 4 results;
  `any:"Klein cubic threefold"` gave 7; `au:"Adler, Allan"` gave 21, all titles screened;
  `any:"chordal cubic"` gave 10, none relevant; `ti:"secant cubic"` gave 2, none relevant.
  `any:"Klein cubic" any:reduction` and `ti:"cubic threefold" any:"characteristic 11"` returned
  HTTP 404 with "successful access. No results found.", which is a true empty result and not an
  error.
- arXiv API: `abs:"Klein cubic"` and `abs:"chordal cubic"` failed with 503 and then "Rate
  exceeded". **Not covered.**
- Keyword scans of each cached text: `chordal|secant|characteristic 11|mod 11|reduction|
  catalecticant|rational normal|good reduction|Sym^4|binary quartic`.

## 4. Coverage gaps

These sources could not be accessed. That licenses nothing, and each remains an open gap.
- MathSciNet: NOT COVERED.
- arXiv full-text search: rate-limited.
- Adler 1978 (Amer. J. Math.) and Adler 1981 (J. Algebra 72): primary texts not read.
- Adler 1992 (Comm. Algebra 20): not read. It is the most likely place for a stray
  characteristic-11 remark.
- Adler–Ramanan LNM 1644, Appendices 3–5: not read; review only.
- Klein 1879 (Math. Ann.) and Vélu: not read.
- No source read states the mod-11 reduction of the 5-dimensional representation to Sym⁴.
- The forward-citation sweep of Debarre–Laface–Roulleau §4.5.2 was not done, so it is unknown
  whether anyone has corrected its "A₂".

## 5. Findings to carry forward

1. The DLR "type A₂" claim disagrees with the computed type A₁₀ (Tjurina length 11). Recheck the
   computation in a committed bundle before any manuscript sentence cites DLR.
2. If K11 enters the paper, frame it as new within this coverage, with "to our knowledge". Cite
   DLR or Okazaki–Yamauchi for the bad prime, Ottaviani §2 for the secant/catalecticant fact, and
   a modular-representation reference, still to be read, for the Sym⁴ reduction.
