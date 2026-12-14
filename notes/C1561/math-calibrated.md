# Calibrated mathematical referee addendum

**Revision** `a7410686b181cbf5a26902fcacd3b7d35401ea75`
**Recommendation — minor revision**

### 1. Source and coverage

I compared `cold.md` with `brief.org`, the four calibration passages in `audit.org:263–286`, the relevant style guidance, manuscript passages and rendered PDF, README, verification records, and selected passages of the five supplied primary references. This was a targeted follow-up. I did not repeat the full proof review, arithmetic checks or literature search.

### 2. Identity and charter fit

The cold assessment identifies the paper correctly. The charter sharpens the audience to local representation theorists working with Weil parameters and supercuspidals (`brief.org:52–58`). The arithmetic application is secondary.

Theorem 1.1 gives the intended classification with the correct quantifier order. Its significance lies in forcing the divisibilities on **one actual cycle** and realizing the corresponding bound while preserving residual absolute irreducibility. The unrestricted threshold, bounded advance choices and prescribed sums retain their intended hierarchy. No disagreement with the approved scope warrants escalation.

### 3. Claims and evidence

I verified the numerical example and citation distinctions below and checked the corresponding proof passages locally. The dependency map correctly separates the elementary criterion from the specialized imports for Corollary 5.1 (`verification/claim-map.json:24–40,116–127`). The latter relies on Scholze and Takanashi. The field-transport argument is supplied in `application.tex:57–68`.

There is no computational proof dependency or formal coverage. Independent proofs of the imported theorems and priority beyond the packet remain unassessed.

### 4. Prioritized findings

**M1 — Minor, required. Identity ratio in dimension ten.**
PDF p. 2, `frobenius_avoidance.tex:148–153`.

Retain the cold finding. Since \(H_1=2\), \(H_5=5\) and \(R_7(5)=\mu_5\setminus\{1\}\), the choice \(f=5\) permits \(C=\{-1,1\}\), even for \(B=B_*\). Calling all fifth roots compulsory can incorrectly suggest a forced collision. This matters under `brief.org:35–39`. Replace “the fifth roots” with “the nonidentity fifth roots” in the example. The README already uses an accurate formulation.

**M2 — Minor, required. Hypotheses of Sécherre’s oddness results.**
PDF p. 2, `frobenius_avoidance.tex:168–171`.

The cold assessment accepts the comparison too readily. “Under the respective unramified hypotheses” leaves an important representation hypothesis implicit. Sécherre’s Lemma 5.15(2) concerns odd residue degree of \(T/F\) when \(F/F_0\) is unramified. Proposition 9.8(1) concerns odd relative degree of a conjugate self-dual **supercuspidal** representation when \(T/T_0\) is unramified. The source explicitly warns that the latter fails for general conjugate self-dual cuspidals (`sources/1807.07482.txt:230–237,1169–1194,2390–2398`).

Specify both hypotheses in the existing comparison sentence, as contemplated by `audit.org:282–286`. This corrects a possible overreading of the attribution without affecting the independent Weil argument.

**P1 — Preference. Bushnell–Henniart pinpoint.**
`frobenius_avoidance.tex:166–167`.

Retain the cold classification as optional. Section 1.4 establishes the admissible-data induction description. Section 6.3, Tame Parameter Theorem (2), identifies the centralizer field as a tame parameter field (`sources/1103.5316.txt:639–665,2486–2495`). Adding the second pinpoint improves traceability. The existing comparison creates no proof dependency or material attribution error.

### 5. Successful passages

- `obstruction.tex:42–63,84–108` separates oddness of the inertia count from exclusion of odd partner cycles and establishes simultaneous divisibility by choosing one index. This meets the charter’s central mathematical requirement.
- `construction.tex:162–216` moves naturally from residual irreducibility to orbit polynomials and finite exclusions, matching the Peng calibration.
- `choices.tex:44–65,102–115,149–168` distinguishes advance selection from simultaneous summation and explains preservation of earlier spectra on one lift.
- `application.tex:10–45,70–79` credits the full odd-\(r\) restriction deduction and keeps the two signs separate. Neither discussion needs expansion.

### 6. Recommendation

**Minor revision for M1 and M2.** Both are local mathematical precision issues. P1 remains discretionary. I found no blocking or substantive issue in this calibrated pass and no reason to change the principal theorem, proof architecture, audience or scope.
