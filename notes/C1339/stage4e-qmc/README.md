# Elliptic theta product and randomized lattice control

**Numerical control, 2026-12-04.** On \(E(\mathbf C)^5\) at the [Stage 4e pilot period](../stage4e-pilot/README.md), the product theta mean is \(5\log|\eta(\tau)|=0.8504247702061538\) at the precision printed. The Jensen-reduced estimator reaches an observed error \(8.97\times10^{-10}\) at 2,048 points in each of eight shifts. The control uses a product principal polarization and the factorized zero-characteristic theta section. Its convergence rate gives no cost estimate for the Fano section or height on \(J(X)\).

## Closed form and controls

Write \(b=\operatorname{Im}\tau\), \(z=x+\tau y\), and
\[
 H(x,y)=\log|\theta_0(z;\tau)|-\pi b y^2,\qquad
 \theta_0(z;\tau)=\sum_{n\in\mathbf Z}e^{\pi in^2\tau+2\pi inz}.
\]
The Jacobi triple product has the common constant factor \(\prod_{n\ge1}(1-e^{2\pi in\tau})\). Jensen's circle mean on the two variable factors gives zero except for the first factor with \(e^{-2\pi iz}\) when \(y>1/2\). Its contribution there is \(2\pi b(y-1/2)\). Including the canonical metric gives
\[
 \int_0^1 H(x,y)\,dx
 =\log|\eta(\tau)|+\pi b\left(\frac1{12}-\operatorname{dist}(y,\mathbf Z)^2\right).
\]
The circle mean still exists at \(y=1/2\). The squared distance has mean \(1/12\), giving one copy of \(\log|\eta(\tau)|\) per elliptic factor.

FLINT 3.6.0 evaluates \(\theta_0\) through `acb_theta_one` at zero characteristic, and evaluates Dedekind eta through `acb_modular_eta`. The working precision is 128 bits. Every extracted midpoint comes from a finite ball with at least 80 relative accuracy bits, and summation of the midpoints uses double precision. An independent 128-factor eta product in double precision agrees within \(10^{-14}\). Direct FLINT theta evaluations on a 128-point midpoint grid at each of \(y=1/8,1/4,3/4,7/8\) agree with the Jensen expression within \(2.46\times10^{-14}\).

## Randomized rank-one lattice

Both estimates integrate the first whole factor analytically. The direct estimate uses FLINT theta for the remaining four factors, with four \(y\) and four \(x\) coordinates. The Jensen estimate uses the same four \(y\) coordinates and analytically averages their \(x\) coordinates. For each shift \(\delta\), the lattice is \(\{i\,a/N+\delta\}\) for \(0\leq i<N\), with \(a\) and every shift numerator recorded in [output.json](output.json). The shift in a coordinate is \((u+1/2)/2^{32}\), using the high 32 bits of the next SplitMix64 value with initial state 1339. The three resolutions share the same eight random shifts. Standard errors use the eight shift means as the replicates. The displayed margins use the Student \(t\) multiplier for seven degrees of freedom and are descriptive statistical margins.

| Points per shift | Jensen error | Jensen 95% half-width | Direct error | Direct 95% half-width |
|---:|---:|---:|---:|---:|
| 128 | \(-7.23\times10^{-7}\) | \(3.99\times10^{-6}\) | \(1.33\times10^{-3}\) | \(6.93\times10^{-3}\) |
| 512 | \(9.53\times10^{-9}\) | \(2.17\times10^{-7}\) | \(2.68\times10^{-4}\) | \(4.00\times10^{-3}\) |
| 2,048 | \(8.97\times10^{-10}\) | \(1.01\times10^{-8}\) | \(3.95\times10^{-4}\) | \(4.40\times10^{-4}\) |

Because the Jensen integrand is separable and every direction is odd, each one-coordinate lattice is a translated equispaced grid. The Bernoulli polynomial \(B_2(t)=t^2-t+1/6\) gives the exact contribution to the integration error from one coordinate as \(-\pi b B_2(\{N(\delta+1/2)\})/N^2\). The replay checks this identity against each Jensen shift mean. It also records the deterministic four-coordinate error bound \(4\pi b/(6N^2)\) for exact arithmetic, before roundoff. At \(N=2048\) that bound is \(6.58\times10^{-8}\). The direct estimates retain the theta-zero singularities.

## Replay

From the Othello repository root, with a C11 compiler and FLINT 3.6.0 discoverable by `pkg-config`, run

```sh
bash notes/C1339/stage4e-qmc/replay.sh --check
(cd notes/C1339/stage4e-qmc && sha256sum -c SHA256SUMS)
```

On the recorded NixOS host, the exact `PKG_CONFIG_PATH` for the replay is the colon-joined list of these directories.

- `/nix/store/163bhc7ifqvqmyc6l7fgn540xv8yz53l-flint-3.6.0/lib/pkgconfig`
- `/nix/store/wjfai7nny77igkc51xj1izpz2gz6j366-gmp-with-cxx-6.3.0-dev/lib/pkgconfig`
- `/nix/store/3x84h5a14zhnr2gvk0vmbp5671dixky8-mpfr-4.2.2-dev/lib/pkgconfig`

The replay builds in a temporary directory. Use `--generate` to overwrite the machine-readable output intentionally. The independent eta product, the four direct elliptic slice checks, and the exact shifted-grid identity check the normalization and quadrature separately. Pointwise ball arithmetic certifies precision at the sampled theta points and does not provide a rigorous statistical confidence interval for the direct QMC estimate.

The checksum manifest covers `control.c` (7,209 bytes), `replay.sh` (741 bytes), and `output.json` (3,630 bytes).
