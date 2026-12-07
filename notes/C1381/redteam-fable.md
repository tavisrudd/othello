<!-- C1381 red team: fresh Fable sub-agent, 2026-12-06; report at 2d01eecc3; verbatim -->
# Red-team report on C1381 (certificates from the Galois image of each curve's own parameter)

Nothing in the argument is false: every numbered claim survives. Two proof steps that Theorem C depends on are missing or wrong as written in `notes/C1381/report.md`; both are repairable, and the repairs are given below.

## 1. Verdict per claim

| # | Claim | Verdict |
|---|-------|---------|
| 1 | Cycle condition automatic | Correct, but not new |
| 2 | Theorem A | Correct with repair (missing hypotheses) |
| 3 | C = C7^aff × {4-cycles}, S_4, single Legendre character | Correct |
| 4 | Theorem B | Correct |
| 5 | Avoiding tables, genera, torsor bound, pruning | Correct with repair (two arguments missing or wrong as written) |
| 6 | Theorem C and consequence (a) | Correct with repair, conditional on the C1377 imports |

**Claim 1.**
- def:certificate has no cycle condition, and thm:certificate has none on the period ν; the paper already says the cycle and predecessor exist "by (3) and prop:tower-at-p".
- The predecessor as the Frobenius-fixed order-9 subgroup is already in the proof of prop:chebotarev and in C1377 §5.
- Wording slip: injectivity of `f` on `T_p` is unconditional and does not by itself put "every residue" on a cycle. Periodicity comes from prop:tower-at-p for residues whose trace satisfies (T).

**Claim 2.**
- Each step checks: (1) is χ_3 = −1; `3 | a` follows from the Borel at level 9; `a ≠ 0` has density zero by Serre.
- The j = 1728 clause is right: a trace-`a` curve with j = 1728 gives `a² − 4p = −4y²`, a non-square or zero mod 7, while distinct F_7-eigenvalues make it a nonzero square.
- Condition (4) follows from lem:frobenius-criterion and lem:return over K.
- Condition (5) is `(D(h_0)/p) = −1`.
- Repair: "w admissible" is not enough. Theorem A also needs:
  - `R_w` without complex multiplication;
  - `J_1(w) ∉ {0, 1728, J_1(5)}`; otherwise prop:sibling-sign applies at no prime and `D` vanishes identically at two of the three `h`;
  - `D(h_i) ≠ 0, ∞`;
  - `j ∉ {0, 1728}`.
- Each of these excludes finitely many `w`.

**Claim 3.**
- The norm-square relation is computed, and it also has a proof from the paper: the product formula in prop:sibling-sign gives `D(h_i) ≡ δ(y_j)δ(y_k)` modulo squares, so the product over `i` is a square.
- Fullness of the S_4 factor and directness of the product hold by Goursat order arguments (neither 8 nor 12 divides the relevant orders); the report states them without proof. Theorem C does not need them.
- Minor overstatement in §0.3: (1)+(3)+(5) are not "exactly" a 4-cycle; the 1728 clause and `a ≠ 0` come from the 7-part and a density-zero exclusion (the §3 table has it right).

**Claim 4.**
- All four steps hold: `−1 ∈ SL_2(F_7)` acts as −1 on `A`, so `H^1` of the linear image vanishes and the translation part is all of `A`.
- The {2,3}-part is solvable, so the common Goursat quotient kills the perfect group `A ⋊ SL_2(F_7)`.
- C7 has 560 elements (recounted by hand) and meets every determinant class.

**Claim 5.**
- The w-line table and genera (3, 3, 9) are correct by hand.
- The j-line table replays; I rederived genus 257 for the order-648 row by hand.
- The complex-conjugation pruning is valid.
- The Riemann–Hurwitz torsor bound `2g−2 ≥ 0.19·D` is true, but the written argument is incomplete and wrong in one detail (blocking defect 1).
- The local monodromy classes on the j-line are asserted, not argued (blocking defect 2).

**Claim 6.**
- The statement survives in the form given in section 5 below.
- The hypotheses are complete over Q:
  - **Mod 3.** Complex conjugation is a transposition on the four lines, so the projective image is S_4, D_4 (both transitive), S_3, C_2 (both Borel) or the non-normal Klein group. The last is exactly `N_s(3)`, so "neither transitive nor Borel" means `X_s^+(3)`.
  - **Mod 7.** With surjective determinant, "contains SL_2(F_7)" means surjective. Every non-surjective image lies in a Borel or a Cartan normalizer: all order-4 elements of `PGL_2(F_7)` lie in `PSL_2(F_7)`, so every S_4 or A_4 does, and its preimage has only square determinants. No other family exists.
- Finiteness is justified for each piece, over Q, on geometrically irreducible curves.

## 2. Blocking defects (must be written before a paper card; neither falsifies the result)

1. **§7, transitive case, step 2 (torsor vanishing for quartic `w`) is a sketch with three holes.**
   - **Reducibility.** The curve of sections has degree `7^24` over the j-line and may be reducible, since C1377 leaves the relations among the four classes open. Faltings must be applied to each geometric component; a rational point over an unbranched `j` lies on a geometrically irreducible one.
   - **Equidistribution.** Each component is stable under the geometric translation group `W ⊂ A^4`, and `W` must project onto `A` in each factor. This is true: the stabiliser of `w_i` maps onto `A ⋊ SL_2(F_7)`, while the 7-part of the linear-and-permutation quotient has order 7. The report asserts it without proof. It gives `D ≥ 7^6` and uniform projection.
   - **Wrong fraction at j = ∞.** The local generator has order 21 on sections, and its 7th and 14th powers act trivially on the `w = 0` factor, so "fixed fraction ≤ 7^{−5}" fails for them.
   - **Repair.** Count cycles directly: every cycle has length divisible by 7 unless its `w = 0` coordinate is one of at most 7 fixed points, so the contribution is at least `D(6/7 − 7^{−5})`. With the same count at j = 0 (order 6, fraction `7^{−4}`) and j = 16384/5 (order 2, fraction `7^{−6}`), `2g−2 ≥ 0.190·D` holds.

2. **§6 and §9 trust boundary: the local classes are said to be "argued in the text", but no argument appears.**
   - This concerns `(0,S)`, `(0,ST)`, `(0,T)` and the complex-conjugation class; all eight genera depend on them.
   - **Repair.** `D` has even order at every point over j ∈ {0, 1728, ∞}, so each local element has the same order on the 24 sheets as on the 12 subgroups. The lifts of that order form one class because `H^1(⟨x⟩, M_sib) = 0`: the module is free for S and for complex conjugation, and the order is odd for ST and T.
   - Confirmed in GAP: one geometric class of order-2 lifts of S, of order-3 lifts of ST, of order-9 lifts of T, and one class (864 elements) of involutions over complex conjugation.
   - `N_geom = M_sib` then follows from the single sibling flip at each `j_e` and transitivity on the twelve flips.

## 3. Non-blocking defects and missing hypotheses

1. **Finite exceptional set.** Theorem C's finite set must also absorb: inadmissible `w`; `j ∈ {0, 1728, J_3(5), −12288000}`; `J_1(w) ∈ {0, 1728, J_1(5)}`; and the branch fibres. All are finite; none is listed.
2. **Imports.** Theorem C is conditional on C1377 items that C1377 itself labels "proved in the text, not machine-checked", on one it did not check (the edge-map recipe at the generic point, from the companion), and on the certificate at 23 (for `c ≠ 0`).
   - Each import is used within what C1377 states.
   - Specialization at closed points is listed but not needed.
3. **Derived, not tabulated.** The fractions `7^{−4}`, `7^{−6}`, `7^{−5}` are not in the C1377 orbit table; they follow from its linear parts. Cross-check: 19625 = (7^6 + 1 + 49 + 1 + 49 + 1)/6.
4. **Level 7.** `level7.g` does not compute the exclusion of the exceptional S_4. That group is not maximal in `GL_2(F_7)`, so it never appears in the script. The fact is true by the hand argument above.
5. **Transitive rows.** Step 1 of the transitive case cites eight curves; only the rows of order 648 and 128 are transitive. Harmless.
6. **Scope of "exceptional".** "Curves no certificate reaches" overstates. The set bounds failure of the own-parameter, depth-0 route through the mod-7 class, not of thm:certificate in general.
   - Likewise, "cofinite is expected to fail over fields with no real place" is a statement about the method.
7. **Cartan paragraph (§5).** It needs the full normalizer as image; proper subgroups with surjective determinant are not covered. This is outside Theorem C.
8. **Unverifiable from the permitted material.** "Z_3 genus 3, agreeing with C1377" and the C1379 reference. Both are immaterial: the genus is that of `z² = octic`, and the paper as read already admits conjugate markings in def:good-residue and lem:return.
9. **Exhaustiveness of the avoider list.** It rests on the GAP lattice search. The pruning tests are monotone and the descent is complete up to conjugacy. I did not rerun the unpruned `LONG` route.
10. **Replay time.** The replay takes about 3m15s, not 2 minutes.

## 4. What I ran

All scratch files are in `/tmp/claude-1000/s/870373334841/scratchpad/rt1381/`. No repository file was modified.

| Check | Result |
|-------|--------|
| Bundle replay (short mode) | `replay OK`, hashes match |
| `chk.g` (GAP): class uniqueness of local lifts and of complex conjugation | one class each; search reproduces the 8 maximal avoiders |
| `chk.g`: random avoiders `⟨c, g⟩` and `⟨c, g_1, g_2⟩` | 507 of 6000 and 156 of 3000 avoid `C`; all lie in a conjugate of one of the 8 |
| `dist.g` (GAP): size of `C` in Γ | 31104/165888 = 3/16 |
| `cheb.gp` (PARI): Frobenius on the 24 sheets for j = 2, 25991 primes below 300000 | every cycle type occurs in Γ; χ² = 35.9 on 28 degrees of freedom; `C`-frequency 0.1871 against 0.1875 |
| `sib.gp` (PARI): condition (5) by direct count over `F_{p²}` against `(P_8(h_0)/p)`, all `p ≡ 2 mod 3` below 400 | 6200 pairs `(p, w̄)`, 0 mismatches |

- The GAP subgroup-lattice check of `GL_2(F_7)` (`l7.g`, and the tail of `dist.g`) was too slow and I killed it; the level-7 exclusion rests on the hand argument.
- By hand: the C7 count, the j = 1728 clause, the w-line genera, genus 257, the fixed-point counts, the bound 0.19, and `H^1(PGL_2(Z/9), M_sib) = 0`.

## 5. Statement of Theorem C that survives

**Theorem C.** There is a finite set Σ ⊂ Q, not effective, with the following property. Let `E/Q` be an elliptic curve without complex multiplication, with `j(E) ∉ Σ`, such that:
- its mod-7 representation is surjective, and
- `E` has a rational 3-isogeny, or `G_Q` acts transitively on the four subgroups of order 3 (equivalently, the mod-3 image is not in the normalizer of a split Cartan unless it is in a Borel).

Then there are a root `w` of `(X+27)(X+3)^3 − jX` and a set of primes `p` of positive density, each with a degree-one place `v | p` of `Q(w)`, such that `(p, w mod v)` is a certificate. Hence `Π Griff³(E'^5_k)_Q` is infinite-dimensional for `k = Q̄, C` and every `E'` with `j(E') = j(E)`.

**Conditions.**
- The C1377 torsor: construction over `P¹ − {0, ∞, 5, −27}`, specialization at admissible points of number fields, geometric monodromy `V ⋊ SL_2(F_7)`, and local classes at `t = 0, 5, −27`.
- Through C1377: the certificate at 23 and the companion's edge-map construction.
- The GAP enumeration of avoiding subgroups.
- The two repairs of section 2 written out.

**Consequence (a)** holds as stated: the non-CM rational `j` not reached lie in a finite set together with the `j`-images of `X_s^+(3)(Q)`, `X_0(7)(Q)`, `X_s^+(7)(Q)` and `X_ns^+(7)(Q)`.
