# One elliptic fibre of the principal theta denominator

**Certified root count and numerical mean, 2026-12-04.** The principal theta section on the \(z=-11\) Jacobian model restricts to a degree-five elliptic theta function on the tested axis translate. Five disjoint disks of radius \(2^{-26}\) each contain a simple zero. Four Green-function anchors give a mean log theta norm of about \(1.22634270539\) in the chosen theta scale. This calculation concerns one translate of one axis of the actual denominator model. It gives no variance or convergence estimate for the Fano numerator, the full ratio, or the family of translates.

## Axis and period

Use the exact six-axis symplectic basis \(B\) from the [principal denominator pilot](../stage4e-pilot/README.md), with the \(a\)-line three-torsion gluing. With \(P=(I,\tau I)B\), keep \(\Omega=P_a^{-1}P_b\) in its original basis. The first axis map is \(t\mapsto P_a^{-1}e_0t=e_0t\). Its unit and \(\tau\) periods in the symplectic basis are
\[
 (1,0,0,0,0;0,0,0,0,0),\qquad
 (6,0,-2,0,0;5,-2,-2,-2,0).
\]
These generate a primitive lattice and pair to 5, which gives both the embedding and the restriction degree. The replay assembles the period matrix from its exact affine coefficients in \(\tau\) and never externally reduces it. The tested translate is \(w_0=x_0+\Omega y_0\) with dyadic \(x_0,y_0\) in the output. FLINT's theta implementation handles the characteristic under its internal transformations.

## Five zeros and certification

Write the second period as \(p+\Omega q=\tau e_0\). The restriction \(f(t)=\theta_0(w_0+e_0t;\Omega)\) is 1-periodic and has the standard degree-five multiplier at \(\tau\) with elliptic shift \(\beta=(q^\mathsf{T}w_0-q^\mathsf{T}p/2)/5\). The five elliptic series indexed by \(r\bmod5\) have frequencies \(5n+r\), with coefficients
\[
 \exp\!\left(\pi i\tau(5n+r)^2/5+2\pi i(5n+r)\beta\right).
\]
Sampling the genus-five section at \(t_0+j/5\) and applying a finite Fourier transform recovers the five coefficients of its elliptic expansion numerically. Four withheld genus-five evaluations agree within \(10^{-11}\) relative error. The interpolant identifies candidate roots. The following independent certificate uses the original genus-five section.

Let \(Y=\operatorname{Im}\Omega\) and \(u=Y^{-1}\operatorname{Im}(w_0+e_0t)\). Exact rational tests on the affine period matrix show that \(Y\succeq I/64\), \(|u_0|<4\), and \((\operatorname{Im}w)^\mathsf{T}Y^{-1}\operatorname{Im}w<19/10\) for \(|\operatorname{Im}t|\le9/100\) throughout the certified elliptic period interval. Complete the square in each theta summand. For \(\lambda=1/64\) put \(S(\lambda)=1+1/\sqrt{\lambda}\), which bounds a shifted one-dimensional Gaussian sum. The second \(t\)-derivative satisfies
\[
 |f''(t)|\ \le\ 4\pi^2 e^{19\pi/10}
 \left(\frac{4}{e\pi\lambda} S(\lambda/2)+32S(\lambda)\right)
 S(\lambda)^4\ <\ 7\times10^{10}.
\]
Here the Gaussian with half the exponent bounds the weighted square from \(n_0^2\). A central secant computed from FLINT point balls bounds \(f'(c)\) at each dyadic center \(c\), with additional error at most \(\sup|f''|\) times half the step. The balls include the interval for \(\operatorname{Im}\tau\) from the preceding period check. On the circle of radius \(2^{-26}\), the value at the center, derivative uncertainty, and quadratic Taylor remainder together are smaller than the linear term. Rouché's theorem certifies one zero with multiplicity in each disk. The disks are disjoint on the elliptic curve, so degree five accounts for every zero.

## Green means and replay

For \(h(t)=\log\|\theta_0(w_0+e_0t;\Omega)\|\) and the five zeros \(t_i\), the curvature and divisor of \(h\) give
\[
 h(t)=\bar h+\sum_i G_\tau(t-t_i).
\]
Here \(G_\tau\) is the elliptic log theta norm translated by \((1+\tau)/2\) and centered by subtracting \(\log|\eta(\tau)|\). Thus one anchor determines \(\bar h\) numerically once the zeros are known. The four anchors use the approximate roots of the interpolant and agree to the eleven decimal places printed. The agreement is a numerical consistency check. The root disks do not certify all printed digits of the mean. The tensor quadrature evaluates the original genus-five theta independently of the interpolant and of the roots. Its slower convergence reflects the logarithmic singularities.

From the Othello root, run `bash notes/C1339/stage4e-fibre/replay.sh --check --timing`. The script uses FLINT 3.6.0 through `pkg-config`, C11 and the Python packages pinned in the script. The recorded host's NixOS library paths are listed in the [preceding FLINT control](../stage4e-qmc/README.md). Use `--generate` to regenerate `output.json`; omit `--timing` to suppress runtime measurements. The replay uses the exact lattice input `../stage4e-pilot/lattice.py` and checks its SHA-256 in the companion manifest. The JSON replay compares byte for byte on the recorded setup.

| Direct grid | Mean log norm |
|---:|---:|
| (12^2) | 1.22009748619 |
| (24^2) | 1.22542072733 |
| (32^2) | 1.22466203383 |

On the replay host, interpolation and root search took about 0.15 seconds, the root certificate 0.42 seconds, and all four anchors 0.11 seconds. The three direct quadratures took about 50 seconds total. These timings exclude compilation and Python setup.

The bundled inputs are `control.py` (10,100 bytes), `theta.c` (4,215 bytes), `replay.sh` (824 bytes), and the preceding lattice module. The output is 2,320 bytes. Verify all hashes with `(cd notes/C1339/stage4e-fibre && sha256sum -c SHA256SUMS)`.
