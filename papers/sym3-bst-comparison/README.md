# A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886219-blue.svg)](https://doi.org/10.5281/zenodo.24886219)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym3-bst-comparison.pdf) · [TeX source](sym3-bst-comparison.tex) · [Mathematical supplement](height-calculation.md) · [Verification guide](verification/README.md)

**We prove from certified height and derivative enclosures that $1/638976$ is the unique positive rational of height at most $10^8$ consistent with the normalized quadratic Taylor coefficient of the symmetric cube of the elliptic curve 39a1.** The normalization uses the primitive period and the height determinant of two projected Ceresa cycles at the Buhler–Schoen–Top parameter $t=5/2$. The quadratic coefficient is the leading coefficient if the central value vanishes. Both central vanishing and exact equality with the rational remain open.

## The comparison

For $E:y^2+xy=x^3+x^2+x$, let $L(s)=L(\mathrm{Sym}^3 E,s)$. In the half-difference normalization the absolute height determinant is $R=28850.69503841322385966\ldots$ and the primitive period is $\Omega=50.33566216074022234079\ldots$. The original Buhler–Schoen–Top correspondence scales each of these two cycles by six, so its determinant is $36^2R$.

$$
\begin{aligned}
4.54545660104938243 &\le L''(2)\le 4.54545660104967553,\\
1.5650040064102056 &\le 10^6\frac{L''(2)}{2\Omega R}\le 1.5650040064103066 .
\end{aligned}
$$

Cusp limits fix the absolute height frames independently of the derivative. The search covered every reduced positive fraction with numerator and denominator at most $10^8$. Its bound, the cycles and the period were fixed before the corrected quotient was evaluated. Results for three provisional frames were already known. The certified relative agreement is within $3.3\times10^{-14}$. Substituting the separate numerical PARI derivative while retaining the height and period enclosures gives absolute agreement within $2.3\times10^{-44}$. [Registration record](verification/stage2f/candidates.org)

The registered square-class prediction **failed at 13**. It required even valuations away from 2 and 3 after division by $12/39^2$, whereas the matching rational gives $13/2^{16}$. A subsequent check of Dummigan–Watkins, Proposition 4.2, corrected the local exponent from $-2$ to $-1$. Changing that exponent alone gives $2^{-16}$. The arithmetic origin of this remaining power of two is open.

## Reproduction

From the paper root run `bash verification/replay.sh --check` for the portable arithmetic or `make release-check` for the computational checks, claim map and a byte-identical rebuild of the PDF. The geometric identifications and the validated derivative computation are inputs to the comparison. The supplement derives the height corrections, and the verification guide gives the transport, quadrature and native certificate replay commands. [Verification guide](verification/README.md) · [Claim map](verification/claim-map.json)

The direct and reciprocal diagonal balls and the mixed ball have separate transport records. The native certificate is paired with its local-data file and point-order check. [Diagonal transport](verification/stage2d/transport/transport.out) · [Mixed transport](verification/stage2d/transport/mixed.out) · [Derivative certificate](verification/stage2d/lvalue/sym3.cert) · [Native check](verification/stage2d/lvalue/ergodis-check.out)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *A Symmetric Cube Leading-Term Comparison for the Buhler–Schoen–Top Cycles*, draft, December 2026, DOI
[10.5281/zenodo.24886219](https://doi.org/10.5281/zenodo.24886219). The repository
is `tavisrudd/sym3-bst-comparison` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
