# Response to the referee report on *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*

Report: `notes/C1371/referee-sym3-bst-comparison.md`. Paper: `papers/sym3-bst-comparison`.
Gate: `make manuscript` and `make release-check` both exit 0 after each commit.

## Urgent fix (major comment 3), commit 2f66ec27c

Recomputed from the committed inputs (`stage2f/comparison.py` inputs, python-flint 0.9.0,
500 bits): with the full 100-digit PARI value treated as exact, the full transport balls
(determinant radius 2.856e-34) and the period ball (radius 2e-49),
|q_PARI - 1/638976| <= 2.22e-44 (centre 6.7e-45), relative 1.42e-38. The stated
2.3e-44 / 1.5e-38 bounds are therefore true, but the paper printed inputs that cannot
imply them (35 PARI digits, determinant radius 5.3e-34, period width 1e-23), and it
called the PARI value "printed 100-digit". Fix:

- Section 4 prints the PARI value to forty digits and the period enclosure
  `0 < Omega - 50.33566216074022234078618286433780697784 < 1e-38`.
- Proposition 2 now states `|R - 28850.69503841322385966038480655407716724| < 2.9e-34`
  (true centre ...7716723986, ball radius 2.856e-34).
- Section 5 divides the printed PARI value by the printed enclosures: the interval lies
  within 2.3e-44 of 1/638976 (exact rational recomputation from the printed decimals:
  2.26e-44, relative 1.44e-38), and states that PARI carries no certified error bound.
- `stage2f/portable.py` independently checks (rational arithmetic) that its own
  determinant and period enclosures lie inside the printed bounds and that the
  100-digit PARI value gives agreement below 2.3e-44; `check-claims.py` redoes the
  bound from the printed decimals and checks the forty digits against `lvalue.out`.
- README sentence corrected the same way.

## Major comments

1. Height calculation as part of the submission. Addressed. New Appendix A ("The
   height inputs") states five numbered input statements with their supporting
   arguments (source of the normal function, pairing constant and sign, cusp constants
   and vertical orders, diagonal cusps, mixed cusp) and an assembly paragraph with the
   full potential-ball centres and radii. Section 3 now cites these by number instead
   of prose headings of the supplement. Status: the appendix states them as inputs with
   arguments, not as proved lemmas; the product polarization, tropical pushforward,
   slope formula and log-Picard extension remain declared geometric inputs. Theorem 1
   stays conditional on them, and the abstract says so. A complete proof of every input
   at referee standard is beyond this revision.
2. Derivative certification. Addressed. New Appendix B states the smoothed
   functional-equation identity (kernels K_{v,j}, sums S_j, centre formula), the
   positivity bound on the kernels, the cutoff 1e5, the recorded tail and rounding
   bounds per arm, the trace coverage, the resulting |L(2)|, |L'(2)| bounds, and the
   trust boundary (trusted native execution; byte-identical replay; portable checker
   decodes only), with the executable SHA-256 and FLINT version. Source:
   `verification/stage2d/lvalue/*` records and the Ergodis certified-derivatives
   report. Not done: the explicit form of the Deligne-bound tail inequality and the
   kernel-cell error formula are not reproduced; they live in the Ergodis code.
3. The 2.3e-44 claim. Fixed (above).
4. Square-class argument. Addressed. Section 5 now displays the rank-two analogue of
   DW Conjecture 2.3, `q I^2 = (prod c_p) J #Sha / (T T')`, defines I (generalized
   cycle index), J, T, T', c_p, lists the hypotheses (span, injectivity, finite Sha,
   T, T' and good-prime Tamagawa numbers prime to p>=5), explains the negative
   exponent, and reduces the criterion to "13q has even valuation at every p>=5".
   The factor 12/(3^2*13) and the residual 2^-16 were removed: 12 = 6*2 comes from
   prime-to-p Tamagawa computations in `stage2d/criterion/tamagawa.out` that are
   supported on {2,3}, and the 3^2 has no derivation in the evidence. Since the
   criterion only concerns p>=5, the 2- and 3-parts carry no tested content, and the
   paper now says so. Checkers, claim map, ledger, README and verification README
   updated to match.
5. Advertised status. Addressed. Abstract and README lede now open "We prove that ..."
   and state that the theorem is conditional on the geometric identities and the
   computer-certified enclosure of L''(2). The ambiguous "rank-two parameter" is
   replaced by "the two cycles ... that Buhler, Schoen and Top construct at the
   parameter t=5/2". The dependency table (Table 1) follows the main theorem, with
   one sentence on independence from L''(2): frames fixed by normalizations at a=2,
   t=0 and the cusps; every integer isolated by a lattice and an integration bound.

Positioning (Section 2 of the report): the related-work paragraph now ends with what
this paper adds and what it does not prove; Section 1 points to Section 5 for the
rank-two formula.

## Minor comments

- Cycle group: now "modulo rational equivalence with rational coefficients".
- Odd motive: now cites Kimura, Sym^{2g+1} h^1(C) = 0, realized as the third exterior
  power of H^1(E). Residual: the citation has no theorem pinpoint; the source PDF is
  not in the literature cache as text, so the pinpoint was not verified.
- "All finite entries vanish": now "the finite local heights of F vanish in this target
  normalization", with a sentence that Table 2's logarithms come from the frame change.
- Coefficient reconstruction: the ratio enclosures (within 3e-76 of 17/2, 29/4), the
  residue relation c0+2c1+4c2=108, the lattice and the point (34,29,4) are stated, with
  a pointer to Input A.1.
- Mixed cusp: explicit bounds added: first term < 0.00947,
  |J - 3072 log 7| < 6.2e-37, second term < 5.2e-21.
- Period: 700 series terms and Machin's formula for pi stated.
- Derivative conversion: sentence that evenness applies to Lambda and does not give
  L'(2)=0 without L(2)=0.
- README "search covered": replaced by "the interval contains exactly one".
- Negative Tamagawa exponent: explained in Section 5.
- Reference [24]: Fano capitalized in both Rudd entries; the supplement entry now carries
  the article's archive DOI.

README reproduction section now says what each `make release-check` step verifies and
what it does not.

## Not changed

- `height-calculation.md` is unchanged; Appendix A now carries its content in the paper.
  The two can drift; a later pass could reduce the supplement to a pointer.
- `stage2f/comparison.json` still carries the `conditional_square_class` field
  computed with 12/39^2; the verification README explains it.
