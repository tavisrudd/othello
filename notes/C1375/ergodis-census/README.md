# C1375: census of short Weierstrass curves over F_23 with native Ergodis

**Claim.** Over F_23 there are 506 pairs (A, B) with 4A³ + 27B² ≠ 0. For E_{A,B}: y² = x³ + Ax + B
put a = −Σ_x χ(x³ + Ax + B), so #E_{A,B}(F_23) = 24 − a, and j = 1728·4A³/(4A³ + 27B²).

1. Trace +3 occurs for 33 pairs and trace −3 for 33 pairs.
2. The pairs with trace ±3 have j exactly in {12, 15, 21}, with 11 pairs for each j and each sign.
   Conversely every pair with j ∈ {12, 15, 21} has trace ±3 (33 with +3, 33 with −3).
3. The root model R_t: y² = x³ − 27d²(t+3)(t+27)x + 54d³(t+27)(t²+18t−27), d = t − 5, is
   nonsingular over F_23 at t = 9, 1, 13, 16, 3, 12, with

   | t  | A  | B  | j  | trace |
   |----|----|----|----|-------|
   | 9  | 21 | 12 | 12 | 3     |
   | 1  | 8  | 10 | 21 | 3     |
   | 13 | 12 | 19 | 15 | −3    |
   | 16 | 11 | 10 | 12 | −3    |
   | 3  | 18 | 18 | 21 | −3    |
   | 12 | 18 | 13 | 15 | 3     |

4. E: y² = x³ − x² − 77x + 289 and E': y² = x³ − x² + 3x + 1 both have good reduction at 23 and
   trace 3 (21 points) over F_23.

The full trace histogram is in `census.json`.

**Method.** Native Ergodis `PrimeQuadraticCharacter` (modulus 23). Each character sum is one call of
`polynomial_census_reduced` on the reduced coefficient vector of the cubic. E and E' are counted
directly from their long-form cubics x³ − x² + a₄x + a₆ (a₁ = a₃ = 0), so no change to short form
is made; the driver asserts that the discriminant of each cubic is nonzero mod 23. The driver
enumerates (A, B), computes j with Fermat inverses, and aggregates the histograms; the output is
canonical JSON with fixed key order, keys sorted numerically, and no timestamps.

Ergodis-Evolve was not used: it refines abstractions of solver searches, and an exhaustive
character census has no search to refine.

**Replay** (from the Othello root, inside `nix develop ~/src/ergodis/nix`, rustc 1.95.0):

```sh
bash notes/C1375/ergodis-census/replay.sh "$ERGODIS_RLIB"
```

`ERGODIS_RLIB` is a native Ergodis library built by that compiler (here
`~/.cache/ergodis/target/ergodis-private/release/deps/libergodis-ec1a4cab75a864ea.rlib`, the same
library as the C1374 sibling bundle, recorded there as Ergodis commit 17785ddd). The script checks
`SHA256SUMS`, compiles `census.rs`, and compares its output byte for byte with `census.json`. Run
time is under a second.

| file        | bytes | SHA-256                                                          |
|-------------|-------|------------------------------------------------------------------|
| census.rs   | 4687  | 2728f7cd60ff26386addc0f6e1747d28ad955b2479f0f03c7868130318ae1788 |
| census.json | 959   | fd9cad9c21ae329f7ab33734d6c95215b987306272f28b4b649370eae13b5890 |

**Independent replay.** The paper package recomputes the same counts with the standard library
only: `papers/sym5-griffiths-density/verification/arithmetic/density23.py` (Euler criterion over all
x ∈ F_23) and `independent.py` (square-root tabulation), both run by
`bash papers/sym5-griffiths-density/verification/replay.sh`. The Ergodis output agrees with them on
every number stated above.

**Not certified here.** Nothing beyond F_23: no statement about global curves, isogeny classes,
conductors, or the identification of E and E' with particular Cremona labels. The program does not
certify that the root-model formula matches the paper's displayed equation; it implements the
formula stated above.
