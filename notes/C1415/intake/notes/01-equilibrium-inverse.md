# Equilibrium inference in switching-transitive oscillator networks

## 1. Exact theorem

Let C be a symmetric zero-diagonal sign matrix, n vertices, M = n(n−1)/2. Define the XY energy E_C(θ) = −W_C(θ), W_C = Σ_{i<j} C_ij cos(θ_i−θ_j). Let R_ij = E_μ cos(θ_i−θ_j) (R_ii = 1). Suppose the law μ is invariant under a signed permutation group preserving C whose underlying permutation action is transitive on unordered pairs. The signed actions permute angles and add π at sign-flipped coordinates. For each action g with signs d_i and permutation π,

    C_{π(i),π(j)} = d_i d_j C_ij,
    R_{π(i),π(j)} = d_i d_j R_ij.

Thus C_ij R_ij is constant on off-diagonal pairs, and

    R = I + α C,      α = E_μ W_C / M.

This theorem does not require a conference condition; that condition supplies a rich specific family. It also holds for signed-transitive orbit decompositions with one coefficient per edge orbit. Without pair transitivity, individual edge coefficients need not agree.

For the Gibbs measure μ_β ∝ exp(β W_C) on the phase torus with Haar base measure, invariance follows from invariance of W and Haar measure. At β=0, E W=0. Differentiation of the bounded integral gives d E W / dβ = Var_β W > 0: W is nonconstant (its distinct Fourier frequencies have nonzero coefficients) and the Gibbs density is strictly positive. Hence α>0 for every β>0. Consequently **sign R_ij = C_ij for every off-diagonal edge at every positive inverse temperature**, without taking a low-noise limit. At β=0 there is no edge signal. For negative β the sign reverses. Energy-shell invariant laws satisfy α=w/M conditional on W=w. Continuous shells require a specified invariant conditional measure; finite grid shells are uniform and unambiguous.

## 2. Why Paley matrices satisfy the hypothesis

Let q≡1 mod 4 be an odd prime power and χ the quadratic character of F_q. Index vertices by P¹(F_q), with homogeneous representatives v∞=(1,0), v_x=(x,1). Define C_ij=χ(det(v_i,v_j)), diagonal zero. Since χ(−1)=1 this is the standard symmetric Paley conference matrix, normalized at ∞. If g∈SL₂(F_q), write g v_i=a_i v_{π(i)}. Determinant preservation yields C_{π(i),π(j)}=χ(a_i)χ(a_j)C_ij. This gives signed symmetry lifts. The projective action is 2-transitive: it is transitive (translations and inversion) and its stabilizer of ∞ contains all translations of F_q. All unordered edges belong to one orbit. Global −I acts only by a common phase shift when relevant. Arbitrary signed/permuted copies inherit the property.

This is a symmetry proof, not a special Gaussian or high-temperature approximation. Similar symmetry arguments are common in equilibrium physics; the literature audit has not yet established whether this exact inverse statement has appeared.

## 3. Ground-state consequences

For square q=s², the construction in note 02 supplies unit-modulus vectors in E_+(C), reaching W=ns/2, the spectral maximum. As β→∞, α→(ns/2)/M=1/s. This holds without classifying all ground states or proving a metastability theorem. For order 10, the equal-weight six binary states give the same matrix R=I+C/3, and the 30 explicitly constructed order-26 binary states, as well as the full 130-state set, give R=I+C/5. Hence the labelled equilibrium correlations alone recover C; observing arc supports for both polarities is unnecessarily demanding.

An alternative exact witness: if the observed ground vectors span the whole positive eigenspace, C=s(2P_+−I), where P_+ is the projection onto their span. For binary vectors this is real linear algebra; complex vectors require complex span of the complexified E_+. Full rank can be checked. This route does not require equal masses but does require sufficient coverage and exact ground membership.

## 4. A cheap maximum-likelihood certificate

Fix a signed-permutation orbit O of an exemplar C₀. All C∈O have the same partition function Z_C(β), by change of variables. For N independent Gibbs samples the log likelihood at fixed β>0, apart from common constants, is βN Σ_{i<j} C_ij Rhat_ij. Let D have off-diagonal entries sign(Rhat_ij), with arbitrary choices at zeros. If D∈O, then it maximizes the objective over the orbit: each term already has its coordinatewise maximum. If none are zero, D is the unique maximizer as a labelled matrix. If membership fails, the sign matrix is only an infeasible relaxation, not a certified MLE. Its objective is still an upper bound; any feasible candidate yields a gap certificate. The certificate is also valid for each fixed positive β if β is unknown; existence or uniqueness of a joint finite-temperature MLE requires further conditions. Membership in a fixed orbit can be more expensive than checking D²=(n−1)I; that equation does not prove Paley-orbit membership in general. Use known uniqueness/classification only at justified orders or a signed isomorphism witness.

For iid samples, each C_ij cos(θ_i−θ_j) is in [−1,1] with mean α. Hoeffding + union bound gives

    Pr(any wrong or tied edge) ≤ M exp(−N α²/2).

For ideal order-10 ground-state samples α=1/3, N≥ceil(18 log(45/δ)) suffices for failure probability δ; e.g. 123 samples for δ=.05. This is a conservative bound, not a sharp sample complexity or a time-series guarantee. At high temperature α→0; no uniform sample bound independent of β. Unknown labelled phase reference yields only the corresponding gauge class. A single trajectory may have very large correlation time; asymptotic stationary finite-dimensional convergence alone does not justify iid estimates.

## 5. Red-team controls and next experiments

- Breaking symmetry: in the order-10 binary ensemble weight one of the six states 6/11 and each other state 1/11. Then every pair correlation sign equals that of the dominant rank-one balanced signing, not C; exact test produces 15 incorrect edges. Ground-state support alone does not suffice for naive correlation inference.
- Perturbed energy, external fields, unequal couplings, unknown phase offsets, nonstationary data all require new hypotheses. In particular the metastability paper's tilted weights generally break symmetry.
- At finite sample size test sign estimate vs constrained orbit MLE and general inverse XY regularized estimators. Use exact synthetic phase-grid distributions for verification, and correlated continuous diffusion only as a separate simulation benchmark.
- Work out symmetry-orbit covariance and concentration with a mixing-time or effective-sample bound; assess statistical efficiency, not just identifiability. The true log likelihood over an orbit is linear in empirical pair correlations, but sufficiency of its signs alone is not asserted.
- Perturbed model: if a total-variation error η to a symmetric Gibbs law is rigorously known, |R'−R|≤2η entrywise, hence sign recovery if 2η<α. This is a conservative robustness criterion. Derive meaningful η or direct score perturbation bounds before claiming applicability to physical systems.

## 6. Exact tests

`code/equilibrium.py` enumerates four-phase clock configurations with common rotation fixed at ∞. Every occupied shell obeys the integer identity M Σ_shell cos = W · count(shell) · C_ij at order 6 (1024 configs, 9 shells) and order 10 (262144 configs, 21 shells). The biased ensemble counterexample is checked exactly. These tests are not a simulation of the continuous model; the all-temperature proof above covers that model. Results in `results/equilibrium.json`.

## 7. Priority gate

Search inverse XY/Ising, signed automorphism switching and group-invariant correlation matrices for the exact theorem; symmetry and constant partition functions individually are elementary. A publishable contribution should offer a compelling class, inference/robustness consequences or novel experimental protocol, not label basic representation-theoretic invariance a new method. See `LITERATURE_AUDIT.md`.
