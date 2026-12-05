# Split Tate walls at 29 for the fibre at 3/2

The coefficients of log 29 in the AA, AB and BB family heights are 0, 0 and −3040/9. Normalizing ordinary rational frames to order zero at the identity vertex gives 0, 0 and 496/45. The [proof](report.org) identifies the marked walls on the arithmetic trait and determines the absolute frame orders.

Run either command from the Othello root.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/tate29/replay.sh --native
bash notes/C1349/tate29/replay.sh --check
```

**Pencil and target.** The native Ergodis check constructs the two cubics on the sum-zero hyperplane. On the six-node cubic it checks the rank and determinant of a 204-by-204 minor of the degree-six Jacobian matrix over the field with 29 elements. On both cubics it checks the nodes, Hessians, transverse smoothings, secants, triple ranks and avoidance by the base line. It computes the target slopes, the scaled reciprocal chart and the periods. The portable replay independently reconstructs the matrix from the pinned paper source and reproduces the residue and rational arithmetic. [Native output](native.txt) · [Portable checker](check.py)

**Corners and weights.** The second check identifies the fifteen labelled plane components at 29, compares all forty-five pairs of opposite offsets, and checks the intermediate corners and a period wrap. It extracts the five signed sums from the geometric wall table. The proof establishes their applicability at 29. The arithmetic replay converts them to the relative mean and combines it with the direct family normalization and the degree of the reciprocal norm. [Corner checks](corners.md) · [Exact coefficients](corners.json)

For each part the native calculation precedes Ergodis-Evolve. Evolve tests the finite zero-residual and corner-sign predicates on held-out cases. The subsequent exact Python checks replay the paper's pinned geometry and corner constructors, read the signed sums, and independently check rational identities. These source and rational-function comparisons require operations outside the finite-field row reduction and predicate search. The geometric wall sum is imported from Proposition 5.26. [Pencil holdout](evolve.json) · [Corner holdout](corners-evolve.json)

The optional native replay uses Rust 1.95.0, compiler commit `59807616e1fa2540724bfbac14d7976d7e4a3860`. The pinned validator checks that compiler, the Ergodis rlib and the Evolve executable before compilation. Identical relocated artifacts can be passed as `ERGODIS_RLIB` and `EVOLVE_RUNNER`. The scripts limit virtual memory to 4 GiB and each compilation to 120 seconds. The portable replay needs Python 3, Git and the pinned Othello revision. [Native validator](../height-routing/native-env.sh) · [Paper source hashes](snapshot-SHA256SUMS) · [Bundle manifest](SHA256SUMS)
