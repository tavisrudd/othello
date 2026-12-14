# Mathematical referee report

**Manuscript:** *Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*
**Revision:** `003fbd078345a9aeb169b9221916424d34d95866`
**Recommendation:** Minor revision

## 1. Source and coverage

I examined bounded extracts of the assembled PDF, particularly pp. 1–3, 18, 21–23, 43–45, 54, 58–59, 65–72 and 75–77, alongside the corresponding TeX. I consulted `cold.md`, the editorial charters, the earlier evidence ledger and selected verification programs and outputs. I independently recomputed several finite-field and numerical checks. No primary-source library was available. I did not reproduce the large enumerations, ball-arithmetic computations or complete verification pipeline.

## 2. Contribution, significance and charter fit

The blind report correctly identifies arithmetic geometers studying algebraic cycles and Bloch–Kato Selmer groups as the principal readership. The abstract establishes this community and the integral result on p. 1. The question whether an explicit cycle can force central vanishing despite positive functional-equation sign becomes explicit on p. 2.

Theorem 1.1 proves that two Fano cycles give a \(\mathbf Z_7\)-basis of the integral Selmer lattice for \(\operatorname{Sym}^5T_7(E)(-2)\) on the curve 176c2. Frobenius graph intersections supply independence, while a residual Kummer descent and certified relative class-number calculation supply the upper bound. Both mechanisms appear on p. 2.

Theorem 1.2 and Table 1 on p. 3 distinguish the unconditional analytic alternatives, order zero or two, from the conditional equality to two. Section 6.5 specifies the alternative hypotheses. This matches the charter’s intended scope. The integral rank-two example and the separate mechanism for detecting central vanishing constitute a significant specialist contribution. Priority remains unassessed.

## 3. Correctness and evidence

I verified the graph minors \(4,2,6\) modulo seven and independently recovered the four moment vectors from archived residues at \(65731\). Together with the recorded ordinary row they give precisely the stated two-dimensional kernel. The rational separation inequality and the saturation and Nakayama argument check out.

I also verified that \((20,32)\) has order \(29\) over \(\mathbf F_{71}\). The fixed-line evaluations and transport remain computational inputs.

For the direct analytic route I checked locally the reconstruction argument, the graph contraction and the specialization calculation. In particular, \(xZ=0\) and torsion-freeness justify \(C[Z]\cap ZC=0\). The resulting exponent bound \(m-a-h_0-c>0\) suffices for reciprocity. The fixed-prime comparison under (P), and the packet, period and geometric inputs under (D), remain conditional. Automorphy and comparison theorems remain imported.

## 4. Prioritized findings

No blocking or substantive mathematical defect emerged within this coverage. Both minor findings from the blind report survive calibration.

**M1 — Minor, §4.3, p. 23.** The discriminant of \(M\) is assigned to `selmer_descent_fields`, which records its degree and signature. The discriminant identity occurs in `selmer_relative_regulator.py`, lines 122–127. I recovered the stated value from the intermediate discriminants. Correct the certificate locator.

**M2 — Minor, §7.1, p. 77.** The claimed torsion-basis invariance check on the unit rows exceeds the recorded evidence. `selmer_descent_rows.py`, lines 223–249, checks moment equivariance on two nonunit controls. K2 checks rescaling on kernel combinations at graph primes. Replace the assertion with these precise controls. The rank calculation is unaffected.

## 5. Exposition and recommendation

The separation of arithmetic and unitary centres in §6.5 and the distinction between rational comparison and integral survival in §§6.7–6.8 make the delicate implications evaluable. The single-intersection argument on pp. 69–71 particularly merits retention.

**Minor revision.** Correct M1 and M2. Neither requires new mathematics or computation. I find no further required changes within the stated evidence boundary.
