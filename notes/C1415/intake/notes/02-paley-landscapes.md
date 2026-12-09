# Square-order Paley ground states and their singular strata

## 1. Explicit family and a complete coordinate representation

Let s be an odd prime power, q=s², n=q+1 and C the Paley conference matrix with positive apex row. The energy −(1/2)z* C z on |z_i|=1 is bounded below by −ns/2, and equality means z∈E_+=ker(C−sI). Fix the common phase by z∞=1.

Identify F_q with the affine plane over F_s. Every nonzero subfield element is a square in F_q; exactly r=(s+1)/2 of the s+1 projective directions are square directions. Each of the s lines in such a parallel class is a clique, and with the apex is a positive clique of size s+1. Its indicator w has Rayleigh quotient s; since C has only eigenvalues ±s, w∈E_+. The clique construction and maximum-clique context are classical Paley graph theory, not claimed new.

For any one square direction D, choose unit phases u_l on its s lines. Then z=Σ_l u_l w_l has line values u_l and apex Σ u_l. With apex normalized to 1, the exact constraint is Σ_l u_l=1. The regular part of this planar polygon space has real dimension s−2. It is nonempty for s≥3: choose one phase 1 and pair remaining phases into opposite pairs, with at least one non-real pair. Collinear solutions are singular. This gives explicit subspaces of ground states, not a classification of the whole variety. At s=3 it gives circles meeting at binary points; at s=5 it supplies 3-dimensional families.

There is a stronger representation for the **entire positive eigenspace**. In each direction, centered line functions (sum over s labels zero) have dimension s−1 and vanish at apex. Distinct directions give orthogonal centered functions, since each pair of lines intersects in one point. All classes share the vector with apex s and constant 1 on the plane. Their total dimension is 1+r(s−1)=(s²+1)/2=dim E_+. Consequently with apex 1 every positive-eigenvector has the unique form

    z(x) = 1/s + Σ_D f_D(l_D(x)),     Σ_l f_D(l)=0.

The remaining ground-state equations are exactly |z(x)|²=1 for all x∈F_q. This is a useful exact structured coordinate chart for elimination, not a proof that all solutions belong to individual polygon families. Study these ridge-function equations with Fourier expansion in the additive finite group, using the direction decomposition. Ergodis could search for sparse active direction sets and certify algebraic obstructions, but the continuous polynomial system is not assumed supported out of the box.

## 2. Binary ground-state construction and tight frame

In one class choose (s+1)/2 positive line signs and (s−1)/2 negative, so sum=1 and apex=1. A nonconstant ridge function in two different directions would be constant, by line intersections. Therefore all r·binom(s,(s+1)/2) constructed states are distinct. For a uniform choice among them, correlation of two points on the same line of the chosen class is 1; on different lines it is −1/s (use (Σ u)^2=1); with apex it is 1/s. For each pair of affine points its direction is in the selected r directions iff the Paley sign is +. Averaging gives R=I+C/s=2P_+. Thus even this explicit subset is a tight frame spanning E_+. Counts: order 10:6; 26:30; 50:140; 82:630 (formula only at 82). Not a general count of all binary states. Meet-in-middle exactly enumerates 6 at n=10, 130 at n=26 (apex fixed); no census at n=50. Order-26 total and orbit classification already known through regular descendants of the Paley two-graph (Gyürki–Klin–Ziv-Av 2020).

Minimum support witness: for any nonzero eigenvector C v=s v, choose a coordinate of maximal magnitude. Triangle inequality yields s≤|supp v|−1. Equality forces all supported magnitudes equal and every term of each supported row aligned with the corresponding coordinate. Thus equality supports switch to a positive clique, up to a common complex phase. Conversely a positively aligned clique of size s+1 gives a signed supported eigenvector by Rayleigh equality. At n=10, the 15 smaller binary pair cuts are all distinct and have size4; the 15 positive aligned four-sets coincide with them by this witness and the exact census. Negative aligned four-sets are obtained from −C. This is a bridge to the reconstruction paper, but stationary Markov finite-dimensional observations do not themselves identify physical arc supports. Thermal covariance is a simpler inverse observable (note 01).

## 3. Generic quadrature-arc tangent theorem

For binary x,y∈E_+, normalized at apex, x≠y, consider z(τ)=cosτ x+i sinτ y. Its components are unit and it stays in E_+. Modulo common phase this is a circle (τ mod π), with x,y at τ=0,π/2 and two arcs between them. No other binary states are in the real plane span{x,y} up to sign: coefficients α,β must make α±β=±1, forcing αβ=0. Away from endpoints its two distinct relative phase values identify the unordered cut and endpoints up to common sign; distinct binary pairs give distinct circles (they need not constitute all ground states).

Write S={i:x_i≠y_i}, T=complement. For generic τ (sinτ cosτ≠0), the Hessian kernel consists of real phase variations δ with P_-(diag(x)δ)=P_-(diag(y)δ)=0. This follows from energy excess s||P_-z||² and linearization i diag(z)δ, whose independent real and imaginary coefficients separate. By taking sums and differences, the condition is that diag(x)δ restricted to S and to T belong to E_+. Thus set

    a = dim ker(C_SS−s I), b = dim ker(C_TT−s I).
    quotient tangent nullity = a+b−1.

Why the compressed eigenspaces suffice: a vector attaining the top Rayleigh quotient of C_SS, extended by zero, attains the full maximum s and hence lies in E_+. The subtraction removes common rotation. In particular a=b=1 is an exact witness that a generic arc is a smooth locally isolated one-dimensional ground-state branch: select independent residual constraints with rank n−2 in the n−1 phase coordinates, use implicit-function theorem, then the existing arc fills the local one-dimensional zero set. Higher nullity is only an upper bound on local manifold dimension; it does NOT prove a smooth branch of that dimension.

## 4. Exact order-26 census

The data use 130 binary states and all 8385 unordered pairs. Rank calculations use prime-field elimination modulo 2^127−1 with a strict Hadamard bound on every integer minor, so the ranks equal rational ranks.

| Smaller cut | a | b | Tangent nullity | Number of pairs |
|---:|---:|---:|---:|---:|
| 6 | 1 | 7 | 7 | 845 |
| 8 | 1 | 5 | 5 | 1300 |
| 10 | 1 | 3 | 3 | 2340 |
| 12 | 1 | 1 | 1 | 1950 |
| 12 | 2 | 3 | 4 | 1950 |

The unordered pair orbits under explicit signed projective generators have sizes 65,780 (cut6),1300 (cut8),780,1560 (cut10),1950,1950 (cut12). These reconcile with the known ordered orbit classification of the 2020 PRT graph paper §25 (including paired antisymmetric orbit). **Do not claim discovery of the 130 states or their orbitals.** Our contribution is the cut-spectrum/Hessian interpretation.

For the 12-vertex cut, switch x to all positive. The principal signing is J−I−2A, with A cubic: row sum is s=5. Besides the all-ones eigenvector of C_SS, any further +5 eigenvector corresponds to an adjacency eigenvector of A with eigenvalue −3. Both cubic cut graphs are connected. One is bipartite (automorphism group order24) and has a=2, b=3; the other is nonbipartite (order8) and has a=b=1. Match these to the two known 12-cut orbitals of Gyürki et al. via their catalogue numbers and automorphism orders (verify their R3/R4 labels before publication; avoid relying on the names in prose). Thus bipartiteness distinguishes the two 12-cut types cheaply, with complement rank verified on each representative. This is a concrete certificate more informative than cut size alone.

The graph of locally one-dimensional quadrature branches is an existing combinatorial orbital graph equipped with a new dynamical meaning. Exact checks: 130 vertices, 1950 edges, degree30, connected, diameter3; adjacency spectrum 30^1, 5^26, 4^25, 0^39, (−5)^26, (−10)^13. An annihilating polynomial and trace moments certify the spectrum without relying on floating eigenvalues. Each adjacent pair has four common neighbors; nonadjacent pairs have 0,5,6,9 or10, so this is not strongly regular. Each edge here represents a circle (two arcs); this is not a count of all ground-state strata or an effective Markov graph. Do not rebrand known orbital graph invariants as new combinatorics without checking prior literature.

## 5. Local singularities and stochastic research

At a binary state x, switch to C^x=D_x C D_x, x→1. For real phase increments u, soft directions are E_+(C^x)∩1^⊥, of dimension n/2−1; fast directions dimension n/2. Expanding z=e^{iu} gives P_-z=i P_-u−(1/2)P_-(u²)+..., with real and imaginary components orthogonal. Along a soft direction the leading energy excess is Q₄(u)=s/4||P_-(u^{∘2})||²; eliminating fast directions does not change this degree-four term since fast quadratic adjustments are imaginary in the linear residual, whereas the displayed quadratic soft residual is real. Establish full uniform analytic estimates before using it for singular masses. At n=26, soft d=12 versus d=4 at n=10; however the quartic zero set is more complicated than a union of lines. Do NOT substitute d=12 into the order-ten quartic-junction theorem. The regularity/nondegeneracy assumptions on transverse restoration and junction geometry need new work.

Research steps:
1. Use the ridge coordinate equations to classify small active-direction solutions and find additional ground components. Compare to known classical spin ground-state Gram varieties (Schmidt). Record exact orbit representatives of tangent types.
2. Identify quartic zero strata, compute local volume exponents (potentially RLCT/resolution or Newton polyhedron where justified); check whether higher-order terms along quartic-zero directions vanish or regularize. Compare binary mass against regular polygon-family mass, not just number of soft directions.
3. Determine if 1D branches actually act as bottlenecks or if higher-dimensional sheets bypass them. The known graph of 1950 circles is a starting combinatorial skeleton, not a network of proved effective conductances.
4. Only after uniform mass and capacity estimates and local Poincaré bounds, derive any stochastic reduction; use narrow-tube and sticky-particle comparisons from prior revision. Negative possibility: several strata compete, or the low-noise limit remains partly continuous.
5. Higher prime powers: construct exact finite-field direction basis, binary witnesses and sampled cuts. Exhaustive binary enumeration at n≥50 not promised. Exploit group orbits and support obstructions, e.g. projective symmetry before rank computation.

This is the high-upside paper: a family of singular algebraic XY ground spaces with controllable combinatorics. The known combinatorics removes a large discovery burden, but the analytic/dynamical part is substantially open.
