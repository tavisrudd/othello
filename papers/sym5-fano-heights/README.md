# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24852205-blue.svg)](https://doi.org/10.5281/zenodo.24852205)

Tavis Rudd · December 2026 · Draft

[Manuscript (PDF)](sym5_fano_heights.pdf) · [Verification and replay](verification/README.md) · [Computational claim map](verification/claim-map.json)

Two Fano surfaces give cycles on the fifth power of the elliptic curve 176c2. In the specified rational normalization the finite contribution to their height matrix is zero except for the second diagonal entry, where it equals $`(496/45)\log 11`$. The note evaluates the complex integrals by transport on the parameter line and also gives a diagonal formula on the source Jacobians.

For the named cycles the regulator enclosure is conditional on the exceptional-line comparison at eleven and the diagonal arithmetic frame comparisons. The paper computes the two marked branch derivatives, proves the filtered denominator and deduces exact monodromy compatibility from the geometric source. At eleven the paper compares the ordinary specialized cycle classes and computes the generic arithmetic order zero of the chordal frame. The regulator still depends on the boundary and target support in the mixed comparison and the remaining diagonal specializations, including those at two and three. Under these hypotheses the transport gives the absolute height determinant $`R=128422088.586074980635\ldots`$. For $`\kappa=L''(3)/(2\Omega)`$ and $`q_0=1/(2^{13}11^3)`$, independent ball calculations give $`|\kappa/(R q_0)-1|<5.08\times10^{-45}`$ without using central vanishing. The relative radius of the analytic enclosure is below $`5.08\times10^{-45}`$ and improves to $`3.21\times10^{-49}`$ using the companion's theorem $`L(3)=0`$. Rationality and exact equality remain open.

Under the rank-two finite-realization and finite-index hypotheses, the saturation index of the named pair satisfies $`180\mid I`$, independently of the numerical comparison or the leading-term conjecture. The local calculation gives $`c_{11}=1620/1331`$. With the paper’s realization and finiteness assumptions, the leading-term formula holds exactly when $`(\kappa/R) I^2=(810/1331)2^{k_2}Js`$. Here $`J`$ compares primal and dual finite lattices, $`s`$ is the product of the Bloch–Kato group orders, and the dyadic exponential volume $`2^{k_2}`$ remains to be determined. The arithmetic side is a unit at seven.

From this directory, run `make release-check` to build the manuscript, compare its PDF with a fresh pinned build, check the portable finite certificates and run the fast Green, analytic endpoint, and arithmetic checks. See the [verification guide](verification/README.md) for dependencies, the full Green continuation and native geometric replays.

The standalone repository **sym5-fano-heights** is the public home of the draft and its verification supplement.

## Citation

Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power
of an Elliptic Curve*, draft, December 2026, DOI
[10.5281/zenodo.24852205](https://doi.org/10.5281/zenodo.24852205). The repository
is `tavisrudd/sym5-fano-heights` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
