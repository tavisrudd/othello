# Unsigned four-site reconstruction from fermionic counting data

**Status:** short self-contained derivations and finite exact checks. The standard DPP principal-minor setup, cycle-sign recovery and Gaussian correlation-matrix theory are prior art. The candidate research contribution is the deliberately reduced observation model together with the existing aligned-four-set reconstruction theorem. Novelty relative to unsigned/folded counting statistics has not been established.

## 1. Setup and orientation correction

Let C be a real symmetric conference matrix of order n, q=n−1, and P=(I+C/√q)/2. P is the rank n/2 projector for a half-filled free-fermion Slater state. Under site occupation measurements, the occupied set is a projection determinantal point process with P as correlation kernel. For A a labelled subsystem, the generating function for its occupation count N_A is det(I+(t−1)P_A). This standard identity follows from expansion in principal minors. Its eigenvalues specify independent Bernoulli modes for N_A and the local Gaussian density operator (Peschel, 2003).

For a cut A, let R=C[A,Aᶜ]. Then RRᵀ=qI−C_A². The exchange spectrum fixes squared local polarizations, not their signs. At n=6, any balanced block C_A has characteristic polynomial λ³−3λ−2σ, where σ is its triangle product. The principal eigenvalues are {2,−1,−1} or {−2,1,1}. Thus the single-particle occupations p=(1+λ/√5)/2 are related by p↦1−p and are not identical as oriented spectra. The full local many-body density-matrix eigenvalue multiset is invariant under this modewise exchange, and all Rényi entropies agree. This is the precise interpretation of the sign-blind theorem. Do not equate it with ordinary spectral monomorphy.

For any k-site subsystem, standard trace identities give

E N_A=k/2,
Var(N_A)=tr(P_A−P_A²)=k(n−k)/(4q).

For a triple, the third cumulant tr(P_A−3P_A²+2P_A³)=tr((C_A/√q)³−C_A/√q)/4=3σ/(2q^(3/2)). This oriented sign recovery is a direct instance of general DPP moment/cycle learning (Urschel et al., 2017), not the proposed new result.

## 2. A genuinely coarser observation

**Proposition.** For a four-set A, observe just the Bernoulli event that it is completely empty or completely occupied:

Y_A=1_{N_A=0 or N_A=4}.

Then

p_A=E Y_A=det(P_A)+det(I−P_A)
    =(1−6/q+det(C_A)/q²)/8.

In particular p_A takes the two values

p_aligned=(1−6/q−3/q²)/8,
p_unaligned=(1−6/q+5/q²)/8,

whose gap is 1/q². At orders admitting both types the observable identifies exactly whether the four-set is aligned.

**Proof.** The probabilities of all occupied and all empty are det(P_A) and det(I−P_A). Their sum is invariant under global particle-hole exchange, and hence loses all odd principal coefficients. Expand det(I±C_A/√q): the diagonal trace term vanishes, the sum of 2-by-2 minors is −6, the cubic terms cancel, and the fourth coefficient is det C_A. For a 4×4 symmetric zero-diagonal sign matrix, the determinant is 3 minus twice the sum of the three distinct undirected four-cycle products. The four triangle signs multiply to +1. If they are all equal, all three four-cycle signs are +1, giving determinant −3. Otherwise precisely two triangles are negative, so the four-cycle signs are one positive and two negative, giving determinant 5. This proves the formula.

An equivalent unsigned fourth-cumulant witness follows from tr(C_A⁴)=84 in the aligned case and 52 otherwise. Indeed the fourth Bernoulli cumulant is (-1+4j²−3j⁴)/8 for polarization j=2p−1. Thus κ₄ differs by −12/q² for aligned versus unaligned. The empty-or-full event is simpler: one count, no moment-estimation algebra, no orientation calibration within the measurement model.

**Corollary (using the existing reconstruction theorem).** For labelled conference matrices of order at least ten, all the probabilities p_A recover the two-graph up to global complement and hence the coupling matrix up to diagonal sign switching and global negation, using the aligned-four-set theorem of Clebsch Passages (scope n≥7; nontrivial conference orders beyond six start at ten). We do not independently reprove that theorem here. Both ambiguities are genuine: site gauge signs leave all DPP probabilities invariant, and complementing the entire occupation configuration leaves Y_A unchanged. At n=6 all 15 four-sets have determinant 5 and the event is identically false because total particle number is three. That is a strong negative control, not a failure of the theorem. Unlabelled measurements have additional permutation ambiguities.

### Exact computation

`check_connections.py` checks every four-set at n=6,10,14,18: 15+210+1001+3060=4286 exact checks of determinant class and tr(C_A⁴). The normalized Paley order-ten matrix has 30 aligned blocks, p=1/27, and 180 unaligned blocks, p=4/81. For n=14 the two probabilities are 11/169 and 12/169; for n=18, 23/289 and 24/289. The n=6 computation verifies both principal triangle spectra and all cross-Gram spectra.

## 3. Statistical certificate and cost limitations

Measure M independent full-system occupation snapshots in the site basis. All labelled four-set events can be evaluated from the same snapshots; independence across four-sets is not required. Each empirical frequency estimates its p_A. Classify at the midpoint. Hoeffding gives an error probability ≤2 exp(−M/(2q⁴)) for a particular four-set; union bounding yields a sufficient sample count

M≥2 q⁴ log(2 binom(n,4)/δ).

This is an upper bound on sample requirement under ideal independent preparation, not a lower bound or an optimized estimate. It scales poorly with n. Computing every four-set naively is itself quartic in n. Signed triple estimators and general DPP reconstruction may require fewer samples if their richer observation model is available. The use case for this result is deliberately particle-hole-blind, subsystem-count or sign-blind measurement, not general efficient DPP learning. A lab must actually prepare the intended projector state and justify the measurement model and independent snapshots. Unknown detector efficiencies, thermal occupations and readout errors change probabilities; the exact midpoint classification need not remain valid.

If a calibrated per-event bias ≤b is available, the margin becomes 1/(2q²)−b, so classification is certified only when that is positive. Conditional estimates or independent calibration may improve the error bound. A separate robust perturbation study can bound determinant differences for approximate P, including model mismatch.

## 4. Research agenda

1. Audit the literature on symmetrized DPPs, principal-minor assignment with unsigned data, particle-hole folding, full counting statistics and minimal-order tomography. The basic formula is elementary; its combination with the sharp two-graph theorem is the contribution candidate.
2. Determine the minimum number of four-set queries for labelled reconstruction, with adversarial and random measurement designs. Use the existing two-graph theorem for sufficiency, and use Ergodis SAT/SMT or exact binary constraint propagation to enumerate ambiguous completions, accounting for gauge and global complement. Seek small certificates of uniqueness before sampling more observables.
3. Compare to signed third-moment tomography, ordinary local correlation estimates and inverse Ising/XY methods on the appropriate state family. Report sample complexity, processing cost and physical measurement resources separately.
4. Extend to approximate real conference states, or carefully formulate an analogue for Hermitian phase holonomy. The real two-graph theorem cannot be imported for arbitrary complex phases; modulus or real-part data can leave continuous ambiguity.
5. Investigate whether folded counting data from a few adaptive subsets gives enough constraints to distinguish switching classes with reliable confidence. Include the n=6 counterexample and nonconference controls. If no advantage under a relevant measurement restriction, retain as a short explanatory note rather than a separate paper.
