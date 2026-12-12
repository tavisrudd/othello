# Reconstructing the Distribution of Sample Skewness at Fixed Sample Size

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25112671-blue.svg)](https://doi.org/10.5281/zenodo.25112671) · Originally published 2026-12-12 ([10.5281/zenodo.25112672](https://doi.org/10.5281/zenodo.25112672))

Tavis Rudd · Working notes · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Build instructions](verification/README.md)

How can we recover the distribution of sample skewness for a given number of independent observations from a common normal distribution? We prove that for every sample size n ≥ 3, a linear differential system of dimension n − 2 determines the density from its upper endpoint. Integration by parts on a sphere gives the system. At each critical value we give the correction that converts analytic continuation into the density on the next interval. For six observations the derivative of the density satisfies a minimal second-order equation. A single real integral of a Gauss hypergeometric function gives the density and, with a linear weight, the distribution function.

## Reading guide

For six observations, start with Section 4. The density has a corner at zero and a vertical tangent at skewness 1/√2. Section 4.3 gives one real formula for the negative slope on both sides of that tangent. Section 4.2 shows how to integrate it to obtain a density or a tail probability.

For arbitrary sample size, Theorem 1.1 gives the reconstruction. Section 2 derives the equations on the sphere of standardized observations. Section 3 identifies the part of the integral that changes as we cross a critical value.

## Verification

With Nix flakes enabled, run `make check` to rebuild the manuscript and compare the PDF byte for byte. The mathematical arguments are in the text.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Reconstructing the Distribution of Sample Skewness at Fixed Sample Size*, working notes, December 2026, DOI [10.5281/zenodo.25112671](https://doi.org/10.5281/zenodo.25112671).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
