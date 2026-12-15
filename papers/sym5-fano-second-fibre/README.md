# A Second Leading-Term Comparison for a Symmetric Fifth Power

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886283-blue.svg)](https://doi.org/10.5281/zenodo.24886283) · Originally published 2026-12-06 ([10.5281/zenodo.24886284](https://doi.org/10.5281/zenodo.24886284))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-fano-second-fibre/sym5_fano_second_fibre.pdf) · [TeX source](sym5_fano_second_fibre.tex) · [Verification guide](verification/README.md)

**We prove from certified enclosures and the functional equation that, for the elliptic curve $E:y^2=x^3-3024x-26136$, a second fibre of the Fano family, the normalized ratio of the second derivative at the centre of $L(\mathrm{Sym}^5 E,s)$ to the height determinant of two Fano cycles on $E^5$ agrees with $405/29^3$ to relative error below $1.13\times10^{-6}$.** The certified inputs are enclosures of the real heights and of the $L$-series sums. The finite height coefficients on this fibre are a further input: they are computed and recorded in a public supplement, but proved in no manuscript. The local factors of the $L$-function at 2 and 3, and with them its functional equation with the stated conductor, are assumed. Assume in addition the Bloch–Kato leading-term formula, the central vanishing $L(3)=0$, that the two cycles span the rank-two motivic group, finiteness of the Bloch–Kato quotients and nondegeneracy of the height pairing. Then the ratio is rational and lies in one of eight square classes, and no other fraction of the shape the formula allows, with numerator and denominator at most $10^6$, lies in the certified interval. Compared with the curve 176c2, the fibre changes the split multiplicative prime from 11 to 29 and the sign of the discriminant. Exact equality and central vanishing remain open.

**Journal plans.** For journal submission, I intend to consolidate the preprints on the height comparisons for two fibres of the Fano family. See also [the comparison for 176c2](https://github.com/tavisrudd/sym5-fano-heights).

## The comparison

The two cycles are the full direct and reciprocal traces on the fibre $u=3/2$. With $R$ their absolute Beilinson–Bloch height determinant and $\Omega=8U^6V^3/(2\pi)^3$ the Deligne period of the symmetric fifth power, where $U,V$ are the real and imaginary periods of the Néron differential, the direct enclosures give

$$
\begin{aligned}
L''(3)&\in[19.9297367084782699,19.9297815493063055],\\
q=\frac{L''(3)}{2\Omega R}&\in[0.016605828217084690,0.016605865579298671].
\end{aligned}
$$

The nonzero second derivative and even functional equation give order exactly two **if** $L(3)=0$. A separately evaluated enclosure of $L(3)$ sharpens the relative error bound to $5.9\times10^{-9}$.

The square-class search runs over reduced fractions with numerator and denominator at most $10^6$, in the coarser enclosure from the smoothed sums with cutoff $10^{10}$, whose shape the conditional leading-term formula allows. It finds 31 fractions, of which only $405/29^3$ lies in the direct interval. The split multiplicative factor at 29 is $3240/29^3$, eight times the candidate. Without the shape condition about $1.1\times10^4$ fractions of the same height lie in the direct interval, against about $0.09$ expected of the allowed shape; the interval midpoints agree with $405/29^3$ to about $8\times10^{-15}$, an uncertified figure. At 176c2 the corresponding factor is $1620/11^3$; there, proved index divisibilities cancel the common odd part $405$, which survives in the candidate on this fibre.

The manuscript states in one table which inputs are proved, imported, computed or conjectural, and gives the numerical methods and the error budget in an appendix. The two companion papers supply the height conventions and the construction and independence of the cycles. [Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve](https://github.com/tavisrudd/sym5-fano-heights) · [Selmer Rank in a Symmetric Fifth-Power Family](https://github.com/tavisrudd/sym5-fano-family)

## Reproducing the comparison

From the paper root, run `bash verification/replay.sh` for the portable arithmetic checks or `make release-check` for those checks, the claim map, and a byte-for-byte clean build of the PDF. The replay consumes retained outputs of the upstream calculations: the native derivative and scalar certificates with their prime-trace receipts, the finite height coefficients and the real contour endpoints. It checks their identities and mutual consistency and recomputes the period, height determinant, quotient, refined interval and finite selection in exact rational arithmetic. It does not repeat the Green integrations, the finite-place geometry, the $L$-series summation or the trace proofs; a successful replay certifies the arithmetic built on those outputs. [Numerical evidence and its scope](verification/README.md)

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *A Second Leading-Term Comparison for a Symmetric Fifth Power*, December 2026, DOI
[10.5281/zenodo.24886283](https://doi.org/10.5281/zenodo.24886283). The repository
is `tavisrudd/sym5-fano-second-fibre` on GitHub.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
