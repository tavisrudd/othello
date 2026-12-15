# Intersections of Division Towers for Hyperelliptic Jacobians with Paired Branch Points

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25219847-blue.svg)](https://doi.org/10.5281/zenodo.25219847) · Originally published 2026-12-15 ([10.5281/zenodo.25219848](https://doi.org/10.5281/zenodo.25219848))

Tavis Rudd · December 2026

[Read the paper](main.pdf) · [Source](main.tex)

For n ≥ 3 pairs of branch points we consider the hyperelliptic Jacobians obtained by retaining any two or more pairs. The scales vary independently over ℂ and the ratios within pairs are fixed and different from 0, 1, −1. We prove that the simultaneous two-adic image over the function field of the scales is determined by its reduction modulo $2^{n+1}$, and that this exponent is least. The last step contributes n − 1 independent relative quadratic characters to the intersection of the full tower with the compositum of all proper towers, and one more when n = 4. The common field of any two or more distinct towers is already attained at four-torsion. We describe it by radicals. At fixed torsion level $2^m$, the compositum requires at most m + 1 pairs at a time, and this bound too is sharp for m ≥ 2.

## Why simultaneous information matters

Start with four pairs and form the eleven curves on two or more pairs. Comparing any two of their towers only requires division by four. Combine all ten proper towers, however, and they detect four independent relative quadratic characters in the genus-three tower between levels sixteen and thirty-two.

## Why compare the fields themselves?

Start with a red pair and a blue pair, with different ratios even
up to inversion. Make two curves of genus two by adding a different
red pair to each, with the original red ratio. Use the four shared
points to build an elliptic curve. Its four-division field and the
common part of the two original towers both have degree eight.
Their intersection has degree four. Even the full towers cannot
supply the missing square root on either side.

## Reading the result

1. **Section 1** states the joint theorem and the parity rule. Group the pairs by the ratio of
   their two points. Check the multiplicity of each ratio in each curve.
2. **Section 2** explains why passing to higher torsion cannot change
   the common field. Moving a single private pair isolates a full congruence
   subgroup on one curve.
3. **Section 3** identifies the square roots that survive. A ratio
   occurring only outside the shared points can still affect the answer.
4. **Section 4** separates rational product monodromy from simultaneous
   independence modulo eight.
5. **Section 5** explains why deleting whole pairs makes it possible to interpolate the compact action. It computes the degree contributed by the largest necessary sets.
6. **Sections 6–8** determine the least simultaneous level. The decisive distinction is between a relation that holds before capping a boundary circle and one that holds only afterwards.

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
