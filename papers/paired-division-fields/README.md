# Intersections of Division Towers for Hyperelliptic Jacobians with Paired Branch Points

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25219847-blue.svg)](https://doi.org/10.5281/zenodo.25219847) · Originally published 2026-12-15 ([10.5281/zenodo.25219848](https://doi.org/10.5281/zenodo.25219848))

Tavis Rudd · December 2026

[Read the paper](main.pdf) · [Source](main.tex)

Consider hyperelliptic curves whose branch points come in pairs with independently varying scales and fixed nonzero ratios different from 1 and −1. Over the complex function field of the scales, we determine the intersection of the full two-power division fields of the Jacobians attached to any two or more distinct sets of pairs. The intersection is already attained at four-torsion. For fixed common pairs it is a fixed elementary abelian extension or one quadratic step above it. The parity of the ratio multiplicities selects the extension. Every choice indexed by a binary vector on the shared ratios occurs with enough additional pairs. The common field and the four-division field of the shared pairs can have the same degree with neither containing the other.

## Why compare the fields themselves?

Start with a red pair and a blue pair, with different ratios even
up to inversion. Make two curves of genus two by adding a different
red pair to each, with the original red ratio. Use the four shared
points to build an elliptic curve. Its four-division field and the
common part of the two original towers both have degree eight.
Their intersection has degree four. Even the full towers cannot
supply the missing square root on either side.

## Reading the result

1. **Section 1** gives the parity rule. Group the pairs by the ratio of
   their two points. Check the multiplicity of each ratio in each curve.
2. **Section 2** explains why passing to higher torsion cannot change
   the answer. Moving a single private pair isolates a full congruence
   subgroup on one curve.
3. **Section 3** identifies the square roots that survive. A ratio
   occurring only outside the shared points can still affect the answer.
4. **Section 4** separates rational product monodromy from simultaneous
   independence modulo eight.

The scales vary independently over the complex numbers. The paper
makes no assertion about specialization to number fields.

## Rebuild

With Nix flakes enabled, run `make check` to rebuild in a temporary
directory, check the log and compare the PDF byte for byte. Use
`make update` to regenerate it. The proofs require no computation.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Intersections of Division Towers for Hyperelliptic Jacobians with Paired Branch Points*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
