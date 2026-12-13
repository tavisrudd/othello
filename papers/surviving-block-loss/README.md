# Minimum-Cost Spanning Families Resilient to One Subspace Loss

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

A purchase supplies a subspace of a finite vector space. We seek
a minimum-cost family that still spans after any one purchase is
lost. For a fixed finite field and bounded purchase dimension, we
prove that the problem admits a deterministic algorithm with rank
dependence $2^{O(r\log(r+1))}$ and linear dependence on the number
of candidates after input reduction. The algorithm carries a small
space of partial sums across each cut in the input order. Relations
must project onto every purchased subspace, so that a whole missing
block can be replaced. We determine the sharp worst-case cut
dimension for inclusion-minimal resilient families of single vectors.
For larger blocks our upper and lower bounds differ by at most one
dimension.

## Building the paper

With Nix flakes enabled, run `make check` to rebuild and compare
the PDF byte for byte. Run `make update` to replace it.
For the guide and its page images, run `make -C visual_proof check`
or `make -C visual_proof update`.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Minimum-Cost Spanning Families Resilient to One Subspace Loss*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
