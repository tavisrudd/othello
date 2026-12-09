# Claim, proof, and novelty ledger

This is the owning surface for priority language in *Integral Secant
Distributions and Line-Code Obstructions for Complete (k,n)-Arcs*.  No manuscript,
README, snapshot, or public summary may strengthen these entries independently.

| Claim family | Proof status | Literature posture | Manuscript action |
|---|---|---|---|
| Characteristic-three bound `thm:characteristic-three` | Proof is present; it combines the Section 5 modular-repair lower side with the three-line gap in `thm:line-code-gap` | No predecessor for the `5/3` coefficient was located in the recorded source audit or the refreshed recent screen. The incidence moments, projective-plane line code, and imported small-codeword theorem are classical. MathSciNet and exhaustive MSC coverage remain open, so no “first” or unqualified “to our knowledge” claim is licensed | State without a novelty adjective, credit Szőnyi--Weiner at both imported steps, and make no optimality claim for `5/3` |
| Ternary line-code gap `thm:line-code-gap` | Printed proof derives the centered moments, localizes the secant offset, applies the exact small-codeword theorem, and combines two pointwise shell inequalities with the arc cap; Python and Lean independently check the arithmetic fragments | Szőnyi--Weiner's exact representation of small line-code words is imported. No inspected source applies that representation to the centered maximal-secant word or states the resulting phase boundary | Present as the mechanism that rules out every displacement below `q/3-o(q)`, not as a classification of small codewords or extremizers |
| Exact five-thirds endpoint `prop:exact-five-thirds-endpoint` | Printed proof reduces the equality case to six signed three-line rows, excludes concurrence, and closes the two surviving triangular rows; the deterministic bundle independently checks the finite row and connector arithmetic | This is an equality-case consequence of the paper's centered line-code mechanism and imported small-codeword theorem. No separate priority claim is licensed by the recorded audit | State exact nonexistence only; do not describe the coefficient as sharp or imply that positive sublinear displacement is excluded |
| Rational equality parameters `thm:factor-pair` | Uniform exact-arithmetic proof is present; symbolic expansion, bounded exact tests, and Lean fragments independently check the coefficient identities and discrete arithmetic | Beker--Mitchell--Piper make tactical quotient arithmetic classical; Lund--Saraf, Haemers, and Murphy--Petridis make the real spectral/variance layer classical. No inspected source gives the simultaneous non-tactical sharp integer degree bounds or divisor-indexed linear gain | The manuscript makes the classical mixing inequality a corollary and states the stronger integer condition first |
| Rational-family modular stability `prop:rational-family-stability` | Printed proof combines secant-number localization, the exact balancing-loss decomposition, signed adjacent-degree counts, and the imported Szőnyi--Weiner repair theorem | Szőnyi--Weiner's modular repair theorem and related small-weight-code applications are classical. The proposition records the paper's necessary structural reduction from a leading-density maximal-secant family to a bounded edit of an exact modular multiset; it makes no classification claim for the exact cores or their geometric realizations | State as a stability reduction, not as a classification of extremizers or an attainability theorem |
| Characteristic-two parity bound `thm:characteristic-two` | Proof is present; theorem-chain line review, finite exact checks, and Lean verification of the terminal odd/even affine minima are complete | Szőnyi--Weiner and Csajbók make repair-to-even-type and local secant arguments classical. No inspected source combines them with the paired integer necessary condition for the stated coefficient | The manuscript records the imported stability threshold and exact repair size |
| Exact integer necessary condition `thm:paired-envelope` | Printed elementary proof | Exact moment equations, tactical decompositions, and real incidence bounds are classical. Any priority claim is restricted to the simultaneous integer-box formulation and its applications | Infrastructure theorem; no freestanding novelty claim |
| Exact two-character inverse `prop:two-character-inverse` | Printed elementary dual-incidence proof | Two-character sets and their projective two-weight-code dictionary are classical by Calderbank--Kantor. The proposition is presented as the dual incidence form of that dictionary | Use in the translation and conclusion layer; make no independent priority claim |

The paper-local `literature-audit.md` records the search depth, per-source read
markers, recent arXiv screen through 2026-08-25, citation-locator coverage, and
the remaining database gaps.  The standalone exporter excludes both this
ledger and that audit as internal research records.

## Cold proof audit, 2026-08-24

An independent hostile read checked the complete theorem chain against an
expert finite-geometry context dossier, the imported-source records, the
computational evidence, and the Lean claim map.  It found no contradiction in
the stated characteristic-three or characteristic-two bounds.  It identified
the exceptional-line estimate in the modular-stability reductions as the
least expanded step on which the main theorem depends.  The manuscript now derives this estimate
from the exact decomposition of `-F(T)` into two nonnegative balancing losses,
the exact balancing-loss identity, and separate counts of the wrong adjacent
degrees.

The same audit led to the following hypothesis repairs: the rational
classification now assumes integral limiting degree `a > lambda`; the real
relaxation states its nonempty-class and positive-`T` assumptions; the
characteristic-two parity cost uses `|D|/2`; bounded repair size is fixed only
after passage to a subsequence; and the projective-code translation assumes a
spanning point set.  The public reviewer guide records these checks.  The Lean
map continues to classify the modular and asymptotic reductions as absent; no
formal or computational fragment is used as a premise for them.

A second independent cold read found no contradiction in the headline bounds
and verified the repaired exceptional-line argument.  It instead identified
the uniform localization of the number of maximal secants as the least
expanded remaining step.  Lemma 4.2 now fixes bounds `C,K`, proves an explicit
`|F(T_0)| <= Am` estimate, controls the exact floor-sum forward difference
through `T_0+vm`, and proves positivity of the real lower bound for every later
`T`.  The same repair pass restated the completeness and coverage hypotheses
in the zero-repair lemmas, replaced an unnamed polynomial division by a direct
congruence, and restricted the two-character translation to the near-equality
sequences for which its balancing-loss argument applies.  These human-proof
repairs do not change the Lean coverage classification.
