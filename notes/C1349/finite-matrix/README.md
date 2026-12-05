# Finite height matrix at u = 3/2

The direct, mixed and reciprocal entries are **46656 log 3**, **144 log 11**, and **384 log 3 − (3040/9) log 29** in the family frames. The report proves that the mixed order vanishes on both relevant additive parameter circles and that every other good prime has zero contribution. [Proof and local table](report.org) · [Exact local coefficients](matrix.json)

Run either command from the Othello root.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/finite-matrix/replay.sh --native
bash notes/C1349/finite-matrix/replay.sh --check
```

For the parameter circles, the native check extracts monomial initial forms for both rational parameters and their two shifted numerators. It checks unit and order controls using Ergodis prime fields. Ergodis-Evolve trains on the positive choices and holds out the deck conjugates. The portable replay reconstructs the affine polynomials in the square of a unit, checks the controls, and assembles the matrix from the previously committed local outputs. The universal nonvanishing on a circle follows from the monomial initial forms. [Native data](probes.txt) · [Evolve holdout](probes-evolve.json) · [Portable checker](matrix.py)

For good-prime support the native check computes the quadratic norms and uses Ergodis row reduction over the field with five elements. The subsequent Evolve run tests the finite rank predicate. The independent Python checker multiplies out the six-label changes and the binary-form identities over the integers, and reconstructs all four Jacobian matrices at five. These characteristic-zero coefficient identities and exact rational normalizations require operations beyond the finite-field rank and predicate interfaces. [Good-prime arithmetic](support-doc.md)

The optional native mode uses Rust 1.95.0 in the indicated Nix shell. The common validator checks compiler commit 59807616e1fa2540724bfbac14d7976d7e4a3860 and both binary SHA-256 values. Relocated identical artifacts may be supplied through ERGODIS_RLIB and EVOLVE_RUNNER. Native compilation has a 120-second limit and the shell a 4 GiB virtual-memory limit. The portable mode needs Git, Python 3 and the pinned input revisions. The source manifest pins the local results and manuscript proofs used here at e8bd9107b. [Validator](../height-routing/native-env.sh) · [Source hashes](source-SHA256SUMS) · [Bundle manifest](SHA256SUMS)
