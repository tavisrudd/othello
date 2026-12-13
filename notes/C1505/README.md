# Which pair can you discard?

[Private guide (PDF)](visual_proof/tokens.pdf) · [Proof](unit.org) · [Build](#build)

You have five slots for seven tokens in an attention problem.
You see six ordinary tokens first. You can remember everything
about them, but once you drop an original it can never appear in
your summary. The last token tells you which pair had to stay.
What if the arrival order itself supplies the random choice?

## Visual companion

All seven input masses are one. Each final summary chooses its own
nonnegative weights before the query. It must approximate **every**
allowed query with that same choice. The first three plates prove
that five originals are necessary and sufficient in hindsight.
The last two compare a late reveal with a uniform permutation,
keeping the ending fixed before the random choices.

This private supplement has no public landing page. Its bounds
count retained original tokens in this particular game. Auxiliary
memory is unrestricted.

[![Cover. The zero coordinate of the special vector points to the ordinary pair that must be retained.](visual_proof/pages/page-01.png)](visual_proof/tokens.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-02.png" width="150" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-03.png" width="150" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-04.png" width="150" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-05.png" width="150" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-06.png" width="150" alt="Go to proof plate 5"></a>
</p>

<details>
<summary><strong>Show or hide all 5 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Both extreme queries give the same pair mass 61 over 30. The midpoint in pair mass is 121 over 60.](visual_proof/pages/page-02.png)](visual_proof/tokens.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Two rows of weights remove different pairs. Both perturbations vanish at the same midpoint and stay small on either side.](visual_proof/pages/page-03.png)](visual_proof/tokens.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Disjoint tests require both key signs since a one-sign endpoint ratio exceeds the allowed bound.](visual_proof/pages/page-04.png)](visual_proof/tokens.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Each dropped label forces a loss for one rotation of the ending. A uniform choice wins two times out of three.](visual_proof/pages/page-05.png)](visual_proof/tokens.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. The seven reveal positions and three first ordinary labels give 21 equally probable cells with exactly one loss.](visual_proof/pages/page-06.png)](visual_proof/tokens.pdf)

</details>

## Build

From this directory run `make -C visual_proof check` for a byte
comparison of the PDF and six images. Run
`make -C visual_proof update` to regenerate them from the TeX.
Both targets use the pinned Nix environment in phasor-moments.
