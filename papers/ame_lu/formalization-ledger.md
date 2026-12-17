# Formalization ledger for ame_lu v0.12.0

This private record compares the statements at revision `3b2366c33` with the
formal sources in the refreshed release manifest.
`formal-statement-adequacy.md` gives the module and declaration names,
hypotheses and limits of the correspondences below. The new ray correction results
concern exact conversion under explicit assumptions.

## Uniform conversion and path results

The introduction's `thm:quantitative-rounding` is the conclusion proved by
`thm:uniform-transport`. It asks for an exact product Clifford between two
stabilizer AME states given a product unitary with defect ε ≤ 1/4. For
m ≥ 2 and any prime power q, the largest local chord must be at most ε
and the squared chords must sum to at most 4ε²/3. The exact intertwiner
is an output. The existing relative decomposition takes one as input.
The uniform theorem, its orbit gap and the sharp chart in `thm:sharp-chart`
have manuscript proofs only.

The same boundary applies to the following consequences and extensions.

- `cor:uniform-encoder` permits distinct codes and leakage ℓ ≤ 1/32. It
  produces an exact physical and logical Clifford conversion with error
  at most π√(2ℓ/3) for m ≥ 3 and π√(2ℓ) for m = 2. The scalar inequalities
  in the older cleaning argument do not supply this conversion.
- The marginal deductions and `prop:output-tests` have manuscript proofs.
- `prop:endpoint-separation` and `thm:path-barrier` concern a fixed code
  with an AME Choi state. The endpoints of a continuous product path are
  exact and their relative physical unitary is nonscalar. Their logical
  actions may agree. The lower bound max{1/4, 1 − (55/24)(16/25)ᵐ}
  on peak leakage and the separate stabilizer criterion in
  `cor:leakage-components` have manuscript proofs only.

## Exact rigidity and recognition

| Manuscript statements | Existing formal argument | Manuscript contribution |
|---|---|---|
| `prop:stabilizer-ame-support`, `lem:diagonal-axes`, `prop:full-weyl-marginal`, `cor:full-weyl-cover` | The support calculation gives local bijectivity under rank and support assumptions. The diagonal tensor calculation detects coordinate axes. | Derive the physical support data from stabilizer lifts and AME reductions. Apply the axis criterion to the full marginal and cover. |
| `prop:marginal-axes`, `thm:lu-lc-rigidity` | Given projector data and the marginal Weyl expansion, the formal argument diagonalizes the reindexed marginal, transports it under a global product action and obtains Clifford factors. It includes fixed parties and a supplied relabelled state. | Establish those data for the concrete states and relabelling. The standalone marginal proposition assumes only marginal transport. |
| `thm:atlas-classification`, `lem:pauli-phase-correction` | The profile gives minimum-support generation and transition maps. Separate arguments give the abstract holonomy centralizer and realize linear functionals by symplectic pairing. For additive AME state data, the marginal expansion and support conditions give the eigenrelations and target span. An injective lift matching the axes admits a unique correcting label on each prescribed half. Every smaller prescribed set misses some orbit ray. | Relate atlas equivalence to global labels, derive the state data and matching lift from the physical assumptions, justify the character algorithm, and derive the symmetry exact sequence and prime-field identification. |
| `cor:transversal-clifford` | For the specified linear MDS code inputs and Choi conversion, the inverse-transpose orientation leads to Cliffordness on both logical and physical legs. | The encoder statement for general additive stabilizer Choi states requires the broader physical argument. |

The systematic half-set description, finite recognition and its fast
prime-field arithmetic and bit bounds in `cor:fast-prime-recognition`
remain manuscript results. Exhaustive
oracles test finite implementation domains. They cannot certify recognition
in general, determinant normalization or the AME promise. The local
endomorphism algebra, five types, `thm:low-party-endomorphisms` and
module applications also have manuscript proofs only. The abstract centralizer
does not establish these identifications.

## Cleaning, stability and marginal tests

- The two-uniform calculation covers generator splitting, a single
  exponential, the polarized second moment and the exclusion of nonscalar
  continuous product symmetries. Topological finiteness and quantitative
  local stability, including the quadratic constants, are manuscript results.
- For `cor:relative-intertwiner-rounding` the exact base and the one-state
  estimate are supplied. Transport preserves the supplied threshold and
  coefficient. The paper proves `lem:quantitative-cleaning-commutator`,
  `lem:nested-weyl-rounding`, the overlap gap, balanced-cut estimate,
  branch selection and residual stability. It also supplies the constants
  in `thm:cleaning-global-rounding`, the compatibility argument in
  `prop:robust-linear-atlas` and `cor:logical-clifford-rounding`.
- For `cor:average-leakage-rounding` the formal steps compare finite sums
  and bound the encoded residual given a scalar compressed Gram identity.
  The manuscript derives the identity from AME marginals and supplies
  the polar optimization, Choi lift, exact branch and four-party estimate.
- The spectral-chart obstruction `prop:spectral-chart-obstruction`,
  length bound, independent sampling prescription, marginal certification
  and stochastic conversion have manuscript proofs only. The same applies
  to `prop:complementary-marginal-tests`, `cor:marginal-certified-rounding`,
  `prop:weighted-marginal-tests` and `prop:universal-marginal-verification`.

## Release boundary

`release/verify_release.py` selects both the mixed exact-rigidity aggregate
and the two-uniform quantitative gate, each with its axiom root. The
former also covers `mds_css_transversal_groups`. The manifest pins the
shared source closure. Appendix D describes the mathematical scope and
the lack of a self-contained replay in the paper distribution. The exact
roots and the distinction between source identity and checking are in
`formal-statement-adequacy.md`.
