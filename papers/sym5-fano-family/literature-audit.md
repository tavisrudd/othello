# Literature audit: Selmer Rank in a Symmetric Fifth-Power Family

This file is the paper's literature audit. It is excluded from export (`papers/repositories.toml`)
and linked from the card as `notes/C1357/literature-audit.md`. The 15 December 2026 comparison is in notes/C1641/screen.org.
Zero of nine sources were read in full. The comparison concerns Cadoret’s specialization theorems and the division-degree argument. No new absence claim is made. The earlier records follow unchanged.

# Round 3 (6 December 2026)

Scope: content added since round 2 — the descent to X_0(3) (`thm:zline`, rank at least two over
Q(sqrt delta(z))), the local lemma H^1_g = H^1_f at seven for every reduction type
(`lem:local-seven`), the Fricke section, the root-number section with the parity prediction, the
paragraph citing the companion Griffiths-tower paper — and a re-check of ledger row N1 against an
extended search.

## Opening summary

Zero sources were read at full text. Seven were read at `partial` depth (sections named below),
two `secondary only`, three `abstract/metadata only`. The extended search found a pre-emption of
the Griffiths half of ledger row N1: Shnidman–Sweeting, arXiv:2612.00336v1 (30 November 2026),
Theorem C, proves dim Gr_1(E^3 over Q-bar) ⊗ Q = ∞ for 100% of t in a one-parameter family. N1 as
worded no longer holds. A correction is proposed below; N1 itself is not changed here. The
manuscript's verbatim quotation of N1 was removed, and the new result is cited in the related-work
paragraph. MathSciNet and Google Scholar NOT COVERED; one zbMATH Open query returned a server
error (NOT COVERED for that query).

## Source records (round 3)

1. **Shnidman–Sweeting**, *Nonvanishing of modified diagonal classes via semistable reduction*,
   arXiv:2612.00336v1 (30 Nov 2026). `partial`: abstract, §1 through Proposition D (Theorem A,
   Corollary B, Theorem C and the sentence "100% of t ∈ Q (ordered by height) satisfy all three
   conditions"), §13 opening with Theorems 13.1 and 13.2 (statements), reference list. Key
   `arXiv:2612.00336`, SHA-256 `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7`.
   Unrefereed. Use: for E: y^2 = x(x-1)(x-1+t), t ∈ Q, under (a) some prime q > 2 with
   v_q(t) > 0, (b) 2-adic image I + 2Mat_2(Z_2), (c) some prime p ≡ ±5 (mod 12) with
   v_p(t-1) > 0, dim_Q Gr_1(E^3_{Q-bar}) ⊗ Q = ∞ (Theorem 13.2 = Theorem C). Theorem 13.1:
   pullback of the Ceresa cycle of a genus-three plane curve has infinite order in Gr_1(E_d^3) over
   K = Q(t). The classes for Theorem C are defined over number fields varying in the 2-power isogeny
   class (auditor reading of §13 opening, proof not read). Its reference list does not include
   Buhler–Schoen–Top, which is why no citation graph surfaced it.
2. **Garai–Jha–Shekhar**, *p-parity conjecture for Panchishkin Galois representations*,
   arXiv:2611.08316v1 (5 Nov 2026). `partial`: Theorem 1.4 and §6.3.3 statement re-read here;
   the fuller read (abstract, §1, Example 6.3.4, Remark 6.5, §7) is recorded in
   `notes/C1369/report.org`. Key `arXiv:2611.08316`, SHA-256
   `fd24277a0b7e7beb76a5a68387052539c1b8ae14cd7c4ab3a3ab699300298496`. Unrefereed. Use: relative
   p-parity for symplectic self-dual, pure, Panchishkin V_1, V_2 with A_1[π] ≅ A_2[π] compatible
   with A^-, assuming S_BK(A_1/Q_∞)^∨ Λ-torsion with μ = 0; §6.3.3: (Sym^{2k+1} V_p E_m)(-k),
   p > 2k+1, E_1, E_2 p-ordinary over Q with E_1[p] ≅ E_2[p], satisfy the structural hypotheses.
   Cited at the parity prediction.
3. **Nekovář**, Banff survey (record 2 of round 2; key `10.1090/crmp/024/18`, SHA-256
   `848c3f085e1eafd82accd25160b9417edcf4f0db0b014806f3d4182f1f2e11cb`). `partial`, now extended to
   §3.0–3.3 and §3.9 and the reference list. Use: Theorem 3.1(ii), for X_v proper smooth over a
   finite extension of Q_p, Im(cl) ⊆ H^1_st = H^1_g, and H^1_st = H^1_f if the p-adic purity
   conjecture for the monodromy filtration holds; §3.2: that conjecture "is known to hold (for all
   V^j and all v) for abelian varieties" [Sa]. Hence `lem:local-seven` is a case of the survey's
   statements for E'^5 (auditor inference: apply to H^5(E'^5)(3) and project). The survey says its
   proofs are given elsewhere. Now credited before the lemma and in the introduction.
4. **T. Saito**, *Modular forms and p-adic Hodge theory*, Invent. Math. 129 (1997) 607–620
   (bibliographic data from the Banff reference list). `secondary only`, through Banff §3.2
   (partial, above). Not cited.
5. **O. Hyodo**, H^1_g = H^1_st. `secondary only`, through Banff §3.9 (partial). Not cited.
6. **Nekovář–Nizioł**, arXiv:1309.7620v5 (22 Sep 2016; arXiv lists journal-ref "Algebra Number
   Theory 10 (2016) 1695-1790", DOI 10.2140/ant.2016.10.1695). `partial`: abstract, §1 items (1)–(4)
   (definition of H^*_st as Ext in the category of (potentially) semistable representations),
   §1.4 Theorem B, Theorem 5.9 and Remark 5.10. Key `arXiv:1309.7620`, SHA-256
   `97f319e286aa4cf5be1b9c8d100efd1ac779e985d91d8cd6b70e2a3d0870ebd0`. The paper's bibliography
   cites the published version with the v5 numbering; the published version was not read, so the
   numbering is checked against v5 only (v5 postdates acceptance as it carries the journal-ref).
   Use as cited: Theorem 5.9 (regulators factor through H^1_st) and Remark 5.10 (the image is de
   Rham, hence potentially semistable).
7. **Raskind–Xarles**, arXiv:math/0601401v1. `partial`: abstract, §2 from Remark 12 through
   Corollary 14 and Definition 15. Key `arXiv:math/0601401`, SHA-256
   `8bd4d9ee905d93ee3fbc4ea98456b12e10dd39c41cd4f358f640630090d5fab2`. Use: Theorem 13
   (Faltings): for X smooth projective, the étale Abel–Jacobi image of CH^j(X)_hom lies in H^1_g;
   stated without proof, as "essentially due to Faltings". Published as Trans. Amer. Math. Soc.
   359 (2007) 6057–6077, DOI 10.1090/s0002-9947-07-04246-8 (Crossref record, consulted); the
   published version was not read, so the bibliography now cites v1 for the numbering and notes the
   publication.
8. **Bloch–Kato**, cached copy, key `10.1007/978-0-8176-4574-8_9`, SHA-256
   `ec89c6436c7e16580791eddd562c8c04a12442d8a8484f8ac75c5ea8dc04f5e5` (scan, pdftotext).
   `partial`: Proposition 3.8, Corollary 3.8.4, Example 3.9 (table for Q_p(r)), Example 3.10.1
   (statement). Use: codimension of H^1_f in H^1_g equals dim D_cris(V^*(1))^{φ=1}; the finite
   subgroup of H^1(K, Q_p(1)) is the unit part. The statements were checked against the OCR text.
9. **Helfgott**, *On the behaviour of root numbers in families of elliptic curves*,
   arXiv:math/0408141v3 (29 May 2009). `partial`: abstract, §1.1, §2.2 (Hypotheses A1, A2, B1, B2,
   with the status as of v3: B2 known in degree ≤ 3 and for products of four linear factors),
   §2.3 Main Theorems 1–2, the closing discussion of §7 (p. 48). Key `arXiv:math/0408141`
   (cached in this round), SHA-256
   `354e4e322958ab213f1e6fbdf5bade4dd98354e9d92c2e9864b7be4f19a94b4d`. No journal reference found
   in the arXiv record. Use: Main Theorem 2 (A2(B_E), B2(M_E)): a family with a place of
   multiplicative reduction has average root number zero over Q. It concerns W(E(t)), not
   W(Sym^5 E(t)); the paper cites it only as context. Finding: the manuscript's former sentence
   "no such theorem is available for quartic forms" was too broad, since B2 is known for products
   of four distinct linear forms (Green–Tao, per Helfgott §2.2, `secondary only`). It was replaced
   by "we do not prove it" and the Helfgott citation.
10. **Lilienfeldt**, *Heegner cycles in Griffiths groups of Kuga-Sato varieties*, arXiv:2107.06731v3
    (journal-ref Math. Res. Lett. 31 (2024) 459–509, from the arXiv API). `abstract/metadata only`
    (arXiv API). Infinite rank of the Heegner subgroup of the Griffiths group of a fixed Kuga–Sato
    variety; not a family of powers of elliptic curves. Not cited.
11. **Favero–Iliev–Katzarkov**, arXiv:1212.2608v1. `abstract/metadata only` (arXiv API).
    Griffiths groups of general Fano manifolds of Calabi–Yau type (Voisin, Albano–Collino). Very
    general complex members, not rational members of a family. Not cited.
12. **Gao–Zhang**, *Rank of normal functions and Betti strata*, arXiv:2601.11805v2.
    `abstract/metadata only` (arXiv API). Ranks of normal functions; no Selmer or Griffiths rank
    bound for rational members. Not cited.

Unchanged from round 2 and reused without re-reading: Nizioł, Buhler–Schoen–Top, Shnidman–Sweeting
arXiv:2612.00332, Collino–Naranjo–Pirola, Rohrlich, Martin–Watkins, Newton–Thorne (records below).

## Searches (round 3, 6 December 2026)

arXiv API (`export.arxiv.org/api/query`; an empty result was distinguished from an error by the
presence of `opensearch:totalResults`):

| Query (verbatim)                                                                      | Total | Members promoted                       |
|---------------------------------------------------------------------------------------|-------|----------------------------------------|
| `au:Helfgott AND ti:"root number"`                                                    | 3     | math/0408141 (record 9)                |
| `abs:"root number" AND abs:Chowla AND abs:"binary"`                                   | 0     | —                                      |
| `abs:"Selmer" AND abs:"symmetric power" AND abs:"quadratic twist"`                    | 0     | —                                      |
| `abs:"Griffiths group" AND abs:"quadratic twist"`                                     | 0     | —                                      |
| `abs:"Griffiths group" AND abs:"elliptic"`                                            | 5     | 2612.00336, 2107.06731, 1212.2608      |
| `abs:"Bloch-Kato" AND abs:"Selmer" AND abs:"symmetric power" AND abs:"family"`        | 0     | —                                      |
| `abs:"Abel-Jacobi" AND abs:"Selmer" AND abs:"density"`                                | 0     | —                                      |
| `abs:"Ceresa" AND abs:"family" AND abs:"rank"`                                        | 2     | 2601.11805 (2612.00332 already held)   |
| `abs:"Selmer" AND abs:"symmetric" AND abs:"quadratic twist" AND abs:"cycle"`          | 0     | —                                      |
| `abs:"Fano surface" AND abs:"Selmer"`                                                 | 0     | —                                      |

The fifth row's remaining member, math/9910113 (Bloch's conjecture, Deligne cohomology), was
screened out by title. Discriminator for promotion: the title or abstract states a lower bound on
a Griffiths, Chow or Selmer rank for members of a family, or a parity or root-number result for a
symmetric power or a family.

zbMATH Open API (`api.zbmath.org/v1/document/_search`): `Griffiths group infinite elliptic curve`
(10 results, screened by title with the same discriminator; members bearing on N1 are
2612.00336 and 2612.00332, already promoted; "Some abelian threefolds with nontrivial Griffiths
group" (1991) concerns individual threefolds, rank one, title only); `parity Selmer symmetric power`
(1, plus/minus Selmer groups, off-topic); `Selmer rank quadratic twist cycles` (API status "No
results found"); `Selmer symmetric power elliptic family cycles` (HTTP 502 proxy error: NOT
COVERED for that query).

Citation graph refresh for the N1 seed (Buhler–Schoen–Top, DOI 10.1515/crll.1997.492.93, OpenAlex
W1958130529), each service recorded separately:

| Service          | Citing count | Query                                                           |
|------------------|--------------|-----------------------------------------------------------------|
| OpenAlex         | 23           | `works?filter=cites:W1958130529`                                |
| Semantic Scholar | 28 (28 listed) | `paper/DOI:10.1515/crll.1997.492.93/citations`                |
| Crossref         | 5            | `works/10.1515/crll.1997.492.93`, `is-referenced-by-count`      |

The 2024–2026 members of the two larger sets were screened by title (Ceresa-cycle and
symmetric-cube papers, and Shnidman–Sweeting arXiv:2612.00332); none adds a rank-two family
statement. The pre-empting paper arXiv:2612.00336 is not in any of the three sets because it does
not cite Buhler–Schoen–Top: the seed-based graph cannot detect it, and the arXiv keyword search
did. Forward citations of 2612.00336 and 2611.08316 were not sought (both under six weeks old).

## Fit of each new result to the literature

- `thm:zline` (rank two over Q(sqrt delta(z))): no result located that gives two independent cycle
  classes in a Selmer group of a symmetric power of an elliptic curve over a varying quadratic field
  (arXiv rows 3, 4, 9; zbMATH twist query). No priority sentence is attached to it in the
  manuscript, and none is proposed.
- `lem:local-seven`: a case of Nekovář's Banff Theorem 3.1(ii) with §3.2 (record 3). The
  manuscript now says so at the point of use and in the introduction; the paper's proof is a direct
  computation for this representation.
- Fricke section: the analogy with the Atkin–Lehner isogeny of Buhler–Schoen–Top (Remark 6.9) is
  already drawn in the related-work paragraph; the Hauptmodul identities are standard and proved by
  exact check in the paper. No further source needed.
- Root numbers: Rohrlich and Martin–Watkins as in round 2; Helfgott added as context for the sign
  distribution; Garai–Jha–Shekhar added at the parity prediction.
- Companion paragraph (Griffiths tower on E^5 at u = 7): the infinite-dimensionality result of
  record 1 for E^3 is the nearest published statement. That bears on the companion paper's own
  positioning (foreign to this paper's audit; raised to the owner).

## Ledger row N1: status and proposed correction

N1 reads: "To our knowledge, no earlier result gives rank at least two, either for the Griffiths
group or for a Bloch–Kato Selmer group of a symmetric power of an elliptic curve, for density one
of the members of a one-parameter family."

Status: **does not hold as worded.** Record 1, Theorem C, gives dim Gr_1(E^3_{Q-bar}) ⊗ Q = ∞,
hence rank at least two, for 100% of t ∈ Q in the family y^2 = x(x-1)(x-1+t). It appeared on
30 November 2026, before this paper.

The Selmer half survives the extended search: record 1's classes for Theorem C live over varying
number fields, and Theorem 13.1 gives one class over Q; neither gives Bloch–Kato Selmer rank two
over Q for a symmetric power (auditor inference from the statements read).

Proposed replacement (for the owner to accept, amend, or reject):

> To our knowledge, no earlier result gives Bloch–Kato Selmer rank at least two over Q for a
> symmetric power of an elliptic curve, for density one of the members of a one-parameter family.
> For Griffiths groups, Shnidman and Sweeting prove that Gr_1(E^3_{Q-bar}) ⊗ Q is
> infinite-dimensional for 100% of the members of a one-parameter family (arXiv:2612.00336,
> Theorem C).

Evidence and depth for the proposed row: this round's searches plus round 2; record 1 partial.
MathSciNet and Google Scholar NOT COVERED; hence "to our knowledge". Whether rank two for
codimension-three cycles on E^5 at density one is new was not searched separately and is not
proposed.

## Surfaces carrying N1 (closing checklist)

| Surface                                     | Repeats N1?                   | Action this round                                      |
|---------------------------------------------|-------------------------------|--------------------------------------------------------|
| Ledger row N1 (owner)                       | yes                           | not changed; correction proposed above                 |
| Manuscript related-work paragraph           | was a verbatim quotation      | quotation removed; record 1 cited instead              |
| Paper README                                | no (checked)                  | none                                                   |
| Card `notes/C1357`                          | links this file               | none                                                   |
| Portfolio summary (`papers/summary`)        | no (phrase search, all notes and papers) | none; its verbatim abstract updated with the paper |

## Coverage statement (round 3)

Searched and found nothing: the arXiv queries with total 0 above; the zbMATH twist query.
Could not access: MathSciNet (authentication), Google Scholar (blocks automated access), the zbMATH
query that returned HTTP 502, the published versions of Nekovář–Nizioł and Raskind–Xarles. These
gaps keep "to our knowledge" on the proposed N1.

# Round 2 record (5 December 2026)

Scope: the related-work paragraph, the backup reference for the finite local condition at seven, the
root-number section, and the single priority sentence (ledger row N1). Earlier citations (Silverman,
Stacks Tag 0H4M, Zywina, the companion paper) are unchanged.

## Round 2 opening summary

No source was read at full text. Every source below was read at `partial` depth from a full-text
file, at the sections named, except Bloch–Kato (cited for the conjecture only, without a locator).
The priority sentence rests on a bounded search: forward citations of Buhler–Schoen–Top in three
citation graphs, five arXiv and two zbMATH Open queries, and the companion paper's audit of
2026-12-03. MathSciNet and Google Scholar were not reachable (NOT COVERED), so the sentence keeps
"to our knowledge".

Cache keys refer to the shared literature cache; SHA-256 in full.

## Round 2 source records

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

## Round 2 search for the priority sentence (ledger row N1)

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

## Round 2 surfaces carrying the priority sentence

Ledger row N1 (owner), the manuscript's related-work paragraph (verbatim quotation). The README
does not repeat it.
