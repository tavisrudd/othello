# Review record: transversal leakage classification

December 2026. Internal AI red-team review; no external peer review or formal verification is implied.

## Result status

The manuscript contains complete mathematical arguments for attainment, the normal-subgroup filtration, the ultrametric distinction, tensor composition, subgroup-lattice consequences, algebraic decidability and the weighted-projector formula. The finite-group application is conditional on the exact MDS–CSS group theorem imported from Tavis Rudd's repository. The mixed-sector application also uses the internally reviewed leakage-cost construction supplied in `companion/`.

Two separate final reviews covered Sections 1–4 and Sections 5–7. A third review examined the prior-work boundary and the tensor-product obstruction. No claim of independent human verification is made.

A final quantitative strengthening was also reviewed. For d=2^(a+1)-1, a>=2, the rigid Reed–Muller block and the flexible block with M=d combine into a code with n=(35d²-66d-1)/2 qubits, two logical qubits and exact distance d. The gates Z⊗I and I⊗Z have the same spectrum and order, with respective bounds b_+ <= exp(-(d-1)/64) and b_- >= (1-4/d)². The Reed–Muller length and purity were checked against the source's `threshold.tex`; the flexible bound follows from the companion proof's central-atom estimate. This corollary needs no additional numerical approximation.

## Objections resolved

| Issue | Resolution |
|---|---|
| Supremum might not be attained | Nested compact connected components yield a connected subset of the optimum superlevel. Semialgebraic path connectivity of the containing component gives an optimizing path. The nested intersection itself is not asserted to be semialgebraic. |
| Concatenation spends resources | The theorem explicitly allows unrestricted length, duration and action. The same-budget conclusion is not asserted for constrained controls. |
| Best-input survival one might imply an exact gate | It does not. The four-qubit distance-two example has compression diag(1, cos(pi t)) and an exact logical Z endpoint. Only the worst-input profile gives a genuine metric. |
| A code might have only one rigidity parameter | Tensor composition gives exactly the minimum of sector profiles. Rigid and flexible sectors can coexist at equal distance and for targets with the same spectrum. |
| Pure spectators might preserve code purity | Arbitrary fixed pure spectators preserve the profiles. The statement about destroying purity is restricted to a nontrivial single-site pure spectator. |
| MDS branch assumptions might be lost | The imported family has odd prime q, m >= 2 and fixed-coordinate transversality. The subgroup classification further assumes q >= 5. No reflection is added to the conductor-zero torus branch. |
| Torus invariant subspaces over extension fields | The proof explicitly restricts q to primes. It does not classify all prime-power or q = 3 exceptions. |
| One physical component per logical gate | The algorithm merges components having the same projective logical compression. |
| Spectral conditions might be reversed | Worst-input superlevels use positive semidefiniteness of B-aI. Best-input superlevels use failure of positive definiteness of aI-B. |
| Average leakage might replace worst-input leakage | The manuscript keeps the three quantifiers separate and states the dimension-dependent transfer inequalities. |
| Decidability might imply an efficient implementation | The general connectivity algorithm is not implemented and no practical complexity claim is made. |

## Recorded checks

`verify.py` completed successfully:

- Full affine symplectic group at q=5: normal closures of representatives in all three nonidentity strata have sizes 25, 50 and 3000.
- Split-torus groups at q=5 and q=7: every element's normal closure agrees with the classification, giving 394 exhaustive element checks.
- Total: 397 normal-closure checks using exact modular arithmetic.
- Four-qubit code: all twelve single-site nonidentity Pauli compressions vanish; Z1 Z3 distinguishes the logical basis, proving distance exactly two.
- The analytical compression diag(1, cos(pi t)) agrees at 1,001 sampled times.
- The weighted-projector formula agrees for 64 random diagonal product unitaries.

The matrix checks use NumPy and floating-point tolerances. They are sanity checks on the displayed analytical proofs. They do not certify continuous paths by sampling, prove the subgroup theorem for every prime, or compute the optimal bottleneck of a general code.

## Source connections checked

- Rudd's `math-papers-summary` portfolio pointed to the MDS–CSS conductor theorem and AME local-unitary rigidity as the most direct classification inputs. Relevant TeX source sections were inspected.
- Rudd's limited-independence and stabilizer-LDPC results provide quantitative rigid families. The companion leakage-cost construction provides a flexible family.
- Alexander, *A new approximate Eastin–Knill theorem*, npj Quantum Information 12, 15 (2026), studies approximate correction under exact covariance. Its entropy/SDP criterion does not directly calculate leakage along paths outside an exactly correctable code.
- Wang, *Local-unitary equivalence and CSS representatives of stabilizer codes*, arXiv:2612.11944, supplies local-unitary orbit algorithms. The present profiles are invariant on those orbits, but orbit recognition does not determine their values.
- Ehara–Haruna's exact diagonal structure theorem is consistent with the projector-support description. Quantitative average leakage additionally uses squared projector magnitudes.
- Standard real algebraic geometry, particularly semialgebraic trivialization and roadmap connectivity, supplies finite decidability.

These references are documented in the manuscript. The search does not establish exhaustive novelty or priority.

## Remaining limitations

1. The normal subgroup lattice constrains a hierarchy; it does not determine its numerical labels.
2. Physical realization of every formally allowed hierarchy has not been established.
3. The algorithm accepts full algebraic encoding data, which can be exponentially large in block length.
4. A scalable family-level criterion distinguishing exponential survival collapse, intermediate regimes and vanishing peak leakage remains open in this work.
5. Passing the internal review supports continued development; it does not establish foundational significance.
