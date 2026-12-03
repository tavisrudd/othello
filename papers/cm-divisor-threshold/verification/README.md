# Computational checks

The programs compute integral Smith forms and ranks of divisor products in the exterior algebra of the regular CM module. For each sextic field the generator identifies its unique totally real cubic subfield and the unique nonidentity automorphism fixing that subfield. Both uniqueness conditions are checked. The exact field polynomials and per-profile invariant factors are in the JSON outputs.

From the paper root, with PARI/GP 2.17.3, Python 3, Bash, `sha256sum`, and `cmp` installed:

```sh
./verification/check.sh --fast
./verification/check.sh --full
```

The paths above assume the paper root is the working directory. On NixOS, prefix either command with `nix shell nixpkgs#pari -c`. Both modes check every file in `SHA256SUMS`; `BYTES` records the byte counts of generators and expected outputs. Fast checks exact conjugation selection on 18 fields and replays the cyclotomic-surface and real-multiplication fourfold certificates; it also validates all fourteen fields and their profiles against the stated claims, and independently computes the two singleton ranks needed for the seventh-cyclotomic Jacobian. Full additionally replays closeout, modular ranks, the main trace-ideal table, and the four-factor table. The full replay requests up to 4 GB of PARI stack. The four-factor step uses 3 GB. Outputs are compared byte for byte; replay does not rewrite them. Selection environment variables are cleared so that a restricted run cannot masquerade as a complete replay.

These are trusted program executions, not independent proofs of the Hodge-group identifications or of the formulas relating the matrices to Hodge classes. The scripts use exact arithmetic apart from root-based permanent computations: the trace-ideal quartic-content calculation uses 60-digit precision with a `1e-20` rounding guard, and the closeout local-content calculation uses 100 digits with a `1e-30` guard; its trace-ideal calculation also rounds sums of roots. Those guards are numerical checks, not rigorous error bounds. The remaining finite calculation is limited to the fields and profiles recorded in the certificates. An independent native Ergodis calculation checked eleven binary ranks for the surface case. The integral Smith forms can be reproduced directly with the programs here.


## Fields and ranks

Each sextic polynomial below defines its CM field over the rationals. All fourteen have five exact codimension-two profiles and nine exact codimension-three profiles. The last column records the extra modular checks in the two remaining codimension-three profiles.

| Field label | Sextic polynomial | Real discriminant | Two largest profiles |
|---|---|---:|---|
| zeta7 | `x^6 + x^5 + x^4 + x^3 + x^2 + x + 1` | 49 | full ranks 846 and 1860 |
| zeta9 | `x^6 + x^3 + 1` | 81 | full ranks 846 and 1860 |
| disc148-i | `x^6 + 2*x^5 - 2*x^4 - 4*x^3 + 12*x^2 + 8*x + 20` | 148 | outside the computation |
| disc148-sqrt-3 | `x^6 + 2*x^5 + 4*x^4 + 4*x^3 + 40*x^2 + 24*x + 124` | 148 | full ranks 846 and 1860 |
| disc148-sqrt-7 | `x^6 + 2*x^5 + 16*x^4 + 20*x^3 + 168*x^2 + 104*x + 764` | 148 | outside the computation |
| disc568-i | `x^6 + 2*x^5 - 8*x^4 - 4*x^3 + 45*x^2 - 46*x + 50` | 568 | outside the computation |
| disc568-sqrt-7 | `x^6 + 2*x^5 + 10*x^4 + 20*x^3 + 201*x^2 - 94*x + 1208` | 568 | outside the computation |
| disc81-i | `x^6 - 3*x^4 - 2*x^3 + 12*x^2 + 12*x + 17` | 81 | outside the computation |
| disc621-i | `x^6 - 9*x^4 + 6*x^3 + 39*x^2 - 54*x + 58` | 621 | outside the computation |
| disc756-sqrt-7 | `x^6 + 9*x^4 - 4*x^3 + 183*x^2 + 108*x + 1187` | 756 | outside the computation |
| disc1944-sqrt-7 | `x^6 + 3*x^4 + 12*x^3 + 228*x^2 - 360*x + 1828` | 1944 | outside the computation |
| disc1300-sqrt-3 | `x^6 - 11*x^4 + 20*x^3 + 127*x^2 - 380*x + 607` | 1300 | outside the computation |
| disc321-i | `x^6 + 2*x^5 - 4*x^4 - 6*x^3 + 19*x^2 + 8*x + 29` | 321 | outside the computation |
| zeta7plus-nonabelian | `x^6 + 8*x^4 + 19*x^2 + 13` | 49 | outside the computation |

The rational target rank in a profile is the number of ways to choose the specified number of distinct weights on each factor with total weight zero. Over the local maximal order each first cohomology module is free of rank one. Pair lattices come from saturated kernels of the purely imaginary derivations acting on the regular module. The programs take all products of homogeneous divisors of the specified profile. They use the Smith factors in the ambient exterior lattice because the Hodge lattice is saturated in that lattice. Full modular rank thus tests integral generation at the chosen prime.

For the cyclotomic field of conductor seven, the only prime required in the two largest profiles is seven. The additional primes in the output are controls. The independent check in `seventh_cyclotomic.py` expands the pair tensors in the six-letter power basis and performs sparse Gaussian elimination modulo seven. It needs only the Python standard library and compares the result with `seventh_cyclotomic.jsonl`. The lemma for unramified real fields supplies the remaining local conclusions. The full replay checks the finite matrix calculations, while the identification of these matrices with Hodge classes uses the proofs in the paper.

### Exact Smith factors for the four-factor profiles

The weight count bounds the rational rank by `r`. The program finds a nonzero integer minor of size `r` by pivoting modulo 65521. The product of the nonzero Smith factors divides its absolute determinant. Taking the gcd with additional such determinants can shorten the factorization. This gives a finite list of possible prime divisors directly from the matrix.

For each prime `p` on that list, the rank `s` modulo `p` gives exactly `r − s` factors divisible by `p`. If the determinant bound has valuation `r − s`, each of these factors has valuation one. Otherwise take an `s` by `s` pivot block invertible modulo `p`. Elimination using its inverse modulo `p²` leaves a Schur complement divisible by `p`. Full rank `r − s` after division and reduction modulo `p` proves that all remaining valuations are one. The program checks this condition and stops with an error if a higher power remains unresolved. Combining the primary factors in divisibility order gives the integral Smith factors.
