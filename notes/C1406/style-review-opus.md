# Editorial review of sym5-griffiths-all-depth against papers/style-guide.md

Items are ordered by impact. Line numbers refer to `sym5_griffiths_all_depth.tex` as pasted.

## Highest impact: opening sequence, hierarchy and trust boundary

1. **The main theorem arrives too late (Introduction, lines 56–97).** The reader must pass three notation-heavy paragraphs and the full (H1)–(H3) block before reaching Theorem `thm:all-depth`. That block uses objects not yet defined: R_t, K_v, s_n, κ, F(V_s), "admissible" and "A₅-equivariant incidence maps". κ is first defined at line 246.
   - Split line 60 into three short paragraphs: the curve, the Sym⁵ Griffiths group, and the Galois representation V_ℓ.
   - State the theorem immediately after line 64, citing "inputs (H1)–(H3) of the next subsection".
   - Rewrite each input as a one- or two-sentence summary with a theorem-level citation.
   - Move the explicit formulas to the start of the tower-model section (`sec:kummer`) and of the detector section (`sec:detector43`), where they are used. Formulas include the cubic `eq:g-cubic`, the polynomials a(t) and b(t), the base cycle B, and the scaling factor (q−1)²/10.

2. **There is no plain-language key-idea paragraph (Strategy subsection, lines 100–104).** Insert one paragraph before the mechanisms that states the actual idea. The detector at p = 23 returned to w only every third step, which is the bottleneck. The new idea is that w ≡ 8 (mod 43) is a fixed point of the modular correspondence. One local detector value therefore serves every depth, and a(8)b(8) is a square mod 43, so transport adds no local sign. On the Kummer side, isogeny-volcano rationality turns each prime's contribution into an eventually periodic finite-state machine. Finitely many checks therefore cover all n. Also add a one-sentence reading map. First-pass readers should retain Theorem `thm:all-kummer` and the conclusion of Theorem `thm:detector43`. They may skip the enumeration algorithm and Table `tab:det43`.

3. **Strip implementation detail from the strategy paragraph (line 102).** Cut "exhaustive C/OpenMP enumeration", "independently cross-checked in Rust at +s across all 13.68×10⁶ non-identity fixed lines" and the full residue vector r. Cut "Crucially". End with the mathematical consequence: the local Abel–Jacobi class at 43 is nonzero at every depth. Apply the same treatment to line 100: drop "(551,880 classes)" and the depth-3,6,9,12 result, which is secondary and not part of the main theorem.

4. **Checker filenames interrupt proofs, which section 4 of the guide forbids.**
   - Affected lines: 145 (inside a lemma statement), 165, 198, 228, 237, 260, 280, 331–332 and 407.
   - Replace each filename with the mathematical description of what was computed and its search domain.
   - Move the filenames to the verification ledger (Table `tab:verif`) as an "Entry point / script" column.

5. **Declare the trust category for each computation once (end of the Strategy subsection, and the ledger).**
   - Add one sentence in the strategy subsection naming the statements that rest on trusted program executions: Theorem `thm:all-kummer`, Theorem `thm:pair`, Theorem `thm:twosided`, Proposition `prop:functional43`, Theorem `thm:detector43`, and the Gröbner step of Proposition `prop:spec43`.
   - In Table `tab:verif`, add a trust-category column (proved in text / imported / independently reproduced execution / single execution).
   - In the same table, add toolchain versions (Python/SymPy, C compiler with OpenMP, Rust) and the search domain with its completeness argument.

6. **Fix the misassigned rows in Table `tab:verif` (lines 433–436).**
   - Proposition `prop:degree` is a group-theory proof given in the text, not a walk certificate.
   - Lemma `lem:endpoint` rests on Kohel's theorem; only its auxiliary-factor nonvanishing is computational.
   - Proposition `prop:return43` is not checked by "SymPy determinants + tensor contractions".
   - "a(8)b(8) = 12²" should read "≡ 12² (mod 43)". Replace "+" with "and".

7. **The proof of Proposition `prop:functional43` (line 280) contains no mathematics.** State what is contracted: the 3-dimensional invariant space, the 300 measurement equations, and how the four-term functional is extracted. Then give the trust category. Define "measurement matrix m_{g,i}", "graph scaling factor" and "graph functional" at first use, or cite them at theorem level in the Fano-Selmer companion paper (`FanoSelmer`).

## High impact: proof structure

8. **Paragraphs in the proof of Theorem `thm:all-depth` are over-dense (lines 372–378).**
   - Split line 372 into three steps: localization at depth n, sign compatibility via the local square, and globalization by restriction–corestriction.
   - Extract line 374 as a lemma, for example `lem:big-image-17`: the mod-17 image contains SL₂(𝔽₁₇), so H¹(P_n, T₁₇) is torsion-free.
   - Extract the algebraic-triviality argument at line 376 as a separate lemma.
   - Expand the one-sentence "spreading out" step at line 378 by one or two sentences, or cite a source for it.

9. **Two results are listed in `\uses` but never cited in the proofs.**
   - Lemma `lem:amplification` is listed in `\uses` of `thm:all-depth` but never cited in the proof. Cite it at line 380, where U_n becomes trivial over P_n and contributes 3ⁿ classes, or remove it.
   - Proposition `prop:twosided-groups` is never cited in the proof of Theorem `thm:twosided`. Cite it where the proof works over M_N.

10. **Theorem `thm:detector43` mixes computed output with the theorem (lines 283–301).**
    - Move items 1–2 and the residues into a computational proposition, and keep "the local Abel–Jacobi class of X_{t_n} is nonzero" as the theorem.
    - The statement says "at both conjugate markings", but the identity class h = 1 is enumerated only at +s. Make the statement match.
    - Restate "0 conjugation conflicts" and "0 mismatches" mathematically: "r satisfies all 300 linear equations".
    - Drop the stray datum κ(T₁) = (2, 15), or move it to the table caption.

11. **The proof of Theorem `thm:detector43` contains implementation narrative (lines 327–332).**
    - Keep the pivot-chart partition, which is the completeness argument, and the path-independence argument.
    - Move the bullet lists to the appendix. These include log/antilog tables, Sylvester determinant, "compiled fresh from the checksum-verified source", and bit-for-bit reproduction at p = 23.
    - Replace "an assertion aborts if no non-degenerate path exists" with the mathematical statement: "every line admits a non-degenerate path".

12. **Circular forward reference in Proposition `prop:spec43` (line 267).** Nonemptiness of the special fiber of 𝒰₄₅ is witnessed by Theorem `thm:detector43`, which itself uses `prop:spec43`. Exhibit one explicit line instead.

13. **Lemma `lem:endpoint` has hypotheses that are not shown (lines 137–148).**
    - The hypothesis "no special vertices" is never verified for 17, 43 and 107. State it at line 137.
    - The primes 7057 and 479533 appear in the lemma and in Theorem `thm:pair` without any ordinarity record.
    - Move "(checked explicitly by the certificate …)" out of the statement.
    - Replace "follows immediately" at line 150 with the cancellation step.
    - Split line 137 into two paragraphs: the definition of a nonspecial vertex, and the data for the three primes.

14. **The completeness steps in the finite-state argument are left implicit.**
    - At line 153, add one clause explaining why the transition is well defined on residues mod p² (g′_t(u) is a unit and the coefficients depend only on t mod p²).
    - At line 171, spell out the three-case cover: even n uses 43, odd n ≢ 5 (mod 16) uses 17, and odd n ≡ 5 (mod 16) uses 107.
    - Remove the argument-bearing parenthetical at line 169.

15. **Split item 3 of Theorem `thm:all-depth` into a corollary (lines 91–95).** The m_n(r) formula is an imported refinement at a different conceptual scale from items 1–2.

## Medium impact: notation and terminology

16. **Resolve notation collisions.**

    | Symbol | Conflicting roles                                                                         |
    |--------|-------------------------------------------------------------------------------------------|
    | T      | T_ℓ module (60); point T₁ (271); module T (234); polar form T(P,P,Q) (327)                |
    | H      | hyperplane (246, 271) vs. group H_n                                                       |
    | q      | label index (246) vs. field size                                                          |
    | m      | θ² + 3θ + 9 vs. depth m vs. V_m(E)                                                        |
    | s      | marking vs. ⌈log₃ r⌉ (93)                                                                 |
    | ε      | character vs. indicator (93) vs. dual number (331)                                        |
    | e      | cofactor vs. coordinate vs. basis vector e_i                                              |
    | W      | A₅-representation vs. Artin twist in Lemma `lem:amplification`                            |
    | ℓ      | prime vs. line ℓ₀ vs. tensor ℓ_S                                                          |

    Also unify the near-synonyms "Möbius action" (line 123) and "affine action" (line 397).

17. **Undefined symbols in the setup paragraphs of the detector section (lines 246 and 271).**
    - α, β, δ, Φ, A(t), B(t), ℓ₀, L_y and L_w are undefined in line 246. Convert the single-sentence list into a displayed notation list with theorem-level citations.
    - Line 271 also asserts the centralizer shapes without proof. Split it into group setup, twisted Frobenius, and discrete logarithm, and justify the shapes.

18. **Add one-clause glosses at first use** for "isogeny volcano" (line 100), "Kummer independence" (line 64), "Fano fixed-line detector" (line 64), and "status one/absent" (line 126). The guide asks for an operational gloss whenever an adjacent expert could read a term differently.

## Medium impact: process words and sentence discipline

19. **Remove process and delta framing.**
    - Line 64: "This paper removes both restrictions … obtaining … (scaled value …)". State the claim and drop the residues.
    - Line 331: "compiled fresh".
    - Line 422: the p = 653 "auxiliary cross-check" has no role in the paper. Cut it or explain what it certifies.
    - "independently cross-checked" at lines 102 and 165 belongs in the ledger.

20. **Rewrite participial endings that add second claims.** Examples: "establishing" (100), "avoiding" (102), "giving" (123), "yielding" (74), "preserving" (372).

21. **Move argument-carrying parentheticals into sentences.** Examples are at lines 60 (Koszul sign), 79 (unit and scale factor), 193 (multiples-of-3 bound) and 376 (coniveau).

22. **Lemma `lem:local43` (lines 239–241): replace the two large rationals with v₁₇ = 1**, or with their factorization. Only the valuation matters.

23. **Lemma `lem:local-bk` (line 365): replace "by the same weight/monodromy check"** with the actual reason φ has no eigenvalue 1.

24. **Remark `rem:outer` (line 338) is one sentence carrying two relations and a group-theoretic explanation.** Split it into three sentences.

## Lower impact: tables and conclusion

25. **Table `tab:det43`.** Expand "Mark" to "Marking" and "Rep" to "Class representative". The caption's encoding "a₀ + 43a₁" should name the 𝔽₄₃² basis (a₀ + a₁s).

26. **Conclusion (lines 412–417).**
    - The opening sentence restates the abstract and uses the undefined metaphor "activates", which recurs in the second open problem. Replace it with what the construction teaches: period-one fixed points of the modular correspondence make a single local detector serve every depth.
    - Separate proved boundaries from plausible extensions.
    - Give the third open problem (Sym⁷) enough context to act on: what a "primitive geometric seed" would be, and why weight seven needs one.
    - Add the natural open question of which other curves admit a period-one return.

## Checks that pass

27. **Front matter, labels and companion naming need no change.**
    - All labels are semantic, and there is no `\tag` or hard-coded equation number.
    - The title case and the date "December 2026" are correct.
    - Companions are named by title at first mention and cited afterwards.
    - The AI assistance disclosure is present before the bibliography in standard form. Do not edit it. Diff it against the disclosure in the Fano-Selmer companion paper before export.
