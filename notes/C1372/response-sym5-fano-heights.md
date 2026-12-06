# Response on the heights of the two Fano cycles on 176c2

The principal correction concerns the arithmetic criterion. Writing $N=I/180$, Proposition 7.9 still requires $2v_\ell(N)=v_\ell(s)$ at every odd prime. The independent determination $j_5=1$ in rational rank two leaves the absolute index and group order at five to be compared. The abstract and README correction was committed separately at `24f55dd55`.

## Major comments

1. **Arithmetic headline.** The abstract and README identify the primitive period, the computed five-primary index, the remaining odd-prime equalities and the unresolved dyadic quantities. The concluding problem now displays both the odd-prime equations and the dyadic equation under the proposition's hypotheses. The numerical theorem concerns proximity to the specified rational number. Exact equality remains open.
2. **Proof dependencies.** Table 1 connects the finite matrix, the marked source, the real comparison and the analytic enclosure. It identifies the roles of Rudd, Gu, Saito and the primitive-period formula. The adjoining paragraph confines the six-axis gluing input to the separate source-Jacobian formula. Section 5 opens with the differential system, then explains how the boundary restrictions enter the compact cup degree and how uniform support reaches the two anchor limits. The three frame comparisons and the certified continuation have descriptive subsection headings.
3. **Computational package.** The appendix identifies the retained height and determinant balls, source fit, separation witnesses and the two analytic quadratures. The Green script also regenerates the interval solve itself. The exact initial cubic, branch choices and period orientation now appear in the continuation subsection. The README and appendix distinguish regeneration from checks on retained inputs. The release check recalculates the regulator from the retained Green balls. Full regeneration of the long computations and independent specialist examination remain available to a referee and were outside this revision.
4. **Ordinary local factors.** Section 7 identifies the saturated positive monomials in the symmetric quotient, proves exactness of the successive integral cohomology lattices, and compares their tangent determinant with the Néron basis. It specifies the unramified character, the dual Euler factor and the factorial in the rank-one formula. The cited Berger and Perrin-Riou statements and their hypotheses now cover the endpoint $p=r=3$ explicitly.
5. **Bibliography and scope.** Publication metadata, preprint versions, the visible Cremona data revision and theorem locators have been supplied. The README identifies the versioned family paper and its relation to the base paper. The introduction relates Hodge level five to this non-CM realization and distinguishes a height identity from independent evaluations of both sides. The priority ledger retains its approved wording.
6. **Candidate discussion.** The paragraph about bands and candidate counts has been removed. The conclusion reports the certified discrepancy and explains the effect of including the finite height. It assigns no significance to the size of a candidate search.

## Minor comments

| Comment | Response |
|---|---|
| 1. Normalization in the lede | The bold README lede gives the denominator $2\Omega R$ and identifies both factors. The finite matrix is qualified by its rational frames. |
| 2. Notation | The introductory notation table distinguishes the height and regulator symbols, parameter coordinates and dyadic uniformizers. |
| 3. Internal proof labels | The Section 5 overview uses the mathematical names of the source, mixed-frame and diagonal-frame comparisons. |
| 4. Signs | The discussion beside the height table gives the convention $a=-r/7680$, the sign of the total matrix, and the absolute determinant convention. |
| 5. Seven-primary theorem | Section 7 cites Rudd's Theorems 1.1 and 6.12 and Section 6.8, equation (25). |
| 6. Checksums | The appendix identifies the digest printed in the paper as the evidence-manifest digest and gives the separate PDF checksum command. |
| 7. Candidate heading | The candidate paragraph and heading were removed together. |
| 8. Rounding | Section 5 distinguishes the shortened matrix from the interval calculation of its determinant. The appendix locates the outward enclosures of the entries and determinant. |
| 9. AI disclosure | Both disclosures continue to identify the author's responsibility. The referee requested no change. |

The published title is retained for continuity with its DOI. Section 3 keeps its numbering, with an explicit reading route around it for the global comparison. The two requested references to review history were removed from the verification guide and replay index.

The revised PDF has SHA-256 `8e218b24510ea1d1884802b9ad6ddd7856d9187227f301ce59a1370644432e7c`. The separate SHA-256 of `verification/SHA256SUMS` is `9157ee5f99347bf26294d903c734bdc5d2ded90cc0b7a7c1b844f2c71cb4276a`.

Both `make manuscript` and `make release-check` exited successfully.

# Round: fresh cold read of the revision (coldread-sym5-fano-heights.md)

## Major comments

1. **496/45 cancels from R.** Verified from the paper's own formulas (exact check:
   `notes/C1372/heights-496-cancellation.md`, `.py`, `.out`). v_11(lambda_BB) =
   -7680(82080/243 + c_BB) with c_BB the f_BB wall mean, so H_BB = g_BB + 576 log 3 -
   (82080/243) log 11 for any c_BB; the AA wall mean cancels the same way; the mixed wall mean
   does not (lambda_AB is fixed by the identity vertex). Section 8 now says so; the "2.4%" and
   "strongest evidence ... sign and size of that correction" sentences are gone. The abstract no
   longer features 496/45; the introduction states the cancellation after Theorem 1.1; the
   README lede and "Proved" bullet say the comparison does not test it and list what it does
   test. Title unchanged (it does not name 496/45).
2. **What the agreement tests.** New paragraph "What the agreement tests" in Section 8: tested
   finite corrections (144 log 11, 576 log 3, (82080/243) log 11, vanishing mixed wall mean),
   invisibility of rational rescalings of A, B and of the pairing (examples: factor 2 in
   lem:based-markings, half-trace, 1/(2N), weight of real currents), the unexplained 2^13,
   q_0 identified a posteriori with the search set S of `verification/green/recognition.py`
   (unique band hit at a,b <= 1000, none at a,b <= 100), and uniqueness of q_0 among rationals
   with denominator <= 10^44 in the final enclosure (proved inline). The 11^3 and 3^4·5
   cancellations are labelled consistency observations under the criterion's hypotheses.
   "prespecified" wording removed from `verification/green/README.md` and `recognition.py`.
3. **Imports.** Gu: Theorem 1.3, Remark 1.5 and Proposition 5.3 are now quoted (paragraph "The
   imported height identity" after prop:gu-reduction), read from the cached arXiv PDF
   (litcache key arXiv:2609.33223, v2). One fragment of Theorem 1.3 (the group containing Q-hat)
   is elided with "..." because the PDF text layer drops its decorations. The introduction
   names the dependence on the 2026 preprint. Saito: Corollary 1 quoted from arXiv
   math/0506020v4 (fetched once; not in the cache). It contains no normalizing constant; the
   text now says so and attributes the scalar to the marked branch derivatives and coefficient
   isolation. Companion: the Prop. 2.6 citation is replaced by the paper's own identity
   Delta - Gamma_[-1] = 2 pi_1 (proof of lem:integral-picard); the Rosati form 2(I+11^T) is now
   derived (A_5-invariance gives c(I+11^T); the Clemens-Griffiths class theta^3/3! gives the Gram
   determinant rule; degree 16 from companion Lemma 3.3 gives c = 2). The Pfaffian rule in
   exceptional-open-lengths now cites [CG, §13] instead of the companion's proof of Theorem 3.2.
4. **Deferred to the author:** restructuring or splitting Section 5 (major 4).
5. **Deferred to the author:** perturbation table / lower-degree corroboration of the frame
   exponents (major 5).
6. **Proposition 5.1 (prop:green-heights).** Now prints the outward 60-digit entry balls of
   `verification/green/certificates/target.txt` and the determinant ball obtained from them by
   exact interval arithmetic (radius 6.69e-52), checked by the new committed
   `verification/printed-heights.py` (output `printed-heights.txt`, run by `check.py`). The
   proof names the propositions it combines and records the narrower 3.89e-52 ball.
7. **Hypotheses.** Section 7 lists (H1)-(H5) with their status (seven-adic rank and Sha known,
   injectivity of AJ unknown, H3 from R > 0 under H1, H4/H5 open). The abstract and README
   replace "rational rank two" by "if H^1_f(Q, V_5) has dimension two ... at the prime five".
8. **Section 3 removed** (`sections/jacobian.tex`), with its introduction paragraph, notation
   entry, appendix theta row and commands, the theta replay (`verification/theta/`, two data
   files, `theta_ranks` in `replay.py`), the `theta` evidence entry, the SixAxis, Kramer and
   GublerHertel source records, and the two claim-map rows. "integration pilots", "release
   gate", "statement pins", "selected-sheet acceptance trace" and "draft" are gone from the
   README and verification guide.

## Minor comments

- Abstract and README lede now say "computer-assisted" and state 2^13 is unexplained.
- Misprint in lem:based-markings: **not changed.** Under the stated convention
  (M_g v)_i = v_{g^{-1}i} - v_{g^{-1}5} with gamma = (2 4 3 5), the image of (U,U,W,W,0) is
  (U-W, -W, 0, U-W, 0). The suggested (U-W, U-W, -W, -W, 0) cannot arise from any permutation
  (an image always has exactly one entry -v_{g^{-1}5}, and its last entry is 0). The printed
  (U-W, U-W, -W, 0, 0) arises only from permutations fixing {1,2} setwise. The label order or
  cycle needs the author's check; the conclusion alpha = -1 is unaffected.
- Other minor comments not addressed in this round.

# Round 3: second cold read (coldread2-sym5-fano-heights.md), items before export

- **lem:based-markings vector.** The previous round's "not changed" verdict was wrong: it indexed
  the labels 1..5. With the paper's labels numbered from zero and the appended v_5 = 0, the
  vector is (v_0,...,v_5) = (U,U,W,W,0,0). gamma = (2 4 3 5) and
  (M_g v)_i = v_{g^{-1}i} - v_{g^{-1}5} then give (U-W, U-W, -W, -W, 0), and the other cycle
  direction gives the same vector. Printed vector corrected; alpha = -1 and C_i = 2 Pi Ce(Y_i)
  unchanged. No copy in the verification files.
- **Process residue.** "Referee packet v2" (twice) and "Reviewed" removed from
  `verification/evidence.json`; `verification/replay-index.org` no longer contained such
  wording. `verification/green/README.md`, `target.py` and `certificates/target.txt` now
  describe the PARI/GP value recorded in `certificates/pari.txt` and its 29 places, with no
  "earlier", "original", "stage-B" or "supersedes" wording.
- **Directory rename.** `verification/stage4-marking/` is now `verification/marking/`; every
  include!, path constant, JSON pin, README reference and manifest (bundle SHA256SUMS, BYTES,
  sizes.txt, input pins and the top-level SHA256SUMS with its printed digest) was updated.
- Gate: `make manuscript` without warnings, `make release-check` exit 0, export audit below.
