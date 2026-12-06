# Finite representation and fixed-plane certificate at five

From the paper root, run

```sh
bash verification/five-index/replay.sh --check
```

Portable replay uses Python 3.11 or later and its standard library,
plus `bash` and `sha256sum`. Python 3.14.8 was used originally. It needs
no Git checkout, project notes or external source tree. All paths resolve
from the bundle. The shared mathematical input is the paper's
existing `../stage4-marking/marking.rs`, pinned by hash and byte count.

The representation checker verifies the explicit Sym^5 submodule and
quotient maps, determinant-valued alternating forms, rational dual lattice,
discrete polarization kernel, Frobenius matrices and finite point counts.
Literal scalar-valued invariant forms have dimension zero; determinant-
valued forms have dimension one on M, W and Q, with ranks 4, 2 and 4.
The kernel on the lattices is zero; the discrete polarization kernel is
W, of order 25. These are representation and lattice checks, without a
global Selmer or index conclusion.

The independent fixed checker reproduces the complete fixed-plane table,
conic edges, group operations, elliptic logarithms and weighted sums in
`fixed.txt`. It uses Lagrange interpolation, independent row reduction,
Legendre-symbol counts and binary point multiplication. Both marking sums
are 3 modulo five and the weighted trace is 1. The separate 4400s2 control
has 195 points and `[39](27,22)=(44,159)`, nonzero of order five; the
independent result matches `twist-control.txt`.

`representation-certificate.json` also records the supplied matched-orbit
arithmetic `(810/1331)*5*(1/2025)=2/1331=(810/1331)*(1/405)`, with height
2025. With $`j=1`$ the matched center therefore lies outside the
height-1000 candidate set; the file performs no new recognition search.

To rerun native Ergodis, then both Evolve holdouts, then the portable
checks, set the two artifact paths and invoke the pinned shell from the
paper root.

```sh
export ERGODIS_RLIB=/path/to/libergodis.rlib
export EVOLVE_RUNNER=/path/to/runner
nix develop "path:$HOME/src/ergodis/nix" -c bash verification/five-index/replay.sh --native
```

Set the variables to the absolute paths of the pinned artifacts. `representation-pins.json`
records Rust 1.95.0 and its compiler commit, the Ergodis library SHA-256
and Evolve runner SHA-256. Mismatches stop before compilation. There are
no machine-specific defaults or workspace builds. Compilation is limited
to 120 seconds per driver, each Evolve call to 30 seconds, and replay to
4 GiB virtual memory. Temporary files are removed on exit.

The representation holdout has 512 cases with unseen scales and conjugated
generators, including perturbed maps and determinant twists. The fixed-plane
holdout trains on one marking and tests the ten pairs on the other. These
are bounded diagnostics, not geometric or cohomological rules. Exact
Fraction arithmetic follows native/Evolve because finite-field ranks do
not supply the rational lattice or normalization identities.

`SHA256SUMS` and `BYTES` cover the complete bundle; `input-SHA256SUMS` and
`input-BYTES` cover the shared marking source.
