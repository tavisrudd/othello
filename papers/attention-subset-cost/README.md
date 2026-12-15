# Sharp Support Bounds for Offline and Streaming Softmax Attention

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25166984-blue.svg)](https://doi.org/10.5281/zenodo.25166984) · Originally published 2026-12-13 ([10.5281/zenodo.25166985](https://doi.org/10.5281/zenodo.25166985))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/attention-subset-cost/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

How many original key–value pairs must remain available to approximate
softmax attention uniformly over a ball of queries? We prove sharp
asymptotic bounds for two costs. Offline we count the pairs in the
final reweighted subset. In a stream we count the peak number still
eligible for that subset when deletion is irreversible. Both models
use one set of nonnegative weights for all queries.

Fix the key dimension $h$, value dimension $d$ and positive query radius.
For $N$ unit-ball keys, positive masses and values of diameter at most
one, put $L=\log(1/\varepsilon)$ and $R=(L/\log L)^h/h!$.
As the uniform error $\varepsilon$ tends to zero, the worst-case
offline and deterministic streaming costs are asymptotic to $\min(N,dR)$ and
$\min(N,(d+1)R)$ respectively, uniformly in $N$.
Offline one can preserve the ratio directly. In a stream a heavy
final arrival can expose the normalizing sum, even when the algorithm
remembers the entire history and chooses the weights at the end.
When values equal keys and diameter two is allowed, both costs
are asymptotic to $\min(N,R)$.

## Visual companion

Can a token discarded today become indispensable tomorrow, even if
we can change every surviving weight? The [six-plate guide](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf)
starts with an equal-mass example and explains how the general lower
bound survives refitting. That bound allows a heavy last token.
The paper supplies the quantitative interpolation estimates.

[![Cover. Adding one unit at value one separates equal averages with different total masses.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Three rows carry equal attention mass. Each row is indispensable for one of the three possible endings.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Cross multiplication reduces derivative matching to one vector per monomial plus one normalization row.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Subtraction reveals the denominator only when both continuations use the same prefix weights.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A cubic separates two grids and a quadratic isolates a point on one of them without multiplying the tests.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. With one random tape, losing a distinct prefix type leaves at most one successful ending.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. One extra family of scalar moments suffices in a stream. When keys equal values, differentiation supplies both sums.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/attention-subset-cost/visual_proof/support.pdf#page=7)

</details>

## What the bounds count

A summary returns original key–value pairs with new weights. A streaming
algorithm may remember the entire past and choose those weights after
the last arrival. It cannot select an evicted pair. The lower bound
counts the originals it must keep eligible, even with that freedom.

- [Irreversible selection](game.tex) gives a finite example with equal masses.
- [Offline support](finished.tex) uses cancellation between the numerator
  and denominator to preserve the answer directly.
- [Streaming retention](stream.tex) proves the cost of keeping enough
  choices for different endings and gives the success conditions for
  randomized algorithms.
- [Exact construction](construction.tex) treats dyadic data and separates
  the cost of building a summary from the cost of answering queries.

## Building the paper

With Nix flakes enabled, run `make check` in this directory to rebuild
in a temporary directory and compare the PDF byte for byte. Run
`make update` to regenerate the tracked PDF.

Run `make -C visual_proof check` to verify the guide and all seven page
images. Run `make -C visual_proof update` to regenerate them.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Support Bounds for Offline and Streaming Softmax Attention*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
