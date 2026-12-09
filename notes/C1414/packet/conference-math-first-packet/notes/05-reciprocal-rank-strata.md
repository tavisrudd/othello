# Reciprocal self-intersections and low-rank faces of the elliptope

**Research note, December 9, 2026.** Mathematical deductions and reproducible exact finite computations; no claim of publication novelty. The component census in §6 is a lower bound, not a complete primary decomposition. Throughout, unless indicated otherwise, algebraic components refer to the reduced complex variety inside the projective coordinate torus. Boundary points of projective closures, scheme multiplicities and real components require separate treatment.

## 1. The mathematical object

Let C be a real symmetric conference matrix of order n=2m, s=√(n−1), P=(I+C/s)/2 and E=im P. Write L=P(E_C), T=(C*)^n/C*. Let inv denote coordinatewise inversion. Set

    X_E = L ∩ inv(L∩T) ∩ T.

Equivalently, X_E is the fiber over [1] of the Hadamard multiplication map (L∩T)×(L∩T)→T, identified with its first factor. This is an exceptional diagonal specialization of the complementary-dimensional reciprocal-intersection problem studied in Kummer–Vinzant §5 (2016 preprint, 2019 journal). The ordinary expected projective intersection dimension is −1, since dim L=m−1. Do not claim novelty for reciprocal spaces, Hadamard products, bi-Chow incidence, or the basic fiber identity. A generic formula for a Hadamard image or a reciprocal plane's degree does not give the components of this special fiber.

Let A_E be the affine slice of symmetric complex matrices G with diagonal 1 and image in E_C. Write F_E=A_E(R)∩PSD for its real positive semidefinite face, and D_r=A_E∩{rank G≤r} for its algebraic determinantal subscheme. For z∈X_E and w=z^{-1} (coordinatewise),

    G = (zw^T+wz^T)/2.

This is scale-invariant and gives a point of D_2. Conversely, a rank-two complex symmetric G admits a factorization of this form (diagonalize its nonsingular two-dimensional symmetric form by congruence, then change from an orthogonal to an isotropic basis); diag G=1 forces z_i w_i=1. Its column space is span(z,w)⊂E_C. In rank one, G=xx^T with x_i=±1 and [z]=[x]. For rank two, the unordered pair of projective factors is unique: the associated rank-two quadratic form factors into two distinct linear factors. Hence the closed-point correspondence is bijective modulo z↔z^{-1}. This is not yet a scheme-theoretic quotient theorem; use O(2) invariant theory or a finite morphism proof if the paper needs that stronger statement.

The antiholomorphic involution [z]↦[bar(z)^{-1}] has fixed points precisely the classes admitting a unit-modulus representative. On this real form w=bar(z), and G=Re(z)Re(z)^T+Im(z)Im(z)^T is PSD. Conversely real PSD rank≤2 factors give unit phases. Reflection identifies the two representatives under inversion; common rotation is already removed. Real points in the ordinary conjugation real structure are a different locus. These elementary correspondences are useful positioning, not independent novelty claims.

## 2. All conference faces have an exact affine dimension

For an orthonormal basis matrix V of E let v_i denote its rows. The constraint map A↦(v_i^T A v_i)_i on Sym_m has row functionals v_i v_i^T. Their Gram matrix (Frobenius product) has diagonal P_ii²=1/4 and off-diagonal P_ij²=1/[4(n−1)]. Hence its eigenvalues are 1/2 once and (n−2)/[4(n−1)] with multiplicity n−1. For n>2 these are positive. The constraint map is surjective. Since A=2I is strictly positive definite, the affine hull of F_E is all of A_E(R), of dimension

    dim F_E = m(m+1)/2 − n = m(m−3)/2.

This follows directly from classical elliptope face dimension theory (Laurent–Poljak), not a major new theorem. It gives dimensions 0,5,65,275 at orders 6,10,26,50. For n=6, A=2I is the unique solution even over C; no rank-two complex point exists, hence X_E=∅. In general the symmetric rank≤2 locus of Sym_m has dimension 2m−1, so n=2m constraints give naive expected dimension −1: nonempty D_2 really is an exceptional section. No transversality conclusion for such special sections is implied.

## 3. Order 10: a complete complex rank-stratum theorem from six binary points

The binary census for the Paley order-10 matrix gives six vectors x_i up to sign. The accompanying script independently enumerates them. After choosing signs their 6×6 Gram matrix is 12I−2J. Thus the 10×6 matrix U with these columns has rank 5, ker U=span(1), and range E. The six rank-one matrices x_i x_i^T are linearly independent: their Frobenius Gram has diagonal 100 and off-diagonal 4. Their affine span has dimension 5, the full slice dimension from §2. Therefore every G∈A_E has a unique expression

    G = U diag(a_1,...,a_6) U^T,      Σ a_i=1.

This is an affine isomorphism, not an assertion that all PSD G have nonnegative coefficients. The rank is the rank of diag(a) as a bilinear form restricted to H={Σ h_i=0}, since U^T maps onto H. If at least one a_i is zero, projection from H onto the nonzero support is surjective and the restricted form has rank exactly the support size. If all a_i are nonzero, the radical of the restriction has dimension at most one, so the rank is at least 4.

**Scheme-level statement (characteristic zero).** For r=1,2,3, the ideal of (r+1)-minors of the restricted form is exactly the ideal of squarefree monomials ∏_{i∈S}a_i with |S|=r+1, before imposing Σa=1. One inclusion is Cauchy–Binet. For the other, take distinct j,k outside S, and use left vectors e_i−e_j and right vectors e_i−e_k, i∈S. Their restricted pairing matrix is diagonal with entries a_i; its determinant is a minor in arbitrary constant linear combinations of basis vectors and belongs to the determinantal ideal. This uses r+1≤4. Equality of ideals persists on imposing Σa=1. The squarefree ideal is the intersection of coordinate ideals for supports of size r; those ideals remain radical after imposing Σa=1, e.g. by localizing the homogeneous equality at Σa and taking the degree-zero chart. Thus D_1 consists of six reduced points, D_2 of fifteen reduced affine lines, and D_3 of twenty reduced affine planes. The determinant on H is proportional to e_5(a)=Σ_j∏_{i≠j}a_i by Cauchy–Binet in a basis e_i−e_6, giving the rank≤4 hypersurface; do not assume its irreducibility without proof.

The PSD rank≤3 loci are respectively the vertices, edges and triangular faces of the convex hull of the six binary Grams, since for sparse support PSD forces the supported diagonal entries nonnegative. **The full spectrahedron is not that simplex:** a=(-1/100,101/500,...,101/500) gives Σa=1 and is strictly positive on H, by Cauchy–Schwarz on the five remaining coordinates. A negative coefficient is therefore possible. This is consistent with Tropp's bound on simplicial faces of the elliptope.

**Complete reciprocal variety at order 10 (as a set).** For every point of D_2 with rank two the image is span(x_i,x_j) for some binary pair. For z=a x_i+b x_j the vector w=(a x_i−b x_j)/(a²−b²) is its coordinatewise inverse when a²≠b². Both signs x_i=±x_j occur coordinatewise, so the two omitted projective points are exactly those where a coordinate vanishes. Conversely all such z belong to X_E. Thus X_E is the union of 15 projective lines punctured at two boundary points each, isomorphic on each line to C*. They meet at the six binary points; any two lines with disjoint pairs cannot intersect since any four columns of U are independent, and pairs with one common index meet only there. We have recovered the known real ground-state graph and strengthened the statement to a complex classification and determinantal-scheme calculation. We do NOT claim that the reciprocal intersection scheme itself is reduced at the binary junctions. The rank-three result is not a consequence of the previously proved real phase classification.

## 4. General block-rotation tori and cheap witnesses

Let x be a binary point, switch by diag(x) so 1∈E. A connected algebraic subtorus translate through x has coordinates x_i times characters of the subtorus. Group equal characters into blocks. Linear independence of different characters implies x·1_B∈E for every block B. Conversely any partition into such supports gives a full independent-block torus (inverse uses the same binary signs), of dimension number of blocks minus one in the projective torus. Thus every maximal torus translate containing x is one of the full block tori, and maximality is exactly absence of a proper refinement by allowed supports. This classifies only translates containing a binary point, not all translates or nonlinear components.

Each allowed subset is equivalent to a second binary sign vector: x−2 x·1_B∈E. Thus the binary census gives all allowed subsets, no need to search 2^n supports again. Exact-cover recursion chooses the smallest remaining coordinate and considers each admissible block containing it. A partition is maximal iff each block admits no nontrivial partition. Canonical keys are sorted tuples of supported binary vectors, each up to sign; they distinguish the tori since the character blocks and relative signs are recovered from coordinate ratios. A k-dimensional full block torus contains exactly 2^k projective binary points.

For general C the eigen-equation and a largest-modulus coordinate give |supp v|≥1+s for nonzero v∈E_C. At equality, all supported magnitudes are equal, and signs switch the support to an all-positive clique; conversely Rayleigh equality proves membership. This yields the dimension bound floor(n/(1+s))−1 for any translated torus in X_E (character supports also work for a general translate, though both z and z^{-1} must satisfy E membership). Do not confuse this bound with a dimension bound for nonlinear components.

### Exact smoothness criterion

Let M=C−sI. For z∈X_E, the affine tangent equations are M δz=0 and M diag(z^{-2})δz=0. Substituting δz=diag(z²)h gives stacked matrix [M; M diag(z²)]. Its kernel contains the scaling direction; subtract one for projectivization. At square-order matrices and integer z this is integer linear algebra. Rank modulo a prime gives a *lower* bound on characteristic-zero rank, hence an *upper* bound on tangent dimension. If this matches a known smooth subvariety dimension through z, the local ring of the intersection is regular there (dimension equals embedding dimension). The subvariety is then an irreducible component if closed and irreducible. No need to infer global ideal structure from modular data. For a maximal k-torus whose generic tangent dimension exceeds k, a larger component is possible; a rank test alone does not establish its existence.

## 5. Order 26: curved components from planar hexagons

Let q=25 and C the Paley conference matrix with apex. For a square direction D in AG(2,5), each of its five parallel lines together with the apex has indicator w_i of size six and belongs to E by the support/Rayleigh witness. In the span of these five vectors, fix z_apex=1; then z=Σ u_i w_i with

    Σ u_i=1,       Σ u_i^{-1}=1,       u_i≠0.

The unit-modulus real form is the configuration space of an equilateral planar hexagon with one side fixed, studied in planar polygon-space literature. The abstract topology of polygon spaces is not new; our target is their precise embedding, incidence, and component status inside X_E.

**Irreducibility over C.** Let a,b,c be the first three variables, A=1−a−b−c, B=1−1/a−1/b−1/c. On AB≠0 the two remaining variables have sum A, product A/B, and are roots of t²−At+A/B. The discriminant A²−4A/B has a simple pole on a component of B=0 where A≠0; for example B=0 is smooth at a=b=c=3 and A=−8 there. Hence the discriminant is not a square in C(a,b,c). The open part is an irreducible degree-two cover of the three-variable base: the equation is monic over the localization, with irreducible generic polynomial. Any excluded solution must have A=B=0, since u4,u5≠0. With a+b+c=1 and abc=ab+bc+ca we obtain (a+b)(a+c)(b+c)=0, so a pair is opposite and the third equals one. The first three variables contribute dimension one there and u4=−u5 contributes one, total two. By the height bound for two equations in the smooth five-dimensional torus, no component has dimension below three. Therefore the whole polygon variety is irreducible of dimension three. (Only reduced component structure needed here.) It is smooth at u=(1,2,−2,3,−3): the two derivative rows are independent since the squares are not all equal.

At this point the script checks projective tangent upper bound 3 for X_E, proving this closed irreducible subvariety is a component. This is not just a local tangent guess. The polygon has smooth real unitary points: for instance u=(1,i,−i,1,−1) has independent derivative rows and satisfies both equations. A neighbourhood of such a fixed point of the antiholomorphic involution is a real form of the smooth complex polygon variety, so its real locus is Zariski dense. Hence it meets the nonempty open set where the ambient tangent rank is the certified generic rank. Do not use the complex rational witness itself as a physical point.

The component cannot be a translated 3-torus. In the apex-normalized chart, if its coordinates were characters multiplied by constants, Σu_i=1 forces at least one constant character and every nonconstant character to occur in a cancelling group of size≥2. Among five line coordinates there are at most two independent nonconstant characters. Therefore a subtorus lying in this polygon component has dimension at most two.

A further useful negative example: at a binary line configuration (1,1,1,−1,−1) and fixed apex, the line phase velocities v=(3,5,−8,7,−7) satisfy Σ sign_i v_i=Σ sign_i v_i²=0. They pass the linear and quadratic Schur obstruction. They cannot be straight phase motions: each distinct nonzero velocity is supported on only five sites, smaller than the eigenvector support bound six. Yet a curved analytic ground-state path with this tangent exists. Substitute line phases t v(t), divide the imaginary closure equation by t and the real excess equation by t²; both extend analytically at zero. Their gradients in v at t=0 are the sign vector and a nonzero multiple of sign·v, linearly independent. The analytic implicit function theorem solves two coordinates of v(t) with v(0)=v. Thus passing the quadratic test is weaker than admitting a straight trajectory, even in a known integrable local branch. It does NOT show quadratic tests are insufficient for all curved integrability; seek a nonintegrable quadratic-zero direction separately.

## 6. Order 26: rigorous partial component classification by finite certificates

Reproduce with `python code/check_reciprocal.py` from packet root. It constructs C from F_25 (using an irreducible quadratic), checks C²=25I, and re-enumerates all binary vectors by exact meet-in-the-middle (fix apex +1; split 25 binary variables into 12 and 13; compare the complete integer eigen-equation contributions). Byte keys are used only after checking signed-byte range, so no hash truncation collision is accepted. The known 130-state census and pair orbits should be attributed to the existing combinatorial classification (see earlier audit).

At every one of the 130 binary points, all admissible partitions have the following block sizes and counts:

| Sizes | Count | Maximal count |
|---|---:|---:|
| 26 | 1 | 0 |
| 6,20 | 13 | 0 |
| 8,18 | 20 | 0 |
| 10,16 | 36 | 0 |
| 12,14 | 60 | 30 |
| 6,6,14 | 30 | 0 |
| 6,8,12 | 60 | 0 |
| 6,10,10 | 36 | 36 |
| 6,6,6,8 | 20 | 20 |

After global deduplication by the supported-vector key, we get:

| Maximal torus through binary points | Distinct globally | Tangent dim at tested point | Conclusion |
|---|---:|---:|---|
| dim 1, sizes 12+14 | 1,950 | 1 | irreducible components |
| dim 2, sizes 6+10+10 | 1,170 | 3 | embedded in polygon components, not components |
| dim 3, sizes 6+6+6+8 | 325 | 3 | irreducible components |

The dimension-one and dimension-three cases are all certified individually by the stacked tangent test, evaluating at distinct nonzero rational block coordinates 1,2,3,5 as needed. The dimension-two upper bounds become equalities by the polygon containment certificate below. The earlier rigid-branch graph was a known combinatorial orbital graph; this is a stronger statement about actual complex components. The independent count check is 130×30/2=1950, 130×36/4=1170, 130×20/8=325.

Transport the seed polygon subspace using signed permutations induced by translations by 1 and a field generator and by negative inversion on P^1(F_25). Each signed permutation is directly checked to preserve C. Because signs are ±1, they preserve inversion and X_E. The finite orbit computation gives exactly 78 distinct canonical sets of five supported clique vectors, with one common apex. Their linear spans are distinct: inside each span the minimal weight-six projective vectors are precisely its five generators, as two nonzero line coefficients already force support at least ten. Each polygon component spans that 5-dimensional linear space, since the ten binary line patterns (three positive, two negative) span it by taking differences and one nonzero-sum pattern. Therefore the 78 components are distinct. The orbit size is a count for this generated action; no assumption that the generators exhaust all automorphisms is required for a lower bound.

Each polygon component contains 15 two-tori obtained by choosing a single line with u=1 and partitioning the remaining four lines into opposite pairs (5×3 choices). The script constructs these as disjoint supported vectors w_i, w_j−w_k, w_l−w_m, and matches their canonical keys to all 1,170 maximal 2-tori found independently. Each occurs exactly once among these 78 polygon components. This proves every maximal dimension-two torus through a binary point lies in a larger irreducible component. It does not prove there are no other curved components containing those tori; the smoothness rank bound at a generic point of each two-torus, together with its containing three-dimensional component, does give uniqueness locally there.

**Main finite result:** the reduced complex X_E at order 26 contains **at least 2,353 distinct irreducible components**: 1,950 one-dimensional tori, 325 three-dimensional tori, and 78 three-dimensional non-toric polygon components. No assertion of completeness, equidimensionality beyond these components, or physical stochastic reduction. It is possible that there are other components, including components containing no binary point. The resulting mixed-dimensional geometry is already a substantial mathematical target without any physics assumptions.

The rank-one Grams of the 130 binary points also span A_E affinely: the modular rank of their flattened upper triangles is 66, and the dimension formula gives an upper bound 66 on their linear span. This supplies exact coordinates and potentially symmetry-adapted bases for the 65-dimensional determinantal section. It does NOT imply F_E is their convex hull. For example take one of the certified three-tori and choose phases with at least three distinct unoriented lines in R². The resulting rank-two Gram is an extreme point of the elliptope by the standard row-projector spanning criterion (three distinct real projective directions in dimension two have independent rank-one projectors). Since it has rank two it cannot be in the convex hull of the binary Grams. Thus n=26 has rank-two extreme points while n=10 does not. Similar examples follow from the single-direction polygon construction at every odd square Paley order with s≥5. Do not claim the general extreme-point criterion as new.

## 7. Matroid insufficiency and the next theorem

There is a small counterexample to any claim that the matroid alone governs the reciprocal self-intersection. Take E=span(1,t)⊂C^4, t=(0,1,2,3), and E'=diag(1,1,1,2)E. Both realize U_{2,4}. In E a nonzero coordinate vector with inverse in E gives (a+bt)(c+dt)=1 at four distinct scalars, forcing the quadratic polynomial to be identically one, hence b=d=0. Thus X_E is one point. In E', the same product of linear polynomials would have to equal 1 at the first three t-values and 1/4 at the fourth. The first three force the polynomial identically one, contradiction. Hence X_{E'} is empty. Ordinary coordinate scaling preserves matroids but changes the target Hadamard fiber by a squared scaling; signed permutations are safe. A useful theory must retain additional realization data. For conference eigenspaces the magnitudes and normalization of the frame offer strong additional constraints, so the counterexample does not decide whether their special subclass is combinatorially determined.

Next milestones: (a) compare the component theorem to reciprocal-fiber, determinantal-section and Paley/two-graph classifications; (b) establish complete n=26 decomposition or bound the missing components, perhaps first the formal neighbourhood of binary points using local obstruction ideals; (c) classify intersections of the 2,353 components, distinguish algebraic from real incidence; (d) derive uniform families and obstructions at n=s²+1 using character/support certificates. Compute over Q or appropriate exact number fields; modular ranks are safe in the direction used here, but modular primary decompositions require lifting/flatness proofs. Tropical intersection gives a necessary condition trop(X_E)⊂B(M)∩−B(M) (constant coefficient field); it is not automatically equality. Saturate at coordinate product and keep torus/closure distinction explicit. If a general theorem fails, a certified exceptional section with mixed-dimensional components is still a legitimate algebraic-combinatorial result.
