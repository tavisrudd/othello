# Formalization ledger

The shared mathematical namespace remains `RelativeConicArcs.AMELU`. This
ledger records Paper I's theorem boundary; it does not create or validate the
future paper-specific semantic gate.

| Manuscript result | Formal status | Unformalized boundary |
|---|---|---|
| `prop:stabilizer-ame-support`; `prop:full-weyl-marginal`; `cor:full-weyl-cover`; `thm:lu-lc-rigidity` | `StabilizerAMESupport` checks coordinate restriction, support-bounded injectivity, the half-party kernel-to-local bijection, and unique local labels. `AMESupportedSubspaceProfile` checks minimum-support generation. The abstract complete Weyl-basis local criterion is kernel checked. | Lean does not construct the concrete support profile from an arbitrary additive stabilizer state and AME reductions, derive the phased Weyl marginal, or compose the complete arbitrary-additive theorem. |
| `thm:atlas-classification`; `lem:pauli-phase-correction` | `HolonomyCentralizer` checks the abstract transition-centralizer mechanism. `StabilizerDictionary` checks the symplectic character algebra behind Pauli correction. | The concrete state transition system, state-ray phase correction, and full theorem composition are manuscript proofs. |
| `cor:transversal-clifford` | `EncoderTransversal` checks the inverse-transpose Choi orientation and Clifford closure operations. | The mixed module also contains Paper II carrier material; a narrow Paper I gate must review its recursive imports. The complete arbitrary-additive encoder theorem is a manuscript composition. |
| `lem:local-generator-isometry`; continuous-symmetry core | `Multipartite` checks generator splitting, the single-exponential identity, the polarized second-moment identity, and the absence of a nonscalar continuous product symmetry. | Topological finiteness, all quantitative growth bounds, inverse estimates, and thresholds remain manuscript only. |
| `lem:quantitative-cleaning-commutator`; `lem:nested-weyl-rounding`; `thm:cleaning-global-rounding`; `cor:relative-intertwiner-rounding` | `RelativeIntertwinerDecomposition.relative_approximate_decomposition` checks that an exact product base transports a supplied one-state threshold and generator-norm coefficient without loss; its supporting defect and torsor lemmas are kernel checked through `AMELUTwoUniformRigidity`. | The cleaning/Fourier theorem, exact branch selection, and numerical `8ε`, `R_clean`, and `π√q ε` inputs remain manuscript proofs. |
| `prop:robust-linear-atlas`; `cor:logical-clifford-rounding` | Input-plane surjectivity follows from `StabilizerAMESupport`; `EncoderTransversal` checks the inverse-transpose Choi orientation. | Robust compatibility, stabilizer cancellation on the chosen input leg, and the quantitative logical corollary are manuscript compositions. |
| `cor:average-leakage-rounding` | `EncodedPhaseResidual` checks `norm_phaseResidual_le_generator` and `opNorm_encodedPhaseResidual_le_of_scalar_gram`, giving an encoded operator-norm estimate from a supplied scalar Gram identity; `singularValue_leakage_sandwich` checks the sum inequalities for values in `[0,1]`. | The manuscript supplies the polar optimization, Choi lift, exact branch, AME derivation of the scalar Gram identity, and four-party estimate. |
| Section 6 overlap gap and residual stability; Appendix B local stability | only the multipartite core named above | Overlap quantization, balanced-cut residual stability, and Appendix B's local quadratic constants are not formalized. |

The C1137 statements `prop:complementary-marginal-tests`,
`cor:marginal-certified-rounding`, `prop:weighted-marginal-tests`, and
`prop:universal-marginal-verification` have **no formal coverage**. Their
character, spectral and error-filtration arguments are complete manuscript
proofs and introduce no computational premise.

## Current audit boundary

The relevant declarations have been checked under Lean `v4.32.0-rc1`. In the
pre-split aggregate, their audited axiom sets contain only `propext`,
`Classical.choice`, and `Quot.sound`. No Paper I-specific root contract exists
yet, so this statement is a declaration-level record rather than a release
closure claim.

The future semantic roots are planned as
`RelativeConicArcs.Gates.AMEStabilizerRigidity` and
`RelativeConicArcs.Gates.AMEStabilizerRigidityAxioms`. Creating them,
refactoring mixed modules if needed, validating the recursive closure, and
updating the public formal repository belong to the formal-split phase.

## C1138 scope boundary

The strengthened four-party conclusion in `thm:low-party-endomorphisms`, the spectral-chart obstruction `prop:spectral-chart-obstruction`, the length-bound support deduction, and the independent all-pass sampling prescription have no Lean coverage. Their proofs are in the manuscript. The existing formal artifacts are unchanged. The universal selected-family proof has only an expository expansion, with no change to its formal status.

## C1139 algorithm

`cor:fast-prime-recognition` and its arithmetic/bit analysis are manuscript
proofs, not Lean theorems. The independent Python exhaustive oracles check
finite implementation domains only; they do not change the formal coverage
of recognition, determinant normalization or the AME promise.
