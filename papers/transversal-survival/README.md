# Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25213164-blue.svg)](https://doi.org/10.5281/zenodo.25213164) · Originally published 2026-12-14 ([10.5281/zenodo.25213165](https://doi.org/10.5281/zenodo.25213165))

Tavis Rudd · December 2026

[Working note (PDF)](https://tavisrudd.github.io/transversal-survival/transversal_survival.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf) · [TeX source](transversal_survival.tex)

How much of a quantum code survives a transversal implementation of a logical gate? We prove that every continuous path of products on fixed bounded sites between distinct exact logical actions on a qubit stabilizer LDPC code has a common time of exponentially small survival in the code distance for all inputs. For a prescribed logical Pauli the distance needed to generate it can be much larger. We prove matching exponential bounds at this larger scale when survival is required on every input at every observed step, for arbitrary families of allowed updates. If each site is correctable, a positive fraction of the logical dimensions must be lost together. Yet a fixed encoded qubit can fare exponentially better, even on codes with the same distances for generating every logical Pauli. The proof compares products of rotated code projections that differ in one gate.

## Visual companion

Can two codes agree on the cost of every Pauli and still protect a qubit differently? This [five-plate guide to the working note](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf) follows a rotating string through a code test, then compares survival for the best input, a fixed subspace and the entire code.

[![Cover. On a shortest four-qubit string one logical sign vanishes halfway through the rotation while the other survives with probability one quarter.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="150" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="150" alt="Go to proof plate 5"></a>
</p>

<details>
<summary><strong>Show or hide all 5 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Only the empty and full selections of Pauli factors survive projection onto a distance-four code.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. A column on the side-five torus supports a logical action while the diagonal needs four more sites.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Changing one letter in a pair of physical words leaves only the update after cancellation.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A partial permutation with one missing entry has a unique completion, so changing permutations forces at least two missing entries.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Two cylinder codes have identical generation costs but a pair of controlled sweeps protects a fixed qubit exponentially better in one code.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/transversal-survival/visual_proof/guide.pdf#page=6)

</details>

Run `make guide-update` to regenerate the PDF and page images from
[the guide source](visual_proof/guide.tex). Run `make guide-check` to rebuild
in isolation and compare every file.

## What survives?

Survival is the probability that a test of the original code space accepts. Even if we choose a different input at each instant to maximize that probability, it must become exponentially small at some point. The bound allows degenerate codes and paths of arbitrary length. There is no intermediate recovery.

For continuous paths of single-qubit gates between distinct exact logical actions on a square torus of side L, the best achievable minimum survival is $2^{1-L}$ for odd L and $2^{2-L}$ for even L. A simultaneous rotation along a logical string attains it. The upper bound comes from the requirement that parallel logical measurements agree.

## What can happen between observations?

An update changes the gates on a chosen set of sites at once. On a square torus, a column of horizontal edges can carry a logical operation in one step. A diagonal of the same size also touches every row. Yet even with arbitrarily many diagonal updates and single-qubit changes, every implementation of a nontrivial logical action must pass through a vertex where almost no probability survives on any input as the side length grows.

For a prescribed logical Pauli, start with the logical Paulis supported by one allowed update. Add one extra site to the budget at a time and close the available operations under products. The first budget that generates the target controls the exponential cost up to the code distance. For aligned arrays the exact answer is within a factor of two of the construction even beyond that distance.

## A prescribed target

If every input must have a good chance of passing at every observation, the full target budget controls the exponential cost even beyond the code distance. If we can choose the input, two codes with identical budgets for every logical Pauli can have exponentially different costs. The distinction persists when one fixed two-dimensional input space has to survive the entire implementation.

## Proofs

- [Local tests, products of projections and the distance bounds](relations.tex)
- [Prescribed targets and uniform survival](targets.tex)
- [How many dimensions are lost together](fractions.tex)
- [One logical qubit and localized spectator qubits](spectators.tex)
- [Equal Pauli budgets and different survival probabilities](cylinders.tex)
- [Exact survival from parallel representatives and applications to cubical tori](arrays.tex)
- [Discrete optima, finite attainment and the column versus diagonal example](finite.tex)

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

Tavis Rudd, *Exponential Survival Bounds for Transversal Paths in Stabilizer LDPC Codes*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
