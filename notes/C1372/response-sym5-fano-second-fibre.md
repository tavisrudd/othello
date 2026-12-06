# Response to the referee report on *A Second Leading-Term Comparison for a Symmetric Fifth Power*

Report: `notes/C1371/referee-sym5-fano-second-fibre.md`. Paper: `papers/sym5-fano-second-fibre`.
Gate: `make manuscript` and `make release-check` both exit 0 after the revision.

## Structural changes

- Theorem 1 (`thm:comparison`) now lists its inputs as (H1) height inputs, (H2) the
  native finite sums and tail, (H3) local and analytic data. The claim map hash and
  hypothesis text were updated to the new statement.
- New "Dependencies" paragraph and Table 1 (`tab:dependencies`) after Theorem 1: each
  input with its status (proved and imported, computed and retained, validated and
  retained, proved here in rational arithmetic, PARI/GP, imported theorem, conjecture)
  and where it appears. No filenames, hashes or commands in the body.
- New paragraph "What the second fibre tests" (replaces the 405 = 1620/4 paragraph).
- Scalar-assisted bound is now Corollary 2 (`cor:refined`) with its extra input stated.
- Section 4 now opens with definitions of T, T', S, S', Sha^BK, s_f, I, J, k_2, k_3 and
  contains Proposition 3 (`prop:criterion`) with proof, then Corollary 4
  (`cor:shape`, the square-class consequence) and the bounded search.
- New Appendix A (`app:budget`): real-height validation method, L-series kernel tables,
  fixed-point summation, trace proofs, error budget table (Table 3), and what the
  portable replay does and does not repeat. The replay command moved there.

## Major comments

1. Certification boundary. Addressed by Table 1 and Appendix A. Appendix A states the
   validation method for each numerical input (ball-arithmetic series integration with
   Cauchy tail bounds for the Green transports; Arb-enclosed kernel Taylor tables,
   a priori floating-point rounding bounds and exact 2^-90 fixed-point summation for
   the L-series sums; point-order proofs of all 653099301 traces), separates the
   byte-for-byte regeneration and the two overlapping contours (consistency checks)
   from the enclosures themselves, and states what the portable checker recomputes and
   what it only consumes.
2. Specialization argument for (5). Addressed by Proposition 3 and its proof:
   definitions of the groups in s_f, the lattices S, S' defining I, J, and k_2, k_3;
   the local-factor table at 2, 3, 29, good p, infinity with reasons; a short
   derivation of 3240/29^3 (inertia matrix of determinant 3^5 5!, Frobenius columns
   diag(29^(5-i) - 29^3), gcd of 5x5 minors 3240, recomputed for this response, and the
   Dummigan-Watkins diagonal factor 29^-3); the global torsion orders; the dual index
   bound; the parity argument with Flach's Theorems 1-2, explaining why 2 and 5 are
   excluded (skew-symmetric is not alternating at 2; T'_5 != T_5); the saturation
   argument at seven from residual independence and torsion-freeness
   (family Prop. 7.1, Lemma 3.3). Corollary 4 derives the square-class shape. The
   arguments follow notes/C1349/period-comparison/report.org sections 2-3 and the
   heights paper's Propositions 7.2-7.3.
3. Error budget. Addressed by Appendix A and Table 3. Cutoffs: D_M and L_M at
   M = 14600000000; R_2 is the tail beyond the same M (bounded at sigma = 16); the
   scalar enclosure is at cutoff 2e10. Contributions (half-widths, upward): D_M 8.381e-9
   (of which C times the L_M half-width is 8.09e-9, attributed by the native record
   almost entirely to rounding; the second-moment arm about 2.9e-10); coefficient tail
   2.24121e-5 (C times the central-value tail accounts for 2.2411e-5);
   330 |L(3) - L_M| <= 1.5167e-7 with |L(3) - L_M| <= 4.5961e-10; |4R_2/gamma(3)| <=
   9.453e-10. Totals 2.24205e-5 and 1.6100e-7 reproduce the widths in
   verification/analytic/direct.json and refined.json. The split of the D_M radius
   between kernel-cell error and rounding in the second-moment arm is stated only as a
   remainder: the retained receipt gives per-arm radii in internal scaled units, and
   the conversion of the second-moment arm to L'' units is not recorded in the bundle.
4. Payoff of the second fibre. Addressed by "What the second fibre tests": reused
   constructions vs fibre-specific computations; three changes relative to 176c2
   (multiplicative prime, sign of the discriminant with factor 8 in Omega and
   c_infinity = 8, candidate not shaped by known index divisibilities); the relation
   between the 176c2 candidate 1/(2^13 11^3) and c_11 = 1620/11^3 (180 | I and J_5 = 5
   cancel the odd part 405, so s/(I/180)^2 is a power of two) versus q_* = c_29/8,
   which keeps the common odd part. The paragraph says plainly that no theorem
   relates the cycle indices at the two fibres.

## Minor comments

1. Theorem 1 hypotheses enumerated as (H1)-(H3). Done.
2. 176c2 candidate vs 1620/11^3. Done in "What the second fibre tests".
3. Table 2 now prints the lower endpoints of the real entries to eighteen places
   (enclosure width 1e-18) and the global heights to twelve. These, with (2), reproduce
   (3): checked independently with 60-digit decimal arithmetic for this response.
4. AGM spelled out at first use; the period paragraph now names the three-by-three
   matrix (tangent monomials against conjugation-even integral classes, divided by
   (2 pi)^3) and cites Dummigan-Watkins Proposition 3.3(1) for the positive-discriminant
   case. Entries of the matrix are not displayed: the bundle does not record them
   beyond the Vandermonde explanation already given.
5. N = 2^18 3^10 29^5 displayed. Done; the Euler factor at 29 is now explained from
   split multiplicative reduction.
6. Scalar independence. Done after Corollary 2: same local data and coefficient
   routines, larger cutoff, finer kernel table, own tail bound; an independent
   truncation and kernel evaluation, not an independent determination of inputs. The
   paper does not claim point-order proofs for the scalar run's traces, since the
   supplement does not retain such a receipt.
7. Search pseudocode with exact limits, and the sentence that the shape filter gives
   necessary conditions only. Done. q_2 = 289/17400 is now motivated: it is the
   candidate of smallest denominator among the 31 (recomputed independently for this
   response).
8. README reproduction section now states that the replay consumes retained upstream
   outputs, what it rechecks, and that it does not repeat the integrations, geometry,
   summation or trace proofs. Done.
9. References. Beilinson now has LNM volume 1289; Yuan-Zhang-Zhang has its full URL;
   the three companion entries share one convention (Preprint, December 2026, DOI).
   Not done: pinning version-specific DOIs for the companions. Repository policy
   (notes/export-and-mirror-conventions.md) cites concept DOIs only; theorem-level
   citations give the statement numbers of the December 2026 versions.

## Not changed

- The abstract keeps the "We prove" lede and the checker phrases but now states the
  certified comparison first, the assumed inputs second, and the conditional search
  third, as the referee asked; the README lede matches it.
- No new priority claim. The relation 405 = 1620/4 is described as a common odd part
  only.
- verification/README.md unchanged (it is hashed in the numeric manifest and already
  carries the replay-scope statement).
