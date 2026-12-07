<!-- C1384 cold read 2: fresh Fable sub-agent, 2026-12-07; paper at 6cfd6bd1b; verbatim -->
# Referee report

**Manuscript:** *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants* (T. Rudd, December 2026), `sym5_griffiths_exceptional.tex` with its eleven `\input` files, the compiled PDF, `README.md`, `claim-ledger.md` and `verification/`.

Statement numbers below are those of the compiled PDF (Section 2 is the proof map, so the torsor is Section 4, gonality Section 8, and so on).

## 0. What I read, ran and checked

**Read.** All twelve TeX files line by line, the README, the verification README, `imported-sources.json`, the claim ledger, and the scripts `pencil.py` and `avoiders.py` (first half). I read the outputs `pencil.txt`, `sheets.txt`, `jline-pruned.txt`, `jline-full.txt`, `localclasses.txt`, `level7.txt`, `avoiders.json` and `checks.json`. The PDF was read through text extraction only; I could not render pages, so table layout is unchecked.

**Ran.**
- `make release-check` (2 min 27 s, exit 0): all three checksum manifests, all fourteen default outputs byte-identical, `check-claims.py`, and a clean build byte-identical to the tracked PDF.
- `make full-check` (13 min 38 s, exit 0): adds the unpruned GAP search; `jline-full.txt` reproduced.
- The standalone Python level-3 checker `avoiders.py` ran inside both replays and reproduced `avoiders.json`.
- Not replayed: the two Rust "second programs" (`tuples.rs`, `genera.rs`), which need an external Ergodis library (`ERGODIS_RLIB` unset).
- Nothing was modified in any repository.

**Companion paper (tag v0.7.0, clean checkout).** I compared each imported statement with its exact text and confirmed the numbering against the companion PDF:
- Equations (1), (2), (4), (6), (10), (16), (17); Sections 1.2, 2.2, 3.2, 3.3 and B.2 (admissibility, incidence open, recipe, edge maps, Z_s, X_t).
- Lemma 2.1, Definition 2.6, Proposition 2.7.
- Lemmas 3.4, 3.5, 3.6, Propositions 3.7, 3.9, Lemmas 3.13, 3.14.
- Definition 4.1, Theorem 4.2, Lemmas 6.1, 6.2, Lemma B.8, Corollary C.2.

All match the way they are used. I did not referee the companion's proofs and ran none of its replays.

**Non-author literature, checked in the cache.**
- Poonen, Proposition 2.1, Lemma 2.2, Corollary 2.3: statement and proof read; matches the use in Theorem 8.1.
- Ellenberg–Hall–Kowalski, Theorem 9: matches, including "no rational point needed" and the indexing by fields of degree exactly d.
- Cadoret, Theorem 2.6 and (2.6.2.2) with Fact 2.5.2.2: matches the characterization in the introduction.
- Rebolledo–Wuthrich, genus formula and Proposition 13: I recomputed the genera 2, 15, 13 at 23 and 2, 30, 28 at 31 by hand from the closed formulas.
- Sutherland–Zywina, Proposition 2.7: matches.
- Rouse–Sutherland–Zureick-Brown, §4 first paragraph: matches.
- Shnidman–Sweeting, Theorem 13.2 (= Theorem C) and Remark 13.6: matches.
- Altman–Kleiman (1.16), (3.3), (4.2): present with the cited content.
- Dvornicich–Zannier §2: present.
- Herfurtner, Table 1: exists with the cited columns, but the entries are illegible in the extraction.

**Could not check.**
- Serre 1972 and Hurwitz 1893 are scans without text in the cache; the cited statements agree with my memory of them.
- Not in the cache or not opened: Shnidman–Sweeting families paper (Corollary C), Frey, Faltings 1983 and 1991, SGA 4 and SGA 4½, Jannsen (3.25), BLR §1.2 Proposition 8, Serre's Chebotarev paper, Hain–Matsumoto, Kerr–Tayou, Brosnan–Pearlstein, Charles, Cadoret–Tamagawa I and II, Griffiths, Clemens, Nori.

## 1. Summary and contribution

The companion paper shows that one "ℓ-certificate" makes the symmetric-fifth summand ΠGriff³(E⁵)_Q infinite-dimensional for every curve whose parameter reduces onto the certificate's cycle, and deduces a density-one statement by Chebotarev. A certificate is a prime p and a residue w̄ satisfying five local conditions, one of them the nonvanishing of a mod-ℓ Abel–Jacobi class. The present paper upgrades "density one" to "all but finitely many rational j" (Theorem 1.1), and gives a variant at ℓ = 7 whose boundary is three genus-zero modular curves of level 7 (Theorem 1.2).

The argument has five components.

1. **A family class (Section 4).** For each ℓ ∤ 30 the mod-ℓ classes of the Fano-surface cycles X_t are the fibres of one class c_ℓ ∈ H¹(U, 𝒜_ℓ) on U = P¹ ∖ {0, ∞, 5, −27}. It is built from relative Gysin classes and the Leray filtration, with specialization proved at every admissible parameter of every field of characteristic zero. This needs a relative form of the edge-map recipe and a Néron-model extension across the three non-admissible fibres. The resulting torsor has affine monodromy 𝒜_ℓ ⋊ SL₂(F_ℓ) once c_ℓ ≠ 0, with local orders ℓ, ℓ, 6, 2.
2. **Change of coefficient prime (Section 5).** All c_ℓ are reductions, up to an ℓ-adic unit, of one Betti class η in a torsion-free group, so the single known nonvanishing at ℓ = 7 gives c_ℓ ≠ 0 outside a finite uncomputed set P_η.
3. **A Galois-image criterion (Section 6).** All five certificate conditions become Frobenius conditions in one finite extension M_w / Q(w). If the mod-ℓ image contains SL₂ and the fibre class is nonzero, a Goursat argument shows that the level-ℓ affine condition can be imposed on every element of the level-9 / sibling-sign image.
4. **A level-3 classification (Section 7).** In Γ = F₂⁸ ⋊ PGL₂(Z/9), of order 165888, the maximal subgroups compatible with G_Q that avoid the certificate set are eight groups whose curves have genus at least 99.
5. **Finiteness (Sections 8–9).** A gonality bound for covers with Galois group V ⋊ H gives gonality at least 10 for the torsor curve at every ℓ, hence finitely many vanishing fibres of degree at most 4 by Faltings–Frey. Genus bounds give finitely many non-surjective mod-ℓ images for ℓ ∈ {23, 31} or ℓ ≥ 37.

## 2. Significance and scope

**Significance.** A cofinite statement over rational j-invariants for an infinite-dimensionality property of a Griffiths group is, as far as I can tell from the cited literature, stronger in j-coverage than what is available elsewhere. Shnidman–Sweeting reach 100% of a thin family for E³, and the companion reaches density one. The paper makes no priority claim, and I have not run a novelty search. Independently of the application, three components are of interest:
- the specialization theorem for the relative class over a base, valid at every admissible point (Theorem 4.6);
- the affine-monodromy gonality bound (Theorem 8.1), short and reusable;
- the device of transporting nonvanishing between coefficient primes through an integral Betti class whose ambient group is torsion-free because one local monodromy is −1 (Lemma 5.1, Theorem 5.5).

**Scope and limits.** These are stated accurately in the paper.
- The result concerns one motive (Sym⁵ of H¹ of E) and rational j.
- The CM values are excluded.
- The exceptional set is ineffective three times over: Faltings at level 3, Faltings–Frey on the torsor, and the unknown set P_η, so the coefficient prime of Theorem 1.1 is not named.
- Every theorem is conditional on the companion paper, including its computer-assisted nonvanishing at 23.

**Literature positioning.** The related-work section is fair and specific. Two points should be made more explicit (see Major comment 2).
- For ℓ ≫ 0, finiteness of W_ℓ appears to follow from Cadoret (2.6.2.2) with Fact 2.5.2.2, since the monodromy SL₂(F_ℓ) is perfect and there are no coinvariants. Theorem 1.1 only needs one large ℓ, so Section 8 is logically essential for Theorem 1.2 and for the uniform, explicit statement, not for Theorem 1.1. I did not verify Cadoret's hypotheses (T), (P), (I) in detail.
- Finiteness of N_ℓ for ℓ ≥ 23 is likewise known in much sharper form. The paper says so after Corollary 9.3.

The survey of earlier Griffiths-group results is delegated to the companion; two or three sentences here would make the paper self-standing.

## 3. Correctness

I found no gap that affects a theorem. Verdicts follow, with the points that need repair located.

**Lemma 3.1 (admissible ⇔ t ∉ {0, 5, −27, −3, 1}). Correct.**
- I re-derived μ = 9(t+3)/(s−1)² and α = 54θs(5−t)/(μ³(s−1)³).
- The chart argument for the elimination is valid: A₅ is transitive on the six coordinates and preserves each member. `pencil.txt` gives the singular members θ = 0, θ = −6, θ² − 3θ − 9 = 0, 7θ² + 3θ + 9 = 0, which are s = ∞ and t ∈ {0, 5, −27}, and shows θ = ∞ smooth.
- The incidence-open argument (five transversals of two skew lines on a general hyperplane section) is complete. M₁, M₂ are skew because distinct planes through ℓ₀ meet only in ℓ₀. The transversal L misses ℓ₀, so r₁r₂ ≠ 0.

**Lemma 4.1, Proposition 4.2, Lemma 4.3 (recipe over a base, Néron extension, good residues). Correct.**
- 𝒴 is finite flat of degree two as a relative Cartier divisor on a P¹-bundle; the étale-descent gluing of Tr φ is fine.
- Proposition 4.2(3) correctly uses schematic density of the generic fibre in the flat 𝒰 and separatedness of R.
- The Néron mapping property is used only for smooth 𝒮 over the Dedekind W, as it must be.
- In Lemma 4.3 the hypotheses of Lemma 4.1 hold over the enlarged ring of T-integers, and the residue field of v′ equals F_p(s̄), so the closing sentence is vacuous but harmless.

**Lemmas 4.4, 4.5, Theorem 4.6 (relative class, specialization). Correct.**
- No differential enters E_r^{1,5}, so F¹/F² ⊂ H¹(B, R⁵g_*).
- An endomorphism of Rg_*Λ acts on the canonical-filtration spectral sequence.
- e_b = 0 for b ≠ 5 and e₅² = e₅ follow from stalks without idempotency of Π_B on the complex. This is the one delicate point and it is handled correctly.
- Over a field, Π_k is the idempotent correspondence, so c_k is the image of Πx.
- The fibre of 𝒮 → U over t₀ is S_s over k(s), or S_{s₀} ⊔ S_{−s₀}, and Π commutes with the trace by the projection formula.

**Lemmas 4.7–4.9, Theorem 4.10, Proposition 4.11 (monodromy). Correct.**
- Vanishing orders (0,0,1), (0,0,3), (2,3,6), (1,1,2) with Euler numbers 1 + 3 + 6 + 2 = 12.
- In Lemma 4.8 the Borel case is excluded because the product relation forces eigenvalue −1 for g₋₂₇, and x² − x + 1 at −1 is 3.
- Sym⁵ is irreducible and faithful for ℓ ≥ 7; Sah's lemma applies with −1.
- Theorem 4.10: the translation subgroup is SL₂-stable, and a complement would make b_ℓ a coboundary.
- Proposition 4.11 uses exactly companion Corollary C.2 and Lemma 2.1.

**Lemma 4.12 (local orders). Correct; every order checked.**
- u₀, u_∞: u^ℓ = ((g−1)^{ℓ−1}v, 1) = 1 because Sym⁵g is a single Jordan block of size 6 ≤ ℓ − 1, and u ≠ 1. Order ℓ.
- u₋₂₇: the eigenvalues of Sym⁵g are ζ^{±1}, ζ^{±3}, ζ^{±5} with ζ of order 6, none equal to 1, so u is conjugate to (0, g). Order exactly 6.
- u₅ = (v, −1). Order exactly 2.
- μ_Y = −2 + 2(1 − 1/ℓ) + 5/6 + 1/2 = 4/3 − 2/ℓ. At ℓ = 7 the genus is 1 + 7⁷·48·11/21 = 20706225, matching `checks.json`.

**Lemma 5.1, Lemma 5.2, Proposition 5.4, Theorem 5.5 (integral class, comparison). Correct.**
- The ℓ-torsion of H¹(𝕄) is a quotient of H⁰(𝕄/ℓ) = 0.
- P built from [2]_i^* and permutations has the same H⁵ as Π_B and commutes with Artin comparison by naturality.
- The Gysin comparison through traces and Poincaré duality is sound. dim X = 6 and dim 𝒮 = 3, so both traces are in top degree; h_i is proper, so h_i^* preserves compact supports; the pairing H⁶ × H⁶_c is perfect over the self-injective ring Z/ℓⁿ in both theories; 𝒮_C and X_C are connected. The unit u = u_X/u_𝒮 need not be identified, which is a good economy.
- The Bockstein injection H¹(𝕋)/ℓ ↪ H¹(𝕋/ℓ) finishes Theorem 5.5.
- Imprecision: the Betti Gysin class is "defined" at the start of Section 5 by its pairing with H⁶_c, which determines an integral class only modulo torsion (Minor 9).

**Lemma 6.1 (X₀(9) parametrization). Correct.**
- I verified by hand all five identities of (1), J₃(x) = J₁(y), the Fricke identity J₁(729/x) = J₃(x), and the resultant bookkeeping in (2) (∏h_i = w).
- (3) uses companion Lemma 3.4 within its hypotheses.
- (4): degree 12; the fibre is equivariantly the set of cyclic subgroups of order 9.

**Lemmas 6.2, 6.3 (sheets, S₄). Correct.**
- That the norm of D is a square also follows by hand from the companion's product formula ∏δ(y) ≡ 5J(J − J₁(5)) modulo squares: the norm is (5J(J − J₁(5)))⁴ δ(y)² up to squares.
- The action k ↦ (d/a)k + (c/3)/a, the trace divisibility, and the characterization of 4-cycles are right.

**Theorem 6.4 (Frobenius conditions). Correct.** I checked each of the five certificate conditions against the companion's definitions:
- (1) from the sign of the S₃-action;
- (3) from Lemma 6.3(1) and companion Lemma 3.5, which is where ℓ ≡ 3 mod 4 enters;
- (4) from companion Lemmas 6.1 and 6.2;
- (5): ū = x(h̄₀) lies in 𝒯_p, f(ū) = w̄, injectivity of f identifies the predecessor, and Proposition 3.9 applies with p ≥ 7 since p ∉ {2, 3, 5}.

**Theorem 6.5, Corollary 6.6 (Galois-image criterion). Correct.**
- Steps 1–4 hold. In the residual case D₀ = 1, ℓ − 1 is 6-smooth and ≡ 2 mod 4, which forces ℓ ≡ 1 mod 3, and diag(ζ, ζ⁻¹) works with i = 1.
- The ℓ = 17 example is right: α⁵ = 1 or α³ = 1 forces α = 1 in F₁₇^×.
- In Corollary 6.6, index ≤ 4 in the simple group PSL₂(F_ℓ) of order ≥ 168 forces everything, and the density-zero removals are valid.

**Lemmas 7.1–7.3, Propositions 7.4, 7.5 (Γ, local classes, complex conjugation). Correct.**
- H¹ = ker N/(1 − x) vanishes: odd order for ST and T, freeness over F₂[C₂] for S and diag(1, −1).
- The centralizer of diag(1, −1) in PGL₂(Z/9) has order 12, giving 54·16 = 864.
- Consistency check: Riemann–Hurwitz for Y → P¹_j gives 44 + 8 = 52 = 2·24 + 4, so genus 3.
- Unstated step at j_e: see Minor 6.

**Theorem 7.6, Proposition 7.8 (avoiders, level-three set). Correct given the computation.**
- The completeness argument for the pruned descent is valid; both pruning properties pass to subgroups, and the three properties in the theorem are compatible with "maximal avoider with the properties".
- Both searches replayed. The Python checker confirms, for each group from its generators, avoidance, one-element maximality, the Geo and complex-conjugation conditions, index and genus, and that the two descriptions of 𝒞 agree (|𝒞| = 31104).
- The trust base for completeness is GAP alone (Major comment 3).
- Proposition 7.8 is correctly assembled; the 𝒞-element lies in the stabilizer of its line.

**Theorem 8.1, Corollary 8.2, Remark 8.3 (gonality). Correct.**
- N ∩ V ∈ {0, V}; C_G(V) = V.
- Poonen's Corollary 2.3 gives g(F) ≤ (m/e − 1)² because all translates have the same degree m on Ỹ.
- Genus 0 and 1 are excluded by the rank hypothesis.
- The two cases e = 1 and e ≥ 2 give the two terms; strictness is fine.

**Lemma 8.4 (signature bound μ(G_ℓ) ≥ 2/15). Correct as a lower bound.**
- I redid the enumeration: h ≥ 1 or s ≥ 5 gives μ ≥ 1/2.
- For s = 4, two involutions would map to the central −1 and force the other two images to be mutually inverse, so SL₂ would be abelian. Hence at most one involution and μ ≥ 1/2.
- For s = 3 no involution is possible. The triples with 0 < μ < 2/15 reduce to (3, 3, 4) alone, with μ = 1/12, which is excluded because PSL₂(F_ℓ) would be a quotient of Δ(3, 3, 2) ≅ A₄.
- The next value is (3, 3, 5) with μ = 2/15.
- The bound is not claimed sharp and is not: 5 ∤ |G₇|, so (3, 3, 5) cannot occur at 7 and μ(G₇) ≥ 1/6.

**Corollaries 8.5, 8.6. Correct.** The two terms at ℓ = 7 are 26411/144 > 13² and 16807/180 > 9², and both increase with ℓ. So gonality ≥ 10 > 8, and Ellenberg–Hall–Kowalski Theorem 9 applies for each δ ≤ 4.

**Propositions 9.1, 9.2, Corollary 9.3 (large primes). Correct.**
- I re-derived the general bound and the three specializations: (ℓ − 13)/12; 1 + (ℓ² − 33ℓ − 8)/24, which is ≥ 2 from ℓ = 34; 1 + (ℓ² − 31ℓ − 20)/24, which is ≥ 2 from ℓ = 33; and 497/60 at 37, increasing from 19.
- Exact genera at 23 and 31 confirmed from the closed formulas.
- Exclusion of exceptional images for ℓ ≡ ±1 mod 8: A₄ and A₅ are generated by odd-order elements; elements of order 4 are squares in a cyclic torus of order divisible by 8, so S₄ ⊂ PSL₂, contradicting surjective determinant.

**Theorem 10.1 and Theorem 1.1. Correct, conditional on the companion.** The assembly uses each finite set once and every hypothesis of Corollary 6.6 is supplied.

**Remark 10.2. The stated implication has a gap.**
- j ∈ J₃(W_ℓ) says only that some root w′ of P_j has b_{ℓ,w′} = 0, not that the fixed root w supplied by Proposition 7.8 does.
- The two agree when w′ is Galois-conjugate to w, in particular when P_j is irreducible, but not in general.
- Either define the ℓ-dependent part of the exceptional set with the specific root, or weaken the conclusion to "some root". Open problem 2, which cites this remark, is unaffected.

**Theorem 11.1, Corollary 11.2, Theorem 1.2. Correct.** At 7, elements of order 4 of PGL₂(F₇) lie in the non-split torus of order 8 and are squares; 60 ∤ 336.

## 4. Exposition and organization

- **Abstract.** It states the result, its scope (rational j, both base fields, ineffective exceptional set), the mechanism at a conceptual level, the variant at 7, and the nature of the inputs. It is accurate. It does not say that the result is conditional on the companion preprint beyond "a computer-assisted local certificate from earlier work"; the certificate machinery for general ℓ is also imported, and one clause would fix that. "For large such ℓ" could say "ℓ ≥ 23".
- **Introduction.** The "key idea" subsection is the best part of the paper. The four-stage strategy and the trust-boundary paragraph are clear.
- **Proof map (Section 2).** Useful, and the "where the difficulty lies" paragraph is valuable. It precedes the definitions; the small glossary mostly compensates, but "level-3 Galois data", "certificate set" and "sibling sign" are used before they mean anything. Consider moving it after Section 3.
- **README.** The lede is the abstract's first sentence in bold followed by the remainder of the abstract; the method list and verification table agree with the manuscript and with what the replays do. One imprecision: the README and Table 2 list "a second route" for the genera and the monodromy tuples without saying that this route needs an external library and is skipped by the default replay.
- **Trust section (Section 12).** Candid and well organized. It correctly says the Python checker does not establish completeness.
- **Notation.** Heavily overloaded, which slows a first reading in Sections 6–7:
  - P is the Betti projector, the affine projection in Theorem 6.5, and appears in P_j, P₈, P_η;
  - Q₀ is the conic and a Goursat kernel, alongside Q_J, Q_r, Q;
  - S is a Fano surface, a set of places and a matrix;
  - x is a cohomology class, a point of B, the function x(h) and a group element;
  - μ is θ² + 3θ + 9, a signature invariant and μ_ℓ;
  - K is a field, the complex Rg_*Λ(3) and a subgroup in the proof of Theorem 7.6;
  - D is D_s, D(h), D_i, D_K, D₀.

## 5. Major comments

1. **Conditionality on the companion paper.** Every main result rests on companion Theorem 4.2 in its general-ℓ form, on Lemmas 3.13, 3.14, 6.1, 6.2, Proposition 3.9, and on the computer-assisted Corollary C.2. The companion in turn cites two further papers by the author. I confirmed that the imported statements are quoted faithfully from v0.7.0, but their proofs are outside this report. The editor should handle the two papers together, and the abstract and Theorem 1.1 should say that the results are proved relative to that paper. The sentence in Section 1.2 that the nonvanishing at 23 "is the only input … that depends on a computation over a finite field" is true but understates the dependence.

2. **Say which results need the new gonality theorem.** Theorem 1.1 only needs one large eligible ℓ. For ℓ ≫ 0 the finiteness of W_ℓ appears to follow from Cadoret (2.6.2.2), and the finiteness of N_ℓ from the results recorded by Rouse–Sutherland–Zureick-Brown. So Section 8 is indispensable for Theorem 1.2 and for the uniform statement "gonality ≥ 10 at every coefficient prime", not for Theorem 1.1. The paper hints at this for Corollary 8.6 but never says it of the main theorem. Please add a short paragraph, in the proof map or after Corollary 8.6, verifying Cadoret's hypotheses for 𝒜_ℓ or explaining why the self-contained route is preferred. It would also help to place Theorem 8.1 against the gonality results of Cadoret–Tamagawa II and Ellenberg–Hall–Kowalski: the growth ℓ^{3/2} is small against the degree ℓ⁶ of the cover, but explicit and elementary.

3. **Independent completeness check for Theorem 7.6.** Completeness of the list of eight rests on GAP's maximal-subgroup routines. The "second route" is the same routines without pruning, and the Python program checks properties and one-step maximality only. Since Proposition 7.8 and hence both main theorems depend on completeness, a route with a different algorithm or system would materially strengthen the trust base: for example a full subgroup-class enumeration by cyclic extension, or Magma. The group is small enough. Failing that, say plainly in Section 12 that the two searches share their trust base (the text nearly does).

4. **The unnamed coefficient prime.** Because P_η is not computed, Theorem 1.1 and Theorem 10.1 produce certificates "at ℓ" for an ℓ nobody can name. This is disclosed (open problem 1), and I do not regard it as an obstacle to publication, but it is the main weakness of the statement. Two suggestions:
   - State in Theorem 1.1 itself that the coefficient prime is not explicit.
   - Discuss briefly whether the restriction of η to the inertia group at a cusp is computable from the degeneration of the Fano cycles. At t = 0 or ∞ the local group 𝕋/(γ − 1)𝕋 has a free rank-one quotient, so a nonzero primitive image there would bound P_η.

   Even one further verified prime (23 or 31, by the Frobenius computation the companion already performs at 7) would turn Theorem 10.1 into a statement with an explicit ℓ.

## 6. Minor comments

1. **Remark 10.2** (`cofinite.tex`): the gap described in Section 3; fix the definition or the conclusion.
2. **Lemma 4.5 and Lemma 5.1**: the map f in R¹f_*Λ is never defined (it is the structure map R → B). In the proof of Lemma 4.5, x denotes both a point of B and the class Σa_i h_{i*}(1).
3. **Lemma 8.4, proof**: the sentence beginning "If h = 0 and two of the c_j are involutions, or s = 3 and one is" is valid only because s ≥ 5 was already dismissed. Split it into the cases s = 4 and s = 3 and write out ab = 1 for s = 4. "Of order at least 60" should read "at least 168".
4. **After Lemma 8.4**: note that 2/15 is a uniform lower bound and not the minimum (at ℓ = 7 no element of order 5 exists), so a reader does not look for a (3, 3, 5) action.
5. **Corollary 8.6, proof**: "distinct w give distinct points" should read "each closed point arises from at most four conjugate w".
6. **Proposition 7.4, proof**: say why the two roots of P₈ over j_e lie over the same line. It follows from Lemma 7.1 (the kernel lies in M_sib), and `sheets.txt` shows it directly: the norm of P₈ to Q(w) is a constant times a square.
7. **Proposition 7.5**: state the setting (a real non-branch value j and a decomposition group there). "The image in Γ of complex conjugation" has no referent as written.
8. **Theorem 7.6**: say that the Galois closure of Y over Q(j) has constant field Q(ζ₃), so "a curve over Q" is not geometrically connected, and X_H is geometrically connected exactly when H·Geo = Γ. Fix one convention for dihedral groups (D₈ and D₁₂ are of orders 8 and 12 here).
9. **Section 5, opening**: define the Betti Gysin class by Poincaré duality with Borel–Moore homology (pushforward of the fundamental class), then note the pairing characterization modulo ℓⁿ. As written the definition determines the integral class only modulo torsion. In Proposition 5.4(2), recall dim X = 6 and dim 𝒮 = 3.
10. **Proposition 9.2**: the argument that exceptional images do not occur for ℓ ≡ ±1 mod 8 sits after the proof ("see below"); move it inside. Section 9 uses X_sp⁺ and Sections 1 and 11 use X_s⁺; unify.
11. **Proposition 9.1**: "its image in PGL₂ is A₄, S₄ or A₅" should read "is isomorphic to".
12. **Theorem 6.4, proof**: the set S lists places over 2, 3, 5, ℓ, while the registry entry `density-certificate` says "2, 3, 5, 7 and ℓ". The text is right (p ≥ 7 follows); align the registry.
13. **Theorem 6.5**: the statement relies on (b)–(d) through G_r; say "with (b)–(d)". Rename P, Q₀, Q to avoid the clashes listed in Section 4.
14. **Theorem 8.1**: stated for k = C; it holds over any algebraically closed field of characteristic zero, and Corollary 8.5 could say so.
15. **Lemma 4.3, last sentence**: the residue field of v′ is F_p(s̄), so "unchanged by extension" is vacuous; delete or rephrase.
16. **Abstract and Theorem 1.2**: "three modular curves of level 7" is fine; "for large such ℓ" could be "ℓ ≥ 23".
17. **Table 2, README and verification README**: mark the Rust second routes for the genera and tuples as optional and not replayable from the package alone. With that, the genera have one replayable route plus agreement with the closed formulas, and the tuples have one route plus the hand proof.
18. **Related work**: one or two sentences on earlier arithmetic infinite-rank results would make the paper independent of the companion's survey. Griffiths, Clemens and Nori are cited only through that survey; please confirm the attributions at source.
19. **Open problem 2**: also mention the modular curves X_M of Corollary 9.3 among the curves whose rational points make up the exceptional set.
20. **Proof map**: the row "Non-surjective images" reads "genus ≥ 2 for ℓ ≡ 3 (4), ℓ ≥ 23". The genus statement holds for ℓ ∈ {23, 31} and all ℓ ≥ 37 regardless of the congruence; the congruence is needed elsewhere.

## 7. Recommendation

**Accept after minor revision, contingent on the companion paper being refereed and accepted.**

Reasons:
- I checked the mathematics that carries the results line by line and found it correct. This covers the gonality theorem and signature lemma, every local order, the bounded-degree corollaries, the large-prime finiteness with exact genera at 23 and 31, the family construction, the Betti/étale Gysin comparison, the X₀(9) lemma, the level-3 classification as far as a reader and two replays can check it, the Galois-image criterion, the change of coefficient prime, the theorem at 7, and the final assembly.
- The only incorrect inference is in a remark (Remark 10.2) and affects no theorem.
- All documented replays, including the 14-minute unpruned search and the byte-identical PDF build, pass. Imported statements agree with the companion at v0.7.0, and the non-author citations I could open say what the paper says they say.
- The requested revisions are expository: the conditionality statement, the role of the gonality theorem relative to Cadoret's result, the completeness trust base, the unnamed ℓ, and the small repairs above.
- The significance is real within its area, and several of the tools are reusable. The limits (one motive, rational j, a triply ineffective exceptional set, an unnamed coefficient prime, dependence on a computer-assisted preprint) are disclosed, and determine the appropriate venue more than the decision.
