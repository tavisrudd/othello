# Dependency and red-team audit — Packet 08

## Status

The two-cover descent and explicit elliptic maps are exact identities. The rank bounds are conservative bounds for the elliptic targets, not exact ranks and not a proof of completeness of any rational-point list. This packet depends on the rank-one descent image and surviving twist reduction of Packet 07. Their core certificates were replayed. The ambient modular interpretation of the sheet curve remains inherited from the source level-three manuscript.

## Red-team correction made before release

The first exploratory dyadic implementation only considered 0 ≤ v(x) ≤ v(b), and treated the two outside ranges by analogy with odd primes. This is insufficient at 2 because a principal unit need not be square. The released code instead includes all -6 ≤ v(x) ≤ v(b)+6, using the strict Hensel threshold 7 at the totally ramified dyadic place. Beyond these tails the ratios are 1 modulo α^7; if valuations are odd the parity obstruction rules out the point. All uncertain cancellations are retained. The expanded-range computation gives exactly the same survivor counts as the preliminary calculation (2, 8; 2, 16). The earlier exploratory log was replaced by the corrected replay; no theorem relies on the incomplete test.

## Inputs and evidence

- Exact cubic norm and inverse checked independently against SymPy resultants for 342 nonzero sample triples. This supplements, not replaces, the algebraic norm/inverse identity.
- Irreducibility and exhaustion of residual prime factors, integral prime generators, norms and all polynomial/map identities checked by `cover_descent.py`. Class number and unit-class proof given in the manuscript.
- `rank_bounds.py` enumerates all unit and principal-prime squareclass representatives, retains all local residue cancellation cases, and verifies that the remaining factor of each b is a unit. Odd-place local filtering and the real sign are justified in the manuscript.
- `dyadic.py` imports the same field operations, so it is an additional local test, **not** an independent implementation of the odd-place descent. The symbolic code is independent of the residue enumeration but not a second rank oracle. It does not prove local solubility of retained classes, which is unnecessary for upper bounds.
- Standard 2-isogeny descent and class number/unit theory are mathematical inputs; no claim of novelty for these methods.

## Remaining work

- Compute a finite-index Mordell–Weil subgroup and saturation data on both elliptic targets over K. Establish the p-adic rank/transversality hypotheses needed for a complete elliptic-Chabauty calculation, and prove the rationality condition exhausts the enumerated points. The first target meets only the necessary rank inequality. The second target still needs a sharper bound or a different cover/method.
- The H7 rational-point determination is not complete. H1 and H4 global exclusions, affine specialization exceptions, and the weighted period-one Fano detector remain separate unresolved problems. No newly announced AI-assisted result or unproved conjecture is used.
