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

# Round 2: cold read (`notes/C1372/coldread-sym3-bst-comparison.md`)

Commit 1c028bd20. Gate: `make manuscript` without warnings, `make release-check` exit 0,
`export-paper-repos.py audit --source-ref HEAD --repository sym3-bst-comparison` findings=0.

1. Curve label. [1,1,0,1,0] is Cremona 39a4 = LMFDB 39.a4. Fixed in the abstract, Section 1
   (both labels, torsion Z/2), README, claim map, `data/transport/assemble.py`,
   `data/criterion/local.gp`, `finite/rank.gp`, `data/lvalue/lvalue.gp` (comments only; the
   recorded outputs are unchanged). Nothing assumed the optimal curve: `local.gp` computes
   disc, Tamagawa data and the Neron lattice from ellinit([1,1,0,1,0]); the period is derived
   from this model's own two-isogeny; v_13(Delta)=1 is this model's. No number changed.
2. Height inputs. Theorem 1 now assumes (H1)-(H8). Proved in the paper: Lemma
   lem:principal (D_ij principal over Q: Pi kills H^4, Pic^0, Hilbert 90), Proposition
   prop:gu-reduction (constant -1/96, -1/24 for full differences, derived for E^3 from Gu
   Thm 1.3 and Prop 5.3 given (H1)), Lemmas lem:source, lem:dyadic, lem:mixed (the integers
   (34,29,4), d_A=-3072, d_B=0, (n,k)=(0,3072) from the hypotheses), the 64 pushforward
   factor. Hypotheses: (H1) principal-divisor formula and canonical measures; (H2) normal
   function form, residue, integrality; (H3) archimedean term -P-D; (H4) local orders,
   including identity-vertex avoidance at 2, 3, 7, 13 and the 3-adic, 13-adic, 5 and 29
   contributions; (H5) constant term of the complex Haar slope; (H6) the ball enclosures.
   Appendix A now says its arguments are outlines and that the E^5 companion lemmas are not
   cited as proofs. Abstract and README lede: "We prove that, under stated hypotheses ...",
   kept identical.
3. Imports. Gu Theorem 1.3 and Proposition 5.3 quoted (arXiv v2, cache key
   arXiv:2609.33223). DW Proposition 3.3(2), Proposition 4.2, Lemma 3.4, Section 4 Euler
   factors and equations, Proposition 4.4 checked against the cached text and quoted or
   paraphrased with pinpoints. Local data and root number: new Lemma lem:local-data
   derives them from the Weil-Deligne representation chi x sp(4); PARI is now only a
   cross-check. Not checked against a source: the epsilon-factor formulas for chi x sp(n)
   and the archimedean Hodge types (recorded in the ledger); the Gubler reference for (H1).
4. Precision. No new L''(2) run. Appendix B states the executable (ergodis-tools, FLINT
   3.6.0, SHA-256, not distributed), the trust base, why the width is 13 digits (S_2
   fixed-point rounding times 8 pi^3 plus the L(2) term), and that an open higher-precision
   ball-arithmetic run is not part of this release. (H7), (H8) are the hypotheses.
5. Square class. Section 5 states a conjecture formulated here, the l-parts of c_3, c_13
   (trivial for l>=5 by DW Section 4 / Prop 4.4), c_infinity a power of 2, fixes the
   antecedent of J (index of S in its dual), and calls the test a single parity bit.
   `cusps/comparison.py` now evaluates 13q; `comparison.json` regenerated
   (conditional_square_class true; all other fields identical); `candidates.org`
   rewritten to state the same test.
6. Theorem states that L(2)=0 is not proved. The uniqueness claim is now: every other
   rational in the interval has denominator > 1.5e13 (proof in the text; exact checks in
   `cusps/portable.py` and `check-claims.py`). Sensitivity table not added (optional).
7. Section 2: P_*Xi = 6C and 36^2 R are now an unused remark, marked not proved; Table 1 no
   longer says "proved". Also notes Pi Ce(V) = Pi V.
8. Process residue: verification README rewritten (no changed-criterion or clean-up
   sentence); directories renamed by content (stage2a->source, stage2b->lattice,
   stage2c->finite, stage2d->data, stage2e->walls, stage2f->cusps, pilot->family) with all
   scripts, manifests and links updated; "pilot" removed from docstrings (it remains in one
   recorded output line of `source/branch_contraction.out`, which is evidence).
   PROCESS_WORDS guard left in place.

Unfinished from the cold read (not in the coordinator's numbered list or out of time):
- Minor comments 7, 8, 11, 15-17 (partly), 20, 21, 23, 24-25 (bibliography: Martin-Watkins
  ANTS version, Wang journal ref, duplicate DOIs, Bloch rank reference), 28 (invisible
  annotation macros); notation collisions other than the cusp logarithm (now lambda).
- Related-work comparison with Bloch-de Jong-Sertoz (Section 2 of the cold read).
- Major 5(a) heuristic and 5(b) sensitivity table.
- `height-calculation.md` still duplicates Appendix A.
- (H7): local-global compatibility for Sym^3 at 3, 13, infinity not cited or proved.
- `literature-audit.md` still contains internal identifiers (not shipped in the mirror).
