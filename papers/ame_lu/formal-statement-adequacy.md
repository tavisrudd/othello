# Formal statement adequacy for ame_lu v0.12.0

This private comparison uses the manuscript at `3b2366c33` and the formal
companion recorded in the refreshed release manifest. `formalization-ledger.md` summarizes the manuscript results.
The entries below identify existing declarations and their hypotheses.
None certifies the strengthened quantitative theorem.

## Support and exact conversion

**Support.** In `RelativeConicArcs.AMELU.StabilizerAMESupport`,
`RelativeConicArcs.AMELU.stabilizerCoordinateRestriction_eq_zero_iff`,
`RelativeConicArcs.AMELU.stabilizerKernelLocalProjection_injective_of_supportAtMost`,
`RelativeConicArcs.AMELU.stabilizerAME_halfParty_kernelToLocal_bijective_of_finrank`
and `RelativeConicArcs.AMELU.stabilizerKernelLocalProjection_existsUnique`
give the support restriction, injectivity, bijectivity and unique local
label calculations used in `prop:stabilizer-ame-support`.
In `RelativeConicArcs.AMELU.GenericDiagonalTensor`,
`RelativeConicArcs.AMELU.diagonalTensorFlattening_pure_iff_coordinateAxis`
detects a coordinate axis by a nonzero pure contraction.
`RelativeConicArcs.AMELU.coordinateAxes_preserved_of_diagonalTensor_equivalent`
takes preservation of this purity test as input. The application to the
full marginal in `prop:full-weyl-marginal` and the cover in
`cor:full-weyl-cover` requires the tensor and marginal arguments in the paper.

**Realization hypotheses.** The following declarations belong to
`RelativeConicArcs.AMELU.StabilizerAMERigidity`.

- `RelativeConicArcs.AMELU.AdditiveStabilizerProjector` supplies a label
  subspace with nonzero lift coefficients, the label-space rank, the
  supported-kernel ranks and exclusion of nonzero labels supported on at
  most m parties. Given this structure,
  `RelativeConicArcs.AMELU.AdditiveStabilizerProjector.supportedLocalProjection_bijective`
  gives a bijection for each retained party on an (m + 1)-party support.
- `RelativeConicArcs.AMELU.AdditiveStabilizerState.marginalWeylExpansion`
  supplies equality of the state's marginal Weyl coefficients with the
  projector coefficients. Both
  `RelativeConicArcs.AMELU.AdditiveStabilizerProjector.reindexedMarginalArray_eq_diagonal`
  and `RelativeConicArcs.AMELU.AdditiveStabilizerState.reindexedMarginalArray_eq_diagonal`
  express the resulting diagonal form. The manuscript must derive the
  projector fields and the expansion from physical stabilizer lifts
  and AME reductions.

**Transport.** In the same module,
`RelativeConicArcs.AMELU.additiveStabilizer_reindexedMarginalArray_intertwining`
and `RelativeConicArcs.AMELU.additiveStabilizer_marginal_party_isClifford`
use a product action on the full state up to phase. The standalone
`prop:marginal-axes` starts with equality after transport of just one
marginal. That weaker premise requires its own argument.

For `thm:lu-lc-rigidity` with m ≥ 2,
`RelativeConicArcs.AMELU.additiveStabilizer_all_isClifford_of_localAction`
deduces Cliffordness of every factor for the supplied states and action.
`RelativeConicArcs.AMELU.additiveStabilizer_all_isClifford_of_permutedLocalAction`
also takes a bundled state whose vector is the specified permutation of
the source vector.
`RelativeConicArcs.AMELU.additiveStabilizer_locallyUnitaryEquivalent_implies_locallyCliffordEquivalent`
retains the same matrices and global phase at fixed parties. These
implications concern exact transport.

## Atlas, phase correction and encoders

- In `RelativeConicArcs.AMELU.StabilizerAMESupport`,
  `RelativeConicArcs.AMELU.AMESupportedSubspaceProfile.erase_sup_erase_eq`,
  `RelativeConicArcs.AMELU.AMESupportedSubspaceProfile.space_eq_minimumSupportSpan`
  and `RelativeConicArcs.AMELU.AMESupportedSubspaceProfile.minimumSupportSpan_univ_eq_top`
  establish generation from the support profile.
  `RelativeConicArcs.AMELU.StabilizerAMERigidity` contains
  `RelativeConicArcs.AMELU.AdditiveStabilizerProjector.minimumSupportTransition_apply_supportedLabel`
  and the relation
  `RelativeConicArcs.AMELU.AdditiveStabilizerProjector.MinimumSupportAtlasEquivalent`.
- In `RelativeConicArcs.AMELU.HolonomyCentralizer`,
  `RelativeConicArcs.AMELU.HolonomyAtlas.compatibleGaugeEquivHolonomyCentralizer`,
  `RelativeConicArcs.AMELU.HolonomyAtlas.compatibleGaugesInSubgroupEquiv`
  and `RelativeConicArcs.AMELU.HolonomyAtlas.compatibleGaugesInNormalSubgroupEquiv`
  concern abstract compatible gauges. The passage to global label spaces,
  the symmetry exact sequence and the prime-field assertion in
  `thm:atlas-classification` remain manuscript arguments.
- In `RelativeConicArcs.AMELU.StabilizerDictionary`,
  `RelativeConicArcs.AMELU.pauliSymplecticToDual_injective` and
  `RelativeConicArcs.AMELU.exists_pauliLabel_pairing_eq_dual` realize a
  linear functional on a label subspace by pairing with an ambient label.
- In `RelativeConicArcs.AMELU.PauliRayCorrection`, a separate orbit
  argument handles the ray conclusion of `lem:pauli-phase-correction`.
  For a nonzero joint eigenvector and a nonzero target whose outer
  product belongs to the span of those Weyl operators,
  `RelativeConicArcs.AMELU.exists_pauli_ray_of_projector_span`
  gives a product Pauli carrying the vector to a nonzero scalar
  multiple of the target.
  `RelativeConicArcs.AMELU.exists_pauli_ray_of_axis_transport`
  obtains the eigenrelations for a nonzero image under a specified
  lift from source eigenrelations and axis transport up to scalars.
  `RelativeConicArcs.AMELU.pauli_transversal_spans` gives spanning
  for representatives modulo joint eigenlabels.
  `RelativeConicArcs.AMELU.existsUnique_half_pauli_ray` gives a
  unique correcting label on a prescribed half when the eigenlabels
  project onto the complementary half.
  `RelativeConicArcs.AMELU.AdditiveStabilizerProjector.projects_off_half`
  derives this projection from the AME rank data.
  `RelativeConicArcs.AMELU.existsUnique_half_pauli_ray_of_axis_transport`
  combines these results for the specified lift.
  `RelativeConicArcs.AMELU.smaller_support_misses_pauli_ray` shows
  that every smaller prescribed set misses some ray in the Pauli orbit
  of any nonzero vector.
- In `RelativeConicArcs.AMELU.StabilizerPauliCorrection`, both states
  carry the rank, support and marginal expansion data of
  `RelativeConicArcs.AMELU.AdditiveStabilizerState`.
  `RelativeConicArcs.AMELU.AdditiveStabilizerState.outer_mem_weyl_span`
  uses the full marginal to supply the target span.
  `RelativeConicArcs.AMELU.AdditiveStabilizerState.state_ne_zero`
  uses the identity coefficient.
  `RelativeConicArcs.AMELU.AdditiveStabilizerState.label_eigen`
  recovers the source eigenrelations from the marginal coefficients
  and the absence of small nonzero stabilizer labels.
  `RelativeConicArcs.AMELU.AdditiveStabilizerState.unique_correction_of_matched_lift`
  gives the unique correcting label on any prescribed half for an
  injective operator intertwining every target axis with a source axis
  up to a scalar. This still requires a matched lift. Constructing the
  state data from bare physical assumptions, the character algorithm
  and selection of a nearby lift remain separate.
- In `RelativeConicArcs.AMELU.EncoderTransversal`,
  `RelativeConicArcs.AMELU.EncoderConversionInputs` assumes two linear
  MDS codes, unitary factors and a normalized Choi conversion.
  `RelativeConicArcs.AMELU.encoderConversion_inverseTranspose_chosenLeg`
  gives the orientation of the input leg.
  `RelativeConicArcs.AMELU.encoderConversion_logical_and_physical_isClifford`
  gives logical and physical Cliffordness for these inputs. The general
  additive stabilizer encoder statement `cor:transversal-clifford` has
  broader hypotheses.

## Two-uniform and quantitative arguments

The following three modules cover the algebra underlying
`lem:local-generator-isometry` and the continuous-symmetry argument.

| Module | Declaration | Conclusion |
|---|---|---|
| `RelativeConicArcs.AMELU.TwoUniformIsometry` | `RelativeConicArcs.AMELU.Multipartite.stateInner_localGeneratorSum_mulVec` | Polarized second moment on a two-uniform state |
| `RelativeConicArcs.AMELU.LocalGeneratorDecomposition` | `RelativeConicArcs.AMELU.Multipartite.tensorOperator_exp_eq_exp_traceless_add_scalar` | The product of exponentials separates the traceless generator sum and scalar part |
| `RelativeConicArcs.AMELU.TwoUniformProductSymmetry` | `RelativeConicArcs.AMELU.Multipartite.tracelessPart_eq_zero_of_productUnitary_ray_invariant` | The traceless parts vanish for a one-parameter product group preserving the ray |

The topological and quantitative conclusions in Appendix B require
additional arguments.

**Exact-base transport.** In `RelativeConicArcs.AMELU.RelativeIntertwinerDecomposition`,
`RelativeConicArcs.AMELU.Multipartite.rayIntertwiner_eigenvalue`,
`RelativeConicArcs.AMELU.Multipartite.intertwinerDefectSq_intertwiner_mul`
and `RelativeConicArcs.AMELU.Multipartite.IsRayIntertwiner.mul_symmetry`
support `RelativeConicArcs.AMELU.Multipartite.relative_approximate_decomposition`.
For normalized states, this last theorem requires a unitary product base
that intertwines the two rays, a one-state decomposition input and squared
defect strictly below its supplied threshold. The output retains the input
coefficient in the squared Frobenius estimate. For
`cor:relative-intertwiner-rounding` the manuscript supplies the cleaning
and Fourier estimates, including the 8ε commutator bound, cleaning radius
and π√q ε generator budget. It also supplies the robust compatibility and
logical deductions. `thm:uniform-transport` must find an exact Clifford
without a supplied base, even at ε = 1/4.

**Encoded error.** In `RelativeConicArcs.AMELU.EncodedPhaseResidual`,
`RelativeConicArcs.AMELU.norm_phaseResidual_le_generator` bounds the
spectral phase residual by the generator.
`RelativeConicArcs.AMELU.opNorm_encodedPhaseResidual_le_of_scalar_gram`
requires the compressed generator Gram operator to equal c² times the
identity for c ≥ 0.
`RelativeConicArcs.AMELU.singularValue_leakage_sandwich` compares the
finite sums for numbers in [0,1]. For `cor:average-leakage-rounding`
the polar optimization, Choi lift, exact branch selection, physical
Gram identity and four-party bound remain manuscript arguments. These
inputs do not establish `cor:uniform-encoder` or `thm:path-barrier`.

## Release and audit scope

`release/verify_release.py` names four roots for the 86-file formal
companion in `release/RELEASE-MANIFEST.json`.

- `RelativeConicArcs.Gates.AMELUAggregate` and
  `RelativeConicArcs.Gates.AMELUAggregateAxioms` include the exact
  rigidity, conditional Pauli correction and atlas results alongside results for
  `mds_css_transversal_groups`.
- `RelativeConicArcs.Gates.AMELUTwoUniformRigidity` and
  `RelativeConicArcs.Gates.AMELUTwoUniformRigidityAxioms` cover the
  two-uniform and quantitative modules.

The existing declaration audit under Lean `v4.32.0-rc1` reported only
`propext`, `Classical.choice` and `Quot.sound`. The supplied structures
and estimates are hypotheses in the types. Axiom lists cannot establish
that these hypotheses follow from the manuscript assumptions. The
manifest identifies the source files. The refreshed aggregate audit
matched all 196 registered declarations. The separate two-uniform
roots are unchanged. The physical ray step described in Appendix D
remains open at the manuscript’s level of generality.
