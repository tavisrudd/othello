# Dependency and verification audit

| Claim | Status and boundary |
|---|---|
| E0 rank exactly 1 and torsion trivial | Proved by elementary field/ideal arguments and two simple-component squareclass constraints. Uses standard elliptic 2-descent; no rank oracle. Exact polynomial and norm checks, and separate full local calculation. |
| P0 generates all of E0(Q) | Not claimed. Sieve uses only primes where its reduction generates the full finite group; rank-one argument proves its index is prime to those group orders. |
| Initial four twists | Resultant, positivity, exact projective mod-256 test; reciprocal identity rechecked. |
| No recovered points on d=31,93 | Global finite CRT contradiction, based on proved rank 1 and independent point-count/order/residue replay. This does not assert absence of all points on the sextics absent the A-square condition. |
| Six surviving multiplier classes on d=1 | Exact necessary congruence, not a global point list. Multiplier is k/t modulo M for an unknown generator index t prime to M. |
| Rank lower bounds for genus-two models | Proved using elliptic quotient over Q(sqrt(3)) and finite-field mod-two rows, and standard hyperelliptic X-theta evaluation map. Exact point witnesses checked; exact ranks not claimed. |
| Rank of Jac(Y) >=4 | Follows from quotient isogeny and proven rank bounds. No assertion of exact Neron–Severi rank. |
| H1 squareclass test | Imported modular identification of path/sheet fields from source paper and packet 06; the group-theoretic argument is restated. Not a converse. |
| Denominator prime restrictions | Proved with local Hensel and Taylor arguments, exact cusp identity and finite coefficient checks. Applies to squareclass-test specializations away from branch locus. |
| Separate branch-parity supports | Proved by resultants, discriminants and local unramified Hensel lifting. |
| H1 bounded exclusion through 5,000,000 | Exact enumeration, independently replayed in C++ with shared finite-field residue tables; final survivors j=0,1728. No global height bound. |
| Complete Y(Q), global H1 exclusion, H4 | OPEN. No unbounded rational-point computation is claimed. |
| Original geometric Fano nonvanishing, affine torsor specialization, and universal Sym5 theorem | Imported or outstanding; this packet does not verify these parts. |
| Recent announced results and conjectures | None assumed. Literature novelty not independently established. |

The runtime lacked Sage, Magma and PARI, and network access from the container. This motivated an elementary rank proof rather than a black-box calculation. Source manuscripts were consulted through their public repository; no general-purpose CAS rank certification or Chabauty calculation was performed. All primary scripts were executed successfully. The optional discovery archive is provided to explain how the finite certificate was found, not as an additional assumption.
