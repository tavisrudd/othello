# Conference matrices in geometry, matter and inference — mathematics-first edition

**Updated research packet, 9 December 2026.** This edition retains the complete earlier physical-connections packet and adds a mathematics-first programme, targeted literature audit, proofs and an exact component calculation. It supersedes the earlier ranking of the research workstreams, not the previous attribution recommendations.

## Start here: primary mathematical research

The recommended next paper is **Reciprocal Self-Intersections and Rank Strata of Conference Eigenspaces**, independently of physical applications. A literature check found a direct antecedent for the reciprocal/Hadamard formulation in Kummer–Vinzant (2019), §5. The actual target is the special excess-dimensional fiber, not novelty for that formulation or for the elliptope.

| New entry point | Purpose |
|---|---|
| `notes/05-reciprocal-rank-strata.md` | Self-contained proofs, exact finite results, counterexamples and unresolved questions |
| `MATH_FIRST_LITERATURE.md` | New claim-level audit, source links and inspection levels, closest precedents and open checks |
| `MATH_FIRST_AGENDA.md` | Mathematics-first papers, uniform theorem targets, Ergodis and venue strategy |
| `MATH_FIRST_AGENT_TASKS.md` | Independent proof, computation, literature, and completeness tasks |
| `code/check_reciprocal.py` | Exact binary, support partition, orbit and tangent-rank checks |
| `code/paley_base.py` | Reused Paley construction and meet-in-middle census from earlier packet |
| `results/reciprocal.json` | Machine-readable output |

### What has changed mathematically

- **n=10:** full complex reciprocal self-intersection is 15 punctured projective lines; the determinantal rank≤1,2,3 schemes in the affine Gram slice are respectively six points, fifteen lines and twenty planes, with squarefree ideals. This strengthens the existing real phase classification, which must be credited.
- **n=26:** at least **2,353 irreducible components** of the reduced complex reciprocal variety, consisting of 1,950 one-dimensional tori, 325 three-dimensional tori, and 78 non-toric three-dimensional polygon components. All 1,170 maximal two-tori through binary points belong to the latter family. Exact counts and tangent witnesses support component status, not global coverage. The 130 binary points themselves are known combinatorics.
- **General setup:** exact affine dimension and rank-two correspondence (standard machinery), partition certificates for tori, and two negative controls: abstract matroid insufficiency and a curved integrable tangent that is not a straight trajectory.

The primary release gate is a mathematical theorem with independent proof and attribution. Complete decomposition at n=26, uniform higher-order theorems and publication novelty remain open. Do not delay the algebraic paper for physical validation or stochastic analysis. Do not present this packet as a novel journal-ready proof without independent agent review.

The remainder below is the previous packet overview. Its physical and priority directions are preserved; use the new math-first agenda for sequencing.

---

**Revision and research packet for the agent team — 9 December 2026**

This packet consolidates the two immediately preceding discussions: (i) the possible scientific and theoretical reach of the conference/Clebsch programme, and (ii) priority and attribution risks arising from those connections. It adds a targeted literature check, exact cross-identifications, three worked research directions, and an Ergodis implementation agenda. It supplements, rather than replaces, the earlier `conference-noise-revision-packet` and `strogatz-connections-packet`.

## Executive decision

- **P0: revise Chordal and Conference Cubics.** Attribute the order-six crystallographic lattice classification and golden scaling operator explicitly. The paper's general symmetric-conference saturation result and its marked reconstruction theorem are logically distinct. Credit the known module classification, which the current manuscript already does through Bleher (2002). Add Rauschning–Slodowy (2002): their antipodal icosahedral module and adjacency operator are very close prior art, and this packet establishes an explicit bridge to conference sign exchange.
- **P1: contextualize Clebsch Passages, Balanced Cuts, the six-axis cubic pencil and Conference Noise Metastability.** No competing theorem located that requires retracting their central claims. Add appropriately scoped citations; avoid promoting classical linear algebra to novelty.
- **New work:** (1) rank-stratified and Schur-product ground-state geometry, including order 26; (2) exact magnetic-cluster reduction with robust bounds and comparison to actual material parameters; (3) unsigned particle-count tomography using aligned four-sets; (4) quasicrystal indexing and phason data; (5) Paley transform kernels for large-system experiments; (6) a longer-term theory of algebra-to-dynamics compilation and deterministic orthogonal thermodynamics.

## Important refinements to the discussion

1. The crystallographic lattices and inflation operators are established, not prospective discoveries. Direct and reciprocal lattices interchange face- and body-centred types; normalizations must be stated. A mathematical Bravais type need not be a material known to exist.
2. The new exact calculation based on Rauschning–Slodowy's construction shows that identifying opposite conjugacy classes by squaring exchanges their signed adjacency operators B and −B. Combined with elementary golden arithmetic, this strengthens the priority case for treating the unmarked six-axis arithmetic and sign swap as classical or direct consequences of known structure. It does not identify the chordal residual C₂-torsor with the separate conference-sign torsor.
3. The order-six free-fermion single-particle occupation eigenvalues are not identical for every cut: there are two complementary spectra. The unordered many-body reduced-density-matrix spectrum and all Rényi entropies agree. This is the relevant distinction between oriented and particle-hole-invariant observations.
4. The twelve-spin magnetic reduction is an exact restricted Hamiltonian, not automatic dynamical confinement or a prediction for a specific alloy. It becomes an exact ground-state statement in an explicit spectral regime. Generic anisotropy, exchange distortion and spin dynamics need separate treatment.
5. Flat interaction spectra do not prove a spin-glass transition. The order-26 ground-state landscape is not a regular arc network. No extrapolation of the existing metastability theorem is justified until the required singular geometry and mass/capacity estimates are established.

## Contents and reading order

| File | Purpose |
|---|---|
| `PAPER_RECOMMENDATIONS.md` | Specific revisions, nonclaims and acceptance tests by existing paper |
| `LITERATURE_AUDIT.md` | Claim-level priority assessment and source links; open comparisons |
| `patches/paragraphs.md` | Draft insertion text and bibliography instructions |
| `notes/01-golden-lattices.md` | Exact golden operator, conjugacy-class sign exchange, mod-two check, diffraction research |
| `notes/02-spin-geometry.md` | Magnetic sector reduction, robustness, SDP rank strata, Schur-product obstruction |
| `notes/03-unsigned-tomography.md` | Exact particle-hole-invariant counting observable, sample bound, corrections and research design |
| `notes/04-paley-kernels-and-physics.md` | FFT matvec/gradient/Hessian kernel, deterministic spin glasses, geometry-to-dynamics compiler |
| `RESEARCH_AGENDA.md` | Ranked proposals and go/no-go tests, including scientific ceiling and physical experiments |
| `AGENT_TASKS.md` | Separate editorial, proof, literature, experiment and release workstreams |
| `DISCOVERY_LOG.md` | Actual unexpected findings and negative controls from this review |
| `VERIFICATION.md` | Reproducibility, trust boundaries and unresolved questions |
| `code/`, `results/` | Three runnable experiments and their outputs |

Start with the priority revisions. New research notes are deliberately separate and must not be inserted as established novel results. No repositories have been edited. No release should claim a blanket novelty clearance.
