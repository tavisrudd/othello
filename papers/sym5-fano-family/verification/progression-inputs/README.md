# Finite progression inputs

From the paper root run `bash verification/progression-inputs/replay.sh --check`. This requires only Python 3 and coreutils and reads no Git checkout or external source tree. It independently recomputes the archived native transcript and compares the archived output.

The native Ergodis and Evolve sources and immutable outputs are retained. Their original execution order was native, then Evolve, then independent Fraction replay. Packaging does not rerun Evolve. An optional full regeneration uses compatible pinned artifacts supplied as ERGODIS_RLIB and EVOLVE_RUNNER:

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash verification/progression-inputs/replay.sh --native
```

The compiler and both artifact hashes are enforced by native-env.sh; no library is built. Native uses FieldElement curve arithmetic and canonical row reduction. The portable Fraction implementation independently counts four reductions, checks the good-prime determinant, the rank of imported seed rows, all eight projective parameters at seven and 121 disjoint normalized local parameters at eleven. Evolve's archived training/holdout covers only those finite parameters and makes no universal assertion.

The seed rows are imported from the companion paper's graph-evaluation proposition, and the manuscript supplies specialization and local-condition arguments. This arithmetic certificate does not prove the progression or density theorem. The density error term is an imported theorem, not a computational output.
