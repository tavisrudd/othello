# Bounded specialization checks

From the Othello root:

```sh
bash notes/C1356/verification/replay.sh --check
nix develop path:$HOME/src/ergodis/nix -c bash notes/C1356/verification/replay.sh --native
```

Both modes were run. Native Ergodis ran first, Evolve second, and independent Python Fraction replay last. The native driver uses actual `FieldElement<Prime<P>>` curve arithmetic for point counts, following the pinned prime-control adapter, and Ergodis canonical row reduction for the two imported graph rows. Python provides an independent exact rational and finite arithmetic replay. No GP, line search or new fibre search is used.

For u0=78/25 the counts at 7,11,23,97 are 9,18,21,105. The determinant at 11 is 4 modulo 7. The imported rows (0,-1),(3,0) have rank two and are not freshly measured here. Mathematical sources and the prime-control implementation reference are pinned in input-SHA256SUMS, relative to this directory, in the accepted Git snapshot `65c01862c`. Checking that snapshot preserves the Stage 1 inputs when the manuscript changes. This includes the prior family statement, Paper B sections 3/4 and the C1308 rational-pair-97 report; those files are not executed or copied.

The disk check uses 121 disjoint rational parameters u=u0+11j+121t, 0<=j,t<11. All eleven residues d=(u²−5)/11 modulo 11 occur. For j=0, each t gives valuation one, d=3, z=5−64/d=2 modulo 11 and model y²=x³+x+3. For j=1, d=0 and valuation exceeds one: the normalized unit chart is undefined. Other unit residues have their actual reduced coefficients recorded. Their false label means a different z from the seed, not a singular curve or a bad model. The transcript uses -1 sentinels for unavailable z,a,b only when the normalized chart is undefined.

Evolve uses the single feature d modulo 11. The label is true exactly when the normalized chart is defined and z equals seed residue 2. Training uses t=0..5 (66 records), holdout t=6..10 (55 records), without duplicated parameters or repeated controls. There are 11 positive labels, 11 undefined-chart controls and 99 other-unit controls overall. Evolve learns d=3 with perfect bounded holdout. This validates only the finite disk; it supplies no universal inference, geometric argument, Selmer statement or Stage 2 result.

The projective checksum separately checks that D=a²−5b², N=5a²−729b² and Q=a²−27b² are nonzero for all eight representatives (s,1),(1,0) of P¹(F7).

The replay removes its temporary executable and scratch directory. Compilation is capped at 120 seconds, Evolve at 30 seconds and replay at 4 GiB virtual memory. Native replay requires previously built pinned artifacts; it does not build Ergodis. Override ERGODIS_RLIB and EVOLVE_RUNNER for relocated identical artifacts. Default locations are in the user's cache.

Toolchain: Rust 1.95.0, compiler commit 59807616e1fa2540724bfbac14d7976d7e4a3860. Artifact SHA-256 pins enforced by native-env.sh:

- Ergodis rlib: 7621f6eade8a63206b18fd955977d549ccd8a754b183ac42c902ec38082ee066
- Evolve runner: 0242c6dc70799ac70f67892cd0a850b1f174b54492a571881ac6a7e7bf05aae6

The pin-validation utility native-env.sh is copied from ternary-diagonal. Python is formatted with Black 25.1.0; Rust uses the pinned rustfmt. SHA256SUMS covers durable bundle files except itself; sizes.txt counts the other bundle files. Input hashes separately pin read-only dependencies. Portable replay checks the exact native transcript; native replay additionally recomputes and compares Evolve output.
