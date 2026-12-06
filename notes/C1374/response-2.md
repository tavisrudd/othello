# C1374 response to cold referee read 2 (2026-12-06)

Manuscript: `papers/sym5-griffiths-tower/`. Report: `notes/C1374/coldread-2.md`.
Gates after the revision: `make -C papers/sym5-griffiths-tower` and `... release-check` pass (four
certificates replayed, 24 statements and 13 imports checked, PDF byte-identical to a clean build,
no LaTeX or BibTeX warnings).

## Major comments

**M1 (title and headline).** The title is unchanged; Tavis decides it and the supervisor applies it.
That includes the "on" → "of" change (also minor 25). The comparison with Griff^2(E^3) now sits in
the first paragraph of Section 1, on page one: Griff^3(E^5_k) contains Griff^2(E^3_k) through
ζ ↦ ζ × O × E; Shnidman–Sweeting Theorem 13.2 and Remark 13.6 give infinite dimension of the latter
for 100% of their family; classes from E^m with m ≤ 4 have zero Abel–Jacobi class in the Sym^5
summand (Lemma `lem:lower-power-aj`). The later paragraph now keeps only the facts that 176c2 is
outside their theorem and what this paper adds. The duplicate in Related work is cut to one sentence.

**M2 (companion dependence).**
- The hypothesis loc_23 cl(B) ≠ 0 is now a labelled display, `eq:hypothesis`, before the theorem.
  Theorem `thm:tower` states the fields, the cycles and the absolute irreducibility of U_n without
  it, then "If the hypothesis holds, then (1)–(3)". The paragraph after the theorem says that the
  hypothesis is the value Λ_23(cl B) = (0,6) of companion Prop. 3.9, proved there with computer
  assistance.
- **Correction to the referee's framing.** The value is not the only computer-assisted import.
  Lemma `lem:return` also uses companion Lemma 3.7 directly: smoothness and the incidence data at
  the markings ±3 modulo 23. The value itself rests on the same lemma. The theorem paragraph, the
  Dependencies paragraph, the abstract and the README now say this.
- Lemma `lem:return` is now an equivalence: its class is nonzero if and only if loc_23 cl(B) ≠ 0.
  So it no longer imports the detector value, and the claim map was updated.
- The proof has a new step, "The representation U_n", that uses no hypothesis. It applies Lemma
  amplification to Ind itself. The text states what holds without the hypothesis. If the Griffiths
  class of β_n is nonzero, its conjugates span U_n and its field of definition is F_n. If
  AJ(β_n) ≠ 0, then (1) and (2) hold. The Dependencies paragraph lists the results that do not use
  the value: Props `prop:level` and `prop:twist-product`, Lemmas `lem:regular`, `lem:sign`,
  `lem:separation` and `lem:amplification`, and Cor `cor:multiquadratic`.
- **Corroboration**, recorded without process language and read in the companion mirror's §7:
  - The two markings give the same value from different raw rows.
  - Control K1 computes both markings of w at 23 with its own line enumerator and incidence
    evaluator, and gets the same entry Λ_23(cl B).
  - Control K2 fits a descent-side matrix at 23 and 97, and it agrees with the row computed at 653.
- **Caveat**, stated plainly: the value lies in a group of order seven, so an error elsewhere would
  still give a nonzero value for six of the seven outcomes.
- **Companion pin.** Version v0.6.0 is Git tag v0.6.0, commit 0fb7435d5fd4ec66cf192887230657c020f235b7.
  - Remote tags were read with `git ls-remote --tags` over HTTPS. The local mirror has no tags, and
    its HEAD 3dbbb37 changes only README.md, PROVENANCE.md and export-manifest.json.
  - The version DOI is 10.5281/zenodo.24851864. The Zenodo API record confirms version v0.6.0 and
    concept DOI 10.5281/zenodo.24802771.
  - Both DOIs now appear in the appendix and the README. refs.bib already had them.
  - The companion README itself gives only the concept DOI and has no CITATION file.

**M3 (places over 7).**
- **The robust route stays primary.** Nizioł's statement is now paraphrased in the proof of
  `prop:selmer` with its standing hypotheses: a complete DVR, a fraction field of characteristic 0,
  a perfect residue field, X smooth projective over it, and no ramification condition. A ramified
  F_{n,𝔴} is therefore covered.
- **Verbatim quotations** (cached `web:niziol-imagereg`, sha f1a8c7e8…):
  - §1: "Let V denote a complete discrete valuation ring with a fraction field K of characteristic
    0 and a perfect residue field k of positive characteristic p … Let X be a smooth and
    projective scheme over V."
  - Thm 3.2: "The image of the cycle class map (CH^i(X) ⊗ Q)_{hom∼0} → H^1(G_K,
    H^{2i−1}_et(X_K̄, Q_p(i))) is contained in the subgroup H^1_f".
  - The text layer may drop a subscript on X. The manuscript covers both readings, because each
    cycle on the generic fibre is the restriction of its closure.
- **Read depth.** Nizioł is `partial`: §1 and the statements of Thms 3.1–3.2. The proof was not
  read.
- **New Remark `rem:hg`.** At v | 7, H^1_g = H^1_f for V = V_E ⊗ ε_n:
  - V ≅ V^∨(1).
  - D_cris(V)^{φ=1} = 0 by weight −1, by the argument of Bloch–Kato Example 3.11.
  - Cor 3.8.4 gives H^1_e = H^1_f, and the duality of Prop 3.8 then gives H^1_g = H^1_f.
  - Hence a de Rham class suffices, and de Rham-ness descends from F_{n,𝔴} with B_dR.
  - All four Bloch–Kato statements were read in the cached copy (key `10.1007/978-0-8176-4574-8_9`).
- **Nekovář–Nizioł Thm B is not cited.** It was read: abstract, Thms A–B, §1.5 and Remark 5.10. It
  is a statement about Soulé's étale regulators on higher K-theory. Applying it to cycle classes
  needs a Chern-class comparison that I did not verify in that source.
- **Minor 19 is answered in the same proof.** E^{Δ_n} may have additive reduction above 7, so the
  argument runs over F_{n,𝔴}.

**M4 (Lemma `lem:return`, edge maps over Z_23).**
- **New data in the proof:**
  - k_s reduces to 16 at s = 3 and to 15 at s = −3. The referee gave only 16; both are units.
  - θm is a unit. L_y and L_z have determinant m, which is now stated in Section 2.1, so Q_0 is
    smooth over Z_23.
- **New relative-open argument:**
  - The incidence conditions define an open 𝒰 ⊂ 𝒮.
  - Because the scalars are units, the same formulas define a morphism 𝒰 → ℛ over Z_23.
  - 𝒰 is smooth, so its generic fibre is dense, and separatedness then identifies the extended
    edge map with the recipe on 𝒰.
  - The special fibre follows by density in the integral special Fano surface.
- **References (Prop `prop:specialization`, also minor 11).**
  - The Gysin map is spelled out. Poincaré duality for the smooth structure maps (SGA 4 XVIII,
    Théorème 3.2.5) gives f^!Λ = Λ(−3)[−6], and adjunction for proper f follows.
  - Base change compatibility comes from the trace (Théorème 2.9, Var 2).
  - Both theorems were read in the retyped SGA 4 XVIII, now cached under
    `url:www.normalesup.org/~forgogozo/SGA4/18/18.pdf` (sha 45885185…).
  - SGA 4½ Cycle is not readable here, so it stays at §2. The text and the registry say exactly
    what it supplies: the cycle class commutes with proper pushforward.
  - Fulton and Buhler–Schoen–Top Prop 3.1 were not read, so they are not added.

**M5 (framing; other primes).**
- **New intro paragraph "Hecke orbits".**
  - The β_n are values of the one family X_t along the 3-power Hecke orbit of the non-CM point w on
    X_0(3), carried to E^5 by ψ_n.
  - It compares them with Heegner cycles, which are also indexed by an isogeny class: Lilienfeldt
    Thm 1.4 and Remark 1.5 (reread) extend Schoen's theorem.
  - Detection here is arithmetic, not by the complex Abel–Jacobi map.
- **The referee's normal-function claim is not adopted.** The claim is "complex AJ nonzero off
  finitely many parameters". It presupposes that the normal function of X_t is non-torsion, and
  neither this paper nor a source I have read proves that. The paper says only this: it proves
  nothing about the normal function, and non-torsion of the normal function would not by itself
  give non-torsion values at the countably many t_n.
- **New subsection "Questions"** at the end of Section 5 poses three open questions:
  - other depths;
  - other primes (Λ_653(cl B) ≠ 0 by companion Prop 3.9; only 23 is treated here);
  - the complex AJ images.
  It makes no claims of results and does not mention unpublished work.

## Minor comments

1. In the abstract, "computer-assisted calibration" is dropped, and "for n divisible by three" is
   added. The import sentence is rewritten as above. The README lede matches, and the gate checks
   the match.
2. **Notation.** A notation table (Table 2) and a paragraph on local symbols are added. Renames:
   - orbit element τ → o in g_3;
   - incidence coordinate w → z (L_w → L_z);
   - place w → 𝔴 in `prop:selmer`;
   - Φ_s coefficients α, β, γ, δ → c_3, …, c_0;
   - fixed-line sums σ_{h,i} → Σ_{h,i};
   - generic element η of N → ξ in `lem:amplification` and §4.1.

   D_w is glossed: "the cycle that [RS, Def. 2.10] denotes D_w". 𝒦, K, k, R′, κ stay local to their
   statements and are covered by the table paragraph.
3. **Dependencies.** The paragraph is split into two. The first gives the imports and the list of
   value-free results. The second covers what the value rests on, then the corroboration and the
   caveat. The ambiguous "It rests on" now reads "The value rests on".
4. **F_3.** After the theorem: "K_3 is generated by the successive roots t_1, t_2, t_3 of three
   explicit cubics, and F_3 = K_3(√Δ_3) with Δ_3 given by Prop. twist-product; we write out only
   depth one." F_3 is not computed explicitly.
5. Below `eq:detector-23-input` the paper now shows:
   - the dot products 46 and 25, both ≡ 4 mod 7, with 8 ≡ 1;
   - the row relation: the rows differ by (3,0,3,3,0), which is orthogonal to (5,5,2,0,1) mod 7.
6. **Lemma `lem:moduli`.**
   - The cusps are t = 0, ∞, the poles of J_1. The points t = 5 and t = −27 are not cusps; only the
     models degenerate there.
   - g_t is separable when J_3(t) ≠ 0, 1728, because the quartic has four distinct roots.
   - Tower paragraph: the residues 9, 1, 13 avoid 0, 5 and 19, and J_3 takes the values 12, 21, 15,
     never 0 or 3 ≡ 1728 mod 23. So every t_n and every conjugate satisfies the lemma's hypotheses.
7. **Lemma `lem:local-h1`.** The good-reduction hypothesis is removed from the whole second part,
   not only the last equivalence. The isomorphism, the injectivity of restriction and the
   equivalence all follow from the vanishing of H^0 and H^1 with V_R-coefficients.
8. After Lemma `lem:crater`: disc −83 is fundamental, 3 splits, and h = 3, with reduced forms (1,1,21)
   and (3,±1,7). These are stated as consistent with period three and not used in a proof.
9. **Prop `prop:level`.**
   - The statement now says e_1 mod 3 spans C_w (upper triangular). The lower-triangular u of
     `lem:regular` lies in 1 + 3M_2 and is consistent with this.
   - LMFDB check added: 176.a2 has 3-adic image 3.4.0.1 (level 3, index 4), queried through the API.
     A bib entry is added. RSZB is not cited, because only the LMFDB record was consulted for this
     curve.
10. In `lem:transitive`, the unused clause on extensions of degree prime to three and its proof line
    are removed.
11. Done together with M4: f^!Λ = Λ(−3)[−6] is spelled out, citing SGA 4 XVIII Thms 2.9 and 3.2.5.
12. After Δ_1, the paper now says that [F_n:K_n] = 2 holds for n ≢ 1 (mod 3) by `lem:separation`, and
    for n = 1 by the norm. For n ≡ 1 with n > 1 it is undecided.
13. In `lem:separation`: "ψ(Fr_q) = ±1 is the sign of a_q(R)/a_q(R′)".
14. In `lem:amplification`, finiteness of [G:H] ≤ p^m now comes first, from the coset cover. The
    proof then concludes [G:H] = p^m and the isomorphism.
15. **Theorem proof, the spans.** The modules are named. With k = Q, W is the elements of
    ΠGriff^3(E^5_Q̄)_Q fixed by G_{L_n}, with v = β_n. With k = Q_7, W = H^1(L_n, V_E), with v = y.
16. **Base change to C.**
    - A multiple Nγ is allowed and is reduced to N = 1.
    - A closed point's residue field has a k_0-embedding into Q̄.
    - Since γ is defined over k_0, the fibre is an algebraic equivalence for γ itself, so the
      conjugate step is gone.
17. §5.1 now says "Theorem 13.2, which is stated over Q, does not apply". It quotes the S–S sentence on
    number fields from the cached text, before Theorem 13.2: they state no theorem there, and this
    paper does not examine that case.
18. **After `cor:multiquadratic`.** dim X = Σ_{k∈I} deg Φ_{3^k}, and k = 0 occurs iff the norm of Δ_n
    is a non-square **in M_n**. The referee says "non-square" without the field, and M_n is the
    right one, because the characters live on N_n = Gal(L_n/M_n). The intermediate indices are left
    undetermined.
19. Done under M3.
20. Remark `rem:bloch-kato` now says the analytic continuation and functional equation are not known,
    so the prediction concerns the expected ones.
21. **Related work.**
    - Buhler–Schoen–Top: the zbMATH summary (document 1089027) was re-fetched. The sentence now
      matches it: numerical data for 76 curves, rank of Griff^2(E^3_Q) at least two in 11 cases,
      lower bounds from genus-three curves. The old "built one-cycles … for eleven curves" was
      slightly stronger than the source.
    - Lilienfeldt: the main theorem on Kuga–Sato varieties themselves is now cited (Thm 1.4 and
      Remark 1.5, reread in the v3 cache). The product corollary is kept as "deduced".
    - Ellenberg–Logan–Srinivasan Remark 4 (read in the cache) is added. It traces the Frobenius
      correspondence detector to Bloch and to BST [Thm 4.8]. One sentence notes that the detector
      at 23 is of this kind.
22. Appendix A is now an itemised list of which claims each program certifies. It also notes that the
    depth 1–3 checks test Prop twist-product, whose proof does not use them.
23. Done; see Computations below.
24. **README.** "Four kinds of check" → "The checks below". The companion is cited by tag, commit,
    version DOI and concept DOI. The sibling row now says that all six counts have a second route.
25. Held: this is the title (M1).

## Computations (Ergodis first)

- **Native Ergodis.** The bundle `notes/C1374/ergodis-siblings/` already computes all six sibling
  counts, so no new code was needed. It was replayed this round and passes.
  - Replay (from the repo root):
    `nix develop ~/src/ergodis/nix -c bash notes/C1374/ergodis-siblings/replay.sh ~/.cache/ergodis/target/ergodis-private/release/deps/libergodis-ec1a4cab75a864ea.rlib`
    → "Ergodis sibling counts verified".
- **Paper package (plain Python).** The published package must replay with the Python standard
  library alone and without an Ergodis checkout, so the second route inside it stays plain Python.
  - `verification/arithmetic/independent_replay.py` now recomputes all six siblings: 567 at 1±7i,
    493 at 9±6i and at 3±7i. It works in its own quadratic model and translates each sibling to the
    i² = −1 model through a square root of −1.
  - SHA-256: independent_replay.py `e7d7e278fe0238ec9c1a7eaa979ee5cc8fc188277c296b3ec3921bcef342146f`
    (3297 bytes); independent_replay.out
    `b5d3d959b3a51f6687c895da35d3ed97f73f5c7657698df12e4fe363fdf0961f` (333 bytes).
  - SHA256SUMS and the verification README size table are updated.
  - Replay: `bash papers/sym5-griffiths-tower/verification/replay.sh` passes. It is also run by
    `make check` and `release-check`.
- **Hand checks recorded in the paper** (exact arithmetic, checked in a scratch Python session):
  - k_s mod 23 = 16 and 15;
  - θ and m residues;
  - J_3 at 9, 1, 13 = 12, 21, 15;
  - the dot products 46 and 25;
  - h(−83) = 3, which tower23.json also lists as an auxiliary output.

## Records

- `papers/sym5-griffiths-tower/literature-audit.md` gains items 40–50, covering Bloch–Kato, Nizioł,
  Nekovář–Nizioł, SGA 4 XVIII, SGA 4½, Lilienfeldt, ELS, S–S §13, BST, LMFDB and the companion pin,
  each with its read depth.
- Import registry: `basechange` now points to XVIII Thms 2.9 and 3.2.5, with a new convention;
  `cycleclass` has a narrowed "used"; `niziol` gets the 𝔴 notation and the §1 pinpoint. The claim
  map was regenerated after review of the seven changed rows: thm:tower, lem:return (import
  `detector` dropped), lem:local-h1, lem:moduli, lem:transitive, prop:level, lem:amplification.
