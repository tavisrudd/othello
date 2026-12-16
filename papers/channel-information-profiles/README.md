# Which Information Profiles Can Finite Channels Realize?

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25303120-blue.svg)](https://doi.org/10.5281/zenodo.25303120) · Originally published 2026-12-16 ([10.5281/zenodo.25303121](https://doi.org/10.5281/zenodo.25303121))

Tavis Rudd · December 2026

[Read the paper (PDF)](https://tavisrudd.github.io/channel-information-profiles/main.pdf) · [Source](main.tex)

Two dependent input blocks pass through independent copies of the same channel. What fraction of their mutual information survives? We ask which fractions a single input law can realize simultaneously for a finite list of channels. The closure of the attainable profiles is the polytope cut out by the less noisy order. Every point in its relative interior occurs at finite block length. For two ordered channels, equality of the fractions forces the observed pairs to simulate each other by independent local processing. If any common value strictly between zero and one occurs, every such value occurs. Two tests on single uses of the channels decide this question for rational tables. Together with conditions for exact recovery and privacy, this characterizes all finite profiles for two channels. At opposite endpoints the conditions can still involve arbitrarily long words. Even for four input letters and binary outputs, the shortest witness can grow exponentially in the bit length of the channel description.

## Reading guide

* Sections 1 and 2 characterize the closure and derive the sharp entropy test for splitting a block.
* Section 3 treats exact zeros and ones.
* Section 4 tests equality for a fixed law by local simulation. It characterizes the possible common fractions when the law can vary.
* Section 5 constructs two input laws with disjoint output supports at one receiver and identical laws at another. It gives a decision procedure when overlap at the first receiver is an equivalence relation.
* Section 6 handles a family of rank-two tables. The appendix explains why allowing signed weights changes the question.

## Build

From this directory run `nix develop .#manuscript --command make check` to rebuild in a temporary directory and compare the PDF byte for byte. Run `nix develop .#manuscript --command make pdf` to regenerate it.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Which Information Profiles Can Finite Channels Realize?*, preprint, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
