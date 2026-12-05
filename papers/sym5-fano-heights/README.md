# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24852205-blue.svg)](https://doi.org/10.5281/zenodo.24852205)

Tavis Rudd · December 2026 · Draft

[Manuscript (PDF)](sym5_fano_heights.pdf) · [Verification and replay](verification/README.md) · [Computational claim map](verification/claim-map.json)

Two Fano surfaces give cycles on the fifth power of the elliptic curve 176c2. In the specified rational normalization the finite contribution to their height matrix is zero except for the second diagonal entry, where it equals \((496/45)\log 11\). The note evaluates the complex integrals by transport on the parameter line and also gives a diagonal formula on the source Jacobians.

Conditional on the geometric identification of the integral source and the mixed and diagonal arithmetic frames, the computed absolute height determinant is \(R\approx128422088.58607498\). The quotient \(R/(2^{13}11^3)\) agrees with an earlier numerical value of \(\kappa=L''(3)/(2\Omega)\); the relative difference from its recorded 31-digit decimal is approximately \(4.4\times10^{-32}\). Establishing the geometric identifications and the rationality of \(\kappa/R\) remains open.

From this directory, run `make release-check` to build the manuscript, compare its PDF with a fresh pinned build, check the portable finite certificates and run the fast Green calculation. See the [verification guide](verification/README.md) for dependencies, the full Green continuation and native geometric replays.

The standalone repository **sym5-fano-heights** is the public home of the draft and its verification supplement.

## Citation

Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power
of an Elliptic Curve*, draft, December 2026, DOI
[10.5281/zenodo.24852205](https://doi.org/10.5281/zenodo.24852205). The repository
is `tavisrudd/sym5-fano-heights` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
