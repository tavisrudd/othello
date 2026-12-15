# Robust Recovery of Sign Matrices from Balanced Fourth Traces

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25167389-blue.svg)](https://doi.org/10.5281/zenodo.25167389) · Originally published 2026-12-13 ([10.5281/zenodo.25167390](https://doi.org/10.5281/zenodo.25167390))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/balanced-trace-decoding/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

How much of a symmetric sign matrix with zero diagonal
can we recover by reading
the fourth spectral moment on half its indices at a time?
For order $n=2d$ with $d\ge 5$ and $d\equiv 1\pmod{4}$, a deterministic
nonadaptive list of $O(n^2)$ distinct principal submatrices suffices
even when an adversary corrupts a fixed positive fraction of the
readings. Recovery takes polynomial
time up to switching and global reversal. One bit per rounded
trace suffices. In this binary model the exact clean cost is
$D=\binom{n}{2}-n$, attained using at most two exchanges from a
fixed half. For any fixed positive number of errors, logarithmic
redundancy over $D$ is necessary and sufficient as $n$ grows.
The robust construction uses seven perfect matchings to turn
balanced queries into bilinear measurements. Translating each
four-query test separately prevents one corrupted trace from
damaging several entries of a product code.

## Visual companion

Take ten labelled vertices. Give every edge a positive sign except
one. We can choose five vertices and read the fourth trace of their
signed adjacency matrix. A reading of 164 means our five include both
ends of the negative edge. Otherwise we read 260. Which four readings
together tell us whether the edge crosses between two chosen pairs?

The first ten plates show how to recover a signing and protect
the measurements. Plates 11–13 return to the cost of errors.
At ten vertices every possible string of 35 clean bits decodes,
so even a single flip can pass undetected. With all 252 halves
we can put each four-edge parity to twenty disjoint votes.
Nine arbitrary bad readings still leave a majority.

[![Cover. One endpoint from each pair gives four halves, only one of which contains both ends of the negative edge.](visual_proof/pages/page-01.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=2"><img src="visual_proof/pages/page-02.png" width="59" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=3"><img src="visual_proof/pages/page-03.png" width="59" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=4"><img src="visual_proof/pages/page-04.png" width="59" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=5"><img src="visual_proof/pages/page-05.png" width="59" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=6"><img src="visual_proof/pages/page-06.png" width="59" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=7"><img src="visual_proof/pages/page-07.png" width="59" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=8"><img src="visual_proof/pages/page-08.png" width="59" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=9"><img src="visual_proof/pages/page-09.png" width="59" alt="Go to proof plate 8"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=10"><img src="visual_proof/pages/page-10.png" width="59" alt="Go to proof plate 9"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=11"><img src="visual_proof/pages/page-11.png" width="59" alt="Go to proof plate 10"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=12"><img src="visual_proof/pages/page-12.png" width="59" alt="Go to proof plate 11"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=13"><img src="visual_proof/pages/page-13.png" width="59" alt="Go to proof plate 12"></a>
<a href="https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=14"><img src="visual_proof/pages/page-14.png" width="59" alt="Go to proof plate 13"></a>
</p>

<details>
<summary><strong>Show or hide all 13 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Three four-cycles yield a trace grid of spacing 32, with 164 and 260 marked for the five-vertex readings.](visual_proof/pages/page-02.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Switching a star gives three outer bits. Counting the mixed terms leaves the parity of the negative edges in a half.](visual_proof/pages/page-03.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Four corners of a square give bits zero, zero, zero and one. Their sum measures the interaction between two directions.](visual_proof/pages/page-04.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Odd and even starts on two paths give four perfect matchings. One reads the rectangle on the first two rows and columns two and three.](visual_proof/pages/page-05.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Adding adjacent sums leaves four corners with odd counts. Row and column switches then clear both cross blocks.](visual_proof/pages/page-06.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Two identical pentagons survive the identity and cycle, but swapping the first two partners turns an absent chord into an edge.](visual_proof/pages/page-07.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Ten upper-triangle entries per matching give seventy equations at order ten. A shared base endangers several entries.](visual_proof/pages/page-08.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Seven correct evaluation blocks force seven roots in a polynomial of degree at most five, which must vanish.](visual_proof/pages/page-09.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=9)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. Row decoding leaves one suspect row in the diagram. Column decoding clears it. Each used half excludes at most four bases.](visual_proof/pages/page-10.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=10)

<a id="proof-plate-10" name="proof-plate-10"></a><a name="user-content-proof-plate-10"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 10. All arbitrary replies can strike one matching and still stay below the bound. At order ten the same fraction permits none.](visual_proof/pages/page-11.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=11)

<a id="proof-plate-11" name="proof-plate-11"></a><a name="user-content-proof-plate-11"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 11. Column parity supplies five missing single exchanges. Fourteen double exchanges complete the two internal edge triangles. All 35-bit words decode, so a flipped bit goes undetected.](visual_proof/pages/page-12.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=12)

<a id="proof-plate-12" name="proof-plate-12"></a><a name="user-content-proof-plate-12"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 12. Radius-one balls separate at distance three. On a square with a nonzero mixed coefficient, one or three corners detect the difference.](visual_proof/pages/page-13.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=13)

<a id="proof-plate-13" name="proof-plate-13"></a><a name="user-content-proof-plate-13"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 13. Each row names one of twenty triples and its four distinct halves. Crossing out nine rows leaves eleven votes for parity one on the cover example.](visual_proof/pages/page-14.png)](https://tavisrudd.github.io/balanced-trace-decoding/visual_proof/matchings.pdf#page=14)

</details>

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

Run `make -C visual_proof check` to verify the guide and all fourteen page
images. Run `make -C visual_proof update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Robust Recovery of Sign Matrices from Balanced Fourth Traces*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
