<!-- C1382 cold read: fresh Fable sub-agent, 2026-12-06; paper at 048a29283; verbatim -->
# Referee report

**Manuscript:** *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q* (T. Rudd, December 2026; 57 pp.)

## 0. What I read and ran

- **Read:** the main file and all six `\input` files in full, the compiled PDF (numbering and cross-references), README.md, claim-ledger.md, literature-audit.md, verification/README.md and the replay scripts.
- **Replays run, both exit 0, working tree unchanged:**
  - `make release-check`, 57 s. Checksums and standard-library replays pass, the statement map verifies, and the committed PDF equals a clean build.
  - `make detector-check`, 7 min 46 s. Both implementations at 23 and at 47 agree (N = 5 at s = ±3, N = 1 at 47), the Singular smoothness check passes, and the PARI/GP replay of the lift passes.
- **My own recomputations** (standard library, written from the manuscript's formulas, not the authors' code):
  - `/tmp/claude-1000/s/870373334841/scratchpad/cr2/check.py` reproduces the cycles at 23 and 47, traces, sibling counts 493 and 2152, both factors of the sibling sign, the censuses (66 and 276 pairs), Hensel data, the twelve classes of v, the CM exclusions, every stated fact about t₀ = −1323, the residue criteria in d, and the Lefschetz numbers at both primes.
  - `/tmp/claude-1000/s/870373334841/scratchpad/cr2/linalg_ref.py` reproduces, from the printed vectors alone, rank I₀ = 45, dim 𝓛 = 3, the span of the forms m_{g,i} (a plane containing D at 23; everything at 47), solvability, and N = 5, 5, 1.
- **Imports checked against the companion's exact text** (public repository at tag v0.4.0, commit 0cab4b1, matching the bibliography):
  - [RuddTower, Lemma 3.4] is used in Lemma 3.4. The use matches the statement; the four-subgroup bijection is derived here from it, correctly.
  - [RuddTower, Prop. 3.7] is used as Prop. 2.7. It is identical up to a harmless extra connectedness hypothesis, and its one dependence on the Selmer paper (the projector kills rows b ≠ 5) is reproved here as Lemma B.8, as the manuscript says.
  - [RuddTower, Lemma 3.8] is reproved here as Lemmas 3.12–3.13; the steps correspond.
  - [RuddTower, Lemma 3.2] is used only in Remark 6.2.
  - The introduction's description of the companion's main theorem is accurate.
- **Not checked:**
  - I had no access to the Selmer paper [RuddSelmer]. By my reading every use of it is either reproved here or confined to remarks.
  - I could not consult the two Shnidman–Sweeting preprints (arXiv 2612.*); the quotations are taken on trust.
  - Pinpoints in Clemens–Griffiths, Altman–Kleiman, Beauville/Collino, BLR and SGA were not checked.
  - I did not write a fixed-line enumeration of my own; that step rests on the authors' two implementations.

## 1. Summary and contribution

For an elliptic curve E, let Π cut out Sym⁵H¹ in H⁵(E⁵). The paper proves that ΠGriff³(E⁵)_Q is infinite-dimensional over Q̄ and C:

1. for a density-one set of E/Q by naive height, and of j ∈ Q by height (Thm 1.1);
2. for every non-CM E over a number field with a degree-one place over 23 (resp. 47) at which j reduces to one of three (resp. six) residues; the density is 1/8 each and 15/64 jointly (Thm 1.2);
3. with an induced-representation structure ⊕U_n, dim U_n = 3ⁿ, after a finite base extension (Thm 1.3, Thm 4.2);
4. for density-one v in the thin families j = 1728 − dv² under a local condition on d (Thm 1.4), via a general statement for j = f(v) (Thm 6.9).

The method is a local "certificate" (p, w̄) with five conditions at one prime p ≡ 2 mod 3 (Def. 4.1). Two certificates, (23, 9) and (47, 40), are proved with computer assistance in Appendix C; the second has markings conjugate over F_{47²}. The new ingredients are:

- the amplification theorem (Thm 4.2), built on a uniform bound dim 𝒦_L[7] ≤ 6 that removes all mod-7 image hypotheses;
- a closed form for the sibling sign (Prop. 3.8);
- the observation that all certificate conditions are Frobenius conditions in a finite Galois extension, so Chebotarev propagates one certificate to a positive-density set of primes (Props 6.4, 6.7);
- the swap relation for conjugate markings (Lemmas C.11–C.14).

## 2. Significance and scope

1. **Significance.** To my knowledge this is the first density-one statement for a specified "new" isotypic summand of a Griffiths group of a power of an elliptic curve over Q. The companion had one curve. The result is consistent with Beilinson–Bloch, since the classes live over growing fields with quadratic twists. The Chebotarev propagation of a mod-ℓ Abel–Jacobi localization is a clean, reusable idea.
2. **Scope limits, stated candidly in §7.**
   - Sym⁵ only, tied to one pencil of A₅-invariant cubic threefolds.
   - No Galois structure over Q, and no trivial summand.
   - Nothing is effective (3-adic level, excluded primes, Chebotarev densities).
   - Two certificates carry everything.
3. **Classical literature.** Griffiths, Clemens, Voisin, Nori, Bardelli, Fakhruddin, Ceresa, Collino–Pirola, Gross–Schoen, Bloch, Zelinsky, Buhler–Schoen–Top, Schoen and Ellenberg–Logan–Srinivasan are placed sensibly. The debt to Nori and Bardelli (isogeny towers, eigenspace separation) and to Shnidman–Sweeting is acknowledged, and the E³ → E⁵ embedding remark correctly delimits what was known. See Major 4 on read depth.
4. **Missing or thin.**
   - Results on Ceresa and Gross–Schoen classes of specific curves and families: Laga–Shnidman, Qiu–Zhang, Eskandari–Murty, Otsubo, Harris.
   - Infinite Griffiths groups by other mechanisms: Nori 1993, Albano–Collino, Rosenschon–Srinivas, Totaro 2016, Schreieder.
   - For Open Problem 3: root numbers of symmetric powers (Dummigan–Martin–Watkins).
   - BDP17: please check whether an infinite-rank statement is also made there; I recall one but could not confirm it.
5. **Arithmetic statistics.** The density-one step is the elementary divergent-sum argument: finite CRT sieve plus Σ1/p = ∞ over a Chebotarev set. No uniform tail estimate is needed because only a lower density is wanted; this should be said in those terms. Theorem 1.4 concerns a thin set of j in Serre's sense, where Theorem 1.1 is silent. The paper should use that vocabulary and compare with "100% of a one-parameter family" results ordered by parameter height.

## 3. Correctness

I found no gap that invalidates a stated result. Verdicts:

1. **Thm 4.2 (certificate ⇒ infinite dimension): correct.** I checked each of the following.
   - Lemma 3.2: the same exponent e for all conjugates; distinct ±1 characters stay distinct in F₇^×.
   - Lemma 3.3: Clifford–Mackey over a non-closed field.
   - Lemmas 3.5–3.6: the tower, injectivity of f, pure periodicity.
   - Lemma 3.10: τ = g^{3ⁿ+1} has order 3ⁿ.
   - Lemma 3.11: η = Fr^{2·3^{c+n−1}} ∈ N; independence of the inertia ambiguity; Fr² is a Frobenius for σK_m at 𝔓.
   - The action of H via Lemma 2.2, nonvanishing via Lemmas 2.3 and 3.13, and the passage to Griff via Lemma 2.4.
2. **Prop. 3.8 (sibling sign): correct.** The product formula ∏δ(y) and the three identities are right, the twist-character argument is sound, and my counts at 23 and 47 match.
3. **Lemmas 3.12–3.13 (return lemma, both marking types): correct.** In the conjugate case, specialization over Z_{p²}, the identity π^*π_*Z̄ = Z̄_{s̄} + Z̄_{−s̄}, and descent by injectivity of restriction (Lemma 2.3) are all in order.
4. **Lemma 5.4 (sieve): correct.** Main terms, error terms O(X^{1/2}) and O(X log X), and the exclusion of d divisible by q ∈ 𝒬 all check. Densities δ₂₃, δ₄₇, 1/8 and 15/64 are verified.
5. **Thms 1.2, 1.3, Props 5.1, 5.2: correct**, given Appendix C. All finite data were recomputed.
6. **Lemma 6.1 (generalized Frobenius criterion): correct.** The kernel is normal and independent of the cocycle; H¹(F_p, 𝒜) = 𝒜/(φ−1)𝒜; the condition is conjugation-invariant; Q_b is unramified at p₀ when the localization is inflated.
7. **Lemmas 6.3, 6.6 (spread): correct.** The inert case, with residue field F_{q²} and conjugate markings, is handled. Unramifiedness of p in Q(√t₀) is used silently; it follows from t₀ being a unit.
8. **Prop. 6.4, Thm 6.5, Thm 1.1: correct.** That −11 is a square mod p follows from Q(√−11) ⊂ M. Parity of a_p, a_p ≡ 3 mod 7, the predecessor through y₀, and both factors of ς_p are read off φ correctly.
9. **Prop. 6.7 (propagation): correct, and every hypothesis used is stated.** I traced each.
   - p ≠ 5 is used for Prop. 3.8.
   - (G0) is used for condition (4), through inflation and Lemma 6.1 at p and q.
   - (G1) transfers the j = 1728 clause of (T), by parity through R[2] or by Q(√−1).
   - (G2) makes 5J(J − J₁(5)) a unit and gives ς_p = −1.
   - ℓ₀ ∤ a gives a_q ≠ 0.
   - p ∈ 𝒫_{t₀} and "rational iff rational" both hold.
   - Implicit but harmless: t₀ is a unit at p; ū ∉ {0, −27}, since Q_J(−27) = 3⁹J ≠ 0; 𝒫_{t₀} depends on ℓ₀ but not on ι_p.
10. **Thm 6.8 (per-prime, propagated primes): correct.** The identity P(X) = 3^{−18}X⁴Q_j(729/X) is verified; squarefreeness and Hensel are fine.
11. **Thm 6.9 (relative density one) and Lemma 6.10 (lift criterion): correct.** (Loc) ⇒ (Gal) by the decomposition group; S_f handles the leading coefficient and the resultant; the gcd step in Lemma 6.10 is right. See Major 1 for an avoidable loss of generality downstream.
12. **Lemma 6.11 (facts at 47 for t₀ = −1323): correct.** I verified by hand and by machine:
    - v₀ = 191832/7 and J₃(t₀) = 1728 − 3v₀² = −2¹³3⁴5³11³/7²;
    - J₁(t₀) = −2¹³3⁴5³/7⁶;
    - the four factorizations and the numerator −2¹³·11²·83·499·1399;
    - t₀ ≡ 40, v₀ ≡ 17, J₁(40) ≡ 12, J₁(5) ≡ 24 mod 47.
13. **Thm 1.4 (j = 1728 − dv²): correct as stated.** The residue criteria (14/d̄ at 23, 21/d̄ at 47) and the CM list v = 0, ±24, ±2024 are verified.
14. **Appendix B: correct as far as I can check.**
    - Lemma B.3: equivariance via the Gauss map and Plücker nondegeneracy.
    - Lemma B.5: deg ψ = 4 by five transversals, deg ν = 4, and the Pfaffian identity.
    - Lemma B.7: R_t(Q(s))[2] = 0 by reduction to R₉(F₂₃), of order 21. The use of Prop. C.9(1) is not circular.
15. **Appendix C: the logical deduction is correct.**
    - Lemma C.6 (the idempotent 𝖼 kills the H¹(k, H³) ambiguity).
    - Lemmas C.7 and C.14 (pullback along (1, gF), twisted traces).
    - Lemma C.8 (the factor 1/5).
    - Lemma C.11 (the claim P(E) = P(E′) ⇒ E′ = ±E, and the monodromy argument).
    - Lemma C.12 and Cor. C.13 (ε = −1).
    - Θ = γ² at 23 and 5γ² at 47.
    
    The finite inputs are reproduced by the authors' replays, and the linear algebra by my own program. The fixed-line vectors themselves I confirmed only through the authors' two code bases plus the Lefschetz counts, which I recomputed.
16. **Prop. 7.1 (653):** replay only.

## 4. Exposition and organization

1. **The abstract is too heavy.** It runs to two paragraphs and about 330 words, with residues, the twelve classes, and the conjugate-cubic construction. It states only things that are proved, but:
   - the second paragraph says "one local nonvanishing" and "the single certificate" after the first has used two;
   - "non-square modulo 47" needs "d a unit at 47";
   - CM exclusions are silently dropped, which is harmless.
   
   I suggest at most 150 words: Theorem 1.1, the a₂₃ = ±3 criterion, one sentence on method, one on thin families.
2. **The README lede** is the abstract verbatim, so the same remarks apply. Its bold first sentence states exactly Theorem 1.1. The verification table is accurate against what I ran.
3. **"Dependencies and trust boundary"** is valuable, but at 1.5 pages inside the introduction it should become a short section or appendix. Keep the table.
4. **Notation is overloaded,** as the caption of Table 2 concedes. Worst offenders:
   - ℓ₀: base line, auxiliary prime in §6.1, and linear form in Remark C.10;
   - ε: transport character, swap sign, classes ε_i;
   - K′: local field in 3.12–3.13, number field in 4.2;
   - also v, F, c, U, P, 𝒪, σ, μ.
5. **§6.1** defines M, φ, S, ℓ₀ in running prose that four statements then cite "as above". Make it a numbered Setup like 3.9.
6. Appendix A is a prose inventory; a table would serve better.

## 5. Major comments

1. **Theorem 1.4 is weaker than what Theorem 6.9 proves, and a caveat in §7 is wrong.** (Loc) asks only for a root of g in Q_p. For f = 1728 − dv² this is (1728 − J₃(t₀))/d ∈ Q_p^{×2}, that is, −d ∈ Q₂₃^{×2} or d ∈ Q₄₇^{×2}, with no unit condition. So:
   - the hypothesis depends only on d modulo squares;
   - the sentence in Open Problem 2, "nothing is claimed even when de² satisfies one … since rescaling v is not shown to preserve density one", should go, and the corresponding sentence of the introduction should be adjusted;
   - Theorem 1.4 should be restated with the two local-square conditions.
   
   The loss comes from routing through the residue-level Lemma 6.10. Likewise the remark after Theorem 6.9, that a solution only at v = ∞ "is not covered", is too pessimistic: v ↦ 1/v preserves height, so apply the theorem to f(1/v).
2. **State the clean corollary of Lemma 6.10 with Theorem 6.9 in the introduction.** If f ∈ Q(v) and f ≡ 12 mod 23 (resp. 15 mod 47) has a simple root at which f is regular, then j = f(v) has the property for density-one v. This is the real content of §6.1; j = 1728 − dv² is then an example, and its present prominence in the abstract is disproportionate.
3. **Self-containedness.** The two genuine imports ([RuddTower, Lemma 3.4, Prop. 3.7]) are from an unrefereed preprint by the author and total about a page. I checked both proofs and find them correct; they should be reproduced here, as was done for the Selmer-paper arguments. Then the paper would depend on the companions only for attribution.
4. **Primary sources.** By the paper's own audit, one of 41 external works was read in full, and ten are characterized from zbMATH reviews: Ceresa, Bardelli, Fakhruddin, Collino–Pirola, Voisin, Schoen 1986 and 1993, Beilinson, Nori, Zelinsky. Two inputs to proofs are cited second-hand: Collino's torsion-freeness, which the paper itself calls essential, and the CM list. Serre–Tate was read in translation. Before publication the load-bearing citations (Collino; Clemens–Griffiths 11.19, 12.37, 13.1; Beauville Prop. 2) should be checked at source, and the related-work characterizations confirmed. The Shnidman–Sweeting quotations need a second reader with the preprints in hand.
5. **Independence of the computer-assisted step.** The two implementations per statement share an author, formulas and conventions; the manuscript says so. The controls after Prop. C.9 are informative: several convention changes leave N ≠ 0. Two further steps would make the certificate robust:
   - state in the text which conceivable convention errors (g versus g⁻¹, hg versus gh, p versus p⁻¹ on y, the sign of D) could turn a nonzero N into zero, and that none does;
   - invite an external enumeration of the four vectors at 23 and three at 47; the published tables make this a well-posed task.
6. **Inaccurate road map in the introduction.** "Both theorems are consequences of a statement about a one-parameter family" (before Thm 1.3) is not right. Theorem 1.3 is stated at 23 only. Theorem 1.1 and the 47-part of Theorem 1.2 follow from Theorem 4.2 with other certificates. Either state Theorem 1.3 for a general certificate or correct the sentence.

## 6. Minor comments

1. Key idea, "Second, the Frobenius eigenvalues … are 1 and −1; then every curve …": this also needs the j ≠ 0, 1728 clauses of (T).
2. Key idea, "an explicit finite Galois extension": Q_b is not explicit; only its degree is found, in Remark 6.2.
3. Def. 2.6 contains assertions ("As in characteristic zero …"); move them out.
4. Lemma 2.4: say explicitly that the vanishing morphism of Hodge structures gives a zero map of Galois modules, hence kills the Kummer class. Lemma 2.5 passes silently from rational to integral equivalences ("a multiple").
5. §3.2: the note that Prop. 3.8 needs only p ≥ 7 precedes the statement awkwardly; put it in the statement.
6. Prop. 3.6: 𝒯_p may contain 5, where R_x degenerates. A sentence where 𝒯_p is defined would save the reader the checks at 4.2 and 6.8.
7. Setup 3.9(1): the induction "fixes C_{m+1} iff fixes t₁, …, t_m" deserves one line; the base step uses that C₁ is K-rational.
8. Lemma 3.11: state in the lemma that a² ≠ 2p is what makes the local character nontrivial.
9. Thm 4.2: "there are c ≥ 1 and K⁺" should say that c is any level as in Setup 3.9(2).
10. Lemma 6.1 mixes a general statement with the E₀-specific conclusion; split it.
11. Prop. 6.4, condition (5): add that ū ≠ −27, as in item 9 of §3.
12. Before Prop. 6.7: record that 𝒫_{t₀} depends on ℓ₀, and that ℓ₀ = 2 is allowed when a is odd.
13. Thm 6.9: "coprime" means in Q[v]. Putting "(Gal) … This holds if (Loc)" inside the statement is awkward; make (Loc) ⇒ (Gal) a lemma.
14. Lemma 6.11 opens with a general fact about −3Q^{×2} unrelated to 47; move it.
15. Remark 5.3: "reaches" is defined relative to Theorem 4.2. Say once more in Theorem 1.2(3) that the obstruction is one of method.
16. Thm 1.2(1): the parenthesis on additive reduction would read better as a sentence after the theorem.
17. Thm 1.1 proof: name the argument (finite inclusion–exclusion, lower density) and note that a large-sieve version would give an exceptional set ≪ X^{5/6}(log X)^{−δ}; this is optional.
18. Lemma B.5: "which is general among such hyperplanes" needs the remark that hyperplanes through ℓ₀ correspond to lines q₁q₂ of the plane.
19. Prop. B.6(3): "by the injectivity argument of (2)" should read "a nonconstant map would be surjective and injective on H¹".
20. Lemma C.5: γ_s is c_s/2 viewed in Z₇; say so before calling it a unit.
21. Proof of Thm C.1(2): by Lemma C.11(3), γ₃² = γ₋₃², so Θ([X̄₉]) = γ²; the appeal to −1 being a non-square is unnecessary. Mention both.
22. Table 3 declares five columns and has four headers.
23. Remark 3.7 and the 653 discussion are not used; consider shortening.
24. Bibliography: give titles and dates for the arXiv 2612.* entries, and the published reference for Hain and for Kerr–Tayou once read.
25. The build log shows no overfull boxes and no unresolved references in the final pass.

## 7. Recommendation: minor revision

- **Reasons for.** The main results are, as far as I can determine, correct. I traced every step of §§3–6 and the deductions of Appendices B–C, re-derived the numerical facts independently, reran both documented replays, and reimplemented the F₇ linear algebra. The Chebotarev propagation and the conjugate-marking certificate are real contributions, and the paper is unusually explicit about its trust boundary.
- **What the revision must do.** Correct and strengthen Theorem 1.4 with its §7 caveat (Major 1), fix the road-map sentence (Major 6), lighten the abstract, and reproduce the two imported proofs (Major 3). None of this needs new mathematics.
- **Conditions for the editor.** Acceptance should be conditional on Major 4, since primary sources for load-bearing classical inputs are currently cited from secondary texts. Given Major 5, the editor may also want a second opinion on the fixed-line enumeration, the one component I could confirm only by running the authors' code.
