# C1345: certified normalized period

The positive Dummigan–Watkins period for E = 176c2 is enclosed by

```
1.7043120489462352042579128088806537904259041936099380089519079496244737
<= Omega <=
1.7043120489462352042579128088806537904259041936099380089519079496254133
```

The relative radius is below 3e-67. The displayed bounds are inclusive, as in the certificate. The 110-digit control independently changes the fixed-point precision and arctangent truncation, reproduces narrower intervals nested inside every 70-digit interval, and verifies the relative-radius requirement. This is a precision control of the same implementation, not an independent implementation.

## Normalization and proof boundary

Use the model `y^2 = x^3 - x^2 - 77x + 289` and the Néron differential `dx/(2y)`, as in C1339's `normalization.org` and `report--bsd-recognition.org`. The cubic discriminant is `-16*11^3`, so it has one real root r and the elliptic discriminant is `-2^8*11^3`. Set `A = sqrt(3r^2 - 2r - 77)` and `k^2 = (1 - (3r - 1)/(2A))/2`. The real oval and the anti-real oval give, respectively,

```
u_plus       = pi / (sqrt(A) AGM(1, sqrt(1-k^2)))
abs(u_minus) = pi / (sqrt(A) AGM(1, sqrt(k^2))
Omega        = u_plus^6 abs(u_minus)^3 / (2*pi)^3.
```

The oval integral contains both sheets, cancelling the 2 in the Néron differential. Since the real locus is connected, the primitive anti-real eigencycle has twice the imaginary part of a tilted lattice generator; the formula above computes the primitive anti-real period itself. Hence no additional factor of 2 is applied. The `(2*pi)^3` denominator is the absolute value of `(2*pi*i)^3` in the Dummigan–Watkins period formula; the Tate twist and determinant pairing together produce this factor as recorded in C1339. The elliptic integral identity `K(k) = pi/(2 AGM(1,sqrt(1-k^2)))` supplies the remaining factor of pi and 2; see [DLMF 19.8](https://dlmf.nist.gov/19.8) and C1339's derivation. The convention is Dummigan–Watkins, *Critical Values of Symmetric Power L-functions*, Proposition 3.3(2), as recorded in C1339's normalization ledger.

The program bisects the strictly increasing polynomial `t^3+t^2-77t-289` on `[9,10]` to enclose `t=-r`; interval operations round outward using exact Python integers. Integer square roots enclose each radical. Arithmetic and geometric iterates enclose their common AGM limit. Machin's identity with alternating-series remainder encloses pi. The final exact rational endpoint test establishes the relative radius. The trusted boundary includes Python's exact integer arithmetic, the elementary interval rules, the AGM identity and the cited period normalization; the calculation does not certify the L-value or local Euler factors. The original C1339 period implementation is SHA-256 `642a749eeef4a3e32c05595497c4ab43a258dfd6fc7f00fb4c22303244b10a94`; this copy parameterizes precision and replaces its imported L-value computation with JSON output.

Ergodis was used for the C1339 finite recognition quotient; the period computation inherited its exact-integer interval method because the available native finite-search kernels have no interval operation (C1339 `report--bsd-recognition.org`). This supplies rigorous intervals directly without introducing Arb/FLINT as another trusted dependency.

## Replay

From `/home/tavis/src/othello`:

```
python3 notes/C1345/period/replay.py
```

Recorded with CPython 3.14.8, standard library only. Replay checks `SHA256SUMS`, regenerates both JSON files byte-for-byte, checks nesting of every interval, and tests both relative radii with exact fractions. Output:

```
SHA-256 verified; 70- and 110-digit outputs replay exactly; all intervals nest; both Omega relative radii < 1e-40.
```

`SHA256SUMS` lists all executable and certificate hashes. Byte counts are: `period.py` 3754, `period-70.json` 991, `period-110.json` 1392, `replay.py` 1162, `SHA256SUMS` 315. No files outside this directory are required for replay.
