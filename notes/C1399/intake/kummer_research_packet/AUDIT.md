# Proof and dependency audit

Scope: this is an arithmetic extension of the existing isogeny-tower programme, not a referee report on the source's geometric nonvanishing. The arithmetic assertions concern the explicitly specified polynomial path tower and transport products.

| Item | Status | Input / check |
|---|---|---|
| Modular interpretation and starting edge | Imported standard parametrization as used in the source | `tower.tex`, `lem:transitive`; exact J maps, Fricke and cubic identities replayed symbolically |
| 3-adic Borel image | Proof recalled in manuscript | Point counts at 7 and 13 and all 4 division-polynomial roots at 13 independently replayed; elementary congruence argument |
| Faithful path field degree | Proved | Normalized fractional linear action, kernel at 0, ±1, exact count |
| Transport representative Δ | Imported source formula | `tower.tex`, `prop:twist-product`; no independent rederivation of the family isomorphisms |
| Nonzero factors of Δ | Proved given modular interpretation | Non-CM excludes special j; parameter 5 excluded in characteristic zero by nonintegral j at 5 vs potentially good reduction of E' |
| Endpoint valuation parity | Proved | Ordinary nonspecial reduction and exact identities for J_i−1728; all primes p>11 |
| Completeness of rational walks | Proved using standard ordinary isogeny theory | Ascending isogeny unique; horizontal ideal kernels stable; after first descent every subsequent edge descends; reverse the descending suffix from rational terminal edge |
| Lifting rational paths | Proved | Derivative units away from exceptional j; Hensel uniqueness; multiplicities count paths, not distinct terminal values |
| Admissibility of five witness primes | Executed exact checks | Trial division, exact point counts, discriminant field tests |
| All-depth finite-state witnesses | Executed certificate and proof | Full repeated multiset states modulo p², periods 14,16,424; independent root enumeration for p=43,17,107; residue cover all positive depths |
| Every individual layer independent | Proved | Coordinate valuation functionals and Galois transitivity; works over M_N for N≥n by unramifiedness |
| Any opposite-parity pair independent | Proved | Odd layer isolated by 17 or 107, both absent at all even depths; even layer then isolated by 43 |
| Full selected cumulative independence through depth 12 | Proved from executed witnesses | Triangular statuses at 7057,479533,17,43. 551,880 distinct independent squareclasses |
| Independent modular norm verifier | Executed exact checks | Cubic algebra determinant identity over Z/p²Z; checks all 60 prime–depth pairs to depth 12; no rational-walk completeness assumption in this verification |
| Exact integer resultant replay | Executed | Independent SymPy resultant computation through depth 6; confirms valuation 1 at 479533 and 7057 at the intended depths |
| Exact signed permutation groups | Proved | Entire sign kernel and quotient H_n; signed permutation embedding gives actual split semidirect product, not just an extension |
| Disjointness from M_n | Proved in exact cases | Same number of independent squareclasses over M_n as over S_n; compositum degree equality |
| Cumulative rank beyond depth 12 | Lower and upper bounds proved | Opposite-parity top two layers are jointly independent, giving >728/729 of all generators; not an equality assertion |
| Geometric return detector at additional depths | Not proved | All-depth arithmetic irreducibility is not all-depth nonzero cycle construction |
| Selmer ranks | Conditional deductions only | Source seed nonvanishing and independent rational Abel–Jacobi modules; preceding Selmer descent and local comparison. Constructed contributions are lower bounds for full Selmer groups |
| Exact full cumulative rank at all depths | Open in this packet | Additional independent valuation/Frobenius witnesses or a general structural theorem needed |
| Literature priority | Not verified | Source unrefereed; prior art and source commit IDs should be checked before submission |

## Particular failure modes avoided

1. A rational terminal modular parameter does not generally force a rational path in supersingular or special-j graphs. The proof is confined to ordinary curves with neither exceptional endomorphism field.
2. At a prime where a unique terminal lift is 5 mod p², the valuation could be even or odd. Such a state is recorded as `higher` and is never counted as a valuation-one witness.
3. Distinct nontrivial characters alone do not imply binary independence. The proof uses all conjugates of a coordinate valuation witness, and for multiple layers a triangular elimination.
4. The full division field is not generally split at a witness prime. It is unramified, which is the precise property required to preserve valuations modulo 2.
5. The individual layer result and pair result do not imply simultaneous independence of arbitrarily many layers. The exact cumulative assertion stops at 12.
6. The modular resultant calculation works over a ring with zero divisors; the cubic-algebra determinant avoids inversions of nonunits. Hensel lifting uses a checked nonzero derivative modulo p.
7. Source proofs are not replaced by finite arithmetic checks. In particular no nonzero Fano Abel–Jacobi class is independently verified here.

The new work consists of the endpoint parity simplification, rational-endpoint completeness argument, periodic valuation certificates, elimination criterion, independence theorems and resulting group/rank consequences. It is independent of unreleased Alpöge results. All source-level geometric and attribution caveats are maintained.
