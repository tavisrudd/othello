# Conference sectors in magnetic clusters and stratified spin geometry

**Status:** exact identities and conditional ground-state results. Novelty of the simple spectral reductions is not established; they have close classical precedents (Schmidt–Luban 2002, Schmidt 2017, Schröder et al. 2005). No materials-specific result is asserted.

## 1. Exact twelve-site reduction

Let v₁,…,v₆ be unit vectors along six oriented icosahedral axes, with Gram I+B/√5, B a symmetric conference matrix. The twelve sites are ±vᵢ. Use a real symmetric interaction K, maximizing F(X)=tr(XᵀKX) over rows of unit classical spins X. A usual pair-counting Hamiltonian is −F/2; this fixes the sign convention. Let J₁,J₂ be couplings at dot products +1/√5 and −1/√5, and J₃ for antipodes. These are isotropic scalar exchange coefficients; anisotropy is initially absent.

In the site order (+vᵢ, −vᵢ), put A=(11ᵀ−I+B)/2, D=(11ᵀ−I−B)/2. The blocks are

K = [[J₁A+J₂D, J₂A+J₁D+J₃I], [J₂A+J₁D+J₃I, J₁A+J₂D]].

The orthogonal even/odd decomposition diagonalizes K into

K_even=(J₁+J₂)(11ᵀ−I)+J₃I,
K_odd=(J₁−J₂)B−J₃I.

Hence the even eigenvalues are 5(J₁+J₂)+J₃ (multiplicity 1) and −(J₁+J₂)+J₃ (multiplicity 5). The odd eigenvalues are −J₃±√5(J₁−J₂), each multiplicity 3. For X=[Y;−Y], F=2tr(YᵀK_oddY), so the diagonal −J₃ is a constant on unit spins. This is the exact conference energy, up to scale and constant. It is not a claim that a full stochastic dynamics remains in the odd manifold. Deterministic gradient evolution may preserve the manifold when the full Hamiltonian and metric have the required involutive symmetry; independent site noise generally does not. Landau–Lifshitz precession is not the same as overdamped gradient diffusion.

The code symbolically verifies these identities as matrices over Z[J₁,J₂,J₃].

### Strict-sector certificate and stability

Let λ be the largest eigenvalue of K, attained only on one of its odd 3-dimensional eigenspaces; equivalently it is strictly larger than the other three sector eigenvalues. For spins of dimension r≥3, the odd eigenspace supports unit-row configurations: take an orthonormal basis for its 12-dimensional embedding and scale by 2, since its projector has diagonal 1/4. The spectral upper bound 12λ is attained. For any configuration X, with projector P onto the maximal sector and gap γ>0 to the other sectors,

12λ−F(X) ≥ γ ||(I−P)X||_F².

If K is perturbed to K+E, E symmetric, and X_E maximizes the perturbed energy, comparison with an exact ideal maximizer gives

γ ||(I−P)X_E||_F² ≤ 24||E||_op.

Proof: both X_E and the ideal maximizer have Frobenius norm √12, so their perturbation energy contributions have absolute value ≤12||E||. Subtract the two objective inequalities. An optimization residual η adds η to the bound. This is a cheap quantitative certificate of confinement to the ideal sector, not a pointwise spin-error bound or proof of perturbed metastability. For r=1 or 2 the upper bound may be unattainable, and this argument needs a realizable comparator and its energy gap.

**Radial anisotropy special case.** If the largest sector is the odd *positive B* sector in this geometric convention, the radial spin configuration S(±vᵢ)=±vᵢ simultaneously saturates the spectral bound and κ∑(S_i·v_i)²≤12κ for κ>0 (v_i is the corresponding unit radial axis). Any maximizer of their sum must saturate both. The latter implies each spin is ± its radial axis. The former implies antipodal oddness and that the signed rows of the six-axis frame span the same 3-space. If D is the associated diagonal sign matrix, D commutes with its projector: it preserves the subspace, and is orthogonal. All off-diagonal projector entries are nonzero, hence the signs are all equal. The only maximizing configurations are the two global radial orientations. This is a precise special-case result; actual measured whirling states have nonradial anisotropy and need not lie in this regime. The literature may already contain it in an equivalent form. Do not use this as proof of novelty.

### Concrete experimental workstream

Use the full spin vectors, exchange distances and anisotropy from Sato et al. (2019) and subsequent material work. Fit the three exchange parameters with uncertainty or obtain published estimates. Compute the spectral gap, projected spin weight and perturbation residual. Compare the anisotropic full 12-site model with the six-site approximation over the measured fields and temperatures. If the gap is absent or the sector bound too weak, report it. In a successful regime, investigate low-temperature modes, susceptibility and spin textures; only then derive an applicable noise model. Benchmark against existing cluster simulations and published magnetic phase diagrams.

## 2. Ground-state spectrahedra

For a symmetric conference C of order n, write q=n−1, J=C/√q and P=(I+J)/2. Unit-row spin matrices have G=XXᵀ PSD, diagonal 1, rank at most spin dimension r. The maximal normalized spectral value n is attained iff the column space is contained in im P. The unrestricted optimum G=I+J=2P is always feasible. All optimum Grams form

F_C = {G⪰0 : diag G=1, PG=G}.

If V has orthonormal columns spanning im P, G=VAVᵀ and A⪰0 with vᵢᵀ A vᵢ=1 for its rows vᵢ. This is Schmidt's additional-degeneracy/Gram framework specialized to the conference identity. Its affine dimension is bounded by m(m+1)/2−rank of the row-projector constraints (m=n/2). Its rank-r stratum describes spectral-bound attainability at spin dimension r; quotient by global O(r) to recover Grams, and distinguish the reflection quotient from SO(2) for phases.

**Order six obstruction.** Normalize the row vectors to unit wᵢ=√2 vᵢ. The six projectors wᵢwᵢᵀ have Gram (4/5)I+(1/5)11ᵀ, eigenvalues 4/5 (five times) and 2. They form a basis of Sym₃. Thus A is uniquely 2I, and F_B={I+B/√5}, of rank 3. Rank-two planar phases cannot attain the spectral bound, whereas Heisenberg spins attain it exactly. This is a cheap linear-algebraic obstruction and should be regarded as known or immediate given the tight frame. Exact Gram determinant 2048/3125 checked by code.

At order ten, binary ground states exist and the rank-two stratum contains the quadrature circles from the published manuscript. The earlier order-26 work found 130 binary states and different local tangent dimensions on the pair circles; cite the established combinatorial classification there, and do not claim that rank-two locus is only those circles or that it is an arc graph. The new question is to classify the spectrahedral rank strata, local singularities and connected components, then identify which geometries control Gibbs weights.

## 3. Schur-product obstruction and exact straight phase motions

Suppose a binary ground state attains the spectral bound, and switch so that 1 lies in E₊=im P. For z_i=e^{iθ_i}, the nonnegative energy defect in a convenient normalization is D(θ)=||P₋z||², P₋=I−P. In physical energy units restore the constant factor. For u∈E₊, coordinatewise Taylor expansion gives

D(tu) = (t⁴/4)||P₋(u⊙u)||² + O(t⁶).

Real C ensures D(tu)=D(−tu), hence no odd powers. The leading quartic is nonnegative. More generally θ=tu+t²v+O(t³) gives second-order projected residual iP₋v−P₋u²/2. Its real and imaginary parts are orthogonal, so no choice of real v removes a nonzero P₋u². This is a *necessary* quadratic obstruction to a smooth ground-state path with initial tangent u. Its vanishing alone does not establish higher-order integrability. A curved path may differ from a straight phase path; no converse is asserted.

An exact straight trajectory z(t)=exp(itu) stays in E₊ iff u^{⊙k}∈E₊ for all k≥0. If u has h distinct coordinate values, interpolation (invertible Vandermonde on those values) identifies the span of its powers of degrees 0,…,h−1 with the span of indicator vectors of its level sets. Thus an equivalent finite certificate is that every level-set indicator lies in E₊. This can be checked by exact matrix multiplication at integral-square conference orders after a binary switch. Any collection of disjoint nonempty supports partitioning the sites with indicators in E₊ yields an entire torus of independently rotating phases, of dimension (#blocks−1) modulo common rotation.

### A combinatorial bound

For n=s²+1, s an odd integer, a nonempty indicator 1_A in E₊ obeys C1_A=s1_A, hence |A|≥s+1 by the row-sum bound on its principal block. Its size is even because the sum of |A|−1 signs equals s. A partition of such supports has at most floor((s²+1)/(s+1))=s−1 blocks for s≥3. Therefore the dimension of any straight-phase torus constructed this way is at most s−2 after global rotation. The bound need not be attained. The higher-dimensional polygon spaces in the previous order-26 analysis can be curved; they are not classified by this detector.

At n=10, our exact code finds all six binary states modulo sign and all nonempty eigen-indicators at each switched state: five size-four, five complementary size-six, and the full support. Nontrivial indicator partitions have exactly two blocks, hence one rotation degree of freedom. This is consistent with the five quadrature circles at each binary vertex in the previous theorem. This is an independent finite check, not a replacement for its analytic classification.

## 4. New paper target: obstruction algebra of flat-band spin states

Construct a reusable scheme:

- Identify soft tangent subspaces by exact linear algebra. Compute the quadratic map Q(u)=P₋u², its zero variety and its rank strata. Separate straight integrable directions via indicator partitions from general analytic branches.
- At n=26 use the affine-plane coordinates and known orbital graph from the previous packet to quotient by symmetry; compute local tangent cones and higher-order obstruction ideals with symbolic elimination and certificates. At n=50 extend only if reduced computations remain tractable.
- Compare local quartic models with Moessner–Chalker, sticky-sphere singularities, existing frame and spin constraint geometry. Distinguish transverse Hessian rank, dimension of exact zero set and local singularity exponent. Singularity invariants (e.g. RLCT) give equilibrium information, not transition rates alone.
- Derive stratified Laplace masses, then capacities and local mixing. Only after controlling those quantities attempt an effective Markov or mixed discrete–continuous dynamics. For each stratum keep both equilibrium mass and relevant conductance labels.

This connects directly to the code Schur-square results, but the real quadratic obstruction is not literally the finite-field transversal-gate theorem. A productive new cross-domain problem is to find integral models of the obstruction maps, reduce at good primes, and test which algebraic certificates transfer. Prime-specific degeneracy must not be silently transported to characteristic zero.
