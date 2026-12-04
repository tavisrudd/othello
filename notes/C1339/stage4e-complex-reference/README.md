# Numerical identification of the equivariant Fano reference

The two centered analytic Fano point bundles use an A5-fixed origin, determined only up to the three invariant 3-torsion points. For the selected complex embeddings and roots below, the algebraic degree-one reference η = Σ₁₀ℓ_c − 3H² is identified numerically as follows. The coordinates (x,y) mean the point x + Zy on the normalized complex torus of the corresponding saved bundle.

| Seed | Marking s | Chosen root c | η relative to saved center |
|---|---|---|---|
| z | +i√11 | −1.104576092503136 − 1.760553521734774 i | x = (−1,−1,0,−1,0)/3, y = (0,−1,−1,−1,−1)/3 |
| w | −27i/√11 | −0.901341165221584 + 0.433109805796402 i | zero |

For z the maximum distance of three times the computed torus coordinates from the indicated integers is 1.51 × 10^-11. For w the maximum reduced coordinate is 1.83 × 10^-13. The roots satisfy (s−1)c³−6c²+6c+s+1 = 0 to about 3 × 10^-14. These are numerical identifications, not certified enclosures or a determination of which embedding realizes a particular finite-place root.

For each seed the ten distinct orbit lines use the explicit rows and A5 action in the [algebraic reference](../stage4e-section/README.md). For H², an explicitly chosen Klein-four subgroup has three one-dimensional nontrivial character eigenspaces in the five-dimensional augmentation representation. Their plane cuts the cubic in the three lines spanned by pairs of these eigenspaces. The script evaluates the 13 lines against the same first generic reference used to build the saved centered points. It reconstructs the five raw star differences through a spanning tree of the 30 edge charts, checks all available edge cycles modulo the root elliptic period lattice, and uses theta incidence to select the unique lift of each Fano difference. The direct five-star charts alone miss some special lines, but the covered trees succeed for all 13 in both markings.

For z the maximum edge-cycle discrepancy is 1.06 × 10^-15, the maximum theta residual is 1.54 × 10^-14, and the smallest second-best theta value is 0.00983. The corresponding w values are 3.96 × 10^-15, 3.08 × 10^-14 and 0.00890. These are floating-point diagnostics; they do not prove uniqueness or bound total accumulated error. The explicit root, selected edges and all residuals are in the two output files.

If δ denotes η minus the saved center, an η-centered point equals a saved point minus δ, so the sum divisor shifts by −2δ. For the fitted section s₀ in the saved frame, the η-centered archimedean log ratio can therefore be evaluated, up to a global additive constant, as

    2 log ||s₀(z+2δ)|| + 2 log ||s₀(−z+2δ)|| − 12 log ||θ(z)||.

The numerator terms both shift; the denominator stays at z. In particular, the previously reported original-frame ratio variance is not automatically the variance for the η-centered expression. Here δ is zero for the chosen w embedding and is the nonzero torsion point shown above for z. No absolute adelic normalization follows.

Replay from the Othello root with

    uv run --with numpy==2.5.5 --with scipy==1.18.1 --with sympy==1.14.0 --with python-flint==0.8.0 python notes/C1339/stage4e-complex-reference/reference.py
    REF_SOURCE=w uv run --with numpy==2.5.5 --with scipy==1.18.1 --with sympy==1.14.0 --with python-flint==0.8.0 python notes/C1339/stage4e-complex-reference/reference.py

The scripts reuse the previously committed complex lift, theta, elliptic-star and gluing implementations. SHA256SUMS records those dependencies and the saved outputs. The geometric reference and descent are inputs; this is not an independent proof of their formulas.
