# Rational Cusps of Lovász Theta for Powers of Cycles

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25221680-blue.svg)](https://doi.org/10.5281/zenodo.25221680) · Originally published 2026-12-15 ([10.5281/zenodo.25221681](https://doi.org/10.5281/zenodo.25221681))

Tavis Rudd · December 2026

[Read the paper](main.pdf) · [Source](main.tex)

Join two distinct vertices of a cycle of length $p$ when their cyclic distance is less than $b$. We prove that the Lovász number, as a function of $p/b$, has a vertical left tangent and a horizontal right tangent at every reduced rational $a/c>2$. The changes from the left and right have respective powers $1-2/a$ and $1+2/a$, with explicit positive magnitudes. The two powers come from the displacement of one progression of zeros in the exact formula for theta. On the circle with closed adjacency radius $c/a$, we determine the optimal finite sampling error. The best value eventually stays constant for exactly $a$ consecutive sample sizes at a time.

## Why the direction matters

Near the pentagon ratio 5/2, halving a small change in the ratio multiplies the loss from below by about $2^{-3/5}$ and the gain from above by about $2^{-7/5}$. For closed adjacency radius 2/5, the best large regular samples have sizes 2 modulo 5. Even placing points freely cannot beat the last such grid within budget.

Section 1 relates theta to the periodic Turán constant. Section 2 derives the two powers. Sections 3 and 4 treat sampling and the small-support limit. The estimates concern theta alone and give no corresponding rate for Shannon capacity.

## Build

Run `make check` with Nix flakes enabled to compare a clean build with the included PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Rational Cusps of Lovász Theta for Powers of Cycles*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
