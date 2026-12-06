# Referee report (cold read 2): "Selmer Rank in a Symmetric Fifth-Power Family"

Manuscript: papers/sym5-fano-family/sym5_fano_family.tex (single file, no \input; PDF of 5 Dec 2026),
README.md, verification/README.md and replay scripts. Companions consulted read-only:
~/src/math-papers/sym5-fano-selmer and sym5-griffiths-tower. Read without drafting history or
earlier reviews. The files literature-audit.md and claim-proof-novelty-ledger.md in the paper
directory declare themselves excluded from export; I opened only their first lines, did not use
them for any judgment, and do not treat them as part of the public supplement.

## 1. Summary and contribution

The paper studies the elliptic curves E_u over the u-line, a double cover of X_0(3) (coordinate
z = (5u^2-729)/(u^2-5)), attached to the pencil of A_5-invariant cubic threefolds. For each u in
an open set U it has two codimension-three cycles A_u, B_u on E_u^5, built from Fano surfaces of
the marked cubics over z and over the Fricke partner w = 729/z, with seven-adic Abel-Jacobi
classes in H^1(Q, Sym^5 T_7(E_u)(-2)). Results:

1. Theorem 1.1. AJ(A_u), AJ(B_u) are independent in the Bloch-Kato group H^1_f(Q,V_u) for every
   rational u in the 5-, 23- and 97-adic disks about 7 (in particular u = 7 mod 11155), and for
   all but O(H^{3/2} log H) rational u of height at most H.
2. Theorem 1.2/1.3. Where the classes are independent and E_u has no CM, A_u, B_u are independent
   modulo algebraic equivalence over Qbar and C; the same holds on the geometric generic fibre.
3. Section 5. A 3-isogeny E_u -> E_{27/u} sends B_u to A_{27/u} and A_u to [3]_* B_{27/u};
   u -> -u fixes A and negates B.
4. Section 6 (Theorem 6.1). On X_0(3) itself, A_z lives on E_z^5 and B_z on the twist by
   delta(z) = (5z-729)/(z-5); for density one of z both classes are nonzero in their Selmer
   groups, so rank >= 2 over Q(sqrt delta(z)). A local lemma H^1_g = H^1_f for
   Sym^5 V_7(E)(-2) over Q_7 handles bad reduction at seven.
5. Sections 7, 9, Appendix. Two further individually certified fibres (u = 3/2, 9/5), a proved
   partial root-number product at p >= 5, p != 11, and numerical L-function data at u = 9/5.

The mechanism: the companion paper's graph functional Lambda_p is computed from the reduced
marked cubics, hence is constant on p-adic disks (Lemma 3.6); the two seed values at 23 and 97
at u = 7 give a nonzero 2x2 determinant mod 7; a single finite Galois cover of U encoding the
mod-7 representation and both residual cocycles lets Cohen-Serre quantitative Hilbert
irreducibility (Zywina's Theorem 1.2) propagate independence to density one.

## 2. Significance and scope; literature positioning

A density-one lower bound of two for a Bloch-Kato Selmer group of a symmetric fifth power, with
both classes of geometric origin and defined over Q, is a result of real interest, and the
Griffiths-group corollary on E^5 is a natural companion. The positioning against
Buhler-Schoen-Top (congruence families, Sym^3, involution moving the second cycle),
Shnidman-Sweeting (100% statements, rank one, Sym^3), and Collino-Naranjo-Pirola (general cubic
threefold) is fair and does not overclaim; the paper makes no explicit priority claim, which is
appropriate.

Scope limits the reader should weigh, all stated in the paper but worth stressing:

- Everything outside two individually certified fibres rests on two numbers computed in an
  unrefereed companion preprint (seed row at u = 7), and on that paper's Theorem 3.2, whose
  seven-step proof is not reproduced here. The present paper cannot be accepted independently of
  the companion.
- The density statement is soft: Section 4 says itself that it determines nothing about the group
  G, the implied constant, or any individual fibre. The exceptional set is known only by count.
- Only lower bounds are proved. No upper bound, no equality of rank, no analytic statement.
- The new mathematical content beyond the companion is modest in depth: persistence on disks,
  a standard Hilbert-irreducibility packaging, the isogeny bookkeeping for the Fricke lift, and
  a clean local lemma at seven. The paper reads as a well-executed sequel rather than a
  free-standing advance. A solid specialist journal is the right level, preferably refereed
  together with the companion.

Citations I could verify against cached sources: Zywina Theorem 1.2 (statement, exponents
[k:Q](n+1/2) and (n-1/2), height normalization) and Niziol Theorem 3.2 (statement). Not verified:
Nekovar (Banff) 3.1, Nekovar-Niziol 5.9/5.10, Raskind-Xarles Thm 13, Rohrlich Props 2(v), 3(iii),
Martin-Watkins 4.3, Shnidman-Sweeting theorem labels, BST labels, CNP 1.1, Garai-Jha-Shekhar,
Helfgott, Stacks 0H4M, Bloch-Kato 3.8/3.8.4.

## 3. Correctness

### 3.1 Proved here (checked by me)

- Algebra of the parametrization: z-5 = -704/(u^2-5), 729-5z = 704u^2/(u^2-5),
  z+27 = 32(u^2-27)/(u^2-5); z, w, c at u = 7, 3/2, 9/5; discriminant 2^12 3^12 z^3 (z+27)^2 d^6;
  j-invariants -199794688/1331, 50577408/24389, 221184/125; short models y^2 = x^3-3024x-26136
  and y^2 = x^3-72x-36; kappa_0 to 176c2. All recomputed in exact arithmetic: correct.
- Lemma 3.1 (H^1(Q_p,V') = 0, p != 7): correct. Weight and Tate-curve cases, duality
  V'^vee(1) = V', Euler characteristic all check.
- Lemma 3.2 (good reduction at 7 for every rational u; classes in H^1_f): correct. 5, 3, 6 are
  non-residues mod 7; the b^2 rescaling handles 7 | b; Niziol applies as stated.
- Lemma 3.3: correct.
- Lemma 3.5 (23-adic disk in U): residues recomputed (z = 12 = 9^2, w = 9 = 3^2 mod 23; -3 and
  -27 non-squares mod 23). Correct given companion Lemma 3.7.
- Lemma 3.6 (persistence): residues at 97 recomputed (38^2 = -11, 27/38 = 39). The logic is
  sound: Theorem 3.2(3) of the companion has hypotheses only on reductions. The claim that the
  Velu coefficients of phi_z are polynomial in z over Z[1/6] is asserted, not shown.
- Progression proof: determinant -3 = 4 mod 7 agrees with the companion's minor; #E_7(F_23) = 21,
  #E_7(F_97) = 105, a_5 = -3, det(1-F_5 | T) = 10044/125 = 1 mod 7: all recomputed.
- Section 4 (density): the affine-group construction, the inflation argument, M^G = 0, and the
  application of Zywina 1.2 with k = Q, n = 1 are correct. The Leray identification and Lemma 4.1
  are correct in outline but under-referenced (major comment 3).
- Proposition 5.1/5.2: verified, including c c' = 1/3, chi^* dx/y = 3 dx/y, [3]_* = 3^5 on T,
  and B_{-u} = -B_u.
- Remark 5.3: F^2 = 3^5, irreducibility over Q_7 (3 is a non-residue): correct, low content.
- Section 6: twist identity logic, Proposition 6.2, seed at z = -11 (delta = 49), eigenspace
  argument over Q(sqrt delta), H(729/z) <= 729 H(z), and the three reduction examples at z = 7,
  12, 1: correct. Lemma 6.3: the equality H^1_g = H^1_f is correctly proved (phi^f eigenvalues
  of absolute value q^{-1/2}, resp. q^{-3} on ker N); the potentially multiplicative cycle-class
  step is an import (see 3.2).
- Lemma 8.1 (no CM): list of thirteen j-invariants correct; all residue comparisons recomputed
  (the single coincidence is -32768 mod 5, as stated).
- Theorems 1.2, 1.3: Hodge-theoretic argument correct; spreading-out argument correct in
  substance (minor comment 9).
- Proposition 9.1: I rederived c_4, c_6, the discriminant 2^58 3^12 11^6 N^3 P^2 D, the
  resultants, the splitness of the multiplicative reduction at p | ND (uses that 5 is a square
  mod p when p | N), and the case analysis e in {1,2,3,6} giving (-1/p)^{v_p(P)}. Correct, given
  Rohrlich and the Sym^5 rule (which I checked directly from inertia characters).
- Appendix table: every entry 8 h_p . r, every half-trace entry, the relation
  r_1+3r_2+3r_3+3r_4 = 0 at 149, and both determinants (6 and 2 mod 7) recomputed by hand. Point
  counts 168, 231 (u = 3/2 at 167, 223), 168, 420 (u = 9/5 at 149, 419), marking residues
  +-42/+-108, +-22/+-133, +-16/+-11, +-50, and det(1-F_11 | M) = 6 and 1 recomputed. All correct.

### 3.2 Imported, with exactness of the import

Companion (sym5-fano-selmer, mirror HEAD 3dbbb37, DOI 10.5281/zenodo.24802771), checked against
the companion source:

| Import in this paper                         | Companion text                                   | Exact? |
|----------------------------------------------|--------------------------------------------------|--------|
| Pencil, markings, t = 6/(h-1), labels        | Section 2.1                                      | yes    |
| R_z, E_z, phi_z; twist factor = c^2          | Section 2.2, Lemma 2.2(2)                        | yes    |
| Edge maps, rho, scalar 18(h^2+3)/(h-1)       | Section 2.3, Def. 2.3, Prop. 2.4                 | yes    |
| Projector, AJ in H^1(Q,T)                    | Def. 2.5, Prop. 2.6(1),(2)                       | yes    |
| A_7, B_7 = A, B under kappa_0                | Def. 2.10                                        | yes    |
| Definition of lambda_p, eq. (5), (6)         | Def. 3.1, (5), (6)                               | yes    |
| Theorem 3.4 here                             | Theorem 3.2                                      | yes, verbatim up to renaming |
| Smooth marked reductions at 23, 97           | Lemma 3.7                                        | yes    |
| h_p, raw-log shapes, relation at p = 2 mod 7 | Lemma 3.8                                        | yes    |
| Seed rows (0,1), (3,0); generators           | Prop. 3.9, Table 3                               | yes    |
| det(1-F_5 | M) = 1                           | sentence after Lemma 4.3                         | yes    |
| Griffiths argument                           | Prop. 5.3                                        | yes; the family version drops the rational-equivalence data (minor 9) |
| Archimedean sign, functional equation        | Lemma 6.1(3), Lemma 6.2                          | statements only; proofs not read |
| "Problem 8.2 asks whether u -> -u ..."       | paragraph after Problem 8.2                      | inexact pointer (minor 12) |

The companion's delta(z) = 9(5z-729)/(z^2(z-5)) differs from this paper's
delta(z) = (5z-729)/(z-5) by the square (3/z)^2; consistent but a notational trap.

Not checked: the proof of companion Theorem 3.2 (Steps 2-7), Lemma 3.3, the certificates behind
Lemmas 3.7, 3.8 and Prop. 3.9, Sections 4 and 6 beyond the items above. Tower companion
(sym5-griffiths-tower): the related-work sentence (infinite-dimensionality over Qbar and C,
depths 3, 6, 9, degree at most 2*3^N, solvable closure, two primes over 23) matches its abstract
and tower.tex; proofs not read. The companions sym5-fano-heights, sym5-fano-second-fibre and
sym3-bst-comparison are not cited by this manuscript; nothing is imported from them and I did not
check them.

External imports whose exact use matters: Niziol 3.2 (statement confirmed; no restriction
relating p to dimension appears in the statement); Nekovar-Niziol 5.9 plus the Chern-character
passage from K_0 to cycles (not verified; the argument given is plausible and the redundancy
with Nekovar's Theorem 3.1(ii) is noted in the text); Zywina 1.2 (confirmed).

### 3.3 Computation-only

- Seed rows at u = 7 (companion).
- Raw logarithms r at u = 3/2 and 9/5 (line enumeration on reduced Fano surfaces). The fast
  replay re-assembles rows from stored r; it does not regenerate them. I ran
  `bash verification/replay.sh --check` on a scratch copy in the pinned shell: it passed in
  about five seconds. I did not run the full Sage line-enumeration replays or any companion
  replay.
- Root-number census to height 4000, fitted formula at 2, 3, 11, conductor and sign of
  Sym^5 E_{9/5}, the L'(3) enclosure (not replayable without an undistributed binary), and the
  sympow value. The paper labels all of these numerical and no theorem depends on them. That
  labelling is accurate.

I found no error in any printed number.

## 4. Exposition and organization

The paper is correct but dense, and its organization is uneven. Sections 1-4 and 8 form a
coherent paper. Sections 5 (second half), 7, 9 and the appendix are a sequence of addenda of
decreasing rigor. The dependency table in Section 1 is very helpful and should stay.

Abstract and README lede. Both state the object (E_u on a double cover of X_0(3), Fano cycles),
the result (rank >= 2 for density one, exception count, Griffiths corollary, z-line statement),
the mechanism (companion graph functional, one seed fibre, Hilbert irreducibility) and the
dependence on a computer-assisted companion. They agree with each other sentence for sentence.
Missing from both: (a) the one fully explicit infinite family, u = 7 mod 11155, which is the
strongest unconditional-in-form statement; (b) the boundary that only a lower bound is proved
and the exceptional set is not effective; (c) in the abstract, that the open set U of the
construction has an undetermined finite complement.

Notation collisions that slowed reading: w is 729/z and also the root number w(u), in the same
paragraph of Section 9; delta here versus delta in the companion; G is a Galois group and a
generator of R(F_p)[7]; k is 3/z, a field, and an exponent; N, D, P are binary forms while N is
also monodromy and P a cubic in the companion; f is the structure map, a residue degree and the
cubic f_h; M is a sheaf, its fibre, and (in the companion) a number field.

## 5. Major comments

1. Dependence on the companion. Theorems 1.1-1.3 and 6.1 are conditional on an unrefereed
   preprint, both for a hard theorem (companion Theorem 3.2) and for two machine-computed
   numbers. The paper says so, but the editor should handle the two submissions together, and the
   introduction should say in one sentence that the density theorem would fail to have any
   unconditional content if the seed row were wrong, whereas Propositions 7.1 and 9.2 provide two
   independent seeds (u = 3/2, u = 9/5) computed for this paper. In fact either of those fibres
   could serve as the seed for Section 4. Say so: it makes the density theorem robust against an
   error in any single enumeration, and it is free.

2. The open set U is not determined. (U3) and (U4) are defined by non-explicit conditions, and
   membership is certified only on the 23-adic disk, at 3/2, 9/5 and their Fricke/sign images.
   Every theorem therefore carries an unknown finite exceptional set, and a reader cannot decide
   whether A_u, B_u exist at, say, u = 1. The loci in (U1)-(U3) are zeros of explicit polynomials
   (discriminant of the pencil, discriminant and constant term of f_h). Compute them and list the
   rational points of the complement, and either prove that (U4) follows from (U1)-(U3) (the
   incidence recipe should be defined generically on every smooth member with D nonsingular) or
   state what is known. This also lets Lemma 8.1 be sharpened to an explicit list of CM
   parameters (possibly empty) rather than "at most eight for each j".

3. Relative cycle classes (Section 2 "Relative cycles", start of Section 4, Lemma 4.1). The
   density theorem needs: a relative cycle on E_U^5 over the non-proper base U; an action of the
   relative projector on the Leray spectral sequence with F_7 coefficients; the identification
   Pi R^5 f_* F_7(3) = M; and compatibility of the etale cycle class with refined Gysin pullback
   to a fibre and with reduction of coefficients. Each is standard, but the text cites only
   "Fulton, Ch. 6" and gives no reference for the cohomological compatibilities. Give precise
   references (for instance the cycle-class formalism of SGA 4 1/2 [Cycle] or Jannsen for the
   continuous classes, and a reference for correspondences acting on Leray), and state where the
   base point f(l_0) of the star is a section of the relative elliptic scheme. As written the
   lemma is believable but not checkable from the citations. The same applies to the
   chapter-level citations of Fulton Ch. 10 and the bare citations of Faltings and Katz-Messing
   in Lemma 6.3: give theorem numbers.

4. The density theorem is stated at its softest. Three inexpensive strengthenings or
   clarifications would raise the value of the paper: (a) the exceptional set is thin in the
   sense of Serre, which is the qualitative statement many readers want; (b) the linear part of
   G contains the image of SL_2(F_7) (the family is modular with non-constant j) and the
   companion proves GL_2(F_7) at the seed, so the image of rho can be determined; with that,
   say whether the translation part is all of M_* + M_* or explain why it is not known; (c)
   state explicitly that no fibre outside the disks is certified by Theorem 1.1, in the theorem's
   vicinity rather than only at the end of Section 4.

5. Section 9 and Remark 5.3 dilute the paper. Proposition 9.1 relies on Martin-Watkins 4.3, an
   algorithmic source, for the Sym^5 local root number; the needed fact follows in a few lines
   from the inertia characters (psi of order e on I_p, Sym^5 = sum of psi^{5-2k}) and Rohrlich,
   and should be proved in the text. The fitted formula at 2, 3, 11 is not printed, so the
   "Observation" cannot be read without the supplement: print it as a conjecture or drop it. The
   L'(3) enclosure is not reproducible by a reader (it needs an undistributed binary); either
   distribute the evaluator, add a second evaluation with public software at lower precision, or
   reduce the claim to "numerical evidence" without the word "rigorous". Remark 5.3's formal
   operator F is not induced by anything on a single fibre, as the remark itself says; the
   content is the two identities of Proposition 5.1, and "this settles one point left open"
   overstates a relabelling observation. I recommend cutting the remark to three sentences.

## 6. Minor comments

1. Section 1, line after Theorem 1.1: "the fibre at u = 7 gives two cycles on the fifth power of
   176c2" precedes any definition; move the dependency paragraph up or forward-reference.
2. Section 2: "Pi A_u = A_u" holds modulo rational equivalence (Pi is idempotent in the
   correspondence ring), as the companion says ("as cycle classes"). Say so.
3. Section 2, (U2): for rational u, h = 1 and h^2 = -3 never occur (h = 1 needs u^2 = 181 or 729/181;
   h^2 = -3 needs u^2 = 93 or 243/31). A sentence listing which parts of (U2)
   can fail over Q would help.
4. Lemma 3.6: justify or cite that phi_z has coefficients in Z[1/6][z] (it is in the supplement
   only implicitly).
5. Lemma 3.6 and the paragraph after Theorem 3.4: Stacks Tag 0H4M is cited twice for
   specialization commuting with proper pushforward; quote the statement once.
6. Section 4: say that the polynomial in the Hilbert step may have discriminant zeros inside U
   and that these, with the complement of U, are the O(1) omitted points.
7. Section 4, "the cover may contain a constant field extension": it does (the determinant of
   rho is a power of the cyclotomic character); say this rather than "may".
8. Section 6: the phrase "Kodaira types" is unnecessary; and "d = 7" for the twist at z = 12 is
   the paper's d = z - 5, which should be said.
9. Proof of Theorem 1.2, complex case: the relation is an identity in the Chow group, so the
   finitely many rational functions realizing the rational equivalence must also be spread out
   (the companion's Proposition 5.3 does this). "The cycles Gamma_i and the identity are flat"
   is unclear. Specialization over a base of dimension greater than one should be done along a
   chain of discrete valuation rings or by Fulton 20.3; cite the exact statement.
10. Related work: Griff^2(E_a^3), Griff^1(E_u^3) and Gr_1(E^3) use three indexing conventions in
    one paragraph. Unify.
11. Related work: the sentence on the tower paper is long; the degree bound and "solvable
    closure" are not needed here.
12. Remark 5.3: the question about u -> -u is in the paragraph following Problem 8.2 of the
    companion, not in the problem itself.
13. Section 7 table: say that the entries already include the factor 9 = (deg phi)^2 and, at
    167, the doubling correction; currently this is only in the appendix.
14. Section 9: "w(u)" for the sign collides with w = 729/z two paragraphs later ("z = 405,
    w = 9/5"). Rename the sign.
15. Section 9: "Where w(u) = -1 the order is odd, so Bloch-Kato predicts order at least three":
    the logic is Bloch-Kato (order = rank >= 2) plus oddness; "predicts" should attach to the
    combination. The following sentence on parity then repeats the conclusion; merge.
16. Section 9: the conductor 2^12 3^10 5^5 and the Euler factors at 2 and 3 are "imported
    software inputs". The factor at 5 is provable as in companion Lemma 6.1(1); do so.
17. Appendix, display for h_p: ends with a comma followed by a new sentence.
18. Appendix: "edge maps are doubled to remove their two-torsion ambiguity" at 167. Explain in
    one sentence why doubling and multiplying logarithms by 4 is legitimate (log_G kills
    2-torsion; companion Step 1 says t_ij is invisible, so is the doubling needed at all?).
19. Table 1, row "Computer-certified here": "the residue comparisons of Lemma 8.1" are
    hand-checkable; "certified" is heavy.
20. Abstract: "the Griffiths group ... of the complex fifth power of E_u": "fifth power of E_u
    over C".
21. Bibliography: Zywina is cited as arXiv v1 (2010); Shnidman-Sweeting entries should carry
    arXiv identifiers and versions since theorem labels are quoted.
22. Theorem 1.1 could state the integer-count O(sqrt(H) log H) that Section 4 proves in passing.

## 7. Recommendation

Minor revision, conditional on the companion paper being accepted (the two should be refereed
together). I found no mathematical error and no incorrect printed number; every companion
statement the main theorems use is imported exactly. The revision should make U explicit
(major 2), supply checkable references for the relative cycle-class formalism (major 3), record
that three independent seeds exist (major 1), and trim or firm up Section 9 and Remark 5.3
(major 5). If the editor prefers free-standing papers, the alternative is to merge Sections 1-4,
6 and 8 into the companion as a final part; the material is short enough once the addenda are
trimmed.

## Process detail and disclosure

- AI assistance disclosure: present in the manuscript (unnumbered section before the
  bibliography) and in README.md, same wording.
- Manuscript: Table 1 and the appendix paragraph "What is checked, and at which level" describe
  the release check and replay levels; Section 9 says the enclosure "needs the Ergodis evaluator,
  and no evaluation by other public software is included". These are reproducibility statements
  and acceptable, though the last reads as a workflow caveat.
- README.md: `make manuscript`, `make release-check`, "pinned development environment",
  byte-comparison of the PDF. Acceptable for a repository README.
- verification/README.md: "stored native Ergodis and Evolve outputs" (internal tool names with no
  explanation), "took about 19 minutes with 10 workers", "the Ergodis tools binary in
  ERGODIS_BIN, which is not distributed", "eight-point good-model checksum" (undefined), and
  "seed-inputs ... this script proves neither" (a note to self). These should be rewritten for an
  outside reader.
- literature-audit.md and claim-proof-novelty-ledger.md sit in the paper directory, are tracked,
  and contain task identifiers, review-round labels and "NOT checked against the source" notes.
  The audit header says it is excluded from export; confirm the ledger is excluded too.
- No drafting history, reviewer names or response text appears in the manuscript itself.
