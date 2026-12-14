# Literary referee report — sym5-fano-selmer

**Recommendation: Prefer B, subject to minor editorial revision.** B communicates the mathematics more effectively, although its account of the companion height calculation requires clarification.

### Contribution and significance

For the elliptic curve 176c2, two Fano cycles furnish an integral \(\mathbf Z_7\)-basis of the Bloch–Kato Selmer lattice of \(\operatorname{Sym}^5T_7(E)(-2)\). The geometric construction, explicit descent and conditional explanation of analytic rank two make an unusually compelling combination. The integral basis is the principal achievement. Both versions rightly distinguish it from the conditional analytic equality (Theorems 1.1–1.2).

### Exposition and organization

B wins on three substantive grounds.

- **Abstract and introduction.** B explicitly retains Peng’s cohomological comparison as an assumption. Its description of pulling the rank-seven class back to the rank-six variety gives the reader a geometric picture of reciprocity (pp. 1–3).
- **Descent.** B explains why eight digits suffice. A rational of denominator at most \(D\), if different from one, lies at least \(1/D\) away from one. A’s language about the gap between admissible rationals obscures this essential distinction (Remark 4.23).
- **Difficult proofs.** B’s discriminant argument makes the recovery of missing spectral multiplicities memorable (Lemma 6.7). The contraction of the graph and the table isolating the sole possible inertia entry \(1\to p^2\) give §§6.8.4–5 a clearer conceptual progression than A’s filtered boundary argument.

Preserve the three graph rows \((0,1),(3,0),(5,2)\), the arithmetic diagonal argument and the short Nakayama conclusion (Proposition 3.9, §3.2 Step 4, §5). They make the integral result intelligible and surprising.

### Major comment — certainty and dependencies

A explicitly conditions the numerical height calculation on identifying the integral source and arithmetic frames (§6.10, p. 76). B drops that qualification (§6.10, p. 74), while its README says the companion paper “computes their height determinant” (lines 180–185). Cite the precise result establishing those identifications or restore the qualification. The supplied material cannot establish whether that dependency has been discharged. B’s revised Problem 8.1 admirably separates numerical agreement from exact equality.

### Minor comments

Move B’s visual companion below the main results. Rename “Where the method comes from” to distinguish related work from prerequisites. Remark 2.9 explicitly excludes dependence on the integral Hodge paper. Open with the geometric basis question before introducing the full Selmer notation.

### Assessment and limits

| Dimension | A | B |
|---|---:|---:|
| Structure and clarity | 7 | 8 |
| Precision | 7 | 8 |
| Elegance and mathematical interest | 8 | 9 |
| Rhythm and economy | 7 | 8 |

I compared both PDFs, TeX sources, abstracts, principal declarations, proof sequence, selected technical and routine proofs, READMEs and closing questions. Correctness is provisionally assumed. No computations, external claims or companion papers were independently verified.
