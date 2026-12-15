# Two-Batch Recovery of Projective Line Records at the Unique Decoding Radius

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25171184-blue.svg)](https://doi.org/10.5281/zenodo.25171184) · Originally published 2026-12-14 ([10.5281/zenodo.25171185](https://doi.org/10.5281/zenodo.25171185))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/projective-block-recovery/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf) · [TeX source](main.tex) · [Build](#building-the-paper)

We study the number of records needed to recover a whole message
from a corrupted array indexed by the lines of a finite projective
space. Each record measures how the lifted points on one line depart
from linearity. For a fixed field and $U$ points, we prove that two
batches of randomized reads suffice with $O(U)$ probes at the full
unique decoding radius. Both fixed randomized lists and deterministic
adaptive strategies require $\Omega(U^2)$ probes for the same success
probability of two thirds. With probability at least two thirds, the first inconclusive local vote, if any,
identifies enough lines to cover every later request for data.
The bounds hold at every finite precision when a probe returns the
complete record. Deciding whether the input meets the fault promise
requires order $U^2$ probes even with randomized adaptation.

## Visual companion

[Which Lines Should We Read?](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf) starts with a
binary plane where a false prediction passes every local check.
Follow the votes through intersecting lines to see how one uncertain
answer can locate the reads needed even for later digits.

[![Cover. Choosing where to read next on a projective line array.](visual_proof/pages/page-01.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=2"><img src="visual_proof/pages/page-02.png" width="59" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=3"><img src="visual_proof/pages/page-03.png" width="59" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=4"><img src="visual_proof/pages/page-04.png" width="59" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=5"><img src="visual_proof/pages/page-05.png" width="59" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=6"><img src="visual_proof/pages/page-06.png" width="59" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=7"><img src="visual_proof/pages/page-07.png" width="59" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=8"><img src="visual_proof/pages/page-08.png" width="59" alt="Go to proof plate 7"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=9"><img src="visual_proof/pages/page-09.png" width="59" alt="Go to proof plate 8"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=10"><img src="visual_proof/pages/page-10.png" width="59" alt="Go to proof plate 9"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=11"><img src="visual_proof/pages/page-11.png" width="59" alt="Go to proof plate 10"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=12"><img src="visual_proof/pages/page-12.png" width="59" alt="Go to proof plate 11"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=13"><img src="visual_proof/pages/page-13.png" width="59" alt="Go to proof plate 12"></a>
<a href="https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=14"><img src="visual_proof/pages/page-14.png" width="59" alt="Go to proof plate 13"></a>
</p>

<details>
<summary><strong>Show or hide all 13 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Two quotient readings on a ternary line and the 35 addresses of a binary example.](visual_proof/pages/page-02.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. One corrupted reading makes the punctured plane fit a false prediction.](visual_proof/pages/page-03.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Only one plane can hide a change under projection. The star still has six differences.](visual_proof/pages/page-04.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Two received arrays agree except at two positions inside a six-line support.](visual_proof/pages/page-05.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Overlapping triples fix the pairwise diagonal differences in a common frame.](visual_proof/pages/page-06.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Two distinct joins determine the remaining height modulo its point.](visual_proof/pages/page-07.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. An exact vote and a projected vote can cancel. Two candidates share at most one projected vote.](visual_proof/pages/page-08.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=8)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Successive digit corrections charge any faulty line at most its original cost.](visual_proof/pages/page-09.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=9)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. A random basis spreads the determining lines across all indexed addresses.](visual_proof/pages/page-10.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=10)

<a id="proof-plate-10" name="proof-plate-10"></a><a name="user-content-proof-plate-10"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 10. A common sampling event controls the scores at every precision digit.](visual_proof/pages/page-11.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=11)

<a id="proof-plate-11" name="proof-plate-11"></a><a name="user-content-proof-plate-11"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 11. Two stars carrying most of the fault weight meet in a heavy pencil.](visual_proof/pages/page-12.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=12)

<a id="proof-plate-12" name="proof-plate-12"></a><a name="user-content-proof-plate-12"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 12. Degrees at the points of the first uncertain line determine which stars to read.](visual_proof/pages/page-13.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=13)

<a id="proof-plate-13" name="proof-plate-13"></a><a name="user-content-proof-plate-13"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 13. Parallel trials amplify confidence while testing the promise can require a full scan.](visual_proof/pages/page-14.png)](https://tavisrudd.github.io/projective-block-recovery/visual_proof/access.pdf#page=14)

</details>

## Access model

Each probe returns one complete line record or an erasure.
The adversary chooses the array before the reader draws private coins.
With $e$ replacements, $s$ erasures and $J$ lines through each
point, the promise is $2e+s<J-1$. A second batch can change which
addresses are read after seeing the first replies. The cost counts
distinct addresses even on failed trials. Digit computations can
still be sequential.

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

Tavis Rudd, *Two-Batch Recovery of Projective Line Records at the Unique Decoding Radius*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
