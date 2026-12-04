# Elliptic conditional means for the fitted diagonal ratios

**Numerical pilot, 2026-12-04.** The fitted full \(z\) and \(w\) ratios can be averaged over one actual elliptic axis, leaving eight real coordinates for randomized lattice integration. The slow convergence of the outer shift means and the numerical checks on the conditional means limit what this pilot supports. The computations use fitted sections and arbitrary numerator scales.

## Elliptic reduction

The fitted log ratio is \(2\log\|s(u)\|+2\log\|s(-u)\|-12\log\|\theta(u)\|\). The implementation uses the reduced marked frames of the [complex lifts](../stage4e-complex/lifts.py) and the [fitted sections](../stage4e-analytic-fit/README.md). The elliptic axis is the first norm axis for \(z\) and the fourth for \(w\), using zero-based coordinate indices 0 and 3, respectively. The embedded complex directions are the corresponding columns of \(6t\) and \(2t\), where \(t\) takes root-star coordinates to normalized Jacobian coordinates. Their elliptic periods are \(1,\tau\) at \(z\) and \(1,3\tau\) at \(w\).

The four integer vectors \(p,q,r,s\) record the two periods as \(p+Zq\) and \(r+Zs\). The pilot verifies the period identity and the polarization value \(p^\mathsf T s-q^\mathsf T r=5\). Smith reduction completes these vectors to an integral unimodular basis of the full real period lattice. Haar probability then disintegrates into ordinary elliptic Haar probability and uniform measure on the remaining eight coordinates.

After multiplication by an explicit quadratic and linear exponential, the restricted theta function is periodic in the first period and has the standard elliptic degree-\(d\) multiplier in the second. The degrees are 15 for each fitted numerator and 5 for the denominator. A discrete Fourier transform of \(d\) equispaced values determines the \(d\) elliptic Fourier coefficients. A truncated Laurent series gives a polynomial zero search, with Newton refinement and a numerical check for the expected number of roots in the fundamental annulus. For a section \(s\), an elliptic anchor \(t_0\) yields the conditional mean
\[
 \log\|s(t_0)\|-\sum_j G_{\tau_{\rm axis}}(t_0-t_j),
\]
where the \(t_j\) are the recovered zeros and \(G_{\tau_{\rm axis}}\) is the mean-zero elliptic log theta Green function. On the negatively oriented numerator the fibre origin is negated and the same axis is used. The numerical root locations and conditional means have no interval enclosure in this pilot.

## Checks on the two markings

On the fixed first fibre, the two full \(z\) anchor values are \(-3.16533235989\) and \(-3.16533225051\). The two \(w\) values differ by \(5.21\times 10^{-7}\). The output records the three separate factor means at both anchors. The independent audit reconstructs each axis direction from the lift code and compares the signed pointwise ratio at four fibre points against the original radius-seven evaluator without the pilot's elliptical pruning. The maximum absolute pointwise discrepancies are \(1.74348\times10^{-7}\) at \(z\) and \(8.087\times10^{-8}\) at \(w\). Comparing the radius-six and radius-seven fitted coefficients at fixed evaluator settings changes the first-fibre mean by \(3.7506\times10^{-8}\) at \(z\) and \(8.552\times10^{-9}\) at \(w\). These diagnostics give neither uniform evaluation errors nor fit-error bounds.

## Randomized lattice results

Use four independent fixed shifts from PCG64 seeded with 133945, with grid midpoint shifts of the form \((u+1/2)/2^{32}\). The outputs record the shift numerators and rank-one generator. The same shifts are reused at increasing resolutions. The standard errors use independent shift means as the replicates, and the nominal half-width is \(t_3\) times the shift standard error. Four replicates provide only a coarse estimate of dispersion. Point variances in the outputs describe the observed conditional means and do not estimate randomized lattice errors.

| Marking | Points per shift | Mean | Shift SE | Nominal 95% half-width |
|:--|--:|--:|--:|--:|
| \(z\) | 8 | \(-0.333971\) | 0.176006 | 0.560129 |
| \(z\) | 32 | \(-0.447444\) | 0.154237 | 0.490850 |
| \(z\) | 128 | \(-0.748534\) | 0.0213799 | 0.0680405 |
| \(w\) | 8 | \(-0.318888\) | 0.300252 | 0.955536 |
| \(w\) | 32 | \(-0.298886\) | 0.0835245 | 0.265812 |
| \(w\) | 128 | \(-0.582711\) | 0.0263024 | 0.0837059 |

At the two smaller resolutions, the \(z\) and \(w\) runs took approximately 0.33–0.36 and 0.34 seconds per fibre, respectively, including all three root packets and one anchor. The \(N=128\) batches took 174 seconds at \(z\) and 177 seconds at \(w\), or 0.339 and 0.347 seconds per fibre. The first-fibre two-anchor checks took about 0.4 seconds per marking. These results measure the actual fitted integrands, with no appeal to the separable elliptic product control.

The illustrative absolute allowances on the source-J means are \(6.14\times10^{-12}\) at \(z\) and \(1.49\times10^{-9}\) at \(w\). The observed shift margins and even the first-fibre two-anchor discrepancies are far above those allowances. Two-anchor differences cannot establish the quadrature error, but indicate that extrapolating the shift dispersion while ignoring evaluation and section errors would be invalid. Successive pairs of resolutions give visibly different dispersion slopes at \(z\), about 0.095 and 1.43 when the shift standard error is modeled locally as \(N^{-\alpha}\). At \(w\) the local slopes are 0.92 and 0.83, but its mean changes by 0.284 between \(N=32\) and \(128\), slightly more than the earlier descriptive half-width 0.266. A small set of nested sample sizes and four shifts cannot establish an asymptotic power law for the eight-dimensional conditional integrands. [Conditioning and point allocations](../report--level-three-diagonals.org).

## Replay

From the Othello repository root, run
```sh
bash notes/C1339/stage4e-jensen/replay.sh --check
(cd notes/C1339/stage4e-jensen && sha256sum -c SHA256SUMS)
```
The script pins NumPy, SymPy, SciPy and python-flint via `uv`. Use `--generate` to replace saved numerical outputs. Timings go to standard error. The manifest covers the scripts, saved evidence, exact NPZ inputs, and reference code. The first-fibre outputs reproduced byte for byte in a separate replay. The full lattices were evaluated once per marking and resolution, with the two smaller \(w\) resolutions also checked in the initial run before Newton root polishing.

| Artifact | Bytes |
|:--|--:|
| `pilot.py` | 9019 |
| `audit.py` | 2417 |
| `replay.sh` | 975 |
| `audit.json` | 238 |
| `z-output.jsonl` | 1523 |
| `w-output.jsonl` | 1516 |
| `z-refine.jsonl` | 1238 |
| `w-refine.jsonl` | 1236 |
| `../stage4e-complex/z-points.npz` | 3768 |
| `../stage4e-complex/w-points.npz` | 3768 |
| `../stage4e-complex/lifts.py` | 6644 |
| `../stage4e-analytic-fit/fit.py` | 5298 |
| `../stage4e-analytic-fit/z-fit-r6.npz` | 14875 |
| `../stage4e-analytic-fit/z-fit-r7.npz` | 9461 |
| `../stage4e-analytic-fit/w-fit-r6.npz` | 14611 |
| `../stage4e-analytic-fit/w-fit-r7.npz` | 9087 |
| `../stage4e-pilot/lattice.py` | 2533 |
| `../stage4e-pilot/denominator.py` | 3266 |
| `../height-integrals/surface_sampler.py` | 13508 |
