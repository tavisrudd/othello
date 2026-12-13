# Is the parcel ready on the third scan?

[Private guide (PDF)](visual_proof/scans.pdf) · [Proof](proof.org) · [Three scans](example.org) · [Memory bound](memory.org) · [Build](#build)

Three local updates have probability 1/1000 in every permitted parcel model. Yet a queue with just one hidden state can give at most a 4/27 chance of readiness, while three hidden stages can guarantee it. A team checking whether the chance could exceed one half would make different decisions.

## Visual companion

The [eight plates](visual_proof/scans.pdf) show how to obtain the exact range of a posterior payoff for one specified event sequence. Each state chooses its own row from the allowed convex polytope for its block. Internal destinations are free and the number of states is unrestricted. One copy per block per step suffices. The constructed model has a fixed transition law. It need only attain the chosen answer for that one sequence. A particular known model or a tighter memory cap can permit a smaller range.

The last two plates assume constant event rates and irreversible exit under the observed updates. This private technical guide uses an invented parcel example. The first-exit objective is the classical one-tick sequence problem, discussed in [the comparison note](memory.org). See [the independent proof review](fable-review.org) for scope.

[![Cover. Three identical scans can advance a parcel through three hidden queue stages.](visual_proof/pages/page-1.png)](visual_proof/scans.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="110" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="110" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="110" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="110" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="110" alt="Go to proof plate 5"></a>
<a href="#user-content-proof-plate-6"><img src="visual_proof/pages/page-7.png" width="110" alt="Go to proof plate 6"></a>
<a href="#user-content-proof-plate-7"><img src="visual_proof/pages/page-8.png" width="110" alt="Go to proof plate 7"></a>
<a href="#user-content-proof-plate-8"><img src="visual_proof/pages/page-9.png" width="110" alt="Go to proof plate 8"></a>
</p>

<details>
<summary><strong>Show or hide all 8 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Queued, ready and expired states all give a local update with probability one tenth.](visual_proof/pages/page-2.png)](visual_proof/scans.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Swapping event labels between destination blocks preserves both marginal distributions but reverses the conditional prediction.](visual_proof/pages/page-3.png)](visual_proof/scans.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A change of one twentieth becomes one quarter after conditioning on a record of probability one fifth.](visual_proof/pages/page-4.png)](visual_proof/scans.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Prefix flows determine fixed rows in successive hidden layers. The last transition can reuse the initial layer.](visual_proof/pages/page-5.png)](visual_proof/scans.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Positive terminal vectors project along rays. Dividing desired weights by their masses reverses normalization.](visual_proof/pages/page-6.png)](visual_proof/scans.pdf)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. The centered backward test takes values of both signs at the initial queue.](visual_proof/pages/page-7.png)](visual_proof/scans.pdf)

<a id="proof-plate-7" name="proof-plate-7"></a><a name="user-content-proof-plate-7"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 7. A single wait probability gives at most four over twenty-seven while three distinct stages attain certainty.](visual_proof/pages/page-8.png)](visual_proof/scans.pdf)

<a id="proof-plate-8" name="proof-plate-8"></a><a name="user-content-proof-plate-8"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 8. Each queue state contributes at most one unit across every cut. A cycle offers release at steps two, five and eight.](visual_proof/pages/page-9.png)](visual_proof/scans.pdf)

</details>

## Build

Run `make -C notes/C1493/visual_proof check` from the workspace root. An isolated build compares the guide PDF and nine page images. The [private guide record](guide.org) gives the design and verification details.
