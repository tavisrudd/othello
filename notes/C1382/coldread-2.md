<!-- C1382 cold read 2: fresh Fable sub-agent, 2026-12-06; paper at d2ad21612; verbatim -->
# Referee report

**Manuscript:** T. Rudd, *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for Almost All Elliptic Curves over Q* (December 2026, 63 pages)

**Material read:** `sym5_griffiths_density.tex` with `cycles.tex`, `machinery.tex`, `certificates.tex`, `applications.tex`, `appendix-fano.tex`, `appendix-certificate.tex`; the compiled PDF; `README.md`; `claim-ledger.md`; `literature-audit.md`; `verification/`. Statement numbers below are those of the PDF. For the companion I read `local-classes.tex`, the main theorem in `sym5_griffiths_tower.tex` and the README of `/home/tavis/src/math-papers/sym5-griffiths-tower/` (tag v0.4.0).

**What I ran** (in a scratch copy at `/tmp/claude-1000/s/870373334841/scratchpad/cr3/paper`; nothing in the repository was touched):

| Check | Result |
|---|---|
| `make release-check` | exit 0 in 55 s; all standard-library replays pass and the clean build equals the committed PDF byte for byte (SHA-256 `9c532ae8…`) |
| `make detector-check` | exit 0 in 7 min 11 s; both implementations at 47 agree with N = 1, the certificate at 23 gives N₃ = N₋₃ = 5, Singular smoothness and the PARI/GP replay pass |
| My own script (`/tmp/claude-1000/s/870373334841/scratchpad/cr3/mine/chk.py`, sharing nothing with the package) | reproduces the censuses at 23 and 47, both cycles with traces and square classes, the sibling counts 493 and 2152, J₃(−1323) = 1728 − 3(191832/7)², the twelve classes of v mod 47, the CM residues, and the J₁ values behind (G2) |
| Hand computation | the Lefschetz numbers 375, 555, 530, 588 at 23 and 2545, 2085, 1911 at 47 (and 1969 for the wrong sign); δ₂₃, δ₄₇, 15/64; the square-class conditions of Theorem 1.5 |

I did not consult external literature; citations to it are judged only for internal consistency.

---

## 1. Summary and contribution

For an elliptic curve E, let Π be the projector on E⁵ cutting out Sym⁵H¹(E) in degree five. The paper proves that ΠGriff³(E⁵)_Q is infinite-dimensional over Q̄ and over C in the following cases.

- **Theorem 1.1:** a density-one set of E/Q ordered by naive height, and a density-one set of j ∈ Q (then for every curve over a number field with that j).
- **Theorem 1.2:** every non-CM curve over a number field F with a place v, F_v = Q₂₃ and j mod v ∈ {12, 15, 21}, or F_v = Q₄₇ and j mod v in six listed residues. Over Q these have densities δ₂₃ ≈ 0.1248 and δ₄₇ ≈ 0.1249 (good reduction with a₂₃ = ±3, a₄₇ = ±6), and 1/8, 1/8, 15/64 for j.
- **Theorem 1.3:** the family R_t with t ≡ 9, 1, 13 mod a degree-one place over 23, with an explicit Galois-module statement: a direct sum of absolutely irreducible induced representations U_n of dimension 3ⁿ injects, compatibly with the 7-adic Abel–Jacobi map.
- **Theorems 1.4 and 1.5:** density one in the parameter v for families j = f(v) under a simple-root condition mod 23 or 47, and for j = 1728 − dv² when −d is a square in Q₂₃ or d is a square in Q₄₇.

The mechanism is a "certificate" (Definition 4.1): a prime p ≡ 2 mod 3 and a residue w̄ with five local conditions, among them nonvanishing of the class of a Fano-surface cycle in H¹(F_p, Sym⁵T₇(−2)) and a sign condition on point counts over F_{p²} of two non-rational isogeny branches. Theorem 4.2 turns a certificate into infinite dimension for every non-CM curve it reaches. The steps are: the tower of 3-isogenies returns periodically to w̄; a specialization argument makes the local class nonzero at each return; Serre's open image theorem gives an element of order 3ⁿ permuting the 3ⁿ paths; a Frobenius power separates the quadratic transport characters of siblings; a Clifford–Mackey argument gives irreducibility; and the 7-torsion of H¹(L, T_R) has F₇-dimension at most six for every number field L, so the rational classes survive once 3ⁿ > 6. Two certificates, (23, 9) and (47, 40), are established by computer-assisted enumerations of lines on cubic threefolds. Chebotarev propagates them to sets of primes of positive density, and an elementary sieve with the divergence of Σ1/p gives density one.

The contributions I regard as real are:

1. the uniform torsion bound (Lemmas 3.1, 3.2), which removes every hypothesis on the mod-7 image and so allows a statement about all curves reached;
2. the closed form for the sibling sign (Proposition 3.8), which makes the separating condition a Frobenius condition;
3. the observation that every certificate condition is a Frobenius condition in one finite Galois extension, so that one finite computation is spread without further geometry (Propositions 6.4, 6.8);
4. the treatment of conjugate markings (Lemmas C.12, C.14), which reaches the family j − 1728 ∈ −3Q^{×2} that square-residue certificates provably cannot reach (Remark 5.3).

## 2. Significance and scope, including literature positioning

**Significance.** Infinite-dimensionality of Griffiths groups over Q̄ for explicit varieties is rare; for a density-one family of varieties over Q with an explicit positive-density subfamily it is, as far as the manuscript's own audit can tell, new for this summand. The result is narrow in one respect: it concerns only the Sym⁵ summand on E⁵ and depends on the special A₅-invariant pencil of cubic threefolds. Within that it is strong, giving a Galois-module structure and injectivity of the 7-adic Abel–Jacobi map on the classes produced. A good specialist journal is the right venue.

**Scope is stated accurately.** Section 8 says what is not claimed: no effectivity (3-adic level, excluded primes, Chebotarev densities), no Galois structure over Q for a general curve, no orderings by conductor or discriminant, nothing over number fields containing Q(√−3), nothing about L-functions. The Beilinson–Bloch paragraph is correctly conditional.

**Positioning.** The related-work section is broad and fair to the closest predecessor (Shnidman–Sweeting: 2-isogeny towers and Nori's eigenspace lemma on E³). It correctly observes that their curves already have infinite-dimensional Griff³(E⁵) through Z ↦ Z × E × {O}, a subspace killed by Π; I checked the embedding, the retraction and the O(X^{1/2}) count. The manuscript makes no priority claim, which is appropriate given the audit's own caveats. Three reservations:

- The two Shnidman–Sweeting preprints are dated the month of submission and quoted verbatim (Remark 13.6 and the sentence before Theorem 13.2). These quotations and pinpoints must be rechecked against the versions current at publication.
- `literature-audit.md` records that of the external works cited, two were read at full text and most only partially, and the manuscript itself says Collino's theorem is cited "without a pinpoint checked against the original". Several of these sources carry Appendices B and C. See Major comment 2.
- "Such a family is a thin set of j-invariants … of density zero" (after Theorem 1.3) is false when deg f = 1. See Minor comment 3.

**Companion papers.** The claim that the two companions are "cited for attribution only" (Section 7) holds on my reading.

- Every citation of the tower paper in a proof is to a statement reproved here: Lemma 3.4, Proposition 2.7 and Lemma 3.13 correspond to its Lemma 3.4, Proposition 3.7 and Lemma 3.8. The remaining citations are in remarks marked as unused (Remarks 2.8, 2.9, 6.2, C.16); Remark 6.2 cites its Lemma 3.2 correctly (image GL₂(F₇)).
- Proposition 2.7 matches the companion's Proposition 3.7 nearly word for word; the differences are the added hypothesis "geometrically connected" and the replacement of an external citation by Lemma B.8.
- Lemma 3.13 correctly describes the companion's Lemma 3.8 as the case p = 23, rational markings.
- For Lemma 3.4 the phrase "with its proof" overstates: the statement here is broader (it includes the bijection with subgroups) and the Fricke step is argued differently, by pole orders rather than by birationality of t ↦ (J₁, J₃). "Following" would be accurate. The claim ledger already says "Fricke involution by pole orders".
- The introduction's description of the tower paper (one curve 176c2, explicit 3-adic level, torsion controlled through the mod-7 image, a trivial summand, depths divisible by three, hypothesis supplied by the Selmer paper) agrees with its Theorem 1.1 and README.
- The Selmer paper was outside my access. The manuscript's claims about it are a matter of attribution only, since Appendix B reproves the construction.

## 3. Correctness

I found no error that affects a stated result. The verdicts below are for the proofs as written; "verified" means I followed every step, and for finite statements that I either recomputed them or ran the replays.

| Result | Verdict | Remarks |
|---|---|---|
| Lemma 3.4 (moduli) | Correct, one small gap | See (a) below |
| Proposition 2.7 (specialization) | Verified | Standard Gysin and base-change argument; Π leaves one row, so ΠH⁶ = H¹(k, ΠM₅) with no extension problem; the limit over 7^μ is harmless |
| Lemmas 3.12, 3.13 (integral model, return) | Verified | Néron property and flatness arguments are complete; the descent from Q_{p²} for conjugate markings uses injectivity of restriction (Lemma 2.3) correctly |
| Lemma 3.5, Proposition 3.6 (local tower) | Verified | Frobenius is diag(1, −1) on the 3-torsion; injectivity of f and pure periodicity are correct |
| Proposition 3.8 (sibling sign) | Verified | I rederived ∏δ(y) and the three identities by hand; μ² = δ_C/δ(ỹ) and the norm argument over F_{p²} are right |
| Lemmas 3.1–3.3, 3.10, 3.11 | Verified | See (b) below |
| Theorem 4.2 (certificate ⇒ infinite dimension) | Verified | See (b) below |
| Propositions 5.1, 5.2; Theorems 1.2, 1.3 | Verified, given Theorems C.1 and C.3 | All arithmetic recomputed independently |
| Lemma 5.4 (sieve) | Verified | Error terms O(X^{1/2}) and O(X log X) are right; S_q ∌ (0,0) is what lets d with a factor in 𝒬 be dropped |
| Lemma 6.1, Proposition 6.4, Theorem 6.5, Theorem 1.1 | Verified | See (c) below |
| Proposition 6.8 (propagation) | Verified | Each of (G0), (G1), (G2) and p ≠ 5 is used exactly where stated; see (d) below |
| Theorems 6.9, 6.10; Lemmas 6.11, 6.12; Theorem 1.4 | Verified | See (e) below |
| Lemma 6.13, Theorem 1.5 | Verified | See (f) below |
| Appendix B (Fano cycles) | Verified modulo imported theorems | See (g) below |
| Appendix C (certificates at 23 and 47) | Deduction verified; finite inputs replayed, not independently recomputed by me | See (h) below |
| Proposition 8.1 (653) | Computational; replay passes | I checked only the eigenvalue argument |

**(a) Lemma 3.4.** The identification of μ: P¹ → X₀(3) by degrees, of the Fricke map as x ↦ 729/x from pole and zero orders, and the Galois-equivariant bijection for J ≠ 0, 1728 are all correct. The gap is in the last sentence of the statement ("If J = J₃(t) and C is the quotient of the modular pair with coordinate t …"). Its proof uses the models E_t, R_t, so it covers only t(t−5)(t+27) ≠ 0; likewise "the j-invariant of the quotient is J₃(x)" is shown only on U. The lemma is applied to parameters t_j of a tower (Section 3.2, Setup 3.9(1)), which are arbitrary non-cuspidal points and could equal 5. The repair is one sentence: the quotient-pair map (C, C′) ↦ (C/C′, C[3]/C′) is an automorphism of the coarse space Y₀(3) agreeing with x ↦ 729/x on the dense open U, hence everywhere, and j of the quotient is j composed with it.

**(b) Section 3 and Theorem 4.2.** Checked in detail:

- Lemma 3.10: γ lies in the image of G_{K⁺}; N is an elementary abelian 2-group because every conjugate of K_m lies in L₀; τ = g^{3ⁿ+1} has order exactly 3ⁿ; the 𝒞(i) are all the extensions of the prefix; σ fixes C_m.
- Lemma 3.11: the decomposition group lies in H; η = Fr^{2·3^{c+n−1}} lies in N; ε_m(η) = 1; the completion of σK_m is Q_{p²}; the local transport character is the nontrivial unramified one because the traces are ∓(a² − 2p) ≠ 0; the exponent is odd, giving −1.
- Theorem 4.2: gβ = ε(g)β from Lemma 2.2; nonvanishing of loc_𝔓ζ from Lemma 3.13, condition (4), Lemma 2.3 and 7 ∤ 3^m; the torsion argument with 3ⁿ > 6; Lemma 2.4 for the Griffiths class; irreducibility and Ind over Q and over Q₇; injectivity of AJ on an irreducible module; directness by distinct dimensions; base change to C by Lemma 2.5.
- The trace of R_{t̄} for t̄ on the cycle is ±a, and only a² enters; this is handled correctly.

**(c) Proposition 6.4 and Theorem 1.1.** Each condition is correctly reduced to the Frobenius class in M.

- (1) through Q(ζ₃).
- (2) through √−11 and Lemma 6.3.
- (3) through E₀[2], E₀[3], E₀[7]: a_p ≡ 0 mod 3, a_p ≡ 3 mod 7 so nonzero, and odd.
- (4) through Q_b and Lemma 6.1, then Lemma 3.13 at p.
- (5) through y₀, the two square roots, and Proposition 3.8 applied at p and at 23 with the same φ.

The identification of ū and the use of injectivity of f are right. In Theorem 1.1, |S_p| = p − 1 uses p ≡ 2 mod 3 correctly; the union over a finite set has density 1 − ∏(1 − δ_p) by Lemma 5.4 applied to subsets; the CM curves are O(X^{1/2}). The second sentence follows from the last assertion of Theorem 4.2.

**(d) Proposition 6.8.** (G0) gives loc_p b ≠ 0 modulo seven, which is what Lemma 6.1 needs; condition (4) alone would not do, and the text says so. (G1) carries the j = 1728 clause of (T) through Q(R[2]) or Q(√−1). (G2) makes Proposition 3.8 applicable at p and puts p outside S. The auxiliary prime ℓ′ carries a_q ≠ 0. That p ∈ 𝒫_{t₀} is proved.

**(e) Theorems 6.10 and 1.4.** In Theorem 6.10, Frobenius class σ in Gal(MΩ/Q) restricts into C_φ; the root α′ gives a residue r_q with ḡ(r_q) = 0 and h̄(r_q) ≠ 0 by the resultant and leading-coefficient exclusions; f(v) ≡ j₀ on the class v ≡ r_q; Lemma 5.4(2) applies to v. Lemma 6.11 is a correct decomposition-group argument. In Lemma 6.12 the simple root lifts for every lift t₀, and the gcd with H cannot absorb the root since H(v) is a unit. The hypothesis of Theorem 1.4 does force f nonconstant, and I checked the non-integral constant case as well. The reduction of constant g to f(1/v) is correct.

**(f) Theorem 1.5.** (Loc) holds if and only if −t₀d is a square in Q_p. With t₀ = w = (27/11)²·(−11) and −11 ≡ 9² mod 23 this is −d ∈ Q₂₃^{×2}; with −t₀ = 3·21² and 3 ≡ 12² mod 47 it is d ∈ Q₄₇^{×2}. For d = 3 the explicit classes ±v₀ mod q, the exclusion of q = 3, 7, and the CM values v = 0, ±24, ±2024 are correct. At 47, v₀ ≡ 17 is consistent with Theorem 1.2(3).

**(g) Appendix B.** The label actions of ι and ȷ, θ′ = −3θ/(θ+3) with marking −s, μ as the determinant of (L_y, L_w), the parametrization of Q₀, and Φ_s were checked by hand. Lemma B.3: the argument that ψ is equivariant up to a character, trivial since A₅ is perfect, is sound. Lemma B.5: deg ν = 4, deg ψ = 4 via the four transversals other than ℓ₀ to two skew lines on a smooth cubic surface, the orthogonality of the two eigenspaces, and c_s | 16 are all correct. Proposition B.6 and Lemma B.7 are correct. Lemma B.7 is a neat argument: R_t(Q(s))[2] = 0 from #R₉(F₂₃) = 21, then specialization.

**(h) Appendix C.** The deduction from the finite data is sound.

- The test class: x from the Lang torsor, y from the eigenvalue-p line; O*x = 0 and H¹(k, F₇(1)) = 0 give additivity.
- Lemma C.5: Gram determinant (6γ⁵)², unimodularity, and the index argument with rank 45.
- Lemma C.6: the idempotent 𝖼 kills the ambiguity in H¹(k_s, H³); the invariants vanish because 𝖼*H² contains no copy of W.
- Lemmas C.7, C.14: pullback along (1, gF); the corestriction bookkeeping over k₂ is right, and F: S_{s̄} → S_{−s̄} is the relative Frobenius, hence k₂-linear.
- Lemma C.8: the factor 2·12/120 = 1/5 and the vanishing of the base-point corrections.
- Lemma C.11: I checked the linear-algebra claim line by line.
- Lemma C.12, Corollary C.13: α⁴ = 1 with α rational; det(εA) = −ε.
- Final values: Θ = γ² at each marking at 23, with a sum of two nonzero squares in F₇ nonzero, and Θ = 5γ² at 47.

The fixed-line counts agree with Lefschetz numbers I computed by hand from H¹(S) = W ⊗ H¹(R), including the sign ε = −1 at 47.

What a reader cannot check by hand is the list of vectors χ(σ_{h,i}) in Propositions C.9(3) and C.15(3): four vectors at each marking at 23 and three at 47. Everything in the paper rests on them. See Major comment 1.

## 4. Exposition and organization

**Abstract.** It does what it should: results (density one in two orderings, the explicit a₂₃ = ±3 set, the thin-family statement), scope (Q̄ and C, curves over Q), and a one-sentence mechanism with no proof detail. Two wording points. "and in particular for every curve with good reduction at 23 and a₂₃(E) = ±3" is not a consequence of the density statement; "and, explicitly, for every …" would be right. "takes the value 12 modulo 23 with multiplicity one at a point where it is regular" is acceptable shorthand for the hypothesis of Theorem 1.4, but should say "at a point of F₂₃".

**README lede and Method.** The lede is the abstract verbatim (and `make check` enforces this). The Method section is accurate against the proofs and well pitched for a landing page. Two imprecisions:

- "Every curve without complex multiplication whose j-invariant reduces into the certificate's cycle of residues": the residues of the cycle are values of the parameter t, not of j. The condition is that j reduces to J₃ of a residue of the cycle (other than 5), at a place with completion Q_p.
- "five local conditions" in the README against "Three local facts" in the manuscript's key-idea paragraph; see Minor comment 1.

The verification table is clear about what each command establishes and separates "proved in the manuscript" from "computed".

**Proof map (Section 1.1 and Figure 1).** It is useful: after reading it I could navigate the paper and predict where each hypothesis would be consumed, and the remark that the difficulty lies in the two local inputs and not in the amplification is correct and helpful. It is accurate in the main, but not complete, and in two places the dependencies it shows differ from the proofs:

1. *Machinery feeds the Chebotarev boxes directly.* Propositions 6.4 and 6.8 use Lemma 3.13, Proposition 3.8, Lemma 3.5 and Proposition 3.6 in their own proofs, not through Theorem 4.2. The figure has no arrow from the Section 3 box to those boxes.
2. *The mod-7 class, not the certificate, is what propagates.* The arrow Proposition 5.1 → Proposition 6.4 suggests the certificate property is the input. The proof uses Corollary C.2 (nonvanishing modulo seven, inflated from F₂₃), which is strictly more than condition (4); this is exactly why (G0) is a separate hypothesis in Proposition 6.8. The prose mentions Lemma 6.1 but does not draw the distinction. An arrow from the top-left box to Proposition 6.4, and a sentence that propagation needs nonvanishing modulo seven, would fix it.
3. *Proposition 3.8 is listed among the statements that Theorem 4.2 "combines".* Theorem 4.2 does not use it; condition (5) is a point count. It is used in Propositions 6.4 and 6.8, and as a reading of condition (5) in Proposition 5.1.
4. *Omitted but load-bearing:* Lemma 2.2 (the sign under [−1]^{×5}, which is where the odd symmetric power enters and why β is an ε-eigenvector), Lemma 2.1 (transport), Lemma 2.3 (injectivity of restriction, used in the return lemma and in Theorem 4.2), and Lemma B.7.
5. *The certificate at 47 depends on the computation at 23* through Proposition C.9(1) and #R₉(F₂₃) = 21 (Lemma B.7). Section 7 says so; the figure shows the two computer-assisted boxes as independent.
6. *Layout:* the arrow from the Section 3 box to Theorem 4.2 is nearly invisible because the boxes touch, and the labels "Chebotarev" sit on the crossing diagonals.

**Organization and style.**

- The paper is long and dense but the order is logical.
- Section 7 (trust boundary) and Appendix A are valuable, but each is written as one or two very long paragraphs; the first paragraph of Section 1.2 runs for most of a page. Lists or tables would serve the reader.
- Several statements carry commentary inside the theorem environment (Theorems 1.2 and 1.3, Lemma 3.11, and inside the proof of Lemma 6.11). These belong after the statement.
- Notation is heavily overloaded, and the caption of Table 1 is an admission of this: s, μ, ι, δ, σ, ε each have two or three meanings. Beyond those listed there, F is a number field and Frobenius; f is the forward map, a rational function and the edge maps; G, H are groups and numerator and denominator; v is a place, a variable and a vector; w is −729/11, a coordinate and the Fricke map; S is a Fano surface and several sets of primes; c is a level, a residue and c_s; P is a point, a polynomial and a Pfaffian form. A pass renaming the local uses would cost little.

## 5. Major comments

**M1. The computer-assisted core.** Every theorem rests on Proposition C.9(3), and Theorems 1.2 (at 47), 1.4 (at 47) and 1.5 (for d ∈ Q₄₇^{×2}) on Proposition C.15(3). The manuscript is careful here: two implementations per finite statement, a third for N from the printed vectors, controls, and a frank paragraph on what solvability does and does not detect. The replays pass on my machine. Three points remain.

1. All implementations come from one author and share the defining formulas, and the appendix is by its own description the same method as the Selmer paper. The manuscript says that recomputation of the vectors "by an enumeration independent of both programs is a well-posed finite task"; a journal should ask that this be done by a third party or in an independent system (Magma, Sage) before publication, or that the editor commission it.
2. State explicitly which checks would detect an error in the shared formulas, as opposed to an implementation error. I count: (i) agreement of all defined routes for f_{i5}(L) (39,921 and 39,924 comparisons at 23); (ii) the swap relation between the two markings at 23 with ε = −1, which relates rows that look different; (iii) the relation F(f_{i5}(L)) = −f_{g(i)g(5)}(L) at 47 (32,657 instances); (iv) the necessary relation r₁ + 3r₂ + 3r₃ + 3r₄ = 0; (v) the symbolic check that ρ_s lands on R_t. The Lefschetz counts validate the list of lines but not the edge values. A short paragraph collecting these, with what each excludes, would let a reader judge the residual risk. Note also that at 23 the value N is insensitive to the h₃ vector only in solvability, not in value (N = 1 without it), so N ≠ 0 holds in either case; say so.
3. Publish the fixed lines with their edge values as data (they are small: 2,578 lines at each marking at 23), so that a checker can verify membership, fixedness and the values without re-enumerating.

**M2. Imported theorems must be checked at source.** Appendices B and C depend on:

- Clemens–Griffiths (3.7), Lemma 3.4, §4, Lemma 10.2, Theorem 11.19, Theorem 12.37, Proposition 13.1;
- Beauville's Proposition 2 (index two);
- Collino's torsion-freeness, called "essential" in the text;
- Altman–Kleiman (1.4), (1.12), (1.16)(i), (3.3), (4.2) for the relative Fano scheme over a discrete valuation ring of residue characteristic p ≥ 5 and over the s-line;
- BLR §1.2 Proposition 8.

`literature-audit.md` records partial reads for almost all of these, and the manuscript says Collino is cited through Beauville without a pinpoint checked against the original. I have no reason to doubt any of them, and those I know (11.19, 12.37, 13.1) are quoted correctly. But a paper that reproves its companions in order to stand alone should not leave its classical imports at this depth. Please check each pinpoint against the source and record, for Altman–Kleiman, that the cited statements hold over a base of mixed characteristic with the stated generality. In Lemma C.5, add the one-line derivation that torsion-freeness of H₁ gives torsion-freeness of H² and H³ (universal coefficients and Poincaré duality).

**M3. Repair the proof map** as listed in Section 4 above, items 1–5. Items 1 and 2 matter: as drawn, the figure hides that the propagation needs the mod-7 class and the machinery of Section 3 a second time.

**M4. Lemma 3.4 at the points x = 5 and x = −27.** See 3(a). The fix is one sentence, but the lemma is applied to arbitrary tower parameters, so the statement and proof should cover them.

**M5. Presentation.** Move commentary out of theorem statements; break up Section 7, Appendix A and the first paragraph of Section 1.2; reduce the notation overload. None of this affects correctness, but it does affect whether a referee after me can check the paper in reasonable time.

## 6. Minor comments

1. **Section 1, "The key idea".** "Three local facts at p suffice" against five conditions in Definition 4.1 and in the proof map. Say that the three facts are conditions (3)–(5) and that (1), (2) are standing hypotheses.
2. **Abstract.** "in particular" → "explicitly"; add "of F₂₃" to the thin-family sentence.
3. **After Theorem 1.3.** "Such a family is a thin set … of density zero among rational j" holds only for deg f ≥ 2. For deg f = 1 the family is all of P¹(Q) minus a point and Theorem 1.4 differs from Theorem 1.1 only in the ordering. Restrict the sentence.
4. **Theorem 1.2, paragraph after.** "The sets defined in (1) by the condition on j(E) alone, without good reduction, also contain curves with additive reduction" is hard to parse; say which sets and give their densities, or delete.
5. **Theorem 1.5.** "a set of primes of positive natural density containing 47": add that no other member is exhibited.
6. **After Theorem 1.1.** A reader would welcome the unconditional lower bounds available from the two certificates alone: 15/64 for j, and 1 − (1 − δ₂₃)(1 − δ₄₇) ≈ 0.234 for curves.
7. **Section 2.2.** Define "half trace" ½tr_* (pushforward along Spec k[s]/(s² − t) → Spec k) and say why the cycle is called "direct".
8. **Lemma 2.2, proof.** The divisor O × R is not transverse to {O} × R, so "restricts to zero" should be stated for line bundles (the normal bundle is trivial).
9. **Definition 2.6.** The definition of X̄_{w̄} uses the extension of f₄₅, justified afterwards by reference to Lemma 3.12. Milne's Theorem 3.2 gives the extension over the finite field directly; cite it in the definition.
10. **Section 3.2.** "The set 𝒯_p may contain 5": add whether this occurs at any prime used, or say that it is not excluded.
11. **Definition 4.1(5).** The predecessor exists only by (2), (3) and Proposition 3.6; the explanation follows the definition. Put "(which exists by (2) and (3))" in the item.
12. **Lemma 3.11.** The last two sentences of the statement are remarks.
13. **Proposition 6.4, proof.** "p ≥ 13" can be "p ≥ 17".
14. **Section 6.1, Setup 6.7.** Q(R[7]) is contained in Q_b, so it is redundant in M; harmless, but say so or drop it.
15. **Lemma 6.3.** The proof invokes "Lemma 3.13 at 23" for admissibility of w; cite also Theorem C.1(1), which is what makes 9 a good residue.
16. **Proposition 8.1** sits inside "Limits and open problems". A proposition with a proof is better placed in Section 5 or in its own short section.
17. **Section 7.** "are proved here with their proofs from that paper": for Lemma 3.4 write "following"; see Section 2 above.
18. **Bibliography.** The tower paper is cited with DOI 10.5281/zenodo.24888529, while the companion's README badge shows 10.5281/zenodo.24886193. Presumably version and concept DOIs; confirm that the version DOI is the one for v0.4.0.
19. **Figure 1.** See the layout item in Section 4.
20. **README, Method, step 2.** Replace "whose j-invariant reduces into the certificate's cycle of residues" as in Section 4.
21. **Remark 5.3.** "including p = 5": Definition 4.1 allows p = 5, but Proposition 3.8 and Section 6.1 exclude it; a footnote that no certificate at 5 is exhibited would avoid a question.
22. **Appendix C, "Method and sources".** "A first reading may retain …" is helpful; move it to the top of the appendix.

## 7. Recommendation

**Minor revision**, with two conditions that go beyond rewording.

*Reasons for a positive recommendation.* The results are of clear interest and, on a line-by-line reading of the arguments that carry them, the proofs are correct. The moduli lemma, the specialization proposition, the return lemma, the tower and sibling-sign analysis, Theorem 4.2, the sieve, both Chebotarev arguments, the relative theorem with its introduction form, and the theorem on j = 1728 − dv² all hold as stated; the one gap I found (Lemma 3.4 at two points of X₀(3)) is closed by a sentence. The deduction of the two certificates from their finite data is sound, the documented replays pass, and my independent recomputation of the arithmetic at 23 and 47 and of the Lefschetz numbers agrees throughout. The manuscript states its limits and its trust boundary with unusual care, and the claim that the companion papers are cited for attribution only is borne out.

*Conditions.*

1. Major comment 1, items 1 and 3: an independent recomputation of the vectors of Propositions C.9(3) and C.15(3), or publication of the fixed-line data in a form that permits one. Everything rests on these vectors.
2. Major comment 2: source-level verification of the imported pinpoints in Appendices B and C. The literature record supplied with the submission shows this has not been done to the standard a journal should require.

The remaining major comments (the proof map, Lemma 3.4, presentation) and the minor comments are routine. If the author prefers not to commission an independent recomputation, I would still support publication provided the fixed-line data are published and the paragraph requested in Major comment 1, item 2 is added; the editor should then decide whether the computational core meets the journal's policy on computer-assisted proofs.
