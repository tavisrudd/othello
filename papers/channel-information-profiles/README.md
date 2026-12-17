# Which Information Profiles Can Finite Channels Realize?

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25303120-blue.svg)](https://doi.org/10.5281/zenodo.25303120) · Originally published 2026-12-16 ([10.5281/zenodo.25303121](https://doi.org/10.5281/zenodo.25303121))

Tavis Rudd · December 2026

[Read the paper (PDF)](https://tavisrudd.github.io/channel-information-profiles/main.pdf) · [Visual guide](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf) · [Source](main.tex)

Two dependent input blocks pass through independent copies of the same channel. What fraction of their mutual information survives? We ask which fractions a single input law can realize simultaneously for a finite list of channels. The closure of the attainable profiles is the polytope cut out by the less noisy order. Every point in its relative interior occurs at finite block length. For two ordered channels, equality of the fractions forces the observed pairs to simulate each other by independent local processing. If any common value strictly between zero and one occurs, every such value occurs. Two tests on single uses of the channels decide this question for rational tables. Together with conditions for exact recovery and privacy, this characterizes all finite profiles for two channels. At opposite endpoints the conditions can still involve arbitrarily long words. Even for four input letters and binary outputs, the shortest witness can grow exponentially in the bit length of the channel description.

## Visual companion

Can two observers agree at exactly one third of a shared bit? [Information profiles of finite channels](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf) starts with a pair of fair coin tosses and ends with two different messages that produce exactly the same noisy output law.

[![Cover. The two diagonals of a square pair words with the same parity.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=8"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
</p>

<details>
<summary><strong>Show or hide all 7 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Independent fair choices of ends hide the shared diagonal from either digit alone.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A threshold slices the ordered triangle into three bands with equal entropy weights.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Flipping column D changes both row parities. Reversing the approximation error gives a map into a ball.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A cut redistributes mass in a two-by-two table. Three corner scores bound the gain.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Both routes across a tied square preserve information. The first two probability columns split in the ratio one to two.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Two different pairs of letters supply the two witnesses. Parity and repetition approach opposite ends of the tie interval.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=7)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Matching the middle two layers leaves one missing unit of mass at each tail. Too little noise prevents two disjoint supports from fitting.](visual_proof/pages/page-8.png)](https://tavisrudd.github.io/channel-information-profiles/visual_proof/guide.pdf#page=8)

</details>

## Reading guide

* Sections 1 and 2 characterize the closure and derive the sharp entropy test for splitting a block.
* Section 3 treats exact zeros and ones.
* Section 4 tests equality for a fixed law by local simulation. It characterizes the possible common fractions when the law can vary.
* Section 5 constructs two input laws with disjoint output supports at one receiver and identical laws at another. It gives a decision procedure when overlap at the first receiver is an equivalence relation.
* Section 6 handles a family of rank-two tables. The appendix explains why allowing signed weights changes the question.

## Build

From this directory run `nix develop .#manuscript --command make check` to rebuild in a temporary directory and compare the PDF byte for byte. Run `nix develop .#manuscript --command make pdf` to regenerate it.

Run `nix develop .#manuscript --command make guide` to update the guide and its page images. The same `make check` command also rebuilds and compares them in isolation.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Which Information Profiles Can Finite Channels Realize?*, preprint, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
