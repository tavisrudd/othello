# C1376 report — what forces the detector value at 23

Fable sub-agent, 2026-12-06; recorded by the supervisor (the harness refused
the sub-agent's write). Bundle: notes/C1376/ (commit 54219e14a).

## Short answer
Nothing found forces nonvanishing at 23 locally or by symmetry. Best
explanation: a reciprocity law — the value is a seventh-power residue symbol of
a unit, nonzero in the generic case. The side questions (both markings give 4;
the row relation) are forced.

## Approach 1 — symmetry and detector linear algebra
F1 cl(Z_{-s}) = cl(Z_s). Proved as a sketch; one universal sign fixed by an
   exact finite check. γ ∈ PGL_2(F_5) \ PSL_2(F_5), q -> 2q, maps X_s -> X_{-s},
   normalizes A_5, fixes ℓ_0; f^{(-s)}_{γiγj}∘γ and f^{(s)}_{ij} differ by ε = ±1
   (calibration degree 16) and a constant; A in GL_5(Z) with det A = -1; on
   H^6(R^5, Z_7(3)) Hochschild–Serre steps are [2]_*-eigenspaces (16, 32, 64 ≡
   2, 4, 1 mod 7), so A_* acts on ΠH^5 by det A; cl(Z_{-s}) = -ε cl(Z_s);
   symmetry.py gives ε = -1 over F_23 (s = 3, 9: 1024 nonzero evaluations on
   375 rational lines, all minus). Equal values at ±s are forced at every prime
   and member. Before paper use: End = Z / Néron specialization step at the
   standard of Selmer Lemma 3.3.
F2 Row relation r1+3r2+3r3+3r4 = 0: proved (Selmer Thm 3.2 Step 5 + exact F_7
   linear algebra): r -> b rank 3, m rank 2 for p ≡ 2, 4 mod 7; annihilator
   (5,1,1,1,0) = 5·(1,3,3,3,0); none for p ≡ 6.
Symmetry gives no forcing ([-1] by -1, γ by +1, A_5 trivially).

## Approach 2 — reciprocity and the family at 23
F3 The value at 23 is a Kummer/Frobenius symbol. Using Selmer Corollary 5.2
   (cycles and units) and its control K2 unit rows ν_23 = (5,6), ν_97 = (5,1),
   ν_653 = (2,2): k2_forcing.py, from the graph rows at 97 and 653 only, gives
   cl(B) = (5,3), cl(A) = (1,5) and predicts the row (0,1) at 23 = observed. So
   Λ_23(cl B) = (0,6) is derived with no line enumeration at 23.
   Normalization-free: given Λ_97(cl B) = 0, Λ_23(cl B) ≠ 0 ⇔ ν_23 ∧ ν_97 ≠ 0
   (= 3). Among 14 primes with predicted rows, B vanishes at 97, 103, 283; A at
   23, 103, 647: fits density 1/7 (conjectured with evidence). Specific to the
   global cycle B, not a law for X̄_9.
F4 All markings mod 23 (family.py, detector-23 evaluator unchanged):
   | s     | t  | #R_t | value | point   |
   |-------|----|------|-------|---------|
   | 3, 20 | 9  | 21   | 4     | (10,7)  |
   | 9, 14 | 12 | 21   | 0     | O       |
   | 22    | 1  | 21   | 3     | (22,22) |
   Others ineligible (#R_t in {24, 27, 33}); s = 1 pole. No eligible residue at
   13 or 37; p >= 41 too slow for this evaluator.
Refuted: any law in (a_p mod 7, p mod 7, eigenvalue pattern, isogeny class) —
the three residues share all these and give nonzero, zero, nonzero.
Incidental (conjectured with evidence): at residue t = 1 the marking s = -1 is
smooth and eligible with nonzero value 3; with F1 this may close
sym5-griffiths-tower's residue-1 gap via that single marking (needs F1 at paper
standard and a check of the specialization proposition for one marking).
Note (supervisor): residue-1 depths are n ≡ 1 mod 3, where the sibling sign
does not separate; nonvanishing there alone does not give the induced structure.

## Recorded, not pursued
Sum-of-points form (antisymmetrized sum of f_45 over {L : f_15 = F f_05,
f_35 = F f_25}): no norm/trace/Weil identity found. Sibling-sign closed form:
quadratic-twist mechanism, no bearing found on the 7th-power residue. Sections
06c/06d not mined.

## Best current explanation
X̄_9 is nonzero at 23 because cl(B) mod 7 is the Kummer class of a unit whose
residue coordinate at 23 is nonzero; given the zero at 97, ν_23 ∦ ν_97. Sharper
untested conjecture: s -> cl(Z_s) mod 7 is the Kummer class of a function g
(plausibly a modular unit) on the level-7 cover, giving
log λ_p(Z̄_s) = c·(7-residue of g above s) for all p, s.

## Mystery ledger
- Equal values at ±s: settled (F1).
- Row relation: settled (F2); also holds for p ≡ 4.
- Zeros of A at 23 and B at 97: reduced to ν-row incidences (F3); open.
- Value 3 at residue 1 vs 4 at residue 9: not comparable without isogeny
  transport; open.

## Next steps
1 Card: F1 as a proposition for sym5-fano-selmer and sym5-griffiths-tower.
2 Card: sym5-griffiths-tower residue 1 via s = -1.
3 Test the modular-unit conjecture with the k1 evaluator at more (p, s), with a
  held-out prediction.
4 One more graph row (1087, 1409 or 1453) as a third check of F3.
5 Mine 06c/06d.

## Replay
bash notes/C1376/run_family.sh 23 (also 13, 37); symmetry.py <detector-23 dir>
inside the sym5-griffiths-density detector nix shell; python3 -s
notes/C1376/k2_forcing.py <k2_compare.json> (sym5-fano-selmer at 3dbbb37, hash
recorded). Python, reusing the audited evaluator unchanged.
