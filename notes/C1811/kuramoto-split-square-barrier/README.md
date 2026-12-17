# The Energy Barrier to Synchrony in a Split Square of Kuramoto Oscillators

Tavis Rudd · December 2026

[Preprint](main.pdf) · [Visual guide](visual_proof/guide.pdf)

How high must the energy rise before a stable nonsynchronous state can reach synchrony? For O’Keeffe’s weighted seven-cluster family we prove an asymptotic formula for the least such rise. If s is the angular splitting and t the shortfall in the baseline crossed-link density from its critical value, the barrier has order s⁶(s+t)². At t = 0 it vanishes to eighth order in s. Three collective rotations give a limiting potential whose critical level is a Cayley cubic. A path through one of its four saddles attains the leading cost all the way to synchrony.

## Visual companion

Where can you cross a circle most cheaply? [Four ways out of a square](visual_proof/guide.pdf) shows how the limiting barrier is attained. Section 3 of the preprint controls the approximation and the remaining path to synchrony.

[![Cover. Contours of the reduced potential approach a square inside a circle.](visual_proof/pages/page-1.png)](visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="#user-content-proof-plate-1"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="#user-content-proof-plate-2"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="#user-content-proof-plate-3"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
<a href="#user-content-proof-plate-4"><img src="visual_proof/pages/page-5.png" width="150" alt="Go to proof plate 4"></a>
<a href="#user-content-proof-plate-5"><img src="visual_proof/pages/page-6.png" width="150" alt="Go to proof plate 5"></a>
</p>

<details>
<summary><strong>Show or hide all 5 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Splitting three of four phase groups creates seven clusters.](visual_proof/pages/page-2.png)](visual_proof/guide.pdf)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The product of three rotations lowers the optimized cost by u²v².](visual_proof/pages/page-3.png)](visual_proof/guide.pdf)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Four corners minimize the energy on the circle of squared radius two.](visual_proof/pages/page-4.png)](visual_proof/guide.pdf)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Four saddle directions become six-entry sign partitions keeping the last pair together.](visual_proof/pages/page-5.png)](visual_proof/guide.pdf)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. Three shrinking gaps lead to synchrony and each quadratic term has eight powers of s.](visual_proof/pages/page-6.png)](visual_proof/guide.pdf)

</details>

## Reproduction

Run `make check` with TeX Live 2025 (full), latexmk and Poppler 26.09.0. Use `make update` to regenerate both PDFs and the plate images. Byte comparisons depend on tool versions.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *The Energy Barrier to Synchrony in a Split Square of Kuramoto Oscillators*, December 2026.

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
