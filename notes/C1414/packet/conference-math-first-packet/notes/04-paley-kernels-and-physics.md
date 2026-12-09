# Fast Paley kernels and the long-range scientific programme

## 1. Exact structural shortcut for simulation

For q an odd prime power with q≡1 mod 4, the symmetric Paley conference matrix on {∞}∪F_q has off-diagonal apex row and column 1 and finite block C_xy=χ(x−y), with χ(0)=0 and quadratic character χ. For a vector z=(a,f),

(Cz)_∞=∑_x f(x),
(Cz)_x=a+∑_y χ(x−y)f(y).

The second term is convolution on the additive group of F_q. Choosing a vector-space basis over F_p identifies it with a product of cyclic groups. Precompute the Fourier transform of χ once. Applying C thereafter requires a forward FFT, componentwise multiplication, inverse FFT, and two linear passes. Complexity O(q log q) arithmetic and O(q) storage in the usual FFT model, instead of a dense O(q²) matrix-vector operation and storage. The underlying diagonalization of finite-group convolution is standard, as are Gauss sums; no novelty claim for this transform.

For gradient dynamics with U(θ)=−z* C z/2, z_i=e^{iθ_i}, the gradient is Im(z⊙conj(Cz)), and a Hessian-vector product for real u is

u⊙Re(conj(z)⊙Cz) − Re(conj(z)⊙C(z⊙u)).

Thus energy, gradient and Hessian-vector calculations share the same fast kernel; there is no need to materialize dense signed graphs. In a changed switching/permutation convention, conjugate the inputs and outputs by the signed permutation, costing O(n).

`check_paley_fft.py` implements this for square fields p². In F_p[t]/(t²−d), the character is the prime-field quadratic character of the norm a²−db², for d nonsquare. The code checks the exact conference identity and numerical Fourier coefficients, then compares 20 random phase configurations per order to dense application, including Hessian-vector products. Orders tested: 10, 26, 50, 122, 170. Maximum absolute errors were 2.17e−14 (matvec), 1.78e−14 (gradient) and 4.27e−14 (Hessian-vector). This is floating-point consistency, not a certified roundoff bound or performance benchmark. At small sizes dense BLAS can win. At very large sizes, memory traffic and FFT availability matter. Prime-power orders with many small factors may be especially suited; FFT prime factors and batching need benchmarking. For exact Ising computation use integer transforms/NTT with reconstruction bounds when required.

### Ergodis integration proposal

Represent the interaction as additive-group convolution plus apex, rather than as an expanded dense matrix. Admit the representation via equality of the character formula and all generated entries, or a symbolic group-index certificate; keep switching and field-coordinate maps. Compile specialized kernels for values, gradients and Hessian-vector products. For approximate FFT evaluation add a separate roundoff analysis. Compare to direct dense/BLAS, existing FFT convolution and GPU implementations on sizes that actually matter. This is an example of the semantic decompilation programme: recover the finite group behind a dense linear operator and replace its implementation with a known optimized kernel. Do not claim a newly invented FFT.

## 2. Deterministic orthogonal thermodynamics

The normalized interaction J=C/√(n−1) has J²=I, zero diagonal, and equal-magnitude off-diagonal entries. This makes it a deterministic orthogonal model in the tradition of Marinari–Parisi–Ritort. The eigenvalues are fixed even though unit-spin feasible states vary strongly with the signing and spin dimension. The order-six rank obstruction versus order-ten binary states is a concrete finite-size example. The natural statistical mechanics questions concern free energy, complexity of minima, fluctuations, mixing times and transitions as n→∞. There is no evidence here that Paley matrices exhibit a particular thermodynamic transition. Deterministic finite-field symmetry does not guarantee quenched-random universality.

A useful staged programme:

1. Compare three classes under identical normalization: square-order Paley, non-square-order Paley, random orthogonal/signed controls. Choose both Ising and XY/Heisenberg spins. Benchmark exact small-order partition functions when feasible, then parallel tempering and independent estimates of autocorrelations. Track finite-size artifacts and equilibration failures explicitly.
2. Derive moment expansions of the partition function in terms of signed graph products. For Ising spins E(exp(β sum J_ij s_i s_j)), the high-temperature expansion selects even subgraphs; triangle products enter at third order, balanced four-cycle data at fourth. Conference trace identities impose cancellations, but these low moments do not determine the whole partition function. Exploit finite geometry to count higher subgraphs or identify obstructions. Compare the resulting expansion with the deterministic spin-glass literature before claiming novelty.
3. Use fast Paley kernels for XY/Heisenberg gradient and Langevin simulation. For single-spin local Ising Metropolis, direct incremental field updates are O(n) per flip and may beat full transforms; choose algorithms based on update pattern. Require measured improvement, not asymptotic rhetoric.
4. Test predictions from ground-state rank and Schur-obstruction strata: low-temperature occupation probabilities, spectral gaps, energy barriers, and susceptibility. Distinguish finite-n low-temperature limit from n→∞ thermodynamic limit and order of limits.
5. Only if evidence is robust, formulate asymptotic free energy or large deviations theorem, and compare analytic methods (interpolation, replica methods with rigor boundaries, concentration, finite-field character sums). A successful rigorous asymptotic theory would have high scientific value; it is not established by the present finite model.

## 3. Highest research ceiling: compile emergent dynamics from structure

The conference programme can serve as a deliberately tractable seed for a general method:

```
interaction data -> exact algebraic invariant subspaces
                 -> feasible ground-state strata / rank obstructions
                 -> local normal forms and transverse fluctuation data
                 -> asymptotic masses and capacities
                 -> reduced dynamics / measurement map
                 -> inverse reconstruction and intervention
```

Each arrow is a distinct mathematical task with a different certificate. Do not collapse them. In particular, a low-rank Gram or low-dimensional zero set does not determine capacity, and a valid equilibrium quotient does not automatically preserve time-resolved observables. An emergent quotient is not ordinary exact Markov lumpability. Use exact finite-state reduction only where commuting identities hold; use singular perturbation, Mosco/Dirichlet form or resolvent convergence and local equilibration where asymptotic reduction is intended. Preserve the theorem's stationary finite-dimensional scope unless stronger path convergence is proved.

An Ergodis extension might represent each candidate stratum with algebraic and analytic labels: dimension and invariant support, transverse spectrum, leading potential order, local mass, incident resistances, and errors on target observables. Its proposal/search engine could enumerate geometric models; specialized independent checkers would verify the relevant algebraic identities and analytic bounds. Current exact finite carriers and Evolve are an architectural starting point, not proof that singular asymptotics are already supported. The general computational goal is to replace expensive repeated microscopic simulation with validated reduced models only when hypotheses warrant it. This is ambitious and high risk.

Natural comparison systems include kagome and pyrochlore antiferromagnets (established order-by-disorder/soft-mode mechanisms), sticky particles (geometric singularities and entropic bottlenecks), six-axis quasicrystal phasons, and engineered signed XY photonic networks. The latter require validation of the intended stochastic invariant distribution; the existence of programmable couplings alone does not establish the conference noise limit. Use the previous conference-noise and Strogatz packets to avoid duplicating prior-art or claiming already known mechanisms as new. The long-term inverse goal is to reconstruct interactions from partial equilibrium and kinetic data, with different sufficiency certificates for each type of observation.
