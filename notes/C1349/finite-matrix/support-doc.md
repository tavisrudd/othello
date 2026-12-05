# Smoothness of the homogeneous marked pencils

Statement 3 of the report reduces projective smoothness to two binary discriminants and three linear resultants. Polynomial expansion gives the factors for every marking. In the two quadratic arguments their rational norms have the following factorizations. [Proof](report.org) · [Coefficient identities and exact norms](support.json)

| Marking field element | Norm of disc F | Norm of disc K | Norm of each linear resultant |
|---|---|---|---|
| 3√29 | 2²⁰·3⁸ | 2⁸⁴·3⁸ | −2²⁰·3²·29 |
| 9/√29 | 2²⁰·3¹²/29⁴ | 2⁶⁸·3¹²/29¹² | −2¹⁶·3⁴/29³ |

The coordinate determinant is −4, and the six-label homogeneous equation differs from the binary-form presentation by a factor of six. The integer checker constructs the ten labelled triples in the PSL₂ orbit, changes coordinates and verifies both cubic identities. Its polynomial arithmetic in the marking variable checks the discriminant factorizations coefficient by coefficient. [Independent checker](support-check.py)

At five the markings are 1, −1, 2 and −2. The marking 1 lies at the pole of the affine pencil coordinate. On each homogeneous equation the five Jacobian quadrics times all quartics span the entire 210-dimensional sextic space over the field with five elements. The native program checks these four ranks, the coordinate and target units, and the exact quadratic norms. Ergodis-Evolve tests the rank predicate on a holdout of the conjugate markings and their zero controls. The independent checker reproduces the ranks using the pinned paper matrix constructor. [Native output](support-native.txt) · [Holdout](support-evolve.json) · [Source hashes](support-pins.json)

Both modes of the main replay run these checks. To run them separately, use either command from the Othello root.

```sh
nix develop "path:$HOME/src/ergodis/nix" -c bash notes/C1349/finite-matrix/support-replay.sh --native
bash notes/C1349/finite-matrix/support-replay.sh --check
```
