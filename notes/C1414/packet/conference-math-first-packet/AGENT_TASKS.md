# Agent implementation and research assignments

**Edition note:** For the new rank-stratification work, follow `MATH_FIRST_AGENT_TASKS.md` first. This file preserves the earlier physical-connections workstreams and attribution changes.


Each agent should record source commit/hash, retrieval date, theorem labels, proof status and changes in a machine-readable or Markdown claim ledger. Workstreams are separable; no speculative paper should block P0 revisions.

## A. Priority revision — Chordal (P0)

- Fetch live TeX, current literature and verification ledgers. Diff against the cited baseline.
- Independently inspect Rauschning–Slodowy pp. 688–689, Levitov–Rhyner, Zappa §3, and density-wave Eqs. 2–3. Recover full bibliographic metadata. Reproduce `check_connections.py` and `check_slodowy.py`. Verify all signed permutation and direct/reciprocal conventions.
- Insert the attribution paragraphs, adapting wording to existing claim boundaries. Keep the two C₂-torsors and lattices separate; retain proof scope. Keep Bleher credit and confirm bibliography key. Audit general symmetric-conference saturation rather than assuming the crystallographic example establishes it for arbitrary n.
- Update abstract/ledger if needed; compile, run existing verification scripts and diff theorem statements. Report whether any proof revision beyond attribution is actually required.

**Release gate:** no unqualified priority for standard six-dimensional representation, order-six lattice type, golden scaling, abstract extension classification or unmarked conjugacy. No claim the entire paper is subsumed.

## B. Cross-paper audit (P1)

- `clebsch-passages`: compare specific Rauschning–Slodowy geometry and marked incidence claims. Verify exactly what is classical and what depends on branch normalization and marked transport.
- `conference-cut-spectra`: insert optional fermion interpretation only if useful; retain squared/unoriented vs oriented spectral distinction and current frame references. Crosslink to the unsigned note without claiming ordinary DPP novelty.
- `conference-noise-metastability`: check earlier revision packet is applied; add spin/orthogonal-model references if not already present. Keep stationary finite-dimensional convergence and polynomial finite-size scope. Do not assert order-26 dynamics or physical validation.
- six-axis cubic and gluing papers: arithmetic specialist compares actual integral representation and polarization, not just dimensions. Make claim-specific edits, no speculative changes to Hodge/rationality/Chow/Selmer results.
- Portfolio overview: add a restrained physical occurrence and crosslinks after corresponding papers are updated.

## C. Spin-stratification research (highest mathematical priority)

Inputs: previous order-26 packet, code certificates, known 130-state orbital classification, current cut and noise manuscripts.

1. Compute row-projector constraint rank in exact field coordinates. Derive feasible spectrahedral face and use rank obstructions as pruning.
2. Use symmetry to reduce the binary-state neighbourhoods; compute Q(u)=P₋u², indicator partitions, tangent-cone dimension and nontrivial curved branches. Verify all claims by symbolic exact algebra, distinguishing numerical guesses. Seek higher-order obstruction counterexamples when Q vanishes but no straight path exists.
3. Establish global coverage or state explicitly partial stratification. If all strata cannot be classified, target a smaller rigorous theorem (local normal form, exact rank exclusion, singular asymptotic of a specified stratum).
4. Compare with classical spin ground-state, frame/flat-band and singular learning literature. A result about combinatorial graph orbits is not a new dynamical result.
5. Derive Laplace exponents and leading coefficients. Only attempt capacities/Markov limits after geometry and local Poincaré estimates hold. Record required further analytic hypotheses and the order of limits.

## D. Magnetic material research

- Read Sato et al. full article/supplement, Schmidt–Luban icosahedron analysis, Schröder et al. and subsequent anisotropic cluster work. Recover actual spin vectors, exchange conventions, anisotropy axes and parameters with uncertainties. Do not substitute invented values.
- Compute sector inequalities and measured/projected weights. Establish whether the ideal odd model is a good approximation with rigorous gap/residual bounds; verify spin dimension. Test symmetry breaking and inter-cluster coupling. Run negative controls where even sector dominates or the odd sector is nonattainable by planar spins.
- Decide whether a realistic prediction survives. If yes, contact domain literature/data via appropriate collaboration channels; prepare a paper with explicit model, measurements and uncertainty. Otherwise publish only a short mathematical bridge or retain an internal note.

## E. Quantum/statistical inference

- Independently verify counting identities and all assumptions. Audit unsigned DPP and counting-statistics literature. Specify whether experiment measures aggregate subset counts, full occupation snapshots, or interferometric observables.
- Implement exact ambiguity search on two-graph switching classes using observed four-set bits, modulo complement. Use branching/adaptive choice of observations and proof-producing ambiguity certificates. Compare with richer signed-moment observations; negative control n=6 and partial/noisy observations.
- Measure total sample and processing costs; compare minimax or attainable bounds to established DPP results. Only claim a computational improvement when relevant observation restriction is shared by the baseline.

## F. Quasicrystal and phason inference

- Read full crystallographic literature and actual data availability. Generate synthetic six-index peaks with correct direct/reciprocal conventions and calibrated uncertainty. Check lattice separation bound; establish an actual internal-space cutoff before using it to certify uniqueness.
- Compare conventional indexing and integer-relation methods. Quantify ambiguities from scale, sign, missing peaks, and intensities. Use bounded candidate enumeration and exact lattice invariants where justified.
- Seek Takakura et al. data or model parameters; separate static phason modulation from kinetic inference. Do not extend metastability theorem to phasons without a justified energy and dynamics.

## G. Ergodis integration and computational physics

- Prototype the Paley kernel on large orders with finite-group metadata; benchmark against optimized dense BLAS and existing FFT/GPU implementations, including actual memory cost. Test alternate permutations/switchings. Verify float error bounds or exact integer transform reconstruction when needed. Document where direct incremental updates win.
- Develop detector for hidden group convolution and signed similarity; use independently checkable proof of generated structure. Reuse existing finite-lowering and Evolve mechanisms where applicable. Do not claim a new FFT.
- Longer-term: build labelled algebraic/analytic state descriptors and a small suite of reduced physical models. Distinguish exact quotient, approximate observable-preserving quotient, and asymptotic emergent quotient. Require corresponding certificates.
- For deterministic orthogonal thermodynamics, establish independent small-size exact references, simulation equilibration diagnostics, and normalization across controls before searching for a transition. Do not infer thermodynamic glassiness from finite singular geometry.

## Reporting and publication

For each workstream deliver: (1) source and priority comparison, (2) theorem with explicit hypotheses or experiment design, (3) reproducible code and outputs, (4) counterexamples/negative results, (5) integration or publication recommendation. A claim that survives a cheap test is not necessarily novel. The default outcome when only established mathematics is recovered is a precise attribution note, not a new paper.
