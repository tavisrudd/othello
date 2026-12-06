# Does the 11-adic wall mean 496/45 cancel from R?

Verdict: **yes, identically.** The wall-count means of the diagonal target functions f_AA and
f_BB at 11 (0 and 496/45 in base units of log 11) cancel from H_AA, H_BB and hence from
R = |det H|. The mixed wall mean (0) does not cancel.

Replay: `python3 notes/C1372/heights-496-cancellation.py` (exact `Fraction` arithmetic for the
symbolic part, 40-digit `Decimal` for the numerical sanity check); output in
`heights-496-cancellation.out`.

## Formulas used (all from papers/sym5-fano-heights)

1. `thm:finite-matrix`: H_ij = a_ij + c_ij log 11, where a_ij = -r_ij/7680 and c_ij is the
   probability mean of -v_11(f_ij)/7680 (Proposition `prop:eleven-mean`: c_AA = c_AB = 0,
   c_BB = 496/45).
2. `green.tex`, Table `tab:frame-corrections`: for a family frame F_ij with F_ij|_7 =
   lambda_ij f_ij, a_ij = g_ij + log|lambda_ij|/7680, where g_ij is the continued Green height
   in the F frame. For rational lambda, log|lambda| = sum_p v_p(lambda) log p.
3. End of the proof of `prop:diagonal-target-scalars` (`diagonal-frame-proof.tex`): the
   F-frame means at 11 are 0 (z = -11) and -7680*82080 (w = -729/11), from
   `prop:diagonal-haar` (archimedean Haar slope) and `prop:diagonal-relative-profiles`
   (arithmetic minus geometric profile is the constant 0). "The old target valuation means are
   zero and 7680(496/45) by Proposition eleven-mean", and the reciprocal norm divides by 243:
   v_11(lambda_AA) = 0 - 7680 c_AA, v_11(lambda_BB) = -7680(82080/243 + c_BB) = -2678784.
   v_3(lambda_BB) = 4423680; all other orders zero.
4. `lem:mixed-target-order`, `prop:mixed-correction`: v_11(lambda_AB) = m/16 with
   m = 32*3840*144, fixed by the identity-vertex normalization of f_AB, not by the mean of f_AB.

## Result

Treating c_AA, c_AB, c_BB as free symbols:

- H_AA = g_AA (c_AA cancels);
- H_AB = g_AB + 144 log 11 + c_AB log 11 (c_AB survives);
- H_BB = g_BB + 576 log 3 - (82080/243) log 11 (c_BB cancels).

Numerically, with the printed entries of `prop:green-heights`, replacing 496/45 by 0 or 1 in
both places leaves H_BB = -1118.1495943137053 and R = 128422088.58607497... unchanged.
(H_BB - a_BB - (496/45) log 11 = -1.8e-14, consistent with the 1e-12 rounding of the printed
entries.)

## Consequences for the paper

- The 44-digit agreement does not test 496/45, nor the vanishing of the AA mean. The
  comparison.tex sentences "Omitting that finite term raises the determinant by about 2.4%" and
  "the strongest numerical evidence ... including the sign and size of that correction" are
  wrong as evidence claims: the 2.4% figure holds a_BB fixed, but a_BB was itself obtained
  through lambda_BB, which contains the same constant.
- What the agreement does constrain at finite places: 144 log 11 (the mixed order m/16 together
  with the vanishing of the mixed wall mean c_AB), 576 log 3 = 4423680 log 3/7680, and
  (82080/243) log 11 (the F-frame mean of the reciprocal diagonal frame at 11), in addition to
  every transcendental ingredient.
- The finite matrix of Theorem `thm:finite-matrix` is a correct statement about the f frames;
  only its role as tested content changes. Its independent support is the wall enumeration
  itself (two enumerations sharing the marked cells, plus the worked crossing).
