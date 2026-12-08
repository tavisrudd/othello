# Dependency and verification audit — Packet 03

## Results and their actual status

| Claim | Status and dependency |
|---|---|
| Path quotient orders, distinct kernels, pair transitivity | Algebraic proof from the full Borel-image input; exact permutations enumerated at n=1,2,3. |
| Transport ratio for both orientations | Derived from the source Weierstrass B/A expressions; source modular parameter and model identities required. |
| Endpoint parity and rational-endpoint lemma | Proof using good ordinary reduction, nonspecial endomorphism field, unramified division fields, ordinary isogeny-graph structure. |
| Every forward layer separated, both layers jointly independent at every odd depth | Complete periodic finite-state certificates at 17,43,107; two independently implemented root and lift procedures agree. |
| Additional even reverse depths | Complete periods at 911,1733. Reduced-root sets independently checked by the quartic; no claim of an independent norm/resultant computation for these primes. |
| Exact signed-permutation Galois groups | Full independence plus permutation kernels; applies only to the fully separated layers and stated odd-depth joint layer. |
| Return periods 3 and 20 | Independent finite-field cubic/quartic root enumeration, exact point counts, markings, root discriminants. |
| Smooth cubic fibres at split detector residues and at nonsplit 43 | Exact homogeneous Jacobian-ideal Groebner checks, using the specified PSL2(F5) orbit. Smoothness is not nonvanishing. |
| Forward and reverse Abel–Jacobi nonvanishing | Conditional on the source's integral Fano detector, half-trace and incidence-open interpretation, and the transport/projector geometry. The specialization and rational-lifting argument is written out. |
| At least 2 * 3^20 independent 7-adic Selmer dimensions over a suitable finite field | Conditional on the preceding geometry, and full mod-7 image and local finite conditions. No exact total rank, no assertion over Q itself. |
| Full forward nonvanishing at every depth | NOT established. At p=43 the 17-adic target is nonzero but the actual nonsplit marking detector is missing. |
| Every even reverse layer, simultaneous cumulative two-sided independence | NOT established. The explicit reverse eligibility set is sufficient, not asserted exhaustive. |

## Specific source assumptions requiring review

The full 3-adic Borel image and isogeny model identifications are inherited from the tower manuscript. The Fano detector table from `03-independence.tex` gives (A,B) = (0,1), (3,0), (5,2) at 23,97,653, respectively, with coefficient 7. The separate `06a-fano-class-29.tex` detector is for A at 71 and coefficient 29. In particular the latter's interpretation as the reduction of the same marked Fano recipe on a dense incidence open is needed for reuse under specialization. This packet checks smoothness of the two marked cubics, but does not independently certify that open or evaluate the fixed-line sums. The detector values themselves are not recomputed. Residual irreducibility at 3 was checked at both coefficient primes; multiplicative inertia at 11 and the standard transvection argument are explained in the proof. The full source papers and their computational certificates have not undergone a complete proof audit here.

Nonzero integral classes at p != ell need not be nontorsion locally. The proof uses the rational global torsion-exclusion argument before drawing a conclusion in the Selmer limit. The two different coefficient primes must not be combined into a single Selmer rank. Nonisomorphic rational Artin modules can nevertheless be combined in the Griffiths group.

No reliance on Alpöge's announced results. No literature novelty certification. The computations concern the specific 176c1/176c2 tower, not all non-CM elliptic curves. PDF and TeX are research drafts for review.
