<!-- C1384 cold read 1: fresh Fable sub-agent, 2026-12-07; paper at ce2a8b5fd; verbatim -->
# Referee report

**Manuscript:** T. Rudd, *Infinite-Dimensional Symmetric-Fifth Griffiths Groups for All but Finitely Many Rational j-Invariants* (December 2026), with its README, claim ledger and verification package.
**Companion:** *…for Almost All Elliptic Curves over Q*, public repository at tag v0.7.0.

## 0. What I read and ran

**Read.** The main file and all eleven `\input` files, the compiled PDF (29 pages), README.md, claim-ledger.md, verification/README.md, the registries, and the programs `sheets.gp`, `jline-pruned.g`, `pencil.py` with their outputs. From the companion at v0.7.0 (HEAD is exactly that tag, tree clean): the PDF text of Sections 2–4, 6, Appendix B, the head of Appendix C, and the related-work section.

**Imported statements checked against the companion's text at v0.7.0.** Every numbered citation in the manuscript exists there and says what is claimed:

- Equations (1), (2), (4), (5), (6), (17).
- Sections 2.2 (admissibility, the cycles `X_t`), 3.2 (condition (T), paths, predecessor, siblings), 3.3 (`δ`, `J_1(5)`), B.2.
- Definition 2.6, Lemma 2.1, Proposition 2.7.
- Lemmas 3.4, 3.6, 3.13, 3.14, Proposition 3.9, Setup 3.10.
- Definition 4.1, Theorem 4.2.
- Lemmas 6.1, 6.4, Proposition 6.5.
- Lemma B.8, Corollary C.2.
- The scope sentence that Sections 3–4, Lemma B.8 and Lemmas 6.1–6.2 hold for every `ℓ ∤ 30`.

Discrepancies are minor and listed in Section 6 (m2, m3, m9).

**Replays run** (nothing written to either tree; `git status` empty afterwards):

- Manuscript `verification/replay.sh` in the pinned shell: exit 0, 2m15s, all thirteen outputs byte-identical. The two optional Rust routes were not replayed (`ERGODIS_RLIB` unset).
- `check-claims.py`: pass. `check-manuscript.py`: a clean build equals the tracked PDF (SHA-256 `c992f3dc…35b5`).
- The unpruned subgroup search `jline-full.g`: 11m15s, byte-identical to the tracked output (nine maximal avoiders, the eight of Theorem 7.6 plus the one of Remark 7.7).
- Companion `verification/replay.sh` (default scope): pass, 50s. The `--detector` scope was not run.

**Literature cache.** I checked the pinpoints in Ellenberg–Hall–Kowalski (Theorem 9), Colliot-Thélène–Skorobogatov (§1.1), Cadoret (Fact 2.5.2, Theorem 2.6), Dvornicich–Zannier (§2) and Rebolledo–Wuthrich (§3). Serre 1972 and Herfurtner are cached only as poor OCR, so I could not confirm those pinpoints. Frey, Stichtenoth, Sutherland–Zywina, Hain–Matsumoto and Kerr–Tayou are not cached and were not checked.

**My own test of the `X_0(9)` description** (script at `/tmp/claude-1000/s/870373334841/scratchpad/cr5/scripts/x09check.py`): see item 3.5.

## 1. Summary and contribution

The companion proves that `Π Griff^3(E^5)_Q` is infinite-dimensional over `Q̄` and `C` for a density-one set of rational `j`, by exhibiting one local "certificate" and spreading it by Chebotarev. This paper upgrades density one to cofinite (Theorem 1.1), with a variant at coefficient prime 7 whose boundary is three genus-zero modular curves of level 7 (Theorem 1.2).

The new ideas are:

1. **A mod-ℓ Abel–Jacobi torsor.** The classes `b_{ℓ,t}` of the Fano-surface cycles `X_t` are fibres of one class `c_ℓ ∈ H^1(U, A_ℓ)` on `U = P^1 ∖ {0, ∞, 5, −27}` (Theorem 4.4), with affine monodromy `A_ℓ ⋊ SL_2(F_ℓ)` once `c_ℓ ≠ 0` (Theorem 4.8).
2. **An integral Betti class `η`** whose reductions are the `c_ℓ` (Section 5). One Frobenius computation at 23 with coefficients mod 7 gives `c_7 ≠ 0`, hence `η` has infinite order, hence `c_ℓ ≠ 0` for almost all ℓ. A local arithmetic computation is thereby turned into a topological nonvanishing statement and then transported to other coefficient primes.
3. **A Galois-image criterion** (Theorem 6.4). Goursat's lemma plus generation by elements of order ℓ decouples the level-ℓ affine condition from the `{2,3}`-conditions.
4. **A computer-assisted classification** of subgroups of a group of order 165888 avoiding the certificate set (Theorem 7.6): eight curves of genus at least 99.
5. **A gonality bound from affine monodromy** (Theorem 8.1), used with Faltings–Frey.
6. **Genus bounds** for maximal non-surjective mod-ℓ images, `ℓ ≥ 37` (Section 9).

## 2. Significance and scope, with literature positioning

**Significance.** A cofinite statement for an explicit Griffiths-group summand over all rational `j` is a strong result. Items 1–3 are of independent interest: treating vanishing of a mod-ℓ Abel–Jacobi class as a rational point on a torsor curve is a clean way to make Cadoret-type specialization results explicit, and the `ℓ = 7 →` almost-all-ℓ transfer through `η` is elegant.

**Scope limits, stated fairly by the paper.**

- Only the `Sym^5` summand on `E^5`, only rational `j`, CM values excluded.
- Doubly ineffective: Faltings, and the unknown finite set `P_η`.
- The construction is tied to one family (`A_5`-invariant cubic threefolds over `X_0(3)`).
- The result is conditional on the companion preprint (major comment 1).

**Positioning: what is adequate.** The related-work paragraph characterizes Cadoret–Tamagawa, Ellenberg–Hall–Kowalski, Cadoret and Dvornicich–Zannier accurately as far as I could check. Cadoret's Theorem 2.6, part (2.6.2.2), is the mod-ℓ, `ℓ ≫ 0`, bounded-degree finiteness statement of which Corollary 8.4 is an explicit instance, and the paper says so in substance. The ledger correctly records that the fixed-point reading of `H^1_loc` is the author's reformulation.

**Positioning: what is missing.**

- **Griffiths groups.** This paper has no Griffiths-group literature of its own and defers everything to the companion, whose related-work section is thorough (Griffiths, Clemens, Voisin, Nori, Bardelli, Fakhruddin, Ceresa, Bloch, Buhler–Schoen–Top, Schoen, Shnidman–Sweeting, Beilinson–Bloch). A journal reader needs at least a paragraph here. Shnidman–Sweeting in particular (isogeny towers separated by twist characters, a "100%" statement) is the direct precedent for the amplification step and is not in this bibliography.
- **Normal functions.** `η` is the cohomological (topological) invariant of the normal function of the family `{X_t}`, and its restrictions at the cusps are singularity classes in the sense of Green–Griffiths and Brosnan–Pearlstein. Open problem 1 ("a primitive local invariant of `η` at a cusp") is a question about those singularities. Citing only Hain–Matsumoto and Kerr–Tayou undersells this.
- **Images of Galois.** Section 9 reproves by Riemann–Hurwitz and Faltings a finiteness that the literature gives in sharper form (from memory, to be confirmed by the author): Mazur for Borel images, Bilu–Parent–Rebolledo (with Balakrishnan et al. at 13) for split Cartan normalizers, Serre for exceptional images beyond 13. For `ℓ ≥ 37` the set `N_ℓ` then lies in `j(X_ns^+(ℓ)(Q))` plus two values at 37. Serre's uniformity question, Zywina's work on possible mod-ℓ images, and Rouse–Sutherland–Zureick-Brown should be cited. Sutherland–Zywina is cited only for the moduli interpretation, and the ledger says only its abstract was read.
- **Level 3 and Rouse–Sutherland–Zureick-Brown.** Their 3-adic classification is, as I recall, complete at level 9. Several rows of Theorem 7.6 have a small image on the twelve `C_9` (`D_8`, `D_{12}`, `C_6`, `S_3`: index at least 54 in `PGL_2(Z/9)`). If no non-CM curve over `Q` has such a mod-9 image, those rows have no rational points for an effective reason. I have not verified this, but the author should examine it: it may shrink the ineffective part of `Σ^{(3)}`.
- **The gonality technique.** Bounding gonality by translating a low-degree function under a group, applying Castelnuovo–Severi, and comparing with a bound on automorphisms is, to my recollection, the method of Poonen (*Gonality of modular curves in characteristic p*, 2007), also used by Cadoret–Tamagawa. Theorem 8.1 should be positioned against these.

## 3. Correctness

I found no error that invalidates a main result. Verdicts follow, with gaps located.

**3.1 Lemma 3.1 (admissibility).** Correct. I re-derived `μ = 9(t+3)/(s−1)^2` and the formula for `α`, and checked that the four factors of the Singular discriminant correspond to `s = ∞`, `t = 0`, `t = 5`, `t = −27`. Two small gaps: m6 (concurrent lines) and m7 (the single-chart elimination).

**3.2 Mod-ℓ torsor: Proposition 4.1, Lemmas 4.2–4.3, Theorem 4.4.** Correct as far as I can verify.

- The use of the Leray filtration with a non-idempotent operator on the complex is sound. An endomorphism of `K` in the derived category acts on the truncation tower, so on the filtration and on `E_2` through `H^a(B, H^b(·))`. No differential enters `E_r^{1,5}`. The second application of `e_5` in (4.1) makes the definition independent of idempotency.
- The "Fields" step uses Lemma 4.2 for absolute étale cohomology with `Z/ℓ` coefficients over a non-closed field, which the lemma's statement does not literally cover (m4).
- Proposition 4.1(3) rests on the assertion that the proof of the companion's Lemma 3.13 "uses only these units" and so runs over the coordinate ring of `W''`. I read that proof and agree, but this is the step the introduction singles out as where the real work lies, and it is carried by a citation to a proof, not to a statement.
- The fibre identification in Theorem 4.4 (the trace built into `S ×_W W_{t_0}`) is correct.

**3.3 Monodromy and local classes: Lemmas 4.5–4.7, Theorem 4.8, Propositions 4.9–4.10.** Correct.

- Kodaira types: vanishing orders `(0,0,1)`, `(0,0,3)`, `(2,3,6)`, `(1,1,2)`; Euler sum 12.
- The Borel exclusion via the eigenvalue `−1` of `g_{−27}`, Sah's lemma, and the complement argument are fine.
- Proposition 4.9 follows from Corollary C.2 and Lemma 2.1 of the companion as stated.
- Proposition 4.10 I recomputed by hand: eigenvalues `5, 6, 3, 5, 6, 3` at `t = −27`; `g^2` has eigenvalue 1 twice; `g^3 = −1`; 49 short points.

**3.4 Integral class and change of prime: Lemmas 5.1–5.2, Proposition 5.4, Theorem 5.5.** The argument is correct.

- The rewriting of the projector as a polynomial in `[2]_i^*` is right (`p_i(1) = p_i(4) = 0`, `p_i(2) = 1`, only 2 inverted).
- `x ∈ F^1` because `[−1]^{×5}` is trivial on `H^6` of a fibre.
- The torsion-freeness argument via `γ_5 = −1` is correct, and it is exactly what upgrades a rational compatibility to an integral one.
- The gap is in sourcing, not logic: Proposition 5.4(2) cites Colliot-Thélène–Skorobogatov §1.1 for the Betti/ℓ-adic compatibility of cycle classes. That passage (arXiv v2, which I read) proves nothing of the kind. It says "on peut montrer", points to a sketch on p. 21 of Deligne's *Hodge cycles on abelian varieties*, and mentions an unpublished argument of Riou. The ledger admits the primary source was not read. See major comment 4.

**3.5 Frobenius conditions and the `X_0(9)` description: Lemmas 6.1–6.2, Theorem 6.3.** Correct, with an under-argued opening.

Tested against the companion's coordinates as requested:

- **Identity.** `x + 27 = (h+9)^3/q`, `x + 3 = (h+3)(h^2+27)/q`, `y + 27 = (h+3)^3`, `y + 243 = (h+9)(h^2+27)`. Hence `J_3(x) = J_1(y) = (h+3)^3(h+9)^3(h^2+27)^3/(h^3 q^3)`.
- **Orientation.** In the companion a step `u → w` has `J_1(w) = J_3(u)` and `w` a root of `g_u`. So `x(h) = u` (predecessor) and `y(h) = w` is the right way round. The three `C_9 ⊃ ker φ_w` of `R_w` correspond, via Lemma 3.4 applied to `E_w`, to the roots `X ≠ w` of `Q_{J_1(w)}`, and `X = 729/x(h_i)`.
- **Backtracking.** `x(h) y(h) = h^4`, so the Fricke component `uw = 729` is met only at `h^2 = ±27`. There `J_1(y) = 0` (at `h^2 = −27`: `w = −243`, `u = −3`) or `J_1(y) = 1728` (at `h^2 = 27`). So under hypothesis (b) the three `x(h_i)` are distinct non-backtracking roots, and Galois-equivariance follows because `x` is defined over `Q` and injective on the fibre.
- **Brute force.** For every prime `p ≡ 2 (mod 3)`, `11 ≤ p ≤ 71`, and every `w̄ ∈ F_p` with trace satisfying (T), I computed `T_p`, `f`, the predecessor and the siblings from the companion's definitions and counted points of `R_s` over `F_{p^2}`. In all 256 cases (8 more skipped for `J_1(w̄) ∈ {0, 1728, J_1(5)}`): `y(h) = w̄` has exactly one root `h_0` in `F_p`; `x(h_0)` is the companion's predecessor; and `(D(h_0)/p) = −1` exactly when condition (5) holds. Zero mismatches.

So the description is right. The text asserts it in one sentence ("The maps x and y are the two forgetful maps…") with no proof (major comment 3).

Lemma 6.2 is correct: the action `k ↦ (d/a)k + (c/3)/a`, sign equal to `det mod 3`, the `S_4 = V_4 ⋊ S_3` structure from the square norm, and the 4-cycle criterion.

In Theorem 6.3 I traced each certificate condition to the companion (Lemma 3.6 for the two rational roots, the injectivity of `f` for the predecessor, Proposition 3.9 for `ς = (D(h̄_0)/p)`). Two repairs are needed, both trivial:

- "Degree one" must mean `K_v = Q_p`, and `S` must contain the places of `K` ramified over `Q` (m3).
- Cofiniteness of good residues is justified "by the proof of [Lemma 6.4]", which there concerns the single parameter `−729/11`. It should be a stated lemma (m8).

**3.6 Galois-image criterion: Theorem 6.4, Corollary 6.5.** Correct. I checked all four steps, including the determinant bookkeeping, the choice `diag(1, d')` (`i = 2`), and the residual case `D_0 = 1` forcing `ℓ ≡ 1 (mod 3)` with `diag(ζ, ζ^{-1})` (`i = 1`). In Corollary 6.5, the index-at-most-4 argument, twist-invariance of containing `SL_2`, and density zero for `a_v = 0` are fine.

**3.7 Level 3: Lemmas 7.1–7.3, Propositions 7.4–7.5, Theorem 7.6, Proposition 7.8.** The hand arguments are correct: orientation labelling, even order of `D` over `j ∈ {0, 1728, ∞}`, `H^1 = ker N/(1−x)M`, freeness for `S` and `diag(1, −1)`, transitivity on sibling pairs, class size `54 · 16 = 864`. Theorem 7.6 is computer-assisted:

- I replayed both searches (pruned 1192 classes, 8 maximal; unpruned 2766 classes, 9 maximal). The completeness argument in the text is valid.
- The program's membership test for `C` ("`g^2` swaps the sheets over a moved `C_9`") differs in form from the text's ("exchanges the two sheets over the fixed `C_9`"). They agree because elements of `Γ` flip an even number of sheet pairs over a fixed line. The text should say this.
- I verified the first table row by hand. For the complement of order 648 acting on `M_sib`, the contributions are 120 (`S`), 168 (`ST`), 224 (`T`), `4 · 128` (flips), giving `2g − 2 = 512`, `g = 257`.
- I did not independently verify the other seven genera or the count of eight; both searches are GAP programs sharing the model and the test (major comment 5).

Proposition 7.8 follows.

**3.8 Gonality: Theorem 8.1, Proposition 8.2, Corollaries 8.3–8.4.** Correct: the normal-subgroup dichotomy, the Castelnuovo–Severi induction, the exclusion of genus 0 and 1, the signature analysis, the triangle exclusions, and the arithmetic (`2476099/30240 > 81`, `16807/576 > 25`). The rational point over `t = 5` needed for Frey's form is correctly supplied. However, the bound is far weaker than what the same proof gives here, and that changes the structure of the paper (major comment 2).

**3.9 Large primes: Propositions 9.1–9.2, Corollary 9.3.** Correct. I rechecked the fixed-coset bounds and the three inequalities (`(ℓ−13)/12`, `1 + (ℓ^2 − 33ℓ − 8)/24`, `1 + (ℓ^2 − 31ℓ − 20)/24`, and `497/60` at 37).

**3.10 Theorem 10.1 and Theorem 1.1.** The assembly is correct given the above. Each hypothesis of Corollary 6.5 is supplied by the named result, and Theorem 4.2 of the companion gives the conclusion for every `E'` with that `j`.

**3.11 The prime 7: Lemmas 11.1–11.5, Theorem 11.4, Theorem 11.6, Corollary 11.7, Theorem 1.2.** Correct as far as checked.

- The classification of subgroups of `S_4` containing a transposition, (M1)–(M3), the 7-part count in Lemma 11.3, and the cycle-count inequality are fine. I recomputed `22362/117649`.
- The genera on the `w`-line are right (`−8 + 2 + 2 + 8 = 4` and `−12 + 8 + 8 = 4`, so genus 3 twice).
- The three-case proof of Theorem 11.6 and the determinant argument in Corollary 11.7 are fine.
- By major comment 2, most of this section is unnecessary.

## 4. Exposition and organization

**Abstract.** It states the results, the scope (ineffective, CM excluded) and the mechanism in conceptual terms without proof detail. That is the right design. Three corrections:

- "form a torsor … with the full affine group as monodromy" is unconditional as written, but is proved only when `c_ℓ ≠ 0`, that is, for `ℓ = 7` and all but finitely many unspecified ℓ.
- "only finitely many fibres of degree at most four vanish" needs "for such ℓ".
- The second source of ineffectivity (`P_η`) deserves a clause, since the introduction makes a point of it.

**README lede.** Identical to the abstract, so the same corrections apply. The Method list and verification table are accurate. The commands behave as documented: `make check` is about 2.5 minutes, and I measured the unpruned search at 11 minutes against the stated 15.

**Proof map (Section 2).** Useful and accurate for Theorem 1.1: each row names the obstruction, the mechanism and the carrying statement, and "where the difficulty lies" is well judged. It has no rows for Theorem 1.2 (sections curve, `w`-line), which is handled in one closing sentence. It uses `c_ℓ`, `b_ℓ`, `T_ℓ` one section before they are defined, though the mini-glossary mitigates this.

**Organization.** The linear order is sensible. Three issues:

- Section 6 opens with the `X_0(9)` material stated as facts. This is the thinnest part of the exposition relative to its weight.
- Notation is badly overloaded:
  - `Π` is the projector and, in Section 11, a monodromy group.
  - `P` is the pullback projector, the affine projection in Theorem 6.4, and appears in `P_8`, `P_J`, `P_η`.
  - `W` is the marking curve, a kernel subgroup, and appears in `W_ℓ`.
  - `D` is `D(h)`, the curve `D_s`, a degree, and appears in `D_K`, `D_0`.
  - `Q_0` is a conic and a Goursat kernel.
  - `S` is the Fano surface, a set of places, and a matrix.
  - `B` is a base, a cycle, a branch set, and a Weierstrass coefficient.
  - `Y` is a cycle, the sheet curve, and the curve of Theorem 8.1.
- The claim ledger records that several cited sources were not read at the pinpoint, while the AI disclosure states that the author "checked the … cited sources". These should be reconciled (major comment 4).

## 5. Major comments

**1. Dependence on the companion.** Theorems 1.1 and 1.2 are theorems only if the companion's Theorem 4.2 (for general ℓ) and Corollary C.2 (computer-assisted) are. Proposition 4.1(3) and Theorem 6.3 additionally rely on proofs in the companion, not on its statements. The companion is a version-pinned preprint by the same author, itself building on earlier work. The version pin and numbered citations are exemplary, but a journal cannot accept this paper ahead of the companion. Please also promote the two "by the proof of" uses to statements: the edge-map recipe over a base where the listed scalars are units, and cofiniteness of good residues for an arbitrary admissible parameter of a number field. Prove them here, or state them in the companion.

**2. The gonality bound should use the known branch data; Section 11 then collapses.** In the case `N = 1` of Theorem 8.1, `F = k(Ỹ)`, so `C_F` is the Galois closure and `C_F/G` is the base `P^1`. The signature is therefore not unknown: it is the branch datum of the given cover. For the torsor it is `(0; ℓ, ℓ, 6, 2)` for every `ℓ ≥ 7`:

- `u_0`, `u_∞` have order ℓ, since `(g−1)^{ℓ−1} = 0`.
- `u_{−27}` has order 6, since the eigenvalues `ζ_6^{5−2i}` are never 1.
- `u_5` has order 2.

So `g(Ỹ) − 1 = |G|(2/3 − 1/ℓ)` exactly. Together with `g(Ỹ) ≤ (d|H| − 1)^2` this gives `d ≥ ℓ^6` or

`d^2 > ℓ^4(2ℓ − 3) / (3(ℓ^2 − 1))`.

At `ℓ = 7` the right side is `26411/144 ≈ 183.4`, so the gonality of the torsor curve is at least 14, not 6. (Check: `g(Ỹ) = 1 + 117649 · 176 = 20706225`, while `(13 · 336 − 1)^2 = 19070689`.)

If this is right, and I ask the author to check it, then:

- Corollary 8.4 holds with `δ = 4` (indeed `δ = 6`) at `ℓ = 7` and at every coefficient prime with `b_ℓ ≠ 0`.
- Theorem 11.6 follows exactly as Theorem 10.1 does, with `Σ_7 = Σ^{(3)} ∪ (J_3(W_7) ∩ Q)`.
- The curve of sections, Lemmas 11.2–11.3, Theorem 11.4, Lemma 11.5 and the three-case analysis become unnecessary, and so does Proposition 8.2.
- The threshold `ℓ ≥ 19` disappears.
- The sentences "At ℓ = 7 the gonality bound reaches only quadratic parameters" (Sections 2, 8, 11) describe a lossy constant, not the method.

I recommend restating Theorem 8.1 in terms of the branch datum `μ = −2 + Σ(1 − 1/e_i)` of `Y → P^1` (conclusion: `d ≥ |V|` or `(d|H|)^2 > 1 + |G|μ/2`), keeping the Hurwitz form as a corollary for unknown branching, and shortening Section 11 to Corollary 11.7. If the author prefers to keep the sections-curve argument for its own interest, it should be presented as an alternative.

**3. The `X_0(9)` parametrization needs a proof in the text.** The `S_4` structure, condition (i), the group `Γ` and the whole of Section 7 rest on the first paragraph of Section 6. It is correct (item 3.5), but it is asserted. Please add:

- the factorizations giving `J_3(x) = J_1(y)`;
- the observation that `xy = h^4`, so the residual `(3,3)` component meets the Fricke graph only over `J ∈ {0, 1728}`;
- the deduction from the companion's Lemma 3.4, applied to `E_w`, that for `J_1(w) ∉ {0, 1728}` the map `h_i ↦ 729/x(h_i)` is a Galois-equivariant bijection from the roots of `y(h) = w` to the order-3 subgroups of `E_w` other than `ker φ̂_w`;
- the consequence that `h ↦ J_3(y(h))` is `X_0(9) → X(1)` as a cover, which is what licenses the `PGL_2(Z/9)` monodromy and the local generators `S`, `ST`, `T`.

**4. Sourcing of imported results.**

- (a) The Betti/ℓ-adic cycle-class compatibility must be cited to a source that proves it (Deligne's notes as far as they go, or a reference with a full argument), or avoided. The class in question is a combination of Gysin images of 1 under proper maps of smooth varieties, so compatibility of Artin's comparison with trace maps would suffice. The remark after Proposition 5.4 (a unit discrepancy would be harmless) is true but does not replace a reference.
- (b) The ledger records Frey's Proposition 2 as read only through reviews, Stichtenoth's theorem number as confirmed only secondarily, and Sutherland–Zywina as abstract only with the pinpoint open. These need to be closed, or the disclosure sentence weakened.
- (c) The bounded-degree step rests on Faltings' theorem on subvarieties of abelian varieties (1991), not on the 1983 paper, which is the only Faltings item in the bibliography.

**5. The subgroup classification.** Theorem 7.6 is the only place where the main theorem depends on a search and not on a check. Both routes are GAP programs sharing the permutation model, the membership test and the genus routine, so the second route tests the pruning and not the model. I ask for:

- generators of the eight groups (and the ninth) in the package, so that "avoids `C`", "maximal" and the genus can be checked group by group in any system;
- the explicit statement that the program's test for `C` is equivalent to the text's definition;
- if possible, an independent implementation, or a structural explanation of the table (the orbit types `[4]`, `[2,2]`, `[1,2,1]`, `[1,3]` and the role of the mod-3 image, visible in Remark 7.7, suggest one exists).

The cross-check against the companion's certificates at 23 and 47 in `sheets.gp` is a good test of the model, and my brute-force test in item 3.5 supports it at the level of one line.

**6. Literature.** Add the items of Section 2 above: a Griffiths-group paragraph including Shnidman–Sweeting; the normal-function reading of `η`; Mazur, Bilu–Parent–Rebolledo, Serre, Zywina and Rouse–Sutherland–Zureick-Brown for Section 9 and possibly Section 7; Poonen and Cadoret–Tamagawa for the gonality technique. State explicitly what Corollary 8.4 adds to Cadoret's Theorem 2.6 (explicit small ℓ, one class, no largeness hypothesis on ℓ).

## 6. Minor comments

- **m1.** Introduction, "The key idea": "has gonality of order `√(|V|/(84|H|))`" should read "at least".
- **m2.** Lemma 3.4 (setting.tex): the statement is the companion's Lemma 6.2, which should be cited. The exclusion of `p = 7` is not in the companion and is not needed. There, unramifiedness of `K_b` at `v` is a conclusion, not a hypothesis.
- **m3.** "Degree one" (Lemma 3.4, Theorem 6.3, Corollary 6.5, Theorems 10.1, 11.6): the companion requires `K_v = Q_p`. Define the term so, and add to `S` the places of `K` ramified over `Q`.
- **m4.** Lemma 4.2: state it also for `H^*(X, Z/ℓ^n(*))` of `X` over a non-closed field, which is where the "Fields" step of Lemma 4.3 applies it.
- **m5.** Lemma 4.7, proof: "for `ℓ ≥ 6` values of `c`" is garbled (ℓ values, at least 6). The claim that the kernel consists of scalars needs the remark that a proper normal subgroup of `SL_2(F_ℓ)` is central.
- **m6.** Lemma 3.1, incidence open: "pairwise meeting lines … would be coplanar" omits the concurrent case. Add that lines through a point of a smooth surface lie in its tangent plane.
- **m7.** Lemma 3.1 and Section 12: the elimination is done in the chart `x_0 = 1`. The justification (`A_5` is transitive on the six coordinates) appears only as a comment in `pencil.py`.
- **m8.** Theorem 6.3, proof: "finite by the proof of [Lemma 6.4]" (see major comment 1).
- **m9.** Theorem 6.3, condition (3): this is the companion's Lemma 3.5. Cite it instead of reproving it, or say that it is reproved.
- **m10.** Corollary 6.5: cite Serre directly for the open image and for density zero of `a_v = 0`, not the companion's Setup 3.10.
- **m11.** Theorem 8.1, case `N = 1`: say that `F = k(Ỹ)`.
- **m12.** Corollary 8.4, proof: the sentence "so this point is rational, as the form of the theorem of Frey that we use requires" is awkward. Note that Theorem 9 of Ellenberg–Hall–Kowalski as stated needs no rational point; only Frey's original does.
- **m13.** Section 9: by the paper's own genus table, `ℓ = 23` and `ℓ = 31` already have all three genera at least 2, and no exceptional type occurs since `ℓ ≡ −1 (mod 8)`. The threshold 37 can be lowered to 23 with no new input. This matters for open problem 1, where a small explicit ℓ is what one would compute.
- **m14.** Section 9, paragraph after Proposition 9.2: the run-on sentence "…, where those for `X_0` and `X_sp^+` are quoted from earlier work and show why small ℓ are excluded" needs splitting.
- **m15.** Section 10, closing paragraph: "The thresholds 19 and 37 reflect the constants…" should be revised in the light of major comment 2 and m13.
- **m16.** Section 7.1: "three sheets pairs" should be "three sheet pairs". In the table of Theorem 7.6, two different groups are both described as of order 54; give their structure.
- **m17.** Proposition 7.8, proof: "the rational `j(h)` with `D(h) ∈ {0, ∞}`" should be reworded as "the rational values of `j` at the zeros and poles of `D`".
- **m18.** Section 13: "ineffective in two independent ways" introduces a list of four items.
- **m19.** "Positive density" (Introduction, proof map) against "positive lower density" (Corollary 6.5, Theorems 10.1, 11.6): use one.
- **m20.** `jline-full.txt` has GAP "Unbound global variable" syntax warnings in the tracked reference output. Declare the variables as in the pruned program and regenerate.
- **m21.** Bibliography: the arXiv v2 of Colliot-Thélène–Skorobogatov carries the title "Sur le groupe de Brauer transcendant". Say that "§1.1" refers to that version.
- **m22.** Main file, preamble: the unused macro `\Dens` and its comment ("typeset until its numbering is fixed") are leftovers.
- **m23.** Section 12, table: the pencil computation and the identities in `Q(s)[v]` have no second route. The identities are cheap to recheck in a second system.
- **m24.** Remark 10.2: `N_ℓ` is defined only for `ℓ ≥ 37`, while the remark quantifies over "every prime ℓ as in Theorem 10.1". This is consistent but could be said more plainly.
- **m25.** Section 5: say in one sentence why `P` is introduced alongside `Π_B` (to have an operator built from pullbacks that exists verbatim in Betti cohomology).

## 7. Recommendation

**Major revision.**

No mathematical error was found. I expect Theorems 1.1 and 1.2 to stand, and the torsor, the integral class and the criterion are attractive ideas that I would like to see published. The revision is needed for four reasons:

1. If the improvement in major comment 2 is confirmed, the proof of Theorem 1.2 and roughly a fifth of the paper (most of Section 11, Proposition 8.2, the thresholds, several sentences of the abstract and proof map) must be rewritten, and the gonality theorem restated.
2. The paper's results are conditional on a companion preprint, including on proofs inside it, and cannot be accepted independently of it.
3. One load-bearing import (Betti/ℓ-adic cycle classes) is cited to a source that does not prove it, and the paper's own ledger records other pinpoints as unread, in tension with its disclosure.
4. The `X_0(9)` description and the subgroup classification, on which the level-3 half of the argument rests, need a written proof and a more independent verification respectively.

Items 3 and 4 and the literature additions are each a few days' work; item 1 is a simplification.
The two notifications are only the wait-helper commands exiting; they change nothing. The unpruned search had already finished and matched the tracked output (11m15s, nine maximal avoiders), and that result is in the report above.

The referee report in my previous message is complete and stands as the final deliverable: recommendation major revision, no mathematical error found.
