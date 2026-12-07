<!-- C1383 repair check: the same Fable red-team agent, 2026-12-06; torsor.md at b01009eba; verbatim -->
# Repair check: C1383 `torsor.md` at `b01009eba`

All four blocking defects and all ten non-blocking items are resolved. I found two small slips that do not affect any conclusion.

The default replay passed on this commit (Python and PARI, including the pinned hash of `jline2.out`). I did not rerun the GAP, Singular or Ergodis routes.

## Blocking items

- **B1 (avoider genera): resolved.** The §7.1 table matches `jline2.out` row for row: orders, indices, genera 99 to 2965, and line orbits. The three rows usable in the split-Cartan case are `[2,2]` with genus 2965 and `[4]` with genera 257 and 892. The connectedness argument is correct: `H ⊄ Geo` and `[Γ:Geo] = 2` give `H·Geo = Γ`, so `Geo` is transitive on `Γ/H` and the indices agree. The sentence on what the `genus` function in `jline2.g` computes I could not check, since that file is outside my access.
- **B2 (Lemma 2.1, gr¹ route): resolved.** Each step holds:
  - `e_b = 0` for `b ≠ 5` and `e_5² = e_5`, both checked on geometric stalks;
  - `y = Π_B x ∈ F¹` because `e_6 = 0`;
  - `E_∞^{1,5} ⊂ E_2^{1,5}` because no differential enters;
  - base change through exactness of `φ^*` on truncations;
  - over a field, `Πy = y` gives `e_5ȳ = ȳ`, so the class agrees with the paper's.
  - Fact (C) is a correct standard statement and is used only over fields.
- **B3 (Lemma 7.7, Corollary 7.8): resolved.**
  - The induction, the `N = 1` or `N ⊇ V` dichotomy, and the genus ≥ 2 step (rank condition, including `r ≥ 4` at `p = 3`) are correct.
  - The signature bound `μ ≥ 1/6` outside triangles with `1/a + 1/b + 1/c > 5/6` is correct, and so are the three exclusions: involutions, `(3,3,5)`, and `(3,3,4)` via `Δ(3,3,2) ≅ A_4`.
  - The arithmetic `d² > 7⁶/(12·336) ≈ 29.2`, hence `d ≥ 6`, is right.
  - I read Ellenberg–Hall–Kowalski Theorem 9 in the cached arXiv:1008.3675. It is stated with the geometric gonality `γ(X) > 2d` and "degree at most `d`", and attributes the result to Frey's Proposition 2, so the citation fits the use.
- **B4 (Proposition 7.6): resolved.** The restated (1) and (3) are correct, with the proof of (3) via `A = ker ⊕ im`. The separation criteria are right: `a/b` onto `F_7^×` in the split case, `z⁶` onto `μ_8` in the non-split case. The counterexample remark is accurate and agrees with my own computation; `H` has surjective determinant as claimed.

## Non-blocking items

- **N1: resolved.** The order count `≥ 7⁶·42` with linear part in `B_1` does force all of `V`, and the commutator at `j₅` then gives `W = A⁴`.
- **N2, N3, N5–N10: resolved as listed in §11.** `identities.gp` output shows I0–I8 all true. The BLR citation is now §1.2 Prop. 8, and Prop. 1.4(3) reads correctly with it.
- **N4 (`ℓ ≡ 3 mod 4`): resolved.** The coset argument is right, and for `ℓ ≡ 2 mod 3` the number `ℓ − 1` is 6-smooth only at `ℓ = 3`. The exclusion of `ℓ = 11` by obligation 5 is appropriately flagged. This rests on Theorem B as described in the C1381 report, which I have not read.

## New defects (both minor)

1. **§7.4, congruence paragraph.** "`D_K` (index ≤ 4 in `F_ℓ^×`, a power of 2)" is not right for cubic `w` (Borel case at 3), where the index can be 3. The conclusion is unaffected, because any index in {1, 2, 3, 4} is 6-smooth, so the prime-to-6 part is unchanged. Replace "a power of 2" with "6-smooth".
2. **Fact (C), citation.** The cited sentence of lem:transport says the cycle class commutes with correspondences; it does not state the composition law. The law is standard (projection formula and base change), but a one-line proof or a direct reference would be cleaner.

## Readiness

- **Gap 1 (Corollary 7.4 and "Closing the case"): ready.** It now has two independent proofs of `b_w ≠ 0`, and all relevant avoider genera are on record.
- **Lemma 7.7 and Corollary 7.8: ready.** Castelnuovo–Severi, Hurwitz and Frey are standard imports; the Stichtenoth theorem number is marked unverified in §6 and should be confirmed before print.
- **Theorem C′ and Consequence (a′): ready as stated.** They remain conditional on C1381's Theorem B and the `jline2.g` classification (outside my reading), and on the paper's self-imports, cor:loc23 in particular.
- **Proposition 7.6 and §7.4: fit to print as reductions and assessment.** Gaps 2 and 3 remain open, as the text says.
