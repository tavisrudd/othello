# Calibrated referee addendum

**Paper** `sym5-fano-selmer`
**Revision** `e7c922d86623d41f2c0209a6dd8889990112a0b8`
**Recommendation** **Minor revision**

## 1. Coverage and charter fit

I checked the cold report against the charter, all three calibration notes, the relevant TeX and rendered PDF passages, README, claims B10, B12 and B17–B20, selected verification programs and outputs, and the cited passages of Peng, LTXZZ, Liu and Saito.

The cold reader correctly identified the paper’s principal algebraic achievement. The charter gives the **revision** a different priority. Its central question is how the rational Fano class forces vanishing despite positive sign, particularly through Theorem 6.8 and Proposition 6.9 (`brief.org`, lines 25–54).

The manuscript accommodates both priorities. Theorem 1.2 and its explanatory paragraph (pp. 2–3), followed by §6.5, provide the appropriate entry for a Bloch–Kato specialist. I see no disagreement with the charter.

## 2. Material findings

**M1 — Minor, required. Odd spherical invertibility.**
Lemma 6.12, p. 66, `06c-incidence.tex`, lines 226–230.

The cold objection is correct. LTXZZ Proposition B.4.3(2) gives
\[
\phi_1(T^\circ)=p^{12}\prod_{i=1}^3
\frac{(\alpha_i-1)^2}{\alpha_i}.
\]
The exclusion of \(-p^{\pm1}\) establishes invertibility of the other operator in B.4.3(1), correctly used in `06c-odd.tex`, lines 171–185.

Replace the justification for \(T^\circ\) by simplicity of the central \(+1\), already established in `06c-integral-reciprocity.tex`, lines 109–121. LTXZZ’s proof of Corollary 7.2.9 makes precisely this distinction. No additional hypothesis is needed.

**C1 — Minor, required. Scope of the geometric import.**
`06c-incidence.tex`, lines 7–12.

The reference to “Lemma 7.2.7” should point to the cycle construction immediately preceding LTXZZ **Proposition** 7.2.7, p. 123, together with Notation 5.11.1(6)–(8). The proposition itself asserts the stronger potential-cokernel isomorphism under additional hypotheses. The present proof reconstructs the needed boundary independently. Correcting the locator prevents a consequential misunderstanding of (D)’s dependency.

## 3. What survives calibration

The delicate passages meet the charter’s requirements.

- **Fixed prime.** §6.5 explicitly retains Peng Hypothesis 3.2.3 and the comparison underlying Theorem 5.1.8. Peng Proposition 3.2.4 refers to future work. The almost-all-primes assertion cannot discharge this assumption.
- **Filtered boundary.** `06c-incidence.tex`, lines 192–217, computes the exceptional contributions before testing. `06c-boundary.tex`, lines 118–238, compares the supported lifts and eliminates both denominator ambiguities. The resulting functional on \(Y\) suffices. Requiring Liu’s full potential comparison would be unnecessary.
- **Global coordinate.** `06c-coordinate.tex`, lines 78–141 and 159–224, preserves the exponent through the actual odd image, finite quotient and cyclic coordinate, then establishes the finite conditions. The bound \(m-a-h_0-h_1-c>0\) supplies the contradiction.

I independently checked the residual determinant at 5, the squared spectrum at 13, and the residue and point order at 71. The archived twist and derivative intervals agree with §6.9. I did not replay the large computations or independently establish the upstream classification, theta and integral-model inputs.

## 4. Disposition of remaining cold advice

| ID | Calibrated disposition |
|---|---|
| M2 | Genuine minor sign ambiguity, §4.4, lines 413–416 and 436–467. The weighted representative is negative. Proposition 4.9 already controls the kernel consequence. |
| M3 | Genuine minor inconsistency in K3, `07-computational-checks.tex`, lines 354–360. The archived exponents above 11 distinguish the characters. Their complex \(L\)-functions agree. Explicitly qualifying complex induction in Convention 4.11 is prudent. |
| M4 | Minor indexing error at `04-selmer-upper-bound.tex`, lines 1267–1272. `hecke_value_integral.py`, lines 105–146, separates nodes and Taylor orders correctly. |
| M5 | Minor evidence-description error, §7.1, lines 254–259. The producer exports outward-rounded bounds at lines 178–196. |

These are valid separate maintenance points. Under the charter’s instruction to preserve the independent algebraic sections and evidence files, they need not delay this revision. Additional introductory explanation, a full singular-cohomology isomorphism, or broader reorganization would be preferences.

**Final assessment.** Correct M1 and C1. I found no blocking or substantive defect in the targeted conditional implication within the reviewed scope. The existing separation of the seven-adic basis, conditional central zero, three twist exclusions and derivative enclosure should be retained.
