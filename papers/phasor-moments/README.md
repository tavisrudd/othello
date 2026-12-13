# Fast Exact Moments and Gradients for Random Phasors

Tavis Rudd · December 2026

[Manuscript (PDF)](main.pdf) · [TeX source](main.tex)

Two independent batches of categorical draws can agree on every count
even when their orders differ. For positive integer lengths $b_i$ of
sum $B$ and draw probabilities $b_i/B$, the agreement probability is a
moment of a random sum of planar vectors. We prove that the first $M$
such probabilities and all $n$ conditional mean counts at size $M$
can be computed in $\widetilde{O}((n+M)M\log(2B))$ bit operations for $n$
categories. More generally, we compute the gradient of one rational
linear combination of the moments. A formal logarithm separates the
lengths from the order and reduces differentiation to one convolution
and one polynomial evaluation at all squared lengths.
In the other direction, the first $n$ probabilities and the scale $B$
determine the monic polynomial of the squared lengths. We give an
exact algorithm that works even when the prime used for series
arithmetic divides a logarithmic multiplier.

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Fast Exact Moments and Gradients for Random Phasors*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
