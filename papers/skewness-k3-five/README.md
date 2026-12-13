# A K3 Period for Sample Skewness with Five Observations

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Arithmetic replay](verification/README.md)

We prove that the density at zero of unadjusted sample skewness for five independent observations from the same nondegenerate normal law is

$$
\frac{\Gamma(1/8)\Gamma(3/8)}{6\pi\,\Gamma(5/8)\Gamma(7/8)}.
$$

The density is a period of a K3 surface. To determine its absolute scale without equations for an isomorphism, we mark two conjugate elliptic surfaces and bound the denominator of a rational ratio of squared periods. A short rational enclosure then singles out the value.

## From a sample to a period

Use the average of the five centered powers for each moment. The skewness is the third such moment divided by the second to the power 3/2. The direction of the centered sample is uniform on a sphere. At skewness zero, each ordering of the five coordinates gives the same integral T. The density is $20T/\pi^2$.

A torus meets a vanishing sphere once. This identifies the integral cycles used to compare T with the elliptic value $T_*=4kK(k)^2/15$, where the modulus is $k=\sqrt{2}-1$. A local differential estimate forces $8(T/T_*)^2$ to be an integer. The appendix puts it strictly between 7 and 9.

## Build

Run `make verify` with CPython 3.12 or 3.13 to compare the rational calculation with the supplied transcript. The [verification guide](verification/README.md) gives the exact inputs and scope. With Nix and flakes enabled, `make check` also rebuilds the paper and compares PDF bytes. Use `make update` to regenerate the PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *A K3 Period for Sample Skewness with Five Observations*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
