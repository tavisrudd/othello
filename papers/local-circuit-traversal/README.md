# Sharp Traversal Bounds for Local Quantum Circuits

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25222050-blue.svg)](https://doi.org/10.5281/zenodo.25222050) · Originally published 2026-12-15 ([10.5281/zenodo.25222051](https://doi.org/10.5281/zenodo.25222051))

Tavis Rudd · December 2026

[Preprint (PDF)](https://tavisrudd.github.io/local-circuit-traversal/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf) · [TeX source](main.tex)

How little probability can a local circuit leave outside two orthogonal subspaces while transferring a state between them? When each gate has zero matrix elements from source to target, we prove that the sum of the intermediate outside probabilities is at least the final target probability. Two-qubit gates on three qubits attain the optimal peak $1/(m-1)$ for exact transfer in every length $m\ge2$. We also determine the sharp order of the peak energy guaranteed by the commuting Hamiltonian construction of Gosset, Mehta and Vidick. For a fixed lower bound on the sum of the two input layers, the order changes from $m^{-2}$ below one to $m^{-3/2}$ at one and $m^{-1}$ above one. The inverse-square regime requires input layers that do not commute. A signed probability tracks the transfer even when the two layers interfere.

## Visual companion

How much probability must pass through the other six strings on the way from 000 to 111? This [five-plate guide](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf) follows a sharp five-gate transfer, then uses a signed probability to explain the three energy scales of the commuting Hamiltonian construction.

[![Cover. In a five-gate transfer, each of four intermediate states puts exactly one quarter of its probability outside the source and target.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="150" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="150" alt="Go to proof plate 5"></a>
</p>

<details>
<summary><strong>Show or hide all 5 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. The pulled-back target lies in the target plus outside space, so the gain cannot exceed the previous outside probability.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. Alternating the untouched bit and matching the two branch overlaps realizes the optimal peak with two-qubit gates.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Direct transitions add an angle in the abstract recursion. In the flagged construction each of the six outside strings in the last register costs one.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Each untouched bit defines a different four-string slice. Removing three strings leaves the same target for telescoping.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Forward trips carry more probability than returns. The two transition widths differ, and commuting data layers preclude inverse-square scaling below one at fixed positive threshold.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/local-circuit-traversal/visual_proof/guide.pdf#page=6)

</details>

Run `make guide-update` to regenerate the PDF and page images from
[the guide source](visual_proof/guide.tex). Run `make guide-check` to rebuild
in isolation and compare every file.

## Reading the proof

- [The one-step bound](main.tex) bounds the net increase in target probability at each gate. Adding these gains gives the traversal bound.
- [Matching circuits](circuits.tex) attain the bound for two-qubit gates on three qubits. Prescribing a final superposition can instead force a strict gap.
- [Imperfect separation](defects.tex) gives the exact peak recursion and cumulative cost when small direct transitions are allowed.
- [The commuting Hamiltonian](commuting.tex) uses the same estimate on two registers to control interference in a ground state connectivity problem.
- [The sharp energy scales](transition.tex) follow from a signed probability and an eight-qubit circuit attaining the bounds up to absolute factors.

## Why commutation matters

Two input layers can fail to commute even when adding two registers makes all the Hamiltonian terms commute. Below the threshold one, that freedom lets the circuit move probability by alternating two transfers with unequal weights. If the original layers commute as well, the sharp order for each fixed positive threshold below one is $m^{-3/2}$. These are energy bounds for the same construction, with no change to the complexity reduction.

## Related work

[Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes](https://github.com/tavisrudd/transversal-survival) studies continuous products of gates on a fixed partition of a stabilizer code. Here successive gates may overlap. The cost is the probability outside two chosen subspaces at gate boundaries, with no measurement during the circuit.

## Build

With Nix flakes enabled, run `make check` to rebuild and compare the PDF byte for byte.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Sharp Traversal Bounds for Local Quantum Circuits*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
