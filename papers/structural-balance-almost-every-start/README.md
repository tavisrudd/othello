# Almost Every Symmetric Start Reaches Structural Balance

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25402666-blue.svg)](https://doi.org/10.5281/zenodo.25402666) · Originally published 2026-12-19 ([10.5281/zenodo.25402667](https://doi.org/10.5281/zenodo.25402667))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/structural-balance-almost-every-start/main.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf) · [TeX source](main.tex) · [Build](#build)

**When friends of friends influence one another, does a group always settle into at most two camps?**

In the pure-influence model of structural balance, appraisals evolve by Ẋ = X² with the diagonal deleted, so that nobody appraises themselves. We prove that from Lebesgue-almost every symmetric start the group ends as one friendly faction, or as two that are friendly inside and hostile to each other. This is the symmetric case of a conjecture of Cisneros-Velarde, Friedkin, Proskurnikov and Bullo.

The appraisals diverge in finite time, and the ratios of their magnitudes tend to one. The reason is convexity of the square, which gives every unbalanced equilibrium of the normalized gradient flow an unstable direction. For random starts whose law has a density and is unchanged when one individual's appraisals all reverse sign, the 2ⁿ⁻¹ balanced states are equally likely. The asymmetric case remains open.

## Visual companion

[From almost any start to two camps](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf) follows the argument in pictures. Plate 2 shows which part of a small change raises the potential at an unbalanced rest point. Plate 3 traces the instability to the convexity of the square. Plate 4 covers almost every start and the race of two triads for four people. One of the two camps may be empty.

[![Cover. Eight people form camps of five and three, with solid friendly ties inside each camp and dashed hostile ties between them.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="150" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="150" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="150" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="150" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="150" alt="Go to proof plate 5"></a>
</p>

<details>
<summary><strong>Show or hide all 5 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Among three people the weakest tie crosses zero and takes the sign of the product of the other two. A map of all directions shows four balanced sinks.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The mixed part of a small change cancels, leaving one block that raises the potential and one that lowers it. A stalemate of six people has five directions up.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. A strictly convex curve has a larger slope than its chord at the positive eigenvalue and a smaller one at the negative. For the cube the all-hostile state of six becomes stable.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. Only two curves run into a saddle and the rest pass to either side. For four people, two independent triads race and the first to diverge names the camps.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. A sphere sits inside the rounded tetrahedron of correlation matrices. Its points of greatest entropy have correlations of equal size whose product is positive.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/structural-balance-almost-every-start/visual_proof/guide.pdf#page=6)

</details>

## Where the question comes from

Kułakowski, Gawroński and Gronek introduced the symmetric model in [2005](https://doi.org/10.1142/S012918310500742X). Marvel, Kleinberg, Kleinberg and Strogatz [solved the variant with self-appraisals](https://doi.org/10.1073/pnas.1013213108). [Cisneros-Velarde, Friedkin, Proskurnikov and Bullo](https://doi.org/10.1109/TAC.2020.3018435) extended the model without them to asymmetric appraisals, found its symmetric equilibria and stated the conjecture.

## Why unbalanced states give way

Divide the appraisals by their total size. Their direction then climbs the potential tr Z³ on a sphere. Where the climb stops, a connected matrix Z has just two eigenvalues, α > 0 > β. A small change H alters the potential at second order by a positive multiple of

$$
(\alpha-\beta)\left(|A|^2-|B|^2\right),
$$

where A and B are the parts of H inside the two eigenspaces, each of trace zero. In a balanced state the α-eigenspace is a line and leaves no room for A, so the state holds. Every other connected equilibrium has room, and its climb can continue. Two separate components can always be joined to the same effect.

A set of starts that leads to such unstable points has measure zero, even though the points form continua. Section 2 counts the unstable, neutral and stable directions at every connected equilibrium. Section 4 completes the proof.

## What else the argument gives

- **Convexity.** The same conclusion holds on the sphere when a strictly convex analytic function replaces the square, and for Ẋ = X²ᵐ with the diagonal deleted. The cube fails.
- **Entropy.** Fix the sum of squared correlations of Gaussian variables at a value up to ½. Entropy ascent leads from almost every start to correlations of equal size whose signs are balanced, and these have the greatest entropy possible, a maximum found by Gao, Kirillova and Tong.
- **Four individuals.** The six appraisals separate into two independent triads, as Fairlie and Ueno found in 1998. The triad that diverges first decides between one group or two against two, and one against three.
- **Jammed states.** Patterns that resist every single change of sign can still be unstable here. Section 5 gives examples with six and sixteen individuals.

## Build

Run `make check` with TeX Live 2025 (full), latexmk and Poppler 26.09.0. Use `make update` to regenerate both PDFs and the plate images. Byte comparisons depend on tool versions.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with
proof exploration, literature research, exact computation, verification,
and manuscript drafting and revision. The author checked the resulting
arguments, computations, code, and cited sources, reviewed and edited all
AI-assisted material, and assumes responsibility for all content.

## Citation

Tavis Rudd, *Almost Every Symmetric Start Reaches Structural Balance*, December 2026, DOI [10.5281/zenodo.25402666](https://doi.org/10.5281/zenodo.25402666).

## License

Creative Commons Attribution 4.0 International. [License text](LICENSE)
