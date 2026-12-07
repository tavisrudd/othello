<!-- C1379 cold read 1: fresh Fable sub-agent, 2026-12-06; paper at f480dbe56; verbatim -->
# Referee report

**Manuscript:** *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q* (T. Rudd, December 2026)

**Material examined:** `sym5_griffiths_density.tex` with `cycles.tex`, `machinery.tex`, `certificates.tex`, `applications.tex`, `appendix-fano.tex`, `appendix-certificate.tex`; `README.md`; `claim-ledger.md`; `literature-audit.md`; the `verification/` directory; and the companion paper at tag v0.4.0 (commit `0cab4b1`, which matches the bibliography entry).

---

## 1. Summary and contribution

For an elliptic curve E over a number field, let Π be the Chow projector on E^5 cutting out Sym^5 H^1 in degree five. The paper studies ΠGriff^3(E^5_k)_Q for k = Q̄ and k = C and proves three things.

- **Theorem 1.1 (density one).** The summand is infinite-dimensional for a density-one set of E/Q ordered by naive height, and for a density-one set of rational j-invariants.
- **Theorem 1.2 (explicit).** The same holds for every non-CM E over a number field F with a place v such that F_v = Q_23 and j(E) mod v ∈ {12, 15, 21}, or F_v = Q_47 and j(E) mod v ∈ {12, 15, 19, 24, 27, 41}. Over Q this comes with densities (about 1/8 each, 15/64 for the union of j-conditions) and the criterion a_23 = ±3, respectively a_47 = ±6. Part (3) covers j = 1728 − 3v² for twelve classes of v mod 47.
- **Theorem 1.3 (family).** For the 3-isogeny family R_t and t in a residue class of the cycle 9 → 1 → 13 mod 23, absolutely irreducible induced representations U_n of dimension 3^n inject into the summand, compatibly with the 7-adic Abel–Jacobi map.

The mechanism is a "certificate" (p, w̄) (Definition 4.1) consisting of five local conditions at a prime p ≡ 2 (mod 3):

1. w̄ is a good residue, so the Fano-surface cycle specializes.
2. Frobenius has eigenvalues ±1 on 3-torsion, so rational 3-isogenies form a periodic cycle of residues.
3. The reduced Fano cycle has a nonzero class in H^1(F_p, Sym^5 T_7(−2)).
4. A sibling-sign condition holds, which the paper puts in closed form as a Legendre symbol (Proposition 3.8).
5. The numerical side conditions on p.

Theorem 4.2 turns a certificate into infinite dimensionality for every non-CM curve whose j-invariant reduces into the cycle. The route is specialization of the cycle, a regular action of an element of order 3^n in the 3-adic image, Frobenius separation of quadratic transport characters, a Clifford–Mackey argument, and a uniform bound (≤ 6) on the 7-torsion of H^1(L, T).

Two certificates are exhibited: (23, 9) with rational markings and (47, 40) with conjugate markings. Each needs a computer enumeration of lines on cubic threefolds fixed by twisted Frobenius maps. A Chebotarev argument transports (23, 9) to a positive-density set of primes, and a sieve over those primes gives density one.

The paper is explicit about its trust boundary. In my assessment the new contributions are:

- the certificate formalism and Theorem 4.2;
- the removal of all hypotheses on the mod-7 image through the torsion bound;
- the closed form of the sibling sign;
- the return lemma at arbitrary good residues, including conjugate markings;
- the swap relation and the conjugate-marking detector;
- the Chebotarev transport.

## 2. Significance and scope; position in the literature

**Significance.** Infinite-dimensionality results for Griffiths groups over Q̄ are scarce, and results for a density-one family of varieties defined over Q are scarcer. The classical theorems of Griffiths, Clemens, Voisin and Nori concern very general members and use transcendental parameters. Over number fields the known examples (Bloch, Zelinsky, Buhler–Schoen–Top, Schoen's CM cycles, Bertolini–Darmon–Prasanna, Lilienfeldt) are individual varieties, CM situations or modular families.

The closest predecessor is Shnidman–Sweeting, who obtain infinite dimension for Griff of curves on E^3 for 100% of a one-parameter family with full rational 2-torsion. The manuscript states this comparison fairly: those curves form a density-zero set among all E/Q, and their classes are killed by the symmetric-fifth projector. The present theorem concerns a different motive (Sym^5 H^1, weight 5, codimension 3) and all E/Q up to density zero. I regard the result as a substantial advance if the computer-assisted inputs are accepted.

**Scope limitations, correctly stated in Section 7.**

- There is no Galois-module structure over Q.
- No trivial summand is produced.
- The Chebotarev set, the 3-adic level and the excluded primes are not effective.
- Nothing is proved over number fields in density form.
- Only Sym^5 is treated.

**Positioning: what is missing.**

- **Bloch–Beilinson.** The paper never mentions the conjecture. Under it, the rank of ΠCH^3(E^5_L)_hom should equal the order of vanishing of L(Sym^5 E/L, s) at the centre, and the induced summands U_n = Ind ε_n correspond to central vanishing of L(Sym^5 E/K_n ⊗ ε_n, s). Readers will want to know whether the signs are consistent with the sibling-sign condition, or at least that the question is open. The paper should also say that for non-CM E the Sym^5 summand has no algebraic part: Lemma 2.4 gives this, and it means the Griffiths summand is conjecturally the full Π-part of CH^3_hom ⊗ Q.
- **Abel–Jacobi and normal functions.** The related-work paragraph cites Hain, Kerr–Tayou and Gao–Zhang for Ceresa and Gross–Schoen cycles only. The sentence in the introduction about transcendental j ("would follow … by specializing the cycles of the family") is exactly a normal-function or spreading argument and is given without proof or reference.
- **Ceresa-type infinite generation by isogeny pullback.** The paper attributes isogeny towers separated by Galois characters to Nori and Shnidman–Sweeting. Bardelli's non-finite-generation theorem for abelian threefolds and Fakhruddin's work on generic abelian varieties are the standard antecedents of "move one cycle along isogenies" and should be cited.
- **Collino.** He appears only for torsion-freeness of H_1 of the Fano surface. His work with Pirola on Ceresa cycles and infinitesimal invariants belongs with the Ceresa paragraph if that paragraph aims at completeness.
- **Schoen.** The 1986 Duke paper and the finite-field cycle-class paper are cited. Schoen's later work on Griffiths groups over Q̄ and its relation to Beilinson–Bloch would be the natural place to connect to the conjecture.

**External citations.** I could not check them. `literature-audit.md` states that of the 36 external works cited, one was read at full text and 27 partially. The manuscript gives pinpoints (for example Clemens Theorem (0.2), Buhler–Schoen–Top Theorem 4.8, Ellenberg–Logan–Srinivasan Theorem 3.7, and a verbatim quotation of Shnidman–Sweeting Remark 13.6). I ask the author to confirm each pinpoint against the source before publication; see Major comment 5.

## 3. Correctness

Summary verdict: I found no error in the logical chain. The gaps I found are local and repairable. I separate what is proved in the paper, what is imported, and what is computed.

### 3.1 What I checked in the companion paper

| Imported statement                                | Where used here              | Companion location                                    | Result                                                                                                                                                                                                                              |
|---------------------------------------------------|------------------------------|-------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Lemma 3.4 (modular coordinate on Y_0(3))          | Lemma 3.4 here (`lem:moduli`) | `local-classes.tex`, `lem:moduli`                      | Statement matches what is used: coordinate, quotient R_t, Fricke t ↦ 729/t, equivariant indexing by roots of g_t. Its proof needs only φ_t, J_1, J_3, which `velu.py` checks here.                                                   |
| Proposition 3.7 (specialization of cycle classes) | Proposition 2.7, Lemma 3.13  | `local-classes.tex`, `prop:specialization`             | Identical except that the present version adds "geometrically connected fibres", a stronger hypothesis, so harmless. It allows any finite residue field of characteristic ≠ 7, which the conjugate case needs. Its only external dependence is the projector statement, proved here as Lemma B.7. |
| Lemma 3.8 (return lemma at 23)                    | model for Lemmas 3.12, 3.13  | `local-classes.tex`, `lem:return`                      | The companion treats p = 23, t ≡ 9, rational markings. The scheme-theoretic steps are reproduced here, not imported.                                                                                                                 |
| Lemma 3.2 (image of Galois on E_0[7] is GL_2(F_7)) | Remark 6.2 (unused)          | `local-classes.tex`, `lem:residual-image`              | Matches.                                                                                                                                                                                                                            |
| Main theorem (description in the introduction)    | Introduction                 | `sym5_griffiths_tower.tex`, `thm:tower`                | Matches: the companion theorem is conditional on loc_23 cl(B) ≠ 0, and the introduction here says "from a computer-assisted local input".                                                                                             |

The numbering 3.2, 3.4, 3.7, 3.8 agrees with the companion's theorem counters. I had no access to the other cited paper by the author (the Selmer paper, v0.6.0). The manuscript states that only its construction is used and reproduces it in Appendix B; I checked Appendix B on its own terms.

### 3.2 Results proved in the paper

**Section 2 preliminaries (Lemmas 2.1–2.5).** Correct.
- I re-derived the seesaw computation in Lemma 2.2 (Γ_{[−1]} ∘ π_1 = −π_1).
- The weights in Lemma 2.3 are right: arithmetic Frobenius eigenvalues on V_R have absolute value q^{1/2}, so H^0 and both pieces of H^1 vanish.
- I checked the eigenvalue list 2^{i+1} in Remark 2.9.
- Lemma 2.4 is the standard Hodge-type argument and is fine for non-CM E.

**Lemma 3.1, Lemma 3.2 (torsion bound, integral amplification).** Correct.

**Lemma 3.3 (Clifford–Mackey).** Correct, including the minimal-support argument over a non-closed field and the dimension count for the induced module.

**Lemma 3.5, Proposition 3.6 (towers at p).** Correct. The two points that carry the argument both hold: condition (T) excludes j = 0, 1728 on the whole isogeny class, and the injectivity of f on T_p gives pure periodicity.

**Proposition 3.8 (sibling sign).** Correct. I re-derived:
- the product formula ∏_y δ(y) = 2^4 3^12 5^3 (J − 1728)^2 (J − J_1(5))/J from the three identities;
- the value J_1(5) = 2^14 31^3 / 5^3;
- the twist computation μ^2 = δ_C / δ(ỹ);
- the passage from F_{p^2} to a Legendre symbol of the norm.

I also confirmed the value at 23 by hand: J ≡ 15, J_1(5) ≡ 14, and 5·15·1 ≡ 6 is a square mod 23.

**Lemma 3.10 (regular action).** Correct. The element γ = [[1,0],[3^c,1]] lies in the stabilizer of C_c, the lift τ = g^{3^n+1} has order exactly 3^n because N has exponent 2, and σ = τ^{3^{n−1}} fixes depth m − 1 and moves depth m.

**Lemma 3.11 (separation).** Correct. One sentence should be added to say that Fr is defined only up to inertia in Gal(L/K^+), and that both uses are insensitive to this because L_0 and the two transport characters are unramified at 𝔓. The remark after the proof nearly says so.

**Lemma 3.12 (integral model).** Correct as far as I can check; the argument is standard.

**Lemma 3.13 (return lemma), including the conjugate case.** Correct.
- For conjugate markings the proof applies the imported specialization over Z_{p^2}, where both markings exist, and descends by injectivity of restriction H^1(Q_p, T) → H^1(Q_{p^2}, T) from Lemma 2.3.
- The step stated most briefly is the identity (X̄_w̄)_{F_{p^2}} = ½(Z̄_s̄ + Z̄_{−s̄}) ("for the same reason"). It holds because π^*π_* Z̄_s̄ = Z̄_s̄ + (Z̄_s̄)^Frob and the construction is defined over F_p(s). This should be written out; see Minor comment 6.

**Theorem 4.2 (certificate theorem).** Correct. I checked each step: the action of H through ε via Lemma 2.2; distinct characters; nonvanishing via localization at 𝔓 and Lemma 3.2 with 3^n > 6; the span; the direct sum; base change. The requirement n ≥ 2 is used exactly where needed.

**Propositions 5.1, 5.2 (certificates (23, 9) and (47, 40)).** Correct given Theorems C.1 and C.3 and the arithmetic bundle. I recomputed independently:
- the residues J_3 on both cycles;
- both cycles, from the F_p-roots of Q_J;
- the traces 3, 3, −3 and 6, −6, 6, 6, 6, 6;
- the sibling counts 493 = 530 − 37 and 2152 = 2210 − 58.

**Theorem 1.3, Theorem 1.2.** Correct.
- Hensel lifting of t, the passage to K = F(t), and the no-CM statements are fine. I recomputed the thirteen CM j-invariants modulo 23 and 47; none lies in either list.
- The densities are right: 66 = 3·22 and 276 = 6·46 nonsingular pairs; 3/24, 6/48, 15/64.
- The claim "good reduction at 23 if and only if the minimal short model is nonsingular mod 23" is proved correctly.
- Part (3) and Remark 5.3 (square classes) are correct. The remark's argument works at every p ≡ 2 (mod 3), which is what the abstract's sentence needs.

**Lemma 5.4 (sieve).** Correct; the error terms are as stated.

**Lemma 6.1, Lemma 6.3, Proposition 6.4, Theorem 6.5, proof of Theorem 1.1 (Chebotarev and density one).** Correct.
- The field Q_b is well defined and Galois.
- The criterion b(φ_p) ∉ (φ_p − 1)𝒜 is a class function.
- Q_b is unramified at 23 because loc_23 b is inflated from F_23.
- In Proposition 6.4 each of the five conditions is transported correctly:
  - (1) through Q(ζ_3);
  - (3) through the Frobenius classes on E_0[2], E_0[3], E_0[7];
  - (4) through Q_b together with Lemma 3.13 over Q;
  - (5) through the two quadratic fields that carry the two factors of ς. The step that needs care, identifying ι_p(y_0) with the second Q_p-root and its residue with the predecessor's Fricke point, is right.
- The divergence Σ_{p∈𝒫} 1/p = ∞ and the inclusion–exclusion bound are fine.
- The CM curves are O(X^{1/2}) against X^{5/6}.

**Appendix B (Fano cycles).** Correct as far as I can check without the classical sources.
- Lemma B.3: the equivariance argument (∧^2 Σ_g scalar, hence Σ_g scalar, hence a character of the perfect group A_5) is complete.
- Lemma B.5: I checked the degree count deg ν = 4, the four further transversals giving deg ψ = 4, and the Pfaffian evaluation with orthogonality of (e_4 − e_5) ⊗ U and (e_2 − e_3) ⊗ U. The conclusion c_s | 16 follows.
- Lemma B.6 (triangle relation): correct and not circular. It uses only part (1) of the finite computation at 23 (admissibility of s = 3) and #R_9(F_23) = 21 to get R_t(Q(s))[2] = 0, then specializes by Lemma 3.12(3).

**Appendix C (local classes).**
- *Local classes and the test class (C.1).* Correct. The types match: Θ pairs with the coordinate x̄^2 ȳ^3, which exists whenever 7 | #R(F_p). At 47 the local group is a line, since 47 has order 6 mod 7.
- *Lemma C.6 (arithmetic diagonal).* Correct. The idempotent 𝖼 removes the H^1(k, H^3) ambiguity, since (H^1 ⊗ 𝖼^*H^2)^{A_5} = 0.
- *Lemma C.7 (fixed-line identity).* Correct. I checked both sides: (1 × h) ∘ (1, gF) = (1, hgF) gives b_{g,i} with the product hg; (gF)^* = F^* g^* gives τ_g with g^{−1} and the scalar p on W_y.
- *Lemma C.8 (value on a Fano cycle).* Correct: the factor 2 · 12/120 = 1/5, and the base-point terms vanish by the two I_0 evaluations.
- *Theorem C.1.* Correct given Proposition C.9: Θ = ½(γ_3^2 + γ_{−3}^2), and a sum of two nonzero squares mod 7 is nonzero.
- *Lemma C.10 (swap relation) and its sign.* Correct, with one presentational gap (Major comment 1). The sign determination is right: the element Σ sgn(I,J) x_I ∧ y_J is the λ^2-coefficient of ∧_i(x_i + λ y_i), so it scales by det(εA) = −ε, and D(ℓ_{S_3}) = −ε D(ℓ_{S_{−3}}) with both sides 5 × (nonzero square) forces ε = −1.
- *Lemma C.11, Theorem C.3 (47).* Correct given Proposition C.12. I recomputed the Lefschetz numbers by hand: 2545, 2085, 1911 for g_4, g_2, g_6, and 1969 for the opposite sign at g_4. At 23 I recomputed 375, 555, 530, 588.

### 3.3 What rests on computation, and what I ran

I ran, from the paper root, with bytecode writing disabled:

- `make release-check`: exit 0 in 47 s. It verifies SHA-256 identities, regenerates the standard-library outputs byte for byte, reports "Verified 49 mathematical statements, 19 imports, 9 evidence entries, matching ledes and disclosures", and rebuilds the 47-page PDF, which matches the committed file. The build has no overfull boxes.
- `make detector-check`: exit 0 in 7 min 25 s. It reports the certificate at 23 with N_3 = N_{−3} = 5; "Certificate (47,40) verified: two implementations agree, N = 1, controls passed"; the Singular smoothness check with the Segre control singular; and the recomputation Λ_23(cl B) = (0, 6).

Both working trees were unchanged afterwards.

I read the following code against the formulas of the paper:

- `cross-check-23/linalg.py`: group action, ω, I_0, the Reynolds operator for 𝓛, 𝖼_h, τ_g with g^{−1} and scalar 2, b_{g,i} with hg, and the extension of σ by conjugation. All agree with Appendix C.
- The recipe, twisted basis and χ in `fixed-lines-23/enumerate.py`. All agree with Section B.2. The twisted space {v : v_{h(i)} = v_i^q} is the correct descent datum for hF with the paper's action e_i ↦ e_{h(i)}.
- `conjugate-47/conjcert.gp` in full: twisted form for odd g, completeness of the line search, recipe, trace to F_p, χ by 36Q = c(10, 4), and the swap test F(f_{i5}(L)) = −f_{g(i)g(5)}(L). All agree.

I did not audit `detector-23/` (the first implementation at 23), `conj.py`, or the full line-enumeration routine of `enumerate.py` line by line.

The computational claims in Propositions C.9 and C.12, Proposition 7.1 and Appendix A match the tracked outputs I inspected (`certificate.json`, `solve47.json`).

**Residual risk.** The density-one theorem rests on one number, N_s = 5 at s = ±3, produced by two implementations. Both were written from the same formulas and share label conventions and the same author. The paper says so plainly ("the value N_s itself is checked only by the two implementations"). The controls recorded in `linalg.py` show that the system's solvability does not detect several convention errors, though in every recorded variant N_s stays nonzero (5, 6 or 1). That robustness is reassuring but is not a proof. See Major comment 2.

## 4. Exposition and organization

The paper is well organized for a result with this many moving parts. The key-idea paragraph is accurate, the dependency table is useful, and Section 7 says what is not claimed. The appendices are long but necessary given the decision to reprove the construction.

**Abstract and README lede.** They are identical and state what is proved, with these remarks.

1. "For almost all elliptic curves E/Q" is immediately made precise as natural density one in two orderings. Accurate.
2. "Explicitly, the conclusion holds for every elliptic curve over Q whose j-invariant is integral at 23 and reduces to 12, 15 or 21." Accurate, since CM is excluded automatically over Q.
3. "This second certificate reaches the curves with j = 1728 − 3v² for v in twelve classes modulo 47." The hypothesis that v ∈ Q is 47-integral is implicit; add "for rational v".
4. "No certificate whose residue is a square reaches any curve of that family." Accurate as proved in Remark 5.3, but "reaches" is a term of art defined only implicitly. A reader of the abstract may take it as a statement about the theorem's truth for those curves, when it is a statement about the method. Suggest: "the method with a certificate whose residue is a square cannot apply to any curve of that family".
5. "Which we prove with computer assistance through an exact enumeration of lines on two cubic threefolds over F_23." Accurate. The abstract does not say that the second certificate, at 47, is also computer-assisted. Add two words.
6. "The Chebotarev step is nonexplicit but requires no further geometric computation." Accurate. It does use the finite computation at 23 in a second way, through the sibling sign at 23 and through Lemma 6.3; this is not misleading.

The README verification table matches what the replays do.

**Structural criticism.** A load-bearing argument sits inside a remark (Major comment 1), and the logical role of the sign in the swap relation is described more strongly than the proof requires (Major comment 3).

## 5. Major comments

1. **Lemma C.10 depends on an argument given only in Remark C.13, part of which is unproved.** The proof of the swap relation says "By the argument of Remark C.13, c_s² is constant on the admissible locus", and this is what gives α = ±1. The remark is introduced as something "the proof does not use". It appears after the lemma, and it asserts without proof that the fourfold cup product on H^1 "determines 𝓔 up to sign". That assertion is true here, but it needs an argument. One is:
   - if ω² = ω'² for alternating forms on a 10-dimensional space with ω nondegenerate, then (ω − ω') ∧ (ω + ω') = 0;
   - wedging with a 2-form of rank ≥ 6 is injective on 2-forms, so both factors have rank ≤ 4 unless one vanishes;
   - two forms of rank ≤ 4 cannot sum to 2ω of rank 10.

   The remark also uses, without proof, that the admissible locus is cofinite in the s-line (it is constructible and contains the generic point by the first step of Lemma B.6) and that f_45 extends over the family. Promote this to a lemma with a complete proof, placed before Lemma C.10, and add it to the dependency data.

2. **Trust in the single value N_s.** The whole of Theorem 1.1 depends on N_3 = N_{−3} = 5 (indeed on N_3, N_{−3} being nonzero with the same square class up to the γ's). I recommend the following.
   - (a) Give, in the paper, the solved form ℓ_S ∈ 𝓛 in a named basis, and an explicit vector v with Σ v_{g,i} 𝗆_{g,i} = 𝖣, so that a reader can verify N_s = Σ v_{g,i} b_{g,i} from the table in Proposition C.9(3) with a few lines of independent code.
   - (b) Add a conceptual consistency check that is forced by the mathematics and not by the implementation. The swap relation with ε = −1 predicts D(ℓ_{S_3}) = D(ℓ_{S_{−3}}), hence N_3 γ_3² = N_{−3} γ_{−3}², consistent with N_3 = N_{−3} and Remark C.13. The same relation predicts how the tables of χ(σ_{h,i}) at s = 3 and s = −3 are related under an odd γ. The two rows of Proposition C.9(3) differ, and the paper should state whether they are related as Lemma C.10 predicts. This would be a genuine cross-check between the two "separate computations".
   - (c) Carry out the second route of Remark 2.10, or state clearly that it remains undone.
   - (d) At 47, the second implementation reuses `gf.py`, `a5.py`, `detector_la.py` and `geometry.py` from the first implementation at 23. This is disclosed, but "each finite statement by two programs sharing only the defining formulas" in the introduction is then accurate only within each prime, not across the package. Say so.

3. **The sign of the swap relation is not needed for Theorem C.3.** In Lemma C.11(2) the two signs cancel in every product of two classes, so 𝗆_{g,i}(ℓ_S) = γ_s² b_{g,i} holds for either value of ε, and the proof of Theorem C.3 never uses ε = −1. The introduction ("whose sign is fixed by the certificate at 23") and the opening of Section C.7 present the sign as an input of the certificate at 47. What is used at 47 is α = ±1 and the constant being zero, and from 23 only part (1) of Proposition C.9 and #R_9(F_23) = 21 through Lemma B.6. State this. It makes the certificate at 47 logically independent of the fixed-line enumeration at 23, which strengthens the paper: Theorem 1.2 at 47 then has a separate trust boundary. The sign remains of interest for the Lefschetz check, and the paper can keep it as a corollary.

4. **Bloch–Beilinson and the motivic context are absent.** See Section 2 above. At minimum add a paragraph stating:
   - the conjectural rank formula for the Sym^5 motive;
   - that the summands U_n correspond to central vanishing of L(Sym^5 E/K_n ⊗ ε_n, s);
   - that for non-CM E the Π-part of algebraically trivial cycles has zero Abel–Jacobi image (Lemma 2.4), so the Griffiths summand is conjecturally all of ΠCH^3_hom ⊗ Q.

   If the root number of Sym^5 E ⊗ ε_n over K_n can be related to the sibling sign, say so; if not, list it as an open problem. The paragraph on transcendental j needs either a proof sketch with a reference for specialization of algebraic equivalence in families, or deletion.

5. **Read depth of the cited literature.** The submission's own audit records that one of 36 external works was read at full text. Several pinpoint citations are load-bearing:
   - Altman–Kleiman (1.4), (1.12), (1.16)(i), (3.3), (4.2), for smoothness, connectedness and dimension of the relative Fano scheme over a discrete valuation ring of mixed characteristic;
   - Clemens–Griffiths 12.37, Lemma 10.2, 11.19, 13.1;
   - Beauville §3 Proposition 2;
   - Bosch–Lütkebohmert–Raynaud §1.2 Proposition 8;
   - Jannsen (3.23), (3.25)(b), (6.15)(c);
   - SGA 4½ Cycle 2.3.8(ii).

   The author flags two unverified pinpoints (Collino and the CM list). I ask for a statement that each load-bearing pinpoint has been checked against the source, in particular:
   - that Altman–Kleiman's results apply over a mixed-characteristic base with residue characteristic 23 and 47, and to geometric connectedness of the special fibre;
   - that Clemens–Griffiths 13.1 gives the class θ³/3! with the stated normalization.

   The verbatim quotation from Shnidman–Sweeting and the theorem numbers in the related-work paragraph should likewise be confirmed.

6. **Independence of the first proof of the certificate at 23 from the Selmer paper.** The manuscript says Appendix C "re-derives, with the same objects" the detector theorem and that "an error in that common skeleton would affect both". I agree with that description; my line-by-line check of Lemmas C.6–C.8 found no error. The appendix is long and central, and I recommend that the editor obtain a second reader for Appendices B and C specifically.

## 6. Minor comments

1. **Lemma 6.3, proof.** "(as in the proof of Lemma 3.13)" should refer to Lemma 3.12 (`lem:integral-model`), where the openness of the incidence locus is proved.
2. **Lemma 3.11.** Say explicitly that Fr is a Frobenius lift in a possibly ramified decomposition group, and that η ∈ N and the two character values do not depend on the lift.
3. **Section C.1.** The standing hypothesis is p ≢ 1 (mod 7), which gives H^1(F_p, F_7(1)) = 0. For conjugate markings the classes are used over F_{p^2}, where the analogous vanishing needs p² ≢ 1 (mod 7). Nothing breaks: y is defined over F_p and restricted, and the ε'_i terms are killed by the vanishing of the geometric integral. A sentence should say this, since the reader will check it.
4. **Lemma C.5(3) and "Method and sources".** "Fixes it up to the square of a unit" versus c_s ∈ {±1, …, ±16}: the sign of c_s is irrelevant because only γ_s² = c_s²/4 enters. Say this where c_s is introduced; at first reading the sign looks like a problem, since −1 is not a square mod 7.
5. **Lemma B.5.** "Three pairwise meeting lines of a smooth cubic surface are coplanar": add "(concurrent lines lie in the tangent plane at the common point)".
6. **Lemma 3.13, Specialization step.** Replace "for the same reason" by the explicit identity π^*π_* Z̄_s̄ = Z̄_s̄ + Z̄_{−s̄}, with the reason that the Frobenius conjugate of the construction at s̄ is the construction at s̄^p.
7. **Proposition C.9, proof of (3).** The use of the triangle relation in the computation rests on Lemma B.6, which rests on Proposition C.9(1) only. Say so here to pre-empt a circularity worry; the dependency data lists the whole proposition.
8. **Section 6, "The predecessor and the sibling sign at w".** The irreducibility of Q_J/(X − w) (no root mod 19) is not used later; Q(y_0) may have any degree for the argument. Either remove it or say why it is recorded.
9. **Theorem 1.3.** r depends on c, which depends on the non-effective 3-adic level. State in the theorem that r is not determined by t̄ alone.
10. **Definition 4.1(1)** allows p = 5, while Proposition 3.8 needs p ≥ 7 and J_1(5) is undefined mod 5. The text after the definition handles this ("when p ≥ 7"), but the open problems and Remark 5.3 speak of "every certificate". Confirm that Remark 5.3 is valid at p = 5 or exclude p = 5.
11. **Introduction, key idea.** "The 7-torsion of H^1(L, Sym^5 T_7(−2)) has dimension at most six" should read "the 7-torsion subgroup of H^1(L, T) … has F_7-dimension at most six".
12. **Remark 3.7 (crater).** State that it is not used. It is a remark, but it contains a "we read … as saying" that should not be mistaken for an input.
13. **Section 5, after Proposition 5.1.** "H^1(Q_23, T_{R_13}) = 0 by Lemma 2.3" also needs the observation that (V/T)^{G} = 0 if and only if Fr − 1 is invertible on T/7T. One clause.
14. **Appendix A.** Run times are given as "about six minutes" and "about four minutes"; my run of the full detector replay took 7 min 25 s on a 24-thread machine. Harmless, but the two figures in Appendix A are inconsistent with each other.
15. **Theorem 1.2(1).** "These two sets of curves have natural densities" — make explicit that the sets are {good reduction at 23 and a_23 = ±3} and the analogue at 47, not the larger sets defined by the j-condition, which include additive-reduction curves and have slightly larger density.
16. **Related work.** The sentence on Schoen's 1986 paper and the attributions to Clemens need pinpoints of the same precision as the others, or none.
17. **Notation.** s is used for the marking, for a root of Q_J outside F_p (Proposition 3.8), and for sections (s_1, s_2 in the companion; σ_1, σ_2 here). μ is used for θ² + 3θ + 9, for the scaling in ι, and for the group law. δ is used for the twist class, the diagonal class and Kronecker deltas. A short disambiguation in Table 2 would help.
18. **`claim-ledger.md`.** The header says "(no source on which a novelty verdict rests was read at full text except one …)". Since the ledger is shipped with the paper, consider moving this internal audit language out of the public package or rewording it.

## 7. Recommendation

**Minor revision**, on the condition that the editor obtains a second specialist reading of Appendices B and C before acceptance.

Reasons.

- The main theorems are significant and, to my knowledge of the field, new in kind: a density-one infinite-dimensionality statement for a fixed motive across elliptic curves over Q.
- I checked the general machinery (Sections 3–6) line by line and found it correct. This includes the return lemma with its conjugate case, the sibling-sign formula, the amplification, the Chebotarev transport and the sieve.
- I checked the certificate appendix (local classes, arithmetic diagonal, fixed-line identity, the value formula, the swap relation and its sign, the triangle relation) and found one presentational gap (Major comment 1, repairable with a short lemma) and one overstatement of a dependence (Major comment 3). I found no error.
- The two imported statements from the companion match their sources exactly at the pinned version.
- The documented replays run and pass, and the code I read computes what the paper says it computes.

The revision should supply the missing lemma for c_s², correct the description of the role of the sign at 47, add the Bloch–Beilinson and normal-function context with the missing antecedents, confirm the load-bearing external pinpoints, and strengthen the human-checkable evidence for N_s. None of these changes the statements of the theorems.

The unconditional acceptance of Theorem 1.1 rests on a computer-assisted value produced by two implementations from one set of formulas. That is acceptable under the journal's usual standards for computer-assisted proofs, provided the trust boundary stays as explicit as it is now and the additional cross-checks of Major comment 2 are added.

