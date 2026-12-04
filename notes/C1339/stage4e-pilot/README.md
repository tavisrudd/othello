# Stage 4e: bounded theta proxy

**Result: the actual integrand is not identified.** The Stage 4a formula requires the section of the actual sum divisor on the principally polarized intermediate Jacobian, its inverse, and the principal theta section with compatible translations and metrics. The section coefficients, the based translate and a symplectic period matrix for that Jacobian were not obtained in this pilot. The period τ below is the elliptic period for E, not an identified period matrix of J. Thus neither the proxy variance nor its timing estimates the actual height integral. The theta section and compatible period lattice remain a prerequisite to a decision on actual cost.

**Numerical proxy, not a Fano calculation.** Use the product E(C)^5 with period τ = 1/2 + 0.131733450952141295 i, and the factorized level-one and level-three theta sums

    H_k(x,y) = |sum_n exp(-π k Im(τ)(n+y)^2 + π i k Re(τ)n²
                           + 2π i k n(x+Re(τ)y))|.

Here x and y are uniform on [0,1), independently in five coordinates. With a = (0.07, 0.13, 0.19, 0.23, 0.31), the evaluated real function is the sum over coordinates of

    2 log H_3(x+a,y) + 2 log H_3(-x+a,-y) - 12 log H_1(x,y).

The Gaussian incorporates the canonical metric; matching degrees make the ratio periodic in absolute value. This produces a reducible product section, a deliberately artificial shift, and a product principal polarization. It is not the sum divisor, and even its denominator is not established as the denominator on J. It does retain the logarithmic theta-zero singularities and the level 3 versus level 1 degree balance of the requested ratio. No 243-term coefficient recovery or finite-place normalization is implied.

With 8,192 pseudorandom points and seed 1339, the proxy sample mean is -10.92419, sample variance 181.29180, and standard deviation 13.46446. The nominal independent-sample 95% margin is 0.29158, conditional on the usual normal approximation; it is not a rigorous confidence bound. At an absolute error target of 10^-6 the same model predicts 6.97 × 10^14 samples. At the observed Python rate of about 99 microseconds per point, this is about 2,185 serial years. This is only a crude proxy Monte Carlo illustration; six regulator digits do not in general translate to an absolute 10^-6 mean error, and the timing excludes setup, compiled evaluation, parallelism, and variance reduction. No estimate for randomized quasi-Monte Carlo or actual theta combinations follows.

The script compares truncations |n| ≤ 8 and |n| ≤ 12 at the first 128 points; their largest absolute difference was 5.1 × 10^-11. This sampled check is not a uniform error bound, especially near theta zeros. The run takes under a few seconds. No finite enumeration, SageMath, or Ergodis kernel is used.

Replay from the Othello root: `python3 notes/C1339/stage4e-pilot/pilot.py`. Timings vary by machine. The output and script hashes are in SHA256SUMS; this is an exploratory diagnostic, not paper-facing evidence. No independent replay has been performed.
