<!-- C1386 red team: fresh Fable sub-agent, 2026-12-06; cofinite.md at b94e7aca3; verbatim -->
# Red-team report: C1386 `cofinite.md` (change of regulator prime, cofinite theorem)

I found no blocking defect: the argument holds at every step I could check against the material. What it needs before print is repairs of exposition and sourcing, listed below. The largest is that the certificate theorem at `ℓ` exists only as a proof by inspection of a 7-specific manuscript.

## Verdict per claim

| # | Claim                                                                    | Verdict                                                          |
|---|--------------------------------------------------------------------------|------------------------------------------------------------------|
| 1 | Integral Betti–étale comparison; `η` infinite order; `b_ℓ ≠ 0` off `P_η`; `7 ∉ P_η` | correct, modulo one import whose primary source is unread |
| 2 | Affine monodromy `V_ℓ ⋊ SL_2(F_ℓ)` when `b_ℓ ≠ 0`; linear part for `ℓ ≥ 5` | correct                                                          |
| 3 | Certificate theorem and Theorems A, B at `ℓ ≡ 3 mod 4`; table 3.6        | correct with repair (N1, N2: not written as a proof; table incomplete but harmlessly) |
| 4 | Gonality `> 8` at `ℓ ≥ 19`, all parameters of degree `≤ 4`               | correct (N3: one unstated hypothesis in Frey, satisfied)         |
| 5 | Finitely many rational `j` with non-surjective mod-`ℓ` image, `ℓ ≥ 37`   | correct (N4–N6 on sourcing)                                      |
| 6 | Theorem 6.1 and Remark 6.2                                               | correct; Remark 6.2 needs rewording (N7)                         |
| + | Level-3 analysis independent of the regulator prime                      | yes, as restated in Prop. 6.0 (N8)                               |

## Blocking defects

None.

## What I checked, claim by claim

**Claim 1.**
- Lemma 1.2: `H^1(𝕄)[ℓ]` is a quotient of `H^0(𝕄/ℓ) = 0` because `γ_5 = −1`. Leray has two columns, and `R^5g_*Z` is a sum of odd tensor powers of `R^1f_*Z`. The type `I_0^*` at `t = 5` follows from vanishing orders `(2,3,6)` of the model.
- §1.3: `P` and T's `e_5` are idempotents with the same image and the same kernel on every stalk, so they agree. Only the action on `gr^1` is used, so no correspondence action needs comparing.
- Lemma 1.3 and Prop. 1.4 are not circular: 1.4(2) does not use 1.3, the Betti half of 1.3 uses 1.4(2), and 1.4(3) uses both.
- Prop. 1.4(2): the difference of the two classes dies in `H^6(X, Q_ℓ(3))`, so it is torsion in `H^6(X(C), Z) ⊗ Z_ℓ`, which is zero.
- The cited Colliot-Thélène–Skorobogatov passage (cached text, p. 6) says what is claimed: `Q_ℓ` coefficients, smooth projective complex variety, "on peut montrer", a sketch in Deligne p. 21 and Riou's formal proof.
- Theorem 1.5: free module, `η mod 7 = c_{7,geom} ≠ 0`, and `H^1(𝕋)/ℓ ↪ H^1(𝕋/ℓ)`.

**Claim 2.**
- The tuple recorded in C1381 repairs §1.1 multiplies to 1: `g_0 g_∞ g_{−27} g_5 = 1` with `g_0 = [[1,1],[0,1]]`, `g_∞ = [[1,0],[−3,1]]`, `g_{−27} = [[−1,1],[−3,2]]`, `g_5 = −1` (checked by hand).
- `g_0` and `g_∞` have distinct fixed lines, so they generate `SL_2(F_ℓ)` for every `ℓ ≥ 5`. This agrees with the abstract argument of Lemma 2.1, where `x^2 − x + 1` at `−1` equals 3.
- Theorem 2.3 is T Theorem 3.4 word for word.

**Claim 3.** I read `certificates.tex`, `machinery.tex`, `cycles.tex`, the `lem:frobenius-criterion`/`lem:spread`/`prop:chebotarev` part of `applications.tex`, and `lem:fano-W`, `lem:fano-triangle`, `lem:fano-projector`.
- Torsion bound: `K_L[ℓ] = H^0(L, V/T)[ℓ] ⊂ (V/T)[ℓ] ≅ F_ℓ^6`, so dimension `≤ 6`. This is all of `H^1(L,T)[ℓ]`, and `r = 3^n ≥ 9 > 6`.
- Condition (T) is itself prime-free. The prime enters only in deriving the `j = 1728` clause: `a^2 − 4p ≡ (α−β)^2` is a nonzero square, against `−4y^2` for a curve with `j = 1728` and `a ≠ 0` (then `p ≡ 1 mod 4` and Frobenius lies in `Z[i]`). The clause holds for `a` and `−a`.
- Sibling sign: `prop:sibling-sign` is prime-free. `lem:separation` uses `V_7`, which stays valid because Definition 3.1 keeps `p ≠ 7`.
- Return lemma and `prop:specialization` need only `p ≠ ℓ` and `±1/2 ∈ Z_(ℓ)`.
- Local nonvanishing: Lemma 3.2a is correct (inflation is injective, then reduce mod `ℓ`).
- Theorem 3.3, all four steps:
  - `N = A` by Sah.
  - The Goursat quotient is a `{2,3}`-group, so `P_0 ⊇ A ⋊ SL_2`.
  - `D_0` contains the prime-to-6 part of `F_ℓ^×`.
  - Step 4: `diag(1,d')` at `i = 2`, or `diag(ζ_3, ζ_3^{-1})` at `i = 1`; for `ℓ ≡ 3 mod 4`, `ℓ ≡ 2 mod 3` the degenerate case forces `ℓ = 3`.
- `lem:fano-W` is cited twice, both in `appendix-fano.tex` and both in its `Q` case, so that row of the table is right.

**Claim 4.**
- T Lemma 7.7(1) re-read line by line: the dichotomy `N = 1` or `N ⊇ V`, the Castelnuovo–Severi induction `g_i ≤ (N_i − 1)^2`, `g(F) ≥ 2` from rank 6, and Hurwitz.
- With `|H| = ℓ(ℓ^2−1)` this gives `d^2 > ℓ^5/(84(ℓ^2−1))`. At 19 that is `2476099/30240 ≈ 81.9`, so `d ≥ 10`.
- Ellenberg–Hall–Kowalski Theorem 9 (cached) is stated with geometric gonality `> 2d` and degree at most `d`.

**Claim 5.**
- Baran's formulas (cached, p. 10) match the three used.
- `X_0(ℓ)` has genus `≥ (ℓ−13)/12 ≥ 2` from 37 on, so Faltings suffices and Mazur is not needed.
- A Cartan subgroup lies in its normalizer; the split one also lies in a Borel.
- Exceptional case: the degree formula, `|C(x)| ≤ ℓ+1`, `e_∞ = d/ℓ`, the value `497/60` at 37, and monotonicity from 19 are all right.

**Claim 6.** The assembly is sound. `Σ_ℓ` is finite; each of its four pieces is finite by Faltings or by a finite list.

## Non-blocking defects

1. **Theorem 3.2 is a proof by inspection (§3).** It lists replacements in a manuscript that is 7-specific and mid-edit. For a paper, the machinery (`lem:torsion` through `thm:certificate`, `lem:frobenius-criterion`) must be stated for a general coefficient prime `ℓ ∤ 30` in the paper itself. Every step survives, so this is exposition, but "proved" currently means "re-read".
2. **Table 3.6 misses some 7-dependent places, all harmless.**
   - `lem:separation`: its proof compares `V_7(R)` and `V_7(R')`. It works because `p ≠ 7` is kept; any prime other than `p` would do.
   - The proof of `thm:certificate`: "`[−1]` acts on `Sym^5 T_7`" and "`ζ_V` over `Q_7`".
   - `lem:aj`: `Q_7`-adic comparison.
   - `def:good-residue` and the standing hypothesis of §subsec:towers (`p ≠ 7`, kept).
   - Appendix C stays 7-adic and still enters through `c_7 ≠ 0`.
3. **Corollary 4.2: Frey's Proposition 2 is usually stated for a curve with a rational point.** The cached EHK statement omits this. It holds here: `u_5` has a unique fixed point on the fibre, so `T̄_ℓ` has a `Q`-point over `t = 5`. Alternatively extend the base field. Say so in one line.
4. **Prop. 5.2 attributes all three genus formulas to Baran.** Baran's Proposition 13 proves only `X_ns`, `X_ns^+`; the `X_0` and `X_sp^+` formulas are quoted there from Shimura and Chen. Cite the primary sources or give the short coset count (`d = ℓ+1`, `e_2 = 1+(−1/ℓ)`, `e_3 = 1+(−3/ℓ)`, `e_∞ = 2` for `X_0`). The bundle verifies only `ℓ ≤ 61`; all larger `ℓ` rest on the imported formulas.
5. **The exceptional case of Prop. 5.2 is mostly vacuous.** With scalars in `M` and `det M = F_ℓ^×`, the projective image is not inside `PSL_2`. So only `S_4` occurs (for `ℓ ≡ ±3 mod 8`), with `Γ' = A_4`. The bound with `|Γ'| ≤ 60` is valid but should say this. Exact genera are 142 at `ℓ = 37` and 231 at `ℓ = 43`.
6. **Remark 5.4 misattributes the split-Cartan input.** Bilu–Parent 2011 covers only large `ℓ`; `ℓ ≥ 17` needs Bilu–Parent–Rebolledo. The remark is unused and its sources unread; keep it marked secondary or drop it.
7. **Remark 6.2 uses a sharper statement than Theorem 6.1.**
   - Theorem 6.1 excludes `j` when any root lies in `W_ℓ`; the remark needs "the root supplied by Prop. 6.0", which the proof gives but the theorem does not state.
   - With several non-conjugate good roots the remark's set is an upper bound, not a description.
   - "Admissible" is used for both parameters `t` and primes `ℓ`.
8. **Prop. 6.0 silently redefines `Σ_6` and `Σ_7`.** C1381's versions contain branch loci and rational points of the 7-torsor covers (`T`, `Sec`, `Σ_8`). Prop. 6.0 drops them, correctly, but it is cited as "internal, used unchanged". State it as a new assembly. Its content is prime-free:
   - `Γ`, `M_sib`, the set `C`, the eight avoiders and complex conjugation use only level 9 and the sheets `z^2 = D(h)`;
   - the only `ℓ`-coupling is the determinant coset handled in Theorem 3.3;
   - the finite set `S` of places and `W_ℓ` do depend on `ℓ`.
9. **Prop. 1.4(2) trust.** Deligne (LNM 900, p. 21) and Riou were not read. Since `Z = Σ a_i h_{i*}[S]` with `S` smooth, a direct proof by trace compatibility is available and would remove the import together with Hironaka.
10. **Lemma 1.3, Betti half.** `x ∈ F^1` follows directly from the same `[−1]` argument on fibres; the detour through Prop. 1.4(2) and "divisible by every `ℓ`" is unnecessary.
11. **Inherited items from C1383.** Fact (C) needs a reference for the composition law; the Stichtenoth theorem number is unconfirmed; Hurwitz, Castelnuovo–Severi and Frey are unread.
12. **§0 thresholds.** The summary says "`ℓ ≥ 17` via Remark 5.4", while the theorem's lowered threshold is 19. The first admissible prime under the written proof is 43.

## What I ran

- `nix shell nixpkgs#python3 -c bash notes/C1386/bundle/replay.sh` from the repository root: passed (hashes, `genera.out`, `checks.json` byte for byte). The Ergodis route was not replayed.
- By hand: `g(X_0(43)) = 3` and `g(X_sp^+(43)) = 63` from coset counts, matching the formulas; the two exceptional genera in item 5; the monodromy product in claim 2; the gonality arithmetic at 19.
- Cache reads: CT–S p. 6, Baran §3.6, EHK Theorem 9. The Serre 1972 cache entry has no text layer, so Propositions 15 and 16 were not re-verified on page images; the statement used matches the standard one.
- Not rerun: GAP `jline2.g` (I read `jline2.out`; the eight rows match), Singular, PARI. Nothing was written to the repository or to the scratch directory.

## What survives, and its trust boundary

**Theorem.** Fix a prime `ℓ ≡ 3 mod 4`, `ℓ ≥ 37`, `ℓ ∉ P_η`, where `P_η` is finite, not computed, and does not contain 7. There is a finite, non-effective set `Σ_ℓ ⊂ Q` containing the thirteen rational CM `j`-invariants such that the following holds for every `j ∈ Q − Σ_ℓ`.
- For every elliptic curve `E'` over a number field with `j(E') = j`, `Π Griff^3(E'^5_k)_Q` is infinite-dimensional for `k = Q̄` and `k = C`.
- More precisely, some root `w` of `(X+27)(X+3)^3 − jX` carries `ℓ`-certificates `(p, w mod v)` at degree-one places for a positive density of primes `p`.

**It rests on:**
- the paper's computational certificate at 23 (`cor:loc23`), which gives `c_7 ≠ 0`;
- the paper's machinery re-read at `ℓ` and not yet written there, including its author-source inputs (the Fano-cycle construction, RuddTower and RuddSelmer citations);
- the C1381 GAP classification of the eight avoiders and the C1377 pencil computation;
- the rational Betti–étale compatibility of cycle classes (primary source unread);
- the genus formulas for `X_0`, `X_sp^+`, `X_ns^+` (imported for `ℓ > 61`);
- Faltings, Frey, Hurwitz, Castelnuovo–Severi, Serre's classification and open image theorem, Chebotarev.

**It does not give:** an explicit `ℓ`, any element of `Σ_ℓ` beyond the named pieces, or anything for non-rational `j`.
