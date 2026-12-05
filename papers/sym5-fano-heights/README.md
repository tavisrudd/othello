# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24852205-blue.svg)](https://doi.org/10.5281/zenodo.24852205)

Tavis Rudd · December 2026 · Draft

[Manuscript (PDF)](sym5_fano_heights.pdf) · [Verification and replay](verification/README.md) · [Computational claim map](verification/claim-map.json)

Two Fano surfaces on the fifth power of the elliptic curve 176c2 give a height determinant $`R`$. With the primitive period $`\Omega`$, put $`q=L''(3)/(2\Omega R)`$ and $`q_0=1/(2^{13}11^3)`$. Under the exceptional-line and diagonal-frame hypotheses in the manuscript's status table, $`|q/q_0-1|<5.08\times10^{-45}`$ without using central vanishing. The computed Tamagawa factor $`c_{11}=1620/1331`$ accounts exactly for the factor $`11^3`$ in the denominator of $`q_0`$. Rationality of $`q`$ and its exact equality with $`q_0`$ remain open.

The only nonzero finite height entry is the second diagonal, $`(496/45)\log 11`$. Transport of the two normal functions on the parameter line gives $`R=128422088.586074980635\ldots`$ under the geometric hypotheses. The analytic enclosure for $`\kappa=L''(3)/(2\Omega)`$ is independent of the height computation. Its relative radius is below $`5.08\times10^{-45}`$ and improves to $`3.21\times10^{-49}`$ using the companion's theorem $`L(3)=0`$.

Under the realization and finiteness hypotheses, the normalized leading-term formula holds exactly when $`q I^2=(810/1331)2^{k_2}Js`$. Here $`I`$ is the saturation index of the cycles, $`J=2^{j_2}5^{j_5}`$ compares the primal and dual lattices, and $`s`$ is the product of the Bloch–Kato group orders. The arithmetic side is a unit at seven.

The finite-index realization hypotheses give $`I=180N`$ with integral $`N`$, independently of the numerical agreement. At $`q=q_0`$ the factors $`11^3`$ cancel, and $`180^2`$ absorbs the full $`3^4`$. The remaining condition fixes the odd part of $`N^2/s`$ and isolates the dyadic volume:

```math
N^2/s=2^{10+k_2+j_2}5^{j_5-1}.
```

The bound $`0\le j_5\le2`$ therefore gives a testable prediction. If the leading-term formula holds at $`q=q_0`$ and the five-primary Bloch–Kato group has square order, then $`j_5=1`$. Its value, the absolute dyadic volume and the remaining global indices and group orders are open.

From this directory, run `make release-check` to build the manuscript, compare its PDF with a fresh pinned build, check the portable finite certificates and run the fast Green, analytic endpoint, and arithmetic checks. See the [verification guide](verification/README.md) for dependencies, the full Green continuation and native geometric replays.

The standalone repository **sym5-fano-heights** is the public home of the draft and its verification supplement.

## Citation

Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power
of an Elliptic Curve*, draft, December 2026, DOI
[10.5281/zenodo.24852205](https://doi.org/10.5281/zenodo.24852205). The repository
is `tavisrudd/sym5-fano-heights` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
