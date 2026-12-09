# Mathematics-first development plan

**Supersedes the ordering of the earlier physical agenda.** Keep the old notes, audits and publication corrections. No physics collaborator, material validation or stochastic theorem is a prerequisite for the first paper.

## Paper A (primary): Reciprocal self-intersections and rank strata of conference eigenspaces

Alternative titles: *Low-rank correlation varieties of Paley conference matrices*; *Mixed-dimensional Hadamard fibers from conference matrices*. Avoid making the title sound like a new general theory of reciprocal spaces until the uniform results justify it.

Core results already derived in `notes/05-reciprocal-rank-strata.md`:

- general dimension formula and elementary rank-two correspondence, explicitly attributed;
- complete n=10 complex line arrangement and squarefree ideals for rank≤1,2,3;
- n=26 exact binary-partition enumeration with 1,950 one-dimensional and 325 three-dimensional toric components, 78 irreducible polygon components, and all 1,170 maximal binary 2-tori embedded in those polygon components;
- matroid-insufficiency example and explicit Schur-zero curved tangent;
- binary Gram span and qualitative difference between the rank-two extreme points at orders 10 and 26.

The mathematical object is independently meaningful: a special fiber of a Hadamard map, exceptional linear section of a reciprocal plane, and determinantal section of a known elliptope face. Establish these three equivalent viewpoints before mentioning phase oscillators. Novelty is conditional on specialist audit. Do not claim complete order-26 decomposition from the current lower bound.

### Workstream 1 — certify and extend the finite result (first)

1. Independent agent rederive every theorem in note 05. Re-run exact checker; implement separate enumeration with different data structures and preferably an independent CAS. Export explicit representatives of each component type, hashes and rank certificates or pivots. Add small adversarial controls (rescaled uniform matroid, perturbed C, incorrect signed permutation, incorrect partitions). Avoid trusting the earlier binary census as a black box; current script reconstructs it.
2. Verify scheme-level low-rank ideals at n=10 via minor identities, not numerical algebra. Consider whether the full reciprocal intersection scheme is reduced; do not infer from its reduced line arrangement. Determine projective closure boundary and Hilbert polynomial.
3. Map all intersections among known n=26 components. At binary points, compare tangent cone to union of known component tangent cones. For each known component, check intersections away from binary states. Use signed projective orbit reduction and supported vectors. This is much smaller than testing arbitrary points in a 65-dimensional affine slice.
4. Attempt completeness at n=26. Use a 12-variable affine chart of E (fix apex) and Laurent equations M z^{-1}=0. Saturate at product of coordinates. Alternative: use 26 linear diagonal constraints in Sym_13 and 3×3 minors, exploit known binary Gram span to choose coordinates. Try primary decomposition over characteristic zero; modular computation is discovery only unless accompanied by a lifting/flatness argument. A complete result requires a coverage certificate, not merely finding further smooth witnesses. First aim to show all components meeting binary points are among the current list; then address components disjoint from binary points. Track any embedded components separately. Lower-bound theorem remains valid even if new components appear.
5. Determine real component structure under [z]↦[bar(z)^{-1}]. The complex torus components have full-dimensional unitary real forms; the polygon components contain ordinary planar hexagon spaces. Intersections and physical connectedness must be established, not inferred from complex dimension.

**Go/no-go:** if global decomposition is intractable, aim for a clean proven classification of toric components meeting binary points and a theorem on the polygon components. A mixed-dimensional component lower bound with explicit incidence is already a stronger result than the previous proposed case study; don't wait indefinitely for the full variety.

### Workstream 2 — general algebraic theorem (highest ceiling)

- Generalize the block-torus characterization to arbitrary translated subtori (not just through binary points), using both supported vector and supported reciprocal vector. Explore equivalence to Schur algebra/decomposable code invariants. Classify maximum-support partitions for square Paley orders s=7,9,11 using finite field geometry, not blind full 2^n binary enumeration. At equality support = s+1, classify switched cliques using established Paley maximum-clique results. Test maximum attainable torus dimension against s−2 upper bound. The bound is sharp at s=3,5 in the current census; do not assume for all s.
- Generalize polygon components: for each odd s, the single-direction family is Σu=Σu^{-1}=1, and expected dimension s−2. Analyze irreducibility and rank of the ambient tangent at a rational seed (choose one 1 and opposite pairs). The tangent rank may be too small for the family to be a component at larger order; that is a decisive negative control. Extend to symmetry orbits and intersection with torus strata. Identify when generic rank witness succeeds, rather than extrapolating n=26.
- For E⊂C^n retain more than its matroid: track diagonal scaling class plus marked fiber, projective realization invariants, normalized frame or products of minors. Test if the conference restriction makes a smaller invariant sufficient. Seek necessary/sufficient conditions for a Hadamard fiber to contain an irreducible component of specified dimension. Tropical/combinatorial bounds useful even when they are not exact. Compare with bi-Chow and tropical geometry, not just reciprocal plane's degree.
- Determine which quadratic Schur directions integrate, and construct a true nonintegrable quadratic-zero direction if one exists. Current curved-tangent counterexample only disproves straightness. Try a formal expansion using Schur powers, linear constraints and local algebra; obstruction can depend on corrections in higher coefficients. Compute tangent cone vs initial terms of the generators; these are not synonymous. Investigate complete-intersection normal forms, rank-one strata and intersections among toric/non-toric components.
- Seek uniform rank-stratum results or dimension gaps beyond n=10 and n=26. Evaluate existence of rank-two extreme points, maximal rank of extreme points, rank-one affine spans, and positivity vs complex solutions. Negative controls: nonsquare n−1, negative eigenspace, non-Paley symmetric conference matrices, generic subspaces of same dimension, rescaled realizations of same matroid.

### Workstream 3 — Ergodis: exact algebraic discovery primitives

Use existing finite span, support families, verified symmetry and labelled composition; new symbolic algebra admission must be explicitly implemented. A finite partition is a set-exact-cover problem with support certificates. Compile supported-eigenvector families, quotient by signed automorphisms, use branch-and-bound on support sizes and tangent dimension. Independent checker can replay every block mask and rank witness. For larger orders, try meet-in-middle and support-confined search before full enumeration. A rank lower bound modulo a verified prime is safe as a tangent upper bound; never use modular factorization alone as a characteristic-zero proof. Use arithmetic-aware scheduling and output representative orbit witnesses rather than expensive global primary decomposition where possible.

A possible general capability is to detect toric components in polynomial systems from their character-support decompositions, then verify by substitution and local rank tests. Prior art on toric cosets, sparse polynomials and algebraic subgroup translates must be audited before claiming a novel algorithm. Strong baseline: exact CAS plus known symmetries; report proof cost and runtime separately. No change to Ergodis source is made in this packet.

## Paper B (conditional): Schur-product local obstruction theory

If workstream 2 yields general theorems about curved integration, tangent cones, singularities or realization-dependent invariants, make a separate paper. If it remains conference-specific, integrate into Paper A. Pure mathematics target: characterize formal and analytic local branches of reciprocal intersections at involution-fixed binary points. The quartic energy term is an application. An interesting link to the coding/transversal-group papers is the common Schur product algebra; they are not the same theorem in different notation. Treat all field changes carefully.

## Paper C (later): singular Laplace asymptotics and effective stochastic geometry

Only after local real geometry is controlled. Analyze integrals of exp(−||P_-z||²/ε), relevant RLCT and leading coefficients, using real algebraic/analytic methods. The order-26 component census demonstrates that the low-energy variety is not merely a graph. Different strata may have different mass exponents, and some may supply paths that bypass earlier one-dimensional arcs. Do not infer a discrete Markov limit or a timescale from dimension alone. This can be a mathematical analysis/probability paper independently of experimental physics.

## Optional applications and independent prior-work edits

Existing physical packet directions remain: icosahedral magnetic sector; quasicrystal indexing; unsigned quantum tomography; FFT simulation; deterministic spin thermodynamics. Preserve the proof notes and priority boundaries. Apply old crystallographic and noise-literature edits independently. Add Raja–Ganesh comparison after full-text check. The new manuscript should cite the noise manuscript for n=10 real ground graph and explicitly state the new extension, not duplicate the earlier theorem as a new result. The existing cut-spectra paper may add a cross-reference to the tangent rank and low-rank face connection; the coding papers need only optional scoped crosslinks. The central priority of the other portfolio papers is not being reassessed here.

## Venue and submission strategy

Initial targets by mathematical result: *Algebraic Combinatorics* (structural finite geometry and uniform combinatorial components), *SIAM Journal on Applied Algebra and Geometry* (determinantal sections, exact algebraic algorithms, certified computation), or *Linear Algebra and its Applications* (conference-specific spectrahedral/rank theorem). A stronger general theory of exceptional Hadamard fibers or reciprocal intersections with genuinely new techniques could justify *Journal of Algebra*, *Journal of Algebraic Combinatorics*, *Discrete & Computational Geometry*, or more ambitious general journals. *Advances in Mathematics* is aspirational only if broad general results merit it. No promise of acceptance, and no speculation about the editorial attitudes of particular communities. Verify current author guidelines and AI policies before submitting; transparently disclose assistance and take responsibility for proofs. Keep manuscript compact, use reproducible exact evidence, and avoid relying on the speculative physical impact as the novelty argument.

## Release criteria

- Claim ledger and theorem-level attribution for every main result; no broad “new reciprocal variety” claim.
- Independent review of all math and code; proof certificate covers stated domain; exact inputs and output archive; absence of a search hit not a novelty guarantee.
- State reduced-complex vs scheme vs real loci separately. Distinguish full classification, lower bound, and conjecture. No unstated inference from rank of a sampled Jacobian to global component coverage.
- Publish a narrow theorem if the broader conjecture fails. Report failed cases in discovery log.
