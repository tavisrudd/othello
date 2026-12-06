# C1375 literature audit: infinite-dimensional Sym^5 Griffiths groups for almost all elliptic curves over Q

**Date:** 6 December 2026. **Card:** C1375 (lane `cubic-threefolds`). Conventions:
`notes/literature-audit-conventions.md`. Earlier records reused, and cited where used:
`papers/sym5-griffiths-tower/literature-audit.md` (the "tower audit") and
`notes/C1374/redteam/novelty-density.md`, `notes/C1374/redteam/claim-O.md`.

## Opening summary

The audited claims are that `Π_{Sym^5} Griff^3(E^5_Qbar)_Q` is infinite-dimensional (a) for some
non-CM elliptic curve over `Qbar`, (b) for a positive proportion of elliptic curves over `Q`
(good reduction at 23 and `a_23 = ±3`), (c) for a density-one set of elliptic curves over `Q`, and
(d) the same proportion statements for any odd `Sym^r`, `r ≥ 3`.

**Read depth.** This audit names **27 external sources**. **One was read at full text**
(Shnidman–Sweeting arXiv:2612.00332v1). Seven are `partial`, six `review only`, eight
`secondary only`, five `abstract/metadata only`. The central competitor, Shnidman–Sweeting
arXiv:2612.00336v1, is `partial`: every section that states or proves a Griffiths-group result was
read in full (abstract, §§1–2, §§12–14, references) and the technical §§3–11 were screened
mechanically, not read (item P1). The verdicts therefore rest on one full text, targeted partial
reads, and screened search sets, not on full texts throughout.

**Verdicts.**

| Q    | Claim                                                           | Verdict                                                                                                              |
| ---- | --------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| 1(a) | Sym^5 summand infinite-dimensional, some non-CM `E` over `Qbar` | No external predecessor located. The only predecessor is the internal tower paper (176c2).                           |
| 1(b) | Same for a positive proportion of `E/Q`                         | No predecessor located.                                                                                              |
| 1(c) | Same for density one                                            | No predecessor located.                                                                                              |
| 1(d) | Odd `Sym^r`, `r ≥ 3`, positive proportion or density one        | Not located as a statement about all `E/Q`. At `r = 3` Shnidman–Sweeting are close; see the caveat below.            |
| 2    | Method precedents                                               | Each ingredient has a located precedent; the combination was not located. Details in § Question 2.                   |
| 3    | Forward citations of both seeds                                 | Enumerated in OpenAlex and Semantic Scholar; no citing work of type 1(a)–(d). Crossref holds no record of the seeds. |
| 4    | zbMATH Open                                                     | Searched; nothing of type 1(a)–(d) beyond the two Shnidman–Sweeting preprints.                                       |

**Caveat that limits every novelty sentence.** Shnidman–Sweeting Theorem 13.2 (= Theorem C) proves
`dim_Q Gr_1(E^3_Qbar) ⊗ Q = ∞` for the curves `y^2 = x(x−1)(x−1+t)`, `t ∈ Q`, meeting three
conditions, and Remark 13.6 says 100% of `t ∈ Q^×` by height meet them. Before Theorem 13.2 they
write that "a similar argument works over any number field containing a prime above 3 with odd
residue degree"; they state no theorem and no density for that extension. The phrase "most E/Q"
does not occur in arXiv:2612.00336v1 (the abstract says "for many elliptic curves E over Q"). A
density statement for `E^3` over all `E/Q` is thus not claimed by them, but it is the visible next
step of their method (base change to the 2-division field; auditor's inference), so no sentence
of ours may claim priority for "odd `Sym^r`" or for "elliptic powers" in general. Priority wording
must be confined to the `Sym^5` summand of `E^5` in codimension three.

**Gate.** MathSciNet was not reachable; every novelty sentence keeps "to our knowledge". See
§ Coverage.

## Question 1: pre-emption

### What Shnidman–Sweeting prove (items F1, P1)

- **Theorem 13.2 of 2612.00336v1**, quoted: "Let `t ∈ Q^×` and suppose that the following three
  conditions hold: (a) there exists a prime `q > 2` such that `v_q(t) > 0`, (b) the image of the
  Galois representation `ρ_{E,2} : Gal_Q → GL_2(Z_2)` is `Γ(2)`, and (c) there exists a prime
  `p ≡ ±5 (mod 12)` such that `v_p(t − 1) > 0`. Then `dim_Q Gr_1(E^3_Qbar) ⊗ Q = ∞`." Here
  `E : y^2 = x(x−1)(x−1+t)`, assumed non-CM, and `Γ(2) = I + 2 Mat_2(Z_2)`.
- **Remark 13.6**, quoted in full: "When ordered by height, 100% of `t ∈ Q^×` satisfy the three
  conditions of Theorem 13.2." This is a statement about the parameter `t`, inside the family.
- **Sentence preceding Theorem 13.2**, quoted: "For simplicity we assume `K = Q`, though a similar
  argument works over any number field containing a prime above 3 with odd residue degree." No
  further statement about other elliptic curves appears in §13.
- **§1.3**, quoted: "The following theorem gives the first examples of such abelian threefolds over
  `Qbar`", followed by Theorem C and "We note that 100% of `t ∈ Q` (ordered by height) satisfy all
  three conditions above."
- **2612.00332v1, Theorem B and Corollary C**: for 100% of `t` (resp. `u`) by height in a
  one-parameter family over a number field `K`, `[Δ_{C_t}] ≠ 0` in `Gr_1(C_t^3) ⊗ Q` and
  `rk Gr_1(E_u^3) ≥ 1` for `E_u : (u+3) y^2 = x(x−1)(x−u)`. Rank at least one, not infinite rank.
  Theorem A: a positive proportion of smooth plane curves of degree `d ≥ 4` over `K` have
  `[Δ_C] ≠ 0`; not about elliptic powers.
- **2612.00332v1 §6.2** is heuristic: root number `−1` is expected for 50% of `E/Q`, so positive
  rank of `Gr_1(E^3)` is expected 50% of the time under Beilinson–Bloch. No theorem.
- **Symmetric powers.** The string "Sym" does not occur in 2612.00336v1. In 2612.00332v1 only
  `Sym^3` occurs (Lemma 5.3, Example 6.4, §6.2). Neither paper mentions `E^5`, `Sym^5`, or any
  `Sym^r` with `r > 3`.

Auditor's inferences, not statements of the source:

1. The classes of Theorem 13.2 lie in the `Sym^3` part of `Gr_1(E^3)`: they are pullbacks of Ceresa
   cycles of `C_t`, and 2612.00332v1 Lemma 5.3 identifies `(∧^3 H^1(C_t))^{S_4}` with
   `Sym^3 H^1(E_t)`. Shnidman–Sweeting do not phrase Theorem 13.2 this way.
2. The curves covered by Theorem 13.2 have density zero among all `E/Q`, also after closing under
   `Qbar`-isomorphism: the conclusion depends only on `j`, and `j(E_t)` with `t ∈ Q` runs over the
   image of `X(2)(Q) → X(1)(Q)`, a degree-six cover, hence a thin set; equivalently the
   2-division cubic of `E` splits over `Q`. Not stated by the source.
3. The number-field remark, applied over `Q(E[2])`, would plausibly give infinite-dimensionality
   of `Gr_1(E^3_Qbar) ⊗ Q` for a large set of `E/Q`. Neither the hypotheses nor a density were
   checked here, and the source does not assert it.

### Verdict per claim

- **1(a).** No source located states or implies an infinite-dimensional `Sym^5` summand for a
  non-CM elliptic curve over `Qbar`. Searches: § Question 4, § Screened sets. Nearest results:
  Shnidman–Sweeting (`E^3`, non-CM, `Qbar`); Lilienfeldt Theorem 1.7 (products of Kuga–Sato
  varieties with powers of a CM curve, item P7); Besser (fibered powers over Shimura curves,
  item R2, reviewer's summary); Schoen 2002 as reported by the reviewer of Rosenschon–Srinivas
  (`Griff^2(E^3_C) ⊗ Q` not finitely generated for `E` with transcendental `j`, item R5,
  unverified against the paper). The internal tower paper (`papers/sym5-griffiths-tower`, 176c2)
  already claims 1(a) for one curve and is the true predecessor of C1375; the tower audit records
  that it makes no priority sentence.
- **1(b), 1(c).** No source located gives infinite-dimensionality of any Griffiths group of an
  elliptic power for a positive proportion, or for density one, of all `E/Q`. The only "100%"
  statements located are within one-parameter families (Remarks 13.6, 14.3; Theorem B;
  Corollary C).
- **1(d).** For `r = 3`: infinite dimension is proved by Shnidman–Sweeting inside a density-zero
  family, with an unproved remark about number fields; rank at least one for 100% of another
  one-parameter family. For odd `r ≥ 5`: nothing located. For all `E/Q` and any odd `r ≥ 3`: no
  positive-proportion or density-one theorem located. Because of inference 3, a claim of the form
  "first density result for odd symmetric powers" is not supportable; restrict to `r = 5`.

## Question 2: method precedents

| Ingredient of C1375                                                     | Located precedent                                                                                                                                                                                                                                                                                                                  | Item           |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| Isogeny tower of one curve, cycles pulled back along it                 | Shnidman–Sweeting §13: 2-isogeny tower `E_n` over `K_n`, Ceresa classes `κ_n` pulled back to `E^3_Qbar`. Totaro 2016 per reviewer: "pulling back Ceresa cycles by infinitely many different isogenies" (Chow groups mod `ℓ`). Lilienfeldt Theorems 1.4, 1.7: cycles indexed by isogenies of a CM curve.                            | P1, R6, P7     |
| Independence by Galois-character eigenspaces                            | Shnidman–Sweeting Lemma 13.3, attributed there to Nori "[18, Prop. 1]": the pulled-back Ceresa class lies in the `χ`-eigenspace of a quadratic character; proof of 13.2 separates classes because `d_{n+1}` is a non-square in `M_{n+1}`. Lilienfeldt §1.5: Galois action from CM theory gives infinite rank.                      | P1, S1, P7     |
| Separation certified at one auxiliary prime                             | Shnidman–Sweeting Lemmas 13.4–13.5: a degree-one prime `P_n` above `p ≡ ±5 (mod 12)` with `t_n ≡ 1`, where `3` is a non-square, shows the norm of `d_{n+1}` is a non-square at every level. Closest located analogue of the Frobenius-at-23 sibling separation.                                                                    | P1             |
| Induced-representation / Clifford–Mackey packaging of depth-`n` classes | Not located in any consulted source. The tower audit (item 37) records Serre, *Linear Representations*, §7.4 and §8.1 for the general theory.                                                                                                                                                                                      | tower audit    |
| Finite-field detection of a null-homologous cycle class                 | Ellenberg–Logan–Srinivasan: Frobenius shadow, Proposition 2.7, Remark 4 crediting Bloch [Blo84, §3] and Buhler–Schoen–Top [BST97, Theorem 4.8]. Schoen 1995: cycle class map mod `ℓ` over finite fields. Zelinsky per reviewer: conditions on reduction mod a prime. Buhler–Schoen–Top per zbMATH summary.                         | P2, P6, R3, R1 |
| Chebotarev applied to a global cycle class                              | Ellenberg–Logan–Srinivasan §3.2, Theorem 3.7: for a non-torsion class and large Galois image, Chebotarev yields primes whose Frobenius shadow has order divisible by `ℓ^k`. Schoen 1995 §0: "a strong form of the Tchebotarev density theorem" for CM cycles over a finite base field.                                             | P2, P6         |
| Transfer at `p` to every curve with `j ≡ j(E) (mod p)`                  | Not located. Zelinsky (reviewer) and Shnidman–Sweeting Theorem A of 2612.00332 (residue disc fixing the reduction type) impose local conditions on the curve itself; neither transports a class from one curve to another through a common reduction. Selmer-class literature was not surveyed (§ Coverage).                       | R3, F1         |
| Density of `E/Q` with a local condition at a finite set of primes       | Cremona–Sadek Propositions 3.1–3.2 (long Weierstrass models; density is the product of local measures for finite `S`, any weights); Cho–Jeong Theorems 1.4–1.5 (short model `y^2 = x^3 + Ax + B`, height `max(abs(A)^3, abs(B)^2)`, local condition `a_p = a`, independence for finitely many primes `> 3`). Brumer 1992 not read. | P4, P5, M1     |
| 100% statements from large Galois image                                 | 2612.00332v1 proof of Theorem A (Zywina's theorem) and of Theorem B (thin sets, Rouse–Zureick-Brown).                                                                                                                                                                                                                              | F1, S5, S6     |
| `ℓ`-adic image classification                                           | Rouse–Sutherland–Zureick-Brown, statements below.                                                                                                                                                                                                                                                                                  | P3             |

Notes for the manuscript.

1. **Density constants.** Cremona–Sadek state, for long Weierstrass equations: "the density of
   integral Weierstrass equations defining elliptic curves with good reduction is
   `(1 − p^{-1})/(1 − p^{-10})`" and "the local density of non-minimal Weierstrass equations is
   `p^{-10}`"; Example 5 gives `512/1023` for good reduction at 2. The red-team value
   `66·23^8/(23^10 − 1)` for short models and height `max(4|A|^3, 27B^2)` has the same shape but
   was not found in either source; it must be derived in the paper. Cho–Jeong's height is
   `max(|A|^3, |B|^2)` and their model excludes `q^4 | A, q^6 | B`; their constant table did not
   survive text extraction and is not quoted here.
2. **Density one.** Cremona–Sadek treat infinitely many primes only when "the local condition
   specified at all but finitely many primes is to have good or multiplicative reduction". The
   C1375 condition is a union over infinitely many primes; only finite-`S` statements
   (Proposition 3.2, or Cho–Jeong Theorem 1.5) are needed, applied to growing finite subsets
   (auditor's inference, to be proved in the paper).
3. **Rouse–Sutherland–Zureick-Brown**, arXiv:2106.11141v6. **Theorem 1.1.6**, quoted: "Let `ℓ` be
   a prime, let `E/Q` be an elliptic curve without complex multiplication, and let
   `H = ρ_{E,ℓ^∞}(G_Q)`. Exactly one of the following is true: (i) the modular curve `X_H` is
   isomorphic to `P^1` or an elliptic curve of rank one, in which case `H` is identified in
   [SZ17, Corollary 1.6] and `⟨H, −I⟩` is listed in [SZ17, Tables 1–4]; (ii) the modular curve
   `X_H` has an exceptional rational point and `H` is listed in Table 1; (iii) `H ≤ N_ns(3^3)`,
   `N_ns(5^2)`, `N_ns(7^2)`, `N_ns(11^2)`, or `N_ns(ℓ)` for some `ℓ ≥ 19`; (iv) `H` is a subgroup
   of one of the groups labeled 49.147.9.1 or 49.196.9.1." **Lemma 3.1.2**, quoted: "Let
   `e_ℓ := 5, 3, 2, 1, 1, 1` for `ℓ = 2, 3, 5, 7, 11, 13`, respectively, and let `e_ℓ := 0` for all
   primes `ℓ > 13`. Then `ℓ^{e_ℓ}` is an upper bound on the level of every `H ∈ S_ℓ^∞(Q)` and
   `ℓ^{e_ℓ+1}` is an upper bound on the level of every `H ∈ S_ℓ(Q)`." Here `S_ℓ^∞(Q)` is the set
   of open subgroups of `ℓ`-power level with `j(X_H(Q))` infinite and `S_ℓ(Q)` the set of
   arithmetically maximal subgroups (Definition 3.1.1). **Consequence:** Lemma 3.1.2 does not
   bound the level of the 3-adic image of every non-CM `E/Q`; cases (ii) and (iii) of
   Theorem 1.1.6 (exceptional points, subgroups of `N_ns(27)`) lie outside it. A "uniform level
   27" must not be cited to this lemma. Claim-O item 7 already avoids it (Serre suffices).
4. **Ellenberg–Logan–Srinivasan** frame their detector as an idea "that goes back to [BST97]" and
   state the novelty of their paper as using "shadows corresponding to all the correspondences on
   `X` over finite fields" with weight bounds. C1375's detector should cite Bloch 1984, Buhler–
   Schoen–Top 1997, Schoen 1995 and Ellenberg–Logan–Srinivasan as ancestors and claim no novelty
   for finite-field detection as such.

## Question 3: forward citations

Seeds resolved by pinned identifier only. Queries, all on 6 December 2026:

- OpenAlex seed: `GET https://api.openalex.org/works/doi:10.48550/arXiv.<id>`; citing list:
  `GET https://api.openalex.org/works?filter=cites:<W-id>&per-page=200`.
- Semantic Scholar seed: `GET https://api.semanticscholar.org/graph/v1/paper/arXiv:<id>?fields=title,year,citationCount,externalIds,venue,publicationDate`;
  citing list: `.../paper/arXiv:<id>/citations?fields=title,year,externalIds,authors&limit=1000`.
- Crossref seed: `GET https://api.crossref.org/works/10.48550/arXiv.<id>`.

| Seed (pinned)                                           | OpenAlex                         | Semantic Scholar | Crossref                                   |
| ------------------------------------------------------- | -------------------------------- | ---------------- | ------------------------------------------ |
| Shnidman–Sweeting, arXiv:2612.00336                     | `W7242030065`: count 0, list 0   | count 0, list 0  | no record (HTTP 404)                       |
| Shnidman–Sweeting, arXiv:2612.00332                     | `W7242030260`: count 0, list 0   | count 1, list 1  | no record (HTTP 404)                       |
| Ellenberg–Logan–Srinivasan, arXiv:2412.02015            | `W4405035676`: count 6, list 6   | count 7, list 7  | no record (HTTP 404)                       |
| Buhler–Schoen–Top, DOI 10.1515/crll.1997.492.93 (extra) | `W1958130529`: count 24, list 23 | list 28          | `is-referenced-by-count` 5, no public list |

Empty versus error. OpenAlex: HTTP 200, seed record returned with matching title, `meta.count`
0. Semantic Scholar: HTTP 200, seed record returned with matching title and `citationCount`, and
`data` empty; one seed request first returned HTTP 429 and was repeated successfully. Crossref:
HTTP 404 "Resource not found" for the arXiv (DataCite) DOIs, and a `query.bibliographic` title
search returned no matching record for any of the three preprints, so Crossref has **no record of
the seeds**; this is an absence of the seed, not a zero count, and licenses nothing.

Disagreements (reportable): Semantic Scholar lists Lupoian–Rawson, *Ceresa cycles of `X_0(N)`*,
among works citing Ellenberg–Logan–Srinivasan and OpenAlex does not; Semantic Scholar records
2612.00336 citing 2612.00332 and OpenAlex does not; for Buhler–Schoen–Top the three counts are
24, 28 and 5.

Result. The two Shnidman–Sweeting preprints are six days old; their only recorded citing work is
each other. The seven works citing Ellenberg–Logan–Srinivasan (set S1 below) contain no result
of type 1(a)–(d) other than the two Shnidman–Sweeting preprints. The Buhler–Schoen–Top citing
set (S2) contains none.

## Question 4: zbMATH Open

API `https://api.zbmath.org/v1/document/_search`, parameter `search_string` verbatim,
`results_per_page=100`, 6 December 2026. "0" means HTTP 404 with body `"successful access. No
results found."`, which is the service's empty-result response and distinct from a transport
error.

| Query (verbatim)                                                 | Results |
| ---------------------------------------------------------------- | ------- |
| `"Griffiths group" & "symmetric power" & "elliptic curve"`       | 0       |
| `"Griffiths group" & "symmetric power"`                          | 0       |
| `"Griffiths group" & "Sym^5"`                                    | 0       |
| `"Griffiths group" & "Sym"`                                      | 1       |
| `"Griffiths group" & "elliptic curve"`                           | 6       |
| `"Griffiths group" & "elliptic curves"`                          | 6       |
| `"Griffiths group" & "elliptic"`                                 | 14      |
| `"Griffiths groups" & "elliptic"`                                | 3       |
| `"Griffiths group" & infinite & "elliptic curve"`                | 4       |
| `"Griffiths group" & "infinite" & "elliptic"`                    | 7       |
| `"Griffiths group" & "infinite dimensional"`                     | 5       |
| `"Griffiths group" & "infinite rank"`                            | 3       |
| `"Griffiths group" & "infinitely generated"`                     | 3       |
| `"Griffiths group" & density`                                    | 2       |
| `"Griffiths group" & "positive proportion"`                      | 1       |
| `"Griffiths group" & isogeny`                                    | 1       |
| `"Griffiths group" & "Chebotarev"`                               | 0       |
| `"Griffiths group"`                                              | 64      |
| `"Griffiths groups"`                                             | 20      |
| `"algebraic equivalence" & "symmetric power" & "elliptic curve"` | 0       |
| `"algebraic cycles" & "symmetric power" & "elliptic curve"`      | 0       |
| `"Abel-Jacobi" & "symmetric power" & "elliptic curve"`           | 1       |
| `"homologically trivial" & "power of an elliptic curve"`         | 0       |
| `"Ceresa" & "elliptic curve" & infinite`                         | 3       |

Findings. The density query returns Voisin, *Transcendental methods in the study of algebraic
cycles* (1994) and Shnidman–Sweeting 2612.00332; the positive-proportion query returns
Shnidman–Sweeting 2612.00336; the isogeny query returns Bardelli 1989; the `Sym` query returns
2612.00332; the `Abel-Jacobi`/symmetric-power query returns Tu, *Semistable bundles over an
elliptic curve* (unrelated). No record concerns `Sym^5`, `E^5`, or a proportion of all `E/Q`.

## Screened sets

- **S1. Works citing Ellenberg–Logan–Srinivasan.** Union of the OpenAlex list (6) and Semantic
  Scholar list (7): 7 works. Fields: title, authors, year; abstracts for Grube and for Bhatnagar
  et al. (items M4, M5); full text or partial for the two Shnidman–Sweeting preprints.
  Discriminator (manual): does the work assert infinite rank or dimension of a Griffiths group of
  a power of an elliptic curve, any symmetric-power summand, or a proportion of elliptic curves?
  Members: Laga–Shnidman (two papers), Lupoian–Rawson, Bhatnagar–Devadas–D'Nelly-Warady–
  Srinivasan, Grube, Shnidman–Sweeting (two). Promoted: the last two.
- **S2. Works citing Buhler–Schoen–Top.** Union of OpenAlex (23 listed) and Semantic Scholar (28
  listed): 42 title lines in the two lists together, 32 distinct normalised titles.
  Fields: title and year only. Same discriminator. Promoted: Shnidman–Sweeting 2612.00332,
  Ellenberg–Logan–Srinivasan, Totaro 2016, Schoen 2000. None of the rest has a title on Griffiths
  groups of powers of one elliptic curve with infinite rank.
- **S3. zbMATH `"Griffiths group"` (64) and `"Griffiths groups"` (20).** 68 distinct records after
  merging. Fields: title, authors, year. Same discriminator. Promoted: Buhler–Schoen–Top,
  Rosenschon–Srinivas 2007, Totaro 2016, Besser 1995, Zelinsky 1991, Schoen 1995, Lilienfeldt
  2024, Bertolini–Darmon–Lilienfeldt–Prasanna 2021, Bertolini–Darmon–Prasanna 2017, the two
  Shnidman–Sweeting records. Not promoted on title: torsion and mod-`n` results (Schreieder,
  Alexandrou, Gregory, Ma, Totaro 1997), generic abelian varieties (Fakhruddin, Colombo–Pirola,
  Bardelli, Rosenschon–Srinivas 2011; see the tower audit), hypersurfaces and Fano varieties,
  Lawson homology.
- **S4. zbMATH combined queries of § Question 4.** All result lists (at most 14 records each) were
  screened on title, authors, year with the same discriminator; every record is a member of S3
  except Schoen 2000, Tu 1993, Carlson–Müller-Stach–Peters 2003, Saito 2002 and one proceedings
  volume.
- **S5. arXiv API** (`https://export.arxiv.org/api/query`, `sortBy=submittedDate`,
  `max_results=40`), `search_query` verbatim with result totals:
  `abs:"Griffiths group" AND abs:"elliptic curve"` 4; `abs:"Griffiths group" AND abs:"elliptic curves"` 4;
  `abs:"Griffiths groups" AND abs:"elliptic"` 5; `abs:"symmetric power" AND abs:"Griffiths"` 7;
  `abs:"algebraic equivalence" AND abs:"elliptic curve" AND abs:"Abel-Jacobi"` 1;
  `abs:"Griffiths group" AND abs:"density"` 1; `abs:"Griffiths group" AND abs:"positive proportion"` 1;
  `abs:"Griffiths group" AND abs:"infinite"` 11; `abs:"Griffiths group" AND abs:"isogeny"` 0;
  `abs:"Griffiths group" AND abs:"Sym"` 1; `abs:"Griffiths group" AND abs:"Chebotarev"` 0;
  `abs:"Ceresa" AND abs:"positive proportion"` 0; `abs:"Griffiths" AND abs:"power of an elliptic curve"` 1;
  `abs:"algebraically trivial" AND abs:"elliptic curve" AND abs:"infinite"` 0;
  `abs:"Griffiths group"` 33 and `abs:"Griffiths groups"` 33 (identical lists, newest first).
  Zero totals were HTTP 200 with `totalResults` 0. Fields: title, authors, date. Same
  discriminator. The two queries the tower audit lost to rate limiting were run here. The seven
  `symmetric power`/`Griffiths` hits are all about Griffiths positivity of vector bundles. The six
  `Griffiths group` abstracts dated after June 2024 are the two Shnidman–Sweeting preprints,
  Tian–Xu (integral Tate conjecture), Kumallagov (unramified cohomology), Corradini (Lagrangian
  Ceresa cycle), Laga–Shnidman; none is of type 1(a)–(d).

## Sources and read depths

Cache keys refer to `/tmp/persistent/tavis/lit-search`. "Tower audit" items refer to
`papers/sym5-griffiths-tower/literature-audit.md`.

### Full text

- **F1. Shnidman–Sweeting, *Griffiths non-vanishing in families of triple products of curves*,
  arXiv:2612.00332v1.** `full text`: the pdftotext extraction of the cached PDF, all sections and
  the reference list; the numerical entries of the matrix (8) in the proof of Proposition 5.5 were
  not checked. Cache `arXiv:2612.00332`, SHA-256
  `38ce5dd7ca02d87b6ce5e0bc361ec6a70ca15c9bbff83b5111071c9fc264c291`. Preprint, only version.
  (Tower audit item 2 had it at `partial`.)

### Partial

- **P1. Shnidman–Sweeting, *Nonvanishing of modified diagonal classes via semistable reduction*,
  arXiv:2612.00336v1.** `partial`: abstract, contents, §1 (1.1–1.7), §2, §3 through
  Proposition 3.4, §12, §13 and §14 complete, reference list. Not read: the remainder of §§3–11
  (weight spectral sequence computation); that range was screened with the case-insensitive
  regular expression
  `Sym|symmetric|densit|proportion|100%|most |Griffiths|elliptic|isogen|Chebotarev|infinite dim`,
  which matched one line, unrelated ("the calculation is almost identical ..."). Cache
  `arXiv:2612.00336`, SHA-256
  `422184f994994963a13cd7c9dd5c55b2289dd7beb99fdad3389819569cef7ee7`. Preprint, only version.
- **P2. Ellenberg–Logan–Srinivasan, *Certifying nontriviality of Ceresa classes of curves*,
  arXiv:2412.02015v1.** `partial`: abstract, §1, Notation, §2 through Proposition 2.10 (including
  Proposition 2.7 and Remark 4), Remark 10, the opening of §3.2 with the statement of Theorem 3.7
  and the proof outline following it. Cache `arXiv:2412.02015`, SHA-256
  `7e78879685aa8e02a7b9cceca6613522a91eee5898db76f29f75cbd75fe41433`. No Crossref record of a
  published version was found.
- **P3. Rouse–Sutherland–Zureick-Brown (appendix with Voight), *ℓ-adic images of Galois for
  elliptic curves over Q*, arXiv:2106.11141v6 (20 January 2025).** `partial`: abstract opening,
  §1.1 from Remark 1.1.1 through Remark 1.1.7 (Theorem 1.1.6), §3.1 Definition 3.1.1 through
  Lemma 3.1.2 with its proof and the following paragraph. Fetched for this audit; cache
  `arXiv:2106.11141`, SHA-256
  `7b1ada8521a3a2d4be3b9ab88bc0badd9f8e5561d114722364f0ae2b8453927a`. The published version
  (Forum Math. Sigma 10 (2022), e62, DOI 10.1017/fms.2022.38, data from Crossref) was **not
  read**; the quoted statements and their numbering are those of v6 and are unverified against the
  journal text.
- **P4. Cremona–Sadek, *Local and global densities for Weierstrass models of elliptic curves*,
  arXiv:2003.08454v3 (18 October 2021).** `partial`: abstract, parts of §1 (local density
  paragraph, Theorem 1.1 opening, the paragraph on Cho–Jeong), §3 statements of Propositions 3.1
  and 3.2 with the remark after 3.2, Examples 5 and 6, reference entries 10 and 11. Fetched for
  this audit; cache `arXiv:2003.08454`, SHA-256
  `265ceaea0cf3867f314c5c74be8e8ef6bfdb9b2051a627be75834dfba897feb6`. Published version (Math.
  Res. Lett. 30 (2023), no. 2, 413–461, DOI 10.4310/MRL.2023.v30.n2.a5, data from Crossref)
  **not read**.
- **P5. Cho–Jeong, *On the distribution of analytic ranks of elliptic curves*,
  arXiv:2003.09102v2 (10 April 2020).** `partial`: abstract, the model and height definitions
  before Theorem 1.4, statements of Theorems 1.4 and 1.5 (table of constants illegible in the
  extraction), the comparison paragraph after Theorem 1.5. Cremona–Sadek cite it under the title
  *Counting elliptic curves with local conditions and its applications*. Fetched for this audit;
  cache `arXiv:2003.09102`, SHA-256
  `77b7eafc99edb6ebaca28bcca62533179ba2782c68a7e00892ea8cde05abba33`. No published version was
  looked up.
- **P6. Schoen, *On the computation of the cycle class map for nullhomologous cycles over the
  algebraic closure of a finite field*, Ann. Sci. École Norm. Sup. (4) 28 (1995), no. 1, 1–50.**
  `partial`: abstract and §0 Introduction, pp. 1–3 (Theorems 0.1 and 0.4, outline of §§1–14), from
  the text layer of the Numdam scan; passages were not checked against the page images. Cache
  `10.24033/asens.1708`, SHA-256
  `b32f63e3dc92f35bc0c5294b26eff71dd591637ff81e8b47cb06d73c4447d493`. (Tower audit item 34 had it
  at `abstract/metadata only`.)
- **P7. Lilienfeldt, *Heegner cycles in Griffiths groups of Kuga–Sato varieties*,
  arXiv:2107.06731v3.** `partial`: abstract, Theorems 1.4 and 1.7, Remarks 1.5 and 1.8, §1.5
  Strategy. Cache `arXiv:2107.06731`, SHA-256
  `4ca132e983f26d261da63f2601093fe2d99b0ee69c6f3846f17a98661fb1c306`. Published version (Math.
  Res. Lett. 31 (2024), no. 2, 459–509, data from zbMATH) not read. See also tower audit item 3.

### Review only (zbMATH Open, API `document/<id>`)

- **R1. Buhler–Schoen–Top, *Cycles, L-functions and triple products of elliptic curves*, J. Reine
  Angew. Math. 492 (1997), 93–133.** `review only`: zbMATH summary, Zbl 0914.11039 (76 curves;
  "For 11 of the cases considered, the rank of `Griff^2(E^3_Q)` is shown to be at least 2").
  Also `secondary only` through Ellenberg–Logan–Srinivasan Remark 4 (P2) and 2612.00332v1 §6.2
  (F1). Two scans are cached (`10.1515/crll.1997.492.93`, `10.1515/CRLL.1997.492.93`) but carry
  no usable text layer and were not read.
- **R2. Besser, *CM cycles over Shimura curves*, J. Algebraic Geom. 4 (1995), no. 4, 659–691.**
  `review only`: zbMATH summary, Zbl 0898.14004: symmetric powers of CM cycles span an
  infinite-dimensional subspace of the `r`-th Griffiths group of the `r`-th fibered power of the
  universal QM abelian surface. Statement is the summary's, unverified against the paper.
- **R3. Zelinsky, *Some abelian threefolds with nontrivial Griffiths group*, Compositio Math. 78
  (1991), no. 3, 315–355.** `review only`: Zbl 0764.14017, reviewer L. Picco Botta. See tower
  audit item 16.
- **R4. Rosenschon–Srinivas, *Algebraic cycles on products of elliptic curves over p-adic
  fields*, Math. Ann. 339 (2007), no. 2, 241–249, DOI 10.1007/s00208-007-0107-1.**
  `review only`: Zbl 1126.14006, reviewer F. Hazama: infinitely many non-trivial classes in a
  Chow group modulo `ℓ` over a finite extension of `Q_p`, built from modular correspondences and a
  modified Ceresa cycle. A mod-`ℓ` Chow statement per the reviewer; not a rational Griffiths
  statement.
- **R5. Schoen, *Complex varieties for which the Chow group mod n is not finite*, J. Algebraic
  Geom. 11 (2002), no. 1, 41–100, DOI 10.1090/S1056-3911-01-00291-0.** `review only`:
  Zbl 1059.14010, reviewer L. Bădescu (examples with `CH^i(V_L)/n` infinite). The reviewer of R4
  (Hazama) attributes to this paper that for a complex elliptic curve with transcendental
  `j`-invariant "the Griffiths group `Griff^2(E^3_C) ⊗ Q` is not finitely generated"; that
  attribution is the reviewer's and is unverified against the paper. If correct it concerns `E^3`
  and curves not defined over `Qbar`, so it does not bear on 1(a)–(d), but it should be checked
  before the manuscript describes the history of `E^3`.
- **R6. Totaro, *Complex varieties with infinite Chow groups modulo 2*, Ann. of Math. (2) 183
  (2016), no. 1, 363–375, DOI 10.4007/annals.2016.183.1.7.** `review only`: Zbl 1332.14011,
  reviewer F. Hazama. Also named in 2612.00336v1 §1.3.

### Secondary only

- **S1. Nori, *Cycles on the generic abelian threefold*.** `secondary only`: through P1 (`partial`),
  §1.3 and Lemma 13.3. Bibliographic data from P1's reference list: Proc. Indian Acad. Sci. Math.
  Sci. 99 (1989), no. 3, 191–196. Tower audit item 10 has it at `review only`.
- **S2. Bertolini–Darmon–Lilienfeldt–Prasanna, *Generalised Heegner cycles and the complex
  Abel–Jacobi map*.** `secondary only`: through P7 (`partial`), Remark 1.8 and §1.5. Data from
  zbMATH: Math. Z. 298 (2021), no. 1-2, 385–418, DOI 10.1007/s00209-020-02603-8; the zbMATH
  summary is withheld ("conflicting licenses"). Tower audit item 36.
- **S3. Schoen 1986** (Kuga–Sato threefold). `secondary only`: through P7 Remark 1.5 and the
  zbMATH summary of R2, which gives Duke Math. J. 53, 771–794 (1986).
- **S4. Burungale** (infinite-rank Griffiths groups via `p`-adic Gross–Zagier). `secondary only`:
  through P7 Remark 1.8; no bibliographic data consulted.
- **S5. Zywina, *Families of abelian varieties and large Galois images*.** `secondary only`:
  through F1, proof of Theorem A. Data from F1's reference list: Int. Math. Res. Not. IMRN
  2023(20), 17494–17551.
- **S6. Rouse–Zureick-Brown, *Elliptic curves over Q and 2-adic images of Galois*.**
  `secondary only`: through F1, proof of Theorem B. Data from Crossref: Res. Number Theory 1
  (2015), article 12, DOI 10.1007/s40993-015-0013-7.
- **S7. Martin–Watkins, *Symmetric powers of elliptic curve L-functions*.** `secondary only`:
  through F1 §6.2. Data from F1's reference list: Algorithmic Number Theory, LNCS 4076, Springer
  2006, 377–392.
- **S8. Bloch, *Algebraic cycles and values of L-functions*, §3.** `secondary only`: through P2
  Remark 4. Tower audit item 5 read pp. 94–95 only.

### Abstract/metadata only

- **M1. Brumer, *The average rank of elliptic curves I*, Invent. Math. 109 (1992), no. 1,
  445–472, DOI 10.1007/BF01232033.** `abstract/metadata only`: Crossref record. The Springer PDF
  link returned an HTML access page. **Lemma 4.3 was not read**; the red-team reference to it is
  unverified.
- **M2. Bertolini–Darmon–Prasanna (appendix by Conrad), *p-adic L-functions and the coniveau
  filtration on Chow groups*, J. Reine Angew. Math. 731 (2017), 21–86, DOI
  10.1515/crelle-2014-0150.** `abstract/metadata only`: zbMATH record; summary withheld.
- **M3. Schoen, *The Chow group modulo l for the triple product of a general elliptic curve*,
  Asian J. Math. 4 (2000), no. 4, 987–996, DOI 10.4310/AJM.2000.v4.n4.a15.**
  `abstract/metadata only`: zbMATH record; summary withheld.
- **M4. Grube, *The Ceresa cycle on `X_0^+(p)`*, arXiv:2611.24868v1.** `abstract/metadata only`:
  arXiv API abstract (Hecke-operator shadows; Chow-group torsion question).
- **M5. Bhatnagar–Devadas–D'Nelly-Warady–Srinivasan, *Covers of curves, Ceresa cycles, and
  unlikely intersections*, arXiv:2603.01445v1.** `abstract/metadata only`: arXiv API abstract
  (very general ramified covers; Chow group).

## Coverage statement

**NOT COVERED (could not access; licenses nothing):**

1. **MathSciNet.** A search URL redirected to an institutional sign-in page
   (`connect.liblynx.com/wayf`). Every claim keeps "to our knowledge".
2. **Google Scholar.** Not attempted; blocks automated access.
3. **Crossref forward citations of the three arXiv seeds.** Crossref has no record of them; for
   Buhler–Schoen–Top Crossref gives a count only, no list.
4. **Brumer 1992, Lemma 4.3** (paywall): the density reference is unverified.
5. **Full texts** of Buhler–Schoen–Top (scan without text layer, not read), Nori 1989, Schoen
   2002, Rosenschon–Srinivas 2007, Besser 1995, Bertolini–Darmon–Prasanna 2017,
   Bertolini–Darmon–Lilienfeldt–Prasanna 2021, and the published versions of items P3, P4, P7.
6. **§§3–11 of 2612.00336v1** beyond the mechanical screen recorded in P1.
7. **Chebotarev arguments for Selmer classes** (Kolyvagin-type and Euler-system literature) and
   any literature that transports a cycle or Selmer class between curves congruent modulo a
   prime: not searched. The "not located" entries in § Question 2 for the transfer step and the
   induced-representation packaging are limited to the sources named in this audit.
8. **Forward citations of Nori 1989, Schoen 1986/1995, Lilienfeldt 2024**: not run.
9. **Hypotheses of the Shnidman–Sweeting number-field remark** for general `E/Q`: not checked.

**Searched and found nothing (licenses a negative within the stated domain):**

1. zbMATH Open, queries of § Question 4: no record on `Sym^5`, `E^5`, symmetric-power Griffiths
   groups of elliptic curves, or density/proportion results for Griffiths groups other than the
   Shnidman–Sweeting preprints.
2. arXiv abstracts, queries of S5: the same.
3. OpenAlex and Semantic Scholar citing sets of both Shnidman–Sweeting preprints and of
   Ellenberg–Logan–Srinivasan, enumerated completely as of 6 December 2026: no result of type
   1(a)–(d).

**Cache.** Added: `arXiv:2106.11141`, `arXiv:2003.08454`, `arXiv:2003.09102`. API responses
(JSON/XML) were not cached; the queries above reproduce them.

## Recommended claim-ledger wording

No claim–proof–novelty ledger exists yet for `papers/sym5-griffiths-density`; create the rows
first, then quote them. Suggested rows, to be quoted verbatim elsewhere:

- **Row N1 (family, 1(b)).** "To our knowledge, this is the first result giving an
  infinite-dimensional symmetric-fifth summand of the rational Griffiths group of `E^5` for a
  positive proportion of elliptic curves over `Q`. Evidence: `notes/C1375/literature-audit.md`
  (one source at full text; MathSciNet not covered)."
- **Row N2 (density one, 1(c)).** "To our knowledge, no earlier result gives an
  infinite-dimensional symmetric-fifth summand of the rational Griffiths group of `E^5` for a
  density-one set of elliptic curves over `Q`. The statement is conditional on the
  computer-assisted certificate at 23. Evidence and gate as in N1."
- **Row N3 (comparison, mandatory wherever N1 or N2 is quoted).** "Shnidman and Sweeting
  [arXiv:2612.00336, Theorem 13.2 and Remark 13.6] prove that `Gr_1(E^3_Qbar) ⊗ Q` is
  infinite-dimensional for 100% of the curves `y^2 = x(x−1)(x−1+t)`, `t ∈ Q`, ordered by the
  height of `t`, using a 2-isogeny tower and Nori's eigenspace lemma, and remark that a similar
  argument works over suitable number fields. Our results concern a different summand
  (`Sym^5` on `E^5`, codimension three) and are stated for elliptic curves over `Q` ordered by
  naive height."
- **Row N4 (1(a)).** No priority sentence. Use: "The first curve for which this summand was shown
  to be infinite-dimensional is 176c2 [tower paper]." The tower paper's own audit declined a
  priority sentence and that stands.
- **Do not write:** "first density result for Griffiths groups of elliptic powers", "for odd
  symmetric powers", "first non-CM examples", "most elliptic curves" attributed to
  Shnidman–Sweeting, or any citation of Rouse–Sutherland–Zureick-Brown Lemma 3.1.2 as a uniform
  bound on 3-adic images. Do not cite Brumer Lemma 4.3 until it has been read.
- **Method sentence (no novelty claim):** "The detection of cycle classes through Frobenius at a
  prime of good reduction goes back to Bloch and to Buhler–Schoen–Top and was systematised by
  Ellenberg–Logan–Srinivasan; isogeny towers separated by Galois characters go back to Nori and
  were used over `Qbar` by Shnidman–Sweeting."

Surfaces repeating a verdict of this audit: none updated by this task. Known surfaces to
reconcile when the ledger rows are written: the C1375 manuscript (not yet drafted),
`notes/C1374/redteam/novelty-density.md` §1 (its "plausibly most E/Q ... (remark, not theorem)"
paraphrase should be replaced by the exact quotation above), `notes/C1375/index.org`, and the
lane handoff.

## BibTeX (consulted sources only; fields limited to data consulted)

```bibtex
@misc{ShnidmanSweeting,
  author = {Shnidman, Ari and Sweeting, Naomi},
  title  = {Nonvanishing of modified diagonal classes via semistable reduction},
  year   = {2026},
  eprint = {2612.00336},
  archivePrefix = {arXiv},
  note   = {v1, 30 November 2026}
}
@misc{ShnidmanSweetingFamilies,
  author = {Shnidman, Ari and Sweeting, Naomi},
  title  = {Griffiths non-vanishing in families of triple products of curves},
  year   = {2026},
  eprint = {2612.00332},
  archivePrefix = {arXiv},
  note   = {v1, 30 November 2026}
}
@misc{EllenbergLoganSrinivasan,
  author = {Ellenberg, Jordan and Logan, Adam and Srinivasan, Padmavathi},
  title  = {Certifying nontriviality of {C}eresa classes of curves},
  year   = {2024},
  eprint = {2412.02015},
  archivePrefix = {arXiv},
  note   = {v1}
}
@article{RSZB,
  author  = {Rouse, Jeremy and Sutherland, Andrew V. and Zureick-Brown, David},
  title   = {$\ell$-adic images of {G}alois for elliptic curves over $\mathbb{Q}$ (and an appendix with {J}ohn {V}oight)},
  journal = {Forum Math. Sigma},
  volume  = {10},
  year    = {2022},
  pages   = {e62},
  doi     = {10.1017/fms.2022.38},
  note    = {Read as arXiv:2106.11141v6; published version not read}
}
@article{CremonaSadek,
  author  = {Cremona, J. E. and Sadek, M.},
  title   = {Local and global densities for {W}eierstrass models of elliptic curves},
  journal = {Math. Res. Lett.},
  volume  = {30},
  number  = {2},
  year    = {2023},
  pages   = {413--461},
  doi     = {10.4310/MRL.2023.v30.n2.a5},
  note    = {Read as arXiv:2003.08454v3; published version not read}
}
@misc{ChoJeong,
  author = {Cho, Peter J. and Jeong, Keunyoung},
  title  = {On the distribution of analytic ranks of elliptic curves},
  year   = {2020},
  eprint = {2003.09102},
  archivePrefix = {arXiv},
  note   = {v2, 10 April 2020}
}
@article{SchoenFiniteField,
  author  = {Schoen, Chad},
  title   = {On the computation of the cycle class map for nullhomologous cycles over the algebraic closure of a finite field},
  journal = {Ann. Sci. \'Ecole Norm. Sup. (4)},
  volume  = {28},
  number  = {1},
  year    = {1995},
  pages   = {1--50}
}
@article{Lilienfeldt24,
  author  = {Lilienfeldt, David T.-B. G.},
  title   = {Heegner cycles in {G}riffiths groups of {K}uga--{S}ato varieties},
  journal = {Math. Res. Lett.},
  volume  = {31},
  number  = {2},
  year    = {2024},
  pages   = {459--509},
  note    = {Read as arXiv:2107.06731v3; published version not read}
}
@article{BuhlerSchoenTop,
  author  = {Buhler, Joe and Schoen, Chad and Top, Jaap},
  title   = {Cycles, {$L$}-functions and triple products of elliptic curves},
  journal = {J. Reine Angew. Math.},
  volume  = {492},
  year    = {1997},
  pages   = {93--133},
  doi     = {10.1515/crll.1997.492.93},
  note    = {Review only (zbMATH)}
}
@article{Besser95,
  author  = {Besser, Amnon},
  title   = {{CM} cycles over {S}himura curves},
  journal = {J. Algebraic Geom.},
  volume  = {4},
  number  = {4},
  year    = {1995},
  pages   = {659--691},
  note    = {Review only (zbMATH)}
}
@article{RosenschonSrinivas07,
  author  = {Rosenschon, Andreas and Srinivas, V.},
  title   = {Algebraic cycles on products of elliptic curves over $p$-adic fields},
  journal = {Math. Ann.},
  volume  = {339},
  number  = {2},
  year    = {2007},
  pages   = {241--249},
  doi     = {10.1007/s00208-007-0107-1},
  note    = {Review only (zbMATH)}
}
@article{Schoen02,
  author  = {Schoen, Chad},
  title   = {Complex varieties for which the {C}how group mod $n$ is not finite},
  journal = {J. Algebraic Geom.},
  volume  = {11},
  number  = {1},
  year    = {2002},
  pages   = {41--100},
  doi     = {10.1090/S1056-3911-01-00291-0},
  note    = {Review only (zbMATH)}
}
@article{Totaro16,
  author  = {Totaro, Burt},
  title   = {Complex varieties with infinite {C}how groups modulo 2},
  journal = {Ann. of Math. (2)},
  volume  = {183},
  number  = {1},
  year    = {2016},
  pages   = {363--375},
  doi     = {10.4007/annals.2016.183.1.7},
  note    = {Review only (zbMATH)}
}
@article{Brumer92,
  author  = {Brumer},
  title   = {The average rank of elliptic curves {I}},
  journal = {Invent. Math.},
  volume  = {109},
  number  = {1},
  year    = {1992},
  pages   = {445--472},
  doi     = {10.1007/BF01232033},
  note    = {Metadata only (Crossref); text not read}
}
```

Entries for Nori 1989, Zelinsky 1991, Bloch 1984, Bertolini–Darmon–Lilienfeldt–Prasanna 2021 and
Serre's *Linear Representations* are in `papers/sym5-griffiths-tower/refs.bib` as recorded by the
tower audit and should be copied from there, not retyped.

## Addendum, response round 1 (6 December 2026)

Additional sources for the referee's positioning request (M4) and pinpoint checks are recorded,
with read depths and access, in `notes/C1375/literature-additions-1.md` (21 sources: none at full
text, 15 `partial`, 3 `review only`, 3 `abstract/metadata only`). Changes to the records above:

- R1 Buhler–Schoen–Top: upgraded to `partial` for §4 and Theorem 4.8 (pp. 105–107, image-checked).
- P2 Ellenberg–Logan–Srinivasan: Propositions 3.1–3.3 additionally read; Chebotarev (Theorem 3.7)
  shows existence of Frobenius certificates for non-torsion classes with large image; the
  manuscript sentence was reworded accordingly.
- R5 Schoen 2002: the reviewer's `Griff^2(E^3_C)` attribution remains unverified and conflicts with
  Totaro arXiv:1502.02071v1 (introduction, partial), who describes a CM example; no `E^3` statement
  is attributed to Schoen. Added to the ledger's "not to be written" list.
- Fulton §20.3: not reached; no specialization citation made.

Verdicts 1(a)–1(d) are unchanged. Surfaces repeating them: `papers/sym5-griffiths-density/claim-ledger.md`
(rows N1–N4; N2's conditionality sentence and N3's comparison updated, evidence pointer moved to the
paper's `literature-audit.md`), `papers/sym5-griffiths-density/literature-audit.md` (now carries the
verdict table and coverage statement in self-contained form), manuscript and README (no novelty
sentence; unchanged in that respect).
