# C1374 response to cold referee read 3 (2026-12-06)

Manuscript: `papers/sym5-griffiths-tower/`. Report: `notes/C1374/coldread-3.md`.
Gates after the revision: `make -C papers/sym5-griffiths-tower` and `... release-check` pass
(five default certificates replayed, 26 statements and 13 imports checked, ledes, disclosures and
printed manifest digests matched, PDF byte-identical to a clean build, no LaTeX or BibTeX warnings).
The optional slow replay `make ... detector-check` passed once (3 min 47 s): "Independent
evaluation at 23 verified: Lambda_23(cl B) = (0,6), all controls passed".

## Title

Kept, as approved by Tavis. The abstract now opens by defining the object: "The symmetric-fifth
Griffiths group of an elliptic curve E is the summand of the rational Griffiths group of E^5 cut
out by the symmetric fifth power of H^1(E)." The title then names exactly that object. The README
lede opens with the same two sentences, and the gate checks the match.

## Major comments

**M1(a) (conditional structure in the abstract).** Done. The second sentence says "we prove, under
one hypothesis, ..."; the third states the hypothesis (nonzero 7-adic Abel–Jacobi localization of
the starting cycle at 23); the fourth says the companion proves it with computer assistance and
that this paper's package recomputes the finite computation independently. The sentence "this
structure holds without the hypothesis for every tower class that is nonzero" stays.

**M1(b) (free corroboration).** Recorded in the Dependencies paragraph and in Section 2.3:
- Both raw rows satisfy r1+3r2+3r3+3r4 ≡ 0 (mod 7), the relation companion Lemma 3.8 states for
  p ≡ 2 (sums 42 and 21).
- The same computation gives Λ_23(cl A) = O. **Qualification:** the companion states it has no
  structural reason for this zero (its Remark 3.11), so it is not a prediction being confirmed.
  The paper records it only as showing that the computation does not return nonzero values
  indiscriminately.
- **Correction (supervisor, from the C1375 detector audit), applied:** the agreement of the two
  markings s = ±3 is not independent evidence. The rows are related by
  r ↦ (r2−r1, r2, −r4, −r3, r5), which I checked maps (3,3,5,5,6) to (0,3,2,2,6) and changes
  (5,5,2,0,1)·r by 4(r1+3r2+3r3+3r4). This is the relation expected from X_s ≅ X_{−s} (companion
  Lemma 2.1). The round-2 sentence presenting the agreement as corroboration is removed; Section 2.3
  now calls it a consistency check. The round-2 K1/K2 corroboration sentences are also gone from
  the introduction; the independent implementation replaces them.

**M1(c) (second certificate).** Answered plainly. The bundle `verification/detector-23/` is now
part of this paper's public package: byte-identical copies of the programs and outputs of the
committed bundle `papers/sym5-griffiths-density/verification/detector-23/` (commit 474040347), so
both `SHA256SUMS` match. Only its README was adapted, and it does not mention the unpublished
paper. The text says what it is:
- an independent implementation of the finite computation, written from the published formulas;
- not a check of companion Theorem 3.2 or Lemma 3.3;
- a logically independent certificate of the hypothesis would need a different way of detecting
  the local class, which the paper does not attempt.

**M2 (replay of the hypothesis computation; external anchor).**
- `bash verification/replay.sh --detector` (also `make detector-check`, in the new `detector`
  devShell, Python with NumPy and SymPy, same flake lock) runs the bundle. It takes about four
  minutes.
- The default replay stays standard-library only and fast. It verifies the bundle's checksums but
  does not rerun it.
- The appendix and the README print the SHA-256 of both manifests. `check-claims.py` now refuses
  a build in which the printed digests differ from the manifests.
- Zenodo anchoring belongs to the supervisor's export step.

**M3 (Lemma `lem:return`, generic/special-fibre bridge).** The proof is rewritten in three labelled
steps.
- (ii) **Chart.** The incidence open is shrunk: L_z ≠ 0 is now required at both points of
  π(ℓ) ∩ Q_0. This is the companion's own normalization (L_w = 1), so its recipe is unchanged.
  Nonemptiness on the special fibre comes from companion Lemma 3.7 and is independently
  recomputed by the bundle, which evaluates f45 with L_w = 1 and raises an error at L_w = 0.
- r = 0 needs no exclusion. With λ(p) ≠ 0 the map (u, (z+uy)/λ) is regular and lands on D_s
  (Weierstrass points included).
- (iii) **"Exactly one residual line" is automatic, not an open condition to justify.** The new
  symbolic identity shows the plane section over u ∈ Q_0 is 2λ((z+uy)^2 − Φ_s(u^2)λ^2). So the two
  residual lines meet only at [0:1:−u] ∈ ℓ_0. Since ℓ misses ℓ_0, its point p over u has
  λ(p) ≠ 0 and lies on exactly one of the lines.
- (i) **Descent.** 𝒬 = π(ℓ) ∩ Q_0 is finite flat of degree two (a smooth conic contains no line),
  and étale on 𝒰. The map φ = ρ_s ∘ D : 𝒬 → ℛ is regular. Étale locally the cover splits, the sum
  over its two sections does not depend on their order, and étale descent of morphisms gives
  Tr φ : 𝒰 → ℛ.
- **Openness** of the conditions: "misses ℓ_0" is open; the étale locus of a finite flat cover is
  open; and the bad loci for L_z = 0 are images of closed sets under the finite map 𝒬 → 𝒰.
- The rest is as before (Néron extension, density, separatedness). One sentence is added: each
  f_ij = f_45 ∘ g^{-1} also specializes, because A_5 acts over Z_23.
- **Weil extension / BLR §4.4: not used.**

**M4 (redundant hypotheses).** All three identities were verified before use, as identities of
rational functions:
- by SymPy in a scratch run;
- by a committed standard-library certificate `verification/arithmetic/incidence.py`, part of the
  default replay. It writes everything over Q(θ) with denominators θ^i m^j, substitutes
  s = (θ+6)/θ, and checks the inverses of s − 1 and s^2 + 3 instead of assuming them.

Results:
- m = 9(s^2+3)/(s−1)^2.
- c_3 = −Φ_s(0) = −4s(s−1)^2(s^2−5)/(9(s^2+3)^3). The referee's Φ_s(0) is right, and the leading
  coefficient is its negative.
- disc Φ_s = (s−1)^8(s^2−5)^4(s^2+27)^2/(6^8(s^2+3)^6), so the referee's constant is c = 6^{-8}.

The same certificate also proves:
- the residual-conic identity used in M3;
- ρ_s lands on R_t;
- the model identities κ_w and κ_0 of companion Lemma 2.2, in exact rational arithmetic.

The identities have coefficients in Z[1/6], so they hold in every characteristic other than 2
and 3.

What changed in the paper:
- New Lemma `lem:incidence` (evidence `incidence`) states these identities.
- Definition `def:direct-cycle` drops a_s^2+3a_s+9 ≠ 0 and "Φ_s separable with nonzero constant
  term". Admissibility is now t(t+27)(t−5) ≠ 0, t ≠ −3, s ≠ 1, a smooth cubic, and a nonempty
  incidence open.
- Lemma `lem:return` derives nonsingular D_s and R_9 from `lem:incidence`. It uses companion
  Lemma 3.7 only for smoothness of the reduced cubics and a nonempty incidence open.
- The appendix no longer lists "the program asserts Φ_s has nonzero discriminant and constant
  term".
- The dependency table has new rows for `lem:incidence` and for the κ identities ("rechecked
  here"), and its calibration row is now separate.

**M5 (depths not ≡ 0 mod 3).** Phrased conditionally throughout:
- §3.2 says why β_n is defined: t_n ≡ 9 (mod P_n), so t_n is admissible by `lem:return`.
- "What the method reaches" says the paper does not show t_n admissible at the other depths, and
  that β_n is defined only for 3 | n.
- The Question "Other depths" now asks whether t_n is admissible and, if so, whether the class of
  Π(ψ_n^{×5})_* X_{t_n} is nonzero. It adds that at n ≡ 2 the nonvanishing cannot be detected at
  23, where the local group vanishes.
- The post-theorem paragraph says "the construction and the local argument reach only ...".

## Minor comments

1. E is introduced with "Cremona label 176c2 and LMFDB label 176.a1". E' (Section 3) has
   "LMFDB label 176.a2". Both come from LMFDB API queries (audit item 51).
2. **Section 5.1 and the intro now cover all Q̄-isogenous curves.** For a curve E_2 over Q that is
   isogenous to E over Q̄:
   - G_Q acts on Hom_Q̄(E, E_2) ≅ Z through a quadratic character, so a twist of E_2 is Q-isogenous
     to E.
   - The Q-isogeny class is {176c1, 176c2}, related by a 3-isogeny (LMFDB class size 2).
   - Odd-degree isogenies and quadratic twists preserve the 2-division field, and
     x^3−x^2−77x+289 has no rational root.
   - Hence no such E_2 has rational 2-torsion.

   I avoided asserting that isogenies induce isomorphisms of Griff_Q(E^3), which would need
   Beauville's decomposition, uncited. The text says only that transporting their theorem would
   need such a curve.
3. **Adopted, but as a separate Corollary `cor:plane`, not in Theorem `thm:tower`.**
   - I checked companion Prop 5.3 in the mirror: "No nontrivial rational linear combination of A
     and B is algebraically equivalent to zero ... over Q̄ or C". Its proof shows a cl(A)+b cl(B) ≠ 0
     in H^1(L,V).
   - It rests on Cor 3.10, hence on the rows at 97 and 653 as well as 23. Folding it into the
     theorem would enlarge the imported computation, so the main theorem keeps QB.
   - The corollary gives Q^2 ⊕ ⊕U_{3j}. Its proof is an isotypic argument: U_{3j} has no fixed
     vectors. The intro points to it. New import `pair`.
4. Done: "the curve E' = 176c1, which is 3-isogenous to E and is the root of the tower".
5. Dependencies rewritten as two paragraphs: what is imported and what does not use the value; then
   what the value rests on, the independent implementation and its limits, the two consistency
   checks, and the order-seven caveat. The K1/K2 sentences and the marking-agreement sentence are
   removed. It is about the same length as before but carries more content: M1(b), M1(c) and the
   correction. A shorter version would drop required content.
6. Notation paragraph: "L a number field or, in Section 3, a local field". Also added θ, m and A, B
   to Table 2.
7. The paragraph on RuddFamily, Clemens–Griffiths and CNP moved from between Table 2 and Related
   work to the end of Related work.
8. **References.**
   - The BST figures 76 and 11 are removed: they come only from the zbMATH review (audit item 54).
   - Besser and Burungale are named with a pointer to Lilienfeldt §§1.2–1.3, reread in the cache.
   - Totaro is named with a pointer to Shnidman–Sweeting §1.3, reread in the cache.
   - None of the three gets a bib entry or bibliographic detail.
   - **Harris is not added.** Lilienfeldt describes Harris's work as the Ceresa cycle of the Fermat
     quartic, not Heegner cycles, so grouping him with Besser and Burungale would misattribute.
   - Schoen 2002 and Rosenschon–Srinivas are not added: there is no recorded read depth beyond
     metadata.
9. "checked by hand" became "checked by a short independent computation" (appendix), and
   "arithmetic short enough to check independently" (Dependencies).
10. a_s is replaced by θ everywhere. A dictionary with the companion's names is added in §2.1:
    companion t = our θ, companion z = our t, companion s = our s, companion w-coordinate = our z,
    companion f, k, R_z, D = our Φ_s, k_s, R_t, D_s.
11. §2.1 now states the incidence open, with the added condition L_z ≠ 0, before the citation. The
    citation sentence says how our assumptions imply the companion's hypotheses (via
    `lem:incidence`) and that our open lies in the companion's.
12. Added: "then R(F_p)[7] is cyclic of order seven". m was renamed m′ in the eligibility
    condition to avoid clashing with m = θ^2+3θ+9.
13. The `fricke` import is dropped from `lem:moduli`, whose proof is complete. The registry entry is
    removed. RuddFamily stays cited for J_3, J_1.
14. Residue 1 now reads: "the marked cubic then has no model of the form (marked-cubic) over the
    local ring".
15. "geometrically connected" is dropped from Proposition `prop:specialization`. It is still used,
    correctly, for the special Fano surface in `lem:return`.
16. "which has the four roots 0, 5, 6, 12 in F_13".
17. Image label: 3.4.0.a.1, the group of X_0(3), of level 3 and index 4. This was confirmed in the
    LMFDB `gps_gl2zhat_fine` table, and the curve record lists `modm_images` starting `3.4.0.a.1`.
18. Conjugates of t_n satisfy `lem:moduli` because its hypotheses are polynomial conditions with
    rational coefficients.
19. See M5. β_n is defined only after "t_n ≡ 9 (mod P_n), so t_n is admissible by `lem:return`".
20. In Prop `prop:level` the matrix 1+e is renamed υ. The u of `lem:regular` is unchanged.
21. Added: "whose roots are distinct; so Fr is semisimple modulo three".
22. Rephrased: a variant of Clifford's analysis (Serre §8.1 Prop. 24), which in the induced case
    recovers Mackey's criterion (§7.4 Prop. 23). "Cyclic complement τ" became "cyclic family τ^a
    of coset representatives".
23. The multiple Nγ became eγ.
24. **Interpretation.** The report gives no detail here, so I added one conditional paragraph after
    Corollary `cor:lower-powers`. If the 7-adic Abel–Jacobi map is injective on homologically
    trivial cycles with rational coefficients over number fields, as Beilinson and Bloch predict,
    then the subspace of that corollary is zero. Nothing uses it, and no new citation was added. If
    the referee meant something else, this needs another pass.
25. Added: "its expected functional equation relates s and 6−s, with centre s = 3".
26. The uncited `Stacks` and `NekovarNiziol` entries were removed from refs.bib.
27. The README gives SageMath 10.9 and the companion's commands at 23: `detector_rows`,
    `twist_fixed_lines`, and K1 `k1_marked_sums.py 23 w ±3 ...`. All were copied from the
    companion's verification README.
28. The Makefile runs every Python with `-B`. The stray `verification/__pycache__` (git-ignored)
    was deleted.

## Records

- Literature audit items 51–55: LMFDB labels and class, Lilienfeldt §§1.2–1.3, S–S §1.3, BST
  figures, and the companion statements newly cited.
- Claim map: rows reviewed and regenerated.
  - New: `lem:incidence`, `cor:plane`.
  - Changed: `lem:moduli` (import), `lem:return` (uses `lem:incidence`; evidence `incidence`,
    `detector23`), `prop:specialization` (hypothesis), `thm:tower` (evidence `detector23`).
- Evidence registry: `incidence` and `detector23` added. `check-claims.py` accepts the
  `--detector` command for the latter and checks the printed manifest digests.
- The verification README documents `incidence.py`, `detector-23/` and the slow replay.
