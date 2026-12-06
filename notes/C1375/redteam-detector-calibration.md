# Red team: sym5-fano-selmer detector theorem, calibration and computations

Fable sub-agent, 2026-12-06; recorded by the supervisor (condensed, verdicts
kept). Mirror untouched; SHA256SUMS pass. Sage 10.9 (nix), NumPy/SymPy, PARI;
scratch /tmp/claude-1000/s/765354275704/scratchpad/aud/ (not committed).

Nothing broke. One wording overclaim, presentation gaps, one unexplained
regularity, fifteen new falsification tests all pass.

1. Calibration lemma: holds; numerical value immaterial mod 7 (enters as
   2γ^2 = 8 ≡ 1); only 7 ∤ γ needed. Two-point witness complete as an argument
   (End(R_9) = Z). Exact value 4 tested only by K4 (ℓ = 13): reader recomputed
   prediction 5 = direct value (γ^2 = 1 would give 11). Minor: script does not
   assert L1, L2 ⊂ X_3 (true). The point (0,6) is convention-dependent (scale
   via 8 ≡ 1, G_R, T_1, sign of ρ); only the rank is canonical.
2. Finite computations: smoothness (dimension-0 gradient ideal) redone with
   independent SymPy Gröbner at all twelve residues incl. 97, 653: pass.
   Repair: chord-agreement clause certified only at enumerated fixed lines —
   reword. Enumeration exhaustive; Lefschetz counts recomputed at 23, 97, 653
   match. Third implementation of detector rows (la.py) reproduces rank 2 +
   relation (1,3,3,3,0) at p ≡ 2, rank 3 at p ≡ 6, h vectors, D-in-span at
   residues 2, 4, 6 only, and archived rows. Tables 2, 3 regenerate from
   archived outputs; PARI confirms generators and multiples; minors 4, 2, 6
   correct. Prime scan reproduced.
3. Independence of predictions: ±s agreement forced (Z_{-s} = Z_s), so Table 2
   has six independent computations, not twelve. Zeros Λ_23(A) = 0, Λ_97(B) = 0
   are cancellations in h·r (sensitive to h, not scale); K2 fitted on 23 and 97,
   so it does not test them; K2 = two scalar conditions mod 7 (chance 1/49),
   blind to universal errors; K4 the only end-to-end test of Step 6, scale 4 and
   factor 2 (chance 1/13), shares the edge evaluator; (ℓ=11,p=29), (ℓ=37,p=31)
   rows are not tests (rank 3, no relation). The (23,97) minor is robust to any
   per-entry unit error; only a wrong h or wrong raw sums could break it.
4. Gaps: Lemma 3.8 cites detector_rows but the p ≡ 6 row is elsewhere — add
   (97,7); frobenius-intersection.py mostly an ℓ = 11 run. Unexplained: at 97,
   r1 = r2 = 0 at all four markings (logs nonzero multiples of 7, not evaluator
   zeros); at 653, r2 = 0 at all four; not predicted (chance ~7^-4, 7^-2).
5. New falsification tests of the identity (Step 5 + arithmetic diagonal;
   independent of calibration, Step 6, transport), using the companion's
   enumerator/evaluator at members never used in the paper:
   | p  | ℓ  | p mod ℓ | members s        | relation    | residuals |
   |----|----|---------|------------------|-------------|-----------|
   | 17 | 7  | 3       | 2, 4, 6, 16      | (0,6,4,3,1) | all 0     |
   | 19 | 7  | 5       | 8                | (0,6,4,3,1) | 0         |
   | 23 | 7  | 2       | 22               | (1,3,3,3,0) | 0         |
   | 53 | 7  | 4       | 2, 4, 11, 20, 23 | (1,3,3,3,0) | all 0     |
   | 29 | 13 | 3       | 4, 5, 12, 14     | (1,6,6,6,0) | all 0     |
   Fifteen tests (chance ~7^-11·13^-4 if false); first tests at residues 3, 4,
   5; new relation 6r2+4r3+3r4+r5 ≡ 0 at p ≡ 3, 5 mod 7. Tests Lemma 3.5 and
   Step 5, not Step 6 or the scale; shares the edge evaluator.
   Proposed (not cheap): K4-style direct intersection at ℓ = 7, p ≡ 2 (only test
   of Step 6 at the theorem's own coefficient prime); K2 registered prediction
   at 1087 (2–4 h per marking).

| Item                          | Verdict                                                  |
|-------------------------------|----------------------------------------------------------|
| Calibration lemma             | holds; only 7 ∤ γ needed                                 |
| Smoothness lemma              | holds with repair (chord clause)                         |
| Detector-rows lemma           | holds; certificate pointer gap for p ≡ 6                 |
| Three-rows prop, Tables 2, 3  | hold; outputs match scripts and hashes                   |
| Λ_23(cl B) = (0,6)            | holds as convention-dependent representative; nonvanishing robust |
| End-to-end evidence           | thin: K4 (1/13), K2 (1/49); Steps 4–5 now strongly tested |
| Errors found                  | none                                                     |
