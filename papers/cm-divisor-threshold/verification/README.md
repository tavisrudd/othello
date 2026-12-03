# Computational checks

The verification programs for v0.3.0 compute divisor-product ranks and
Smith factors in exterior powers of arithmetic models of CM homology.
They also compute polarized norm contents with integer arithmetic.

From the paper root, with PARI/GP 2.17.3, Python 3, Bash, a C++17 compiler,
sha256sum, and cmp installed, run the fast and full replays.

```sh
./verification/check.sh --fast
./verification/check.sh --full
```

The Nix shell in the paper root provides these tools. With Nix, prefix
either command with `nix develop .#manuscript -c`. Both modes verify
`SHA256SUMS` and compare regenerated outputs byte for byte. `BYTES`
records the sizes of scripts and outputs. Fast mode runs the residue,
cube and mixed-norm checks below. It also checks conjugation on 18
fields, validates the fourteen-field tables, and replays the surface,
fourfold and seventh-cyclotomic singleton computations. Full mode
additionally regenerates the field-specific Smith, modular-rank and
closeout tables. It requests up to 4 GB of PARI stack. Selection
environment variables are cleared before the replay.

The programs verify finite matrix and norm calculations. The proofs in
the paper identify the Hodge group, relate product matrices to integral
Hodge classes, and apply the Fourier correspondences.

## Odd-prime residue and Jacobian cube

`residue_products.py` enumerates all products of two and three basis
divisors in the 16 Künneth profiles for the six residue algebras described
in the paper. The product columns are integral and split by their
degrees on each factor and algebra component, and by total exponents
at the real places. `residue_rank.gp` checks each block's exact rank
and finds a nonzero minor of that size by pivoting modulo 65521. It
reduces the matrix at every odd prime dividing the minor. In the
96 model/profile records of `residue_products.jsonl`, the only odd rank losses are
one in profile (6) and two in profile (3,3), both at three and both
for the models with a totally ramified real cubic. These ranks give
the number of cyclic factors, with exponent information supplied
separately where stated in the paper.

`residue_blocks.jsonl` gives the dimensions, exact ranks,
minor row and column sets, signed integer determinants, determinant
factorizations and the odd-prime ranks for the nonempty blocks. Row
and column indices are one-based. The rows are the ascending exterior
words that occur in the block. The columns are the recursively generated
nondecreasing divisor tuples with nonzero products in the block. The
`grade` array first records the component degrees on each factor and
then the total exponents at the real places in the model order.
For a model piece with two conjugate components its exponent is
recorded at the lower component index and its partner has a zero
entry. Regenerate both files from the paper root with

```sh
nix develop .#manuscript -c python3 verification/residue_products.py --blocks residue_blocks.jsonl > residue_products.jsonl
```

Run this command in a scratch directory containing the source distribution
if comparing regenerated files with the released checksums. The usual
verification entry point makes that comparison in a temporary directory.


`jacobian_cube.py` checks the coefficients of the Eisenstein model
against its reduction and recomputes the fourteen graded ranks modulo
seven. They sum to 288, the independent torus weight count in profile
(3,3,2). `jacobian_cube_pfaffian.cpp` independently uses the basis
1, ζ, ..., ζ⁵ of the cyclotomic order. It forms 352 divisors from a
fixed 32-bit generator seeded at 314159265 and computes the divided
fourth powers by Pfaffians. It scans the deterministically permuted
exterior basis and finds a 288-square minor after 294 rows, with
determinant 2 modulo seven in the order recorded by the script.
The seed determines only which columns and rows witness the rank.
Both methods use exact arithmetic.

## Polarized norm controls

The norm content scripts compute the determinant of multiplication by
a generic element in an integral basis. Each coefficient indexed by a
multiplicity tuple is multiplied by the product of the multiplicity
factorials. The gcd gives the polarized content. `content-smoke.gp`
independently evaluates the mixed determinants using inclusion and
exclusion on basis tuples for the quartic and quintic examples. The
contents are 8 and 20. Fast mode also recomputes the nine quartic
maximal-order norm contents. Full mode checks the entire Eisenstein table.

## Supplement Table S1. Sextic fields and rank checks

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
