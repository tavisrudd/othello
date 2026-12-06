# BST frame calculations at 5/2

The signed addition divisor on the unfolded Tate cube has mean −576 relative to its value at the identity. The exact gauge and the good dyadic models are in the same bundle. The proof and the remaining absolute orders are in [the Stage 2e report](../report-stage2e.org).

Run from the Othello root.

```sh
notes/C1354/stage2e/replay.sh --check
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1354/stage2e/replay.sh --native
notes/C1354/stage2e/replay.sh --symbolic
```

The native driver uses Ergodis field elements for the pole numerator and dyadic residue checks, and integer cross products for the edge normals. It ran before Ergodis-Evolve on the pole and normal predicates and the two small quartic fixtures. The holdouts test only the indicated finite sets. The exact threefold characteristic-zero identities, rational polyhedral clipping and weighted torus integration use operations beyond these finite-field and predicate interfaces. Python's fractions library supplies the mesh and profile calculations. SymPy 1.14.0 supplies polynomial identities after the native and Evolve checks.

The native replay checks the hash of the rlib, the Rust compiler release and build commit, and the hash of the Evolve executable before compiling. Alternative paths in ERGODIS_RLIB and EVOLVE_RUNNER must match those hashes. The portable replay uses standard Python only. Replays enforce a virtual-memory cap of 3,900,000 KiB and a time limit of three minutes or less for each computational step.

The profile replay sums all signed curve-pair tiles, including the inverted copies and period translations. Two generic paths give identical vertex values after reconstructing the affine parts from the three periods. The mesh construction checks mass and affine moments. An independent half-space vertex enumeration reproduced all quadrature weights and their weighted sum using the recorded vertex values. The final sign and the arithmetic scalar orders also require the geometric proofs in the report. The secondary check did not reconstruct the geometric input.

SHA256SUMS covers the report, scripts and recorded outputs. The source manifest pins the Stage 2 and heights-note inputs used for the comparison. No new regulator or leading-term ratio is present.
