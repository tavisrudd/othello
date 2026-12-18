# Finite Height Contributions of Two Fano Cycles on the Fifth Power of an Elliptic Curve

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24852205-blue.svg)](https://doi.org/10.5281/zenodo.24852205) · Originally published 2026-12-05 ([10.5281/zenodo.24852206](https://doi.org/10.5281/zenodo.24852206))

Tavis Rudd · December 2026

[Manuscript (PDF)](https://tavisrudd.github.io/sym5-fano-heights/sym5_fano_heights.pdf) · [Visual guide (PDF)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf) · [Verification and replay](verification/README.md) · [Computational claim map](verification/claim-map.json)

**We prove, by a computer-assisted interval calculation, that for the elliptic curve 176c2 the central second derivative of the symmetric-fifth-power L-function, divided by $`2\Omega R`$, where Ω is the primitive period and R the Beilinson–Bloch height determinant of two explicit Fano cycles, agrees with 1/(2¹³·11³) to 44 digits.** We compute the heights independently of the L-value by combining local intersections with continuation of the cycles’ normal functions. The number $`q_0`$ is read off from the computed value; it is the only rational number with denominator at most $`10^{44}`$ in the enclosure. A rational rescaling of either cycle or of the pairing multiplies $`q`$ by a rational number, so the agreement does not test such normalizations.

```math
q=\frac{L''(\mathrm{Sym}^5 E,3)}{2\Omega R},\qquad \left|\frac{q}{q_0}-1\right|<5.08\times10^{-45},\qquad q_0=\frac{1}{2^{13}\,11^{3}} .
```

This estimate holds whether or not the central value vanishes. The functional equation and the positive second derivative leave two possibilities for the order at the centre, zero and two. The quadratic Taylor coefficient $`L''(3)/2`$ is the leading coefficient exactly when $`L(3)=0`$.

The Tamagawa factor at 11 accounts for the 11³ in the candidate denominator; the factor 2¹³ is unexplained. If $`H^1_f(\mathbf Q,V_5)`$ has dimension two, the dual Selmer lattice at the prime five has index five in the primal lattice. Assuming central vanishing and the arithmetic hypotheses below, the exact formula at the candidate still requires equalities between cycle indices and group orders at odd primes as well as a volume and index relation at two. Rationality and exact equality remain open.

> To our knowledge, this is the first numerical test of the Beilinson–Bloch leading-term prediction for a motive whose rational Hodge realization is simple and has level greater than one, in which the predicted complex central leading coefficient and the global height pairing on explicitly constructed homologically trivial cycles of codimension greater than one are evaluated independently.
>
> To our knowledge, no earlier numerical comparison of a central second derivative with a 2×2 Beilinson–Bloch height determinant of algebraic cycles has been published.

The preprint [*Selmer Rank in a Symmetric Fifth-Power Family*, v0.8.0](https://github.com/tavisrudd/sym5-griffiths-density) extends the independence of the two classes to an arithmetic progression and a density-one set of rational parameters. The marked maps and the Selmer basis on 176c2 come from [*Fano Surfaces of Cubic Threefolds and a Rank-Two Selmer Group for the Symmetric Fifth Power of an Elliptic Curve*, v0.7.0](https://github.com/tavisrudd/sym5-fano-selmer). Its Theorem 1.2 gives central vanishing under either (P) or (D) of Section 6.5. The basis at seven holds independently of these assumptions.

**Journal plans.** For journal submission, I intend to consolidate the preprints on the height comparisons for two fibres of the Fano family. See also [the second fibre](https://github.com/tavisrudd/sym5-fano-second-fibre).

## Visual companion

What can 44 digits of agreement tell us? [These six plates](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf) follow one crossing at 11 into the height matrix, show why its local contribution cancels on changing rational functions, and compare the determinant with the independently computed quadratic coefficient. The interval isolates one fraction under a denominator bound. Exact equality remains open.

The [guide to exceptional rational j-invariants](https://tavisrudd.github.io/sym5-griffiths-exceptional/visual_proof/guide.pdf#page=2) uses the same cycle B on 176c2. Its class modulo 7 stays nonzero at 23, independently of the height calculation.

[![Cover. Finite height contributions of two Fano cycles. The relative error lies between −0.508 and 0.508 in units of ten to the minus 44.](visual_proof/pages/page-1.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf)

<p>
<a id="proof-thumbnails" name="proof-thumbnails"></a><a name="user-content-proof-thumbnails"></a>
<a href="https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=2"><img src="visual_proof/pages/page-2.png" width="128" alt="Go to proof plate 1"></a>
<a href="https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=3"><img src="visual_proof/pages/page-3.png" width="128" alt="Go to proof plate 2"></a>
<a href="https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=4"><img src="visual_proof/pages/page-4.png" width="128" alt="Go to proof plate 3"></a>
<a href="https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=5"><img src="visual_proof/pages/page-5.png" width="128" alt="Go to proof plate 4"></a>
<a href="https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=6"><img src="visual_proof/pages/page-6.png" width="128" alt="Go to proof plate 5"></a>
<a href="https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=7"><img src="visual_proof/pages/page-7.png" width="128" alt="Go to proof plate 6"></a>
</p>

<details>
<summary><strong>Show or hide all 6 plates</strong></summary>

<a id="proof-plate-1" name="proof-plate-1"></a><a name="user-content-proof-plate-1"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 1. Inversion pairs opposite signs in the first two entries of the height matrix. Only the self-pairing of B can contribute at 11.](visual_proof/pages/page-2.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=2)

<a id="proof-plate-2" name="proof-plate-2"></a><a name="user-content-proof-plate-2"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 2. The crossing at minus two thirds has tent weight four thirds. Its signed contribution is 1024 after the support weight.](visual_proof/pages/page-3.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=3)

<a id="proof-plate-3" name="proof-plate-3"></a><a name="user-content-proof-plate-3"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 3. Conjugation reverses the mixed height at the reciprocal fibre. At the target the real correction cancels the finite wall mean.](visual_proof/pages/page-4.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=4)

<a id="proof-plate-4" name="proof-plate-4"></a><a name="user-content-proof-plate-4"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 4. A half-turn matches two contour integrals. Multiplying Taylor coefficients shows why the constant term matters when the central value is unknown.](visual_proof/pages/page-5.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=5)

<a id="proof-plate-5" name="proof-plate-5"></a><a name="user-content-proof-plate-5"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 5. A competing rational with denominator at most ten to the 44 must miss the certified interval for the normalized ratio.](visual_proof/pages/page-6.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=6)

<a id="proof-plate-6" name="proof-plate-6"></a><a name="user-content-proof-plate-6"></a>[↑ Thumbnails](#user-content-proof-thumbnails)

[![Plate 6. In rank two the five cosets give index five. Under central vanishing, the arithmetic hypotheses and exact candidate equality, a relation at two remains to be checked.](visual_proof/pages/page-7.png)](https://tavisrudd.github.io/sym5-fano-heights/visual_proof/guide.pdf#page=7)

</details>

## What is proved, assumed and open

- **Proved.** The split between finite and real heights depends on the rational frames. In the target frames, the finite matrix is zero except for the second diagonal entry, $`(496/45)\log 11`$. This coefficient cancels from $`R`$: the scalar converting the diagonal family frame to the target frame contains the same wall mean, so the numerical comparison does not test it. The comparison does test the frame corrections $`144\log 11`$, $`576\log 3`$ and $`(82080/243)\log 11`$ and the vanishing of the mixed wall mean. Adding the finite and real matrices gives the global determinant $`R=128422088.586074980635\ldots`$. The local Tamagawa factor $`c_{11}=1620/1331`$ accounts for the $`11^3`$ in the candidate denominator. The factor $`2^{13}`$ remains unexplained.
- **Proved for the named cycles.** Their rational Abel–Jacobi classes satisfy the Bloch–Kato finite conditions at coefficient primes two, three and five. At five, elliptic descent bounds the image of the dual lattice modulo five times the primal lattice by one dimension. Specialization at 181 detects the first cycle on this line. If $`H^1_f(\mathbf Q,V_5)`$ has dimension two, the dual lattice has index five in the primal lattice, independently of the real comparison.
- **Proved assuming finiteness.** If the primal and dual five-primary Bloch–Kato quotients are finite, five times the cup polarization gives a perfect alternating pairing on the primal quotient, so its order is a square.
- **Assumed for the exact criterion.** In addition to central vanishing, the criterion uses five arithmetic hypotheses (H1)–(H5). They concern a rank-two motivic basis, realization isomorphisms at every prime, nondegeneracy of the height pairing, finiteness of the index products and finiteness of the Bloch–Kato groups. The discrete Bloch–Kato quotient at seven vanishes unconditionally.
- **Independent of the heights.** The enclosure of $`L''(3)/(2\Omega)`$ has relative radius below $`5.08\times10^{-45}`$, and below $`3.21\times10^{-49}`$ if we also assume $`L(3)=0`$. This assumption sets the constant term of the completed function to zero, removing one source of uncertainty in the derivative.
- **At the separate CM fibre** $`z=27`$, two graph intersections send the first trace to $`216P`$ modulo torsion, where $`P=(209/4,1089/8)`$ generates the free part of 4356c2. The elliptic contribution to the self-height is $`-3240\widehat h_{2[O]}(P)`$. Appendix B proves the rank-one comparison up to a rational factor. The other two component heights and exact order three remain open. See the [graph calculation](verification/cm-graph/).
- **Open.** The absolute dyadic volume, the dyadic dual index, the remaining cycle indices and group orders, and rationality of $`q`$ and its exact equality with $`q_0`$.

## The exact leading-term criterion and the dyadic prediction

Assuming (H1)–(H5) and $`L(3)=0`$, the normalized leading-term formula holds exactly when

```math
q\,I^2=\frac{810}{1331}\,2^{k_2}\,J\,s,
```

where $`I`$ is the saturation index of the cycles, $`J=5\cdot2^{j_2}`$ compares the primal and dual lattices, and $`s`$ is the product of the Bloch–Kato group orders. The arithmetic side is a unit at seven. The finite-index realizations give $`I=180N`$ with integral $`N`$, independently of the numerical agreement. At $`q=q_0`$ the factors $`11^3`$ cancel and $`180^2`$ absorbs the full $`3^4`$, leaving

```math
N^2/s=2^{10+k_2+j_2}.
```

The computed five-primary index cancels the remaining explicit factor of five. The criterion still requires $`v_5(N)=v_5(s)/2`$. Computing the dyadic exponential volume $`2^{k_2}`$ for 176c2 is open. At two, square order of the two-primary group would force $`k_2+j_2`$ to be even if the leading-term equality holds at $`q_0`$. This parity prediction remains open.

## Reproducing the results

Run `make visual` to rebuild the visual guide in isolation and compare the PDF and every page image byte for byte. Use `make visual-update` to regenerate them.

From this directory, `make release-check` rebuilds the PDF byte for byte, checks the supplement manifest, verifies the portable finite certificates, and recomputes the period and the comparison. It uses the retained source fit, complex Green balls and derivative quadratures. The [verification guide](verification/README.md) gives separate commands to regenerate these inputs. The SHA-256 printed in the PDF identifies `verification/SHA256SUMS`. To identify the manuscript itself, run `sha256sum sym5_fano_heights.pdf`.

## AI assistance

This project was developed with extensive assistance from OpenAI Codex and
Anthropic Claude. Under the author's direction, the systems assisted with proof
exploration, literature research, exact computation, verification, and
manuscript drafting and revision. The author checked the resulting arguments,
computations, code, and cited sources, reviewed and edited all AI-assisted
material, and assumes responsibility for all content. Ergodis was used for exact
finite computations.

## Citation

Tavis Rudd, *Finite Height Contributions of Two Fano Cycles on the Fifth Power
of an Elliptic Curve*, December 2026, DOI
[10.5281/zenodo.24852205](https://doi.org/10.5281/zenodo.24852205). The repository
is `tavisrudd/sym5-fano-heights` on GitHub.

## License

Creative Commons Attribution 4.0 International; see [`LICENSE`](LICENSE).
