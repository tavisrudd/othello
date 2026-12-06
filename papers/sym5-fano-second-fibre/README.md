# A Second Leading-Term Comparison for a Symmetric Fifth Power

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24886283-blue.svg)](https://doi.org/10.5281/zenodo.24886283)

Tavis Rudd · December 2026

[Manuscript (PDF)](sym5_fano_second_fibre.pdf) · [TeX source](sym5_fano_second_fibre.tex) · [Verification guide](verification/README.md)

**We prove from the recorded height and derivative enclosures that, for $E:y^2=x^3-3024x-26136$, the quadratic Taylor coefficient of $L(\mathrm{Sym}^5 E,s)$ at $s=3$, divided by the primitive period and the height determinant of two Fano cycles, agrees with $405/29^3$ to relative error less than $1.13\times10^{-6}$.** The shape of $405/29^3$ is the one the exact leading-term criterion predicts at this fibre, with $29^3$ in the role that $11^3$ plays for 176c2. Of the 31 fractions of the allowed shape with numerator and denominator at most $10^6$ in a coarser enclosure, among them $289/17400$, the direct derivative interval retains only $405/29^3$. Exact equality and central vanishing remain open.

## The comparison

The two cycles are the full direct and reciprocal traces on the fibre $u=3/2$. With $R$ their absolute Beilinson–Bloch height determinant and $\Omega$ the primitive period in the Néron differential, the direct enclosures give

$$
\begin{aligned}
L''(3)&\in[19.9297367084782699,19.9297815493063055],\\
q=\frac{L''(3)}{2\Omega R}&\in[0.016605828217084690,0.016605865579298671].
\end{aligned}
$$

The split multiplicative factor at 29 is $3240/29^3$, eight times the candidate. At the comparison fibre 176c2 the corresponding factor is $1620/11^3$. The coarser enclosure comes from the smoothed sums with cutoff $10^{10}$. The square-class search runs over reduced fractions in it with numerator and denominator at most $10^6$ whose shape the conditional leading-term formula allows.

The nonzero second derivative and even functional equation give order exactly two **if** $L(3)=0$. Substituting a separately evaluated scalar certificate sharpens the relative error bound to $8.1\times10^{-9}$.

The two companion papers supply the height conventions and the construction and independence of the cycles. [Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve](https://doi.org/10.5281/zenodo.24852205) · [Selmer Rank in a Symmetric Fifth-Power Family](https://doi.org/10.5281/zenodo.24882643)

## Reproducing the comparison

From the paper root, run `bash verification/replay.sh` for the portable arithmetic checks or `make release-check` for those checks, the claim map, and a byte-for-byte clean build of the PDF. The numerical checker takes the native derivative and prime-trace receipts, local height coefficients and real contour endpoints as inputs. It recomputes the period, height determinant, quotient, refined interval and finite selection. [Numerical evidence and its scope](verification/README.md)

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
