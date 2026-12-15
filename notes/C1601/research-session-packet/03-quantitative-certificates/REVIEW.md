# Red-team and verification record

Three separate AI review streams audited the fourth-moment theorem and examples, the weighted-product/filtering extension, and the winding certificate. A second pass read the assembled manuscript. This is internal review, not external peer review or formal proof certification.

## Resolved issues

| Issue | Resolution |
|---|---|
| Local logarithms may not vary continuously | The proof chooses logarithms independently at each gate. Only the scalar phase-variance defect must be continuous. |
| Fourth moments might depend on the logical input | Detection through four sites makes the relevant compressed first, second and fourth moments scalar. The leakage lower bound consequently holds for every input at one common time. |
| Rank-deficient marginals may make beta ill behaved | They always make the unrestricted beta infinite. The main moment theorem explicitly assumes full rank. The product-reference theorem handles rank deficiency separately. |
| Small leakage versus a large moment ratio | The ratio obstruction is necessary for vanishing peak leakage under its hypotheses. A large ratio is not sufficient to construct a path. |
| Concatenation distance equality | For a general base code, the statement is distance at least delta^r. Exact distance 3^r is asserted for the five-qubit family. |
| Low-weight stabilizers in concatenated codes | Any stabilizer nontrivial above the bottom layer needs at least delta nontrivial bottom-block logical Paulis, each of weight at least delta. Thus its weight exceeds four. |
| Explicit SOS certificate might require a numerical solver | The qubit block identity is analytical: sum over j<k of E[(H_B(H_j-H_k))²] equals b Q_B²-E H_B⁴. Interblock contributions are also SOS. |
| Nonuniform rho_j need not commute with U_j | The independent reference probabilities are diagonal entries of rho_j in U_j's eigenbasis. Commutation is unnecessary. |
| Zero reference probabilities | Null functions map to physical zero vectors by the same low-support inner-product identity. The isometry descends to the L² quotient. |
| Defect zero with rank-deficient marginals | It forces scalar action on each local support and therefore on the code. Endpoint distinctness is logical, not merely physical. |
| Filtered code distance | A remaining Pauli string compresses to the product of bias parameters times the original logical Pauli, providing an exact weight-(d-r) witness. The stated range leaves d-r>=2; the barrier application requires d-r>=5. |
| Winding input quantifier | It bounds average leakage and therefore peak worst-input leakage. It does not bound all inputs simultaneously. |
| Diagonal endpoint versus diagonal path | The winding theorem requires one fixed product basis throughout the entire path. |
| Covariance identity assumptions | L/K equals diagonal-feature covariance already under single-site detection. Two-site detection is not needed for this identity. |

## Checks performed

The verification script completed successfully with NumPy 2.3.5:

- Enumerated all 1,024 five-qubit Pauli compressions. Confirmed distance three, 15 nonidentity stabilizers of weight four, and logical Pauli weights three or five.
- Checked 200 random local Hamiltonians for scalar second and fourth moments, the pointwise simultaneous leakage inequality, the quartic bound, and the exact SOS identity to floating-point tolerance.
- Checked 100 independent five-block fourth-moment combinations against the analytical concatenation bound.
- Tested three nonzero filter biases for single-site detection, a nonscalar weight-two witness, and retention of the exact logical Pauli.
- Verified the diagonal covariance identity and 100 first-exit energy inequalities, and reproduced the sharp average-leakage value one-half.

These numerical checks support the algebraic arguments; they are not proof certificates for arbitrary inputs. The script's distance-three fixture is valid for the tested pointwise lemma because its second and fourth moments are scalar. It is not claimed to satisfy general four-site detection.

## Source boundary

The phase-logarithm lemma, the low-level comparison lemma, and exponential crossing constants are imported from Tavis Rudd's limited-independence manuscript. Its TeX proof was inspected. The weighted-product argument changes the reference probabilities and verifies that the original proof hypotheses still hold.

The prior classification supplies the normal-filtration context, tensor invariance for spectators, and weighted-projector identity. The new results are presented as derived extensions, without an exhaustive priority claim. Targeted searches did not establish a complete literature comparison.

## Open questions

- Is there a converse that turns a diverging moment ratio into a constructive flexible path under identifiable additional assumptions?
- Can higher moments upgrade the constant certificate to sharp exponential bounds for correlated code families?
- Can covariance null directions be removed canonically without discarding relevant controls?
- Which nonabelian logical groups admit exact-code families whose entire nonidentity subgroup becomes asymptotically flexible?

These are research directions, not results proved in the manuscript.
