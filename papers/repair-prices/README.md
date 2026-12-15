# Repair Prices and Subspace Containment in Linear Codes

[Read the working note (PDF)](repair_prices.pdf) · Tavis Rudd · December 2026

We prove two sharp bounds on the information retained by linear repair tables. First we vary the outer relations of a concatenated code and record the minimum number of helpers needed for a repair whose local part is insufficient. Suppose the target is a proper subspace of dimension at least two. Local helpers span it but none has a direction in it. We determine the maximum number of pairs consisting of a target and a set of column directions that give identical prices, up to a common field multiplier. In the second experiment we append one coordinate to each helper. For a known spanning list we determine the exact number of adaptive spanning tests needed to specify a target subspace, even with partial coordinate information. For a varying labelled list and a nonzero target the full second table determines the representation up to linear isomorphism. Over the binary field, eight inequivalent pairs in degree six agree on both tables.

## Two ways to compare designs

* For repair prices, the field multiplication is fixed. On a target of dimension at least two and below the extension degree, the scalar stabilizer gives the exact worst-case ambiguity.
* For tagged spanning tests, a change of ambient linear coordinates preserves the answers. If the list is supplied, each additional independent target coordinate saves a power of the field size in the optimal adaptive procedure.

The final example compares these two notions of equivalence on the same family of one-direction omissions. All proofs are in the text.

## Build

From this directory, run `nix develop .#manuscript --command make check` to build in a temporary directory and compare the PDF byte for byte. Run `nix develop .#manuscript --command make pdf` to update the PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Repair Prices and Subspace Containment in Linear Codes*, working note, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
