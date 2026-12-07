# C1382: literature identification for referee round 1 (related-work additions)

Date: 2026-12-06. Paper: `papers/sym5-griffiths-density/`. Scope: identify, exactly, the works a
referee asked to be added to "Related work" and to the root-number and thin-set discussion, plus the
classical modular-curve facts requested by the supervisor (item f). This is attribution work, not an
absence claim; the Attribution and read-depth rules of `notes/literature-audit-conventions.md` apply.

## Opening summary

- Sources named: 21 (19 proposed for citation or recorded, 2 recorded only as context).
- Read depth counts: **full text: 0**; **partial: 11** (main theorems read in the arXiv or publisher
  text, sections listed per entry); **review only: 3** (zbMATH Open); **abstract/metadata only: 7**
  (including the Laga–Shnidman erratum and the Qiu–Zhang sequel, recorded but not proposed);
  **secondary only: 0** as a primary marker (Harris 1983, counted under abstract/metadata only, is
  additionally characterised through Otsubo's introduction; the chain is recorded in its entry).
- No item was read cover to cover. "Partial" here always means: abstract, the introduction up to and
  including the main theorem statements, plus any further section named in the entry.
- Bibliographic data for every entry comes from zbMATH Open API records (`api.zbmath.org/v1`),
  arXiv abstract metadata or the PDF title page, Crossref, OpenAlex, or the publisher page, as stated
  per entry. Nothing was supplied from memory.
- Drops / gaps: (1) Eskandari–Murty's JRMS 2021 paper is expository (publisher abstract) and is not
  recommended; their PAMS 2021 paper carries the non-torsion statement and is recommended instead.
  (2) Serre's books: only chapter-level pinpoints could be verified (no section number for thin sets).
  (3) Item (f)(4), the moduli description of the Fricke involution `(E,C) -> (E/C, E[N]/C)`, was not
  found stated in either consulted open source; see item (f).

Cache keys are those of `/tmp/persistent/tavis/lit-search` (`litcache.py get <key>`).

---

## (a) Ceresa and Gross–Schoen classes of specific curves and families

### a1. Laga–Shnidman, Ceresa cycles of bielliptic Picard curves — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1567.14009; arXiv PDF title page): Jef Laga and Ari Shnidman,
  "Ceresa cycles of bielliptic Picard curves", J. Reine Angew. Math. 821 (2025), 23–51,
  DOI 10.1515/crelle-2024-0102; arXiv:2312.12965.
- Read depth: **partial**. arXiv:2312.12965v2 (19 Dec 2024); abstract, §1 (Theorems 1.1, 1.3–1.5).
  Cache key `arXiv:2312.12965`, SHA-256 `b35be2eebd1a1ab99880483ce0f1c2d739b0b85c6a020584894e2cd7b11a9b91`
  (identical bytes to the v2 fetch made today). Published version not read.
- Characterisation: For the genus-three curves `C_t: y^3 = x^4 + 2t x^2 + 1`, the Ceresa cycle is
  torsion in the Chow group if and only if the point `(cuberoot(t^2-1), t)` is torsion on
  `y^2 = x^3 + 1` [Theorem 1.1], while a fixed multiple of the Ceresa cycle of every bielliptic
  Picard curve is algebraically trivial, so its image in the Griffiths group is always torsion
  [Theorem 1.5].
- BibTeX:
```bibtex
@article{LagaShnidmanBielliptic,
  author  = {Laga, Jef and Shnidman, Ari},
  title   = {Ceresa cycles of bielliptic {P}icard curves},
  journal = {J. Reine Angew. Math.},
  volume  = {821},
  year    = {2025},
  pages   = {23--51},
  doi     = {10.1515/crelle-2024-0102},
  eprint  = {2312.12965},
  archivePrefix = {arXiv}
}
```

### a2. Laga–Shnidman, Vanishing criteria for Ceresa cycles — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1587.14013; arXiv metadata): Jef Laga and Ari Shnidman,
  "Vanishing criteria for Ceresa cycles", Compos. Math. 161 (2025), no. 11, 3017–3043,
  DOI 10.1112/S0010437X25102790; arXiv:2406.03891. zbMATH also records an erratum, Compos. Math. 162
  (2026), no. 1, 276, DOI 10.1017/S0010437X26103030 (erratum: **abstract/metadata only**, its
  content not read; check before citing a statement it may touch).
- Read depth: **partial**. arXiv:2406.03891v2 (22 Jan 2025); abstract, §1 (Theorems A, B, C), and
  the statement of Theorem 4.1. Cache key `arXiv:2406.03891`, SHA-256
  `07ce53369c2bb9af56e552c0e93ae84a736c418ae23c2ad67703ef2f99ea8e6a` (identical bytes to today's v2
  fetch). Published version and erratum not read.
- Characterisation: If `H^3(J)^{Aut(C)}` vanishes the Ceresa cycle is torsion modulo rational
  equivalence, and if `H^0(J, Omega^3)^{Aut(C)}` vanishes it is torsion modulo algebraic equivalence
  conditionally on the Hodge conjecture [abstract; Theorems A and B]; for Picard curves
  `y^3 = x^4 + a x^2 + b x + c` the Ceresa cycle is unconditionally torsion in the Griffiths group
  [Theorem 4.1, using Schoen], and torsion in the Chow group exactly when an explicit point on an
  associated elliptic curve is torsion [Theorem C].
- BibTeX:
```bibtex
@article{LagaShnidmanVanishing,
  author  = {Laga, Jef and Shnidman, Ari},
  title   = {Vanishing criteria for {C}eresa cycles},
  journal = {Compos. Math.},
  volume  = {161},
  number  = {11},
  year    = {2025},
  pages   = {3017--3043},
  doi     = {10.1112/S0010437X25102790},
  eprint  = {2406.03891},
  archivePrefix = {arXiv}
}
```

### a3. Qiu–Zhang, vanishing of the modified diagonal cycle — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1548.14027): Congling Qiu and Wei Zhang, "Vanishing results in
  Chow groups for the modified diagonal cycles", Tunis. J. Math. 6 (2024), no. 2, 225–247,
  DOI 10.2140/tunis.2024.6.225; arXiv:2209.09736. A sequel exists (arXiv:2310.19707, "Vanishing
  results for the modified diagonal cycles II: Shimura curves", zbMATH arXiv record; **abstract/metadata
  only**, title and authors only; not proposed).
- Read depth: **partial**. arXiv:2209.09736v3 (30 Oct 2022); abstract, §1 (Theorems 1.2.1, 1.3.1).
  Cache key `arXiv:2209.09736`, SHA-256
  `b9af15c7ffa231db4a92eecbd8bf2703d3e77a84dd1738b5bcacff7084f2d945`. Published version not read.
- Characterisation: If `(H^1(X)^{⊗3})^G = 0` for `G = Aut(X)`, the Gross–Schoen modified diagonal
  cycle of the complex curve `X` vanishes in the Chow group with rational coefficients
  [Theorem 1.2.1], and this holds for infinitely many non-hyperelliptic curves, among them the
  Fricke–Macbeath curve [Theorem 1.3.1] and the Bring curve [abstract].
- BibTeX:
```bibtex
@article{QiuZhang,
  author  = {Qiu, Congling and Zhang, Wei},
  title   = {Vanishing results in {C}how groups for the modified diagonal cycles},
  journal = {Tunis. J. Math.},
  volume  = {6},
  number  = {2},
  year    = {2024},
  pages   = {225--247},
  doi     = {10.2140/tunis.2024.6.225},
  eprint  = {2209.09736},
  archivePrefix = {arXiv}
}
```

### a4. Eskandari–Murty, Fermat curves — INCLUDE the PAMS paper; DROP the JRMS paper

- **PAMS paper.** Bibliographic data (zbMATH Open Zbl 1471.14019): Payman Eskandari and V. Kumar
  Murty, "On the harmonic volume of Fermat curves", Proc. Amer. Math. Soc. 149 (2021), no. 5,
  1919–1928, DOI 10.1090/proc/15332.
  - Read depth: **review only** (zbMATH Open review by Inder Kaur). No arXiv version located in the
    zbMATH record; not fetched.
  - Characterisation (attributed to the reviewer, unverified against the paper): for `n` divisible by
    a prime greater than 7, the harmonic volume of the Fermat curve `F(n)` has infinite order, the
    proof combining the mixed Hodge structure on quadratic iterated integrals with Gross–Rohrlich's
    points of infinite order on Fermat Jacobians. The inference that this makes the Ceresa cycle of
    `F(n)` non-torsion modulo rational equivalence is the auditor's, through Harris's link between
    harmonic volume and the Abel–Jacobi image; the paper's own statement should be checked before
    the manuscript asserts it.
  - BibTeX:
```bibtex
@article{EskandariMurty,
  author  = {Eskandari, Payman and Murty, V. Kumar},
  title   = {On the harmonic volume of {F}ermat curves},
  journal = {Proc. Amer. Math. Soc.},
  volume  = {149},
  number  = {5},
  year    = {2021},
  pages   = {1919--1928},
  doi     = {10.1090/proc/15332}
}
```
- **JRMS paper.** Bibliographic data (zbMATH Open Zbl 1481.11060; publisher page
  `mathjournals.org/jrms/2021-036-004/2021-036-004-012.html`): Payman Eskandari and V. Kumar Murty,
  "On Ceresa cycles of Fermat curves", J. Ramanujan Math. Soc. 36 (2021), no. 4, 363–382.
  - Read depth: **abstract/metadata only** (publisher abstract and zbMATH summary).
  - Characterisation: by its abstract, an expository article on a recent result on non-triviality of
    Ceresa cycles of Fermat curves modulo rational equivalence. DROP: expository; cite the PAMS
    paper for the result.

### a5. Otsubo, Abel–Jacobi maps of Fermat Jacobians — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1236.14009): Noriyuki Otsubo, "On the Abel–Jacobi maps of
  Fermat Jacobians", Math. Z. 270 (2012), no. 1–2, 423–444, DOI 10.1007/s00209-010-0805-3;
  arXiv:1003.0357.
- Read depth: **partial**. arXiv:1003.0357v1 (1 Mar 2010); abstract and §1 including Theorem 1.1.
  Cache key `arXiv:1003.0357`, SHA-256
  `45fbf3a73a7bf021476fe4e343627b2b30afcc0a921335bf8d707ed97426de90`. Published version not read.
- Characterisation: For the Fermat curve of degree `N >= 4` and `1 <= k <= g-2`, Otsubo expresses the
  Abel–Jacobi image of `W_k - W_k^-` through special values of `3F2` and deduces that `k!(W_k - W_k^-)`
  is non-trivial modulo algebraic equivalence for `N <= 1000, k = 1` and for `N <= 8` and all `k`,
  with a criterion for non-torsion modulo algebraic equivalence [Theorem 1.1 (i), (ii)].
- BibTeX:
```bibtex
@article{Otsubo12,
  author  = {Otsubo, Noriyuki},
  title   = {On the {A}bel--{J}acobi maps of {F}ermat {J}acobians},
  journal = {Math. Z.},
  volume  = {270},
  number  = {1--2},
  year    = {2012},
  pages   = {423--444},
  doi     = {10.1007/s00209-010-0805-3},
  eprint  = {1003.0357},
  archivePrefix = {arXiv}
}
```

### a6. Harris, Homological versus algebraic equivalence in a Jacobian — INCLUDE

- Bibliographic data (zbMATH Open Zbl 0523.14006; PubMed Central record PMC393549): Bruno Harris,
  "Homological versus algebraic equivalence in a Jacobian", Proc. Natl. Acad. Sci. USA 80 (1983),
  no. 4, 1157–1158, DOI 10.1073/pnas.80.4.1157.
- Read depth: **abstract/metadata only** (PMC article page; the abstract was retrieved through a
  fetch tool that returned a paraphrase, not verbatim text; the PDF on PMC was behind a script
  interstitial and was not obtained). Also **secondary only** via Otsubo, arXiv:1003.0357v1, §1
  (partial, cached as above), which states that Harris computed numerically the harmonic volume of
  the Fermat quartic and showed `W_1 - W_1^-` is not algebraically trivial, and that Bloch then
  showed by an `l`-adic method that it is non-torsion modulo algebraic equivalence.
- Characterisation: Harris expresses the Abel–Jacobi-type invariant of `C - C^-` in the Jacobian
  through iterated integrals of holomorphic 1-forms and, from a numerical computation for the
  Fermat quartic, concludes that `C - C^-` is not algebraically equivalent to zero there [abstract;
  Otsubo §1]; non-torsion modulo algebraic equivalence is Bloch's later result (Otsubo §1, citing
  Bloch 1984, already `Bloch84`).
- BibTeX:
```bibtex
@article{Harris83,
  author  = {Harris, Bruno},
  title   = {Homological versus algebraic equivalence in a {J}acobian},
  journal = {Proc. Natl. Acad. Sci. USA},
  volume  = {80},
  number  = {4},
  year    = {1983},
  pages   = {1157--1158},
  doi     = {10.1073/pnas.80.4.1157}
}
```

## (b) Infinite Griffiths groups by other mechanisms

### b1. Nori, Algebraic cycles and Hodge theoretic connectivity — INCLUDE (with care)

- Bibliographic data (zbMATH Open Zbl 0822.14008): Madhav V. Nori, "Algebraic cycles and Hodge
  theoretic connectivity", Invent. Math. 111 (1993), no. 2, 349–373, DOI 10.1007/BF01231292.
- Read depth: **review only** (the zbMATH text is unsigned and written in the first person, so it is
  the author's summary). Also secondary statements in Albano–Collino §1 (partial, b2) and
  Schreieder §1 (partial, b5).
- Characterisation: If `Y` is the intersection of a smooth projective `X ⊂ P^m` with `h` general
  hypersurfaces of large degree and `ξ` is a codimension-`d` cycle on `X` with non-zero class and
  `d < dim Y`, the restriction of `ξ` to `Y` is not algebraically equivalent to zero, and more
  generally a restriction lying in Nori's `A_r CH^d(Y) ⊗ Q` forces vanishing of the class and an
  Abel–Jacobi condition on `ξ` [zbMATH summary, Theorems 1 and 2]. Nori 1993 does not itself state an
  infinite-dimensional Griffiths group in the summary read; Albano–Collino combine it with their
  theorem to get one (b2), and Schreieder credits it with non-torsion classes having trivial
  transcendental Abel–Jacobi invariants (Schreieder §1; secondary).
- BibTeX:
```bibtex
@article{Nori93,
  author  = {Nori, Madhav V.},
  title   = {Algebraic cycles and {H}odge theoretic connectivity},
  journal = {Invent. Math.},
  volume  = {111},
  number  = {2},
  year    = {1993},
  pages   = {349--373},
  doi     = {10.1007/BF01231292}
}
```

### b2. Albano–Collino, Griffiths group of the cubic sevenfold — INCLUDE

- Bibliographic data (zbMATH Open Zbl 0803.14022): A. Albano and A. Collino, "On the Griffiths group
  of the cubic sevenfold", Math. Ann. 299 (1994), no. 4, 715–726, DOI 10.1007/BF01459807;
  arXiv:alg-geom/9308001.
- Read depth: **partial**. arXiv:alg-geom/9308001v1 (3 Aug 1993); abstract, §1 (Theorems 1 and 2,
  Nori's theorem as quoted). Cache key `arXiv:alg-geom/9308001`, SHA-256
  `8bf44a2bc8c1de35e95580dbda764ca737ce13e4b51042a00d8329ee035364fe`. Published version not read.
- Characterisation: For a general cubic sevenfold the group of 3-cycles homologous to zero modulo
  algebraic equivalence is not finitely generated even after tensoring with `Q` [Theorem 1], and,
  with Nori's theorem, complete intersections `Y` in it have rational Griffiths group of
  codimension-4 cycles not finitely generated although the intermediate Jacobian `J^4(Y)` is zero
  [Theorem 2].
- BibTeX:
```bibtex
@article{AlbanoCollino94,
  author  = {Albano, A. and Collino, A.},
  title   = {On the {G}riffiths group of the cubic sevenfold},
  journal = {Math. Ann.},
  volume  = {299},
  number  = {4},
  year    = {1994},
  pages   = {715--726},
  doi     = {10.1007/BF01459807},
  eprint  = {alg-geom/9308001},
  archivePrefix = {arXiv}
}
```

### b3. Rosenschon–Srinivas, Griffiths group of the generic abelian 3-fold — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1222.14010): Andreas Rosenschon and V. Srinivas, "The Griffiths
  group of the generic abelian 3-fold", in: V. Srinivas (ed.), Cycles, motives and Shimura varieties
  (Mumbai, 2008), Tata Inst. Fund. Res. Stud. Math. 21, Narosa / TIFR, New Delhi, 2010, 449–467,
  ISBN 978-81-8487-085-5. (zbMATH's year field is 2011; its source line says 2010. Totaro's
  bibliography, arXiv:1502.02071v1 ref. [17], also gives 2010 with publisher "Tata Inst. Fund. Res.,
  Mumbai".)
- Read depth: **review only** (zbMATH Open review by Werner Kleinert).
- Characterisation (attributed to the reviewer, unverified against the paper): for the generic
  principally polarized complex abelian threefold `A`, `Griff^2(A) ⊗ Z/l` is infinite for all but
  finitely many primes `l` [Theorem 1.2 as quoted in the review], the Ceresa cycle of the generic
  genus-3 Jacobian having non-zero image in `Griff^2 ⊗ Z/l` for almost all `l` [Theorem 1.1 as
  quoted].
- BibTeX:
```bibtex
@incollection{RosenschonSrinivas,
  author    = {Rosenschon, Andreas and Srinivas, V.},
  title     = {The {G}riffiths group of the generic abelian 3-fold},
  booktitle = {Cycles, motives and {S}himura varieties},
  editor    = {Srinivas, V.},
  series    = {Tata Inst. Fund. Res. Stud. Math.},
  volume    = {21},
  publisher = {Narosa Publishing House / Tata Institute of Fundamental Research},
  address   = {New Delhi},
  year      = {2010},
  pages     = {449--467}
}
```

### b4. Totaro, Complex varieties with infinite Chow groups modulo 2 — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1332.14011): Burt Totaro, "Complex varieties with infinite Chow
  groups modulo 2", Ann. of Math. (2) 183 (2016), no. 1, 363–375, DOI 10.4007/annals.2016.183.1.7;
  arXiv:1502.02071. (The prompt's "Annals 2016" is right; volume is 183.)
- Read depth: **partial**. arXiv:1502.02071v1 (6 Feb 2015); introduction (Corollaries 0.1, 0.2),
  §1 opening, Theorem 3.1 statement and opening of its proof, bibliography. Cache key
  `arXiv:1502.02071`, SHA-256 `0616b83fa519c7099a475e8d8f55596f015cd8a6cbfa2faaea0b6adbbc12db07`
  (already cached and recorded in `literature-audit.md`). Published version not read.
- Characterisation: For a very general principally polarized complex abelian threefold `A`,
  `CH^2(A)/l` is infinite for every prime `l` including `l = 2` [Theorem 3.1], proved by pulling
  back Ceresa cycles along infinitely many isogenies following Nori's strategy [introduction; proof
  of Theorem 3.1].
- BibTeX:
```bibtex
@article{Totaro16,
  author  = {Totaro, Burt},
  title   = {Complex varieties with infinite {C}how groups modulo 2},
  journal = {Ann. of Math. (2)},
  volume  = {183},
  number  = {1},
  year    = {2016},
  pages   = {363--375},
  doi     = {10.4007/annals.2016.183.1.7},
  eprint  = {1502.02071},
  archivePrefix = {arXiv}
}
```

### b5. Schreieder, Infinite torsion in Griffiths groups — INCLUDE

- Bibliographic data (zbMATH Open API record, no Zbl number yet): Stefan Schreieder, "Infinite
  torsion in Griffiths groups", J. Eur. Math. Soc. (JEMS) 27 (2025), no. 6, 2571–2601,
  DOI 10.4171/JEMS/1419; arXiv:2011.15047.
- Read depth: **partial**. arXiv:2011.15047v4 (28 Jan 2022); abstract and §1 through Theorem 1.1.
  Cache key `arXiv:2011.15047`, SHA-256
  `d550b5209873c2176b392b87d56e340fb0698bed7434e2c4ebfd17b935e28372`. Published version not read.
- Characterisation: Using refined unramified cohomology, Schreieder shows that for the Jacobian `JC`
  of a very general plane quartic and a very general Enriques surface `X`, `Griff^3(X × JC)` has
  infinite 2-torsion [Theorem 1.1], so torsion in Griffiths groups need not be finitely generated
  [abstract].
- BibTeX:
```bibtex
@article{Schreieder25,
  author  = {Schreieder, Stefan},
  title   = {Infinite torsion in {G}riffiths groups},
  journal = {J. Eur. Math. Soc. (JEMS)},
  volume  = {27},
  number  = {6},
  year    = {2025},
  pages   = {2571--2601},
  doi     = {10.4171/JEMS/1419},
  eprint  = {2011.15047},
  archivePrefix = {arXiv}
}
```

## (c) Root numbers of symmetric powers

### c1. Dummigan–Martin–Watkins — INCLUDE

- Bibliographic data (zbMATH Open Zbl 1191.11020; publisher PDF title page; OpenAlex): Neil Dummigan,
  Phil Martin and Mark Watkins, "Euler factors and local root numbers for symmetric powers of
  elliptic curves", Pure Appl. Math. Q. 5 (2009), no. 4 (Special issue in honor of John Tate, part
  1), 1311–1341, DOI 10.4310/PAMQ.2009.v5.n4.a5.
- Read depth: **partial**. Publisher PDF (International Press, open full text located via
  OpenAlex); abstract, §1 (pp. 1311–1313), section headings, statements of Propositions 7.1, 8.2
  and 9.2. Cache key `10.4310/PAMQ.2009.v5.n4.a5`, SHA-256
  `2117e594cb278522034646bcde9eb533139eac3ba08e23d2fc40c6f40f059d13`.
- Characterisation: For an elliptic curve over a finite extension of `Q_p` they compute the Euler
  factor and local root number of `Sym^n` for every `n >= 1` and every reduction type [abstract;
  §1, pp. 1312–1313]: the local sign is `+1` for all even `n` [Proposition 7.1], and for odd `n` it
  is typically expressed through the local sign of `E` itself, for example
  `W(σ_n) = W(σ)^{(n+1)/2}` in the cases of Proposition 9.2; archimedean factors are not treated
  there (they refer to Deligne's table) [§1, p. 1312].
- BibTeX:
```bibtex
@article{DummiganMartinWatkins,
  author  = {Dummigan, Neil and Martin, Phil and Watkins, Mark},
  title   = {Euler factors and local root numbers for symmetric powers of elliptic curves},
  journal = {Pure Appl. Math. Q.},
  volume  = {5},
  number  = {4},
  year    = {2009},
  pages   = {1311--1341},
  doi     = {10.4310/PAMQ.2009.v5.n4.a5}
}
```

## (d) Bertolini–Darmon–Prasanna 2017 (`BDP17`): infinite rank? — NO

- Bibliographic data: as already in `refs.bib` (`BDP17`), DOI 10.1515/crelle-2014-0150.
- Read depth: **partial** (targeted). Author-hosted Crelle PDF, cache key `10.1515/crelle-2014-0150`,
  SHA-256 `c6346dc8eff7ad1e01f3146e971bc7efd4dd73c6b149a51fba0a1a32aa63383c`. Read: introduction
  (Theorem 1, pp. 23–24), §5.1 (Theorems 5.1.1–5.1.2, p. 48), plus a whole-text search for
  `infinite`, `rank`, `infinitely many`, `not finitely generated`, `infinite-dimensional`.
- Finding: the paper states **no** infinite-rank or infinite-dimension statement for a Griffiths group
  or Chow group. Every hit for "infinite" refers to infinite families of varieties or motives;
  verbatim, p. 24: "there exists an explicit infinite family of varieties F_K of increasing dimension
  (or more precisely, an infinite family of irreducible motives) for which a part of the refined BB
  conjecture can be verified", and p. 24: "the theorem, which applies to an infinite set of varieties
  of unbounded dimension". Rank statements are lower bounds of one: p. 48, "Theorem 5.1.1. We have
  rank Gr^2(W_2/K) ≥ 1" and "In particular, rank Gr^3(X_{2,2}) ≥ 1" (Theorem 5.1.2). The only
  "not finitely generated" is the title of Clemens's paper in the bibliography. Theorem 1 (p. 23)
  asserts that the two generalized Heegner cycles are non-zero in the top graded piece of the
  coniveau filtration. The current manuscript wording ("non-torsion ... [Theorem 1]") is consistent
  with this; do not attribute infinite rank to BDP17.

## (e) Thin sets and "100% of a one-parameter family"

### e1. Serre, Topics in Galois Theory — INCLUDE (chapter pinpoint only)

- Bibliographic data (zbMATH Open Zbl 0746.12001 and Zbl 1128.12001; Crossref chapter record
  DOI 10.1201/b10588-4): Jean-Pierre Serre, Topics in Galois Theory, notes written by Henri Darmon,
  Research Notes in Mathematics 1, Jones and Bartlett, Boston, 1992 (xvi+117 pp.); second edition,
  A K Peters, Wellesley, MA, 2007 (xvi+120 pp.), ISBN 978-1-56881-412-4. Second edition Chapter 3,
  "Hilbert's irreducibility theorem", pp. 19–34 (Crossref, DOI 10.1201/b10588-4).
- Read depth: **abstract/metadata only** (zbMATH review by H. Opolka quoting the foreword: "Chapter 3
  is devoted to the Hilbert irreducibility theorem and its connection with weak approximation and the
  large sieve inequality"; Crossref chapter record). The section where thin sets are defined could not
  be verified; cite "Chapter 3" only.
- BibTeX:
```bibtex
@book{SerreTopicsGalois,
  author    = {Serre, Jean-Pierre},
  title     = {Topics in {G}alois Theory},
  edition   = {Second},
  note      = {Notes written by Henri Darmon},
  series    = {Research Notes in Mathematics},
  volume    = {1},
  publisher = {A K Peters},
  address   = {Wellesley, MA},
  year      = {2007}
}
```

### e2. Serre, Lectures on the Mordell–Weil Theorem — INCLUDE (chapter pinpoint only)

- Bibliographic data (zbMATH Open Zbl 0676.14005, Zbl 0863.14013; Crossref chapter records
  10.1007/978-3-663-14060-3_9 and 10.1007/978-3-663-10632-6_9): Jean-Pierre Serre, Lectures on the
  Mordell–Weil Theorem, translated and edited by Martin Brown from notes by Michel Waldschmidt,
  Aspects of Mathematics E15, Friedr. Vieweg & Sohn, Braunschweig, 1989 (x+218 pp.); third edition
  1997. Chapter 9, "Hilbert's Irreducibility Theorem", pp. 121–136 (both printings, per Crossref).
- Read depth: **abstract/metadata only** (zbMATH review: "The problem of lifting rational points
  under morphisms is introduced with the notion of thin sets and Hilbert's irreducibility theorem";
  Crossref chapter records). zbMATH title field, verbatim: "Lectures on the Mordell-Weil theorem.
  Transl. and ed. by Martin Brown from notes by Michel Waldschmidt". Section number for thin sets not
  verified.
- BibTeX:
```bibtex
@book{SerreMordellWeil,
  author    = {Serre, Jean-Pierre},
  title     = {Lectures on the {M}ordell--{W}eil Theorem},
  series    = {Aspects of Mathematics},
  volume    = {E15},
  publisher = {Friedr. Vieweg \& Sohn},
  address   = {Braunschweig},
  year      = {1989},
  note      = {Translated and edited by Martin Brown from notes by Michel Waldschmidt},
  doi       = {10.1007/978-3-663-14060-3}
}
```

Recommendation: either book supports the term "thin set"; `SerreTopicsGalois` Chapter 3 is the
usual reference. Cite at chapter level.

### e3. Smith, 2^∞-Selmer groups and Goldfeld's conjecture — INCLUDE (example of a 100% result)

- Bibliographic data (arXiv abstract page, arXiv:1702.02325, latest v2, 7 Jun 2017, no journal
  reference listed): Alexander Smith, "2^∞-Selmer groups, 2^∞-class groups, and Goldfeld's
  conjecture".
- Read depth: **abstract/metadata only** (arXiv abstract page via a fetch tool, quoted in segments).
- Characterisation: For `E/Q` with full rational 2-torsion and no rational cyclic subgroup of order
  four, the `2^∞`-Selmer groups of the quadratic twists `E^d` have the distribution predicted by
  Delaunay's heuristic, and among the twists with `|d| < N` the number with rank at least two is
  `o(N)` [abstract]. This is a "100% of a one-parameter family ordered by parameter size" statement
  (the parameter being the twisting discriminant `d`).
- BibTeX:
```bibtex
@misc{Smith17,
  author        = {Smith, Alexander},
  title         = {$2^\infty$-{S}elmer groups, $2^\infty$-class groups, and {G}oldfeld's conjecture},
  year          = {2017},
  eprint        = {1702.02325},
  archivePrefix = {arXiv},
  note          = {Version 2}
}
```
- The Shnidman–Sweeting papers already in `refs.bib` remain the closest examples (Remark 13.6 and
  Corollary C as quoted in the manuscript). No further one-parameter-family example was identified
  exactly within the effort bound.

## (f) Classical facts on `X_0(N)` (supervisor request)

Sources:

- **Milne.** J. S. Milne, Modular Functions and Modular Forms (Elliptic Modular Curves), course notes,
  version 1.31, March 22, 2017, 134 pp., `www.jmilne.org/math/` (bibliographic data from the PDF title
  page, which supplies its own BibTeX). Read depth: **partial**: pp. 37–38 (Theorem 2.22,
  Example 2.23), pp. 87–88 (§6), p. 95 (§7), pp. 98–100 (§8), plus whole-text term searches. Cache key
  `milne:MF-v1.31`, SHA-256 `977f06a4e838c43c77a7c9398c090789e60d67f64e013e1dcd9bcce0e0c27b8d`.
  PDF page numbers equal printed page numbers.
- **Stein.** William Stein, Modular Forms, a Computational Approach, with an appendix by Paul E.
  Gunnells, Graduate Studies in Mathematics 79, AMS, 2007 (zbMATH Open Zbl 1110.11015). Version read:
  the author's online PDF (`wstein.org/books/modform/stein-modform.pdf`, PDF creation date
  2009-04-20, 282 pp.), not the printed book; page numbers are those printed in that PDF. Read depth:
  **partial**: §6.1 pp. 92–93, §10.5 p. 183. Cache key `stein:modform-2009-online`, SHA-256
  `b50e81d48d2fb794948414fee625d1d3ca19c191a87430ca38c8713c8f466b75`.

Pinpoints:

1. **Index.** Milne §6, p. 87: `ν = (Γ̄(1) : Γ̄_0(N)) = (Γ(1) : Γ_0(N)) = N ∏_{p|N} (1 + 1/p)`, and
   p. 88: "The curve X_0(N) is a covering of X(1) of degree ν". Stein §6.1, p. 93: "µ_0(N) is the
   index of Γ_0(N) in SL_2(Z)" with `µ_0(N) = ∏_{p|N} (p^{v_p(N)} + p^{v_p(N)-1})` (p. 92). For
   `N = 3` both give 4 (auditor's arithmetic).
2. **Moduli.** Milne §8, p. 99, Lemma 8.5: `z ↦ (C/Λ(z,1), Λ(z,1/N)/Λ(z,1))` induces a bijection
   `Γ_0(N)\H → E_{0,N}(C)` (isomorphism classes of pairs `(E,S)`, `S` cyclic of order `N`); p. 100,
   Theorem 8.6: for `N` prime to the characteristic of `k`, the moduli problem `E_{0,N}` has a
   solution `(M, α)` over `k`; over `Q`, `M` is canonically `Y_0(N)_Q` and the map is
   `(E,S) ↦ (j(E), j(E/S))`. Milne §8, p. 98 (definitions, p. 97–98) distinguishes fine and coarse
   moduli varieties. Note: Theorem 8.6 is stated with a proof sketch ("it is possible to prove...").
3. **Smooth projective; genus.** Milne §7, p. 95: `X_0(N)_C` is the unique complete nonsingular
   curve with function field `C(j(z), j(Nz))`, and the canonical model `X_0(N)_Q` over `Q` is
   constructed there as a complete regular curve. Genus: Milne Theorem 2.22, p. 37 gives
   `g = 1 + m/12 - ν_2/4 - ν_3/3 - ν_∞/2`, but Milne does not list `ν_2, ν_3` for `Γ_0(N)` (p. 88
   defers to Shimura 1971, p. 25). Stein §6.1, p. 92 gives `g_0(N) = 1 + µ_0/12 - µ_{0,2}/4 -
   µ_{0,3}/3 - c_0/2` with explicit `µ_{0,2}, µ_{0,3}, c_0` (formulas stated without proof, citing
   Diamond–Shurman Ch. 3). For `N = 3`: `µ_0 = 4`, `µ_{0,2} = 0`, `µ_{0,3} = 1`, `c_0 = 2`, so
   `g_0(3) = 0` (auditor's arithmetic; neither source states `g_0(3) = 0` explicitly).
4. **Fricke involution.** **Not found** in either source in the moduli form `(E,C) ↦ (E/C, E[N]/C)`.
   Stein §10.5, p. 183 defines `W_N` only as the operator `f ↦ N^{(2-k)/2} f|[w_N]_k` with
   `w_N = (0 -1; N 0)`; Milne has no Fricke/Atkin–Lehner passage (term search). Auditor's inference,
   not a sourced pinpoint: Milne Theorem 6.1 (p. 88) says `F_N(X,Y)` is symmetric for `N > 1`, so
   `(x,y) ↦ (y,x)` defines an involution of the canonical model which, via Theorem 8.6, sends
   `(j(E), j(E/S))` to `(j(E/S), j(E))`, consistent with `(E,S) ↦ (E/S, E[N]/S)`. A direct source
   (for example Diamond–Shurman, or Ogg/Atkin–Lehner) remains an open gap.

BibTeX:
```bibtex
@misc{MilneMF,
  author = {Milne, James S.},
  title  = {Modular Functions and Modular Forms (v1.31)},
  year   = {2017},
  note   = {Course notes, available at www.jmilne.org/math/}
}
@book{SteinModForms,
  author    = {Stein, William},
  title     = {Modular Forms, a Computational Approach},
  note      = {With an appendix by Paul E. Gunnells},
  series    = {Graduate Studies in Mathematics},
  volume    = {79},
  publisher = {American Mathematical Society},
  address   = {Providence, RI},
  year      = {2007}
}
```
(Publisher and place from the zbMATH source line: "Providence, RI: American Mathematical Society
(AMS) (ISBN 0-8218-3960-8/hbk). xv, 268 p. (2007)". Page pinpoints refer to the online PDF and may
differ from the print edition.)

## Coverage statement

- Searched and consulted: zbMATH Open API, arXiv API and abstract pages (the API was rate-limited
  for several queries; affected lookups were resolved through zbMATH's arXiv links instead), arXiv
  PDFs, Crossref, OpenAlex, publisher pages (International Press, mathjournals.org), PubMed Central.
- Could not access: Harris 1983 PDF (PMC script interstitial); Springer and Taylor & Francis
  tables of contents for the Serre books (authentication redirect / 404); full text of Eskandari–Murty
  PAMS and Rosenschon–Srinivas (not attempted beyond records); Laga–Shnidman erratum text.
  MathSciNet and Google Scholar: NOT COVERED.
