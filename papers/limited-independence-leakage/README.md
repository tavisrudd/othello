# Sharp Product Bounds under Limited Independence and a Distance-Five Threshold for Quantum Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25213743-blue.svg)](https://doi.org/10.5281/zenodo.25213743) · Originally published 2026-12-14 ([10.5281/zenodo.25213744](https://doi.org/10.5281/zenodo.25213744))

Tavis Rudd · December 2026

[Working note (PDF)](https://tavisrudd.github.io/limited-independence-leakage/main.pdf) · [TeX source](main.tex)

How many coordinates must be independent to control the expectation of a product? We prove that for $k$-wise independent complex variables in the unit disk, the optimal power of the total variance in the factorization error is $\lfloor k/2\rfloor$. Matching examples on the unit circle give the sharp dependence on the variance and the independence order up to absolute constants inside the power. The proof bounds the cost of reaching a given number of active coordinates and returning to the constants. Its operator form gives a threshold for pure quantum codes. At distance five and above, every continuous path of product unitaries between projectively distinct exact physical gates reaches a common time when the probability of remaining in the code is exponentially small in the distance for every input. At distance four, a product path can implement a logical Pauli with arbitrarily little leakage on every input throughout.

## Reading the proof

- [The product estimate](support.tex) explains why each gain of one variance power takes two more independent coordinates.
- [Sharpness](lower.tex) constructs dependent signs with the required low moments and transfers the example to a quantum subspace.
- [The threshold](threshold.tex) shows what changes between distances four and five. Survival means passing a test of the original code, with no intermediate recovery.
- [Approximate independence](approximate.tex) gives a finite-alphabet error bound.

## Related work

[Robust Local-Unitary Rigidity of Stabilizer AME States](https://github.com/tavisrudd/ame-lu) studies average leakage for encoders from absolutely maximally entangled states. [Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes](https://github.com/tavisrudd/transversal-survival) allows degeneracy under bounds on the checks and requires distinct logical actions.

## Build

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Product Bounds under Limited Independence and a Distance-Five Threshold for Quantum Codes*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
