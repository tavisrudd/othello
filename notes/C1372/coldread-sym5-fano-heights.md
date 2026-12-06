# Referee report (cold read): "Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve"

Manuscript read: `papers/sym5-fano-heights/sym5_fano_heights.tex`, every file under `sections/` that it inputs (all thirty-odd files, in full), `refs.bib`, `README.md`, `verification/README.md`, and the certificate `verification/green/certificates/target.txt`. Companion text consulted read-only: `~/src/math-papers/sym5-fano-selmer` (the paper cited as [Rudd]). Replays run: `python3 verification/check.py`, `python3 verification/crossing-example.py`, `sha256sum -c SHA256SUMS` (all pass; the hash of `SHA256SUMS` equals the one printed in Appendix A). Statement numbers below were assigned from the source order without a fresh build and may be off by a few; where it matters the LaTeX label is the reliable identifier (e.g. "Proposition 2.9" = `prop:eleven-mean`, "Proposition 5.1" = `prop:green-heights`, "Proposition 5.2" = `prop:marked-source-specialization`, "Proposition 5.13" = `prop:mixed-frame-content`, "Lemma 5.27" = `lem:diagonal-cusp-exponents`, "Proposition 7.3" = `prop:leading-term-criterion`). Not run: the Green replay (`verification/green/replay.py`, needs `uv` and package installs), the native Ergodis replays, the quadrature regeneration.

---

## 1. Summary and contribution

Let E be the elliptic curve 176c2 and X = E^5. The companion paper constructs two homologically trivial codimension-three cycles A, B on X from Fano surfaces of two cubic threefolds, shows their 7-adic Abel–Jacobi classes form a basis of the integral Selmer lattice of Sym^5 T_7(E)(−2), and shows ord_{s=3} L(Sym^5 E, s) = 2. The present paper sets out to compute the 2×2 Beilinson–Bloch height matrix H of (A, B) without using the L-function, to enclose L''(3)/(2Ω) rigorously, and to compare.

The claimed results are:

1. (Theorem 1.1, Section 2.) A reduction, via a height identity of K. Gu, of h(C_i, C_j) to a sum of local Haar means of log|f_ij| for a rational function f_ij on X whose divisor is a signed sum-divisor; with f_ij normalised at Gauss points, all finite local means vanish except at 11 in the BB entry, where the contribution to H is (496/45) log 11. The value comes from a tropical wall-crossing enumeration on the Tate skeleton (R/6Z)^5.
2. (Sections 4–5.) The archimedean means are obtained by continuing the normal functions of the two cycles along the parameter line of the family (u-line), integrating an inhomogeneous Picard–Fuchs system with certified Taylor enclosures. Three "frames" (rational functions on the family) are used; each is tied to the target function f_ij by a rational scalar λ_ij whose prime factorisation is determined by geometric arguments: |λ_AB| = 11^{1105920}, v_3(λ_BB) = 4423680, v_11(λ_BB) = −2678784, all other valuations zero. The result is R = |det H| = 128422088.5860749806… with radius 3.9·10^{-52}.
3. (Section 6.) A certified enclosure of κ = L''(3)/(2Ω), relative radius 5.08·10^{-45} (3.21·10^{-49} using L(3) = 0).
4. (Section 8.) κ/R agrees with q_0 = 1/(2^13·11^3) within the enclosure.
5. (Section 7.) Local Tamagawa-type factors (c_11 = 1620/1331, c_2 = 2^{1+k_2} with k_2 undetermined, c_p = 1 otherwise), divisibility 180 | I of the saturation index, the dual-lattice index j_5 = 1 at five via a fixed-point specialisation at 181, and a conditional criterion: under stated hypotheses the Bloch–Kato formula holds iff qI^2 = (810/1331)·2^{k_2}·J·s.
6. (Section 3.) A separate formula for the diagonal heights on the source intermediate Jacobians, whose numerical evaluation is stated to be open and which is not used in the comparison.

The combination of an explicit rank-two height regulator for cycles of codimension three with a certified central second derivative is, as far as I can tell, new, and the agreement in item 4 is striking.

## 2. Significance and scope; positioning

The introduction positions the work against (a) the proven rank-one formulas (Zhang for Heegner cycles; Yuan–Zhang–Zhang for Gross–Kudla–Schoen), (b) Golyshev's rank-one numerical comparison with archimedean extension heights and no cycles, (c) Buhler–Schoen–Top (rank-two bounds, no heights), (d) A'Campo–Bekki–Horawa and Golyshev–Kerr (higher regulators at non-central points), and (e) Bloch–de Jong–Sertöz and Burgos Gil–Gubler–Künnemann on the local techniques. The two "to our knowledge" sentences are carefully delimited (simple Hodge structure of level > 1; explicit cycles of codimension > 1; both sides evaluated independently; 2×2 determinant with a second derivative). Within those delimiters I am not aware of a competing computation. Two remarks:

- The first priority sentence is a 60-word single sentence with five qualifiers. Each qualifier is doing real work (excluding Heegner cycles on Kuga–Sato varieties, GKS cycles, Golyshev), and the reader should be told which prior work each one excludes.
- The weight of the result as *evidence for the conjecture* depends on what the numerical agreement actually tests. See Major Comments 1 and 2: the agreement is a strong test of the transcendental content of R and of the *relative* normalisations of the three entries, but it is blind to common rational rescalings and, as written, it is also blind to the headline constant 496/45.

Scope is a single curve and a single pair of cycles. The 2-part of the candidate (2^13) is unexplained, and rationality of κ/R is open; the paper says so plainly. The result is therefore a high-precision numerical confirmation "up to an undetermined power of two and the unverified index/Sha data", which is still a worthwhile contribution for an experimentally oriented or a strong specialised journal, provided the argument can be made checkable.

The paper rests on three unrefereed sources: the author's companion [Rudd] (Zenodo v0.6.0, dated the same day), the author's [SixAxis], and Gu's arXiv preprint (v2, October 2026), from which the central height identity (Theorem 1.3, Proposition 5.3, Remark 1.5) and several auxiliary statements (Lemma 3.1, Proposition 3.4, Theorem 3.5, §4, Proposition 5.2) are taken. The entire finite/archimedean decomposition, including its sign and the factor 1/(2N·5!), is downstream of Gu's theorem.

## 3. Correctness

The manuscript is about sixty to seventy dense pages with roughly seventy numbered statements. I could check arithmetic and internal consistency in many places, and logical structure in most; I could not verify the deep geometric steps line by line at the level of detail given. I separate the three categories requested.

### 3.1 Checked by me and found consistent

- Conversion chain in Proposition 2.9: Σ 2^k U_k = 329121792 from the displayed table; /(4·243) = 1015808/3; ×(−1/4) = −253952/3; ×(−1/7680) = 496/45.
- Worked crossing (Section 2, crossing example): b + Ay = t·v with y = (1/3, 5/6, 2/3, 1/6), t = −2/3; normal (0,−2,−1,1,1) annihilates all four columns; contribution −128. Reproduced by `crossing-example.py`.
- Lemma 2.8 (three-division mean): the pole weight 81·2d/3 = 54d, the ρ-function argument and the final formula are correct.
- Lemma 2.6: Σ v v^T = I + 11^T for the six primitive vectors and 3(I + 11^T) for the ten triple indicators; Cauchy–Binet sums 3 and 27; lengths 6 and 2; degrees 108 and 12.
- Lemma 2.4 (dyadic valuation): the model Y'^2 + hY' = X'^3 + (8/u^2)X'^2 − (56/u^4)X' is correct; the tame-descent argument for 3 | k is sound. (See minor comment 6 on the description of the extension.)
- Lemma 2.3: det(−M_γ) = +1 and α = −1 follow; the displayed vector has a misprint (minor comment 5).
- Section 3: the monomial coefficients 2, 40, 60, the table of Fourier coefficients, and M/2 = −2h(x_0,x_0) − 2b_1 − 2b_2; deg u = 6^6 and 2^6·3.
- Section 5: leading coefficient 11664·19200000 = 223948800000 of P_*; P_*(27) = 11664·22^5·C(−27) with C(−27) = 22394880, equal to the stated 1346200212461322240; 75/64 and −45/64; residue 4860/(2πi√27); gauge residues −87480 and −135000 and their match with −14580 log|u^2−27| + 82080 log|u^2−5|; the three degrees 4320, 7776, 8928 and their residues mod 11; m = 32·3840·144 = 17694720; m/16/7680 = 144; 7680·69984 = 537477120; 2·537477120/243 = 4423680; 7680(82080/243 + 496/45) = 2678784; 2B < 11^40 for the Bézout bound; tail bound (8j−5)/10 with 114 terms.
- Proposition 5.1: −r_ij/7680 reproduces a_ij; a_BB + (496/45) log 11 reproduces H_BB; H_AA·H_BB − H_AB^2 reproduces R to the digits I carried.
- Section 6: both κ intervals have the stated relative radii; R·q_0 lies within 10^{-54} of their common midpoint, so the stated bounds on |κ/(Rq_0) − 1| hold given the enclosures. An independent double-precision evaluation of Ω from the AGM formulas gives 2κΩ = 40.14679, inside the companion's interval 40.146611 < L''(3) < 40.146971.
- Section 7: the algebra from qI^2 = (810/1331)2^{k_2}Js to N^2/s = 2^{10+k_2+j_2}; (27,22) lies on D; a_5(E) = −3; H = (68,123) lies on y^2 = x^3+8x+70 over F_181; −1 + 1/4 = 3 in F_5.

### 3.2 Proved in the paper (arguments given; my level of confidence)

- *Reduction to local means (Prop. 2.1), scalar normalisation, vanishing away from 11.* Clear modulo Gu's theorem. I regard this as proved conditional on the import.
- *Cells, slopes, offsets at 11 (Lemma 2.6, §2.3 detail).* The local models uv = s, hk = s, the one-direction-per-node argument and the length calibration are convincing. The fifteen plane offsets and corner signs are "finite arithmetic inputs" from Hensel lifts: computation.
- *CM anchor (Prop. 4.1).* Correct and pleasant.
- *Forcing polynomial (Comparison 1).* Degree bound ≤ 5, denominator lattice D_src^{-1}Z, two exact branch values, then numerical isolation of four coefficients. The logic is sound provided (i) Saito's comparison applies as used and (ii) the two branch derivatives 75/64, −45/64 are right. Step (ii), Proposition 5.2, is the least checkable proof in the paper: the limit Fano surface at the chordal and five-cusp fibres, the "sweep" argument, and several pages of unexplained explicit constants.
- *Mixed frame (Comparison 2).* Chain: primitive deck-anti-invariant frame F_0; Haar mean of log|F_0| equals the continued potential because both have the same dd^c, o(log) growth at punctures and the same value at the CM point; λ_0 supported at 11 with exponent m/16; m = 32N·c_+ via a compactly supported rigid cup product on the exceptional curve of a blow-up at (11, u^2−5); c_+ ≡ 144 mod 11^90 by exact recurrence; |m| ≤ B by Bézout. The architecture is coherent and the final integrality step (congruence + archimedean bound) is rigorous given the identity m = 32N·c_+. That identity uses, in a few pages: existence of a common regular projective model with adapted Mumford fans (unimodular triangulation via Haase–Paffenholz–Piechnik–Santos with a ramification index of size 16!·…), logarithmic Picard models, δ-forms, Tsuzuki descent, CCM specialisation, and a generic-probe argument. Each ingredient is plausible; I cannot certify the assembly, and several steps are asserted in one sentence (e.g. the identification of the closure pairing with the Čech residue "with the stated sign", the unit-pairing normalisation, "divide by six on descent").
- *Diagonal frames (Comparison 3).* Chordal normalisation F_A(5) = 1; harmonic comparison fixes the slope 82080 at z = ∞; c = F_A(−27) is a {2,3,5}-unit with exponents < 2^184 by an arithmetic Bézout bound, then |c| = 3^{537477120} by lattice exclusion from a 133-digit numerical value; orders at 3 by a Katz–Mazur chart; at 2 by a closed-disc argument; at 11 by log-Picard comparison of Tate profiles. Again coherent; again long chains of terse assertions (uniform support of specialised cycles on all traits; Chow-form extension; finite flat extension of the kernel at 2).
- *Analytic enclosure (Prop. 6.1).* Standard and clearly written; the four error terms are explicit. This is the most readable proof in the paper.
- *Section 7.* Saturation at 2, 3, 5; local factors; dual index at five. The proofs are compressed but each step is stated. The five-index theorem (equivariant localisation at 181) is a nice argument; the constant λ "depending only on the generators, twists and slot order" is never computed and need not be, since only its non-vanishing and equality across the two markings is used. The equality across markings is asserted ("The shared Frobenius, generator, elliptic character, slot order and base-field orientation fix that scalar on both traits") and should be justified in two or three more sentences, since a relative sign would turn 3λ + 3λ into 0.

### 3.3 Imported statements, and whether they are stated exactly

Checked against the companion repository (`sym5-fano-selmer`, HEAD 3dbbb37):

| Import as cited in the heights paper | Companion text | Verdict |
| --- | --- | --- |
| Definition 2.3, Proposition 2.4 (edge maps) | `def:edge-maps` = 2.3, `prop:edge-maps` = 2.4 | Numbers match. Content not compared line by line. |
| Lemma 2.2 (κ_0, κ_w, c = −21/11), Definition 2.10 (A, B) | Lemma 2.2 and Definition 2.10 | Exact match of maps and constants. |
| Cycles: C_i = ΠCe(V_i) = ΠV_i "are the cycles of [Rudd]" | A = pushforward of ½(Z_s + Z_{−s}), Z_s = Π(Y − [−1]_*Y) | Agree: ½·2Π(Y + σY) = ΠV. The heights paper's Π is the 3840-element signed average, the companion's is the 120-element signed average composed with π_1^{⊗5}; they agree rationally by the identity Δ − Γ_{[−1]} = 2π_1 proved in Lemma 2.2 of the heights paper. |
| Proposition 2.6: "integral elliptic odd correspondence agrees rationally with (1 − [−1]_*)/2" | Prop. 2.6 states only that Π is an idempotent projecting to Sym^5 and that [−1]^* acts by −1 on ΠH^5 | **Not stated in the cited form.** The needed Chow-level identity is proved inside the heights paper; the citation should be dropped or corrected. |
| Lemma 3.3 (degree 16) | Lemma 3.3, characteristic zero | Exact. |
| "Lemma 3.3, the proof of Theorem 3.2 … fixes the positive Rosati form on the root star to 2(I + 11^T)" (also "[proof of Theorem 3.2, Step 3]" for the Pfaffian rule) | Step 3 of that proof is about H^2 of the Fano surface over F_p with a finite coefficient field, cup form 4·I_0 | **Not stated in the cited form.** The characteristic-zero statement does follow in two lines from equivariance plus degree 16 (c^2·det diag(2,2) = 16 gives c = 2), and the paper should give that derivation rather than cite a mod-7 argument. |
| §6 local factors, completion, functional equation | Lemma 6.1 (Euler factors 1 and (1−11^{-s})^{-1}, exponents 12 and 5, signs −1, −1, +1), Lemma 6.2 | Exact. |
| L(3) = 0, order two | Theorem 1.2 | Exact; consistent with the enclosure here. |
| Theorems 1.1, 6.12, §6.8, (25) | Present with those numbers | Numbers match; content not re-derived. |
| §4 wild inertia at 2 | Present | Consistent. |

Not checked: Gu (every cited item), [SixAxis], Saito's Corollary 1, Dummigan–Watkins Prop. 3.3(2) and 4.2, Miller's Table 3, Berger/Perrin-Riou, Katz–Mazur, the log-Picard results, D'Andrea–Krick–Sombra, HPPS. None of these is restated in the paper; they are cited by number only. For Gu and Saito, on which every sign and factor of the height formula depends, the statements must be reproduced verbatim with a dictionary of conventions.

### 3.4 Checked only by computation or consistency

- The wall enumeration giving 0, 0, 496/45 (11,520 rows; two enumerations sharing the marked squares). Portable re-aggregation reproduced by me; regeneration requires the Ergodis toolchain.
- The fifteen offsets and 45 corner signs (Hensel lifts).
- Smoothness certificates (sextic-rank tests at 3, 7, 11, 23, 181 and the integer-minor gcds).
- The exact recurrence for c_+ mod 11^90.
- The Bézout degree ledger (bounds such as 165787 and 2^21 come from a "degree circuit in the supplement").
- Coefficient isolation of P_* (interval least squares, 18×14) and the lattice separation for |c|.
- The Green continuation itself, the quadrature, the periods.
- Consistency checks that do not enter the proof: fixed-source residual 1.9·10^{-69}; a_AA = 243 a_BB at the CM fibre; deck-sign check on the path to u = −7; PARI agreement to 29 places; normalisation check 67500.

## 4. Exposition and organisation

**Abstract and README lede.** Both state the object (176c2, Sym^5, two Fano cycles), the result (agreement of q with q_0 to relative 5.08·10^{-45}), the mechanism (local intersections plus continuation of normal functions) and the boundary (hypotheses; rationality and equality open). They agree with each other; the README's "to 44 digits" matches the abstract's bound. Points to fix:

- Both say "We prove a leading-term comparison" / "We prove that … agrees". What is proved is an interval enclosure that is computer-assisted and depends on unrefereed imports; "computer-assisted" appears in the theorem headers but not in the abstract or lede.
- The title announces "Finite height contributions"; the abstract leads with the leading-term comparison. The paper's main result is the comparison; Theorem 1.1 is one input (and, by Major Comment 1, an input whose constant drops out). Title, abstract and Section 1 heading ("The finite height matrix") should be aligned.
- "In rational rank two the dual Selmer lattice has index five in the primal lattice" is unintelligible without Section 7 (which prime, which lattices).
- The README states "The factor 2^13 remains unexplained" and that the finite/real split is frame-dependent; the abstract says neither. Both belong in the abstract.
- The README cites the Family preprint; the paper does not.

**Organisation.** The introduction is two pages and does not contain a statement of the main comparison as a theorem; the first displayed theorem is the finite matrix. Section 5 is some forty pages of nested "Comparisons" with forward references (the proof of Proposition 5.6 invokes "the paragraph 'The chordal anchor at eleven' of Comparison 3" and Lemma 5.x proved thirty pages later; Lemma `lem:mixed-three-unit` is used for notation in `prop:diagonal-chordal`; `lem:mixed-dyadic-unit` supplies the axis presentation used everywhere afterwards). There is no linear dependency order. Proofs routinely run two to four pages as an unbroken sequence of assertions, each of which is a small lemma.

**Notation.** The paper contains a table apologising for overloaded symbols (G, W, R, P, X, u). The overloading is far wider: N (3840; I/180; en), H (height matrix; 6I − 11^T; hyperplane class; H_k; H_±; H(z)), C (cycles C_i; polynomial C(z); curves C; cyclic group; constants), A, B (cycles; matrices; short coefficients; amplitudes), S, D, L, T, K, Q, U, M, b_1 (two different values, −1/5184 and −15625/39204, in different gauges), q, s, r, k, h. In a paper where the result is a product of normalisation constants this is a correctness risk, not just a stylistic one.

**Section 3** is declared unused ("the global comparison passes directly from Section 2 to Sections 4 and 5"), its numerical evaluation is "open", and it refers to "unreplayed integration pilots", "fitted coefficients" and "sheet 2". It should be removed to a separate note.

## 5. Major comments

1. **The headline constant 496/45 cancels identically from R, yet Section 8 claims the comparison tests it.** By Section 5, v_11(λ_BB) = −7680(82080/243 + 496/45), where the second summand is exactly the mean valuation of f_BB from Proposition 2.9. Hence a_BB = h^ind_BB + 576 log 3 − (82080/243 + 496/45) log 11 and H_BB = a_BB + (496/45) log 11 = h^ind_BB + 576 log 3 − (82080/243) log 11. Had the wall count produced any other number c', a_BB would shift by −(c' − 496/45) log 11 and H_BB, hence R, would be unchanged. (The certificate is consistent with this: "BB total" has a smaller radius than "BB infinity".) The statements in Section 8 that "omitting that finite term raises the determinant by about 2.4%" and that the 44-digit agreement is "the strongest numerical evidence for the local calculations … including the sign and size of that correction" are therefore incorrect as evidence claims: the 2.4% arises only if a_BB is held fixed, and a_BB was defined using the same constant. What the agreement does test at the finite places is 144 log 11 (mixed entry), (82080/243) log 11 and 576 log 3 (BB entry), and the *vanishing* statements for the AA and AB profiles. The paper must (a) say this explicitly, (b) withdraw or reword the evidence claim, (c) state what independent support 496/45 has (at present: two enumerations sharing the same marked cells), and (d) reconsider the title and the prominence of Theorem 1.1. If an independent test is wanted, the natural one is the unfinished Section 3 route or a direct numerical evaluation of r_BB by integration on E^5(C).

2. **State precisely what the 44-digit agreement does and does not test, and how q_0 was chosen.** q_0 is found a posteriori (the certificate shows a bounded-height recognition search), and 2^13 is unexplained. The comparison is invariant under A → αA, B → βB and under a common rescaling of the pairing, so any rational normalisation slip of that type (the factor 2 in C_i = 2ΠCe(Y_i); the half-trace; 1/(2N) versus 1/N; the weight ½ on real currents; the elliptic cup "4"; the factors 3^5, 3^{-7}) would be silently absorbed into q_0, in particular into its power of two. Conversely the comparison is sensitive to the relative normalisation of H_AA·H_BB against H_AB^2 and to every transcendental ingredient. The paper should contain a short section that (i) records the selection procedure and proves uniqueness of q_0 among rationals of bounded height in the enclosure (a continued-fraction statement), (ii) lists which normalisation choices are and are not tested, and (iii) makes clear that "the Tamagawa factor accounts for 11^3" and the cancellation of 3^4·5 against 180^2·5 are consistency observations under the conditional criterion, with the power of two free.

3. **The imported height identity and the infinitesimal-invariant comparison must be stated exactly.** Proposition 2.1 derives the factor −1/(2N·5!) and the sign from Gu's Theorem 1.3, Proposition 5.3 and Remark 1.5 in eleven lines; Comparison 1 relies on Saito's Corollary 1 for the factor 2N between the edge class and the derivative of the normal function, and on a (2πi)^{-3} bookkeeping argument. None of these imports is quoted. Please reproduce each imported statement verbatim, with its hypotheses and conventions (which pairing, which normalisation of arithmetic degree, which sign for codimension three, absolute versus relative height), and give the translation. The same applies to the two companion citations identified in §3.3 above that do not say what they are cited for. Dependence on an October 2026 preprint for the foundational formula should be acknowledged in the introduction.

4. **Section 5 is not refereeable in its present form.** I do not claim an error; I claim that a reader cannot verify the proofs of Propositions 5.2 (branch derivatives), 5.5–5.11 (exceptional order m), 5.19–5.33 (diagonal frames) from the text. Typical problems: constants appear without derivation ("the incidence parameter correction is −8/5 and B_p = 4/375 − 4t/1125"; "radical derivative (50388480 − 59626368t)/343"; det D = 1280t/243 − 2048/81); key identities are asserted with "by the same argument" pointing to a different setting; uniformity statements over "every trait" are proved by a sketch (Chow-form graph is quasi-finite hence an isomorphism) repeated in three places with variations; sign and orientation choices are settled by phrases such as "with the stated sign" or "up to a common orientation sign". The section needs to be restructured into a linear sequence of lemmas, each with a self-contained statement, with the explicit computations either displayed or delegated to named, hashed supplement files with a stated replay command. A diagram of the logical dependencies (the supplement has one in DOT form) belongs in the paper. Given the length, the author should consider splitting: (I) finite places and the frame scalars, (II) archimedean continuation and comparison, (III) the arithmetic of Section 7.

5. **Independent numerical corroboration of the frame scalars is missing and is cheap relative to the rest.** The exponents 1105920, 4423680, −2678784, 537477120 each rest on a long geometric chain. Each is equivalent to an exact Gauss-content statement about an explicit polynomial (Proposition 5.13 gives 16 v_p(λ_0) = d_p(H_+) − d_p(H_−); Lemma 5.27 gives 32 v_p(c) in terms of g_II, g_5). Those polynomials are too large to compute, but lower-degree analogues (one marking pair, one signed summand, or a reduction modulo a second prime) might be feasible and would give a check that is independent of the cup-product and Haar-slope arguments. At minimum the paper should state which of these exponents is corroborated by any computation other than the final 44-digit agreement. As matters stand, R depends on them through log 3 and log 11 with large coefficients, so the final agreement is in fact a strong joint check of 144, 82080/243 and 576; that argument should be made explicitly (a perturbation table: what q becomes if each exponent changes by one unit) since it is the best evidence the paper has for Section 5.

6. **Proposition 5.1 does not contain its own data.** It lists midpoints "with absolute error below 10^{-12}" and then a determinant ball of radius 3.89·10^{-52}; the proof is five sentences deferring to the supplement. The radii quoted later (4.57·10^{-55}, 1.72·10^{-58}, 1.12·10^{-57}) do not reproduce the determinant radius by ball arithmetic (|H_BB|·4.57·10^{-55} ≈ 5.1·10^{-52} already exceeds 3.89·10^{-52}); presumably the printed radii absorb decimal rounding of the printed centres. State the actual enclosures used (full-precision centres and true radii), and state the proposition as what it is: a consequence of Propositions 5.4, 5.12, 5.17 and 5.26 together with the certified continuation.

7. **Hypotheses in Section 7 and in the abstract.** Proposition 7.3 assumes "the rational finite realization comparisons, nondegeneracy of the height pairing, finiteness of the two index products and finiteness of s", and that A, B form a rational basis of the motivic groups. These should be listed as numbered hypotheses with a statement of which are known at which primes (rank two is known 7-adically from the companion; at ℓ = 5 the theorem is stated for general r). The phrase "In rational rank two" in the abstract should name the prime and say that rank two of H^1_f(Q, V_5) is assumed. Also explain why the determinant-line normalisation with the real trivialisation (ΩR)^{-1} uses the absolute value of a negative-definite form's determinant, and where the factor "2" in L''(3)/2 and the weight ½ on real currents enter.

8. **Remove Section 3** (see §4). It is unfinished, unused, and written partly as a lab notebook.

## 6. Minor comments

1. Abstract/README: add "computer-assisted"; replace "We prove a leading-term comparison" by a statement of the enclosure.
2. §1, Theorem 1.1: there is no proof environment for the theorem; add "Proof of Theorem 1.1" after Proposition 2.9 assembling Proposition 2.1, the scalar normalisation and Proposition 2.9. The theorem lists `lem:dyadic-valuation` as a dependency but states the dyadic valuation "in [0,1)"; after Lemma 2.4 it is exactly 0. Say so.
3. §1: "the central order is two … [Rudd]" — fine, but note that the enclosure of Section 6 gives L''(3) > 0 independently.
4. §2, Lemma 2.2: the lemma shows T_ij is itself principal; explain why D_ij = T_ij + ι^*T_ij is used (evenness for the abscissa quotient). The lemma is listed as used by Proposition 2.1 but I do not see where.
5. §2, Lemma 2.3: with the stated convention (M_g v)_i = v_{g^{-1}i} − v_{g^{-1}5} and γ = (2 4 3 5), I get M_γ(U,U,W,W,0) = (U−W, U−W, −W, −W, 0), not (U−W, U−W, −W, 0, 0). The conclusion α = −1 is unaffected.
6. §2, Lemma 2.4: "Over the unramified quadratic extension of Q_2 adjoin u^3 = 4, h^2 = 19" reads as if the resulting field were tame; Q_2(√19) is ramified. Say explicitly that h generates a ramified quadratic extension which is then removed by passing to the 19-twist.
7. §2.3: "The polarization calibration and the minimal-class formula are imported here" — give the references at that point (Clemens–Griffiths for Θ^3/3!).
8. §2.3, offsets table: say what the six "further component witnesses" are (the non-plane components of the Fano scheme of the Segre cubic) and how many components there are in all.
9. §2.4: "Inertia switches each marking and fixes the target skeleton pointwise, so all four combinations … have the same anchored valuation" needs one more sentence.
10. §4, Proposition 4.1: "The same mean vanishes along a real interval of z about 27" should say "for all real z with 5 < z < 729/5 at which the fibre is smooth and g has vertical order zero".
11. §4, Remark 4.2: the root numbers −1, +1, −1 of Sym^1, Sym^3, Sym^5 of E_27 are stated without computation or reference.
12. §5, Comparison 1: the "variable-source period enclosure" is used before it is defined (it is the 18×14 system forty pages later).
13. §5, Lemma 5.27: the cusp bound is stated as 9.96·10^{-133} and then used as 10^{-124}; reconcile.
14. §5, Proposition 5.19: "F_B is used in rational tensor powers" — define what a valuation or Haar mean of a 243rd root means once, formally.
15. §5, `mixed-three-unit`: "finite \`etale" (grave accent); `mixed-seven-unit`: "G_{12}\prime".
16. §5.5: both "210 decimal digits and Taylor order 440" and "240 digits and order 260" are given; say which precision limits the final radius.
17. §6: state the PARI/GP control (agreement to 29 places) in the text; it is in the certificate only.
18. §7, Proposition 7.1: the Cremona citation by git revision is good practice; Miller's Table 3 argument (absence from a list) should quote the list's stated scope.
19. §7.2: "[Section 8]" is cited for the supplement replay at 181; the supplement is Appendix A.
20. §7.3, final paragraph: several unrelated cautions are run together; break into a remark list.
21. Appendix A: the phrase "compiler-compatible library", environment variables and `nix develop` instructions belong in the README, not the paper.
22. `refs.bib` contains entries not cited (NewtonThorne, Zywina, FultonSturmfels, Family); harmless with `plain`, but the README cites Family and the paper does not.
23. Stacks Project citations should all carry tag numbers (two entries have titles only).
24. README: citation line says "draft"; the companion Family preprint is dated a day after the manuscript's own references.
25. The standalone mirror at `~/src/math-papers/sym5-fano-heights` differs from the source read here in at least six files; whichever is released must match the printed supplement hash.

## 7. Recommendation

**Major revision.**

The project is ambitious and the central numerical phenomenon is almost certainly real: two independently computed 50-digit numbers do not agree to 44 digits with a rational of denominator 2^13·11^3 by accident, and every arithmetic and consistency check I could perform came out right, including the portable replay and the cross-check of the period and L''(3) against the companion. The analytic enclosure and the arithmetic section are in reasonable shape.

I cannot recommend acceptance now for three reasons. First, the paper misstates what its own comparison tests: the constant featured in the title, abstract and Theorem 1.1 cancels from the regulator, and the evidence claim in Section 8 is wrong as written (Major 1); relatedly, the scope of the test with respect to rational normalisations is not delineated (Major 2). Second, the foundational imports (Gu, Saito, two companion citations) are not stated, and two of the companion citations do not contain the statement attributed to them (Major 3). Third, the forty-page core that determines the frame scalars and branch derivatives is written at a density that prevents verification (Major 4, 6), with no intermediate corroboration (Major 5). These are fixable without new mathematics, but the revision is substantial, and I would expect to see the paper again, probably split into two or three parts.

---

## Process detail and AI disclosure

Process detail found in the paper, README and verification READMEs:

1. `sections/jacobian.tex`: "The integration pilots use coefficients fitted to line sums"; "the unreplayed integration pilots"; "The full-ratio pilots used approximate roots and fitted coefficients"; "sheet 2"; "selected by the theta replay"; "acceptance trace". Work-in-progress narrative.
2. `verification/README.md`: "The integration pilot data and generators are outside the supplement. Their numerical observations and model-based cost estimates serve as context"; "release gate"; "statement pins"; "selected-sheet acceptance trace". `verification/replay-index.org` also uses "release gate".
3. `README.md`: the citation line calls the manuscript a "draft"; `make release-check` is build process, acceptable in a README.
4. Main paper, Appendix A: build-environment instructions (`nix develop`, `$ERGODIS_SOURCE`, "compiler shell"); the phrase "diagnostic rather than an interval bound" in §5.5 is fine.
5. `formal-annotations.tex` macros (`\coverage{absent}`, `\evidence`, `\uses`) are invisible in the PDF; the verification README's "Formal coverage is absent throughout" is a status statement, acceptable.
6. No mentions of referees, reviewers, forecasts, registration timing, corrected-mistake history or internal task identifiers were found in the manuscript, README or verification READMEs (searched for those terms and for C-number patterns).

AI assistance disclosure: **present**, in the paper (unnumbered section before the bibliography) and in the README, with identical wording naming OpenAI Codex and Anthropic Claude and stating the author's responsibility.

## Record of companion statements checked

Checked against `~/src/math-papers/sym5-fano-selmer`: numbering of Definitions 2.3, 2.5, 2.7, 2.10, Propositions 2.4, 2.6, 2.11, Lemmas 2.1, 2.2, 3.3, Theorems 1.1, 1.2, 3.2, 6.12, Lemmas 6.1–6.3, §6.8 and equation (25); text of Lemma 2.2, Definition 2.5, Proposition 2.6, Definition 2.7, Definition 2.10, Proposition 2.11 (statement), Lemma 3.3 (statement and start of proof), Theorem 1.1, Theorem 1.2, Lemma 6.1, Lemma 6.2 (statement), Theorem 6.12 (statement), and the "formal space"/Step 3/Step 4 passages of the proof of Theorem 3.2. Numerical cross-check: L''(3) interval of Theorem 1.2 against κ and Ω here.

Not checked: Definition 2.3/Proposition 2.4 content against the description of the marked map in §2 of the heights paper; the proofs of any companion statement; the companion's own replays; `sym5-fano-family`, `sym5-fano-second-fibre`, `sym5-griffiths-tower`, `sym3-bst-comparison` (not cited by the manuscript); Gu's preprint, [SixAxis] and all other external references.
