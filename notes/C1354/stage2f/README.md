# Absolute frame orders and the BST comparison at 5/2

The three absolute orders are −3072 and 0 on the dyadic diagonal charts and −3072 on the mixed component at seven. The certified ratio interval has one member of the registered rational list, 1/638976. It fails the registered square-class test at thirteen. The proof and the subsequent correction to the arithmetic prediction are in [the report](../report-stage2f.org).

Run these commands from the Othello repository root.

```sh
bash notes/C1354/stage2f/replay.sh --check
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1354/stage2f/replay.sh --native
bash notes/C1354/stage2f/replay.sh --transport
bash notes/C1354/stage2f/replay.sh --comparison
```

All modes check both SHA-256 manifests. The default portable check requires Python 3 and the standard library. It checks the cusp enclosures and reconstructs the period, matrix, ratio inclusion and square-class verdict with rational intervals. It bounds the logarithms by a positive series, the elliptic integrals by their hypergeometric series and π by Machin's formula.

The native run uses the Stage 2e artifact pins for rustc 1.95.0, the Ergodis library and the Evolve executable. The library and executable default to the private shared debug target. Set `ERGODIS_RLIB` and `EVOLVE_RUNNER` to the exact pinned files if stored elsewhere. Native Ergodis evaluated the characteristic-two node and smoothing tests and the isogenous cubic at two odd primes. Evolve used the native observations with disjoint training and holdout rows. These finite-field checks precede the external arithmetic. The geometric argument for the nodes, unit smoothings and period lattice appears in the report.

The transport needs certified complex balls for singular period transport, and rational-function partial fractions for its tail bounds. Neither the native finite-field tests nor Evolve's predicate search supplies these operations. The last two commands use uv with python-flint 0.9.0 and SymPy 1.14.0. The transport command regenerates both diagonal endpoints and the mixed cusp constant, with a separate cutoff or matching point for each control. Each transcript is compared byte for byte. The comparison command regenerates the integer separations and the registered ratio test from those transcripts and the pinned Stage 2d data. Each ball run has a 450-second timeout. Replay limits virtual memory to 3,900,000 KiB.

[candidates.org](candidates.org) fixes the test, cycle and period before the first corrected ratio evaluation (Othello commit `03c07a3d4`). The certified L-value enclosure determines membership. The PARI value supplies a separate numerical cross-check. [comparison.json](comparison.json) records the exact dyadic endpoints, the unique match and the failed secondary test. [source-SHA256SUMS](source-SHA256SUMS) pins upstream inputs relative to the repository root. [SHA256SUMS](SHA256SUMS) pins this bundle and the report relative to this directory. [sizes.txt](sizes.txt) records the byte sizes.
