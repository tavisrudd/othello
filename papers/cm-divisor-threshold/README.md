# Ramification and Integral Products of Divisors on Abelian Varieties

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24785809-blue.svg)](https://doi.org/10.5281/zenodo.24785809)

Tavis Rudd — December 2026.

## Read the paper

[Open the paper (PDF)](cm_divisor_threshold.pdf)

A point on a complex abelian variety has degree one. The intersection of as many divisors as the dimension can have degree divisible by a fixed prime for *every* choice of the divisors. Which primes occur, and how much of the integral Hodge lattice do divisors generate on powers?

## Main results

1. For a maximal-order real multiplication variety with the full special linear Hodge group, or a maximal-order CM variety with full norm-one Hodge torus, the point-class index is the gcd of the mixed values of the norm of the real field. A prime `p` occurs exactly when some ramification index above it is at least `p`. The paper gives valuation bounds that agree when all those indices are less than `2p`. An explicit quintic local example shows why the upper bound can be strict.
2. On a simple sextic CM threefold the codimension-two index is two exactly when two ramifies in the real cubic field. On powers of a simple quartic CM surface the paper proves divisor generation in codimensions two and three away from two, and integrally for odd real discriminant.
3. On every power of the Jacobian of `y² = x⁷ − 1`, divisor products generate the integral Hodge classes of codimension two and three. Integral Fourier duality gives algebraicity in dimensions up to three as well. The two ranges cover every degree on the Jacobian and its square.

## How the proof works

The Pfaffian of a local alternating divisor form is a norm. Polarizing lets each argument vary independently. After separating residue fields, multiplication in a totally ramified degree-`e` order reduces to a triangular matrix with one repeated diagonal entry. Its polarized determinant retains a factor of `p` precisely when `e ≥ p`. In degree three the adjugate of the same norm computes the codimension-two lattice independently of the top intersection.

## Proof and evidence

The ramification criterion, its bounds and the single-threefold index have proofs in the text. The quartic surface theorem uses two finite integer Smith calculations. The sextic-power computations run on fourteen specified fields, with the two largest profiles checked on three. For the Jacobian itself a separate standard-library calculation recovers the two necessary ranks, 90 and 1,860, directly from the cyclotomic power basis at seven. Full rank at every relevant ramified prime and a separate proof at unramified primes imply the Jacobian result. The exact linear algebra and the ancillary numerical comparisons are described in the [verification guide](verification/README.md).

The algebraicity of the minimal curve class on the very general principally polarized fourfold with real multiplication by the maximal real subfield of the sixteenth cyclotomic field remains open.

## Verification

With Nix and flakes enabled, run from the repository root:

```sh
nix develop .#manuscript -c make check
nix develop .#manuscript -c ./verification/check.sh --full
```

The first command builds the manuscript, checks its references and replays the short verification. The second reproduces the complete numerical supplement using PARI/GP. The verification guide specifies the resource requirements and expected outputs.

## Files

- [Manuscript source](cm_divisor_threshold.tex) and [sections](sections/)
- [Bibliography](refs.bib)
- [Verification programs and expected results](verification/)
- [Pinned build environment](flake.nix) and [Makefile](Makefile)

## Citation

Tavis Rudd, *Ramification and Integral Products of Divisors on Abelian Varieties*, December 2026. DOI [10.5281/zenodo.24785809](https://doi.org/10.5281/zenodo.24785809). Cite the revision used for a computation.

## License

[Creative Commons Attribution 4.0 International](LICENSE).
