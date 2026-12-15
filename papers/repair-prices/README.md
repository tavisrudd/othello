# Repair Prices and Subspace Containment in Linear Codes

[Read the working note (PDF)](repair_prices.pdf) · Tavis Rudd · December 2026

We classify which observations of a linear repair system determine which others, even when several observations are combined. We compare bounded and full families of minimal repairs, rank and intersection data, labelled representations, field coordinates and repair prices. The full family recovers every rank on the labels it uses. Differences of the repair equations recover the entire space of dependencies on those labels. We characterize the additional implications over the binary and ternary fields. For a proper target of dimension at least two, spanned by local helpers whose nonzero columns lie outside it, we determine the largest ambiguity left by all operational prices up to a common field multiplier. We also give the exact adaptive cost of identifying a target by tagged spanning tests on a known list. Eight inequivalent binary designs in degree six agree on both tables.

## What determines a linear repair port?

Start with the nine observations in the first section. The implication theorem answers questions about combinations of tables. The final proof lists the largest collections that can still miss each output.

* The visible labels are exactly those used by some minimal repair. Differences of coefficient maps on minimal repairs recover the dependencies there.
* Attaching other linear systems through the target gives an operational meaning to the subspaces supplied by each selection.
* Ordinary prices can leave several scalar placements possible. Specifying just one available label per external copy determines all the labelled directions up to a common multiplier.
* For a fixed spanning list, each additional independent target coordinate saves a power of the field size in the optimal adaptive procedure.

The same family of one-direction omissions compares linear and scalar equivalence. All proofs are in the text.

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
