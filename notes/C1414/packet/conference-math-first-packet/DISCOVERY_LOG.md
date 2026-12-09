# Discovery / mystery log

This log records actual findings and changes of assessment from this review, rather than presenting conjectural experiments as completed.

## D1. Crystallographic equation is exactly the conference matrix

The initial question was whether the earlier quasicrystal reference merely used the same golden eigenvalues. Reconstructing the 2025 paper's Eq. (3) from its displayed coefficients gave a symmetric zero-diagonal sign matrix after multiplying by two and subtracting I. Its square is 5I. The exact signed-permutation match (code and result included) establishes a literal prior operator. This makes the attribution revision more than a vague cross-disciplinary analogy.

**Unexpected consequence:** the earlier packet's lattice result at n=6 can be put in much stronger context; the mathematical contribution must be scoped to the all-order statement and recovered marking, not the isolated golden lattice.

## D2. The modular classification was already attributed

The live Chordal manuscript's extension proposition explicitly points to Bleher (2002), §3.3; the conclusion also separates the module classification from the sign marking. The previous discussion had treated this as a new potential omission. Corrected: abstract module classification is already credited. Confirm the exact bibliography resolution and refine positioning rather than making a redundant concession.

## D3. Rauschning–Slodowy supplies an even closer bridge

A search for integral/modular icosahedral representations uncovered the 2002 paper describing the signed antipodal carrier on a conjugacy class of 5-cycles. The inspected pages give the square-five adjacency operator and golden-conjugate representations. The squaring map between the two classes suggested an exact sign comparison. Enumerating the 60 permutations and paired elements verifies that the two matched adjacency matrices are opposites. This is an unexpectedly direct classical realization of sign exchange. It may connect the finite-field carrier and rational geometry more tightly than the crystallographic reference alone. The residual chordal-line torsor is not thereby identified with the sign torsor.

**Open:** does the literature already state the exact mod-two marking in the same carrier, or is it a simple consequence of a classical integral identification? Search this before any priority assertion.

## D4. The quantum interpretation needed a correction

Equal squared complementary spectra do not imply equal oriented eigenvalue lists of the principal blocks. The n=6 exact check returns λ³−3λ±2, two distinct spectra. Their occupation probabilities are complementary, so the unordered many-body density spectra and entropies still agree. This suggests focusing on what a particle-hole-invariant measurement can actually recover.

Summing all-empty and all-full probabilities cancels odd determinants automatically. The remaining four-site coefficient is exactly the alignment bit. This gives a useful simple measurement model for the existing reconstruction theorem. The order-six negative control is decisive: all those events are zero at half filling. The statistical margin shrinks like q⁻², however, yielding a conservative q⁴ sample bound. A promising exact identity is not automatically a practical inference algorithm.

## D5. Magnetic sector projection can be certified quantitatively

The block decomposition is immediate after separating antipodes. The more useful question was whether this is a genuine reduction of global ground states rather than a chosen ansatz. The strict spectral gap gives an explicit residual bound and a perturbation estimate, provided three spin dimensions are available. The rank-three frame supplies an exact feasible optimum. A radial anisotropy special case then attains both upper bounds simultaneously. This does not fit all whirling states, so it is a conditional result rather than an explanation of an observed alloy. The literature already contains extensive icosahedral magnetic theory; actual material relevance is the go/no-go test.

## D6. Schur products provide a finite detector, but not a full integrability criterion

The quartic expansion points to the same coordinatewise multiplication language as the code papers. Allowing a curved path does not cancel a nonzero second-order real obstruction with an imaginary acceleration term. However, vanishing of that obstruction is only necessary. The stronger condition that all coordinatewise powers remain in the eigenspace is equivalent to indicator partitions by interpolation. This is a finite and inexpensive detector of straight trajectories. At order ten it independently gives five size-four cuts and their complements at each binary vertex. The support size bound predicts a hard upper bound on straight-phase torus dimension at square orders; it does not classify higher-dimensional curved strata. The main unresolved issue is their effect on singular Gibbs mass and capacities.

## D7. The dense signed interaction is actually a convolution

Following the finite-field definition, rather than treating the matrix as dense, exposes a standard FFT kernel. The same kernel handles energy, gradients and Hessian-vector products. Tested at five square orders through 170 spins; agreement with direct computation is at ordinary float64 roundoff scale. This is established transform mathematics, but a useful example of the Ergodis semantic compilation agenda. No timing or GPU claim is made. It removes a potential practical obstacle for larger finite-order experiments; the remaining obstacle is scientific equilibration and analysis.

## D8. A natural material has the six-axis phason modulation

The 2025 synchrotron study of meteoritic icosahedrite reports six fivefold-axis waves polarized in perpendicular space. This is a more concrete dataset target than generic talk about quasicrystal dynamics. It is static structural evidence. Determining kinetics or entropy from it alone would be unjustified. The arithmetic separation bound gives one cheap indexing criterion if an internal cutoff can be justified; without such a cutoff the dense module defeats uniqueness.

## Remaining mysteries

- Which of the order-26 ground-state strata dominate at low temperature, and does the effective motion remain discrete or involve higher-dimensional diffusion?
- How far does the classical crystallographic literature already identify the integral binary heart and sign marking in exactly the recovered carrier?
- Is unsigned tomography measurably advantageous in a realistic limited-observation setting, despite the small probability gap?
- Are there magnetic clusters with published parameters comfortably inside the odd-sector spectral regime and a significant gap relative to anisotropy/distortion?
- Does a Paley family display a thermodynamic phenomenon distinct from existing deterministic orthogonal models? This is an open research question, not evidence for one.
- Can the same certificate-driven architecture discover reductions in an independently specified physical system, rather than requiring a human to supply its geometry?

## Mathematics-first follow-up — actual findings from the second audit

**D9. A closer algebraic precedent.** Kummer–Vinzant §5 explicitly addresses reciprocal intersections of complementary-dimensional spaces and the fiber identity. That removed the reciprocal formulation as an independent novelty target. The exceptional diagonal fiber remains a potentially substantial problem. The generic theorem concerns image equations, not the component classification we need.

**D10. The order-ten Gram slice is unexpectedly simple.** Six binary Grams form an affine basis. The signed binary vectors themselves form a regular simplex, so the entire rank problem becomes the restriction of a diagonal form to a hyperplane. The squarefree minor identity yields exact rank-three strata as well as the old real rank-two graph. Negative control: the full PSD face is not the simplex, because some negative coefficients are allowed.

**D11. Counting supports rather than solving nonlinear equations.** A binary eigenvector encodes every possible block support relative to a chosen binary point. Exact-cover recursion on 259 nonempty candidates at order 26 avoids nonlinear optimization. The maximal partition table was unexpectedly small: 30 two-block, 36 three-block, 20 four-block partitions per point. All counts checked at all 130 points.

**D12. Local rank certificates distinguish whole components from embedded tori.** A modular rank lower bound at rational block coordinates is enough to certify smoothness when its tangent upper bound meets the dimension of the known torus. At n=26, 1D and 3D tori pass; 2D tori have tangent upper bound 3 instead. This suggested the latter lie in larger components. It is not legitimate to infer that from tangent dimension alone.

**D13. The missing dimension is an actual polygon component.** The line-direction family is an equilateral planar hexagon complexification. A quadratic elimination proves irreducibility, and a single tangent witness proves component status. The signed-projective orbit has 78 elements. Its 15 opposite-pair subtori per component match exactly the 1,170 maximal 2-tori independently found by exact cover. This gives a genuine partial component classification (2,353 distinct irreducible components), not a complete one.

**D14. The matroid is too coarse for this special fiber.** A four-coordinate uniform-matroid example changes from one solution to none under diagonal rescaling. Thus matroid degree results cannot establish the desired classification. Extra normalized realization data may be the relevant invariant.

**D15. The Schur condition detects more than straight motions.** The explicit tangent (3,5,−8,7,−7) in a binary hexagon passes the quadratic constraint but its single-line support violates straight integrability. A scaled implicit-function argument proves curved integrability. The stronger mystery is whether quadratic-zero directions can fail even curved integration.

**Remaining mathematical mysteries:** Are all components through binary points among the ones found? Are there components without binary points? Is the reciprocal scheme reduced? Can the orbit and partition counts be expressed by uniform finite-field formulas? What additional data beyond the matroid determine this fiber? How do the algebraic intersections govern real singularity types? No answer to these is claimed.
