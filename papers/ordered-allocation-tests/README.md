# When Adaptation Saves Lists in Two-Resource Allocation

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25262602-blue.svg)](https://doi.org/10.5281/zenodo.25262602) · Originally published 2026-12-16 ([10.5281/zenodo.25262603](https://doi.org/10.5281/zenodo.25262603))

Tavis Rudd · December 2026

[Manuscript (PDF) ↗](https://tavisrudd.github.io/ordered-allocation-tests/main.pdf) · [TeX source](main.tex)

An unknown monotone binary table tells whether the resources left after selecting jobs suffice to finish a task. We append immutable menus to lists and observe only the optimal total reward after each append, including one unit for finishing. How many fresh lists are needed to identify the table? Let $s$ be the smaller of the two capacities and let rewards range over $1+j/q$ for a given positive integer $q$ and all integers $j\ge0$. We prove that deterministic adaptive strategies need $s/(q(q+1))+O(1)$ lists in the worst case. Fixed designs need $\Theta(1+s/q)$ lists. On a square of capacity $n^2$ per resource with $q=n$, four adaptive lists suffice while every fixed design needs at least $n/4$. Each failed comparison in a staircase search rules out a region of loads, limiting the effect of old offers on later readings.

## Build

Run `make update` to build the PDF with Nix. Run `make check` to rebuild it and compare the bytes.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## License

See [LICENSE](LICENSE).
