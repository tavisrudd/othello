# What can half the vertices tell us?

[Private guide (PDF)](visual_proof/matchings.pdf) · [Proof](decoder.org) · [Build](#build)

Take ten labelled vertices. Give every edge a positive sign except
one. We can choose five vertices and read the fourth trace of their
signed adjacency matrix. A reading of 164 means our five include both
ends of the negative edge. Otherwise we read 260. Which four readings
together tell us whether the edge crosses between two chosen pairs?

## Visual companion

The guide moves from this example to arbitrary signings on twice
$d$ vertices, with $d$ at least five and congruent to one modulo four.
Plates 1–7 use seven perfect matchings to recover the signs up to
switching at vertices and reversing every sign. The last three plates
protect the measurements against a small fraction of arbitrary replies.
At order ten that fraction allows zero arbitrary replies. Errors of
magnitude strictly below 16 are safe at every order covered.

The proof uses chosen labelled halves and retains one parity bit per
reading. The lower bound for that model is stronger than the counting
bound for full integer counts. This is a private companion with no
public landing page.

[![Cover. One endpoint from each pair gives four halves, only one of which contains both ends of the negative edge.](visual_proof/pages/page-01.png)](visual_proof/matchings.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-02.png" width="77" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-03.png" width="77" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-04.png" width="77" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-05.png" width="77" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-06.png" width="77" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-07.png" width="77" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-08.png" width="77" alt="Go to proof plate 7"></a>
<a href="#user-content-proof-plate-8"><img src="visual_proof/pages/page-09.png" width="77" alt="Go to proof plate 8"></a>
<a href="#user-content-proof-plate-9"><img src="visual_proof/pages/page-10.png" width="77" alt="Go to proof plate 9"></a>
<a href="#user-content-proof-plate-10"><img src="visual_proof/pages/page-11.png" width="77" alt="Go to proof plate 10"></a>
</p>

<details>
<summary><strong>Show or hide all 10 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Three four-cycles yield a trace grid of spacing 32, with 164 and 260 marked for the five-vertex readings.](visual_proof/pages/page-02.png)](visual_proof/matchings.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Switching a star gives three outer bits. Counting the mixed terms leaves the parity of the negative edges in a half.](visual_proof/pages/page-03.png)](visual_proof/matchings.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Four corners of a square give bits zero, zero, zero and one. Their sum measures the interaction between two directions.](visual_proof/pages/page-04.png)](visual_proof/matchings.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Odd and even starts on two paths give four perfect matchings. One reads the rectangle on the first two rows and columns two and three.](visual_proof/pages/page-05.png)](visual_proof/matchings.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Adding adjacent sums leaves four corners with odd counts. Row and column switches then clear both cross blocks.](visual_proof/pages/page-06.png)](visual_proof/matchings.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. Two identical pentagons survive the identity and cycle, but swapping the first two partners turns an absent chord into an edge.](visual_proof/pages/page-07.png)](visual_proof/matchings.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. Ten upper-triangle entries per matching give seventy equations at order ten. A shared base endangers several entries.](visual_proof/pages/page-08.png)](visual_proof/matchings.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Seven correct evaluation blocks force seven roots in a polynomial of degree at most five, which must vanish.](visual_proof/pages/page-09.png)](visual_proof/matchings.pdf)

<a id="proof-plate-9" name="proof-plate-9"></a><a name="user-content-proof-plate-9"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 9. Row decoding leaves one suspect row in the diagram. Column decoding clears it. Each used half excludes at most four bases.](visual_proof/pages/page-10.png)](visual_proof/matchings.pdf)

<a id="proof-plate-10" name="proof-plate-10"></a><a name="user-content-proof-plate-10"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 10. All arbitrary replies can strike one matching and still stay below the bound. At order ten the same fraction permits none.](visual_proof/pages/page-11.png)](visual_proof/matchings.pdf)

</details>

## Build

From this directory, use `make -C visual_proof check` to rebuild and
compare the PDF and all eleven page images. Use
`make -C visual_proof update` to replace them after editing the TeX.
Both targets use the pinned Nix environment in phasor-moments.
