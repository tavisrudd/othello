# Social balance: triangle response, reconstruction and continuous equilibria

## 1. Attribution and identities

For a symmetric zero-diagonal sign matrix C on n vertices write σ_ijk=C_ij C_jk C_ki, T=binom(n,3), U=−Σσ/T, and m_ij=C_ij(C²)_ij. This is the normalized discrete social-balance energy of Marvel–Strogatz–Kleinberg (2009), whose Paley examples include orders 6 and 10. The single-edge change is Δ_e U=2m_e/T; Σ_e m_e=−3TU. A weakly jammed signing has all m_e≥0. Within that class U=0 iff every m_e=0 iff C²=(n−1)I. This equivalence is already essentially their balanced/unbalanced triangle-count criterion; use matrix language as a bridge, not a novelty claim. Zero energy alone does not imply conference.

For two distinct edges e,f, the mixed finite difference Δ_e Δ_f U is −4σ_τ/T if they meet in triangle τ, and zero if disjoint. At a conference matrix the individual changes vanish, so this is also the actual two-edge change. There are 3T/2 negative, 3T/2 positive and 3 binom(n,4) zero unordered double-flips. The energy of a conference signing is therefore flat for every single flip but not a strict local minimum against two flips. If neutral moves are permitted, any first edge flip enables n−2 downhill second flips (two per positive triangle containing the first edge). This does not prove a stochastic escape rate or address a dynamics that forbids neutral moves. At n=10 there are 180 negative, 180 positive and 630 neutral double-flips. At n=6 the counts are 30,30,45.

## 2. Alignment defect and an energy bound

Let A count the four-sets on which all four triangle signs agree. For any signing, expand Σ_e m_e². The diagonal terms contribute binom(n,2)(n−2). On each four-set the four triangle signs multiply to +1. Their six pair products sum to 6 if all equal and −2 otherwise; the cross terms in the expansion count each twice. Therefore

    Σ_e m_e² = 16 A + binom(n,2)(n−2) − 4 binom(n,4).

At conference order n define A₀=n(n−1)(n−2)(n−6)/96, the value in the zero-defect case. This extends the order-six identity in the existing chordal/conference paper, where A₀=0. This count has direct antecedents in two-graph and fourth-power identities; it is useful context, not a strong independent priority claim.

For a weakly jammed signing at even n, m_e is a nonnegative even integer ≤n−2. Hence 2m_e≤m_e²≤(n−2)m_e. Summing yields

    6 T (−U) ≤ 16(A−A₀) ≤ 3 T (n−2)(−U).

The aligned-set excess is a nonnegative defect that quantitatively controls the jammed energy. For a general signing it controls the squared spectral residual ||C²−(n−1)I||_F²=2Σ_e m_e², not energy by itself. With s=√(n−1), a symmetric signless involution S obtained by rounding eigenvalues of C to ±1 obeys ||C−sS||_F²≤||C²−s²I||_F²/s² (scalar inequality | |λ|−s|≤|λ²−s²|/s). S need not have zero diagonal or sign entries: no discrete rounding or distance-to-conference theorem follows. After one edge flip from conference, 2(n−2) adjacent defects have magnitude2, all others zero, so Σ m²=8(n−2).

## 3. Response-based network identification

If the experiment controls flips of labelled interactions and measures U exactly, one second response per triangle returns σ. Only binom(n−1,2) rooted triangles are needed: switch the apex edges positive, then each remaining edge equals its apex triangle sign. This is bit-optimal for arbitrary switching classes, not necessarily for the restricted conference family. The existing aligned-set rigidity result answers a different question, reconstructing unoriented information up to complement; signed response is strictly richer. Actual simultaneous flips may not be experimentally implementable; no inference from uncontrolled phase trajectories is claimed.

Robust variant: the set of triangle-sign arrays of signings is a binary linear parity code (in additive F₂ notation), with product +1 on the four triples of every four-set. Two distinct arrays differ in at least n−2 positions: choose a differing triple abc; for each remaining k, four-set parity forces at least one additional difference in abk,ack,bck. These witnesses are disjoint for different k. A single edge flip achieves n−2, so the minimum Hamming distance is exactly n−2. Each triangle has n−2 independent-in-coordinate-support reconstructions: its direct measurement and, for each outside k, the product of the three other measurements in abck. Majority corrects any ≤floor((n−3)/2) corrupted triangle entries globally. This is a simple redundancy fact for the known two-graph code, not a new coding-theory priority claim. Correlated errors in the energy baseline can corrupt many entries; the guarantee counts actual wrong signs, not measurement events. Explore optimal nonuniform measurements and robust inverse identification only after comparing these obvious baselines.

## 4. Continuous structural-balance flow

Marvel et al. 2011 analyze Xdot=X² with symmetric X. From their general explicit solution X(t)=X₀(I−tX₀)⁻¹, a conference initial state has

    X(t)=[C+(n−1)t I]/[1−(n−1)t²].

All off-diagonal signs remain unchanged until positive blow-up time. This is an immediate special case, not new. Their generic leading-eigenvector result does not apply to the highly degenerate leading eigenspace of C.

Consider instead the unnormalized symmetric zero-diagonal model F(X)=offdiag(X²). Conference matrices are equilibria. Cisneros-Velarde et al. (2021) study closely related pure-influence/normalized dynamics and give equilibrium classifications and instability results. The following exact spectrum is the candidate refinement.

**Proposition.** At any real symmetric conference matrix of order n=2m≥6, the spectrum of DF_C on symmetric zero-diagonal matrices is

| Eigenvalue | Multiplicity |
|---|---:|
| 0 | m²+2−n |
| ±√(2n) | n−1 each |
| ±2√(n−1) | m(m+1)/2−n each |

Proof. Put s=√(n−1), b=m(m+1)/2. On the full space of symmetric matrices, L(H)=CH+HC has eigenvalues ±2s of multiplicity b each, and 0 of multiplicity m², from the ±s eigenspace decomposition. The desired J is its orthogonal compression to the complement of the diagonal subspace D. Let R_D(λ)=P_D(λI−L)⁻¹|_D. Since L³=4s²L, its resolvent is a quadratic polynomial in L with coefficients 1/λ, 1/(λ²−4s²), 1/[λ(λ²−4s²)]. Here P_D L|_D=0, and P_D L²|_D=2(n−2)I+2 11ᵀ (use C²=s²I and C_ij²=1 for i≠j). Consequently

    R_D(λ) = [(λ²−2n)I+2 11ᵀ]/[λ(λ²−4s²)].

Jacobi's complementary minor identity gives det(λI−J)=det(λI−L)det R_D(λ), initially off the poles, hence as a polynomial. The diagonal resolvent eigenvalues have numerators λ² (on 1) and λ²−2n (on 1⊥). Simplification gives

    det(λI−J)=λ^(m²+2−n)(λ²−2n)^(n−1)(λ²−4s²)^(b−n).

The symmetric operator is diagonalizable, establishing multiplicities. For n=6 the outer pair has multiplicity zero. Independently verified by exact annihilating polynomial and traces at n=6,10,26; no novelty assumption about the existence of the equilibria or saddle property.

## 5. Neutral directions are tangent to a smooth manifold

In a small neighborhood of C all off-diagonal entries are nonzero. At equilibrium X² is diagonal and commutes with X; entrywise this forces all its diagonal values equal. Thus X²=t²I, t>0, and X/t is a symmetric involution of trace zero (equal ± multiplicities), with diagonal zero. Conversely these are equilibria.

Symmetric involutions with m positive eigenvalues form the real Grassmannian, dimension m². The diagonal map has values in the trace-zero subspace. Its derivative at C/s is onto that subspace: if a diagonal matrix annihilates every tangent [K,C/s] for skew K, trace pairing gives commutation with C/s. Since all off-diagonal entries of C are nonzero, the diagonal matrix is scalar. This is precisely the trace constraint. The implicit-function theorem therefore gives the zero-diagonal submanifold of dimension m²−n+1 locally. Adding the free scale yields dimension m²−n+2, exactly dim ker J. Hence the equilibrium manifold is locally normally hyperbolic in the linearized sense, with stable and unstable dimensions b−1 each and no extra zero modes. On a sufficiently small relatively compact local patch the transverse spectral gap persists. This is not a global statement about singular boundary equilibria.

For the Frobenius-sphere projected vector field F(X)−<X,F(X)>X at ||X||_F=1, the equilibrium C/√[n(n−1)] removes the radial tangent and scales the nonzero eigenvalues by 1/√[n(n−1)]. The extra derivative of the projection vanishes at this equilibrium on tangent vectors: F=0 and <X,DF H>=2 tr(X²H)=0 for trace-zero H. Match the convention and time scale of the specific literature model before comparing spectra. The restricted flow is negative gradient up to a positive factor of −tr(X³) (with Frobenius metric), so the local manifold is Morse–Bott. Smooth tight-frame varieties are already well studied (Dykema–Strawn); do not claim their discovery.

## 6. Publication strategy

Exact spectrum plus local neutral-manifold identification merits a short note if the detailed spectral statement is not in prior work. Discrete response identities make an attractive motivating section, but do not on their own justify a priority claim. Investigate whether perturbing the cubic energy creates predictable slow drift on the equilibrium manifold; that is a genuinely new research question, not covered by the present local calculation. Continuous balance saddles and Kuramoto ground states are distinct objects, even at the same C.
