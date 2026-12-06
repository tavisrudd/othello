# Literature audit

Scope: the related-work paragraph, the backup reference for the finite local condition at seven, the
root-number section, and the single priority sentence (ledger row N1). Earlier citations (Silverman,
Stacks Tag 0H4M, Zywina, the companion paper) are unchanged.

## Opening summary

No source was read at full text. Every source below was read at `partial` depth from a full-text
file, at the sections named, except Bloch–Kato (cited for the conjecture only, without a locator).
The priority sentence rests on a bounded search: forward citations of Buhler–Schoen–Top in three
citation graphs, five arXiv and two zbMATH Open queries, and the companion paper's audit of
2026-12-03. MathSciNet and Google Scholar were not reachable (NOT COVERED), so the sentence keeps
"to our knowledge".

Cache keys refer to the shared literature cache; SHA-256 in full.

## Source records

1. **Nizioł**, *On the image of p-adic regulators*, Invent. Math. 127 (1997) 375–400. `partial`:
   §1 opening (setting and the remark that Nekovář showed the factorization earlier via the de Rham
   conjecture), Corollary 3.1, Theorems 3.1 and 3.2 (statements), reference list; full text
   searched for restrictions on dimension, twist or p (none in the statements or standing
   assumptions). Author's posted file typeset as the published paper. Key `web:niziol-imagereg`,
   SHA-256 `f1a8c7e8585c36e071cb6bd349598a7a0ed7b6c58ae90428d20dbcbeb5ede846`. Use: Theorem 3.2,
   complete DVR of mixed characteristic with perfect residue field, X smooth projective over it,
   homologically trivial cycles with rational coefficients land in H^1_f. The dependence of its
   proof on her preprint [14] was not audited.
2. **Nekovář**, *p-adic Abel–Jacobi maps and p-adic heights*, The Arithmetic and Geometry of
   Algebraic Cycles (Banff, 1998), CRM Proc. Lecture Notes 24, AMS 2000, 367–379 (bibliographic data
   from the author's publication page; DOI 10.1090/crmp/024/18 from Crossref). `partial`: §1 (cycle
   class maps, (1.1)–(1.3)), §2.4–2.5, §3.0–3.4 (Theorem 3.1 and the remark crediting Nizioł).
   Author's PostScript `banff.ps` (SHA-256
   `87e299800e2e662bf55450b60735656fc5a89574816969e6d2968334da6f9aa8`), converted with ps2pdf;
   key `10.1090/crmp/024/18`, SHA-256 of the converted PDF
   `848c3f085e1eafd82accd25160b9417edcf4f0db0b014806f3d4182f1f2e11cb`. Use: Theorem 3.1(i), for
   X_v proper smooth over a finite extension of Q_p with potentially good reduction, the image of
   the p-adic Abel–Jacobi map lies in H^1_f. The text is a survey and says that proofs of new
   results are given elsewhere; part (i) is attributed also to Nizioł.
3. **Nekovář–Nizioł**, *Syntomic cohomology and p-adic regulators for varieties over p-adic
   fields*, arXiv:1309.7620v5. `partial`: §1.4 (Theorem B), §5.2 (Theorem 5.9, Remark 5.10).
   Key `arXiv:1309.7620`, SHA-256
   `97f319e286aa4cf5be1b9c8d100efd1ac779e985d91d8cd6b70e2a3d0870ebd0`. Consulted as a candidate
   backup and not cited: Theorem 5.9 gives H^1_st, which would need a further step to reach H^1_f.
4. **Buhler–Schoen–Top**, J. reine angew. Math. 492 (1997) 93–133 (pages from the scan's header).
   `partial`: abstract, §0 (pp. 93–97), §6 from its opening through Theorem 6.1, Criterion 6.2 with
   its proof, Example 6.8 and Remark 6.9 (pp. 114–116). Published version, GDZ scan; key
   `10.1515/crll.1997.492.93`, SHA-256
   `b8ee5a5780eea0122373dc1e64adee5315f22fb79f3c86f85d75fcf23e7e1609`. Read from a local tesseract
   OCR at 300 dpi (not cached); the statements used were checked against the OCR text only, not the
   page images. Use: family E_a attached to X_1(4); a degree-four isogeny E_{-3-a} -> E_a related to
   the Atkin–Lehner involution a -> -3-a (Remark 6.9); Griff^2 rank at least two for every a from
   t with t - 4/3 of positive valuation at 5, 73, 137 (Example 6.8); §0 states rank at least two
   for infinitely many a.
5. **Shnidman–Sweeting**, *Griffiths non-vanishing in families of triple products of curves*,
   arXiv:2612.00332v1 (30 Nov 2026). `partial`: abstract, §1 through Corollary C, the method
   sketch and reference list. Key `arXiv:2612.00332`, SHA-256
   `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`. Unrefereed. Use: Theorem B
   and Corollary C, over any number field K, rk Gr^1(E_u^3) >= 1 for 100% of u, ordered by height,
   for (u+3)y^2 = x(x-1)(x-u); method through primes of bad semistable reduction and tropical
   Ceresa classes. Their reference [5] is Buhler–Schoen–Top.
6. **Collino–Naranjo–Pirola**, *The Fano normal function*, J. Math. Pures Appl. 98 (2012) 346–366.
   `partial`, arXiv v3 text: abstract, §1 through Theorem 1.2, §2 notation. Published version not
   read. Key `10.1016/j.matpur.2012.01.006`, SHA-256
   `f54c8aa55ee4ef83200b05333295fd1692465cf672755278c82922aa57698452`. Use: Theorem 1.1(a),(b).
7. **Rohrlich**, *Variation of the root number in families of elliptic curves*, Compositio Math. 87
   (1993) 119–151 (journal data from the Numdam record and the Martin–Watkins reference list).
   `partial`: Proposition 2 statement (verified against the page image, p. 126) and Proposition 3
   statement. Numdam `CM_1993__87_2_119_0`; key `numdam:CM_1993__87_2_119_0`, SHA-256
   `482d30703f4bd3d1cb5b73463fce68553b2ac52b18bff450ed2fd331352e04ae`. Use: W_p(E) = (-1/p) for
   e = 2, 6 when p > 3 (Proposition 2(v)); W_p(E) = -1 for split multiplicative reduction
   (Proposition 3(iii)).
8. **Martin–Watkins**, *Symmetric powers of elliptic curve L-functions*, arXiv:math/0604095v2.
   `partial`: §4.1 conductor definitions, Table 1 setting, §4.3. Key `arXiv:math/0604095`, SHA-256
   `516f84e2eb35a29e2ece61922986a17ee50894f24e9763af0df230df98391c87`. Use: for p >= 5,
   w_m(p) = w_1(p) at multiplicative primes and w_m(p) = w_1(p)^{epsilon_m(Phi_p)/2} at additive
   potentially good primes, attributed by them to the first author's work using Rohrlich. The tame
   conductor values for m = 5 (6 for inertia of order 2 or 6, 4 for order 3) are computed here from
   their definition epsilon_m = m + 1 - beta_m. Published version not read.
9. **Newton–Thorne II**, Publ. Math. IHÉS 134 (2021) 117–152. `partial`, arXiv:2009.07180v2:
   abstract, §1 Theorem A. SHA-256
   `0f08214ebe03344c2e2851be76c49213dc4adf7928ff561610b674c423a2a6bf`. Use: Sym^n of a non-CM
   regular algebraic cuspidal representation of GL_2 is cuspidal automorphic on GL_{n+1}; the
   identification with L(Sym^5 E_u, s) follows the companion paper's Lemma 6.2.
10. **Bloch–Kato**, Grothendieck Festschrift I (1990) 333–400. Cited for the conjecture without a
    locator; not re-read for this use (the cached copy, key `10.1007/978-0-8176-4574-8_9`, was
    opened only at Corollary 3.8.4 while assessing the backup route, and that corollary is not
    cited).

## Search for the priority sentence (ledger row N1)

Seed: Buhler–Schoen–Top, DOI 10.1515/crll.1997.492.93; OpenAlex W1958130529.

| Service          | Citing count | Query                                                           |
|------------------|--------------|-----------------------------------------------------------------|
| OpenAlex         | 24 (23 listed by the `cites:` filter) | `works?filter=cites:W1958130529`        |
| Semantic Scholar | 28           | `paper/DOI:10.1515/crll.1997.492.93/citations`                  |
| Crossref         | 5            | `is-referenced-by-count`                                        |

The Semantic Scholar set (largest) and the OpenAlex list were screened by title, with the
discriminator "states a rank lower bound of two or more for a Griffiths or Selmer group across a
family". Only Shnidman–Sweeting (rank one) concerns a family-wide Griffiths bound. The counts
disagree, which is itself recorded: Crossref indexes few citations of this journal volume.
Shnidman–Sweeting is five days old; no forward citations were sought.

arXiv API queries (empty results were distinguished from errors by the presence of the query echo
title): `abs:"Griffiths group" AND abs:family AND abs:"elliptic"` (1 hit: Shnidman–Sweeting);
`abs:"Selmer" AND abs:"symmetric power" AND abs:family` (0); `abs:"Bloch-Kato Selmer" AND
abs:"rank at least"` (0); `abs:"symmetric fifth power"` (3, unrelated); `abs:"Griffiths" AND
abs:"rank at least two"` (1, unrelated). zbMATH Open: `Griffiths group rank family elliptic` (2:
Shnidman–Sweeting and one unrelated); `Selmer symmetric power elliptic family cycles` (none).

Verdict: not found within the audited scope. Coverage gaps: MathSciNet and Google Scholar NOT
COVERED.

## Surfaces carrying the priority sentence

Ledger row N1 (owner), the manuscript's related-work paragraph (verbatim quotation). The README
does not repeat it.
