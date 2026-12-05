# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24852205-blue.svg)](https://doi.org/10.5281/zenodo.24852205)

Tavis Rudd · December 2026 · Draft

[Manuscript (PDF)](sym5_fano_heights.pdf) · [Verification and replay](verification/README.md) · [Computational claim map](verification/claim-map.json)

**For the symmetric fifth power of the elliptic curve 176c2, the ratio of the central second derivative of the L-function to the height determinant of two explicit algebraic cycles agrees with the rational number 1/(2¹³·11³) to 44 digits, with every geometric input to the height computation proved.** With $`R`$ the Beilinson–Bloch height determinant of two Fano surfaces on $`E^5`$ and $`\Omega`$ the primitive period,

```math
q=\frac{L''(\mathrm{Sym}^5 E,3)}{2\Omega R},\qquad \left|\frac{q}{q_0}-1\right|<5.08\times10^{-45},\qquad q_0=\frac{1}{2^{13}\,11^{3}} .
```

The height calculation covers both marked traces throughout the closed dyadic disk, including its two anchor limits. The displayed analytic bound uses the functional equation and the primitive period.

> To our knowledge, this is the first numerical comparison with the Beilinson–Bloch leading-term prediction in which the height pairing is evaluated on explicitly constructed homologically trivial cycles of codimension greater than one, for a motive that does not reduce to the Birch and Swinnerton-Dyer conjecture for an abelian variety.
>
> To our knowledge, no earlier numerical comparison of a central second derivative with a 2×2 Beilinson–Bloch height determinant of algebraic cycles has been published.

## What is proved, assumed and open

- **Proved.** The only nonzero finite height entry is $`(496/45)\log 11`$, on the second diagonal. The mixed entry is proved: the models at the exceptional fibre glue to a global model with compact cup $`144`$, and the normalized mixed frame contributes $`144\log 11`$. The diagonal frames are dyadic units. With their target orders at three and eleven, transport of the two normal functions gives $`R=128422088.586074980635\ldots`$. The computed Tamagawa factor $`c_{11}=1620/1331`$ accounts exactly for the $`11^3`$ in $`q_0`$. The factor $`2^{13}`$ is not yet explained: it depends on the undetermined dyadic volume and global lattice data.
- **Assumed for the exact criterion.** The arithmetic equivalence below uses the stated realization, nondegeneracy, finite-index and finiteness hypotheses.
- **Independent of the heights.** The enclosure of $`L''(3)/(2\Omega)`$ has relative radius below $`5.08\times10^{-45}`$, and below $`3.21\times10^{-49}`$ using the companion paper's theorem $`L(3)=0`$.
- **Open.** Rationality of $`q`$ and its exact equality with $`q_0`$.

## The exact leading-term criterion and a prediction

Under the realization and finiteness hypotheses, the normalized leading-term formula holds exactly when

```math
q\,I^2=\frac{810}{1331}\,2^{k_2}\,J\,s,
```

where $`I`$ is the saturation index of the cycles, $`J=2^{j_2}5^{j_5}`$ compares the primal and dual lattices, and $`s`$ is the product of the Bloch–Kato group orders. The arithmetic side is a unit at seven. The finite-index realizations give $`I=180N`$ with integral $`N`$, independently of the numerical agreement. At $`q=q_0`$ the factors $`11^3`$ cancel and $`180^2`$ absorbs the full $`3^4`$, leaving

```math
N^2/s=2^{10+k_2+j_2}5^{j_5-1}.
```

Since $`0\le j_5\le2`$, square order of the five-primary Bloch–Kato group would force $`j_5=1`$ if the formula holds. In the same way, square order of the two-primary group would force $`k_2+j_2`$ to be even; square order is less secure to assume at two than at five. That value, the absolute dyadic volume and the remaining global indices and group orders are open.

## Reproducing the results

From this directory, `make release-check` builds the manuscript, compares its PDF with a fresh pinned build, checks the portable finite certificates and runs the fast Green, analytic endpoint and arithmetic checks. The [verification guide](verification/README.md) covers dependencies, the full Green continuation and the native geometric replays.

## Citation

Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power
of an Elliptic Curve*, draft, December 2026, DOI
[10.5281/zenodo.24852205](https://doi.org/10.5281/zenodo.24852205). The repository
is `tavisrudd/sym5-fano-heights` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
