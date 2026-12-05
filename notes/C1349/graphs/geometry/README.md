# Smooth specializations and line-count targets for the two-prime pilot

All eight marked cubics at (u=3/2), with (z=261) and (w=81/29), pass the geometric checks. The native Ergodis character census agrees with an independent prime-field count. The four Lefschetz targets apply to each sign of each source. The permutation order follows Paper B.

| Prime | Markings for (z,w) | Elliptic trace | Elliptic order | (013254) | (024153) | (045231) | (120534) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 167 | ±42, ±108 | 0 | 168 | 28,725 | 27,890 | 27,890 | 27,723 |
| 223 | ±22, ±133 | −7 | 231 | 52,315 | 49,730 | 49,730 | 47,988 |

Singular computes the dimensions of the homogeneous bad loci for the threefold, the plane cubic component of its conic-bundle discriminant and the nontransverse locus of the discriminant cubic and conic. Each affine cone has dimension zero, so each projective bad locus is empty over the algebraic closure. The conic is smooth since its coordinates (L_y,L_w,tx) give an invertible linear change and its equation is (L_yL_w=(tx)^2).

PARI verifies that (Dcolon r^2=f(v^2)) is smooth using the leading coefficient, constant coefficient and discriminant of the cubic (f). The two elliptic quotients arise from (f) and its coefficient reversal, with coordinates ((v^2,r)) and ((v^{-2},r/v^3)), respectively. The first quotient agrees with the specified root after the change of coordinates of Paper B. The replay checks the degree-three Vélu formula and the reciprocal change of model. The two test lines in each marking are translates of the base line from the same permutations used in Paper B's marking test. The replay substitutes their spanning rows into the cubic, checks that the two conic intersections on each line are distinct and unramified, and compares the chord result with addition of the two incidence points over the quadratic extension. Both test lines give distinct edge images on each marked cubic.

At 167 both root groups have full rational two-torsion. Paper B's triangle identity gives translation constants in the rational two-torsion of the marking field. The prime 223 splits that field, and reduction on two-torsion at a place above 223 injects into a group of order 231. The characteristic-zero constants therefore vanish and specialize to zero at both primes. Doubling each edge or chord value before reconstruction also kills any two-torsion path discrepancy directly. In that implementation, multiply the resulting logarithms by \(4\) modulo seven to recover the original detector normalization. This certificate establishes the geometric inputs and expected cardinalities for line enumeration. The graph rows require the fixed-line sums.

## Replay

From the Othello root, use PARI/GP 2.17.3, Singular 4.4.1 and an Ergodis RPC executable supporting `character_sum.census`. The executable used for the recorded replay has SHA-256 `3cabd84f545bce0eb4f48be3345f5cff1376704927c8ed22d88e539fe59875df`.

```sh
sha256sum --strict --quiet -c notes/C1349/graphs/geometry/SHA256SUMS
python3 notes/C1349/graphs/geometry/check.py \
  --rpc ~/.cache/ergodis/target/ergodis/release/ergodis-rpc --check
```

The checker uses 2,834 bytes of PARI code and 6,119 bytes of Python. The certificate is 13,475 bytes. The imported trace implementation is pinned by checksum alongside them. The modular arithmetic and point addition trust PARI, the dimension calculations trust Singular, and conversion of the point counts to twisted Fano line counts uses the Lefschetz formula in Paper B.
